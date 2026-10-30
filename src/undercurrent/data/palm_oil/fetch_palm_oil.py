"""Populate the local cache with MPOB daily crude palm oil prices.

The Malaysian Palm Oil Board publishes the official daily CPO price -- the
weighted average of actual reported transactions, "Local Delivered" -- at
https://bepi.mpob.gov.my.  This is a **physical** price: unlike a futures
series such as Yahoo's ``CPO=F`` it has no contracts, no expiry, and therefore
no monthly roll discontinuities.  For reference, first-of-month moves are 1.6x
a normal day in this series versus 5.2x in ``CPO=F``, where 19 of the 20
largest daily moves land on a roll date.

The site serves one full-year table per request from a **POST** form (the
"Malaysia : Local Prices Summary of CPO" selector on ``daily.php``).  A GET
with the same query string returns HTTP 200 with an empty body for historical
years, which reads as "no data" but is not -- history runs back to 2008.

Each year's page is a day-by-month grid: rows are days 01-31, columns are
January-December, cells are prices in MYR per tonne or ``PH`` for a public
holiday.  This script flattens that into a tidy ``(date, myr)`` frame and
writes ``data/raw/palm_oil/mpob_cpo_daily.parquet`` plus a ``manifest.json``.
``palm_oil/prepare_palm_oil.py`` turns it into the data contract.

Data governance (Data Notes, Section 2): the raw MPOB file is never committed
or shared; each group runs this script itself. ``data/raw/`` is gitignored.

Parsing uses ``requests`` + ``BeautifulSoup`` with Python's built-in HTML
parser, both already available in the environment -- deliberately avoiding a
new ``lxml``/``html5lib`` dependency for one scraper.

Re-running is idempotent: an existing cache is read and re-validated unless
``--refresh`` is passed.  Fetching all years takes a couple of minutes.

Usage
-----
::

    python -m undercurrent.data.palm_oil.fetch_palm_oil
    python -m undercurrent.data.palm_oil.fetch_palm_oil --refresh
    python -m undercurrent.data.palm_oil.fetch_palm_oil --start-year 2020
"""

from __future__ import annotations

import calendar
import re

import pandas as pd
import requests

from undercurrent.data.mpob import run_cli, table_rows
from undercurrent.paths import DATA_DIR

DEFAULT_CACHE_DIR = DATA_DIR / "raw" / "palm_oil"
CACHE_FILENAME = "mpob_cpo_daily.parquet"

MPOB_POST_URL = "https://bepi.mpob.gov.my/admin2/price_local_daily_view_cpo_msia.php"
MPOB_REFERER = "https://bepi.mpob.gov.my/admin2/daily.php"

#: Earliest year the "Local Prices Summary of CPO" selector offers.
EARLIEST_YEAR = 2008

_MONTH_NUMBER = {name: number for number, name in enumerate(calendar.month_name) if name}

#: Cells that are present but hold no price (public holiday, no trade, blank).
_NON_PRICE_CELLS = {"", "-", "--", "ph", "n.a.", "na", "nil"}

_PRICE_PATTERN = re.compile(r"^\d{1,2},?\d{0,3}(?:\.\d+)?$")

_REQUEST_TIMEOUT_SECONDS = 90


