"""Convert the FRED ``PSOILUSDM`` pull into the data contract.

Reads ``data/raw/soyoil_imf/fred_psoilusdm.csv``
(written by ``fetch_soyoil_imf.py``) and keeps the first-release value with its release date.

Usage
-----
::

    python -m undercurrent.data.soyoil_imf.prepare_soyoil_imf
"""

from __future__ import annotations

from undercurrent.data.fred import prepare_main
from undercurrent.data.soyoil_imf.fetch_soyoil_imf import SERIES


def main() -> None:
    """Write ``data/clean/soyoil_imf.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
