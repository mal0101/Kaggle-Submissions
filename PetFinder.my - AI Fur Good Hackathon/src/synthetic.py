"""Clearly-labelled SYNTHETIC smoke-test data.

Used ONLY when real starter data is not on disk (Phase 0 blocker), so the
Phase 1 pipeline can be executed end-to-end and debugged. Synthetic rows
mimic the *expected* schema (candidate column names from brain/05) with a
planted signal. NOTHING produced from this module may be reported as a
real-data result — every report header must carry the smoke-test label.
Delete/ignore this mode once real data lands.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

ADOPTION_FLAG_COLS = [
    "SubjectFocus", "Eyes", "Face", "Near", "Action", "Accessory",
    "Group", "Collage", "Human", "Occlusion", "Info", "Blur",
]


def synthetic_adoption(n: int = 2000) -> tuple[pd.DataFrame, str]:
    species = rng.choice(["Dog", "Cat"], size=n, p=[0.45, 0.55])
    age = rng.integers(0, 120, size=n)  # months, synthetic
    vaccinated = rng.integers(0, 2, size=n)
    sterilized = rng.integers(0, 2, size=n)
    health = rng.integers(0, 4, size=n)
    fee = rng.integers(0, 800, size=n)
    # Planted signal: younger + vaccinated + sterilized => faster adoption (lower speed class).
    score = (age / 120) - 0.25 * vaccinated - 0.2 * sterilized + rng.normal(0, 0.15, size=n)
    speed = np.clip(np.round(score * 4), 0, 4).astype(int)  # synthetic AdoptionSpeed 0..4
    df = pd.DataFrame(
        {
            "PetID": [f"synthetic_{i}" for i in range(n)],
            "Type": species,
            "Age": age,
            "Vaccinated": vaccinated,
            "Sterilized": sterilized,
            "Health": health,
            "Fee": fee,
            "RescuerID": rng.integers(0, 200, size=n),
            "AdoptionSpeed": speed,
        }
    )
    return df, "AdoptionSpeed"


def synthetic_pawpularity(n: int = 2000) -> tuple[pd.DataFrame, str]:
    flags = {c: rng.integers(0, 2, size=n) for c in ADOPTION_FLAG_COLS}
    # Planted signal: focus/eyes/face help, blur/occlusion hurt (direction is a guess for smoke test only).
    latent = (
        10
        + 3 * flags["SubjectFocus"] + 2 * flags["Eyes"] + 3 * flags["Face"]
        - 4 * flags["Blur"] - 3 * flags["Occlusion"]
        + rng.normal(0, 3, size=n)
    )
    df = pd.DataFrame({"Id": range(n), **flags, "Pawpularity": np.clip(latent, 0, 100)})
    return df, "Pawpularity"
