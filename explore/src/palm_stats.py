"""Classical time-series models for palm oil, own price only, weekly origins.
Design fixed 2026-11-26 before any score of these models was computed.

Target, grid, scoring as palm_models.py: palm_ref1 origins (weekly, scored from 2017-12-29),
validation = origins to 2020-12-31, test = from 2021-01-01, CRPS on 99 quantiles, 95%
moving-block bootstrap (block max(13, 2h)). Every fit uses prices known at the origin only
(expanding window from 2008); parameters are re-estimated at every origin. No drivers.

  arma      ARMA(p,q) with constant on weekly log returns, p, q in {0,1,2}, chosen by BIC;
            Hannan-Rissanen (long AR(8) residuals, then OLS). Distribution: 5000 simulated paths
            with bootstrapped residuals (constant variance).
  ses       ETS(A,N,N) on log price (= ARIMA(0,1,1)); alpha by one-step SSE on a grid;
            Gaussian, variance sigma^2 (1 + (h-1) alpha^2).
  holt_d    ETS(A,Ad,N), damped trend on log price; (alpha, beta, phi) by SSE on a grid;
            simulated paths with bootstrapped one-step errors.
  theta     Theta method (Hyndman-Billah): SES + drift of half the OLS trend slope; SES variance.
  garch_w   GARCH(1,1), constant mean, weekly returns; variance targeting, (alpha, alpha+beta) by
            Gaussian QMLE on a grid; filtered historical simulation (bootstrapped standardised
            residuals through the recursion).
  garch_d   the same on daily MPOB returns (rows released by the origin), 5 trading days a week.
  arma_garch  arma's median on garch_d's distribution.
  season    rwv distribution + 0.5 x mean vol-scaled h-week return of past years that started
            within +-2 weeks of the same calendar week (seasonal mean, shrunk).
Reference, recomputed on the same origins: m0, rwv, rvd, rvhar, mom_half, M1 Chronos-2.
Reading: report only. The best classical model on validation (mean gain at h = 1, 2, 4) is named
before the test table is printed.
"""

import sys
import time
import warnings
from statistics import NormalDist

import numpy as np
import pandas as pd

sys.path.insert(0, "explore/src")
warnings.filterwarnings("ignore")
import palm_frontier as pf  # noqa: E402
import palm_models as pm  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles, pit  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
QC, LEVELS, HS, cal, lp = pm.QC, pm.LEVELS, pm.HS, pm.cal, pm.lp
Z = np.array([NormalDist().inv_cdf(float(u)) for u in LEVELS])
NP, K = 5000, 13
OUT = RESULTS_DIR / "palm_stats"
y_all = lp.to_numpy()
r_all = np.diff(y_all)  # r_all[t-1] = y[t] - y[t-1]


def qs(paths_cum):
    """paths_cum: (NP, K) cumulative log returns -> {h: 99 quantiles}."""
    return {h: np.quantile(paths_cum[:, h - 1], LEVELS) for h in HS}


# ---------------------------------------------------------------- ARMA (Hannan-Rissanen, BIC)
def arma(i, rng):
    r = r_all[:i]  # returns up to y[i]
    n = len(r)
    L = 8
    X = np.column_stack([np.ones(n - L)] + [r[L - k : n - k] for k in range(1, L + 1)])
    b = np.linalg.lstsq(X, r[L:], rcond=None)[0]
    e = np.full(n, np.nan)
    e[L:] = r[L:] - X @ b
    t0 = L + 2
    best = None
    for p in range(3):
        for q in range(3):
            cols = (
                [np.ones(n - t0)]
                + [r[t0 - k : n - k] for k in range(1, p + 1)]
                + [e[t0 - k : n - k] for k in range(1, q + 1)]
            )
            A = np.column_stack(cols)
            c = np.linalg.lstsq(A, r[t0:], rcond=None)[0]
            res = r[t0:] - A @ c
            m = len(res)
            bic = m * np.log(res @ res / m) + A.shape[1] * np.log(m)
            if best is None or bic < best[0]:
                best = (bic, p, q, c, res)
    _, p, q, c, res = best
    hist_r = list(r[-2:])
    hist_e = list(np.r_[res][-2:])
    rr = np.tile(hist_r, (NP, 1))
    ee = np.tile(hist_e, (NP, 1))
    eps = rng.choice(res - res.mean(), size=(NP, K))
    out = np.empty((NP, K))
    for k in range(K):
        x = np.full(NP, c[0])
        for j in range(1, p + 1):
            x += c[j] * rr[:, -j]
        for j in range(1, q + 1):
            x += c[p + j] * ee[:, -j]
        x += eps[:, k]
        out[:, k] = x
        rr = np.column_stack([rr[:, 1:], x])
        ee = np.column_stack([ee[:, 1:], eps[:, k]])
    return qs(np.cumsum(out, 1)), (p, q)


