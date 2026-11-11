import numpy as np
import pandas as pd
import pytest
from statsmodels.stats.multitest import multipletests

from undercurrent.analysis import driver_screening
from undercurrent.analysis.driver_screening import (
    HORIZON,
    JOINT,
    MV_MAX_LAG,
    TOO_MANY,
    TOO_SHORT,
    ccf_table,
    driver_corr_table,
    driver_granger_table,
    granger_table,
    lagged_corr_table,
    multivariate_granger_table,
    predictive_h4_table,
    r2_difference,
)
from undercurrent.backtest.evaluate import block_bootstrap_ci, block_indices
from undercurrent.data.weekly import to_weekly_asof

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


def h4_returns(seed: int = 1) -> pd.DataFrame:
    """Weekly returns where ``lead4`` moves the target four weeks later and ``noise`` does not.

    So the target's next 4-week change is 0.5 x ``lead4``'s past 4-week change, plus noise.
    """
    rng = np.random.default_rng(seed)
    weeks = pd.date_range("2008-01-04", "2019-12-27", freq="W-FRI")
    lead4 = rng.normal(0, 0.02, len(weeks))
    noise = rng.normal(0, 0.02, len(weeks))
    target = 0.5 * np.roll(lead4, 4) + rng.normal(0, 0.01, len(weeks))
    frame = pd.DataFrame({"target": target, "lead4": lead4, "noise": noise}, index=weeks)
    return frame.iloc[4:]  # np.roll wraps the last four lead4 values to the front


def _selection_row(table: pd.DataFrame, driver: str) -> pd.Series:
    return table.set_index(["window", "driver"]).loc[("selection", driver)]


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


def test_predictive_h4_ci_excludes_zero_for_a_4_week_lead():
    table = predictive_h4_table(h4_returns(), "target", SPLIT, n_boot=1000)
    row = _selection_row(table, "lead4")
    assert row["beta"] == pytest.approx(0.5, abs=0.15)  # true slope 0.5
    assert 0 < row["ci_low"] < row["beta"] < row["ci_high"]
    assert row["p_value"] < 0.01


def test_predictive_h4_ci_includes_zero_for_noise():
    table = predictive_h4_table(h4_returns(), "target", SPLIT, n_boot=1000)
    row = _selection_row(table, "noise")
    assert row["ci_low"] < 0 < row["ci_high"]
    assert row["p_value"] > 0.05


def test_predictive_h4_r2_is_the_squared_correlation_with_an_interval_around_it():
    returns = h4_returns()
    table = predictive_h4_table(returns, "target", SPLIT, n_boot=1000)
    lead, noise = _selection_row(table, "lead4"), _selection_row(table, "noise")
    index = returns.index
    rows = index[(index >= index[HORIZON - 1]) & (index + pd.Timedelta(weeks=HORIZON) < SPLIT)]
    y = returns["target"].rolling(HORIZON).sum().shift(-HORIZON)[rows]
    x = returns["lead4"].rolling(HORIZON).sum()[rows]
    assert lead["r2"] == pytest.approx(x.corr(y) ** 2)
    assert 0 <= lead["r2_low"] < lead["r2"] < lead["r2_high"] <= 1
    assert lead["r2_low"] > noise["r2_high"]  # a real 4-week lead explains more than noise


def test_horizon_block_is_twice_the_horizon_with_a_floor_of_4():
    assert [driver_screening.horizon_block(h) for h in (1, 2, 4, 8, 13)] == [4, 4, 8, 16, 26]
    assert driver_screening.horizon_block(HORIZON) == driver_screening.H4_BLOCK


def test_predictive_table_at_h4_is_the_h4_table():
    returns = h4_returns()
    h4 = predictive_h4_table(returns, "target", SPLIT, n_boot=200)
    general = driver_screening.predictive_table(returns, "target", SPLIT, 4, n_boot=200)
    pd.testing.assert_frame_equal(h4, general)
    assert (h4["horizon"] == 4).all()


def test_a_one_week_lead_shows_at_h1_and_fades_at_h13():
    returns = synthetic_returns()
    rows = {}
    for h in (1, 13):
        table = driver_screening.predictive_table(returns, "target", SPLIT, h, n_boot=300)
        rows[h] = _selection_row(table, "lead")
    assert rows[1]["beta"] == pytest.approx(0.8, abs=0.1)  # target = 0.8 x last week's lead
    assert rows[1]["r2"] > 0.5
    assert rows[13]["r2"] < rows[1]["r2"] / 4  # one shared week out of 13


