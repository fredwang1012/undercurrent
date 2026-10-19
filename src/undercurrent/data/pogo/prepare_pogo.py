"""Build POGO, the palm-vs-diesel price ratio, from three clean tables (no download).

POGO ("palm oil minus gas oil") says how expensive palm is relative to diesel, which matters
because both are biodiesel feedstock. Palm is converted to USD per tonne with the BNM rate and
diesel (NY Harbor ULSD, USD per gallon) to USD per tonne:

    pogo = (palm_myr_per_t / usdmyr) / (ulsd_usd_per_gal * GAL_PER_TONNE_ULSD)

The series is a positive ratio; the model config takes its log (``covariate_transform: log``).
Currency is only a conversion step here, not a driver: the palm target itself stays in MYR.

Each Friday uses the latest value of each input released by that Friday (the same as-of rule as
the backtest), so a row's release date is that Friday and the value is public from then on.

Run after ``prepare_palm_oil``, ``prepare_usdmyr_bnm`` and ``prepare_ulsd_nyh_fred``.

Usage
-----
::

    python -m undercurrent.data.pogo.prepare_pogo
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data.schema import read_clean, write_clean
from undercurrent.data.weekly import align_tables, weekly_calendar
from undercurrent.paths import DATA_DIR

SERIES_ID = "pogo"
INPUTS = ("palm_oil", "usdmyr_bnm", "ulsd_nyh_fred")
OUT_PATH = DATA_DIR / "clean" / f"{SERIES_ID}.parquet"

#: US gallons of ULSD per tonne. ASSUMED from a density of 0.845 kg/L (3.785 L per gallon):
#: 1000 / (0.845 * 3.785411784) = 312.6. Not from an official table. It only shifts log POGO by
#: a constant, which a covariate that Chronos-2 rescales does not notice.
GAL_PER_TONNE_ULSD = 312.6


def build_pogo(palm: pd.DataFrame, usdmyr: pd.DataFrame, ulsd: pd.DataFrame) -> pd.DataFrame:
    """Weekly POGO ratio on Fridays from the three input tables."""
    tables = {"palm": palm, "usdmyr": usdmyr, "ulsd": ulsd}
    first = max(t["release_date"].min() for t in tables.values())
    last = max(t["release_date"].max() for t in tables.values())
    weeks = weekly_calendar(first, last)
    aligned = align_tables(tables, weeks)
    ratio = (aligned["palm"] / aligned["usdmyr"]) / (aligned["ulsd"] * GAL_PER_TONNE_ULSD)
    out = pd.DataFrame(
        {
            "series_id": SERIES_ID,
            "observation_date": weeks,
            "value": ratio.to_numpy(),
            "release_date": weeks,
        }
    )
    return out.dropna(subset=["value"]).reset_index(drop=True)


def main() -> None:
    """Write ``data/clean/pogo.parquet``."""
    tables = [read_clean(DATA_DIR / "clean" / f"{name}.parquet") for name in INPUTS]
    out = write_clean(build_pogo(*tables), OUT_PATH)
    print(
        f"Wrote {len(out)} rows to {OUT_PATH}  "
        f"({out.observation_date.min().date()} -> {out.observation_date.max().date()})"
    )


if __name__ == "__main__":
    main()
