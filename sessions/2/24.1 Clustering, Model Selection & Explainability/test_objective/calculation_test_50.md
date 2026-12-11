### 1. Question

A `RandomForestClassifier` grid in `GridSearchCV` is defined as:

```python
param_grid = {
    "n_estimators": [50, 100, 150, 200],
    "max_depth": [3, 4, 5, 6, 7],
    "max_features": [4, 5, 6, 7]
}
```

How many unique hyperparameter combinations (candidates) exist in `param_grid`?

- [ ] **A.** `13`
- [ ] **B.** `60`
- [ ] **C.** `80`
- [ ] **D.** `400`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4 + 5 + 4 = 13` adds the list lengths instead of taking the Cartesian product.
- **Option B (Incorrect):** `60` corresponds to `5 × 4 × 3` (the notebook's smaller grid), not `4 × 5 × 4`.
- **Option C (Correct):** `4 × 5 × 4 = 80` hyperparameter combinations.
- **Option D (Incorrect):** `400` is the total number of CV fits when `cv=5` (`80 × 5`), not the candidate count.

</details>

---

### 2. Question

A `GridSearchCV` instance is configured with `60` candidate hyperparameter combinations (`5 × 4 × 3`) and `cv=5`.

How many cross-validation model fits (excluding the final refit) are executed during `.fit(X_train, y_train)`?

- [ ] **A.** `60`
- [ ] **B.** `120`
- [ ] **C.** `300`
- [ ] **D.** `301`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `60` is the number of hyperparameter combinations, before multiplying by 5 folds.
- **Option B (Incorrect):** `60 × 2 = 120` corresponds to `cv=2`, not `cv=5`.
- **Option C (Correct):** `60 candidates × 5 folds = 300` cross-validation fits.
- **Option D (Incorrect):** `301` includes the single final `refit=True` fit on full `X_train`, whereas the question asks excluding the final refit.

</details>

---

### 3. Question

You configure `GridSearchCV` for a `DecisionTreeClassifier` with:
- `max_depth`: `[3, 5, 7]` (3 values)
- `min_samples_split`: `[2, 5, 10, 20]` (4 values)
- `min_samples_leaf`: `[1, 2]` (2 values)
and set `cv=10` with the default `refit=True`.

How many total `DecisionTreeClassifier` models are trained in total, INCLUDING the final refit of `best_estimator_`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `241`

#### Explanations:
- Number of grid combinations = `3 × 4 × 2 = 24`.
- Cross-validation fits = `24 × 10 = 240`.
- With `refit=True` (default), 1 additional model is fit on the full training set using `best_params_`, giving `240 + 1 = 241` total trained models.

</details>

---

### 4. Question

A dataset contains `40` patient records. You execute:

```python
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
```

What are the exact sample counts in `Xtr` and `Xte`?

- [ ] **A.** `len(Xtr) = 30`, `len(Xte) = 10`
- [ ] **B.** `len(Xtr) = 32`, `len(Xte) = 8`
- [ ] **C.** `len(Xtr) = 25`, `len(Xte) = 15`
- [ ] **D.** `len(Xtr) = 10`, `len(Xte) = 30`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `40 × 0.25 = 10` test samples (`Xte`), leaving `40 - 10 = 30` training samples (`Xtr`).
- **Option B (Incorrect):** `32` and `8` correspond to `test_size=0.20`, not `0.25`.
- **Option C (Incorrect):** `15` out of `40` is `0.375` (`37.5%`), not `0.25`.
- **Option D (Incorrect):** This reverses the training and test counts.

</details>

---

### 5. Question

A `150`-row dataset is split with `test_size=0.20`, and then `StratifiedKFold(n_splits=6)` is run on `X_train`.

How many rows are in `X_test`, and how many rows are in EACH validation fold of `X_train`?

- [ ] **A.** `X_test` has `30` rows; each CV validation fold has `20` rows.
- [ ] **B.** `X_test` has `30` rows; each CV validation fold has `25` rows.
- [ ] **C.** `X_test` has `20` rows; each CV validation fold has `25` rows.
- [ ] **D.** `X_test` has `30` rows; each CV validation fold has `100` rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_test = 150 × 0.20 = 30` rows, leaving `X_train = 150 - 30 = 120` rows. Dividing `120` into `6` folds gives `120 / 6 = 20` validation rows per fold.
- **Option B (Incorrect):** `25` would be `150 / 6`, ignoring that 30 rows were held out in `X_test`.
- **Option C (Incorrect):** `20%` of `150` is `30`, not `20`.
- **Option D (Incorrect):** `100` rows (`120 - 20`) is the training fold size, not the validation fold size.

</details>

---

### 6. Question

A 5-fold cross-validation run of a `LogisticRegression` pipeline returns fold accuracies:
`[0.65, 0.75, 0.85, 0.70, 0.80]`.

What is the mean CV accuracy?

- [ ] **A.** `0.73`
- [ ] **B.** `0.74`
- [ ] **C.** `0.75`
- [ ] **D.** `0.76`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Sum is `3.75`; `3.75 / 5 = 0.75`, not `0.73`.
- **Option B (Incorrect):** `0.74 × 5 = 3.70 ≠ 3.75`.
- **Option C (Correct):** `(0.65 + 0.75 + 0.85 + 0.70 + 0.80) / 5 = 3.75 / 5 = 0.75`.
- **Option D (Incorrect):** `0.76 × 5 = 3.80 ≠ 3.75`.

</details>

---

### 7. Question

A 5-fold cross-validation run yields validation accuracies `[0.65, 0.65, 0.75, 0.75, 0.80]`.

Calculate the mean and population standard deviation (`ddof=0`, matching `scores.std()` in NumPy) of these fold scores.

- [ ] **A.** Mean = `0.72`, Std Dev = `0.06`
- [ ] **B.** Mean = `0.72`, Std Dev = `0.04`
- [ ] **C.** Mean = `0.75`, Std Dev = `0.06`
- [ ] **D.** Mean = `0.72`, Std Dev = `0.10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean = `(0.65 + 0.65 + 0.75 + 0.75 + 0.80) / 5 = 3.60 / 5 = 0.72`. Squared deviations: `(-0.07)² + (-0.07)² + (0.03)² + (0.03)² + (0.08)² = 0.0049 + 0.0049 + 0.0009 + 0.0009 + 0.0064 = 0.0180`. Variance = `0.0180 / 5 = 0.0036`. Std Dev = `√0.0036 = 0.06`.
- **Option B (Incorrect):** `0.04` is `√0.0016`, whereas variance here is `0.0036`.
- **Option C (Incorrect):** Mean is `3.60 / 5 = 0.72`, not `0.75`.
- **Option D (Incorrect):** `0.10` corresponds to variance `0.0100`, not `0.0036`.

</details>

---

### 8. Question

Inside a `Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression())])`, a training fold has `age` values with sample mean `μ = 55` and population standard deviation `σ = 12`. A patient in that fold's validation split has `age = 79`.

What standardized value (`z-score`) does `StandardScaler.transform()` output for this patient's `age`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2`

#### Explanations:
- `StandardScaler` computes `z = (x - μ) / σ`.
- Substituting `x = 79`, `μ = 55`, `σ = 12`: `z = (79 - 55) / 12 = 24 / 12 = 2`.

</details>

---

### 9. Question

In scikit-learn's `LogisticRegression(C=c)`, the regularization strength parameter `λ` is inversely proportional to `C` (`λ = 1 / C`). You test `C` across `[0.01, 0.1, 1, 10, 100]`.

Which statements accurately quantify the inverse regularization strength `1 / C` across these values?

