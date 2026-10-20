"""Download USDA Iowa crude soybean oil prices into ``data/raw/soyoil_iowa/``.

Soybean oil is a close substitute for palm oil, so it is tried as a palm driver. Two USDA AMS
reports cover Iowa crude soybean oil (cents/lb, offer range; we keep the midpoint):

- ``NW_GR116`` Iowa Soybean Processor Report, weekly TXT from the ESMIS archive, 2018-11-27 to
  2022-02-01. The release date is the ESMIS release date. Saved as ``<date>_nwgr116.json``
  (``[{"release_date", "url", "text"}, ...]``) so the release dates survive.
- ``AMS_3511`` National Grain and Oilseed Processor Feedstuff report from the MARS API, 2022-02-11
  onward (MARS does not serve ``NW_GR116``). Needs ``MARS_API_KEY`` in the repo-root ``.env``
  (HTTP Basic, key as the username, empty password). Saved as ``<date>_ams3511.json``.

``prepare_soyoil_iowa.py`` joins the two into one series. The seam at 2022-02-07 (a different
report family) is small at the one place it can be measured: soybean oil moved 0.5%.

Usage
-----
::

    python -m undercurrent.data.soyoil_iowa.fetch_soyoil_iowa
"""

from __future__ import annotations

import json
import os
import re

import pandas as pd
from bs4 import BeautifulSoup
from dotenv import load_dotenv

from undercurrent.data import common
from undercurrent.paths import REPO_ROOT

SERIES_ID = "soyoil_iowa"
ESMIS_URL = "https://esmis.nal.usda.gov/publication/iowa-soybean-processor-report"
ESMIS_ROOT = "https://esmis.nal.usda.gov"
MARS_URL = "https://marsapi.ams.usda.gov/services/v1.2/reports/3511"

_OIL = re.compile(r"^Crude Soybean Oil\s+(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)", re.M)


def parse_listing(html: str) -> list[tuple[str, str]]:
    """Return ``(release_date, file_path)`` pairs from one ESMIS listing page."""
    soup = BeautifulSoup(html, "html.parser")
    pairs = []
    for row in soup.select("tbody tr"):
        time_tag = row.find("time")
        link = row.find("a", href=re.compile(r"NW_GR116\.TXT$", re.I))
        if time_tag and link:
            pairs.append((time_tag["datetime"][:10], link["href"]))
    return pairs


def fetch_esmis(max_pages: int = 30) -> list[dict]:
    """Walk the ESMIS listing and download every TXT once."""
    pairs: dict[str, str] = {}
    for page in range(max_pages):
        response = common.get_with_retry(ESMIS_URL, params={"page": page})
        response.raise_for_status()
        found = parse_listing(response.text)
        if not found:
            break
        for date, path in found:
            pairs.setdefault(path, date)
    if not pairs:
        raise RuntimeError(f"no NW_GR116 releases found at {ESMIS_URL}; page layout changed?")
    releases = []
    for path, date in sorted(pairs.items(), key=lambda kv: kv[1]):
        response = common.get_with_retry(ESMIS_ROOT + path)
        response.raise_for_status()
        releases.append({"release_date": date, "url": ESMIS_ROOT + path, "text": response.text})
    return releases


def parse_esmis(releases: list[dict], series_id: str = SERIES_ID) -> pd.DataFrame:
    """Oil midpoints from saved ``NW_GR116`` releases; observation = release date."""
    rows = []
    for release in releases:
        match = _OIL.search(release["text"])
        if match:
            value = (float(match.group(1)) + float(match.group(2))) / 2
            date = pd.Timestamp(release["release_date"])
            rows.append((series_id, date, value, date))
    return pd.DataFrame(rows, columns=["series_id", "observation_date", "value", "release_date"])


def mars_key() -> str:
    """Return the MARS key from the environment or ``.env``."""
    load_dotenv(REPO_ROOT / ".env", override=False)
    key = os.environ.get("MARS_API_KEY", "")
    if not key or key.startswith("your_"):
        raise RuntimeError("MARS_API_KEY is not set in .env (see .env.example)")
    return key


def fetch_mars() -> bytes:
    """Download every section of the ``AMS_3511`` report for all dates."""
    response = common.get_with_retry(
        MARS_URL,
        params={"q": "report_begin_date=01/01/2000:12/31/2100", "allSections": "true"},
        auth=(mars_key(), ""),
        timeout=300,
    )
    if response.status_code != 200:
        raise RuntimeError(f"MARS AMS_3511 returned HTTP {response.status_code}")
    return response.content


def parse_mars(sections: list[dict], series_id: str = SERIES_ID) -> pd.DataFrame:
    """Weekly Iowa crude soybean oil midpoint from the ``Report Detail`` section.

    The week is the report's end date (usually a Friday); the release date is the report's
    publication date, never earlier than the week it describes.
    """
    detail = next(s for s in sections if s["reportSection"] == "Report Detail")
    df = pd.DataFrame(detail["results"])
    df = df[(df["trade Loc"] == "Iowa") & (df["commodity"] == "Soybean Oil")].copy()
    df["mid"] = (df["price_min"].astype(float) + df["price_max"].astype(float)) / 2
    df["obs"] = pd.to_datetime(df["report_end_date"], format="%m/%d/%Y")
    df["rel"] = pd.to_datetime(df["published_date"], format="%m/%d/%Y %H:%M:%S").dt.normalize()
    week = df.groupby("obs", as_index=False).agg(value=("mid", "mean"), rel=("rel", "max"))
    week["release_date"] = week[["rel", "obs"]].max(axis=1)
    out = week.rename(columns={"obs": "observation_date"})
    out.insert(0, "series_id", series_id)
    return out[["series_id", "observation_date", "value", "release_date"]]


def main() -> None:
    """Download both reports and save them as dated snapshots."""
    releases = fetch_esmis()
    path = common.snapshot(
        SERIES_ID,
        json.dumps(releases).encode("utf-8"),
        "json",
        tag="nwgr116",
        source_url=ESMIS_URL,
        series_ids=[SERIES_ID],
    )
    print(f"Wrote {path} ({len(releases)} releases)")
    path = common.snapshot(
        SERIES_ID, fetch_mars(), "json", tag="ams3511", source_url=MARS_URL, series_ids=[SERIES_ID]
    )
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
