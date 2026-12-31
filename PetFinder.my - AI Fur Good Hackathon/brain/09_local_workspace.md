# 09 — Local workspace (this repo)

Repo root: `Kaggle-Submissions/` (github.com/mal0101/Kaggle-Submissions.git, branch `main`) `[L]`. This competition folder: `PetFinder.my - AI Fur Good Hackathon/` (spaces + dot in name — always quote paths).

## State at project start (2026-12-31 audit) `[L]`

- Competition folder was **completely empty** (0 entries, not tracked by git — git ignores empty dirs; needs first tracked file, now provided by `brain/` etc.). No data, notebook, README, env file, or .gitkeep existed.
- Siblings: `Titanic/` (complete clean notebook), `Housing-Prices/` (notebook ends in stored ValueError), `NLP-With-Disaster-Tweets/` (in-progress, stored error; only sibling with README). Pattern: one folder + one notebook + `data/`.
- Root `README.md` promises per-folder README, gitignored data + download scripts, Git LFS models, per-competition conda envs. Reality in siblings: data CSVs tracked, no LFS (`.gitattributes` absent), envs exist only as kernelspec names. **This project fixes those gaps**: data gitignored + download script, pinned requirements/environment, committed README/brain docs.
- Root `.gitignore` (stock Python template) had no `kaggle.json`/`.DS_Store`/`data/` rules and `.DS_Store` files were tracked. Phase 1 scaffolding adds a competition-local `.gitignore` (plus parent fix only if entrant approves touching shared files).

## Layout created for this project

```
PetFinder.my - AI Fur Good Hackathon/
├── brain/        # documentation & context (this folder) — read first
├── notebooks/    # Phase 1 EDA/baselines notebook (local twin of future Kaggle notebook)
├── src/          # shared model/data code used by notebook + live system (single source of truth)
├── app/          # live demo system (Phase 4; placeholder README until then)
├── data/         # gitignored starter data (download script + README only)
├── reports/      # EDA/baseline outputs (small tables/figures; no raw data)
├── requirements.txt
└── .gitignore    # local: kaggle.json, data/, .DS_Store, checkpoints
```

## Conventions

- Code lives in `src/`; notebook imports from `src/` locally and inlines/copies equivalents for Kaggle (Kaggle notebook must be self-contained end-to-end — keep a standalone Kaggle version in Phase 5; do not assume `src/` exists on Kaggle).
- One conda env per competition (entrant convention): env name **`petfinder`**, Python 3.12, pinned in `requirements.txt` (+ `environment.yml` if created). System `python3` (3.13, no pandas) must not be used.
- Never commit: `kaggle.json`/tokens, raw datasets/photos, model binaries > git-friendly size (no LFS configured — keep demo model tiny/classical or precomputed tables), `.DS_Store`.
- Commit messages: short stage labels (entrant style: "eda: …", "phase1: baselines …").

## Git

Record here after first commit: branch, first commit hash, remote unchanged. Until entrant says commit, leave files uncommitted and listed in `08_...`.
