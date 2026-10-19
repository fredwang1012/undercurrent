"""The export release rule must match fixed calendar dates.

Re-running the function on a truncated file cannot catch a wrong date: both
sides would move together.  These cases are the calendar itself.
"""

import pandas as pd

from undercurrent.data.palm_oil_exports.prepare_palm_oil_exports import (
    month_release_date,
    to_contract,
)


def test_month_is_public_on_the_15th_of_the_next_month_or_the_following_weekday():
    # Weekday 15ths stay put. Saturday 15 June 2024 and Sunday 15 September 2024
    # move to Monday. September 2026 was actually reported on 12-13 October;
    # 15 October (a Thursday) is the later, conservative date.
    expected = {
        "2024-01-01": "2024-02-15",
        "2024-05-01": "2024-06-17",
        "2024-08-01": "2024-09-16",
        "2025-02-01": "2025-03-17",
        "2026-01-01": "2026-02-16",
        "2026-09-01": "2026-10-15",
    }
    for month, release in expected.items():
        assert month_release_date(pd.Timestamp(month)) == pd.Timestamp(release)


def test_contract_uses_those_dates_rather_than_the_observation_month():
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
