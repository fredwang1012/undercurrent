"""Convert the FRED Canadian dollar / US dollar rate pull into the data contract.

Reads ``data/raw/cad_usd/fred_dexcaus.csv`` (written by ``cad_usd/fetch_cad_usd.py``)
and keeps the first-release value with its release date. Units: CAD per USD.

Usage
-----
::

    python -m undercurrent.data.cad_usd.prepare_cad_usd
"""

from __future__ import annotations

from undercurrent.data.cad_usd.fetch_cad_usd import SERIES
from undercurrent.data.fred import prepare_main


def main() -> None:
    """Write ``data/clean/cad_usd.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
