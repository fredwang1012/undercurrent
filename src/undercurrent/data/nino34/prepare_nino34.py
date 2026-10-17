"""NOAA CPC weekly Nino 3.4 anomaly: latest raw text -> ``data/clean/nino34.parquet`` (offline).

Usage
-----
::

    python -m undercurrent.data.nino34.prepare_nino34
"""

from __future__ import annotations

from undercurrent.data import common
from undercurrent.data.nino34 import fetch_nino34

SERIES_ID = "nino34"


def main() -> list[dict]:
    text = common.latest_snapshot(SERIES_ID, ".txt").read_text(encoding="utf-8")
    table = fetch_nino34.parse(text, SERIES_ID)
    return [common.write_clean(table, SERIES_ID, positive=False)]


if __name__ == "__main__":
    print(main())
