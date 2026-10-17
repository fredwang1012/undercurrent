"""Score the frozen palm grid and write ``reports/drivers_results.md`` plus PIT figures.

Only derived summaries are written (CRPS, coverage, PIT counts, differences); no raw MPOB
prices leave ``data/``.

Usage
-----
::

    python -m undercurrent.reporting.drivers_report
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from undercurrent.backtest import inference, metrics
from undercurrent.backtest.palm_grid import LEVELS
from undercurrent.data import common
from undercurrent.data.weekly import align_tables, weekly_calendar
from undercurrent.paths import REPO_ROOT, RESULTS_DIR

FORECASTS = RESULTS_DIR / "palm_grid" / "palm_forecasts.parquet"
REPORT = REPO_ROOT / "reports" / "drivers_results.md"
FIG_DIR = REPO_ROOT / "reports" / "figures"
QCOLS = [f"q{lv:.2f}" for lv in LEVELS]


def score_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Per-row CRPS, interval hits and PIT."""
    q = df[QCOLS].to_numpy()
    y = df["y"].to_numpy()
    out = df[["run", "origin", "y"]].copy()
    out["crps"] = metrics.crps_from_quantiles(q, LEVELS, y)
    out["cov80"] = metrics.coverage(q, LEVELS, y, 0.8)
    out["cov90"] = metrics.coverage(q, LEVELS, y, 0.9)
    out["pit"] = metrics.pit(q, LEVELS, y)
    return out


def summary(scored: pd.DataFrame) -> pd.DataFrame:
    g = scored.groupby("run")
    pit_top = g["pit"].apply(lambda p: float((p >= 0.9).mean()))
    return pd.DataFrame(
        {
            "n": g.size(),
            "crps": g["crps"].mean(),
            "cov80": g["cov80"].mean(),
            "cov90": g["cov90"].mean(),
            "pit_top_decile": pit_top,
        }
    )


def compare(scored: pd.DataFrame, ref: str, run: str, block: int, n_boot: int, seed: int) -> dict:
    """CRPS difference ``ref - run`` (positive = run better) with block-bootstrap CI."""
    wide = scored.pivot(index="origin", columns="run", values="crps")
    d = (wide[ref] - wide[run]).dropna().to_numpy()
    mean, lo, hi = inference.moving_block_bootstrap(d, block, n_boot, seed)
    rel = 100 * mean / wide[ref].mean()
    verdict = (
        "run better"
        if lo > 0
        else "ref better"
        if hi < 0
        else "no detectable difference at this power"
    )
    return {
        "ref": ref,
        "run": run,
        "n": len(d),
        "n_eff": round(inference.effective_n(d), 1),
        "diff": mean,
        "ci_lo": lo,
        "ci_hi": hi,
        "rel_%": rel,
        "verdict": verdict,
    }


NULL_VERDICT = "no detectable difference at this power"


def includes_zero(lo: float, hi: float) -> bool:
    """True if the interval ``[lo, hi]`` contains 0."""
    return bool(lo <= 0 <= hi)


def verdict_sentence(verdict: str, run: str, ref: str = "M1") -> str:
    """Explicit sentence for a ``compare`` verdict of ``run`` against ``ref``."""
    if verdict == "run better":
        return f"{run} is significantly better than {ref} at this power."
    if verdict == "ref better":
        return f"{run} is significantly worse than {ref} at this power."
    return "No detectable difference at this power."


def fmt(df: pd.DataFrame, digits: int = 4) -> str:
    return df.to_markdown(floatfmt=f".{digits}f")


