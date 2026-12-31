# 04 — Phased plan (backward from deadlines)

Deadlines: entry/team-merger **21 Feb 2027** `[O, verify]`; final submission **28 Feb 2027 23:59 UTC** `[K][O]`; winners anticipated 30 Apr 2027 `[K]`. Demo/writeup must stay online through judging.

## Phase 0 — Verify & unblock (Days 1–3)

- Logged-in Kaggle: confirm 21 Feb deadline on Timeline tab; writeup editor/track selector; rules accepted; starter data (3.52 GB) downloads; GPU phone verification + actual quota/accelerator menu.
- Read host threads: 765979 (welcome/why fundraising), 772118 (FAQ), 772060 (licences), 768581 (photos/payments), 772167 (browser models), 768803 (AI tools).
- Local: Kaggle API credentials in `~/.kaggle/kaggle.json` (never in repo); `.gitignore` for `kaggle.json`/`.DS_Store`/`data/`; dedicated conda env with pinned `requirements.txt`; first tracked files so folder survives clone.

Exit criteria: data on disk (or documented blocker), env reproducible, §08 unverified checklist ticked or scheduled.

## Phase 1 — EDA + baselines (Weeks 1–2) ← CURRENT

- Notebook skeleton running end-to-end from day one: load both starter datasets (local `data/` and Kaggle `/kaggle/input/...` mount paths).
- EDA: target distributions (AdoptionSpeed, Pawpularity), missingness, leakage risks, per-species/breed/colour slices.
- Dumb baselines first (median/mode/mean), then classical models (RF/GBM/logistic as appropriate per target type — confirm target types from data dictionary on disk, do not assume).
- Leakage-safe validation justified for deployment (e.g. grouped splits; random row splits only if justified with no group leakage).
- Error analysis: where baselines fail, slice table. Deliverable: baseline scores other phases must beat.

## Phase 2 — Fundraising mechanism + unit economics (Weeks 2–3, parallel)

- Freeze payer/path: sponsor/donor micro-gift per pet funding goal; rescuer uplift tool. Simulated sandbox checkout (labelled). Anti-bot design (rate limits, duplicate filtering).
- Recomputable economics table: monthly hosting + inference cost **per 1,000 users** (dated prices) vs expected funds/1,000 under low/med/high conversion assumptions + sensitivity. No unseen assumption left unjustified.

## Phase 3 — Model hardening (Weeks 3–5)

- Final cheap models; calibration; "what didn't work" log; limitations (photo-hypothesis caveats, false-confidence handling, bias slices).
- Licence audit: every dataset/model commercial-use compatible; no CC BY-NC / research-only (host FAQ gate).
- Optional documented synthetic-transaction A/B for appeal variants — generation documented, nulls reported.

## Phase 4 — Live system, near-zero (Weeks 5–7)

- Thinnest reliable surface (static-first; same model code path as notebook): starter-pet pages with precomputed predictions + fresh-input prediction form.
- Edge cases: blurry/multi-pet/missing-field/zero-history ⇒ graceful low-confidence response. No secrets in frontend; no raw-data download feature; starter photos only with credit and per FAQ limits.
- Hard demo caps (rate limits/spending caps/quota); entrant bears hosting cost — keep it ~zero.

## Phase 5 — Kaggle notebook final (Week 7)

- Public notebook, Save & Run All clean top-to-bottom; baselines → final → economics → limitations; explicit link to live-system functions. This notebook is 30% of score — write as audit.

## Phase 6 — Writeup + video (Weeks 5–8 drafting; Week 8 finish)

- Writeup ≤1,500 words mapped to rubric: problem, payer/path, simulated hooks, validation, costs, limitations, safeguards.
- Media gallery: cover image, screenshots, YouTube walkthrough **≤3 min** showing fresh input + edge case + cost table. Test demo incognito/mobile.

## Phase 7 — Submit & hold

- Entry/team confirmed before 21 Feb `[verify]`; submit writeup **before 28 Feb 23:59 UTC** (1 Mar 07:59 MYT); demo stays online through judging; weekly liveness checks until winners (~30 Apr 2027).

## Weekly rhythm (solo)

One phase exit criterion per week minimum; update `08_...` status every session; never let notebook, demo, and writeup diverge — single shared model code (`src/`) feeds all three.
