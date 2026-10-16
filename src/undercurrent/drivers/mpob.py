"""MPOB daily crude palm oil price (MYR/tonne), adapted from the partner's ``fetch_mpob.py``.

The site serves one full-year table per POST request (a GET returns an empty body for
past years). Each page is a day-by-month grid; ``PH`` cells are public holidays and are
skipped, not treated as zero or missing prices.

Release rule: a price is published on the next MPOB working day, taken as the next date
that carries a price in the series. For the newest row (no successor yet) we use the next
weekday. MPOB raw values must never be committed (copyright notice).
"""

from __future__ import annotations

import calendar
import re

import pandas as pd
import requests
from bs4 import BeautifulSoup

from undercurrent.drivers import store

MPOB_POST_URL = "https://bepi.mpob.gov.my/admin2/price_local_daily_view_cpo_msia.php"
MPOB_REFERER = "https://bepi.mpob.gov.my/admin2/daily.php"
EARLIEST_YEAR = 2008

_MONTH_NUMBER = {name: n for n, name in enumerate(calendar.month_name) if name}
_NON_PRICE_CELLS = {"", "-", "--", "ph", "n.a.", "na", "nil"}
_PRICE_PATTERN = re.compile(r"^\d{1,2},?\d{0,3}(?:\.\d+)?$")


def fetch_year_html(year: int, session: requests.Session) -> str:
    """Return the raw HTML of one year's CPO price table."""
    response = session.post(
        MPOB_POST_URL,
        data={"jenis": "1Y", "tahun": str(year), "Submit123": "Submit"},
        headers={"User-Agent": "Mozilla/5.0", "Referer": MPOB_REFERER},
        timeout=90,
    )
    response.raise_for_status()
    return response.text


def _table_rows(html: str) -> list[list[str]]:
    soup = BeautifulSoup(html, "html.parser")
    rows = []
    for row in soup.find_all("tr"):
        cells = [re.sub(r"\s+", " ", c.get_text()).strip() for c in row.find_all(["td", "th"])]
        if cells:
            rows.append(cells)
    return rows


def _month_columns(header: list[str]) -> dict[int, int]:
    return {i: _MONTH_NUMBER[c] for i, c in enumerate(header) if c in _MONTH_NUMBER}


def _parse_price(cell: str) -> float | None:
    text = cell.strip()
    if text.lower() in _NON_PRICE_CELLS or not _PRICE_PATTERN.match(text):
        return None
    return float(text.replace(",", ""))


def parse_year(html: str, year: int) -> pd.DataFrame:
    """Flatten one year's day-by-month grid into ``(date, myr)`` rows."""
    rows = _table_rows(html)
    header_index = next(
        (i for i, c in enumerate(rows) if c and c[0].lower() == "date" and _month_columns(c)),
        None,
    )
    if header_index is None:
        return pd.DataFrame(columns=["date", "myr"])
    months = _month_columns(rows[header_index])
    records = []
    for cells in rows[header_index + 1 :]:
        if not cells or not cells[0].isdigit():
            continue
        day = int(cells[0])
        for column, month in months.items():
            if column >= len(cells):
                continue
            price = _parse_price(cells[column])
            if price is None:
                continue
            try:
                records.append({"date": pd.Timestamp(year, month, day), "myr": price})
            except ValueError:
                continue  # 31 February etc.
    if not records:
        return pd.DataFrame(columns=["date", "myr"])
    return pd.DataFrame(records).sort_values("date").reset_index(drop=True)


def add_release_dates(prices: pd.DataFrame, series_id: str) -> pd.DataFrame:
    """Attach ``release_date`` = next date with a published price (next weekday for the last)."""
    frame = prices.sort_values("date").reset_index(drop=True)
    obs = pd.to_datetime(frame["date"]).astype("datetime64[ns]")
    release = obs.shift(-1)
    last = obs.iloc[-1]
    release.iloc[-1] = last + pd.offsets.BDay(1)
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs,
            "value": frame["myr"].astype(float),
            "release_date": release,
            "release_rule": "next_mpob_price_date",
        }
    )


def fetch(series_id: str, cfg: dict, end_year: int) -> tuple[pd.DataFrame, dict]:
    """Fetch every year, snapshot each page, and return the long table."""
    frames = []
    failed = []
    with requests.Session() as session:
        for year in range(EARLIEST_YEAR, end_year + 1):
            html = None
            for _attempt in range(3):
                try:
                    html = fetch_year_html(year, session)
                    break
                except requests.RequestException:
                    continue
            if html is None:
                failed.append(year)
                continue
            store.snapshot(f"mpob/{year}", html.encode("utf-8"), "html")
            frame = parse_year(html, year)
            if not frame.empty:
                frames.append(frame)
    if failed:
        raise RuntimeError(f"MPOB years failed after retries: {failed}")
    prices = pd.concat(frames).drop_duplicates("date").sort_values("date")
    table = add_release_dates(prices, series_id)
    entry = {
        "series_id": series_id,
        "source_url": cfg["source_url"],
        "terms_url": cfg["terms_url"],
        "rows": len(table),
        "first": str(table["observation_date"].min().date()),
        "last": str(table["observation_date"].max().date()),
    }
    return table, entry
