"""M3 driver model, M4 BPS and M5 linear pool: maths, the resolved-only rule, and leakage.

All synthetic, no torch. The leakage tests follow the future-data invariance idea in
docs/pipeline.md: change everything that becomes known after a cutoff and check that
every forecast made at or before the cutoff stays bit-identical.
"""

from statistics import NormalDist

import numpy as np
import pandas as pd
import pytest
import yaml

from undercurrent.backtest import run as run_module
from undercurrent.backtest.metrics import crps_from_quantiles
from undercurrent.backtest.runner import (
    make_origins,
    resolved_before,
    run_backtest,
    run_combination,
)
from undercurrent.data import schema, weekly
from undercurrent.data.weekly import weekly_calendar
from undercurrent.models import build_model, quantiles
from undercurrent.models.bps import BPS, steps_ahead
from undercurrent.models.combination import CombinationInput, LinearPool, simplex_grid
from undercurrent.models.driver_model import DriverModel
from undercurrent.models.random_walk import RandomWalk
from undercurrent.paths import CONFIG_DIR

LEVELS = np.round(np.arange(0.01, 0.995, 0.01), 4)
Z = np.array([NormalDist().inv_cdf(level) for level in LEVELS])
HORIZON = 4
SMALL_BPS = {"chains": 8, "burn": 15, "keep": 3, "draws_per_sample": 5}
FAST_M3 = {"n_iter": 200, "burn": 50, "min_train": 20}


def _normal_q(mean, sd):
    return mean + sd * Z


def _market(seed=0, end="2019-12-27"):
    """Two targets whose weekly return follows a common driver's lagged move."""
    rng = np.random.default_rng(seed)
    weeks = weekly_calendar("2008-01-04", end)
    log_d = np.cumsum(rng.normal(0, 0.03, len(weeks)))
    move = np.r_[np.zeros(8), log_d[4:-4] - log_d[:-8]]  # driver move ending 4 weeks ago
    weekly, cov = {}, {}
    for sid, b in [("a", 0.5), ("b", 0.3)]:
        r = b * move / 4 + rng.normal(0, 0.02, len(weeks))
        weekly[sid] = pd.Series(100 * np.exp(np.cumsum(r)), index=weeks)
        cov[sid] = pd.DataFrame({"drv": 50 * np.exp(log_d)}, index=weeks)
    return weekly, cov


# --------------------------------------------------------------------------- quantile helpers


def test_moments_of_a_normal_forecast():
    mean, var = quantiles.moments(_normal_q(0.01, 0.05), LEVELS)
    assert mean == pytest.approx(0.01, abs=1e-4)
    assert np.sqrt(var) == pytest.approx(0.05, rel=0.05)  # tails beyond 1%/99% are trimmed


def test_mixture_with_one_weight_returns_that_agent():
    q = np.stack([_normal_q(0.0, 0.02), _normal_q(0.05, 0.04)])
    assert np.allclose(quantiles.mixture(q, np.array([0.0, 1.0]), LEVELS), q[1])
    assert np.allclose(quantiles.mixture(q, np.array([1.0, 0.0]), LEVELS), q[0])


def test_mixture_of_two_points_is_bimodal_and_monotone():
    q = np.stack([_normal_q(-0.1, 0.001), _normal_q(0.1, 0.001)])
    pooled = quantiles.mixture(q, np.array([0.5, 0.5]), LEVELS)
    assert (np.diff(pooled) >= 0).all()
    assert pooled[LEVELS == 0.25][0] == pytest.approx(-0.1, abs=0.003)
    assert pooled[LEVELS == 0.75][0] == pytest.approx(0.1, abs=0.003)


def test_sampling_reproduces_the_quantiles():
    q = _normal_q(0.0, 0.03)
    draws = quantiles.sample(q, LEVELS, np.random.default_rng(0).random(200_000))
    assert np.allclose(np.quantile(draws, LEVELS[4:-4]), q[4:-4], atol=1e-3)


def test_simplex_grid():
    grid = simplex_grid(3, 0.25)
    assert np.allclose(grid.sum(axis=1), 1)
    assert len(grid) == 15


# --------------------------------------------------------------------------- resolved-only rule


