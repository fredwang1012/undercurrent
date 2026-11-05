"""The corn driver reads CARD's ethanol sheet and releases each value 7 days later."""

import pandas as pd

from undercurrent.data.corn import prepare_corn

SHEET = (
    "date,ethanol_price,corn_price,ng_price,cornoil_price,ddgs_price,margin_opcost,corn_netcost,other_cost\n"
    "10/29/2026,1.843,4.231,3.8575,68.645,173.75,.618638,.8240669,.400295\n"
    "10/30/2026,1.843,4.196,3.898,68.645,173.75,.6257181,.8159338,.401348\n"
    "11/2/2026,1.85,,3.9,68.645,173.75,.62,.81,.40\n"
)


def test_reads_the_corn_column_and_releases_seven_days_later(tmp_path):
    path = tmp_path / "2026-11-05_hist_eth_gm.csv"
    path.write_text(SHEET, encoding="utf-8")
    table = prepare_corn.load_card(path)

    assert list(table["value"]) == [4.231, 4.196]  # the row with no corn price is dropped
    assert list(table["observation_date"]) == list(pd.to_datetime(["2026-10-29", "2026-10-30"]))
    assert (table["release_date"] - table["observation_date"] == pd.Timedelta(days=7)).all()
    assert (table["series_id"] == "corn").all()
