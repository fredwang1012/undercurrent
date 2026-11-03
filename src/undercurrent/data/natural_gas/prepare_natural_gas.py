"""Convert the FRED Henry Hub natural gas pull into the data contract.

Reads ``data/raw/natural_gas/fred_dhhngsp.csv`` (written by
``natural_gas/fetch_natural_gas.py``) and keeps the first-release value with its
release date.

Usage
-----
::

    python -m undercurrent.data.natural_gas.prepare_natural_gas
"""

from __future__ import annotations

from undercurrent.data.fred import prepare_main
from undercurrent.data.natural_gas.fetch_natural_gas import SERIES


def main() -> None:
    """Write ``data/clean/natural_gas.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
