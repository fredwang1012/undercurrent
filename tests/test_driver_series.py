"""Parsers and builders for the palm driver series (no network, no torch)."""

import io
import json

import numpy as np
import pandas as pd
import pytest

from undercurrent.data import common
from undercurrent.data.nino34 import fetch_nino34, prepare_nino34
from undercurrent.data.palm_oil_usd.prepare_palm_oil_usd import build_palm_oil_usd
from undercurrent.data.pogo import prepare_pogo
from undercurrent.data.rain_palm import fetch_rain_palm
from undercurrent.data.schema import COLUMNS, validate
from undercurrent.data.soyoil_iowa import fetch_soyoil_iowa, prepare_soyoil_iowa
from undercurrent.data.usdmyr_bnm import fetch_usdmyr_bnm


def _table(series_id, obs, values, lag_days=1):
    obs = pd.DatetimeIndex(obs)
    return pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": obs,
            "value": values,
            "release_date": obs + pd.Timedelta(days=lag_days),
        }
    )


# --- USD/MYR ---------------------------------------------------------------------------------


def test_bnm_keeps_only_the_middle_usd_rate_and_releases_next_day():
    wide = pd.DataFrame(
        {
            "date": ["2024-01-02", "2024-01-02", "2024-01-03"],
            "rate_type": ["middle", "buying", "middle"],
            "USD": [4.60, 4.59, None],
        }
    )
    buf = io.BytesIO()
    wide.to_parquet(buf)
    out = fetch_usdmyr_bnm.parse_datagovmy(buf.getvalue())
    assert list(out["value"]) == [4.60]  # buying rate and the missing day are dropped
    assert out["release_date"].iloc[0] == pd.Timestamp("2024-01-03")
    assert list(out.columns) == COLUMNS


# --- Nino 3.4 and rain -----------------------------------------------------------------------


def test_nino34_parser_reads_glued_negative_numbers():
    text = (
        " Weekly SST data starts week centered on 2Sept1981\n"
        " Week          SST SSTA     SST SSTA     SST SSTA     SST SSTA\n"
        " 02SEP1981     20.6-0.1     24.8-0.1     26.5-0.2     28.3-0.3\n"
        " 07OCT2026     26.1 5.2     29.0 4.1     30.0 3.3     29.9 1.3\n"
    )
    out = fetch_nino34.parse(text)
    assert list(out["value"]) == [-0.2, 3.3]
    assert (out["release_date"] - out["observation_date"]).dt.days.eq(7).all()


def test_nino34_lag_shifts_both_dates_and_never_adds_lookahead():
    base = fetch_nino34.parse(" 07OCT2026     26.1 5.2     29.0 4.1     30.0 3.3     29.9 1.3\n")
    lag = prepare_nino34.lagged(base, 26)
    assert lag["series_id"].iloc[0] == "nino34_lag26"
    assert lag["value"].iloc[0] == base["value"].iloc[0]
    delta = pd.Timedelta(weeks=26)
    assert lag["observation_date"].iloc[0] - base["observation_date"].iloc[0] == delta
    assert lag["release_date"].iloc[0] - base["release_date"].iloc[0] == delta
    assert (lag["release_date"] >= base["release_date"]).all()
    validate(lag, positive=False)  # still meets the data contract


def test_rain_weekly_keeps_complete_weeks_only():
    days = pd.date_range("2024-01-06", "2024-01-20")  # Saturday 6th .. Saturday 20th
    daily = pd.DataFrame({"a": np.arange(len(days), dtype=float), "b": 1.0}, index=days)
    out = fetch_rain_palm.weekly(daily)
    assert list(out["observation_date"]) == list(pd.to_datetime(["2024-01-12", "2024-01-19"]))
    assert out["value"].iloc[0] == np.mean((np.arange(7) + 1) / 2)
    assert (out["release_date"] > out["observation_date"]).all()


def test_rain_fill_values_become_missing():
    payload = {"properties": {"parameter": {"PRECTOTCORR": {"20240101": 5.0, "20240102": -999.0}}}}
    daily = fetch_rain_palm.daily_from_raw({"johor": payload})
    assert daily["johor"].isna().tolist() == [False, True]


