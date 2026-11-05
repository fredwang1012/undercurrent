"""Fetch the daily goods-only broad U.S. dollar index from FRED, with first-release dates.

Series: ``DTWEXB``. Nominal Broad U.S. Dollar Index (Goods Only) (DISCONTINUED), index
January 1997 = 100, daily, observations 1995-01-04 to 2019-12-31. It was published at
the time (first ALFRED vintage 2014-03-18), so no ``introduced`` date is needed. Used
before 2019-02-04 in ``usd_index``; see ``usd_index/prepare_usd_index.py``.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`. ALFRED covers observations from
2014-03; earlier rows use the fallback rule.

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.usd_goods.fetch_usd_goods
    python -m undercurrent.data.usd_goods.fetch_usd_goods --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="usd_goods",
    fred_id="DTWEXB",
    source="FRED / ALFRED (Federal Reserve H.10)",
    units="Index Jan 1997=100",
)


def main() -> None:
    """Fetch the goods-only dollar index from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
