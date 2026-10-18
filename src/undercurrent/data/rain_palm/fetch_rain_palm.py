"""Download NASA POWER palm-belt rainfall into ``data/raw/rain_palm/``.

Weather driver for palm oil. Daily precipitation (``PRECTOTCORR``, mm/day) at five points over
the main palm areas: Johor and Pahang (Peninsular Malaysia), Sabah, Riau (Sumatra) and Central
Kalimantan. The points are hand-picked and averaged without weights. POWER (MERRA-2, recent days
from GEOS-IT) has no vintage archive and runs 2 to 4 days behind, so a Saturday-Friday week is
treated as released 7 days after it ends. Recent near-real-time days can be revised.

The raw snapshot keeps the per-point JSON; ``prepare_rain_palm.py`` builds the weekly mean.

Usage
-----
::

    python -m undercurrent.data.rain_palm.fetch_rain_palm
"""

from __future__ import annotations

import json

import pandas as pd

from undercurrent.data import common

SERIES_ID = "rain_palm"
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


def weekly(daily: pd.DataFrame, series_id: str = SERIES_ID) -> pd.DataFrame:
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
    return out.reset_index(drop=True)


def main() -> None:
    """Download every point and save the per-point JSON as one dated snapshot."""
    end = pd.Timestamp.now().strftime("%Y%m%d")
    raw = {name: fetch_point(lat, lon, end) for name, (lat, lon) in POINTS.items()}
    path = common.snapshot(
        SERIES_ID, json.dumps(raw).encode("utf-8"), "json", source_url=URL, series_ids=[SERIES_ID]
    )
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
