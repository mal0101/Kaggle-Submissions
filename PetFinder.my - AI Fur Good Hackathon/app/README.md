# app/ — live demo (Phase 4, static)

Near-zero-cost static demo: `index.html` + `style.css` + `app.js` + `data.json`
(precomputed Phase 3 HGB predictions for 60 sample pets) + `model.json`
(distilled logistic preview scorer, runs client-side). Simulated checkout
only — no real payments, accounts, or network calls beyond local JSON.

## Run locally

```bash
python3 -m http.server 8765 --directory app   # then open http://127.0.0.1:8765/
```

(fetch of JSON fails under `file://` — serve over http.)

## Deploy (entrant step — not done by agent)

Deploy the `app/` folder to any static host free tier (e.g. GitHub Pages from
this repo's `app/` folder, Netlify/Vercel drop). Before submitting: confirm the
host's free-tier limits still support the $0 design assumption in
`brain/10_...`, keep the URL alive through judging (~30 Apr 2027), and paste the
URL into the Kaggle Writeup. Do not add secret keys to this folder.

## Regenerate data

`python src/export_demo.py` (from competition root, `petfinder` env) retrains
and rewrites `data.json`/`model.json`; CV for the preview scorer is in
`reports/phase4_demo.md`.
