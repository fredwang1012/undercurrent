"""Screen candidate drivers for one target: Granger causality and cross-correlation.

Everything runs on weekly as-of values from :func:`undercurrent.data.weekly.load_weekly`
(week t = latest value released by Friday t), turned into weekly log returns. A
driver value at lag k >= 1 was therefore public before the target return it is
paired with, so every "driver leads" result is usable at forecast time.

Three windows are reported:

- ``selection``: before the first backtest origin (default 2016-01-01). Drivers
  should be chosen on this window only; choosing them on the backtest period
  lets the evaluation data steer the model design.
- ``evaluation``: from the first origin on, descriptive only.
- ``full``: the whole common span, for reference.

Outputs (``results/driver_screening/<target>/``, gitignored):

- ``granger.csv``: does adding p lags of the driver return improve an AR(p)
  model of the target return? Wald test on the driver lags with HC3 standard
  errors (robust to the volatility bursts of 2008, 2020 and 2022), for fixed p
  and for p chosen by BIC; Holm-adjusted across drivers within each window and p.
- ``ccf.csv``: correlation of the target return at t with the driver return at
  t - k, k = -13..13 (k > 0: driver leads), raw and after prewhitening both
  series with an AR filter fitted to the driver (Box-Jenkins), with the
  +/- 1.96 / sqrt(n) band.
- ``predictive_h4.csv``: the project's h = 4 target (4-week log return) regressed
  on the driver's past 4-week log return, overlapping weekly data, Newey-West
  standard errors with 4 lags; Holm-adjusted across drivers within each window.
  In the selection window a row is kept only if its 4 forward weeks also end
  before the split, so no evaluation-period return reaches driver selection.

Usage
-----
::

    python -m undercurrent.analysis.driver_screening
    python -m undercurrent.analysis.driver_screening --target soybean_oil \\
        --drivers diesel_gulf natural_gas brl_usd cny_usd
    python -m undercurrent.analysis.driver_screening --target palm_oil_usd \\
        --drivers brent ulsd_nyh_fred usdmyr_bnm cny_usd

A driver with no value before the split (e.g. ``usd_broad``, first published in
2019) has no selection window and is rejected.
"""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
from statsmodels.tsa.ar_model import ar_select_order

from undercurrent.data.weekly import load_weekly
from undercurrent.paths import RESULTS_DIR

DEFAULT_TARGET = "soybean_oil"
DEFAULT_DRIVERS = ["diesel_gulf", "natural_gas", "brl_usd", "cny_usd"]
DEFAULT_SPLIT = "2016-01-01"

FIXED_LAGS = (1, 2, 4, 8, 13)
MAX_LAG = 13
CCF_MAX_LAG = 13
HORIZON = 4

OUT_DIR = RESULTS_DIR / "driver_screening"


def weekly_returns(
    target: str, drivers: list[str], split: pd.Timestamp | None = None
) -> pd.DataFrame:
    """Weekly log returns of the target and each driver on the target's Fridays.

    With ``split``, every series must have a value before it, or it has no selection window.
    """
    levels = load_weekly(target)["value"].rename(target).to_frame()
    for driver in drivers:
        levels[driver] = load_weekly(driver, weeks=levels.index)["value"]
    non_positive = [c for c in levels.columns if (levels[c] <= 0).any()]
    if non_positive:
        raise ValueError(f"log returns need positive levels; not positive: {non_positive}")
    if split is not None:
        late = [c for c in levels.columns if levels.loc[levels.index < split, c].dropna().empty]
        if late:
            raise ValueError(f"no values before {split.date()}, so no selection window: {late}")
    return np.log(levels).diff().dropna()


def windows(index: pd.DatetimeIndex, split: pd.Timestamp) -> dict[str, pd.DatetimeIndex]:
    """Selection (before ``split``), evaluation (from ``split``) and full windows."""
    return {
        "selection": index[index < split],
        "evaluation": index[index >= split],
        "full": index,
    }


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