def test_predictive_h4_same_seed_same_output():
    returns = h4_returns()
    first = predictive_h4_table(returns, "target", SPLIT, n_boot=500, seed=7)
    again = predictive_h4_table(returns, "target", SPLIT, n_boot=500, seed=7)
    pd.testing.assert_frame_equal(first, again)
    other = predictive_h4_table(returns, "target", SPLIT, n_boot=500, seed=8)
    assert (first["ci_low"] != other["ci_low"]).any()  # the seed drives the resampling


def test_predictive_h4_is_an_8_week_block_bootstrap_of_the_slope():
    returns = h4_returns()
    table = predictive_h4_table(returns, "target", SPLIT)
    # selection rows by hand: a full past 4 weeks, and next 4 weeks that end before the split
    index = returns.index
    rows = index[(index >= index[HORIZON - 1]) & (index + pd.Timedelta(weeks=HORIZON) < SPLIT)]
    y = returns["target"].rolling(HORIZON).sum().shift(-HORIZON)[rows].to_numpy()
    x = returns["noise"].rolling(HORIZON).sum()[rows].to_numpy()
    # blocks of 8 weekly rows, 5000 resamples, the project seed; one fitted slope per resample
    resamples = block_indices(len(rows), 8, 5000, 20261016)
    slopes = np.array([np.polyfit(x[i], y[i], 1)[0] for i in resamples])
    row = _selection_row(table, "noise")
    assert row["beta"] == pytest.approx(np.polyfit(x, y, 1)[0])
    assert row["ci_low"] == pytest.approx(np.percentile(slopes, 2.5))
    assert row["ci_high"] == pytest.approx(np.percentile(slopes, 97.5))
    share = min((slopes <= 0).mean(), (slopes >= 0).mean())
    assert row["p_value"] == pytest.approx(min(1.0, 2 * share))


def test_lagged_corr_ci_excludes_zero_for_lead():
    table = lagged_corr_table(synthetic_returns(), "target", SPLIT, lags=[1], n_boot=500)
    row = table[(table["window"] == "selection") & (table["driver"] == "lead")].iloc[0]
    assert row["ci_low"] > 0
    assert row["ci_low"] < row["corr"] < row["ci_high"]


def test_lagged_corr_ci_includes_zero_for_noise():
    table = lagged_corr_table(synthetic_returns(), "target", SPLIT, lags=[1], n_boot=500)
    row = table[(table["window"] == "selection") & (table["driver"] == "noise")].iloc[0]
    assert row["ci_low"] < 0 < row["ci_high"]


def test_driver_corr_flags_near_duplicate():
    returns = synthetic_returns()
    returns["twin"] = returns["noise"] + 0.1 * np.random.default_rng(5).normal(
        0, 0.02, len(returns)
    )
    table = driver_corr_table(
        returns, ["noise", "twin", "lead"], returns.index[0], SPLIT, n_boot=200
    )
    pairs = table.set_index(["driver", "other"])
    assert list(pairs.index) == [("noise", "twin"), ("noise", "lead"), ("twin", "lead")]
    assert pairs.loc[("noise", "twin"), "corr"] > 0.9
    assert pairs.loc[("noise", "twin"), "ci_low"] > 0.9
    assert abs(pairs.loc[("noise", "lead"), "corr"]) < 0.3
    selection = returns.index[returns.index < SPLIT]
    assert (pairs["n"] == len(selection)).all()


def test_driver_corr_aligns_drivers_by_observation_week_not_release(monkeypatch):
    """Two drivers that move together on the same days, one released 1 day later, one 7.

    On as-of Fridays the slow one shows last week's move, so the weekly changes barely
    overlap; placed by observation week they are the same move.
    """
    days = pd.bdate_range("2007-12-03", "2016-06-30")
    rng = np.random.default_rng(11)
    walk = np.cumsum(rng.normal(0, 0.01, len(days)))
    levels = {
        "fast": 100 * np.exp(walk),
        "slow": 50 * np.exp(walk + rng.normal(0, 0.001, len(days))),
    }
    lags = {"fast": 1, "slow": 7}
    tables = {
        sid: pd.DataFrame(
            {
                "series_id": sid,
                "observation_date": days,
                "value": levels[sid],
                "release_date": days + pd.Timedelta(days=lags[sid]),
            }
        )
        for sid in levels
    }
    registry = {sid: {"path": f"{sid}.parquet", "positive": True} for sid in tables}
    monkeypatch.setattr(driver_screening, "load_registry", lambda *a, **k: registry)
    monkeypatch.setattr(
        driver_screening, "read_clean", lambda path, positive=True: tables[path.stem]
    )

    weeks = pd.date_range("2008-01-04", "2015-12-25", freq="W-FRI")
    as_of = pd.DataFrame({sid: to_weekly_asof(tables[sid], weeks)["value"] for sid in tables})
    as_of_corr = np.log(as_of).diff().corr().loc["fast", "slow"]
    assert as_of_corr < 0.5  # the release lags shift the slow driver by a week

    by_observation = driver_screening.observation_week_changes(["fast", "slow"])
    row = driver_corr_table(by_observation, ["fast", "slow"], weeks[0], SPLIT, n_boot=200).iloc[0]
    assert row["corr"] > 0.99 and row["ci_low"] > 0.99
    assert row["n"] == len(weeks)  # from the start week to the last Friday before the split


