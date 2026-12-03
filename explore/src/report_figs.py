"""Numbers and figures for the MScAC process report (palm oil). Figures show price changes only.
Final-model choice among three futures variants is post hoc (best mean gain at h = 1, 2, 4 over
2018-2026) and is labelled so in the report."""

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, "explore/src")
warnings.filterwarnings("ignore")
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import palm_frontier as pf  # noqa: E402
import palm_futures as pfu  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles, pit  # noqa: E402
from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.paths import RESULTS_DIR as R  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
QC, LEVELS, HS, cal, lp = pf.QC, pf.LEVELS, pf.HS, pf.cal, pf.lp
FIG = Path(sys.argv[1])
FIG.mkdir(parents=True, exist_ok=True)
FUT = Path(sys.argv[2]) / "palm_oil_fut.parquet"
BLUE, ORANGE, AQUA, GREY, INK, INK2 = (
    "#2a78d6",
    "#eb6834",
    "#1baf7a",
    "#9a9993",
    "#0b0b0b",
    "#52514e",
)
plt.rcParams.update(
    {
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": INK2,
        "axes.labelcolor": INK,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "axes.grid": True,
        "grid.color": "#e6e5e0",
        "grid.linewidth": 0.6,
        "legend.frameon": False,
        "figure.dpi": 150,
    }
)
SHOCKS = [
    ("2008-07-01", "2009-03-31", "GFC"),
    ("2020-02-15", "2020-06-30", "COVID"),
    ("2022-02-20", "2022-09-30", "Ukraine war,\nIndonesia export ban"),
]


def save(fig, name):
    fig.savefig(FIG / name, bbox_inches="tight")
    plt.close(fig)


# ============================================================== forecasts and scores
st = pd.read_parquet(R / "palm_stats" / "forecasts.parquet")
yt = st[st.model == "m0_random_walk"][["origin", "horizon", "y_true", "scored"]]
c2 = pd.read_parquet(R / "palm_c2soy1" / "forecasts.parquet")
c2 = c2[c2.model == "c2_soy"]
c2f = pd.read_parquet(R / "palm_futures" / "c2_soyfut_real.parquet").merge(
    yt, on=["origin", "horizon"]
)
bps = pd.concat([pd.read_parquet(p) for p in (R / "palm_strict").glob("m4p_bps_h*.parquet")])
allq = pd.concat([st, c2, c2f, bps])
allq = allq[allq.scored]
Ff = pfu.features(FUT, 0)
NAMES = {
    "m1_chronos2": "Chronos-2 (M1)",
    "c2_soy": "Chronos-2 + soy oil (M2)",
    "m4p_bps": "BPS of M1 and regression (M4)",
    "G": "GARCH volatility only",
    "M3": "Constrained regression, soy (M3)",
    "clean": "Equal average (clean)",
    "M3f": "Constrained regression + futures",
    "clean_ff": "Equal average + futures",
    "eq2": "Regression+futures & Chronos-2+futures",
}
rows, Qkeep = [], {}
for h in HS:
    g = {
        m: allq[(allq.model == m) & (allq.horizon == h)].set_index("origin").sort_index()
        for m in ["m0_random_walk", "m1_chronos2", "c2_soy", "c2_soyfut", "garch_d", "m4p_bps"]
    }
    idx = g["m0_random_walk"].index
    y = g["m0_random_walk"].y_true.to_numpy()
    Q = {m: np.maximum.accumulate(g[m].reindex(idx)[QC].to_numpy(), axis=1) for m in g}
    G = Q.pop("garch_d")
    Q["G"] = G - G[:, [49]]
    pf.COLS = {k: pfu.BASE_COLS for k in HS}
    Q["M3"] = Q["G"] + np.array([pf.ct_centre(o, h) for o in idx])[:, None]
    Q["clean"] = (Q["G"] + Q["M3"] + Q["c2_soy"]) / 3
    Q["M3f"] = Q["G"] + np.array([pfu.ct_centre(o, h, Ff)[0] for o in idx])[:, None]
    Q["clean_ff"] = (Q["G"] + Q["M3f"] + Q["c2_soyfut"]) / 3
    Q["eq2"] = (Q["M3f"] + Q["c2_soyfut"]) / 2
    Qkeep[h] = (idx, y, Q)
    for m, q in Q.items():
        p = pit(q, LEVELS, y)
        rows.append(
            pd.DataFrame(
                {
                    "model": m,
                    "origin": idx,
                    "horizon": h,
                    "crps": crps_from_quantiles(q, LEVELS, y),
                    "cov90": (p >= 0.05) & (p <= 0.95),
                }
            )
        )
S = pd.concat(rows)


