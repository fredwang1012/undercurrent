"""Fetch the daily Chinese yuan / US dollar rate from FRED, with first-release dates.

Series: ``DEXCHUS`` -- Chinese Yuan Renminbi to One U.S. Dollar, noon buying
rates in New York, daily, from the Federal Reserve H.10 release. Driver for
soybean oil: China is the largest soybean importer. The yuan is a managed
rate, so weekly moves are small.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`. ALFRED covers observations from
2014-03; earlier rows use the fallback rule.

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.cny_usd.fetch_cny_usd
    python -m undercurrent.data.cny_usd.fetch_cny_usd --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="cny_usd",
    fred_id="DEXCHUS",
    source="FRED / ALFRED (Federal Reserve H.10)",
    units="CNY per USD",
)


def main() -> None:
    """Fetch the yuan / dollar rate from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
