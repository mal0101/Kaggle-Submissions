# Phase 4 demo export (REAL DATA)

- Distilled logistic (numeric-only, GroupKFold by RescuerID): accuracy 0.3405, MAE 1.1137 (below full HGB 0.382/0.987 — UI labels it a preview).
- Precomputed sample pets in app/data.json: 60 (stratified by predicted class, max 12/class).
- Static app: app/index.html + app.js + style.css; scorer runs client-side from app/model.json.
