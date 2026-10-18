import pandas as pd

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
