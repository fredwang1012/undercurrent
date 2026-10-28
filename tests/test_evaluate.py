"""Evaluation report: bootstrap, effective n, comparisons, regimes (synthetic, no data)."""

import numpy as np
import pandas as pd
import pytest

from undercurrent.backtest import evaluate


def _scored(seed=0):
    """A scored table with two series, two horizons and three models."""
    rng = np.random.default_rng(seed)
    origins = pd.date_range("2017-12-29", "2026-08-28", freq="28D")
    rows = []
    for series_id in ["palm_oil_usd", "soybean_oil"]:
        for horizon in [4, 8]:
            base = 0.05 + rng.normal(0, 0.005, len(origins))
            # m1 ties m2 exactly (a null pair); m4 is uniformly better.
            for model, crps in [
                ("m2_chronos2", base),
                ("m1_chronos2", base),
                ("m4_bps", base - 0.005),
            ]:
                rows.append(
                    pd.DataFrame(
                        {
                            "series_id": series_id,
                            "model": model,
                            "origin": origins,
                            "horizon": horizon,
                            "scored": True,
                            "crps": crps,
                            "cover80": rng.random(len(origins)) < 0.8,
                            "cover90": rng.random(len(origins)) < 0.9,
                            "pit": rng.random(len(origins)),
                        }
                    )
                )
    return pd.concat(rows, ignore_index=True)


def test_bootstrap_covers_the_mean_and_is_deterministic():
    values = np.random.default_rng(1).normal(0.3, 1.0, 400)
    lo, hi = evaluate.block_bootstrap_ci(values, n_boot=2000)
    assert lo < values.mean() < hi
    # with block 1 it is the iid bootstrap: width ~ 2 * 1.96 * sd / sqrt(n)
    lo1, hi1 = evaluate.block_bootstrap_ci(values, block=1, n_boot=4000)
    assert hi1 - lo1 == pytest.approx(2 * 1.96 * values.std() / np.sqrt(400), rel=0.05)
    assert (lo, hi) == evaluate.block_bootstrap_ci(values, n_boot=2000)


def test_effective_n_shrinks_with_autocorrelation():
    rng = np.random.default_rng(2)
    white = rng.normal(size=500)
    ar = np.zeros(500)
    for t in range(1, 500):
        ar[t] = 0.7 * ar[t - 1] + rng.normal()
    assert evaluate.effective_n(white) > 400
    assert evaluate.effective_n(ar) < 150


def test_compare_pair_signs_and_pooling():
    scored = _scored()
    table = evaluate.compare_pair(scored, "m2_chronos2", "m4_bps", n_boot=500)
    assert set(table["series_id"]) == {"palm_oil_usd", "soybean_oil", "all"}
    assert set(table["horizon"]) == {4, 8}
    assert (table["diff"] > 0).all()  # m4 has lower CRPS by construction
    assert (table["verdict"] == "m4_bps better").all()
    null = evaluate.compare_pair(scored, "m2_chronos2", "m1_chronos2", n_boot=500)
    assert (null["verdict"] == evaluate.NULL_VERDICT).all()


def test_compare_pair_uses_only_origins_scored_for_both():
    scored = _scored()
    later = scored["origin"] > "2020-01-01"
    scored.loc[(scored["model"] == "m4_bps") & ~later, "scored"] = False
    table = evaluate.compare_pair(scored, "m2_chronos2", "m4_bps", n_boot=200)
    expected = scored[(scored["model"] == "m4_bps") & scored["scored"]]["origin"].nunique()
    assert (table["n"] == expected).all()


def test_default_pairs_put_the_primary_first():
    models = ["m0_random_walk", "m1_chronos2", "m2_chronos2_brent", "m3_driver", "m4_bps"]
    pairs = evaluate.resolve_pairs(models, None)
    assert pairs[0] == ("m2_chronos2_brent", "m4_bps")
    assert ("m0_random_walk", "m3_driver") in pairs
    assert evaluate.resolve_pairs(models, ["a:b"]) == [("a", "b")]
    with pytest.raises(ValueError):
        evaluate.resolve_pairs(models, ["ab"])


def test_regimes_and_post_release_window():
    table = evaluate.regime_table(_scored())
    assert set(table["window"]) == {
        *evaluate.REGIMES,
        "post Chronos-2 release",
        "post 2025-10-30 (alt. cutoff)",
    }
    post = table[table["window"] == "post Chronos-2 release"]
    assert post["n"].between(1, 13).all()  # 2025-10-20 to 2026-08-28, every 4 weeks


def test_report_has_no_prices_and_writes(tmp_path, monkeypatch):
    scored = _scored()
    scored["q0.5"] = 123.456  # quantiles and outcomes must not reach the report
    scored["y_true"] = 98.7654
    run_dir = tmp_path / "results" / "demo"
    run_dir.mkdir(parents=True)
    scored.to_parquet(run_dir / "forecasts.parquet")
    monkeypatch.setattr(evaluate, "RESULTS_DIR", tmp_path / "results")
    out = evaluate.main(["--run", "demo", "--n-boot", "200", "--out", str(tmp_path / "r.md")])
    text = out.read_text(encoding="utf-8")
    assert "### Primary: m4_bps vs m2_chronos2, h = 4 weeks" in text
    assert "## By regime" in text
    primary = text.split("### Primary")[1].split("### All pairs")[0]
    assert "| 8 |" not in primary  # only the primary horizon in the primary table
    assert "123.456" not in text and "98.765" not in text


def test_no_primary_label_without_m2():
    scored = _scored()
    scored = scored[scored["model"] != "m2_chronos2"]
    text = evaluate.build_report(scored, "demo", n_boot=100)
    assert "Primary" not in text


def test_too_few_origins_gives_no_verdict():
    assert evaluate.verdict(0.0015, 0.0015, "c", "b", n=3) == evaluate.TOO_FEW
    assert evaluate.verdict(0.001, 0.002, "c", "b", n=50) == "c better"


def test_effective_n_never_nan():
    assert evaluate.effective_n(np.array([0, 0, 0, 0, 0.01])) == 5


def test_report_survives_a_pair_without_shared_origins():
    scored = _scored()
    scored.loc[scored["model"] == "m4_bps", "scored"] = False
    text = evaluate.build_report(scored, "demo", pairs=["m2_chronos2:m4_bps"], n_boot=100)
    assert "No origins" in text
