"""USDA AMS MARS client for ``AMS_3511`` (National Grain and Oilseed Processor Feedstuff).

Auth is HTTP Basic with the API key as the username and an empty password. The key comes
from ``MARS_API_KEY`` (repo-root ``.env``) and is never logged. ``AMS_3511`` starts
2022-02-11; the older Iowa report ``NW_GR116`` (slug 3222) is not served by MARS, only by
ESMIS (see ``esmis.py``).

We keep the **Iowa** location only, so the series is on the same basis as the pre-2022
Iowa processor report: crude soybean oil (cents/lb) and 46.5-48% soybean meal ($/short
ton), as range midpoints averaged over that week's Iowa rows. ``release_date`` is the
report's publication date (usually a Friday).
"""

from __future__ import annotations

import os

import pandas as pd
from dotenv import load_dotenv

from undercurrent.data import common
from undercurrent.paths import REPO_ROOT

MARS_BASE = "https://marsapi.ams.usda.gov/services/v1.2/reports"
SLUG = "3511"
SERIES = {"Soybean Oil": "soyoil_iowa_ams3511", "Soybean Meal": "soymeal_iowa_ams3511"}


def api_key() -> str:
    """Return the MARS key from the environment or ``.env``."""
    load_dotenv(REPO_ROOT / ".env", override=False)
    key = os.environ.get("MARS_API_KEY", "")
    if not key or key.startswith("your_"):
        raise RuntimeError("MARS_API_KEY is not set in .env")
    return key


def fetch_report(slug: str = SLUG) -> tuple[list[dict], bytes]:
    """Download every section of one report for all dates; return JSON sections and raw bytes."""
    response = common.get_with_retry(
        f"{MARS_BASE}/{slug}",
        params={"q": "report_begin_date=01/01/2000:12/31/2100", "allSections": "true"},
        auth=(api_key(), ""),
        timeout=300,
    )
    if response.status_code != 200:
        raise RuntimeError(f"MARS {slug} returned HTTP {response.status_code}")
    return response.json(), response.content


def parse_iowa(sections: list[dict]) -> pd.DataFrame:
    """Weekly Iowa oil and meal midpoints from the ``Report Detail`` section."""
    detail = next(s for s in sections if s["reportSection"] == "Report Detail")
    df = pd.DataFrame(detail["results"])
    df = df[(df["trade Loc"] == "Iowa") & df["commodity"].isin(SERIES)].copy()
    meal = df["commodity"] == "Soybean Meal"
    df = df[~meal | (df["protein"] == "46.5-48%")]
    df["mid"] = (df["price_min"].astype(float) + df["price_max"].astype(float)) / 2
    df["obs"] = pd.to_datetime(df["report_end_date"], format="%m/%d/%Y")
    df["rel"] = pd.to_datetime(df["published_date"], format="%m/%d/%Y %H:%M:%S").dt.normalize()
    week = df.groupby(["commodity", "obs"], as_index=False).agg(
        value=("mid", "mean"), release_date=("rel", "max"), n_rows=("mid", "size")
    )
    week["series_id"] = week["commodity"].map(SERIES)
    week["release_date"] = week[["release_date"]].join(week["obs"]).max(axis=1)
    out = week.rename(columns={"obs": "observation_date"})
    out["release_rule"] = "ams_published_date"
    out["source_report"] = "AMS_3511"
    return out[
        [
            "series_id",
            "observation_date",
            "value",
            "release_date",
            "release_rule",
            "source_report",
            "n_rows",
        ]
    ]


def fetch() -> tuple[pd.DataFrame, dict]:
    """Fetch, snapshot and parse AMS_3511 Iowa series."""
    sections, raw = fetch_report()
    common.snapshot(
        "iowa_soy",
        raw,
        "json",
        tag="ams3511",
        source_url=f"{MARS_BASE}/{SLUG}",
        series_ids=list(SERIES.values()),
    )
    table = parse_iowa(sections)
    entry = {
        "series_id": "ams3511_iowa_*",
        "source_url": f"{MARS_BASE}/{SLUG}",
        "rows": len(table),
        "first": str(table["observation_date"].min().date()),
        "last": str(table["observation_date"].max().date()),
    }
    return table, entry
