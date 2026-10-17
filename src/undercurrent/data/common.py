"""Shared fetch helpers: retrying GET, raw snapshots, clean-table writer and the fetch log.

Every clean table follows the data contract in :mod:`undercurrent.data.schema`
(``series_id, observation_date, value, release_date``) and may keep flag columns
(``release_rule``, ``source_report``). Raw responses are snapshotted under
``data/raw/<source>/<download date>.<ext>`` so sources without vintages still carry a
download date.
"""

from __future__ import annotations

import json
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests
import yaml

from undercurrent.data.schema import COLUMNS as LONG_COLUMNS
from undercurrent.data.schema import validate
from undercurrent.paths import CONFIG_DIR, DATA_DIR

RAW_DIR = DATA_DIR / "raw"
CLEAN_DIR = DATA_DIR / "clean"


def load_config(name: str = "drivers.yaml") -> dict:
    """Return a parsed YAML file from ``configs/``."""
    with open(CONFIG_DIR / name, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def constant(name: str) -> float:
    """Return a numeric constant from ``configs/drivers.yaml``."""
    return float(load_config()["constants"][name]["value"])


def get_with_retry(
    url: str, *, attempts: int = 4, backoff: float = 2.0, timeout: float = 120, **kwargs
) -> requests.Response:
    """GET with exponential backoff on network errors and 5xx/429 responses."""
    last: Exception | None = None
    for i in range(attempts):
        try:
            response = requests.get(url, timeout=timeout, **kwargs)
            if response.status_code < 500 and response.status_code != 429:
                return response
            last = requests.HTTPError(f"HTTP {response.status_code}")
        except requests.RequestException as exc:
            last = exc
        time.sleep(backoff**i)
    raise RuntimeError(f"GET failed after {attempts} attempts: {type(last).__name__}") from last


def today() -> str:
    """UTC download date used to name snapshots."""
    return datetime.now(tz=timezone.utc).strftime("%Y-%m-%d")


def snapshot(source: str, content: bytes, ext: str) -> Path:
    """Write a raw response to ``data/raw/<source>/<date>.<ext>`` and return the path."""
    path = RAW_DIR / source / f"{today()}.{ext}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    return path


def validate_long(frame: pd.DataFrame, positive: bool = True) -> pd.DataFrame:
    """Check the data contract; return a sorted copy that keeps any flag columns."""
    checked = validate(frame[LONG_COLUMNS], positive=positive)
    extras = [c for c in frame.columns if c not in LONG_COLUMNS]
    if not extras:
        return checked
    keys = ["series_id", "observation_date"]
    flags = frame[[*keys, *extras]].assign(
        observation_date=lambda f: pd.to_datetime(f["observation_date"]).astype("datetime64[ns]")
    )
    return checked.merge(flags, on=keys, how="left")


def write_clean(frame: pd.DataFrame, series_id: str, positive: bool = True) -> dict:
    """Write a clean table if its content changed; return a change summary.

    ``positive=False`` for series that can be zero or negative (anomalies, rainfall).
    """
    frame = validate_long(frame, positive=positive)
    path = CLEAN_DIR / f"{series_id}.parquet"
    path.parent.mkdir(parents=True, exist_ok=True)
    changed = True
    if path.exists():
        old = pd.read_parquet(path)
        changed = not old.reset_index(drop=True).equals(frame.reset_index(drop=True))
    if changed:
        frame.to_parquet(path, index=False)
    return {"series_id": series_id, "rows": len(frame), "changed": changed, "path": str(path)}


def read_clean(series_id: str) -> pd.DataFrame:
    """Read a clean long table written by :func:`write_clean`, validated on read.

    ``positive`` comes from ``configs/series.yaml`` when the series is registered there
    (default True), so anomaly and rainfall tables may be zero or negative.
    """
    positive = load_config("series.yaml").get(series_id, {}).get("positive", True)
    return validate_long(pd.read_parquet(CLEAN_DIR / f"{series_id}.parquet"), positive=positive)


def log_fetch(entry: dict) -> None:
    """Append one JSON line to ``data/clean/fetch_log.jsonl`` (never contains keys)."""
    entry = {"downloaded_at": datetime.now(tz=timezone.utc).isoformat(), **entry}
    path = CLEAN_DIR / "fetch_log.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, default=str) + "\n")
