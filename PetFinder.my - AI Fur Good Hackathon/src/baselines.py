"""Phase 1 baselines with leakage-aware validation.

Adoption (ordinal class 0..4 expected — confirmed at runtime):
  - Dummy majority class; accuracy + MAE (ordinal distance matters).
  - GroupKFold by RescuerID when present (same-rescuer pets must not leak
    across folds); otherwise StratifiedKFold. This choice is logged.
  - RandomForest + HistGradientBoosting on tabular features only.
    Free-text / ID / JSON-metadata columns are dropped in Phase 1 and
    logged — they are a Phase 3 feature-engineering question.

Pawpularity (regression expected — confirmed at runtime):
  - Dummy mean; RMSE + MAE. KFold(shuffle).
  - RandomForest + HistGradientBoosting on the binary flag columns
    (discovered: numeric cols excluding Id/target), plus any other
    numeric cols present.

Feature typing is discovered: object/string -> categorical (one-hot,
low-card only; high-card dropped+logged), numeric -> median-imputed.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor, RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, mean_absolute_error, mean_squared_error
from sklearn.model_selection import GroupKFold, KFold, StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

# Columns never used as features in Phase 1 tabular baselines.
DROP_ALWAYS = {"PetID", "Id", "id", "Description", "PetID_x", "PetID_y"}


def _split_features(df: pd.DataFrame, target: str) -> tuple[list[str], list[str], list[str]]:
    numeric: list[str] = []
    categorical: list[str] = []
    dropped: list[str] = []
    for col in df.columns:
        if col == target or col in DROP_ALWAYS:
            dropped.append(col)
            continue
        if pd.api.types.is_string_dtype(df[col]) or pd.api.types.is_object_dtype(df[col]) or str(df[col].dtype) == "category":
            nun = df[col].nunique(dropna=True)
            low = nun <= 60
            (categorical if low else dropped).append(col)
        elif pd.api.types.is_numeric_dtype(df[col]):
            numeric.append(col)
        else:
            dropped.append(col)
    return numeric, categorical, dropped


def _preprocessor(numeric: list[str], categorical: list[str]) -> ColumnTransformer:
    transformers = []
    if numeric:
        transformers.append(("num", SimpleImputer(strategy="median"), numeric))
    if categorical:
        transformers.append(
            ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                              ("oh", OneHotEncoder(handle_unknown="ignore", sparse_output=False))]), categorical)
        )
    return ColumnTransformer(transformers)


def run_adoption_baselines(df: pd.DataFrame, target: str, n_splits: int = 5) -> dict:
    numeric, categorical, dropped = _split_features(df, target)
    feature_cols = numeric + categorical
    X, y = df[feature_cols], df[target].astype(int)
    group_col = "RescuerID" if "RescuerID" in df.columns else None
    if group_col:
        cv = GroupKFold(n_splits=n_splits)
        splits = list(cv.split(X, y, groups=df[group_col]))
        validation = f"GroupKFold(n={n_splits}) by {group_col} (leakage-safe: same rescuer never in train+test)"
    else:
        cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
        splits = list(cv.split(X, y))
        validation = f"StratifiedKFold(n={n_splits}, shuffle) — no group column found"

    pre = _preprocessor(numeric, categorical)
    models = {
        "dummy_majority": DummyClassifier(strategy="most_frequent"),
        "random_forest": RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=42),
        "hist_gradient_boosting": HistGradientBoostingClassifier(random_state=42),
    }
    results: dict[str, dict] = {}
    for name, model in models.items():
        pipe = Pipeline([("pre", pre), ("model", model)])
        scores = cross_validate(pipe, X, y, cv=splits, scoring=["accuracy", "neg_mean_absolute_error"])
        results[name] = {
            "accuracy_mean": float(scores["test_accuracy"].mean()),
            "accuracy_std": float(scores["test_accuracy"].std()),
            "mae_mean": float(-scores["test_neg_mean_absolute_error"].mean()),
        }
    return {"validation": validation, "features": feature_cols, "dropped": dropped, "results": results}


def run_pawpularity_baselines(df: pd.DataFrame, target: str, n_splits: int = 5) -> dict:
    numeric, categorical, dropped = _split_features(df, target)
    feature_cols = numeric + categorical
    X, y = df[feature_cols], df[target].astype(float)
    cv = KFold(n_splits=n_splits, shuffle=True, random_state=42)
    pre = _preprocessor(numeric, categorical)
    models = {
        "dummy_mean": DummyRegressor(strategy="mean"),
        "random_forest": RandomForestRegressor(n_estimators=200, n_jobs=-1, random_state=42),
        "hist_gradient_boosting": HistGradientBoostingRegressor(random_state=42),
    }
    results: dict[str, dict] = {}
    for name, model in models.items():
        pipe = Pipeline([("pre", pre), ("model", model)])
        scores = cross_validate(pipe, X, y, cv=cv, scoring=["neg_root_mean_squared_error", "neg_mean_absolute_error"])
        results[name] = {
            "rmse_mean": float(-scores["test_neg_root_mean_squared_error"].mean()),
            "rmse_std": float(scores["test_neg_root_mean_squared_error"].std()),
            "mae_mean": float(-scores["test_neg_mean_absolute_error"].mean()),
        }
    return {
        "validation": f"KFold(n={n_splits}, shuffle, seed=42)",
        "features": feature_cols,
        "dropped": dropped,
        "results": results,
        "metrics": {"accuracy": accuracy_score, "mae": mean_absolute_error, "rmse": lambda a, b: float(np.sqrt(mean_squared_error(a, b)))},
    }
