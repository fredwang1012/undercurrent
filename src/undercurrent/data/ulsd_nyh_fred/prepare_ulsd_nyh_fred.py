"""NY Harbor ULSD diesel (FRED DDFUELNYH): raw snapshots to clean (offline).

Writes ``data/clean/ulsd_nyh_fred.parquet`` from the snapshots in ``data/raw/ulsd_nyh_fred/``
(``fetch_ulsd_nyh_fred.py``). First releases from ALFRED (see :mod:`undercurrent.data.alfred`);
periods published before the vintage archive starts get the conservative fallback lag
in ``configs/drivers.yaml``.

Usage
-----
::

    python -m undercurrent.data.ulsd_nyh_fred.prepare_ulsd_nyh_fred
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES_ID = "ulsd_nyh_fred"


def main() -> list[dict]:
    cfg = common.load_config()["series"][SERIES_ID]
    table, _ = alfred.prepare_from_raw(SERIES_ID, cfg)
    return [common.write_clean(table, SERIES_ID)]


if __name__ == "__main__":
    print(main())
