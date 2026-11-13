"""Zero-shot price forecasts from Kronos or Time-MoE (no project imports, runs in any environment).

Protocol: README, "Kronos and Time-MoE against the random walk". Reads the weekly candles
written by ``new_models.py --prepare`` and writes, per series and origin, the predicted price
1 to 13 weeks ahead.

Kronos (``NeoQuasar/Kronos-base``, MIT): code from https://github.com/shiyu-coder/Kronos at
commit 67b630e, cloned into ``explore/.packages/kronos_repo``; runs in the project environment.
Time-MoE (``Maple728/TimeMoE-200M``, Apache-2.0): its model code is loaded from the Hugging
Face repository (``trust_remote_code``) and needs ``transformers==4.40.1``; with the project's
transformers 5 it returns NaN, so it runs in a separate environment::

    python -m venv <dir> && <dir>/bin/pip install transformers==4.40.1 torch "numpy<2" pandas

Usage (from the repository root)::

    python explore/src/new_models_predict.py --model kronos
    <dir>/bin/python explore/src/new_models_predict.py --model time_moe
    python explore/src/new_models_predict.py --model kronos --context 104   # post hoc
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import torch

EXPLORE_ROOT = Path(__file__).resolve().parents[1]
OUT = EXPLORE_ROOT / "results" / "new_models"
ORIGIN_START = "2021-01-01"  # test origins only: nothing is fitted or tuned
CONTEXT, STEPS = 512, 13
SEED = 20261111
KRONOS = {
    "model": ("NeoQuasar/Kronos-base", "2b554741eca47781b64468546e77fef3e85130e6"),
    "tokenizer": ("NeoQuasar/Kronos-Tokenizer-base", "0e0117387f39004a9016484a186a908917e22426"),
    "samples": 20,
    "batch": 1,  # larger batches were slower on an Apple GPU
}
TIME_MOE = ("Maple728/TimeMoE-200M", "794591bfeb1225fdf742cec0f4c71f20c3f3b87e")
PRICE = ["open", "high", "low", "close"]


def kronos_forecasts(contexts: list[pd.DataFrame]) -> np.ndarray:
    """Mean of sampled closing prices, steps 1..STEPS, for contexts of equal length."""
    sys.path.insert(0, str(EXPLORE_ROOT / ".packages" / "kronos_repo"))
    from model import Kronos, KronosPredictor, KronosTokenizer

    if not hasattr(kronos_forecasts, "predictor"):
        tokenizer = KronosTokenizer.from_pretrained(
            KRONOS["tokenizer"][0], revision=KRONOS["tokenizer"][1]
        )
        model = Kronos.from_pretrained(KRONOS["model"][0], revision=KRONOS["model"][1])
        kronos_forecasts.predictor = KronosPredictor(model, tokenizer, max_context=CONTEXT)
    week = pd.Timedelta(weeks=1)
    stamps = [pd.Series(c.index) for c in contexts]
    future = [pd.Series(c.index[-1] + week * np.arange(1, STEPS + 1)) for c in contexts]
    frames = kronos_forecasts.predictor.predict_batch(
        [c[PRICE].reset_index(drop=True) for c in contexts],
        stamps,
        future,
        pred_len=STEPS,
        T=1.0,
        top_p=0.9,
        sample_count=KRONOS["samples"],
        verbose=False,
    )
    return np.stack([f["close"].to_numpy() for f in frames])


def time_moe_forecasts(contexts: list[pd.DataFrame]) -> np.ndarray:
    """Point forecast of the price, steps 1..STEPS; context standardised as its authors ask."""
    from transformers import AutoModelForCausalLM

    if not hasattr(time_moe_forecasts, "model"):
        time_moe_forecasts.model = AutoModelForCausalLM.from_pretrained(
            TIME_MOE[0], revision=TIME_MOE[1], trust_remote_code=True, torch_dtype=torch.float32
        ).eval()
    x = torch.tensor(np.stack([c["close"].to_numpy() for c in contexts]), dtype=torch.float32)
    mean, std = x.mean(dim=1, keepdim=True), x.std(dim=1, keepdim=True)
    with torch.no_grad():
        out = time_moe_forecasts.model.generate((x - mean) / std, max_new_tokens=STEPS)
    return (out[:, -STEPS:] * std + mean).numpy()


def main() -> None:
    global CONTEXT
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--model", choices=["kronos", "time_moe"], required=True)
    parser.add_argument("--limit", type=int, default=0, help="only the first N origins (timing)")
    parser.add_argument(
        "--context", type=int, default=CONTEXT, help="weeks of history (post hoc: 104, 52)"
    )
    args = parser.parse_args()
    suffix = "" if args.context == CONTEXT else f"_ctx{args.context}"
    CONTEXT = args.context
    forecast = kronos_forecasts if args.model == "kronos" else time_moe_forecasts
    batch = KRONOS["batch"] if args.model == "kronos" else 32
    torch.manual_seed(SEED)
    np.random.seed(SEED)

    candles = pd.read_csv(OUT / "weekly_candles.csv", parse_dates=["week"])
    last = candles.groupby("series_id").week.max().min()
    path_out = OUT / (
        f"{args.model}_predictions{suffix}" + ("_timing" if args.limit else "") + ".csv"
    )
    done = set()  # a stopped run resumes: finished origins are appended to the file as it goes
    if path_out.exists():
        saved = pd.read_csv(path_out, parse_dates=["origin"])
        done = set(zip(saved.series_id, saved.origin, strict=True))
    for series, table in candles.groupby("series_id"):
        table = table.set_index("week").sort_index()
        origins = table.loc[ORIGIN_START:last].index
        origins = origins[: args.limit] if args.limit else origins
        origins = [t for t in origins if (series, t) not in done]
        contexts = {t: table.loc[:t].iloc[-CONTEXT:] for t in origins}
        by_length: dict[int, list] = {}
        for t, c in contexts.items():
            by_length.setdefault(len(c), []).append(t)
        for group in by_length.values():  # a batch needs contexts of one length
            for i in range(0, len(group), batch):
                chunk = group[i : i + batch]
                prices = forecast([contexts[t] for t in chunk])
                rows = [
                    {"series_id": series, "origin": t, "step": k + 1, "price": float(p)}
                    for t, path in zip(chunk, prices, strict=True)
                    for k, p in enumerate(path)
                ]
                pd.DataFrame(rows).to_csv(
                    path_out, mode="a", header=not path_out.exists(), index=False
                )
                print(f"{series}: through {chunk[-1].date()}", flush=True)


if __name__ == "__main__":
    main()
