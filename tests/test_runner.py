import numpy as np
import pandas as pd
import pytest

from undercurrent.backtest.runner import make_origins, run_backtest
from undercurrent.models.base import Forecaster


class Constant(Forecaster):
    name = "const"

    def __init__(self, bad=None):
        self.bad = bad

    def predict(self, inputs, horizon, quantile_levels):
        q = np.tile(np.linspace(-1, 1, len(quantile_levels)), (len(inputs), 1))
        if self.bad is not None:
            q[1, 3] = self.bad
        return q


@pytest.mark.parametrize("bad", [np.nan, np.inf, -np.inf])
def test_non_finite_quantiles_are_rejected_with_context(bad):
    weeks = pd.date_range("2020-01-03", periods=30, freq="W-FRI")
    weekly = {"palm_oil": pd.Series(100.0, index=weeks)}
    origins = make_origins("2020-03-06", weeks[-1], 4)
    levels = np.array([0.1, 0.3, 0.5, 0.7, 0.9])
    run_backtest(Constant(), weekly, origins, 4, levels, 0)
    with pytest.raises(ValueError, match=r"const returned non-finite quantiles for palm_oil at "):
        run_backtest(Constant(bad), weekly, origins, 4, levels, 0)
