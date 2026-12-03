"""Does palm oil futures data improve the clean version? Design fixed 2026-11-26, before any
futures data was on this machine. INTERNAL EXPLORATION ONLY: the futures come from Yahoo Finance
(Yifei's explore/src/futures_data.py files); nothing here goes into a deliverable.

Input: palm_oil_fut.parquet (CPO=F, CME USD Malaysian CPO, front month) in the data contract
(series_id, observation_date, value, release_date), as written by explore/src/futures_data.py.
Usage: python explore/src/palm_futures.py explore/data/clean [--no-chronos]

Futures index: daily log returns of the front month; a roll artefact is a day whose |return|
exceeds 5 x its EWMA daily sd (half-life 20, known the day before) and is followed by a
reversal of at least half its size the next day; such a day's return is set to 0. The index
is the cumulated cleaned returns. A day counts once released (release_date <= Friday).
Features at Friday t (all expected sign +, scaled by the EWMA(26) sd of weekly index returns):
    fz0   index return over the week to t
    fz1   the same one week earlier
    fgap  index return from the observation date of the last MPOB cash price known at t
          (usually Thursday) to t: the part of the market move the cash price has not seen
Driver model M3f = daily GARCH spread (median 0) + constrained-regression centre with
[m1, m4, s0, s1, fz0, fz1, fgap], the same rules as M3'' (wrong sign dropped, x0.5, cap
+-0.5 sigma sqrt(h)). The futures columns join a fit only with >= 104 resolved training weeks
that have them and when they are known at the origin; otherwise the fit is M3'' (soy only).
Combinations (equal quantile averages):
    clean    = GARCH + M3''  + Chronos-2 & soy            (reference)
    clean_f  = GARCH + M3f   + Chronos-2 & soy            PRIMARY
    clean_ff = GARCH + M3f   + Chronos-2 & soy & futures  secondary (Chronos-2 with the futures
               index, log, as a second past covariate)
Placebo: every futures feature and covariate shifted by 104 weeks, same code.
Readings (test 2021-2026, h = 1, 2, 4, rule as before):
    R1 clean_f vs clean.  Credited to the futures only if the placebo clean_f is not "better".
    R2 clean_ff vs clean (same placebo condition).
Also reported: 2018-2020, 2018-2026, h = 8 and 13, M3f alone, coverage.
"""

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, "explore/src")
warnings.filterwarnings("ignore")
import palm_frontier as pf  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles, pit  # noqa: E402
from undercurrent.data.schema import read_clean  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
QC, LEVELS, HS, cal, lp = pf.QC, pf.LEVELS, pf.HS, pf.cal, pf.lp
OUT = RESULTS_DIR / "palm_futures"
SHIFT = 104
BASE_COLS = ["m1", "m4", "s0", "s1"]
FUT_COLS = ["fz0", "fz1", "fgap"]


def futures_index(path):
    f = read_clean(path).sort_values("observation_date")
    r = np.log(f.value.to_numpy())
    r = np.diff(r, prepend=np.nan)
    sd = np.sqrt(pd.Series(r**2).ewm(halflife=20, min_periods=20).mean().shift(1)).to_numpy()
    nxt = np.r_[r[1:], np.nan]
    roll = (np.abs(r) > 5 * sd) & (np.sign(nxt) == -np.sign(r)) & (np.abs(nxt) >= 0.5 * np.abs(r))
    rc = np.where(roll | np.isnan(r), 0.0, r)
    print(
        f"futures: {len(f)} days {f.observation_date.min().date()} -> "
        f"{f.observation_date.max().date()}, roll artefacts removed: {int(roll.sum())}"
    )
    return pd.DataFrame(
        {
            "obs": f.observation_date.to_numpy(),
            "rel": f.release_date.to_numpy(),
            "li": np.cumsum(rc),
        }
    )


