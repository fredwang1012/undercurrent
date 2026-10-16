"""Storage helpers: raw snapshots, normalised long tables and the fetch log.

Every clean table uses the long schema ``series_id, observation_date, value, release_date``
plus optional flag columns (``release_rule``, ``source_report``). Raw responses are
snapshotted under ``data/raw/<source>/<download date>.<ext>`` so sources without vintages
still carry a download date.
"""

from __future__ import annotations

import json
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests
import yaml

REPO_ROOT = Path(__file__).resolve().parents[3]
DATA_DIR = REPO_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
CLEAN_DIR = DATA_DIR / "interim"
CONFIG_DIR = REPO_ROOT / "configs"

LONG_COLUMNS = ["series_id", "observation_date", "value", "release_date"]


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


def validate_long(frame: pd.DataFrame) -> pd.DataFrame:
    """Check the long schema and return a sorted copy with date dtypes."""
    missing = [c for c in LONG_COLUMNS if c not in frame.columns]
    if missing:
        raise ValueError(f"missing columns {missing}")
    out = frame.copy()
    out["observation_date"] = pd.to_datetime(out["observation_date"]).astype("datetime64[ns]")
    out["release_date"] = pd.to_datetime(out["release_date"]).astype("datetime64[ns]")
    out["value"] = out["value"].astype(float)
    if out["value"].isna().any():
        raise ValueError("NaN values are not allowed in clean tables (drop them instead)")
    if (out["release_date"] < out["observation_date"]).any():
        raise ValueError("release_date earlier than observation_date")
    if out.duplicated(["series_id", "observation_date"]).any():
        raise ValueError("duplicate (series_id, observation_date)")
    return out.sort_values(["series_id", "observation_date"]).reset_index(drop=True)


def write_clean(frame: pd.DataFrame, series_id: str) -> dict:
    """Write a clean table if its content changed; return a change summary."""
    frame = validate_long(frame)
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
    """Read a clean long table written by :func:`write_clean`."""
    return pd.read_parquet(CLEAN_DIR / f"{series_id}.parquet")


def log_fetch(entry: dict) -> None:
    """Append one JSON line to ``data/interim/fetch_log.jsonl`` (never contains keys)."""
    entry = {"downloaded_at": datetime.now(tz=timezone.utc).isoformat(), **entry}
    path = CLEAN_DIR / "fetch_log.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, default=str) + "\n")
