import numpy as np
import pytest
from scipy import stats

from undercurrent.backtest import inference, metrics
from undercurrent.models.chronos2_frame import QUANTILE_LEVELS

LEVELS = np.array(QUANTILE_LEVELS)


def test_crps_matches_normal_closed_form():
    q = stats.norm.ppf(LEVELS)[None, :]
    y = 0.3
    exact = y * (2 * stats.norm.cdf(y) - 1) + 2 * stats.norm.pdf(y) - 1 / np.sqrt(np.pi)
    got = metrics.crps_from_quantiles(q, LEVELS, np.array([y]))[0]
    assert got == pytest.approx(exact, rel=0.03)


def test_interval_and_pit():
    q = np.linspace(-1, 1, 99)[None, :]
    hit = lambda y: bool(metrics.coverage(q, LEVELS, np.array([y]), 0.8)[0])  # noqa: E731
    assert hit(0.0) and not hit(0.99)
    pit = lambda y: float(metrics.pit(q, LEVELS, np.array([y]))[0])  # noqa: E731
    assert pit(0.0) == pytest.approx(0.5)
    assert pit(5.0) == 0.99 or pit(5.0) == 1.0
    assert pit(-5.0) <= 0.01


def test_bootstrap_is_seeded_and_brackets_mean():
    d = np.random.default_rng(0).normal(0.01, 0.02, 114)
    a = inference.moving_block_bootstrap(d)
    b = inference.moving_block_bootstrap(d)
    assert a == b and a[1] < a[0] < a[2]


def test_effective_n_white_noise_close_to_n():
    d = np.random.default_rng(1).normal(size=500)
    assert 400 < inference.effective_n(d) <= 500
