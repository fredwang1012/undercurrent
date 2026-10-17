"""NY Harbor ULSD diesel (FRED DDFUELNYH) first releases -> ``data/clean/ulsd_nyh_fred.parquet``.

Release dates come from ALFRED (see :mod:`undercurrent.data.alfred`).

Usage
-----
::

    python -m undercurrent.data.ulsd_nyh_fred.prepare_ulsd_nyh_fred
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES = ["ulsd_nyh_fred"]


def main() -> list[dict]:
    cfg = common.load_config()["series"]
    results = []
    for series_id in SERIES:
        table, entry = alfred.fetch_series(series_id, cfg[series_id])
        common.log_fetch(entry)
        results.append(common.write_clean(table, series_id))
    return results


if __name__ == "__main__":
    print(main())
