# 05 — Data, licence gates, paths

## Starter datasets (optional use) `[K]`

1. **PetFinder.my Adoption Prediction** — 14,993 labelled pet profiles: species, breed, age, health, vaccination, deworming, sterilisation, adoption fee, text descriptions + sentiment metadata, photos + image metadata, historical adoption speed (target name/type to confirm from on-disk data dictionary in Phase 1 — do not assume column names).
2. **Pawpularity Contest** — 9,912 photo records: photos + 12 binary composition flags (focus, eyes, face, near, action, accessory, group, blur, …) + normalised Pawpularity score derived from page-view statistics (official derivation excluded duplicate clicks/crawlers/sponsored profiles).
Bundle metadata: 173,794 files, 3.52 GB, json/jpg/csv, 99 columns (summary line), licence "Subject to Competition Rules" `[K]`. Full per-folder file tree is sign-in/rules-walled: NOT VERIFIED until download.

Expected notebook mount paths (from participant notebook logs) `[K]`:
- `/kaggle/input/competitions/petfinder-ai-fur-good/petfinder-adoption-prediction`
- `/kaggle/input/competitions/petfinder-ai-fur-good/petfinder-pawpularity-score`

Local convention (this repo): `data/petfinder-adoption-prediction/`, `data/petfinder-pawpularity-score/` — **gitignored, never committed** (see `09_...`). Download via Kaggle API after rules acceptance (Phase 0); see `data/README.md` + `src/download_data.py`.

## Licence & use gates (hard rules)

- Competition Data: non-commercial purposes only (participation, Kaggle forums, academic research/education) per Rules §B.4 `[K]`. Do not redistribute to non-participants.
- External data/models: must be publicly/equally accessible at no cost **or** satisfy Reasonableness Standard (§B.6b: host assesses excessive cost/geo-restriction) `[K]`. Host FAQ controlling interpretation: **commercial-use licence required** (CC0, CC BY, MIT, Apache-2.0 examples); **CC BY-NC or "research/academic use only" banned even if free** `[K]`.
- Models trained on starter data may be used in real fundraising systems by PetFinder/shelters `[K]`. Embedded coefficients/weights in a public demo are acceptable per host reply provided raw data is not offered for download and deployment is explained `[K]`.
- Starter photos/info may be used in system + demo video with credit to PetFinder.my; blurring not required; no row limit if reasonable/demonstration-only (small subset recommended). **Do not offer raw datasets for public download** — download/share features judge-only or use public-domain/synthetic photos publicly `[K]`.
- Winners license submission + source (ML and web/mobile code) under OSI-approved licence (Apache-2.0/MIT code, CC BY 4.0 docs) not limiting commercial/nonprofit use (Rules §B.5) `[K]`. Incompatible-licence inputs exempt per §B.5a — but FAQ NC ban still gates *choosing* such inputs. Audit before training, not after winning.

## Absolute prohibitions

- **No scraping/crawling/automated requests to live PetFinder.my website/app/production endpoints; no copying live listings — disqualification** `[K]`. Historical Kaggle-hosted PetFinder datasets are permitted.
- Purely digital fundraising: no physical merchandise, warehousing, delivery logistics `[K]`.

## Synthetic data

Allowed for testing checkout/sponsor flows and appeal A/Bs **if generation is documented** `[K]`. Never present synthetic transactions as real fundraising results.

## Kaggle Notebook compute (platform, not competition-specific) `[K docs]`

12-hour CPU/GPU sessions (9h TPU), 20 GB `/kaggle/working`; weekly GPU quota "30 hours or sometimes higher" per Kaggle docs (page partly stale; P100 retired 15 Sep 2026; token/phone verification required for GPU). Competition-specific judging-run environment (rerun? accelerator? internet?): NOT VERIFIED — design notebook to Save & Run All cleanly within limits regardless.