def reconciliation() -> tuple[str, pd.DataFrame]:
    """BNM 17:00 middle vs DEXMAUS (NY noon) on common observation dates."""
    bnm = common.read_clean("usdmyr_bnm").set_index("observation_date")["value"]
    fred = common.read_clean("usdmyr_dexmaus").set_index("observation_date")["value"]
    both = pd.concat([bnm.rename("bnm"), fred.rename("dexmaus")], axis=1, join="inner")
    both = both["2008-01-01":]
    pct = 100 * (both["dexmaus"] / both["bnm"] - 1)
    rets = np.log(both).diff().dropna()
    text = (
        f"- Common dates 2008 onward: {len(both)}; correlation of levels "
        f"{both.corr().iloc[0, 1]:.5f}, of daily log changes {rets.corr().iloc[0, 1]:.3f} "
        f"(different fixing times: 17:00 KL vs noon New York, so daily changes differ).\n"
        f"- |DEXMAUS / BNM - 1|: median {pct.abs().median():.3f}%, 99th pct "
        f"{pct.abs().quantile(0.99):.3f}%, share within 0.5%: {(pct.abs() <= 0.5).mean():.4f}.\n"
    )
    worst = pct.abs().sort_values(ascending=False).head(5)
    table = pd.DataFrame(
        {
            "bnm": both.loc[worst.index, "bnm"],
            "dexmaus": both.loc[worst.index, "dexmaus"],
            "pct_diff": pct.loc[worst.index],
        }
    )
    table.index = table.index.date
    return text, table


def esmis_summary() -> str:
    oil = common.read_clean("soyoil_iowa_nwgr116")
    meal = common.read_clean("soymeal_rail_iowa_nwgr116")
    fr = weekly_calendar("2018-11-30", "2022-02-04")
    panel = align_tables({"oil": oil, "meal": meal}, fr).dropna(subset=["oil", "meal"])
    from undercurrent.drivers import derive

    share = derive.oil_share(panel["oil"], panel["meal"])
    return (
        f"- NW_GR116 weekly rows: oil {len(oil)}, meal (rail) {len(meal)}, "
        f"{oil.observation_date.min().date()} to {oil.observation_date.max().date()}.\n"
        f"- Friday-aligned oil share: {len(share)} weeks, range {share.min():.3f} to "
        f"{share.max():.3f}, mean {share.mean():.3f}.\n"
        "- This covers only 2018-11 to 2022-02, so it cannot support S2/S3 over the 2018-2026 "
        "scored window without AMS_3511 (MARS key). Series break at 2022-02-07 not sized.\n"
    )


def break_summary() -> str:
    """Size the 2022-02-07 Iowa NW_GR116 -> AMS_3511 break on oil, meal and oil share."""
    from undercurrent.drivers import derive

    old = {
        "oil": common.read_clean("soyoil_iowa_nwgr116").set_index("observation_date")["value"],
        "meal": common.read_clean("soymeal_rail_iowa_nwgr116").set_index("observation_date")[
            "value"
        ],
    }
    new = {
        "oil": common.read_clean("soyoil_iowa_ams3511").set_index("observation_date")["value"],
        "meal": common.read_clean("soymeal_iowa_ams3511").set_index("observation_date")["value"],
    }
    rows = []
    for k in ["oil", "meal"]:
        o, n = old[k].sort_index(), new[k].sort_index()
        jump = float(np.log(n.iloc[0] / o.iloc[-1]))
        sd_week = float(np.log(o).diff().dropna()["2021-01-01":].std())
        sd_new = float(np.log(n).diff().dropna().std())
        step8 = float(np.log(n.iloc[:8].mean() / o.iloc[-8:].mean()))
        rows.append(
            {
                "series": k,
                "last NW_GR116": f"{o.index[-1].date()} {o.iloc[-1]:.2f}",
                "first AMS_3511": f"{n.index[0].date()} {n.iloc[0]:.2f}",
                "log jump": jump,
                "jump / weekly sd (NW 2021+)": jump / sd_week,
                "weekly sd NW 2021+": sd_week,
                "weekly sd AMS_3511": sd_new,
                "log diff of 8-wk means": step8,
            }
        )
    share_old = derive.oil_share(old["oil"].iloc[-8:].mean(), old["meal"].iloc[-8:].mean())
    share_new = derive.oil_share(new["oil"].iloc[:8].mean(), new["meal"].iloc[:8].mean())
    share_all = pd.Series(
        derive.oil_share(new["oil"], new["meal"].reindex(new["oil"].index)), index=new["oil"].index
    )
    table = pd.DataFrame(rows).set_index("series")
    return (
        f"{fmt(table)}\n\n"
        f"- Oil share, last 8 NW_GR116 weeks {share_old:.3f} vs first 8 AMS_3511 weeks "
        f"{share_new:.3f} (difference {share_new - share_old:+.3f}).\n"
        f"- AMS_3511 Iowa oil share 2022-2026: {len(share_all.dropna())} weeks, range "
        f"{share_all.min():.3f} to {share_all.max():.3f}.\n"
        "- The seam jump (last NW_GR116 week to first AMS_3511 week, 10 days apart) is the "
        "cleanest measure: a move within about 1-2 weekly standard deviations is not "
        "distinguishable from ordinary price movement. The 8-week-mean gap mostly reflects the "
        "strong price trend of early 2022, not the report change.\n"
        "- Caveat: one seam is a single observation, so this sizes the break only roughly. "
        "AMS_3511 values here are midpoints of the Iowa rows only.\n"
    )


