### 1. Question

A dataset `df` contains `450` customer records. After separating features `X` and target `y`, an analyst runs `train_test_split(X, y, test_size=0.2, random_state=42)`.

How many rows are placed in `X_train` and `X_test`, respectively?

- [ ] **A.** `360` rows in `X_train` and `90` rows in `X_test`
- [ ] **B.** `90` rows in `X_train` and `360` rows in `X_test`
- [ ] **C.** `350` rows in `X_train` and `100` rows in `X_test`
- [ ] **D.** `315` rows in `X_train` and `135` rows in `X_test`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size=0.2` assigns `0.20 × 450 = 90` rows to `X_test` and the remaining `450 - 90 = 360` rows (`80%`) to `X_train`.
- **Option B (Incorrect):** This reverses training and test row counts.
- **Option C (Incorrect):** `90` rows—not `100`—is `20%` of `450`.
- **Option D (Incorrect):** `315` / `135` corresponds to `test_size=0.3`, not `0.2`.

</details>

---

### 2. Question

A retail DataFrame `df` has `360` rows and `11` columns (including `customer_id` and target `churned`). An analyst runs:

```python
X = df.drop(columns=["customer_id", "churned"])
y = df["churned"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1)
```

What are the exact shapes `(rows, cols)` of `X_train` and `X_test`?

- [ ] **A.** `(270, 9)` and `(90, 9)`
- [ ] **B.** `(270, 10)` and `(90, 10)`
- [ ] **C.** `(288, 9)` and `(72, 9)`
- [ ] **D.** `(270, 11)` and `(90, 11)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dropping `2` columns (`customer_id` and `churned`) from `11` columns leaves `9` feature columns in `X`. With `test_size=0.25`, `X_test` gets `0.25 × 360 = 90` rows and `X_train` gets `360 - 90 = 270` rows.
- **Option B (Incorrect):** `10` columns would mean only 1 column was dropped instead of both `customer_id` and `churned`.
- **Option C (Incorrect):** `288` / `72` corresponds to `test_size=0.2`, not `0.25`.
- **Option D (Incorrect):** `11` columns is the original `df` width before dropping anything.

</details>

---

### 3. Question

Using the two-stage splitting pattern from `Pre-Read.md` Section C on a `2,000`-row dataset:

```python
X_train_full, X_test, y_train_full, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_train_full, y_train_full, test_size=0.25, random_state=42)
```

Which statements accurately report the exact row counts across all splits? Select every correct statement.

