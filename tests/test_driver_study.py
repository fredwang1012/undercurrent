import numpy as np
import pandas as pd
import pytest
import yaml

matplotlib = pytest.importorskip("matplotlib")
matplotlib.use("Agg")

import matplotlib.dates as mdates  # noqa: E402

from undercurrent.analysis import driver_screening, driver_study  # noqa: E402

SPLIT = pd.Timestamp("2016-01-01")
WEEKS = pd.date_range("2008-01-04", "2019-12-27", freq="W-FRI")
DAYS = pd.date_range("2008-01-01", "2019-12-31", freq="B")


def _levels(index, seed, scale):
    rng = np.random.default_rng(seed)
    return 100 * np.exp(np.cumsum(rng.normal(0, scale, len(index))))


def _frame(series_id, dates, seed, release_lag=2):
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": dates,
            "value": _levels(dates, seed, 0.01),
            "release_date": dates + pd.Timedelta(days=release_lag),
        }
    )


REGISTRY = {
    "oil": {"path": "oil.parquet", "positive": True, "unit": "USD/t", "source": "synthetic oil"},
    "crude": {
        "path": "crude.parquet",
        "positive": True,
        "unit": "USD/bbl",
        "source": "synthetic crude",
        "family": "energy",
        "story": "Crude feeds biodiesel.",
        "close": "not documented",
    },
    "monthly": {
        "path": "monthly.parquet",
        "positive": True,
        "unit": "index",
        "source": "synthetic monthly",
        "family": "dollar",
        "story": "A monthly index.",
        "close": "not documented",
    },
    "short": {
        "path": "short.parquet",
        "positive": True,
        "unit": "index",
        "source": "synthetic short",
        "family": "buyer FX",
        "story": "Starts in mid-2014.",
        "close": "not documented",
    },
}

TABLES = {
    "oil": _frame("oil", WEEKS, 1),
    "crude": _frame("crude", DAYS, 2, release_lag=3),
    "monthly": _frame("monthly", pd.date_range("2008-01-31", "2019-12-31", freq="ME"), 3, 20),
    # fewer than 104 weeks before the 2016 split
    "short": _frame("short", pd.date_range("2014-06-02", "2019-12-31", freq="B"), 4),
}


@pytest.fixture
def study(tmp_path, monkeypatch):
    def read_clean(path, positive=True):
        return TABLES[path.stem]

    def load_weekly(series_id, registry=None, weeks=None):
        table = TABLES[series_id]
        index = weeks if weeks is not None else WEEKS
        s = table.set_index("observation_date")["value"].reindex(index, method="ffill")
        return pd.DataFrame({"value": s.to_numpy()}, index=index)

    shortlist = tmp_path / "shortlist.yaml"
    shortlist.write_text(
        yaml.safe_dump(
            {
                "drivers": [{"id": "crude", "decision": "keep", "reason": "clean energy channel"}],
                "sources": [],
            }
        ),
        encoding="utf-8",
    )
    for module in (driver_study, driver_screening):
        monkeypatch.setattr(module, "load_registry", lambda *a, **k: REGISTRY)
    monkeypatch.setattr(driver_screening, "load_weekly", load_weekly)
    monkeypatch.setattr(driver_screening, "read_clean", read_clean)
    monkeypatch.setattr(driver_study, "_release_date_source", lambda series_id: None)
    monkeypatch.setattr(driver_study, "FIG_DIR", tmp_path / "figures")
    monkeypatch.setattr(driver_study, "SHORTLIST_PATH", shortlist)
    return tmp_path


def test_report_has_coverage_table_and_method(study):
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    assert "## Coverage" in text
    assert "| series_id | start | end | frequency_days |" in text
    assert "20261016" in text and "Holm" in text


def test_one_section_per_driver(study):
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    assert "### crude" in text and "### monthly" in text


def test_card_has_a_row_per_horizon_and_the_report_an_overview(study):
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    assert "## Results by horizon" in text
    card = text.split("### crude")[1].split("### monthly")[0]
    table = card.split("By horizon: oil's next h-week change on crude's past h-week change")[1]
    rows = [
        line for line in table.splitlines() if line.startswith("| ") and "h (weeks)" not in line
    ]
    assert [row.split("|")[1].strip() for row in rows[:5]] == ["1", "2", "4", "8", "13"]


