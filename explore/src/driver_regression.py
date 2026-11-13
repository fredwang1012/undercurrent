"""Driver model: regression median on same-day futures features + EWMA spread.

Features (chosen on the 2007-07 to 2015-12 selection window only, h = 4 and 13):

- ``basis_level``: log Iowa cash price - log front-month CBOT soybean oil futures;
- ``fut_ret_1w``: last week's log change of the futures price (the weekly cash
  quote lags the futures market);
- ``oil_share_chg4``: 4-week change of the oil share of crush value,
  oil $/bu / (oil $/bu + meal $/bu), oil 11 lb/bu, meal 44 lb/bu.

At each origin, OLS of the h-week log return on these features is fitted on
the weeks whose outcome is already known (week s with s + h <= origin), over an
expanding window or the last ``window`` weeks. The forecast median is the fitted
value at the origin; the spread is the EWMA random walk's
(:class:`random_walk_ewma.RandomWalkEWMA`), shifted to that median.

Needs the futures driver (``futures_column``, default ``soybean_oil_fut``) and, for
``oil_share_chg4``, ``soybean_meal_fut`` in the config.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from random_walk_ewma import RandomWalkEWMA

from undercurrent.models.base import Forecaster, ForecastInput

FEATURES = ["basis_level", "fut_ret_1w", "oil_share_chg4"]


def futures_features(
    cash: pd.Series, covariates: pd.DataFrame, futures_column: str = "soybean_oil_fut"
) -> pd.DataFrame:
    """Feature table on the target's weeks, from levels known at each week.

    ``oil_share_chg4`` needs ``soybean_meal_fut`` and is left out without it.
    """
    log_fut = np.log(covariates[futures_column])
    features = {"basis_level": np.log(cash) - log_fut, "fut_ret_1w": log_fut.diff()}
    if "soybean_meal_fut" in covariates:
        oil = covariates[futures_column] / 100 * 11
        meal = covariates["soybean_meal_fut"] * 0.022
        features["oil_share_chg4"] = (oil / (oil + meal)).diff(4)
    return pd.DataFrame(features)


class DriverRegressionEWMA(Forecaster):
    """OLS median on futures features, EWMA random-walk spread."""

    def __init__(
        self,
        name: str = "driver_regression",
        window: int | None = None,
        halflife: float = 26,
        min_train: int = 156,
        features: list[str] | None = None,
        futures_column: str = "soybean_oil_fut",
    ):
        self.name = name
        self.window = window
        self.features = features or FEATURES
        self.futures_column = futures_column
        self.min_train = min_train
        self.spread_model = RandomWalkEWMA(halflife=halflife)

    def predict(
        self, inputs: list[ForecastInput], horizon: int, quantile_levels: np.ndarray
    ) -> np.ndarray:
        spread = self.spread_model.predict(inputs, horizon, quantile_levels)
        median = spread[:, np.flatnonzero(np.isclose(quantile_levels, 0.5))[0]]
        out = np.empty_like(spread)
        for i, inp in enumerate(inputs):
            if inp.covariates is None:
                raise ValueError(f"{self.name} needs futures drivers in the config")
            cash = inp.target.dropna()
            x = futures_features(
                cash, inp.covariates.reindex(cash.index), self.futures_column
            ).reset_index(drop=True)
            log_p = np.log(cash.to_numpy())
            y = pd.Series(np.r_[log_p[horizon:] - log_p[:-horizon], [np.nan] * horizon])

            # rows whose outcome (h weeks later) is known by the origin, the last row is the origin
            x = x[self.features]
            train = pd.concat([x, y.rename("y")], axis=1).iloc[: len(x) - horizon].dropna()
            if self.window:
                train = train.iloc[-self.window :]
            if len(train) < self.min_train or x.iloc[-1].isna().any():
                raise ValueError(f"{inp.series_id} @ {inp.origin.date()}: not enough history")
            design = np.column_stack([np.ones(len(train)), train[self.features].to_numpy()])
            beta, *_ = np.linalg.lstsq(design, train["y"].to_numpy(), rcond=None)
            mu = beta[0] + x.iloc[-1].to_numpy() @ beta[1:]
            out[i] = spread[i] - median[i] + mu
        return out