- [ ] **A.** At `C = 0.01`, `1 / C = 100` (strongest regularization in the list).
- [ ] **B.** At `C = 0.1`, `1 / C = 10`.
- [ ] **C.** At `C = 100`, `1 / C = 0.01` (weakest regularization in the list).
- [ ] **D.** At `C = 10`, `1 / C = 10` (stronger regularization than `C = 1`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 / 0.01 = 100`, the largest penalty weight in the list.
- **Option B (Correct):** `1 / 0.1 = 10`.
- **Option C (Correct):** `1 / 100 = 0.01`, the smallest penalty weight in the list.
- **Option D (Incorrect):** At `C = 10`, `1 / C = 0.1`, which is `10×` weaker regularization than `C = 1` (`1 / 1 = 1`).

</details>

---

### 10. Question

A `200`-row dataset (`120` positive class `1`, `80` negative class `0`) is split using `StratifiedKFold(n_splits=5)`.

What are the exact class counts in EACH validation fold and EACH training fold?

- [ ] **A.** Validation fold: `24` positive, `16` negative (`40` total); Training fold: `96` positive, `64` negative (`160` total)
- [ ] **B.** Validation fold: `20` positive, `20` negative (`40` total); Training fold: `100` positive, `60` negative (`160` total)
- [ ] **C.** Validation fold: `30` positive, `20` negative (`50` total); Training fold: `90` positive, `60` negative (`150` total)
- [ ] **D.** Validation fold: `24` positive, `16` negative (`40` total); Training fold: `120` positive, `80` negative (`200` total)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Validation fold receives `120 / 5 = 24` positives and `80 / 5 = 16` negatives (`40` rows). Training fold receives the remaining `120 - 24 = 96` positives and `80 - 16 = 64` negatives (`160` rows).
- **Option B (Incorrect):** Stratification keeps the 60:40 ratio (`24:16`), not 50:50.
- **Option C (Incorrect):** `200 / 5 = 40` rows per fold, not 50.
- **Option D (Incorrect):** Training folds do not contain all `200` rows; one fold (`40` rows) is held out for validation.

</details>

---

### 11. Question

An evaluation on two different holdout test sets produces:
- Run 1: `6` correct predictions out of `8` test samples
- Run 2: `7` correct predictions out of `10` test samples

Which run has higher test accuracy, and by what exact difference?

- [ ] **A.** Run 1 (`0.75`) is higher than Run 2 (`0.70`) by `0.05` (`5` percentage points).
- [ ] **B.** Run 2 (`0.70`) is higher than Run 1 (`0.65`) by `0.05`.
- [ ] **C.** Run 1 (`0.80`) is higher than Run 2 (`0.70`) by `0.10`.
- [ ] **D.** Both runs have identical accuracy (`0.75`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `6 / 8 = 0.75` and `7 / 10 = 0.70`. Difference = `0.75 - 0.70 = 0.05`.
- **Option B (Incorrect):** `6 / 8 = 0.75`, not `0.65`.
- **Option C (Incorrect):** `6 / 8 = 0.75`, not `0.80`.
- **Option D (Incorrect):** `0.75 ≠ 0.70`.

</details>

---

### 12. Question

A model evaluated with 5-fold `StratifiedKFold` achieves mean CV accuracy `0.975` when a leakage feature is included, and `0.725` when that leakage feature is removed.

What is the absolute accuracy inflation (in percentage points) caused by the leakage feature?

- [ ] **A.** `25.0` percentage points (`0.250`)
- [ ] **B.** `2.5` percentage points (`0.025`)
- [ ] **C.** `34.5` percentage points (`0.345`)
- [ ] **D.** `15.0` percentage points (`0.150`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.975 - 0.725 = 0.250`, which equals `25.0` percentage points.
- **Option B (Incorrect):** Misplaces the decimal point by `10×`.
- **Option C (Incorrect):** `0.250 / 0.725 ≈ 34.48%` is the *relative* percentage increase, not the absolute percentage-point inflation (`25.0`).
- **Option D (Incorrect):** `0.975 - 0.725 = 0.250`, not `0.150`.

</details>

---

### 13. Question

A `RandomForestClassifier` `GridSearchCV` run has `240` candidate combinations and `cv=5`. Each individual fit takes `0.25` seconds on 1 core. You execute with `n_jobs=-1` on a 4-core CPU (assuming ideal 4× parallel speedup and ignoring final refit time).

How many seconds does the CV phase take?

- [ ] **A.** `300` seconds
- [ ] **B.** `75` seconds
- [ ] **C.** `60` seconds
- [ ] **D.** `15` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `240 × 5 × 0.25 = 300` seconds is the single-core (`n_jobs=1`) runtime.
- **Option B (Correct):** Total CV fits = `240 × 5 = 1,200`. Single-core time = `1,200 × 0.25 s = 300` seconds. Divided across `4` cores: `300 / 4 = 75` seconds.
- **Option C (Incorrect):** `240 × 0.25 = 60` ignores the `cv=5` factor (or misdivides).
- **Option D (Incorrect):** `75 / 5 = 15` divides by `cv` again erroneously.

</details>

---

### 14. Question

In a `GridSearchCV` run on a `40`-row dataset using `cv=5`, the best `LogisticRegression` configuration (`C=1`) achieves mean CV accuracy `0.725`, while `C=0.01` achieves `0.650`.

How many total out-of-fold validation predictions (out of `40`) did `C=1` get correct compared to `C=0.01`?

- [ ] **A.** `C=1`: `29` correct; `C=0.01`: `26` correct (`3` more correct for `C=1`)
- [ ] **B.** `C=1`: `28` correct; `C=0.01`: `25` correct (`3` more correct for `C=1`)
- [ ] **C.** `C=1`: `30` correct; `C=0.01`: `26` correct (`4` more correct for `C=1`)
- [ ] **D.** `C=1`: `29` correct; `C=0.01`: `27` correct (`2` more correct for `C=1`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On `40` rows (each fold has `8` rows, so every patient represents `1/40 = 0.025`): `40 × 0.725 = 29` correct, and `40 × 0.650 = 26` correct (`29 - 26 = 3` more correct predictions).
- **Option B (Incorrect):** `28 / 40 = 0.700` and `25 / 40 = 0.625`.
- **Option C (Incorrect):** `30 / 40 = 0.750`.
- **Option D (Incorrect):** `27 / 40 = 0.675` (which corresponds to `C=10` in the notebook).

</details>

---

### 15. Question

Suppose you run `GridSearchCV` with `cv=5` on `X_train` containing `32` rows (from a `40`-row dataset split with `test_size=0.2`).

What are the exact sizes of the 5 validation folds created from `32` rows by `StratifiedKFold(n_splits=5)`?

- [ ] **A.** `[7, 7, 6, 6, 6]`
- [ ] **B.** `[8, 8, 6, 5, 5]`
- [ ] **C.** `[6, 6, 6, 6, 8]`
- [ ] **D.** `[7, 7, 7, 6, 5]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `32 ÷ 5 = 6` remainder `2`. Scikit-learn's `KFold`/`StratifiedKFold` distributes the remainder `2` by adding `1` sample to the first `2` folds, producing validation fold sizes `[7, 7, 6, 6, 6]` (summing to `32`).
- **Option B (Incorrect):** Scikit-learn never puts `8` and `5` when `32 ÷ 5 = 6 R 2`; fold sizes differ by at most 1.
- **Option C (Incorrect):** Fold sizes differ by at most 1, not `8 - 6 = 2`.
- **Option D (Incorrect):** `7 + 7 + 7 + 6 + 5 = 32`, but fold sizes differ by at most 1 (`6` and `7`, never `5`).

</details>

---

### 16. Question

A `GridSearchCV` object runs `5` folds on `60` candidates (`refit=True`). Immediately after `.fit(X_train, y_train)` finishes, you call `.predict(X_test)` once.

How many total `.fit()` calls occurred during `.fit()`, and how many `.fit()` calls occurred during `.predict(X_test)`?

- [ ] **A.** `301` `.fit()` calls during `.fit()`, and `0` `.fit()` calls during `.predict(X_test)`
- [ ] **B.** `300` `.fit()` calls during `.fit()`, and `1` `.fit()` call during `.predict(X_test)`
- [ ] **C.** `60` `.fit()` calls during `.fit()`, and `5` `.fit()` calls during `.predict(X_test)`
- [ ] **D.** `300` `.fit()` calls during `.fit()`, and `0` `.fit()` calls during `.predict(X_test)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `GridSearchCV.fit()` performs `60 × 5 = 300` CV fits plus `1` final refit (`refit=True`) = `301` fits. `.predict(X_test)` only performs inference using `best_estimator_` (`0` fits).
- **Option B (Incorrect):** The final refit happens at the end of `.fit()`, not during `.predict()`.
- **Option C (Incorrect):** `60` omits the 5 folds, and `.predict()` never fits models.
- **Option D (Incorrect):** Since `refit=True` is default, `301` fits occur during `.fit()`.

</details>

---

### 17. Question

A `1,000`-row dataset is first split with `test_size=0.20`, and then `GridSearchCV(..., cv=10)` runs on `X_train`.

How many rows are in EACH CV training fold inside `GridSearchCV`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `720`

#### Explanations:
- `X_train` contains `1,000 × (1 - 0.20) = 800` rows.
- With `cv = 10`, each validation fold holds `800 / 10 = 80` rows (`10%` of `800`).
- Each CV training fold fits on the remaining `9` folds: `800 - 80 = 720` rows (`90%` of `800`).

</details>

---

### 18. Question

Look at the 5-fold accuracy scores `[0.60, 0.80, 0.60, 0.80, 0.70]`.

What are the exact mean and population variance (`ddof=0`) of these 5 fold scores?

- [ ] **A.** Mean = `0.70`, Variance = `0.008`
- [ ] **B.** Mean = `0.70`, Variance = `0.010`
- [ ] **C.** Mean = `0.72`, Variance = `0.008`
- [ ] **D.** Mean = `0.70`, Variance = `0.040`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean = `(0.60 + 0.80 + 0.60 + 0.80 + 0.70) / 5 = 3.50 / 5 = 0.70`. Deviations: `[-0.10, +0.10, -0.10, +0.10, 0]`. Squared deviations sum = `0.01 + 0.01 + 0.01 + 0.01 + 0 = 0.04`. Population variance (`ddof=0`) = `0.04 / 5 = 0.008` (std dev = `√0.008 ≈ 0.0894`).
- **Option B (Incorrect):** `0.04 / 4 = 0.010` is the sample variance (`ddof=1`), not population variance (`ddof=0`).
- **Option C (Incorrect):** Mean is `3.50 / 5 = 0.70`, not `0.72`.
- **Option D (Incorrect):** `0.04` is the sum of squared deviations before dividing by `5`.

</details>

---

### 19. Question

Suppose a `RandomForestClassifier` parameter grid is expanded from:
- Grid 1: `n_estimators` (3 values), `max_depth` (4 values), `max_features` (2 values)
to:
- Grid 2: `n_estimators` (6 values), `max_depth` (4 values), `max_features` (3 values)
with `cv=5` in both runs.

By what multiplicative factor does the total number of CV fits increase from Grid 1 to Grid 2?

- [ ] **A.** `3×` (from `120` CV fits to `360` CV fits)
- [ ] **B.** `2×` (from `120` CV fits to `240` CV fits)
- [ ] **C.** `4×` (from `120` CV fits to `480` CV fits)
- [ ] **D.** `1.5×` (from `240` CV fits to `360` CV fits)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Grid 1: `3 × 4 × 2 = 24` candidates -> `24 × 5 = 120` CV fits. Grid 2: `6 × 4 × 3 = 72` candidates -> `72 × 5 = 360` CV fits. Factor = `360 / 120 = 3×` (doubling `n_estimators` × `1.5×` `max_features` = `3×`).
- **Option B (Incorrect):** `2×` ignores the increase in `max_features` from `2` to `3`.
- **Option C (Incorrect):** `6/3 × 3/2 = 2 × 1.5 = 3`, not `4`.
- **Option D (Incorrect):** Grid 1 has `120` CV fits, not `240`.

</details>

---

### 20. Question

You have `X_train` with `250` rows and `5` features (`age`, `length_of_stay_days`, `num_prior_visits`, `num_medications`, `has_chronic_condition`), and you wrap `StandardScaler()` and `LogisticRegression()` in a `Pipeline`.

During ONE complete 5-fold `cross_val_score` call, how many `StandardScaler` parameter sets (`(mean_, scale_)` pairs of length `5`) are fitted, and on how many rows each?

- [ ] **A.** `5` separate scalers are fitted (one per fold), each using `200` training-fold rows (`4/5` of `250`).
- [ ] **B.** `1` scaler is fitted once on all `250` rows and shared across all `5` folds.
- [ ] **C.** `5` separate scalers are fitted, each using `50` validation-fold rows (`1/5` of `250`).
- [ ] **D.** `250` scalers are fitted, one per patient.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In each of the `5` folds, `Pipeline` clones `StandardScaler` and fits it strictly on the `200` training-fold rows (`250 - 50 = 200`), then transforms the `50` validation-fold rows without leakage.
- **Option B (Incorrect):** Fitting one scaler on all `250` rows would cause preprocessing data leakage and only happens if `StandardScaler` is run *outside* `Pipeline`.
- **Option C (Incorrect):** `StandardScaler` is never fitted on the `50` validation rows.
- **Option D (Incorrect):** Scaling fits once per fold (`5` times), not once per row.

</details>

---

### 21. Question

Two hyperparameter configurations are evaluated with 5-fold CV:
- Model M1: `[0.70, 0.70, 0.80, 0.80, 0.85]`
- Model M2: `[0.55, 0.65, 0.70, 0.75, 0.85]`

Compare their exact means and population standard deviations (`ddof=0`).

- [ ] **A.** M1: Mean = `0.77`, Std = `0.06`; M2: Mean = `0.70`, Std = `0.10`
- [ ] **B.** M1: Mean = `0.77`, Std = `0.08`; M2: Mean = `0.70`, Std = `0.12`
- [ ] **C.** M1: Mean = `0.75`, Std = `0.06`; M2: Mean = `0.72`, Std = `0.10`
- [ ] **D.** M1: Mean = `0.77`, Std = `0.10`; M2: Mean = `0.70`, Std = `0.06`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - M1 sum = `3.85`, Mean = `3.85 / 5 = 0.77`. Squared deviations: `(-0.07)² + (-0.07)² + (0.03)² + (0.03)² + (0.08)² = 0.0049 + 0.0049 + 0.0009 + 0.0009 + 0.0064 = 0.0180`. Variance = `0.0180 / 5 = 0.0036`, Std = `√0.0036 = 0.06`.
  - M2 sum = `3.50`, Mean = `3.50 / 5 = 0.70`. Squared deviations: `(-0.15)² + (-0.05)² + 0² + (0.05)² + (0.15)² = 0.0225 + 0.0025 + 0 + 0.0025 + 0.0225 = 0.0500`. Variance = `0.0500 / 5 = 0.0100`, Std = `√0.0100 = 0.10`.
- **Option B (Incorrect):** Std values (`0.08` and `0.12`) are miscalculated.
- **Option C (Incorrect):** Means are `0.77` and `0.70`, not `0.75` and `0.72`.
- **Option D (Incorrect):** Swaps the standard deviations of M1 and M2.

</details>

---

### 22. Question

A `RandomForestClassifier` `GridSearchCV` uses:
```python
params = {
    "n_estimators": [10, 20, 30],
    "max_depth": [3, 5],
    "max_features": [2, 4]
}
```
and `cv=5`.

How many total individual decision trees are built across ALL cross-validation fits (excluding the final refit)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1200`

#### Explanations:
- There are `2 × 2 = 4` combinations of `(max_depth, max_features)` for each `n_estimators` value.
- Total trees across one fold of all `12` candidates = `4 × (10 + 20 + 30) = 4 × 60 = 240` trees.
- Across `cv = 5` folds: `240 × 5 = 1,200` individual decision trees built during CV.

</details>

---

### 23. Question

A hospital dataset has `250` patients (`150` readmitted `1`, `100` not readmitted `0`). First, `train_test_split(..., test_size=0.20, stratify=y)` holds out `X_test`. Next, `StratifiedKFold(n_splits=5)` runs on `X_train`.

Trace the exact class counts across `X_test`, `X_train`, each CV validation fold, and each CV training fold.

- [ ] **A.** `X_test`: `(30 pos, 20 neg)`; `X_train`: `(120 pos, 80 neg)`; CV val fold: `(24 pos, 16 neg)`; CV train fold: `(96 pos, 64 neg)`
- [ ] **B.** `X_test`: `(25 pos, 25 neg)`; `X_train`: `(125 pos, 75 neg)`; CV val fold: `(25 pos, 15 neg)`; CV train fold: `(100 pos, 60 neg)`
- [ ] **C.** `X_test`: `(30 pos, 20 neg)`; `X_train`: `(120 pos, 80 neg)`; CV val fold: `(30 pos, 20 neg)`; CV train fold: `(90 pos, 60 neg)`
- [ ] **D.** `X_test`: `(20 pos, 30 neg)`; `X_train`: `(80 pos, 120 neg)`; CV val fold: `(16 pos, 24 neg)`; CV train fold: `(64 pos, 96 neg)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `20%` stratified test holdout gives `0.2 × 150 = 30` pos and `0.2 × 100 = 20` neg (`50` total), leaving `120` pos and `80` neg (`200` total) in `X_train`. Dividing `X_train` into `5` stratified folds gives `120/5 = 24` pos and `80/5 = 16` neg (`40` total) per validation fold, and `120-24 = 96` pos, `80-16 = 64` neg (`160` total) per CV training fold.
- **Option B (Incorrect):** Stratification keeps the 60:40 ratio (`30:20`), not `25:25`.
- **Option C (Incorrect):** `X_train` (`200` rows) divided into `5` folds has `40` rows per validation fold, not `50`.
- **Option D (Incorrect):** Swaps positive (`150`) and negative (`100`) class counts.

</details>

---

### 24. Question

A 5-fold CV training fold contains `5` values of `age`: `[40, 50, 55, 60, 70]`. A validation patient in that fold has `age = 75`.

Using `StandardScaler` fitted strictly on the training fold `[40, 50, 55, 60, 70]`, what are the fitted `mean_`, fitted `scale_` (`ddof=0`), and transformed value for the validation patient (`age = 75`)?

- [ ] **A.** `mean_ = 55.0`, `scale_ = 10.0`, transformed `z = 2.0`
- [ ] **B.** `mean_ = 55.0`, `scale_ = 11.18`, transformed `z = 1.79`
- [ ] **C.** `mean_ = 58.33`, `scale_ = 11.79`, transformed `z = 1.41`
- [ ] **D.** `mean_ = 55.0`, `scale_ = 10.0`, transformed `z = 1.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Training fold mean `μ = (40 + 50 + 55 + 60 + 70) / 5 = 275 / 5 = 55.0`. Squared deviations from `55`: `(-15)² + (-5)² + 0² + 5² + 15² = 225 + 25 + 0 + 25 + 225 = 500`. Population variance (`ddof=0`, used by `StandardScaler`) = `500 / 5 = 100`, so `scale_ = √100 = 10.0`. Transforming validation patient `x = 75`: `z = (75 - 55) / 10 = 2.0`.
- **Option B (Incorrect):** `11.18` (`√(500/4)`) is sample std dev (`ddof=1`), whereas `StandardScaler` uses `ddof=0`.
- **Option C (Incorrect):** `58.33` incorrectly includes the validation patient (`75`) inside `StandardScaler.fit()`, causing data leakage!
- **Option D (Incorrect):** `(75 - 55) / 10 = 2.0`, not `1.5`.

</details>

---

### 25. Question

Compare two `GridSearchCV` configurations:
- **Search A**: `3 × 3 × 3 = 27` candidates, `cv=5`, `refit=False`
- **Search B**: `4 × 4 × 3 = 48` candidates, `cv=10`, `refit=False`

What is the exact ratio `(CV fits in Search B) / (CV fits in Search A)`?

- [ ] **A.** `32 / 9` (`≈ 3.56×`)
- [ ] **B.** `16 / 9` (`≈ 1.78×`)
- [ ] **C.** `2 / 1` (`= 2.00×`)
- [ ] **D.** `48 / 27` (`≈ 1.78×`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Search A fits = `27 × 5 = 135`. Search B fits = `48 × 10 = 480`. Ratio = `480 / 135 = 32 / 9 ≈ 3.5556`.
- **Option B (Incorrect):** `16 / 9 = 48 / 27` ignores the doubling of `cv` from `5` to `10`.
- **Option C (Incorrect):** `2.00×` only accounts for `cv=10` vs `cv=5`, ignoring the larger grid (`48` vs `27`).
- **Option D (Incorrect):** Same mistake as B (`48 / 27 = 16 / 9`).

</details>

---
### 26. Question

A `GridSearchCV` run evaluates `80` combinations with `cv=5` (`400` CV fits) plus `1` final refit (`refit=True`). Each individual fit (including the final refit) takes `0.3` seconds on 1 core. When run with `n_jobs=-1` on an 8-core machine (assuming ideal 8× parallel speedup on the `400` CV fits, while the `1` final refit runs sequentially after CV completes):

What are the exact single-core (`n_jobs=1`) and 8-core (`n_jobs=-1`) total wall-clock runtimes?

- [ ] **A.** `120.3` seconds (`n_jobs=1`) vs `15.3` seconds (`n_jobs=-1`)
- [ ] **B.** `120.0` seconds (`n_jobs=1`) vs `15.0` seconds (`n_jobs=-1`)
- [ ] **C.** `120.3` seconds (`n_jobs=1`) vs `15.0375` seconds (`n_jobs=-1`)
- [ ] **D.** `24.3` seconds (`n_jobs=1`) vs `3.3` seconds (`n_jobs=-1`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `n_jobs=1`: `400 × 0.3 + 0.3 = 120.0 + 0.3 = 120.3` seconds. `n_jobs=-1` on 8 cores: `(400 × 0.3) / 8 + 0.3 = 15.0 + 0.3 = 15.3` seconds (since the 1 final refit cannot be split across 8 independent CV jobs).
- **Option B (Incorrect):** `120.0` and `15.0` omit the `0.3`s final refit.
- **Option C (Incorrect):** Dividing the single final refit by 8 (`0.3 / 8 = 0.0375`) assumes a single sequential refit runs across 8 CV workers.
- **Option D (Incorrect):** `24.3` divides by 5 erroneously.

</details>

---

### 27. Question

A student computes 5-fold validation scores `[0.60, 0.70, 0.75, 0.80, 0.90]` (mean `0.75`).

Compare the population standard deviation (`ddof=0`, `np.std(scores)`) with the sample standard deviation (`ddof=1`, `np.std(scores, ddof=1)`).

- [ ] **A.** Population std (`ddof=0`) = `0.1000`; Sample std (`ddof=1`) ≈ `0.1118`
- [ ] **B.** Population std (`ddof=0`) = `0.1118`; Sample std (`ddof=1`) = `0.1000`
- [ ] **C.** Population std (`ddof=0`) = `0.0100`; Sample std (`ddof=1`) = `0.0125`
- [ ] **D.** Both equal `0.1000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sum of squared deviations = `(-0.15)² + (-0.05)² + 0² + (0.05)² + (0.15)² = 0.0500`. For `ddof=0`: `√(0.0500 / 5) = √0.0100 = 0.1000`. For `ddof=1`: `√(0.0500 / 4) = √0.0125 ≈ 0.1118`.
- **Option B (Incorrect):** Reverses `ddof=0` and `ddof=1`.
- **Option C (Incorrect):** `0.0100` and `0.0125` are the *variances*, before taking the square root.
- **Option D (Incorrect):** Dividing by `n=5` vs `n-1=4` yields different standard deviations.

</details>

---

### 28. Question

In a model comparison pipeline, you run two separate `GridSearchCV` jobs on `(X_train, y_train)` with `cv=5` and `refit=True`:
1. `Pipeline([("scaler", StandardScaler()), ("lr", LogisticRegression())])` over `lr__C = [0.01, 0.1, 1, 10, 100]`
2. `DecisionTreeClassifier()` over `max_depth = [2, 3, 4]`, `min_samples_split = [2, 5, 10]`, `min_samples_leaf = [1, 4]`

How many total estimators (including both final refits) are trained across both `GridSearchCV` calls combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `117`

#### Explanations:
- Search 1 (`LogisticRegression` pipeline): `5` candidates × `5` folds + `1` final refit = `26` fits.
- Search 2 (`DecisionTreeClassifier`): `3 × 3 × 2 = 18` candidates × `5` folds + `1` final refit = `91` fits.
- Combined total = `26 + 91 = 117` models trained.

</details>

---

### 29. Question

Suppose a `RandomForestClassifier` `GridSearchCV` runs on `X_train` with `250` rows and `cv=5`, achieving `best_score_ = 0.840`.

Across all `5` validation folds combined (which partition `X_train`), how many out-of-fold validation samples were classified CORRECTLY by the winning parameter combination?

- [ ] **A.** `210` out of `250`
- [ ] **B.** `42` out of `50`
- [ ] **C.** `200` out of `250`
- [ ] **D.** `168` out of `200`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each fold holds `250 / 5 = 50` validation rows, so equal fold sizes mean `best_score_` equals `(sum of fold accuracies) / 5 = total_correct / 250`. Thus `250 × 0.840 = 210` correct predictions across the `250` rows (`42` average per fold).
- **Option B (Incorrect):** `42` out of `50` is the average *per single fold*, not across all `5` validation folds combined.
- **Option C (Incorrect):** `200 / 250 = 0.800`, not `0.840`.
- **Option D (Incorrect):** `200` is the training fold size of a single fold, not the 250 validation predictions across 5 folds.

</details>

---

### 30. Question

Consider a `100`-row dataset evaluated with `cv=10` vs `cv=5` (both with `refit=False`, 1 fixed estimator).

Which quantitative differences hold when switching from `cv=5` to `cv=10` on `N = 100` rows?

- [ ] **A.** Training fold size increases by `10` rows (from `80` to `90`).
- [ ] **B.** Validation fold size decreases by `10` rows (from `20` to `10`).
- [ ] **C.** Total model fits double (from `5` to `10`).
- [ ] **D.** Each misclassified sample in a single validation fold shifts that fold's accuracy by `0.05` under `cv=10` vs `0.10` under `cv=5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `90 - 80 = +10` rows per training fold.
- **Option B (Correct):** `20 - 10 = 10` fewer rows per validation fold.
- **Option C (Correct):** `10` fits vs `5` fits (`2×`).
- **Option D (Incorrect):** It's the reverse! Under `cv=10` (`10` rows/fold), 1 error shifts that fold's accuracy by `1/10 = 0.10`, whereas under `cv=5` (`20` rows/fold), 1 error shifts that fold's accuracy by `1/20 = 0.05`.

</details>

---

### 31. Question

Look at the lecture example in `video_summary.md` of a 5-fold cross-validation run:
- Training fold scores: `[0.92, 0.91, 0.88, 0.91, 0.90]`
- Validation fold scores: `[0.78, 0.71, 0.83, 0.78, 0.79]`

Compute the exact arithmetic means (to 3 decimal places) and population standard deviations (`ddof=0`, to 4 decimal places) of both arrays.

- [ ] **A.** Training: mean = `0.904`, std = `0.0136`; Validation: mean = `0.778`, std = `0.0387`
- [ ] **B.** Training: mean = `0.910`, std = `0.0100`; Validation: mean = `0.820`, std = `0.0400`
- [ ] **C.** Training: mean = `0.904`, std = `0.0387`; Validation: mean = `0.778`, std = `0.0136`
- [ ] **D.** Training: mean = `0.900`, std = `0.0152`; Validation: mean = `0.780`, std = `0.0432`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Training sum = `0.92 + 0.91 + 0.88 + 0.91 + 0.90 = 4.52`, mean = `4.52 / 5 = 0.904`. Squared deviations sum = `0.000256 + 0.000036 + 0.000576 + 0.000036 + 0.000016 = 0.00092`. Variance = `0.000184`, std = `√0.000184 ≈ 0.0136`.
  - Validation sum = `0.78 + 0.71 + 0.83 + 0.78 + 0.79 = 3.89`, mean = `3.89 / 5 = 0.778`. Squared deviations sum = `0.000004 + 0.004624 + 0.002704 + 0.000004 + 0.000144 = 0.00748`. Variance = `0.001496`, std = `√0.001496 ≈ 0.0387`.
- **Option B (Incorrect):** `0.91` / `0.01` and `0.82` / `0.04` were spoken approximations in `video_summary.md`, not the exact arithmetic of `[0.92, 0.91, 0.88, 0.91, 0.90]` and `[0.78, 0.71, 0.83, 0.78, 0.79]`.
- **Option C (Incorrect):** Swaps training and validation standard deviations.
- **Option D (Incorrect):** Miscomputed means (`0.900`, `0.780`) and `ddof=1` stds.

</details>

---

### 32. Question

A 5-fold CV run on `N = 40` rows (`8` rows per fold) compares `X_leak` (`[1.0, 1.0, 1.0, 0.875, 1.0]`) against `X_clean` (`[0.5, 0.75, 0.875, 0.625, 0.875]`).

How many total out-of-fold validation errors (misclassified patients out of 40) occurred in `X_leak` vs `X_clean`?

- [ ] **A.** `X_leak`: `1` error; `X_clean`: `11` errors
- [ ] **B.** `X_leak`: `0` errors; `X_clean`: `10` errors
- [ ] **C.** `X_leak`: `1` error; `X_clean`: `10` errors
- [ ] **D.** `X_leak`: `2` errors; `X_clean`: `12` errors

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_leak` correct = `40 × 0.975 = 39` -> `40 - 39 = 1` error (in fold 3, where `7/8 = 0.875`). `X_clean` correct = `40 × 0.725 = 29` -> `40 - 29 = 11` errors (`4+2+1+3+1 = 11`).
- **Option B (Incorrect):** Fold 3 of `X_leak` had `0.875`, meaning 1 error (`1 - 0.875 = 1/8`), not 0.
- **Option C (Incorrect):** `X_clean` had `11` errors (`29` correct), not `10` (`30` correct = `0.75`).
- **Option D (Incorrect):** Both error counts are off by 1.

</details>

---

### 33. Question

Suppose a `40`-row dataset (`21` class `1`, `19` class `0`) is split using `train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)` (with `stratify=y` added).

How many total rows are in `X_test`, and how many class `1` vs class `0` rows are placed in `y_test`?

- [ ] **A.** `8` total rows in `X_test`: `4` class `1` and `4` class `0`
- [ ] **B.** `8` total rows in `X_test`: `6` class `1` and `2` class `0`
- [ ] **C.** `10` total rows in `X_test`: `5` class `1` and `5` class `0`
- [ ] **D.** `8` total rows in `X_test`: `5` class `1` and `3` class `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `40 × 0.20 = 8` test rows. Proportional target counts: `0.20 × 21 = 4.2` -> `4` class `1`, and `0.20 × 19 = 3.8` -> `4` class `0` (`4 + 4 = 8`).
- **Option B (Incorrect):** `6` and `2` would be `75%` vs `25%`, not stratified from `52.5% : 47.5%`.
- **Option C (Incorrect):** `10` rows corresponds to `test_size=0.25`, not `0.20`.
- **Option D (Incorrect):** `5/8 = 62.5%` is farther from `52.5%` (`|4.2 - 4| = 0.2`) than `4/8 = 50%` (`|4.2 - 5| = 0.8`).

</details>

---

### 34. Question

Suppose `GridSearchCV` tests `50` combinations of a `RandomForestClassifier` with `cv=5`, and you want to add `1` more value to `max_depth` (increasing `max_depth` from `5` values to `6` values, keeping `n_estimators` at `5` values and `max_features` at `2` values).

How many additional CV model fits (excluding final refits) does adding that single `max_depth` value require?

- [ ] **A.** `50` additional CV fits (`10` new combinations × `5` folds)
- [ ] **B.** `5` additional CV fits
- [ ] **C.** `10` additional CV fits
- [ ] **D.** `250` additional CV fits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Original grid = `5 × 5 × 2 = 50` combinations (`250` CV fits). Increasing `max_depth` from `5` to `6` values yields `5 × 6 × 2 = 60` combinations (`300` CV fits). Difference = `300 - 250 = 50` additional CV fits (`5 × 1 × 2 = 10` new combinations × `5` folds).
- **Option B (Incorrect):** Adding 1 value to one hyperparameter creates `5 × 2 = 10` new combinations across the other two hyperparameters, not 1 combination.
- **Option C (Incorrect):** `10` is the number of new combinations before multiplying by `cv=5`.
- **Option D (Incorrect):** `250` is the original total fit count, not the increase.

</details>

---

### 35. Question

Suppose a `LogisticRegression` pipeline (`StandardScaler` + `LogisticRegression`) is run with `StratifiedKFold(n_splits=5)` on `df` (`40` rows, `5` features), and then you also compare `scores_leak` (`6` features).

What is the exact population standard deviation (`ddof=0`) of `scores_leak = [1.0, 1.0, 1.0, 0.875, 1.0]`? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.05`

#### Explanations:
- Mean `μ = (1.0 + 1.0 + 1.0 + 0.875 + 1.0) / 5 = 4.875 / 5 = 0.975`.
- Deviations from `0.975`: `[+0.025, +0.025, +0.025, -0.100, +0.025]`.
- Squared deviations: `0.000625 + 0.000625 + 0.000625 + 0.010000 + 0.000625 = 0.0125`.
- Population variance (`ddof=0`) = `0.0125 / 5 = 0.0025`.
- Population standard deviation `σ = √0.0025 = 0.05`.

</details>

---

### 36. Question

Trace Cell 0, Cell 1, and Cell 2 of `24.1 - Clustering, Model Selection & Explainability.ipynb`:

```python
df = pd.read_csv("patient_readmission.csv")
X = df[["age", "length_of_stay_days", "num_prior_visits", "num_medications", "has_chronic_condition"]]
y = df["readmitted_30d"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
```

What are the exact `.shape` tuples of `df`, `X`, `Xtr`, and `Xte`?

- [ ] **A.** `df`: `(40, 8)`, `X`: `(40, 5)`, `Xtr`: `(30, 5)`, `Xte`: `(10, 5)`
- [ ] **B.** `df`: `(40, 8)`, `X`: `(40, 6)`, `Xtr`: `(30, 6)`, `Xte`: `(10, 6)`
- [ ] **C.** `df`: `(40, 8)`, `X`: `(40, 5)`, `Xtr`: `(32, 5)`, `Xte`: `(8, 5)`
- [ ] **D.** `df`: `(40, 7)`, `X`: `(40, 5)`, `Xtr`: `(30, 5)`, `Xte`: `(10, 5)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 2 prints `df.shape` = `(40, 8)`. `X` selects `5` columns -> `(40, 5)`. With `test_size=0.25`, `Xtr` has `30` rows (`(30, 5)`) and `Xte` has `10` rows (`(10, 5)`, matching Cell 1 `len(yte) == 10`).
- **Option B (Incorrect):** `6` columns corresponds to `X_leak`, whereas Cell 0 selects `5` columns.
- **Option C (Incorrect):** `(32, 5)` and `(8, 5)` come from `test_size=0.2` in Cell 9, not `test_size=0.25` in Cell 0.
- **Option D (Incorrect):** `df` has `8` columns, not `7`.

</details>

---

### 37. Question

Trace Cell 3 of the notebook:

```python
scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")
print("Fold scores:", scores)
print("Mean accuracy:", scores.mean())
print("Std deviation:", scores.std())
```
```rust
Fold scores: [0.5   0.75  0.875 0.625 0.875]
Mean accuracy: 0.725
Std deviation: 0.1457737973711325
```

Verify the exact arithmetic behind `scores.mean()` and `scores.std()` in Cell 3: which statements are true?

- [ ] **A.** Sum of `scores` = `3.625`, and `3.625 / 5 = 0.725`.
- [ ] **B.** The fold variance (`ddof=0`) is `0.02125`, and `√0.02125 ≈ 0.1457738`.
- [ ] **C.** Across the 5 folds of 8 patients each, the correct counts per fold are `[4, 6, 7, 5, 7]`.
- [ ] **D.** `scores.std()` used `ddof=1`, giving `√(0.10625 / 4) ≈ 0.1630`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.5 + 0.75 + 0.875 + 0.625 + 0.875 = 3.625`; `3.625 / 5 = 0.725`.
- **Option B (Correct):** Squared deviations from `0.725`: `(-0.225)² + (0.025)² + (0.150)² + (-0.100)² + (0.150)² = 0.050625 + 0.000625 + 0.022500 + 0.010000 + 0.022500 = 0.10625`. Dividing by `5` gives `0.02125`, and `√0.02125 = 0.145773797...`.
- **Option C (Correct):** Multiplying each score by `8` gives `[4, 6, 7, 5, 7]`.
- **Option D (Incorrect):** NumPy `.std()` defaults to `ddof=0` (`0.145773797...`), not `ddof=1` (`0.16298...`).

</details>

---

### 38. Question

Trace Cell 5 of the notebook:

```rust
Plain KFold - test class balance per fold:
  fold 0: {1: 6, 0: 2}
  fold 1: {1: 4, 0: 4}
  fold 2: {0: 5, 1: 3}
  fold 3: {0: 5, 1: 3}
  fold 4: {1: 5, 0: 3}
```

In Plain `KFold` fold 0 (where the validation fold is `{1: 6, 0: 2}`), what are the exact class counts in the TRAINING fold (`train_idx`)?

- [ ] **A.** `{1: 15, 0: 17}` (`32` training samples)
- [ ] **B.** `{1: 16, 0: 16}` (`32` training samples)
- [ ] **C.** `{1: 17, 0: 15}` (`32` training samples)
- [ ] **D.** `{1: 15, 0: 19}` (`34` training samples)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Full dataset `y` has `21` ones and `19` zeros (`40` rows). Removing fold 0's validation set (`6` ones, `2` zeros) leaves `21 - 6 = 15` ones and `19 - 2 = 17` zeros (`15 + 17 = 32` training rows).
- **Option B (Incorrect):** `{1: 16, 0: 16}` is the training class balance for fold 0 of `StratifiedKFold`, not Plain `KFold`.
- **Option C (Incorrect):** Reverses `15` and `17`.
- **Option D (Incorrect):** Forgot to subtract the `2` zeros from `19`.

</details>

---

### 39. Question

Trace Cell 6 of the notebook:

```python
for c in [0.01, 0.1, 1, 10, 100]:
    manual_pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression(C=c, max_iter=1000))])
    manual_scores = cross_val_score(manual_pipe, X, y, cv=skf, scoring="accuracy")
    print(f"C={c}: mean CV accuracy = {manual_scores.mean():.3f}")
