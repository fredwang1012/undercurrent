"""BNM 17:00 USD/MYR middle rate (data.gov.my) -> ``data/clean/usdmyr_bnm.parquet``.

The driver used in the grid. Also spot-checks a few dates against the live BNM OpenAPI.

Usage
-----
::

    python -m undercurrent.data.usdmyr_bnm.prepare_usdmyr_bnm
"""

from __future__ import annotations

from undercurrent.data import common
from undercurrent.data.usdmyr_bnm import fetch_usdmyr_bnm

BNM_SPOT_DATES = ["2010-03-05", "2015-06-12", "2020-03-20", "2022-07-15", "2025-06-13"]


def main() -> list[dict]:
    cfg = common.load_config()["series"]["usdmyr_bnm"]
    table, entry = fetch_usdmyr_bnm.fetch_datagovmy("usdmyr_bnm", cfg)
    entry["spot_check"] = fetch_usdmyr_bnm.spot_check(table, BNM_SPOT_DATES)
    common.log_fetch(entry)
    return [common.write_clean(table, "usdmyr_bnm")]


if __name__ == "__main__":
    print(main())
