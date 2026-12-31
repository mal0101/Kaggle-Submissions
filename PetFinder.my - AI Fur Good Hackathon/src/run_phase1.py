"""Phase 1 runner: EDA + baselines -> reports/phase1_*.md (+ figures).

Mode is explicit in every output header:
  REAL DATA   — starter CSVs found on disk / Kaggle mount.
  SYNTHETIC SMOKE TEST — no real CSVs found; pipeline exercised on labelled
                synthetic data only. Numbers must never be quoted as results.

Usage (competition folder root):
    conda activate petfinder
    python src/run_phase1.py            # real data if present, else synthetic
    python src/run_phase1.py --synthetic  # force smoke test
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.pipeline import Pipeline

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src import baselines as bl  # noqa: E402
from src import data_paths as dp  # noqa: E402
from src import eda as eda_mod  # noqa: E402
from src import synthetic  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)


def _md_table(df: pd.DataFrame) -> str:
    return df.to_markdown(index=False) if not df.empty else "_(empty)_"


def _holdout_slice_errors(df, target, kind: str) -> pd.DataFrame:
    """One holdout RF run; per-group MAE slices for candidate group columns."""
    numeric, categorical, _ = bl._split_features(df, target)
    cols = numeric + categorical
    X, y = df[cols], df[target]
    if kind == "adoption":
        y = y.astype(int)
        if "RescuerID" in df.columns:
            split = next(GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42).split(X, y, groups=df["RescuerID"]))
        else:
            split = train_test_split(range(len(df)), test_size=0.2, random_state=42, stratify=y)
            idx = pd.Index(df.index)
            split = (idx[list(split[0])], idx[list(split[1])])
            tr, te = split
            model = Pipeline([("pre", bl._preprocessor(numeric, categorical)),
                              ("m", RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=42))])
            model.fit(X.loc[tr], y.loc[tr])
            pred = pd.Series(model.predict(X.loc[te]), index=te)
            err = (y.loc[te] - pred).abs()
            test_df = df.loc[te].assign(_err=err.values)
            return _slice_errors(test_df, target)
        tr, te = split
        model = Pipeline([("pre", bl._preprocessor(numeric, categorical)),
                          ("m", RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=42))])
        model.fit(X.iloc[tr], y.iloc[tr])
        pred = model.predict(X.iloc[te])
        test_df = df.iloc[te].copy()
        test_df["_err"] = np_abs(y.iloc[te].values - pred)
        return _slice_errors(test_df, target)
    # pawpularity regression
    y = y.astype(float)
    tr, te = train_test_split(range(len(df)), test_size=0.2, random_state=42)
    model = Pipeline([("pre", bl._preprocessor(numeric, categorical)),
                      ("m", RandomForestRegressor(n_estimators=200, n_jobs=-1, random_state=42))])
    model.fit(X.iloc[tr], y.iloc[tr])
    pred = model.predict(X.iloc[te])
    test_df = df.iloc[te].copy()
    test_df["_err"] = np_abs(y.iloc[te].values - pred)
    return _slice_errors(test_df, target)


def np_abs(values):
    import numpy as np

    return np.abs(values)


def _slice_errors(test_df: pd.DataFrame, target: str) -> pd.DataFrame:
    rows = []
    for col in eda_mod.candidate_group_columns(test_df, target):
        table = eda_mod.slice_table(test_df, target, col, errors=test_df["_err"], min_count=20)
        if table.empty:
            continue
        table.insert(0, "group_col", col)
        rows.append(table.head(15))
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--synthetic", action="store_true", help="force synthetic smoke test")
    args = parser.parse_args()

    found = {} if args.synthetic else dp.find_dataset_csvs()
    mode = "REAL DATA" if found else "SYNTHETIC SMOKE TEST"
    banner = (
        "## ⚠️ SYNTHETIC SMOKE TEST — NOT REAL DATA. Do not quote numbers as results."
        if mode.startswith("SYNTHETIC")
        else "## Real starter data found on disk."
    )

    eda_lines = [f"# Phase 1 EDA — {mode}", "", banner, ""]
    baseline_rows: list[dict] = []

    datasets: list[tuple[str, pd.DataFrame, str]] = []
    if found.get("adoption"):
        df, target = dp.load_adoption(found["adoption"])
        datasets.append(("adoption", df, target))
        eda_lines += [f"Adoption CSV: `{found['adoption']}`", ""]
    if found.get("pawpularity"):
        df, target = dp.load_pawpularity(found["pawpularity"])
        datasets.append(("pawpularity", df, target))
        eda_lines += [f"Pawpularity CSV: `{found['pawpularity']}`", ""]
    if not datasets:
        df_a, t_a = synthetic.synthetic_adoption()
        df_p, t_p = synthetic.synthetic_pawpularity()
        datasets = [("adoption (synthetic)", df_a, t_a), ("pawpularity (synthetic)", df_p, t_p)]

    for name, df, target in datasets:
        eda_lines += [f"### {name} — shape {df.shape}, target `{target}`", ""]
        desc = dp.describe_frame(df)
        eda_lines += ["Columns:", "", "```text", ", ".join(desc["columns"]), "```", ""]
        eda_lines.append(_md_table(eda_mod.missingness_table(df).head(15)))
        eda_lines += ["", f"Target summary: `{eda_mod.target_summary(df, target)}`", ""]
        # figure: target distribution (numeric targets only)
        if pd.api.types.is_numeric_dtype(df[target]):
            fig, ax = plt.subplots(figsize=(6, 3))
            df[target].value_counts(dropna=True).sort_index().plot(kind="bar", ax=ax)
            ax.set_title(f"{name} target distribution [{mode}]")
            ax.set_xlabel(target)
            fig.tight_layout()
            fig.savefig(REPORTS / f"phase1_{name.split()[0]}_target.png", dpi=130)
            plt.close(fig)
            eda_lines.append(f"Figure: `reports/phase1_{name.split()[0]}_target.png`")
        # slice tables (top candidate group columns)
        for col in eda_mod.candidate_group_columns(df, target)[:4]:
            table = eda_mod.slice_table(df, target, col)
            if not table.empty:
                eda_lines += ["", f"Target mean by `{col}` (count ≥ 30):", "", _md_table(table.head(15))]

        kind = "adoption" if name.startswith("adoption") else "pawpularity"
        if kind == "adoption":
            out = bl.run_adoption_baselines(df, target)
            eda_lines += ["", f"Validation: {out['validation']}", f"Features: {out['features']}", f"Dropped (Phase 1): {out['dropped']}", ""]
            for mname, scores in out["results"].items():
                baseline_rows.append({"dataset": name, "model": mname, **scores})
        else:
            out = bl.run_pawpularity_baselines(df, target)
            out.pop("metrics", None)
            eda_lines += ["", f"Validation: {out['validation']}", f"Features: {out['features']}", f"Dropped (Phase 1): {out['dropped']}", ""]
            for mname, scores in out["results"].items():
                baseline_rows.append({"dataset": name, "model": mname, **scores})

        slices = _holdout_slice_errors(df, target, kind)
        if not slices.empty:
            eda_lines += ["", f"Holdout RandomForest slice MAE ({name}):", "", _md_table(slices.head(30))]

    (REPORTS / "phase1_eda.md").write_text("\n".join(eda_lines) + "\n", encoding="utf-8")
    scores_df = pd.DataFrame(baseline_rows)
    scores_df.to_csv(REPORTS / "phase1_baselines.csv", index=False)
    header = (
        "# Phase 1 baselines — SYNTHETIC SMOKE TEST (not real results)"
        if mode.startswith("SYNTHETIC")
        else "# Phase 1 baselines — REAL DATA"
    )
    (REPORTS / "phase1_baselines.md").write_text(
        f"{header}\n\n{banner}\n\n" + _md_table(scores_df) + "\n", encoding="utf-8"
    )
    print(f"Mode: {mode}")
    print(scores_df.to_string(index=False))
    print(f"Wrote {REPORTS/'phase1_eda.md'}, phase1_baselines.csv/.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