# ---------------------------------------------------------------- SES / Holt damped / Theta
AL = np.linspace(0.02, 1.0, 50)
E_ses = np.empty((len(y_all), len(AL)))
LV_ses = np.empty_like(E_ses)
lv = np.full(len(AL), y_all[0])
E_ses[0] = 0
LV_ses[0] = lv
for t in range(1, len(y_all)):
    e = y_all[t] - lv
    lv = lv + AL * e
    E_ses[t], LV_ses[t] = e, lv
C_ses = np.cumsum(E_ses**2, 0)

grid = [
    (a, bb, ph)
    for a in np.arange(0.05, 1.001, 0.05)
    for bb in (0.0, 0.01, 0.02, 0.05, 0.1)
    for ph in (0.8, 0.9, 0.95, 0.98)
    if bb <= a
]
GA, GB, GP = (np.array(v) for v in zip(*grid, strict=True))
E_h = np.empty((len(y_all), len(grid)))
LV_h, B_h = np.empty_like(E_h), np.empty_like(E_h)
lv, bs = np.full(len(grid), y_all[0]), np.zeros(len(grid))
E_h[0], LV_h[0], B_h[0] = 0, lv, bs
for t in range(1, len(y_all)):
    e = y_all[t] - (lv + GP * bs)
    lv = lv + GP * bs + GA * e
    bs = GP * bs + GB * e
    E_h[t], LV_h[t], B_h[t] = e, lv, bs
C_h = np.cumsum(E_h**2, 0)


def ses_theta(i):
    j = int(np.argmin(C_ses[i]))
    a = AL[j]
    sig = np.sqrt(C_ses[i, j] / i)
    lvl = LV_ses[i, j]
    tt = np.arange(i + 1)
    slope = np.polyfit(tt, y_all[: i + 1], 1)[0]
    ses_q, th_q = {}, {}
    for h in HS:
        sd = sig * np.sqrt(1 + (h - 1) * a * a)
        ses_q[h] = lvl - y_all[i] + sd * Z
        drift = 0.5 * slope * (h - 1 + 1 / a - (1 - a) ** (i + 1) / a)
        th_q[h] = lvl + drift - y_all[i] + sd * Z
    return ses_q, th_q


def holt(i, rng):
    j = int(np.argmin(C_h[i]))
    a, bb, ph = GA[j], GB[j], GP[j]
    e_hist = E_h[1 : i + 1, j]
    lv = np.full(NP, LV_h[i, j])
    bs = np.full(NP, B_h[i, j])
    eps = rng.choice(e_hist - e_hist.mean(), size=(NP, K))
    out = np.empty((NP, K))
    for k in range(K):
        yk = lv + ph * bs + eps[:, k]
        lv, bs = lv + ph * bs + a * eps[:, k], ph * bs + bb * eps[:, k]
        out[:, k] = yk - y_all[i]
    return {h: np.quantile(out[:, h - 1], LEVELS) for h in HS}


# ---------------------------------------------------------------- GARCH(1,1), QMLE on a grid
GAL = np.arange(0.02, 0.251, 0.01)
PER = np.array([0.7, 0.8, 0.85, 0.9, 0.93, 0.95, 0.97, 0.98, 0.99, 0.995])
gg = [(a, p) for a in GAL for p in PER if p - a >= 0]
G_A, G_P = (np.array(v) for v in zip(*gg, strict=True))
G_B = G_P - G_A


