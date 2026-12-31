# 02 — Objective, rubric, tracks

## Objective (verbatim substance) `[K]`

"Build a working digital fundraising system backed by data science or machine learning to help PetFinder.my, shelters, and individual rescuers effectively raise money online." Product may be a standalone website/mobile app **or** an add-on component/plugin/service integrating with PetFinder.my. Models may be classical ML, statistical models, computer vision, recommenders, or LLMs — as long as they do real work in the product. Transform "everyday pet-lover moments into steady funding for food, rescue, and vet care."

Host "Why fundraising?" (discussion 765979) `[K]`: finding homes is only half of rescue; food/vaccines/sterilisation/vet care must be paid for; most rescuers pay out of pocket; shelters have little time for supply drives/grants; a lonely Donate button rarely sparks giving, donor fatigue is real; many AI tools cost more to run than they raise. Desired entries: **Innovative, Real, Affordable, Safe (bots/abuse)**.

**Not this competition's brief:** lost-pet matching/re-ID, adoption matching, fake-listing detection, shelter-ops software. Those are existing PetFinder services or earlier-competition topics. Do not build them as the core product (see `03_concept.md`).

## Judging rubric — 100 points `[K]`

Each category graded 0–4, scaled (grade ÷ 4 × weight). Judges: PetFinder.my + Kaggle reviewers. Panel composition listings conflict (5-person organiser list vs 3-person Kaggle excerpt) — NOT VERIFIED as final; design for rubric text.

| Category | Weight | Judges look for |
|---|---:|---|
| Data Science & Modeling | 30% | DS/ML solves a real part of the product, not bolted on. Notebook: sound validation, sensible baselines, honest error analysis. Classical ML / statistical / CV / recommenders / LLMs all acceptable. |
| Impact & Viability | 30% | System can raise meaningful funds in practice; viable path user activity → funding; realistic reasons for users/pet owners/sponsors to pay; practical bot/abuse safeguards. |
| Functionality & UX | 20% | Works reliably on new inputs; intuitive UX; connects cleanly to notebook model/analysis; handles edge cases without breaking. |
| Operating Cost & Margin | 10% | Cost PetFinder/shelters/rescuers can afford. Judges compare hosting+inference cost per 1,000 users vs expected funds raised. Cheap classical models, cached outputs, client-side inference score higher than expensive API chains. |
| Writeup & Demo Video | 10% | Clear problem/method/costs/validation/limitations + demo video ≤3 min. Flashy editing = no extra points. |

Score anchors `[K]`: 4 Excellent = strong quantitative validation, reliable live system on new inputs, realistic costs. 3 Good = solid code/validation, workable unit economics, minor gaps. 2 Average = thin validation (untested heuristics/unbenchmarked prompts) or holes in revenue/cost assumptions. 1 Poor = bolted-on analytics, flaky demo, unrealistic fundraising maths. 0 Fail = missing required evidence, broken demo, no real analytical work.

**Process `[K]`:** reviewers screen all eligible entries **on demo videos** to shortlist Top 100 for technical checks, then score shortlisted entries across all five categories. ⇒ The 3-minute video is a gate. It must show the working system on fresh inputs a judge can replicate.

## Tracks / awards `[K][O]`

Single submission, automatically considered for all:

- **Main Track ($20k/$10k/$5k)** — highest overall rubric score.
- **Budget Deployment Award ($5,000)** — highest-scoring overall system with near-zero inference/hosting cost (classical ML, browser ONNX/WebGPU, static hosting) runnable affordably without sacrificing quality.
- **Community Engagement Award ($5,000)** — best data-backed system turning verified community engagement/everyday actions/creator content into funding, **including bot/abuse filtering**.
- **Premium Feature Award ($5,000)** — best digital tool/premium feature owners willingly pay/donate a few dollars to use (examples given: pet health tracker, photo tool, adoption page builder, game).

Our target: **Main Track first** (balanced rubric strength); Budget naturally overlaps given near-zero design. See `03_concept.md`.
