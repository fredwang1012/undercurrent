import pandas as pd
import pytest

from undercurrent.data import fred


def _dates(*days: str) -> list[pd.Timestamp]:
    return [pd.Timestamp(d) for d in days]


def test_build_table_fallback_and_clamp():
    latest = pd.DataFrame(
        {
            "observation_date": _dates("2020-01-01", "2020-01-02", "2020-01-03", "2020-01-06"),
            "value_latest": [1.0, 2.0, 3.0, 4.0],
        }
    )
    # The first observation predates the archive; the last is dated on its own day.
    first_release = pd.DataFrame(
        {
            "observation_date": _dates("2020-01-02", "2020-01-03", "2020-01-06"),
            "value_first_release": [2.5, 3.0, 4.0],
            "release_date": _dates("2020-01-08", "2020-01-10", "2020-01-06"),
        }
    )

    table, stats = fred.build_table(latest, first_release)

    fallback = table.iloc[0]
    assert fallback["release_date_source"] == "fallback"
    assert fallback["value_first_release"] == 1.0
    assert fallback["release_date"] == pd.Timestamp("2020-01-01") + pd.Timedelta(
        days=stats["fallback_lag_days"]
    )
    assert table.iloc[1]["value_first_release"] == 2.5
    assert table.iloc[3]["release_date"] == pd.Timestamp("2020-01-07")
    assert stats["n_clamped_to_next_day"] == 1
    assert (table["release_date"] > table["observation_date"]).all()


def test_prepare_drops_placeholder_zeros(tmp_path, monkeypatch):
    monkeypatch.setattr(fred, "DATA_DIR", tmp_path)
    series = fred.FredSeries(series_id="toy", fred_id="TOY", source="test", units="USD")
    series.raw_dir.mkdir(parents=True)
    pd.DataFrame(
        {
            "observation_date": ["2020-01-01", "2020-01-02", "2020-01-03"],
            "release_date": ["2020-01-08", "2020-01-09", "2020-01-10"],
            "value_first_release": [1.0, 0.0, 3.0],
            "value_latest": [1.0, 2.0, 3.0],
        }
    ).to_csv(series.raw_dir / series.raw_filename, index=False)

    fred.prepare_main(series)

    out = pd.read_parquet(series.clean_path)
    assert out["value"].tolist() == [1.0, 3.0]
    assert (out["series_id"] == "toy").all()


def test_prepare_holds_back_values_until_the_series_was_introduced(tmp_path, monkeypatch):
    # A series back-calculated at launch: its old values first appeared on the launch day.
    monkeypatch.setattr(fred, "DATA_DIR", tmp_path)
    series = fred.FredSeries(
        series_id="toy", fred_id="TOY", source="test", units="index", introduced="2019-02-04"
    )
    series.raw_dir.mkdir(parents=True)
    pd.DataFrame(
        {
            "observation_date": ["2010-06-01", "2019-01-31", "2019-03-01"],
            "release_date": ["2010-06-08", "2019-02-07", "2019-03-04"],
            "value_first_release": [1.0, 2.0, 3.0],
            "value_latest": [1.0, 2.0, 3.0],
        }
    ).to_csv(series.raw_dir / series.raw_filename, index=False)

    fred.prepare_main(series)

    out = pd.read_parquet(series.clean_path)
    assert out["release_date"].tolist() == _dates("2019-02-04", "2019-02-07", "2019-03-04")


def test_build_table_drops_gaps_inside_the_archive():
    latest = pd.DataFrame(
        {
            "observation_date": _dates("2020-01-01", "2020-01-02", "2020-01-03", "2020-01-06"),
            "value_latest": [1.0, 2.0, 3.0, 4.0],
        }
    )
    # 2020-01-03 was missing at first publication and filled in later: no first release.
    first_release = pd.DataFrame(
        {
            "observation_date": _dates("2020-01-02", "2020-01-06"),
            "value_first_release": [2.0, 4.0],
            "release_date": _dates("2020-01-08", "2020-01-10"),
        }
    )

    table, stats = fred.build_table(latest, first_release)

    assert pd.Timestamp("2020-01-03") not in set(table["observation_date"])
    assert stats["n_dropped_archive_gaps"] == 1
    assert table.iloc[0]["release_date_source"] == "fallback"  # pre-archive row kept


def _frames(obs_days, first_days, release_days, backfill_extra=0):
    latest = pd.DataFrame(
        {"observation_date": _dates(*obs_days), "value_latest": range(1, len(obs_days) + 1)}
    )
    first = pd.DataFrame(
        {
            "observation_date": _dates(*first_days),
            "value_first_release": [float(i) for i in range(1, len(first_days) + 1)],
            "release_date": _dates(*release_days),
        }
    )
    return latest, first


def test_build_table_without_any_first_release_rows_fails_clearly():
    latest, first = _frames(["2020-01-01", "2020-01-02"], [], [])
    with pytest.raises(ValueError, match="no first-release rows"):
        fred.build_table(latest, first)


