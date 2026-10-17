import numpy as np
import pytest

from undercurrent.data import common
from undercurrent.drivers import derive


def test_cents_lb_to_usd_t():
    assert derive.cents_lb_to_usd_t(100.0) == pytest.approx(2204.62262)
    assert derive.cents_lb_to_usd_t(50.0) == pytest.approx(1102.31131)


def test_myr_to_usd():
    # brief example: 4,600 MYR/t at 4.6 MYR/USD is 1,000 USD/t
    assert derive.myr_t_to_usd_t(4600.0, 4.6) == pytest.approx(1000.0)


def test_usd_gal_to_usd_t_uses_config_constant():
    gal = common.constant("gal_per_tonne_ulsd")
    assert derive.usd_gal_to_usd_t(2.0) == pytest.approx(2.0 * gal)
    assert derive.usd_gal_to_usd_t(2.0, gal_per_tonne=300.0) == pytest.approx(600.0)


def test_gal_per_tonne_matches_stated_density():
    # 1000 kg / 0.845 kg/L / 3.785411784 L/gal
    assert common.constant("gal_per_tonne_ulsd") == pytest.approx(
        1000 / 0.845 / 3.785411784, abs=0.1
    )


def test_exact_mass_constants():
    assert common.constant("lb_per_tonne") == pytest.approx(1000 / 0.45359237, rel=1e-8)
    assert common.constant("short_ton_kg") == pytest.approx(2000 * 0.45359237, rel=1e-8)


def test_log_ratio_is_scale_free_in_constant():
    oil = np.array([1000.0, 1100.0])
    d1 = derive.usd_gal_to_usd_t(np.array([2.0, 2.5]), 300.0)
    d2 = derive.usd_gal_to_usd_t(np.array([2.0, 2.5]), 320.0)
    diff = derive.log_ratio(oil, d1) - derive.log_ratio(oil, d2)
    assert np.allclose(diff, diff[0])
