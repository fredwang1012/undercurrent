"""Chronos-2 fine-tuned on weekly prices, against zero-shot Chronos-2 (M1) and the random walk.

The course instructor asked on 2026-11-20 whether any part of Chronos-2 can be trained. It can:
``Chronos2Pipeline.fit`` fine-tunes a copy of the model. Design, fixed before the run:

1. Check: zero-shot Chronos-2 here (same checkpoint, GPU) reproduces main's M1 forecasts.
2. Validation: fine-tune on prices up to the week before the first validation origin
   (2017-12-29), with four settings: training series {the two oils; the two oils plus five
   related prices (soybeans, corn, wheat, Brent, palm oil in ringgit)} x {250, 1000} steps
   (learning rate 1e-6, the library default for full fine-tuning; batch 32). Score each on the
   validation origins (to 2020). Change during the run: the related prices go back decades and
   the first related setting ran out of GPU memory, so the training context is capped at 768
   weeks (1024 also ran out). The oil series are at most 719 weeks long, so the two oils
   settings are unaffected.
3. The setting with the lowest mean CRPS relative to M1 over both oils and all five horizons in
   validation is refitted on prices up to the week before the first test origin and scored once
   on the test origins (from 2021). The other three settings are also refitted and scored, and
   are reported as post hoc.
4. Reading: fine-tuning helps if the chosen setting's test CRPS gain over M1 at 4 weeks has a
   95% block-bootstrap interval above zero.

Inputs are exactly main's M1 inputs: the full weekly price history known at the origin, price
levels, quantiles at step h mapped to log returns. Targets, origins, outcomes, M0 and M1 come
from ``results/shortlist_bps/forecasts.parquet``. Public data only.

GPU memory is capped at 60% of the card (``torch.cuda.set_per_process_memory_fraction``), and the
script waits for the GPU to cool below 80 C before each fine-tune.

Run from the repository root with a CUDA build of torch and chronos-forecasting 2.3.2:
``PYTHONPATH=src python explore/src/chronos2_finetune.py``. Output:
``explore/results/chronos2_finetune/``.
"""

from __future__ import annotations

import os

for _k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[_k] = "4"
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")

import gc  # noqa: E402
import json  # noqa: E402
import shutil  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import torch  # noqa: E402
from chronos import Chronos2Pipeline  # noqa: E402

from undercurrent.backtest.evaluate import block_bootstrap_ci  # noqa: E402
from undercurrent.backtest.metrics import crps_from_quantiles, quantile_columns  # noqa: E402
from undercurrent.data.weekly import load_weekly  # noqa: E402
from undercurrent.paths import RESULTS_DIR  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
MODEL_ID = "amazon/chronos-2"
REVISION = "29ec3766d36d6f73f0696f85560a422f50e8498c"  # same pin as configs/shortlist_bps.yaml
LEVELS = np.round(np.arange(0.01, 1.0, 0.01), 2)
QCOLS = quantile_columns(LEVELS)
HORIZONS = [1, 2, 4, 8, 13]
TARGETS = ["soybean_oil", "palm_oil_usd"]
RELATED = ["soybeans", "corn", "wheat", "brent", "palm_oil"]
SETTINGS = {
    "oils_250": (TARGETS, 250),
    "oils_1000": (TARGETS, 1000),
    "related_250": (TARGETS + RELATED, 250),
    "related_1000": (TARGETS + RELATED, 1000),
}
LR, BATCH, FIT_LENGTH, SEED = 1e-6, 32, 13, 0
FIT_CONTEXT = 768  # weeks; added after the related-price settings ran out of GPU memory
VALIDATION_END = pd.Timestamp("2020-12-31")
OUT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results", "chronos2_finetune"
)
CKPT = os.path.join(OUT, "_checkpoints")  # deleted after each setting

prices = {s: load_weekly(s)["value"].dropna() for s in TARGETS + RELATED}
fc = pd.read_parquet(RESULTS_DIR / "shortlist_bps" / "forecasts.parquet")
fc = fc[fc.scored & fc.series_id.isin(TARGETS) & fc.horizon.isin(HORIZONS)]
fc["period"] = np.where(fc.origin <= VALIDATION_END, "validation", "test")


def gpu_temp() -> int:
    out = subprocess.run(
        ["nvidia-smi", "--query-gpu=temperature.gpu", "--format=csv,noheader"],
        capture_output=True,
        text=True,
    )
    return int(float(out.stdout.strip().splitlines()[0]))


