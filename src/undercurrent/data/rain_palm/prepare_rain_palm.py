"""NASA POWER palm-belt rainfall: latest raw JSON -> ``data/clean/rain_palm.parquet`` (offline).

Usage
-----
::

    python -m undercurrent.data.rain_palm.prepare_rain_palm
"""

from __future__ import annotations

import json

from undercurrent.data import common
from undercurrent.data.rain_palm import fetch_rain_palm

SERIES_ID = "rain_palm"


def main() -> list[dict]:
    raw = json.loads(common.latest_snapshot(SERIES_ID, ".json").read_text(encoding="utf-8"))
    table = fetch_rain_palm.weekly(fetch_rain_palm.daily_from_raw(raw), SERIES_ID)
    return [common.write_clean(table, SERIES_ID, positive=False)]


if __name__ == "__main__":
    print(main())
