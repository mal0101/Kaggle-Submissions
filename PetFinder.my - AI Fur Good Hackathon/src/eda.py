"""Phase 1 EDA helpers: target distributions, missingness, slice tables."""
from __future__ import annotations

import pandas as pd


def target_summary(df: pd.DataFrame, target: str) -> dict:
    s = df[target]
    out: dict = {"dtype": str(s.dtype), "n_missing": int(s.isna().sum()), "n_unique": int(s.nunique())}
    if pd.api.types.is_numeric_dtype(s):
        out["describe"] = s.describe().round(4).to_dict()
    out["value_counts_top20"] = s.value_counts(dropna=False).head(20).to_dict()
    return out


def missingness_table(df: pd.DataFrame) -> pd.DataFrame:
    miss = df.isna().sum().rename("n_missing")
    table = pd.DataFrame({"n_missing": miss, "pct_missing": (miss / len(df) * 100).round(2)})
    table["dtype"] = df.dtypes.astype(str)
    table = table.sort_values("pct_missing", ascending=False).reset_index().rename(columns={"index": "column"})
    return table


def slice_table(
    df: pd.DataFrame,
    target: str,
    group_col: str,
    errors: pd.Series | None = None,
    min_count: int = 30,
) -> pd.DataFrame:
    """Target mean (and optional mean error) per group value, min-count filtered."""
    if group_col not in df.columns:
        return pd.DataFrame()
    work = df[[group_col, target]].copy()
    if errors is not None:
        work["error"] = errors.values
    g = work.groupby(group_col, dropna=False)
    table = g[target].agg(["count", "mean"]).reset_index()
    table = table[table["count"] >= min_count].sort_values("mean", ascending=False)
    if errors is not None:
        table = table.merge(g["error"].mean().rename("mean_error").reset_index(), on=group_col, how="left")
    return table


def candidate_group_columns(df: pd.DataFrame, target: str, max_unique: int = 60) -> list[str]:
    """Low-cardinality categoricals suitable for slice tables (discovered, not assumed)."""
    cols: list[str] = []
    for col in df.columns:
        if col == target:
            continue
        if pd.api.types.is_string_dtype(df[col]) or pd.api.types.is_object_dtype(df[col]) or str(df[col].dtype) == "category":
            if 1 < df[col].nunique(dropna=True) <= max_unique:
                cols.append(col)
        elif pd.api.types.is_integer_dtype(df[col]) and 1 < df[col].nunique(dropna=True) <= 12:
            cols.append(col)
    return cols
