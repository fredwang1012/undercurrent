"""Convert the FRED Chinese yuan / US dollar pull into the data contract.

Reads ``data/raw/cny_usd/fred_dexchus.csv`` (written by ``cny_usd/fetch_cny_usd.py``)
and keeps the first-release value with its release date. Units: CNY per USD.

Usage
-----
::

    python -m undercurrent.data.cny_usd.prepare_cny_usd
"""

from __future__ import annotations

from undercurrent.data.cny_usd.fetch_cny_usd import SERIES
from undercurrent.data.fred import prepare_main


def main() -> None:
    """Write ``data/clean/cny_usd.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