def granger_table(returns: pd.DataFrame, target: str, split: pd.Timestamp) -> pd.DataFrame:
    """Granger tests for every driver, window and lag order (fixed and BIC-chosen).

    All lag orders use the same rows (those with ``MAX_LAG`` weeks of history),
    so their BICs are comparable.
    """
    usable = returns.index[MAX_LAG:]
    rows = []
    for window, index in windows(usable, split).items():
        for driver in returns.columns.drop(target):
            by_lag = {
                p: granger_test(returns[target], returns[driver], p, index)
                for p in range(1, MAX_LAG + 1)
            }
            bic_lag = min(by_lag, key=lambda p: by_lag[p]["bic"])
            chosen = [("fixed", p) for p in FIXED_LAGS] + [("bic", bic_lag)]
            for rule, p in chosen:
                rows.append(
                    {"window": window, "driver": driver, "lag_rule": rule, "lags": p}
                    | {k: by_lag[p][k] for k in ("stat", "p_value", "n")}
                )
    table = pd.DataFrame(rows)
    # Holm across drivers; for the BIC rule the drivers may sit at different lag orders.
    table["p_holm"] = table.groupby(
        ["window", "lag_rule", table["lags"].where(table["lag_rule"] == "fixed", 0)]
    )["p_value"].transform(lambda p: multipletests(p, method="holm")[1])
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


def ccf_table(returns: pd.DataFrame, target: str, split: pd.Timestamp) -> pd.DataFrame:
    """corr(target_t, driver_{t-k}) for k = -13..13, raw and prewhitened."""
    rows = []
    for window, index in windows(returns.index, split).items():
        for driver in returns.columns.drop(target):
            y, x = returns.loc[index, target], returns.loc[index, driver]
            y_w, x_w, ar_order = prewhiten(y, x)
            for k in range(-CCF_MAX_LAG, CCF_MAX_LAG + 1):
                raw = y.corr(x.shift(k))
                white = y_w.corr(x_w.shift(k))
                n = int(pd.concat([y_w, x_w.shift(k)], axis=1).dropna().shape[0])
                rows.append(
                    {
                        "window": window,
                        "driver": driver,
                        "lag": k,
                        "corr_raw": raw,
                        "corr_prewhitened": white,
                        "band": 1.96 / np.sqrt(n),
                        "n": n,
                        "prewhiten_ar_order": ar_order,
                    }
                )
    return pd.DataFrame(rows)


def predictive_h4_table(returns: pd.DataFrame, target: str, split: pd.Timestamp) -> pd.DataFrame:
    """4-week-ahead target return on the driver's past 4-week return, Newey-West errors."""
    forward = returns[target].rolling(HORIZON).sum().shift(-HORIZON)
    rows = []
    for window, index in windows(returns.index, split).items():
        if window == "selection":
            index = index[index + pd.Timedelta(weeks=HORIZON) < split]
        for driver in returns.columns.drop(target):
            past = returns[driver].rolling(HORIZON).sum()
            data = pd.concat([forward.rename("y"), past.rename("x")], axis=1).loc[index].dropna()
            fit = sm.OLS(data["y"], sm.add_constant(data["x"])).fit(
                cov_type="HAC", cov_kwds={"maxlags": HORIZON}
            )
            rows.append(
                {
                    "window": window,
                    "driver": driver,
                    "beta": float(fit.params["x"]),
                    "t_stat": float(fit.tvalues["x"]),
                    "p_value": float(fit.pvalues["x"]),
                    "r2": float(fit.rsquared),
                    "n": int(fit.nobs),
                }
            )
    table = pd.DataFrame(rows)
    table["p_holm"] = table.groupby("window")["p_value"].transform(
        lambda p: multipletests(p, method="holm")[1]
    )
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
    """Run the screen and write the three tables."""
    args = parse_args()
    split = pd.Timestamp(args.split)
    returns = weekly_returns(args.target, args.drivers, split)

    out_dir = OUT_DIR / args.target
    out_dir.mkdir(parents=True, exist_ok=True)
    tables = {
        "granger": granger_table(returns, args.target, split),
        "ccf": ccf_table(returns, args.target, split),
        "predictive_h4": predictive_h4_table(returns, args.target, split),
    }
    for name, table in tables.items():
        table.to_csv(out_dir / f"{name}.csv", index=False)

    first, last = returns.index.min().date(), returns.index.max().date()
    print(
        f"{args.target}: weekly returns {first} -> {last} ({len(returns)} weeks), "
        f"split {split.date()}"
    )
    granger = tables["granger"]
    bic = granger[granger["lag_rule"] == "bic"].pivot(
        index="driver", columns="window", values=["lags", "p_value", "p_holm"]
    )
    print("\nGranger, BIC-chosen lag order (HC3 Wald):")
    print(bic.round(4).to_string())
    print(f"\nWrote {', '.join(f'{n}.csv' for n in tables)} to {out_dir}")


if __name__ == "__main__":
    main()
