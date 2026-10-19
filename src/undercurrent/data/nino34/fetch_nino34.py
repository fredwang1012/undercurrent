"""Download NOAA CPC weekly Nino 3.4 sea-surface-temperature anomalies into ``data/raw/nino34/``.

Climate driver for palm oil: El Nino dries South-East Asia and cuts palm yields months later.
Source: ``wksst9120.for``, weekly OISST v2.1 regional means since 1981, anomalies in deg C
against 1991-2020; each row is a week centred on a Wednesday. US government data.

CPC keeps no vintage archive, so the release date is a conservative rule: centre date + 7 days
(the file is updated the Monday after the week ends, centre + 5). Recent weeks can be revised
slightly and we use today's values: a small look-ahead in the levels, not in the timing.

Usage
-----
::

    python -m undercurrent.data.nino34.fetch_nino34
"""

from __future__ import annotations

import re

import pandas as pd

from undercurrent.data import common

SERIES_ID = "nino34"
URL = "https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for"
RELEASE_LAG_DAYS = 7
_ROW = re.compile(r"^\s*(\d{2}[A-Z]{3}\d{4})\s+(.*)$")


def parse(text: str, series_id: str = SERIES_ID) -> pd.DataFrame:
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
    return out


def main() -> None:
    """Download the weekly file and save it as a dated snapshot."""
    response = common.get_with_retry(URL)
    response.raise_for_status()
    path = common.snapshot(
        SERIES_ID, response.content, "txt", source_url=URL, series_ids=[SERIES_ID]
    )
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
