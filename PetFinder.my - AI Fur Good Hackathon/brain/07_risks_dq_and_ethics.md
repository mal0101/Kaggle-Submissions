# 07 — Risks, disqualification traps, ethics

## Disqualification / zero-score traps (check at every gate)

- Scraping, crawling, automated requests to, or copying live listings from PetFinder.my site/app/endpoints. (Historical Kaggle-hosted datasets OK.)
- Physical merchandise / warehousing / delivery logistics in the fundraising design.
- App/site with no real DS/ML behind it; demo disconnected from attached Notebook; demo broken/flaky on fresh inputs; demo offline during judging.
- API keys/passwords/credentials in Writeup or attached Notebook (auto-public after deadline).
- CC BY-NC / research-only external data or pretrained models (host FAQ gate), even if free.
- Offering raw starter datasets/photos for public download (judge-gate the feature or use public-domain/synthetic photos publicly).
- Private code/data sharing outside the team during the competition.
- Claiming shelter/PetFinder testing/partnerships that didn't happen; host says do not contact shelters/rescuers to test — test within own community/friends instead `[K]`.

## Score-killer patterns (rubric anchors 0–2)

- Untested heuristics / unbenchmarked LLM prompts presented as the model.
- Fundraising maths with no stated conversion/cost assumptions or sensitivity (cost per 1,000 users must be recomputable).
- Engagement mechanics with no bot/abuse filtering (also loses Community award eligibility in substance).
- Expensive API-chain inference with no caps/caching/client-side alternative (loses Cost 10% + Budget award).

## Model & product ethics (design requirements, not decoration)

- **Bias slices mandatory:** report errors/performance by species, breed group, colour, age. Literature: removing pit-bull-type breed labels shortened stays (~−37% median in one replication); black-coat effects are mixed across studies. A model that learns "hard-to-adopt ⇒ low-value" must surface, not entrench, that pattern. Funding goals must not systematically starve long-waiting/unphotogenic pets.
- **Photo advice humility:** global photo quality mattered most in Lampe & Witte (2015); Picture Perfect Pups (2020) partly contradicts specific-trait rules. Ship advice as validated-on-our-data hypotheses with Pawpularity evidence attached.
- **Confidence honesty:** low-confidence / missing-input cases must say so in UI + notebook. No confident-sounding urgency score for zero-history pets.
- **Donation psychology honesty:** identifiable-single-animal appeals do not reliably beat statistical/group appeals in animal-charity experiments (Thomas-Walters & Raihani 2017 null for WWF; Faunalytics null). Test, don't assert.
- **Language/accessibility (Malaysia):** Malay is official/national language; Mandarin/Tamil freely used; English dominates trade/industry `[MY gov portal]`. PetFinder app listing states English. Language distribution of PetFinder listings/donors: NOT VERIFIED — measure from data or state assumption; EN+BM UI is a tested stretch goal, not a claim.
- **Scam surface:** Malaysia saw Jan 2024 fake-QR donation scams (RM1–20 transfers freezing NGO accounts) `[news]`. Simulated payments must look clearly simulated; never render a real-looking QR/payment handle for a shelter.
- **Privacy:** no exact owner location pins, no contact exposure in demo data; starter photos used only per FAQ (credit, demonstration-reasonable, no public raw download).

## Operational risks (solo, near-zero)

- Static/precomputed demo rots if links expire —liveness check weekly through judging; no expiring free-tier surprises without fallback.
- 3.52 GB starter bundle locally vs Kaggle mount: keep notebook paths portable (`/kaggle/input/...` fallback to `data/`), subset photos for local EDA.
- Notebook must Save & Run All within platform limits (12h cap; aim ≪1h) with no local-only files/credentials.