def test_short_driver_does_not_shrink_others():
    returns = synthetic_returns()
    full = granger_table(returns, "target", SPLIT)
    returns["short"] = returns["noise"].where(returns.index >= "2014-06-01")
    tables = {
        "granger": granger_table(returns, "target", SPLIT),
        "ccf": ccf_table(returns, "target", SPLIT),
        "predictive": predictive_h4_table(returns, "target", SPLIT),
        "lagged": lagged_corr_table(returns, "target", SPLIT, lags=[1], n_boot=50),
    }
    key = (full["window"] == "selection") & (full["driver"] == "lead")
    lead = tables["granger"][
        (tables["granger"]["window"] == "selection") & (tables["granger"]["driver"] == "lead")
    ]
    assert list(lead["n"]) == list(full.loc[key, "n"])
    for name, table in tables.items():
        short = table[(table["window"] == "selection") & (table["driver"] == "short")]
        assert (short["note"] == "too short").all(), name
        stat = {"granger": "p_value", "ccf": "corr_raw", "predictive": "beta", "lagged": "corr"}[
            name
        ]
        assert short[stat].isna().all(), name
    short_pred = tables["predictive"].set_index(["window", "driver"]).loc[("selection", "short")]
    assert np.isnan(short_pred["beta"]) and np.isnan(short_pred["p_holm"])
    # the other drivers are still adjusted among themselves, and the family size says so
    predictive = tables["predictive"].set_index(["window", "driver"])
    lead_pred = predictive.loc[("selection", "lead")]
    assert lead_pred["p_holm"] == lead_pred["p_holm"]
    assert lead_pred["holm_tests"] == 2  # lead and noise; short is left out
    assert predictive.loc[("evaluation", "lead"), "holm_tests"] == 3
    assert (
        tables["predictive"].set_index(["window", "driver"]).loc[("evaluation", "short"), "note"]
        == ""
    )


def test_non_positive_series_uses_differences(monkeypatch):
    weeks = pd.date_range("2020-01-03", periods=200, freq="W-FRI")
    rng = np.random.default_rng(3)
    frames = {
        "target": pd.DataFrame({"value": 100 + np.cumsum(rng.normal(0, 1, 200)) + 50}, index=weeks),
        "anomaly": pd.DataFrame({"value": rng.normal(0, 1, 200)}, index=weeks),
    }
    registry = {"target": {"positive": True}, "anomaly": {"positive": False}}
    monkeypatch.setattr(driver_screening, "load_registry", lambda: registry)
    monkeypatch.setattr(
        driver_screening, "load_weekly", lambda sid, registry=None, weeks=None: frames[sid]
    )
    changes = driver_screening.weekly_changes("target", ["anomaly"])
    expected = frames["anomaly"]["value"].diff()
    pd.testing.assert_series_equal(changes["anomaly"], expected, check_names=False)
    table = lagged_corr_table(changes, "target", pd.Timestamp("2023-01-01"), lags=[1], n_boot=50)
    assert np.isfinite(table.loc[table["window"] != "evaluation", "corr"]).all()  # 44 weeks


def test_block_bootstrap_ci_unchanged():
    values = np.sin(np.arange(40) * 0.7) + np.arange(40) * 0.05
    assert block_bootstrap_ci(values) == pytest.approx(
        (0.5725512237516611, 1.4472582696683036), abs=1e-12
    )
    assert block_bootstrap_ci(values, block=3, n_boot=1000, level=0.9, seed=7) == pytest.approx(
        (0.6687522847070253, 1.330004491030504), abs=1e-12
    )


def test_names_limit_the_windows_computed():
    returns = synthetic_returns()
    full = lagged_corr_table(returns, "target", SPLIT, lags=[1], n_boot=50)
    only = lagged_corr_table(returns, "target", SPLIT, lags=[1], n_boot=50, names=("selection",))
    assert set(only["window"]) == {"selection"}
    pd.testing.assert_frame_equal(
        only.reset_index(drop=True), full[full["window"] == "selection"].reset_index(drop=True)
    )
    h4 = predictive_h4_table(returns, "target", SPLIT, n_boot=50, names=("selection",))
    assert set(h4["window"]) == {"selection"}
    assert set(granger_table(returns, "target", SPLIT, names=("selection",))["window"]) == {
        "selection"
    }


