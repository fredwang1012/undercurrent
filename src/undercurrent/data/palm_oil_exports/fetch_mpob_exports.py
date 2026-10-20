"""Cache MPOB monthly Malaysian palm oil export volumes.

The Malaysian Palm Oil Board publishes one table per year, "Monthly Export of
Oil Palm Products", at ``web_report1.php?val={year}34``.  The export menu skips
2022 and 2023, but those report URLs still return a full twelve months.

Each product occupies two rows: tonnes, then value in RM million.  This script
keeps the tonne rows for three products:

- ``CPO``: crude palm oil
- ``PPO``: processed palm oil
- ``PALM OIL``: their sum, the export driver

Blank cells are unpublished months, not zeros.  The page has no release-date
archive.  This script stores the published tonnes only; ``prepare_palm_oil_exports``
assigns the release-date rule and writes the data contract.

Usage
-----
::

    python -m undercurrent.data.palm_oil_exports.fetch_mpob_exports
    python -m undercurrent.data.palm_oil_exports.fetch_mpob_exports --refresh
    python -m undercurrent.data.palm_oil_exports.fetch_mpob_exports --start-year 2014
"""

from __future__ import annotations

import re

import pandas as pd
import requests

from undercurrent.data.mpob import run_cli, table_rows
from undercurrent.paths import DATA_DIR

DEFAULT_CACHE_DIR = DATA_DIR / "raw" / "palm_oil_exports"
CACHE_FILENAME = "palm_oil_exports_monthly.parquet"

MPOB_REPORT_URL = "https://bepi.mpob.gov.my/stat/web_report1.php"
MPOB_REFERER = "https://bepi.mpob.gov.my/"

#: First year with published tonne figures.  Earlier report URLs exist, but every cell is blank.
EARLIEST_YEAR = 1998

#: Report code appended to the year.  ``202234`` is the 2022 export table.
_EXPORT_REPORT_CODE = "34"

#: Tonne rows to keep.  Palm oil is the driver; crude and processed are its parts.
_PRODUCT_COLUMNS = {
    "CPO": "cpo_tonnes",
    "PPO": "ppo_tonnes",
    "PALM OIL": "palm_oil_tonnes",
}

_MONTH_NUMBER = {
    "JAN": 1,
    "FEB": 2,
    "MAR": 3,
    "APR": 4,
    "MAY": 5,
    "JUN": 6,
    "JUNE": 6,
    "JUL": 7,
    "JULY": 7,
    "AUG": 8,
    "SEP": 9,
    "SEPT": 9,
    "OCT": 10,
    "NOV": 11,
    "DEC": 12,
}

_TONNES_PATTERN = re.compile(r"^\d{1,3}(?:,\d{3})*$")

_REQUEST_TIMEOUT_SECONDS = 90


