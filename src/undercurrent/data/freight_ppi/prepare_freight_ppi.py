"""Convert the FRED ``PCU483111483111`` pull into the data contract.

Reads ``data/raw/freight_ppi/fred_pcu483111483111.csv``
(written by ``fetch_freight_ppi.py``) and keeps the first-release value with its release date.

Usage
-----
::

    python -m undercurrent.data.freight_ppi.prepare_freight_ppi
"""

from __future__ import annotations

from undercurrent.data.fred import prepare_main
from undercurrent.data.freight_ppi.fetch_freight_ppi import SERIES


def main() -> None:
    """Write ``data/clean/freight_ppi.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
