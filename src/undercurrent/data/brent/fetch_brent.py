"""Fetch daily Brent crude spot prices from FRED, with first-release dates.

Series: ``DCOILBRENTEU`` -- Crude Oil Prices: Brent - Europe, USD per barrel,
daily, sourced by FRED from the U.S. Energy Information Administration.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`.

Note: EIA publishes its spot prices in weekly batches, so the true lag is often
several days, not the "next day" a daily series suggests. The measured lag is
printed on every run.

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.brent.fetch_brent
    python -m undercurrent.data.brent.fetch_brent --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="brent",
    fred_id="DCOILBRENTEU",
    source="FRED / ALFRED (EIA)",
    units="USD per barrel",
)


def main() -> None:
    """Fetch Brent from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
