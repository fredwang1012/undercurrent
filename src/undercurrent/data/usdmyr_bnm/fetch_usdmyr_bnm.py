"""Download the Bank Negara Malaysia USD/MYR rate (data.gov.my) into ``data/raw/usdmyr_bnm/``.

Turns palm oil (MYR per tonne) into USD for ``palm_oil_usd`` and the POGO spread, and is a palm
oil driver candidate in the driver study. The data.gov.my parquet republishes BNM's 17:00
session, wide (one row per ``date`` x ``rate_type``); ``USD`` is MYR per 1 USD and we keep the
``middle`` rate. The republication time is not documented, so
``release_date = observation_date + 1 day``. Licence: CC BY 4.0.

Usage
-----
::

    python -m undercurrent.data.usdmyr_bnm.fetch_usdmyr_bnm
"""

from __future__ import annotations

import io

import pandas as pd

from undercurrent.data import common

SERIES_ID = "usdmyr_bnm"
URL = "https://storage.data.gov.my/finsector/exr/daily_1700.parquet"
RELEASE_LAG_DAYS = 1


def parse_datagovmy(raw: bytes, series_id: str = SERIES_ID) -> pd.DataFrame:
    """Turn the data.gov.my parquet into the contract columns (USD middle rate)."""
    wide = pd.read_parquet(io.BytesIO(raw))
    mid = wide[wide["rate_type"] == "middle"].dropna(subset=["USD"])
    obs = pd.to_datetime(mid["date"]).astype("datetime64[ns]")
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs.values,
            "value": mid["USD"].astype(float).values,
            "release_date": (obs + pd.Timedelta(days=RELEASE_LAG_DAYS)).values,
        }
    )


def main() -> None:
    """Download the 17:00 file and save it as a dated snapshot."""
    response = common.get_with_retry(URL)
    response.raise_for_status()
    path = common.snapshot(
        SERIES_ID, response.content, "parquet", source_url=URL, series_ids=[SERIES_ID]
    )
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