def test_build_table_drops_every_gap_inside_the_archive():
    days = [f"2020-01-{d:02d}" for d in range(1, 11)]
    present = [days[i] for i in (2, 4, 9)]  # first covered day is 2020-01-03
    latest, first = _frames(days, present, ["2020-01-10", "2020-01-12", "2020-01-20"])

    table, stats = fred.build_table(latest, first)

    kept = [d.strftime("%Y-%m-%d") for d in table["observation_date"]]
    assert kept == ["2020-01-01", "2020-01-02", *present]  # two pre-archive rows kept
    assert stats["n_dropped_archive_gaps"] == 5  # 01-04, 01-06..01-09
    assert list(table["release_date_source"]) == [
        "fallback",
        "fallback",
        "alfred",
        "alfred",
        "alfred",
    ]


def test_first_covered_observation_need_not_be_the_archive_start():
    # Archive starts (release_date.min) on 2020-02-01, but its first covered observation is
    # 2020-01-20: earlier rows are pre-archive (fallback), later uncovered rows are gaps.
    latest, first = _frames(
        ["2020-01-10", "2020-01-20", "2020-01-21", "2020-01-22"],
        ["2020-01-20", "2020-01-22"],
        ["2020-02-01", "2020-02-03"],
    )
    table, stats = fred.build_table(latest, first)
    assert stats["first_covered_observation"] == "2020-01-20"
    assert stats["archive_start"] == "2020-02-01"
    assert [d.day for d in table["observation_date"]] == [10, 20, 22]  # 01-21 is a gap
    assert stats["n_fallback"] == 1


def test_backfill_batch_is_excluded_from_the_lag_statistics():
    n = fred._BACKFILL_MIN_OBS
    obs = pd.date_range("2020-01-01", periods=n + 5, freq="D")
    release = list(pd.Series([pd.Timestamp("2021-06-01")] * n))  # one huge backfill batch
    release += list(obs[n:] + pd.Timedelta(days=3))  # genuine 3-day lags
    first = pd.DataFrame(
        {"observation_date": obs, "value_first_release": 1.0, "release_date": release}
    )
    latest = pd.DataFrame({"observation_date": obs, "value_latest": 1.0})

    table, stats = fred.build_table(latest, first)

    assert stats["backfill_dates"] == ["2021-06-01"]
    assert stats["lag_p90_days"] == 3 and stats["fallback_lag_days"] == 3
    assert (table["release_date"] > table["observation_date"]).all()


def test_observations_frame_handles_empty_missing_and_malformed_input():
    empty = fred._observations_frame([], "v")
    assert list(empty.columns) == ["observation_date", "v", "realtime_start"] and empty.empty
    rows = [
        {"date": "2020-01-01", "value": ".", "realtime_start": "2020-01-02"},
        {"date": "2020-01-02", "value": "1.5", "realtime_start": "2020-01-03"},
    ]
    assert fred._observations_frame(rows, "v")["v"].tolist() == [1.5]  # '.' dropped
    with pytest.raises(ValueError, match="malformed FRED observation"):
        fred._observations_frame([{"date": "2020-01-01", "value": "1.0"}], "v")
    with pytest.raises(ValueError, match="malformed FRED observation"):
        fred._observations_frame([{"date": "x", "value": "abc", "realtime_start": "y"}], "v")


def test_fred_get_exits_with_the_api_message_on_http_error(monkeypatch):
    class Response:
        status_code = 400
        text = "Bad Request. The series does not exist."

    monkeypatch.setattr(fred, "get_with_retry", lambda *a, **k: Response())
    with pytest.raises(SystemExit, match="400.*does not exist"):
        fred.fred_get("series/observations", "key", series_id="NOPE")


def test_release_date_source_reads_the_raw_table_its_manifest_names(tmp_path, monkeypatch):
    monkeypatch.setattr(fred, "DATA_DIR", tmp_path / "data")
    monkeypatch.setattr(fred, "REPO_ROOT", tmp_path)
    raw = tmp_path / "data" / "raw" / "x"
    raw.mkdir(parents=True)
    pd.DataFrame(
        {
            "observation_date": ["2010-01-04", "2014-03-17"],
            "release_date": ["2010-01-11", "2014-03-24"],
            "release_date_source": ["fallback", "alfred"],
        }
    ).to_csv(raw / "fred_x.csv", index=False)
    (raw / "manifest.json").write_text('{"files": [{"path": "data/raw/x/fred_x.csv"}]}')
    source = fred.release_date_source("x")
    expected = zip(_dates("2010-01-04", "2014-03-17"), ["fallback", "alfred"], strict=True)
    assert source.to_dict() == dict(expected)
    # no manifest, or a manifest that does not name a FRED table: no per-row source
    assert fred.release_date_source("missing") is None
    (raw / "manifest.json").write_text('{"files": ["2026-10-28.parquet"]}')
    assert fred.release_date_source("x") is None
