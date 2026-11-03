"""Convert the FRED Indian rupee / US dollar rate pull into the data contract.

Reads ``data/raw/inr_usd/fred_dexinus.csv`` (written by ``inr_usd/fetch_inr_usd.py``)
and keeps the first-release value with its release date. Units: INR per USD.

Usage
-----
::

    python -m undercurrent.data.inr_usd.prepare_inr_usd
"""

from __future__ import annotations

from undercurrent.data.fred import prepare_main
from undercurrent.data.inr_usd.fetch_inr_usd import SERIES


def main() -> None:
    """Write ``data/clean/inr_usd.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
