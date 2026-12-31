"""Generate notebooks/kaggle_submission.ipynb — STANDALONE (no src/ imports).

Runs on Kaggle mounts (/kaggle/input/...) and locally (data/ folder).
Executed locally once after generation to verify end-to-end (nbconvert).
Entrant TODOs are marked in-notebook (live demo URL cell).
"""
from __future__ import annotations

from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks" / "kaggle_submission.ipynb"
nb = nbf.v4.new_notebook()
nb.metadata = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
               "language_info": {"name": "python"}}

C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s))
def code(s): C.append(nbf.v4.new_code_cell(s.strip()))

md("# AI Fur Good — Funding-urgency model behind the demo\n\n"
   "**Objective (Kaggle rubric):** working digital fundraising system with real DS/ML (30%), viable user→funding path (30%), reliable fresh-input UX (20%), near-zero cost (10%), clear writeup/demo (10%).\n\n"
   "This notebook is the evidence for the first rubric line: it trains the adoption-wait model that sizes each pet's sponsor goal in the live demo, tests (and rejects) a Pawpularity appeal model, and reports slices honestly.\n\n"
   "Live demo URL: **TODO (entrant): paste deployed static-demo URL here before submitting** — demo code is in the linked GitHub repo (`app/`).")

code("""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor, RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, mean_absolute_error, recall_score
from sklearn.model_selection import GroupKFold, GroupShuffleSplit, KFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
SEED = 42
print('pandas', pd.__version__)
""")

md("## 1. Discover data (Kaggle mount or local `data/`) — never assume columns")
code("""
ROOTS = [Path('/kaggle/input/competitions/petfinder-ai-fur-good'),
         Path('/kaggle/input/petfinder-ai-fur-good'),
         Path('data'), Path('../data')]
def find_csv(token):
    for root in ROOTS:
        if root.exists():
            hits = sorted(p for p in root.rglob('*.csv') if 'train' in p.name.lower() and token in str(p).lower())
            if hits:
                return hits[0]
    raise FileNotFoundError(f'No train CSV containing {token!r} under {ROOTS}')
adoption_path = find_csv('adoption'); pawp_path = find_csv('pawpularity')
print(adoption_path); print(pawp_path)
adoption = pd.read_csv(adoption_path, low_memory=False)
pawp = pd.read_csv(pawp_path, low_memory=False)
print('adoption', adoption.shape, list(adoption.columns))
print('pawpularity', pawp.shape, list(pawp.columns))
""")

md("## 2. EDA — targets and group means")
code("""
print('AdoptionSpeed distribution:'); print(adoption['AdoptionSpeed'].value_counts().sort_index())
print('Pawpularity describe:'); print(pawp['Pawpularity'].describe())
for col in ['Type', 'Gender', 'Color1']:
    print(f'--- AdoptionSpeed mean by {col} ---')
    print(adoption.groupby(col)['AdoptionSpeed'].agg(['count', 'mean']).query('count >= 30'))
print('Top missing (adoption):'); print((adoption.isna().mean().sort_values(ascending=False).head(5) * 100).round(2))
""")