```
```rust
C=0.01: mean CV accuracy = 0.650
C=0.1: mean CV accuracy = 0.700
C=1: mean CV accuracy = 0.725
C=10: mean CV accuracy = 0.675
C=100: mean CV accuracy = 0.725
```

How many total `Pipeline` fits (`StandardScaler` + `LogisticRegression`) did Cell 6 execute across the entire `for` loop? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `25`

#### Explanations:
- The `for` loop iterates over `5` values of `C` (`[0.01, 0.1, 1, 10, 100]`).
- Each iteration calls `cross_val_score(..., cv=skf)` where `skf` has `n_splits=5` folds.
- Total `Pipeline` fits = `5 × 5 = 25`.

</details>

---

### 40. Question

Using Cell 6's exact outputs (`C=0.01: 0.650`, `C=0.1: 0.700`, `C=1: 0.725`, `C=10: 0.675`, `C=100: 0.725`) on `N = 40` rows:

What are the exact out-of-fold error counts (misclassified samples out of `40`) for `C=0.01`, `C=0.1`, `C=1`, `C=10`, and `C=100`?

- [ ] **A.** `[14, 12, 11, 13, 11]`
- [ ] **B.** `[26, 28, 29, 27, 29]`
- [ ] **C.** `[13, 12, 11, 13, 11]`
- [ ] **D.** `[14, 11, 10, 13, 10]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Correct counts = `40 × accuracy` = `[26, 28, 29, 27, 29]`. Subtracting from `40` gives error counts `[40-26, 40-28, 40-29, 40-27, 40-29] = [14, 12, 11, 13, 11]`.
- **Option B (Incorrect):** `[26, 28, 29, 27, 29]` are the *correct* counts, not error counts.
- **Option C (Incorrect):** `40 × (1 - 0.650) = 14`, not `13`.
- **Option D (Incorrect):** Miscomputes `40 × 0.70` and `40 × 0.725`.

