"""Fetch the daily Brazilian real / US dollar rate from FRED, with first-release dates.

Series: ``DEXBZUS`` -- Brazilian Reals to One U.S. Dollar, noon buying rates in
New York, daily, from the Federal Reserve H.10 release. Driver for soybean oil:
Brazil is the largest soybean exporter, and a weaker real encourages Brazilian
sales, which weighs on soybean prices.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`. ALFRED covers observations from
2014-03; earlier rows use the fallback rule.

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.brl_usd.fetch_brl_usd
    python -m undercurrent.data.brl_usd.fetch_brl_usd --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="brl_usd",
    fred_id="DEXBZUS",
    source="FRED / ALFRED (Federal Reserve H.10)",
    units="BRL per USD",
)


def main() -> None:
    """Fetch the real / dollar rate from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