def gain(m, h, a, b, base="m0_random_walk"):
    s = S[(S.horizon == h) & (S.origin >= a) & (S.origin <= b)]
    x = s[s.model == base].set_index("origin").crps.sort_index()
    yy = s[s.model == m].set_index("origin").crps.reindex(x.index)
    d = ((x - yy) / x.mean()).to_numpy()
    lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
    return 100 * d.mean(), 100 * lo, 100 * hi


P = {
    "all": ("2017-12-01", "2026-12-31"),
    "test": ("2021-01-01", "2026-12-31"),
    "val": ("2017-12-01", "2020-12-31"),
}
cands = {
    m: np.mean([gain(m, h, *P["all"])[0] for h in (1, 2, 4)]) for m in ["M3f", "clean_ff", "eq2"]
}
FINAL = max(cands, key=cands.get)
print(
    "final-model candidates, mean gain h=1,2,4, 2018-2026:",
    {k: round(v, 2) for k, v in cands.items()},
    "-> FINAL =",
    FINAL,
)
LADDER = ["m1_chronos2", "c2_soy", "m4p_bps", "G", "M3", "clean", "M3f", "clean_ff", "eq2"]
pd.set_option("display.width", 250)
for lab, (a, b) in P.items():
    t = pd.DataFrame(
        {
            NAMES[m]: [
                f"{x[0]:+.1f} [{x[1]:+.1f},{x[2]:+.1f}]" for x in (gain(m, h, a, b) for h in HS)
            ]
            for m in LADDER
        },
        index=[f"h{h}" for h in HS],
    ).T
    print(f"\n=== {lab}: CRPS gain over random walk (%)\n", t.to_string())
cov = S[S.origin >= "2021-01-01"].groupby(["model", "horizon"]).cov90.mean().unstack()
print("\n=== test 90% coverage\n", cov.loc[["m0_random_walk"] + LADDER].round(2).to_string())

# ============================================================== EDA figures
palm = load_weekly("palm_oil_usd")["value"]
r = np.log(palm).diff().dropna()
vol = pf.sig_d * np.sqrt(52)

# F1: weekly changes and volatility
fig, ax = plt.subplots(2, 1, figsize=(9, 4.6), sharex=True, height_ratios=[1.3, 1])
ax[0].vlines(r.index, 0, r * 100, color=BLUE, lw=0.8)
ax[0].set_ylabel("weekly change (%)")
ax[0].set_title("Palm oil (USD): weekly price changes and their volatility", loc="left", color=INK)
ax[1].plot(vol.index, vol * 100, color=ORANGE, lw=1.5)
ax[1].set_ylabel("annualised vol (%)")
for a0, a1, lab in SHOCKS:
    for a in ax:
        a.axvspan(pd.Timestamp(a0), pd.Timestamp(a1), color="#f0efec", zorder=0)
    ax[0].text(pd.Timestamp(a0), ax[0].get_ylim()[1] * 0.98, lab, fontsize=8, color=INK2, va="top")
save(fig, "fig1_changes_and_volatility.png")


# F2: autocorrelation of returns vs squared returns
def acf(x, k):
    x = x - x.mean()
    return np.array([np.corrcoef(x[:-j], x[j:])[0, 1] for j in range(1, k + 1)])


K = 26
lags = np.arange(1, K + 1)
band = 1.96 / np.sqrt(len(r))
fig, ax = plt.subplots(1, 2, figsize=(9, 3.2), sharey=True)
for a, x, col, t in (
    (ax[0], r.to_numpy(), BLUE, "weekly changes"),
    (ax[1], (r**2).to_numpy(), ORANGE, "squared weekly changes"),
):
    a.vlines(lags, 0, acf(x, K), color=col, lw=2)
    a.axhspan(-band, band, color="#e6e5e0", zorder=0)
    a.axhline(0, color=INK2, lw=0.8)
    a.set_title(f"Autocorrelation of {t}", loc="left", fontsize=10)
    a.set_xlabel("lag (weeks)")
ax[0].set_ylabel("correlation")
ax[0].text(
    13, 0.25, "grey band = what pure noise\nwould show (95%)", fontsize=8, color=INK2, ha="center"
)
save(fig, "fig2_acf_returns_vs_squared.png")

