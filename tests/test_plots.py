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
