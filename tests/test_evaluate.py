"""Evaluation report: bootstrap, effective n, comparisons, regimes (synthetic, no data)."""

from statistics import NormalDist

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


def test_score_table_has_a_ci_for_every_metric():
    table = evaluate.score_table(_scored(), n_boot=300)
    for metric in evaluate.SCORE_METRICS:
        lo, mid, hi = table[f"{metric}_lo"], table[metric], table[f"{metric}_hi"]
        assert ((lo <= mid + 1e-12) & (mid <= hi + 1e-12)).all()
    assert "all" in set(table["series_id"])  # pooled over series, resampled together
    pooled = table[(table["series_id"] == "all") & (table["model"] == "m4_bps")]
    assert (pooled["n"] == _scored()["origin"].nunique()).all()


def test_mean_ci_needs_two_blocks():
    mean, lo, hi = evaluate.mean_ci(np.array([0.1, 0.2, 0.3]))
    assert mean == pytest.approx(0.2) and np.isnan(lo) and np.isnan(hi)
    assert "too few origins" in evaluate.ci_text(mean, lo, hi)


def test_relative_ci_matches_absolute_ci():
    table = evaluate.compare_pair(_scored(), "m2_chronos2", "m4_bps", n_boot=300)
    assert np.allclose(table["rel_low"], table["ci_low"] / table["baseline_mean"])
    assert np.allclose(table["rel_high"], table["ci_high"] / table["baseline_mean"])


def test_coverage_comparison_sign_and_verdict():
    scored = _scored()
    is_m4, is_m1 = scored["model"] == "m4_bps", scored["model"] == "m1_chronos2"
    scored.loc[is_m4, "cover90"] = True
    scored.loc[is_m1, "cover90"] = np.arange(is_m1.sum()) % 2 == 0  # covers half the time
    table = evaluate.compare_coverage(scored, "m1_chronos2", "m4_bps", 0.9, n_boot=300)
    assert (table["diff"] > 0.4).all()
    assert (table["ci_low"] > 0).all()
    assert (table["verdict"] == "m4_bps covers more").all()


def test_regime_table_has_cis():
    table = evaluate.regime_table(_scored(), n_boot=200)
    big = table[table["n"] >= 8]
    assert ((big["crps_lo"] <= big["crps"]) & (big["crps"] <= big["crps_hi"])).all()


def test_report_shows_intervals_everywhere():
    text = evaluate.build_report(_scored(), "demo", n_boot=200)
    for section in [
        "## Headline: h = 4 weeks",
        "## Scores",
        "## CRPS comparisons",
        "## Calibration comparisons",
        "## By regime",
    ]:
        assert section in text
    headline = text.split("## Headline")[1].split("## Scores")[0]
    assert headline.count("[") >= 12  # 3 models x (2 series + all) x 2 metrics, minus none


def test_readme_block_is_replaced_and_rest_kept(tmp_path):
    readme = tmp_path / "README.md"
    start, end = evaluate.README_START, evaluate.README_END
    readme.write_text(f"intro\n{start}\nold table\n{end}\noutro\n", encoding="utf-8")
    evaluate.update_readme(readme, _scored(), "demo", n_boot=200)
    text = readme.read_text(encoding="utf-8")
    assert text.startswith("intro\n") and text.endswith("outro\n")
    assert "old table" not in text and "M4 BPS" in text and "[" in text
    assert "all CRPS" not in text  # README table lists the commodities only
    evaluate.update_readme(readme, _scored(), "demo", n_boot=200)  # idempotent
    assert readme.read_text(encoding="utf-8").count(start) == 1


def test_readme_without_markers_is_refused(tmp_path):
    readme = tmp_path / "README.md"
    readme.write_text("no markers\n", encoding="utf-8")
    with pytest.raises(ValueError, match="needs exactly one"):
        evaluate.update_readme(readme, _scored(), "demo", n_boot=200)


# --------------------------------------------------------------------------- ranking and widths


def _ranked(seed=0):
    """Five models with known order: m4 < m1 = m5 < m2 < m0 in CRPS at every origin."""
    scored = _scored(seed)
    base = scored[scored["model"] == "m1_chronos2"]
    extra = [
        base.assign(model="m0_random_walk", crps=base["crps"] + 0.01),
        base.assign(model="m5_linear_pool"),  # ties m1 exactly
    ]
    scored = pd.concat([scored, *extra], ignore_index=True)
    is_m2 = scored["model"] == "m2_chronos2"
    scored.loc[is_m2, "crps"] = scored.loc[is_m2, "crps"] + 0.002
    return scored