def wait_cool(limit: int = 80) -> None:
    while (t := gpu_temp()) >= limit:
        print(f"  GPU {t} C, waiting to cool below {limit} C", flush=True)
        time.sleep(30)


def load_base() -> Chronos2Pipeline:
    torch.manual_seed(SEED)
    return Chronos2Pipeline.from_pretrained(MODEL_ID, revision=REVISION, device_map="cuda")


def forecast(pipe: Chronos2Pipeline, name: str, period: str) -> pd.DataFrame:
    """Quantile forecasts of the h-week log return at main's scored origins of one period."""
    rows = []
    keys = fc[(fc.model == "m0_random_walk") & (fc.period == period)]
    for (sid, h), g in keys.groupby(["series_id", "horizon"]):
        ser = prices[sid]
        origins = list(g.origin)
        contexts = [ser.loc[:t].to_numpy(np.float64) for t in origins]
        q, _ = pipe.predict_quantiles(
            contexts,
            prediction_length=int(h),
            quantile_levels=[float(x) for x in LEVELS],
            batch_size=64,
        )
        at_h = np.stack([x[0, h - 1, :].float().cpu().numpy() for x in q]).astype(np.float64)
        ret = np.log(np.clip(at_h, 1e-9, None)) - np.log([c[-1] for c in contexts])[:, None]
        ret = np.sort(ret, axis=1)
        frame = pd.DataFrame(ret, columns=QCOLS)
        frame.insert(0, "origin", origins)
        frame.insert(0, "horizon", h)
        frame.insert(0, "series_id", sid)
        frame["y_true"] = g.y_true.to_numpy()
        rows.append(frame)
    out = pd.concat(rows, ignore_index=True)
    out["model"], out["period"] = name, period
    out["crps"] = crps_from_quantiles(out[QCOLS].to_numpy(), LEVELS, out.y_true.to_numpy())
    return out


