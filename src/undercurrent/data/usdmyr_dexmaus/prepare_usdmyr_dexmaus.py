"""FRED DEXMAUS (USD/MYR) first releases: raw snapshots to clean (offline).

Writes ``data/clean/usdmyr_dexmaus.parquet`` from the snapshots in ``data/raw/usdmyr_dexmaus/``
(``fetch_usdmyr_dexmaus.py``). First releases from ALFRED (see :mod:`undercurrent.data.alfred`);
periods published before the vintage archive starts get the conservative fallback lag
in ``configs/drivers.yaml``.

Usage
-----
::

    python -m undercurrent.data.usdmyr_dexmaus.prepare_usdmyr_dexmaus
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES_ID = "usdmyr_dexmaus"


def main() -> list[dict]:
    cfg = common.load_config()["series"][SERIES_ID]
    table, _ = alfred.prepare_from_raw(SERIES_ID, cfg)
    return [common.write_clean(table, SERIES_ID)]


if __name__ == "__main__":
    print(main())