def test_ranking_sorts_by_crps_and_checks_each_model_against_m1():
    table = evaluate.ranking_table(_ranked(), n_boot=300)
    assert set(table["series_id"]) == {"palm_oil_usd", "soybean_oil", "all"}
    for _, g in table.groupby(["series_id", "horizon"]):
        assert list(g["rank"]) == list(range(1, len(g) + 1))
        assert g["crps"].is_monotonic_increasing
        assert list(g["model"]) == [
            "m4_bps",
            "m1_chronos2",
            "m5_linear_pool",
            "m2_chronos2",
            "m0_random_walk",
        ]
    by_model = table.groupby("model")["verdict"].unique().map(list).to_dict()
    assert by_model == {
        "m4_bps": ["better"],
        "m1_chronos2": ["reference"],
        "m5_linear_pool": ["no detectable difference"],
        "m2_chronos2": ["worse"],
        "m0_random_walk": ["worse"],
    }
    m4 = table[table["model"] == "m4_bps"]
    assert ((m4["vs_ref"] > 0) & (m4["vs_ref_lo"] > 0)).all()  # positive = lower CRPS than m1
    m1 = table[table["model"] == "m1_chronos2"]
    assert m1["vs_ref"].isna().all()


def test_m1_rank_summary():
    table = evaluate.ranking_table(_ranked(), n_boot=200)
    ranks = evaluate.reference_rank_table(table, "m1_chronos2")
    assert list(ranks["series_id"]) == ["palm_oil_usd", "soybean_oil", "all"]
    assert list(ranks.columns) == ["series_id", "h = 4", "h = 8"]
    assert (ranks[["h = 4", "h = 8"]] == "2 of 5").all().all()


def test_ranking_without_m1_has_no_paired_column():
    scored = _scored()
    scored = scored[scored["model"] != "m1_chronos2"]
    table = evaluate.ranking_table(scored, n_boot=200)
    assert (table["verdict"] == "").all() and table["vs_ref"].isna().all()
    text = evaluate.build_report(scored, "demo", n_boot=100)
    assert "## Model ranking" in text and "## Chronos-2's rank" not in text


def _with_quantiles(scored):
    """Add the 0.05 / 0.1 / 0.9 / 0.95 columns: widths 0.04 (80%) and 0.06 (90%) for m1,
    and widths growing with the horizon for m4 (0.01 per week, 80%; 1.5 times that, 90%)."""
    scored = scored.copy()
    half80 = np.where(scored["model"] == "m1_chronos2", 0.02, 0.005 * scored["horizon"])
    scored["q0.1"], scored["q0.9"] = -half80, half80
    scored["q0.05"], scored["q0.95"] = -1.5 * half80, 1.5 * half80
    return scored


def test_interval_width_by_horizon():
    widths = evaluate.interval_width_table(_with_quantiles(_scored()), n_boot=300)
    assert set(widths["interval"]) == {"80%", "90%"}
    assert "all" not in set(widths["series_id"])
    w = widths.set_index(["series_id", "model", "interval", "horizon"])["width"]
    assert w[("palm_oil_usd", "m1_chronos2", "80%", 4)] == pytest.approx(0.04)
    assert w[("palm_oil_usd", "m1_chronos2", "90%", 8)] == pytest.approx(0.06)
    assert w[("soybean_oil", "m4_bps", "80%", 8)] == pytest.approx(0.08)
    assert w[("soybean_oil", "m4_bps", "90%", 4)] == pytest.approx(0.06)
    assert (widths["width_lo"] <= widths["width"] + 1e-12).all()
    assert (widths["width"] <= widths["width_hi"] + 1e-12).all()
    # only scored origins count
    scored = _with_quantiles(_scored())
    scored.loc[scored["origin"] < "2020-01-01", "scored"] = False
    fewer = evaluate.interval_width_table(scored, n_boot=100)
    assert (fewer["n"] == (scored["scored"] & (scored["model"] == "m4_bps")).sum() / 4).all()


