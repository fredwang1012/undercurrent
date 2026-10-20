import numpy as np
import pandas as pd
import pytest

from undercurrent.backtest.run import select_drivers
from undercurrent.models import build_model
from undercurrent.models.base import ForecastInput
from undercurrent.models.chronos2 import Chronos2


def _covariates():
    weeks = pd.date_range("2020-01-03", periods=5, freq="W-FRI")
    frame = pd.DataFrame({"a": 1.0, "b": 2.0, "c": 3.0}, index=weeks)
    return {"palm_oil": frame}


def test_select_drivers_default_keeps_everything():
    cov = _covariates()
    assert select_drivers(cov, None, ["a", "b", "c"]) is cov


def test_select_drivers_subset_empty_and_unknown():
    cov = _covariates()
    subset = select_drivers(cov, ["c", "a"], ["a", "b", "c"])
    assert list(subset["palm_oil"].columns) == ["c", "a"]
    assert select_drivers(cov, [], ["a", "b", "c"]) is None
    with pytest.raises(ValueError, match="not in the config's drivers"):
        select_drivers(cov, ["zzz"], ["a", "b", "c"])


def _model(transform):
    model = Chronos2.__new__(Chronos2)  # skip loading torch and the checkpoint
    model.log_input = False
    model.context_length = None
    model.use_covariates = True
    model.name = "m"
    model.covariate_transform = transform
    return model


def _input():
    weeks = pd.date_range("2020-01-03", periods=4, freq="W-FRI")
    target = pd.Series([100.0, 101.0, 102.0, 103.0], index=weeks)
    cov = pd.DataFrame({"price": np.e, "anomaly": -1.5}, index=weeks)
    return ForecastInput("palm_oil", weeks[-1], target, cov)


def test_per_driver_transform_logs_prices_and_keeps_anomalies():
    past = _model({"price": "log", "anomaly": "none"})._context(_input())["past_covariates"]
    assert np.allclose(past["price"], 1.0) and np.allclose(past["anomaly"], -1.5)


def test_scalar_transform_still_applies_to_every_driver():
    past = _model("none")._context(_input())["past_covariates"]
    assert np.allclose(past["price"], np.e) and np.allclose(past["anomaly"], -1.5)


def test_dict_transform_missing_a_driver_is_an_error():
    with pytest.raises(KeyError, match="anomaly"):
        _model({"price": "log"})._context(_input())


def test_covariates_infinite_after_the_transform_are_an_error():
    inp = _input()
    inp.covariates.iloc[2, 0] = 0.0  # log(0) = -inf; NaN would be fine (Chronos masks it)
    with pytest.raises(ValueError, match="driver 'price' has infinite values"):
        _model({"price": "log", "anomaly": "none"})._context(inp)
    inp.covariates.iloc[2, 0] = np.nan
    past = _model({"price": "log", "anomaly": "none"})._context(inp)["past_covariates"]
    assert np.isnan(past["price"][2])


def test_model_listing_drivers_without_using_them_is_an_error():
    with pytest.raises(ValueError, match="does not use them"):
        build_model({"type": "random_walk", "name": "m0", "drivers": ["brent"]})
    with pytest.raises(ValueError, match="does not use them"):
        build_model({"type": "chronos2", "name": "m1", "drivers": ["brent"]})
    assert build_model({"type": "random_walk", "name": "m0", "drivers": []}).name == "m0"
