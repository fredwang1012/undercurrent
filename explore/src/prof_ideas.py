"""The course instructor's suggestions of 2026-11-20, against main's random walk (M0).

Same targets and scored origins as main's ``shortlist_bps`` run (read from
``results/shortlist_bps/forecasts.parquet``); the script checks that its random walk reproduces
M0's CRPS on those forecasts. Public data only. Output: ``explore/results/prof_ideas/``.

Parts:
1. Look at the data on the selection window (2007-2015) only: stationarity, ARIMA order,
   autocorrelation, volatility clustering, month-of-year seasonality.
2. Simple models (drift, moving average, exponential smoothing, Holt-Winters, ARIMA, annual
   harmonics, seasonal mean) scored by CRPS and out-of-sample R^2 against M0.
3. The same for a monthly-average target: the mean price over the next 4 weeks against today's
   price (not against the past month's average, which would make a random walk look
   predictable).
4. 1 week ahead with weekly origins (4x the forecasts).

Each model moves only the CENTRE: its distribution is M0's re-centred empirical spread shifted by
the model's point forecast, so a gain means the point forecast carries signal. One extra model,
``rw_vol``, keeps the zero centre and only scales the spread by recent (EWMA) volatility.

Run from the repository root: ``python explore/src/prof_ideas.py`` (CPU, about 15 minutes).
"""

import os

for _k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_k] = "4"

import sys  # noqa: E402
import warnings  # noqa: E402
from collections import Counter  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import statsmodels.api as sm  # noqa: E402
from statsmodels.stats.diagnostic import acorr_ljungbox  # noqa: E402
from statsmodels.tsa.arima.model import ARIMA  # noqa: E402
from statsmodels.tsa.holtwinters import ExponentialSmoothing  # noqa: E402
from statsmodels.tsa.stattools import adfuller, kpss  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles  # noqa: E402
from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")
OUT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results", "prof_ideas"
)
LEVELS = np.round(np.arange(0.01, 1.0, 0.01), 2)
HORIZONS = [1, 2, 4, 8, 13]
TARGETS = ["soybean_oil", "palm_oil_usd"]
SEL_END = "2015-12-31"
VALIDATION_END = pd.Timestamp("2020-12-31")

prices = {s: load_weekly(s)["value"] for s in TARGETS}
fc = pd.read_parquet(RESULTS_DIR / "shortlist_bps" / "forecasts.parquet")
fc = fc[fc.scored]
ORDERS: dict[str, tuple[int, int, int]] = {}
FAILED: Counter = Counter()  # model fits that raised; their forecast falls back to no change