def features(path, shift):
    fi = futures_index(path)

    def at(dates):  # log index of the last futures day released by each date
        k = (
            np.searchsorted(
                fi.rel.to_numpy(), np.asarray(dates, dtype="datetime64[ns]"), side="right"
            )
            - 1
        )
        v = fi.li.to_numpy()[np.maximum(k, 0)]
        return np.where(k >= 0, v, np.nan)

    def at_obs(dates):  # log index on the last futures day observed by each date
        k = (
            np.searchsorted(
                fi.obs.to_numpy(), np.asarray(dates, dtype="datetime64[ns]"), side="right"
            )
            - 1
        )
        v = fi.li.to_numpy()[np.maximum(k, 0)]
        return np.where(k >= 0, v, np.nan)

    lf = pd.Series(at(cal), index=cal)
    w = lf.diff()
    sdw = np.sqrt((w**2).ewm(halflife=26, min_periods=26).mean())
    # observation date of the last MPOB cash price known at each Friday
    cash_obs = pf.d.observation_date.to_numpy()[pf.idx]
    gap = lf - pd.Series(at_obs(cash_obs), index=cal)
    F = pd.DataFrame(
        {"fz0": w / sdw, "fz1": w.shift(1) / sdw, "fgap": gap / sdw, "lfut": lf}, index=cal
    )
    return F.shift(shift) if shift else F


def ct_centre(o, h, Ff):
    """Constrained regression centre; futures columns only when enough history has them."""
    y = ((lp.shift(-h) - lp) / (pf.v26 * np.sqrt(h))).rename("y")
    X = pd.concat([pf.F[BASE_COLS], Ff[FUT_COLS]], axis=1)
    d = pd.concat([y, X], axis=1).loc["2008-06":]
    tr = d.loc[: o - pd.Timedelta(weeks=h)]
    cols = list(BASE_COLS)
    if (
        not X.loc[o, FUT_COLS].isna().any()
        and tr[BASE_COLS + FUT_COLS + ["y"]].dropna().shape[0] >= 104
    ):
        cols += FUT_COLS
    tr = tr[cols + ["y"]].dropna()
    x_o = X.loc[o, cols]
    if x_o.isna().any() or len(tr) < 52:
        return 0.0, False
    used_f = any(c in FUT_COLS for c in cols)
    while cols:
        A = tr[cols].to_numpy()
        mu = A.mean(0)
        b = np.linalg.lstsq(
            np.column_stack([np.ones(len(A)), A - mu]), tr.y.to_numpy(), rcond=None
        )[0][1:]
        if (b > 0).all():
            z = float((x_o[cols].to_numpy() - mu) @ b)
            return float(np.clip(0.5 * z, -0.5, 0.5)) * pf.v26.loc[o] * np.sqrt(h), used_f
        cols = [c for c, bb in zip(cols, b, strict=True) if bb > 0]
    return 0.0, used_f


def chronos_fut(Ff, tag):
    """Chronos-2 with soybean oil and the futures index (log) as past covariates."""
    from undercurrent.data.weekly import load_weekly
    from undercurrent.models.base import ForecastInput
    from undercurrent.models.chronos2 import Chronos2

    path = OUT / f"c2_soyfut_{tag}.parquet"
    if path.exists():
        return pd.read_parquet(path)
    palm = load_weekly("palm_oil_usd")["value"]
    soy = load_weekly("soybean_oil", weeks=cal)["value"]
    cov = pd.DataFrame({"soybean_oil": np.log(soy), "palm_fut": Ff.lfut}, index=cal)
    m = Chronos2(
        name="c2_soyfut",
        revision="29ec3766d36d6f73f0696f85560a422f50e8498c",
        use_covariates=True,
        covariate_transform="none",
        seed=0,
    )
    ref = pd.read_parquet(RESULTS_DIR / "palm_ref1" / "forecasts.parquet")
    origins = sorted(ref[ref.model == "m0_random_walk"].origin.unique())
    inputs = [ForecastInput("palm_oil_usd", o, palm.loc[:o], cov.loc[:o]) for o in origins]
    rows = []
    for h in HS:
        q = m.predict(inputs, h, LEVELS)
        rows += [("c2_soyfut", o, h, *qq) for o, qq in zip(origins, q, strict=True)]
    t = pd.DataFrame(rows, columns=["model", "origin", "horizon"] + QC)
    t.to_parquet(path, index=False)
    return t


