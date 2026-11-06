"""Screen candidate drivers for one target: Granger causality and cross-correlation.

Every driver-vs-target statistic runs on weekly as-of values from
:func:`undercurrent.data.weekly.load_weekly` (week t = latest value released by Friday t),
turned into weekly changes: log differences for series that are always positive, plain
differences for the others (Nino 3.4, rainfall, spreads), as the registry's ``positive``
flag says. A driver value at lag k >= 1 was therefore public before the target change it
is paired with, so every "driver leads" result is usable at forecast time. Only the
driver-to-driver correlations (``driver_corr.csv``) align by observation week instead.

Three windows are reported:

- ``selection``: before the first backtest origin (default 2016-01-01). Drivers
  should be chosen on this window only; choosing them on the backtest period
  lets the evaluation data steer the model design.
- ``evaluation``: from the first origin on, descriptive only.
- ``full``: the whole common span, for reference.

Every table works on each (target, driver) pair's own complete weeks, so a short
driver never shrinks another driver's sample. A pair with fewer than ``MIN_WEEKS``
weeks in a window (e.g. ``usd_broad``, first published in 2019, has none before the
split) gets NaN statistics and ``note == "too short"``; it never borrows weeks from
another window.

Outputs (``results/driver_screening/<target>/``, gitignored):

- ``granger.csv``: does adding p lags of the driver change improve an AR(p)
  model of the target change? Wald test on the driver lags with HC3 standard
  errors (robust to the volatility bursts of 2008, 2020 and 2022), for fixed p
  and for p chosen by BIC; Holm-adjusted across drivers within each window and p.
- ``ccf.csv``: correlation of the target change at t with the driver change at
  t - k, k = -13..13 (k > 0: driver leads), raw and after prewhitening both
  series with an AR filter fitted to the driver (Box-Jenkins), with the
  +/- 1.96 / sqrt(n) band.
- ``lagged_corr.csv``: corr(target change at t, driver change at t - k), k = 1..8,
  with a moving-block bootstrap 95% interval (block 4, 5000 resamples) over the pairs.
- ``driver_corr.csv``: selection-window correlation of every pair of drivers' weekly
  changes, with the same bootstrap interval, to spot near-duplicates. These compare
  drivers only, so each driver is placed in the week its values describe
  (:func:`observation_week_changes`), not the week they were released: two drivers
  with different release lags would otherwise show the same move in different weeks.
- ``predictive_h4.csv``: the project's h = 4 target (4-week change) regressed
  on the driver's past 4-week change, overlapping weekly data. The 95% interval
  and the two-sided p-value come from a moving-block bootstrap of the regression
  rows (blocks of ``H4_BLOCK`` = 8 rows, 5000 resamples); Holm-adjusted across
  drivers within each window. In the selection window a row is kept only if its
  4 forward weeks also end before the split, so no evaluation-period change
  reaches driver selection.

Usage
-----
::

    python -m undercurrent.analysis.driver_screening
    python -m undercurrent.analysis.driver_screening --target soybean_oil \\
        --drivers diesel_gulf natural_gas brl_usd cny_usd
    python -m undercurrent.analysis.driver_screening --target palm_oil_usd \\
        --drivers brent ulsd_nyh_fred usdmyr_bnm cny_usd
"""

from __future__ import annotations

import argparse
import itertools

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
from statsmodels.tsa.ar_model import ar_select_order

from undercurrent.backtest.evaluate import SEED, block_indices
from undercurrent.data.schema import read_clean
from undercurrent.data.weekly import WEEK_FREQ, load_registry, load_weekly
from undercurrent.paths import REPO_ROOT, RESULTS_DIR

DEFAULT_TARGET = "soybean_oil"
DEFAULT_DRIVERS = ["diesel_gulf", "natural_gas", "brl_usd", "cny_usd"]
DEFAULT_SPLIT = "2016-01-01"

FIXED_LAGS = (1, 2, 4, 8, 13)
MAX_LAG = 13
CCF_MAX_LAG = 13
CORR_LAGS = range(1, 9)
HORIZON = 4
# Bootstrap block for the h = 4 regression rows: 8 weekly rows, twice the 4-week horizon,
# so most of the overlap between consecutive 4-week returns stays inside a block.
H4_BLOCK = 8
#: Horizons (weeks) of the predictive regression in the driver study; 4 is the primary one.
HORIZONS = (1, 4, 8, 13)