# ---------------------------------------------------------------- 1. the data, 2007-2015
def eda(sid):
    lp = np.log(prices[sid].dropna())
    sel = lp.loc[:SEL_END]
    r = sel.diff().dropna()
    print(f"\n=== EDA {sid}: {sel.index[0].date()} to {sel.index[-1].date()}, {len(sel)} weeks")
    print(
        f"ADF p (log price) {adfuller(sel)[1]:.3f} | ADF p (weekly return) {adfuller(r)[1]:.4f}"
        f" | KPSS p (log price) {kpss(sel, nlags='auto')[1]:.3f}  -> d = 1"
    )
    grid = []
    for p in range(4):
        for q in range(4):
            try:
                m = ARIMA(sel, order=(p, 1, q), trend="t").fit()
                grid.append((p, q, m.aic, m.bic))
            except Exception:
                continue
    g = pd.DataFrame(grid, columns=["p", "q", "aic", "bic"])
    best_aic = g.loc[g.aic.idxmin()]
    best_bic = g.loc[g.bic.idxmin()]
    base = g[(g.p == 0) & (g.q == 0)].iloc[0]
    print(
        f"ARIMA(p,1,q) grid: best AIC ({int(best_aic.p)},1,{int(best_aic.q)}) "
        f"dAIC vs (0,1,0) = {best_aic.aic - base.aic:.1f}; best BIC ({int(best_bic.p)},1,"
        f"{int(best_bic.q)}) dBIC = {best_bic.bic - base.bic:.1f}"
    )
    ac = sm.tsa.acf(r, nlags=52)
    print(
        "ACF weekly returns lag1..4:",
        np.round(ac[1:5], 3),
        "| lag 52:",
        round(ac[52], 3),
        f"| +-2SE = {2 / np.sqrt(len(r)):.3f}",
    )
    lb = acorr_ljungbox(r, lags=[4, 13, 52], return_df=True)["lb_pvalue"].round(3).tolist()
    lb2 = acorr_ljungbox(r**2, lags=[4, 13, 52], return_df=True)["lb_pvalue"].round(4).tolist()
    print(f"Ljung-Box p, returns (lags 4,13,52): {lb} | squared returns: {lb2}")
    # Month-of-year dummies on weekly returns, HAC errors; selection window and full history
    for label, ser in (("2007-2015", r), ("full", lp.diff().dropna())):
        X = pd.get_dummies(ser.index.month, drop_first=True, dtype=float)
        X.index = ser.index
        res = sm.OLS(ser, sm.add_constant(X)).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
        f = res.f_test(np.eye(len(res.params))[1:])
        print(
            f"Month-of-year F-test ({label}): p = {float(f.pvalue):.3f}, R^2 = {res.rsquared:.3f}"
        )
    return (int(best_bic.p), 1, int(best_bic.q))  # BIC: the more conservative choice


def seasonal_profile(sid):
    """Mean 4-week log return by start month, one value per year (so n = years)."""
    lp = np.log(prices[sid].dropna())
    r4 = (lp.shift(-4) - lp).dropna()
    rows = []
    for m in range(1, 13):
        v = r4[r4.index.month == m]
        yearly = v.groupby(v.index.year).mean()
        rows.append((m, yearly.mean(), yearly.std(ddof=1) / np.sqrt(len(yearly)), len(yearly)))
    return pd.DataFrame(rows, columns=["month", "mean", "se", "years"])


# ---------------------------------------------------------------- 2. point-path models
# Each returns the cumulative log return forecast for 1..H weeks ahead from the origin.
def path_rw(lp, H):
    return np.zeros(H)


def path_drift(lp, H):
    return np.arange(1, H + 1) * np.diff(lp).mean()


def make_ma(k):
    def f(lp, H):  # forecast = the k-week moving average of the price
        return np.full(H, np.log(np.exp(lp[-k:]).mean()) - lp[-1])

    return f


def path_hw(lp, H):  # Holt-Winters: damped trend + additive 52-week season, last 10 years
    m = ExponentialSmoothing(
        lp[-520:],
        trend="add",
        damped_trend=True,
        seasonal="add",
        seasonal_periods=52,
        initialization_method="estimated",
    ).fit()
    return m.forecast(H) - lp[-1]


def path_ses(lp, H):  # simple exponential smoothing
    m = ExponentialSmoothing(lp, initialization_method="estimated").fit()
    return m.forecast(H) - lp[-1]


def make_arima(sid):
    def f(lp, H):  # order fixed on 2007-2015, parameters refitted at each origin
        m = ARIMA(lp, order=ORDERS[sid], trend="t").fit()
        return m.forecast(H) - lp[-1]

    return f


def make_harmonic(K=2):  # weekly return = const + K annual Fourier pairs
    def f(lp, H, dates):
        r = np.diff(lp)
        doy = dates[1:].dayofyear.to_numpy()
        fut = (dates[-1] + pd.to_timedelta(7 * np.arange(1, H + 1), "D")).dayofyear.to_numpy()

        def X(d):
            cols = [np.ones_like(d, float)]
            for k in range(1, K + 1):
                w = 2 * np.pi * k * d / 365.25
                cols += [np.sin(w), np.cos(w)]
            return np.column_stack(cols)

        beta, *_ = np.linalg.lstsq(X(doy), r, rcond=None)
        return np.cumsum(X(fut) @ beta)

    f.needs_dates = True
    return f


