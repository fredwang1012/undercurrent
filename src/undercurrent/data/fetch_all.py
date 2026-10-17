"""Fetch and prepare every driver series for the driver study.

Raw responses go to ``data/raw/<id>/<date>[_<tag>].*`` with a ``manifest.json`` per folder;
contract tables to ``data/clean/<series_id>.parquet``; one JSON line per fetch to
``data/raw/fetch_log.jsonl``.
Re-running is idempotent: a table is rewritten only when its content changed, and the
summary says which ones did. Needs ``FRED_API_KEY`` and ``MARS_API_KEY`` in ``.env``.

Usage
-----
::

    python -m undercurrent.data.fetch_all
    python -m undercurrent.data.fetch_all --only usdmyr_bnm ulsd_nyh_fred
"""

from __future__ import annotations

import argparse
import subprocess
import sys

import pandas as pd

from undercurrent.data.freight_ppi import prepare_freight_ppi
from undercurrent.data.iowa_soy import prepare_iowa_soy
from undercurrent.data.nino34 import prepare_nino34
from undercurrent.data.rain_palm import prepare_rain_palm
from undercurrent.data.soyoil_imf import prepare_soyoil_imf
from undercurrent.data.ulsd_nyh_fred import prepare_ulsd_nyh_fred
from undercurrent.data.usdmyr_bnm import prepare_usdmyr_bnm
from undercurrent.data.usdmyr_dexmaus import prepare_usdmyr_dexmaus

#: Dennis's series (own CLI): run as modules, fetch then prepare.
MODULE_SERIES = {
    "palm_oil": ["fetch_palm_oil", "prepare_palm_oil"],
    "brent": ["fetch_brent", "prepare_brent"],
}
PREPARE = {
    "usdmyr_bnm": prepare_usdmyr_bnm,
    "usdmyr_dexmaus": prepare_usdmyr_dexmaus,
    "ulsd_nyh_fred": prepare_ulsd_nyh_fred,
    "iowa_soy": prepare_iowa_soy,
    "nino34": prepare_nino34,
    "rain_palm": prepare_rain_palm,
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
