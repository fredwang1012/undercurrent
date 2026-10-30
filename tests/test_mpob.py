"""The MPOB year loop must not turn a failed request into a cache with a missing year."""

import pandas as pd
import pytest
import requests

from undercurrent.data import mpob


def test_failed_year_raises_but_empty_year_is_skipped():
    good = pd.DataFrame({"date": [pd.Timestamp("2021-01-04")], "myr": [1.0]})
    empty = pd.DataFrame(columns=["date", "myr"])

    def parse(html, year):
        if year == 2022:
            raise requests.ConnectionError("down")
        return empty if year == 2020 else good

    kwargs = {
        "fetch_year_html": lambda year, session: str(year),
        "parse_year": parse,
        "describe": lambda frame: f"{len(frame)} rows",
        "empty_note": "no data",
        "no_data_error": "nothing",
    }
    assert len(mpob.fetch_all(2020, 2021, **kwargs)) == 1  # year with no table is skipped
    with pytest.raises(RuntimeError, match="2022 failed"):
        mpob.fetch_all(2020, 2022, **kwargs)
