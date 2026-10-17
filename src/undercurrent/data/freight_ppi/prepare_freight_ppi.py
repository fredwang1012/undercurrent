"""US PPI deep sea freight (FRED PCU483111483111): raw snapshots to clean (offline).

Writes ``data/clean/freight_ppi.parquet`` from the snapshots in ``data/raw/freight_ppi/``
(``fetch_freight_ppi.py``). First releases from ALFRED (see :mod:`undercurrent.data.alfred`);
periods published before the vintage archive starts get the conservative fallback lag
in ``configs/drivers.yaml``.

Usage
-----
::

    python -m undercurrent.data.freight_ppi.prepare_freight_ppi
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES_ID = "freight_ppi"


def main() -> list[dict]:
    cfg = common.load_config()["series"][SERIES_ID]
    table, _ = alfred.prepare_from_raw(SERIES_ID, cfg)
    return [common.write_clean(table, SERIES_ID)]


if __name__ == "__main__":
    print(main())
