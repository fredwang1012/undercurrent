"""Shared plumbing for weekly cash prices from the USDA Grain Transportation Report (GTR).

GTR Table 2 (``GTRTable2A_B.xlsx``, sheet ``Data``) lists, every week since 2004-02-06, the
origin and export-position cash prices ($/bushel) of five grain routes: corn IL and NE to the
Gulf, soybeans IA to the Gulf, hard red winter wheat KS to the Gulf, and hard red spring wheat
ND to Portland. Each week is a block of rows whose first row carries the date (usually a
Friday, a Thursday in holiday weeks). Cash prices have no contract rolls.

Release date: AMS publishes the GTR every Thursday with the prices of the Friday before, so
``release_date = observation_date + 7 days`` is conservative (no vintage archive is kept).

Entry errors: a few weeks show a one-week spike in the cash price that the futures price in
the same file (sheet ``Futures``, weekly from 2005-09) does not show, and that reverses the next
week. :func:`drop_basis_spikes` removes a week when its basis (cash minus futures) is more than
``SPIKE`` from the basis of both neighbouring weeks while those two agree within ``CALM``, and the
cash price is more than ``SPIKE`` from the mean of its two neighbours (so a stale or wrong
futures price does not remove a good cash week). Weeks
with no futures price (before 2005-09, or gaps) are kept unchecked.

Terms: USDA AMS data are US federal content (normally public domain); the AMS policy page was
not verified.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import pandas as pd

from undercurrent.data import common

URL = "https://www.ams.usda.gov/sites/default/files/media/GTRTable2A_B.xlsx"
TAG = "gtr_table2"
SHEET = "Data"
FUTURES_SHEET = "Futures"
RELEASE_LAG = pd.Timedelta(days=7)
SPIKE = 1.00  # $/bushel: basis jump that marks a one-week spike
CALM = 0.50  # $/bushel: the two neighbouring weeks must agree this closely


def fetch(series_id: str) -> Path:
    """Download Table 2 into ``data/raw/<series_id>/`` as a dated snapshot."""
    response = common.get_with_retry(URL, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()
    return common.snapshot(
        series_id, response.content, "xlsx", source_url=URL, series_ids=[series_id], tag=TAG
    )


def _workbook(path: Path):
    from openpyxl import load_workbook

    return load_workbook(path, read_only=True, data_only=True)


def futures(path: Path, column: str) -> pd.Series:
    """Weekly futures price from the ``Futures`` sheet, by its header (e.g. ``"Chic Sybn"``)."""
    rows = list(_workbook(path)[FUTURES_SHEET].iter_rows(values_only=True))
    header = next(r for r in rows if r and column in r)
    j = header.index(column)
    data = [
        (pd.Timestamp(r[0]), pd.to_numeric(r[j], errors="coerce"))
        for r in rows
        if r and isinstance(r[0], dt.datetime) and len(r) > j
    ]
    out = pd.DataFrame(data, columns=["date", "price"]).dropna()
    return out.drop_duplicates("date", keep="last").set_index("date")["price"]


def drop_basis_spikes(table: pd.DataFrame, fut: pd.Series) -> tuple[pd.DataFrame, list]:
    """Drop one-week basis spikes; return the table and the dropped observation dates."""
    cash = table.set_index("observation_date")["value"]
    basis = (cash - fut).dropna()
    cash = cash.reindex(basis.index)
    before, after = basis.shift(1), basis.shift(-1)
    spike = (
        ((basis - before).abs() > SPIKE)
        & ((basis - after).abs() > SPIKE)
        & ((before - after).abs() <= CALM)
        # the cash price itself must stand out, so a stale or wrong futures price is not blamed
        & ((cash - (cash.shift(1) + cash.shift(-1)) / 2).abs() > SPIKE)
    )
    dropped = list(basis.index[spike])
    return table[~table["observation_date"].isin(dropped)].reset_index(drop=True), dropped


def parse(path: Path, series_id: str, commodity: str, origin: str) -> pd.DataFrame:
    """The weekly origin price of one route as the contract table.

    ``commodity`` is the sheet's commodity label (``"Soybean"``, ``"HRW"``, ...) and ``origin``
    the start of the route label (``"IA"``, ``"KS"``, ...); the separator in the route label
    is an en dash in later rows, so only its start is matched.
    """
    sheet = _workbook(path)[SHEET]
    rows, week = [], None
    for cells in sheet.iter_rows(min_row=3, max_col=4, values_only=True):
        date, name, route, price = (list(cells) + [None] * 4)[:4]
        if isinstance(date, dt.datetime):
            week = pd.Timestamp(date)
        if week is None or name is None or route is None:
            continue
        if str(name).strip() == commodity and str(route).strip().startswith(origin):
            rows.append((week, pd.to_numeric(price, errors="coerce")))
    table = pd.DataFrame(rows, columns=["observation_date", "value"]).dropna(subset=["value"])
    if table.empty:
        raise ValueError(f"no {commodity} {origin} rows in {path}; sheet layout changed?")
    if table["observation_date"].duplicated().any():
        raise ValueError(f"{commodity} {origin}: a week appears twice in {path}")
    table.insert(0, "series_id", series_id)
    table["release_date"] = table["observation_date"] + RELEASE_LAG
    return table.reset_index(drop=True)


def latest(series_id: str) -> Path:
    """The newest downloaded Table 2 snapshot for ``series_id``."""
    return common.latest_snapshot(series_id, f"_{TAG}.xlsx")
