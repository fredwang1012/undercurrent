# Running the shortlist backtests

The two shortlist backtests are `configs/shortlist_bps.yaml` (M0–M5 with every shortlist driver) and `configs/shortlist_chronos_each.yaml` (M0, M1 and Chronos-2 with each driver alone). Each forecasts 142 origins (every 4 weeks from 2016-01-01) × 2 oils × 5 horizons. They can run overnight on a laptop CPU (section A) or on a machine with a GPU (section B). The reports are built the same way after either (section C).

## A. Overnight on the laptop CPU (4 threads, resumable)

Cap the threads at 4: the laptop has shut down from heat under full load. Run one backtest at a time and nothing else heavy alongside.

```bash
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
python -m undercurrent.backtest.run --config configs/shortlist_bps.yaml
python -m undercurrent.backtest.run --config configs/shortlist_chronos_each.yaml
```

The Chronos-2 wrapper sets torch's threads to `OMP_NUM_THREADS`, so torch stays at 4 as well.

**If it stops** (crash, power cut, Ctrl-C), run the same command again. Each (model, horizon) table is saved to `results/<run>/partial/<model>_h<h>.parquet` as soon as it finishes. On a re-run, saved tables are loaded and only the missing ones are computed. A model whose horizons are all saved is not even loaded.

The checkpoints are tied to the conditions they were made under (`results/<run>/partial/meta.json`): the config, the git commit (uncommitted changes to tracked files count, untracked files do not), the origin grid and the SHA-256 of every `data/clean` file the run reads. If any of these has changed, the run stops with a message rather than mixing old and new forecasts. So do not commit, edit code or refresh data between a crash and the resume. To discard the checkpoints and start again, add `--fresh`. A saved table that cannot be read, or whose model, horizon or origins do not match, is recomputed with a warning.

**Start and finish a run on the same machine.** Chronos-2 gives slightly different numbers on a CPU and a GPU (and across torch versions), and the checkpoints do not record the device, so a run started on one machine and resumed on another would mix the two.

**Time at 4 threads** (measured on this laptop, Chronos-2 on the CPU; one origin = both oils, one horizon):

| Model | Wall time per origin | Full run (142 origins × 5 horizons) |
|---|---|---|
| M1 Chronos-2, no drivers | about 0.16 s | about 2 min |
| M2 Chronos-2 + 7 drivers | about 1.3 s | about 16 min |
| M2 Chronos-2 + 1 driver (each of 7) | about 0.33 s | about 4 min each, 28 min for 7 |
| M3 driver model | about 0.32 s | about 4 min |
| M4 BPS, M5 linear pool | | about 8 min (earlier full runs) |

That is roughly 30 minutes for `shortlist_bps` and 30 minutes for `shortlist_chronos_each`. Allow up to twice that: the timings come from a short run of origins in 2020–21, and later origins have longer histories.

## B. On a machine with a GPU (Colab or a lab machine)

### 1. Code

Check out the commit to run and note its hash; `run_meta.json` records it. If tracked files have uncommitted changes, the hash gets `-dirty-<diff hash>` (the first 12 hex digits of the SHA-256 of `git diff HEAD`), so two different sets of changes give two different strings; untracked files are ignored.

```bash
git clone <repo URL> undercurrent && cd undercurrent   # or upload a zip of the checkout
git checkout <commit>
```

### 2. Data: copy nine files into `data/clean/`

Data is not in git. Copy these files from a machine that has built them into `data/clean/` on the GPU machine. Keep them private: the redistribution terms of the target series' sources are still an open question.

| File | Role |
|---|---|
| `soybean_oil.parquet` | target |
| `palm_oil_usd.parquet` | target (palm in USD, built from `palm_oil` and `usdmyr_bnm`) |
| `brent.parquet` | driver |
| `usdmyr_bnm.parquet` | driver |
| `inr_usd.parquet` | driver |
| `usd_index.parquet` | driver |
| `nino34.parquet` | driver |
| `corn.parquet` | driver |
| `soybeans.parquet` | driver |

