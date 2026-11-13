"""Future-data invariance for the exploration models and the conformal recalibration.

Replacing everything that became known after a cutoff must leave every forecast
made at or before the cutoff bit-identical.

Run from the repository root:
    python -m pytest -p no:cacheprovider explore/tests
"""

import numpy as np
import pandas as pd
import pytest
from conformal import conformal_recalibrate
from garch import GarchRandomWalk
from random_walk_ewma import RandomWalkEWMA

from undercurrent.backtest.rolling_origin import forecast_all_origins
from undercurrent.backtest.scoring import quantile_columns

LEVELS = np.round(np.arange(0.01, 1.0, 0.01), 2)
QCOLS = quantile_columns(LEVELS)
H = 4


def synthetic_prices(n: int = 600, seed: int = 0) -> pd.Series:
    rng = np.random.default_rng(seed)
    weeks = pd.date_range("2005-01-07", periods=n, freq="W-FRI")
    vol = 0.02 * np.exp(np.cumsum(rng.normal(0, 0.05, n)))
    return pd.Series(50 * np.exp(np.cumsum(vol * rng.standard_t(5, n))), index=weeks)


@pytest.mark.parametrize(
    "model",
    [RandomWalkEWMA(halflife=13), GarchRandomWalk(innovations="fhs", n_paths=2000)],
    ids=["ewma", "garch_fhs"],
)
def test_models_ignore_prices_after_cutoff(model):
    prices = synthetic_prices()
    origins = prices.index[300::4]
    cutoff = origins[20]
    altered = prices.copy()
    altered[altered.index > cutoff] *= 3.0

    a = forecast_all_origins(model, {"x": prices}, origins, H, LEVELS, 0)
    b = forecast_all_origins(model, {"x": altered}, origins, H, LEVELS, 0)
    before = a["origin"] <= cutoff
    np.testing.assert_array_equal(a.loc[before, QCOLS], b.loc[before, QCOLS])


def synthetic_table(step_weeks: int, n: int = 200, seed: int = 1) -> pd.DataFrame:
    """Normal forecasts with half the true spread, plus outcomes known h weeks later."""
    rng = np.random.default_rng(seed)
    origins = pd.date_range("2010-01-01", periods=n, freq=f"{7 * step_weeks}D")
    sigma = np.exp(rng.normal(0, 0.3, n)) * 0.05
    z = pd.Series(LEVELS).map(lambda p: float(np.quantile(rng.standard_normal(200_000), p)))
    frame = pd.DataFrame(np.outer(0.5 * sigma, z.to_numpy()), columns=QCOLS)
    frame.insert(0, "series_id", "x")
    frame.insert(1, "model", "narrow")
    frame.insert(2, "origin", origins)
    frame.insert(3, "scored", True)
    frame.insert(4, "y_true", sigma * rng.standard_normal(n))
    return frame


@pytest.mark.parametrize("step_weeks", [1, 4])
@pytest.mark.parametrize("gamma", [0.0, 0.02])
def test_recalibration_ignores_outcomes_known_after_cutoff(step_weeks, gamma):
    table = synthetic_table(step_weeks)
    cutoff = table["origin"].iloc[120]
    known_at = table["origin"] + pd.Timedelta(weeks=H)
    altered = table.copy()
    altered.loc[known_at > cutoff, "y_true"] = 10.0

    a = conformal_recalibrate(table, LEVELS, H, "c", gamma=gamma)
    b = conformal_recalibrate(altered, LEVELS, H, "c", gamma=gamma)
    before = a["origin"] <= cutoff
    np.testing.assert_array_equal(a.loc[before, QCOLS], b.loc[before, QCOLS])
    assert not np.array_equal(a.loc[~before, QCOLS], b.loc[~before, QCOLS])


def test_recalibration_restores_coverage_of_too_narrow_forecasts():
    table = synthetic_table(step_weeks=4, n=400)
    fixed = conformal_recalibrate(table, LEVELS, H, "c")
    late = fixed["origin"] > fixed["origin"].iloc[100]

    def cover80(frame):
        return frame["y_true"].between(frame["q0.1"], frame["q0.9"]).mean()

    assert cover80(table[late]) < 0.6
    assert abs(cover80(fixed[late]) - 0.8) < 0.07
    np.testing.assert_array_equal(fixed["q0.5"], table["q0.5"])


def test_driver_regression_ignores_data_after_cutoff():
    from driver_regression import DriverRegressionEWMA

    prices = synthetic_prices()
    fut = synthetic_prices(seed=2) * prices / prices.iloc[0]
    meal = synthetic_prices(seed=3) * 6
    covariates = pd.DataFrame({"soybean_oil_fut": fut, "soybean_meal_fut": meal})
    origins = prices.index[300::4]
    cutoff = origins[20]
    late = prices.index > cutoff
    prices_b, cov_b = prices.copy(), covariates.copy()
    prices_b[late] *= 3.0
    cov_b.loc[late] *= 0.5

    model = DriverRegressionEWMA()
    a = forecast_all_origins(model, {"x": prices}, origins, H, LEVELS, 0, {"x": covariates})
    b = forecast_all_origins(model, {"x": prices_b}, origins, H, LEVELS, 0, {"x": cov_b})
    before = a["origin"] <= cutoff
    np.testing.assert_array_equal(a.loc[before, QCOLS], b.loc[before, QCOLS])


@pytest.mark.parametrize("step_weeks", [1, 4])
def test_bps_synthesis_ignores_outcomes_known_after_cutoff(step_weeks):
    from synthesis import bps_synthesis

    scale = synthetic_table(step_weeks)
    agent = scale.copy()
    rng = np.random.default_rng(5)
    agent[QCOLS] = agent[QCOLS].to_numpy() + rng.normal(0, 0.02, (len(agent), 1))
    agent["model"] = "agent"
    tables = {"scale": scale, "agent": agent}
    cutoff = scale["origin"].iloc[120]
    known_at = scale["origin"] + pd.Timedelta(weeks=H)
    altered = {k: v.copy() for k, v in tables.items()}
    for v in altered.values():
        v.loc[known_at > cutoff, "y_true"] = 10.0

    a = bps_synthesis(tables, ["agent"], "scale", LEVELS, H, "bps")
    b = bps_synthesis(altered, ["agent"], "scale", LEVELS, H, "bps")
    before = a["origin"] <= cutoff
    np.testing.assert_array_equal(a.loc[before, QCOLS], b.loc[before, QCOLS])
    assert not np.array_equal(a.loc[~before, QCOLS], b.loc[~before, QCOLS])
