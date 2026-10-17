"""FRED DEXMAUS first releases (ALFRED) -> ``data/clean/usdmyr_dexmaus.parquet``.

Cross-check for ``usdmyr_bnm``. Release dates come from ALFRED (see
:mod:`undercurrent.data.alfred`).

Usage
-----
::

    python -m undercurrent.data.usdmyr_dexmaus.prepare_usdmyr_dexmaus
"""

from __future__ import annotations

from undercurrent.data import alfred, common


def main() -> list[dict]:
    cfg = common.load_config()["series"]["usdmyr_dexmaus"]
    table, entry = alfred.fetch_series("usdmyr_dexmaus", cfg)
    common.log_fetch(entry)
    return [common.write_clean(table, "usdmyr_dexmaus")]


if __name__ == "__main__":
    print(main())
