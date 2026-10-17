"""Shared fetch helpers: retrying GET, raw snapshots, clean-table writer and the fetch log.

Every clean table follows the data contract in :mod:`undercurrent.data.schema`
(``series_id, observation_date, value, release_date``) and may keep flag columns
(``release_rule``, ``source_report``). Raw responses are snapshotted under
``data/raw/<id>/<download date>[_<tag>].<ext>`` with a ``manifest.json`` per folder, so
sources without vintages still carry a download date.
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


def snapshot(
    folder: str,
    content: bytes,
    ext: str,
    *,
    source_url: str,
    series_ids: list[str],
    tag: str | None = None,
) -> Path:
    """Write a raw response to ``data/raw/<folder>/<date>[_<tag>].<ext>`` and update the manifest.

    ``folder`` is the series id, or the shared folder id (``iowa_soy``) when one pull yields
    several series. ``manifest.json`` in that folder lists ``source_url``, ``series_ids``,
    ``pull_date`` (latest pull) and ``files``, merged across snapshots.
    """
    name = f"{today()}_{tag}.{ext}" if tag else f"{today()}.{ext}"
    path = RAW_DIR / folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    manifest_path = path.parent / "manifest.json"
    old: dict = {}
    if manifest_path.exists():
        old = json.loads(manifest_path.read_text(encoding="utf-8"))
    urls = old.get("source_url", [])
    urls = [urls] if isinstance(urls, str) else list(urls)
    urls = list(dict.fromkeys([*urls, source_url]))
    manifest = {
        "source_url": urls[0] if len(urls) == 1 else urls,
        "series_ids": sorted({*old.get("series_ids", []), *series_ids}),
        "pull_date": today(),
        "files": sorted({*old.get("files", []), name}),
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return path


def latest_snapshot(folder: str, suffix: str) -> Path:
    """Return the newest ``data/raw/<folder>/`` file whose name ends with ``suffix``.

    Snapshot names start with the download date, so the newest is the last in name order.
    Raises ``FileNotFoundError`` (naming the folder) when none exists.
    """
    matches = sorted((RAW_DIR / folder).glob(f"*{suffix}")) if (RAW_DIR / folder).is_dir() else []
    matches = [p for p in matches if p.name != "manifest.json"]
    if not matches:
        raise FileNotFoundError(
            f"no '*{suffix}' snapshot in {RAW_DIR / folder}; run the fetch for {folder!r} first "
            f"(python -m undercurrent.data.{folder}.fetch_{folder})"
        )
    return matches[-1]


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
    """Append one JSON line to ``data/raw/fetch_log.jsonl`` (never contains keys)."""
    entry = {"downloaded_at": datetime.now(tz=timezone.utc).isoformat(), **entry}
    path = RAW_DIR / "fetch_log.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, default=str) + "\n")