# --- Iowa soybean oil ------------------------------------------------------------------------


def test_esmis_report_gives_the_oil_midpoint_and_release_date():
    releases = [
        {"release_date": "2020-03-03", "url": "u", "text": "Crude Soybean Oil   28.50 - 29.50\n"},
        {"release_date": "2020-03-10", "url": "u", "text": "no prices this week\n"},
    ]
    out = fetch_soyoil_iowa.parse_esmis(releases)
    assert list(out["value"]) == [29.0]
    assert (
        out["observation_date"].iloc[0] == out["release_date"].iloc[0] == pd.Timestamp("2020-03-03")
    )


def _ams_row(loc, commodity, lo, hi, end, published):
    return {
        "trade Loc": loc,
        "commodity": commodity,
        "price_min": lo,
        "price_max": hi,
        "report_end_date": end,
        "published_date": published,
    }


def test_mars_keeps_iowa_soybean_oil_and_averages_the_week():
    rows = [
        _ams_row("Iowa", "Soybean Oil", "60", "62", "02/11/2022", "02/11/2022 14:30:00"),
        _ams_row("Iowa", "Soybean Oil", "64", "66", "02/11/2022", "02/11/2022 14:30:00"),
        _ams_row("Illinois", "Soybean Oil", "1", "1", "02/11/2022", "02/11/2022 14:30:00"),
        _ams_row("Iowa", "Soybean Meal", "400", "410", "02/11/2022", "02/11/2022 14:30:00"),
    ]
    out = fetch_soyoil_iowa.parse_mars([{"reportSection": "Report Detail", "results": rows}])
    assert list(out["value"]) == [63.0]  # mean of the two Iowa oil midpoints (61 and 65)


def test_mars_release_is_never_before_the_week_it_describes():
    rows = [_ams_row("Iowa", "Soybean Oil", "60", "62", "02/11/2022", "02/09/2022 10:00:00")]
    out = fetch_soyoil_iowa.parse_mars([{"reportSection": "Report Detail", "results": rows}])
    assert (out["release_date"] >= out["observation_date"]).all()


def test_join_prefers_the_newer_report_on_a_shared_date():
    esmis = _table("soyoil_iowa", ["2022-01-25", "2022-02-01"], [50.0, 51.0], lag_days=0)
    mars = _table("soyoil_iowa", ["2022-02-01", "2022-02-11"], [99.0, 52.0], lag_days=0)
    out = prepare_soyoil_iowa.join_reports(esmis, mars)
    assert list(out["value"]) == [50.0, 99.0, 52.0]
    assert out["observation_date"].is_monotonic_increasing


# --- POGO ------------------------------------------------------------------------------------


def _daily(series_id, value, lag_days, start="2019-01-01", end="2019-03-29"):
    obs = pd.bdate_range(start, end)
    return _table(series_id, obs, np.full(len(obs), value), lag_days=lag_days)


def test_pogo_is_the_palm_to_diesel_ratio_in_usd_per_tonne():
    palm, usdmyr, ulsd = _daily("palm_oil", 4000.0, 1), _daily("u", 4.0, 1), _daily("d", 3.0, 8)
    out = prepare_pogo.build_pogo(palm, usdmyr, ulsd)
    expected = (4000.0 / 4.0) / (3.0 * prepare_pogo.GAL_PER_TONNE_ULSD)
    assert np.allclose(out["value"], expected)
    assert (out["series_id"] == "pogo").all()
    validate(out)  # positive ratio, release date not before observation date