WEEKS = pd.date_range("2008-01-04", "2019-12-27", freq="W-FRI")


def correlated_returns(seed: int = 2) -> pd.DataFrame:
    """``a`` moves the target one week later; ``b`` moves with ``a`` but has no effect."""
    rng = np.random.default_rng(seed)
    a = rng.normal(0, 0.02, len(WEEKS))
    b = a + rng.normal(0, 0.01, len(WEEKS))
    target = 0.5 * np.roll(a, 1) + rng.normal(0, 0.01, len(WEEKS))
    return pd.DataFrame({"target": target, "a": a, "b": b}, index=WEEKS).iloc[1:]


def test_multivariate_granger_flags_the_cause_and_not_its_correlated_neighbour():
    returns = correlated_returns()
    assert returns["a"].corr(returns["b"]) > 0.8
    uni = granger_table(returns, "target", SPLIT, names=("selection",))
    uni = uni[uni["lag_rule"] == "bic"].set_index("driver")
    assert uni.loc["a", "p_holm"] < 0.05 and uni.loc["b", "p_holm"] < 0.05  # alone, both
    multi = multivariate_granger_table(returns, "target", ["a", "b"], SPLIT).set_index("driver")
    assert multi.loc["a", "p_holm"] < 1e-6
    assert multi.loc["b", "p_holm"] > 0.05  # given a's past, b adds nothing
    assert multi.loc[JOINT, "p_value"] < 1e-6


def test_multivariate_granger_uses_selection_rows_and_holm_across_its_drivers():
    returns = correlated_returns()
    returns["noise"] = np.random.default_rng(3).normal(0, 0.02, len(returns))
    table = multivariate_granger_table(returns, "target", ["a", "b", "noise"], SPLIT)
    drivers = table[table["driver"] != JOINT]
    expected = multipletests(drivers["p_value"], method="holm")[1]
    np.testing.assert_allclose(drivers["p_holm"], expected)
    assert (drivers["holm_tests"] == 3).all()
    joint = table[table["driver"] == JOINT].iloc[0]
    assert np.isnan(joint["p_holm"]) and joint["holm_tests"] == 1
    # rows before the split with 4 weeks of lags, the same rows for every lag order
    before = (returns.index < SPLIT).sum()
    assert (table["n"] == before - MV_MAX_LAG).all()


def test_multivariate_granger_picks_the_lag_order_by_bic():
    rng = np.random.default_rng(4)
    a = rng.normal(0, 0.02, len(WEEKS))
    target = 0.6 * np.roll(a, 2) + rng.normal(0, 0.01, len(WEEKS))
    returns = pd.DataFrame({"target": target, "a": a}, index=WEEKS).iloc[2:]
    table = multivariate_granger_table(returns, "target", ["a"], SPLIT)
    assert (table["lags"] == 2).all()  # the effect is at lag 2, so BIC needs p = 2
    one = multivariate_granger_table(returns, "target", ["a"], SPLIT, max_lag=1)
    assert one.iloc[0]["p_value"] > table.iloc[0]["p_value"]


def test_multivariate_granger_too_short_and_too_many_parameters():
    returns = correlated_returns()
    short = multivariate_granger_table(returns.iloc[-250:], "target", ["a", "b"], SPLIT)
    assert (short["note"] == TOO_SHORT).all() and short["p_value"].isna().all()
    rng = np.random.default_rng(5)
    weeks = pd.date_range("2013-06-07", "2015-12-25", freq="W-FRI")  # 134 weeks
    wide = pd.DataFrame(rng.normal(0, 0.02, (len(weeks), 7)), index=weeks)
    wide.columns = ["target", *(f"d{i}" for i in range(6))]
    drivers = [f"d{i}" for i in range(6)]
    # 1 + 4 x 7 = 29 parameters, so at least 145 rows are needed; 130 are available
    table = multivariate_granger_table(wide, "target", drivers, SPLIT)
    assert (table["note"] == TOO_MANY).all() and table["p_value"].isna().all()
    assert table["params"].iloc[0] == 29
    assert table["note"].iloc[0] == "too many parameters"
    fits = multivariate_granger_table(wide, "target", drivers[:3], SPLIT)
    assert (fits["note"] == "").all()  # 17 parameters, 85 rows needed