def test_a_result_that_survives_adjustment_gets_four_robustness_rows(study, monkeypatch):
    predictive_table = driver_screening.predictive_table

    def crude_survives_at_h1(*args, **kwargs):
        table = predictive_table(*args, **kwargs)
        if table["horizon"].iloc[0] == 1:
            table.loc[table["driver"] == "crude", "p_holm"] = 0.0
        return table

    monkeypatch.setattr(driver_screening, "predictive_table", crude_survives_at_h1)
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    section = text.split("## Robustness of the results that survive adjustment")[1]
    section = section.split("## ")[0]
    rows = [row for row in section.splitlines() if row.startswith("| 1 | oil | crude |")]
    samples = [row.split("|")[4].strip() for row in rows]
    assert samples == ["whole window", "to 2011", "from 2012", "without 2008-07 to 2009-06"]


def test_decision_text_comes_from_the_shortlist(study):
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    assert "keep" in text and "clean energy channel" in text
    assert "pending" in text  # monthly has no entry
    assert "Sources checked" in text


def test_monthly_series_has_monthly_frequency(study):
    table = driver_study.coverage_table(["oil", "crude", "monthly"]).set_index("series_id")
    assert table.loc["monthly", "frequency_days"] >= 28
    assert table.loc["crude", "frequency_days"] <= 3
    assert table.loc["monthly", "lag_median_days"] == 20


def test_one_png_per_driver_and_target_and_an_overview(study):
    driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    names = sorted(p.name for p in (study / "figures").glob("*.png"))
    assert names == ["cross_correlation_overview.png", "crude_oil.png", "monthly_oil.png"]


def test_returns_panel_shades_from_the_split_and_correlations_use_the_selection_window(study):
    changes = driver_screening.weekly_changes("oil", ["crude"])
    corr = driver_screening.lagged_corr_table(changes, "oil", SPLIT, n_boot=50)
    fig = driver_study.plot_driver(changes, "oil", "crude", SPLIT, corr=corr)
    ax_ret, ax_corr = fig.axes[0], fig.axes[1]
    # one shaded span, starting at the split, over returns drawn on both sides of it
    starts = [pd.Timestamp(mdates.num2date(p.get_x())).tz_localize(None) for p in ax_ret.patches]
    assert starts == [SPLIT]
    legend = [text.get_text() for text in ax_ret.get_legend().get_texts()]
    assert legend == ["from 2016: context only, not used for selection"]
    dates = pd.to_datetime(np.concatenate([ln.get_xdata() for ln in ax_ret.lines]))
    assert dates.min() < SPLIT < dates.max()
    # the correlation panel plots the selection-window rows, not the later windows
    selection = corr[(corr["driver"] == "crude") & (corr["window"] == "selection")]
    points = ax_corr.containers[0].lines[0]  # errorbar keeps its data as object arrays
    np.testing.assert_array_equal(points.get_xdata().astype(int), selection["lag"])
    np.testing.assert_allclose(points.get_ydata().astype(float), selection["corr"])


def test_interval_adds_up_to_two_decimals_while_a_bound_rounds_to_zero():
    # the dollar index on soybean oil: the upper bound -0.0049 would print as -0.00
    assert driver_study._interval(-0.7461, -1.5137, -0.0049) == "-0.746 [-1.514, -0.005]*"
    assert driver_study._interval(0.0812, -0.0021, 0.17) == "+0.081 [-0.002, +0.170]"
    # a bound still zero at 3 decimals gets a 4th, and no more
    assert driver_study._interval(-0.1471, -0.2944, -0.0003) == "-0.1471 [-0.2944, -0.0003]*"
    assert driver_study._interval(0.05, 0.0, 0.1) == "+0.0500 [+0.0000, +0.1000]"
    # bounds off zero at 2 decimals keep 2, even when the value itself rounds to zero
    assert driver_study._interval(-0.59, -1.21, -0.11) == "-0.59 [-1.21, -0.11]*"
    assert driver_study._interval(0.001, -0.16, 0.23) == "+0.00 [-0.16, +0.23]"
    assert driver_study._interval(np.nan, np.nan, np.nan) == "too short"


def test_bootstrap_p_of_zero_is_shown_as_the_smallest_non_zero_p():
    assert driver_study._boot_p(0.0, 5000) == "< 0.0004"  # 2 / 5000
    assert driver_study._boot_p(0.0, 1000) == "< 0.002"  # the bound follows the resample count
    assert driver_study._boot_p(0.0, 5000, tests=12) == "< 0.0048"  # Holm over 12 drivers
    assert driver_study._boot_p(0.0004, 5000) == "< 0.001"
    assert driver_study._boot_p(0.0436, 5000) == "0.044"
    assert driver_study._boot_p(np.nan, 5000) == "too short"


