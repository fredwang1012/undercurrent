"""Requires a licensed data source; do not run as is.

Daily front-month futures settlements (Yahoo Finance) into the data contract.

Same-day drivers: a futures close is public at the end of its trading day, so
``release_date = observation_date``, the same rule as the USDA Iowa soybean oil
price (published the same Friday). Yahoo's ``=F`` series are the unadjusted
front month, so they jump at contract rolls; deferred contracts are not available
historically from this source.

Writes ``explore/data/raw/<id>/yahoo.csv`` (+ ``manifest.json``) and
``explore/data/clean/<id>.parquet``; registered in ``explore/configs/series.yaml``.

Usage (from the repository root)::

    python explore/src/futures_data.py
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import pandas as pd
import requests

from undercurrent.data.schema import write_clean

EXPLORE_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = EXPLORE_ROOT / "data"

# repo id -> (Yahoo ticker, description, unit)
SERIES = {
    "soybean_oil_fut": ("ZL=F", "CBOT soybean oil futures, front month", "US cents/lb"),
    "soybean_meal_fut": ("ZM=F", "CBOT soybean meal futures, front month", "USD/short ton"),
    "soybeans_fut": ("ZS=F", "CBOT soybean futures, front month", "US cents/bushel"),
    "heating_oil_fut": ("HO=F", "NYMEX NY Harbor ULSD futures, front month", "USD/gallon"),
    "palm_oil_fut": (
        "CPO=F",
        "CME USD Malaysian crude palm oil calendar futures (settles on Bursa FCPO), front",
        "USD/tonne",
    ),
}
URL = "https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"


def fetch(ticker: str) -> pd.DataFrame:
    """Daily closes for one ticker, dated in the exchange's time zone."""
    response = requests.get(
        URL.format(ticker=ticker),
        params={"period1": 946684800, "period2": 4102444800, "interval": "1d"},
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=60,
    )
    response.raise_for_status()
    result = response.json()["chart"]["result"][0]
    tz = result["meta"]["exchangeTimezoneName"]
    days = pd.to_datetime(result["timestamp"], unit="s", utc=True).tz_convert(tz).normalize()
    return pd.DataFrame(
        {
            "date": days.tz_localize(None).astype("datetime64[us]"),
            "close": result["indicators"]["quote"][0]["close"],
        }
    )


def main() -> None:
    for series_id, (ticker, description, unit) in SERIES.items():
        raw = fetch(ticker)
        raw_dir = DATA_DIR / "raw" / series_id
        raw_dir.mkdir(parents=True, exist_ok=True)
        raw.to_csv(raw_dir / "yahoo.csv", index=False)
        manifest = {
            "source": "Yahoo Finance chart API",
            "ticker": ticker,
            "description": description,
            "unit": unit,
            "pulled": date.today().isoformat(),
        }
        (raw_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")

        clean = raw.dropna().drop_duplicates("date", keep="last")
        clean = clean[clean["close"] > 0]
        frame = pd.DataFrame(
            {
                "series_id": series_id,
                "observation_date": clean["date"],
                "value": clean["close"].astype(float),
                "release_date": clean["date"],
            }
        )
        out = write_clean(frame, DATA_DIR / "clean" / f"{series_id}.parquet")
        print(
            f"{series_id:18s} {ticker:5s} {len(out)} rows "
            f"{out.observation_date.min().date()} -> {out.observation_date.max().date()}"
        )


if __name__ == "__main__":
    main()
