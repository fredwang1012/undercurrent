"""Palm grid plumbing and the exploratory report section (no Chronos, no torch)."""

import json

import numpy as np
import pandas as pd
import pytest

from undercurrent.backtest import palm_grid, runner
from undercurrent.backtest.metrics import quantile_columns, score
from undercurrent.data import common
from undercurrent.drivers import panel
from undercurrent.models.random_walk import RandomWalk
from undercurrent.reporting import drivers_report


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


def _weekly(series_id, dates, values):
    obs = pd.to_datetime(dates)
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs,
            "value": values,
            "release_date": obs + pd.Timedelta(days=1),
        }
    )


def test_run_specs_match_frozen_design():
    specs = palm_grid.run_specs(common.load_config("frozen_design.yaml"))
    assert list(specs) == [
        "M0",
        "M1",
        "M2_brent",
        "P1",
        "P2",
        "P1_block_permute",
        "P1_circular_shift",
        "P1_irrelevant",
    ]
    assert specs["P1"]["covariates"] == ["pogo"]
    assert specs["P2"]["covariates"] == ["brent", "pogo"]
    for kind in ["block_permute", "circular_shift", "irrelevant"]:
        spec = specs[f"P1_{kind}"]
        assert spec["covariates"] == specs["P1"]["covariates"]
        assert spec["control"]["kind"] == kind


def test_exploratory_specs_match_config_and_covariates_are_known():
    specs = palm_grid.exploratory_specs()
    cfg = common.load_config("exploratory_drivers.yaml")["runs"]
    assert list(specs) == [
        "E1_nino34",
        "E2_nino34_lags",
        "E3_rain",
        "E4_freight",
        "E5_soyoil",
        "E6_soyoil_iowa",
        "E7_all",
    ]
    for name, spec in specs.items():
        assert spec["model"] == "chronos"
        assert spec["covariates"] == cfg[name]["covariates"]
        for cov in spec["covariates"]:
            assert panel.inputs_for(cov)  # raises KeyError for an unknown covariate


def test_load_tables_splices_iowa_soy_oil(monkeypatch):
    nw = _weekly("soyoil_iowa_nwgr116", ["2022-01-07", "2022-01-14", "2022-01-21"], [1.0, 2.0, 3.0])
    ams = _weekly("soyoil_iowa_ams3511", ["2022-01-21", "2022-01-28"], [30.0, 40.0])
    clean = {"soyoil_iowa_nwgr116": nw, "soyoil_iowa_ams3511": ams}

    def fake_read_clean(name):
        return clean.get(name, _weekly(name, ["2022-01-07"], [1.0]))

    monkeypatch.setattr(palm_grid.common, "read_clean", fake_read_clean)
    soy = palm_grid.load_tables(True)["soyoil_iowa"]
    assert list(soy["observation_date"]) == list(
        pd.to_datetime(["2022-01-07", "2022-01-14", "2022-01-21", "2022-01-28"])
    )
    assert soy["value"].tolist() == [1.0, 2.0, 30.0, 40.0]  # AMS_3511 wins the overlap
    assert (soy["series_id"] == "soyoil_iowa").all()
    assert "soyoil_iowa" not in palm_grid.load_tables(False)


def test_check_information_set():
    weeks = pd.to_datetime(["2020-01-03", "2020-01-10"])
    ok = pd.DataFrame({"a__release": weeks - pd.Timedelta(days=2)}, index=weeks)
    palm_grid.check_information_set(ok)
    on_week = pd.DataFrame({"a__release": weeks}, index=weeks)
    palm_grid.check_information_set(on_week)
    late = pd.DataFrame({"a__release": weeks + pd.Timedelta(days=1)}, index=weeks)
    with pytest.raises(AssertionError, match="a__release"):
        palm_grid.check_information_set(late)


def test_m0_runs_end_to_end_without_chronos():
    tables = {
        "palm_oil": _daily("palm_oil", "2008-01-02", "2019-12-31", 1, 2500, 1),
        "usdmyr_bnm": _daily("usdmyr_bnm", "2005-01-03", "2019-12-31", 1, 3.5, 2),
        "ulsd_nyh_fred": _daily("ulsd_nyh_fred", "2006-06-14", "2019-12-31", 8, 2.5, 4),
    }
    prices, cov, releases = panel.weekly_inputs(tables, [], pd.Timestamp("2019-12-27"))
    assert cov is None
    palm_grid.check_information_set(releases)

    origins = runner.make_origins("2016-01-01", "2019-06-28", 4)
    levels = palm_grid.LEVELS
    out = runner.run_backtest(
        RandomWalk(center="mean"), {"palm_oil": prices}, origins, 4, levels, 2
    )
    assert len(out) == len(origins)
    q = out[quantile_columns(levels)].to_numpy()
    assert np.isfinite(q).all()
    assert (np.diff(q, axis=1) >= 0).all()
    assert out["scored"].tolist()[:2] == [False, False]
    assert out["scored"].iloc[2:].all()


