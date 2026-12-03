"""Predicted vs actual 4-week palm oil price change: Chronos-2 (soybean oil + POGO), and the
regime switch (that model in calm weeks, random walk otherwise). Price changes, not prices."""

import sys
import warnings

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

warnings.filterwarnings("ignore")
OUT, H = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 4
QC = [f"q{x:g}" for x in np.round(np.arange(0.01, 1.0, 0.01), 2)]


def load(run, model):
    f = pd.read_parquet(RESULTS_DIR / run / "forecasts.parquet")
    f = f[f.scored & (f.model == model) & (f.horizon == H)]
    return f.set_index("origin").sort_index()[["y_true"] + QC] * 100


c2 = load("palm_c2drivers", "c2_soy_pogo")
m0 = load("palm_ref1", "m0_random_walk").reindex(c2.index)
palm = load_weekly("palm_oil_usd")["value"].dropna()
r = np.log(palm).diff()
sig = np.sqrt((r**2).ewm(halflife=26, min_periods=26).mean())
vr = sig.rolling(156, min_periods=104).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
calm = (vr.reindex(c2.index) < 1 / 3).to_numpy()
sw = m0.copy()
sw.loc[calm, QC] = c2.loc[calm, QC].to_numpy()

BLUE, ORANGE, INK, INK2, GRID, SURF = (
    "#2a78d6",
    "#eb6834",
    "#0b0b0b",
    "#52514e",
    "#e6e5e1",
    "#fcfcfb",
)
plt.rcParams.update(
    {
        "font.size": 10,
        "axes.edgecolor": GRID,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "axes.labelcolor": INK2,
        "figure.facecolor": SURF,
        "axes.facecolor": SURF,
    }
)
fig = plt.figure(figsize=(12, 8.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1], hspace=0.38, wspace=0.22)
ax = fig.add_subplot(gs[0, :])
x = sw.index
# shade calm weeks (where the switch uses Chronos-2)
runs = pd.Series(calm, index=x)
start = None
for t, v in runs.items():
    if v and start is None:
        start = t
    if not v and start is not None:
        ax.axvspan(start, t, color=BLUE, alpha=0.07, lw=0)
        start = None
if start is not None:
    ax.axvspan(start, x[-1], color=BLUE, alpha=0.07, lw=0)
ax.fill_between(x, sw["q0.05"], sw["q0.95"], color=BLUE, alpha=0.18, lw=0, label="90% range")
ax.plot(x, sw["q0.5"], color=BLUE, lw=2, label="predicted (median)")
ax.scatter(x, sw.y_true, s=9, color=INK, zorder=3, label="actual")
ax.axhline(0, color=INK2, lw=0.8)
ax.axvline(pd.Timestamp("2021-01-01"), color=INK2, lw=0.8, ls="--")
ax.text(pd.Timestamp("2021-01-20"), ax.get_ylim()[1] * 0.92, "test period", color=INK2, fontsize=9)
ax.text(pd.Timestamp("2018-01-20"), ax.get_ylim()[1] * 0.92, "validation", color=INK2, fontsize=9)
ax.set_ylabel(f"{H}-week price change (%)")
ax.set_title(
    f"Regime switch, {H} weeks ahead: Chronos-2 (soybean oil + POGO) in calm weeks "
    "(shaded), random walk otherwise",
    loc="left",
    fontsize=10.5,
    color=INK,
)
ax.legend(frameon=False, loc="lower left", ncol=3)

test = c2.index >= "2021-01-01"
for j, (name, df) in enumerate(
    (("Chronos-2 (soybean oil + POGO), all weeks", c2), ("Same model, calm weeks only", c2[calm]))
):
    a = fig.add_subplot(gs[1, j])
    d = df[df.index >= "2021-01-01"]
    a.scatter(d["q0.5"], d.y_true, s=12, color=BLUE, alpha=0.7)
    lim = max(abs(d.y_true).max(), abs(d["q0.5"]).max()) * 1.05
    a.plot([-lim, lim], [-lim, lim], color=INK2, lw=0.8, ls="--")
    a.axhline(0, color=GRID, lw=0.8)
    a.axvline(0, color=GRID, lw=0.8)
    xl = abs(d["q0.5"]).max() * 1.3
    a.set_xlim(-xl, xl)
    a.set_ylim(-lim, lim)
    corr = np.corrcoef(d["q0.5"], d.y_true)[0, 1]
    hit = (np.sign(d["q0.5"]) == np.sign(d.y_true)).mean()
    a.set_title(
        f"{name}, test\ncorrelation {corr:+.2f}, direction right {hit:.0%} (n = {len(d)})",
        loc="left",
        fontsize=10,
        color=INK,
    )
    a.set_xlabel("predicted median (%)")
    a.set_ylabel("actual (%)")
    for sp in ("top", "right"):
        a.spines[sp].set_visible(False)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
ax.grid(axis="y", color=GRID, lw=0.8)
fig.savefig(f"{OUT}/fig4_pred_vs_actual_h{H}.png", dpi=130, bbox_inches="tight")
d = c2[test]
print(
    f"test, all weeks: corr {np.corrcoef(d['q0.5'], d.y_true)[0, 1]:+.3f}, "
    f"median |pred| {d['q0.5'].abs().median():.2f}%, median |actual| {d.y_true.abs().median():.2f}%"
)