</details>

---

### 41. Question

Trace Cells 8, 9, 15, and 16 of the notebook:

```python
params = {
    "n_estimators":[5,10,15,20,25],
    "max_depth" :[ 2,3,4,5],
    "max_features": [2,3,4]
}
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state = 42)
model = RandomForestClassifier( random_state=42)
grid_model = GridSearchCV(estimator=model, param_grid=params, cv=5, scoring="accuracy", verbose=1, n_jobs=-1)
grid_model.fit(X_train, y_train)
```

Which execution counts are exact for Cell 16?

- [ ] **A.** `X_train` has `32` rows and `X_test` has `8` rows.
- [ ] **B.** `GridSearchCV` tests `60` parameter combinations (`5 × 4 × 3`).
- [ ] **C.** `verbose=1` prints `Fitting 5 folds for each of 60 candidates, totalling 300 fits`.
- [ ] **D.** `GridSearchCV` evaluates `300` candidates across `5` folds (`1,500` fits).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `40 × 0.8 = 32` training rows and `40 × 0.2 = 8` test rows.
- **Option B (Correct):** `5 × 4 × 3 = 60` candidates.
- **Option C (Correct):** Cell 16 outputs literally `Fitting 5 folds for each of 60 candidates, totalling 300 fits`.
- **Option D (Incorrect):** `300` is the total CV fits (`60 × 5`), not the candidate count.

