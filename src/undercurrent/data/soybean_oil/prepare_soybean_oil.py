"""Convert the CARD soybean oil file into the data contract.

Raw file: ``data/raw/soybean_oil/soybean_oil.csv``, the CARD (Iowa State)
biodiesel profitability sheet. Its ``Soybean Oil_Price (cents/lb)`` column is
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

    python -m undercurrent.data.soybean_oil.prepare_soybean_oil
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data.schema import write_interim
from undercurrent.paths import DATA_DIR

SERIES_ID = "soybean_oil"
RAW_PATH = DATA_DIR / "raw" / "soybean_oil" / "soybean_oil.csv"
OUT_PATH = DATA_DIR / "interim" / f"{SERIES_ID}.parquet"

PRICE_COLUMN = "Soybean Oil_Price (cents/lb)"


def load_card(path=RAW_PATH) -> pd.DataFrame:
    """Read the CARD sheet, skipping its preamble, and return the contract table."""
    with open(path, encoding="utf-8") as fh:
        header_line = next(i for i, line in enumerate(fh) if line.startswith("Date,"))
    raw = pd.read_csv(path, skiprows=header_line)

    observed = pd.to_datetime(raw["Date"], format="%m/%d/%Y")
    return pd.DataFrame(
        {
            "series_id": SERIES_ID,
            "observation_date": observed,
            "value": raw[PRICE_COLUMN],
            "release_date": observed,
        }
    ).dropna(subset=["value"])


def main() -> None:
    """Write ``data/interim/soybean_oil.parquet``."""
    out = write_interim(load_card(), OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