def _scored(runs, n=20):
    rng = np.random.default_rng(0)
    origins = pd.bdate_range("2016-01-01", periods=n, freq="4W-FRI")
    frames = [
        pd.DataFrame(
            {
                "model": run,
                "origin": origins,
                "y_true": rng.normal(0, 0.05, n),
                "crps": rng.uniform(0.01, 0.03, n),
                "cover80": rng.integers(0, 2, n).astype(float),
                "cover90": rng.integers(0, 2, n).astype(float),
                "pit": rng.uniform(0, 1, n),
            }
        )
        for run in runs
    ]
    return pd.concat(frames, ignore_index=True)


def _cmp_table(sub, refs, runs):
    rows = [drivers_report.compare(sub, ref, r, 4, 200, 0) for ref in refs for r in runs]
    return pd.DataFrame(rows).set_index(["ref", "run"])


def test_exploratory_section_empty_without_e_runs():
    scored = _scored(["M0", "M1"])
    assert drivers_report.exploratory_section(scored, drivers_report.summary, _cmp_table) == []


def test_exploratory_section_with_e_run():
    scored = _scored(["M0", "M1", "E1_nino34"])
    lines = drivers_report.exploratory_section(scored, drivers_report.summary, _cmp_table)
    assert lines[0].startswith("## Exploratory drivers")
    text = "\n".join(lines)
    assert "E1_nino34" in text
    assert "climate" in text


def _cmp_row(lo, hi, ref="M1", run="E"):
    verdict = "run better" if lo > 0 else "ref better" if hi < 0 else drivers_report.NULL_VERDICT
    return {"ref": ref, "run": run, "ci_lo": lo, "ci_hi": hi, "verdict": verdict, "rel_%": 1.0}


def test_findings_wording_follows_the_intervals():
    summ = pd.DataFrame(
        {"crps": 0.03, "cov80": 0.7, "cov90": 0.95}, index=["M1", "P1", "P1_block_permute"]
    )
    summ.loc["M2_brent"] = summ.loc["M1"]
    comps = pd.DataFrame(
        [_cmp_row(0.001, 0.003, run="P1"), _cmp_row(-0.001, 0.001, run="M2_brent")]
    ).set_index(["ref", "run"])
    ctrl = pd.DataFrame(
        [_cmp_row(-0.001, 0.001, run="P1"), _cmp_row(0.0005, 0.002, run="P1_block_permute")]
    ).set_index(["ref", "run"])
    text = drivers_report.findings(summ, comps, ctrl, 99, "P1", "pogo", ["P1"])
    assert (
        "P1 is significantly better than M1 at this power." in text
        and "No detectable difference at this power." not in text
    )
    assert "controls with a significant gain: P1_block_permute" in text
    assert "near nominal" in text and "overconfident" not in text


def test_findings_null_wording_when_intervals_include_zero():
    summ = pd.DataFrame(
        {"crps": 0.03, "cov80": 0.7, "cov90": 0.85}, index=["M1", "P1", "P1_block_permute"]
    )
    summ.loc["M2_brent"] = summ.loc["M1"]
    row = _cmp_row(-0.001, 0.001)
    comps = pd.DataFrame([{**row, "run": "P1"}, {**row, "run": "M2_brent"}]).set_index(
        ["ref", "run"]
    )
    ctrl = pd.DataFrame([{**row, "run": "P1"}, {**row, "run": "P1_block_permute"}]).set_index(
        ["ref", "run"]
    )
    text = drivers_report.findings(summ, comps, ctrl, 99, "P1", "pogo", ["P1"])
    assert "No detectable difference at this power." in text
    assert "no control shows a gain" in text and "All of these runs are overconfident" in text


def test_merge_results_replaces_runs_and_prunes_stale():
    old = pd.DataFrame({"model": ["M1", "M1", "P3", "E1"], "v": [1, 1, 2, 3]})
    new = pd.DataFrame({"model": ["M1"], "v": [9]})
    merged = palm_grid.merge_results(old, new, {"M1", "E1"})
    assert sorted(merged["model"]) == ["E1", "M1"]
    assert merged.loc[merged["model"] == "M1", "v"].tolist() == [9]
    assert palm_grid.merge_results(None, new, {"M1"}).equals(new)