def horizon_block(horizon: int) -> int:
    """Bootstrap block for an h-week regression: twice the horizon, and at least 4 rows.

    Twice the horizon keeps most of the overlap between consecutive h-week changes inside a
    block (8 for h = 4, as ``H4_BLOCK``); the floor of 4 matches the weekly correlations.
    """
    return max(4, 2 * horizon)


MIN_WEEKS = 104
TOO_SHORT = "too short"
WINDOWS = ("selection", "evaluation", "full")

OUT_DIR = RESULTS_DIR / "driver_screening"


def _change(levels: pd.Series, positive: bool) -> pd.Series:
    """Week-on-week change: log difference for a positive series, plain difference otherwise."""
    return (np.log(levels) if positive else levels).diff()


def weekly_changes(target: str, drivers: list[str]) -> pd.DataFrame:
    """Weekly changes of the target and each driver on the target's Fridays.

    The transform comes from the registry: a log difference where ``positive`` is true,
    a plain difference otherwise. Missing weeks stay NaN; each table drops them per
    (target, driver) pair.
    """
    registry = load_registry()
    levels = load_weekly(target, registry)["value"].rename(target).to_frame()
    for driver in drivers:
        levels[driver] = load_weekly(driver, registry, weeks=levels.index)["value"]
    return pd.DataFrame(
        {name: _change(levels[name], registry[name].get("positive", True)) for name in levels}
    )


def clean_table(series_id: str, registry: dict) -> pd.DataFrame:
    """The series' contract table (``series_id, observation_date, value, release_date``)."""
    spec = registry[series_id]
    frame = read_clean(REPO_ROOT / spec["path"], positive=spec.get("positive", True))
    return frame[frame["series_id"] == series_id]


def observation_week_changes(series_ids: list[str]) -> pd.DataFrame:
    """Weekly changes by observation week, to compare drivers with each other.

    Each series' last value in each Friday-ending week of its ``observation_date`` (the
    registry's ``weekly_agg``), whatever its release date, then the same change as
    :func:`weekly_changes`. Two drivers that move together on the same days therefore
    land in the same week even when one is released days after the other. Not for
    forecasting: a week's value here may have been released after that Friday.
    """
    registry = load_registry()
    changes = {}
    for series_id in series_ids:
        spec = registry[series_id]
        values = clean_table(series_id, registry).set_index("observation_date")["value"]
        levels = values.resample(WEEK_FREQ).agg(spec.get("weekly_agg", "last"))
        changes[series_id] = _change(levels, spec.get("positive", True))
    return pd.DataFrame(changes)


def windows(
    index: pd.DatetimeIndex, split: pd.Timestamp, names: tuple[str, ...] = WINDOWS
) -> dict[str, pd.DatetimeIndex]:
    """Selection (before ``split``), evaluation (from ``split``) and full windows.

    ``names`` picks which of them to return, in that order.
    """
    every = {
        "selection": index[index < split],
        "evaluation": index[index >= split],
        "full": index,
    }
    return {name: every[name] for name in names}


def _pair(changes: pd.DataFrame, target: str, driver: str) -> pd.DataFrame:
    """The target and driver changes on the weeks where both exist."""
    return changes[[target, driver]].dropna()


def _holm(p_values: pd.Series) -> pd.DataFrame:
    """Holm-adjusted p-values (``p_holm``) and the size of the family (``holm_tests``).

    NaN entries (too-short pairs) stay NaN and are left out of the family.
    """
    valid = p_values.notna()
    out = pd.DataFrame({"p_holm": np.nan, "holm_tests": int(valid.sum())}, index=p_values.index)
    if valid.any():
        out.loc[valid, "p_holm"] = multipletests(p_values[valid], method="holm")[1]
    return out


def _holm_within(table: pd.DataFrame, keys: list) -> pd.DataFrame:
    """:func:`_holm` of ``table["p_value"]`` within each group of ``keys``, in table order."""
    groups = table.groupby(keys, dropna=False)["p_value"]
    return pd.concat([_holm(p_values) for _, p_values in groups]).reindex(table.index)


def _lags(series: pd.Series, p: int, name: str) -> pd.DataFrame:
    return pd.concat({f"{name}_l{i}": series.shift(i) for i in range(1, p + 1)}, axis=1)