- [ ] **A.** `X_test` contains `400` rows (`20%` of `2,000`).
- [ ] **B.** `X_train_full` contains `1,600` rows (`80%` of `2,000`).
- [ ] **C.** `X_val` contains `400` rows (`25%` of `1,600`, or `20%` of `2,000`).
- [ ] **D.** `X_train` contains `1,200` rows (`60%` of `2,000`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `0.20 × 2,000 = 400` rows in `X_test`.
- **Option B (Correct):** `2,000 - 400 = 1,600` rows in `X_train_full`.
- **Option C (Correct):** `0.25 × 1,600 = 400` rows in `X_val`.
- **Option D (Correct):** `1,600 - 400 = 1,200` rows in `X_train` (`0.60 × 2,000`).

</details>

---

### 4. Question

A diagnostic dataset of `600` patient biopsies contains `450` benign (`0`) and `150` malignant (`1`) samples. An analyst runs `train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)`.

How many benign (`0`) and malignant (`1`) rows appear in `y_test`?

- [ ] **A.** `135` benign (`0`) and `45` malignant (`1`)
- [ ] **B.** `90` benign (`0`) and `90` malignant (`1`)
- [ ] **C.** `150` benign (`0`) and `30` malignant (`1`)
- [ ] **D.** `315` benign (`0`) and `105` malignant (`1`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size=0.3` selects `30%` of `600 = 180` rows for `y_test`. Because `stratify=y` preserves the `75%` benign / `25%` malignant ratio, `y_test` gets `0.30 × 450 = 135` benign rows and `0.30 × 150 = 45` malignant rows (`135 + 45 = 180`).
- **Option B (Incorrect):** Stratification preserves original class proportions (`3:1`), not `1:1`.
- **Option C (Incorrect):** `150` vs. `30` is `83.3% / 16.7%`, violating the `75% / 25%` ratio.
- **Option D (Incorrect):** `315` benign and `105` malignant are the counts in `y_train`, not `y_test`.

</details>

---

### 5. Question

A fraud table has `1,800` transactions where `5%` are fraudulent (`1`) and `95%` are legitimate (`0`). You run `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`.

How many fraudulent (`1`) transactions are placed in `y_train`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `72`

#### Explanations:
1. Total fraudulent transactions in the full dataset: `0.05 × 1,800 = 90`.
2. `test_size=0.2` assigns `80%` (`0.80`) of rows to `y_train`.
3. Under `stratify=y`, `80%` of the `90` fraud cases go to `y_train`: `0.80 × 90 = 72` (leaving `18` fraud cases in `y_test`).

</details>

---

### 6. Question

An analyst calls `cross_val_score(model, X_train_full, y_train_full, cv=5)` where `X_train_full` contains `750` rows.

In each of the 5 cross-validation iterations, how many rows are used for training and how many for validation?

- [ ] **A.** `600` rows for training and `150` rows for validation
- [ ] **B.** `150` rows for training and `600` rows for validation
- [ ] **C.** `500` rows for training and `250` rows for validation
- [ ] **D.** `750` rows for training and `150` rows for validation

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `750` rows split into `5` equal folds yields `750 / 5 = 150` rows per fold. Each iteration holds out `1` fold (`150` rows) for validation and trains on `4` folds (`4 × 150 = 600` rows).
- **Option B (Incorrect):** This reverses training and validation counts.
- **Option C (Incorrect):** `500` / `250` corresponds to `cv=3` (`2/3` vs `1/3`), not `cv=5`.
- **Option D (Incorrect):** You cannot train on all `750` rows while holding out `150` rows simultaneously.

</details>

---

### 7. Question

A team executes `cross_val_score(model, X_train_full, y_train_full, cv=10)` on a `2,400`-row `X_train_full` dataset.

How many rows are used to train the model during each individual fold iteration? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2160`

#### Explanations:
1. Fold size for `cv=10`: `2,400 / 10 = 240` validation rows per fold.
2. Remaining `9` folds used for training in each run: `2,400 - 240 = 2,160` rows (or `9 × 240 = 2,160`).

</details>

---

### 8. Question

During `3`-fold cross-validation (`cv=3`) on `900` rows in `X_train_full`, which statements accurately quantify the data usage? Select every correct statement.

- [ ] **A.** Each fold holds `300` rows (`900 / 3`).
- [ ] **B.** Each of the `3` runs trains on `600` rows and evaluates on `300` rows.
- [ ] **C.** Over all `3` runs, every individual row is used for validation `1` time and for training `2` times.
- [ ] **D.** The total number of validation row-evaluations across all `3` runs is `300`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `900 / 3 = 300` rows per fold.
- **Option B (Correct):** Each run trains on `2` folds (`600` rows) and validates on `1` fold (`300` rows).
- **Option C (Correct):** In `k`-fold CV, every row is validated `1` time and trained on `k - 1 = 2` times.
- **Option D (Incorrect):** Across all `3` runs, `3 × 300 = 900` validation row-evaluations occur (every row evaluated once).

</details>

---

### 9. Question

A `DummyClassifier(strategy="most_frequent")` is fitted on `y_train = [0, 0, 0, 0, 1, 1]` and then evaluated with `.score(X_val, y_val)` where `y_val = [0, 0, 0, 1, 1, 1, 1, 1]`.

What accuracy does `baseline_clf.score(X_val, y_val)` return?

- [ ] **A.** `0.375`
- [ ] **B.** `0.625`
- [ ] **C.** `0.667`
- [ ] **D.** `0.500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `y_train`, `0` appears `4` times and `1` appears `2` times, so `DummyClassifier` learns to predict `0` for every row. On `y_val` (`8` rows: `3` zeros, `5` ones), predicting `0` everywhere gets `3` correct out of `8`: `3 / 8 = 0.375`.
- **Option B (Incorrect):** `5 / 8 = 0.625` would happen only if it predicted `1`, which is NOT the majority class in `y_train`!
- **Option C (Incorrect):** `4 / 6 ≈ 0.667` is the training-set majority proportion, not the validation score on `y_val`.
- **Option D (Incorrect):** `0.500` would require `4` zeros in `y_val`.

</details>

---

### 10. Question

A `DummyClassifier(strategy="most_frequent")` is fitted on a large imbalanced `y_train` (`96%` class `0`, `4%` class `1`) and evaluated on `1,200` stratified validation rows (`96%` class `0`, `4%` class `1`).

How many validation rows does `DummyClassifier` classify correctly? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1152`

#### Explanations:
1. `DummyClassifier(strategy="most_frequent")` always predicts the majority class `0`.
2. In the `1,200` validation rows, `96%` belong to class `0`: `0.96 × 1,200 = 1,152` rows.
3. All `1,152` class-`0` rows are predicted correctly (and all `48` class-`1` rows are missed).

</details>

---

### 11. Question

A `DummyRegressor(strategy="mean")` is fitted on `y_train_reg = [10, 20, 30, 40, 50]`. It is then used to predict on `X_val_reg` where `y_val_reg = [25, 35]`.

What constant prediction does `DummyRegressor` output, and what is `mean_absolute_error(y_val_reg, y_pred_reg)`?

- [ ] **A.** Constant prediction `30.0`, `MAE = 5.0`
- [ ] **B.** Constant prediction `30.0`, `MAE = 0.0`
- [ ] **C.** Constant prediction `25.0`, `MAE = 10.0`
- [ ] **D.** Constant prediction `35.0`, `MAE = 5.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean of `[10, 20, 30, 40, 50]` is `150 / 5 = 30.0`. Predictions on `X_val_reg` are `[30.0, 30.0]`. Absolute errors against `[25, 35]` are `|25 - 30| = 5.0` and `|35 - 30| = 5.0`, so `MAE = (5.0 + 5.0) / 2 = 5.0`.
- **Option B (Incorrect):** Signed errors `(-5) + (+5)` sum to `0`, whereas `mean_absolute_error` averages absolute values `5.0 + 5.0`.
- **Option C (Incorrect):** `25.0` is not the mean of `y_train_reg`.
- **Option D (Incorrect):** `35.0` is not the mean of `y_train_reg`.

</details>

---

### 12. Question

A regression model outputs `y_pred = [110, 160, 160, 210]` for true validation targets `y_val = [120, 150, 180, 230]`.

What is `mean_absolute_error(y_val, y_pred)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15`

#### Explanations:
1. Compute individual absolute errors `|y_i - ŷ_i|`:
   - `|120 - 110| = 10`
   - `|150 - 160| = 10`
   - `|180 - 160| = 20`
   - `|230 - 210| = 20`
2. Sum of absolute errors: `10 + 10 + 20 + 20 = 60`.
3. `MAE = 60 / 4 = 15`.

</details>

---

### 13. Question

For `y_val = [2, 4, 6, 8]` and `y_pred = [3, 3, 7, 7]`, recall `R² = 1 - ∑(y_i - ŷ_i)² / ∑(y_i - ȳ)²`.

What is the exact value of `r2_score(y_val, y_pred)`?

- [ ] **A.** `0.80`
- [ ] **B.** `0.20`
- [ ] **C.** `0.90`
- [ ] **D.** `0.75`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ȳ = (2 + 4 + 6 + 8) / 4 = 5`. Total sum of squares `TSS = (2-5)² + (4-5)² + (6-5)² + (8-5)² = 9 + 1 + 1 + 9 = 20`. Residual sum of squares `RSS = (2-3)² + (4-3)² + (6-7)² + (8-7)² = 1 + 1 + 1 + 1 = 4`. Thus `R² = 1 - 4/20 = 1 - 0.20 = 0.80`.
- **Option B (Incorrect):** `0.20` is `RSS / TSS`, not `1 - RSS / TSS`.
- **Option C (Incorrect):** `0.90` would require `RSS = 2`, whereas here `RSS = 4`.
- **Option D (Incorrect):** `0.75` would require `RSS = 5`.

</details>

---

### 14. Question

Suppose `y_val_reg = [15, 25, 35]` and a `DummyRegressor(strategy="mean")` trained on a dataset whose training mean also equals `25.0` outputs `y_pred_reg = [25, 25, 25]`.

Which statements accurately evaluate `r2_score(y_val_reg, y_pred_reg)` and `mean_absolute_error(y_val_reg, y_pred_reg)`? Select every correct statement.

- [ ] **A.** `TSS = (15 - 25)² + (25 - 25)² + (35 - 25)² = 200`.
- [ ] **B.** `RSS = (15 - 25)² + (25 - 25)² + (35 - 25)² = 200`.
- [ ] **C.** `r2_score(y_val_reg, y_pred_reg) = 0.0`.
- [ ] **D.** `mean_absolute_error(y_val_reg, y_pred_reg) = 10.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ȳ = 25`, so `TSS = (-10)² + 0² + 10² = 200`.
- **Option B (Correct):** Because `y_pred_reg` is `[25, 25, 25]`, `RSS` is identically `200`.
- **Option C (Correct):** `R² = 1 - (200 / 200) = 0.0`.
- **Option D (Incorrect):** Absolute errors are `|15 - 25| = 10`, `|25 - 25| = 0`, `|35 - 25| = 10`, so `MAE = (10 + 0 + 10) / 3 = 20 / 3 ≈ 6.67`, not `10.0`.

</details>

---

### 15. Question

On a `250`-row test set, a classifier correctly identifies `210` negative rows (`TN = 210`) and `25` positive rows (`TP = 25`), while producing `10` false positives (`FP = 10`) and `5` false negatives (`FN = 5`).

What is `accuracy_score(y_test, y_pred)`?

- [ ] **A.** `0.94`
- [ ] **B.** `0.84`
- [ ] **C.** `0.96`
- [ ] **D.** `0.90`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Accuracy = (TP + TN) / Total = (25 + 210) / 250 = 235 / 250 = 0.94` (`94%`).
- **Option B (Incorrect):** `210 / 250 = 0.84` omits the `25` true positives.
- **Option C (Incorrect):** `240 / 250 = 0.96` ignores either `FP` or `FN`.
- **Option D (Incorrect):** `225 / 250 = 0.90` miscounts correct predictions.

</details>

---

### 16. Question

On `100` validation samples (`80` class `0` and `20` class `1`), a classifier yields `TP = 15`, `FP = 5`, `FN = 5`, and `TN = 75`. Recall `F1 = 2 × Precision × Recall / (Precision + Recall)` per class, and `f1_score(..., average="weighted")` weights each class's F1 by its support (`80` and `20`).

What is `f1_score(y_val, y_pred, average="weighted")`?

- [ ] **A.** `0.90`
- [ ] **B.** `0.75`
- [ ] **C.** `0.84375`
- [ ] **D.** `0.9375`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Class `1` (support `20`): `Precision = 15 / (15 + 5) = 0.75`, `Recall = 15 / (15 + 5) = 0.75`, so `F1(1) = 0.75`.
  - Class `0` (support `80`): `Precision = 75 / (75 + 5) = 0.9375`, `Recall = 75 / (75 + 5) = 0.9375`, so `F1(0) = 0.9375`.
  - Weighted F1 = `(20 × 0.75 + 80 × 0.9375) / 100 = (15 + 75) / 100 = 0.90`.
- **Option B (Incorrect):** `0.75` is the unweighted F1 of class `1` alone.
- **Option C (Incorrect):** `0.84375` is the unweighted macro average `(0.75 + 0.9375) / 2`, not `average="weighted"`.
- **Option D (Incorrect):** `0.9375` is the F1 of class `0` alone.

</details>

---

### 17. Question

During problem framing, an e-commerce team estimates each False Positive (wrongly blocking a legitimate order) costs `$12` and each False Negative (allowing a fraudulent order through) costs `$150`. On a validation batch, the model produces `18` false positives and `6` false negatives.

What is the total validation error cost in dollars?

- [ ] **A.** `$1,116`
- [ ] **B.** `$2,808`
- [ ] **C.** `$900`
- [ ] **D.** `$216`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(18 × $12) + (6 × $150) = $216 + $900 = $1,116`.
- **Option B (Incorrect):** `18 × $150 + 6 × $12 = $2,772` (swapping costs still doesn't equal `$2,808`).
- **Option C (Incorrect):** `$900` counts only the false-negative cost (`6 × $150`).
- **Option D (Incorrect):** `$216` counts only the false-positive cost (`18 × $12`).

</details>

---

### 18. Question

A hospital readmission model incurs `$8` for every False Positive (unnecessary follow-up call) and `$120` for every False Negative (missed high-risk patient). On a validation cohort, the model records `35` false positives and `9` false negatives.

What is the total error cost in dollars? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1360`

#### Explanations:
1. False-positive cost: `35 × $8 = $280`.
2. False-negative cost: `9 × $120 = $1,080`.
3. Total error cost: `$280 + $1,080 = $1,360`.

</details>

---

### 19. Question

Running `scores = cross_val_score(model, X_train_full, y_train_full, cv=5)` returns the array `[0.74, 0.78, 0.80, 0.76, 0.82]`.

Which statements about `scores` are accurate? Select every correct statement.

- [ ] **A.** `len(scores)` is `5`.
- [ ] **B.** `scores.mean()` equals `0.78`.
- [ ] **C.** The range between the highest and lowest fold score (`max - min`) is `0.08`.
- [ ] **D.** `scores.mean()` equals `0.80` because `0.80` is the middle value.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `cv=5` returns 5 fold scores.
- **Option B (Correct):** `(0.74 + 0.78 + 0.80 + 0.76 + 0.82) / 5 = 3.90 / 5 = 0.78`.
- **Option C (Correct):** `0.82 - 0.74 = 0.08`.
- **Option D (Incorrect):** `0.80` is the score of fold 3 (and `0.78` is both the mean and the sorted median).

</details>

---

### 20. Question

Starting with `1,000` rows, an engineer splits `test_size=0.2` to obtain `X_train_full` and `X_test`, then splits `X_train_full` with `test_size=0.25` to obtain `X_train` and `X_val`.

What fraction of the original `1,000`-row dataset ends up in `X_val`?

- [ ] **A.** `0.20` (`200` rows)
- [ ] **B.** `0.25` (`250` rows)
- [ ] **C.** `0.15` (`150` rows)
- [ ] **D.** `0.05` (`50` rows)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** After `test_size=0.2` removes `20%`, `80%` (`800` rows) remain in `X_train_full`. Taking `25%` of `80%` gives `0.25 × 0.80 = 0.20` (`200` rows).
- **Option B (Incorrect):** `0.25` is the fraction of `X_train_full`, not of the original `1,000` rows.
- **Option C (Incorrect):** `150` would require `test_size=0.1875` on `800`.
- **Option D (Incorrect):** `0.25 × 0.20 = 0.05` multiplies the test proportion instead of the remaining training proportion (`0.80`).

</details>

---

### 21. Question

A credit dataset has `3,000` rows: `300` defaults (`1`, `10%`) and `2,700` non-defaults (`0`, `90%`). An analyst performs a two-stage stratified split:
1. `X_train_full, X_test, y_train_full, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`
2. `X_train, X_val, y_train, y_val = train_test_split(X_train_full, y_train_full, test_size=0.25, random_state=42, stratify=y_train_full)`

Which statements accurately report the class counts across the three final sets? Select every correct statement.

- [ ] **A.** `y_test` has `60` defaults (`1`) and `540` non-defaults (`0`).
- [ ] **B.** `y_val` has `60` defaults (`1`) and `540` non-defaults (`0`).
- [ ] **C.** `y_train` has `180` defaults (`1`) and `1,620` non-defaults (`0`).
- [ ] **D.** `y_train` has `240` defaults (`1`) and `2,160` non-defaults (`0`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `20%` of `3,000` is `600` rows -> `10%` default (`60`) and `90%` non-default (`540`).
- **Option B (Correct):** `y_train_full` has `2,400` rows (`240` defaults, `2,160` non-defaults). `25%` of `2,400` is `600` rows -> `60` defaults and `540` non-defaults.
- **Option C (Correct):** `y_train` receives the remaining `75%` of `y_train_full` (`1,800` rows) -> `180` defaults and `1,620` non-defaults.
- **Option D (Incorrect):** `240` / `2,160` is `y_train_full` *before* splitting out `y_val`.

</details>

---

### 22. Question

A `2,000`-row dataset is split using `test_size=0.2` to isolate `X_test`. Then, `cross_val_score(model, X_train_full, y_train_full, cv=5)` runs on `X_train_full`.

Across all 5 folds combined, what are the total training row-fits and total validation row-evaluations executed by `cross_val_score`?

- [ ] **A.** `6,400` total training row-fits (`5 × 1,280`) and `1,600` total validation row-evaluations (`5 × 320`)
- [ ] **B.** `1,600` total training row-fits and `6,400` total validation row-evaluations
- [ ] **C.** `8,000` total training row-fits and `2,000` total validation row-evaluations
- [ ] **D.** `1,280` total training row-fits and `320` total validation row-evaluations

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_train_full` has `0.80 × 2,000 = 1,600` rows. Divided into `5` folds, each fold has `1,600 / 5 = 320` rows. Each of the `5` runs trains on `4 × 320 = 1,280` rows and validates on `320` rows, totaling `5 × 1,280 = 6,400` training row-fits and `5 × 320 = 1,600` validation row-evaluations.
- **Option B (Incorrect):** This swaps training and validation totals.
- **Option C (Incorrect):** `X_test` (`400` rows) is excluded from `cross_val_score`, so totals are based on `1,600` rows, not `2,000`.
- **Option D (Incorrect):** `1,280` and `320` are the counts for a *single* fold iteration, not across all `5` iterations combined.

</details>

---

### 23. Question

On a validation set `y_val = [100, 200, 300, 400]`, a `DummyRegressor(strategy="mean")` trained on a dataset whose training mean is `250` is compared against Candidate Model K, which predicts `[120, 190, 290, 400]`.

Which quantitative comparisons between `DummyRegressor` and Model K are true? Select every correct statement.

- [ ] **A.** `DummyRegressor` achieves `MAE = 100.0` and `R² = 0.0`.
- [ ] **B.** Model K achieves `MAE = 10.0`.
- [ ] **C.** Model K achieves `R² = 0.988` (`1 - 600 / 50,000`).
- [ ] **D.** Model K reduces `MAE` by `50%` relative to `DummyRegressor`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dummy errors against `250`: `|100-250|=150`, `|200-250|=50`, `|300-250|=50`, `|400-250|=150` -> `MAE = 400/4 = 100.0`. Since `250` equals `y_val.mean()`, `R² = 0.0`.
- **Option B (Correct):** Model K errors: `|100-120|=20`, `|200-190|=10`, `|300-290|=10`, `|400-400|=0` -> `MAE = 40/4 = 10.0`.
- **Option C (Correct):** `TSS = (-150)² + (-50)² + 50² + 150² = 22,500 + 2,500 + 2,500 + 22,500 = 50,000`. `RSS = 20² + 10² + 10² + 0² = 600`. `R² = 1 - 600 / 50,000 = 1 - 0.012 = 0.988`.
- **Option D (Incorrect):** Reducing MAE from `100.0` to `10.0` is a `90%` error reduction (`90 / 100`), not `50%`.

</details>

---

### 24. Question

A payment security team evaluates two decision thresholds on `1,000` validation transactions (`50` fraud, `950` legitimate). Each False Positive costs `$25` and each False Negative costs `$400`.
- Threshold 1 catches `40` fraud cases (`10` FN) while producing `40` False Positives.
- Threshold 2 catches `46` fraud cases (`4` FN) while producing `90` False Positives.

Which threshold minimizes total error cost, and by how many dollars?

- [ ] **A.** Threshold 2 saves `$1,150` compared to Threshold 1 (`$3,850` vs. `$5,000`)
- [ ] **B.** Threshold 1 saves `$1,150` compared to Threshold 2 (`$3,850` vs. `$5,000`)
- [ ] **C.** Threshold 1 saves `$1,250` because it makes `44` fewer total errors (`50` vs. `94`)
- [ ] **D.** Both thresholds cost `$4,500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Threshold 1 cost: `(40 × $25) + (10 × $400) = $1,000 + $4,000 = $5,000`.
  - Threshold 2 cost: `(90 × $25) + (4 × $400) = $2,250 + $1,600 = $3,850`.
  - Threshold 2 is cheaper by `$5,000 - $3,850 = $1,150`.
- **Option B (Incorrect):** This reverses Threshold 1 and Threshold 2.
- **Option C (Incorrect):** Total unweighted errors (`50` vs `94`) ignore the `16:1` (`$400` vs `$25`) asymmetric cost.
- **Option D (Incorrect):** Neither threshold totals `$4,500`.

</details>

---

### 25. Question

On `X_train_full` (`1,000` rows), an engineer compares `3` candidate models plus `1` `DummyClassifier` baseline, running `cross_val_score(..., X_train_full, y_train_full, cv=5)` once for each of the `4` estimators.

How many total model fits are performed across all four `cross_val_score` calls combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `20`

#### Explanations:
1. Each `cross_val_score(..., cv=5)` call performs `5` model fits (training on `800` rows and evaluating on `200` rows per fold).
2. With `3 + 1 = 4` estimators evaluated, total model fits = `4 × 5 = 20`.

</details>

---
### 26. Question

A dataset of `1,200` rows has `180` minority-class rows (`15%`) and `1,020` majority-class rows (`85%`). Two engineers run `train_test_split(X, y, test_size=0.2)`:
- Engineer A includes `stratify=y`.
- Engineer B omits `stratify=y`, and by random chance `162` minority-class rows land in `y_train`.

How do the minority-class counts and proportions in `y_test` compare between Engineer A and Engineer B?

- [ ] **A.** Engineer A gets `36` minority rows (`15.0%` of `y_test`); Engineer B gets `18` minority rows (`7.5%` of `y_test`)—a `7.5` percentage-point drop.
- [ ] **B.** Engineer A gets `18` minority rows (`7.5%`); Engineer B gets `36` minority rows (`15.0%`).
- [ ] **C.** Both engineers get `36` minority rows (`15.0%`) because `test_size=0.2` forces stratification automatically.
- [ ] **D.** Engineer B gets `0` minority rows because `180 - 162 = 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `y_test` has `0.20 × 1,200 = 240` rows total. Under `stratify=y`, Engineer A gets `0.15 × 240 = 36` minority rows (`36 / 240 = 15.0%`). In Engineer B's split, `180 - 162 = 18` minority rows remain for `y_test`, which is `18 / 240 = 7.5%` (half the true rate).
- **Option B (Incorrect):** This swaps Engineer A and Engineer B.
- **Option C (Incorrect):** `test_size=0.2` does not stratify unless `stratify=y` is explicitly passed.
- **Option D (Incorrect):** `180 - 162 = 18`, not `0`.

</details>

---

### 27. Question

Suppose a `DummyRegressor(strategy="mean")` is fitted on `y_train` whose arithmetic mean is `150.0`. It is then evaluated on a validation set `y_val = [100, 120, 140, 160, 180]`.

Which metrics accurately evaluate `DummyRegressor` on `y_val`? Select every correct statement.

- [ ] **A.** `mean_absolute_error(y_val, y_pred)` equals `26.0`.
- [ ] **B.** `TSS` of `y_val` around its own mean (`140`) equals `4,000`.
- [ ] **C.** `RSS` of `DummyRegressor` predictions (`150` everywhere) equals `4,500`, giving `r2_score = -0.125`.
- [ ] **D.** `r2_score` equals `0.0` regardless of whether `y_train.mean()` differs from `y_val.mean()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Absolute errors against `150` are `[50, 30, 10, 10, 30]`; sum = `130`, `MAE = 130 / 5 = 26.0`.
- **Option B (Correct):** `y_val.mean() = 140`; `TSS = (-40)² + (-20)² + 0² + 20² + 40² = 1,600 + 400 + 0 + 400 + 1,600 = 4,000`.
- **Option C (Correct):** `RSS = (-50)² + (-30)² + (-10)² + 10² + 30² = 2,500 + 900 + 100 + 100 + 900 = 4,500`; `R² = 1 - 4,500 / 4,000 = -0.125`.
- **Option D (Incorrect):** Validation R² is `0.0` only when `y_pred` equals `y_val.mean()`; when `y_train.mean() != y_val.mean()`, validation R² is strictly negative.

</details>

---

### 28. Question

A bank has `5,000` loan records with a `4%` default rate (`200` defaults, `4,800` non-defaults). First, the analyst creates a stratified holdout split with `test_size=0.2` to obtain `X_train_full, X_test, y_train_full, y_test`. Next, the analyst runs stratified `5`-fold `cross_val_score(..., cv=5)` on `(X_train_full, y_train_full)`.

During each of the 5 cross-validation iterations, how many defaulted (`1`) loans are included in the 4 training folds combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `128`

#### Explanations:
1. Total defaults in the dataset: `0.04 × 5,000 = 200`.
2. After holding out `20%` (`40` defaults) in `y_test`, `y_train_full` contains `0.80 × 200 = 160` defaults.
3. Splitting `160` defaults across `5` stratified folds puts `160 / 5 = 32` defaults in each fold.
4. Each CV iteration trains on `4` folds: `4 × 32 = 128` defaults.

</details>

---

### 29. Question

On a `2,000`-row imbalanced loan test set (`1,940` repaid `0`, `60` defaulted `1` — a `3%` default rate), two models produce the following counts:
- Model A (`DummyClassifier(strategy="most_frequent")`): `1,940 TN`, `0 FP`, `0 TP`, `60 FN`
- Model B (`LogisticRegression`): `1,880 TN`, `60 FP`, `48 TP`, `12 FN`

Which quantitative comparisons explain why accuracy alone is misleading here? Select every correct statement.

- [ ] **A.** Model A achieves `97.0%` (`0.970`) accuracy while detecting `0%` (`0 / 60`) of defaults.
- [ ] **B.** Model B achieves `96.4%` (`0.964`) accuracy (`(1,880 + 48) / 2,000`) while detecting `80.0%` (`48 / 60`) of defaults.
- [ ] **C.** Judging solely by raw `accuracy_score`, Model A (`0.970`) appears better than Model B (`0.964`) despite being completely useless at catching defaults.
- [ ] **D.** Model B has higher accuracy than Model A because `48 > 0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1,940 / 2,000 = 0.970`, with `0 / 60 = 0%` default recall.
- **Option B (Correct):** `(1,880 + 48) / 2,000 = 1,928 / 2,000 = 0.964`, with `48 / 60 = 80.0%` default recall.
- **Option C (Correct):** This quantifies the exact imbalanced-accuracy trap warned about in `Pre-Read.md` Section F and Exercise 5.
- **Option D (Incorrect):** Model B's accuracy (`0.964`) is numerically *lower* than Model A's (`0.970`), which is precisely why raw accuracy is misleading on `97/3` data.

</details>

---

### 30. Question

A team starts with `1,500` rows, holds out `test_size=0.2` in `X_test`, and then compares `cv=3` vs. `cv=10` on `X_train_full` for a single estimator.

How many *additional* total training row-fits does `cv=10` perform compared to `cv=3` across all folds of their respective runs?

- [ ] **A.** `8,400` more training row-fits (`10,800 - 2,400`)
- [ ] **B.** `9,600` more training row-fits (`12,000 - 2,400`)
- [ ] **C.** `7,200` more training row-fits (`10,800 - 3,600`)
- [ ] **D.** `0` — both perform `1,200` training row-fits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_train_full` has `0.80 × 1,500 = 1,200` rows.
  - Under `cv=3`: each of `3` runs trains on `(2/3) × 1,200 = 800` rows -> `3 × 800 = 2,400` total training row-fits.
  - Under `cv=10`: each of `10` runs trains on `(9/10) × 1,200 = 1,080` rows -> `10 × 1,080 = 10,800` total training row-fits.
  - Difference: `10,800 - 2,400 = 8,400`.
- **Option B (Incorrect):** `12,000` is `10 × 1,200`, forgetting that `1` fold (`120` rows) is held out in each run.
- **Option C (Incorrect):** `3,600` is `3 × 1,200`, forgetting that `1` fold (`400` rows) is held out in each `cv=3` run.
- **Option D (Incorrect):** `1,200` is the total validation row-evaluations across all folds, not training row-fits.

</details>

---

### 31. Question

Evaluating a `DummyClassifier` baseline with `cross_val_score(..., cv=5)` gives fold accuracies `[0.60, 0.61, 0.59, 0.60, 0.60]`. Evaluating a `LogisticRegression` model on the same `5` folds gives `[0.81, 0.79, 0.83, 0.80, 0.82]`.

By how many percentage points does `LogisticRegression` beat the `DummyClassifier` baseline on mean CV accuracy? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21`

#### Explanations:
1. Mean CV accuracy of `DummyClassifier`: `(0.60 + 0.61 + 0.59 + 0.60 + 0.60) / 5 = 3.00 / 5 = 0.60` (`60%`).
2. Mean CV accuracy of `LogisticRegression`: `(0.81 + 0.79 + 0.83 + 0.80 + 0.82) / 5 = 4.05 / 5 = 0.81` (`81%`).
3. Improvement margin: `81 - 60 = 21` percentage points.

</details>

---

### 32. Question

A subscription business evaluates `400` validation customers (`40` actual churners, `360` non-churners). Each False Positive (unnecessary discount) costs `$10`, and each False Negative (missed churner) costs `$150`.
- Baseline (always predict `0`, no churn): `0 FP`, `40 FN`
- Tuned Classifier: `30 FP`, `8 FN`

What are the total error cost of the Baseline, the total error cost of the Tuned Classifier, and the percentage cost reduction?

- [ ] **A.** Baseline `$6,000`, Tuned `$1,500`, `75%` cost reduction
- [ ] **B.** Baseline `$4,000`, Tuned `$1,500`, `62.5%` cost reduction
- [ ] **C.** Baseline `$6,000`, Tuned `$3,800`, `36.7%` cost reduction
- [ ] **D.** Baseline `$6,000`, Tuned `$1,200`, `80%` cost reduction

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Baseline cost: `(0 × $10) + (40 × $150) = $6,000`.
  - Tuned Classifier cost: `(30 × $10) + (8 × $150) = $300 + $1,200 = $1,500`.
  - Savings: `$6,000 - $1,500 = $4,500`, which is `$4,500 / $6,000 = 0.75` (`75%` reduction).
- **Option B (Incorrect):** `40 × $150 = $6,000`, not `$4,000`.
- **Option C (Incorrect):** `30 × $10 + 8 × $150 = $1,500`, not `$3,800`.
- **Option D (Incorrect):** `$1,200` omits the `$300` false-positive cost (`30 × $10`).

</details>

---

### 33. Question

An analyst starts with `2,500` rows and runs:

```python
X_train_full, X_test, y_train_full, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_train_full, y_train_full, test_size=0.2, random_state=42)
```

What are the exact row counts and overall dataset percentages for `(X_train, X_val, X_test)`?

- [ ] **A.** `X_train`: `1,400` (`56%`), `X_val`: `350` (`14%`), `X_test`: `750` (`30%`)
- [ ] **B.** `X_train`: `1,250` (`50%`), `X_val`: `500` (`20%`), `X_test`: `750` (`30%`)
- [ ] **C.** `X_train`: `1,500` (`60%`), `X_val`: `250` (`10%`), `X_test`: `750` (`30%`)
- [ ] **D.** `X_train`: `1,400` (`56%`), `X_val`: `500` (`20%`), `X_test`: `600` (`24%`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - First split (`test_size=0.3`): `X_test` gets `0.30 × 2,500 = 750` rows (`30%`); `X_train_full` gets `1,750` rows (`70%`).
  - Second split (`test_size=0.2` on `X_train_full`): `X_val` gets `0.20 × 1,750 = 350` rows (`14%` of `2,500`); `X_train` gets `1,750 - 350 = 1,400` rows (`56%` of `2,500`).
- **Option B (Incorrect):** `0.20 × 1,750 = 350`, not `500`.
- **Option C (Incorrect):** `0.80 × 1,750 = 1,400`, not `1,500`.
- **Option D (Incorrect):** `test_size=0.3` gives `750` rows in `X_test`, not `600`.

</details>

---

### 34. Question

A `DummyRegressor(strategy="mean")` is fitted on `y_train_reg = [50, 70, 90, 110]` and scored on `y_val_reg = [60, 80, 100, 120]`.

What exact R² score does `baseline_reg.score(X_val_reg, y_val_reg)` return? (Enter a decimal number, e.g., -0.20)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `-0.2`

#### Explanations:
1. Training mean predicted for all validation rows: `(50 + 70 + 90 + 110) / 4 = 80`.
2. Validation mean: `(60 + 80 + 100 + 120) / 4 = 90`.
3. `TSS = (60 - 90)² + (80 - 90)² + (100 - 90)² + (120 - 90)² = 900 + 100 + 100 + 900 = 2,000`.
4. `RSS = (60 - 80)² + (80 - 80)² + (100 - 80)² + (120 - 80)² = 400 + 0 + 400 + 1,600 = 2,400`.
5. `R² = 1 - (2,400 / 2,000) = 1 - 1.2 = -0.2` (or `-0.20`).

</details>

---

### 35. Question

A 3-class classifier is evaluated on `100` validation samples distributed as `50` Class A, `30` Class B, and `20` Class C. Its per-class F1 scores are `F1(A) = 0.90`, `F1(B) = 0.70`, and `F1(C) = 0.50`.

Which statements accurately calculate the weighted vs. unweighted F1 summaries? Select every correct statement.

- [ ] **A.** `f1_score(..., average="weighted")` equals `0.76`.
- [ ] **B.** The unweighted macro F1 average across the 3 classes equals `0.70`.
- [ ] **C.** Weighting by class support (`50`, `30`, `20`) raises the weighted F1 above the macro F1 because the largest class (`A`) has the highest F1 (`0.90`).
- [ ] **D.** `f1_score(..., average="weighted")` equals `0.70`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(50 × 0.90 + 30 × 0.70 + 20 × 0.50) / 100 = (45 + 21 + 10) / 100 = 76 / 100 = 0.76`.
- **Option B (Correct):** `(0.90 + 0.70 + 0.50) / 3 = 2.10 / 3 = 0.70`.
- **Option C (Correct):** Class A carries half the total support (`50/100`) and has `0.90` F1, pulling the support-weighted average (`0.76`) above the equal-weight macro average (`0.70`).
- **Option D (Incorrect):** `0.70` is the macro average, not the support-weighted average.

</details>

---

### 36. Question

Trace the exact outputs of notebook cells 9–16 from `ML Workflow & Problem Framing.ipynb` on `customers.csv` (`30` rows, `6` columns, after dropping `customer_id` and `churned` into `X` and setting `y = df['churned']`):

```python
res = train_test_split(X, y, test_size=0.2)
print(len(res), type(res).__name__)
print(res[0].shape, res[1].shape)
print(type(res[2]).__name__, res[2].shape, res[3].shape)
```

What exact three lines does this code print?

- [ ] **A.**
  ```rust
  4 list
  (24, 4) (6, 4)
  Series (24,) (6,)
  ```
- [ ] **B.**
  ```rust
  4 tuple
  (24, 6) (6, 6)
  DataFrame (24, 1) (6, 1)
  ```
- [ ] **C.**
  ```rust
  2 list
  (24, 4) (24,)
  Series (6, 4) (6,)
  ```
- [ ] **D.**
  ```rust
  4 list
  (24, 5) (6, 5)
  Series (24,) (6,)
  ```

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Directly observed in notebook cells 9–16: `train_test_split` returns a `list` of length `4`; `res[0]` (`X_train`) has shape `(24, 4)`; `res[1]` (`X_test`) has shape `(6, 4)`; `res[2]` (`y_train`) is a `Series` of shape `(24,)`; and `res[3]` (`y_test`) has shape `(6,)`.
- **Option B (Incorrect):** Outer type is `list` (not `tuple`), `X` has `4` columns (not `6`), and `y` is a 1D `Series`.
- **Option C (Incorrect):** Length is `4` (not `2`), and `res[1]` is `X_test` `(6, 4)`, not `y_train`.
- **Option D (Incorrect):** `X` has `4` columns after dropping both `customer_id` and `churned`.

</details>

---

### 37. Question

Trace the execution of cells 29–30 from `ML Workflow & Problem Framing.ipynb` on `customers.csv` (`30` rows: `15` `churned=1`, `15` `churned=0`):

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)
print(y_train.value_counts().to_dict())
print(y_test.value_counts().to_dict())
```

What exact counts are printed for `y_train` and `y_test`?

- [ ] **A.** `{1: 12, 0: 12}` and `{0: 3, 1: 3}` (3 of each class in `y_test`, 12 of each in `y_train`)
- [ ] **B.** `{1: 13, 0: 11}` and `{1: 2, 0: 4}`
- [ ] **C.** `{1: 15, 0: 9}` and `{1: 0, 0: 6}`
- [ ] **D.** `{1: 12, 0: 12}` and `{1: 15, 0: 15}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `test_size=0.2` and `stratify=y` on a 15/15 dataset, `y_train` (`24` rows) receives `12` of class `1` and `12` of class `0` (verified in cell 30), and `y_test` (`6` rows) receives `3` of class `1` and `3` of class `0` (verified in cell 26).
- **Option B (Incorrect):** `{1: 13, 0: 11}` occurred in cell 28 only when `stratify=y` was omitted.
- **Option C (Incorrect):** Stratification prevents putting `0` rows of class `1` in `y_test`.
- **Option D (Incorrect):** `y_test` has `6` rows total, not `30`.

</details>

---

### 38. Question

Trace the difference between the two feature-extraction lines shown in `Notes.md` and `ML Workflow & Problem Framing.ipynb` on `customers.csv` (`30` rows × `6` columns: `customer_id`, `age`, `monthly_spend`, `support_tickets`, `tenure_months`, `churned`):

```python
X_clean = df.drop(columns=['customer_id', 'churned'])
X_with_id = df.drop('churned', axis=1)
print(X_clean.shape, X_with_id.shape)
print('customer_id' in X_with_id.columns)
```

What does this snippet output?

- [ ] **A.** `(30, 4) (30, 5)` and `True`
- [ ] **B.** `(30, 4) (30, 4)` and `False`
- [ ] **C.** `(30, 5) (30, 5)` and `True`
- [ ] **D.** `(30, 4) (29, 5)` and `False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_clean` drops both `customer_id` and `churned` -> `(30, 4)`. `X_with_id` drops only `churned` -> `(30, 5)`, leaving `'customer_id'` inside `X_with_id.columns` (`True`).
- **Option B (Incorrect):** `df.drop('churned', axis=1)` removes only `'churned'`, not `'customer_id'`.
- **Option C (Incorrect):** `X_clean` drops 2 columns, so it has `4` columns, not `5`.
- **Option D (Incorrect):** `axis=1` drops a column, not a row, so row count stays `30`.

</details>

---

### 39. Question

Trace what happens when executing the following two-stage split on `30`-row `customers.csv`:

```python
X_train_full, X_test, y_train_full, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
X_train, X_val, y_train, y_val = train_test_split(
    X_train_full, y_train_full, test_size=0.25, random_state=42, stratify=y
)
```

What happens at the second `train_test_split` call?

- [ ] **A.** It raises `ValueError: Found input variables with inconsistent numbers of samples: [24, 30]`.
- [ ] **B.** It succeeds and produces `X_train` of shape `(18, 4)` and `X_val` of shape `(6, 4)`.
- [ ] **C.** It succeeds and produces `X_train` of shape `(24, 4)` and `X_val` of shape `(6, 4)`.
- [ ] **D.** It raises `KeyError: 'churned'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X_train_full` has `24` rows, while `stratify=y` passes the original `30`-row `y` Series instead of `y_train_full` (`24` rows). Scikit-Learn checks sample counts and raises `ValueError: Found input variables with inconsistent numbers of samples: [24, 30]`.
- **Option B (Incorrect):** `(18, 4)` and `(6, 4)` would only be produced if `stratify=y_train_full` were passed.
- **Option C (Incorrect):** `X_train` cannot have `24` rows after splitting `24` rows with `test_size=0.25`, and the call crashes anyway.
- **Option D (Incorrect):** No dictionary key lookup on `'churned'` occurs inside `train_test_split`.

</details>

---

### 40. Question

Trace the shapes produced by the following buggy unpacking line on `30`-row `X` (`(30, 4)`) and `y` (`(30,)`):

```python
X_train, y_train, X_test, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(X_train.shape, y_train.shape, X_test.shape, y_test.shape)
```

What exact shapes does `print(...)` output?

- [ ] **A.** `(24, 4) (6, 4) (24,) (6,)`
- [ ] **B.** `(24, 4) (24,) (6, 4) (6,)`
- [ ] **C.** `(6, 4) (24, 4) (6,) (24,)`
- [ ] **D.** `(24, 4) (24, 4) (6,) (6,)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `train_test_split` always returns `[X_train_actual, X_test_actual, y_train_actual, y_test_actual]` with shapes `[(24, 4), (6, 4), (24,), (6,)]`. Unpacking into `X_train, y_train, X_test, y_test` binds `y_train` to `(6, 4)` and `X_test` to `(24,)`.
- **Option B (Incorrect):** `(24, 4) (24,) (6, 4) (6,)` would only happen with the correct unpacking order `X_train, X_test, y_train, y_test`.
- **Option C (Incorrect):** Element `0` is always `24` training rows, not `6`.
- **Option D (Incorrect):** Element `1` is `(6, 4)`, not `(24, 4)`.

</details>

---

### 41. Question

Trace the exact output of this `DummyClassifier` snippet:

```python
y_train = pd.Series([0, 0, 0, 0, 0, 0, 1, 1, 1, 1])
y_val = pd.Series([0, 0, 1, 1, 1])

clf = DummyClassifier(strategy="most_frequent")
clf.fit(X_train_dummy, y_train)
preds = clf.predict(X_val_dummy)
print(list(preds))
print(clf.score(X_val_dummy, y_val))
```

What exact output is printed?

- [ ] **A.** `[0, 0, 0, 0, 0]` and `0.4`
- [ ] **B.** `[1, 1, 1, 1, 1]` and `0.6`
- [ ] **C.** `[0, 0, 0, 0, 0]` and `0.6`
- [ ] **D.** `[0, 0, 1, 1, 1]` and `1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `y_train`, `0` occurs `6` times vs. `4` times for `1`, so `clf` predicts `0` for all `5` samples in `X_val_dummy` (`[0, 0, 0, 0, 0]`). Against `y_val = [0, 0, 1, 1, 1]`, `2` out of `5` match, giving accuracy `2 / 5 = 0.4`.
- **Option B (Incorrect):** `1` is the minority class in `y_train` (even though it is the majority in `y_val`), and `DummyClassifier` fits only on `y_train`.
- **Option C (Incorrect):** `0.6` is `6 / 10` on `y_train`, not `.score(X_val_dummy, y_val)`.
- **Option D (Incorrect):** `DummyClassifier` cannot inspect `y_val` during `.predict()`.

</details>

---

### 42. Question

Trace this `DummyRegressor` and metric pipeline:

```python
y_train_reg = pd.Series([100.0, 150.0, 200.0, 250.0])
y_val_reg = pd.Series([125.0, 175.0, 225.0])

reg = DummyRegressor(strategy="mean")
reg.fit(X_train_reg, y_train_reg)
preds = reg.predict(X_val_reg)

print(list(preds))
print(round(mean_absolute_error(y_val_reg, preds), 2))
print(r2_score(y_val_reg, preds))
```

Which statements accurately report what gets printed? Select every correct statement.

- [ ] **A.** `list(preds)` prints `[175.0, 175.0, 175.0]`.
- [ ] **B.** `round(mean_absolute_error(y_val_reg, preds), 2)` prints `33.33`.
- [ ] **C.** `r2_score(y_val_reg, preds)` prints `0.0`.
- [ ] **D.** `r2_score(y_val_reg, preds)` prints `1.0` because `175.0` matches `y_val_reg.mean()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(100 + 150 + 200 + 250) / 4 = 175.0`, predicted for all `3` validation rows.
- **Option B (Correct):** Absolute errors are `|125 - 175| = 50`, `|175 - 175| = 0`, `|225 - 175| = 50`; `MAE = (50 + 0 + 50) / 3 = 100 / 3 ≈ 33.33`.
- **Option C (Correct):** Since `y_val_reg.mean()` is also `175.0`, `RSS == TSS`, so `R² = 1 - 1 = 0.0`.
- **Option D (Incorrect):** Predicting the mean always yields `R² = 0.0`, never `1.0` (unless `y_val_reg` has zero variance, which is false here).

</details>

---

### 43. Question

Trace the state and output of this `cross_val_score` snippet on a `40`-row dataset after an `80/20` split (`X_train_full` has `32` rows):

```python
model = LogisticRegression(max_iter=1000)
scores = cross_val_score(model, X_train_full, y_train_full, cv=4)
print(len(scores), type(scores).__name__, hasattr(model, "coef_"))
```

What exact values does this `print` statement output?

- [ ] **A.** `4 ndarray False`
- [ ] **B.** `4 list True`
- [ ] **C.** `32 ndarray True`
- [ ] **D.** `5 ndarray False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `cv=4` returns a NumPy `ndarray` of `4` fold scores. Because `cross_val_score` clones `model` internally for each fold without mutating the original `model` instance, `hasattr(model, "coef_")` remains `False` until `model.fit(...)` is explicitly called.
- **Option B (Incorrect):** `cross_val_score` returns a `numpy.ndarray` (not a `list`), and `model` remains unfitted (`False`).
- **Option C (Incorrect):** Length is `4` (`cv=4`), not `32`, and `model` is unfitted.
- **Option D (Incorrect):** `cv=4` produces `4` scores, not `5`.

</details>

---

### 44. Question

A student executes:

```python
X_train_full, X_test, y_train_full, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_train_full, y_train_full, test_size=0.25, random_state=42)

