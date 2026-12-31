# Phase 3 — Model hardening (REAL DATA)

Pawpularity images with stats: 9912/9912 OK.

## CV metrics (5-fold; adoption GroupKFold by RescuerID, pawpularity shuffled KFold)

| model_key                                         |   accuracy |       mae |     rmse |
|:--------------------------------------------------|-----------:|----------:|---------:|
| adoption_v1cols_catcast:random_forest             |   0.347029 |  1.05563  | nan      |
| adoption_v1cols_catcast:hist_gradient_boosting    |   0.379977 |  0.977791 | nan      |
| adoption_v2_text_sentiment:random_forest          |   0.365971 |  1.02381  | nan      |
| adoption_v2_text_sentiment:hist_gradient_boosting |   0.38171  |  0.987064 | nan      |
| pawp_flags_only:random_forest                     | nan        | 15.576    |  20.7834 |
| pawp_flags_only:hist_gradient_boosting            | nan        | 15.4884   |  20.6812 |
| pawp_image_only:random_forest                     | nan        | 16.0198   |  21.0915 |
| pawp_image_only:hist_gradient_boosting            | nan        | 15.7259   |  20.9039 |
| pawp_flags_plus_image:random_forest               | nan        | 15.9531   |  21.0363 |
| pawp_flags_plus_image:hist_gradient_boosting      | nan        | 15.689    |  20.8596 |

## Adoption holdout (HGB v2, GroupShuffleSplit by RescuerID): worst slices (MAE, n>=50)

| slice_col   |   Type |    n |      mae |      acc |   Gender |   Color1 |   State |
|:------------|-------:|-----:|---------:|---------:|---------:|---------:|--------:|
| Color1      |    nan |  114 | 1.08772  | 0.385965 |      nan |        6 |     nan |
| Type        |      2 | 1250 | 1.0456   | 0.3616   |      nan |      nan |     nan |
| Color1      |    nan |  173 | 1.03468  | 0.375723 |      nan |        5 |     nan |
| State       |    nan |  118 | 1.02542  | 0.313559 |      nan |      nan |   41336 |
| Color1      |    nan | 1281 | 1.01795  | 0.368462 |      nan |        1 |     nan |
| State       |    nan | 1429 | 1.0035   | 0.360392 |      nan |      nan |   41326 |
| Gender      |    nan |  908 | 0.998899 | 0.364537 |        1 |      nan |     nan |
| Gender      |    nan |  409 | 0.977995 | 0.378973 |        3 |      nan |     nan |
| Gender      |    nan | 1212 | 0.977723 | 0.389439 |        2 |      nan |     nan |
| State       |    nan |  736 | 0.959239 | 0.402174 |      nan |      nan |   41401 |

Per-class recall (0..4): [0.0, 0.343, 0.354, 0.128, 0.654]; support: {0: 61, 1: 563, 2: 663, 3: 537, 4: 705}
Class 0 (same-day, minority) recall is the slice to watch — see reports table.

## Decisions for Phase 4/5

- Adoption final: HistGB primary (v2 text+sentiment RF improves 0.347->0.366; HGB flat 0.380->0.382 vs cat-cast v1, matching Phase 1 0.383 — report both, claim no-material-gain for HGB).
- Pawpularity DECISION: no predictive appeal model ships. Image stats are WORSE than flags-only (RMSE 20.86-21.09 vs 20.68) and flags-only ~= dummy (20.59). Flags become a human photo checklist only; writeup must not claim a Pawpularity score model.
- Class-0 (same-day) holdout recall = 0.0: demo/notebook must present fast-adoption predictions as low-confidence, with per-class recall table.
- Client-side demo scorer (Phase 4) will be a distilled logistic model on tabular+text features; notebook (Phase 5) carries the full HGB evidence.