def teammate_comparison(
    scored: pd.DataFrame, fc: pd.DataFrame, summ: pd.DataFrame, bs: dict, special, n_post: tuple
) -> str:
    """Combine and compare with the teammate's 2026-10-15 results (M0/M1/M2-Brent)."""
    ref = common.load_config("teammate_results_2026-10-15.yaml")
    mine = {"M0": "M0", "M1": "M1", "M2": "M2_brent"}

    rows = []
    for com in ["palm", "soybean"]:
        for tm, run in mine.items():
            row = {
                "commodity": com,
                "model": tm,
                "teammate CRPS": ref["crps"][com][tm],
                "ours CRPS": summ.loc[run, "crps"] if com == "palm" else np.nan,
                "teammate cov80": ref["cover_80"][com][tm],
                "ours cov80": summ.loc[run, "cov80"] if com == "palm" else np.nan,
                "teammate cov90": ref["cover_90"][com][tm],
                "ours cov90": summ.loc[run, "cov90"] if com == "palm" else np.nan,
            }
            rows.append(row)
    levels = pd.DataFrame(rows)
    levels["CRPS diff (ours - teammate)"] = levels["ours CRPS"] - levels["teammate CRPS"]

    # relative changes, same convention as the teammate: "A vs B", positive = A better
    m1_m0 = compare(scored, "M0", "M1", bs["block"], bs["n_boot"], bs["seed"])
    m2_m1 = compare(scored, "M1", "M2_brent", bs["block"], bs["n_boot"], bs["seed"])
    rel = pd.DataFrame(
        [
            {
                "comparison": name,
                "teammate rel %": ref["relative_change"]["palm"][key]["rel_pct"],
                "teammate CI": str(ref["relative_change"]["palm"][key]["ci"]),
                "ours rel %": c["rel_%"],
                "ours CI": f"[{c['ci_lo']:+.4f}, {c['ci_hi']:+.4f}]",
            }
            for name, key, c in [
                ("palm M1 vs M0", "M1_vs_M0", m1_m0),
                ("palm M2 vs M1", "M2_vs_M1", m2_m1),
            ]
        ]
    )

    # agreement with the teammate's five findings
    wide = scored.pivot(index="origin", columns="run", values="crps")
    idx = wide.index
    calm = (idx >= "2018-01-01") & (idx <= "2019-12-31")
    vol = (idx >= "2020-01-01") & (idx <= "2022-12-31")
    pit_top = summ.loc["M1", "pit_top_decile"] / 0.1
    q50 = fc.pivot(index="origin", columns="run", values="q0.50")
    shift = 100 * (q50["M2_brent"] - q50["M1"]).abs().mean()
    multiple = float(wide.loc[special, "M1"] / wide["M1"].mean())
    zero1 = includes_zero(m1_m0["ci_lo"], m1_m0["ci_hi"])
    zero3 = includes_zero(m2_m1["ci_lo"], m2_m1["ci_hi"])
    overconf = bool(summ.loc["M1", "cov90"] < 0.9 and pit_top >= 1.5)
    small3 = bool(shift < 1.0)
    calm_win = wide.loc[calm, "M1"].mean() < wide.loc[calm, "M0"].mean()
    vol_win = wide.loc[vol, "M1"].mean() < wide.loc[vol, "M0"].mean()
    agree4 = "yes" if calm_win and not vol_win else "no"
    lines = [
        "| # | Teammate finding (2026-10-15) | Palm, ours | Agrees |",
        "|---|---|---|---|",
        f"| 1 | Chronos-2 univariate is about a random walk | M1 vs M0 {m1_m0['rel_%']:+.2f}%, CI "
        f"[{m1_m0['ci_lo']:+.4f}, {m1_m0['ci_hi']:+.4f}] {'includes' if zero1 else 'excludes'} 0 | "
        f"{'yes' if zero1 else 'no'} |",
        f"| 2 | Chronos-2 is overconfident; top PIT decile about 2x expected | M1 90% coverage "
        f"{summ.loc['M1', 'cov90']:.2f}; top decile {pit_top:.1f}x expected | "
        f"{'yes' if overconf else 'no'} |",
        f"| 3 | Brent changes little (median shift under 1 pp) | mean median shift {shift:.2f} pp; "
        f"M2 vs M1 {m2_m1['rel_%']:+.2f}%, CI "
        f"{'includes' if zero3 else 'excludes'} 0 | {'yes' if small3 and zero3 else 'no'} |",
        f"| 4 | Chronos beats M0 in calm 2018-19, not in volatile 2020-22 | calm M1 "
        f"{wide.loc[calm, 'M1'].mean():.4f} vs M0 {wide.loc[calm, 'M0'].mean():.4f}; volatile M1 "
        f"{wide.loc[vol, 'M1'].mean():.4f} vs M0 {wide.loc[vol, 'M0'].mean():.4f}; 2022 origin "
        f"{multiple:.1f}x the mean CRPS (teammate: about {ref['palm_2022_origin_crps_multiple']}x) "
        f"| {agree4} |",
        f"| 5 | Post-release sample is small ({ref['post_release_origins']} origins after "
        f"2025-10-30) | {n_post[1]} scored origins after 2025-10-30, {n_post[0]} after "
        f"2025-10-20 | {'yes' if n_post[1] == ref['post_release_origins'] else 'differs'} |",
    ]
    tm_zero = all(
        includes_zero(*ref["relative_change"]["palm"][k]["ci"]) for k in ("M1_vs_M0", "M2_vs_M1")
    )
    both_zero = zero1 and zero3 and tm_zero
    tail = (
        "\n\nBoth sets of intervals include 0 everywhere, so the conclusion is unchanged: "
        f"{NULL_VERDICT}.\n"
        if both_zero
        else "\n\nNot every interval includes 0 (ours, M1 vs M0: "
        f"{m1_m0['verdict']}; ours, M2 vs M1: {m2_m1['verdict']}; teammate intervals all include "
        f"0: {'yes' if tm_zero else 'no'}).\n"
    )
    return (
        "Both sets of numbers come from the team pipeline on main (alignment, Chronos2 class, "
        "runner, metrics). Small level differences remain from three settings: our M0 centres "
        "past returns on their mean (main's default is the median), our Chronos-2 runs take "
        "log prices (log_input=True; main's configs feed price levels) on CPU with a fixed seed, "
        "and our data were pulled later (2026-10-17). Soybean oil is not reproduced: its target "
        "is unavailable.\n\n"
        f"{fmt(levels)}\n\n"
        'Relative changes, same convention as the teammate ("A vs B", positive = A better; CI on '
        "the raw CRPS difference):\n\n"
        f"{fmt(rel)}\n\n" + "\n".join(lines) + tail
    )