md("## 3. Shared preprocessing + adoption baselines (GroupKFold by RescuerID: same rescuer never leaks across folds)")
code("""
CAT_CODES = ['Type','Breed1','Breed2','Gender','Color1','Color2','Color3','MaturitySize','FurLength',
             'Vaccinated','Dewormed','Sterilized','Health','State']
def preprocessor(df, cols):
    num = [c for c in cols if not (pd.api.types.is_string_dtype(df[c]) or str(df[c].dtype) == 'category')]
    cat = [c for c in cols if c not in num]
    tr = []
    if num: tr.append(('num', SimpleImputer(strategy='median'), num))
    if cat: tr.append(('cat', Pipeline([('imp', SimpleImputer(strategy='most_frequent')),
                        ('oh', OneHotEncoder(handle_unknown='ignore', sparse_output=False))]), cat))
    return ColumnTransformer(tr)
def add_text_features(df):
    out = df.copy()
    desc = out['Description'].fillna('').astype(str); name = out['Name'].fillna('').astype(str)
    out['DescCharLen'] = desc.str.len(); out['DescWordCount'] = desc.str.split().str.len().fillna(0)
    out['DescExclaim'] = desc.str.count('!'); out['HasName'] = (name.str.strip() != '').astype(int)
    out['NameLen'] = name.str.len(); return out
def sentiment_agg(pet_ids, sent_dir):
    rows = []
    for pid in pet_ids:
        p = sent_dir / f'{pid}.json'
        if not p.exists():
            rows.append((pid, np.nan, np.nan, np.nan, 0)); continue
        try:
            sents = json.loads(p.read_text(encoding='utf-8', errors='ignore')).get('sentences', [])
            sc = [float(s.get('sentiment', {}).get('score', 0.0)) for s in sents]
            mg = [float(s.get('sentiment', {}).get('magnitude', 0.0)) for s in sents]
            rows.append((pid, float(np.mean(sc)) if sc else np.nan, float(np.max(sc)) if sc else np.nan,
                         float(np.mean(mg)) if mg else np.nan, len(sents)))
        except Exception:
            rows.append((pid, np.nan, np.nan, np.nan, 0))
    return pd.DataFrame(rows, columns=['PetID','SentMeanScore','SentMaxScore','SentMeanMagnitude','SentSentenceCount'])
""")
code("""
adv = add_text_features(adoption)
sent_dir = adoption_path.parent.parent / 'train_sentiment'
print('sentiment dir:', sent_dir, sent_dir.exists())
if sent_dir.exists():
    adv = adv.merge(sentiment_agg(adv['PetID'].astype(str).tolist(), sent_dir), on='PetID', how='left')
for c in CAT_CODES:
    if c in adv.columns: adv[c] = adv[c].astype(str)
FEATS_V2 = [c for c in adv.columns if c not in {'PetID','Name','Description','RescuerID','AdoptionSpeed'}]
X, y, groups = adv[FEATS_V2], adv['AdoptionSpeed'].astype(int), adv['RescuerID']
cv = list(GroupKFold(5).split(X, y, groups=groups))
for name, model in [('dummy', DummyClassifier(strategy='most_frequent')),
                    ('random_forest', RandomForestClassifier(n_estimators=200, n_jobs=-1, random_state=SEED)),
                    ('hist_gradient_boosting', HistGradientBoostingClassifier(random_state=SEED))]:
    s = cross_validate(Pipeline([('pre', preprocessor(adv, FEATS_V2)), ('m', model)]), X, y, cv=cv,
                       scoring=['accuracy', 'neg_mean_absolute_error'])
    print(f"{name}: acc={s['test_accuracy'].mean():.4f} MAE={-s['test_neg_mean_absolute_error'].mean():.4f}")
print('Phase 1 tabular-only reference (local run): HGB acc 0.383 / MAE 0.984 — v2 text+sentiment is ~flat for HGB, RF gains.')
""")

md("## 4. Pawpularity: flags-only vs cheap image stats (verdict in Phase 3: neither beats dummy — no appeal model ships)")
code("""
flag_cols = [c for c in pawp.columns if c not in ('Id', 'Pawpularity')]
def img_stats(ids, img_dir):
    rows = []
    for i, pid in enumerate(ids):
        if i % 2000 == 0: print('images', i, '/', len(ids))
        p = img_dir / f'{pid}.jpg'
        if not p.exists():
            rows.append((pid, 0, np.nan, np.nan, np.nan, np.nan)); continue
        try:
            with Image.open(p) as im:
                t = im.convert('RGB').copy(); t.thumbnail((128, 128))
                arr = np.asarray(t).astype(float); gray = arr.mean(axis=2)
                gx = np.diff(gray, axis=1); gy = np.diff(gray, axis=0)
                rows.append((pid, 1, float(gray.mean()), float(gray.std()),
                             float(np.var(gx) + np.var(gy)) if gx.size and gy.size else 0.0,
                             float(arr.std(axis=2).mean())))
        except Exception:
            rows.append((pid, 0, np.nan, np.nan, np.nan, np.nan))
    return pd.DataFrame(rows, columns=['Id','ImgOK','Brightness','Contrast','Sharpness','Colorfulness'])
img_dir = pawp_path.parent / 'train'
print('image dir:', img_dir, img_dir.exists())
stats = img_stats(pawp['Id'].astype(str).tolist(), img_dir)
pawp2 = pawp.merge(stats, on='Id', how='left')
print('images OK:', int(pawp2['ImgOK'].sum()), '/', len(pawp2))
IMG_COLS = ['Brightness', 'Contrast', 'Sharpness', 'Colorfulness']
for label, cols in [('dummy', None), ('flags_only', flag_cols), ('flags_plus_image', flag_cols + IMG_COLS)]:
    if cols is None:
        model = DummyRegressor(strategy='mean'); Xp = pawp2[flag_cols]
    else:
        model = HistGradientBoostingRegressor(random_state=SEED); Xp = pawp2[cols]
    s = cross_validate(Pipeline([('pre', SimpleImputer(strategy='median')), ('m', model)]),
                       Xp, pawp2['Pawpularity'].astype(float), cv=KFold(5, shuffle=True, random_state=SEED),
                       scoring=['neg_root_mean_squared_error', 'neg_mean_absolute_error'])
    print(f"{label}: RMSE={-s['test_neg_root_mean_squared_error'].mean():.3f} MAE={-s['test_neg_mean_absolute_error'].mean():.3f}")
print('Decision: no predictive Pawpularity model in the demo — flags are a human checklist only.')
""")

