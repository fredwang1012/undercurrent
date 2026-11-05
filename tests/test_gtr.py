"""Soybeans and wheat read GTR Table 2 by week block and drop one-week basis spikes."""

import datetime as dt

import pandas as pd
import pytest

openpyxl = pytest.importorskip("openpyxl")

from undercurrent.data import gtr  # noqa: E402

WEEKS = [dt.datetime(2008, 5, d) for d in (2, 9, 16, 23, 30)]
# Iowa soybean cash: week 3 jumps by $3 for one week, then returns (an entry error).
SOY = [12.0, 12.2, 15.2, 12.3, 12.4]
# Kansas wheat cash: smooth, but the futures price is stale in week 3 and moves in week 4.
WHEAT = [8.0, 8.1, 7.0, 6.9, 6.8]
SOY_FUT = [12.8, 13.0, 13.0, 13.1, 13.2]
WHEAT_FUT = [8.5, 8.6, 8.6, 7.4, 7.3]


@pytest.fixture
def table2(tmp_path):
    book = openpyxl.Workbook()
    data = book.active
    data.title = "Data"
    data.append(["Market update", None, None, None, None])
    data.append([None, "Commodity", "Origin--destination", "Origin Price", "Destination Price"])
    for i, week in enumerate(WEEKS):
        route = "IA--Gulf" if i < 3 else "IA–Gulf"  # later rows use an en dash
        data.append([week, "Corn", "IL--Gulf", 5.0, 5.5])
        data.append([None, "Soybean", route, SOY[i], SOY[i] + 0.6])
        data.append([None, "HRW", "KS--Gulf", WHEAT[i], WHEAT[i] + 0.7])
    data.append([None, "Soybean", "IA--Gulf", None, None])  # no price: dropped
    futures = book.create_sheet("Futures")
    futures.append(["Futures: Source Bidmap"])
    header = ["KC Wht", "MPLS Wht", "MPLS Dur", "Chic Wht", "Chic Corn", "Chic Sybn"]
    futures.append([None, "Contract", *header])
    for i, week in enumerate(WEEKS):
        futures.append([week, "Dec", WHEAT_FUT[i], None, None, None, None, SOY_FUT[i]])
    path = tmp_path / "2026-11-05_gtr_table2.xlsx"
    book.save(path)
    return path


def test_parse_reads_one_route_per_week_with_a_seven_day_release(table2):
    table = gtr.parse(table2, "soybeans", "Soybean", "IA")
    assert list(table["observation_date"]) == [pd.Timestamp(w) for w in WEEKS]
    assert list(table["value"]) == SOY
    assert (table["release_date"] - table["observation_date"] == pd.Timedelta(days=7)).all()


def test_a_one_week_cash_spike_is_dropped(table2):
    table, dropped = gtr.drop_basis_spikes(
        gtr.parse(table2, "soybeans", "Soybean", "IA"), gtr.futures(table2, "Chic Sybn")
    )
    assert dropped == [pd.Timestamp(WEEKS[2])]
    assert len(table) == len(WEEKS) - 1


def test_a_stale_futures_price_does_not_drop_a_good_cash_week(table2):
    table, dropped = gtr.drop_basis_spikes(
        gtr.parse(table2, "wheat", "HRW", "KS"), gtr.futures(table2, "KC Wht")
    )
    assert dropped == []
    assert list(table["value"]) == WHEAT
