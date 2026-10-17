"""Convert the FRED ``DDFUELNYH`` pull into the data contract.

Reads ``data/raw/ulsd_nyh_fred/fred_ddfuelnyh.csv``
(written by ``fetch_ulsd_nyh_fred.py``) and keeps the first-release value with its release date.

Usage
-----
::

    python -m undercurrent.data.ulsd_nyh_fred.prepare_ulsd_nyh_fred
"""

from __future__ import annotations

from undercurrent.data.fred import prepare_main
from undercurrent.data.ulsd_nyh_fred.fetch_ulsd_nyh_fred import SERIES


def main() -> None:
    """Write ``data/clean/ulsd_nyh_fred.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
