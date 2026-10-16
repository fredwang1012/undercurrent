"""Convert the FRED Brent pull into the data contract.

Reads ``data/raw/brent/fred_dcoilbrenteu.csv`` (written by ``brent/fetch_brent.py``)
and keeps the first-release value with its release date.

Usage
-----
::

    python -m undercurrent.data.brent.prepare_brent
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data.schema import write_interim
from undercurrent.paths import DATA_DIR

SERIES_ID = "brent"
RAW_PATH = DATA_DIR / "raw" / "brent" / "fred_dcoilbrenteu.csv"
OUT_PATH = DATA_DIR / "interim" / f"{SERIES_ID}.parquet"


def main() -> None:
    """Write ``data/interim/brent.parquet``."""
    raw = pd.read_csv(RAW_PATH, parse_dates=["observation_date", "release_date"])
    frame = raw.rename(columns={"value_first_release": "value"}).assign(series_id=SERIES_ID)
    out = write_interim(frame, OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
