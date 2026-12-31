# data/ — local starter data (gitignored)

Downloaded competition data lives here and is **never committed** (competition-data
licence: non-commercial participation/research only; do not redistribute).

Expected layout after download:

```
data/
├── petfinder-adoption-prediction/     # 14,993 labelled profiles (Kaggle metadata)
│   └── train.csv (+ test/metadata/photos folders if bundled)
└── petfinder-pawpularity-score/       # 9,912 photo records
    └── train.csv
```

Exact filenames/columns are confirmed at runtime by `src/data_paths.py`
(discovery-first: it lists what it found instead of assuming column names).

## How to download

Requires Kaggle auth in the `petfinder` env (Phase 0 blocker — see
`brain/08_status_decisions_and_unverified.md`):

```bash
conda activate petfinder
kaggle auth login            # OAuth flow (kaggle 2.2.6), OR
# export KAGGLE_API_TOKEN=<token from https://www.kaggle.com/settings/api>
python src/download_data.py  # downloads competition bundle into data/
```

Never put a token in this repo. `data/` contents are matched by `.gitignore`.

## On Kaggle

Notebooks mount the competition at
`/kaggle/input/competitions/petfinder-ai-fur-good/petfinder-adoption-prediction`
and `.../petfinder-pawpularity-score` (participant-log evidence `[K]`).
`src/data_paths.py` searches Kaggle mounts and local `data/` automatically.