def test_card_shows_the_h4_p_values_after_the_beta(study, monkeypatch):
    predictive_h4_table = driver_screening.predictive_h4_table

    def no_slope_crosses_zero(*args, **kwargs):
        table = predictive_h4_table(*args, **kwargs)
        crude = (table["window"] == "selection") & (table["driver"] == "crude")
        table.loc[crude, ["p_value", "p_holm"]] = 0.0
        return table

    monkeypatch.setattr(driver_screening, "predictive_h4_table", no_slope_crosses_zero)
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    card = text.split("### crude")[1].split("### monthly")[0]
    header = (
        "| Granger BIC lag | Granger p | Granger Holm p | h = 4 beta [95% CI] | h=4 p "
        "| h=4 Holm p | h = 4 R² [95% CI] | n (weeks) |"
    )
    assert header in card
    row = card.split(header)[1].splitlines()[2]  # the line after the header's rule
    cells = [cell.strip() for cell in row.split("|")[1:-1]]
    # 50 resamples: a p of 0 is below 2/50; the Holm p covers 2 drivers, so twice that
    assert cells[4:6] == ["< 0.04", "< 0.08"]


def test_shortlist_table_lists_entries_without_a_card(study):
    shortlist = study / "shortlist.yaml"
    shortlist.write_text(
        yaml.safe_dump(
            {
                "drivers": [
                    {"id": "crude", "decision": "keep", "reason": "clean energy channel"},
                    {
                        "id": "wheat",
                        "family": "grains",
                        "decision": "pending",
                        "reason": "no free weekly source",
                    },
                ],
                "sources": [],
            }
        ),
        encoding="utf-8",
    )
    text = driver_study.build_driver_study(["oil"], ["crude"], SPLIT, n_boot=50)
    section = text.split("## Shortlist")[1].split("\n## ")[0]
    assert "| wheat | grains | pending | no free weekly source |" in section
    assert "| crude | energy | keep | clean energy channel |" in section
    assert "### wheat" not in text


def test_card_shows_the_terms_of_the_source_row_with_its_id(study):
    shortlist = study / "shortlist.yaml"
    shortlist.write_text(
        yaml.safe_dump(
            {
                "drivers": [{"id": "crude", "decision": "keep", "reason": "clean energy channel"}],
                "sources": [
                    {
                        "id": "crude",
                        "candidate": "Crude (FRED SYNTH)",
                        "terms": "https://example.org/terms : free with credit",
                    },
                    {"candidate": "crude", "terms": "WRONG: matched on the candidate name"},
                ],
            }
        ),
        encoding="utf-8",
    )
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    card = text.split("### crude")[1].split("### monthly")[0]
    assert "terms: https://example.org/terms : free with credit" in card
    assert "WRONG" not in card
    assert "terms: see Sources checked" in text.split("### monthly")[1]


def test_too_short_driver_reads_too_short_on_its_card_overlap_lines_and_figure(study, monkeypatch):
    figures = {}
    plot_driver = driver_study.plot_driver

    def recording(changes, target, driver, split, corr=None):
        figures[driver] = plot_driver(changes, target, driver, split, corr=corr)
        return figures[driver]

    monkeypatch.setattr(driver_study, "plot_driver", recording)
    text = driver_study.build_driver_study(["oil"], ["crude", "short"], SPLIT, n_boot=50)
    card = text.split("### short")[1]
    tables = [line for line in card.splitlines() if line.startswith("| ") and "---" not in line]
    summary, lags = tables[1], tables[3]  # each table's header comes first
    cells = [cell.strip() for cell in summary.split("|")[1:-1]]
    assert cells[1:6] == ["too short"] * 5  # Granger p and Holm p, beta, h=4 p and Holm p
    assert [cell.strip() for cell in lags.split("|")[1:-1]] == ["too short"] * 13
    assert "- **Starred lag correlations:** too short" in card
    # crude is the kept driver; their common weeks before the split are too few
    kept = next(line for line in card.splitlines() if "Correlation with the kept drivers" in line)
    assert kept.endswith(": crude too short (n = 81 weeks)")
    assert "- **Strongest correlation with any other studied driver:** too short" in card
    assert [t.get_text() for t in figures["short"].axes[1].texts] == ["too short"]
    assert len(figures["crude"].axes[1].texts) == 0


