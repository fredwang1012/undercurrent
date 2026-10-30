"""The soybean oil target reads both CARD layouts the same way."""

from undercurrent.data.soybean_oil import prepare_soybean_oil

FETCHED = (
    "Date,Biodiesel_Price,SoybeanOil_Price,Methanol_Price\n"
    "9/18/2026,2.81,69.98,1414\n"
    "9/25/2026,2.81,67.955,1414\n"
)
HAND = (
    "Center for Agricultural and Rural Development (CARD)\n"
    "B100 Price Source,IA-USDA\n"
    "\n"
    "Date,Biodiesel_Price ($/gallon) IA-USDA,Soybean Oil_Price (cents/lb)\n"
    "09/18/2026,2.81,69.98\n"
    "09/25/2026,2.81,67.955\n"
)


def test_fetched_and_hand_downloaded_files_give_the_same_table(tmp_path):
    tables = []
    for name, text in [("fetched.csv", FETCHED), ("hand.csv", HAND)]:
        path = tmp_path / name
        path.write_text(text, encoding="utf-8")
        tables.append(prepare_soybean_oil.load_card(path))
    assert tables[0].equals(tables[1])
    assert list(tables[0]["value"]) == [69.98, 67.955]
    assert (tables[0]["release_date"] == tables[0]["observation_date"]).all()
