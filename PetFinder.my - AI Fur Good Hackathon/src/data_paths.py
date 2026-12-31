"""Discovery-first data loading for Phase 1.

Real column names are confirmed from the downloaded files at runtime —
this module never assumes them. It searches, in order:
  1. $PETFINER_DATA_DIR / $PETFINDER_DATA_DIR if set
  2. Kaggle mounts: /kaggle/input/competitions/petfinder-ai-fur-good/**
  3. <repo>/data/**

A dataset counts as "found" only if a train CSV is located. Otherwise
callers fall back to the clearly-labelled synthetic smoke test
(src/synthetic.py) — real-data results are never fabricated.
"""
from __future__ import annotations

import os
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

# Candidate column names (hypotheses to confirm on disk, never asserted).
ADOPTION_TARGET_CANDIDATES = ["AdoptionSpeed", "adoption_speed", "Adoption Speed"]
PAWPULARITY_TARGET_CANDIDATES = ["Pawpularity", "pawpularity"]


def candidate_roots() -> list[Path]:
    roots: list[Path] = []
    for var in ("PETFINDER_DATA_DIR", "PETFINER_DATA_DIR"):
        val = os.environ.get(var)
        if val:
            roots.append(Path(val))
    roots.append(Path("/kaggle/input/competitions/petfinder-ai-fur-good"))
    roots.append(ROOT / "data")
    return roots


def _find_train_csvs(root: Path, must_contain: list[str]) -> list[Path]:
    if not root.exists():
        return []
    hits: list[Path] = []
    for csv_path in root.rglob("*.csv"):
        name = csv_path.name.lower()
        path_str = str(csv_path).lower()
        if "train" not in name:
            continue
        if all(token in path_str for token in must_contain):
            hits.append(csv_path)
    return sorted(hits)


def find_dataset_csvs() -> dict[str, Path]:
    """Return {'adoption': path, 'pawpularity': path} for whichever are found."""
    found: dict[str, Path] = {}
    for root in candidate_roots():
        if "adoption" not in found:
            hits = _find_train_csvs(root, ["adoption"])
            if hits:
                found["adoption"] = hits[0]
        if "pawpularity" not in found:
            hits = _find_train_csvs(root, ["pawpularity"])
            if hits:
                found["pawpularity"] = hits[0]
        if len(found) == 2:
            break
    return found


def pick_target_column(df: pd.DataFrame, candidates: list[str], kind: str) -> str:
    for cand in candidates:
        if cand in df.columns:
            return cand
    lowered = {c.lower(): c for c in df.columns}
    for cand in candidates:
        if cand.lower() in lowered:
            return lowered[cand.lower()]
    raise ValueError(
        f"Could not find {kind} target column {candidates} in columns "
        f"{list(df.columns)}. Inspect the data dictionary; update "
        f"*_TARGET_CANDIDATES in src/data_paths.py with the real name."
    )


def load_adoption(path: Path) -> tuple[pd.DataFrame, str]:
    df = pd.read_csv(path, low_memory=False)
    target = pick_target_column(df, ADOPTION_TARGET_CANDIDATES, "adoption")
    return df, target


def load_pawpularity(path: Path) -> tuple[pd.DataFrame, str]:
    df = pd.read_csv(path, low_memory=False)
    target = pick_target_column(df, PAWPULARITY_TARGET_CANDIDATES, "pawpularity")
    return df, target


def describe_frame(df: pd.DataFrame) -> dict:
    return {
        "shape": list(df.shape),
        "columns": list(df.columns),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
        "missing_top": (
            df.isna().mean().sort_values(ascending=False).head(10).round(4).to_dict()
        ),
    }
