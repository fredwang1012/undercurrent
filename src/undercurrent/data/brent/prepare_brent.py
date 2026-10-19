"""Convert the FRED Brent pull into the data contract.

Reads ``data/raw/brent/fred_dcoilbrenteu.csv`` (written by ``brent/fetch_brent.py``)
and keeps the first-release value with its release date.

Usage
-----
::

    python -m undercurrent.data.brent.prepare_brent
"""

from __future__ import annotations

from undercurrent.data.brent.fetch_brent import SERIES
from undercurrent.data.fred import prepare_main


def main() -> None:
    """Write ``data/clean/brent.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
