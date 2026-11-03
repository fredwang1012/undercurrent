"""Shared FRED download for daily series, with first-release dates.

Each FRED series keeps its own folder (``data/<id>/fetch_<id>.py``,
``prepare_<id>.py``) that declares a :class:`FredSeries` and calls
:func:`fetch_main` / :func:`prepare_main`. The method lives here once.

Every row carries two dates (Data Notes, Section 5.2):

- ``observation_date``: the day the value describes.
- ``release_date``: the day the value first became public. A value belongs to
  the information set at origin t only if ``release_date <= t``.

Release dates come from FRED's real-time archive (ALFRED): with
``output_type=4`` each observation is returned as first released, and its
``realtime_start`` is the publication date. ``value_first_release`` is that
first-published value; ``value_latest`` is today's vintage, kept for reference
only -- use the first-release value in backtests.

ALFRED does not reach back to the start of most series. Observations published
before the archive begins are omitted from the ``output_type=4`` response, so
their release date is set by a fallback rule: observation date plus the 90th
percentile of the lag measured on archive-covered observations, rounded up.
Those rows are flagged ``release_date_source == "fallback"`` and their first-release
value falls back to the latest vintage. Keep forecast origins inside the
archive-covered window and the fallback never decides what a model sees.

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import pandas as pd
from dotenv import load_dotenv

from undercurrent.data.common import get_with_retry
from undercurrent.data.schema import write_clean
from undercurrent.paths import DATA_DIR, REPO_ROOT

load_dotenv(REPO_ROOT / ".env", override=False)

FRED_API_BASE = "https://api.stlouisfed.org/fred"

#: Widest real-time window FRED accepts; output_type=4 needs the whole archive in range.
_FRED_MIN_REALTIME = "1776-07-04"
_FRED_MAX_REALTIME = "9999-12-31"

#: Release dates carrying at least this many observations are archive backfills,
#: not genuine publications, and are excluded from the lag statistics.
_BACKFILL_MIN_OBS = 40

#: A daily close is public the next day at the earliest.
_MIN_LAG_DAYS = 1

_REQUEST_TIMEOUT_SECONDS = 120


@dataclass(frozen=True)
class FredSeries:
    """One daily FRED series and where its files go.

    Attributes
    ----------
    series_id : str
        Repo id, the same one used in ``configs/series.yaml``.
    fred_id : str
        FRED series code, e.g. ``"DCOILBRENTEU"``.
    source : str
        Provider as recorded in the manifest, e.g. ``"FRED / ALFRED (EIA)"``.
    units : str
        Units as recorded in the manifest.
    introduced : str, optional
        First FRED vintage of a series that was back-calculated when it launched
        (e.g. ``DTWEXBGS``, 2019-02-04). Its older values did not exist before that
        day, so none is released earlier; the fallback rule would date them
        observation + lag.
    """

    series_id: str
    fred_id: str
    source: str
    units: str
    introduced: str | None = None

    @property
    def raw_dir(self) -> Path:
        return DATA_DIR / "raw" / self.series_id

    @property
    def raw_filename(self) -> str:
        return f"fred_{self.fred_id.lower()}.csv"

    @property
    def clean_path(self) -> Path:
        return DATA_DIR / "clean" / f"{self.series_id}.parquet"


def get_api_key() -> str:
    """Return the FRED API key, or exit with an actionable message."""
    key = os.environ.get("FRED_API_KEY")
    if not key or key.startswith("your_fred_api_key"):
        sys.exit(
            "FRED_API_KEY is not set. Request a free key at "
            "https://fred.stlouisfed.org/docs/api/api_key.html and add it to the repo-root .env."
        )
    return key


def fred_get(endpoint: str, api_key: str, **params: Any) -> dict[str, Any]:
    """Call a FRED API endpoint and return the decoded JSON payload."""
    response = get_with_retry(
        f"{FRED_API_BASE}/{endpoint}",
        params={**params, "api_key": api_key, "file_type": "json"},
        timeout=_REQUEST_TIMEOUT_SECONDS,
    )
    if response.status_code != 200:
        sys.exit(f"FRED API error {response.status_code} on {endpoint}: {response.text[:300]}")
    return response.json()


def _observations_frame(observations: list[dict[str, Any]], value_column: str) -> pd.DataFrame:
    """Turn FRED observations into a frame, dropping missing ('.') values."""
    try:
        rows = [
            {
                "observation_date": pd.Timestamp(obs["date"]),
                value_column: float(obs["value"]),
                "realtime_start": pd.Timestamp(obs["realtime_start"]),
            }
            for obs in observations
            if obs.get("value") not in (None, ".")
        ]
    except (KeyError, TypeError, ValueError) as exc:
        raise ValueError(f"malformed FRED observation ({type(exc).__name__}: {exc})") from exc
    return pd.DataFrame(rows, columns=["observation_date", value_column, "realtime_start"])


def fetch_latest(api_key: str, fred_id: str) -> pd.DataFrame:
    """Return the current vintage: ``observation_date, value_latest``."""
    payload = fred_get("series/observations", api_key, series_id=fred_id)
    frame = _observations_frame(payload["observations"], "value_latest")
    return frame.drop(columns="realtime_start")


def fetch_first_release(api_key: str, fred_id: str) -> pd.DataFrame:
    """Return first-release values: ``observation_date, value_first_release, release_date``."""
    payload = fred_get(
        "series/observations",
        api_key,
        series_id=fred_id,
        output_type=4,
        realtime_start=_FRED_MIN_REALTIME,
        realtime_end=_FRED_MAX_REALTIME,
    )
    frame = _observations_frame(payload["observations"], "value_first_release")
    return frame.rename(columns={"realtime_start": "release_date"})


def backfill_dates(first_release: pd.DataFrame) -> pd.Index:
    """Return release dates that published an implausibly large batch at once."""
    counts = first_release["release_date"].value_counts()
    return counts[counts >= _BACKFILL_MIN_OBS].index


def build_table(
    latest: pd.DataFrame, first_release: pd.DataFrame
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Merge vintages, fill pre-archive release dates, and return the table plus lag stats."""
    if first_release.empty:
        raise ValueError(
            "FRED returned no first-release rows (no ALFRED vintage archive for this series), "
            "so the release lag cannot be measured"
        )
    table = latest.merge(first_release, on="observation_date", how="left")

    batches = backfill_dates(first_release)
    genuine = first_release[~first_release["release_date"].isin(batches)]
    lag = (genuine["release_date"] - genuine["observation_date"]).dt.days
    fallback_days = int(math.ceil(lag.quantile(0.9)))

    # Observations inside the archive window with no first release were missing when first
    # published and filled in later; their real publication date is unknown, so drop them
    # (the weekly as-of rule carries the previous value). Only pre-archive rows get the fallback.
    first_covered = table.loc[table["release_date"].notna(), "observation_date"].min()
    gaps = table["release_date"].isna() & (table["observation_date"] >= first_covered)
    table = table[~gaps].reset_index(drop=True)

    covered = table["release_date"].notna()
    table["release_date_source"] = "alfred"
    table.loc[~covered, "release_date_source"] = "fallback"
    table.loc[~covered, "release_date"] = table.loc[~covered, "observation_date"] + pd.Timedelta(
        days=fallback_days
    )
    table["value_first_release"] = table["value_first_release"].fillna(table["value_latest"])

    # A handful of archive dates sit on or before the day itself, which a closing
    # value cannot meet. Push them to the next day: conservative, never leaky.
    earliest = table["observation_date"] + pd.Timedelta(days=_MIN_LAG_DAYS)
    clamped = table["release_date"] < earliest
    table.loc[clamped, "release_date"] = earliest[clamped]

    table["lag_days"] = (table["release_date"] - table["observation_date"]).dt.days

    columns = [
        "observation_date",
        "release_date",
        "value_first_release",
        "value_latest",
        "lag_days",
        "release_date_source",
    ]
    table = table[columns].sort_values("observation_date").reset_index(drop=True)

    stats = {
        "archive_start": str(first_release["release_date"].min().date()),
        "first_covered_observation": str(table.loc[covered, "observation_date"].min().date()),
        "n_alfred": int(covered.sum()),
        "n_fallback": int((~covered).sum()),
        "n_dropped_archive_gaps": int(gaps.sum()),
        "backfill_dates": [str(d.date()) for d in sorted(batches)],
        "lag_median_days": float(lag.median()),
        "lag_p90_days": float(lag.quantile(0.9)),
        "lag_max_days": int(lag.max()),
        "fallback_lag_days": fallback_days,
        "n_clamped_to_next_day": int(clamped.sum()),
    }
    return table, stats


