"""Shared plumbing for the MPOB scrapers (daily price, monthly exports).

Both fetchers request one table per year from the Malaysian Palm Oil Board site, parse it, and
cache a parquet next to a ``manifest.json``.  Only the request and the table layout differ, so
those stay in each ``fetch_*`` module; the year loop, manifest and cache/refresh CLI live here.
"""

from __future__ import annotations

import argparse
import json
import re
from collections.abc import Callable
from datetime import date, datetime, timezone
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

from undercurrent.paths import REPO_ROOT

SOURCE = "Malaysian Palm Oil Board (MPOB)"
TERMS_OF_USE = "academic use not yet confirmed (Data Notes, Sec. 2); do not share"


def table_rows(html: str) -> list[list[str]]:
    """Return every table row in the document as a list of cell strings."""
    soup = BeautifulSoup(html, "html.parser")
    rows: list[list[str]] = []
    for row in soup.find_all("tr"):
        cells = [
            re.sub(r"\s+", " ", cell.get_text()).strip() for cell in row.find_all(["td", "th"])
        ]
        if cells:
            rows.append(cells)
    return rows


def fetch_all(
    start_year: int,
    end_year: int,
    *,
    fetch_year_html: Callable[[int, requests.Session], str],
    parse_year: Callable[[str, int], pd.DataFrame],
    describe: Callable[[pd.DataFrame], str],
    empty_note: str,
    no_data_error: str,
) -> pd.DataFrame:
    """Fetch and parse every year in the range, reporting progress per year.

    A year whose table is empty is skipped with a note (early years have no data); a failed
    request raises, so a refresh never overwrites a good cache with one missing a year.  If every
    year is empty, ``RuntimeError(no_data_error)`` is raised.  Returns the frames concatenated,
    deduplicated on ``date`` and sorted.
    """
    frames: list[pd.DataFrame] = []
    with requests.Session() as session:
        for year in range(start_year, end_year + 1):
            try:
                frame = parse_year(fetch_year_html(year, session), year)
            except requests.RequestException as exc:
                raise RuntimeError(
                    f"MPOB request for {year} failed ({type(exc).__name__}); "
                    "not writing a cache with a missing year"
                ) from exc
            if frame.empty:
                print(f"  {year}: {empty_note} — skipped")
                continue
            print(f"  {year}: {describe(frame)}")
            frames.append(frame)

    if not frames:
        raise RuntimeError(no_data_error)
    return pd.concat(frames).drop_duplicates("date").sort_values("date").reset_index(drop=True)


def write_manifest(
    cache_path: Path,
    frame: pd.DataFrame,
    pull_date: date,
    *,
    series_id: str,
    url: str,
    request: str,
    units: str,
    release_dates: str,
) -> None:
    """Record source, series and pull date next to the raw file."""
    manifest = {
        "pull_date": pull_date.isoformat(),
        "files": [
            {
                "path": cache_path.relative_to(REPO_ROOT).as_posix(),
                "source": SOURCE,
                "series_id": series_id,
                "url": url,
                "request": request,
                "units": units,
                "span": f"{frame.date.min().date()} -> {frame.date.max().date()}",
                "release_dates": release_dates,
                "terms_of_use": TERMS_OF_USE,
            }
        ],
    }
    manifest_path = cache_path.parent / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def run_cli(
    *,
    description: str,
    label: str,
    earliest_year: int,
    cache_dir: Path,
    cache_filename: str,
    summarize: Callable[[pd.DataFrame], None],
    manifest: dict[str, str],
    **fetch_kwargs,
) -> None:
    """Parse ``--refresh/--start-year/--end-year/--cache-dir``, then use or rebuild the cache.

    ``manifest`` holds the per-source fields of :func:`write_manifest`; ``fetch_kwargs`` go to
    :func:`fetch_all`.
    """
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument(
        "--refresh", action="store_true", help="Re-download even if the cache exists."
    )
    parser.add_argument(
        "--start-year",
        type=int,
        default=earliest_year,
        help=f"First year (default {earliest_year}).",
    )
    parser.add_argument(
        "--end-year", type=int, default=None, help="Last year (default: current year)."
    )
    parser.add_argument(
        "--cache-dir", type=Path, default=cache_dir, help="Where to write the parquet."
    )
    args = parser.parse_args()

    cache_path = args.cache_dir / cache_filename
    end_year = args.end_year or datetime.now(tz=timezone.utc).year

    if cache_path.exists() and not args.refresh:
        cached = pd.read_parquet(cache_path)
        print(f"Cache already present at {cache_path}")
        if not (args.cache_dir / "manifest.json").exists():
            pulled = date.fromtimestamp(cache_path.stat().st_mtime)
            write_manifest(cache_path, cached, pulled, **manifest)
            print(f"Wrote missing manifest.json (pull date {pulled} from file time)")
        summarize(cached)
        print("\nPass --refresh to re-download.")
        return

    print(f"Fetching {label}, {args.start_year}-{end_year}:")
    frame = fetch_all(args.start_year, end_year, **fetch_kwargs)

    args.cache_dir.mkdir(parents=True, exist_ok=True)
    frame.to_parquet(cache_path, index=False)
    write_manifest(cache_path, frame, date.today(), **manifest)
    summarize(frame)
    print(f"\nWrote {len(frame):,} rows to {cache_path}")
