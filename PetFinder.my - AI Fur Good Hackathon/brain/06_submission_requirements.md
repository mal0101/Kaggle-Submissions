# 06 — Submission requirements (how judging sees us)

Source: Kaggle overview Submission Requirements + Required Attachments `[K]`.

## Vehicle

- **One Kaggle Writeup per team, ≤1,500 words**, submitted via the competition Writeups tab ("New Writeup" → Submit). Editable/unsubmittable until deadline; **unsubmitted drafts are not judged**. One submission per team `[K]`.
- No `submission.csv`, no file-upload competition submission, no email/Google-Form route was described in retrieved competition pages. (Kaggle platform docs DO describe track selection in the Writeup editor generally — whether this editor shows a track choice is NOT VERIFIED; host says category eligibility is automatic, see `08_...`.)

## Required attachments (all four)

1. **Media Gallery** — cover image, product screenshots, YouTube walkthrough video **≤3 minutes**.
2. **Public Kaggle Notebook** — attached under Project Files; must run end-to-end with the data analysis/ML behind the system. Private attached notebooks/datasets become public automatically after deadline.
3. **Public Project Link** — live working system (site/app/add-on/plugin/service) kept online through judging; **plus public GitHub repo if system code lives outside the Notebook**. Gated/judge-only access allowed if needed to protect paid API usage.
4. **Project Writeup content** — who pays and how money reaches PetFinder.my/shelters/rescuers; which payment/sponsor hooks are simulated; how model was validated in Notebook; estimated monthly hosting + inference cost **per 1,000 active users** vs expected funds raised.

## Eligibility-to-be-scored gates `[K]`

1. Working system judges can test on fresh inputs (paid APIs: demo video + gated/judge-only link acceptable).
2. Public end-to-end Notebook with modelling behind it — apps/sites with no DS/ML behind them are not eligible.
3. Purely digital fundraising; never scrape/query live PetFinder.my.
4. Writeup ≤1,500 words incl. ≤3-min video + cost-per-1,000-users estimate.

## Credentials & secrets `[K]`

- **Never** put API keys, passwords, or private credentials in Writeup or attached Notebook (auto-public after deadline).
- Recommended demo protection: public access + rate limits / hard API spending caps / capped quota. Entrant is responsible for securing demo and managing hosting/API costs.
- If judge-only credentials are unavoidable: separate **private** Kaggle Notebook shared as collaborator with `andykoh` (Mongrel Jedi) and `martynaplomecka`, **not attached** to Writeup; link it from Writeup instead. Our near-zero public design should avoid needing this.

## Payments `[K]`

Live payment processing not required; sandbox/simulated clearly labelled (Stripe test mode + mock dashboard confirmed acceptable by Kaggle staff, discussion 768581).

## Reproducibility expectations `[K]`

Winning description must let a reader reproduce the approach (architecture/preprocessing/loss/training/hyperparameters) + repo link with complete instructions; delivered code includes training + inference + computational-environment description. FAQ: self-trained-model winners supply weights + docs so PetFinder can run/maintain/fine-tune/retrain without private frameworks or retraining a large base model from scratch.

## Code sharing / AI tools `[K]`

No private sharing outside the team during competition; sharing must be public via Kaggle forums/notebooks. Generative-AI coding assistants allowed (Claude/Codex/Gemini named); Writeup must explain solution and entrant must be able to explain code/logic; winners may be asked to document AI use.
