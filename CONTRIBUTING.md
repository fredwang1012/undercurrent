# Working together

## Branches and PRs

- `main` is always runnable. Nobody pushes to it directly.
- Branch from `main` with a short prefix: `data/fred-pull`, `model/bps`, `eval/calibration`, `report/draft`.
- Open a PR early (draft is fine). Every PR needs one approving review from someone else and a green CI run.
- Squash-merge, then delete the branch.
- Keep PRs small enough to review in about 15 minutes.

## Commits

Short imperative subject line ("Add FRED freight series pull"). Say why in the body when it is not obvious.

## Notebooks

- Outputs are stripped on commit by `pre-commit` (run `pre-commit install` once). This keeps diffs readable and stops data leaking into git.
- To keep outputs on the final deliverable notebook, add `"keep_output": true` to its notebook metadata.
- Move anything reusable into `src/undercurrent/` and import it, rather than copying cells between notebooks.
- Two people should not edit the same notebook at once. Say so in the team channel or split the work across notebooks.

## Data and secrets

- Data is not committed. Pull it with code so anyone can reproduce it (see `data/README.md`).
- API keys live in `.env` (gitignored). If a key is ever committed, rotate it right away.

## Dependencies

- CI installs `requirements-dev.txt` pinned by `constraints.txt` (exact versions of the data and test libraries). Change both in the same PR when you add or upgrade a package.

## The point-in-time rule

Only data available on the forecast date may be used: lagged drivers, and combination weights learned from forecasts whose outcomes are already known. Reviewers check this on every PR that touches data or evaluation.

## Issues

Use the Task template. Give each task one owner and a target date.
