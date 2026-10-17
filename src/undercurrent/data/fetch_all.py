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
import subprocess
import sys

import pandas as pd

from undercurrent.data.climate import prepare_climate
from undercurrent.data.freight_ppi import prepare_freight_ppi
from undercurrent.data.iowa_soy import prepare_iowa_soy
from undercurrent.data.soyoil_imf import prepare_soyoil_imf
from undercurrent.data.ulsd_nyh import prepare_ulsd_nyh
from undercurrent.data.usd_myr import prepare_usd_myr

#: Dennis's series (own CLI): run as modules, fetch then prepare.
MODULE_SERIES = {
    "palm_oil": ["fetch_palm_oil", "prepare_palm_oil"],
    "brent": ["fetch_brent", "prepare_brent"],
}
PREPARE = {
    "usd_myr": prepare_usd_myr,
    "ulsd_nyh": prepare_ulsd_nyh,
    "iowa_soy": prepare_iowa_soy,
    "climate": prepare_climate,
    "freight_ppi": prepare_freight_ppi,
    "soyoil_imf": prepare_soyoil_imf,
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--only", nargs="+", choices=[*MODULE_SERIES, *PREPARE], default=None)
    args = parser.parse_args()
    results = []
    for name in args.only or [*MODULE_SERIES, *PREPARE]:
        print(f"fetching {name} ...", flush=True)
        if name in MODULE_SERIES:
            for module in MODULE_SERIES[name]:
                subprocess.run(
                    [sys.executable, "-m", f"undercurrent.data.{name}.{module}"], check=True
                )
        else:
            results.extend(PREPARE[name].main())
    if results:
        print(pd.DataFrame(results)[["series_id", "rows", "changed"]].to_string(index=False))


if __name__ == "__main__":
    main()