def test_pogo_on_a_friday_uses_only_what_was_released_by_then():
    palm, usdmyr = _daily("palm_oil", 4000.0, 1), _daily("u", 4.0, 1)
    obs = pd.bdate_range("2019-01-01", "2019-03-29")
    diesel = _table("d", obs, np.where(obs >= "2019-02-11", 6.0, 3.0), lag_days=8)
    out = prepare_pogo.build_pogo(palm, usdmyr, diesel).set_index("observation_date")
    old = (4000.0 / 4.0) / (3.0 * prepare_pogo.GAL_PER_TONNE_ULSD)
    new = (4000.0 / 4.0) / (6.0 * prepare_pogo.GAL_PER_TONNE_ULSD)
    # The 2019-02-11 price is released on 2019-02-19, so 2019-02-15 still sees the old price.
    assert out.loc["2019-02-15", "value"] == pytest.approx(old)
    assert out.loc["2019-02-22", "value"] == pytest.approx(new)
    assert (out["release_date"] == out.index).all()


# --- raw snapshots ---------------------------------------------------------------------------


def test_snapshot_writes_a_dated_file_and_merges_the_manifest(tmp_path, monkeypatch):
    monkeypatch.setattr(common, "RAW_DIR", tmp_path)
    monkeypatch.setattr(common, "today", lambda: "2026-10-17")
    common.snapshot("s", b"a", "json", tag="x", source_url="http://a", series_ids=["s"])
    common.snapshot("s", b"b", "txt", source_url="http://b", series_ids=["s2"])
    manifest = json.loads((tmp_path / "s" / "manifest.json").read_text())
    assert manifest["files"] == ["2026-10-17.txt", "2026-10-17_x.json"]
    assert manifest["series_ids"] == ["s", "s2"] and manifest["source_url"] == [
        "http://a",
        "http://b",
    ]
    assert manifest["pull_date"] == "2026-10-17"


def test_latest_snapshot_picks_the_newest_and_names_the_folder_when_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(common, "RAW_DIR", tmp_path)
    (tmp_path / "s").mkdir()
    for name in ["2026-10-01.txt", "2026-10-17.txt", "manifest.json", "2026-10-20_x.json"]:
        (tmp_path / "s" / name).write_text("x")
    assert common.latest_snapshot("s", ".txt").name == "2026-10-17.txt"
    with pytest.raises(FileNotFoundError, match="nope"):
        common.latest_snapshot("nope", ".txt")


# --- palm oil in USD -------------------------------------------------------------------------


def test_palm_usd_uses_the_same_day_rate_and_the_later_release():
    palm = _table("palm_oil", ["2024-01-02", "2024-01-03", "2024-01-04"], [4000.0, 4100.0, 4200.0])
    # no rate on 01-03 (holiday); the 01-02 rate is published two days late
    fx = pd.DataFrame(
        {
            "series_id": "usdmyr_bnm",
            "observation_date": pd.to_datetime(["2024-01-02", "2024-01-04"]),
            "value": [4.0, 4.2],
            "release_date": pd.to_datetime(["2024-01-05", "2024-01-05"]),
        }
    )
    out = build_palm_oil_usd(palm, fx)
    assert list(out.columns) == COLUMNS
    assert np.allclose(out["value"], [1000.0, 1025.0, 1000.0])
    # released when both inputs are public: max(palm release, rate release)
    assert list(out["release_date"]) == list(pd.to_datetime(["2024-01-05"] * 3))
    validate(out)


def test_palm_usd_drops_days_before_the_first_rate():
    palm = _table("palm_oil", ["2024-01-01", "2024-01-02"], [4000.0, 4100.0])
    fx = _table("usdmyr_bnm", ["2024-01-02"], [4.1])
    out = build_palm_oil_usd(palm, fx)
    assert list(out["observation_date"]) == [pd.Timestamp("2024-01-02")]


def test_palm_usd_never_uses_a_stale_rate():
    palm = _table("palm_oil", pd.bdate_range("2024-05-27", "2024-06-28"), 4000.0)
    fx = _table("usdmyr_bnm", pd.bdate_range("2024-05-27", "2024-05-31"), 4.7)  # pull ends early
    out = build_palm_oil_usd(palm, fx)
    gap = out["observation_date"] - pd.Timestamp("2024-05-31")
    assert (gap <= pd.Timedelta(days=7)).all()
    assert out["observation_date"].max() == pd.Timestamp("2024-06-07")