def granger_test(y: pd.Series, x: pd.Series, p: int, rows: pd.DatetimeIndex) -> dict[str, float]:
    """HC3 Wald test that p lags of ``x`` add nothing to an AR(p) model of ``y``.

    Lags are taken from the full series, then the regression is restricted to
    ``rows``, so the first weeks of a window still see the weeks just before it.
    Returns the Wald statistic, p-value, number of rows and the BIC of the
    unrestricted model.
    """
    exog = sm.add_constant(pd.concat([_lags(y, p, "y"), _lags(x, p, "x")], axis=1).loc[rows])
    fit = sm.OLS(y.loc[rows], exog).fit(cov_type="HC3")
    restriction = np.zeros((p, exog.shape[1]))
    for row, col in enumerate(f"x_l{i}" for i in range(1, p + 1)):
        restriction[row, exog.columns.get_loc(col)] = 1.0
    wald = fit.wald_test(restriction, scalar=True)
    return {
        "stat": float(wald.statistic),
        "p_value": float(wald.pvalue),
        "n": int(fit.nobs),
        "bic": float(fit.bic),
    }


def granger_table(
    changes: pd.DataFrame, target: str, split: pd.Timestamp, names: tuple[str, ...] = WINDOWS
) -> pd.DataFrame:
    """Granger tests for every driver, window and lag order (fixed and BIC-chosen).

    Each driver is tested on its own pair rows. Within a pair all lag orders use the
    same rows (those with ``MAX_LAG`` weeks of history), so their BICs are comparable.
    ``names`` limits the windows computed.
    """
    rows = []
    for driver in changes.columns.drop(target):
        pair = _pair(changes, target, driver)
        for window, index in windows(pair.index[MAX_LAG:], split, names).items():
            base = {"window": window, "driver": driver}
            if len(index) < MIN_WEEKS:
                nan = {"stat": np.nan, "p_value": np.nan, "n": len(index), "note": TOO_SHORT}
                rows += [base | {"lag_rule": "fixed", "lags": p} | nan for p in FIXED_LAGS]
                rows.append(base | {"lag_rule": "bic", "lags": np.nan} | nan)
                continue
            by_lag = {
                p: granger_test(pair[target], pair[driver], p, index) for p in range(1, MAX_LAG + 1)
            }
            bic_lag = min(by_lag, key=lambda p: by_lag[p]["bic"])
            chosen = [("fixed", p) for p in FIXED_LAGS] + [("bic", bic_lag)]
            for rule, p in chosen:
                rows.append(
                    base
                    | {"lag_rule": rule, "lags": p}
                    | {k: by_lag[p][k] for k in ("stat", "p_value", "n")}
                    | {"note": ""}
                )
    table = pd.DataFrame(rows)
    # Holm across drivers; for the BIC rule the drivers may sit at different lag orders.
    keys = ["window", "lag_rule", table["lags"].where(table["lag_rule"] == "fixed", 0)]
    table[["p_holm", "holm_tests"]] = _holm_within(table, keys)
    return table


def prewhiten(y: pd.Series, x: pd.Series) -> tuple[pd.Series, pd.Series, int]:
    """Filter both series with the AR model BIC selects for ``x`` (Box-Jenkins)."""
    order = ar_select_order(x.to_numpy(), maxlag=8, ic="bic", trend="c").ar_lags
    p = max(order) if order else 0
    if p == 0:
        return y - y.mean(), x - x.mean(), 0
    fit = sm.OLS(x, sm.add_constant(_lags(x, p, "x")), missing="drop").fit()
    phi = fit.params.drop("const").to_numpy()

    def apply(s: pd.Series) -> pd.Series:
        s = s - s.mean()
        return s - sum(phi[i] * s.shift(i + 1) for i in range(p))

    return apply(y), apply(x), p