def test_release_lag_uses_alfred_rows_and_counts_fallback_rows_in_the_selection_window(
    study, monkeypatch
):
    fallback = DAYS < pd.Timestamp("2015-01-01")
    lag = pd.to_timedelta(np.where(fallback, 8, 2), unit="D")
    monkeypatch.setitem(TABLES, "crude", _frame("crude", DAYS, 2).assign(release_date=DAYS + lag))
    source = pd.Series(np.where(fallback, "fallback", "alfred"), index=DAYS)
    monkeypatch.setattr(
        driver_study, "_release_date_source", lambda sid: source if sid == "crude" else None
    )
    start = WEEKS[0]
    row = driver_study.coverage_table(["crude"], (start, SPLIT)).iloc[0]
    assert row["lag_min_days"] == 2
    assert row["lag_median_days"] == 2  # ALFRED rows only; over all rows it would be 8
    assert row["alfred_from"] == "2015-01-01"
    assert row["fallback_lag_days"] == 8
    inside = (DAYS >= start) & (DAYS < SPLIT)
    assert row["fallback_pct_selection"] == pytest.approx(
        100 * (fallback & inside).sum() / inside.sum()
    )

    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    line = next(ln for ln in text.split("### crude")[1].splitlines() if "Release lag" in ln)
    share = f"{row['fallback_pct_selection']:.0f}%"
    assert line == (
        "- **Release lag:** median 2 days, 90th percentile 2 days after the observation date, "
        "over the rows dated by ALFRED, FRED's archive of first releases (observations from "
        "2015-01-01). Earlier rows are fallback-dated (observation date + 8 days, the "
        f"90th-percentile measured lag): {share} of the rows in the selection window "
        "(2008-01-04 to 2015-12-31)."
    )


def test_stars_line_gives_target_lag_and_sign_of_each_starred_correlation():
    corr = pd.DataFrame(
        {
            "window": "selection",
            "driver": "x",
            "lag": [1, 2, 3],
            "corr": [0.2, -0.15, 0.01],
            "ci_low": [0.05, -0.25, -0.1],
            "ci_high": [0.3, -0.02, 0.1],
        }
    )
    tables = {"oil": {"corr": corr}, "soy": {"corr": corr.assign(ci_low=-0.5, ci_high=0.5)}}
    assert driver_study._stars_line("x", ["oil", "soy"], tables) == (
        "- **Starred lag correlations:** 2 of 6: oil lag 1 positive, lag 2 negative"
    )
    tables["oil"]["corr"] = corr.assign(ci_low=-0.5, ci_high=0.5)
    assert driver_study._stars_line("x", ["oil", "soy"], tables).endswith(" 0 of 6")


def test_overlap_lines_list_the_kept_drivers_then_the_strongest_other_driver():
    def pair(driver, other, corr, lo, hi):
        return {"driver": driver, "other": other, "n": 417, "corr": corr, "ci_low": lo} | {
            "ci_high": hi,
            "note": "",
        }

    pairs = pd.DataFrame(
        [pair("a", "b", 0.83, 0.79, 0.87), pair("a", "k", -0.1, -0.2, 0.01)]
        + [pair("b", "k", 0.2, 0.1, 0.3)]
    )
    lookup = driver_study._pair_lookup(pairs)
    head = "(selection window, weekly changes by observation week)"
    assert driver_study._overlap_lines("a", ["a", "b", "k"], ["k"], lookup) == [
        f"- **Correlation with the kept drivers** {head}: k -0.10 [-0.20, +0.01] (n = 417 weeks)",
        "- **Strongest correlation with any other studied driver:** "
        "b, +0.83 [+0.79, +0.87]* (n = 417 weeks)",
    ]
    # a kept driver lists the other kept drivers; a strongest one already listed is not repeated
    lines = driver_study._overlap_lines("b", ["a", "b", "k"], ["a", "b", "k"], lookup)
    assert lines[0].startswith("- **Correlation with the other kept drivers** ")
    assert lines[0].endswith(
        ": a +0.83 [+0.79, +0.87]* (n = 417 weeks); k +0.20 [+0.10, +0.30]* (n = 417 weeks)"
    )
    assert lines[1] == "- **Strongest correlation with any other studied driver:** a, listed above"


