"""FRED DEXMAUS (USD/MYR) first releases: download from FRED/ALFRED.

Writes the initial-release and current-vintage JSON snapshots to ``data/raw/usdmyr_dexmaus/`` plus
``manifest.json`` (see :mod:`undercurrent.data.alfred`). Cleaning is ``prepare_usdmyr_dexmaus.py``.
Needs ``FRED_API_KEY`` in ``.env``.

Usage
-----
::

    python -m undercurrent.data.usdmyr_dexmaus.fetch_usdmyr_dexmaus
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES_ID = "usdmyr_dexmaus"


def main() -> dict:
    cfg = common.load_config()["series"][SERIES_ID]
    entry = alfred.fetch_raw(SERIES_ID, cfg)
    common.log_fetch(entry)
    return entry


if __name__ == "__main__":
    print(main())
