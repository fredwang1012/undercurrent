"""IMF soybean oil price (FRED PSOILUSDM), monthly: raw snapshots to clean (offline).

Writes ``data/clean/soyoil_imf.parquet`` from the snapshots in ``data/raw/soyoil_imf/``
(``fetch_soyoil_imf.py``). First releases from ALFRED (see :mod:`undercurrent.data.alfred`);
periods published before the vintage archive starts get the conservative fallback lag
in ``configs/drivers.yaml``.

Usage
-----
::

    python -m undercurrent.data.soyoil_imf.prepare_soyoil_imf
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES_ID = "soyoil_imf"


def main() -> list[dict]:
    cfg = common.load_config()["series"][SERIES_ID]
    table, _ = alfred.prepare_from_raw(SERIES_ID, cfg)
    return [common.write_clean(table, SERIES_ID)]


if __name__ == "__main__":
    print(main())