def make_climatology(window=2):  # mean past h-week return starting within +-window weeks of
    def f(lp, H, dates):  # this week of the year
        woy = dates.isocalendar().week.to_numpy().astype(int)
        t = len(lp) - 1
        out = np.zeros(H)
        for h in range(1, H + 1):
            r = lp[h:] - lp[:-h]  # r[s] = return from s to s+h; all end by the origin
            d = np.abs(((woy[: len(r)] - woy[t]) + 26) % 52 - 26)
            sel = r[d <= window]
            out[h - 1] = sel.mean() if len(sel) else 0.0
        return out

    f.needs_dates = True
    return f


# ---------------------------------------------------------------- scoring
def rw_quantiles(lp, h):  # identical to undercurrent.models.random_walk (median centre)
    r = lp[h:] - lp[:-h]
    return np.quantile(r - np.median(r), LEVELS)


def rw_vol_quantiles(lp, h, halflife=26):
    """Zero centre; spread = past h-week returns standardised by the EWMA weekly volatility known
    at their start, times today's EWMA volatility (as explore/src/random_walk_ewma.py)."""
    w = pd.Series(np.diff(lp))
    vol = np.sqrt((w**2).ewm(halflife=halflife, min_periods=26).mean()).to_numpy()
    r = lp[h:] - lp[:-h]
    s = vol[: len(r)] * np.sqrt(h)
    ok = np.isfinite(s) & (s > 0)
    z = r[ok] / s[ok]
    return np.quantile(z - np.median(z), LEVELS) * vol[-1] * np.sqrt(h)


def avg_target(lp_full, t_idx, n=4):
    """log(mean price over the next n weeks) - log(price at the origin)."""
    p = np.exp(lp_full)
    return np.log(p[t_idx + 1 : t_idx + 1 + n].mean()) - lp_full[t_idx]


def summarize(df, label):
    rows = []
    for (sid, h, per), g in df.groupby(["series_id", "horizon", "period"]):
        g = g.sort_values("origin")
        base = g[g.model == "rw"].set_index("origin")
        for model, gm in g.groupby("model"):
            if model == "rw":
                continue
            gm = gm.set_index("origin").loc[base.index]
            d = (base.crps - gm.crps).to_numpy() / base.crps.mean()  # +ve = better than RW
            lo, hi = block_bootstrap_ci(d)
            r2 = 1 - (gm.err**2).sum() / (base.err**2).sum()
            rows.append((sid, h, per, model, len(d), 100 * d.mean(), 100 * lo, 100 * hi, 100 * r2))
    out = pd.DataFrame(
        rows, columns=["series", "h", "period", "model", "n", "crps_gain_%", "lo", "hi", "oos_R2_%"]
    )
    out.to_csv(os.path.join(OUT, f"results_{label}.csv"), index=False)
    return out


def backtest(models, origins_by, target="end", horizons=HORIZONS, targets=TARGETS):
    recs = []
    for sid in targets:
        ser = prices[sid].dropna()
        lp_all = np.log(ser.to_numpy())
        idx = ser.index
        for h in horizons:
            for t in origins_by(sid, h):
                if t not in idx:
                    continue
                ti = idx.get_loc(t)
                if target == "end":
                    if ti + h >= len(idx) or idx[ti + h] != t + pd.Timedelta(weeks=h):
                        continue
                    y = lp_all[ti + h] - lp_all[ti]
                else:
                    if ti + 4 >= len(idx):
                        continue
                    y = avg_target(lp_all, ti)
                lp = lp_all[: ti + 1]
                dates = idx[: ti + 1]
                if target == "end":
                    base_q = rw_quantiles(lp, h)
                else:  # past values of the same average target, re-centred
                    past = np.array([avg_target(lp, s) for s in range(len(lp) - 5)])
                    base_q = np.quantile(past - np.median(past), LEVELS)
                per = "validation" if t <= VALIDATION_END else "test"
                for name, fn in models.items():
                    if name == "rw_vol":
                        if target != "end":
                            continue
                        q, m = rw_vol_quantiles(lp, h), 0.0
                    else:
                        H = max(h, 4)
                        try:
                            path = (
                                fn(lp, H, dates) if getattr(fn, "needs_dates", False) else fn(lp, H)
                            )
                        except Exception:
                            FAILED[name] += 1
                            path = np.zeros(H)
                        m = path[h - 1] if target == "end" else np.log(np.exp(path[:4]).mean())
                        q = base_q + m
                    c = crps_from_quantiles(q[None], LEVELS, np.array([y]))[0]
                    recs.append((sid, h, t, per, name, c, y - m))
    return pd.DataFrame(
        recs, columns=["series_id", "horizon", "origin", "period", "model", "crps", "err"]
    )


