# brain/ — PetFinder.my AI Fur Good: documentation & context

This folder is the single source of truth for staying on track. Read this index first, then the file relevant to the current phase. Update `08_status_decisions_and_unverified.md` after every work session — do not rely on chat history.

## Index

| File | Contents | When to read |
|---|---|---|
| `01_competition_facts.md` | Verified facts: dates, prizes, eligibility, teams, starter data, licences | Before any decision about rules |
| `02_objective_rubric_and_tracks.md` | Objective, 100-pt rubric (30/30/20/10/10), score anchors, 3 category awards | When designing product/model/economics |
| `03_concept.md` | Chosen concept: funding-urgency + profile-uplift tool; why; alternatives parked | Before building anything |
| `04_phased_plan.md` | Phases 0–7, backward from 21 Feb / 28 Feb 2027 deadlines | Planning/scheduling every week |
| `05_data_and_licences.md` | Starter datasets, expected paths, licence gate (commercial use only), no-scraping rule | Phase 1 onward |
| `06_submission_requirements.md` | Writeup (≤1,500 words), notebook, live demo, media/video, credential handling | Phases 5–7 (draft outline in Phase 2) |
| `07_risks_dq_and_ethics.md` | Disqualification traps, score-killers, bias/ethics notes | Every phase gate |
| `08_status_decisions_and_unverified.md` | Living log: decisions locked, current status, blockers, NOT-VERIFIED checklist | Update after every session |
| `09_local_workspace.md` | Repo layout, git state, env conventions, known gaps in sibling folders | When touching files/git |
| `10_fundraising_mechanism_and_economics.md` | Who pays, money flow, safeguards, cost/1,000-users assumptions | Phases 2–6, writeup |
| `11_submission_checklist.md` | Entrant-only deploy/record/submit steps, hard gates | Phase 7 / submission day |

## Evidence labels used across brain/

- `[K]` Kaggle competition text retrieved via search-index excerpts of the Kaggle URLs (direct fetch returns only the JS shell/title — Kaggle body pages were not directly fetchable).
- `[O]` Organiser page `petfinder.my/AIFurGood` via search-index (direct fetch: HTTP 403).
- `[L]` Local audit of this machine/repo on 2026-12-31.
- `NOT VERIFIED` — not retrieved from an authoritative source. Never treat as fact; resolve via logged-in Kaggle (see checklist in `08_...`).

## Current snapshot (2026-12-31)

- Competition: **ongoing**. Started 15 Dec 2026. Entry & team merger **21 Feb 2027** `[O]` (verify on Kaggle Timeline — see `08_...`). Final submission **28 Feb 2027, 23:59 UTC** `[K][O]`. Winners anticipated 30 Apr 2027 `[K]`.
- Team: **solo entrant, already joined on Kaggle (web)**. ML-first; minimal interface allowed because rubric requires it. Target: Main Track, near-zero/static hosting.
- Local state at start of work: folder was empty `[L]`; no Kaggle API credentials configured locally `[L]`; conda `base` (Python 3.12.7, pandas/sklearn present) available `[L]`.
- Phase in progress: **Phase 1** (EDA + baselines). See `08_...` for live status.
