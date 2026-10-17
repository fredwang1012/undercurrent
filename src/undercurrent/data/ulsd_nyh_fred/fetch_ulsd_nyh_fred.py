"""Fetch FRED ``DDFUELNYH`` with first-release dates.

New York Harbor ultra-low-sulfur No. 2 diesel spot price, daily from 2006-06, sourced by
FRED from the EIA. Diesel leg of the POGO spread (palm oil vs gas oil).

Release dates, first-release values and the pre-archive fallback rule are described in
:mod:`undercurrent.data.fred` (shared with the team's FRED series).

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.ulsd_nyh_fred.fetch_ulsd_nyh_fred
    python -m undercurrent.data.ulsd_nyh_fred.fetch_ulsd_nyh_fred --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="ulsd_nyh_fred",
    fred_id="DDFUELNYH",
    source="FRED / ALFRED (EIA)",
    units="USD per gallon",
)


def main() -> None:
    """Fetch DDFUELNYH from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
