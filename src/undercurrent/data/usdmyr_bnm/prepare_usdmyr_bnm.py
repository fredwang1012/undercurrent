"""BNM 17:00 USD/MYR middle rate: latest raw parquet -> ``data/clean/usdmyr_bnm.parquet``.

Offline. Reads ``data/raw/usdmyr_bnm/`` written by ``fetch_usdmyr_bnm.py``.

Usage
-----
::

    python -m undercurrent.data.usdmyr_bnm.prepare_usdmyr_bnm
"""

from __future__ import annotations

from undercurrent.data import common
from undercurrent.data.usdmyr_bnm import fetch_usdmyr_bnm

SERIES_ID = "usdmyr_bnm"


def main() -> list[dict]:
    cfg = common.load_config()["series"][SERIES_ID]
    raw = common.latest_snapshot(SERIES_ID, ".parquet").read_bytes()
    table = fetch_usdmyr_bnm.parse_datagovmy(raw, SERIES_ID, int(cfg["release_lag_days"]))
    return [common.write_clean(table, SERIES_ID)]


if __name__ == "__main__":
    print(main())
