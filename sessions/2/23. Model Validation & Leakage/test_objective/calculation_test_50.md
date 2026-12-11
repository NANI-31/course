# Calculation & Execution Trace Test — Model Validation & Leakage (50 Questions)

### 1. Question

A dataset of `1,200` observations is partitioned using `KFold(n_splits=8, shuffle=True, random_state=42)`. What are the validation fold size and training fold size in each round?

- [ ] **A.** Validation: `150` observations; Training: `1,050` observations
- [ ] **B.** Validation: `120` observations; Training: `1,080` observations
- [ ] **C.** Validation: `200` observations; Training: `1,000` observations
- [ ] **D.** Validation: `1,050` observations; Training: `150` observations

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `1,200 / 8 = 150` observations per validation fold, leaving `1,200 - 150 = 1,050` observations in the `7` remaining folds for training.
- **Option B (Incorrect):** `120` and `1,080` correspond to `n_splits=10`, not `8`.
- **Option C (Incorrect):** `200` and `1,000` correspond to `n_splits=6`, not `8`.
- **Option D (Incorrect):** Validation and training sizes are swapped.

</details>

---

### 2. Question

An imbalanced churn dataset has `1,500` customers with a `6%` churn rate (`90` churners, `1,410` non-churners). When split using `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`, what are the exact class counts in each validation fold and each training fold?

- [ ] **A.** Validation fold: `18` churners, `282` non-churners (`300` total); Training fold: `72` churners, `1,128` non-churners (`1,200` total)
- [ ] **B.** Validation fold: `90` churners, `210` non-churners (`300` total); Training fold: `0` churners, `1,200` non-churners (`1,200` total)
- [ ] **C.** Validation fold: `15` churners, `285` non-churners (`300` total); Training fold: `75` churners, `1,125` non-churners (`1,200` total)
- [ ] **D.** Validation fold: `30` churners, `270` non-churners (`300` total); Training fold: `60` churners, `1,140` non-churners (`1,200` total)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Across `5` stratified folds: `90 / 5 = 18` churners and `1,410 / 5 = 282` non-churners (`18 + 282 = 300`) per validation fold; `90 - 18 = 72` churners and `1,410 - 282 = 1,128` non-churners (`72 + 1,128 = 1,200`) per training fold.
- **Option B (Incorrect):** Placing all `90` churners in one fold violates stratification.
- **Option C (Incorrect):** `15 / 300 = 5%`, not `6%`.
- **Option D (Incorrect):** `30 / 300 = 10%`, not `6%`.

</details>

---

### 3. Question

You run `GridSearchCV` with `param_grid = {'C': [0.01, 0.1, 1], 'penalty': ['l1', 'l2'], 'solver': ['liblinear', 'saga'], 'class_weight': [None, 'balanced']}` and `cv=5`. Compare total model fits when `refit=True` (default) versus `refit=False`.

- [ ] **A.** `refit=True`: `121` fits; `refit=False`: `120` fits
- [ ] **B.** `refit=True`: `120` fits; `refit=False`: `24` fits
- [ ] **C.** `refit=True`: `25` fits; `refit=False`: `24` fits
- [ ] **D.** `refit=True`: `241` fits; `refit=False`: `240` fits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total hyperparameter combinations = `3 × 2 × 2 × 2 = 24`. Across `5`-fold CV, `24 × 5 = 120` CV fits run. With `refit=True`, `+1` final fit runs on the full training set (`120 + 1 = 121` fits); with `refit=False`, that final refit is skipped (`120` fits).
- **Option B (Incorrect):** `refit=False` still runs all `120` CV fits (`24 × 5`), not just `24`.
- **Option C (Incorrect):** `24` ignores the `5` CV folds per combination.
- **Option D (Incorrect):** `240` assumes `cv=10`, not `cv=5`.

</details>

---

### 4. Question

A `RandomizedSearchCV` pipeline runs with `n_iter=30`, `cv=10`, and `refit=True`. How many total pipeline fits are executed when `.fit(X_train, y_train)` is called? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `301`

#### Explanations:
- Total CV fits = `n_iter × cv = 30 × 10 = 300`.
- Adding `+1` for `refit=True` on `(X_train, y_train)` yields `300 + 1 = 301` total fits.

</details>

---

### 5. Question

A `MinMaxScaler` is fit on a training feature whose values are `[20, 40, 60, 80, 100]`. What scaled value does `55` map to? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.4375`

#### Explanations:
- Training `min(x) = 20`, `max(x) = 100`, range = `100 - 20 = 80`.
- `x_scaled = (55 - 20) / 80 = 35 / 80 = 0.4375`.

</details>

---

### 6. Question

A training feature has mean `μ = 50` and standard deviation `σ = 12`. Using `StandardScaler` fit on `X_train`, which transformed values are exact? Select every correct statement.

- [ ] **A.** `x = 26` transforms to `-2.0`.
- [ ] **B.** `x = 68` transforms to `1.5`.
- [ ] **C.** `x = 50` transforms to `0.0`.
- [ ] **D.** `x = 62` transforms to `0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(26 - 50) / 12 = -24 / 12 = -2.0`.
- **Option B (Correct):** `(68 - 50) / 12 = 18 / 12 = 1.5`.
- **Option C (Correct):** `(50 - 50) / 12 = 0 / 12 = 0.0`.
- **Option D (Incorrect):** `(62 - 50) / 12 = 12 / 12 = 1.0`, not `0.5`.

</details>

---

### 7. Question

Consider a `64`-observation dataset evaluated with `StratifiedKFold`. By how many percentage points does a single misclassified observation change a validation fold's accuracy under `n_splits=8` versus `n_splits=4`?

- [ ] **A.** `n_splits=8`: `12.5%` per error; `n_splits=4`: `6.25%` per error
- [ ] **B.** `n_splits=8`: `6.25%` per error; `n_splits=4`: `12.5%` per error
- [ ] **C.** `n_splits=8`: `8.0%` per error; `n_splits=4`: `4.0%` per error
- [ ] **D.** `n_splits=8`: `1.5625%` per error; `n_splits=4`: `1.5625%` per error

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `n_splits=8`, each validation fold has `64 / 8 = 8` samples, so `1` error swings fold accuracy by `1 / 8 = 12.5%`. With `n_splits=4`, each fold has `64 / 4 = 16` samples, so `1` error swings fold accuracy by `1 / 16 = 6.25%`.
- **Option B (Incorrect):** Values for `n_splits=8` and `n_splits=4` are swapped.
- **Option C (Incorrect):** Confuses `n_splits` with percentage swing.
- **Option D (Incorrect):** `1 / 64 = 1.5625%` is the swing across the full 64-row dataset, not inside a single fold.

</details>

---

### 8. Question

In `RandomForest.ipynb` on the `load_breast_cancer()` splits (`455` train samples, `114` test samples), which exact misclassification counts match the printed accuracies? Select every correct statement.

- [ ] **A.** `forest` (`n_estimators=100`, default `max_depth=None`) had `0` training errors (`455/455 = 1.0`) and `5` test errors (`109/114 = 0.95614...`).
- [ ] **B.** `best_forest` (`n_estimators=100, max_depth=4`) had `3` training errors (`452/455 = 0.9934066...`) and `5` test errors (`109/114 = 0.95614...`).
- [ ] **C.** `single_tree` (`max_depth=4`) had `7` test errors (`107/114 = 0.9385965...`).
- [ ] **D.** `n_estimators=5` (`Test accuracy = 0.9386`) had `10` test errors.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1.0 × 455 = 455` (`0` errors); `0.956140350877193 × 114 = 109` (`114 - 109 = 5` errors).
- **Option B (Correct):** `0.9934065934065934 × 455 = 452` (`455 - 452 = 3` errors); test has `5` errors (`109/114`).
- **Option C (Correct):** `0.9385964912280702 × 114 = 107` (`114 - 107 = 7` errors).
- **Option D (Incorrect):** `0.9386` corresponds to `107/114`, which is `7` errors, not `10` (`104/114 = 0.9123`).

</details>

---

### 9. Question

