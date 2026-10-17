"""Fetch FRED ``DEXMAUS`` with first-release dates.

Malaysian ringgit per US dollar, noon buying rates in New York, daily, Federal Reserve
H.10 release. Cross-check for the BNM 17:00 rate (``usdmyr_bnm``); not a model covariate.

Release dates, first-release values and the pre-archive fallback rule are described in
:mod:`undercurrent.data.fred` (shared with the team's FRED series).

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.usdmyr_dexmaus.fetch_usdmyr_dexmaus
    python -m undercurrent.data.usdmyr_dexmaus.fetch_usdmyr_dexmaus --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="usdmyr_dexmaus",
    fred_id="DEXMAUS",
    source="FRED / ALFRED (Federal Reserve H.10)",
    units="MYR per USD",
)


def main() -> None:
    """Fetch DEXMAUS from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
