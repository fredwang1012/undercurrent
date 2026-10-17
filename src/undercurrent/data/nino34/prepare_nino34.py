"""NOAA CPC weekly Nino 3.4 anomaly -> ``data/clean/nino34.parquet``.

Usage
-----
::

    python -m undercurrent.data.nino34.prepare_nino34
"""

from __future__ import annotations

from undercurrent.data import common
from undercurrent.data.nino34 import fetch_nino34


def main() -> list[dict]:
    table, entry = fetch_nino34.fetch("nino34", common.load_config()["series"]["nino34"])
    common.log_fetch(entry)
    return [common.write_clean(table, "nino34", positive=False)]


if __name__ == "__main__":
    print(main())