# Check total rows and uniqueness
total_rows = len(X_train) + len(X_val) + len(X_test)
overlap_train_val = len(set(X_train.index).intersection(set(X_val.index)))
overlap_val_test = len(set(X_val.index).intersection(set(X_test.index)))
```

If `X` initially has `500` rows with unique indices `0..499`:

What are the exact integer values of `(len(X_train), len(X_val), len(X_test), total_rows, overlap_train_val, overlap_val_test)`?

- [ ] **A.** `(300, 100, 100, 500, 0, 0)`
- [ ] **B.** `(300, 100, 100, 500, 25, 25)`
- [ ] **C.** `(375, 125, 100, 600, 0, 100)`
- [ ] **D.** `(320, 80, 100, 500, 0, 0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size=0.2` puts `100` rows in `X_test` and `400` in `X_train_full`. Next, `test_size=0.25` on `400` puts `100` rows in `X_val` and `300` in `X_train`. Because `train_test_split` partitions rows disjointly, `total_rows = 300 + 100 + 100 = 500` and all pairwise index intersections are `0`.
- **Option B (Incorrect):** `train_test_split` never places the same index in multiple splits.
- **Option C (Incorrect):** The second split operates on `400` rows (`X_train_full`), not `500`.
- **Option D (Incorrect):** `0.25 × 400 = 100`, not `80`.

</details>

---

### 45. Question

Trace this Pandas + Scikit-Learn snippet on a `200`-row DataFrame `df` having columns `['id', 'f1', 'f2', 'f3', 'f4', 'target']`:

```python
X = df.drop(columns=['id', 'target'])
y = df['target']
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.15, random_state=7)
print(X_tr.shape[0] * X_tr.shape[1], X_te.shape[0] * X_te.shape[1])
```

What two integers are printed?

- [ ] **A.** `680 120`
- [ ] **B.** `850 150`
- [ ] **C.** `170 30`
- [ ] **D.** `640 160`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X` has `6 - 2 = 4` columns. With `test_size=0.15` on `200` rows: `X_te` has `0.15 × 200 = 30` rows (`30 × 4 = 120` elements), and `X_tr` has `200 - 30 = 170` rows (`170 × 4 = 680` elements).
- **Option B (Incorrect):** `850` and `150` multiply by `5` columns (forgetting to drop `'id'`).
- **Option C (Incorrect):** `170` and `30` are row counts alone without multiplying by `4` columns.
- **Option D (Incorrect):** `640` and `160` correspond to `test_size=0.20`, not `0.15`.

