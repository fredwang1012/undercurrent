"""MPOB palm oil with the next-price-date release rule -> ``data/clean/palm_mpob.parquet``.

Scrapes the MPOB daily table and writes the contract table for the driver study. This
series is the target of the frozen palm grid. ``palm_oil`` (``fetch_palm_oil.py``) is the
team's other MPOB series; the two differ only in release-date wording and should be
reconciled once their values are diffed (see docs/driver_verification.md).

Usage
-----
::

    python -m undercurrent.data.palm_oil.prepare_palm_mpob
"""

from __future__ import annotations

from datetime import datetime, timezone

from undercurrent.data import common
from undercurrent.data.palm_oil import fetch_palm_mpob

SERIES_ID = "palm_mpob"


def main() -> list[dict]:
    cfg = common.load_config()["series"][SERIES_ID]
    table, entry = fetch_palm_mpob.fetch(SERIES_ID, cfg, datetime.now(tz=timezone.utc).year)
    common.log_fetch(entry)
    return [common.write_clean(table, SERIES_ID)]


if __name__ == "__main__":
    print(main())
