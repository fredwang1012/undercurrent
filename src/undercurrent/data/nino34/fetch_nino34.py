"""NOAA CPC weekly Nino 3.4 sea surface temperature anomaly (deg C).

Source: ``wksst9120.for``, weekly OISST v2.1 regional means since 1981, anomalies against
1991-2020. Each row is a week centred on a Wednesday. CPC keeps no vintage archive, so the
release date is a conservative rule: centre date + 7 days (the file is updated on the Monday
after the week ends, centre + 5). Recent weeks can be revised slightly; the as-of rule uses
today's values, which is a small, documented look-ahead in levels, not in timing.

Parsing is :func:`parse`, used by ``prepare_nino34.py``.

Usage
-----
::

    python -m undercurrent.data.nino34.fetch_nino34
"""

from __future__ import annotations

import re

import pandas as pd

from undercurrent.data import common

URL = "https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for"
RELEASE_LAG_DAYS = 7
_ROW = re.compile(r"^\s*(\d{2}[A-Z]{3}\d{4})\s+(.*)$")


def parse(text: str, series_id: str = "nino34") -> pd.DataFrame:
    """Parse the fixed-width file; keep the Nino 3.4 anomaly (6th of 8 numbers, index 5)."""
    rows = []
    for line in text.splitlines():
        match = _ROW.match(line)
        if not match:
            continue
        numbers = re.findall(r"-?\d+\.\d", match.group(2))
        if len(numbers) != 8:
            continue
        rows.append((pd.to_datetime(match.group(1), format="%d%b%Y"), float(numbers[5])))
    out = pd.DataFrame(rows, columns=["observation_date", "value"])
    out.insert(0, "series_id", series_id)
    out["release_date"] = out["observation_date"] + pd.Timedelta(days=RELEASE_LAG_DAYS)
    out["release_rule"] = f"week_centre_plus_{RELEASE_LAG_DAYS}d"
    return out


def main() -> dict:
    """Download the weekly file into ``data/raw/nino34/`` and log the fetch."""
    series_id = "nino34"
    cfg = common.load_config()["series"][series_id]
    response = common.get_with_retry(URL)
    response.raise_for_status()
    common.snapshot(series_id, response.content, "txt", source_url=URL, series_ids=[series_id])
    entry = {"series_id": series_id, "source_url": URL, "terms_url": cfg["terms_url"]}
    common.log_fetch(entry)
    return entry


if __name__ == "__main__":
    print(main())