def main():
    os.makedirs(OUT, exist_ok=True)
    for sid in TARGETS:
        ORDERS[sid] = eda(sid)
        print("ARIMA order used in backtest:", ORDERS[sid])
        sp = seasonal_profile(sid)
        sp.to_csv(os.path.join(OUT, f"season_{sid}.csv"), index=False)
        print(
            "4-week return by start month (%), one value per year:\n",
            (
                sp.assign(mean=100 * sp["mean"], se=100 * sp["se"], t=sp["mean"] / sp["se"])
                .round(2)
                .to_string(index=False)
            ),
        )

    models = {
        "rw": path_rw,
        "rw_vol": None,
        "drift": path_drift,
        "ma4": make_ma(4),
        "ma13": make_ma(13),
        "ses": path_ses,
        "holt_winters": path_hw,
        "harmonic": make_harmonic(2),
        "climatology": make_climatology(2),
    }

    def repo_origins(sid, h):
        g = fc[(fc.model == "m0_random_walk") & (fc.series_id == sid) & (fc.horizon == h)]
        return pd.DatetimeIndex(sorted(g.origin.unique()))

    def weekly_origins(sid, h):  # every week from main's first scored origin
        return prices[sid].loc["2017-12-29":].dropna().index

    def run(label, skip=(), **kw):
        FAILED.clear()
        frames = []
        for sid in TARGETS:
            ms = {k: v for k, v in models.items() if k not in skip}
            if "arima" not in skip:
                ms["arima"] = make_arima(sid)
            frames.append(backtest(ms, targets=[sid], **kw))
        df = pd.concat(frames)
        res = summarize(df, label)
        print(f"\n=== {label}: CRPS gain vs RW (%; +ve = better), 95% block CI, OOS R^2 (%)")
        print(res.round(1).to_string(index=False))
        print("failed fits (forecast = no change):", dict(FAILED) or "none")
        return df

    df_end = run("end_price", origins_by=repo_origins)
    # Check: this script's random walk reproduces main's M0 CRPS on the same forecasts
    ours = df_end[df_end.model == "rw"].set_index(["series_id", "horizon", "origin"]).crps
    y = fc[fc.model == "m0_random_walk"]
    qcols = [c for c in fc.columns if c.startswith("q")]
    m0 = pd.Series(
        crps_from_quantiles(y[qcols].to_numpy(), LEVELS, y.y_true.to_numpy()),
        index=pd.MultiIndex.from_frame(y[["series_id", "horizon", "origin"]]),
    )
    j = pd.concat([ours.rename("ours"), m0.rename("main")], axis=1, join="inner")
    print(
        f"\nRW check vs main's M0: max abs CRPS difference {np.abs(j.ours - j.main).max():.2e}"
        f" over {len(j)} forecasts"
    )

    run("avg_next4", origins_by=repo_origins, target="avg", horizons=[4])
    run("weekly_h1", skip=("holt_winters",), origins_by=weekly_origins, horizons=[1])


if __name__ == "__main__":
    main()
