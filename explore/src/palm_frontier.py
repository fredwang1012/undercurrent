"""Palm oil (USD): methods from the literature, public data only. Design fixed before scoring.

Spread (distribution width), from daily MPOB prices (as-of: a daily price counts once released):
  rvd      zero centre; daily EWMA variance (half-life 10 trading days) x 5 = weekly variance;
           shape = past h-week returns standardised by the daily-EWMA vol at their start (FHS)
  rvhar    as rvd, but the vol is a log-HAR forecast (weekly realised variance on its 1-, 4- and
           13-week averages), expanding fit on resolved targets, predicting the mean weekly
           variance over the next h weeks
Centre, Campbell-Thompson style (economic sign restrictions + truncation + 0.5 shrinkage):
  features (vol-scaled where returns): palm 1- and 4-week momentum (+), soybean oil this week
  and last week (+), MPOB stocks vs the same calendar month of the previous 5 years (-), stocks
  month-on-month change (-), CPO production year-on-year (-), Nino 3.4 averaged 9-12 months
  ago (+, El Nino cuts yields with that lag). Fundamentals enter only if their 2008-2015 slope
  has the expected sign with |t| > 1.5 (screen printed below). In the expanding fit at each
  origin, a feature whose coefficient has the wrong sign is dropped and the fit redone; the
  centre is 0.5 x fit, truncated at +-0.5 sigma sqrt(h).  -> ct_rvd / ct_rwv (spread rvd/rwv)
Combination:
  avg      equal quantile average of Chronos-2 (soybean oil + POGO) and ct_rvd
  learn    per-horizon weights on {c2_soy_pogo, ct_rvd, rvd} (simplex grid 0.1) minimising CRPS
           on the last 156 resolved origins, quantile averaging
Recalibration:
  *_aci    adaptive conformal: spread scaled by exp(theta), theta += gamma (miss - 0.2) when the
           forecast made h weeks earlier resolves (miss = outcome outside its 80% interval);
           gamma in {0.01, 0.03, 0.1}, chosen on validation
Selection: highest mean validation CRPS gain over M0 over the five horizons; test read once.
Also reported: regime switch (chosen model in calm weeks, M0 otherwise) as a secondary line.
Caveats: MPOB stocks/production are today's vintage (revisions unknown); release date = 15th of
the next month (later than MPOB's actual ~10th, so conservative).
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, "explore/src")
warnings.filterwarnings("ignore")
import palm_models as pm  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles, pit  # noqa: E402
from undercurrent.data.schema import read_clean  # noqa: E402
from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.paths import REPO_ROOT, RESULTS_DIR  # noqa: E402

QC, LEVELS, cal, lp, HS = pm.QC, pm.LEVELS, pm.cal, pm.lp, pm.HS
I10, I50, I90 = 9, 49, 89  # indices of q0.1, q0.5, q0.9

# ---------------------------------------------------------------- daily volatility (as-of)
d = read_clean(REPO_ROOT / "data/clean/palm_oil_usd.parquet")
d = d[d.series_id == "palm_oil_usd"].sort_values("observation_date")
dr = np.log(d.value.to_numpy())
dr = np.diff(dr, prepend=np.nan)
ewv = pd.Series(dr**2).ewm(halflife=10, min_periods=40).mean().to_numpy()
rel = d.release_date.to_numpy()
idx = np.searchsorted(rel, cal.to_numpy(), side="right") - 1  # last daily row known at Friday
sig_d = pd.Series(np.sqrt(ewv[idx] * 5), index=cal)  # weekly vol from daily EWMA
sq = pd.Series(dr**2).fillna(0).cumsum().to_numpy()
rv_w = pd.Series(sq[idx] - sq[np.maximum(idx - 5, 0)], index=cal)  # last 5 trading days
rv_w = rv_w.clip(lower=1e-6)
HAR = pd.DataFrame(
    {"d": np.log(rv_w), "w": np.log(rv_w.rolling(4).mean()), "q": np.log(rv_w.rolling(13).mean())}
)


def fhs_q(o, h, sig_now, sig_hist):
    l = lp.loc[:o]
    s = sig_hist.loc[:o]
    z = ((l.shift(-h) - l) / (s * np.sqrt(h))).dropna().to_numpy()
    return np.quantile(z - np.median(z), LEVELS) * sig_now * np.sqrt(h)


def har_sigma(o, h):
    tgt = np.log(rv_w[::-1].rolling(h).mean()[::-1].shift(-1))  # mean RV over t+1..t+h
    dd = pd.concat([tgt.rename("y"), HAR], axis=1).loc["2008-06":].dropna()
    tr = dd.loc[: o - pd.Timedelta(weeks=h)]
    X = np.column_stack([np.ones(len(tr)), tr[["d", "w", "q"]].to_numpy()])
    b = np.linalg.lstsq(X, tr.y.to_numpy(), rcond=None)[0]
    resid_var = np.var(tr.y.to_numpy() - X @ b)
    x = np.r_[1, HAR.loc[o, ["d", "w", "q"]].to_numpy()]
    return float(np.sqrt(np.exp(x @ b + resid_var / 2)))


# ---------------------------------------------------------------- fundamentals (as-of)
mp = pd.read_parquet("explore/data/mpob_stocks_production.parquet")
mp["calm"] = mp.month.dt.month
mp["stock_dev"] = np.log(mp.stocks_t) - np.log(mp.stocks_t).groupby(mp.calm).transform(
    lambda s: s.shift(1).rolling(5, min_periods=3).mean()
)
mp["stock_chg"] = np.log(mp.stocks_t).diff()
mp["prod_yoy"] = np.log(mp.production_t).diff(12)
mp["release_date"] = mp.release_date.astype("datetime64[ns]")
mpw = pd.merge_asof(
    pd.DataFrame({"week": cal.astype("datetime64[ns]")}),
    mp.sort_values("release_date"),
    left_on="week",
    right_on="release_date",
).set_index("week")
nino = load_weekly("nino34", weeks=cal)["value"]
nino_lag = nino.shift(39).rolling(14, min_periods=10).mean()  # weeks t-52..t-39
soy = np.log(load_weekly("soybean_oil", weeks=cal)["value"])
rs = soy.diff()
vs = np.sqrt((rs**2).ewm(halflife=26, min_periods=26).mean())
r1 = lp.diff()
v26 = pm.sigma

F = pd.DataFrame(
    {
        "m1": r1 / v26,
        "m4": lp.diff(4) / (2 * v26),
        "s0": rs / vs,
        "s1": rs.shift(1) / vs,
        "stock_dev": mpw.stock_dev,
        "stock_chg": mpw.stock_chg,
        "prod_yoy": mpw.prod_yoy,
        "nino_lag": nino_lag,
    }
)
SIGN = {
    "m1": 1,
    "m4": 1,
    "s0": 1,
    "s1": 1,
    "stock_dev": -1,
    "stock_chg": -1,
    "prod_yoy": -1,
    "nino_lag": 1,
}
FUND = ["stock_dev", "stock_chg", "prod_yoy", "nino_lag"]


def nw_t(y, x, lags):
    X = np.column_stack([np.ones_like(x), x])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    e = y - X @ b
    xe = X * e[:, None]
    S = xe.T @ xe
    for L in range(1, lags + 1):
        g = xe[L:].T @ xe[:-L]
        S += (1 - L / (lags + 1)) * (g + g.T)
    V = np.linalg.inv(X.T @ X) @ S @ np.linalg.inv(X.T @ X)
    return b[1] / np.sqrt(V[1, 1])


print("=== fundamentals screen, 2008-2015: Newey-West t of next h-week palm return on feature")
keep = {}
for h in HS:
    y = lp.shift(-h) - lp
    row = {}
    for f in FUND:
        dd = pd.concat([y.rename("y"), F[f].rename("x")], axis=1).loc["2008-06":"2015-12"].dropna()
        t = nw_t(dd.y.to_numpy(), ((dd.x - dd.x.mean()) / dd.x.std()).to_numpy(), max(h, 4))
        row[f] = t
    keep[h] = [f for f in FUND if np.sign(row[f]) == SIGN[f] and abs(row[f]) > 1.5]
    print(f"  h={h:2d}: " + "  ".join(f"{f} {row[f]:+.2f}" for f in FUND) + f"  -> keep {keep[h]}")
COLS = {h: ["m1", "m4", "s0", "s1"] + keep[h] for h in HS}


def ct_centre(o, h):
    cols = list(COLS[h])
    y = ((lp.shift(-h) - lp) / (v26 * np.sqrt(h))).rename("y")
    dd = pd.concat([y, F[cols]], axis=1).loc["2008-06":].dropna()
    tr = dd.loc[: o - pd.Timedelta(weeks=h)]
    x_o = F.loc[o, cols]
    if x_o.isna().any():
        return 0.0
    while cols:
        X = tr[cols].to_numpy()
        mu = X.mean(0)
        b = np.linalg.lstsq(
            np.column_stack([np.ones(len(X)), X - mu]), tr.y.to_numpy(), rcond=None
        )[0][1:]
        wrong = [c for c, bb in zip(cols, b, strict=True) if np.sign(bb) != SIGN[c]]
        if not wrong:
            z = float((x_o[cols].to_numpy() - mu) @ b)
            return float(np.clip(0.5 * z, -0.5, 0.5)) * v26.loc[o] * np.sqrt(h)
        cols = [c for c in cols if c not in wrong]
    return 0.0


def load(run, model):
    f = pd.read_parquet(RESULTS_DIR / run / "forecasts.parquet")
    return f[f.scored & (f.model == model)][["model", "origin", "horizon", "y_true"] + QC]


def score(df):
    q = np.maximum.accumulate(df[QC].to_numpy(), axis=1)
    df[QC] = q
    df["crps"] = crps_from_quantiles(q, LEVELS, df.y_true.to_numpy())
    p = pit(q, LEVELS, df.y_true.to_numpy())
    df["cov90"] = (p >= 0.05) & (p <= 0.95)
    df["cov80"] = (p >= 0.10) & (p <= 0.90)
    df["period"] = np.where(df.origin <= pm.VAL_END, "validation", "test")
    return df


def learn_weights(models_q, y, h):
    """Online per-horizon simplex weights (grid 0.1) on the last 156 resolved origins."""
    names = list(models_q)
    Q = np.stack([models_q[m] for m in names])  # (k, n, 99)
    grid = [
        w
        for w in itertools.product(np.arange(0, 1.01, 0.1), repeat=len(names))
        if abs(sum(w) - 1) < 1e-9
    ]
    W = np.array(grid)
    n = Q.shape[1]
    out = np.empty((n, 99))
    for i in range(n):
        j1 = i - h + 1  # forecasts made at origins <= i-h have resolved by origin i
        j0 = max(0, j1 - 156)
        if j1 - j0 < 52:
            w = np.full(len(names), 1 / len(names))
        else:
            mix = np.einsum("gk,knq->gnq", W, Q[:, j0:j1])
            c = np.array([crps_from_quantiles(m, LEVELS, y[j0:j1]).mean() for m in mix])
            w = W[c.argmin()]
        out[i] = np.einsum("k,kq->q", w, Q[:, i])
    return out


def aci(q, y, h, gamma):
    """Scale the spread around the median by exp(theta); online 80%-interval miss feedback."""
    n = len(y)
    theta = np.zeros(n)
    out = np.empty_like(q)
    th = 0.0
    for i in range(n):
        j = i - h  # forecast that resolves at origin i
        if j >= 0:
            miss = not (out[j, I10] <= y[j] <= out[j, I90])
            th += gamma * (float(miss) - 0.2)
        theta[i] = th
        med = q[i, I50]
        out[i] = med + np.exp(th) * (q[i] - med)
    return out


def main():
    base = pd.concat([load("palm_ref1", "m0_random_walk"), load("palm_c2drivers", "c2_soy_pogo")])
    m0 = base[base.model == "m0_random_walk"].sort_values(["horizon", "origin"])
    rows = []
    for o, h, yv in m0[["origin", "horizon", "y_true"]].itertuples(index=False):
        q_rvd = fhs_q(o, h, sig_d.loc[o], sig_d)
        q_har = fhs_q(o, h, har_sigma(o, h), sig_d)
        q_rwv = pm.rwv_q(o, h)
        c = ct_centre(o, h)
        rows += [
            ("rwv", o, h, yv, *q_rwv),
            ("rvd", o, h, yv, *q_rvd),
            ("rvhar", o, h, yv, *q_har),
            ("ct_rvd", o, h, yv, *(q_rvd + c)),
            ("ct_rwv", o, h, yv, *(q_rwv + c)),
        ]
    own = pd.DataFrame(rows, columns=["model", "origin", "horizon", "y_true"] + QC)
    allf = pd.concat([base, own], ignore_index=True)

    def get(m, h):
        return allf[(allf.model == m) & (allf.horizon == h)].sort_values("origin")

    extra = []
    for h in HS:
        C, R, V = get("c2_soy_pogo", h), get("ct_rvd", h), get("rvd", h)
        assert (C.origin.to_numpy() == R.origin.to_numpy()).all()
        y = C.y_true.to_numpy()
        avg = C.copy()
        avg[QC] = (C[QC].to_numpy() + R[QC].to_numpy()) / 2
        avg["model"] = "avg"
        lw = C.copy()
        lw[QC] = learn_weights(
            {"c2": C[QC].to_numpy(), "ct": R[QC].to_numpy(), "rvd": V[QC].to_numpy()}, y, h
        )
        lw["model"] = "learn"
        extra += [avg, lw]
        for nm, src in (("c2_soy_pogo", C), ("avg", avg), ("learn", lw), ("ct_rvd", R)):
            for g in (0.01, 0.03, 0.1):
                a = src.copy()
                a[QC] = aci(np.maximum.accumulate(src[QC].to_numpy(), axis=1), y, h, g)
                a["model"] = f"{nm}_aci{g}"
                extra.append(a)
    allf = score(pd.concat([allf] + extra, ignore_index=True))

    def gains(period, models, mask=None):
        out = {}
        for m in models:
            cells, vals = [], []
            for h in HS:
                g = allf[(allf.period == period) & (allf.horizon == h)]
                if mask is not None:
                    g = g[g.origin.isin(mask)]
                b = g[g.model == "m0_random_walk"].set_index("origin").crps.sort_index()
                c = g[g.model == m].set_index("origin").crps.reindex(b.index)
                dd = ((b - c) / b.mean()).to_numpy()
                lo, hi = block_bootstrap_ci(dd, block=max(13, 2 * h))
                vals.append(100 * dd.mean())
                cells.append(f"{100 * dd.mean():+.1f} [{100 * lo:+.1f},{100 * hi:+.1f}]")
            out[m] = cells + [np.mean(vals)]
        return pd.DataFrame(out, index=[f"h{h}" for h in HS] + ["mean"]).T.sort_values(
            "mean", ascending=False
        )

    pd.set_option("display.width", 230)
    pd.set_option("display.max_rows", 200)
    models = [m for m in allf.model.unique() if m != "m0_random_walk"]
    # ACI gamma per family chosen on validation, then the family competes
    v = gains("validation", models)
    fam = {}
    for nm in ("c2_soy_pogo", "avg", "learn", "ct_rvd"):
        cand = [f"{nm}_aci{g}" for g in (0.01, 0.03, 0.1)]
        fam[nm] = v.loc[cand, "mean"].astype(float).idxmax()
    finalists = ["rwv", "rvd", "rvhar", "ct_rvd", "ct_rwv", "c2_soy_pogo", "avg", "learn"] + list(
        fam.values()
    )
    vf = v.loc[finalists]
    print("\n=== validation: CRPS gain over M0 (%) [95% CI]")
    print(vf.to_string())
    chosen = vf["mean"].astype(float).idxmax()
    print("chosen:", chosen)

    t = gains("test", finalists)
    t.index = [("* " if m == chosen else "  ") + m for m in t.index]
    print("\n=== TEST: CRPS gain over M0 (%) [95% CI]")
    print(t.drop(columns="mean").to_string())

    cov = allf[allf.period == "test"].groupby(["model", "horizon"])[["cov80", "cov90"]].mean()
    print("\n=== TEST coverage (80% / 90% nominal)")
    print(cov.loc[finalists + ["m0_random_walk"]].unstack().round(2).to_string())

    # regime split, secondary
    sig = pm.sigma
    vr = sig.rolling(156, min_periods=104).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
    calm = vr[vr < 1 / 3].index
    turb = vr[vr >= 1 / 3].index
    for lab, msk in (("calm", calm), ("turbulent", turb)):
        tt = gains("test", [chosen, "c2_soy_pogo", "rvd", "rvhar", "ct_rvd"], msk)
        print(f"\n=== TEST, {lab} weeks only: gain over M0 (%)")
        print(tt.drop(columns="mean").to_string())
    allf.drop(columns=QC).to_parquet(RESULTS_DIR / "palm_models" / "frontier_scores.parquet")


if __name__ == "__main__":
    main()