def ccf_table(changes: pd.DataFrame, target: str, split: pd.Timestamp) -> pd.DataFrame:
    """corr(target_t, driver_{t-k}) for k = -13..13, raw and prewhitened."""
    rows = []
    lags = range(-CCF_MAX_LAG, CCF_MAX_LAG + 1)
    for driver in changes.columns.drop(target):
        pair = _pair(changes, target, driver)
        for window, index in windows(pair.index, split).items():
            base = {"window": window, "driver": driver}
            if len(index) < MIN_WEEKS:
                nan = dict.fromkeys(("corr_raw", "corr_prewhitened", "band"), np.nan)
                nan |= {"n": len(index), "prewhiten_ar_order": np.nan, "note": TOO_SHORT}
                rows += [base | {"lag": k} | nan for k in lags]
                continue
            y, x = pair.loc[index, target], pair.loc[index, driver]
            y_w, x_w, ar_order = prewhiten(y, x)
            for k in lags:
                n = int(pd.concat([y_w, x_w.shift(k)], axis=1).dropna().shape[0])
                rows.append(
                    base
                    | {
                        "lag": k,
                        "corr_raw": y.corr(x.shift(k)),
                        "corr_prewhitened": y_w.corr(x_w.shift(k)),
                        "band": 1.96 / np.sqrt(n),
                        "n": n,
                        "prewhiten_ar_order": ar_order,
                        "note": "",
                    }
                )
    return pd.DataFrame(rows)


def bootstrap_corr_ci(
    y: np.ndarray, x: np.ndarray, n_boot: int, block: int, seed: int
) -> tuple[float, float]:
    """2.5 and 97.5 percentiles of the correlation over block-resampled (y, x) row pairs."""
    idx = block_indices(len(y), block, n_boot, seed)
    ys, xs = y[idx], x[idx]
    ys, xs = ys - ys.mean(axis=1, keepdims=True), xs - xs.mean(axis=1, keepdims=True)
    corr = (ys * xs).sum(axis=1) / np.sqrt((ys**2).sum(axis=1) * (xs**2).sum(axis=1))
    lo, hi = np.percentile(corr, [2.5, 97.5])
    return float(lo), float(hi)


def lagged_corr_table(
    changes: pd.DataFrame,
    target: str,
    split: pd.Timestamp,
    lags: range | list[int] = CORR_LAGS,
    n_boot: int = 5000,
    block: int = 4,
    seed: int = SEED,
    names: tuple[str, ...] = WINDOWS,
) -> pd.DataFrame:
    """corr(target change at t, driver change at t - lag) with a block-bootstrap 95% interval.

    The rows are the (target_t, driver_{t-lag}) pairs for t in the window; the bootstrap
    resamples those pair rows in blocks, so the interval keeps their serial dependence.
    ``names`` limits the windows computed.
    """
    rows = []
    for driver in changes.columns.drop(target):
        pair_index = _pair(changes, target, driver).index
        for window, index in windows(pair_index, split, names).items():
            for lag in lags:
                data = pd.concat(
                    [changes[target], changes[driver].shift(lag)], axis=1, keys=["y", "x"]
                )
                data = data.loc[index].dropna()
                row = {"window": window, "driver": driver, "lag": lag, "n": len(data)}
                if len(data) < MIN_WEEKS:
                    nan = dict.fromkeys(("corr", "ci_low", "ci_high"), np.nan)
                    rows.append(row | nan | {"note": TOO_SHORT})
                    continue
                y, x = data["y"].to_numpy(), data["x"].to_numpy()
                ci_low, ci_high = bootstrap_corr_ci(y, x, n_boot, block, seed)
                rows.append(
                    row
                    | {"corr": float(np.corrcoef(y, x)[0, 1]), "ci_low": ci_low}
                    | {"ci_high": ci_high, "note": ""}
                )
    return pd.DataFrame(rows)