Nothing else in `data/` is read by these runs. Check that all nine load (the last target week sets the last origin, so use the same files for both runs):

```bash
python -c "from undercurrent.data.weekly import load_registry, load_weekly; r = load_registry(); [print(s, load_weekly(s, r)['value'].dropna().index.max().date()) for s in ['soybean_oil', 'palm_oil_usd', 'brent', 'usdmyr_bnm', 'inr_usd', 'usd_index', 'nino34', 'corn', 'soybeans']]"
```

### 3. Environment

Python 3.11. On Colab, torch with CUDA is already installed; do not reinstall it.

```bash
pip install -c constraints.txt -r requirements.txt
pip install "chronos-forecasting==2.3.2"     # the version the CPU smoke runs used
pip install -e .
python -c "import torch; print(torch.__version__, torch.cuda.is_available())"   # must print True
```

The configs say `device: cuda` and fall back to the CPU without a warning when no GPU is visible, so check that the last line prints `True`. The Chronos-2 weights are downloaded from Hugging Face at the pinned revision on first use (internet needed).

### 4. Run

```bash
python -m undercurrent.backtest.run --config configs/shortlist_bps.yaml
python -m undercurrent.backtest.run --config configs/shortlist_chronos_each.yaml
pip freeze > results/shortlist_bps/pip_freeze.txt
cp results/shortlist_bps/pip_freeze.txt results/shortlist_chronos_each/
```

On Colab, a disconnected session can be resumed the same way as in section A, as long as `results/` is on persistent storage (e.g. a mounted Drive folder). Resume on a GPU too: do not finish on the laptop CPU a run started on the GPU, or the reverse.

Copy `results/shortlist_bps/` and `results/shortlist_chronos_each/` (git-ignored) back into `results/` of the main checkout.

## C. Build the reports: all, validation and test periods

Driver pruning reads the validation period only (origins up to 2020-12-31). The final driver set is reported on the test period only (origins from 2021-01-01). Each period's report is a separate file, and every number and figure in it uses that period's origins alone. Per oil, the validation period has 40 scored origins at every horizon; the test period has 75 at h = 1, 2 and 4, 74 at h = 8 and 72 at h = 13.

The split is by origin date, not by outcome date. At h = 8 and 13 the last validation origins (late 2020) are scored on prices from early 2021, so the two periods share a few weeks of outcome data: up to 13 weeks after 2020-12-31.

```bash
for period in all validation test; do
  python -m undercurrent.backtest.evaluate --run shortlist_bps --period $period
  python -m undercurrent.backtest.evaluate --run shortlist_chronos_each --period $period --fans-from shortlist_bps
done
```

This writes `reports/<run>_evaluation.md`, `reports/<run>_evaluation_validation.md` and `reports/<run>_evaluation_test.md`. Figures go to `reports/figures/<run>/`, `reports/figures/<run>_validation/` and `reports/figures/<run>_test/`. Both runs share the same M1 (Chronos-2 alone) forecasts, so `--fans-from shortlist_bps` makes the per-driver reports link the M1 figures of `shortlist_bps` instead of drawing identical copies; it first checks that the two runs' M1 forecasts are identical, and needs the `shortlist_bps` report of the same period to exist. They show h-week log returns only, read from `forecasts.parquet`, so they need no data files; they can be committed. Whether price-level figures may be shared is still open with H3L, so they stay local: add `--price-figures` to also draw each figure with a price panel into `reports/figures/local/<run>[_<period>]/`, which git ignores and the report does not link. Those need the same `data/clean/` files as the run, and the command warns if the data changed after the run. The markdown reports hold aggregate scores only.

```bash
python -m undercurrent.backtest.evaluate --run shortlist_bps --price-figures   # local price copies
```
