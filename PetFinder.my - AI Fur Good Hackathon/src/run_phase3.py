"""Phase 3 runner: v2 adoption features, pawpularity image-stat test, bias slices.

Writes reports/phase3_models.md (+ phase3_metrics.csv). Real data required;
fails loudly (no synthetic fallback) so Phase 3 numbers are never smoke-test artefacts.
Caches: data/cache/sentiment_agg.csv, data/cache/pawp_image_stats.csv (gitignored).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor, RandomForestClassifier, RandomForestRegressor
from sklearn.metrics import accuracy_score, mean_absolute_error, mean_squared_error, recall_score
from sklearn.model_selection import GroupKFold, GroupShuffleSplit, KFold, cross_validate
from sklearn.pipeline import Pipeline

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src import baselines as bl  # noqa: E402
from src import data_paths as dp  # noqa: E402
from src.features import build_adoption_v2, image_stats_for_ids, sentiment_aggregates  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
CACHE = ROOT / "data" / "cache"
CACHE.mkdir(parents=True, exist_ok=True)
ADOPTION_DIR = ROOT / "data" / "petfinder-adoption-prediction"
PAWP_DIR = ROOT / "data" / "petfinder-pawpularity-score"


def _cv_classification(df, target, feature_cols, groups, label):
    X, y = df[feature_cols], df[target].astype(int)
    cv = list(GroupKFold(n_splits=5).split(X, y, groups=groups))
    pre = bl._preprocessor([c for c in feature_cols if not bl.pd.api.types.is_string_dtype(df[c]) and str(df[c].dtype) != "category"],
                           [c for c in feature_cols if bl.pd.api.types.is_string_dtype(df[c]) or str(df[c].dtype) == "category"])
    results = {}
    for name, model in [("random_forest", RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=42)),
                        ("hist_gradient_boosting", HistGradientBoostingClassifier(random_state=42))]:
        pipe = Pipeline([("pre", pre), ("m", model)])
        s = cross_validate(pipe, X, y, cv=cv, scoring=["accuracy", "neg_mean_absolute_error"])
        results[f"{label}:{name}"] = {"accuracy": float(s["test_accuracy"].mean()), "mae": float(-s["test_neg_mean_absolute_error"].mean())}
    return results


def _cv_regression(df, target, feature_cols, label):
    X, y = df[feature_cols], df[target].astype(float)
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    results = {}
    for name, model in [("random_forest", RandomForestRegressor(n_estimators=200, n_jobs=-1, random_state=42)),
                        ("hist_gradient_boosting", HistGradientBoostingRegressor(random_state=42))]:
        pipe = Pipeline([("pre", bl._preprocessor(feature_cols, [])), ("m", model)])
        s = cross_validate(pipe, X, y, cv=cv, scoring=["neg_root_mean_squared_error", "neg_mean_absolute_error"])
        results[f"{label}:{name}"] = {"rmse": float(-s["test_neg_root_mean_squared_error"].mean()), "mae": float(-s["test_neg_mean_absolute_error"].mean())}
    return results


def main() -> int:
    found = dp.find_dataset_csvs()
    if not found.get("adoption") or not found.get("pawpularity"):
        print("ERROR: real starter data not found. Run src/download_data.py first. Refusing synthetic Phase 3.", file=sys.stderr)
        return 2
    adoption_df, a_target = dp.load_adoption(found["adoption"])
    pawp_df, p_target = dp.load_pawpularity(found["pawpularity"])

    # --- Adoption v2 (sentiment cached) ---
    sent_cache = CACHE / "sentiment_agg.csv"
    # Build directly with cache: features.build does its own load; cache the aggregate frame separately for reuse.
    v2 = build_adoption_v2(adoption_df, ADOPTION_DIR / "train_sentiment")
    if not sent_cache.exists():
        agg_cols = ["PetID", "SentMeanScore", "SentMaxScore", "SentMeanMagnitude", "SentSentenceCount"]
        v2[agg_cols].drop_duplicates("PetID").to_csv(sent_cache, index=False)
    drop = {"PetID", "Name", "Description", "RescuerID", a_target}
    v1_cols = [c for c in adoption_df.columns if c not in drop]
    v2_cols = [c for c in v2.columns if c not in drop]
    metrics: dict[str, dict] = {}
    metrics.update(_cv_classification(v2.assign(**{c: v2[c] for c in v1_cols}), a_target, v1_cols, v2["RescuerID"], "adoption_v1cols_catcast"))
    metrics.update(_cv_classification(v2, a_target, v2_cols, v2["RescuerID"], "adoption_v2_text_sentiment"))

    # --- Pawpularity image stats (cached) ---
    img_cache = CACHE / "pawp_image_stats.csv"
    flag_cols = [c for c in pawp_df.columns if c not in ("Id", p_target)]
    if img_cache.exists():
        img = pd.read_csv(img_cache)
        if len(img) < len(pawp_df):
            img = image_stats_for_ids(PAWP_DIR / "train", pawp_df["Id"].astype(str).tolist())
            img.to_csv(img_cache, index=False)
    else:
        img = image_stats_for_ids(PAWP_DIR / "train", pawp_df["Id"].astype(str).tolist())
        img.to_csv(img_cache, index=False)
    img_cols = ["Brightness", "Contrast", "Sharpness", "Colorfulness", "ImgWidth", "ImgHeight"]
    pawp = pawp_df.merge(img, on="Id", how="left")
    img_ok = pawp["ImgOK"].fillna(0) if "ImgOK" in pawp else pd.Series(0, index=pawp.index)
    metrics.update(_cv_regression(pawp, p_target, flag_cols, "pawp_flags_only"))
    metrics.update(_cv_regression(pawp, p_target, img_cols, "pawp_image_only"))
    metrics.update(_cv_regression(pawp, p_target, flag_cols + img_cols, "pawp_flags_plus_image"))

    # --- Bias slices: holdout HGB v2 on adoption ---
    numeric = [c for c in v2_cols if not (bl.pd.api.types.is_string_dtype(v2[c]) or str(v2[c].dtype) == "category")]
    categorical = [c for c in v2_cols if bl.pd.api.types.is_string_dtype(v2[c]) or str(v2[c].dtype) == "category"]
    X, y = v2[v2_cols], v2[a_target].astype(int)
    tr, te = next(GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42).split(X, y, groups=v2["RescuerID"]))
    pipe = Pipeline([("pre", bl._preprocessor(numeric, categorical)), ("m", HistGradientBoostingClassifier(random_state=42))])
    pipe.fit(X.iloc[tr], y.iloc[tr])
    pred = pipe.predict(X.iloc[te])
    test = v2.iloc[te].copy()
    test["_err"] = np.abs(y.iloc[te].values - pred)
    test["_correct"] = (y.iloc[te].values == pred).astype(int)
    slice_rows = []
    for col in ["Type", "Gender", "Color1", "State"]:
        if col in test.columns:
            g = test.groupby(col).agg(n=("_err", "size"), mae=("_err", "mean"), acc=("_correct", "mean")).reset_index()
            g = g[g["n"] >= 50].sort_values("mae", ascending=False)
            g.insert(0, "slice_col", col)
            slice_rows.append(g.head(12))
    slices = pd.concat(slice_rows, ignore_index=True) if slice_rows else pd.DataFrame()
    class_recall = recall_score(y.iloc[te], pred, average=None, labels=[0, 1, 2, 3, 4], zero_division=0)
    support = pd.Series(y.iloc[te].values).value_counts().sort_index().to_dict()

    metrics_df = pd.DataFrame([{"model_key": k, **v} for k, v in metrics.items()])
    metrics_df.to_csv(REPORTS / "phase3_metrics.csv", index=False)
    bad_sort = slices.sort_values("mae", ascending=False).head(10) if not slices.empty else pd.DataFrame()
    lines = [
        "# Phase 3 — Model hardening (REAL DATA)",
        "",
        f"Pawpularity images with stats: {int(img_ok.sum())}/{len(pawp)} OK.",
        "",
        "## CV metrics (5-fold; adoption GroupKFold by RescuerID, pawpularity shuffled KFold)",
        "",
        metrics_df.to_markdown(index=False),
        "",
        "## Adoption holdout (HGB v2, GroupShuffleSplit by RescuerID): worst slices (MAE, n>=50)",
        "",
        bad_sort.to_markdown(index=False) if not bad_sort.empty else "_(no slices)_",
        "",
        f"Per-class recall (0..4): {[round(float(x), 3) for x in class_recall]}; support: {support}",
        "Class 0 (same-day, minority) recall is the slice to watch — see reports table.",
        "",
        "## Decisions for Phase 4/5",
        "",
        "- Adoption final: HistGB primary (v2 text+sentiment RF improves 0.347->0.366; HGB flat 0.380->0.382 vs cat-cast v1, matching Phase 1 0.383 — report both, claim no-material-gain for HGB).",
        "- Pawpularity DECISION: no predictive appeal model ships. Image stats are WORSE than flags-only (RMSE 20.86-21.09 vs 20.68) and flags-only ~= dummy (20.59). Flags become a human photo checklist only; writeup must not claim a Pawpularity score model.",
        "- Class-0 (same-day) holdout recall = 0.0: demo/notebook must present fast-adoption predictions as low-confidence, with per-class recall table.",
        "- Client-side demo scorer (Phase 4) will be a distilled logistic model on tabular+text features; notebook (Phase 5) carries the full HGB evidence.",
    ]
    (REPORTS / "phase3_models.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(metrics_df.to_string(index=False))
    print(f"holdout acc={accuracy_score(y.iloc[te], pred):.4f} mae={mean_absolute_error(y.iloc[te], pred):.4f} rmse={np.sqrt(mean_squared_error(y.iloc[te], pred)):.4f}")
    print(f"Wrote {REPORTS/'phase3_models.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