A `StandardScaler` fit on `X_train` recorded `μ = 32` and `σ = 8` for feature `age`. If a transformed observation has scaled value `z = 1.75`, what was its original raw `age`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `46`

#### Explanations:
- Since `z = (x - μ) / σ`, solving for `x` gives `x = μ + z × σ`.
- `x = 32 + 1.75 × 8 = 32 + 14 = 46`.

</details>

---

### 10. Question

A `MinMaxScaler` fit on `X_train` recorded `min = 200` and `max = 1,000` for `length_of_stay_bill`. If a scaled value equals `0.85`, what was the original unscaled value?

- [ ] **A.** `850`
- [ ] **B.** `880`
- [ ] **C.** `680`
- [ ] **D.** `900`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.85 × 1,000 = 850` ignores the non-zero minimum `200`.
- **Option B (Correct):** `x = min + x_scaled × (max - min) = 200 + 0.85 × (1,000 - 200) = 200 + 0.85 × 800 = 200 + 680 = 880`.
- **Option C (Incorrect):** `680` is `0.85 × 800` before adding `min = 200`.
- **Option D (Incorrect):** `900` corresponds to `x_scaled = 0.875`.

</details>

---

### 11. Question

A multiclass dataset has `450` observations distributed across 3 classes as `Class 0: 150`, `Class 1: 200`, `Class 2: 100`. Under `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`, what are the exact class counts in each validation fold and each training fold?

- [ ] **A.** Validation fold: `(30, 40, 20)` totaling `90`; Training fold: `(120, 160, 80)` totaling `360`
- [ ] **B.** Validation fold: `(30, 30, 30)` totaling `90`; Training fold: `(120, 170, 70)` totaling `360`
- [ ] **C.** Validation fold: `(15, 20, 10)` totaling `45`; Training fold: `(135, 180, 90)` totaling `405`
- [ ] **D.** Validation fold: `(40, 50, 20)` totaling `110`; Training fold: `(110, 150, 80)` totaling `340`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dividing each class count by `5` gives `150/5 = 30`, `200/5 = 40`, and `100/5 = 20` (`30 + 40 + 20 = 90`) in each validation fold; subtracting from totals leaves `(120, 160, 80)` totaling `360` in each training fold.
- **Option B (Incorrect):** `(30, 30, 30)` ignores the original `150:200:100` class proportions.
- **Option C (Incorrect):** `(15, 20, 10)` corresponds to `n_splits=10`, not `5`.
- **Option D (Incorrect):** Does not divide `450` into 5 equal folds of `90`.

</details>

---

### 12. Question

A dataset of `5,000` rows is first split `80/20` into `train_val` and an untouched `test` set. Then `10`-fold CV is run on `train_val`. How many rows are in each CV training fold and each CV validation fold?

- [ ] **A.** CV Training fold: `3,600` rows; CV Validation fold: `400` rows
- [ ] **B.** CV Training fold: `4,500` rows; CV Validation fold: `500` rows
- [ ] **C.** CV Training fold: `3,200` rows; CV Validation fold: `800` rows
- [ ] **D.** CV Training fold: `4,000` rows; CV Validation fold: `1,000` rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `train_val` has `0.80 × 5,000 = 4,000` rows (`test = 1,000`). Dividing `4,000` into `10` CV folds gives `4,000 / 10 = 400` validation rows and `4,000 - 400 = 3,600` training rows per fold.
- **Option B (Incorrect):** `4,500 / 500` runs `10`-fold CV on all `5,000` rows without holding out the `20%` test set.
- **Option C (Incorrect):** `3,200 / 800` corresponds to `5`-fold CV on `4,000` rows.
- **Option D (Incorrect):** `4,000` and `1,000` are the outer `train_val` and `test` sizes, not the inner CV fold sizes.

</details>

---

### 13. Question

Compare parameter counts based on `Notes.md`: a linear regression `y = b0 + b1*x1 + ... + b8*x8` with `8` input features versus Llama `70B` (`70 × 10⁹` parameters). Which statements are exact? Select every correct statement.

- [ ] **A.** The `8`-feature linear regression has `9` parameters (`b0` intercept + `8` slopes).
- [ ] **B.** If a Random Forest selects the top `20` features out of `30` and feeds them into `LogisticRegression`, that linear model has `21` parameters.
- [ ] **C.** Llama `70B` has roughly `7.78 × 10⁹` (`~7.78 billion`) times as many parameters as the `8`-feature linear regression (`9` parameters).
- [ ] **D.** Llama `70B` has `70 × 10⁶` (`70 million`) parameters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `8` feature weights + `1` intercept `b0` = `9` parameters.
- **Option B (Correct):** `20` feature weights + `1` intercept `b0` = `21` parameters.
- **Option C (Correct):** `70 × 10⁹ / 9 ≈ 7.7778 × 10⁹`.
- **Option D (Incorrect):** `Notes.md` explicitly defines `70B` as `70 × 10⁹` (`70 billion`), not `70 × 10⁶`.

</details>

---

### 14. Question

In `RandomForestClassifier`, the default `max_features="sqrt"` evaluates `int(√n_features)` candidate features at each node split. How many features are considered per split on datasets with `64`, `49`, and `30` features respectively?

- [ ] **A.** `8`, `7`, and `5` features
- [ ] **B.** `32`, `24`, and `15` features
- [ ] **C.** `64`, `49`, and `30` features
- [ ] **D.** `8`, `7`, and `6` features

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `int(√64) = 8`, `int(√49) = 7`, and `int(√30) = int(5.477) = 5` (`int()` floors the square root).
- **Option B (Incorrect):** Halving features (`0.5 × n_features`) is not `"sqrt"`.
- **Option C (Incorrect):** Using all features at each split corresponds to `max_features=None`, not `"sqrt"`.
- **Option D (Incorrect):** `√30 = 5.477` truncates to `5`, not rounds up to `6`.

</details>

---

### 15. Question

In a fitted `RandomForestClassifier` trained on `30` features (like `best_forest` in `Copy_of_RandomForest.ipynb`), suppose the first `29` features have `feature_importances_` summing to `0.8735`. What MUST the `feature_importances_` value of the `30`th feature equal? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.1265`

#### Explanations:
- Scikit-Learn normalizes Mean Decrease in Gini `feature_importances_` so that the sum over all `30` features equals `1.0`.
- Therefore, the `30`th feature's importance = `1.0 - 0.8735 = 0.1265`.

</details>

---

### 16. Question

In `Cross_validation.ipynb` Cell 0 (`patient_readmission.csv` has `40` patients: `21` readmitted, `19` not readmitted), `train_test_split(X, y, test_size=0.25, random_state=rs, stratify=y)` is executed. How many rows are in `Xtr` (`train`) and `Xte` (`test`), and what are the closest stratified class counts in `Xte` (`len(yte) == 10`)?

