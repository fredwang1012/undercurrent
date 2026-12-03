"""Are palm forecast errors even over time, and do models win or lose in turbulent weeks?

Post hoc (the test period has been seen in palm_models.py). Reads results/palm_models/scores.parquet.
"""

import sys
import warnings

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")
OUT = sys.argv[1]
s = pd.read_parquet(RESULTS_DIR / "palm_models" / "scores.parquet")
palm = load_weekly("palm_oil_usd")["value"].dropna()
r = np.log(palm).diff()
sig = np.sqrt((r**2).ewm(halflife=26, min_periods=26).mean())
# Volatility regime known at the origin: today's EWMA vol vs its own past 3 years
vol_rank = sig.rolling(156, min_periods=104).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)

m0 = s[s.model == "m0_random_walk"].copy()
print("=== 1. How concentrated are the random walk's errors? (all scored origins, 2018-2026)")
for h in (1, 4, 13):
    c = m0[m0.horizon == h].sort_values("crps", ascending=False).crps.to_numpy()
    tot = c.sum()
    print(
        f"  h={h:2d}: worst 5% of weeks = {c[: len(c) // 20].sum() / tot:.0%} of total CRPS, "
        f"worst 10% = {c[: len(c) // 10].sum() / tot:.0%}, worst 25% = "
        f"{c[: len(c) // 4].sum() / tot:.0%} (even would be 5/10/25%)"
    )

print("\n=== 2. Mean CRPS of the random walk by year, h=4 (x100)")
m4 = m0[m0.horizon == 4]
print((m4.groupby(m4.origin.dt.year).crps.mean() * 100).round(2).to_string())

print("\n=== 3. Worst 20 origins at h=1 (next-week move)")
w = m0[m0.horizon == 1].nlargest(20, "crps")[["origin", "y_true", "crps"]]
w["move_%"] = 100 * w.y_true
print(w.sort_values("origin")[["origin", "move_%"]].round(1).to_string(index=False))

print("\n=== 4. Gain over M0 by volatility regime known at the origin (test period)")
s = s.merge(vol_rank.rename("vol_rank"), left_on="origin", right_index=True, how="left")
s["regime"] = pd.cut(s.vol_rank, [-0.01, 1 / 3, 2 / 3, 1.01], labels=["calm", "mid", "high"])
rows = []
for per in ("validation", "test"):
    for h in (1, 2, 4):
        g = s[(s.horizon == h) & (s.period == per)]
        b = g[g.model == "m0_random_walk"].set_index("origin")
        for m in ("m1_chronos2", "c2_soy", "mom_half", "rwv", "avg_c2soy_momsoyhalf"):
            gm = g[g.model == m].set_index("origin").reindex(b.index)
            for reg in ("calm", "mid", "high"):
                k = b.regime == reg
                d = ((b.crps[k] - gm.crps[k]) / b.crps[k].mean()).to_numpy()
                lo, hi = (
                    block_bootstrap_ci(d, block=max(13, 2 * h)) if len(d) > 30 else (np.nan,) * 2
                )
                rows.append(
                    (per, h, m, reg, len(d), 100 * d.mean(), 100 * lo, 100 * hi, b.cov90[k].mean())
                )
t = pd.DataFrame(
    rows, columns=["period", "h", "model", "regime", "n", "gain", "lo", "hi", "m0_cov90"]
)
t["cell"] = t.apply(lambda x: f"{x.gain:+.1f} [{x.lo:+.1f},{x.hi:+.1f}]", axis=1)
pd.set_option("display.width", 220)
for per in ("validation", "test"):
    print(f"--- {per}")
    print(
        t[t.period == per]
        .pivot_table(index=["h", "model"], columns="regime", values="cell", aggfunc="first")
        .to_string()
    )
print(
    "\nn per regime (test, h=4):",
    t[(t.period == "test") & (t.h == 4) & (t.model == "rwv")].set_index("regime").n.to_dict(),
)
print(
    "M0 90% coverage by regime (test, h=4):",
    t[(t.period == "test") & (t.h == 4) & (t.model == "rwv")]
    .set_index("regime")
    .m0_cov90.round(2)
    .to_dict(),
)

# ---- figure
BLUE, ORANGE, INK, INK2, GRID = "#2a78d6", "#eb6834", "#0b0b0b", "#52514e", "#e6e5e1"
plt.rcParams.update(
    {
        "font.size": 10,
        "axes.edgecolor": GRID,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "axes.labelcolor": INK2,
        "figure.facecolor": "#fcfcfb",
        "axes.facecolor": "#fcfcfb",
    }
)
fig, ax = plt.subplots(2, 1, figsize=(11, 6.2), sharex=True, height_ratios=[1, 1.1])
p = palm.loc["2017-06":]
ax[0].plot(p.index, p, color=INK2, lw=1.4)
ax[0].set_ylabel("USD / tonne")
ax[0].set_title("Palm oil price", loc="left", fontsize=10, color=INK)
events = [
    ("2020-03-06", "2020-05-29", "COVID crash"),
    ("2022-02-25", "2022-03-25", "Ukraine war"),
    ("2022-04-22", "2022-07-29", "Indonesia export ban\nand reversal"),
]
for a in ax:
    for st, en, lab in events:
        a.axvspan(pd.Timestamp(st), pd.Timestamp(en), color=ORANGE, alpha=0.12, lw=0)
for (st, en, lab), (dx, y) in zip(events, [(15, 0.97), (-15, 0.97), (15, 0.97)], strict=True):
    ax[0].text(
        pd.Timestamp(en) + pd.Timedelta(days=dx)
        if dx > 0
        else pd.Timestamp(st) + pd.Timedelta(days=dx),
        p.max() * y,
        lab,
        fontsize=8,
        color=INK2,
        va="top",
        ha="left" if dx > 0 else "right",
    )
ax[0].axvline(pd.Timestamp("2021-01-01"), color=INK2, lw=0.8, ls="--")
ax[0].text(pd.Timestamp("2021-01-15"), p.min(), "test period starts", fontsize=8, color=INK2)
g = m0[m0.horizon == 4].set_index("origin").crps.sort_index()
ax[1].bar(g.index, 100 * g, width=6, color=BLUE)
ax[1].set_ylabel("CRPS x100")
ax[1].set_title(
    "Random walk's error on each weekly 4-week-ahead forecast", loc="left", fontsize=10, color=INK
)
for a in ax:
    a.grid(axis="y", color=GRID, lw=0.8)
    for sp in ("top", "right"):
        a.spines[sp].set_visible(False)
fig.tight_layout()
fig.savefig(f"{OUT}/fig3_palm_errors_over_time.png", dpi=140)
print("figure saved")
