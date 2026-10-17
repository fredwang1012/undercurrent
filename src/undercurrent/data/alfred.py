"""FRED/ALFRED first-release fetcher.

``output_type=4`` with the widest real-time window returns each observation's initial
release, and its ``realtime_start`` is the date the value first became public. FRED omits
observations that predate the series' vintage archive, so those get a conservative
fallback release rule. Missing values (``.``) are dropped, never forward-filled.

The API key is read from ``FRED_API_KEY`` (repo-root ``.env``) and is never logged.
"""

from __future__ import annotations

import json
import os

import pandas as pd
from dotenv import load_dotenv

from undercurrent.data import common
from undercurrent.paths import REPO_ROOT

FRED_API_BASE = "https://api.stlouisfed.org/fred"
_REALTIME_MIN = "1776-07-04"
_REALTIME_MAX = "9999-12-31"


def api_key() -> str:
    """Return the FRED key from the environment or ``.env``."""
    load_dotenv(REPO_ROOT / ".env", override=False)
    key = os.environ.get("FRED_API_KEY", "")
    if not key or key.startswith("your_"):
        raise RuntimeError("FRED_API_KEY is not set in .env")
    return key


def _get(endpoint: str, **params) -> tuple[dict, bytes]:
    response = common.get_with_retry(
        f"{FRED_API_BASE}/{endpoint}",
        params={**params, "api_key": api_key(), "file_type": "json"},
    )
    if response.status_code != 200:
        raise RuntimeError(f"FRED {endpoint} returned HTTP {response.status_code}")
    return response.json(), response.content


def next_monday_after_week(observation_date: pd.Series) -> pd.Series:
    """First Monday strictly after the observation's Mon-Sun week (obs + 1..7 days)."""
    obs = pd.to_datetime(observation_date)
    return obs + pd.to_timedelta(7 - obs.dt.dayofweek, unit="D")


def build_release_table(
    initial: list[dict],
    current: list[dict],
    series_id: str,
    fallback: str,
    fallback_lag_days: int = 8,
) -> pd.DataFrame:
    """Combine initial releases with fallback-dated pre-archive observations.

    Parameters
    ----------
    initial : list of dict
        ``observations`` from ``output_type=4`` (fields ``date``, ``value``,
        ``realtime_start``).
    current : list of dict
        ``observations`` from the current vintage, used only for dates before the
        first initial-release observation.
    series_id : str
        Name written to the ``series_id`` column.
    fallback : {"fixed_lag", "next_monday_after_week"}
        Release rule for pre-archive observations.
    fallback_lag_days : int
        Lag for ``fixed_lag``.

    Returns
    -------
    pd.DataFrame
        Long table with a ``release_rule`` flag column.
    """
    ini = pd.DataFrame(initial, columns=["date", "value", "realtime_start"])
    ini = ini[ini["value"] != "."]
    ini = pd.DataFrame(
        {
            "observation_date": pd.to_datetime(ini["date"]),
            "value": ini["value"].astype(float),
            "release_date": pd.to_datetime(ini["realtime_start"]),
            "release_rule": "alfred_first_release",
        }
    )
    clamp = ini["release_date"] < ini["observation_date"]
    ini.loc[clamp, "release_date"] = ini.loc[clamp, "observation_date"]
    ini.loc[clamp, "release_rule"] = "alfred_clamped_to_observation_date"

    archive_start = ini["observation_date"].min()
    cur = pd.DataFrame(current, columns=["date", "value"])
    cur = cur[cur["value"] != "."]
    cur = pd.DataFrame(
        {"observation_date": pd.to_datetime(cur["date"]), "value": cur["value"].astype(float)}
    )
    old = cur[cur["observation_date"] < archive_start].copy()
    if fallback == "next_monday_after_week":
        old["release_date"] = next_monday_after_week(old["observation_date"])
    elif fallback == "fixed_lag":
        old["release_date"] = old["observation_date"] + pd.Timedelta(days=fallback_lag_days)
    else:
        raise ValueError(f"unknown fallback {fallback!r}")
    old["release_rule"] = f"fallback_{fallback}"

    out = pd.concat([old, ini], ignore_index=True)
    out.insert(0, "series_id", series_id)
    return out


def fetch_raw(series_id: str, cfg: dict) -> dict:
    """Download one FRED series (initial releases and current vintage), snapshot both.

    Returns the fetch-log entry. Offline cleaning is :func:`prepare_from_raw`.
    """
    fred_id = cfg["fred_id"]
    _, raw_initial = _get(
        "series/observations",
        series_id=fred_id,
        output_type=4,
        realtime_start=_REALTIME_MIN,
        realtime_end=_REALTIME_MAX,
    )
    _, raw_current = _get("series/observations", series_id=fred_id)
    url, ids = cfg["source_url"], [series_id]
    common.snapshot(series_id, raw_initial, "json", tag="initial", source_url=url, series_ids=ids)
    common.snapshot(series_id, raw_current, "json", tag="current", source_url=url, series_ids=ids)
    return {"series_id": series_id, "source_url": url, "terms_url": cfg["terms_url"]}


def prepare_from_raw(series_id: str, cfg: dict) -> tuple[pd.DataFrame, dict]:
    """Build the release table from the latest saved snapshots; return it and a summary entry."""
    initial = json.loads(common.latest_snapshot(series_id, "_initial.json").read_bytes())
    current = json.loads(common.latest_snapshot(series_id, "_current.json").read_bytes())
    table = build_release_table(
        initial["observations"],
        current["observations"],
        series_id,
        cfg["fallback"],
        int(cfg.get("fallback_lag_days", 8)),
    )
    entry = {
        "series_id": series_id,
        "rows": len(table),
        "rule_counts": table["release_rule"].value_counts().to_dict(),
    }
    return table, entry
