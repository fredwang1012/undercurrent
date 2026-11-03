"""Convert the FRED Brazilian real / US dollar pull into the data contract.

Reads ``data/raw/brl_usd/fred_dexbzus.csv`` (written by ``brl_usd/fetch_brl_usd.py``)
and keeps the first-release value with its release date. Units: BRL per USD.

Usage
-----
::

    python -m undercurrent.data.brl_usd.prepare_brl_usd
"""

from __future__ import annotations

from undercurrent.data.brl_usd.fetch_brl_usd import SERIES
from undercurrent.data.fred import prepare_main


def main() -> None:
    """Write ``data/clean/brl_usd.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