def test_driver_granger_flags_the_leading_driver_only_and_holm_covers_every_pair():
    rng = np.random.default_rng(6)
    a = rng.normal(0, 0.02, len(WEEKS))
    b = 0.5 * np.roll(a, 1) + rng.normal(0, 0.01, len(WEEKS))
    c = rng.normal(0, 0.02, len(WEEKS))
    changes = pd.DataFrame({"a": a, "b": b, "c": c}, index=WEEKS).iloc[1:]
    start = pd.Timestamp("2009-01-02")
    table = driver_granger_table(changes, ["a", "b", "c"], start, SPLIT)
    assert len(table) == 6 and (table["holm_tests"] == 6).all()
    cell = table.set_index(["cause", "effect"])
    assert cell.loc[("a", "b"), "p_holm"] < 1e-6
    assert cell.loc[("b", "a"), "p_holm"] > 0.05
    assert cell.loc[("c", "b"), "p_holm"] > 0.05
    window = changes.index[(changes.index >= start) & (changes.index < SPLIT)]
    assert (table["n"] == len(window)).all()
    np.testing.assert_allclose(table["p_holm"], multipletests(table["p_value"], method="holm")[1])


def test_r2_difference_is_paired_on_the_same_fridays():
    returns = synthetic_returns()
    same = r2_difference(returns, "target", "lead", SPLIT, short=8, long=8, n_boot=200)
    # the same horizon twice: every resample gives the same R², so the difference is 0
    assert same["diff"] == 0 and same["diff_low"] == 0 and same["diff_high"] == 0
    d = r2_difference(returns, "target", "lead", SPLIT, n_boot=200)
    assert d["block"] == 26 and (d["short"], d["long"]) == (8, 13)
    assert d["diff"] == pytest.approx(d["r2_long"] - d["r2_short"])
    assert d["diff_low"] <= d["diff"] <= d["diff_high"]
    rows = {h: driver_screening.regression_rows(returns, "target", "lead", h) for h in (8, 13)}
    common = rows[8].index.intersection(rows[13].index)
    common = common[common + pd.Timedelta(weeks=13) < SPLIT]
    assert d["n"] == len(common)
    y, x = rows[13].loc[common, "y"], rows[13].loc[common, "x"]
    assert d["r2_long"] == pytest.approx(y.corr(x) ** 2)


def test_driver_granger_lags_skip_a_gap_instead_of_closing_it():
    rng = np.random.default_rng(7)
    a = rng.normal(0, 0.02, len(WEEKS))
    b = 0.5 * np.roll(a, 1) + rng.normal(0, 0.01, len(WEEKS))
    changes = pd.DataFrame({"a": a, "b": b}, index=WEEKS).iloc[1:]
    gap = changes.index[(changes.index >= "2012-03-02")][:10]
    changes.loc[gap, "a"] = np.nan
    start = pd.Timestamp("2009-01-02")
    table = driver_granger_table(changes, ["a", "b"], start, SPLIT)
    cell = table.set_index(["cause", "effect"])
    window = changes.index[(changes.index >= start) & (changes.index < SPLIT)]
    # a -> b needs b at t and a at t-1..t-4: the 10 gap weeks knock out t = gap + 1..4 weeks
    assert cell.loc[("a", "b"), "n"] == len(window) - (len(gap) + 3)
    # b -> a needs a at t and at t-1..t-4: the gap knocks out t = gap .. gap + 4 weeks
    assert cell.loc[("b", "a"), "n"] == len(window) - (len(gap) + 4)
    assert cell.loc[("a", "b"), "p_holm"] < 1e-6


def test_granger_lags_skip_a_gap_in_the_driver_instead_of_closing_it():
    returns = synthetic_returns()
    full = granger_table(returns, "target", SPLIT, names=("selection",))
    gap = returns.index[returns.index >= "2012-03-02"][:5]
    returns.loc[gap, "lead"] = np.nan
    table = granger_table(returns, "target", SPLIT, names=("selection",))

    def n(t, driver):
        return t[(t["driver"] == driver) & (t["lag_rule"] == "bic")]["n"].iloc[0]

    # lags 1..13 of lead must all be present: the 5 gap weeks knock out the 5 + 12 weeks
    # after the gap starts; dropping the gap and then shifting would lose only 5
    assert n(table, "lead") == n(full, "lead") - (len(gap) + 12)
    assert n(table, "noise") == n(full, "noise")
    lead = table[(table["driver"] == "lead") & (table["lag_rule"] == "fixed")]
    assert lead.loc[lead["lags"] == 1, "p_holm"].iloc[0] < 1e-6
