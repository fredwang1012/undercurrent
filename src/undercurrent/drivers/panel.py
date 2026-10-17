"""Build the point-in-time weekly inputs (target and drivers) for the driver study.

Everything here starts from raw long tables. Each Friday only uses rows with
``release_date <= Friday``, so cutting the weekly series at an origin ``t`` gives the
history known then. Derived series (POGO) are computed from aligned inputs and carry
``release = max(input releases)``.
"""

from __future__ import annotations

import re

import numpy as np
import pandas as pd

from undercurrent.data.weekly import align_tables, weekly_calendar
from undercurrent.drivers import controls, derive

GRID_START = "2008-01-04"  # first Friday of the MPOB history

#: raw tables each covariate needs
COVARIATE_INPUTS = {
    "brent": ["brent"],
    "pogo": ["palm_oil", "usdmyr_bnm", "ulsd_nyh_fred"],
}
#: single-series exploratory drivers: covariate -> (table, transform). A ``_lag<k>`` suffix
#: (e.g. ``nino34_lag26``) shifts the weekly series by k weeks, which stays causal.
SIMPLE_COVARIATES = {
    "nino34": ("nino34", None),  # SST anomaly, deg C (can be negative)
    "rain_palm": ("rain_palm", None),  # mm/day, palm-belt weekly mean
    "freight_ppi": ("freight_ppi", "log"),
    "soyoil_imf": ("soyoil_imf", "log"),  # USD/t, monthly
    "soyoil_iowa": ("soyoil_iowa", "log"),  # US cents/lb, weekly, 2018-11 onward
}
_LAG = re.compile(r"^(?P<base>.+)_lag(?P<k>\d+)$")


def _split_lag(cov: str) -> tuple[str, int]:
    match = _LAG.match(cov)
    return (match["base"], int(match["k"])) if match else (cov, 0)


def inputs_for(cov: str) -> list[str]:
    """Raw tables a covariate needs."""
    base, _ = _split_lag(cov)
    if base in SIMPLE_COVARIATES:
        return [SIMPLE_COVARIATES[base][0]]
    return COVARIATE_INPUTS[base]


#: raw tables a negative control replaces (the new drivers only; never the target)
CONTROLLED_INPUTS = ["usdmyr_bnm", "ulsd_nyh_fred"]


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
            out["brent"] = np.log(panel["brent"])
            out["brent__release"] = panel["brent__release"]
        elif cov == "pogo":
            palm_usd = derive.myr_t_to_usd_t(panel["palm_oil"], panel["usdmyr_bnm"])
            diesel_usd = derive.usd_gal_to_usd_t(panel["ulsd_nyh_fred"])
            out["pogo"] = derive.log_ratio(palm_usd, diesel_usd)
            out["pogo__release"] = derive.derived_release(
                panel["palm_oil__release"],
                panel["usdmyr_bnm__release"],
                panel["ulsd_nyh_fred__release"],
            )
        elif _split_lag(cov)[0] in SIMPLE_COVARIATES:
            base, lag = _split_lag(cov)
            table, transform = SIMPLE_COVARIATES[base]
            values = panel[table]
            out[cov] = (np.log(values) if transform == "log" else values).shift(lag)
            out[f"{cov}__release"] = panel[f"{table}__release"].shift(lag)
        else:
            raise ValueError(f"unknown covariate {cov!r}")
    return out


def weekly_inputs(
    tables: dict[str, pd.DataFrame],
    covariates: list[str],
    end: pd.Timestamp,
    target: str = "palm_oil",
) -> tuple[pd.Series, pd.DataFrame | None, pd.DataFrame]:
    """Weekly target prices and driver covariates on the Friday calendar up to ``end``.

    Each Friday holds the latest value released by that Friday, so cutting the result at an
    origin gives exactly the history known then (the tests check this). Covariates are
    already transformed (log level, or log ratio for POGO), so models take them as given.

    Returns
    -------
    prices : pd.Series
        Target price levels, first release onward.
    covariates : pd.DataFrame or None
        One column per driver on the same weeks, ``None`` if no drivers.
    releases : pd.DataFrame
        ``<name>__release`` columns for target and drivers, to assert the information set.
    """
    weeks = weekly_calendar(GRID_START, end)
    needed = {target} | {t for c in covariates for t in inputs_for(c)}
    aligned = align_tables({k: tables[k] for k in needed}, weeks)
    frame = covariate_frame(aligned, covariates)
    prices = aligned[target].dropna()
    release_cols = [c for c in frame.columns if c.endswith("__release")]
    releases = frame[release_cols].assign(**{f"{target}__release": aligned[f"{target}__release"]})
    cov = frame.drop(columns=release_cols).reindex(prices.index) if covariates else None
    return prices, cov, releases.reindex(prices.index)
