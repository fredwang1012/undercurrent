"""Iowa soybean oil, meal and beans: latest raw snapshots -> ``data/clean/`` (offline).

Writes one table per series (``soyoil_iowa_nwgr116``, ``soymeal_*_iowa_nwgr116``,
``soybeans_iowa_nwgr116``, ``soyoil_iowa_ams3511``, ``soymeal_iowa_ams3511``) from the
``_nwgr116.json`` and ``_ams3511.json`` snapshots written by ``fetch_iowa_soy.py``. These are
not the weekly 2007+ soybean oil target; that comes from the CARD extract (``soybean_oil``).

Usage
-----
::

    python -m undercurrent.data.iowa_soy.prepare_iowa_soy
"""

from __future__ import annotations

import json

from undercurrent.data import common
from undercurrent.data.iowa_soy import fetch_ams3511, fetch_nwgr116

FOLDER = "iowa_soy"


def main() -> list[dict]:
    results = []
    releases = json.loads(common.latest_snapshot(FOLDER, "_nwgr116.json").read_text("utf-8"))
    table, _ = fetch_nwgr116.parse_releases(releases)
    for series_id, part in table.groupby("series_id"):
        part = part.drop_duplicates(["series_id", "observation_date"], keep="last")
        results.append(common.write_clean(part, series_id))
    sections = json.loads(common.latest_snapshot(FOLDER, "_ams3511.json").read_bytes())
    table = fetch_ams3511.parse_iowa(sections)
    for series_id, part in table.groupby("series_id"):
        results.append(common.write_clean(part.drop(columns="n_rows"), series_id))
    return results


if __name__ == "__main__":
    print(main())
