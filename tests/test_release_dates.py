import pandas as pd

from undercurrent.data.palm_oil import fetch_palm_oil


def test_mpob_parser_skips_holidays():
    html = (
        "<table><tr><th>Date</th><th>January</th><th>February</th></tr>"
        "<tr><td>01</td><td>PH</td><td>4,100.50</td></tr>"
        "<tr><td>30</td><td>4,000</td><td></td></tr></table>"
    )
    out = fetch_palm_oil.parse_year(html, 2020)
    assert list(out["date"]) == list(pd.to_datetime(["2020-01-30", "2020-02-01"]))
    assert list(out["myr"]) == [4000.0, 4100.5]