</details>

---

### 42. Question

Trace the total number of decision trees constructed by `RandomForestClassifier` during Cell 16's 300 CV fits, given `params = {"n_estimators": [5, 10, 15, 20, 25], "max_depth": [2, 3, 4, 5], "max_features": [2, 3, 4]}` and `cv=5`.

How many individual decision trees were trained across ALL `300` CV fits (excluding the 1 final refit)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4500`

#### Explanations:
- For each value of `n_estimators` (`5, 10, 15, 20, 25`), there are `4 × 3 = 12` combinations of `(max_depth, max_features)`.
- Sum of `n_estimators` values = `5 + 10 + 15 + 20 + 25 = 75`.
- Trees across all 60 candidates in 1 fold = `12 × 75 = 900` trees.
- Across `cv = 5` folds: `900 × 5 = 4,500` individual decision trees! (Equivalently, average `n_estimators = 15`, `300 fits × 15 = 4,500`).

</details>

---

### 43. Question

Trace Cell 19, Cell 20, and Cell 21 of the notebook:

```python
y_pred = grid_model.predict(X_test)
# Cell 20 output: array([1, 0, 0, 0, 1, 0, 1, 0])
# Cell 21 output: 0.625
```

Given `y_pred = [1, 0, 0, 0, 1, 0, 1, 0]` and accuracy `0.625`, which statements MUST be true about `y_test`?

- [ ] **A.** `len(y_test)` is `8`.
- [ ] **B.** Exactly `5` elements of `y_test` match `y_pred` at the same indices, and `3` elements differ.
- [ ] **C.** `y_test` must contain `3` ones and `5` zeros.
- [ ] **D.** The number of misclassified patients in `X_test` is `3`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `y_pred` has `8` elements matching `len(X_test) = 8`.
- **Option B (Correct):** `0.625 × 8 = 5` matches and `8 - 5 = 3` mismatches.
- **Option C (Incorrect):** `y_pred` has `3` ones and `5` zeros, NOT necessarily `y_test`! For example, `y_test` could have `4` ones and `4` zeros (with `2` false negatives and `1` false positive = `3` errors = `5/8 = 0.625`).
- **Option D (Correct):** `8 - 5 = 3` misclassified test patients.

</details>

---

### 44. Question

Look at Cell 18 and Cell 21 of the notebook:
- Cell 18: `grid_model.best_score_` -> `0.7857142857142857`
- Cell 21: `grid_model.score(X_test, y_test)` -> `0.625`

Notice that `0.7857142857142857` equals the exact fraction `11 / 14`. What is the exact fractional difference `best_score_ - test_score`?

- [ ] **A.** `9 / 56` (`≈ 0.1607`)
- [ ] **B.** `1 / 8` (`= 0.1250`)
- [ ] **C.** `3 / 14` (`≈ 0.2143`)
- [ ] **D.** `7 / 56` (`= 0.1250`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `11/14 - 5/8 = (44 - 35) / 56 = 9 / 56 ≈ 0.160714`.
- **Option B (Incorrect):** `1/8 = 7/56 = 0.125 ≠ 0.160714`.
- **Option C (Incorrect):** `3/14 ≈ 0.2143`.
- **Option D (Incorrect):** `7/56 = 1/8 = 0.125`.

</details>

---

### 45. Question

Trace Cell 23 of the notebook:

```python
scores_leak = cross_val_score(pipe, X_leak, y, cv=skf, scoring="accuracy")
scores_clean = cross_val_score(pipe, X_clean, y, cv=skf, scoring="accuracy")
```
```rust
WITH leakage feature    - fold scores: [1.    1.    1.    0.875 1.   ] mean: 0.975
WITHOUT leakage feature - fold scores: [0.5   0.75  0.875 0.625 0.875] mean: 0.725
```

Compare the fold-by-fold difference `scores_leak - scores_clean` across folds 0 through 4.

- [ ] **A.** `[0.500, 0.250, 0.125, 0.250, 0.125]`, whose mean is `0.250`.
- [ ] **B.** `[0.500, 0.250, 0.125, 0.375, 0.125]`, whose mean is `0.275`.
- [ ] **C.** `[0.250, 0.250, 0.250, 0.250, 0.250]`, whose mean is `0.250`.
- [ ] **D.** `[0.500, 0.750, 0.875, 0.625, 0.875]`, whose mean is `0.725`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Subtracting elementwise:
  - Fold 0: `1.000 - 0.500 = 0.500`
  - Fold 1: `1.000 - 0.750 = 0.250`
  - Fold 2: `1.000 - 0.875 = 0.125`
  - Fold 3: `0.875 - 0.625 = 0.250`
  - Fold 4: `1.000 - 0.875 = 0.125`
  Mean difference = `1.250 / 5 = 0.250` (`= 0.975 - 0.725`).
- **Option B (Incorrect):** Fold 3 difference is `0.875 - 0.625 = 0.250`, not `0.375`.
- **Option C (Incorrect):** Fold differences are not uniform across all 5 folds.
- **Option D (Incorrect):** That is `scores_clean` itself, not the difference.

</details>

---

### 46. Question

Trace Cell 24 of the notebook:

```python
Xtr_leak, Xte_leak, ytr, yte = train_test_split(X_leak, y, test_size=0.25, random_state=42, stratify=y)
pipe.fit(Xtr_leak, ytr)
print("Single split WITH leak - test accuracy:", pipe.score(Xte_leak, yte))