def summarize(table: pd.DataFrame, stats: dict[str, Any]) -> None:
    """Print coverage, release-lag and revision checks."""
    weekly = table.set_index("observation_date")["value_first_release"].resample("W-FRI").last()
    revised = (table["value_first_release"] - table["value_latest"]).abs() > 1e-9

    first, last = table.observation_date.min().date(), table.observation_date.max().date()
    print(f"\n  daily observations : {len(table):,}")
    print(f"  span               : {first} -> {last}")
    print(f"  weeks (W-FRI)      : {weekly.notna().sum()} of {len(weekly)} have a value")
    print(f"  ALFRED archive from: {stats['archive_start']}")
    print(
        f"  release date known : {stats['n_alfred']:,} rows "
        f"(observations from {stats['first_covered_observation']})"
    )
    print(
        f"  fallback rule      : {stats['n_fallback']:,} rows, "
        f"observation_date + {stats['fallback_lag_days']} days"
    )
    print(
        f"  release lag (days) : median {stats['lag_median_days']:.0f}, "
        f"p90 {stats['lag_p90_days']:.0f}, max {stats['lag_max_days']}"
    )
    if stats["backfill_dates"]:
        batches = ", ".join(stats["backfill_dates"])
        print(f"  backfill batches   : {batches} (excluded from lag stats)")
    print(
        f"  clamped to t+1     : {stats['n_clamped_to_next_day']} rows "
        "released on/before their own date"
    )
    print(
        f"  archive gaps       : {stats['n_dropped_archive_gaps']} rows dropped "
        "(no first release inside the archive window)"
    )
    print(f"  revised values     : {int(revised.sum())} rows differ from the latest vintage")