# F3: seasonality does not repeat
r4 = (np.log(palm).shift(-4) - np.log(palm)).dropna() * 100
prof = pd.DataFrame({"r4": r4, "m": r4.index.month, "early": r4.index < "2016-01-01"})
a_ = prof[prof.early].groupby("m").r4.mean()
b_ = prof[~prof.early].groupby("m").r4.mean()
fig, ax = plt.subplots(figsize=(8, 3.2))
w = 0.38
ax.bar(a_.index - w / 2, a_, w, color=BLUE, label="2008-2015", edgecolor="white", linewidth=1)
ax.bar(b_.index + w / 2, b_, w, color=ORANGE, label="2016-2026", edgecolor="white", linewidth=1)
ax.axhline(0, color=INK2, lw=0.8)
ax.set_xticks(
    range(1, 13),
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
)
ax.set_ylabel("mean next-4-week change (%)")
ax.set_title(
    f"Month-of-year pattern only partly repeats (correlation between periods "
    f"{np.corrcoef(a_, b_)[0, 1]:.2f})",
    loc="left",
    fontsize=10,
    pad=22,
)
ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2, fontsize=8.5)
save(fig, "fig3_seasonality_not_stable.png")

# F4: overlapping 4-week changes look like waves even for a random walk
rng = np.random.default_rng(3)
win = r4.loc["2016-01-01":"2020-12-31"]
sim_r = rng.permutation(r.to_numpy())
sim = pd.Series(np.cumsum(sim_r), index=r.index)
sim4 = ((sim.shift(-4) - sim) * 100).loc[win.index]
fig, ax = plt.subplots(2, 1, figsize=(9, 4), sharex=True, sharey=True)
ax[0].plot(win.index, win, color=BLUE, lw=1.4)
ax[0].set_title("Real palm oil: next-4-week change, at every week", loc="left", fontsize=10)
ax[1].plot(sim4.index, sim4, color=GREY, lw=1.4)
ax[1].set_title(
    "A random walk (palm's own weekly changes, shuffled): looks just as wavy",
    loc="left",
    fontsize=10,
)
for a in ax:
    a.axhline(0, color=INK2, lw=0.8)
    a.set_ylabel("%")
save(fig, "fig4_waves_from_overlap.png")

# F5: lead-lag with soybean oil and palm futures
soy = np.log(load_weekly("soybean_oil", weeks=cal)["value"]).diff()
fw = Ff.lfut.diff()
pr = lp.diff()
ks = np.arange(-2, 4)


def xc(x, k):  # corr(palm change at t, driver change at t - k): k > 0 = driver leads
    d = pd.concat([pr, x.shift(k)], axis=1).loc["2011-01-01":].dropna()
    return d.corr().iloc[0, 1]


fig, ax = plt.subplots(figsize=(8, 3.2))
ax.bar(
    ks - 0.2,
    [xc(soy, k) for k in ks],
    0.38,
    color=BLUE,
    label="US soybean oil (cash)",
    edgecolor="white",
    linewidth=1,
)
ax.bar(
    ks + 0.2,
    [xc(fw, k) for k in ks],
    0.38,
    color=ORANGE,
    label="palm oil futures",
    edgecolor="white",
    linewidth=1,
)
ax.axhline(0, color=INK2, lw=0.8)
ax.set_xticks(
    ks,
    [
        "driver 2 wk\nafter",
        "1 wk\nafter",
        "same\nweek",
        "driver 1 wk\nbefore",
        "2 wk\nbefore",
        "3 wk\nbefore",
    ],
)
ax.set_ylabel("correlation with palm's\nweekly change")
ax.set_title(
    "Drivers move with palm in the same week; one week ahead is all that is left",
    loc="left",
    fontsize=10,
)
ax.legend(loc="upper right")
save(fig, "fig5_lead_lag.png")

# F6: timing of cash price and futures at a Friday origin
fig, ax = plt.subplots(figsize=(9, 2.4))
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Mon", "Tue", "Wed", "Thu", "Fri"]
for i, dname in enumerate(days):
    ax.text(i, 0, dname, ha="center", va="center", fontsize=9, color=INK2)
ax.axvline(4.5, color=INK, lw=1.2, ls="--", ymax=0.8)
ax.text(4.55, 1.5, "forecast made (Friday close)", ha="left", fontsize=8.5)
ax.annotate("", xy=(3, 0.3), xytext=(3, 0.8), arrowprops=dict(arrowstyle="->", color=BLUE))
ax.text(
    2.4,
    0.95,
    "last cash price we know\n(Thursday's, published Friday)",
    ha="center",
    fontsize=8,
    color=BLUE,
)
ax.add_patch(plt.Rectangle((3.6, -0.3), 0.8, 0.6, color=ORANGE, alpha=0.25, lw=0))
ax.text(
    4.4,
    -0.95,
    "Friday futures trading: news the\ncash price has not seen yet",
    ha="right",
    fontsize=8,
    color=ORANGE,
)
ax.annotate("", xy=(8, 0.3), xytext=(8, 0.8), arrowprops=dict(arrowstyle="->", color=INK2))
ax.text(8, 0.95, "1-week target\n(next Thursday's cash)", ha="center", fontsize=8, color=INK2)
ax.set_xlim(-0.6, 9.6)
ax.set_ylim(-1.3, 1.8)
ax.axis("off")
save(fig, "fig6_timing.png")