def driver_corr_table(
    changes: pd.DataFrame,
    drivers: list[str],
    start: pd.Timestamp,
    split: pd.Timestamp,
    n_boot: int = 5000,
    block: int = 4,
    seed: int = SEED,
) -> pd.DataFrame:
    """Correlation of every pair of drivers, with a block-bootstrap 95% interval.

    ``changes`` comes from :func:`observation_week_changes`. The window runs from the
    Friday ``start`` to the last Friday before ``split``; each pair uses the weeks where
    both drivers have a change (``n``), and a pair with fewer than ``MIN_WEEKS`` of them
    gets NaN and ``note == "too short"``. One row per pair (``driver``, ``other``), in the
    order of ``drivers``. The shortlist rule (``docs/decisions.md``) calls a pair with
    |corr| of 0.7 or more a near-duplicate.
    """
    window = changes.loc[(changes.index >= start) & (changes.index < split)]
    rows = []
    for driver, other in itertools.combinations(drivers, 2):
        data = window[[driver, other]].dropna()
        row = {"driver": driver, "other": other, "n": len(data)}
        if len(data) < MIN_WEEKS:
            nan = dict.fromkeys(("corr", "ci_low", "ci_high"), np.nan)
            rows.append(row | nan | {"note": TOO_SHORT})
            continue
        x, y = data[driver].to_numpy(), data[other].to_numpy()
        ci_low, ci_high = bootstrap_corr_ci(x, y, n_boot, block, seed)
        rows.append(
            row
            | {"corr": float(np.corrcoef(x, y)[0, 1]), "ci_low": ci_low}
            | {"ci_high": ci_high, "note": ""}
        )
    columns = ["driver", "other", "n", "corr", "ci_low", "ci_high", "note"]
    return pd.DataFrame(rows, columns=columns)


def _slopes(y: np.ndarray, x: np.ndarray) -> np.ndarray:
    """OLS slope of ``y`` on ``x`` with an intercept, along the last axis (one per row)."""
    yc = y - y.mean(axis=-1, keepdims=True)
    xc = x - x.mean(axis=-1, keepdims=True)
    return (xc * yc).sum(axis=-1) / (xc**2).sum(axis=-1)


def _r2(y: np.ndarray, x: np.ndarray) -> np.ndarray:
    """R squared of the OLS line of ``y`` on ``x`` (squared correlation), along the last axis."""
    yc = y - y.mean(axis=-1, keepdims=True)
    xc = x - x.mean(axis=-1, keepdims=True)
    return (xc * yc).sum(axis=-1) ** 2 / ((xc**2).sum(axis=-1) * (yc**2).sum(axis=-1))


def _bootstrap_slope(
    y: np.ndarray, x: np.ndarray, n_boot: int, block: int, seed: int
) -> tuple[float, float, float, float, float]:
    """95% intervals of the slope and R squared, and the slope's two-sided p-value.

    Both come from the same block-resampled (y, x) rows. Each interval is the 2.5 and 97.5
    percentiles of the resampled values; the p-value is 2 x min(share of slopes <= 0,
    share >= 0), capped at 1. Returns ``(lo, hi, p_value, r2_lo, r2_hi)``.
    """
    idx = block_indices(len(y), block, n_boot, seed)
    slopes = _slopes(y[idx], x[idx])
    lo, hi = np.percentile(slopes, [2.5, 97.5])
    p_value = min(1.0, 2 * min(np.mean(slopes <= 0), np.mean(slopes >= 0)))
    r2_lo, r2_hi = np.percentile(_r2(y[idx], x[idx]), [2.5, 97.5])
    return float(lo), float(hi), float(p_value), float(r2_lo), float(r2_hi)


def predictive_h4_table(
    changes: pd.DataFrame,
    target: str,
    split: pd.Timestamp,
    n_boot: int = 5000,
    block: int = H4_BLOCK,
    seed: int = SEED,
    names: tuple[str, ...] = WINDOWS,
) -> pd.DataFrame:
    """The h = 4 case of :func:`predictive_table` (the project's primary horizon)."""
    return predictive_table(changes, target, split, HORIZON, n_boot, block, seed, names)


def regression_rows(changes: pd.DataFrame, target: str, driver: str, horizon: int) -> pd.DataFrame:
    """Regression rows by Friday: ``y`` = the target's next h weeks, ``x`` = the driver's past h."""
    forward = changes[target].rolling(horizon).sum().shift(-horizon)
    past = changes[driver].rolling(horizon).sum()
    return pd.concat([forward.rename("y"), past.rename("x")], axis=1).dropna()


def predictive_fit(y: np.ndarray, x: np.ndarray, n_boot: int, block: int, seed: int) -> dict:
    """Slope and R squared of ``y`` on ``x`` with their block-bootstrap intervals and p-value."""
    ci_low, ci_high, p_value, r2_low, r2_high = _bootstrap_slope(y, x, n_boot, block, seed)
    return {
        "beta": float(_slopes(y, x)),
        "ci_low": ci_low,
        "ci_high": ci_high,
        "p_value": p_value,
        "r2": float(_r2(y, x)),
        "r2_low": r2_low,
        "r2_high": r2_high,
        "n": len(y),
    }


