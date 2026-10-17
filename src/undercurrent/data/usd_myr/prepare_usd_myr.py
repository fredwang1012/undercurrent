"""USD/MYR: BNM 17:00 middle rate (data.gov.my) and FRED DEXMAUS -> ``data/clean/``.

Writes ``usdmyr_bnm`` (the driver used in the grid) and ``usdmyr_dexmaus`` (cross-check).

Usage
-----
::

    python -m undercurrent.data.usd_myr.prepare_usd_myr
"""

from __future__ import annotations

from undercurrent.data import alfred, common
from undercurrent.data.usd_myr import fetch_usd_myr

BNM_SPOT_DATES = ["2010-03-05", "2015-06-12", "2020-03-20", "2022-07-15", "2025-06-13"]


def main() -> list[dict]:
    cfg = common.load_config()["series"]
    results = []
    table, entry = fetch_usd_myr.fetch_datagovmy("usdmyr_bnm", cfg["usdmyr_bnm"])
    entry["spot_check"] = fetch_usd_myr.spot_check(table, BNM_SPOT_DATES)
    common.log_fetch(entry)
    results.append(common.write_clean(table, "usdmyr_bnm"))
    table, entry = alfred.fetch_series("usdmyr_dexmaus", cfg["usdmyr_dexmaus"])
    common.log_fetch(entry)
    results.append(common.write_clean(table, "usdmyr_dexmaus"))
    return results


if __name__ == "__main__":
    print(main())
