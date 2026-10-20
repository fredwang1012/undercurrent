import numpy as np
import pandas as pd
import pytest

from undercurrent.models.base import ForecastInput
from undercurrent.models.random_walk import RandomWalk, random_walk_quantiles


def test_center_option_zeroes_median_or_mean():
    log_price = np.log(
        np.exp(np.cumsum(np.r_[0.0, np.random.default_rng(0).normal(0.01, 0.03, 300)]))
    )
    levels = np.array([0.5])
    median = random_walk_quantiles(log_price, 4, levels, center="median")
    returns = log_price[4:] - log_price[:-4]
    mean_centred = np.quantile(returns - returns.mean(), levels)
    assert abs(median[0]) < 1e-12
    assert np.allclose(random_walk_quantiles(log_price, 4, levels, center="mean"), mean_centred)


def test_default_is_median_centring():
    weeks = pd.date_range("2010-01-01", periods=120, freq="W-FRI")
    steps = np.where(np.arange(119) % 7 == 0, 0.3, -0.01)  # skewed: mean and median differ
    prices = pd.Series(100 * np.exp(np.r_[0.0, np.cumsum(steps)]), index=weeks)
    inputs = [ForecastInput("x", weeks[-1], prices)]
    out = RandomWalk().predict(inputs, 4, np.array([0.5]))
    mean_out = RandomWalk(center="mean").predict(inputs, 4, np.array([0.5]))
    assert abs(out[0, 0]) < 1e-12
    assert abs(mean_out[0, 0]) > 0.01  # mean centring would leave a clearly nonzero median


def test_invalid_center_fails_loudly():
    with pytest.raises(ValueError, match="center must be"):
        RandomWalk(center="mode")
    with pytest.raises(ValueError, match="center must be"):
        random_walk_quantiles(np.arange(20.0), 4, np.array([0.5]), center="mode")
