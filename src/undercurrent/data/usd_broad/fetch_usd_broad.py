"""Fetch the daily nominal broad U.S. dollar index from FRED, with first-release dates.

Series: ``DTWEXBGS`` -- Nominal Broad U.S. Dollar Index (goods and services),
index January 2006 = 100, daily, from the Federal Reserve H.10 release. Driver
for soybean oil: a stronger dollar weighs on every commodity priced in USD.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`. The first ALFRED vintage is
2019-02-04: the Federal Reserve introduced this goods-and-services index in
2019 and back-calculated it to 2006. Values before 2019 were therefore not
public in this form at the time; they carry fallback release dates. Results
from origins before 2019 that use this driver see a reconstructed index and
should say so.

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
)


def main() -> None:
    """Fetch the broad dollar index from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