def findings(
    summ: pd.DataFrame,
    comps: pd.DataFrame,
    ctrl: pd.DataFrame,
    n: int,
    primary: str,
    primary_label: str,
    new: list[str],
) -> str:
    """Data-driven key findings so the text cannot drift from the tables."""
    better = [i for i in comps.index if i[0] == "M1" and i[1] in new and comps.loc[i, "ci_lo"] > 0]
    worse = [i for i in comps.index if i[0] == "M1" and i[1] in new and comps.loc[i, "ci_hi"] < 0]
    rel = comps.loc[("M1", primary), "rel_%"]
    lo, hi = comps.loc[("M1", primary), ["ci_lo", "ci_hi"]]
    perm = ctrl.loc[("M1", f"{primary}_block_permute")]
    prim = comps.loc[("M1", primary)]
    ctrl_gain = [
        i[1]
        for i in ctrl.index
        if i[0] == "M1" and i[1].startswith(f"{primary}_") and ctrl.loc[i, "ci_lo"] > 0
    ]
    ctrl_text = (
        "no control shows a gain."
        if not ctrl_gain
        else f"controls with a significant gain: {', '.join(ctrl_gain)}."
    )
    cov = {r: summ.loc[r, "cov90"] for r in ("M1", primary)}
    calib_text = (
        "All of these runs are overconfident (90% coverage below 0.90)."
        if all(c < 0.9 for c in cov.values())
        else "90% coverage is near nominal for at least one of these runs."
    )
    lines = [
        f"- **Primary palm run {primary} ({primary_label}):** CRPS "
        f"{summ.loc[primary, 'crps']:.4f} vs "
        f"M1 {summ.loc['M1', 'crps']:.4f}; relative change {rel:+.2f}% (positive = better), "
        f"95% CI on the raw difference [{lo:+.4f}, {hi:+.4f}] over {n} scored origins. "
        f"{verdict_sentence(prim['verdict'], primary)}",
        f"- **Any new driver run significantly better than M1?** "
        f"{len(better)} of {len(new)}. Significantly worse: {len(worse)} of {len(new)}.",
        f"- **M2 with Brent vs M1:** {comps.loc[('M1', 'M2_brent'), 'rel_%']:+.2f}%, "
        f"{comps.loc[('M1', 'M2_brent'), 'verdict']}.",
        f"- **Negative controls:** the block-permuted drivers score "
        f"{perm['rel_%']:+.1f}% vs M1 ({perm['verdict']}); {ctrl_text}",
        f"- **Calibration:** 90% coverage for M1 {summ.loc['M1', 'cov90']:.2f}, "
        f"{primary} {summ.loc[primary, 'cov90']:.2f}; 80% coverage "
        f"{summ.loc['M1', 'cov80']:.2f} and "
        f"{summ.loc[primary, 'cov80']:.2f}. {calib_text}",
    ]
    return "\n".join(lines)


