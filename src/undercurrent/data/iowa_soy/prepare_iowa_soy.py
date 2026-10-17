"""Iowa soybean oil, meal and beans: NW_GR116 (2018-2022) and AMS_3511 (2022 onward).

Writes one table per series to ``data/clean/`` (``soyoil_iowa_nwgr116``,
``soymeal_*_iowa_nwgr116``, ``soybeans_iowa_nwgr116``, ``soyoil_iowa_ams3511``,
``soymeal_iowa_ams3511``). AMS_3511 needs ``MARS_API_KEY`` in ``.env``. These are not the
weekly 2007+ soybean oil target; that comes from the CARD extract (``soybean_oil``).

Usage
-----
::

    python -m undercurrent.data.iowa_soy.prepare_iowa_soy
"""

from __future__ import annotations

from undercurrent.data import common
from undercurrent.data.iowa_soy import fetch_ams3511, fetch_nwgr116


def main() -> list[dict]:
    results = []
    table, entry = fetch_nwgr116.fetch()
    common.log_fetch(entry)
    for series_id, part in table.groupby("series_id"):
        part = part.drop_duplicates(["series_id", "observation_date"], keep="last")
        results.append(common.write_clean(part, series_id))
    table, entry = fetch_ams3511.fetch()
    common.log_fetch(entry)
    for series_id, part in table.groupby("series_id"):
        results.append(common.write_clean(part.drop(columns="n_rows"), series_id))
    return results


if __name__ == "__main__":
    print(main())
