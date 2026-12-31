"""Generate notebooks/01_eda_baselines.ipynb (Phase 1 local notebook).

The notebook imports shared code from src/ (single source of truth locally).
The Phase 5 Kaggle submission notebook must be standalone/inlined — see
brain/04_phased_plan.md. Re-run this builder after changing src/run_phase1.py
so notebook and script stay in sync, then execute with nbconvert.
"""
from __future__ import annotations

from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "01_eda_baselines.ipynb"

nb = nbf.v4.new_notebook()
nb.metadata = {
    "kernelspec": {"display_name": "petfinder (py3.12)", "language": "python", "name": "petfinder"},
    "language_info": {"name": "python", "version": "3.12"},
}

cells = [
    nbf.v4.new_markdown_cell(
        "# Phase 1 — EDA + baselines (PetFinder.my AI Fur Good)\n\n"
        "Goal: discovery-first EDA on the two starter datasets and dumb-to-classical "
        "baselines with leakage-safe validation (brain/04 Phase 1). Shared code lives in "
        "`src/` so this notebook, `src/run_phase1.py`, and (later) the live system cannot diverge.\n\n"
        "> **Mode honesty:** the output cells state plainly whether real starter CSVs were found "
        "or a labelled SYNTHETIC SMOKE TEST is running (Phase 0 Kaggle-auth blocker). "
        "Synthetic numbers are pipeline checks only — never results."
    ),
    nbf.v4.new_code_cell(
        "import sys\nfrom pathlib import Path\n\n"
        "ROOT = Path.cwd().resolve().parent if Path.cwd().name == 'notebooks' else Path.cwd().resolve()\n"
        "sys.path.insert(0, str(ROOT))\n"
        "print('repo root:', ROOT)\n\n"
        "import matplotlib.pyplot as plt\nimport pandas as pd\n\n"
        "from src import data_paths as dp\nfrom src import eda as eda_mod\nfrom src import baselines as bl\n"
        "from src.run_phase1 import _holdout_slice_errors\n"
        "print('pandas', pd.__version__)"
    ),
    nbf.v4.new_markdown_cell("## 1. Discover data (never assume columns)"),
    nbf.v4.new_code_cell(
        "found = dp.find_dataset_csvs()\n"
        "print('Found:', {k: str(v) for k, v in found.items()} or 'NONE — synthetic smoke test will be used')\n"
        "MODE = 'REAL DATA' if found else 'SYNTHETIC SMOKE TEST'\nprint('MODE:', MODE)"
    ),
    nbf.v4.new_code_cell(
        "if found.get('adoption'):\n"
        "    adoption_df, adoption_target = dp.load_adoption(found['adoption'])\n"
        "elif MODE == 'SYNTHETIC SMOKE TEST':\n"
        "    from src import synthetic\n"
        "    adoption_df, adoption_target = synthetic.synthetic_adoption()\n"
        "    print('SYNTHETIC adoption data — pipeline check only, NOT real results')\n"
        "print('adoption shape:', adoption_df.shape, '| target:', adoption_target)\n"
        "dp.describe_frame(adoption_df)['columns']"
    ),
    nbf.v4.new_code_cell(
        "if found.get('pawpularity'):\n"
        "    pawp_df, pawp_target = dp.load_pawpularity(found['pawpularity'])\n"
        "elif MODE == 'SYNTHETIC SMOKE TEST':\n"
        "    from src import synthetic\n"
        "    pawp_df, pawp_target = synthetic.synthetic_pawpularity()\n"
        "    print('SYNTHETIC pawpularity data — pipeline check only, NOT real results')\n"
        "print('pawpularity shape:', pawp_df.shape, '| target:', pawp_target)\n"
        "dp.describe_frame(pawp_df)['columns']"
    ),
    nbf.v4.new_markdown_cell("## 2. EDA — targets, missingness, slices"),
    nbf.v4.new_code_cell(
        "print('Adoption target:'); display(eda_mod.target_summary(adoption_df, adoption_target))\n"
        "display(eda_mod.missingness_table(adoption_df).head(15))\n"
        "adoption_df[adoption_target].value_counts(dropna=False).sort_index().plot(kind='bar', title='Adoption target distribution')\n"
        "plt.show()"
    ),
    nbf.v4.new_code_cell(
        "print('Pawpularity target:'); display(eda_mod.target_summary(pawp_df, pawp_target))\n"
        "display(eda_mod.missingness_table(pawp_df).head(15))"
    ),
    nbf.v4.new_code_cell(
        "for col in eda_mod.candidate_group_columns(adoption_df, adoption_target)[:4]:\n"
        "    print(f'--- adoption target mean by {col} ---')\n"
        "    display(eda_mod.slice_table(adoption_df, adoption_target, col).head(15))"
    ),
    nbf.v4.new_markdown_cell(
        "## 3. Baselines — leakage-safe validation\n\n"
        "- Adoption: GroupKFold by `RescuerID` if present (same-rescuer pets never split across folds), else stratified. Dummy-majority vs RandomForest vs HistGB. Accuracy + MAE (ordinal).\n"
        "- Pawpularity: shuffled KFold. Dummy-mean vs RandomForest vs HistGB. RMSE + MAE.\n"
        "- Phase 1 features: tabular only. Text/ID/JSON columns dropped and logged (Phase 3 feature work)."
    ),
    nbf.v4.new_code_cell(
        "adoption_out = bl.run_adoption_baselines(adoption_df, adoption_target)\n"
        "print(adoption_out['validation'])\nprint('dropped:', adoption_out['dropped'])\n"
        "pd.DataFrame(adoption_out['results']).T"
    ),
    nbf.v4.new_code_cell(
        "pawp_out = bl.run_pawpularity_baselines(pawp_df, pawp_target)\n"
        "print(pawp_out['validation'])\nprint('dropped:', pawp_out['dropped'])\n"
        "pd.DataFrame(pawp_out['results']).T"
    ),
    nbf.v4.new_markdown_cell("## 4. Holdout error slices (where does RF fail?)"),
    nbf.v4.new_code_cell(
        "display(_holdout_slice_errors(adoption_df, adoption_target, 'adoption').head(30))"
    ),
    nbf.v4.new_code_cell(
        "display(_holdout_slice_errors(pawp_df, pawp_target, 'pawpularity').head(30))"
    ),
    nbf.v4.new_markdown_cell(
        "## 5. Phase 1 conclusions (replace smoke-test text after real-data run)\n\n"
        "- [ ] Real-data target definitions/dtypes confirmed from disk (not assumed).\n"
        "- [ ] Baseline scores recorded in `reports/phase1_baselines.csv`.\n"
        "- [ ] Worst slices logged here → Phase 3 fixes + brain/07 bias checks.\n"
        "- [ ] Leakage choice justified (group column or fallback) — recorded above.\n\n"
        "Next: Phase 2 economics (brain/04) once numbers are real. Do not quote synthetic-mode numbers anywhere."
    ),
]

nb.cells = cells
OUT.parent.mkdir(parents=True, exist_ok=True)
nbf.write(nb, OUT)
print(f"Wrote {OUT} ({len(cells)} cells)")
