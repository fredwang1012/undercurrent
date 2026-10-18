"""Join the two USDA Iowa soybean oil reports into one series (cents/lb).

Reads the newest ``_nwgr116.json`` and ``_ams3511.json`` snapshots in ``data/raw/soyoil_iowa/``
(written by ``fetch_soyoil_iowa.py``). ``NW_GR116`` covers 2018-11 to 2022-02, ``AMS_3511`` from
2022-02; if an observation date appears in both, the newer ``AMS_3511`` row wins.

Usage
-----
::

    python -m undercurrent.data.soyoil_iowa.prepare_soyoil_iowa
"""

from __future__ import annotations

import json

import pandas as pd

from undercurrent.data import common
from undercurrent.data.schema import write_clean
from undercurrent.data.soyoil_iowa.fetch_soyoil_iowa import SERIES_ID, parse_esmis, parse_mars
from undercurrent.paths import DATA_DIR

OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"


def join_reports(esmis: pd.DataFrame, mars: pd.DataFrame) -> pd.DataFrame:
    """Stack the two tables by date; ``mars`` rows win a shared observation date."""
    both = pd.concat([esmis, mars], ignore_index=True).sort_values(
        "observation_date", kind="stable"
    )
    return both.drop_duplicates("observation_date", keep="last").reset_index(drop=True)


def main() -> None:
    """Write ``data/clean/soyoil_iowa.parquet``."""
    releases = json.loads(
        common.latest_snapshot(SERIES_ID, "_nwgr116.json").read_text(encoding="utf-8")
    )
    sections = json.loads(common.latest_snapshot(SERIES_ID, "_ams3511.json").read_bytes())
    out = write_clean(join_reports(parse_esmis(releases), parse_mars(sections)), OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
