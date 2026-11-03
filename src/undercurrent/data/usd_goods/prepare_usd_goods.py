"""Convert the FRED goods-only broad U.S. dollar index pull into the data contract.

Reads ``data/raw/usd_goods/fred_dtwexb.csv`` (written by ``usd_goods/fetch_usd_goods.py``)
and keeps the first-release value with its release date. Units: Index Jan 1997=100.

Usage
-----
::

    python -m undercurrent.data.usd_goods.prepare_usd_goods
"""

from __future__ import annotations

from undercurrent.data.fred import prepare_main
from undercurrent.data.usd_goods.fetch_usd_goods import SERIES


def main() -> None:
    """Write ``data/clean/usd_goods.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