def finetune(series: list[str], steps: int, cutoff: pd.Timestamp, tag: str) -> Chronos2Pipeline:
    train = [prices[s].loc[:cutoff].to_numpy(np.float64) for s in series]
    for batch in (BATCH, BATCH // 2):  # one retry at half batch if the GPU runs out of memory
        wait_cool()
        free_gpu()
        torch.cuda.reset_peak_memory_stats()
        before = torch.cuda.memory_allocated() / 2**30
        torch.manual_seed(SEED)
        t0 = time.time()
        try:
            pipe = load_base().fit(
                train,
                prediction_length=FIT_LENGTH,
                learning_rate=LR,
                num_steps=steps,
                batch_size=batch,
                context_length=FIT_CONTEXT,
                output_dir=os.path.join(CKPT, tag),
                seed=SEED,
                remove_printer_callback=True,
                report_to="none",
            )
            break
        except torch.OutOfMemoryError:
            if batch != BATCH:
                raise
            print(
                f"  {tag}: out of GPU memory at batch {batch}, retrying at {batch // 2}", flush=True
            )
    print(
        f"  fine-tuned {tag}: {len(series)} series to {cutoff.date()}, {steps} steps, "
        f"batch {batch}, "
        f"{time.time() - t0:.0f} s, GPU memory before {before:.2f} GB, peak "
        f"{torch.cuda.max_memory_allocated() / 2**30:.2f} GB, GPU {gpu_temp()} C",
        flush=True,
    )
    return pipe


def free_gpu() -> None:
    """Release models from finished steps (the trainer keeps reference cycles)."""
    gc.collect()
    torch.cuda.empty_cache()


def m_rows(model: str) -> pd.DataFrame:
    g = fc[fc.model == model].copy()
    g["crps"] = crps_from_quantiles(g[QCOLS].to_numpy(), LEVELS, g.y_true.to_numpy())
    return g[["series_id", "horizon", "origin", "period", "model", "crps"]]


def compare(scored: pd.DataFrame, baseline: str) -> pd.DataFrame:
    rows = []
    for (sid, h, per), g in scored.groupby(["series_id", "horizon", "period"]):
        base = g[g.model == baseline].set_index("origin").sort_index()
        for model, gm in g.groupby("model"):
            if model == baseline:
                continue
            gm = gm.set_index("origin").loc[base.index]
            d = (base.crps - gm.crps).to_numpy() / base.crps.mean()  # +ve = better
            lo, hi = block_bootstrap_ci(d)
            rows.append((sid, h, per, model, baseline, len(d), 100 * d.mean(), 100 * lo, 100 * hi))
    return pd.DataFrame(
        rows, columns=["series", "h", "period", "model", "baseline", "n", "crps_gain_%", "lo", "hi"]
    )


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    torch.cuda.set_per_process_memory_fraction(0.6, 0)
    print(f"torch {torch.__version__}, GPU {torch.cuda.get_device_name(0)}, {gpu_temp()} C")

    first_val = fc[fc.period == "validation"].origin.min()
    first_test = fc[fc.period == "test"].origin.min()
    cut = {
        "validation": first_val - pd.Timedelta(weeks=1),
        "test": first_test - pd.Timedelta(weeks=1),
    }
    print(f"fine-tune cutoffs: validation {cut['validation'].date()}, test {cut['test'].date()}")

    # Resume: forecasts of finished steps are saved after each step
    path = os.path.join(OUT, "forecasts.parquet")
    saved = pd.read_parquet(path) if os.path.exists(path) else pd.DataFrame()
    done = set() if saved.empty else set(zip(saved.model, saved.period, strict=True))

    # 1. zero-shot check against main's M1
    base = load_base()
    zs = pd.concat([forecast(base, "zero_shot", p) for p in ("validation", "test")])
    m1 = fc[fc.model == "m1_chronos2"].set_index(["series_id", "horizon", "origin"])[QCOLS]
    mine = zs.set_index(["series_id", "horizon", "origin"])[QCOLS].loc[m1.index]
    diff = np.abs(mine.to_numpy() - m1.to_numpy())
    print(
        f"zero-shot vs main's M1: max abs quantile difference {diff.max():.2e}, "
        f"median {np.median(diff):.2e} (log-return units) over {len(m1)} forecasts"
    )
    del base
    free_gpu()

    # 2-3. fine-tune per setting and period
    results = [zs] + ([saved[saved.model != "zero_shot"]] if not saved.empty else [])
    for period in ("validation", "test"):
        for tag, (series, steps) in SETTINGS.items():
            if (tag, period) in done:
                print(f"  {tag}_{period}: already done, kept", flush=True)
                continue
            pipe = finetune(series, steps, cut[period], f"{tag}_{period}")
            results.append(forecast(pipe, tag, period))
            del pipe
            free_gpu()
            shutil.rmtree(os.path.join(CKPT, f"{tag}_{period}"), ignore_errors=True)
            pd.concat(results).to_parquet(os.path.join(OUT, "forecasts.parquet"))

    keep = ["series_id", "horizon", "origin", "period", "model", "crps"]
    scored = pd.concat([pd.concat(results)[keep], m_rows("m0_random_walk"), m_rows("m1_chronos2")])
    val = scored[scored.period == "validation"]
    rel = (
        val.pivot_table(index=["series_id", "horizon"], columns="model", values="crps")
        .pipe(lambda t: t[list(SETTINGS)].div(t["m1_chronos2"], axis=0))
        .mean()
    )
    chosen = rel.idxmin()
    print("\nvalidation mean CRPS relative to M1 (lower = better):\n", rel.round(4).to_string())
    print(f"chosen setting: {chosen}")

    tables = pd.concat([compare(scored, "m1_chronos2"), compare(scored, "m0_random_walk")])
    tables["chosen"] = tables.model == chosen
    tables.to_csv(os.path.join(OUT, "comparisons.csv"), index=False)
    with open(os.path.join(OUT, "run_meta.json"), "w") as fh:
        json.dump(
            {
                "chosen": chosen,
                "validation_relative_crps": rel.to_dict(),
                "cutoffs": {k: str(v.date()) for k, v in cut.items()},
                "torch": torch.__version__,
                "lr": LR,
                "batch": BATCH,
                "seed": SEED,
            },
            fh,
            indent=2,
        )
    pd.set_option("display.width", 200)
    for baseline in ("m1_chronos2", "m0_random_walk"):
        t = tables[(tables.baseline == baseline)]
        print(f"\n=== CRPS gain over {baseline} (%; +ve = better), 95% block CI")
        print(t.round(1).to_string(index=False))
    shutil.rmtree(CKPT, ignore_errors=True)


if __name__ == "__main__":
    main()
