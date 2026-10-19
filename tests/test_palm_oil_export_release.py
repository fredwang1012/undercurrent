"""The export release rule must match fixed calendar dates.

Re-running the function on a truncated file cannot catch a wrong date: both
sides would move together.  These cases are the calendar itself.

The rule lives in a module with no pandas import. CI installs only
requirements-dev.txt, so this test has to run without pandas.
"""

from datetime import date

import pytest

from undercurrent.data.palm_oil_exports.release import month_release_date


def test_month_is_public_on_the_15th_of_the_next_month_or_the_following_weekday():
    # Weekday 15ths stay put. Saturday 15 June 2024 and Sunday 15 September 2024
    # move to Monday. September 2026 was actually reported on 12-13 October;
    # 15 October (a Thursday) is the later, conservative date.
    expected = {
        date(2024, 1, 1): date(2024, 2, 15),
        date(2024, 5, 1): date(2024, 6, 17),
        date(2024, 8, 1): date(2024, 9, 16),
        date(2025, 2, 1): date(2025, 3, 17),
        date(2026, 1, 1): date(2026, 2, 16),
        date(2026, 9, 1): date(2026, 10, 15),
    }
    for month, release in expected.items():
        assert month_release_date(month) == release


def test_contract_uses_those_dates_rather_than_the_observation_month():
    pd = pytest.importorskip("pandas")
    from undercurrent.data.palm_oil_exports.prepare_palm_oil_exports import to_contract

    raw = pd.DataFrame(
        {
            "date": pd.to_datetime(["2024-05-01", "2026-09-01"]),
            "palm_oil_tonnes": [1_000_000.0, 1_200_000.0],
        }
    )
    frame = to_contract(raw)
    assert list(frame["release_date"]) == [
        pd.Timestamp("2024-06-17"),
        pd.Timestamp("2026-10-15"),
    ]
    assert (frame["release_date"] > frame["observation_date"] + pd.offsets.MonthEnd(0)).all()
