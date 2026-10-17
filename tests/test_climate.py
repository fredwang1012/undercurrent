import numpy as np
import pandas as pd

from undercurrent.data.nino34 import fetch_nino34
from undercurrent.data.rain_palm import fetch_rain_palm
from undercurrent.drivers import panel


def test_nino34_parser_reads_glued_negative_numbers():
    text = (
        " Weekly SST data starts week centered on 2Sept1981\n"
        " Week          SST SSTA     SST SSTA     SST SSTA     SST SSTA\n"
        " 02SEP1981     20.6-0.1     24.8-0.1     26.5-0.2     28.3-0.3\n"
        " 07OCT2026     26.1 5.2     29.0 4.1     30.0 3.3     29.9 1.3\n"
    )
    out = fetch_nino34.parse(text)
    assert list(out["value"]) == [-0.2, 3.3]
    assert (out["release_date"] - out["observation_date"]).dt.days.eq(7).all()


def test_rain_weekly_keeps_complete_weeks_only():
    days = pd.date_range("2024-01-06", "2024-01-20")  # Sat 6th .. Sat 20th
    daily = pd.DataFrame({"a": np.arange(len(days), dtype=float), "b": 1.0}, index=days)
    out = fetch_rain_palm.weekly(daily)
    assert list(out["observation_date"]) == list(pd.to_datetime(["2024-01-12", "2024-01-19"]))
    assert out["value"].iloc[0] == np.mean((np.arange(7) + 1) / 2)
    assert (out["release_date"] > out["observation_date"]).all()


def test_lagged_covariate_is_shifted_and_causal():
    weeks = pd.date_range("2020-01-03", periods=60, freq="W-FRI")
    table = pd.DataFrame(
        {
            "series_id": "nino34",
            "observation_date": weeks - pd.Timedelta(days=2),
            "value": np.arange(60, dtype=float),
            "release_date": weeks,
        }
    )
    palm = table.assign(series_id="palm_oil", value=100.0)
    tables = {"palm_oil": palm, "nino34": table}
    _, cov, releases = panel.weekly_inputs(tables, ["nino34", "nino34_lag26"], weeks[-1])
    assert cov["nino34_lag26"].iloc[30] == cov["nino34"].iloc[4]
    for col in releases.columns:
        known = releases[col].notna()
        assert (releases.loc[known, col] <= releases.index[known]).all()
