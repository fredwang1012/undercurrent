"""Fetch daily U.S. Gulf Coast diesel spot prices from FRED, with first-release dates.

Series: ``DDFUELUSGULF`` -- Ultra-Low-Sulfur No. 2 Diesel Fuel Prices: U.S. Gulf
Coast, USD per gallon, daily from 2006-06, sourced by FRED from the U.S. Energy
Information Administration. Driver for soybean oil: biodiesel made from soybean
oil competes with petroleum diesel.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`. ALFRED covers observations from
2011-04; like Brent, EIA publishes in weekly batches (median lag about 6 days).

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.diesel_gulf.fetch_diesel_gulf
    python -m undercurrent.data.diesel_gulf.fetch_diesel_gulf --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="diesel_gulf",
    fred_id="DDFUELUSGULF",
    source="FRED / ALFRED (EIA)",
    units="USD per gallon",
)


def main() -> None:
    """Fetch Gulf Coast diesel from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