Xtr_clean, Xte_clean, ytr2, yte2 = train_test_split(X_clean, y, test_size=0.25, random_state=42, stratify=y)
pipe.fit(Xtr_clean, ytr2)
print("Single split WITHOUT leak - test accuracy:", pipe.score(Xte_clean, yte2))
```
```rust
Single split WITH leak - test accuracy: 1.0
Single split WITHOUT leak - test accuracy: 0.8
```

On `Xte_leak` and `Xte_clean` (`10` test patients each), how many patients did the leak model vs clean model predict CORRECTLY?

- [ ] **A.** Leak model: `10` of `10` correct; Clean model: `8` of `10` correct (`2` fewer correct)
- [ ] **B.** Leak model: `8` of `8` correct; Clean model: `6` of `8` correct
- [ ] **C.** Leak model: `40` of `40` correct; Clean model: `32` of `40` correct
- [ ] **D.** Leak model: `10` of `10` correct; Clean model: `9` of `10` correct (`1` fewer correct)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size=0.25` on `40` rows gives `10` test samples. `1.0 × 10 = 10` correct with leakage, and `0.8 × 10 = 8` correct without leakage (`2` fewer correct).
- **Option B (Incorrect):** `8` rows was Cell 9's `test_size=0.2`, not Cell 24's `test_size=0.25`.
- **Option C (Incorrect):** `pipe.score()` evaluates only on the `10` test samples, not all `40`.
- **Option D (Incorrect):** `9 / 10 = 0.9`, not `0.8`.