def test_findings_primary_gain_is_not_a_control_gain():
    summ = pd.DataFrame(
        {"crps": 0.03, "cov80": 0.7, "cov90": 0.85}, index=["M1", "P1", "P1_block_permute"]
    )
    summ.loc["M2_brent"] = summ.loc["M1"]
    comps = pd.DataFrame(
        [_cmp_row(0.001, 0.003, run="P1"), _cmp_row(-0.001, 0.001, run="M2_brent")]
    ).set_index(["ref", "run"])
    ctrl = pd.DataFrame(
        [_cmp_row(0.001, 0.003, run="P1"), _cmp_row(-0.001, 0.001, run="P1_block_permute")]
    ).set_index(["ref", "run"])
    text = drivers_report.findings(summ, comps, ctrl, 99, "P1", "pogo", ["P1"])
    assert "no control shows a gain" in text
    assert "controls with a significant gain" not in text


def test_convert_legacy_gives_runner_columns_and_metrics_scores():
    levels = palm_grid.LEVELS
    design = common.load_config("frozen_design.yaml")
    origins = palm_grid.frozen_origins(design)[[0, 1, 2, 30]]
    rng = np.random.default_rng(1)
    n = len(origins)
    q = np.sort(rng.normal(0, 0.05, (n, len(levels))), axis=1)
    legacy = pd.DataFrame(q, columns=[f"q{v:.2f}" for v in levels])
    legacy.insert(0, "run", ["M1", "M1", "M0", "M0"])
    legacy.insert(1, "origin", origins)
    legacy.insert(2, "scored", [False, False, True, True])
    legacy.insert(3, "y", rng.normal(0, 0.05, n))

    out = palm_grid.convert_legacy(legacy, levels)
    runner_cols = ["series_id", "model", "origin", "origin_index", "horizon", "scored", "y_true"]
    assert list(out.columns[:7]) == runner_cols
    assert list(out.columns[7 : 7 + len(levels)]) == quantile_columns(levels)
    assert (out["series_id"] == "palm_oil").all()
    assert out["origin_index"].tolist() == [0, 1, 2, 30]
    assert (out["horizon"] == design["target"]["horizon_weeks"]).all()
    assert out["model"].tolist() == ["M1", "M1", "M0", "M0"]
    expected = score(out[[*runner_cols, *quantile_columns(levels)]], levels)
    pd.testing.assert_frame_equal(out, expected)
    assert {"crps", "pit", "cover80", "cover90"} <= set(out.columns)
    np.testing.assert_array_equal(out["y_true"], legacy["y"])


def test_write_outputs_matches_run_layout(tmp_path):
    levels = palm_grid.LEVELS
    q = np.sort(np.random.default_rng(2).normal(0, 0.05, (3, len(levels))), axis=1)
    frame = pd.DataFrame(q, columns=quantile_columns(levels))
    frame.insert(0, "series_id", "palm_oil")
    frame.insert(1, "model", "M1")
    frame.insert(2, "origin", pd.date_range("2020-01-03", periods=3, freq="4W-FRI"))
    frame.insert(3, "origin_index", [0, 1, 2])
    frame.insert(4, "horizon", 4)
    frame.insert(5, "scored", True)
    frame.insert(6, "y_true", [0.01, -0.02, 0.0])
    table = palm_grid.to_saved_table([frame], levels)
    palm_grid.write_outputs(table, {"k": 1}, tmp_path)
    assert pd.read_parquet(tmp_path / "forecasts.parquet").shape == table.shape
    assert pd.read_csv(tmp_path / "summary.csv")["model"].tolist() == ["M1"]
    meta = json.loads((tmp_path / "run_meta.json").read_text(encoding="utf-8"))
    assert meta["run_name"] == "palm_grid" and meta["config"] == {"k": 1}
    assert {"run_at", "git_commit"} <= set(meta)


def test_median_shift_uses_the_rows_it_is_given():
    origins = pd.date_range("2020-01-03", periods=3, freq="4W-FRI")
    fc = pd.DataFrame(
        {
            "model": ["M1"] * 3 + ["M2_brent"] * 3,
            "origin": list(origins) * 2,
            "scored": [False, True, True] * 2,
            "q0.5": [0.0, 0.0, 0.0, 0.5, 0.01, 0.03],
        }
    )
    assert drivers_report.median_shift(fc[fc["scored"]]) == pytest.approx(2.0)
    assert drivers_report.median_shift(fc) != pytest.approx(2.0)  # warm-up row would distort it
