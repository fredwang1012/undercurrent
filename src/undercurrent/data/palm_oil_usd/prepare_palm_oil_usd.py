"""Build ``palm_oil_usd``: the MPOB palm price converted to USD per tonne (no download).

Each MPOB price day is divided by the BNM USD/MYR middle rate of the same day, or of the
latest earlier day with a rate within ``MAX_FX_GAP`` (BNM holidays). Days with no rate that
recent are dropped, so a rate snapshot that ends before the palm snapshot cannot silently
convert later prices at a stale rate:

    palm_usd = palm_myr_per_t / usdmyr

A converted price is public only once both inputs are, so its release date is the later of
the two release dates. This keeps the as-of rule exact: a Friday sees a USD price only if it
could have been computed that Friday.

Task 1 forecasts prices in USD (mid-term plan), so every target is in one currency. The MYR
series ``palm_oil`` is unchanged; a config picks one or the other as the palm target.

Run after ``prepare_palm_oil`` and ``prepare_usdmyr_bnm``.

Usage
-----
::

    python -m undercurrent.data.palm_oil_usd.prepare_palm_oil_usd
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data.schema import read_clean, write_clean
from undercurrent.paths import DATA_DIR

SERIES_ID = "palm_oil_usd"
INPUTS = ("palm_oil", "usdmyr_bnm")
OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"
#: Longest gap between a palm day and its rate: covers the longest Malaysian public holiday
#: runs (Hari Raya, Chinese New Year), not a missing data pull.
MAX_FX_GAP = pd.Timedelta(days=7)


def build_palm_oil_usd(palm: pd.DataFrame, usdmyr: pd.DataFrame) -> pd.DataFrame:
    """Daily palm price in USD/t from the two contract tables."""
    columns = ["observation_date", "value", "release_date"]
    # The two tables can come back with different datetime units (us vs ns); merge_asof needs one.
    palm, usdmyr = (
        frame[columns].astype({"observation_date": "M8[ns]", "release_date": "M8[ns]"})
        for frame in (palm, usdmyr)
    )
    left = palm.sort_values("observation_date")
    right = usdmyr.rename(
        columns={"observation_date": "fx_date", "value": "fx", "release_date": "fx_release"}
    ).sort_values("fx_date")
    merged = pd.merge_asof(
        left,
        right,
        left_on="observation_date",
        right_on="fx_date",
        direction="backward",
        tolerance=MAX_FX_GAP,
    ).dropna(subset=["fx"])
    out = pd.DataFrame(
        {
            "series_id": SERIES_ID,
            "observation_date": merged["observation_date"],
            "value": merged["value"] / merged["fx"],
            "release_date": merged[["release_date", "fx_release"]].max(axis=1),
        }
    )
    return out.reset_index(drop=True)


def main() -> None:
    """Write ``data/clean/palm_oil_usd.parquet``."""
    palm, usdmyr = (read_clean(DATA_DIR / "clean" / f"{name}.parquet") for name in INPUTS)
    out = write_clean(build_palm_oil_usd(palm, usdmyr), OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
