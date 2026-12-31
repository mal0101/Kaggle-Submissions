# 10 — Fundraising mechanism & unit economics (Phase 2, frozen design)

Canonical mechanism spec. Numbers live in `src/economics.py` (single source; recompute, don't hand-edit quotes).

## Who pays, for what, how money flows

1. **Sponsor/donor (primary payer):** views a pet page showing predicted adoption wait (urgency), care funding goal, and photo/profile uplift status. Chooses a one-off or monthly micro-sponsorship (simulated sandbox checkout in demo; real hook = sandbox-ready payment link/payment-provider integration by PetFinder, clearly labelled simulated until live).
2. **Rescuer/shelter (premium-tool payer, secondary):** the uplift report (predicted appeal + missing photo flags/fixes + profile checklist) is the "few dollars" premium feature flavour from `03_concept.md`. In the demo this advisory is free to test; monetisation hook is simulated (paywall mock), never a real charge to judges.
3. **Money destination (stated in writeup):** sponsor funds are earmarked per pet (food/vet care during predicted wait) and remit to the listed rescuer/shelter via PetFinder's existing donation rails (the demo simulates the last step only).

## Safeguards against bots/abuse (Impact rubric + Community award substance)

- Demo: rate limit + capped quota + no real payment endpoint; simulated checkout is inert.
- Engagement counting (if live): duplicate-click/crawler filtering mirroring Pawpularity's official derivation (bots/sponsored excluded) — raw engagement is gameable, never count it raw.
- Assumption input `bot_share_filtered = 5%` in economics is a scenario parameter, not a measured rate (labelled in `src/economics.py`).

## Unit economics (per 1,000 active users/month — rubric unit)

Design cost inputs encode the architecture, not vendor quotes: static hosting $0, client-side/precomputed inference $0 → **$0.00/month per 1,000 users under design assumptions** (verify free-tier limits at deployment; server-fallback scenario priced illustratively at $2/1,000 scores in code). Full sensitivity table (conversion 0.5%–10% × gift $3–$20, after 5% bot filter and labelled payment-fee scenario): `reports/phase2_economics.md`. Quote scenarios as scenarios — judges anchor-score realistic maths 4, optimistic maths 1.

Funding-goal sizing: `goal = assumed wait days(class) × assumed care $/day`. Wait midpoints {0:0.5, 1:4, 2:19, 3:60, 4:120} and care $0.50/day (band $0.25–$1.00) are ASSUMPTIONS — no data dictionary in bundle; verify class meanings against the original Adoption Prediction competition page and re-derive care cost from shelter-reported budgets before submission.

## Phase 3 inputs locked here

- Adoption model output = predicted class → urgency + goal (above).
- Pawpularity: **Phase 3 tested image stats — worse than flags-only, flags-only ≈ dummy. NO appeal-score model ships.** The 12 flags are used as a human photo checklist (missing-flag prompts) with no predictive claim. See `reports/phase3_models.md`.
