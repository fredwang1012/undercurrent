"""Offline prepare modules read synthetic raw snapshots; no network."""

import json

import pandas as pd
import pytest

from undercurrent.data import common
from undercurrent.data.iowa_soy import prepare_iowa_soy
from undercurrent.data.nino34 import prepare_nino34
from undercurrent.data.usdmyr_dexmaus import prepare_usdmyr_dexmaus


@pytest.fixture
def dirs(tmp_path, monkeypatch):
    monkeypatch.setattr(common, "RAW_DIR", tmp_path / "raw")
    monkeypatch.setattr(common, "CLEAN_DIR", tmp_path / "clean")
    return tmp_path


def _touch(folder, name, content=b"x"):
    path = common.RAW_DIR / folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    return path


def test_latest_snapshot_picks_newest_matching_suffix(dirs):
    _touch("s", "2026-10-15_initial.json")
    newest = _touch("s", "2026-10-17_initial.json")
    _touch("s", "2026-10-18_current.json")
    _touch("s", "manifest.json")
    assert common.latest_snapshot("s", "_initial.json") == newest
    assert common.latest_snapshot("s", ".json").name == "2026-10-18_current.json"


def test_latest_snapshot_missing_names_folder(dirs):
    _touch("s", "2026-10-17.txt")
    with pytest.raises(FileNotFoundError, match="'nope'.*fetch"):
        common.latest_snapshot("nope", ".txt")
    with pytest.raises(FileNotFoundError, match="s'.*fetch"):
        common.latest_snapshot("s", "_initial.json")


def test_fred_prepare_builds_contract_rows_from_raw(dirs):
    initial = {
        "observations": [
            {"date": "2024-01-02", "value": "4.5", "realtime_start": "2024-01-08"},
            {"date": "2024-01-03", "value": ".", "realtime_start": "2024-01-08"},
            {"date": "2024-01-04", "value": "4.6", "realtime_start": "2024-01-08"},
        ]
    }
    current = {
        "observations": [
            {"date": "2023-12-27", "value": "4.4"},  # Wed, before the archive
            {"date": "2024-01-02", "value": "4.55"},
        ]
    }
    _touch("usdmyr_dexmaus", "2026-10-16_initial.json", json.dumps(initial).encode())
    _touch("usdmyr_dexmaus", "2026-10-16_current.json", json.dumps(current).encode())
    (summary,) = prepare_usdmyr_dexmaus.main()
    assert summary["rows"] == 3
    out = pd.read_parquet(common.CLEAN_DIR / "usdmyr_dexmaus.parquet")
    assert list(out["value"]) == [4.4, 4.5, 4.6]  # first-release value, not the revision
    assert (
        out["release_date"].tolist()
        == pd.to_datetime(["2024-01-01", "2024-01-08", "2024-01-08"]).tolist()
    )  # fallback: first Monday after the Mon-Sun week
    assert list(out["release_rule"]) == [
        "fallback_next_monday_after_week",
        "alfred_first_release",
        "alfred_first_release",
    ]


def test_nino34_prepare_builds_contract_rows_from_raw(dirs):
    text = (
        " Week          SST SSTA     SST SSTA     SST SSTA     SST SSTA\n"
        " 02SEP1981     20.6-0.1     24.8-0.1     26.5-0.2     28.3-0.3\n"
        " 07OCT2026     26.1 5.2     29.0 4.1     30.0 3.3     29.9 1.3\n"
    )
    _touch("nino34", "2026-10-17.txt", text.encode())
    (summary,) = prepare_nino34.main()
    assert summary["rows"] == 2
    out = pd.read_parquet(common.CLEAN_DIR / "nino34.parquet")
    assert list(out["value"]) == [-0.2, 3.3]
    assert out["observation_date"].iloc[1] == pd.Timestamp("2026-10-07")
    assert out["release_date"].iloc[1] == pd.Timestamp("2026-10-14")


def test_iowa_prepare_keeps_esmis_release_dates(dirs):
    text = "Crude Soybean Oil   55.0-57.0\nSoybeans   10.0-11.0\n"
    releases = [{"release_date": "2020-01-07", "url": "u", "text": text}]
    _touch("iowa_soy", "2026-10-16_nwgr116.json", json.dumps(releases).encode())
    sections = [
        {
            "reportSection": "Report Detail",
            "results": [
                {
                    "trade Loc": "Iowa",
                    "commodity": "Soybean Oil",
                    "protein": "",
                    "price_min": "40",
                    "price_max": "42",
                    "report_end_date": "02/11/2022",
                    "published_date": "02/11/2022 15:00:00",
                }
            ],
        }
    ]
    _touch("iowa_soy", "2026-10-16_ams3511.json", json.dumps(sections).encode())
    ids = {r["series_id"] for r in prepare_iowa_soy.main()}
    assert ids == {"soyoil_iowa_nwgr116", "soybeans_iowa_nwgr116", "soyoil_iowa_ams3511"}
    out = pd.read_parquet(common.CLEAN_DIR / "soyoil_iowa_nwgr116.parquet")
    assert out["value"].iloc[0] == 56.0
    assert out["release_date"].iloc[0] == pd.Timestamp("2020-01-07")


def test_nwgr116_fetch_log_entry_counts_rows_and_unparsed():
    from undercurrent.data.iowa_soy import fetch_iowa_soy, fetch_nwgr116

    releases = [
        {"release_date": "2020-01-03", "url": "u1", "text": "no report here"},
        {"release_date": "2020-01-10", "url": "u2", "text": ""},
    ]
    entry = fetch_iowa_soy.nwgr116_entry(releases)
    assert entry["releases"] == 2
    assert entry["rows"] == 0
    assert entry["unparsed_releases"] == ["2020-01-03", "2020-01-10"]
    assert entry["source_url"] == fetch_nwgr116.LISTING_URL