def test_resolved_before_needs_the_full_horizon():
    dates = pd.DatetimeIndex(["2020-01-03", "2020-01-31", "2020-02-28"])
    mask = resolved_before(dates, pd.Timestamp("2020-02-28"), HORIZON)
    assert mask.tolist() == [True, True, False]  # 01-31 + 4 weeks = 02-28: known that Friday
    mask = resolved_before(dates, pd.Timestamp("2020-02-27"), HORIZON)
    assert mask.tolist() == [True, False, False]


def test_combination_input_rejects_future_history():
    with pytest.raises(ValueError, match="reaches origin"):
        CombinationInput(
            "a",
            pd.Timestamp("2020-01-03"),
            np.zeros((2, 3)),
            np.zeros((1, 2, 3)),
            np.zeros(1),
            pd.DatetimeIndex(["2020-01-03"]),
        )


class Spy(LinearPool):
    """Linear pool that records what history it received at every origin."""

    seen: list[tuple[pd.Timestamp, pd.DatetimeIndex]] = []

    def combine(self, inp, levels):
        Spy.seen.append((inp.origin, inp.past_origins))
        return super().combine(inp, levels)


def _agents_table(weekly, origins, cov):
    tables = [
        run_backtest(RandomWalk(name="rw"), weekly, origins, HORIZON, LEVELS, 3, cov),
        run_backtest(
            RandomWalk(name="rw_mean", center="mean"), weekly, origins, HORIZON, LEVELS, 3, cov
        ),
    ]
    return pd.concat(tables, ignore_index=True)


def test_combiner_sees_only_resolved_origins():
    weekly, cov = _market()
    origins = make_origins("2016-01-01", "2017-12-29", 2)  # step < horizon: overlaps happen
    table = _agents_table(weekly, origins, cov)
    Spy.seen = []
    run_combination(Spy(agents=["rw", "rw_mean"]), table, weekly, origins, HORIZON, LEVELS, 3)
    assert Spy.seen
    for origin, past in Spy.seen:
        assert (past + pd.Timedelta(weeks=HORIZON) <= origin).all()
        # and nothing resolved was withheld
        expected = origins[origins + pd.Timedelta(weeks=HORIZON) <= origin]
        assert past.equals(expected)


@pytest.mark.parametrize(
    "combiner",
    [LinearPool(agents=["rw", "rw_mean"]), BPS(agents=["rw", "rw_mean"], **SMALL_BPS)],
    ids=["linear_pool", "bps"],
)
def test_combination_ignores_everything_after_the_origin(combiner):
    weekly, cov = _market()
    origins = make_origins("2016-01-01", "2018-06-29", 4)
    cutoff = origins[20]
    base = run_combination(
        combiner, _agents_table(weekly, origins, cov), weekly, origins, HORIZON, LEVELS, 3
    )

    # Replace every price known only after the cutoff (changes later outcomes and agents).
    rng = np.random.default_rng(99)
    shocked = {
        sid: s.where(s.index <= cutoff, s * np.exp(rng.normal(0, 0.3, len(s))))
        for sid, s in weekly.items()
    }
    other = run_combination(
        combiner, _agents_table(shocked, origins, cov), shocked, origins, HORIZON, LEVELS, 3
    )
    cols = [c for c in base.columns if c.startswith("q")]
    early = base["origin"] <= cutoff
    assert np.array_equal(base.loc[early, cols].to_numpy(), other.loc[early, cols].to_numpy())
    assert not np.array_equal(base.loc[~early, cols].to_numpy(), other.loc[~early, cols].to_numpy())


# --------------------------------------------------------------------------- M5 linear pool


def test_linear_pool_learns_to_trust_the_better_agent():
    rng = np.random.default_rng(1)
    n = 40
    y = rng.normal(0, 0.04, n + 1)
    good = np.stack([_normal_q(0, 0.04)] * (n + 1))
    bad = np.stack([_normal_q(0.08, 0.01)] * (n + 1))
    stack = np.stack([bad, good], axis=1)
    dates = pd.date_range("2010-01-01", periods=n + 1, freq="28D")
    inp = CombinationInput("a", dates[n], stack[n], stack[:n], y[:n], dates[:n])
    pool = LinearPool(agents=["bad", "good"])
    assert pool.weights(inp, LEVELS)[1] >= 0.9


def test_linear_pool_starts_with_equal_weights():
    stack = np.stack([_normal_q(0, 0.02), _normal_q(0, 0.04)])
    dates = pd.DatetimeIndex(["2010-01-01"])
    inp = CombinationInput("a", dates[0], stack, np.empty((0, 2, 99)), np.empty(0), dates[:0])
    assert np.allclose(LinearPool(agents=["x", "y"]).weights(inp, LEVELS), [0.5, 0.5])