def test_method_states_the_close_time_guard_only_when_every_driver_enters_a_day_later():
    first_weeks = {"oil": WEEKS[0]}
    assert "Close times" in driver_study._method(SPLIT, 50, first_weeks, [], min_lag=1.0)
    assert "Close times" not in driver_study._method(SPLIT, 50, first_weeks, [], min_lag=0.0)


def test_counts_in_the_text_follow_the_inputs(study):
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    assert "Each card has 13 lag correlations (13 lags, 1 target)" in text
    assert "about 0.7 of them per card (13 × 0.05)" in text
    assert "from each target's first week (oil 2008-01) to 2015-12-31" in text
    assert "on the weeks from 2008-01-04 (oil's first week" in text
    assert "to 2015-12-25; each pair uses" in text
    assert "- **Starred lag correlations:** " in text.split("### crude")[1]


def _mv(rows: dict[str, float]) -> pd.DataFrame:
    return pd.DataFrame({"driver": list(rows), "p_holm": list(rows.values())})


@pytest.mark.parametrize(
    ("palm", "soy", "choice", "passed"),
    [
        ({"corn": 0.5, "wheat": 0.01}, {"corn": 0.9, "wheat": 0.3}, "wheat", ["wheat"]),
        ({"corn": 0.5, "wheat": 0.2}, {"corn": 0.04, "wheat": 0.3}, "corn", ["corn"]),
        ({"corn": 0.01, "wheat": 0.2}, {"corn": 0.5, "wheat": 0.01}, "corn", ["corn", "wheat"]),
        ({"corn": 0.5, "wheat": 0.05}, {"corn": 0.5, "wheat": 0.06}, "corn", []),
    ],
    ids=["only-wheat", "only-corn", "both", "neither"],
)
def test_grains_rule_keeps_the_one_that_passes_and_corn_otherwise(palm, soy, choice, passed):
    tables = {"palm": _mv(palm), "soy": _mv(soy)}
    assert driver_study.grains_choice(tables, ["corn", "wheat"]) == (choice, passed)


def test_glance_and_final_selection_come_before_the_shortlist(study):
    text = driver_study.build_driver_study(["oil"], ["crude", "monthly"], SPLIT, n_boot=50)
    glance = text.index("## Cross-correlation and Granger at a glance")
    final = text.index("## Final driver selection")
    assert glance < final < text.index("## Shortlist")
    first = text[glance:].split("\n\n")[1]
    assert first.startswith(
        "The lag correlations and the univariate Granger test were in the Nov 6 report too"
    )
    assert "figures/driver_study/cross_correlation_overview.png" in text
    assert "### Multivariate Granger" in text and "### Driver-to-driver Granger" in text
    assert "### 13 weeks vs 8 weeks" in text
    assert "No grains driver is in the study" in text


def test_grains_rule_applied_in_the_report(study, monkeypatch):
    monkeypatch.setitem(REGISTRY, "grain", REGISTRY["crude"] | {"path": "grain.parquet"})
    monkeypatch.setitem(TABLES, "grain", _frame("grain", DAYS, 5, release_lag=3))
    shortlist = {
        "drivers": [
            {"id": "crude", "family": "grains", "decision": "keep", "reason": "default member"},
            {"id": "grain", "family": "grains", "decision": "drop", "reason": "second"},
        ],
        "sources": [],
    }
    driver_study.SHORTLIST_PATH.write_text(yaml.safe_dump(shortlist), encoding="utf-8")
    monkeypatch.setattr(driver_study, "GRAINS_DEFAULT", "crude")
    text = driver_study.build_driver_study(["oil"], ["crude", "grain"], SPLIT, n_boot=50)
    final = text.split("## Final driver selection")[1].split("\n## ")[0]
    assert "so the grains member is **crude**. The shortlist decision matches." in final
    rows = [line for line in final.splitlines() if line.startswith("| crude |")]
    assert len(rows) == 1  # one row per driver and target
    glance = text.split("### Driver-to-driver Granger")[1].split("\n## ")[0]
    assert "| past of ↓ predicts → | crude | grain |" in glance
    assert "Holm adjusts across all 2 off-diagonal cells" in glance
    multi = text.split("### Multivariate Granger")[1].split("### Driver-to-driver")[0]
    assert "Set (a), kept drivers outside grains plus every grains driver** (2:" in multi
    assert "| all drivers (joint) |" in multi