# ============================================================== result figures
# F7: model ladder, 2018-2026, h = 1, 2, 4
show = ["m1_chronos2", "c2_soy", "m4p_bps", "G", "M3", "clean", FINAL]
lab7 = [NAMES[m] for m in show]
lab7[-1] += "\n(final)"
fig, ax = plt.subplots(figsize=(9, 4.2))
x = np.arange(len(show))
for j, (h, col) in enumerate(zip((1, 2, 4), (BLUE, ORANGE, AQUA), strict=True)):
    gs = [gain(m, h, *P["all"]) for m in show]
    v = np.array([t[0] for t in gs])
    err = np.array([[t[0] - t[1] for t in gs], [t[2] - t[0] for t in gs]])
    ax.bar(
        x + (j - 1) * 0.26, v, 0.24, color=col, label=f"{h}-week", edgecolor="white", linewidth=1
    )
    ax.errorbar(x + (j - 1) * 0.26, v, yerr=err, fmt="none", ecolor=INK2, lw=0.8, capsize=2)
ax.axhline(0, color=INK, lw=0.9)
ax.set_xticks(x, lab7, rotation=20, ha="right", fontsize=8.5)
ax.set_ylabel("CRPS gain over random walk (%)")
ax.set_title(
    "2018-2026, weekly forecasts: bars = mean gain, lines = 95% interval", loc="left", fontsize=10
)
ax.legend(loc="upper left", ncol=3)
save(fig, "fig7_model_ladder.png")


# F8: cumulative gain over time vs random walk
def cum(m, h):
    s = S[(S.horizon == h)]
    x = s[s.model == "m0_random_walk"].set_index("origin").crps.sort_index()
    yy = s[s.model == m].set_index("origin").crps.reindex(x.index)
    return ((x - yy) / x.mean()).cumsum()


fig, ax = plt.subplots(1, 2, figsize=(10, 3.4), sharey=True)
for a, h in zip(ax, (1, 4), strict=True):
    for m, col in (("m1_chronos2", ORANGE), ("G", GREY), (FINAL, BLUE)):
        c = cum(m, h)
        a.plot(c.index, c, color=col, lw=1.8, label=NAMES[m])
    a.axhline(0, color=INK, lw=0.8)
    for a0, a1, _ in SHOCKS[1:]:
        a.axvspan(pd.Timestamp(a0), pd.Timestamp(a1), color="#f0efec", zorder=0)
    a.axvline(pd.Timestamp("2021-01-01"), color=INK2, lw=0.8, ls=":")
    a.set_title(f"{h}-week horizon", loc="left", fontsize=10)
    a.xaxis.set_major_locator(matplotlib.dates.YearLocator(2))
    a.xaxis.set_major_formatter(matplotlib.dates.DateFormatter("%Y"))
ax[0].text(pd.Timestamp("2021-03-01"), 22, "test period ->", fontsize=8, color=INK2)
ax[0].set_ylabel("cumulative gain over random walk\n(weeks of average error saved)")
ax[1].legend(loc="upper left", fontsize=8)
save(fig, "fig8_cumulative_gain.png")

# F9: fan chart, 1 week, last two years of the test period
idx, y, Q = Qkeep[1]
sel = idx >= pd.Timestamp("2024-11-01")
qf, q0 = Q[FINAL][sel], Q["m0_random_walk"][sel]
t = idx[sel]
i10, i50, i90 = 9, 49, 89
fig, ax = plt.subplots(figsize=(9, 3.4))
ax.fill_between(
    t, q0[:, i10] * 100, q0[:, i90] * 100, color=GREY, alpha=0.25, label="random walk 80% band"
)
ax.fill_between(
    t, qf[:, i10] * 100, qf[:, i90] * 100, color=BLUE, alpha=0.35, label="final model 80% band"
)
ax.plot(t, qf[:, i50] * 100, color=BLUE, lw=1.4, label="final model median")
ax.scatter(t, y[sel] * 100, s=10, color=INK, zorder=3, label="actual")
ax.axhline(0, color=INK2, lw=0.8)
ax.set_ylabel("next-week change (%)")
ax.set_title(
    "1-week forecasts, Nov 2024 to Oct 2026 (final model vs random walk)",
    loc="left",
    fontsize=10,
    pad=24,
)
ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=4, fontsize=8)
save(fig, "fig9_fan_chart_1w.png")
print("\nfigures written to", FIG)
