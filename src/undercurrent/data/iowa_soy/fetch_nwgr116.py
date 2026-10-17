"""USDA AMS ``NW_GR116`` Iowa Soybean Processor Report from the ESMIS archive.

Weekly TXT releases (2018-11-27 to 2022-02-01) with Iowa processor quotes as of 2:30 p.m.:
crude soybean oil (cents/lb, offer range), 46.5% soybean meal rail and truck ($/short ton)
and soybeans ($/bu, bid range). We store range midpoints, as for the oil target.
``release_date`` is the ESMIS release date. ``source_report`` marks the report family so
the 2022-02-07 merger into ``AMS_3511`` can be flagged as a series break.

The raw snapshot is JSON ``[{"release_date", "url", "text"}, ...]`` so the ESMIS release
dates survive; ``fetch_iowa_soy.py`` writes it and ``prepare_iowa_soy.py`` parses it.
"""

from __future__ import annotations

import re

import pandas as pd
from bs4 import BeautifulSoup

from undercurrent.data import common

LISTING_URL = "https://esmis.nal.usda.gov/publication/iowa-soybean-processor-report"
ESMIS_ROOT = "https://esmis.nal.usda.gov"

_RANGE = r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)"
FIELDS = {
    "soyoil_iowa_nwgr116": re.compile(r"^Crude Soybean Oil\s+" + _RANGE, re.M),
    "soymeal_rail_iowa_nwgr116": re.compile(r"^46\.5% Soybean Meal R\s*" + _RANGE, re.M),
    "soymeal_truck_iowa_nwgr116": re.compile(r"^46\.5% Soybean Meal T\s*" + _RANGE, re.M),
    "soybeans_iowa_nwgr116": re.compile(r"^Soybeans\s+" + _RANGE, re.M),
}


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


def parse_report(text: str) -> dict[str, float]:
    """Return midpoints for each field found in one TXT report."""
    out = {}
    for series_id, pattern in FIELDS.items():
        match = pattern.search(text)
        if match:
            low, high = float(match.group(1)), float(match.group(2))
            out[series_id] = (low + high) / 2
    return out


def fetch_releases(max_pages: int = 30) -> list[dict]:
    """Walk the listing and download every TXT once; return ``release_date``, ``url``, ``text``."""
    pairs: dict[str, str] = {}
    for page in range(max_pages):
        response = common.get_with_retry(LISTING_URL, params={"page": page})
        found = parse_listing(response.text)
        if not found:
            break
        for date, path in found:
            pairs.setdefault(path, date)
    releases = []
    for path, date in sorted(pairs.items(), key=lambda kv: kv[1]):
        text = common.get_with_retry(ESMIS_ROOT + path).text
        releases.append({"release_date": date, "url": ESMIS_ROOT + path, "text": text})
    return releases


def parse_releases(releases: list[dict]) -> tuple[pd.DataFrame, list[str]]:
    """Long table from saved releases, and the release dates where no field parsed."""
    rows, unparsed = [], []
    for release in releases:
        date = release["release_date"]
        values = parse_report(release["text"])
        if not values:
            unparsed.append(date)
        for series_id, value in values.items():
            rows.append(
                {
                    "series_id": series_id,
                    "observation_date": date,
                    "value": value,
                    "release_date": date,
                    "release_rule": "esmis_release_date",
                    "source_report": "NW_GR116",
                }
            )
    return pd.DataFrame(rows), unparsed
