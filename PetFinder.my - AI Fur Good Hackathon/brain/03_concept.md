# 03 — Concept (chosen direction)

Status: **recommended concept, pending final approval in build mode.** Locked entrant constraints (2026-12-31): solo, ML-first (minimal interface permitted because rubric requires a live system), Main Track target, near-zero/static hosting, already joined on Kaggle.

## Concept: Funding-urgency + profile-uplift tool

A rescuer/sponsor-facing fundraising tool built on the two starter datasets:

1. **Urgency model (Adoption Prediction, 14,993 profiles):** predict expected wait / AdoptionSpeed from profile features (species, breed, age, health, vaccination, sterilisation, fee, text/sentiment, photo metadata). Longer predicted wait ⇒ higher funding urgency (more food/vet cost borne by rescuer/shelters).
2. **Appeal model (Pawpularity, 9,912 photos):** predict photo appeal from the 12 binary composition flags (and image metadata where available). Missing flags ⇒ concrete, actionable photo fixes for the rescuer.
3. **Money path:** each pet page shows predicted urgency, a sponsor/donor funding goal sized from predicted wait under *stated* cost assumptions, suggested photo/profile fixes, and a **simulated (sandbox) sponsor/donor checkout**. Rescuer premium flavour: the uplift advice/generator is the "few dollars" tool (Premium Feature overlap). Donor/sponsor flavour: micro-sponsorship of a specific animal's care.
4. **Cheap by design:** classical ML (GBM/RF-style tabular models), precomputed predictions for starter-data pets served statically, instant inference for fresh tabular+flag inputs. No LLM API chain. Client-side/static-first deployment; any server component is a tiny model endpoint with hard caps.

## How it maps to the rubric

- DS & Modeling 30%: two validated models with baselines + error slices; model output *is* the funding goal + advice.
- Impact & Viability 30%: named payers (sponsors/donors; rescuers for uplift tool), explicit activity→money path, bot/abuse safeguards (rate limits, duplicate-engagement filtering).
- Functionality & UX 20%: fresh-input form demoed live; edge cases (blurry/multi-pet/missing fields/zero-history) handled with low-confidence fallback.
- Cost & Margin 10% (+ Budget award): static/precomputed/classical ⇒ near-zero marginal cost; recomputable cost-per-1,000 table.
- Writeup & Video 10%: 3-min video shows fresh input + edge case + cost table; limitations stated.

## Interface decision

A thin interface is **required to score** (Functionality 20%; Top-100 gate is the demo video; live system must connect cleanly to notebook model). Keep it minimal and reliable; allocate ~35% of remaining time to interface/video, ~65% to notebook/model/economics. Solo scope rule: one page flow (pet → predict → fixes → sponsor), no accounts/social features in v1.

## Alternatives considered and parked

- Pure engagement-points/creator game: bot-filtering burden high, ML story weaker (Community lane only).
- LLM donor-copy generator: "unbenchmarked prompts" is an explicit anchor-2 failure; inference cost hurts Cost rubric.
- Lost-pet re-ID/matching as core: off-brief (fundraising, not matching); would need false-match safeguards and still lacks a money path. Acceptable only as a minor paid-feature hook, not the product.

## Evidence honesty rules for this concept

- Photo-quality effects in shelter literature are real but contradictory in detail (e.g. eye contact/standing help in some studies; kennel-background/mouth-closed findings elsewhere). Present fixes as locally validated hypotheses from Pawpularity data, not universal laws.
- "Name one animal + photo ⇒ donations rise" (identifiable-victim effect) is **mixed** for animals in published studies. Do not claim it as proven. If appeal variants are A/B-tested on documented synthetic logs, report results including nulls.
- Breed/colour can encode bias (breed-label removal shortened stays in studies; coat-colour findings mixed). Audit error slices by breed/colour/species; do not let the urgency model systematically deprioritise a group without surfacing it.
- Test with friends/community only. Host guidance: do **not** contact Malaysian shelters/rescuers for testing/feedback (no capacity; feedback is not a judging criterion) `[K]`.
