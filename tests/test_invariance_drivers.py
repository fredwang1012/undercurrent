"""Future-data invariance: data released after an origin must not change that origin's inputs.

The panel-level tests run in CI (no torch). The forecast-level test needs Chronos-2 and the
cached model; it runs only with ``UNDERCURRENT_SLOW=1``.
"""

import os

import numpy as np
import pandas as pd
import pytest

from undercurrent.drivers import panel

ORIGINS = pd.to_datetime(["2012-03-02", "2015-06-26", "2018-12-14"])
COVS = ["brent", "pogo"]
EXPLORATORY_COVS = ["nino34_lag26", "freight_ppi", "soyoil_imf"]
END = pd.Timestamp("2019-12-27")


def _daily(series_id, start, end, lag_days, level, seed):
    rng = np.random.default_rng(seed)
    obs = pd.bdate_range(start, end)
    values = level * np.exp(np.cumsum(rng.normal(0, 0.01, len(obs))))
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs,
            "value": values,
            "release_date": obs + pd.Timedelta(days=lag_days),
        }
    )


def _monthly(series_id, start, end, lag_days, level, seed, signed=False):
    """Month-start observations released ``lag_days`` after the observation date."""
    rng = np.random.default_rng(seed)
    obs = pd.date_range(start, end, freq="MS")
    steps = rng.normal(0, 0.02, len(obs))
    values = np.cumsum(steps) if signed else level * np.exp(np.cumsum(steps))
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs,
            "value": values,
            "release_date": obs + pd.Timedelta(days=lag_days),
        }
    )


@pytest.fixture(scope="module")
def tables():
    return {
        "nino34": _monthly("nino34", "2005-01-01", "2019-12-01", 7, 0, 5, signed=True),
        "freight_ppi": _monthly("freight_ppi", "2005-01-01", "2019-12-01", 45, 100, 6),
        "soyoil_imf": _monthly("soyoil_imf", "2005-01-01", "2019-12-01", 30, 900, 7),
        "palm_oil": _daily("palm_oil", "2008-01-02", "2019-12-31", 1, 2500, 1),
        "usdmyr_bnm": _daily("usdmyr_bnm", "2005-01-03", "2019-12-31", 1, 3.5, 2),
        "brent": _daily("brent", "2005-01-03", "2019-12-31", 6, 80, 3),
        "ulsd_nyh_fred": _daily("ulsd_nyh_fred", "2006-06-14", "2019-12-31", 8, 2.5, 4),
    }


def corrupt_after(tables, true_release, origin, seed=99):
    """Replace values whose true release is after ``origin`` with arbitrary numbers."""
    rng = np.random.default_rng(seed)
    out = {}
    for name, table in tables.items():
        t = table.copy()
        late = true_release[name]["release_date"].to_numpy() > origin.to_datetime64()
        t.loc[late, "value"] = rng.uniform(1, 1e4, int(late.sum()))
        out[name] = t
    return out


def inputs_at(tables, origin, covs=COVS):
    """Weekly inputs known at ``origin`` (target, covariates, releases)."""
    return panel.weekly_inputs(tables, covs, origin)


def inputs_equal(tables, true_release, origin, covs=COVS):
    a = inputs_at(tables, origin, covs)
    b = inputs_at(corrupt_after(tables, true_release, origin), origin, covs)
    return all(x.equals(y) for x, y in zip(a, b, strict=True))


@pytest.mark.parametrize("origin", ORIGINS)
def test_inputs_invariant_to_future_data(tables, origin):
    assert inputs_equal(tables, tables, origin)


@pytest.mark.parametrize("origin", ORIGINS)
def test_exploratory_inputs_invariant_to_future_data(tables, origin):
    assert inputs_equal(tables, tables, origin, EXPLORATORY_COVS)


@pytest.mark.parametrize("origin", ORIGINS)
def test_exploratory_cut_equals_build_at_origin(tables, origin):
    full = panel.weekly_inputs(tables, EXPLORATORY_COVS, END)
    short = inputs_at(tables, origin, EXPLORATORY_COVS)
    for f, sh in zip(full, short, strict=True):
        assert f.loc[:origin].equals(sh)


@pytest.mark.parametrize("origin", ORIGINS)
def test_cutting_a_long_run_equals_building_at_the_origin(tables, origin):
    """Weekly series built to a later end, cut at the origin, equal the series built at it."""
    full = panel.weekly_inputs(tables, COVS, END)
    short = inputs_at(tables, origin)
    for f, sh in zip(full, short, strict=True):
        assert f.loc[:origin].equals(sh)


@pytest.mark.parametrize("origin", ORIGINS)
def test_no_input_released_after_origin(tables, origin):
    _, _, releases = inputs_at(tables, origin)
    for col in releases.columns:
        assert (releases[col].dropna() <= releases.index[releases[col].notna()]).all(), col
    assert releases.index.max() <= origin


def test_broken_release_date_is_detected(tables):
    """Shifting a driver's release dates 14 days earlier must make the invariance check fail."""
    broken = dict(tables)
    t = tables["usdmyr_bnm"].copy()
    t["release_date"] = t["release_date"] - pd.Timedelta(days=14)
    broken["usdmyr_bnm"] = t
    for origin in ORIGINS:
        assert not inputs_equal(broken, tables, origin)


def test_controls_keep_dates(tables):
    ctl = panel.apply_control(tables, {"kind": "block_permute", "block_len": 65, "seed": 0})
    for name in panel.CONTROLLED_INPUTS:
        assert ctl[name]["release_date"].equals(tables[name]["release_date"])
        assert not np.allclose(ctl[name]["value"], tables[name]["value"])
    assert ctl["palm_oil"].equals(tables["palm_oil"])


@pytest.mark.skipif(os.environ.get("UNDERCURRENT_SLOW") != "1", reason="needs Chronos-2 model")
def test_forecasts_bit_identical_and_deterministic(tables):
    from undercurrent.backtest.runner import build_inputs
    from undercurrent.models.chronos2 import Chronos2

    model = Chronos2(
        revision="29ec3766d36d6f73f0696f85560a422f50e8498c",
        device="cpu",
        log_input=True,
        use_covariates=True,
        covariate_transform="none",
        seed=0,
        deterministic=True,
    )
    levels = np.round(np.arange(0.01, 0.995, 0.01), 4)
    for origin in ORIGINS[1:]:
        outs = []
        for tbl in (tables, corrupt_after(tables, tables, origin), tables):
            prices, cov, _ = panel.weekly_inputs(tbl, COVS, origin)
            inp = build_inputs("palm_oil", prices, pd.DatetimeIndex([origin]), cov)
            outs.append(model.predict(inp, 4, levels))
        assert np.array_equal(outs[0], outs[1])
        assert np.array_equal(outs[0], outs[2])