def main():
    src = Path(sys.argv[1]) / "palm_oil_fut.parquet"
    with_chronos = "--no-chronos" not in sys.argv
    OUT.mkdir(parents=True, exist_ok=True)
    st = pd.read_parquet(RESULTS_DIR / "palm_stats" / "forecasts.parquet")
    yt = st[st.model == "m0_random_walk"][["origin", "horizon", "y_true", "scored"]]
    c2 = pd.read_parquet(RESULTS_DIR / "palm_c2soy1" / "forecasts.parquet")
    c2 = c2[c2.model == "c2_soy"]
    pieces = [st, c2]
    FF = {"real": features(src, 0), "placebo": features(src, SHIFT)}
    if with_chronos:
        for tag, Ff in FF.items():
            pieces.append(
                chronos_fut(Ff, tag)
                .assign(model=f"c2_soyfut_{tag}")
                .merge(yt, on=["origin", "horizon"])
            )
    allq = pd.concat(pieces)
    allq = allq[allq.scored]
    rows, usage = [], []
    for h in HS:
        names = ["m0_random_walk", "garch_d", "c2_soy"] + (
            [f"c2_soyfut_{t}" for t in FF] if with_chronos else []
        )
        g = {
            m: allq[(allq.model == m) & (allq.horizon == h)].set_index("origin").sort_index()
            for m in names
        }
        idx = g["m0_random_walk"].index
        y = g["m0_random_walk"].y_true.to_numpy()
        Q = {m: np.maximum.accumulate(g[m].reindex(idx)[QC].to_numpy(), axis=1) for m in g}
        G = Q.pop("garch_d")
        G = G - G[:, [49]]
        pf.COLS = {k: BASE_COLS for k in HS}
        ct0 = np.array([pf.ct_centre(o, h) for o in idx])[:, None]
        Q["M3''"] = G + ct0
        Q["clean"] = (G + Q["M3''"] + Q["c2_soy"]) / 3
        for tag, Ff in FF.items():
            res = [ct_centre(o, h, Ff) for o in idx]
            ctf = np.array([r[0] for r in res])[:, None]
            usage.append((tag, h, np.mean([r[1] for r in res])))
            Q[f"M3f_{tag}"] = G + ctf
            Q[f"clean_f_{tag}"] = (G + Q[f"M3f_{tag}"] + Q["c2_soy"]) / 3
            if with_chronos:
                Q[f"clean_ff_{tag}"] = (G + Q[f"M3f_{tag}"] + Q[f"c2_soyfut_{tag}"]) / 3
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
    S.to_parquet(OUT / "scores.parquet")
    print("share of scored origins whose fit used the futures columns:")
    print(
        pd.DataFrame(usage, columns=["run", "h", "share"])
        .pivot(index="run", columns="h", values="share")
        .round(2)
    )

    def gain(base, m, h, a, b):
        s = S[(S.horizon == h) & (S.origin >= a) & (S.origin <= b)]
        x = s[s.model == base].set_index("origin").crps.sort_index()
        yy = s[s.model == m].set_index("origin").crps.reindex(x.index)
        d = ((x - yy) / x.mean()).to_numpy()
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

    def reading(base, m):
        r = [gain(base, m, h, "2021-01-01", "2026-12-31") for h in (1, 2, 4)]
        up, down = any(t[1] > 0 for t in r), any(t[2] < 0 for t in r)
        return "better" if up and not down else "worse" if down and not up else "undecided"

    sfx = ["clean_f", "M3f"] + (["clean_ff", "c2_soyfut"] if with_chronos else [])
    M = ["c2_soy", "M3''", "clean"] + [f"{s}_{t}" for s in sfx for t in FF]
    P = {
        "TEST 2021-2026": ("2021-01-01", "2026-12-31"),
        "VALIDATION 2018-2020": ("2017-12-01", "2020-12-31"),
        "ALL 2018-2026": ("2017-12-01", "2026-12-31"),
    }
    pd.set_option("display.width", 230)
    for lab, (a, b) in P.items():
        print(f"\n=== {lab}: CRPS gain over M0 (%) [95% CI]")
        print(table("m0_random_walk", M, a, b).to_string())
        print(f"--- {lab}: gain over clean (%)")
        print(table("clean", [m for m in M if m.startswith("clean_")], a, b).to_string())
    print("\nREADINGS (test, h = 1, 2, 4) vs clean:")
    for s in ["clean_f"] + (["clean_ff"] if with_chronos else []):
        real, plac = reading("clean", f"{s}_real"), reading("clean", f"{s}_placebo")
        credit = (
            "credited to the futures" if real == "better" and plac != "better" else "not credited"
        )
        print(f"  {s}: real {real}, placebo {plac} -> {credit}")
    cov = S[S.origin >= "2021-01-01"].groupby(["model", "horizon"]).cov90.mean().unstack()
    print("\n=== TEST 90% coverage")
    print(cov.loc[["m0_random_walk"] + M].round(2).to_string())


if __name__ == "__main__":
    main()