</details>

---

### 46. Question

Trace the following metric calculation in Scikit-Learn:

```python
y_true = [0, 0, 0, 0, 1, 1, 2, 2]
y_pred = [0, 0, 0, 1, 1, 1, 2, 0]

print(accuracy_score(y_true, y_pred))
```

What exact float does `accuracy_score(y_true, y_pred)` print, and how many predictions out of `8` are wrong?

- [ ] **A.** `0.75`, with `2` wrong predictions (at indices `3` and `7`)
- [ ] **B.** `0.625`, with `3` wrong predictions
- [ ] **C.** `0.875`, with `1` wrong prediction
- [ ] **D.** `0.50`, with `4` wrong predictions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Comparing `y_true` and `y_pred` element-by-element at indices `0..7`:
  - Index `0`: `0 == 0` (correct)
  - Index `1`: `0 == 0` (correct)
  - Index `2`: `0 == 0` (correct)
  - Index `3`: `0 != 1` (wrong)
  - Index `4`: `1 == 1` (correct)
  - Index `5`: `1 == 1` (correct)
  - Index `6`: `2 == 2` (correct)
  - Index `7`: `2 != 0` (wrong)
  - Total correct: `6 / 8 = 0.75`, with `2` wrong predictions.
- **Option B (Incorrect):** Only 2 indices (`3` and `7`) differ, not 3.
- **Option C (Incorrect):** Index `3` and index `7` are both mismatches (`2` errors, not `1`).
- **Option D (Incorrect):** `6` out of `8` match (`0.75`), not `4` out of `8`.

