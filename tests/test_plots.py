"""Figures build from a scored table (CI installs matplotlib; skipped where it is missing)."""

import numpy as np
import pandas as pd
import pytest

matplotlib = pytest.importorskip("matplotlib")
matplotlib.use("Agg")

from undercurrent.backtest import plots  # noqa: E402


def _scored():
    rng = np.random.default_rng(0)
    origins = pd.date_range("2018-01-05", periods=40, freq="28D")
    rows = []
    for series_id in ["palm_oil_usd", "soybean_oil"]:
        for model in ["m0_random_walk", "m1_chronos2", "m2_chronos2_brent", "m4_bps"]:
            rows.append(
                pd.DataFrame(
                    {
                        "series_id": series_id,
                        "model": model,
                        "origin": origins,
                        "horizon": 4,
                        "scored": True,
                        "crps": 0.05 + rng.normal(0, 0.005, 40),
                        "cover80": rng.random(40) < 0.8,
                        "cover90": rng.random(40) < 0.9,
                        "pit": rng.random(40),
                    }
                )
            )
    return pd.concat(rows, ignore_index=True)


def test_every_figure_builds():
    scored = _scored()
    figs = [
        plots.crps_skill(scored),
        plots.coverage(scored, horizon=4),
        plots.pit_histograms(scored, ["m1_chronos2", "m4_bps"], horizon=4),
        plots.cumulative_difference(scored, "m2_chronos2_brent", "m4_bps", horizon=4),
    ]
    assert all(f.axes for f in figs)


def test_colours_follow_the_model_not_the_rank():
    assert plots.model_color("m4_bps") == plots.model_color("m4_bps_other_name")
    assert plots.model_color("m1_chronos2") != plots.model_color("m2_chronos2_brent")
    with pytest.raises(KeyError):
        plots.crps_skill(_scored(), reference="m9_missing")


def _forecasts(horizon=4):
    """Weekly prices and a scored table with Normal return quantiles for m1, m2 and m4."""
    from statistics import NormalDist

    from undercurrent.backtest.metrics import quantile_columns

    weeks = pd.date_range("2015-01-02", "2020-12-25", freq="W-FRI")
    rng = np.random.default_rng(1)
    prices = pd.Series(500 * np.exp(np.cumsum(rng.normal(0, 0.02, len(weeks)))), index=weeks)
    origins = weeks[::4][10:60]
    levels = np.round(np.arange(0.01, 0.995, 0.01), 4)
    z = np.array([NormalDist().inv_cdf(v) for v in levels])
    rows = []
    for k, model in enumerate(["m1_chronos2", "m2_chronos2_shortlist", "m4_bps"]):
        mean = rng.normal(0, 0.01, len(origins))
        q = mean[:, None] + (0.03 + 0.01 * k) * z[None, :]
        frame = pd.DataFrame(q, columns=quantile_columns(levels))
        frame.insert(0, "series_id", "palm_oil_usd")
        frame.insert(1, "model", model)
        frame.insert(2, "origin", origins)
        frame.insert(3, "horizon", horizon)
        frame.insert(4, "scored", True)
        later = origins + pd.Timedelta(weeks=horizon)
        y = np.log(prices.reindex(later).to_numpy()) - np.log(prices.reindex(origins).to_numpy())
        frame.insert(5, "y_true", y)
        rows.append(frame)
    return pd.concat(rows, ignore_index=True), prices


def test_price_quantiles_convert_returns_at_the_origin_price():
    scored, prices = _forecasts()
    frame = plots.price_quantiles(scored, prices, "palm_oil_usd", "m1_chronos2", 4)
    origin = frame.index[3]
    p_t = prices.loc[origin]
    row = scored[(scored["model"] == "m1_chronos2") & (scored["origin"] == origin)].iloc[0]
    assert frame.loc[origin, "p_origin"] == p_t
    assert frame.loc[origin, "target_week"] == origin + pd.Timedelta(weeks=4)
    assert frame.loc[origin, "price_q50"] == pytest.approx(p_t * np.exp(row["q0.5"]))
    assert frame.loc[origin, "price_q05"] == pytest.approx(p_t * np.exp(row["q0.05"]))
    # the realised price is the origin price grown by the realised return
    assert np.allclose(frame["p_origin"] * np.exp(frame["y_true"]), frame["realised"])
    assert frame.loc[origin, "realised"] == prices.loc[origin + pd.Timedelta(weeks=4)]
    with pytest.raises(ValueError, match="no scored forecasts"):
        plots.price_quantiles(scored, prices, "palm_oil_usd", "m1_chronos2", 13)


def test_forecast_bands_are_ordered():
    scored, prices = _forecasts()
    frame = plots.price_quantiles(scored, prices, "palm_oil_usd", "m4_bps", 4)
    for prefix in ["", "price_"]:
        cols = [f"{prefix}{name}" for name in ["q05", "q10", "q50", "q90", "q95"]]
        assert (np.diff(frame[cols].to_numpy(), axis=1) > 0).all()


def test_forecast_figures_show_returns_by_default():
    scored, prices = _forecasts()
    fan = plots.forecast_fan(scored, "palm_oil_usd", "m1_chronos2", 4)
    (ax,) = fan.axes  # one panel: returns only, no price
    assert len(ax.collections) >= 3  # 2 bands + realised dots
    assert ax.get_ylabel() == "4-week log return"
    assert fan._suptitle.get_text() == (
        "Chronos-2 zero-shot (no drivers), palm oil, 4-week forecasts"
    )
    models = ["m1_chronos2", "m2_chronos2_shortlist", "m4_bps"]
    compare = plots.forecast_compare(scored, "palm_oil_usd", models, 4)
    (ax,) = compare.axes
    labels = ax.get_legend_handles_labels()[1]
    assert all(f"{m}: median" in labels for m in models)
    assert "price" not in " ".join(labels) and "price" not in ax.get_ylabel()
    # the legend sits below the panel, not over the bands
    assert ax.get_legend() is None and len(compare.legends) == 1
    assert plots.model_label("m2_brent") == "Chronos-2 with drivers as covariates (m2_brent)"


def test_forecast_figures_with_prices_add_a_price_panel():
    scored, prices = _forecasts()
    fan = plots.forecast_fan(scored, "palm_oil_usd", "m1_chronos2", 4, prices, unit="USD/tonne")
    top, bottom = fan.axes
    assert len(top.collections) >= 3 and len(bottom.collections) >= 3
    assert top.get_ylabel() == "price (USD/tonne)"
    models = ["m1_chronos2", "m4_bps"]
    compare = plots.forecast_compare(scored, "palm_oil_usd", models, 4, prices)
    assert compare.axes[0].get_ylabel() == "price"


def test_return_quantiles_need_no_prices():
    scored, _ = _forecasts()
    frame = plots.return_quantiles(scored, "palm_oil_usd", "m1_chronos2", 4)
    assert list(frame.columns) == ["target_week", "y_true", "q05", "q10", "q50", "q90", "q95"]
    assert (frame["target_week"] - frame.index == pd.Timedelta(weeks=4)).all()
