"""US PPI deep sea freight (FRED PCU483111483111), monthly -> ``data/clean/freight_ppi.parquet``.

First releases from ALFRED (see :mod:`undercurrent.data.alfred`); months published before
the vintage archive starts get the conservative fallback lag in ``configs/drivers.yaml``.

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
    table, entry = alfred.fetch_series(SERIES_ID, cfg)
    common.log_fetch(entry)
    return [common.write_clean(table, SERIES_ID)]


if __name__ == "__main__":
    print(main())