def garch(r, steps, rng):
    mu = r.mean()
    e = r - mu
    s2 = e @ e / len(e)
    om = s2 * (1 - G_P)
    h = np.full(len(gg), s2)
    ll = np.zeros(len(gg))
    for t in range(len(e)):
        ll -= 0.5 * (np.log(h) + e[t] ** 2 / h)
        h = om + G_A * e[t] ** 2 + G_B * h
    j = int(np.argmax(ll))
    a, b, w = G_A[j], G_B[j], om[j]
    hh = np.empty(len(e))
    hv = s2
    for t in range(len(e)):
        hh[t] = hv
        hv = w + a * e[t] ** 2 + b * hv
    z = e / np.sqrt(hh)
    z = (z - z.mean()) / z.std()
    hv = np.full(NP, hv)
    zz = rng.choice(z, size=(NP, steps))
    out = np.empty((NP, steps))
    for k in range(steps):
        ek = np.sqrt(hv) * zz[:, k]
        out[:, k] = mu + ek
        hv = w + a * ek**2 + b * hv
    return np.cumsum(out, 1)


dd_val = np.log(pf.d.value.to_numpy())
dd_rel = pf.d.release_date.to_numpy()


def garch_w(i, rng):
    return qs(garch(r_all[:i], K, rng))


def garch_d(o, rng):
    n = np.searchsorted(dd_rel, np.datetime64(o), side="right")
    cum = garch(np.diff(dd_val[:n]), 5 * K, rng)
    return {h: np.quantile(cum[:, 5 * h - 1], LEVELS) for h in HS}


# ---------------------------------------------------------------- seasonal mean
wk = np.array([d.isocalendar().week for d in cal])


def season_centre(i, h):
    v = pm.sigma.to_numpy()
    t = np.arange(0, i - h + 1)
    dw = np.abs(wk[t] - wk[i])
    dw = np.minimum(dw, 52 - dw)
    t = t[(dw <= 2) & (i - t >= 26) & ~np.isnan(v[t])]
    if len(t) < 10:
        return 0.0
    zret = (y_all[t + h] - y_all[t]) / (v[t] * np.sqrt(h))
    return 0.5 * zret.mean() * v[i] * np.sqrt(h)


# ---------------------------------------------------------------- build
def build():
    ref = pd.read_parquet(RESULTS_DIR / "palm_ref1" / "forecasts.parquet")
    ref = ref[ref.series_id == "palm_oil_usd"]
    keys = ref[ref.model == "m0_random_walk"][["origin", "horizon", "y_true", "scored"]]
    rows, orders = [], []
    t0 = time.time()
    for n, o in enumerate(sorted(keys.origin.unique())):
        i = cal.get_loc(o)
        rng = np.random.default_rng(i)
        q_arma, pq = arma(i, rng)
        orders.append((o, *pq))
        q_ses, q_th = ses_theta(i)
        q_holt = holt(i, rng)
        q_gw = garch_w(i, rng)
        q_gd = garch_d(o, rng)
        for h in HS:
            q_rwv = pm.rwv_q(o, h)
            q_rvd = pf.fhs_q(o, h, pf.sig_d.loc[o], pf.sig_d)
            ag = q_gd[h] - np.median(q_gd[h]) + np.median(q_arma[h])
            for name, q in (
                ("arma", q_arma[h]),
                ("ses", q_ses[h]),
                ("theta", q_th[h]),
                ("holt_d", q_holt[h]),
                ("garch_w", q_gw[h]),
                ("garch_d", q_gd[h]),
                ("arma_garch", ag),
                ("season", q_rwv + season_centre(i, h)),
                ("rwv", q_rwv),
                ("rvd", q_rvd),
                ("rvhar", pf.fhs_q(o, h, pf.har_sigma(o, h), pf.sig_d)),
                ("mom_half", q_rwv + 0.5 * pm.centre(o, h, ["m1", "m4"])),
            ):
                rows.append((name, o, h, *np.maximum.accumulate(q)))
        if n % 100 == 0:
            print(f"  origin {n}: {o.date()}  {time.time() - t0:.0f}s", flush=True)
    own = pd.DataFrame(rows, columns=["model", "origin", "horizon"] + QC)
    own = own.merge(keys, on=["origin", "horizon"])
    base = ref[ref.model.isin(["m0_random_walk", "m1_chronos2"])][
        ["model", "origin", "horizon", "y_true", "scored"] + QC
    ]
    allf = pd.concat([base, own], ignore_index=True)
    OUT.mkdir(parents=True, exist_ok=True)
    allf.to_parquet(OUT / "forecasts.parquet", index=False)
    pd.DataFrame(orders, columns=["origin", "p", "q"]).to_parquet(OUT / "arma_orders.parquet")
    return allf


