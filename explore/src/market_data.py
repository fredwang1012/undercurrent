"""Requires a licensed data source; do not run as is.

Daily closes of related markets (Yahoo Finance) for the unrestricted forecast run.

Protocol: README, "Unrestricted forecast: any data, any model". Same source and release rule
as ``futures_data.py`` (a close is public at the end of its trading day); internal exploration
only. Writes ``explore/data/raw/markets/<id>.csv`` and one long table
``explore/data/clean/markets.parquet``.

Usage (from the repository root)::

    python explore/src/market_data.py
"""

from __future__ import annotations

import time

import pandas as pd
from futures_data import DATA_DIR, fetch

# repo id -> Yahoo ticker
MARKETS = {
    "wti_fut": "CL=F",
    "brent_fut": "BZ=F",
    "gasoline_fut": "RB=F",
    "natural_gas_fut": "NG=F",
    "corn_fut": "ZC=F",
    "wheat_fut": "ZW=F",
    "sugar_fut": "SB=F",
    "gold_fut": "GC=F",
    "copper_fut": "HG=F",
    "sp500": "^GSPC",
    "vix": "^VIX",
    "dollar_index": "DX-Y.NYB",
    "myr_per_usd": "MYR=X",
    "brl_per_usd": "BRL=X",
    "idr_per_usd": "IDR=X",
    "cny_per_usd": "CNY=X",
}


def main() -> None:
    raw_dir = DATA_DIR / "raw" / "markets"
    raw_dir.mkdir(parents=True, exist_ok=True)
    frames = []
    for series_id, ticker in MARKETS.items():
        raw = fetch(ticker)
        raw.to_csv(raw_dir / f"{series_id}.csv", index=False)
        clean = raw.dropna().drop_duplicates("date", keep="last")
        clean = clean[clean["close"] > 0]
        frames.append(
            pd.DataFrame(
                {
                    "series_id": series_id,
                    "observation_date": clean["date"],
                    "value": clean["close"].astype(float),
                    "release_date": clean["date"],
                }
            )
        )
        print(
            f"{series_id:16s} {ticker:9s} {len(clean)} rows "
            f"{clean.date.min().date()} -> {clean.date.max().date()}"
        )
        time.sleep(1)
    pd.concat(frames, ignore_index=True).to_parquet(
        DATA_DIR / "clean" / "markets.parquet", index=False
    )


if __name__ == "__main__":
    main()
