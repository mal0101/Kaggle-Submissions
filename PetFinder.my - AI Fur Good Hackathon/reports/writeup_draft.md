=== WRITEUP BEGIN (paste into Kaggle Writeup; limit 1,500 words) ===

# Sponsor-a-Pet by predicted wait: turning a lonely Donate button into a sized, specific ask

**Live demo:** [TODO entrant: paste deployed static-demo URL]
**Code:** [TODO entrant: paste public GitHub URL — system code lives in `app/`, modelling in attached notebook]
**Video:** [TODO entrant: paste YouTube ≤3-min walkthrough URL]

## Problem and product

Finding a home is only half of rescue; food and vet care during the wait must also be paid for, usually by rescuers out of pocket. Generic donate buttons do not tell a supporter what their money covers. Our system shows each pet with a **predicted adoption-wait class**, a **funding goal sized from that wait**, and a photo checklist. A supporter sponsors a specific animal toward that goal (simulated sandbox checkout in the demo; live deployment would hand off to PetFinder's existing donation rails). Rescuers get the same prediction plus missing-photo prompts. AI does load-bearing work: no model, no goal, no prioritisation.

## Data and methods

We used the optional starter datasets (no live-site data; nothing scraped). Adoption Prediction: 14,993 labelled profiles, 24 columns. Pawpularity: 9,912 photos, 12 binary composition flags, page-view-derived score. Detected columns and all targets were confirmed from the downloaded files.

**Adoption-wait model.** Target AdoptionSpeed (classes 0–4). Features: Phase 1 tabular profile fields, then Phase 3 additions — description/name text statistics and per-pet sentiment aggregates (mean/max score, mean magnitude, sentence count from bundle sentiment files); code columns (type, breed, colour, state…) cast as categoricals with median/mode imputation and one-hot encoding. Validation is **GroupKFold by RescuerID** (5 folds): the same rescuer's pets never appear in both train and test, avoiding profile-style leakage. Five-fold CV: majority-class dummy accuracy 0.265 / MAE 1.430 (ordinal distance); RandomForest 0.359 / 1.032; HistGradientBoosting **0.383 / 0.984**. Adding text+sentiment improved RandomForest (0.347→0.366 on matched columns) but was flat for HistGradientBoosting (0.380→0.382), so we claim no material gain there and report both.

**Pawpularity appeal model — tested and rejected.** Flags-only HistGB RMSE 20.68 vs dummy-mean 20.59; cheap global image statistics (brightness, contrast, gradient sharpness, colourfulness on thumbnails) alone 20.90 and flags+images 20.86 — worse. Image statistics were computed for all 9,912 photos. Conclusion: no appeal-score model ships. The demo instead shows the 12 flags as a human photo checklist with missing-item prompts and explicitly makes no score claim.

**Demo scorer.** Fresh-input scoring in the static demo uses a distilled multinomial logistic preview on numeric features only (CV accuracy 0.341 / MAE 1.114, GroupKFold), exported as JSON coefficients and run client-side. It is labelled a preview in the UI; the attached notebook holds the full HistGB model and validation. Sample-pet cards use precomputed full-model predictions.

## Error analysis and limitations

A grouped holdout (HistGB v2) reached accuracy 0.379 / MAE 0.985. Per-class recall was [0.00, 0.34, 0.35, 0.13, 0.65] for classes 0–4: the model **never predicts same-day adoption** (class-0 support is only ~3% of data), so fast predictions must be treated as low-confidence — the demo states this. Worst MAE slices (n≥50): Type code 2 (MAE 1.046) and Color1 code 6 (1.088, small n). Slice tables by type/gender/colour/state are in the notebook; funding goals must not be read as pet value, and rescuers should review long-wait predictions for additional support rather than deprioritisation. Photo-checklist advice is a prompt list, not validated causal guidance: shelter-photo literature is mixed on which specific traits help.

## Who pays, safeguards, and money flow

Sponsors/donors pay micro-gifts toward a named pet's goal; rescuers are the secondary users of the prediction/checklist (premium-tool flavour). Demo payments are **simulated and inert** (no card fields, no network payment calls). For live use, engagement counting must filter duplicates/crawlers — mirroring Pawpularity's own derivation, which excludes bots and sponsored profiles — plus rate limiting and capped demo quotas. The static demo collects nothing and sends nothing.

## Operating cost and margin (per 1,000 active users/month)

Design: static hosting, precomputed predictions for listed pets, client-side scoring for fresh inputs, no LLM/API chain. Under those design assumptions hosting is $0/month (free static tier — verify limits at deployment) and inference is $0 per 1,000 fresh scores (user-device compute), i.e. **$0.00 design cost per 1,000 users/month**, with an illustrative server-fallback scenario priced separately in code. Revenue is presented only as scenarios, never forecasts: at a labelled 3% sponsor conversion, $5 average gift, and 5% filtered invalid engagement, gross funds are $142.50 per 1,000 users ($129.82 after an illustrative 2.9% + $0.30 payment-fee scenario — verify local pricing). Sensitivity from 0.5% conversion × $3 to 10% × $20 is tabulated in the notebook/repo. Funding goals use labelled assumptions (wait-day midpoints by class × $0.50/day care cost, band $0.25–$1.00) that must be verified against the original competition dictionary (absent from the bundle) and shelter budgets before live use.

## Why this fits PetFinder's constraints

Cheap classical models over expensive API chains, cached/precomputed outputs, invented-nothing data use (starter data with credit; coded display fields only in the demo — no names, descriptions, or photos republished), and honest negative results. If PetFinder adopts it, the notebook + repo provide training/inference code and environment to retrain without private frameworks.

=== WRITEUP END ===

## Entrant checklist (do not paste)
- [ ] Deploy `app/` to static host; paste URL above + into Kaggle notebook cell 1.
- [ ] Record ≤3-min YouTube walkthrough from `reports/video_script.md`; paste URL.
- [ ] Confirm GitHub repo is public; paste URL.
- [ ] Word count between BEGIN/END must stay ≤1,500 (verify after URL edits).
- [ ] Verify wait-day class meanings + payment/hosting prices before final submit.
- [ ] Cover image + screenshots for Media Gallery (capture from live demo).