- [ ] **A.** `Xtr`: `30` rows; `Xte`: `10` rows (`5` readmitted, `5` not readmitted)
- [ ] **B.** `Xtr`: `32` rows; `Xte`: `8` rows (`4` readmitted, `4` not readmitted)
- [ ] **C.** `Xtr`: `25` rows; `Xte`: `15` rows (`8` readmitted, `7` not readmitted)
- [ ] **D.** `Xtr`: `30` rows; `Xte`: `10` rows (`10` readmitted, `0` not readmitted)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.25 × 40 = 10` rows in `Xte` and `30` rows in `Xtr`. Stratified `25%` of `21` is `5.25` (rounds to `5`) and `25%` of `19` is `4.75` (rounds to `5`), so `Xte` receives `5` readmitted and `5` not readmitted (`Xtr` receives `16` readmitted and `14` not readmitted).
- **Option B (Incorrect):** `32 / 8` corresponds to `test_size=0.20`, not `0.25`.
- **Option C (Incorrect):** `25 / 15` corresponds to `test_size=0.375`.
- **Option D (Incorrect):** Putting `10` positives and `0` negatives contradicts `stratify=y`.

</details>

---

### 17. Question

During `5`-fold CV on `1,000` observations (`KFold(n_splits=5)`), every observation appears in training folds and validation folds across the complete run. Across all `5` rounds combined, how many times is each individual observation used for training versus validation?

- [ ] **A.** Used `4` times in training sets and `1` time in a validation set (`5` total appearances, `0` overlap within any single round)
- [ ] **B.** Used `5` times in training sets and `1` time in a validation set
- [ ] **C.** Used `1` time in a training set and `4` times in validation sets
- [ ] **D.** Used `2` times in training sets and `3` times in validation sets

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `K`-fold CV (`K=5`), the dataset is partitioned into `5` disjoint folds; each fold serves as validation exactly `1` time and joins the remaining `K - 1 = 4` folds in training `4` times.
- **Option B (Incorrect):** An observation cannot appear in training in all `5` rounds without leaking into its own validation round.
- **Option C (Incorrect):** Training and validation counts are reversed.
- **Option D (Incorrect):** Only valid if `K=5` rotated `3`-fold validation, which is not standard `K`-fold CV.

</details>

---

### 18. Question

In `GridSearchCV(pipe, param_grid, cv=StratifiedKFold(n_splits=5), scoring='f1')`, `param_grid` tests `C` across `[0.001, 0.01, 0.1, 1, 10, 100]` and `class_weight` across `[None, 'balanced']`. If each individual fold fit takes `0.4` seconds and the final `refit=True` fit takes `0.5` seconds, what is the total runtime?

- [ ] **A.** `24.5` seconds
- [ ] **B.** `24.0` seconds
- [ ] **C.** `4.8` seconds
- [ ] **D.** `2.9` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `6 (C values) × 2 (class_weight values) = 12` combinations. With `5` CV folds: `12 × 5 = 60` CV fits taking `60 × 0.4 = 24.0` seconds, plus `0.5` seconds for the final `refit=True` fit on full training data = `24.5` seconds.
- **Option B (Incorrect):** `24.0` seconds omits the `0.5` s final refit.
- **Option C (Incorrect):** `4.8` seconds (`12 × 0.4`) forgets the `5` CV folds per combination.
- **Option D (Incorrect):** `2.9` seconds (`6 × 0.4 + 0.5`) ignores `class_weight` and `cv=5`.

</details>

---

### 19. Question

In a dataset with `40` observations (`Cross_validation.ipynb`), what is the difference between the highest possible single-fold validation accuracy below `1.0` and the next-lower discrete fold accuracy for `n_splits=5` (`8` rows per fold)?

- [ ] **A.** `0.875 - 0.750 = 0.125` (`12.5` percentage points)
- [ ] **B.** `0.900 - 0.800 = 0.100` (`10.0` percentage points)
- [ ] **C.** `0.950 - 0.900 = 0.050` (`5.0` percentage points)
- [ ] **D.** `0.875 - 0.625 = 0.250` (`25.0` percentage points)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `8` validation observations per fold, possible accuracies are `k/8` (`0, 0.125, ..., 0.625, 0.750, 0.875, 1.0`). The highest below `1.0` is `7/8 = 0.875`, and the next-lower discrete accuracy is `6/8 = 0.750`, differing by `1/8 = 0.125`.
- **Option B (Incorrect):** Multiples of `0.1` require `10` rows per fold, not `8`.
- **Option C (Incorrect):** Multiples of `0.05` require `20` rows per fold, not `8`.
- **Option D (Incorrect):** `0.875 - 0.625 = 2/8 = 0.250` skips `6/8 = 0.750`.

</details>

---

### 20. Question

In `Copy_of_RandomForest.ipynb`, `importances = pd.Series(best_forest.feature_importances_, index=data.feature_names)` has `worst area = 0.143693` (rank 1) and `smoothness error = 0.001168` (rank 30). Roughly how many times higher is `worst area`'s Mean Decrease in Gini importance than `smoothness error`'s?

- [ ] **A.** About `123×` higher
- [ ] **B.** About `12.3×` higher
- [ ] **C.** About `1,230×` higher
- [ ] **D.** About `0.14×` higher

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.143693 / 0.001168 ≈ 123.02`, meaning `worst area` contributes roughly `123` times as much impurity reduction as `smoothness error`.
- **Option B (Incorrect):** Off by a factor of `10`.
- **Option C (Incorrect):** Off by a factor of `10` in the other direction.
- **Option D (Incorrect):** `0.143693 - 0.001168 ≈ 0.1425` is the absolute difference, not the ratio.

</details>

---

### 21. Question

A hospital dataset of `3,200` patients (`5%` readmitted = `160` positive, `3,040` negative) undergoes a two-stage split: first `train_test_split(..., test_size=0.15, stratify=y, random_state=42)` holds out `test`, and then `StratifiedKFold(n_splits=4, shuffle=True, random_state=42)` runs on the `85%` `train_val` pool. Which counts are exact? Select every correct statement.

- [ ] **A.** Holdout `test` set: `480` patients (`24` positive, `456` negative).
- [ ] **B.** `train_val` pool: `2,720` patients (`136` positive, `2,584` negative).
- [ ] **C.** Each CV validation fold: `680` patients (`34` positive, `646` negative).
- [ ] **D.** Each CV training fold: `2,040` patients (`102` positive, `1,938` negative).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `0.15 × 3,200 = 480`; `5%` of `480 = 24` positive, `456` negative.
- **Option B (Correct):** `3,200 - 480 = 2,720`; `160 - 24 = 136` positive, `3,040 - 456 = 2,584` negative.
- **Option C (Correct):** `2,720 / 4 = 680` per fold; `136 / 4 = 34` positive, `2,584 / 4 = 646` negative.
- **Option D (Correct):** `2,720 - 680 = 2,040`; `136 - 34 = 102` positive, `2,584 - 646 = 1,938` negative.

</details>

---

### 22. Question

