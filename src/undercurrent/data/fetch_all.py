"""Fetch (network -> raw) and prepare (raw -> clean) every driver series for the driver study.

Each folder has ``fetch_<id>.py`` (downloads to ``data/raw/<id>/<date>[_<tag>].*`` with a
``manifest.json``; one JSON line per fetch in ``data/raw/fetch_log.jsonl``) and
``prepare_<id>.py`` (offline: latest raw snapshot -> ``data/clean/<series_id>.parquet``).
This runner does fetch then prepare for each folder; ``--offline`` skips the fetch and
prepares from the raw files already on disk. Re-running is idempotent: a table is rewritten
only when its content changed, and the summary says which ones did. Fetching needs
``FRED_API_KEY`` and ``MARS_API_KEY`` in ``.env``.

Usage
-----
::

    python -m undercurrent.data.fetch_all
    python -m undercurrent.data.fetch_all --only usdmyr_bnm ulsd_nyh_fred
    python -m undercurrent.data.fetch_all --offline
"""

from __future__ import annotations

import argparse
import importlib
import subprocess
import sys

import pandas as pd

#: Dennis's series (own CLI): run as modules, fetch then prepare.
MODULE_SERIES = {
    "palm_oil": ["fetch_palm_oil", "prepare_palm_oil"],
    "brent": ["fetch_brent", "prepare_brent"],
}
#: Driver folders, each with ``fetch_<id>`` and ``prepare_<id>`` modules.
DRIVER_FOLDERS = [
    "usdmyr_bnm",
    "usdmyr_dexmaus",
    "ulsd_nyh_fred",
    "iowa_soy",
    "nino34",
    "rain_palm",
    "freight_ppi",
    "soyoil_imf",
]


def _module(folder: str, stage: str):
    return importlib.import_module(f"undercurrent.data.{folder}.{stage}_{folder}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--only", nargs="+", choices=[*MODULE_SERIES, *DRIVER_FOLDERS], default=None
    )
    parser.add_argument(
        "--offline",
        action="store_true",
        help="skip the network fetch and prepare from the raw files on disk",
    )
    args = parser.parse_args()
    results = []
    for name in args.only or [*MODULE_SERIES, *DRIVER_FOLDERS]:
        if name in MODULE_SERIES:
            for module in MODULE_SERIES[name][1:] if args.offline else MODULE_SERIES[name]:
                print(f"{module} ...", flush=True)
                subprocess.run(
                    [sys.executable, "-m", f"undercurrent.data.{name}.{module}"], check=True
                )
            continue
        if not args.offline:
            print(f"fetching {name} ...", flush=True)
            _module(name, "fetch").main()
        print(f"preparing {name} ...", flush=True)
        results.extend(_module(name, "prepare").main())
    if results:
        print(pd.DataFrame(results)[["series_id", "rows", "changed"]].to_string(index=False))


if __name__ == "__main__":
    main()