def fetch_year_html(year: int, session: requests.Session) -> str:
    """Return the raw HTML of one year's monthly export table.

    Parameters
    ----------
    year : int
        Calendar year to request.
    session : requests.Session
        Session reused across years so the connection is kept alive.

    Returns
    -------
    str
        The response body.

    Raises
    ------
    requests.HTTPError
        If the request fails.
    """
    response = session.get(
        MPOB_REPORT_URL,
        params={"val": f"{year}{_EXPORT_REPORT_CODE}"},
        headers={"User-Agent": "Mozilla/5.0", "Referer": MPOB_REFERER},
        timeout=_REQUEST_TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    return response.text


def _parse_tonnes(cell: str) -> float | None:
    """Return a tonne count, or ``None`` for a blank unpublished month."""
    text = cell.strip()
    if not _TONNES_PATTERN.match(text):
        return None
    return float(text.replace(",", ""))


def parse_year(html: str, year: int) -> pd.DataFrame:
    """Read crude, processed, and total palm oil tonnes from one year's table.

    Parameters
    ----------
    html : str
        Page body from :func:`fetch_year_html`.
    year : int
        The year the page describes, used to build month timestamps.

    Returns
    -------
    pd.DataFrame
        Columns ``date``, ``cpo_tonnes``, ``ppo_tonnes``, and ``palm_oil_tonnes``.
        Empty when the page has no palm oil row.
    """
    rows = table_rows(html)
    header_index = next(
        (i for i, cells in enumerate(rows) if cells and cells[0].upper() == "PRODUCT"),
        None,
    )
    columns = ["date", *_PRODUCT_COLUMNS.values()]
    if header_index is None:
        return pd.DataFrame(columns=columns)

    month_columns = {
        index: _MONTH_NUMBER[cell.upper()]
        for index, cell in enumerate(rows[header_index])
        if cell.upper() in _MONTH_NUMBER
    }
    by_month: dict[int, dict[str, float]] = {}
    for cells in rows[header_index + 1 :]:
        column = _PRODUCT_COLUMNS.get(cells[0].upper())
        if column is None or len(cells) < 2 or cells[1].lower() != "tonnes":
            continue
        for index, month in month_columns.items():
            if index >= len(cells):
                continue
            tonnes = _parse_tonnes(cells[index])
            if tonnes is None:
                continue
            by_month.setdefault(month, {})[column] = tonnes

    records = [
        {"date": pd.Timestamp(year, month, 1), **values}
        for month, values in sorted(by_month.items())
        if "palm_oil_tonnes" in values
    ]
    frame = pd.DataFrame(records)
    if frame.empty:
        return pd.DataFrame(columns=columns)
    return frame.sort_values("date").reset_index(drop=True)


def summarize(frame: pd.DataFrame) -> None:
    """Print coverage, the 2022–2023 check, and whether palm oil equals its parts."""
    months = frame["date"].dt.to_period("M")
    expected = pd.period_range(months.min(), months.max(), freq="M")
    missing = expected.difference(pd.PeriodIndex(months))

    print(f"\n  monthly observations : {len(frame):,}")
    print(f"  span                 : {frame.date.min().date()} -> {frame.date.max().date()}")
    print(f"  missing months       : {len(missing)}")
    if len(missing):
        print(f"    {', '.join(str(period) for period in missing[:12])}")

    for year in (2022, 2023):
        count = int((frame.date.dt.year == year).sum())
        print(f"  {year}                 : {count} months")

    both = frame.dropna(subset=["cpo_tonnes", "ppo_tonnes", "palm_oil_tonnes"])
    gap = (both["cpo_tonnes"] + both["ppo_tonnes"] - both["palm_oil_tonnes"]).abs()
    print(f"  palm oil != cpo + ppo : {int((gap > 1).sum())} months")


def main() -> None:
    """Fetch the MPOB export history and write it to the parquet cache."""
    run_cli(
        description="Cache MPOB monthly Malaysian palm oil exports.",
        label="MPOB monthly palm oil exports",
        earliest_year=EARLIEST_YEAR,
        cache_dir=DEFAULT_CACHE_DIR,
        cache_filename=CACHE_FILENAME,
        summarize=summarize,
        manifest={
            "series_id": "Monthly Export of Oil Palm Products, PALM OIL tonnes",
            "url": MPOB_REPORT_URL,
            "request": "GET val=<year>34, one request per year",
            "units": "tonnes",
            "release_dates": (
                "not published; prepare_palm_oil_exports assumes the 15th of the next month"
            ),
        },
        fetch_year_html=fetch_year_html,
        parse_year=parse_year,
        describe=lambda f: (
            f"{len(f):>2} months   "
            f"palm oil {f.palm_oil_tonnes.min():,.0f}-{f.palm_oil_tonnes.max():,.0f} t"
        ),
        empty_note="no palm oil row",
        no_data_error="MPOB returned no palm oil export rows for any requested year.",
    )


if __name__ == "__main__":
    main()
