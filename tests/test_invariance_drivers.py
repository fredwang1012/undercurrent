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
COVS = ["brent", "usdmyr", "pogo"]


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


@pytest.fixture(scope="module")
def tables():
    return {
        "palm_mpob": _daily("palm_mpob", "2008-01-02", "2019-12-31", 1, 2500, 1),
        "usdmyr_bnm": _daily("usdmyr_bnm", "2005-01-03", "2019-12-31", 1, 3.5, 2),
        "brent_fred": _daily("brent_fred", "2005-01-03", "2019-12-31", 6, 80, 3),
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


def frames_equal(tables, true_release, origin):
    a = panel.model_frame(tables, origin, COVS)
    b = panel.model_frame(corrupt_after(tables, true_release, origin), origin, COVS)
    return a.equals(b)


@pytest.mark.parametrize("origin", ORIGINS)
def test_inputs_invariant_to_future_data(tables, origin):
    assert frames_equal(tables, tables, origin)


@pytest.mark.parametrize("origin", ORIGINS)
def test_no_input_released_after_origin(tables, origin):
    frame = panel.model_frame(tables, origin, COVS)
    for col in [c for c in frame.columns if c.endswith("__release")]:
        assert (frame[col].dropna() <= origin).all(), col
    assert frame["timestamp"].max() <= origin


def test_broken_release_date_is_detected(tables):
    """Shifting a driver's release dates 14 days earlier must make the invariance check fail."""
    broken = dict(tables)
    t = tables["usdmyr_bnm"].copy()
    t["release_date"] = t["release_date"] - pd.Timedelta(days=14)
    broken["usdmyr_bnm"] = t
    for origin in ORIGINS:
        assert not frames_equal(broken, tables, origin)


def test_controls_keep_dates(tables):
    ctl = panel.apply_control(tables, {"kind": "block_permute", "block_len": 65, "seed": 0})
    for name in panel.CONTROLLED_INPUTS:
        assert ctl[name]["release_date"].equals(tables[name]["release_date"])
        assert not np.allclose(ctl[name]["value"], tables[name]["value"])
    assert ctl["palm_mpob"].equals(tables["palm_mpob"])


@pytest.mark.skipif(os.environ.get("UNDERCURRENT_SLOW") != "1", reason="needs Chronos-2 model")
def test_forecasts_bit_identical_and_deterministic(tables):
    from undercurrent.models.chronos2_frame import Chronos2Frame

    model = Chronos2Frame()
    for origin in ORIGINS[1:]:
        clean = panel.model_frame(tables, origin, COVS)
        dirty = panel.model_frame(corrupt_after(tables, tables, origin), origin, COVS)
        q1 = model.return_quantiles(clean, COVS, 4)
        q2 = model.return_quantiles(dirty, COVS, 4)
        q3 = model.return_quantiles(clean, COVS, 4)
        assert np.array_equal(q1, q2)
        assert np.array_equal(q1, q3)