# --------------------------------------------------------------------------- M4 BPS


def test_bps_filter_matches_conjugate_regression_without_discounting():
    """With beta = delta = 1 the DLM is a static normal/inverse-gamma regression."""
    rng = np.random.default_rng(0)
    n, j = 60, 2
    x = rng.normal(0, 0.05, (n, j))
    y = 0.01 + x @ np.array([0.7, 0.2]) + rng.normal(0, 0.03, n)
    bps = BPS(agents=["a", "b"], beta=1.0, delta=1.0)
    m0, c0, n0, s0 = bps._prior(np.array([0.002, 0.003]))
    ms, cs, ns, ds, ss = bps._forward_filter(y, x[None], m0, c0, n0, s0)

    design = np.column_stack([np.ones(n), x])
    prior_prec = s0 * np.linalg.inv(c0)
    post_prec = prior_prec + design.T @ design
    post_mean = np.linalg.solve(post_prec, prior_prec @ m0 + design.T @ y)
    d_n = n0 * s0 + y @ y + m0 @ prior_prec @ m0 - post_mean @ post_prec @ post_mean
    assert np.allclose(ms[-1, 0], post_mean)
    assert ns[-1] == pytest.approx(n0 + n)
    assert ds[-1, 0] == pytest.approx(d_n)
    assert np.allclose(cs[-1, 0], ss[-1, 0] * np.linalg.inv(post_prec))


def test_bps_corrects_a_biased_overconfident_agent():
    rng = np.random.default_rng(3)
    n = 80
    signal = rng.normal(0, 0.03, n + 1)
    y = signal + rng.normal(0, 0.03, n + 1)
    biased = 0.03 + 0.5 * signal[:, None] + 0.01 * Z  # off-centre and far too narrow
    honest = signal[:, None] + 0.03 * Z
    stack = np.stack([biased, honest], axis=1)
    dates = pd.date_range("2010-01-01", periods=n + 1, freq="28D")
    inp = CombinationInput("a", dates[n], stack[n], stack[:n], y[:n], dates[:n])
    q = BPS(agents=["biased", "honest"], seed=1).combine(inp, LEVELS)
    median = q[LEVELS == 0.5][0]
    half_width = (q[LEVELS == 0.84][0] - q[LEVELS == 0.16][0]) / 2
    assert median == pytest.approx(signal[n], abs=0.012)
    assert half_width == pytest.approx(0.03, rel=0.25)
    # and it beats the biased agent on CRPS for this outcome's distribution
    outcomes = signal[n] + rng.normal(0, 0.03, 2000)
    crps_bps = crps_from_quantiles(np.tile(q, (2000, 1)), LEVELS, outcomes).mean()
    crps_biased = crps_from_quantiles(np.tile(biased[n], (2000, 1)), LEVELS, outcomes).mean()
    assert crps_bps < crps_biased


def test_bps_is_deterministic_and_falls_back_with_little_history():
    stack = np.stack([_normal_q(0, 0.02), _normal_q(0.01, 0.04)])
    dates = pd.date_range("2010-01-01", periods=3, freq="28D")
    short = CombinationInput(
        "a", dates[2], stack, np.stack([stack, stack]), np.array([0.01, -0.02]), dates[:2]
    )
    bps = BPS(agents=["x", "y"], **SMALL_BPS)
    pool = quantiles.mixture(stack, np.array([0.5, 0.5]), LEVELS)
    assert np.allclose(bps.combine(short, LEVELS), pool)

    rng = np.random.default_rng(0)
    past = np.stack([stack] * 12)
    dates = pd.date_range("2010-01-01", periods=13, freq="28D")
    inp = CombinationInput("a", dates[12], stack, past, rng.normal(0, 0.03, 12), dates[:12])
    assert np.array_equal(bps.combine(inp, LEVELS), bps.combine(inp, LEVELS))


# --------------------------------------------------------------------------- M3 driver model


