"""Convert the CPC Nino 3.4 pull into the data contract, plus 26- and 52-week lagged copies.

Dry spells hit palm yields 6 to 24 months later, so ``nino34_lag26`` and ``nino34_lag52`` carry
the same values with observation and release dates moved 26 / 52 weeks later. A lag only delays
when a value is used, so it never adds look-ahead. The anomaly can be negative, so none of these
tables require positive values.

Usage
-----
::

    python -m undercurrent.data.nino34.prepare_nino34
"""

from __future__ import annotations

import pandas as pd

from undercurrent.data import common
from undercurrent.data.nino34.fetch_nino34 import SERIES_ID, parse
from undercurrent.data.schema import write_clean
from undercurrent.paths import DATA_DIR

LAGS_WEEKS = (26, 52)


def lagged(table: pd.DataFrame, weeks: int) -> pd.DataFrame:
    """Same values, observation and release dates ``weeks`` weeks later."""
    shift = pd.Timedelta(weeks=weeks)
    return table.assign(
        series_id=f"{SERIES_ID}_lag{weeks}",
        observation_date=table["observation_date"] + shift,
        release_date=table["release_date"] + shift,
    )


def main() -> None:
    """Write ``nino34``, ``nino34_lag26`` and ``nino34_lag52`` to ``data/clean/``."""
    text = common.latest_snapshot(SERIES_ID, ".txt").read_text(encoding="utf-8")
    table = parse(text)
    for frame in [table, *(lagged(table, weeks) for weeks in LAGS_WEEKS)]:
        sid = frame["series_id"].iloc[0]
        out = write_clean(frame, DATA_DIR / "clean" / f"{sid}.parquet", positive=False)
        print(f"Wrote {len(out)} rows for {sid}")


if __name__ == "__main__":
    main()
