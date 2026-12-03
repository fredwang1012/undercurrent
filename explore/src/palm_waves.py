"""Why the 4-week changes on weekly origins look like waves, and whether the waves are seasonal."""

import sys
import warnings

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from undercurrent.data.weekly import load_weekly  # noqa: E402

warnings.filterwarnings("ignore")
OUT = sys.argv[1]
rng = np.random.default_rng(3)
palm = load_weekly("palm_oil_usd")["value"].dropna()
lp = np.log(palm)
r = lp.diff().dropna()
y4 = (lp.shift(-4) - lp).dropna() * 100
y4 = y4.loc["2018-01-01":]

# random walk with palm's own weekly returns, shuffled (no seasonality, no momentum)
sim_lp = pd.Series(np.concatenate([[0], np.cumsum(rng.permutation(r.to_numpy()))]), index=lp.index)
s4 = ((sim_lp.shift(-4) - sim_lp).dropna() * 100).loc["2018-01-01":]

print(
    "lag-1 autocorrelation of 4-week changes on weekly origins: actual "
    f"{y4.autocorr(1):.2f}, shuffled random walk {s4.autocorr(1):.2f} (3/4 = 0.75 from overlap)"
)

# seasonal check: profile by week of year, one per year
df = pd.DataFrame(
    {"y": y4, "woy": y4.index.isocalendar().week.clip(upper=52).astype(int), "year": y4.index.year}
)
prof = df.pivot_table(index="woy", columns="year", values="y")
prof = prof[[c for c in prof.columns if prof[c].notna().sum() > 45]]
cc = prof.corr().to_numpy()
mean_pair = cc[np.triu_indices_from(cc, 1)].mean()
# same statistic for shuffled random walks
sims = []
for _ in range(300):
    sl = pd.Series(np.concatenate([[0], np.cumsum(rng.permutation(r.to_numpy()))]), index=lp.index)
    v = ((sl.shift(-4) - sl).dropna() * 100).loc["2018-01-01":]
    d = pd.DataFrame(
        {"y": v, "woy": v.index.isocalendar().week.clip(upper=52).astype(int), "year": v.index.year}
    ).pivot_table(index="woy", columns="year", values="y")
    d = d[prof.columns]
    c = d.corr().to_numpy()
    sims.append(c[np.triu_indices_from(c, 1)].mean())
sims = np.array(sims)
print(
    f"mean correlation between years' week-of-year profiles: actual {mean_pair:+.3f}; "
    f"random walk 95% range [{np.quantile(sims, 0.025):+.3f}, {np.quantile(sims, 0.975):+.3f}]; "
    f"share of random walks >= actual {np.mean(sims >= mean_pair):.2f}"
)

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
fig = plt.figure(figsize=(12, 8.4))
gs = fig.add_gridspec(2, 2, hspace=0.42, wspace=0.18)
for j, (title, s) in enumerate(
    (("Actual palm oil", y4), ("Random walk (palm's weekly returns, shuffled)", s4))
):
    a = fig.add_subplot(gs[0, j])
    a.scatter(s.index, s, s=7, color=INK if j == 0 else INK2)
    a.axhline(0, color=INK2, lw=0.8)
    a.set_title(
        f"{title}\n4-week change on every weekly origin (%)", loc="left", fontsize=10, color=INK
    )
    a.set_ylim(-52, 32)
a = fig.add_subplot(gs[1, :])
for c in prof.columns:
    a.plot(prof.index, prof[c], color=INK2, lw=0.8, alpha=0.45)
a.plot(prof.index, prof.mean(1), color=BLUE, lw=2.4, label="average over years")
a.axhline(0, color=INK2, lw=0.8)
a.set_xlabel("week of the year the 4-week window starts")
a.set_ylabel("4-week change (%)")
a.set_title(
    f"One grey line per year ({prof.columns[0]}-{prof.columns[-1]}): if there were a "
    f"seasonal pattern, the lines would move together\nmean correlation between years "
    f"{mean_pair:+.2f} (a random walk gives {np.quantile(sims, 0.025):+.2f} to "
    f"{np.quantile(sims, 0.975):+.2f})",
    loc="left",
    fontsize=10,
    color=INK,
)
a.legend(frameon=False, loc="lower left")
for ax in fig.axes:
    ax.grid(axis="y", color=GRID, lw=0.8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
fig.savefig(f"{OUT}/fig5_waves_vs_season.png", dpi=130, bbox_inches="tight")
