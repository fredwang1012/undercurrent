"""IMF soybean oil price (FRED PSOILUSDM), monthly: download from FRED/ALFRED.

Writes the initial-release and current-vintage JSON snapshots to ``data/raw/soyoil_imf/`` plus
``manifest.json`` (see :mod:`undercurrent.data.alfred`). Cleaning is ``prepare_soyoil_imf.py``.
Needs ``FRED_API_KEY`` in ``.env``.

Usage
-----
::

    python -m undercurrent.data.soyoil_imf.fetch_soyoil_imf
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES_ID = "soyoil_imf"


def main() -> dict:
    cfg = common.load_config()["series"][SERIES_ID]
    entry = alfred.fetch_raw(SERIES_ID, cfg)
    common.log_fetch(entry)
    return entry


if __name__ == "__main__":
    print(main())
