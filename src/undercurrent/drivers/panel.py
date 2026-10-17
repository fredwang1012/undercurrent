"""Build the point-in-time model panel for one origin.

Everything here starts from raw long tables. For origin ``t`` the panel holds only Fridays
``<= t``, and each Friday only uses rows with ``release_date <= Friday``. Derived series
(POGO) are computed from aligned inputs and carry ``release = max(input releases)``.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from undercurrent.data.weekly import align_tables, to_weekly_asof, weekly_calendar
from undercurrent.drivers import controls, derive

GRID_START = "2008-01-04"  # first Friday of the MPOB history

#: raw tables each covariate needs
COVARIATE_INPUTS = {
    "brent": ["brent_fred"],
    "usdmyr": ["usdmyr_bnm"],
    "pogo": ["palm_mpob", "usdmyr_bnm", "ulsd_nyh_fred"],
}
#: raw tables a negative control replaces (the new drivers only; never the target)
CONTROLLED_INPUTS = ["usdmyr_bnm", "ulsd_nyh_fred"]


def origins(start: str, end: str, step_days: int) -> pd.DatetimeIndex:
    """Forecast origins every ``step_days`` from ``start`` to ``end``."""
    return pd.date_range(start, end, freq=f"{step_days}D")


def apply_control(tables: dict[str, pd.DataFrame], control: dict | None) -> dict:
    """Return tables with the new-driver inputs replaced by a negative control."""
    if not control:
        return tables
    out = dict(tables)
    for i, name in enumerate(CONTROLLED_INPUTS):
        if name not in out:
            continue
        kind = control["kind"]
        if kind == "block_permute":
            out[name] = controls.block_permute(out[name], control["block_len"], control["seed"] + i)
        elif kind == "circular_shift":
            out[name] = controls.circular_shift(out[name], control["shift"])
        elif kind == "irrelevant":
            out[name] = controls.irrelevant_series(out[name], control["seed"] + i)
        else:
            raise ValueError(f"unknown control {kind!r}")
    return out


def covariate_frame(panel: pd.DataFrame, covariates: list[str]) -> pd.DataFrame:
    """Compute covariate columns (log levels / log ratio) and their release dates."""
    out = pd.DataFrame(index=panel.index)
    for cov in covariates:
        if cov == "brent":
            out["brent"] = np.log(panel["brent_fred"])
            out["brent__release"] = panel["brent_fred__release"]
        elif cov == "usdmyr":
            out["usdmyr"] = np.log(panel["usdmyr_bnm"])
            out["usdmyr__release"] = panel["usdmyr_bnm__release"]
        elif cov == "pogo":
            palm_usd = derive.myr_t_to_usd_t(panel["palm_mpob"], panel["usdmyr_bnm"])
            diesel_usd = derive.usd_gal_to_usd_t(panel["ulsd_nyh_fred"])
            out["pogo"] = derive.log_ratio(palm_usd, diesel_usd)
            out["pogo__release"] = derive.derived_release(
                panel["palm_mpob__release"],
                panel["usdmyr_bnm__release"],
                panel["ulsd_nyh_fred__release"],
            )
        else:
            raise ValueError(f"unknown covariate {cov!r}")
    return out


def model_frame(
    tables: dict[str, pd.DataFrame],
    origin: pd.Timestamp,
    covariates: list[str],
    target: str = "palm_mpob",
) -> pd.DataFrame:
    """Chronos input for one origin: ``id, timestamp, target`` plus covariate columns.

    Also returns ``<cov>__release`` columns so callers can assert the information set;
    drop them before passing the frame to the model.
    """
    fridays = weekly_calendar(GRID_START, origin.strftime("%Y-%m-%d"))
    needed = {target} | {t for c in covariates for t in COVARIATE_INPUTS[c]}
    panel = align_tables({k: tables[k] for k in needed}, fridays)
    frame = covariate_frame(panel, covariates)
    frame.insert(0, "target", np.log(panel[target]))
    frame.insert(1, "target__release", panel[f"{target}__release"])
    frame = frame[frame["target"].notna()]
    frame.insert(0, "timestamp", frame.index)
    frame.insert(0, "id", target)
    return frame.reset_index(drop=True)


def realized_return(tables: dict, origin: pd.Timestamp, horizon_weeks: int, target: str) -> float:
    """Outcome ``log P[t+h] - log P[t]`` on the aligned Friday grid (NaN if not yet known)."""
    end = origin + pd.Timedelta(weeks=horizon_weeks)
    aligned = to_weekly_asof(tables[target], pd.DatetimeIndex([origin, end]))
    latest_release = pd.to_datetime(tables[target]["release_date"]).max()
    if end > latest_release:
        return float("nan")
    return float(np.log(aligned["value"].iloc[1]) - np.log(aligned["value"].iloc[0]))
