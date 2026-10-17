"""NY Harbor ULSD diesel (FRED DDFUELNYH): download from FRED/ALFRED.

Writes the initial-release and current-vintage JSON snapshots to ``data/raw/ulsd_nyh_fred/`` plus
``manifest.json`` (see :mod:`undercurrent.data.alfred`). Cleaning is ``prepare_ulsd_nyh_fred.py``.
Needs ``FRED_API_KEY`` in ``.env``.

Usage
-----
::

    python -m undercurrent.data.ulsd_nyh_fred.fetch_ulsd_nyh_fred
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES_ID = "ulsd_nyh_fred"


def main() -> dict:
    cfg = common.load_config()["series"][SERIES_ID]
    entry = alfred.fetch_raw(SERIES_ID, cfg)
    common.log_fetch(entry)
    return entry


if __name__ == "__main__":
    print(main())
