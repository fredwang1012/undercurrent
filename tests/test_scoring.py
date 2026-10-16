import numpy as np
import pytest
from scipy import stats

from undercurrent import scoring
from undercurrent.forecast import QUANTILE_LEVELS


def test_crps_matches_normal_closed_form():
    q = stats.norm.ppf(QUANTILE_LEVELS)
    y = 0.3
    exact = y * (2 * stats.norm.cdf(y) - 1) + 2 * stats.norm.pdf(y) - 1 / np.sqrt(np.pi)
    assert scoring.crps_from_quantiles(QUANTILE_LEVELS, q, y) == pytest.approx(exact, rel=0.03)


def test_interval_and_pit():
    q = np.linspace(-1, 1, 99)
    assert scoring.interval_hit(QUANTILE_LEVELS, q, 0.0, 0.8)
    assert not scoring.interval_hit(QUANTILE_LEVELS, q, 0.99, 0.8)
    assert scoring.pit(QUANTILE_LEVELS, q, 0.0) == pytest.approx(0.5)
    assert scoring.pit(QUANTILE_LEVELS, q, 5.0) == 1.0
    assert scoring.pit(QUANTILE_LEVELS, q, -5.0) == 0.0


def test_bootstrap_is_seeded_and_brackets_mean():
    d = np.random.default_rng(0).normal(0.01, 0.02, 114)
    a = scoring.moving_block_bootstrap(d)
    b = scoring.moving_block_bootstrap(d)
    assert a == b and a[1] < a[0] < a[2]


def test_effective_n_white_noise_close_to_n():
    d = np.random.default_rng(1).normal(size=500)
    assert 400 < scoring.effective_n(d) <= 500
