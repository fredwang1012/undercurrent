"""Convert the CARD ethanol sheet's corn price into the data contract.

Raw file: the newest ``data/raw/corn/<date>_hist_eth_gm.csv`` written by ``fetch_corn``. Its
``corn_price`` column is a daily Iowa corn price in $/bushel, one row per business day from
2007-01-05. It is a cash price, not a futures contract, so there are no contract rolls.

Release date: CARD does not name the source of the price and keeps no vintages, so the release
date follows a conservative rule, ``observation_date + 7 days`` (as for nino34 and rain_palm).
CARD posts updates about weekly: on 2026-11-05 the newest row was 2026-10-30. Past values may
have been revised without a trace, which this rule cannot catch.

Usage
-----
::

    python -m undercurrent.data.corn.fetch_corn
    python -m undercurrent.data.corn.prepare_corn
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data import common
from undercurrent.data.corn.fetch_corn import SERIES_ID, TAG
from undercurrent.data.schema import write_clean
from undercurrent.paths import DATA_DIR

OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"
PRICE_COLUMN = "corn_price"
RELEASE_LAG = pd.Timedelta(days=7)


def load_card(path=None) -> pd.DataFrame:
    """Read the CARD ethanol sheet and return the corn price as the contract table."""
    path = path or common.latest_snapshot(SERIES_ID, f"_{TAG}.csv")
    raw = pd.read_csv(path)
    observed = pd.to_datetime(raw["date"], format="%m/%d/%Y")
    return pd.DataFrame(
        {
            "series_id": SERIES_ID,
            "observation_date": observed,
            "value": raw[PRICE_COLUMN],
            "release_date": observed + RELEASE_LAG,
        }
    ).dropna(subset=["value"])


def main() -> None:
    """Write ``data/clean/corn.parquet``."""
    out = write_clean(load_card(), OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
