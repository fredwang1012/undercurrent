"""Requires a licensed data source; do not run as is.

MPOB monthly palm oil closing stocks (report 11, 'TOTAL PALM OIL') and crude palm oil
production (report 44, 'MALAYSIA' total), 2004 onward. Exploration only (MPOB terms: academic
use not yet confirmed; do not share). Release date: the same conservative rule as palm oil
exports (15th of the next month, or the next weekday), from palm_oil_exports.release.

Output: explore/data/mpob_stocks_production.parquet with columns month, stocks_t, production_t,
release_date.
"""

import re
import time
from datetime import date
from pathlib import Path

import pandas as pd
import requests

from undercurrent.data.mpob import table_rows
from undercurrent.data.palm_oil_exports.release import month_release_date

URL = "https://bepi.mpob.gov.my/stat/web_report1.php?val={year}{code}"
MON = {
    m: i
    for i, m in enumerate(
        ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], 1
    )
}
NUM = re.compile(r"^\d{1,3}(?:,\d{3})*$")
OUT = Path(__file__).resolve().parents[1] / "data" / "mpob_stocks_production.parquet"


def parse(rows, year, row_name):
    out, months = {}, []
    for r in rows:
        head = [c.strip().upper() for c in r[1:]]
        head = [h[:3] for h in head if h[:3] in MON and len(h) <= 4]  # skip "Jan - Jun Total"
        if r and r[0].upper() in ("PRODUCTS", "STATES") and head:
            months = [MON[h] for h in head]
            continue
        if r and r[0].strip().upper() == row_name and months:
            vals = r[1 : 1 + 2 * len(months)]
            for i, m in enumerate(months):
                if 2 * i + 1 < len(vals):
                    v = vals[2 * i + 1]  # current-year column
                    if NUM.match(v):
                        out[(year, m)] = float(v.replace(",", ""))
    return out


def main():
    s = requests.Session()
    s.headers["Referer"] = "https://bepi.mpob.gov.my/"
    data = {"stocks_t": {}, "production_t": {}}
    for year in range(2004, 2027):
        for code, key, row in (
            ("11", "stocks_t", "TOTAL PALM OIL"),
            ("44", "production_t", "MALAYSIA"),
        ):
            rows = table_rows(s.get(URL.format(year=year, code=code), timeout=90).text)
            got = parse(rows, year, row)
            data[key].update(got)
            print(year, key, len(got), flush=True)
            time.sleep(0.5)
    df = pd.DataFrame(data)
    df.index = pd.to_datetime([f"{y}-{m:02d}-01" for y, m in df.index])
    df = df.sort_index().rename_axis("month").reset_index()
    df["release_date"] = [
        pd.Timestamp(month_release_date(date(d.year, d.month, 1))) for d in df.month
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(OUT)
    print(df.tail(15).to_string())
    print(df.describe().to_string())


if __name__ == "__main__":
    main()
