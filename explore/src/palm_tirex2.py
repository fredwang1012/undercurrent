"""TiRex-2 (NX-AI, xLSTM, zero-shot) on palm oil, weekly origins. Fixed 2026-11-26 before any
TiRex-2 forecast was scored.

Model: NX-AI/TiRex-2, revision 352636173653592b6dceb3fbeee9224ca97952a9, package tirex-2 0.5.0,
installed only into explore/.packages:
    pip install --no-deps --target explore/.packages tirex-2==0.5.0 narwhals==2.29.0
CUDA with native kernels (TORCHDYNAMO_DISABLE=1: torch.compile needs a C compiler, absent on
the machine used; CPU gives identical output). Checkpoint defaults (tta_diff from config.json).
Usage: python explore/src/palm_tirex2.py, then python explore/src/palm_tirex2_score.py
  tx2       weekly palm USD prices known at the origin, full history, as M1 feeds Chronos-2
  tx2_soy   + soybean oil weekly log price as a past covariate, as M2 (c2_soy) feeds Chronos-2;
            context starts at soybean oil's first non-missing week
Output: 9 deciles of the price at step h -> log return log(q) - log(P_t). The 99-level grid:
linear between deciles; below 0.1 / above 0.9 a normal tail per side with sigma =
(q50 - q10) / z(0.9) and (q90 - q50) / z(0.9). Also scored on the 9 deciles alone (no tails) for
every model, so the tail rule cannot decide the comparison.
Readings (test 2021-2026, h = 1, 2, 4, rule as before: some 95% interval above zero, none below):
  R1 tx2 vs M1 Chronos-2 (both univariate)
  R2 clean version with tx2_soy in place of c2_soy vs the clean version
"""

import os

os.environ["TORCHDYNAMO_DISABLE"] = "1"
import sys  # noqa: E402

sys.path[:0] = ["explore/.packages", "explore/src"]
import warnings  # noqa: E402
from statistics import NormalDist  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import torch  # noqa: E402
from tirex2 import TimeseriesType, load_model  # noqa: E402

warnings.filterwarnings("ignore")
from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

LEVELS = np.round(np.arange(0.01, 1.0, 0.01), 2)
QC = [f"q{x:g}" for x in LEVELS]
HS = [1, 2, 4, 8, 13]
DEC = np.round(np.arange(0.1, 0.91, 0.1), 1)
Z = np.array([NormalDist().inv_cdf(float(u)) for u in LEVELS])
Z9 = NormalDist().inv_cdf(0.9)
OUT = RESULTS_DIR / "palm_tirex2"


def to_grid(d):
    """d: (n, 9) decile log returns -> (n, 99)."""
    d = np.maximum.accumulate(d, axis=1)
    out = np.empty((len(d), len(LEVELS)))
    mid = (LEVELS >= 0.1) & (LEVELS <= 0.9)
    for i in range(len(d)):
        out[i, mid] = np.interp(LEVELS[mid], DEC, d[i])
    s_lo = np.maximum((d[:, 4] - d[:, 0]) / Z9, 1e-9)
    s_hi = np.maximum((d[:, 8] - d[:, 4]) / Z9, 1e-9)
    lo, hi = LEVELS < 0.1, LEVELS > 0.9
    out[:, lo] = d[:, [4]] + s_lo[:, None] * Z[lo]
    out[:, hi] = d[:, [4]] + s_hi[:, None] * Z[hi]
    return np.maximum.accumulate(out, axis=1)


def main():
    palm = load_weekly("palm_oil_usd")["value"]
    cal = palm.index
    soy = np.log(load_weekly("soybean_oil", weeks=cal)["value"])
    s0 = soy.first_valid_index()
    ref = pd.read_parquet(RESULTS_DIR / "palm_ref1" / "forecasts.parquet")
    ref = ref[(ref.series_id == "palm_oil_usd") & (ref.model == "m0_random_walk")]
    origins = sorted(ref.origin.unique())
    model = load_model(
        "NX-AI/TiRex-2",
        device="cuda",
        hf_kwargs={"revision": "352636173653592b6dceb3fbeee9224ca97952a9"},
    )
    rows = []
    for name in ("tx2", "tx2_soy"):
        series, last = [], []
        for o in origins:
            p = palm.loc[:o]
            if name == "tx2":
                ts = TimeseriesType(
                    target=torch.tensor(p.to_numpy(), dtype=torch.float32)[None],
                    past_covariates=None,
                    future_covariates=None,
                )
            else:
                p = p.loc[s0:]
                c = soy.loc[s0:o].ffill().to_numpy()
                ts = TimeseriesType(
                    target=torch.tensor(p.to_numpy(), dtype=torch.float32)[None],
                    past_covariates=torch.tensor(c, dtype=torch.float32)[None],
                    future_covariates=None,
                )
            series.append(ts)
            last.append(np.log(p.iloc[-1]))
        fc = model.forecast(series, prediction_length=13, output_type="numpy", batch_size=64)
        last = np.array(last)
        for h in HS:
            dec = np.stack([f[0, :, h - 1] for f in fc]).astype(np.float64)
            dec = np.log(np.clip(dec, 1e-9, None)) - last[:, None]
            q = to_grid(dec)
            for o, qq, dd in zip(origins, q, dec, strict=True):
                rows.append((name, o, h, *qq, *dd))
        print(name, "done", flush=True)
    t = pd.DataFrame(rows, columns=["model", "origin", "horizon"] + QC + [f"d{x:g}" for x in DEC])
    OUT.mkdir(parents=True, exist_ok=True)
    t.to_parquet(OUT / "forecasts.parquet", index=False)
    print("rows", len(t))


if __name__ == "__main__":
    main()
