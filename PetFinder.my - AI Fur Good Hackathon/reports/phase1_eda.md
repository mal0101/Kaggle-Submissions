# Phase 1 EDA — REAL DATA

## Real starter data found on disk.

Adoption CSV: `/Users/malakmekyassi/Documents/GitHub/Kaggle-Submissions/PetFinder.my - AI Fur Good Hackathon/data/petfinder-adoption-prediction/train/train.csv`

Pawpularity CSV: `/Users/malakmekyassi/Documents/GitHub/Kaggle-Submissions/PetFinder.my - AI Fur Good Hackathon/data/petfinder-pawpularity-score/train.csv`

### adoption — shape (14993, 24), target `AdoptionSpeed`

Columns:

```text
Type, Name, Age, Breed1, Breed2, Gender, Color1, Color2, Color3, MaturitySize, FurLength, Vaccinated, Dewormed, Sterilized, Health, Quantity, Fee, State, RescuerID, VideoAmt, Description, PetID, PhotoAmt, AdoptionSpeed
```

| column      |   n_missing |   pct_missing | dtype   |
|:------------|------------:|--------------:|:--------|
| Name        |        1265 |          8.44 | str     |
| Description |          13 |          0.09 | str     |
| Type        |           0 |          0    | int64   |
| PhotoAmt    |           0 |          0    | float64 |
| PetID       |           0 |          0    | str     |
| VideoAmt    |           0 |          0    | int64   |
| RescuerID   |           0 |          0    | str     |
| State       |           0 |          0    | int64   |
| Fee         |           0 |          0    | int64   |
| Quantity    |           0 |          0    | int64   |
| Health      |           0 |          0    | int64   |
| Sterilized  |           0 |          0    | int64   |
| Dewormed    |           0 |          0    | int64   |
| Vaccinated  |           0 |          0    | int64   |
| FurLength   |           0 |          0    | int64   |

Target summary: `{'dtype': 'int64', 'n_missing': 0, 'n_unique': 5, 'describe': {'count': 14993.0, 'mean': 2.5164, 'std': 1.1773, 'min': 0.0, '25%': 2.0, '50%': 2.0, '75%': 4.0, 'max': 4.0}, 'value_counts_top20': {4: 4197, 2: 4037, 3: 3259, 1: 3090, 0: 410}}`

Figure: `reports/phase1_adoption_target.png`

Target mean by `Type` (count ≥ 30):

|   Type |   count |   mean |
|-------:|--------:|-------:|
|      1 |    8132 | 2.6151 |
|      2 |    6861 | 2.3995 |

Target mean by `Gender` (count ≥ 30):

|   Gender |   count |    mean |
|---------:|--------:|--------:|
|        3 |    2180 | 2.58624 |
|        2 |    7277 | 2.56988 |
|        1 |    5536 | 2.41871 |

Target mean by `Color1` (count ≥ 30):

|   Color1 |   count |    mean |
|---------:|--------:|--------:|
|        2 |    3750 | 2.58427 |
|        4 |     634 | 2.5694  |
|        1 |    7427 | 2.53359 |
|        3 |     947 | 2.41288 |
|        7 |     667 | 2.3973  |
|        6 |     684 | 2.38158 |
|        5 |     884 | 2.35181 |

Target mean by `Color2` (count ≥ 30):

|   Color2 |   count |    mean |
|---------:|--------:|--------:|
|        4 |     870 | 2.6023  |
|        2 |    3313 | 2.5578  |
|        0 |    4471 | 2.5567  |
|        3 |     710 | 2.52113 |
|        7 |    3438 | 2.46946 |
|        5 |    1128 | 2.44415 |
|        6 |    1063 | 2.37347 |

Validation: GroupKFold(n=5) by RescuerID (leakage-safe: same rescuer never in train+test)
Features: ['Type', 'Age', 'Breed1', 'Breed2', 'Gender', 'Color1', 'Color2', 'Color3', 'MaturitySize', 'FurLength', 'Vaccinated', 'Dewormed', 'Sterilized', 'Health', 'Quantity', 'Fee', 'State', 'VideoAmt', 'PhotoAmt']
Dropped (Phase 1): ['Name', 'RescuerID', 'Description', 'PetID', 'AdoptionSpeed']


Holdout RandomForest slice MAE (adoption):

