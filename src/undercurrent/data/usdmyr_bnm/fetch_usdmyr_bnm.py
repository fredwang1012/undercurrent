"""BNM USD/MYR: download the data.gov.my republication into ``data/raw/usdmyr_bnm/``.

Saves the parquet snapshot, then spot-checks a few dates against the live BNM OpenAPI and
logs the result. Parsing is :func:`parse_datagovmy`, used by ``prepare_usdmyr_bnm.py``.

The data.gov.my parquet is wide (one row per ``date`` x ``rate_type``); ``USD`` is MYR per
1 USD. We keep the 17:00 middle rate. The posting time of the republication is not
documented, so ``release_date = observation_date + 1 day``.

Usage
-----
::

    python -m undercurrent.data.usdmyr_bnm.fetch_usdmyr_bnm
"""

from __future__ import annotations

import io

import pandas as pd

from undercurrent.data import common

BNM_API = "https://api.bnm.gov.my/public/exchange-rate/USD/date/{date}"
BNM_HEADERS = {"Accept": "application/vnd.BNM.API.v1+json"}
BNM_SPOT_DATES = ["2010-03-05", "2015-06-12", "2020-03-20", "2022-07-15", "2025-06-13"]


def parse_datagovmy(raw: bytes, series_id: str, lag_days: int = 1) -> pd.DataFrame:
    """Turn the data.gov.my parquet into the long schema (USD middle rate)."""
    wide = pd.read_parquet(io.BytesIO(raw))
    mid = wide[wide["rate_type"] == "middle"].dropna(subset=["USD"])
    obs = pd.to_datetime(mid["date"]).astype("datetime64[ns]")
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs.values,
            "value": mid["USD"].astype(float).values,
            "release_date": (obs + pd.Timedelta(days=lag_days)).values,
            "release_rule": f"observation_date_plus_{lag_days}d",
        }
    )


def spot_check(table: pd.DataFrame, dates: list[str]) -> list[dict]:
    """Compare stored 17:00 middle rates with the live BNM OpenAPI on given dates."""
    stored = table.set_index("observation_date")["value"]
    out = []
    for date in dates:
        response = common.get_with_retry(
            BNM_API.format(date=date),
            params={"session": "1700", "quote": "rm"},
            headers=BNM_HEADERS,
        )
        live = None
        if response.status_code == 200:
            live = response.json()["data"]["rate"]["middle_rate"]
        out.append({"date": date, "stored": stored.get(pd.Timestamp(date)), "live": live})
    return out


def main() -> dict:
    """Download, snapshot and spot-check the 17:00 file; log and return the entry."""
    series_id = "usdmyr_bnm"
    cfg = common.load_config()["series"][series_id]
    response = common.get_with_retry(cfg["source_url"])
    response.raise_for_status()
    common.snapshot(
        series_id,
        response.content,
        "parquet",
        source_url=cfg["source_url"],
        series_ids=[series_id],
    )
    table = parse_datagovmy(response.content, series_id, int(cfg["release_lag_days"]))
    entry = {
        "series_id": series_id,
        "source_url": cfg["source_url"],
        "terms_url": cfg["terms_url"],
        "last_modified": response.headers.get("last-modified"),
        "rows": len(table),
        "spot_check": spot_check(table, BNM_SPOT_DATES),
    }
    common.log_fetch(entry)
    return entry


if __name__ == "__main__":
    print(main())
