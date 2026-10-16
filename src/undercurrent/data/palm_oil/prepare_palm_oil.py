"""Convert the MPOB daily CPO pull into the data contract.

Reads ``data/raw/palm_oil/mpob_cpo_daily.parquet`` (written by ``palm_oil/fetch_palm_oil.py``).
Prices are MYR per tonne; no currency conversion here (Data Notes, Section 5.6).

Release date: MPOB posts each day's price on the next working day (Data Notes,
Section 6). Working days are taken from the series itself -- the next date
that carries a price -- so Malaysian public holidays (``PH`` cells) push the
release out correctly. The last observation gets the next business day.

At weekly resolution this means the Friday value is usually *Thursday's*
price: Friday's price is not public until Monday. The earlier H3L study dated
the Friday close at Friday; that is one trading day early under this
contract's rule.

MPOB has no vintage archive, so values are assumed never revised.

Usage
-----
::

    python -m undercurrent.data.palm_oil.prepare_palm_oil
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data.schema import write_interim
from undercurrent.paths import DATA_DIR

SERIES_ID = "palm_oil"
RAW_PATH = DATA_DIR / "raw" / "palm_oil" / "mpob_cpo_daily.parquet"
OUT_PATH = DATA_DIR / "interim" / f"{SERIES_ID}.parquet"


def next_working_day(dates: pd.Series) -> pd.Series:
    """For each price date, the next date that also has a price."""
    following = dates.shift(-1)
    return following.fillna(dates.iloc[-1] + pd.offsets.BDay(1))


def main() -> None:
    """Write ``data/interim/palm_oil.parquet``."""
    raw = pd.read_parquet(RAW_PATH).sort_values("date").reset_index(drop=True)
    frame = pd.DataFrame(
        {
            "series_id": SERIES_ID,
            "observation_date": raw["date"],
            "value": raw["myr"],
            "release_date": next_working_day(raw["date"]),
        }
    )
    out = write_interim(frame, OUT_PATH)
    lag = (out.release_date - out.observation_date).dt.days
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()}), "
        f"release lag days: {lag.value_counts().sort_index().to_dict()}"
    )


if __name__ == "__main__":
    main()
