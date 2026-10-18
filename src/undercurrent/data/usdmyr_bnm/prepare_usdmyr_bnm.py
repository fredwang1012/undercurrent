"""Convert the BNM USD/MYR pull into the data contract.

Reads the newest snapshot in ``data/raw/usdmyr_bnm/`` (written by ``fetch_usdmyr_bnm.py``).

Usage
-----
::

    python -m undercurrent.data.usdmyr_bnm.prepare_usdmyr_bnm
"""

from __future__ import annotations

from undercurrent.data import common
from undercurrent.data.schema import write_clean
from undercurrent.data.usdmyr_bnm.fetch_usdmyr_bnm import SERIES_ID, parse_datagovmy
from undercurrent.paths import DATA_DIR

OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"


def main() -> None:
    """Write ``data/clean/usdmyr_bnm.parquet``."""
    raw = common.latest_snapshot(SERIES_ID, ".parquet").read_bytes()
    out = write_clean(parse_datagovmy(raw), OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
