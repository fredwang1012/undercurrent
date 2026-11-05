"""Fetch the daily nominal broad U.S. dollar index from FRED, with first-release dates.

Series: ``DTWEXBGS`` -- Nominal Broad U.S. Dollar Index (goods and services),
index January 2006 = 100, daily, from the Federal Reserve H.10 release. Driver
for soybean oil: a stronger dollar weighs on every commodity priced in USD.

Release dates and first-release values are described in
:mod:`undercurrent.data.fred`. The first ALFRED vintage is 2019-02-04: the
Federal Reserve introduced this goods-and-services index then and
back-calculated it to 2006. Those older values did not exist before the launch,
so ``introduced`` releases them all on 2019-02-04, and the index is missing at
earlier forecast origins. For earlier years the goods-only broad index
``DTWEXB`` was published at the time (discontinued at the end of 2019).

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.usd_broad.fetch_usd_broad
    python -m undercurrent.data.usd_broad.fetch_usd_broad --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="usd_broad",
    fred_id="DTWEXBGS",
    source="FRED / ALFRED (Federal Reserve H.10)",
    units="Index Jan 2006=100",
    introduced="2019-02-04",
)


def main() -> None:
    """Fetch the broad dollar index from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
