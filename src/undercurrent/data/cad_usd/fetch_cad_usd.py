"""Fetch the daily Canadian dollar / US dollar rate from FRED, with first-release dates.

Series: ``DEXCAUS``. Canadian Dollars to One U.S. Dollar, noon buying rates in New York,
daily, from the Federal Reserve H.10 release. Driver for canola and soybean oil: Canada
is the largest canola exporter, and a weaker Canadian dollar makes its oilseeds cheaper
abroad.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`. ALFRED covers observations from
2014-03; earlier rows use the fallback rule.

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.cad_usd.fetch_cad_usd
    python -m undercurrent.data.cad_usd.fetch_cad_usd --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="cad_usd",
    fred_id="DEXCAUS",
    source="FRED / ALFRED (Federal Reserve H.10)",
    units="CAD per USD",
)


def main() -> None:
    """Fetch the Canadian dollar / US dollar rate from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
