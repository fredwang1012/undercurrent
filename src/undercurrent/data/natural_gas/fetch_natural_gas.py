"""Fetch daily Henry Hub natural gas spot prices from FRED, with first-release dates.

Series: ``DHHNGSP`` -- Henry Hub Natural Gas Spot Price, USD per million BTU,
daily from 1997, sourced by FRED from the U.S. Energy Information
Administration. Driver for soybean oil: energy and nitrogen fertilizer cost.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`. ALFRED covers observations only
from 2014-12; earlier rows use the fallback rule. EIA publishes in weekly
batches (median lag about 6 days).

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.natural_gas.fetch_natural_gas
    python -m undercurrent.data.natural_gas.fetch_natural_gas --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="natural_gas",
    fred_id="DHHNGSP",
    source="FRED / ALFRED (EIA)",
    units="USD per million BTU",
)


def main() -> None:
    """Fetch Henry Hub natural gas from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
