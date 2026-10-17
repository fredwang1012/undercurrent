"""Climate drivers -> ``data/clean/nino34.parquet`` and ``data/clean/rain_palm.parquet``.

Usage
-----
::

    python -m undercurrent.data.climate.prepare_climate
"""

from __future__ import annotations

from undercurrent.data import common
from undercurrent.data.climate import fetch_nino34, fetch_rain_palm


def main() -> list[dict]:
    cfg = common.load_config()["series"]
    results = []
    for series_id, module in [("nino34", fetch_nino34), ("rain_palm", fetch_rain_palm)]:
        table, entry = module.fetch(series_id, cfg[series_id])
        common.log_fetch(entry)
        results.append(common.write_clean(table, series_id, positive=False))
    return results


if __name__ == "__main__":
    print(main())
