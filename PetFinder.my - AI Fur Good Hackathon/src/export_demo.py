"""Phase 4 export: precomputed sample predictions + distilled client-side scorer.

Full model (notebook evidence): HistGradientBoosting on v2 features.
Demo fresh-input scorer: multinomial LogisticRegression on NUMERIC features
only (codes as numbers + text stats), exported as JSON coefficients so the
static JS app scores in-browser at $0 marginal cost. Its CV accuracy/MAE is
printed + written to reports/phase4_demo.md — expect it BELOW the HGB model;
the UI labels it a lightweight preview, never the full model.

Sample pets: stratified-by-predicted-class sample of starter rows, exported
with coded display fields only (no PetID, Name, or Description text).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, mean_absolute_error
from sklearn.model_selection import GroupKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import baselines as bl  # noqa: E402
from src import data_paths as dp  # noqa: E402
from src.economics import WAIT_DAYS, Assumptions, funding_goal_usd  # noqa: E402
from src.features import build_adoption_v2  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app"
ADOPTION_DIR = ROOT / "data" / "petfinder-adoption-prediction"
NUMERIC_FEATURES = ["Type", "Age", "Breed1", "Breed2", "Gender", "Color1", "Color2", "Color3",
                    "MaturitySize", "FurLength", "Vaccinated", "Dewormed", "Sterilized", "Health",
                    "Quantity", "Fee", "State", "VideoAmt", "PhotoAmt",
                    "DescCharLen", "DescWordCount", "DescExclaim", "HasName", "NameLen"]


def main() -> int:
    found = dp.find_dataset_csvs()
    if not found.get("adoption"):
        print("ERROR: adoption data not found (run src/download_data.py).", file=sys.stderr)
        return 2
    df, target = dp.load_adoption(found["adoption"])
    v2 = build_adoption_v2(df, ADOPTION_DIR / "train_sentiment")
    v2_cols = [c for c in v2.columns if c not in {"PetID", "Name", "Description", "RescuerID", target}]
    numeric_v2 = [c for c in v2_cols if not (bl.pd.api.types.is_string_dtype(v2[c]) or str(v2[c].dtype) == "category")]
    categorical_v2 = [c for c in v2_cols if bl.pd.api.types.is_string_dtype(v2[c]) or str(v2[c].dtype) == "category"]

    # Distilled logistic on numeric features (codes as numbers) — CV first.
    Xn = v2[NUMERIC_FEATURES].apply(pd.to_numeric, errors="coerce")
    y = v2[target].astype(int)
    groups = v2["RescuerID"]
    cv = list(GroupKFold(n_splits=5).split(Xn, y, groups=groups))
    logi = Pipeline([("scaler", StandardScaler()), ("m", LogisticRegression(max_iter=1000))])
    scores = cross_validate(logi, Xn.fillna(Xn.median()), y, cv=cv, scoring=["accuracy", "neg_mean_absolute_error"])
    logi_acc = float(scores["test_accuracy"].mean())
    logi_mae = float(-scores["test_neg_mean_absolute_error"].mean())

    # Fit distilled model on all rows; export scaler + coefficients for JS.
    medians = Xn.median()
    scaler = StandardScaler().fit(Xn.fillna(medians))
    clf = LogisticRegression(max_iter=1000).fit(scaler.transform(Xn.fillna(medians)), y)
    model_json = {
        "note": "Distilled client-side preview scorer (numeric features only). Full HGB model + validation in Kaggle notebook.",
        "features": NUMERIC_FEATURES,
        "medians": {c: float(medians[c]) for c in NUMERIC_FEATURES},
        "scaler_mean": [float(x) for x in scaler.mean_],
        "scaler_scale": [float(x) for x in scaler.scale_],
        "classes": [int(c) for c in clf.classes_],
        "coef": [[float(x) for x in row] for row in clf.coef_],
        "intercept": [float(x) for x in clf.intercept_],
        "cv_accuracy": round(logi_acc, 4),
        "cv_mae": round(logi_mae, 4),
    }
    (APP / "model.json").write_text(json.dumps(model_json, indent=1), encoding="utf-8")

    # Full HGB for precomputed sample predictions.
    pipe = Pipeline([("pre", bl._preprocessor(numeric_v2, categorical_v2)),
                     ("m", HistGradientBoostingClassifier(random_state=42))])
    pipe.fit(v2[v2_cols], y)
    pred = pipe.predict(v2[v2_cols])
    proba = pipe.predict_proba(v2[v2_cols])
    a = Assumptions()
    sample_idx: list[int] = []
    rng = np.random.default_rng(7)
    for cls in range(5):
        idx = np.where(pred == cls)[0]
        take = rng.choice(idx, size=min(12, len(idx)), replace=False) if len(idx) else []
        sample_idx.extend(int(i) for i in take)
    pets = []
    for rank, i in enumerate(sorted(sample_idx), start=1):
        row = v2.iloc[i]
        cls = int(pred[i])
        pets.append({
            "display_id": f"Pet {rank:03d}",
            "type_code": int(float(row["Type"])) if pd.notna(row["Type"]) else None,
            "age_months": int(float(row["Age"])) if pd.notna(row["Age"]) else None,
            "gender_code": int(float(row["Gender"])) if pd.notna(row["Gender"]) else None,
            "color1_code": int(float(row["Color1"])) if pd.notna(row["Color1"]) else None,
            "photo_amt": float(row["PhotoAmt"]) if pd.notna(row["PhotoAmt"]) else None,
            "predicted_class": cls,
            "assumed_wait_days": WAIT_DAYS[cls],
            "funding_goal_usd": funding_goal_usd(cls, a),
            "confidence": round(float(np.max(proba[i])), 3),
        })
    (APP / "data.json").write_text(json.dumps({"pets": pets, "note": "Precomputed Phase 3 HGB predictions on starter-data sample. Funding goals use labelled Phase 2 assumptions."}, indent=1), encoding="utf-8")

    (ROOT / "reports" / "phase4_demo.md").write_text(
        "# Phase 4 demo export (REAL DATA)\n\n"
        f"- Distilled logistic (numeric-only, GroupKFold by RescuerID): accuracy {logi_acc:.4f}, MAE {logi_mae:.4f} "
        "(below full HGB 0.382/0.987 — UI labels it a preview).\n"
        f"- Precomputed sample pets in app/data.json: {len(pets)} (stratified by predicted class, max 12/class).\n"
        "- Static app: app/index.html + app.js + style.css; scorer runs client-side from app/model.json.\n",
        encoding="utf-8",
    )
    print(f"distilled logistic CV acc={logi_acc:.4f} mae={logi_mae:.4f}")
    print(f"exported {len(pets)} sample pets -> app/data.json, app/model.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