</details>

---

### 47. Question

Suppose you inspect Cell 2's printed slice (`df.head()`, first 5 rows) from `patient_readmission.csv`:

```rust
   patient_id  age  length_of_stay_days  num_prior_visits  num_medications  \
0        7001   79                   14                 4                8   
1        7002   46                    3                 6                9   
2        7003   79                    5                 1                2   
3        7004   27                   10                 3                8   
4        7005   42                   10                 0                9   

   has_chronic_condition  discharge_note_risk_flag  readmitted_30d  
0                      1                         1               1  
1                      0                         0               0  
2                      1                         0               0  
3                      0                         1               1  
4                      1                         1               1  
```

Compute the exact sample mean of `length_of_stay_days` across these first 5 rows (`rows 0–4`). (Enter a decimal rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8.4`

#### Explanations:
- Values of `length_of_stay_days` in rows 0–4: `14, 3, 5, 10, 10`.
- Sum = `14 + 3 + 5 + 10 + 10 = 42`.
- Mean = `42 / 5 = 8.4`.

</details>

---

### 48. Question

Using the same 5 rows from Cell 2 (`df.head()`), look at `num_medications` (`[8, 9, 2, 8, 9]`) and `age` (`[79, 46, 79, 27, 42]`).

What are the exact means of `age` and `num_medications` across these first 5 rows?

- [ ] **A.** `age` mean = `54.6`, `num_medications` mean = `7.2`
- [ ] **B.** `age` mean = `54.6`, `num_medications` mean = `8.0`
- [ ] **C.** `age` mean = `55.0`, `num_medications` mean = `7.2`
- [ ] **D.** `age` mean = `52.4`, `num_medications` mean = `7.4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `age` sum = `79 + 46 + 79 + 27 + 42 = 273`, mean = `273 / 5 = 54.6`. `num_medications` sum = `8 + 9 + 2 + 8 + 9 = 36`, mean = `36 / 5 = 7.2`.
- **Option B (Incorrect):** `8.0` is the median (`[2, 8, 8, 9, 9]`), not the mean (`7.2`).
- **Option C (Incorrect):** `273 / 5 = 54.6`, not `55.0`.
- **Option D (Incorrect):** Miscomputed sums (`262` and `37`).

</details>

---

### 49. Question

Suppose a notebook user modifies Cell 8 and Cell 15 as follows:

```python
params = {
    "n_estimators": [5, 10, 15, 20, 25],
    "max_depth": [2, 3, 4, 5],
    "max_features": [2, 3, 4],
    "min_samples_leaf": [1, 2]
}
grid_model = GridSearchCV(estimator=model, param_grid=params, cv=10, scoring="accuracy", verbose=1, n_jobs=-1)
grid_model.fit(X_train, y_train)
```

What exact message will `verbose=1` print at the start of `grid_model.fit(X_train, y_train)`?

- [ ] **A.** `Fitting 10 folds for each of 120 candidates, totalling 1200 fits`
- [ ] **B.** `Fitting 10 folds for each of 60 candidates, totalling 600 fits`
- [ ] **C.** `Fitting 5 folds for each of 120 candidates, totalling 600 fits`
- [ ] **D.** `Fitting 10 folds for each of 120 candidates, totalling 1201 fits`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `params` has `5 × 4 × 3 × 2 = 120` candidates across `cv = 10` folds -> `120 × 10 = 1,200` CV fits. Scikit-learn's `GridSearchCV` prints `Fitting {n_splits} folds for each of {n_candidates} candidates, totalling {n_splits * n_candidates} fits`.
- **Option B (Incorrect):** `60` omits the 2 values of `min_samples_leaf`.
- **Option C (Incorrect):** `cv` was changed to `10`, not `5`.
- **Option D (Incorrect):** The `verbose=1` header reports only the CV fits (`1,200`), not `+ 1` for the final refit.

</details>

---

### 50. Question

Trace an end-to-end scenario combining Cell 2, Cell 9, Cell 16, and Cell 23 on `patient_readmission.csv` (`40` rows, `8` columns):
1. You create `X_clean` (`5` features, dropping `patient_id`, `discharge_note_risk_flag`, `readmitted_30d`).
2. You split `X_clean, y` with `test_size=0.2` (`32` train, `8` test).
3. You run `GridSearchCV` (`60` candidates, `cv=5`, `refit=True`) on `(X_train, y_train)`.
4. You run `.predict(X_test)` and `.score(X_test, y_test)` (getting `0.75`).

Which numerical assertions are ALL true at the end of this pipeline?

- [ ] **A.** `X_clean.shape == (40, 5)` and `X_train.shape == (32, 5)`
- [ ] **B.** Total `RandomForestClassifier` fits executed by `GridSearchCV.fit()` = `301` (`300` CV fits + `1` final refit)
- [ ] **C.** `grid_model.score(X_test, y_test) == 0.75` means `6` out of `8` test rows were classified correctly
- [ ] **D.** Inside each of the `5` CV folds on `32` training rows, `StratifiedKFold` trains on `28` rows and validates on `4` rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `5` selected features across `40` total rows (`(40, 5)`), with `80%` (`32` rows) in `X_train` (`(32, 5)`).
- **Option B (Correct):** `60 × 5 = 300` CV fits + `1` final refit (`refit=True`) = `301` total fits.
- **Option C (Correct):** `0.75 × 8 = 6` correct predictions out of `8` test patients.
- **Option D (Incorrect):** `32 ÷ 5 = 6 R 2`, so validation folds have sizes `[7, 7, 6, 6, 6]` and corresponding CV training folds have sizes `[25, 25, 26, 26, 26]`, not `28` and `4`.

</details>

---
