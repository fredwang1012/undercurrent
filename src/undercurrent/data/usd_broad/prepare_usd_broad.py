"""Convert the FRED broad dollar index pull into the data contract.

Reads ``data/raw/usd_broad/fred_dtwexbgs.csv`` (written by
``usd_broad/fetch_usd_broad.py``) and keeps the first-release value with its
release date.

Usage
-----
::

    python -m undercurrent.data.usd_broad.prepare_usd_broad
"""

from __future__ import annotations

from undercurrent.data.fred import prepare_main
from undercurrent.data.usd_broad.fetch_usd_broad import SERIES


def main() -> None:
    """Write ``data/clean/usd_broad.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
