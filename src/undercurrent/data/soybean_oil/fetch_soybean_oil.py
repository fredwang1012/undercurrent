"""Download the CARD (Iowa State) biodiesel sheet into ``data/raw/soybean_oil/``.

The CARD "Historical Biofuel Operating Margins: Biodiesel" chart loads its data from one CSV,
``hist_bd_gm.csv``. Its ``SoybeanOil_Price`` column (cents/lb) is the same weekly USDA AMS Iowa
crude soybean oil midpoint as the chart's "Download Historical Data" button, so this replaces
the hand download. CARD's terms for automated download are not yet confirmed (README, questions
for H3L); the file stays in the gitignored ``data/raw/``.

Usage
-----
::

    python -m undercurrent.data.soybean_oil.fetch_soybean_oil
"""

from __future__ import annotations

from undercurrent.data import common

SERIES_ID = "soybean_oil"
URL = "https://www.card.iastate.edu/tools/operating-margins/biodiesel/data/hist_bd_gm.csv"
TAG = "hist_bd_gm"


def main() -> None:
    """Download the sheet and save it as a dated snapshot."""
    response = common.get_with_retry(URL)
    response.raise_for_status()
    path = common.snapshot(
        SERIES_ID, response.content, "csv", source_url=URL, series_ids=[SERIES_ID], tag=TAG
    )
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
