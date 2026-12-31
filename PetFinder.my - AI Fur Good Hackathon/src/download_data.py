"""Download the AI Fur Good starter-data bundle into data/ (Phase 0 helper).

Requires Kaggle auth for the `petfinder` env (kaggle>=2 uses OAuth or
KAGGLE_API_TOKEN). This script NEVER prints tokens and stops with clear
instructions when auth is missing instead of failing obscurely.

Usage (from competition folder root):
    conda activate petfinder
    kaggle auth login            # or: export KAGGLE_API_TOKEN=...
    python src/download_data.py

The competition slug is `petfinder-ai-fur-good`. The bundle is large
(3.52 GB metadata) and requires having accepted the competition rules
(the entrant has already joined on the web).
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

COMPETITION = "petfinder-ai-fur-good"
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


def kaggle_auth_hint() -> str:
    return (
        "Kaggle API auth is not configured in this environment.\n"
        "In the `petfinder` conda env run ONE of:\n"
        "  kaggle auth login                                    (OAuth, kaggle 2.x), or\n"
        "  export KAGGLE_API_TOKEN=<token from https://www.kaggle.com/settings/api>\n"
        "Then re-run: python src/download_data.py\n"
        "You must also have accepted the competition rules on Kaggle (web join).\n"
        "Never commit tokens — they live in ~/.kaggle/ or your shell env only."
    )


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    has_token_env = bool(os.environ.get("KAGGLE_API_TOKEN"))
    kaggle_dir = Path.home() / ".kaggle"
    # kaggle 2.x OAuth (`kaggle auth login`) stores ~/.kaggle/credentials.json;
    # legacy API-token file is ~/.kaggle/access_token, older CLI used kaggle.json.
    has_token_file = any(
        (kaggle_dir / name).exists()
        for name in ("credentials.json", "access_token", "kaggle.json")
    )
    if not (has_token_env or has_token_file):
        print(kaggle_auth_hint())
        return 2

    cmd = [
        sys.executable, "-m", "kaggle", "competitions", "download",
        "-c", COMPETITION, "-p", str(DATA_DIR),
    ]
    print("Running:", " ".join(cmd))
    result = subprocess.run(cmd)
    if result.returncode != 0:
        print(
            "Download failed. Common causes: rules not accepted for this account, "
            "auth expired, or network. Re-check with `kaggle competitions list` "
            "and the competition Data tab. See brain/05_data_and_licences.md."
        )
        return result.returncode
    print(f"Downloaded into {DATA_DIR}. Unzip bundle(s) there, keeping the layout in data/README.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