def release_date_source(series_id: str) -> pd.Series | None:
    """How each row of a fetched FRED series got its release date, by observation date.

    ``"alfred"`` (first release measured by ALFRED) or ``"fallback"`` (observation date plus
    the 90th-percentile measured lag), read from the raw table that
    ``data/raw/<series_id>/manifest.json`` names. None for a series without such a table.
    """
    manifest = DATA_DIR / "raw" / series_id / "manifest.json"
    if not manifest.exists():
        return None
    files = json.loads(manifest.read_text(encoding="utf-8")).get("files") or [None]
    if not isinstance(files[0], dict) or not str(files[0].get("path", "")).endswith(".csv"):
        return None
    path = REPO_ROOT / files[0]["path"]
    columns = ["observation_date", "release_date_source"]
    if not set(columns) <= set(pd.read_csv(path, nrows=0).columns):
        return None
    raw = pd.read_csv(path, usecols=columns, parse_dates=["observation_date"])
    return raw.set_index("observation_date")["release_date_source"]


def write_manifest(
    series: FredSeries, out_dir: Path, out_path: Path, stats: dict[str, Any]
) -> None:
    """Record source, series ID and pull date next to the raw file."""
    path = out_path.resolve()
    if path.is_relative_to(REPO_ROOT):
        path = path.relative_to(REPO_ROOT)
    manifest = {
        "pull_date": date.today().isoformat(),
        "files": [
            {
                "path": path.as_posix(),
                "source": series.source,
                "series_id": series.fred_id,
                "url": f"https://fred.stlouisfed.org/series/{series.fred_id}",
                "units": series.units,
                "frequency": "daily (trading days)",
                "release_dates": (
                    "ALFRED output_type=4 realtime_start; fallback rule before the archive"
                ),
                **stats,
            }
        ],
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def fetch_main(series: FredSeries) -> None:
    """Command line for ``fetch_<id>.py``: write the raw CSV plus manifest."""
    parser = argparse.ArgumentParser(
        description=f"Fetch FRED {series.fred_id} with first-release dates."
    )
    parser.add_argument(
        "--refresh", action="store_true", help="Re-download even if the file exists."
    )
    parser.add_argument(
        "--out-dir", type=Path, default=series.raw_dir, help="Where to write the CSV."
    )
    args = parser.parse_args()
    out_path = args.out_dir / series.raw_filename

    if out_path.exists() and not args.refresh:
        print(f"Already present at {out_path}. Pass --refresh to re-download.")
        return

    api_key = get_api_key()
    print(f"Fetching {series.fred_id} from FRED (latest vintage + first releases)...")
    latest = fetch_latest(api_key, series.fred_id)
    first_release = fetch_first_release(api_key, series.fred_id)
    table, stats = build_table(latest, first_release)

    args.out_dir.mkdir(parents=True, exist_ok=True)
    table.to_csv(out_path, index=False, date_format="%Y-%m-%d")
    write_manifest(series, args.out_dir, out_path, stats)
    summarize(table, stats)
    print(f"\nWrote {len(table):,} rows to {out_path}")


def prepare_main(series: FredSeries, *, positive: bool = True) -> None:
    """Body of ``prepare_<id>.py``: keep the first-release value and write the contract table.

    For a price series (``positive=True``), a first-release value of zero or less
    is a placeholder FRED later replaced (e.g. EIA diesel on 2022-02-22, Henry Hub
    on nine days in 2020). ALFRED does not say when the real value appeared, so
    the row is dropped and the weekly as-of rule carries the previous value forward.
    """
    raw = pd.read_csv(
        series.raw_dir / series.raw_filename, parse_dates=["observation_date", "release_date"]
    )
    frame = raw.rename(columns={"value_first_release": "value"}).assign(series_id=series.series_id)
    if series.introduced:
        frame["release_date"] = frame["release_date"].clip(lower=pd.Timestamp(series.introduced))
    if positive:
        placeholder = frame["value"] <= 0
        if placeholder.any():
            dates = ", ".join(str(d.date()) for d in frame.loc[placeholder, "observation_date"])
            print(f"Dropped {int(placeholder.sum())} non-positive first releases: {dates}")
            frame = frame[~placeholder]
    out = write_clean(frame, series.clean_path, positive=positive)
    print(
        f"Wrote {len(out)} rows to {series.clean_path}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )
