"""US PPI deep sea freight (FRED PCU483111483111): download from FRED/ALFRED.

Writes the initial-release and current-vintage JSON snapshots to ``data/raw/freight_ppi/`` plus
``manifest.json`` (see :mod:`undercurrent.data.alfred`). Cleaning is ``prepare_freight_ppi.py``.
Needs ``FRED_API_KEY`` in ``.env``.

Usage
-----
::

    python -m undercurrent.data.freight_ppi.fetch_freight_ppi
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES_ID = "freight_ppi"


def main() -> dict:
    cfg = common.load_config()["series"][SERIES_ID]
    entry = alfred.fetch_raw(SERIES_ID, cfg)
    common.log_fetch(entry)
    return entry


if __name__ == "__main__":
    print(main())
