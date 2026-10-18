"""Convert the NASA POWER rainfall pull into the data contract (weekly mean, mm/day).

Usage
-----
::

    python -m undercurrent.data.rain_palm.prepare_rain_palm
"""

from __future__ import annotations

import json

from undercurrent.data import common
from undercurrent.data.rain_palm.fetch_rain_palm import SERIES_ID, daily_from_raw, weekly
from undercurrent.data.schema import write_clean
from undercurrent.paths import DATA_DIR

OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"


def main() -> None:
    """Write ``data/clean/rain_palm.parquet``."""
    raw = json.loads(common.latest_snapshot(SERIES_ID, ".json").read_text(encoding="utf-8"))
    out = write_clean(weekly(daily_from_raw(raw)), OUT_PATH, positive=False)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
