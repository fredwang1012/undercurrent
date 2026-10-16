import pandas as pd
import pytest

from undercurrent.drivers import derive


def test_oil_share_from_usda_monthly_example():
    # NW_GR116 release of 2022-02-01, "Monthly Prices for: January 2022":
    # crude soybean oil 67.82 c/lb, 46.5% meal 410.98 $/short ton, soybeans 13.49 $/bu
    oil_value = 11 * 0.6782
    meal_value = 0.022 * 410.98
    share = derive.oil_share(67.82, 410.98, oil_lb_bu=11, meal_st_bu=0.022)
    assert share == pytest.approx(oil_value / (oil_value + meal_value))
    assert share == pytest.approx(0.4521, abs=1e-4)
    crush = derive.board_crush(67.82, 410.98, 13.49, oil_lb_bu=11, meal_st_bu=0.022)
    assert crush == pytest.approx(7.4602 + 9.04156 - 13.49, abs=1e-4)


def test_derived_release_is_max_of_inputs():
    a = pd.Series(pd.to_datetime(["2020-01-02", "2020-01-09"]))
    b = pd.Series(pd.to_datetime(["2020-01-03", "2020-01-08"]))
    c = pd.Series(pd.to_datetime(["2020-01-01", "2020-01-10"]))
    out = derive.derived_release(a, b, c)
    assert list(out) == list(pd.to_datetime(["2020-01-03", "2020-01-10"]))


def test_derived_release_missing_input_is_missing():
    a = pd.Series(pd.to_datetime(["2020-01-02", None]))
    b = pd.Series(pd.to_datetime(["2020-01-03", "2020-01-08"]))
    out = derive.derived_release(a, b)
    assert out.iloc[0] == pd.Timestamp("2020-01-03") and pd.isna(out.iloc[1])
