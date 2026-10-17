"""Iowa soybean oil, meal and beans: download NW_GR116 and AMS_3511 into ``data/raw/iowa_soy/``.

Two pulls in one folder: the NW_GR116 ESMIS archive (JSON with release dates, tag ``nwgr116``)
and the AMS_3511 MARS report (JSON, tag ``ams3511``). Needs ``MARS_API_KEY`` in ``.env``.
Cleaning is ``prepare_iowa_soy.py``.

Usage
-----
::

    python -m undercurrent.data.iowa_soy.fetch_iowa_soy
"""

from __future__ import annotations

import json

from undercurrent.data import common
from undercurrent.data.iowa_soy import fetch_ams3511, fetch_nwgr116

FOLDER = "iowa_soy"


def nwgr116_entry(releases: list[dict]) -> dict:
    """Fetch-log entry for NW_GR116 with the parsed row count and releases nothing parsed from."""
    table, unparsed = fetch_nwgr116.parse_releases(releases)
    return {
        "series_id": "nwgr116_*",
        "source_url": fetch_nwgr116.LISTING_URL,
        "releases": len(releases),
        "rows": len(table),
        "unparsed_releases": unparsed,
    }


def main() -> list[dict]:
    releases = fetch_nwgr116.fetch_releases()
    common.snapshot(
        FOLDER,
        json.dumps(releases).encode("utf-8"),
        "json",
        tag="nwgr116",
        source_url=fetch_nwgr116.LISTING_URL,
        series_ids=list(fetch_nwgr116.FIELDS),
    )
    entries = [nwgr116_entry(releases)]
    _, raw = fetch_ams3511.fetch_report()
    url = f"{fetch_ams3511.MARS_BASE}/{fetch_ams3511.SLUG}"
    common.snapshot(
        FOLDER,
        raw,
        "json",
        tag="ams3511",
        source_url=url,
        series_ids=list(fetch_ams3511.SERIES.values()),
    )
    entries.append({"series_id": "ams3511_iowa_*", "source_url": url})
    for entry in entries:
        common.log_fetch(entry)
    return entries


if __name__ == "__main__":
    print(main())