def test_report_has_ranking_rank_and_width_sections():
    text = evaluate.build_report(_with_quantiles(_ranked()), "demo", n_boot=200)
    for section in ["## Chronos-2's rank", "## Model ranking", "## Interval width by horizon"]:
        assert section in text
    width = text.split("## Interval width by horizon")[1].split("## CRPS comparisons")[0]
    assert "| palm_oil_usd | m1_chronos2 | 80% | 0.0400 [0.0400, 0.0400] |" in width
    assert "Not available" in evaluate.build_report(_scored(), "demo", n_boot=100)


def test_cli_writes_forecast_figures_and_links_them(tmp_path, monkeypatch):
    pytest.importorskip("matplotlib")
    from undercurrent.backtest.metrics import quantile_columns
    from undercurrent.data import weekly

    weeks = pd.date_range("2015-01-02", "2027-01-01", freq="W-FRI")
    rng = np.random.default_rng(3)
    prices = {
        sid: pd.Series(100 * np.exp(np.cumsum(rng.normal(0, 0.02, len(weeks)))), index=weeks)
        for sid in ["palm_oil_usd", "soybean_oil"]
    }
    levels = np.round(np.arange(0.01, 0.995, 0.01), 4)
    z = np.array([NormalDist().inv_cdf(v) for v in levels])
    frames = []
    for horizon in [1, 4, 13]:
        part = _ranked()
        part = part[part["horizon"] == 4].assign(horizon=horizon)
        q = pd.DataFrame(0.03 * np.sqrt(horizon) * z[None, :].repeat(len(part), 0))
        q.columns = quantile_columns(levels)
        part = pd.concat([part.reset_index(drop=True), q], axis=1)
        for sid, p in prices.items():
            rows = part["series_id"] == sid
            origins = pd.DatetimeIndex(part.loc[rows, "origin"])
            later = origins + pd.Timedelta(weeks=horizon)
            part.loc[rows, "y_true"] = np.log(p.reindex(later).to_numpy()) - np.log(
                p.reindex(origins).to_numpy()
            )
        frames.append(part)
    scored = pd.concat(frames, ignore_index=True)
    scored = scored[scored["model"] != "m2_chronos2"]  # comparison: m1 and m4 only
    run_dir = tmp_path / "results" / "demo"
    run_dir.mkdir(parents=True)
    scored.to_parquet(run_dir / "forecasts.parquet")
    monkeypatch.setattr(evaluate, "RESULTS_DIR", tmp_path / "results")
    monkeypatch.setattr(weekly, "load_registry", lambda: {s: {"unit": "USD"} for s in prices})

    def no_prices(sid, reg):
        raise AssertionError("the default figures must not read prices")

    monkeypatch.setattr(weekly, "load_weekly", no_prices)
    out = evaluate.main(["--run", "demo", "--n-boot", "100", "--out", str(tmp_path / "r.md")])
    fig_dir = tmp_path / "figures" / "demo"
    names = sorted(p.name for p in fig_dir.glob("*.png"))
    assert names == [
        "compare_palm_oil_usd_h4.png",
        "compare_soybean_oil_h4.png",
        *(f"m1_chronos2_{s}_h{h}.png" for s in ["palm_oil_usd", "soybean_oil"] for h in [1, 13, 4]),
    ]
    text = out.read_text(encoding="utf-8")
    assert "## Forecast figures" in text
    assert "(figures/demo/m1_chronos2_palm_oil_usd_h4.png)" in text
    assert "(figures/demo/compare_soybean_oil_h4.png)" in text
    assert not (tmp_path / "figures" / "local").exists()

    # --price-figures: the same figures with prices, in figures/local/, never linked
    monkeypatch.setattr(
        weekly, "load_weekly", lambda sid, reg: pd.DataFrame({"value": prices[sid]})
    )
    priced = evaluate.main(
        ["--run", "demo", "--n-boot", "100", "--out", str(tmp_path / "p.md"), "--price-figures"]
    )
    local = sorted(p.name for p in (tmp_path / "figures" / "local" / "demo").glob("*.png"))
    assert local == names
    assert "local" not in priced.read_text(encoding="utf-8")

    skipped = evaluate.main(
        ["--run", "demo", "--n-boot", "100", "--out", str(tmp_path / "s.md"), "--no-figures"]
    )
    assert "## Forecast figures" not in skipped.read_text(encoding="utf-8")

    # --fans-from: a second run with the same M1 links the first run's M1 figures
    other_dir = tmp_path / "results" / "other"
    other_dir.mkdir(parents=True)
    scored[scored["model"] == "m1_chronos2"].to_parquet(other_dir / "forecasts.parquet")
    reused = evaluate.main(
        ["--run", "other", "--n-boot", "100", "--out", str(tmp_path / "o.md")]
        + ["--fans-from", "demo"]
    )
    assert "(figures/demo/m1_chronos2_palm_oil_usd_h4.png)" in reused.read_text(encoding="utf-8")
    assert not list((tmp_path / "figures" / "other").glob("*.png"))
    changed = scored[scored["model"] == "m1_chronos2"].copy()
    changed["q0.5"] = changed["q0.5"] + 0.001
    changed.to_parquet(other_dir / "forecasts.parquet")
    with pytest.raises(ValueError, match="forecasts differ"):
        evaluate.main(["--run", "other", "--n-boot", "100", "--fans-from", "demo"])


