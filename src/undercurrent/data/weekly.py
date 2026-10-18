"""Turn contract tables into weekly series on a shared Friday calendar.

The weekly value at week t is what was *known* at the close of Friday t: the
latest observation whose ``release_date <= t``. It is not "the value describing
week t". For a series published the same day (USDA soybean oil) the two
coincide; for one published with a lag (Brent, ~6 days) the Friday value is
often last week's price. Targets and drivers go through the same function, so
the information-set rule lives in one place.

Because every weekly value depends only on rows released by that week, the
weekly series is causal: truncating it at origin t gives exactly the history
known at t.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

import pandas as pd
import yaml

from undercurrent.data.schema import read_clean
from undercurrent.paths import CONFIG_DIR, REPO_ROOT

#: Weeks end on Friday. Origins, targets and drivers all use this calendar.
WEEK_FREQ = "W-FRI"

WeeklyAgg = Literal["last", "median", "mean"]


def weekly_calendar(start: str | pd.Timestamp, end: str | pd.Timestamp) -> pd.DatetimeIndex:
    """Return every Friday from ``start`` to ``end`` inclusive."""
    return pd.date_range(pd.Timestamp(start), pd.Timestamp(end), freq=WEEK_FREQ, name="week")


def _week_end(dates: pd.Series) -> pd.Series:
    """Map each date to the Friday that closes its week."""
    return dates.dt.to_period(WEEK_FREQ).dt.end_time.dt.normalize()


def to_weekly_asof(
    frame: pd.DataFrame, weeks: pd.DatetimeIndex, agg: WeeklyAgg = "last"
) -> pd.DataFrame:
    """Align one series to a Friday calendar using only what was released by each Friday.

    Parameters
    ----------
    frame : pd.DataFrame
        Contract table for a single series.
    weeks : pd.DatetimeIndex
        Fridays to evaluate, from :func:`weekly_calendar`.
    agg : {"last", "median", "mean"}
        ``"last"``: the latest released observation (spot prices, daily or weekly
        sources). ``"median"`` / ``"mean"``: first aggregate observations within
        each calendar week (e.g. to damp futures roll jumps); such a weekly value
        counts as released when its last day is released.

    Returns
    -------
    pd.DataFrame
        Indexed by ``week``, with ``value``, ``observation_date`` (the period
        the value describes, to measure staleness) and ``release_date`` (when it
        became public, to assert the information set). Weeks before the first
        release are NaN.
    """
    if frame["series_id"].nunique() > 1:
        raise ValueError("to_weekly_asof expects a single series")

    rows = frame[["observation_date", "value", "release_date"]].astype(
        {"observation_date": "datetime64[ns]", "release_date": "datetime64[ns]"}
    )
    weeks = pd.DatetimeIndex(weeks).astype("datetime64[ns]")
    if agg != "last":
        week = _week_end(rows["observation_date"])
        rows = (
            rows.groupby(week)
            .agg(value=("value", agg), release_date=("release_date", "max"))
            .rename_axis("observation_date")
            .reset_index()
        )

    # Walk releases in time order and keep only rows that advance the latest known
    # observation; a late backfill of an older period never replaces a newer value.
    rows = rows.sort_values(["release_date", "observation_date"])
    rows = rows[rows["observation_date"] == rows["observation_date"].cummax()]

    out = pd.merge_asof(
        pd.DataFrame({"week": weeks}),
        rows,
        left_on="week",
        right_on="release_date",
        direction="backward",
    )
    return out.set_index("week")[["value", "observation_date", "release_date"]]


def align_tables(tables: dict[str, pd.DataFrame], weeks: pd.DatetimeIndex) -> pd.DataFrame:
    """Align single-series tables; columns ``<name>``, ``<name>__release``, ``<name>__obs``."""
    cols = {}
    for name, table in tables.items():
        aligned = to_weekly_asof(table, weeks)
        cols[name] = aligned["value"]
        cols[f"{name}__release"] = aligned["release_date"]
        cols[f"{name}__obs"] = aligned["observation_date"]
    return pd.DataFrame(cols, index=pd.DatetimeIndex(weeks, name="week"))


def load_registry(path: Path | None = None) -> dict[str, dict[str, Any]]:
    """Load the series registry (``configs/series.yaml``)."""
    path = path or CONFIG_DIR / "series.yaml"
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_weekly(
    series_id: str,
    registry: dict[str, dict[str, Any]] | None = None,
    weeks: pd.DatetimeIndex | None = None,
) -> pd.DataFrame:
    """Read a registered series and return it on the Friday calendar.

    Parameters
    ----------
    series_id : str
        Key in the registry.
    registry : dict, optional
        Parsed registry; loaded from ``configs/series.yaml`` if omitted.
    weeks : pd.DatetimeIndex, optional
        Calendar to align to. Defaults to every Friday from the first release
        to the last, with leading empty weeks dropped.
    """
    registry = registry or load_registry()
    spec = registry[series_id]
    frame = read_clean(REPO_ROOT / spec["path"], positive=spec.get("positive", True))
    frame = frame[frame["series_id"] == series_id]
    if frame.empty:
        raise ValueError(f"{spec['path']} has no rows for series_id={series_id!r}")

    if weeks is not None:
        return to_weekly_asof(frame, weeks, agg=spec.get("weekly_agg", "last"))
    weeks = weekly_calendar(frame["release_date"].min(), frame["release_date"].max())
    weekly = to_weekly_asof(frame, weeks, agg=spec.get("weekly_agg", "last"))
    return weekly.loc[weekly["value"].first_valid_index() :]