def predictive_table(
    changes: pd.DataFrame,
    target: str,
    split: pd.Timestamp,
    horizon: int,
    n_boot: int = 5000,
    block: int | None = None,
    seed: int = SEED,
    names: tuple[str, ...] = WINDOWS,
) -> pd.DataFrame:
    """h-week-ahead target change on the driver's past h-week change, block-bootstrap interval.

    ``beta`` is the OLS slope on the window's rows. The rows (y = the target's next
    ``horizon``-week change, x = the driver's past ``horizon``-week change) are resampled in
    moving blocks of ``block`` rows (default :func:`horizon_block`); ``ci_low`` and
    ``ci_high`` are the 2.5 and 97.5 percentiles of the resampled slopes, and ``p_value`` is
    two-sided. The ``horizon`` column records h. ``r2`` is the share of the variance of y the line
    explains, with ``r2_low`` and ``r2_high`` from the same resamples. Holm-adjusted across
    drivers within each window: ``p_holm``, with the number of drivers in the adjustment in
    ``holm_tests``. ``names`` limits the windows computed.
    """
    block = horizon_block(horizon) if block is None else block
    rows = []
    for driver in changes.columns.drop(target):
        data = regression_rows(changes, target, driver, horizon)
        for window, index in windows(data.index, split, names).items():
            if window == "selection":
                index = index[index + pd.Timedelta(weeks=horizon) < split]
            base = {"window": window, "driver": driver, "horizon": horizon}
            if len(index) < MIN_WEEKS:
                keys = ("beta", "ci_low", "ci_high", "p_value", "r2", "r2_low", "r2_high")
                nan = dict.fromkeys(keys, np.nan)
                rows.append(base | nan | {"n": len(index), "note": TOO_SHORT})
                continue
            y, x = data.loc[index, "y"].to_numpy(), data.loc[index, "x"].to_numpy()
            rows.append(base | predictive_fit(y, x, n_boot, block, seed) | {"note": ""})
    table = pd.DataFrame(rows)
    table[["p_holm", "holm_tests"]] = _holm_within(table, ["window"])
    return table


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Granger and cross-correlation driver screen.")
    parser.add_argument("--target", default=DEFAULT_TARGET)
    parser.add_argument("--drivers", nargs="+", default=DEFAULT_DRIVERS)
    parser.add_argument(
        "--split", default=DEFAULT_SPLIT, help="First backtest origin; selection window ends here."
    )
    return parser.parse_args()


def main() -> None:
    """Run the screen and write the tables."""
    args = parse_args()
    split = pd.Timestamp(args.split)
    changes = weekly_changes(args.target, args.drivers)

    out_dir = OUT_DIR / args.target
    out_dir.mkdir(parents=True, exist_ok=True)
    tables = {
        "granger": granger_table(changes, args.target, split),
        "ccf": ccf_table(changes, args.target, split),
        "lagged_corr": lagged_corr_table(changes, args.target, split),
        "predictive_h4": predictive_h4_table(changes, args.target, split),
    }
    for name, table in tables.items():
        table.to_csv(out_dir / f"{name}.csv", index=False)
    by_observation = observation_week_changes(args.drivers)
    pairs = driver_corr_table(by_observation, args.drivers, changes.index[0], split)
    pairs.to_csv(out_dir / "driver_corr.csv", index=False)

    observed = changes.dropna(subset=[args.target])
    first, last = observed.index.min().date(), observed.index.max().date()
    print(
        f"{args.target}: weekly changes {first} -> {last} ({len(observed)} weeks), "
        f"split {split.date()}"
    )
    for row in tables["predictive_h4"].query("note == @TOO_SHORT").itertuples():
        print(f"  {row.driver}: {TOO_SHORT} in the {row.window} window ({row.n} weeks)")
    granger = tables["granger"]
    bic = granger[granger["lag_rule"] == "bic"].pivot(
        index="driver", columns="window", values=["lags", "p_value", "p_holm"]
    )
    print("\nGranger, BIC-chosen lag order (HC3 Wald):")
    print(bic.round(4).to_string())
    print(f"\nWrote {', '.join(f'{n}.csv' for n in tables)}, driver_corr.csv to {out_dir}")


if __name__ == "__main__":
    main()
