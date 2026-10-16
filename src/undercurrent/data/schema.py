"""The data contract every series must meet before any model sees it.

Each data owner writes one tidy table per series to ``data/interim/<series_id>.parquet``,
at the series' native frequency (daily, weekly, monthly):

==================  ==========================================================
``series_id``       Short id, the same one used in ``configs/series.yaml``.
``observation_date``  The period the value describes (trading day, week, month).
``value``           Raw level, as first published. No log, no returns, no
                    scaling: transforms depend on the forecast origin and are
                    applied by the shared pipeline, never by the data owner.
``release_date``    The day the value first became public. A value enters the
                    information set at origin t only if ``release_date <= t``.
==================  ==========================================================

Weekly alignment and transforms happen downstream (:mod:`undercurrent.data.weekly`),
identically for targets and drivers. Units and sources live in the series
registry and in each raw folder's manifest, not in this table.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

COLUMNS = ["series_id", "observation_date", "value", "release_date"]


class ContractError(ValueError):
    """A series table does not meet the data contract."""


def validate(frame: pd.DataFrame, *, positive: bool = True) -> pd.DataFrame:
    """Check a series table against the contract and return it in canonical form.

    Parameters
    ----------
    frame : pd.DataFrame
        Table with the :data:`COLUMNS`. Extra columns are dropped.
    positive : bool
        Require strictly positive values. True for prices; set False for series
        that can be zero or negative (spreads, some interest rates).

    Returns
    -------
    pd.DataFrame
        The four contract columns, dates as ``datetime64``, sorted by
        ``series_id, observation_date``.

    Raises
    ------
    ContractError
        On missing columns, nulls, duplicates, non-positive prices, or a value
        released before the period it describes.
    """
    missing = [c for c in COLUMNS if c not in frame.columns]
    if missing:
        raise ContractError(f"missing columns: {missing}")

    out = frame[COLUMNS].copy()
    out["series_id"] = out["series_id"].astype(str)
    for col in ("observation_date", "release_date"):
        out[col] = pd.to_datetime(out[col]).dt.normalize()
    out["value"] = pd.to_numeric(out["value"], errors="raise").astype(float)

    problems: list[str] = []
    nulls = out.isna().sum()
    if nulls.any():
        problems.append(f"null values: {nulls[nulls > 0].to_dict()}")
    dupes = out.duplicated(["series_id", "observation_date"]).sum()
    if dupes:
        problems.append(f"{dupes} duplicate (series_id, observation_date) rows")
    if positive and (out["value"] <= 0).any():
        problems.append(f"{int((out['value'] <= 0).sum())} non-positive values")
    early = out["release_date"] < out["observation_date"]
    if early.any():
        first = out.loc[early, "observation_date"].min().date()
        problems.append(
            f"{int(early.sum())} rows released before their observation date (first: {first})"
        )
    if problems:
        raise ContractError("; ".join(problems))

    return out.sort_values(["series_id", "observation_date"]).reset_index(drop=True)


def write_interim(frame: pd.DataFrame, path: Path, *, positive: bool = True) -> pd.DataFrame:
    """Validate a series table and write it as parquet."""
    out = validate(frame, positive=positive)
    path.parent.mkdir(parents=True, exist_ok=True)
    out.to_parquet(path, index=False)
    return out


def read_interim(path: Path, *, positive: bool = True) -> pd.DataFrame:
    """Read a series table and validate it on the way in."""
    return validate(pd.read_parquet(path), positive=positive)
