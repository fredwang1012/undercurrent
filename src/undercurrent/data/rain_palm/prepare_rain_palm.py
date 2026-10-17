"""NASA POWER palm-belt rainfall -> ``data/clean/rain_palm.parquet``.

Usage
-----
::

    python -m undercurrent.data.rain_palm.prepare_rain_palm
"""

from __future__ import annotations

from undercurrent.data import common
from undercurrent.data.rain_palm import fetch_rain_palm


def main() -> list[dict]:
    table, entry = fetch_rain_palm.fetch("rain_palm", common.load_config()["series"]["rain_palm"])
    common.log_fetch(entry)
    return [common.write_clean(table, "rain_palm", positive=False)]


if __name__ == "__main__":
    print(main())
