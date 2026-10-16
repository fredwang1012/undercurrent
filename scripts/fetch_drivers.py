"""Fetch, snapshot and normalise every driver and target series.

Raw responses go to ``data/raw/<source>/<date>.*``; normalised long tables to
``data/interim/<series_id>.parquet``; one JSON line per series to
``data/interim/fetch_log.jsonl``. Re-running is idempotent: a table is rewritten only when
its content changed, and the summary says which ones did.

Usage
-----
::

    python scripts/fetch_drivers.py --all
    python scripts/fetch_drivers.py --only usdmyr_bnm brent_fred
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone

import pandas as pd

from undercurrent.drivers import ams_mars, bnm, esmis, fred_alfred, mpob, store

FRED_SERIES = ["usdmyr_dexmaus", "brent_fred", "ulsd_nyh_fred"]
ALL = ["palm_mpob", "usdmyr_bnm", *FRED_SERIES, "soy_iowa_esmis", "soy_iowa_ams3511"]
BNM_SPOT_DATES = ["2010-03-05", "2015-06-12", "2020-03-20", "2022-07-15", "2025-06-13"]


def fetch_one(name: str, cfg: dict) -> list[dict]:
    """Fetch one configured source and write its clean table(s)."""
    if name == "palm_mpob":
        table, entry = mpob.fetch(name, cfg, datetime.now(tz=timezone.utc).year)
    elif name == "usdmyr_bnm":
        table, entry = bnm.fetch_datagovmy(name, cfg)
        entry["spot_check"] = bnm.spot_check(table, BNM_SPOT_DATES)
    elif name in FRED_SERIES:
        table, entry = fred_alfred.fetch_series(name, cfg)
    elif name == "soy_iowa_esmis":
        table, entry = esmis.fetch()
        store.log_fetch(entry)
        results = []
        for series_id, part in table.groupby("series_id"):
            part = part.drop_duplicates(["series_id", "observation_date"], keep="last")
            results.append(store.write_clean(part, series_id))
        return results
    elif name == "soy_iowa_ams3511":
        table, entry = ams_mars.fetch()
        store.log_fetch(entry)
        return [
            store.write_clean(part.drop(columns="n_rows"), series_id)
            for series_id, part in table.groupby("series_id")
        ]
    else:
        raise ValueError(name)
    store.log_fetch(entry)
    return [store.write_clean(table, name)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--only", nargs="+", default=None)
    args = parser.parse_args()
    names = ALL if args.all or not args.only else args.only
    cfg = store.load_config()["series"]
    results = []
    for name in names:
        print(f"fetching {name} ...", flush=True)
        results.extend(fetch_one(name, cfg[name]))
    print(pd.DataFrame(results)[["series_id", "rows", "changed"]].to_string(index=False))


if __name__ == "__main__":
    main()