def fetch_year_html(year: int, session: requests.Session) -> str:
    """Return the raw HTML of one year's CPO price table.

    Parameters
    ----------
    year : int
        Calendar year to request.
    session : requests.Session
        Session reused across years so the connection is kept alive.

    Returns
    -------
    str
        The response body, which may be empty if the server has no data.

    Raises
    ------
    requests.HTTPError
        If the request fails.
    """
    response = session.post(
        MPOB_POST_URL,
        data={"jenis": "1Y", "tahun": str(year), "Submit123": "Submit"},
        headers={"User-Agent": "Mozilla/5.0", "Referer": MPOB_REFERER},
        timeout=_REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    return response.text


def parse_year(html: str, year: int) -> pd.DataFrame:
    """Flatten one year's day-by-month grid into tidy ``(date, myr)`` rows.

    Locates the header row whose first cell is ``Date`` and whose remaining
    cells are month names, then walks the day rows beneath it.

    Parameters
    ----------
    html : str
        Page body from :func:`fetch_year_html`.
    year : int
        The year the page describes, used to build timestamps.

    Returns
    -------
    pd.DataFrame
        Columns ``date`` (datetime64) and ``myr`` (float), sorted ascending.
        Empty when the page carries no data.
    """
    rows = table_rows(html)
    header_index = next(
        (
            i
            for i, cells in enumerate(rows)
            if cells and cells[0].lower() == "date" and _month_columns(cells)
        ),
        None,
    )
    if header_index is None:
        return pd.DataFrame(columns=["date", "myr"])

    month_columns = _month_columns(rows[header_index])
    records: list[dict[str, object]] = []
    for cells in rows[header_index + 1 :]:
        if not cells or not cells[0].isdigit():
            continue
        day = int(cells[0])
        for column, month in month_columns.items():
            if column >= len(cells):
                continue
            price = _parse_price(cells[column])
            if price is None:
                continue
            try:
                records.append({"date": pd.Timestamp(year, month, day), "myr": price})
            except ValueError:
                continue  # e.g. 31 February, printed as a blank row in the grid

    frame = pd.DataFrame(records)
    if frame.empty:
        return pd.DataFrame(columns=["date", "myr"])
    return frame.sort_values("date").reset_index(drop=True)


def _month_columns(header_cells: list[str]) -> dict[int, int]:
    """Map column index to month number for the month-named cells in a header."""
    return {i: _MONTH_NUMBER[cell] for i, cell in enumerate(header_cells) if cell in _MONTH_NUMBER}


def _parse_price(cell: str) -> float | None:
    """Return the price in a grid cell, or ``None`` for holidays and blanks."""
    text = cell.strip()
    if text.lower() in _NON_PRICE_CELLS or not _PRICE_PATTERN.match(text):
        return None
    return float(text.replace(",", ""))


def summarize(frame: pd.DataFrame) -> None:
    """Print coverage and continuity checks for the fetched series."""
    weekly = frame.set_index("date")["myr"].resample("W-FRI").last().dropna()
    expected_fridays = pd.date_range(weekly.index.min(), weekly.index.max(), freq="W-FRI")
    gaps = frame["date"].diff().dt.days.dropna()

    print(f"\n  daily observations : {len(frame):,}")
    print(f"  span               : {frame.date.min().date()} -> {frame.date.max().date()}")
    print(f"  weekly (W-FRI)     : {len(weekly)} of {len(expected_fridays)} expected Fridays")
    print(f"  largest gap        : {int(gaps.max())} days   (gaps > 10 days: {(gaps > 10).sum()})")


def main() -> None:
    """Fetch the MPOB price history and write it to the parquet cache."""
    run_cli(
        description="Cache MPOB daily crude palm oil prices.",
        label="MPOB daily CPO prices",
        earliest_year=EARLIEST_YEAR,
        cache_dir=DEFAULT_CACHE_DIR,
        cache_filename=CACHE_FILENAME,
        summarize=summarize,
        manifest={
            "series_id": "Local Prices Summary of CPO, Malaysia (daily, Local Delivered)",
            "url": MPOB_POST_URL,
            "request": "POST jenis=1Y&tahun=<year>&Submit123=Submit, one request per year",
            "units": "MYR per tonne",
            "release_dates": "not published; MPOB posts each price on the next working day",
        },
        fetch_year_html=fetch_year_html,
        parse_year=parse_year,
        describe=lambda f: f"{len(f):>3} daily prices   MYR {f.myr.min():.0f}-{f.myr.max():.0f}",
        empty_note="no data returned",
        no_data_error="MPOB returned no data for any requested year.",
    )


if __name__ == "__main__":
    main()