| group_col    |   Type |   count |    mean |   mean_error |   Gender |   Color1 |   Color2 |   Color3 |   MaturitySize |   FurLength |   Vaccinated |   Dewormed |   Sterilized |   Health |   VideoAmt |   _err |
|:-------------|-------:|--------:|--------:|-------------:|---------:|---------:|---------:|---------:|---------------:|------------:|-------------:|-----------:|-------------:|---------:|-----------:|-------:|
| Type         |      1 |    1279 | 2.6208  |     0.964034 |      nan |      nan |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Type         |      2 |    1250 | 2.3744  |     1.096    |      nan |      nan |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Gender       |    nan |     409 | 2.56968 |     1.03178  |        3 |      nan |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Gender       |    nan |    1212 | 2.56931 |     1.03713  |        2 |      nan |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Gender       |    nan |     908 | 2.37335 |     1.01762  |        1 |      nan |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color1       |    nan |     588 | 2.61395 |     0.957483 |      nan |        2 |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color1       |    nan |     119 | 2.58824 |     1.01681  |      nan |        4 |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color1       |    nan |     134 | 2.54478 |     0.992537 |      nan |        3 |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color1       |    nan |    1281 | 2.48946 |     1.05543  |      nan |        1 |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color1       |    nan |     120 | 2.36667 |     1        |      nan |        7 |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color1       |    nan |     173 | 2.3526  |     1.15029  |      nan |        5 |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color1       |    nan |     114 | 2.22807 |     1.00877  |      nan |        6 |      nan |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color2       |    nan |     117 | 2.66667 |     1.07692  |      nan |      nan |        3 |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color2       |    nan |     764 | 2.58377 |     0.998691 |      nan |      nan |        0 |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color2       |    nan |     521 | 2.51056 |     1.01727  |      nan |      nan |        2 |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color2       |    nan |     153 | 2.50327 |     1.00654  |      nan |      nan |        4 |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color2       |    nan |     566 | 2.43993 |     1.02473  |      nan |      nan |        7 |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color2       |    nan |     221 | 2.36652 |     1.04977  |      nan |      nan |        5 |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color2       |    nan |     187 | 2.34759 |     1.16578  |      nan |      nan |        6 |      nan |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color3       |    nan |    1733 | 2.53837 |     1.00289  |      nan |      nan |      nan |        0 |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color3       |    nan |      79 | 2.49367 |     0.848101 |      nan |      nan |      nan |        6 |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color3       |    nan |      35 | 2.45714 |     0.971429 |      nan |      nan |      nan |        4 |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color3       |    nan |     588 | 2.41497 |     1.12585  |      nan |      nan |      nan |        7 |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color3       |    nan |      73 | 2.32877 |     1.05479  |      nan |      nan |      nan |        5 |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| Color3       |    nan |      21 | 2.28571 |     1.19048  |      nan |      nan |      nan |        3 |            nan |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| MaturitySize |    nan |     209 | 2.58373 |     1.12919  |      nan |      nan |      nan |      nan |              3 |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| MaturitySize |    nan |    1644 | 2.52555 |     0.98601  |      nan |      nan |      nan |      nan |              2 |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| MaturitySize |    nan |     672 | 2.4122  |     1.09524  |      nan |      nan |      nan |      nan |              1 |         nan |          nan |        nan |          nan |      nan |        nan |    nan |
| FurLength    |    nan |    1514 | 2.57133 |     1.01519  |      nan |      nan |      nan |      nan |            nan |           1 |          nan |        nan |          nan |      nan |        nan |    nan |
| FurLength    |    nan |     860 | 2.4314  |     1.04767  |      nan |      nan |      nan |      nan |            nan |           2 |          nan |        nan |          nan |      nan |        nan |    nan |
### pawpularity — shape (9912, 14), target `Pawpularity`

Columns:

```text
Id, Subject Focus, Eyes, Face, Near, Action, Accessory, Group, Collage, Human, Occlusion, Info, Blur, Pawpularity
```

| column        |   n_missing |   pct_missing | dtype   |
|:--------------|------------:|--------------:|:--------|
| Id            |           0 |             0 | str     |
| Subject Focus |           0 |             0 | int64   |
| Eyes          |           0 |             0 | int64   |
| Face          |           0 |             0 | int64   |
| Near          |           0 |             0 | int64   |
| Action        |           0 |             0 | int64   |
| Accessory     |           0 |             0 | int64   |
| Group         |           0 |             0 | int64   |
| Collage       |           0 |             0 | int64   |
| Human         |           0 |             0 | int64   |
| Occlusion     |           0 |             0 | int64   |
| Info          |           0 |             0 | int64   |
| Blur          |           0 |             0 | int64   |
| Pawpularity   |           0 |             0 | int64   |

Target summary: `{'dtype': 'int64', 'n_missing': 0, 'n_unique': 100, 'describe': {'count': 9912.0, 'mean': 38.039, 'std': 20.592, 'min': 1.0, '25%': 25.0, '50%': 33.0, '75%': 46.0, 'max': 100.0}, 'value_counts_top20': {28: 318, 30: 318, 26: 316, 31: 312, 29: 304, 27: 302, 32: 291, 100: 288, 25: 285, 24: 255, 23: 249, 35: 247, 34: 247, 22: 242, 33: 239, 36: 229, 37: 225, 40: 192, 21: 190, 42: 184}}`

Figure: `reports/phase1_pawpularity_target.png`