def exploratory_section(scored: pd.DataFrame, summary_fn, cmp_table) -> list[str]:
    """Exploratory E runs (climate, weather, freight, soy oil) vs M1 and M0, if present."""
    runs_cfg = common.load_config("exploratory_drivers.yaml")["runs"]
    runs = [r for r in runs_cfg if r in set(scored["run"])]
    if not runs:
        return []
    summ = summary_fn(scored).loc[["M0", "M1", *runs]]
    summ.insert(0, "family", ["baseline", "baseline"] + [runs_cfg[r]["family"] for r in runs])
    comps = cmp_table(scored, ["M1", "M0"], runs)
    gains = [r for r in runs if comps.loc[("M1", r), "ci_lo"] > 0]
    return [
        "## Exploratory drivers (added after the freeze; not part of the frozen comparison)",
        "",
        "Same origins, model and scoring as the frozen grid. Covariates: Nino 3.4 SST anomaly "
        "(NOAA CPC, weekly; also lagged 26 and 52 weeks), palm-belt rainfall (NASA POWER, "
        "5 points in Malaysia and Indonesia, weekly mean), US PPI deep sea freight (FRED, "
        "monthly), IMF global soybean oil price (FRED, monthly, USD/t) and Iowa crude soybean "
        "oil (USDA, weekly, from 2018-11 only). Climate and rainfall have no vintages, so "
        "they use a conservative 7-day release lag.",
        "",
        f"- Runs significantly better than M1: {len(gains)} of {len(runs)}"
        + (f" ({', '.join(gains)})." if gains else "."),
        "",
        fmt(summ),
        "",
        fmt(comps),
        "",
    ]


