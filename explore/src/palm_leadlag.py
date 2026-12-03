"""Lead-lag and shared trend (cointegration) between palm oil, soybean oil and diesel.

1. Cross-correlation of weekly log returns, corr(palm_{t+k}, driver_t), k = -6..+6, by period.
   k > 0: the driver moves first (leads palm).
2. Engle-Granger: log palm on log soybean oil (and log diesel), 2008-2015; ADF t of the residual
   against the Engle-Granger 5% critical values (about -3.34 with 2 series, -3.74 with 3).
   Half-life of the residual (AR(1)).
3. The same with rolling windows, to see whether the long-run relation is stable.
"""

import sys
import warnings

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from undercurrent.data.weekly import load_weekly  # noqa: E402

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")
OUT = sys.argv[1]
palm = load_weekly("palm_oil_usd")["value"].dropna()
cal = palm.index
L = pd.DataFrame(
    {
        "palm": np.log(palm),
        "soy": np.log(load_weekly("soybean_oil", weeks=cal)["value"] * 22.0462),
        "diesel": np.log(load_weekly("ulsd_nyh_fred", weeks=cal)["value"] * 312.6),
    }
)
R = L.diff()
PER = {"2008-15": ("2008", "2015"), "2016-20": ("2016", "2020"), "2021-26": ("2021", "2026")}
KS = range(-6, 7)

print("=== 1. corr(palm return at t+k, driver return at t), weekly; k>0 = driver leads")
xc = {}
for d in ("soy", "diesel"):
    for p, (a, b) in PER.items():
        x = R.loc[a:b]
        xc[(d, p)] = [x.palm.shift(-k).corr(x[d]) for k in KS]
    t = pd.DataFrame({p: xc[(d, p)] for p in PER}, index=list(KS)).T
    print(f"--- {d}  (2 SE about +-0.10 for 2008-15, +-0.13 for the shorter periods)")
    print(t.round(2).to_string())
print(
    "palm own lag-1 autocorrelation by period:",
    {p: round(R.palm.loc[a:b].autocorr(1), 2) for p, (a, b) in PER.items()},
)


def adf_t(e, lags=2):
    de = e.diff()
    X = pd.concat([e.shift(1)] + [de.shift(i) for i in range(1, lags + 1)], axis=1)
    d = pd.concat([de, X], axis=1).dropna().to_numpy()
    y, Xm = d[:, 0], np.column_stack([np.ones(len(d)), d[:, 1:]])
    b, *_ = np.linalg.lstsq(Xm, y, rcond=None)
    res = y - Xm @ b
    s2 = res @ res / (len(y) - Xm.shape[1])
    return b[1] / np.sqrt(s2 * np.linalg.inv(Xm.T @ Xm)[1, 1])


print("\n=== 2. Shared long-run trend (Engle-Granger)")
for cols, crit in ((["soy"], -3.34), (["soy", "diesel"], -3.74)):
    for p, (a, b) in list(PER.items()) + [("2008-26", ("2008", "2026"))]:
        d = L.loc[a:b].dropna()
        X = np.column_stack([np.ones(len(d))] + [d[c] for c in cols])
        beta, *_ = np.linalg.lstsq(X, d.palm, rcond=None)
        e = pd.Series(d.palm.to_numpy() - X @ beta, index=d.index)
        rho = e.autocorr(1)
        hl = np.log(0.5) / np.log(rho) if 0 < rho < 1 else np.inf
        t = adf_t(e)
        print(
            f"  palm ~ {'+'.join(cols):11s} {p}: betas {np.round(beta[1:], 2)}, ADF t {t:6.2f} "
            f"(5% crit {crit}) -> {'cointegrated' if t < crit else 'not'}; spread half-life "
            f"{hl:5.1f} weeks"
        )

# figure: cross-correlations
BLUE, ORANGE, AQUA, INK, INK2, GRID, SURF = (
    "#2a78d6",
    "#eb6834",
    "#1baf7a",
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
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2), sharey=True)
cols = {"2008-15": BLUE, "2016-20": ORANGE, "2021-26": AQUA}
for ax, d, name in zip(axs, ("soy", "diesel"), ("Soybean oil", "Diesel"), strict=True):
    w = 0.26
    for i, p in enumerate(PER):
        ax.bar(np.array(list(KS)) + (i - 1) * w, xc[(d, p)], w * 0.9, color=cols[p], label=p)
    ax.axhspan(-0.1, 0.1, color=INK2, alpha=0.07, lw=0)
    ax.axhline(0, color=INK2, lw=0.8)
    ax.set_xticks(list(KS))
    ax.set_xlabel("k (weeks): left = palm moves first, right = driver moves first")
    ax.set_title(
        f"{name}: corr(palm return in week t+k, {name.lower()} return in week t)",
        loc="left",
        fontsize=10,
        color=INK,
    )
    ax.grid(axis="y", color=GRID, lw=0.8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
axs[0].legend(frameon=False)
axs[0].set_ylabel("correlation of weekly returns")
fig.tight_layout()
fig.savefig(f"{OUT}/fig7_leadlag.png", dpi=130)
