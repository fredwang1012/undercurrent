"""Diagnostics for palm_models (post hoc): out-of-sample R^2 of each centre, by period and year."""

import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, "explore/src")
warnings.filterwarnings("ignore")
import palm_models as pm  # noqa: E402

allf = pm.build()
allf["year"] = allf.origin.dt.year
allf["med"] = allf["q0.5"]
ms = ["m1_chronos2", "c2_soy", "mom", "momsoy", "avg_c2soy_momsoyhalf"]
rows = []
for h in (1, 2, 4):
    for m in ms:
        g = allf[(allf.model == m) & (allf.horizon == h)]
        for lab, gg in [
            ("validation", g[g.period == "validation"]),
            ("test", g[g.period == "test"]),
        ] + [(str(y), gy) for y, gy in g[g.period == "test"].groupby("year")]:
            r2 = 1 - ((gg.y_true - gg.med) ** 2).sum() / (gg.y_true**2).sum()
            hit = (np.sign(gg.med) == np.sign(gg.y_true)).mean()
            rows.append((h, m, lab, 100 * r2, hit, len(gg)))
t = pd.DataFrame(rows, columns=["h", "model", "period", "oosR2_%", "hit", "n"])
pd.set_option("display.width", 220)
print(t.pivot_table(index=["h", "model"], columns="period", values="oosR2_%").round(1).to_string())
print()
print(
    t[t.period.isin(["validation", "test"])]
    .pivot_table(index=["h", "model"], columns="period", values="hit")
    .round(3)
    .to_string()
)
# CRPS gain over M0 by year, h=4, for the best-looking combination and c2_soy
for m in ("avg_c2soy_momsoyhalf", "c2_soy", "mom_half"):
    g = allf[allf.horizon.isin([1, 4]) & allf.model.isin([m, "m0_random_walk"])]
    p = g.pivot_table(index=["horizon", "year"], columns="model", values="crps", aggfunc="mean")
    print(m, "gain over M0 by year (%):")
    print((100 * (1 - p[m] / p["m0_random_walk"])).unstack(0).round(1).T.to_string())
