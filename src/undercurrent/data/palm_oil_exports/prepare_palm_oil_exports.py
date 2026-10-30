"""Convert the MPOB export pull into the data contract.

Reads ``data/raw/palm_oil_exports/palm_oil_exports_monthly.parquet`` (written by
``palm_oil_exports/fetch_mpob_exports.py``).  The value is total palm oil
export tonnes (crude plus processed).  No log or scaling here.

Release date: MPOB publishes no vintage archive.  A month is treated as public
on the 15th of the next month, or the next weekday when the 15th is a weekend.
That is later than the one observed release (September 2026 was reported on
12–13 October, while this rule dates it 15 October), so the lag hides data
rather than leaking it.  The export figures are today's values (no vintage archive),
so earlier months may have been revised since first publication: the release date fixes
timing but not level, the same caveat as nino34 and rain_palm.  Weekly alignment is left to
``load_weekly``: the Friday value is the latest month released on or before that Friday.

Usage
-----
::

    python -m undercurrent.data.palm_oil_exports.prepare_palm_oil_exports
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data.palm_oil_exports.release import month_release_date as _month_release_date
from undercurrent.data.schema import write_clean
from undercurrent.paths import DATA_DIR

SERIES_ID = "palm_oil_exports"
RAW_PATH = DATA_DIR / "raw" / "palm_oil_exports" / "palm_oil_exports_monthly.parquet"
OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"


def month_release_date(month_start: pd.Timestamp) -> pd.Timestamp:
    """Return the assumed publication date of the export month starting ``month_start``."""
    return pd.Timestamp(_month_release_date(pd.Timestamp(month_start).date()))


def to_contract(raw: pd.DataFrame) -> pd.DataFrame:
    """Map monthly tonne rows onto the four contract columns."""
    return pd.DataFrame(
        {
            "series_id": SERIES_ID,
            "observation_date": pd.to_datetime(raw["date"]),
            "value": raw["palm_oil_tonnes"],
            "release_date": pd.to_datetime(raw["date"]).map(month_release_date),
        }
    )


def main() -> None:
    """Write ``data/clean/palm_oil_exports.parquet``."""
    raw = pd.read_parquet(RAW_PATH).sort_values("date").reset_index(drop=True)
    out = write_clean(to_contract(raw), OUT_PATH)
    lag = (out.release_date - out.observation_date).dt.days
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()}), "
        f"release lag days: {int(lag.min())}-{int(lag.max())}"
    )


if __name__ == "__main__":
    main()
