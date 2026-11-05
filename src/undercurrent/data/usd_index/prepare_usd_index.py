"""Build ``usd_index``: one real-time dollar index from 1995 to today (no download).

Two Federal Reserve broad dollar indexes cover different periods. ``usd_goods``
(``DTWEXB``, goods only) was published at the time and ends 2019-12-31.
``usd_broad`` (``DTWEXBGS``, goods and services) launched 2019-02-04 and was
back-calculated to 2006, so its clean table releases every earlier row that day.
The two are chain-linked at ``switch``:

- Rows before ``switch``: ``usd_goods`` values and release dates, untouched.
- Rows from ``switch`` on: ``usd_broad`` values times ``k``, with ``usd_broad``
  release dates.
- ``k = goods / broad`` on the last observation date at or before ``switch`` where
  both have a value.

Rescaling the goods history by ``k`` instead would leak: ``k`` comes from ``usd_broad``
values that are public only from 2019-02-04, so every earlier row would inherit that
information. Scaling the later rows is safe because they need ``k`` and are released
no earlier than both rows that built it.

Run after ``prepare_usd_goods`` and ``prepare_usd_broad``.

Usage
-----
::

    python -m undercurrent.data.usd_index.prepare_usd_index
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data.fred import release_date_source as fred_release_date_source
from undercurrent.data.schema import read_clean, write_clean
from undercurrent.paths import DATA_DIR

SERIES_ID = "usd_index"
INPUTS = ("usd_goods", "usd_broad")
OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"
SWITCH = "2019-02-04"


def build_usd_index(goods: pd.DataFrame, broad: pd.DataFrame, switch: str = SWITCH) -> pd.DataFrame:
    """Chain-link ``goods`` before ``switch`` with ``broad`` (scaled by k) from it on."""
    columns = ["observation_date", "value", "release_date"]
    goods, broad = (
        frame[columns].astype({"observation_date": "M8[ns]", "release_date": "M8[ns]"})
        for frame in (goods, broad)
    )
    cutoff = pd.Timestamp(switch)
    both = goods.merge(broad, on="observation_date", suffixes=("_goods", "_broad"))
    both = both[both["observation_date"] <= cutoff]
    if both.empty:
        raise ValueError(f"goods and broad share no observation date on or before {switch}")
    anchor = both.sort_values("observation_date").iloc[-1]
    k = anchor["value_goods"] / anchor["value_broad"]
    k_release = max(anchor["release_date_goods"], anchor["release_date_broad"])

    early = goods[goods["observation_date"] < cutoff]
    late = broad[broad["observation_date"] >= cutoff].copy()
    late["value"] = late["value"] * k
    late["release_date"] = late["release_date"].clip(lower=k_release)

    out = pd.concat([early, late], ignore_index=True)
    out.insert(0, "series_id", SERIES_ID)
    return out.sort_values("observation_date").reset_index(drop=True)


def release_date_source(switch: str = SWITCH) -> pd.Series | None:
    """``"alfred"`` or ``"fallback"`` for each row, by observation date, as its input had it.

    Rows before ``switch`` come from ``usd_goods``, the rest from ``usd_broad`` (see
    :func:`undercurrent.data.fred.release_date_source`). None if either input has no raw table.
    """
    goods, broad = (fred_release_date_source(name) for name in INPUTS)
    if goods is None or broad is None:
        return None
    cutoff = pd.Timestamp(switch)
    return pd.concat([goods[goods.index < cutoff], broad[broad.index >= cutoff]])


def main() -> None:
    """Write ``data/clean/usd_index.parquet``."""
    goods, broad = (read_clean(DATA_DIR / "clean" / f"{name}.parquet") for name in INPUTS)
    out = write_clean(build_usd_index(goods, broad), OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
