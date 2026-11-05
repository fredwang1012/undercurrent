"""Convert the GTR Table 2 snapshot into the wheat contract table.

Value: the Kansas hard red winter wheat cash price (origin of the KS to Gulf route), $/bushel.
Release date: observation date + 7 days (the GTR comes out the Thursday after the Friday it
prices; see :mod:`undercurrent.data.gtr`). One-week basis spikes against the Kansas City wheat
futures in the same file are dropped as entry errors.

Usage
-----
::

    python -m undercurrent.data.wheat.fetch_wheat
    python -m undercurrent.data.wheat.prepare_wheat
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data import gtr
from undercurrent.data.schema import write_clean
from undercurrent.data.wheat.fetch_wheat import SERIES_ID
from undercurrent.paths import DATA_DIR

OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"
COMMODITY = "HRW"
ORIGIN = "KS"
FUTURES = "KC Wht"


def load(path=None) -> tuple[pd.DataFrame, list]:
    """The contract table from a Table 2 file (default: the newest snapshot), spikes dropped."""
    path = path or gtr.latest(SERIES_ID)
    table = gtr.parse(path, SERIES_ID, COMMODITY, ORIGIN)
    return gtr.drop_basis_spikes(table, gtr.futures(path, FUTURES))


def main() -> None:
    """Write ``data/clean/wheat.parquet``."""
    table, dropped = load()
    out = write_clean(table, OUT_PATH)
    print(f"Dropped {len(dropped)} one-week basis spikes: {[d.date() for d in dropped]}")
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
