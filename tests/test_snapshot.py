import json

from undercurrent.data import common


def test_snapshot_writes_dated_files_and_merges_manifest(tmp_path, monkeypatch):
    monkeypatch.setattr(common, "RAW_DIR", tmp_path)
    monkeypatch.setattr(common, "today", lambda: "2026-10-17")
    a = common.snapshot("iowa_soy", b"a", "json", tag="ams3511", source_url="u1", series_ids=["s1"])
    b = common.snapshot("iowa_soy", b"b", "json", tag="nwgr116", source_url="u2", series_ids=["s2"])
    assert a == tmp_path / "iowa_soy" / "2026-10-17_ams3511.json"
    assert b.name == "2026-10-17_nwgr116.json"
    manifest = json.loads((tmp_path / "iowa_soy" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest == {
        "source_url": ["u1", "u2"],
        "series_ids": ["s1", "s2"],
        "pull_date": "2026-10-17",
        "files": ["2026-10-17_ams3511.json", "2026-10-17_nwgr116.json"],
    }


def test_snapshot_without_tag_and_single_source(tmp_path, monkeypatch):
    monkeypatch.setattr(common, "RAW_DIR", tmp_path)
    monkeypatch.setattr(common, "today", lambda: "2026-10-17")
    path = common.snapshot("nino34", b"x", "txt", source_url="u", series_ids=["nino34"])
    assert path.name == "2026-10-17.txt"
    manifest = json.loads((tmp_path / "nino34" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["source_url"] == "u"


def test_log_fetch_goes_to_raw(tmp_path, monkeypatch):
    monkeypatch.setattr(common, "RAW_DIR", tmp_path)
    common.log_fetch({"series_id": "x"})
    assert (tmp_path / "fetch_log.jsonl").exists()
