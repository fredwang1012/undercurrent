"""Palm-belt rainfall: NASA POWER daily precipitation, averaged into weekly values (mm/day).

Five points cover the main palm areas: Johor and Pahang (Peninsular Malaysia), Sabah,
Riau (Sumatra) and Central Kalimantan. POWER (MERRA-2, recent days from GEOS-IT) has no
vintage archive and publishes with a 2-4 day delay, so a week (Saturday to Friday) is
treated as released 7 days after it ends. Recent near-real-time values can be revised.
"""

from __future__ import annotations

import json

import numpy as np
import pandas as pd

from undercurrent.data import common

URL = "https://power.larc.nasa.gov/api/temporal/daily/point"
POINTS = {
    "johor": (1.9, 103.4),
    "pahang": (3.5, 102.8),
    "sabah": (5.3, 118.0),
    "riau": (0.5, 101.4),
    "kalimantan": (-2.2, 113.9),
}
START = "20070101"
RELEASE_LAG_DAYS = 7


def fetch_point(lat: float, lon: float, end: str) -> tuple[pd.Series, bytes]:
    """Daily PRECTOTCORR (mm/day) for one point; fill values become NaN."""
    response = common.get_with_retry(
        URL,
        params={
            "parameters": "PRECTOTCORR",
            "community": "AG",
            "latitude": lat,
            "longitude": lon,
            "start": START,
            "end": end,
            "format": "JSON",
        },
    )
    response.raise_for_status()
    values = response.json()["properties"]["parameter"]["PRECTOTCORR"]
    series = pd.Series(values, dtype=float)
    series.index = pd.to_datetime(series.index, format="%Y%m%d")
    return series.where(series > -998), response.content


def weekly(daily: pd.DataFrame, series_id: str = "rain_palm") -> pd.DataFrame:
    """Average across points and over each complete Saturday-Friday week."""
    mean = daily.mean(axis=1, skipna=False).dropna()
    week = mean.index.to_period("W-FRI").end_time.normalize()
    grouped = mean.groupby(week).agg(["mean", "size"])
    grouped = grouped[grouped["size"] == 7]
    out = pd.DataFrame(
        {
            "series_id": series_id,
            "observation_date": grouped.index,
            "value": grouped["mean"].to_numpy(),
        }
    )
    out["release_date"] = out["observation_date"] + pd.Timedelta(days=RELEASE_LAG_DAYS)
    out["release_rule"] = f"week_end_plus_{RELEASE_LAG_DAYS}d"
    return out.reset_index(drop=True)


def fetch(series_id: str, cfg: dict) -> tuple[pd.DataFrame, dict]:
    """Download every point, snapshot the raw JSON, return the weekly table."""
    end = pd.Timestamp.now().strftime("%Y%m%d")
    columns, raw = {}, {}
    for name, (lat, lon) in POINTS.items():
        columns[name], content = fetch_point(lat, lon, end)
        raw[name] = json.loads(content)
    common.snapshot(
        series_id, json.dumps(raw).encode("utf-8"), "json", source_url=URL, series_ids=[series_id]
    )
    table = weekly(pd.DataFrame(columns), series_id)
    entry = {
        "series_id": series_id,
        "source_url": URL,
        "terms_url": cfg["terms_url"],
        "rows": len(table),
        "points": {k: list(v) for k, v in POINTS.items()},
        "mean_mm_day": round(float(np.mean(table["value"])), 2),
    }
    return table, entry
