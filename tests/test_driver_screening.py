import numpy as np
import pandas as pd
import pytest

from undercurrent.analysis import driver_screening
from undercurrent.analysis.driver_screening import (
    HORIZON,
    ccf_table,
    granger_table,
    predictive_h4_table,
)

SPLIT = pd.Timestamp("2016-01-01")


def synthetic_returns(seed: int = 0) -> pd.DataFrame:
    """Weekly returns where ``lead`` moves the target one week later and ``noise`` does not."""
    rng = np.random.default_rng(seed)
    weeks = pd.date_range("2008-01-04", "2019-12-27", freq="W-FRI")
    lead = rng.normal(0, 0.02, len(weeks))
    noise = rng.normal(0, 0.02, len(weeks))
    target = 0.8 * np.roll(lead, 1) + rng.normal(0, 0.01, len(weeks))
    frame = pd.DataFrame({"target": target, "lead": lead, "noise": noise}, index=weeks)
    return frame.iloc[1:]  # np.roll wraps the last lead value to the front


def test_granger_detects_a_one_week_lead_and_not_noise():
    table = granger_table(synthetic_returns(), "target", SPLIT)
    one_lag = table[
        (table["window"] == "selection") & (table["lag_rule"] == "fixed") & (table["lags"] == 1)
    ].set_index("driver")
    assert one_lag.loc["lead", "p_holm"] < 1e-6
    assert one_lag.loc["noise", "p_holm"] > 0.05


def test_ccf_peaks_at_the_lead_lag():
    table = ccf_table(synthetic_returns(), "target", SPLIT)
    lead = table[(table["window"] == "selection") & (table["driver"] == "lead")]
    peak = lead.loc[lead["corr_prewhitened"].abs().idxmax()]
    assert peak["lag"] == 1
    assert abs(peak["corr_prewhitened"]) > peak["band"]


def test_predictive_selection_rows_end_before_the_split():
    returns = synthetic_returns()
    table = predictive_h4_table(returns, "target", SPLIT).set_index(["window", "driver"])
    index = returns.index
    rows = index[(index >= index[HORIZON - 1]) & (index + pd.Timedelta(weeks=HORIZON) < SPLIT)]
    assert table.loc[("selection", "lead"), "n"] == len(rows)


def test_weekly_returns_rejects_non_positive_levels(monkeypatch):
    weeks = pd.date_range("2020-01-03", periods=5, freq="W-FRI")
    frames = {
        "target": pd.DataFrame({"value": [1.0, 2.0, 3.0, 4.0, 5.0]}, index=weeks),
        "anomaly": pd.DataFrame({"value": [0.5, -0.2, 0.1, 0.3, 0.2]}, index=weeks),
    }
    monkeypatch.setattr(driver_screening, "load_weekly", lambda sid, weeks=None: frames[sid])
    with pytest.raises(ValueError, match="anomaly"):
        driver_screening.weekly_returns("target", ["anomaly"])


def test_weekly_returns_rejects_a_driver_that_starts_after_the_split(monkeypatch):
    # Like usd_broad: first published in 2019, so nothing to screen before a 2016 split.
    weeks = pd.date_range("2015-11-06", periods=12, freq="W-FRI")  # to 2016-01-22
    frames = {
        "target": pd.DataFrame({"value": np.arange(1.0, 13.0)}, index=weeks),
        "late": pd.DataFrame({"value": [np.nan] * 9 + [1.0, 1.1, 1.2]}, index=weeks),
    }
    monkeypatch.setattr(driver_screening, "load_weekly", lambda sid, weeks=None: frames[sid])
    with pytest.raises(ValueError, match="late"):
        driver_screening.weekly_returns("target", ["late"], SPLIT)