# --------------------------------------------------------------------------- periods


def test_readme_refuses_a_period(tmp_path, monkeypatch, capsys):
    run_dir = tmp_path / "results" / "demo"
    run_dir.mkdir(parents=True)
    _scored().to_parquet(run_dir / "forecasts.parquet")
    monkeypatch.setattr(evaluate, "RESULTS_DIR", tmp_path / "results")
    with pytest.raises(SystemExit):
        evaluate.main(["--run", "demo", "--period", "test", "--readme", str(tmp_path / "R.md")])
    assert "--readme" in capsys.readouterr().err


def test_ranking_states_the_number_of_unadjusted_comparisons():
    text = evaluate.build_report(_ranked(), "demo", n_boot=100)
    ranking = text.split("## Model ranking")[1].split("## Scores")[0]
    # 4 models against m1 x (2 series + all) x 2 horizons
    assert "not adjusted for the 24 comparisons" in ranking
    assert "about 1) may read better or worse by chance" in ranking


def test_period_filter_changes_n_and_the_bootstrap_sample():
    scored = _scored()
    full = evaluate.score_table(scored, n_boot=200)
    val = evaluate.score_table(evaluate.restrict_period(scored, "validation"), n_boot=200)
    test = evaluate.score_table(evaluate.restrict_period(scored, "test"), n_boot=200)
    origins = pd.Series(scored["origin"].unique())
    n_val = int((origins <= "2020-12-31").sum())
    n_test = int((origins >= "2021-01-01").sum())
    assert (val["n"] == n_val).all() and (test["n"] == n_test).all()
    assert (full["n"] == n_val + n_test).all()
    assert not np.allclose(val["crps_lo"], full["crps_lo"])
    with pytest.raises(ValueError, match="period"):
        evaluate.restrict_period(scored, "train")


def test_validation_report_has_no_origin_after_2020(tmp_path, monkeypatch):
    scored = _with_quantiles(_ranked())
    run_dir = tmp_path / "results" / "demo"
    run_dir.mkdir(parents=True)
    scored.to_parquet(run_dir / "forecasts.parquet")
    monkeypatch.setattr(evaluate, "RESULTS_DIR", tmp_path / "results")
    monkeypatch.setattr(evaluate, "REPO_ROOT", tmp_path)
    out = evaluate.main(["--run", "demo", "--n-boot", "100", "--period", "validation"])
    assert out == tmp_path / "reports" / "demo_evaluation_validation.md"
    text = out.read_text(encoding="utf-8")
    assert text.startswith("# Evaluation: demo (validation period: origins up to 2020-12-31)")
    last = scored.loc[scored["origin"] <= "2020-12-31", "origin"].max().date()
    assert f"to {last}." in text
    for year in range(2021, 2027):
        assert f"{year}-" not in text.split("Scored origins")[1].split("Target:")[0]
    for window in ["recent 2023-", "post Chronos-2 release", "volatile 2020-22"]:
        rows = [line for line in text.splitlines() if f"| {window} |" in line]
        assert window == "volatile 2020-22" or not rows  # nothing after 2020
    volatile = [line for line in text.splitlines() if "| volatile 2020-22 |" in line]
    assert volatile and all("2020-01-24 to 2020-12-25" in line for line in volatile)
    assert "windows are cut at the bounds of the validation period" in text
    test_text = evaluate.build_report(scored, "demo", n_boot=100, period="test")
    assert "test period: origins from 2021-01-01" in test_text
    assert "| calm 2018-19 |" not in test_text
