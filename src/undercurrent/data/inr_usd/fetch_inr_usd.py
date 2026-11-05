"""Fetch the daily Indian rupee / US dollar rate from FRED, with first-release dates.

Series: ``DEXINUS``. Indian Rupees to One U.S. Dollar, noon buying rates in New York,
daily, from the Federal Reserve H.10 release. Driver for palm and soybean oil: India is
the largest vegetable oil importer, and a weaker rupee makes imports dearer there.

Release dates, first-release values and the pre-archive fallback rule are
described in :mod:`undercurrent.data.fred`. ALFRED covers observations from
2014-03; earlier rows use the fallback rule.

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.inr_usd.fetch_inr_usd
    python -m undercurrent.data.inr_usd.fetch_inr_usd --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="inr_usd",
    fred_id="DEXINUS",
    source="FRED / ALFRED (Federal Reserve H.10)",
    units="INR per USD",
)


def main() -> None:
    """Fetch the Indian rupee / US dollar rate from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
