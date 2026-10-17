"""Unit conversions, spreads and crush shares. Pure functions, no I/O except constants.

Spreads are computed on Friday-aligned values; a derived series' release date is the max
of its inputs' release dates (see :func:`derived_release`).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from undercurrent.data import common


def cents_lb_to_usd_t(cents_per_lb, lb_per_tonne: float | None = None):
    """Soybean oil: cents/lb -> USD/tonne (100 c/lb = 2204.62 USD/t)."""
    lb = common.constant("lb_per_tonne") if lb_per_tonne is None else lb_per_tonne
    return np.asarray(cents_per_lb, dtype=float) / 100.0 * lb


def myr_t_to_usd_t(myr_per_tonne, myr_per_usd):
    """Palm oil: MYR/t divided by MYR per USD."""
    return np.asarray(myr_per_tonne, dtype=float) / np.asarray(myr_per_usd, dtype=float)


def usd_gal_to_usd_t(usd_per_gal, gal_per_tonne: float | None = None):
    """Diesel: USD/gal x gallons per tonne."""
    gal = common.constant("gal_per_tonne_ulsd") if gal_per_tonne is None else gal_per_tonne
    return np.asarray(usd_per_gal, dtype=float) * gal


def log_ratio(oil_usd_t, diesel_usd_t):
    """Main spread form: log(oil / diesel), both in USD/t."""
    return np.log(np.asarray(oil_usd_t, dtype=float) / np.asarray(diesel_usd_t, dtype=float))


def level_spread(oil_usd_t, diesel_usd_t):
    """Diagnostic spread form: oil - diesel in USD/t."""
    return np.asarray(oil_usd_t, dtype=float) - np.asarray(diesel_usd_t, dtype=float)


def oil_share(
    oil_cents_lb,
    meal_usd_short_ton,
    oil_lb_bu: float | None = None,
    meal_st_bu: float | None = None,
):
    """Oil share of crush value per bushel: oil_value / (oil_value + meal_value)."""
    oil_lb = common.constant("crush_oil_lb_per_bu") if oil_lb_bu is None else oil_lb_bu
    meal_st = common.constant("crush_meal_short_ton_per_bu") if meal_st_bu is None else meal_st_bu
    oil_value = oil_lb * np.asarray(oil_cents_lb, dtype=float) / 100.0
    meal_value = meal_st * np.asarray(meal_usd_short_ton, dtype=float)
    return oil_value / (oil_value + meal_value)


def board_crush(oil_cents_lb, meal_usd_short_ton, soybean_usd_bu, oil_lb_bu=None, meal_st_bu=None):
    """Board crush margin in USD/bu: oil value + meal value - soybean price."""
    oil_lb = common.constant("crush_oil_lb_per_bu") if oil_lb_bu is None else oil_lb_bu
    meal_st = common.constant("crush_meal_short_ton_per_bu") if meal_st_bu is None else meal_st_bu
    return (
        oil_lb * np.asarray(oil_cents_lb, dtype=float) / 100.0
        + meal_st * np.asarray(meal_usd_short_ton, dtype=float)
        - np.asarray(soybean_usd_bu, dtype=float)
    )


def derived_release(*release_dates: pd.Series) -> pd.Series:
    """Release date of a derived series: the latest of its inputs' release dates."""
    frame = pd.concat(release_dates, axis=1)
    return frame.max(axis=1, skipna=False)