md("## 5. Holdout error slices + per-class recall (honest failure analysis)")
code("""
tr, te = next(GroupShuffleSplit(1, test_size=0.2, random_state=SEED).split(X, y, groups=groups))
pipe = Pipeline([('pre', preprocessor(adv, FEATS_V2)), ('m', HistGradientBoostingClassifier(random_state=SEED))])
pipe.fit(X.iloc[tr], y.iloc[tr]); pred = pipe.predict(X.iloc[te])
print(f"holdout acc={accuracy_score(y.iloc[te], pred):.4f} MAE={mean_absolute_error(y.iloc[te], pred):.4f}")
print('per-class recall 0..4:', [round(float(x), 3) for x in recall_score(y.iloc[te], pred, average=None, labels=[0,1,2,3,4], zero_division=0)])
test = adv.iloc[te].copy(); test['_err'] = np.abs(y.iloc[te].values - pred)
for col in ['Type', 'Color1', 'Gender', 'State']:
    g = test.groupby(col)['_err'].agg(['count', 'mean']).query('count >= 50').sort_values('mean', ascending=False)
    print(f'--- MAE by {col} (worst 5) ---'); print(g.head(5))
""")

md("## 6. Unit economics (labelled assumptions — recompute in repo `src/economics.py`)")
code("""
WAIT_DAYS = {0: 0.5, 1: 4.0, 2: 19.0, 3: 60.0, 4: 120.0}  # ASSUMPTION midpoints (verify class meanings)
CARE_PER_DAY = 0.50  # ASSUMPTION USD/day (band 0.25-1.00)
for c, d in WAIT_DAYS.items(): print(f'class {c}: goal ${d * CARE_PER_DAY:.2f} (assumed)')
print('Design cost/1,000 users/month: $0.00 under static-hosting + precomputed/client-side assumptions (verify host limits).')
print('Scenario example (assumptions): 3% conversion x $5 gift, 5% bot-filtered -> 28.5 gifts, $142.50 gross per 1,000 users (before labelled payment-fee scenario).')
""")

md("## 7. Limitations & conclusion\n\n"
   "- Adoption-speed is hard: best CV accuracy ≈0.38 (majority class is ~28%); class 0 (same-day) recall = 0.0 — fast predictions are low-confidence and the demo says so.\n"
   "- Text/sentiment features ≈ flat for HistGB (RF gains); Pawpularity appeal prediction **rejected** (flags≈dummy, image stats worse) — demo ships checklist advice with no score claim.\n"
   "- Funding goals/conversions/fees are scenario assumptions (Section 6), never forecasts; wait-day midpoints must be verified against the original competition dictionary.\n"
   "- Demo fresh-input scorer is a distilled logistic preview (CV acc ≈0.34) labelled as such; this notebook's HGB is the full model. Simulated payments only.\n\n"
   "**TODO before submitting:** paste live demo URL in cell 1, attach this notebook publicly under Project Files, keep demo online through judging.")

nb.cells = C
nbf.write(nb, OUT)
print(f"Wrote {OUT} ({len(C)} cells)")
