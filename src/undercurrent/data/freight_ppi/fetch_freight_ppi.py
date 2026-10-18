"""Fetch FRED ``PCU483111483111`` with first-release dates.

US producer price index for deep sea freight transportation, monthly, BLS. Exploratory
freight driver; a weak proxy for the tanker freight that moves palm and soy oil.

Release dates, first-release values and the pre-archive fallback rule are described in
:mod:`undercurrent.data.fred` (shared with the team's FRED series).

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.freight_ppi.fetch_freight_ppi
    python -m undercurrent.data.freight_ppi.fetch_freight_ppi --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="freight_ppi",
    fred_id="PCU483111483111",
    source="FRED / ALFRED (BLS)",
    units="index",
)


def main() -> None:
    """Fetch PCU483111483111 from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