</details>

---

### 47. Question

Trace what occurs when running the following code on the `6`-row `X_test, y_test` split (`3` class `1`, `3` class `0`) from `customers.csv`:

```python
model = LogisticRegression(max_iter=1000)
scores = cross_val_score(model, X_test, y_test, cv=5)
```

Which statement accurately describes the execution result?

- [ ] **A.** It raises a `ValueError` because stratified 5-fold CV requires at least `5` samples per class, whereas `y_test` only has `3` samples per class (and conceptually `cross_val_score` should run on `X_train_full`, never `X_test`).
- [ ] **B.** It returns an array of `5` floats where each fold validates on `1.2` rows.
- [ ] **C.** It silently drops `cv=5` down to `cv=3` and prints a warning.
- [ ] **D.** It returns `scores` of length `6`, one per row of `X_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For classification estimators, `cross_val_score(..., cv=5)` uses `StratifiedKFold(n_splits=5)` under the hood, raising `ValueError: n_splits=5 cannot be greater than the number of members in each class.` because `3 < 5`. Moreover, CV should always be run on `X_train_full` rather than the held-out test set.
- **Option B (Incorrect):** Fractional rows cannot exist, and Scikit-Learn raises `ValueError` before evaluating any fold.
- **Option C (Incorrect):** Scikit-Learn never silently changes `cv=5` to `cv=3`.
- **Option D (Incorrect):** Even with `cv=6` (leave-one-out), `StratifiedKFold` would fail for `n_splits > 3`.

</details>

---

### 48. Question

Trace the two-step workflow in this script:

```python
y_train_reg = pd.Series([20.0, 40.0, 60.0])
y_val_reg = pd.Series([30.0, 40.0, 60.0])

