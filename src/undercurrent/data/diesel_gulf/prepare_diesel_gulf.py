"""Convert the FRED Gulf Coast diesel pull into the data contract.

Reads ``data/raw/diesel_gulf/fred_ddfuelusgulf.csv`` (written by
``diesel_gulf/fetch_diesel_gulf.py``) and keeps the first-release value with its
release date.

Usage
-----
::

    python -m undercurrent.data.diesel_gulf.prepare_diesel_gulf
"""

from __future__ import annotations

from undercurrent.data.diesel_gulf.fetch_diesel_gulf import SERIES
from undercurrent.data.fred import prepare_main


def main() -> None:
    """Write ``data/clean/diesel_gulf.parquet``."""
    prepare_main(SERIES)


if __name__ == "__main__":
    main()
