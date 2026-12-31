"""Phase 3 feature builders (shared by local runs, Kaggle notebook, demo export).

Adoption v2 = Phase 1 tabular + text stats from Name/Description + sentiment
aggregates from train_sentiment/<PetID>.json (Google-style per-sentence
score/magnitude in bundle; mean/max/n-sentences per pet). Low-cardinality code
columns are cast to categorical strings so one-hot encoding treats e.g.
Breed1/Color1 as categories, not ordered numbers.

Pawpularity image stats = cheap PIL features per photo (brightness/contrast/
sharpness-by-gradient/colorfulness/size), computed on a 128px thumbnail copy
(stats only; originals untouched). Cached by run_phase3 to data/cache/.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

CATEGORICAL_CODES = ["Type", "Breed1", "Breed2", "Gender", "Color1", "Color2", "Color3",
                     "MaturitySize", "FurLength", "Vaccinated", "Dewormed", "Sterilized", "Health", "State"]


def add_text_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    desc = out["Description"].fillna("").astype(str) if "Description" in out else pd.Series([""] * len(out))
    name = out["Name"].fillna("").astype(str) if "Name" in out else pd.Series([""] * len(out))
    out["DescCharLen"] = desc.str.len()
    out["DescWordCount"] = desc.str.split().str.len().fillna(0)
    out["DescExclaim"] = desc.str.count("!")
    out["HasName"] = (name.str.strip() != "").astype(int)
    out["NameLen"] = name.str.len()
    return out


def sentiment_aggregates(sentiment_dir: Path, pet_ids: list[str]) -> pd.DataFrame:
    rows = []
    for pid in pet_ids:
        path = sentiment_dir / f"{pid}.json"
        if not path.exists():
            rows.append({"PetID": pid, "SentMeanScore": np.nan, "SentMaxScore": np.nan,
                         "SentMeanMagnitude": np.nan, "SentSentenceCount": 0})
            continue
        try:
            doc = json.loads(path.read_text(encoding="utf-8", errors="ignore"))
            sents = doc.get("sentences", [])
            scores = [float(s.get("sentiment", {}).get("score", 0.0)) for s in sents]
            mags = [float(s.get("sentiment", {}).get("magnitude", 0.0)) for s in sents]
            rows.append({
                "PetID": pid,
                "SentMeanScore": float(np.mean(scores)) if scores else np.nan,
                "SentMaxScore": float(np.max(scores)) if scores else np.nan,
                "SentMeanMagnitude": float(np.mean(mags)) if mags else np.nan,
                "SentSentenceCount": len(sents),
            })
        except Exception:
            rows.append({"PetID": pid, "SentMeanScore": np.nan, "SentMaxScore": np.nan,
                         "SentMeanMagnitude": np.nan, "SentSentenceCount": 0})
    return pd.DataFrame(rows)


def build_adoption_v2(df: pd.DataFrame, sentiment_dir: Path | None) -> pd.DataFrame:
    out = add_text_features(df)
    if sentiment_dir is not None and "PetID" in out.columns:
        agg = sentiment_aggregates(sentiment_dir, out["PetID"].astype(str).tolist())
        out = out.merge(agg, on="PetID", how="left", suffixes=("", "_sent"))
    for col in CATEGORICAL_CODES:
        if col in out.columns:
            out[col] = out[col].astype(str)
    return out


def image_stats_for_ids(image_dir: Path, ids: list[str]) -> pd.DataFrame:
    rows = []
    for pid in ids:
        path = image_dir / f"{pid}.jpg"
        if not path.exists():
            rows.append({"Id": pid, "ImgOK": 0, "Brightness": np.nan, "Contrast": np.nan,
                         "Sharpness": np.nan, "Colorfulness": np.nan, "ImgWidth": np.nan, "ImgHeight": np.nan})
            continue
        try:
            with Image.open(path) as im:
                thumb = im.convert("RGB").copy()
                thumb.thumbnail((128, 128))
                arr = np.asarray(thumb).astype(float)
                gray = arr.mean(axis=2)
                gx = np.diff(gray, axis=1)
                gy = np.diff(gray, axis=0)
                sharpness = float(np.var(gx) + np.var(gy)) if gx.size and gy.size else 0.0
                colorfulness = float(arr.std(axis=2).mean())
                rows.append({
                    "Id": pid, "ImgOK": 1,
                    "Brightness": float(gray.mean()), "Contrast": float(gray.std()),
                    "Sharpness": sharpness, "Colorfulness": colorfulness,
                    "ImgWidth": int(thumb.width), "ImgHeight": int(thumb.height),
                })
        except Exception:
            rows.append({"Id": pid, "ImgOK": 0, "Brightness": np.nan, "Contrast": np.nan,
                         "Sharpness": np.nan, "Colorfulness": np.nan, "ImgWidth": np.nan, "ImgHeight": np.nan})
    return pd.DataFrame(rows)
