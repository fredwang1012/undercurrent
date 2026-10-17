import pandas as pd

from undercurrent.data.weekly import to_weekly_asof, weekly_calendar


def _table(rows):
    return pd.DataFrame(rows, columns=["observation_date", "value", "release_date"]).assign(
        series_id="x",
        observation_date=lambda d: pd.to_datetime(d.observation_date),
        release_date=lambda d: pd.to_datetime(d.release_date),
    )


def test_friday_uses_latest_release_on_or_before():
    t = _table(
        [
            ("2024-01-03", 1.0, "2024-01-04"),  # Wed obs, released Thu
            ("2024-01-04", 2.0, "2024-01-05"),  # Thu obs, released Fri -> visible on Fri
            ("2024-01-05", 3.0, "2024-01-08"),  # Fri obs, released Mon -> not visible
        ]
    )
    out = to_weekly_asof(t, pd.DatetimeIndex(["2024-01-05", "2024-01-12"]))
    assert out.loc["2024-01-05", "value"] == 2.0
    assert out.loc["2024-01-12", "value"] == 3.0


def test_before_first_release_is_missing():
    t = _table([("2024-01-10", 1.0, "2024-01-11")])
    out = to_weekly_asof(t, pd.DatetimeIndex(["2024-01-05", "2024-01-12"]))
    assert pd.isna(out.loc["2024-01-05", "value"]) and out.loc["2024-01-12", "value"] == 1.0


def test_late_release_of_old_observation_does_not_overwrite_newer():
    t = _table(
        [
            ("2024-01-08", 5.0, "2024-01-09"),
            ("2024-01-02", 9.0, "2024-01-11"),  # backfill of an older date
        ]
    )
    out = to_weekly_asof(t, pd.DatetimeIndex(["2024-01-12"]))
    assert out.loc["2024-01-12", "value"] == 5.0


def test_no_aligned_release_after_friday():
    t = _table([(f"2024-01-{d:02d}", float(d), f"2024-01-{d + 2:02d}") for d in range(1, 28)])
    fridays = weekly_calendar("2024-01-05", "2024-01-26")
    out = to_weekly_asof(t, fridays)
    assert (out["release_date"] <= out.index).all()
