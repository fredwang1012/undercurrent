"""Small helpers shared by the driver fetchers: retrying GET and dated raw snapshots.

Raw responses are saved as ``data/raw/<id>/<download date>[_<tag>].<ext>`` next to a
``manifest.json`` (source URL, series ids, pull date, files), so sources without vintages
still carry the date they were downloaded. ``prepare_<id>.py`` reads the newest snapshot.
"""

from __future__ import annotations

import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

from undercurrent.paths import DATA_DIR

RAW_DIR = DATA_DIR / "raw"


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

    ``manifest.json`` in that folder lists ``source_url``, ``series_ids``, ``pull_date`` (the
    latest pull) and ``files``, merged across snapshots.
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
