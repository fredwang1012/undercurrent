"""Convert the FRED ``DEXMAUS`` pull into the data contract.

Reads ``data/raw/usdmyr_dexmaus/fred_dexmaus.csv``
(written by ``fetch_usdmyr_dexmaus.py``) and keeps the first-release value with its release date.

Usage
-----
::

    python -m undercurrent.data.usdmyr_dexmaus.prepare_usdmyr_dexmaus
"""

from __future__ import annotations

from undercurrent.data.fred import prepare_main
from undercurrent.data.usdmyr_dexmaus.fetch_usdmyr_dexmaus import SERIES


def main() -> None:
    """Write ``data/clean/usdmyr_dexmaus.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
