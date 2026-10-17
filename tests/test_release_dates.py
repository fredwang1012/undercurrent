import pandas as pd

from undercurrent.data import alfred
from undercurrent.data.palm_oil import fetch_palm_mpob


def test_next_monday_after_week():
    obs = pd.Series(pd.to_datetime(["2013-01-07", "2013-01-11", "2013-01-13"]))  # Mon, Fri, Sun
    out = alfred.next_monday_after_week(obs)
    assert list(out) == list(pd.to_datetime(["2013-01-14", "2013-01-14", "2013-01-14"]))
    assert ((out - obs).dt.days.between(1, 7)).all()


def _obs(date, value, realtime=None):
    row = {"date": date, "value": value}
    if realtime:
        row["realtime_start"] = realtime
    return row


def test_build_release_table_rules():
    initial = [
        _obs("2014-03-17", "3.27", "2014-03-24"),
        _obs("2014-03-18", ".", "2014-03-24"),  # missing: dropped
        _obs("2014-03-19", "3.28", "2014-03-18"),  # released before obs: clamped
    ]
    current = [_obs("2014-03-14", "3.26"), _obs("2014-03-17", "3.27"), _obs("2014-03-19", "3.28")]
    out = alfred.build_release_table(initial, current, "x", "fixed_lag", 8)
    out = out.set_index("observation_date")
    assert out.loc["2014-03-14", "release_date"] == pd.Timestamp("2014-03-22")
    assert out.loc["2014-03-14", "release_rule"] == "fallback_fixed_lag"
    assert out.loc["2014-03-17", "release_date"] == pd.Timestamp("2014-03-24")
    assert out.loc["2014-03-19", "release_date"] == pd.Timestamp("2014-03-19")
    assert pd.Timestamp("2014-03-18") not in out.index
    assert (out["release_date"] >= out.index).all()


def test_mpob_release_is_next_price_date():
    prices = pd.DataFrame(
        {"date": pd.to_datetime(["2024-04-08", "2024-04-09", "2024-04-15"]), "myr": [1.0, 2.0, 3.0]}
    )  # holiday gap 10-12 April
    out = fetch_palm_mpob.add_release_dates(prices, "palm")
    assert list(out["release_date"]) == list(
        pd.to_datetime(["2024-04-09", "2024-04-15", "2024-04-16"])
    )


def test_mpob_parser_skips_holidays():
    html = (
        "<table><tr><th>Date</th><th>January</th><th>February</th></tr>"
        "<tr><td>01</td><td>PH</td><td>4,100.50</td></tr>"
        "<tr><td>30</td><td>4,000</td><td></td></tr></table>"
    )
    out = fetch_palm_mpob.parse_year(html, 2020)
    assert list(out["date"]) == list(pd.to_datetime(["2020-01-30", "2020-02-01"]))
    assert list(out["myr"]) == [4000.0, 4100.5]