def test_driver_model_finds_the_planted_driver():
    weekly, cov = _market(seed=4)
    origins = make_origins("2016-01-01", "2019-12-27", 4)
    m3 = DriverModel(**FAST_M3)
    table = run_backtest(m3, weekly, origins, HORIZON, LEVELS, 3, cov)
    rw = run_backtest(RandomWalk(), weekly, origins, HORIZON, LEVELS, 3, cov)
    cols = [c for c in table.columns if c.startswith("q")]

    def mean_crps(t):
        kept = t[t["scored"]]
        return crps_from_quantiles(kept[cols].to_numpy(), LEVELS, kept["y_true"].to_numpy()).mean()

    assert mean_crps(table) < mean_crps(rw)


def test_driver_model_ignores_everything_after_the_origin():
    weekly, cov = _market(seed=5)
    origins = make_origins("2016-01-01", "2017-12-29", 4)
    cutoff = origins[10]
    m3 = DriverModel(**FAST_M3)
    base = run_backtest(m3, weekly, origins, HORIZON, LEVELS, 3, cov)

    rng = np.random.default_rng(7)
    weekly2 = {
        sid: s.where(s.index <= cutoff, s * np.exp(rng.normal(0, 0.3, len(s))))
        for sid, s in weekly.items()
    }
    cov2 = {
        sid: f.where(f.index.to_series().le(cutoff).to_numpy()[:, None], f * 3.0)
        for sid, f in cov.items()
    }
    other = run_backtest(m3, weekly2, origins, HORIZON, LEVELS, 3, cov2)
    cols = [c for c in base.columns if c.startswith("q")]
    early = base["origin"] <= cutoff
    assert np.array_equal(base.loc[early, cols].to_numpy(), other.loc[early, cols].to_numpy())
    assert not np.array_equal(base.loc[~early, cols].to_numpy(), other.loc[~early, cols].to_numpy())


def test_driver_model_rejects_short_history():
    weekly, cov = _market(end="2009-06-26")
    origins = make_origins("2009-06-26", "2009-06-26", 1)
    with pytest.raises(ValueError, match="training rows"):
        run_backtest(DriverModel(min_train=40), weekly, origins, HORIZON, LEVELS, 0, cov)


def test_build_model_knows_the_new_types():
    assert isinstance(build_model({"type": "driver_model", "name": "m3"}), DriverModel)
    assert isinstance(build_model({"type": "bps", "name": "m4", "agents": ["a", "b"]}), BPS)
    assert isinstance(
        build_model({"type": "linear_pool", "name": "m5", "agents": ["a", "b"]}), LinearPool
    )


# --------------------------------------------------------------------------- config end to end