baseline = DummyRegressor(strategy="mean").fit(X_tr, y_train_reg)
y_pred = baseline.predict(X_val_reg)
mae = mean_absolute_error(y_val_reg, y_pred)
```

What is the exact numeric value of `mae`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
1. `DummyRegressor(strategy="mean")` computes the mean of `y_train_reg`: `(20 + 40 + 60) / 3 = 40.0`.
2. `y_pred` is `[40.0, 40.0, 40.0]`.
3. Absolute errors against `y_val_reg = [30.0, 40.0, 60.0]`:
   - `|30 - 40| = 10`
   - `|40 - 40| = 0`
   - `|60 - 40| = 20`
4. `mae = (10 + 0 + 20) / 3 = 30 / 3 = 10`.

</details>

---

### 49. Question

Trace the exact element counts across a 60/20/20 feature pipeline on a `500`-row DataFrame `df` containing `8` columns (`user_id`, `6` numeric features, and target `churned`):

```python
X = df.drop(columns=["user_id", "churned"])
y = df["churned"]

X_train_full, X_test, y_train_full, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
X_train, X_val, y_train, y_val = train_test_split(X_train_full, y_train_full, test_size=0.25, random_state=42)

total_cells = X_train.size + X_val.size + X_test.size
print(X_train.size, X_val.size, X_test.size, total_cells)
```

What four integers are printed?

- [ ] **A.** `1800 600 600 3000`
- [ ] **B.** `2100 700 700 3500`
- [ ] **C.** `300 100 100 500`
- [ ] **D.** `2400 600 600 3600`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `X` has `8 - 2 = 6` feature columns. A `60/20/20` split of `500` rows gives `300` rows in `X_train` (`300 × 6 = 1,800`), `100` rows in `X_val` (`100 × 6 = 600`), and `100` rows in `X_test` (`100 × 6 = 600`), summing to `3,000` cells (`500 × 6`).
- **Option B (Incorrect):** `3,500` corresponds to `7` columns (forgetting to drop `user_id`).
- **Option C (Incorrect):** `300, 100, 100, 500` are row counts (`len(...)`), whereas `.size` returns `rows × columns`.
- **Option D (Incorrect):** `2,400` corresponds to `X_train_full` (`400 × 6`), not `X_train` (`300 × 6`).

</details>

---

### 50. Question

Trace cells 21–24 from `ML Workflow & Problem Framing.ipynb` on the `30`-row `customers.csv` DataFrame:

```python
X_train_1, X_test_1, y_train_1, y_test_1 = train_test_split(X, y, test_size=0.2, random_state=99999999)
X_train_2, X_test_2, y_train_2, y_test_2 = train_test_split(X, y, test_size=0.2, random_state=99999999)

print(list(X_train_1.index[:5]))
print(X_train_1.index.equals(X_train_2.index))
print(len(X_train_1))
```

Which statements accurately match the outputs printed by this notebook trace? Select every correct statement.

- [ ] **A.** `list(X_train_1.index[:5])` prints `[25, 19, 18, 15, 11]`.
- [ ] **B.** `X_train_1.index.equals(X_train_2.index)` prints `True` because `random_state=99999999` freezes the split identically across runs.
- [ ] **C.** `len(X_train_1)` prints `24`.
- [ ] **D.** `X_train_1.index.equals(X_train_2.index)` prints `False` because `random_state=99999999` exceeds Scikit-Learn's seed range.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Directly observed in notebook cells 22–24: `Index([25, 19, 18, 15, 11, ...])`.
- **Option B (Correct):** Setting `random_state=99999999` guarantees identical index ordering on every execution.
- **Option C (Correct):** `80%` of `30` rows equals `24` training rows.
- **Option D (Incorrect):** `99999999` is a valid integer seed and produces identical splits across cells 22, 23, and 24.

</details>

---
