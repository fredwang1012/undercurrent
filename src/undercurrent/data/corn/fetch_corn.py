"""Download the CARD (Iowa State) ethanol sheet into ``data/raw/corn/``.

The CARD "Historical Operating Margins: Ethanol" chart loads its data from one CSV,
``hist_eth_gm.csv``. Its ``corn_price`` column ($/bushel) is a daily Iowa corn price from
2007-01-05. CARD's page does not name the source of that price, and CARD's terms for automated
download are not yet confirmed (the same open question as the soybean oil target, which comes
from CARD's biodiesel sheet); the file stays in the gitignored ``data/raw/``.

Usage
-----
::

    python -m undercurrent.data.corn.fetch_corn
"""

from __future__ import annotations

from undercurrent.data import common

SERIES_ID = "corn"
URL = "https://www.card.iastate.edu/tools/operating-margins/ethanol/data/hist_eth_gm.csv"
TAG = "hist_eth_gm"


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
