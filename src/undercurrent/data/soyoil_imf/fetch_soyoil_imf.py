"""Fetch FRED ``PSOILUSDM`` with first-release dates.

IMF global price of soybean oil, monthly, USD per tonne (vintages from 2015-11).
Exploratory substitute driver for palm oil.

Release dates, first-release values and the pre-archive fallback rule are described in
:mod:`undercurrent.data.fred` (shared with the team's FRED series).

**Prerequisite:** ``FRED_API_KEY`` in the repo-root ``.env``.

Usage
-----
::

    python -m undercurrent.data.soyoil_imf.fetch_soyoil_imf
    python -m undercurrent.data.soyoil_imf.fetch_soyoil_imf --refresh
"""

from __future__ import annotations

from undercurrent.data.fred import FredSeries, fetch_main

SERIES = FredSeries(
    series_id="soyoil_imf",
    fred_id="PSOILUSDM",
    source="FRED / ALFRED (IMF)",
    units="USD per tonne",
)


def main() -> None:
    """Fetch PSOILUSDM from FRED and write the raw CSV plus manifest."""
    fetch_main(SERIES)


if __name__ == "__main__":
    main()