In `Cross_validation.ipynb` Cell 3, suppose `scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")` returns `array([0.76, 0.80, 0.72, 0.84, 0.78])`. Compute `scores.mean()` and `scores.std()` (using NumPy's default `ddof=0`).

- [ ] **A.** Mean: `0.78`, Std: `0.04`
- [ ] **B.** Mean: `0.78`, Std: `0.0447`
- [ ] **C.** Mean: `0.78`, Std: `0.0016`
- [ ] **D.** Mean: `0.80`, Std: `0.04`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `mean = (0.76 + 0.80 + 0.72 + 0.84 + 0.78) / 5 = 3.90 / 5 = 0.78`. Deviations from `0.78` are `[-0.02, +0.02, -0.06, +0.06, 0.00]`. Sum of squares = `0.0004 + 0.0004 + 0.0036 + 0.0036 + 0 = 0.0080`. Variance (`ddof=0`) = `0.0080 / 5 = 0.0016`. `Std = √0.0016 = 0.04`.
- **Option B (Incorrect):** `0.0447` (`√(0.0080 / 4)`) uses `ddof=1` instead of `ddof=0`.
- **Option C (Incorrect):** `0.0016` is variance (`σ²`), not standard deviation (`σ`).
- **Option D (Incorrect):** `0.80` is not the mean (`3.90 / 5 = 0.78`).

</details>

---

### 23. Question

A `4`-fold `cross_val_score` run returns `array([0.91, 0.89, 0.93, 0.87])`. What are the exact mean and population standard deviation (`ddof=0`, rounded to 4 decimal places)?

- [ ] **A.** Mean: `0.9000`, Std: `0.0224`
- [ ] **B.** Mean: `0.9000`, Std: `0.0258`
- [ ] **C.** Mean: `0.9000`, Std: `0.0005`
- [ ] **D.** Mean: `0.9100`, Std: `0.0224`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `mean = (0.91 + 0.89 + 0.93 + 0.87) / 4 = 3.60 / 4 = 0.90`. Deviations from `0.90`: `[+0.01, -0.01, +0.03, -0.03]`. Sum of squares = `0.0001 + 0.0001 + 0.0009 + 0.0009 = 0.0020`. Variance (`ddof=0`) = `0.0020 / 4 = 0.0005`. `Std = √0.0005 ≈ 0.02236 ≈ 0.0224`.
- **Option B (Incorrect):** `0.0258` (`√(0.0020 / 3)`) uses `ddof=1`.
- **Option C (Incorrect):** `0.0005` is the variance before taking the square root.
- **Option D (Incorrect):** `0.9100` is the first fold, not the mean.

</details>

---

### 24. Question

Quantify `StandardScaler` leakage: suppose `X_train` has values `[10, 20, 30]` and `X_test` has `[100]`. Using `ddof=0` (Scikit-Learn's `StandardScaler` convention), compute the scaled value of `x = 30` when `StandardScaler` is fit ONLY on `X_train` (`[10, 20, 30]`) versus when it is fit leakily on the combined dataset (`[10, 20, 30, 100]`).

- [ ] **A.** Clean (train-only): `+1.2247`; Leaky (all data): `-0.2828` (even flipping the sign of `x = 30` from above-mean to below-mean!)
- [ ] **B.** Clean (train-only): `-0.2828`; Leaky (all data): `+1.2247`
- [ ] **C.** Clean (train-only): `+1.0000`; Leaky (all data): `+0.5000`
- [ ] **D.** Clean (train-only): `+1.2247`; Leaky (all data): `+0.2828`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Clean (`[10, 20, 30]`): `μ = 20`, `σ = √(((10-20)² + 0 + (30-20)²)/3) = √(200/3) ≈ 8.16497`. Thus `z(30) = (30 - 20) / 8.16497 = +1.2247`.
  - Leaky (`[10, 20, 30, 100]`): `μ = 40`, `σ = √(((10-40)² + (20-40)² + (30-40)² + (100-40)²)/4) = √((900 + 400 + 100 + 3600)/4) = √1250 ≈ 35.35534`. Thus `z(30) = (30 - 40) / 35.35534 = -0.2828`.
  - Test outlier `100` pulled `μ` up to `40`, flipping `x = 30` from `+1.2247` to `-0.2828`!
- **Option B (Incorrect):** Clean and leaky results are swapped.
- **Option C (Incorrect):** `+1.0000` uses `ddof=1` (`s = 10`) on train and miscomputes leaky scaling.
- **Option D (Incorrect):** Because `30 < 40` (the leaky mean), the leaky z-score is negative (`-0.2828`), not positive.

</details>

---

### 25. Question

A fraud dataset of `2,000` transactions (`100` fraud, `1,900` legitimate) holds out a `20%` stratified test set (`400` rows: `20` fraud, `380` legitimate). On the `1,600`-row development set (`80` fraud, `1,520` legitimate), you compare `5`-fold `StratifiedKFold` CV using `SMOTE(sampling_strategy=1.0)` cleanly INSIDE `imblearn.pipeline.Pipeline` versus leakily BEFORE CV on the `1,600`-row development set. How many TOTAL rows (real + synthetic) are inside each CV training fold in the clean pipeline?

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2432`

#### Explanations:
- Step 1: Development set (`80%` of `2,000`) = `1,600` rows (`80` fraud, `1,520` legitimate).
- Step 2: Each `5`-fold CV validation fold holds `1,600 / 5 = 320` rows (`16` fraud, `304` legitimate), leaving `1,280` rows (`64` fraud, `1,216` legitimate) in each training fold.
- Step 3: Inside the clean pipeline, `SMOTE(sampling_strategy=1.0)` generates `1,216 - 64 = 1,152` synthetic fraud rows inside that training fold to balance `1,216` fraud + `1,216` legitimate = `2,432` rows (while each validation fold stays untouched at `320` real rows, unlike leaky pre-CV SMOTE which produces `3,040 / 5 = 608` rows per validation fold with `304` synthetic/real fraud cases!).

</details>

---

### 26. Question

Continuing from Question 25 (`2,000` transactions: `100` fraud, `1,900` legitimate; `20%` test holdout leaving `1,600` development rows with `80` fraud and `1,520` legitimate), compare the validation folds evaluated by `cross_val_score` under (A) leaky `SMOTE(sampling_strategy=1.0)` applied to the `1,600` dev rows BEFORE `5`-fold CV versus (B) clean `SMOTE` placed INSIDE `imblearn.pipeline.Pipeline` during `5`-fold CV.

- [ ] **A.** Leaky pre-CV `SMOTE` evaluates each validation fold on `608` rows (`304` fraud, `304` legitimate — `50%` fraud); Clean `Pipeline` evaluates each validation fold on `320` real rows (`16` fraud, `304` legitimate — true `5%` fraud rate).
- [ ] **B.** Leaky pre-CV `SMOTE` evaluates on `320` rows (`16` fraud, `304` legitimate); Clean `Pipeline` evaluates on `608` rows (`304` fraud, `304` legitimate).
- [ ] **C.** Both evaluate each validation fold on `320` rows (`160` fraud, `160` legitimate).
- [ ] **D.** Leaky pre-CV `SMOTE` evaluates each validation fold on `400` rows (`20` fraud, `380` legitimate).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-CV `SMOTE` oversamples `80` fraud up to `1,520` fraud before splitting, turning `1,600` dev rows into `1,520 + 1,520 = 3,040` rows (`50%` fraud). Splitting `3,040` into `5` folds puts `3,040 / 5 = 608` rows (`304` fraud, `304` legitimate) in every validation fold! By contrast, `imblearn.pipeline.Pipeline` never resamples validation folds, keeping each validation fold at `1,600 / 5 = 320` real rows (`16` fraud, `304` legitimate).
- **Option B (Incorrect):** Leaky and clean outcomes are swapped.
- **Option C (Incorrect):** `320` real rows cannot have `160` fraud cases when original prevalence is `5%`.
- **Option D (Incorrect):** `400` (`20` fraud, `380` legitimate) is the held-out `test` set size, not a CV validation fold.

</details>

---

### 27. Question

You run `GridSearchCV` for `RandomForestClassifier` with `param_grid = {'n_estimators': [25, 50, 100], 'max_depth': [3, 5, 7], 'max_features': [4, 6]}`, `cv=4`, and `refit=True`. If `search.best_params_` chooses `n_estimators=50`, how many INDIVIDUAL decision trees are trained across the entire `search.fit(X_train, y_train)` call? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4250`

#### Explanations:
- Step 1: Number of `(max_depth, max_features)` combinations per `n_estimators` value = `3 × 2 = 6`.
- Step 2: Sum of `n_estimators` across `[25, 50, 100]` = `175` trees per `(max_depth, max_features)` slice.
- Step 3: Across all `6` `(max_depth, max_features)` combinations and `4` CV folds: `175 × 6 × 4 = 4,200` trees trained during CV (`72` forest fits).
- Step 4: Adding the `50` trees for the final `refit=True` model (`n_estimators=50`) gives `4,200 + 50 = 4,250` total individual trees (`73` total forest fits).

</details>

---

### 28. Question

Examine the performance metrics of four candidate models evaluated on a `1,000`-row dataset (`200` untouched holdout test, `800` dev evaluated with `5`-fold `StratifiedKFold`):

| Model | Train Acc | CV Mean Acc | CV Std | Holdout Test Acc |
| --- | --- | --- | --- | --- |
| M1 | `0.78` | `0.77` | `0.014` | `0.77` |
| M2 | `0.92` | `0.90` | `0.016` | `0.89` |
| M3 | `1.00` | `0.82` | `0.092` | `0.79` |
| M4 | `0.99` | `0.98` | `0.011` | `0.71` |

Which quantitative diagnostics are exact? Select every correct statement.

- [ ] **A.** M2 has the smallest generalization drop among high-performing models (`Train - CV = 0.02`, `CV - Test = 0.01`) and achieves the highest holdout test accuracy (`0.89`).
- [ ] **B.** M3 exhibits an overfitting gap of `0.18` (`Train 1.00 - CV 0.82`) and `5.75×` higher fold standard deviation (`0.092 / 0.016`) than M2.
- [ ] **C.** M4 loses `0.27` accuracy between CV (`0.98`) and holdout test (`0.71`), indicating leakage inside the CV dev pool rather than simple train overfitting.
- [ ] **D.** M1 has an overfitting gap of `0.22` (`1.00 - 0.78`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.92 - 0.90 = 0.02`, `0.90 - 0.89 = 0.01`, and `0.89` is the highest unbiased holdout test score.
- **Option B (Correct):** `1.00 - 0.82 = 0.18` train-CV gap, and `0.092 / 0.016 = 5.75`.
- **Option C (Correct):** `0.98 - 0.71 = 0.27` CV-to-test collapse mimics Pre-Read Practice Exercise 4 (`0.94` CV vs. `0.71` fresh holdout).
- **Option D (Incorrect):** M1's train-CV gap is `0.78 - 0.77 = 0.01`, not `0.22`.

</details>

---

### 29. Question

Quantify `MinMaxScaler` leakage: suppose `X_train = [15, 25, 35, 45]` and `X_test = [95]`. Compute the transformed value of `x = 35` when `MinMaxScaler` is fit strictly on `X_train` versus when `MinMaxScaler` is fit leakily on `[15, 25, 35, 45, 95]` before splitting.

- [ ] **A.** Clean (train-only): `0.6667`; Leaky (all data): `0.2500` (a shift of `0.4167`)
- [ ] **B.** Clean (train-only): `0.5000`; Leaky (all data): `0.2500`
- [ ] **C.** Clean (train-only): `0.6667`; Leaky (all data): `0.3684`
- [ ] **D.** Clean (train-only): `0.7778`; Leaky (all data): `0.2500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Clean (`[15, 25, 35, 45]`): `min = 15, max = 45, range = 30`, so `(35 - 15) / 30 = 20 / 30 = 0.6667`.
  - Leaky (`[15, 25, 35, 45, 95]`): `min = 15, max = 95, range = 80`, so `(35 - 15) / 80 = 20 / 80 = 0.2500`.
  - Difference: `0.6667 - 0.2500 = 0.4167`.
- **Option B (Incorrect):** `(35 - 15) / 30` is `0.6667`, not `0.5000`.
- **Option C (Incorrect):** `35 / 95 = 0.3684` fails to subtract `min = 15`.
- **Option D (Incorrect):** `35 / 45 = 0.7778` fails to subtract `min = 15`.

</details>

---

### 30. Question

A hyperparameter grid has `5 × 4 × 3 × 2 = 120` combinations. Compare `GridSearchCV` vs. `RandomizedSearchCV(n_iter=15)` when both use `cv=5`, `refit=True`, and take an average of `0.2` seconds per single model fit. What are the exact total fits and total runtimes?

- [ ] **A.** `GridSearchCV`: `601` fits (`120.2` seconds); `RandomizedSearchCV`: `76` fits (`15.2` seconds) — saving `105.0` seconds (`~87.4%` faster)
- [ ] **B.** `GridSearchCV`: `600` fits (`120.0` seconds); `RandomizedSearchCV`: `75` fits (`15.0` seconds)
- [ ] **C.** `GridSearchCV`: `121` fits (`24.2` seconds); `RandomizedSearchCV`: `16` fits (`3.2` seconds)
- [ ] **D.** `GridSearchCV`: `601` fits (`120.2` seconds); `RandomizedSearchCV`: `15` fits (`3.0` seconds)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `GridSearchCV`: `120 × 5 + 1 = 601` fits × `0.2 s` = `120.2 s`. `RandomizedSearchCV`: `15 × 5 + 1 = 76` fits × `0.2 s` = `15.2 s`. Time saved = `120.2 - 15.2 = 105.0 s` (`105.0 / 120.2 ≈ 87.35%`).
- **Option B (Incorrect):** Misses `+1` final fit for `refit=True` in both searches.
- **Option C (Incorrect):** Omits multiplying by `cv=5`.
- **Option D (Incorrect):** Omits `cv=5` and `refit=True` on `RandomizedSearchCV`.

</details>

---

### 31. Question

When `KFold(n_splits=5)` splits a dataset whose sample count `42` is NOT divisible by `5`, how does Scikit-Learn assign validation fold sizes across folds `0` through `4`?

- [ ] **A.** `[9, 9, 8, 8, 8]` (the first `42 % 5 = 2` folds receive `8 + 1 = 9` samples, and the remaining `3` folds receive `8` samples)
- [ ] **B.** `[8, 8, 8, 8, 10]` (the remainder `2` is placed all in the final fold)
- [ ] **C.** `[8, 8, 8, 8, 8]` (Scikit-Learn drops the `2` extra rows)
- [ ] **D.** `[9, 9, 9, 9, 6]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `42 = 5 × 8 + 2`. Scikit-Learn distributes the remainder `2` one sample at a time to the first `2` folds, producing validation fold sizes `[9, 9, 8, 8, 8]`.
- **Option B (Incorrect):** Remainder is distributed evenly across the first `r` folds, not dumped into the last fold.
- **Option C (Incorrect):** `KFold` never drops observations.
- **Option D (Incorrect):** Remainder is `+1` per fold for `n % k` folds, not `9` repeated four times.

</details>

---

### 32. Question

Using the `42`-row dataset from Question 31 (`5` folds of sizes `[9, 9, 8, 8, 8]`), suppose the exact number of correct validation predictions per fold is `[8, 8, 7, 7, 7]` (total `37` correct out of `42`). Compare the unweighted mean of the 5 fold accuracies (`cross_val_score(...).mean()`) versus the true pooled out-of-fold accuracy (`37 / 42`).

- [ ] **A.** Unweighted `scores.mean()` = `0.8806`; Pooled `37 / 42` = `0.8810` (they differ slightly by `0.0004` because fold sizes `9` and `8` are unequal)
- [ ] **B.** Both equal `0.8810` identically
- [ ] **C.** Both equal `0.8750` identically
- [ ] **D.** Unweighted `scores.mean()` = `0.8889`; Pooled `37 / 42` = `0.8750`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Fold accuracies are `[8/9, 8/9, 7/8, 7/8, 7/8] = [0.8889, 0.8889, 0.875, 0.875, 0.875]`. Their unweighted mean is `(2 × 8/9 + 3 × 7/8) / 5 = (1.77778 + 2.625) / 5 = 4.40278 / 5 = 0.88056 ≈ 0.8806`. Meanwhile, pooled out-of-fold accuracy is `37 / 42 = 0.88095 ≈ 0.8810`.
- **Option B (Incorrect):** Weighted and unweighted means match identically only when all folds have equal size.
- **Option C (Incorrect):** `0.8750` is `7/8`, ignoring the two `8/9` folds.
- **Option D (Incorrect):** `0.8889` is `8/9` alone.

</details>

---

### 33. Question

In `RandomForest.ipynb`, `load_breast_cancer()` (`569` rows) uses `test_size=0.2` to put `114` rows in `X_test` and `455` rows in `X_train`. If you run `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)` on `X_train, y_train` (`455` rows), how many rows are in each CV training fold? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `364`

#### Explanations:
- `455` divides evenly by `5`: `455 / 5 = 91` rows per validation fold.
- Each training fold holds the remaining `4` folds: `455 - 91 = 364` rows.

</details>

---

### 34. Question

In `Copy_of_RandomForest.ipynb`, `best_forest.feature_importances_` across the `30` breast cancer features yields a sorted descending cumulative sum where the top `5` features sum to `0.5493` and the top `10` features sum to `0.8349`. Which quantitative statements are true? Select every correct statement.

- [ ] **A.** The top `5` features (`1/6` of all features) account for `54.93%` of total Mean Decrease in Gini importance.
- [ ] **B.** Features ranked `6` through `10` contribute `0.8349 - 0.5493 = 0.2856` (`28.56%`) of total importance.
- [ ] **C.** The bottom `20` features (`2/3` of all features) combined account for only `1.0 - 0.8349 = 0.1651` (`16.51%`) of total importance.
- [ ] **D.** The bottom `20` features combined account for `0.8349` (`83.49%`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.5493` out of normalized total `1.0` is `54.93%`.
- **Option B (Correct):** `top 10 - top 5 = 0.8349 - 0.5493 = 0.2856` (`28.56%`).
- **Option C (Correct):** `1.0 - 0.8349 = 0.1651` (`16.51%`).
- **Option D (Incorrect):** `0.8349` is the top 10 share, not the bottom 20 share.

</details>

---

### 35. Question

A `5`-fold `cross_val_score` evaluation outputs `[0.78, 0.82, 0.80, 0.76, 0.84]`. Compute `mean ± 2 × std` (using `ddof=0`, rounded to 4 decimal places) to summarize the expected fold range.

- [ ] **A.** `0.8000 ± 0.0566` (`[0.7434, 0.8566]`)
- [ ] **B.** `0.8000 ± 0.0283` (`[0.7717, 0.8283]`)
- [ ] **C.** `0.8000 ± 0.0632` (`[0.7368, 0.8632]`)
- [ ] **D.** `0.8000 ± 0.0016` (`[0.7984, 0.8016]`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `mean = 0.80`. Squared deviations from `0.80`: `(-0.02)² + (+0.02)² + 0 + (-0.04)² + (+0.04)² = 0.0040`. Variance (`ddof=0`) = `0.0040 / 5 = 0.0008`. `std = √0.0008 = 0.028284`. `2 × std = 0.056569 ≈ 0.0566`, giving `[0.7434, 0.8566]`.
- **Option B (Incorrect):** `0.0283` is `1 × std`, not `2 × std`.
- **Option C (Incorrect):** `0.0632` (`2 × √(0.0040 / 4)`) uses `ddof=1` instead of `ddof=0`.
- **Option D (Incorrect):** `0.0016` is `2 × variance`, not `2 × std`.

</details>

---

### 36. Question

Trace Cells 18–24 of `Copy_of_RandomForest.ipynb`:

```python
loaded_model = joblib.load("model_forest.pkl")
sample = X_test[0].reshape(1, -1)
y_pred = loaded_model.predict(sample)
```

Given `X_test` has shape `(114, 30)` and `best_forest` was saved to `"model_forest.pkl"`, what are `sample.shape` and the exact output of `y_pred`?

- [ ] **A.** `sample.shape` is `(1, 30)`, and `y_pred` is `array([0])`
- [ ] **B.** `sample.shape` is `(30, 1)`, and `y_pred` is `array([0])`
- [ ] **C.** `sample.shape` is `(1, 30)`, and `y_pred` is `0` (a plain Python int)
- [ ] **D.** `sample.shape` is `(30,)`, and `y_pred` raises a `ValueError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_test[0]` has `30` elements, so `.reshape(1, -1)` creates `(1, 30)`, and Cell 24 outputs `array([0])`.
- **Option B (Incorrect):** `(30, 1)` would come from `.reshape(-1, 1)` and fail `predict()`.
- **Option C (Incorrect):** `.predict()` always returns a 1D NumPy array (`array([0])`), not a Python scalar `int`.
- **Option D (Incorrect):** `.reshape(1, -1)` converts the `(30,)` vector into 2D `(1, 30)` specifically to prevent that `ValueError`.

</details>

---

### 37. Question

Trace the exact output counts of `RandomForest.ipynb` Cell 9 on the `114`-row breast cancer test set:

```python
for n in [1, 5, 10, 50, 100, 200]:
    f = RandomForestClassifier(n_estimators=n, random_state=42)
    f.fit(X_train, y_train)
    print(f"n_estimators={n}: Test accuracy = {f.score(X_test, y_test):.4f}")
```

```rust
n_estimators=1: Test accuracy = 0.9474
n_estimators=5: Test accuracy = 0.9386
n_estimators=10: Test accuracy = 0.9386
n_estimators=50: Test accuracy = 0.9561
n_estimators=100: Test accuracy = 0.9561
n_estimators=200: Test accuracy = 0.9561
```

Which execution trace details are exact? Select every correct statement.

- [ ] **A.** `n_estimators=1` classified `108 / 114` test samples correctly (`6` errors).
- [ ] **B.** `n_estimators=5` and `10` each classified `107 / 114` test samples correctly (`7` errors).
- [ ] **C.** `n_estimators=50`, `100`, and `200` each classified `109 / 114` test samples correctly (`5` errors).
- [ ] **D.** Across all `6` loop iterations combined, `1 + 5 + 10 + 50 + 100 + 200 = 366` total decision trees were trained.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `108 / 114 = 0.947368... ≈ 0.9474`.
- **Option B (Correct):** `107 / 114 = 0.938596... ≈ 0.9386`.
- **Option C (Correct):** `109 / 114 = 0.956140... ≈ 0.9561`.
- **Option D (Correct):** Each loop iteration fits a fresh forest, summing to `1 + 5 + 10 + 50 + 100 + 200 = 366` trees.

</details>

---

### 38. Question

Trace the exact validation fold label arrays produced by `KFold(n_splits=4, shuffle=False)` on a class-ordered `20`-row target `y = np.array([0]*16 + [1]*4)`:

```python
kf = KFold(n_splits=4, shuffle=False)
for i, (tr, va) in enumerate(kf.split(X, y)):
    print(f"fold {i}: y_val={y[va].tolist()}")
```

What does this loop print?

- [ ] **A.** Folds `0`, `1`, and `2` each print `[0, 0, 0, 0, 0]` (`0` positives!), and Fold `3` prints `[0, 1, 1, 1, 1]` (`4` positives — `80%` positive!)
- [ ] **B.** Every fold `0..3` prints `[0, 0, 0, 0, 1]` (`1` positive per fold)
- [ ] **C.** Fold `0` prints `[1, 1, 1, 1, 0]` and Folds `1..3` print `[0, 0, 0, 0, 0]`
- [ ] **D.** It raises a `ValueError` because `y` is sorted

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `shuffle=False`, `KFold(n_splits=4)` takes contiguous 5-element slices: indices `0..4`, `5..9`, `10..14`, and `15..19`. Since `y` has `0`s at indices `0..15` and `1`s at `16..19`, Folds `0, 1, 2` contain zero `1`s (`[0,0,0,0,0]`), while Fold `3` (`15..19`) gets `[0, 1, 1, 1, 1]`. This demonstrates why `Notes.md` warns against `shuffle=False` on grouped data!
- **Option B (Incorrect):** Only `StratifiedKFold` guarantees `1` positive per fold.
- **Option C (Incorrect):** Indices `0..4` are all `0`s, not `1`s.
- **Option D (Incorrect):** `KFold(n_splits=4, shuffle=False)` executes without raising any error.

</details>

---

### 39. Question

Now trace replacing `KFold(n_splits=4, shuffle=False)` in Question 38 with `StratifiedKFold(n_splits=4, shuffle=True, random_state=42)` on the exact same `y = np.array([0]*16 + [1]*4)` (`20` samples). How many class-`1` samples appear in `va` (validation) and `tr` (training) in every single fold `0..3`?

- [ ] **A.** `1` positive in `va` (out of `5` validation samples) and `3` positives in `tr` (out of `15` training samples) in all `4` folds
- [ ] **B.** `0` positives in `va` for Folds `0..2` and `4` positives in Fold `3`
- [ ] **C.** `2` positives in `va` and `2` positives in `tr` in all `4` folds
- [ ] **D.** `4` positives in `va` and `0` positives in `tr`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total `4` positives divided evenly across `4` stratified folds puts `4 / 4 = 1` positive (`20%`, matching `4/20`) in each 5-sample validation fold, and `4 - 1 = 3` positives in each 15-sample training fold.
- **Option B (Incorrect):** That was unshuffled plain `KFold`, not `StratifiedKFold`.
- **Option C (Incorrect):** There are only `4` positives total across `4` folds, so each fold gets `1`, not `2`.
- **Option D (Incorrect):** Would leave training folds with zero positive examples.

</details>

---

### 40. Question

Trace the exact split indices of `KFold(n_splits=3, shuffle=True, random_state=0).split(np.arange(9).reshape(-1, 1))`:

```rust
fold 0: train=[0, 3, 4, 5, 6, 8], val=[1, 2, 7]
fold 1: train=[0, 1, 2, 3, 5, 7], val=[4, 6, 8]
fold 2: train=[1, 2, 4, 6, 7, 8], val=[0, 3, 5]
```

Which invariants can be verified directly from this execution trace? Select every correct statement.

- [ ] **A.** In every fold `k`, `set(train) ∩ set(val)` is empty (`0` overlapping indices) and `len(train) + len(val) == 9`.
- [ ] **B.** The union of `val` across folds `0, 1, 2` is `{0, 1, 2, 3, 4, 5, 6, 7, 8}` (`all 9 indices` appear in validation exactly once).
- [ ] **C.** Each index `0..8` appears in `train` exactly `2` times (`n_splits - 1`) across the 3 folds.
- [ ] **D.** Indices inside `val` are returned in ascending sorted order `[1, 2, 7]`, `[4, 6, 8]`, `[0, 3, 5]` even though `shuffle=True` shuffled the assignment.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Every round partitions all `9` indices cleanly into `6` train and `3` disjoint validation indices.
- **Option B (Correct):** `[1, 2, 7] ∪ [4, 6, 8] ∪ [0, 3, 5] = {0, 1, 2, 3, 4, 5, 6, 7, 8}`.
- **Option C (Correct):** Checking e.g. index `0`: present in `fold 0 train` and `fold 1 train`, absent in `fold 2 train` (`2` times). Same holds for all `9` indices.
- **Option D (Correct):** Scikit-Learn shuffles the permutation first and then returns sorted index slices (`[1, 2, 7]`, `[4, 6, 8]`, `[0, 3, 5]`).

</details>

---

### 41. Question

Trace Cells 0–2 of `Cross_validation.ipynb` when `patient_readmission.csv` (`40` rows, `9` columns) is loaded:

```python
df = pd.read_csv("patient_readmission.csv")
X = df[["age", "length_of_stay_days", "num_prior_visits", "num_medications", "has_chronic_condition"]]
y = df["readmitted_30d"]

pipe = Pipeline(steps = [("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])

for rs in [0, 1, 42, 7, 99]:
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=rs, stratify=y)
    pipe.fit(Xtr, ytr)
    print("random_state:", rs, "-> test accuracy:", round(pipe.score(Xte, yte), 3))
```

Which execution facts are exact? Select every correct statement.

- [ ] **A.** `X.shape` is `(40, 5)` and `y.shape` is `(40,)`.
- [ ] **B.** In every iteration, `Xtr.shape` is `(30, 5)` and `Xte.shape` is `(10, 5)`.
- [ ] **C.** Cell 1 (`len(yte)`) evaluates to `10`.
- [ ] **D.** The loop prints `5` lines, and each printed accuracy is a multiple of `0.1` (`k / 10` for integer `k` from `0` to `10`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `5` feature columns selected out of `9` CSV columns across `40` rows.
- **Option B (Correct):** `test_size=0.25` splits `40` into `30` train and `10` test rows.
- **Option C (Correct):** `len(yte)` equals `10`.
- **Option D (Correct):** The list `[0, 1, 42, 7, 99]` has `5` seeds; since each test set `yte` has `10` patients, test accuracy equals `correct / 10` (an exact multiple of `0.1`).

</details>

---

### 42. Question

Trace the exact NumPy output of `StandardScaler` on the 2-column matrix `X_s = np.array([[10.0, 1.0], [20.0, 2.0], [30.0, 3.0], [40.0, 4.0]])`:

```python
scaler = StandardScaler().fit(X_s)
print(scaler.mean_)
print(scaler.transform([[50.0, 5.0]]))
```

What does `scaler.transform([[50.0, 5.0]])` output (rounded to 4 decimal places)?

- [ ] **A.** `[[2.2361, 2.2361]]`
- [ ] **B.** `[[1.9365, 1.9365]]`
- [ ] **C.** `[[2.5000, 2.5000]]`
- [ ] **D.** `[[1.0000, 1.0000]]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For column 0 (`[10, 20, 30, 40]`): `mean = 25.0`, variance (`ddof=0`) = `((-15)² + (-5)² + 5² + 15²) / 4 = (225 + 25 + 25 + 225) / 4 = 500 / 4 = 125`, so `scale_ = √125 ≈ 11.18034`. Transforming `50.0`: `(50 - 25) / √125 = 25 / (5√5) = √5 ≈ 2.2361`. Column 1 is `0.1×` column 0 (`mean = 2.5`, `scale_ = √1.25 ≈ 1.11803`), so `5.0` transforms identically to `(5 - 2.5) / 1.11803 = √5 ≈ 2.2361`.
- **Option B (Incorrect):** `1.9365` (`25 / √(500/3)`) uses `ddof=1` instead of `StandardScaler`'s `ddof=0`.
- **Option C (Incorrect):** `2.5` divides `(50 - 25)` by `10` instead of `11.18034`.
- **Option D (Incorrect):** `1.0` would be Min-Max scaling if `max` were `50`.

</details>

---

### 43. Question

Suppose `pipe = Pipeline([('scaler', StandardScaler()), ('model', LogisticRegression())])` is fit on `(X_s, y_s)` from Question 42, where `scaler.mean_ = [25.0, 2.5]` and `scaler.scale_ = [11.1803, 1.1180]`. A colleague calls `pipe['model'].predict([[50.0, 5.0]])` instead of `pipe.predict([[50.0, 5.0]])`. What vector does `pipe['model']` actually receive as input?

- [ ] **A.** Raw `[[50.0, 5.0]]` instead of scaled `[[2.2361, 2.2361]]` (over `22×` larger on feature 0 than what `model` was trained on!)
- [ ] **B.** Scaled `[[2.2361, 2.2361]]`
- [ ] **C.** Zero-centered `[[25.0, 2.5]]`
- [ ] **D.** It raises a `ValueError` because `pipe['model']` rejects positive numbers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `pipe['model'].predict(...)` directly bypasses `pipe['scaler']`, feeding unscaled `[50.0, 5.0]` into a classifier whose weights expect `z`-scores around `[-1.34, +2.24]`. Always predict through `pipe.predict(...)`.
- **Option B (Incorrect):** Only `pipe.predict([[50.0, 5.0]])` applies `scaler.transform` first.
- **Option C (Incorrect):** Neither step subtracts `mean_` without dividing by `scale_`.
- **Option D (Incorrect):** `LogisticRegression.predict()` silently accepts unscaled floats without error, producing corrupted predictions.

</details>

---

### 44. Question

Trace the following `GridSearchCV` run on `load_breast_cancer()`'s `455`-row training split (`X_train, y_train`):

```python
pipe = Pipeline([("scaler", StandardScaler()), ("clf", LogisticRegression(max_iter=1000, random_state=42))])
gs = GridSearchCV(
    pipe,
    param_grid={"clf__C": [0.1, 1.0, 10.0]},
    cv=StratifiedKFold(n_splits=4, shuffle=True, random_state=42)
).fit(X_train, y_train)
```

Which post-fit attributes and shapes are exact? Select every correct statement.

- [ ] **A.** `gs.n_splits_ == 4`
- [ ] **B.** `len(gs.cv_results_["mean_test_score"]) == 3`
- [ ] **C.** `len(gs.cv_results_["split0_test_score"]) == 3`
- [ ] **D.** Total `Pipeline` fits executed during `.fit(X_train, y_train)` equals `13` (`3 × 4 + 1`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `n_splits_` records the `4` folds used by `StratifiedKFold(n_splits=4)`.
- **Option B (Correct):** `cv_results_["mean_test_score"]` has one entry per candidate combination (`3` candidates: `C = 0.1, 1.0, 10.0`).
- **Option C (Correct):** `split0_test_score` likewise has length `3` (one fold-0 score for each of the `3` candidates).
- **Option D (Correct):** `3 candidates × 4 CV folds + 1 final refit = 13` total fits.

</details>

---

### 45. Question

In a `GridSearchCV` run on `load_breast_cancer()` (`455` train rows, `114` test rows) with `Pipeline([('scaler', StandardScaler()), ('clf', LogisticRegression(max_iter=1000, random_state=42))])`, `param_grid = {'clf__C': [0.01, 0.1, 1, 10]}`, and `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`, `gs.best_params_` selects `{'clf__C': 0.1}` (`gs.best_score_ = 0.9824`), and `gs.score(X_test, y_test)` prints `0.9737` (rounded to 4 decimal places). How many of the `114` test patients were classified correctly? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `111`

#### Explanations:
- `0.9737 × 114 = 111.0018`, and checking `111 / 114 = 0.9736842... ≈ 0.9737` (`3` test errors out of `114`).

</details>

---

### 46. Question

Trace Cells 10 and 11 of `RandomForest.ipynb` on `X_train` (`455` rows) and `X_test` (`114` rows):

```python
# Cell 10
for n in [3,4,5,6,7]:
    f = RandomForestClassifier(n_estimators=50, max_depth = n ,random_state=42)
    f.fit(X_train, y_train)
    print(f"max_depth={n}: Test accuracy = {f.score(X_test, y_test):.4f}")

# Cell 11
for n in [3,4,5,6,7]:
    f = RandomForestClassifier(n_estimators=50, max_depth = 4 , max_features = n, random_state=42)
    f.fit(X_train, y_train)
    print(f"max_features={n}: Test accuracy = {f.score(X_test, y_test):.4f}")
```

```rust
# Cell 10 output: 3->0.9474, 4->0.9561, 5->0.9561, 6->0.9561, 7->0.9561
# Cell 11 output: 3->0.9561, 4->0.9561, 5->0.9561, 6->0.9474, 7->0.9561
```

How many total `RandomForestClassifier` fits and total decision trees were trained across Cells 10 and 11 combined, and how many test samples changed prediction when `max_features` changed from `5` to `6`?

- [ ] **A.** `10` forest fits, `500` decision trees (`10 × 50`), and `1` net test sample flipped (`109/114` -> `108/114`)
- [ ] **B.** `10` forest fits, `50` decision trees, and `2` test samples flipped
- [ ] **C.** `5` forest fits, `250` decision trees, and `1` test sample flipped
- [ ] **D.** `10` forest fits, `500` decision trees, and `9` test samples flipped

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 10 fits `5` forests (`n_estimators=50` each = `250` trees) and Cell 11 fits `5` forests (`n_estimators=50` each = `250` trees), totaling `10` fits and `500` trees. Changing `max_features` from `5` (`109/114 = 0.9561`) to `6` (`108/114 = 0.9474`) changes net correct predictions by `1` sample.
- **Option B (Incorrect):** `50` is the tree count of a single forest, not all `10` fits.
- **Option C (Incorrect):** `5` fits / `250` trees counts only one cell.
- **Option D (Incorrect):** `0.9561 - 0.9474 = 0.0087 ≈ 1 / 114`, not `9 / 114`.

</details>

---

### 47. Question

In `Cross_validation.ipynb` Cell 4, `kf.split(X, y)` and `skf.split(X, y)` both iterate over `5` folds on the `40`-row `patient_readmission.csv` dataset. Across one complete `5`-fold loop, what are the sums `sum(len(test_idx))` and `sum(len(train_idx))`?

- [ ] **A.** `sum(len(test_idx)) = 40` and `sum(len(train_idx)) = 160`
- [ ] **B.** `sum(len(test_idx)) = 160` and `sum(len(train_idx)) = 40`
- [ ] **C.** `sum(len(test_idx)) = 40` and `sum(len(train_idx)) = 40`
- [ ] **D.** `sum(len(test_idx)) = 200` and `sum(len(train_idx)) = 200`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each of the `5` folds puts `8` indices in `test_idx` (`5 × 8 = 40`) and `32` indices in `train_idx` (`5 × 32 = 160`).
- **Option B (Incorrect):** Train and test sums are swapped.
- **Option C (Incorrect):** Training indices repeat across `K - 1 = 4` rounds, so their sum is `4 × 40 = 160`, not `40`.
- **Option D (Incorrect):** `200 = 5 × 40` adds train + test (`40 + 160`), rather than each separately.

</details>

---

### 48. Question

In `Copy_of_RandomForest.ipynb`, `x0 = X_test[0]` has shape `(30,)`. Which NumPy expressions produce the valid 2D shape `(1, 30)` required by `loaded_model.predict(...)`? Select every correct statement.

- [ ] **A.** `x0.reshape(1, -1)`
- [ ] **B.** `x0.reshape(1, 30)`
- [ ] **C.** `np.expand_dims(x0, axis=0)`
- [ ] **D.** `x0.reshape(-1, 1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Infers `30` columns automatically, yielding `(1, 30)` (used in `RandomForest.ipynb` Cell 19).
- **Option B (Correct):** Explicitly sets `(1, 30)`.
- **Option C (Correct):** Inserts a new axis at position `0`, turning `(30,)` into `(1, 30)`.
- **Option D (Incorrect):** `x0.reshape(-1, 1)` produces `(30, 1)` (30 samples with 1 feature each), which fails `.predict()`.

</details>

---

### 49. Question

Suppose you train `pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(max_iter=1000))])` on `Cross_validation.ipynb`'s `5`-feature readmission dataset (`40` rows), save it via `joblib.dump(pipe, "readmit_pipe.pkl")`, reload it via `loaded = joblib.load("readmit_pipe.pkl")`, and call `loaded.predict_proba(p_new.reshape(1, -1))` on a single new patient `p_new` of shape `(5,)`. What are the exact shapes at each stage?

- [ ] **A.** `p_new.reshape(1, -1)`: `(1, 5)`; intermediate `scaler.transform` output: `(1, 5)`; `predict_proba` output: `(1, 2)`
- [ ] **B.** `p_new.reshape(1, -1)`: `(5, 1)`; intermediate `scaler.transform` output: `(5, 1)`; `predict_proba` output: `(5, 2)`
- [ ] **C.** `p_new.reshape(1, -1)`: `(1, 5)`; intermediate `scaler.transform` output: `(1, 9)`; `predict_proba` output: `(1, 1)`
- [ ] **D.** `p_new.reshape(1, -1)`: `(1, 5)`; intermediate `scaler.transform` output: `(40, 5)`; `predict_proba` output: `(40, 2)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p_new.reshape(1, -1)` yields `(1, 5)`; `StandardScaler.transform` preserves shape `(1, 5)`; binary `LogisticRegression.predict_proba` outputs `[P(class=0), P(class=1)]` with shape `(1, 2)`.
- **Option B (Incorrect):** `(5, 1)` corresponds to `.reshape(-1, 1)` and raises a feature-count mismatch error.
- **Option C (Incorrect):** `X` uses `5` selected features (not all `9` CSV columns), and `predict_proba` returns `2` columns (one per binary class), not `1`.
- **Option D (Incorrect):** Inference on 1 new patient produces `1` row, not `40`.

</details>

---

### 50. Question

Trace the leakage difference on a `100`-row binary dataset evaluated with `5`-fold `StratifiedKFold`: (Script A) `X_sc = StandardScaler().fit_transform(X)` followed by `cross_val_score(LogisticRegression(), X_sc, y, cv=skf)`, versus (Script B) `cross_val_score(Pipeline([('sc', StandardScaler()), ('clf', LogisticRegression())]), X, y, cv=skf)`. How many rows inform `StandardScaler`'s `mean_` and `scale_` in each fold of Script A versus Script B?

- [ ] **A.** Script A: `100` rows (including all `20` validation rows of every fold!); Script B: `80` rows (strictly that fold's training rows, `0` validation rows)
- [ ] **B.** Script A: `80` rows; Script B: `100` rows
- [ ] **C.** Script A: `20` rows; Script B: `80` rows
- [ ] **D.** Both Script A and Script B use `80` rows per fold

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Script A, `StandardScaler().fit_transform(X)` runs once upfront on all `100` rows, leaking every validation fold's `20` rows into `mean_` and `scale_`. In Script B, `Pipeline` fits `StandardScaler` inside each fold exclusively on the `80` training rows (`4/5` of `100`), keeping the `20` validation rows strictly unseen.
- **Option B (Incorrect):** Script A and Script B are swapped.
- **Option C (Incorrect):** Script A fits on all `100` rows, not `20`.
- **Option D (Incorrect):** Putting `StandardScaler` outside `Pipeline` before `cross_val_score` always leaks the full dataset's statistics.

</details>

---
