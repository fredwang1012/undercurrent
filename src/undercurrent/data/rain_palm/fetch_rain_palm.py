"""Palm-belt rainfall: NASA POWER daily precipitation, averaged into weekly values (mm/day).

Five points cover the main palm areas: Johor and Pahang (Peninsular Malaysia), Sabah,
Riau (Sumatra) and Central Kalimantan. POWER (MERRA-2, recent days from GEOS-IT) has no
vintage archive and publishes with a 2-4 day delay, so a week (Saturday to Friday) is
treated as released 7 days after it ends. Recent near-real-time values can be revised.

The raw snapshot keeps the per-point JSON; :func:`daily_from_raw` and :func:`weekly` (used by
``prepare_rain_palm.py``) rebuild the weekly table from it.

Usage
-----
::

    python -m undercurrent.data.rain_palm.fetch_rain_palm
"""

from __future__ import annotations

import json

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


def fetch_point(lat: float, lon: float, end: str) -> dict:
    """Raw POWER daily PRECTOTCORR response (decoded JSON) for one point."""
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
    return response.json()


def daily_from_raw(raw: dict) -> pd.DataFrame:
    """Daily precipitation frame (one column per point) from the saved per-point JSON.

    POWER fill values (below -998) become NaN.
    """
    columns = {}
    for name, payload in raw.items():
        series = pd.Series(payload["properties"]["parameter"]["PRECTOTCORR"], dtype=float)
        series.index = pd.to_datetime(series.index, format="%Y%m%d")
        columns[name] = series.where(series > -998)
    return pd.DataFrame(columns)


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


def main() -> dict:
    """Download every point into ``data/raw/rain_palm/`` and log the fetch."""
    series_id = "rain_palm"
    cfg = common.load_config()["series"][series_id]
    end = pd.Timestamp.now().strftime("%Y%m%d")
    raw = {name: fetch_point(lat, lon, end) for name, (lat, lon) in POINTS.items()}
    common.snapshot(
        series_id, json.dumps(raw).encode("utf-8"), "json", source_url=URL, series_ids=[series_id]
    )
    entry = {
        "series_id": series_id,
        "source_url": URL,
        "terms_url": cfg["terms_url"],
        "points": {k: list(v) for k, v in POINTS.items()},
    }
    common.log_fetch(entry)
    return entry


if __name__ == "__main__":
    print(main())