Target mean by `Subject Focus` (count ≥ 30):

|   Subject Focus |   count |    mean |
|----------------:|--------:|--------:|
|               0 |    9638 | 38.0733 |
|               1 |     274 | 36.8358 |

Target mean by `Eyes` (count ≥ 30):

|   Eyes |   count |    mean |
|-------:|--------:|--------:|
|      0 |    2254 | 38.2928 |
|      1 |    7658 | 37.9644 |

Target mean by `Face` (count ≥ 30):

|   Face |   count |    mean |
|-------:|--------:|--------:|
|      1 |    8960 | 38.0929 |
|      0 |     952 | 37.5326 |

Target mean by `Near` (count ≥ 30):

|   Near |   count |    mean |
|-------:|--------:|--------:|
|      1 |    8540 | 38.0473 |
|      0 |    1372 | 37.9876 |

Validation: KFold(n=5, shuffle, seed=42)
Features: ['Subject Focus', 'Eyes', 'Face', 'Near', 'Action', 'Accessory', 'Group', 'Collage', 'Human', 'Occlusion', 'Info', 'Blur']
Dropped (Phase 1): ['Id', 'Pawpularity']


Holdout RandomForest slice MAE (pawpularity):

| group_col     |   Subject Focus |   count |    mean |   mean_error |   Eyes |   Face |   Near |   Action |   Accessory |   Group |   Collage |   Human |   Occlusion |   Info |   Blur |
|:--------------|----------------:|--------:|--------:|-------------:|-------:|-------:|-------:|---------:|------------:|--------:|----------:|--------:|------------:|-------:|-------:|
| Subject Focus |               0 |    1939 | 38.1238 |      15.8837 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Subject Focus |               1 |      44 | 34.8182 |      14.325  |    nan |    nan |    nan |      nan |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Eyes          |             nan |     431 | 39.065  |      17.2486 |      0 |    nan |    nan |      nan |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Eyes          |             nan |    1552 | 37.7687 |      15.4605 |      1 |    nan |    nan |      nan |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Face          |             nan |     174 | 38.8851 |      17.1908 |    nan |      0 |    nan |      nan |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Face          |             nan |    1809 | 37.9701 |      15.7201 |    nan |      1 |    nan |      nan |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Near          |             nan |     299 | 38.2308 |      16.3774 |    nan |    nan |      0 |      nan |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Near          |             nan |    1684 | 38.0184 |      15.7554 |    nan |    nan |      1 |      nan |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Action        |             nan |    1962 | 38.08   |      15.8299 |    nan |    nan |    nan |        0 |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Action        |             nan |      21 | 35.2857 |      17.644  |    nan |    nan |    nan |        1 |         nan |     nan |       nan |     nan |         nan |    nan |    nan |
| Accessory     |             nan |    1846 | 38.0964 |      15.7311 |    nan |    nan |    nan |      nan |           0 |     nan |       nan |     nan |         nan |    nan |    nan |
| Accessory     |             nan |     137 | 37.4307 |      17.4395 |    nan |    nan |    nan |      nan |           1 |     nan |       nan |     nan |         nan |    nan |    nan |
| Group         |             nan |     267 | 38.6704 |      14.8785 |    nan |    nan |    nan |      nan |         nan |       1 |       nan |     nan |         nan |    nan |    nan |
| Group         |             nan |    1716 | 37.954  |      16.0002 |    nan |    nan |    nan |      nan |         nan |       0 |       nan |     nan |         nan |    nan |    nan |
| Collage       |             nan |    1882 | 38.1121 |      15.8765 |    nan |    nan |    nan |      nan |         nan |     nan |         0 |     nan |         nan |    nan |    nan |
| Collage       |             nan |     101 | 36.901  |      15.3398 |    nan |    nan |    nan |      nan |         nan |     nan |         1 |     nan |         nan |    nan |    nan |
| Human         |             nan |     308 | 38.8571 |      15.3293 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |       1 |         nan |    nan |    nan |
| Human         |             nan |    1675 | 37.9021 |      15.9448 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |       0 |         nan |    nan |    nan |
| Occlusion     |             nan |     331 | 38.6888 |      15.5663 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |     nan |           1 |    nan |    nan |
| Occlusion     |             nan |    1652 | 37.9225 |      15.9058 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |     nan |           0 |    nan |    nan |
| Info          |             nan |    1857 | 38.1271 |      15.8374 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |     nan |         nan |      0 |    nan |
| Info          |             nan |     126 | 36.9206 |      16.0223 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |     nan |         nan |      1 |    nan |
| Blur          |             nan |    1866 | 38.2353 |      15.9309 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |     nan |         nan |    nan |      0 |
| Blur          |             nan |     117 | 35.1026 |      14.5448 |    nan |    nan |    nan |      nan |         nan |     nan |       nan |     nan |         nan |    nan |      1 |
