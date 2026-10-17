"""Fetch and prepare every driver series for the driver study.

Raw responses go to ``data/raw/<source>/<date>.*``; contract tables to
``data/clean/<series_id>.parquet``; one JSON line per fetch to ``data/clean/fetch_log.jsonl``.
Re-running is idempotent: a table is rewritten only when its content changed, and the
summary says which ones did. Needs ``FRED_API_KEY`` and ``MARS_API_KEY`` in ``.env``.

Usage
-----
::

    python -m undercurrent.data.fetch_all
    python -m undercurrent.data.fetch_all --only usd_myr ulsd_nyh
"""

from __future__ import annotations

import argparse

import pandas as pd

from undercurrent.data.iowa_soy import prepare_iowa_soy
from undercurrent.data.palm_oil import prepare_palm_mpob
from undercurrent.data.ulsd_nyh import prepare_ulsd_nyh
from undercurrent.data.usd_myr import prepare_usd_myr

PREPARE = {
    "palm_mpob": prepare_palm_mpob,
    "usd_myr": prepare_usd_myr,
    "ulsd_nyh": prepare_ulsd_nyh,
    "iowa_soy": prepare_iowa_soy,
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--only", nargs="+", choices=list(PREPARE), default=None)
    args = parser.parse_args()
    results = []
    for name in args.only or PREPARE:
        print(f"fetching {name} ...", flush=True)
        results.extend(PREPARE[name].main())
    print(pd.DataFrame(results)[["series_id", "rows", "changed"]].to_string(index=False))


if __name__ == "__main__":
    main()
