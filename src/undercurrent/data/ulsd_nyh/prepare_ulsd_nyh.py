"""NY Harbor ULSD diesel (FRED DDFUELNYH) and Brent (FRED DCOILBRENTEU) first releases.

Writes ``ulsd_nyh_fred`` and ``brent_fred`` to ``data/clean/`` with ALFRED release dates.
``brent_fred`` is the driver series for the frozen grid; the team's ``brent`` series
(``data/brent``) is the same FRED source with a different pre-archive fallback rule.

Usage
-----
::

    python -m undercurrent.data.ulsd_nyh.prepare_ulsd_nyh
"""

from __future__ import annotations

from undercurrent.data import alfred, common

SERIES = ["ulsd_nyh_fred", "brent_fred"]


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