def main():
    allf = pd.read_parquet(OUT / "forecasts.parquet") if "--cached" in sys.argv else build()
    f = allf[allf.scored].copy()
    q = np.maximum.accumulate(f[QC].to_numpy(), axis=1)
    f["crps"] = crps_from_quantiles(q, LEVELS, f.y_true.to_numpy())
    p = pit(q, LEVELS, f.y_true.to_numpy())
    f["cov90"] = (p >= 0.05) & (p <= 0.95)
    S = f[["model", "origin", "horizon", "crps", "cov90"]]
    CLASSIC = ["arma", "ses", "theta", "holt_d", "garch_w", "garch_d", "arma_garch", "season"]
    REF = ["rwv", "rvd", "rvhar", "mom_half", "m1_chronos2"]

    def gain(base, m, h, a, b):
        g = S[(S.horizon == h) & (S.origin >= a) & (S.origin <= b)]
        x = g[g.model == base].set_index("origin").crps.sort_index()
        y = g[g.model == m].set_index("origin").crps.reindex(x.index)
        d = ((x - y) / x.mean()).to_numpy()
        lo, hi = block_bootstrap_ci(d, block=max(13, 2 * h))
        return 100 * d.mean(), 100 * lo, 100 * hi

    def table(base, models, a, b):
        return pd.DataFrame(
            {
                m: [
                    f"{t[0]:+.1f} [{t[1]:+.1f},{t[2]:+.1f}]"
                    for t in (gain(base, m, h, a, b) for h in HS)
                ]
                for m in models
            },
            index=[f"h{h}" for h in HS],
        ).T

    VAL, TEST = ("2017-12-01", "2020-12-31"), ("2021-01-01", "2026-12-31")
    pd.set_option("display.width", 230)
    print("\n=== VALIDATION 2018-2020: CRPS gain over M0 (%) [95% CI]")
    print(table("m0_random_walk", CLASSIC + REF, *VAL).to_string())
    vm = {m: np.mean([gain("m0_random_walk", m, h, *VAL)[0] for h in (1, 2, 4)]) for m in CLASSIC}
    best = max(vm, key=vm.get)
    print("\nvalidation mean gain h=1,2,4:", {k: round(v, 2) for k, v in vm.items()})
    print("best classical model on validation (named before the test table):", best)
    print("\n=== TEST 2021-2026: CRPS gain over M0 (%) [95% CI]")
    print(table("m0_random_walk", CLASSIC + REF, *TEST).to_string())
    print("\n=== TEST: gain over rvd (%)")
    print(table("rvd", CLASSIC + ["m1_chronos2"], *TEST).to_string())
    print("\n=== TEST: gain over M1 Chronos-2 (%)")
    print(table("m1_chronos2", CLASSIC + ["rvd"], *TEST).to_string())
    cov = S[S.origin >= TEST[0]].groupby(["model", "horizon"]).cov90.mean().unstack()
    print("\n=== TEST 90% coverage")
    print(cov.loc[["m0_random_walk"] + CLASSIC + REF].round(2).to_string())
    o = pd.read_parquet(OUT / "arma_orders.parquet")
    print("\nARMA orders chosen by BIC (share of origins):")
    print(
        (o.p.astype(str) + "," + o.q.astype(str)).value_counts(normalize=True).round(2).to_string()
    )


if __name__ == "__main__":
    main()
