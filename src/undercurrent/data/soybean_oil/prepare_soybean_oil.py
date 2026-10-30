"""Convert the CARD soybean oil file into the data contract.

Raw file: the newest ``data/raw/soybean_oil/<date>_hist_bd_gm.csv`` written by
``fetch_soybean_oil``, or else ``data/raw/soybean_oil/soybean_oil.csv`` downloaded by
hand from the CARD (Iowa State) biodiesel profitability page. Their soybean oil
column (``SoybeanOil_Price`` or ``Soybean Oil_Price (cents/lb)``, cents/lb) is
the midpoint of the USDA AMS Iowa crude soybean oil range from the National
Weekly Ag Energy Round-Up (checked against the 2026-09-18 and 2026-09-25
reports: 69.98 and 67.955 match exactly).

Release date: USDA publishes that report on the date in the ``Date`` column
(usually Friday, Thursday in holiday weeks), so ``release_date =
observation_date``. CARD republishes it later, but the value was public from
USDA on that day. The October 2013 shutdown shows up as missing weeks, not as
backfilled values; the 2025 shutdown weeks were published on schedule.

Usage
-----
::

    python -m undercurrent.data.soybean_oil.fetch_soybean_oil
    python -m undercurrent.data.soybean_oil.prepare_soybean_oil
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data import common
from undercurrent.data.schema import write_clean
from undercurrent.paths import DATA_DIR

SERIES_ID = "soybean_oil"
RAW_PATH = DATA_DIR / "raw" / "soybean_oil" / "soybean_oil.csv"
OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"

#: Soybean oil column in the fetched CSV and in the chart's hand download.
PRICE_COLUMNS = ("SoybeanOil_Price", "Soybean Oil_Price (cents/lb)")


def raw_path():
    """The newest fetched snapshot, or the hand-downloaded file if none was fetched."""
    try:
        return common.latest_snapshot(SERIES_ID, "_hist_bd_gm.csv")
    except FileNotFoundError:
        return RAW_PATH


def load_card(path=None) -> pd.DataFrame:
    """Read the CARD sheet, skipping any preamble, and return the contract table."""
    path = path or raw_path()
    with open(path, encoding="utf-8") as fh:
        header_line = next(i for i, line in enumerate(fh) if line.startswith("Date,"))
    raw = pd.read_csv(path, skiprows=header_line)
    column = next(c for c in PRICE_COLUMNS if c in raw.columns)

    observed = pd.to_datetime(raw["Date"], format="%m/%d/%Y")
    return pd.DataFrame(
        {
            "series_id": SERIES_ID,
            "observation_date": observed,
            "value": raw[column],
            "release_date": observed,
        }
    ).dropna(subset=["value"])


def main() -> None:
    """Write ``data/clean/soybean_oil.parquet``."""
    out = write_clean(load_card(), OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