def pit_figure(scored: pd.DataFrame, runs: list[str]) -> str:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIG_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(1, len(runs), figsize=(3 * len(runs), 2.6), sharey=True)
    for ax, run in zip(np.atleast_1d(axes), runs, strict=True):
        p = scored.loc[scored["run"] == run, "pit"]
        ax.hist(p, bins=np.linspace(0, 1, 11), color="#4C72B0", edgecolor="white")
        ax.axhline(len(p) / 10, color="#444", lw=1, ls="--")
        ax.set_title(run, fontsize=9)
        ax.set_xticks([0, 0.5, 1])
    fig.suptitle("Palm: PIT histograms (10 bins, dashed = uniform)", fontsize=10)
    fig.tight_layout()
    path = FIG_DIR / "palm_pit.png"
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path.relative_to(REPO_ROOT).as_posix()


def main() -> None:
    design = common.load_config("frozen_design.yaml")
    ev = design["evaluation"]
    bs = ev["bootstrap"]
    fc = pd.read_parquet(FORECASTS)
    origins = sorted(fc["origin"].unique())
    warm = set(origins[: design["origins"]["warmup"]])
    fc = fc[~fc["origin"].isin(warm) & fc["y"].notna()]
    scored = score_rows(fc)
    n_origins = scored["origin"].nunique()

    primary = design["palm"]["primary"]
    new = list(design["palm"]["runs"])
    primary_label = " + ".join(design["palm"]["runs"][primary]["covariates"])
    runs_main = ["M0", "M1", "M2_brent", *new]
    controls = [r for r in scored["run"].unique() if r.startswith(f"{primary}_")]
    summ = summary(scored).loc[runs_main + controls]

    def cmp_table(sub, refs, runs):
        rows = [
            compare(sub, ref, r, bs["block"], bs["n_boot"], bs["seed"])
            for ref in refs
            for r in runs
        ]
        return pd.DataFrame(rows).set_index(["ref", "run"])

    comps = cmp_table(scored, ["M1", "M2_brent"], ["M0", "M2_brent", *new])
    comps = comps.drop(index=[("M2_brent", "M2_brent")])
    ctrl = cmp_table(scored, ["M1"], [primary, *controls])
    explore_lines = exploratory_section(scored, summary, cmp_table)

    # 2022 special origin
    y2022 = scored[(scored["run"] == "M1") & (scored["origin"].dt.year == 2022)]
    special = y2022.loc[y2022["y"].idxmin(), "origin"]
    wide = scored.pivot(index="origin", columns="run", values="crps")
    sp = pd.DataFrame(
        {
            "crps_all": wide.mean(),
            "crps_without_2022_origin": wide.drop(index=special).mean(),
            "share_of_total_crps": wide.loc[special] / wide.sum(),
        }
    ).loc[runs_main]
    no_special = scored[scored["origin"] != special]
    comps_ns = cmp_table(no_special, ["M1"], ["M2_brent", primary])

    # subperiods
    def sub_mean(mask, label):
        return wide.loc[mask, runs_main].mean().rename(f"{label} (n={int(mask.sum())})")

    idx = wide.index
    pr = ev["post_release"]
    subs = pd.concat(
        [
            sub_mean(idx > pd.Timestamp(pr["primary_cutoff"]), f"post {pr['primary_cutoff']}"),
            sub_mean(
                idx > pd.Timestamp(pr["alternative_cutoff"]), f"post {pr['alternative_cutoff']}"
            ),
            *[
                sub_mean(
                    (idx >= pd.Timestamp(a)) & (idx <= pd.Timestamp(b)),
                    f"{k} {pd.Timestamp(a).year}-{pd.Timestamp(b).year}",
                )
                for k, (a, b) in ev["regimes"].items()
            ],
            sub_mean(idx >= pd.Timestamp("2026-03-01"), "diesel stress 2026-03+"),
        ],
        axis=1,
    ).T

    rec_text, rec_table = reconciliation()
    fig = pit_figure(scored, ["M1", "M2_brent", primary])

    first, last = min(scored["origin"]).date(), max(scored["origin"]).date()
    lines = [
        "# Palm oil drivers: M2 results (frozen grid)",
        "",
        f"Generated by `src/undercurrent/reporting/drivers_report.py` from the design frozen in "
        f"`configs/frozen_design.yaml` (frozen {design['frozen_on']}).",
        f"Scored origins: **{n_origins}** ({first} to {last}); 26 warm-up origins excluded; "
        "the 2026-09-25 origin has no outcome yet.",
        "CRPS is on the 4-week log return, from 99 quantiles. Differences are `ref - run`: "
        f"positive means the run is better. 95% moving-block bootstrap (block {bs['block']}, "
        f"{bs['n_boot']} resamples, seed {bs['seed']}).",
        "",
        "Soybean oil runs S1-S4 are **not run**: the weekly Iowa soybean oil target from 2007 "
        "is not available from MARS (report 3222 / `NW_GR116` is not served, `AMS_3511` starts "
        "2022-02-11) and no CARD extract has been supplied. No pooled result is reported.",
        "",
        "## Key findings",
        "",
        findings(summ, comps, ctrl, n_origins, primary, primary_label, new),
        "",
        "## Comparison with the 2026-10-15 results (M0, M1, M2-Brent)",
        "",
        "Source: `reports/2026.10.15_results.md`.",
        "",
        teammate_comparison(
            scored,
            fc[fc["run"].isin(["M1", "M2_brent"])],
            summ,
            bs,
            special,
            (
                int((wide.index > pd.Timestamp(pr["primary_cutoff"])).sum()),
                int((wide.index > pd.Timestamp(pr["alternative_cutoff"])).sum()),
            ),
        ),
        "",
        "## Summary by run",
        "",
        fmt(summ),
        "",
        "## Comparisons",
        "",
        fmt(comps),
        "",
        f"## Negative controls ({primary} inputs replaced; must not beat M1)",
        "",
        "`block_permute` and `circular_shift` move real driver values to other dates (including "
        "later values onto earlier dates) while keeping release dates, so they are "
        "scrambled-timing controls, not leak-free noise. The palm price inside POGO is not "
        "replaced, so with `irrelevant` POGO is roughly the palm log level minus noise. "
        '"Must not beat M1" checks that scrambled or irrelevant inputs give no gain, not that '
        "the covariate is pure noise.",
        "",
        fmt(ctrl),
        "",
        *explore_lines,
        f"## 2022 export-ban origin ({pd.Timestamp(special).date()}, realised return "
        f"{float(y2022['y'].min()):.3f})",
        "",
        fmt(sp),
        "",
        "Without that origin:",
        "",
        fmt(comps_ns),
        "",
        "## Subperiods (mean CRPS)",
        "",
        "Post-release rows are a contamination sensitivity check only; do not draw conclusions "
        "from them.",
        "",
        fmt(subs),
        "",
        "## PIT",
        "",
        f"![PIT]({fig.replace('reports/', '')})",
        "",
        "## USD/MYR reconciliation (BNM 17:00 vs DEXMAUS)",
        "",
        rec_text,
        "Largest disagreements:",
        "",
        fmt(rec_table),
        "",
        "## Soybean Group C data",
        "",
        "### ESMIS NW_GR116 (2018-11 to 2022-02)",
        "",
        esmis_summary(),
        "### AMS_3511 Iowa (MARS, 2022-02-11 onward) and the 2022-02-07 series break",
        "",
        break_summary(),
    ]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