@pytest.mark.parametrize("horizon", [4, [1, 4, 8]], ids=["h4", "h1-4-8"])
def test_poc_config_runs_end_to_end(tmp_path, monkeypatch, horizon):
    """configs/poc_bps.yaml through run.py on synthetic tables, Chronos-2 replaced by M0."""
    config = yaml.safe_load((CONFIG_DIR / "poc_bps.yaml").read_text(encoding="utf-8"))
    reg = {}
    for i, name in enumerate([*config["targets"], *config["drivers"]]):
        obs = pd.date_range("2008-01-02", "2018-06-29", freq="B")
        rng = np.random.default_rng(i)
        values = 100 * np.exp(np.cumsum(rng.normal(0, 0.01, len(obs))))
        table = pd.DataFrame(
            {
                "series_id": name,
                "observation_date": obs,
                "value": values,
                "release_date": obs + pd.Timedelta(days=1),
            }
        )
        reg[name] = {"path": f"data/clean/{name}.parquet", "weekly_agg": "last"}
        schema.write_clean(table, tmp_path / reg[name]["path"])
    monkeypatch.setattr(weekly, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(run_module, "load_registry", lambda: reg)

    def fake_build(spec):
        if spec["type"] == "chronos2":
            return RandomWalk(name=spec["name"], center="mean")
        if spec["type"] == "driver_model":
            return build_model({**spec, **FAST_M3})
        if spec["type"] == "bps":
            return build_model({**spec, **SMALL_BPS})
        return build_model(spec)

    monkeypatch.setattr(run_module, "build_model", fake_build)
    config = {
        **config,
        "origins": {"start": "2016-01-01", "end": None, "step_weeks": 4},
        "warmup_origins": 10,
        "horizon": horizon,
    }
    scored = run_module.run(config)
    horizons = [horizon] if isinstance(horizon, int) else horizon
    assert sorted(scored["horizon"].unique()) == horizons
    names = [m["name"] for m in config["models"]]
    assert sorted(scored["model"].unique()) == sorted(names)
    summary = run_module.summarize(scored)
    assert set(summary["series_id"]) == set(config["targets"])
    assert summary["crps"].notna().all()
    # every model is scored on the same origins
    counts = summary.groupby(["series_id", "horizon"])["n_origins"].nunique()
    assert (counts == 1).all()


def test_mixture_is_exact_with_a_point_mass():
    """Tied quantiles are an atom; the pooled quantiles must sit on it, not beside it."""
    atom = np.zeros(len(LEVELS))
    q = np.stack([atom, _normal_q(0.0, 0.05)])
    pooled = quantiles.mixture(q, np.array([0.5, 0.5]), LEVELS)
    inside = (LEVELS >= 0.26) & (LEVELS <= 0.74)
    assert np.array_equal(pooled[inside], np.zeros(inside.sum()))
    assert (np.diff(pooled) >= 0).all()


def test_bps_refuses_uneven_origins():
    weekly, cov = _market()
    origins = make_origins("2016-01-01", "2017-12-29", 4)
    table = _agents_table(weekly, origins, cov)
    table = table[table["origin"] != origins[7]]  # a gap
    with pytest.raises(ValueError, match="evenly spaced"):
        run_combination(
            BPS(agents=["rw", "rw_mean"], **SMALL_BPS), table, weekly, origins, HORIZON, LEVELS, 3
        )


def test_bps_steps_ahead_counts_origin_steps():
    dates = pd.date_range("2016-01-01", periods=10, freq="28D")
    stack = np.zeros((2, 99))

    def inp(n_past, at):
        past = np.zeros((n_past, 2, 99))
        return CombinationInput("a", dates[at], stack, past, np.zeros(n_past), dates[:n_past])

    assert steps_ahead(inp(5, 5)) == 1  # h <= step: previous origin resolved
    assert steps_ahead(inp(5, 6)) == 2  # h = 8 weeks, step 4: origins 0-4 resolved at 6
    # with a single resolved origin the runner's grid step is needed (h = 13: 4 steps)
    one = CombinationInput(
        "a", dates[4], stack, np.zeros((1, 2, 99)), np.zeros(1), dates[:1], dates[1] - dates[0]
    )
    assert steps_ahead(one) == 4


def test_bps_wider_for_more_steps_ahead():
    rng = np.random.default_rng(2)
    stack = np.stack([_normal_q(0, 0.02), _normal_q(0.01, 0.04)])
    dates = pd.date_range("2010-01-01", periods=30, freq="28D")
    y = rng.normal(0, 0.03, 20)
    bps = BPS(agents=["x", "y"], beta=0.9, **SMALL_BPS)
    near = bps.combine(
        CombinationInput("a", dates[20], stack, np.stack([stack] * 20), y, dates[:20]), LEVELS
    )
    far = bps.combine(
        CombinationInput("a", dates[25], stack, np.stack([stack] * 20), y, dates[:20]), LEVELS
    )
    assert far[-5] - far[4] > near[-5] - near[4]


def test_bps_draws_differ_across_series():
    rng = np.random.default_rng(0)
    stack = np.stack([_normal_q(0, 0.02), _normal_q(0.01, 0.04)])
    dates = pd.date_range("2010-01-01", periods=13, freq="28D")
    y = rng.normal(0, 0.03, 12)
    bps = BPS(agents=["x", "y"], **SMALL_BPS)
    a = bps.combine(
        CombinationInput("a", dates[12], stack, np.stack([stack] * 12), y, dates[:12]), LEVELS
    )
    b = bps.combine(
        CombinationInput("b", dates[12], stack, np.stack([stack] * 12), y, dates[:12]), LEVELS
    )
    assert not np.array_equal(a, b)


def test_duplicate_model_names_fail_before_running(monkeypatch):
    def boom(spec):
        raise AssertionError("no model should be built")

    monkeypatch.setattr(run_module, "build_model", boom)
    monkeypatch.setattr(run_module, "load_registry", boom)
    config = yaml.safe_load((CONFIG_DIR / "poc_bps.yaml").read_text(encoding="utf-8"))
    config["models"].append({"type": "random_walk", "name": "m0_random_walk"})
    with pytest.raises(ValueError, match="unique"):
        run_module.run(config)


@pytest.mark.parametrize("bad", [0, [4, 4], [], "4", [1.5]])
def test_config_horizons_rejects_bad_values(bad):
    with pytest.raises(ValueError, match="horizon"):
        run_module.config_horizons({"horizon": bad})
