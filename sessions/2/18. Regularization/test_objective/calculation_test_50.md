### 1. Question

A Ridge regression model minimizes the loss `L_ridge(w) = MSE + α · ∑ wᵢ²`. During validation, the model achieves `MSE = 10.5` with `α = 2.0` and coefficient vector `w = [3, -1, 2]`.

What is the exact total Ridge loss `L_ridge(w)`? (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `38.5`

#### Explanations:
Step-by-step calculation:
1. Compute the sum of squared coefficients: `∑ wᵢ² = 3² + (-1)² + 2² = 9 + 1 + 4 = 14`.
2. Multiply by regularization strength `α = 2.0`: `2.0 × 14 = 28.0`.
3. Add `MSE = 10.5`: `L_ridge(w) = 10.5 + 28.0 = 38.5`.

</details>

---

### 2. Question

A Lasso regression model minimizes `L_lasso(w) = MSE + α · ∑ |wᵢ|`. Suppose `MSE = 7.2`, `α = 0.5`, and `w = [4, -6, 0, 2]`.

What is the exact total Lasso loss `L_lasso(w)`?

- [ ] **A.** `13.2`
- [ ] **B.** `35.2`
- [ ] **C.** `19.2`
- [ ] **D.** `7.2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `∑ |wᵢ| = |4| + |-6| + |0| + |2| = 12`. Penalty = `0.5 × 12 = 6.0`. Total loss = `7.2 + 6.0 = 13.2`.
- **Option B (Incorrect):** `35.2` uses `∑ wᵢ² = 16 + 36 + 0 + 4 = 56` (`7.2 + 0.5 × 56`), which is the Ridge L2 formula rather than Lasso L1.
- **Option C (Incorrect):** `19.2` forgets to multiply `12` by `α = 0.5` (`7.2 + 12`).
- **Option D (Incorrect):** `7.2` omits the L1 penalty completely (`α = 0`).

</details>

---

### 3. Question

An ElasticNet model applies the penalty `P(w) = α · [ l1_ratio · ∑ |wᵢ| + (1 - l1_ratio) · ∑ wᵢ² ]`. Given `α = 3.0`, `l1_ratio = 0.4`, and `w = [2, -3, 1]`,

What is the exact ElasticNet penalty `P(w)`? (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `32.4`

#### Explanations:
Step-by-step calculation:
1. Compute `∑ |wᵢ| = |2| + |-3| + |1| = 6`.
2. Compute `∑ wᵢ² = 2² + (-3)² + 1² = 4 + 9 + 1 = 14`.
3. Compute the weighted bracket: `0.4 × 6 + (1 - 0.4) × 14 = 2.4 + 0.6 × 14 = 2.4 + 8.4 = 10.8`.
4. Multiply by `α = 3.0`: `P(w) = 3.0 × 10.8 = 32.4`.

</details>

---

### 4. Question

Compute the full ElasticNet objective `L_en(w) = MSE + α · [ l1_ratio · ∑ |wᵢ| + (1 - l1_ratio) · ∑ wᵢ² ]` when `MSE = 6.5`, `α = 2.0`, `l1_ratio = 0.75`, and `w = [2, -2, 0]`.

What is the exact value of `L_en(w)`?

- [ ] **A.** `16.5`
- [ ] **B.** `10.0`
- [ ] **C.** `20.5`
- [ ] **D.** `14.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `∑ |wᵢ| = 2 + 2 + 0 = 4`, and `∑ wᵢ² = 4 + 4 + 0 = 8`. Bracket = `0.75 × 4 + 0.25 × 8 = 3.0 + 2.0 = 5.0`. Penalty = `2.0 × 5.0 = 10.0`. Total `L_en = 6.5 + 10.0 = 16.5`.
- **Option B (Incorrect):** `10.0` is only the penalty term without adding `MSE = 6.5`.
- **Option C (Incorrect):** `20.5` swaps `l1_ratio` and `(1 - l1_ratio)` (`0.25 × 4 + 0.75 × 8 = 7.0`, giving `6.5 + 14.0 = 20.5`).
- **Option D (Incorrect):** `14.5` uses `α = 1.0` instead of `2.0` (`6.5 + 8.0` or `6.5 + 8`).

</details>

---

### 5. Question

A regression test set contains `y_true = [5, 10, 15, 20]` and predictions `y_pred = [6, 9, 14, 21]`.

Using `R² = 1 - SSE / SST`, what is the exact test R² score?

- [ ] **A.** `0.968`
- [ ] **B.** `0.936`
- [ ] **C.** `0.984`
- [ ] **D.** `0.032`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Residuals `y_true - y_pred = [-1, 1, 1, -1]`, so `SSE = 1 + 1 + 1 + 1 = 4`. Mean of `y_true` is `12.5`, deviations are `[-7.5, -2.5, 2.5, 7.5]`, so `SST = 56.25 + 6.25 + 6.25 + 56.25 = 125`. Thus `R² = 1 - 4 / 125 = 1 - 0.032 = 0.968`.
- **Option B (Incorrect):** `0.936` doubles `SSE / SST` (`1 - 0.064`).
- **Option C (Incorrect):** `0.984` halves `SSE / SST` (`1 - 0.016`).
- **Option D (Incorrect):** `0.032` is `SSE / SST` rather than `1 - SSE / SST`.

</details>

---

### 6. Question

An excessively regularized model predicts `y_pred = [22, 20, 18]` on `y_true = [10, 20, 30]`.

What is the exact R² score (`1 - SSE / SST`) for these predictions?

- [ ] **A.** `-0.44`
- [ ] **B.** `+0.44`
- [ ] **C.** `-1.44`
- [ ] **D.** `0.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Errors `y_true - y_pred = [-12, 0, 12]`, so `SSE = 144 + 0 + 144 = 288`. Mean is `20`, deviations are `[-10, 0, 10]`, so `SST = 100 + 0 + 100 = 200`. Therefore `R² = 1 - 288 / 200 = 1 - 1.44 = -0.44`.
- **Option B (Incorrect):** `+0.44` drops the negative sign; because `SSE > SST`, R² must be negative.
- **Option C (Incorrect):** `-1.44` is `-SSE / SST` without adding `1`.
- **Option D (Incorrect):** `0.00` corresponds to `SSE = SST = 200`, not `288`.

</details>

---

### 7. Question

A Ridge model produces the coefficient array `w = [1, -2, 2, -4]`.

What is the exact L2 norm (`√(∑ wᵢ²)`) of this coefficient vector?

- [ ] **A.** `5`
- [ ] **B.** `25`
- [ ] **C.** `9`
- [ ] **D.** `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `∑ wᵢ² = 1² + (-2)² + 2² + (-4)² = 1 + 4 + 4 + 16 = 25`, so L2 norm = `√25 = 5`.
- **Option B (Incorrect):** `25` is the squared L2 norm `∑ wᵢ²`, before taking the square root.
- **Option C (Incorrect):** `9` is the L1 norm `|1| + |-2| + |2| + |-4|`.
- **Option D (Incorrect):** `3` is `√9` or signed sum `|1 - 2 + 2 - 4|`.

</details>

---

### 8. Question

A Lasso model outputs `w = [-0.5, 1.25, 0.0, -3.75, 2.5]`.

What is the exact L1 norm (`∑ |wᵢ|`) of `w`?

- [ ] **A.** `8.0`
- [ ] **B.** `-0.5`
- [ ] **C.** `22.25`
- [ ] **D.** `5.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `|-0.5| + |1.25| + |0.0| + |-3.75| + |2.5| = 0.5 + 1.25 + 0 + 3.75 + 2.5 = 8.0`.
- **Option B (Incorrect):** `-0.5` is the signed sum `-0.5 + 1.25 + 0 - 3.75 + 2.5`, not the L1 norm.
- **Option C (Incorrect):** `22.25` is `∑ wᵢ²` (`0.25 + 1.5625 + 0 + 14.0625 + 6.25`), not `∑ |wᵢ|`.
- **Option D (Incorrect):** `5.0` omits `-3.75` or mis-adds decimals.

</details>

---

### 9. Question

For a centered single-feature dataset with zero intercept, `∑ xᵢyᵢ = 45` and `∑ xᵢ² = 10`. Using the closed-form Ridge slope `w = (∑ xᵢyᵢ) / (∑ xᵢ² + α)`,

What is the exact Ridge slope `w` when `α = 5`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
Step-by-step calculation:
1. Substitute `∑ xᵢyᵢ = 45`, `∑ xᵢ² = 10`, and `α = 5` into `w = (∑ xᵢyᵢ) / (∑ xᵢ² + α)`.
2. `w = 45 / (10 + 5) = 45 / 15 = 3`.
   (Note: unregularized OLS at `α = 0` would give `45 / 10 = 4.5`.)

</details>

---

### 10. Question

Given 4 test observations `y_true = [50, 60, 70, 80]` and predictions `y_pred = [53, 57, 74, 76]`,

Which exact values represent `MAE`, `MSE`, and `RMSE` (rounded to 3 decimal places)?

- [ ] **A.** `MAE = 3.5`
- [ ] **B.** `MSE = 12.5`
- [ ] **C.** `RMSE = 3.536`
- [ ] **D.** `MSE = 50.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Absolute errors are `[3, 3, 4, 4]`, so `MAE = (3 + 3 + 4 + 4) / 4 = 14 / 4 = 3.5`.
- **Option B (Correct):** Squared errors are `[9, 9, 16, 16]`, so `MSE = (9 + 9 + 16 + 16) / 4 = 50 / 4 = 12.5`.
- **Option C (Correct):** `RMSE = √12.5 ≈ 3.5355 ≈ 3.536`.
- **Option D (Incorrect):** `50.0` is `SSE` (sum of squared errors), not `MSE` (`SSE / 4 = 12.5`).

</details>

---

### 11. Question

A polynomial regression model reports `Train R² = 0.984`, `Test R² = 0.819`, `Train RMSE = 1.85`, and `Test RMSE = 6.20`.

Which exact overfitting-gap metrics are computed correctly?

- [ ] **A.** The train-test R² drop (`Train R² - Test R²`) is `0.165`.
- [ ] **B.** The train-test RMSE gap (`Test RMSE - Train RMSE`) is `4.35`.
- [ ] **C.** Test RMSE is roughly `3.35x` larger than Train RMSE (`6.20 / 1.85`).
- [ ] **D.** The model shows zero overfitting because `Train R² > 0.98`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.984 - 0.819 = 0.165`.
- **Option B (Correct):** `6.20 - 1.85 = 4.35`.
- **Option C (Correct):** `6.20 / 1.85 ≈ 3.351x`.
- **Option D (Incorrect):** A `0.165` R² drop and `3.35x` RMSE inflation indicate clear overfitting.

</details>

---

### 12. Question

In `18. Regularization_Pre-Read.md`, increasing Ridge `alpha` from `0.01` to `100` improved Test R² from `0.917` to `0.956`. Unexplained variance ratio is `(1 - R²)`.

By approximately what percentage did unexplained variance `(1 - R²)` drop when increasing `alpha` from `0.01` to `100`?

- [ ] **A.** `47.0%`
- [ ] **B.** `3.9%`
- [ ] **C.** `53.0%`
- [ ] **D.** `95.6%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `alpha=0.01`, `1 - R² = 1 - 0.917 = 0.083`. At `alpha=100`, `1 - R² = 1 - 0.956 = 0.044`. Reduction = `(0.083 - 0.044) / 0.083 = 0.039 / 0.083 ≈ 46.99% ≈ 47.0%`.
- **Option B (Incorrect):** `0.039` (`3.9` percentage points) is the absolute gain in R², not the relative percentage drop in unexplained variance.
- **Option C (Incorrect):** `53.0%` (`0.044 / 0.083`) is the *remaining* fraction of unexplained variance, not the reduction.
- **Option D (Incorrect):** `95.6%` is simply `Test R² × 100%` at `alpha=100`.

</details>

---

### 13. Question

In `18. Regularization_Pre-Read.md`, `Lasso` on `housing_extended.csv` (`17` predictors) kept `15 / 17` nonzero features at `alpha = 0.1`, and `4 / 17` nonzero features at `alpha = 10`.

By how many features (and what percentage of the original `17` features) did active features decrease between `alpha = 0.1` and `alpha = 10`?

- [ ] **A.** `11` features eliminated (`64.7%` of the `17` original features)
- [ ] **B.** `13` features eliminated (`76.5%` of the `17` original features)
- [ ] **C.** `11` features eliminated (`23.5%` of the `17` original features)
- [ ] **D.** `4` features eliminated (`23.5%` of the `17` original features)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Active features fell from `15` to `4`, a drop of `15 - 4 = 11` features. As a percentage of `17`, `11 / 17 × 100% ≈ 64.71%`.
- **Option B (Incorrect):** `13` (`17 - 4`) is the total eliminated relative to `alpha = 0.01` (`17 / 17`), not relative to `alpha = 0.1` (`15 / 17`).
- **Option C (Incorrect):** `23.5%` (`4 / 17`) is the fraction remaining active at `alpha = 10`.
- **Option D (Incorrect):** `4` is the number of active features kept at `alpha = 10`, not the drop.

</details>

---

### 14. Question

For fixed `alpha = 2.0` and `w = [1, -2, 3]`, compute the ElasticNet penalty `P(w) = α · [ l1_ratio · ∑ |wᵢ| + (1 - l1_ratio) · ∑ wᵢ² ]` at two settings: `l1_ratio = 0.25` and `l1_ratio = 0.75`.

What are the exact penalties `P(w)` at `l1_ratio = 0.25` and `l1_ratio = 0.75`?

- [ ] **A.** `24.0` (at `0.25`) and `16.0` (at `0.75`)
- [ ] **B.** `16.0` (at `0.25`) and `24.0` (at `0.75`)
- [ ] **C.** `12.0` (at `0.25`) and `8.0` (at `0.75`)
- [ ] **D.** `20.0` (at `0.25`) and `20.0` (at `0.75`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `∑ |wᵢ| = 1 + 2 + 3 = 6`, `∑ wᵢ² = 1 + 4 + 9 = 14`. At `l1_ratio = 0.25`: `2.0 × (0.25 × 6 + 0.75 × 14) = 2.0 × (1.5 + 10.5) = 24.0`. At `l1_ratio = 0.75`: `2.0 × (0.75 × 6 + 0.25 × 14) = 2.0 × (4.5 + 3.5) = 16.0`.
- **Option B (Incorrect):** Reverses the two penalties (`0.25` weights the larger `L2 = 14` more heavily, so it yields the larger penalty `24.0`).
- **Option C (Incorrect):** `12.0` and `8.0` forget to multiply by `α = 2.0`.
- **Option D (Incorrect):** `20.0` corresponds to `l1_ratio = 0.5` (`2 × (3 + 7)`).

</details>

---

### 15. Question

An unstandardized regression model yields raw weights `w_raw = [0.04, 1.8, -0.25]` for three features whose training standard deviations are `σ = [400, 1.5, 8]`. Standardized coefficient magnitude is `|w_std| = |w_raw × σ|`.

Which statements accurately rank and quantify the standardized magnitudes?

- [ ] **A.** Feature 1 has standardized magnitude `16.0`.
- [ ] **B.** Feature 2 has standardized magnitude `2.7`.
- [ ] **C.** Feature 3 has standardized magnitude `2.0`.
- [ ] **D.** Feature 2 (`1.8`) has the largest standardized impact on the target.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `|0.04 × 400| = 16.0`.
- **Option B (Correct):** `|1.8 × 1.5| = 2.7`.
- **Option C (Correct):** `|-0.25 × 8| = 2.0`.
- **Option D (Incorrect):** Feature 2 has the largest *raw* weight (`1.8`), but Feature 1 has by far the largest *standardized* impact (`16.0` vs `2.7` and `2.0`).

</details>

---

### 16. Question

An engineer instantiates `RidgeCV(alphas=[0.01, 0.1, 1, 10, 100, 1000], cv=10)` and fits it on `(X_train, y_train)` (assuming standard k-fold CV evaluation plus final refit on full `X_train`).

How many total model fits are performed across the 10-fold cross-validation loop AND the final refit combined?

- [ ] **A.** `61`
- [ ] **B.** `60`
- [ ] **C.** `16`
- [ ] **D.** `11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `6` candidate alphas × `10` CV folds = `60` CV fits, plus `1` final refit on all of `(X_train, y_train)` using the winning `alpha_` = `61` total fits.
- **Option B (Incorrect):** `60` counts only the CV fold fits and omits the final refit.
- **Option C (Incorrect):** `16` adds `6 + 10` instead of multiplying.
- **Option D (Incorrect):** `11` uses `1` alpha across `10` folds + `1`.

</details>

---

### 17. Question

A `GridSearchCV` tunes `ElasticNet` over `alphas = [0.01, 0.1, 1.0, 10.0]` and `l1_ratios = [0.2, 0.4, 0.6, 0.8]` using `cv = 5` folds.

How many cross-validation fold fits are evaluated (excluding the final `refit=True` fit)?

- [ ] **A.** `80`
- [ ] **B.** `81`
- [ ] **C.** `16`
- [ ] **D.** `20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `4` alphas × `4` l1_ratios = `16` parameter combinations. Across `5` folds: `16 × 5 = 80` CV fold fits.
- **Option B (Incorrect):** `81` includes the final refit, which the question explicitly excluded.
- **Option C (Incorrect):** `16` is the number of hyperparameter pairs without multiplying by `5` folds.
- **Option D (Incorrect):** `20` multiplies `4 × 5` and omits one hyperparameter dimension.

</details>

---

### 18. Question

A feature engineering step applies `PolynomialFeatures(degree=2, include_bias=True)` to a DataFrame with `5` numeric predictors.

How many output columns does `PolynomialFeatures(degree=2, include_bias=True)` produce? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21`

#### Explanations:
Step-by-step calculation:
1. Bias term (`1`): `1` column (since `include_bias=True`)
2. Degree-1 linear terms: `5` columns
3. Degree-2 squared terms (`xᵢ²`): `5` columns
4. Degree-2 pairwise interaction terms (`xᵢxⱼ`): `C(5, 2) = (5 × 4) / 2 = 10` columns
5. Total output columns = `1 + 5 + 5 + 10 = 21` (also `C(5 + 2, 2) = C(7, 2) = 21`).

</details>

---

### 19. Question

If `PolynomialFeatures(degree=2, include_bias=False)` is applied to `6` numeric predictors instead of `5`,

How many engineered columns are generated?

- [ ] **A.** `27`
- [ ] **B.** `28`
- [ ] **C.** `21`
- [ ] **D.** `18`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `6` linear + `6` squared + `C(6, 2) = 15` interactions = `27` columns (or `C(6 + 2, 2) - 1 = 28 - 1 = 27`).
- **Option B (Incorrect):** `28` includes the constant bias column (`include_bias=True`).
- **Option C (Incorrect):** `21` omits the `6` squared terms (`6 + 15 = 21`).
- **Option D (Incorrect):** `18` computes `6 × 3` rather than quadratic combinations.

</details>

---

### 20. Question

A Ridge model evaluates `L_ridge(w) = SSE + α · ∑ wᵢ²`. On a training batch, `SSE = 25.0`, `∑ wᵢ² = 12.0`, and total `L_ridge(w) = 55.0`.

What exact regularization strength `α` was used?

- [ ] **A.** `2.5`
- [ ] **B.** `4.58`
- [ ] **C.** `3.0`
- [ ] **D.** `30.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Penalty contribution = `55.0 - 25.0 = 30.0`. Since `α · 12.0 = 30.0`, `α = 30.0 / 12.0 = 2.5`.
- **Option B (Incorrect):** `4.58` divides `55.0 / 12.0` without subtracting `SSE = 25.0`.
- **Option C (Incorrect):** `3.0` gives `25 + 3 × 12 = 61 ≠ 55`.
- **Option D (Incorrect):** `30.0` is the total penalty `α · ∑ wᵢ²`, not `α` itself.

</details>

---

### 21. Question

Three candidate weight vectors are evaluated on the same data with `α = 1.5`:
- Model A: `w = [2, 2]`, `MSE = 9.0`
- Model B: `w = [4, 0]`, `MSE = 8.5`
- Model C: `w = [1, 1]`, `MSE = 14.0`

Compare their Ridge losses (`MSE + α · ∑ wᵢ²`) and Lasso losses (`MSE + α · ∑ |wᵢ|`).

Which statements are mathematically true?

- [ ] **A.** Under Ridge (`α = 1.5`), Model C has the lowest loss (`17.0`), beating Model A (`21.0`) and Model B (`32.5`).
- [ ] **B.** Under Lasso (`α = 1.5`), Model B has the lowest loss (`14.5`), beating Model A (`15.0`) and Model C (`17.0`).
- [ ] **C.** Model B incurs the exact same penalty (`6.0`) under Lasso as Model A (`6.0`), yet double Model A's penalty under Ridge (`24.0` vs `12.0`).
- [ ] **D.** Under Ridge (`α = 1.5`), Model B beats Model A because `4² + 0² < 2² + 2²`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Ridge losses: A = `9.0 + 1.5(4 + 4) = 21.0`; B = `8.5 + 1.5(16 + 0) = 32.5`; C = `14.0 + 1.5(1 + 1) = 17.0`. C wins Ridge!
- **Option B (Correct):** Lasso losses: A = `9.0 + 1.5(2 + 2) = 15.0`; B = `8.5 + 1.5(4 + 0) = 14.5`; C = `14.0 + 1.5(1 + 1) = 17.0`. B wins Lasso!
- **Option C (Correct):** Lasso penalty: A = `1.5 × 4 = 6.0`, B = `1.5 × 4 = 6.0`. Ridge penalty: A = `1.5 × 8 = 12.0`, B = `1.5 × 16 = 24.0`.
- **Option D (Incorrect):** `4² + 0² = 16 > 2² + 2² = 8`, so Ridge penalizes concentrated weights (`[4, 0]`) twice as heavily as split weights (`[2, 2]`).

</details>

---

### 22. Question

Compare two candidate models under ElasticNet (`Loss = MSE + α · [ l1_ratio · ∑ |wᵢ| + (1 - l1_ratio) · ∑ wᵢ² ]`) with `α = 4.0`, `l1_ratio = 0.5`, and identical `MSE = 10.0`:
- Candidate A: `w = [3, 3]`
- Candidate B: `w = [6, 0]`

What are the exact ElasticNet losses for Candidate A and Candidate B, and by how much does Candidate A beat Candidate B?

- [ ] **A.** Candidate A = `58.0`, Candidate B = `94.0` (A is lower by `36.0`)
- [ ] **B.** Candidate A = `94.0`, Candidate B = `58.0` (B is lower by `36.0`)
- [ ] **C.** Both tie at `58.0`
- [ ] **D.** Candidate A = `34.0`, Candidate B = `34.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both have `∑ |wᵢ| = 6`. For A: `∑ wᵢ² = 9 + 9 = 18`, so `L_A = 10 + 4 × (0.5 × 6 + 0.5 × 18) = 10 + 4 × 12 = 58.0`. For B: `∑ wᵢ² = 36 + 0 = 36`, so `L_B = 10 + 4 × (0.5 × 6 + 0.5 × 36) = 10 + 4 × 21 = 94.0`. Difference = `94.0 - 58.0 = 36.0`. (Notice the L2 component causes ElasticNet to prefer grouping correlated weights `[3, 3]` over `[6, 0]`.)
- **Option B (Incorrect):** Reverses A and B.
- **Option C (Incorrect):** Only pure Lasso (`l1_ratio=1.0`) ties when MSE and `∑ |wᵢ|` are equal.
- **Option D (Incorrect):** `34.0` is the pure Lasso loss (`10 + 4 × 6`).

</details>

---

### 23. Question

For a centered 1D dataset (`∑ xᵢ² = 20`, `∑ xᵢyᵢ = 100`), the Ridge slope is `w(α) = (∑ xᵢyᵢ) / (∑ xᵢ² + α)`.

What value of `α` shrinks the OLS slope (`w(0) = 5.0`) by exactly `60%` (down to `2.0`)?

- [ ] **A.** `30`
- [ ] **B.** `20`
- [ ] **C.** `50`
- [ ] **D.** `12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `α = 0`, `w(0) = 100 / 20 = 5.0`. A `60%` reduction leaves `40%` of `5.0`, which is `2.0`. Solving `100 / (20 + α) = 2.0` gives `20 + α = 50`, so `α = 30`.
- **Option B (Incorrect):** `α = 20` gives `100 / (20 + 20) = 2.5` (a `50%` shrinkage).
- **Option C (Incorrect):** `α = 50` gives `100 / 70 ≈ 1.43`.
- **Option D (Incorrect):** `α = 12` gives `100 / 32 = 3.125`.

</details>

---

### 24. Question

On a validation set `y_true = [2, 4, 6, 8]`, Model 1 predicts `y_pred_1 = [3, 4, 5, 8]` and Model 2 predicts `y_pred_2 = [4, 4, 6, 6]`.

What are the exact R² scores (`1 - SSE / SST`) of Model 1 and Model 2?

- [ ] **A.** Model 1: `0.90`, Model 2: `0.60`
- [ ] **B.** Model 1: `0.60`, Model 2: `0.90`
- [ ] **C.** Model 1: `0.95`, Model 2: `0.80`
- [ ] **D.** Model 1: `0.10`, Model 2: `0.40`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean of `y_true` = `5`, so `SST = (-3)² + (-1)² + 1² + 3² = 9 + 1 + 1 + 9 = 20`. For Model 1: errors `[-1, 0, 1, 0]`, `SSE_1 = 2`, `R²_1 = 1 - 2/20 = 0.90`. For Model 2: errors `[-2, 0, 0, 2]`, `SSE_2 = 8`, `R²_2 = 1 - 8/20 = 0.60`.
- **Option B (Incorrect):** Swaps Model 1 and Model 2.
- **Option C (Incorrect):** Divides by `40` instead of `SST = 20`.
- **Option D (Incorrect):** Reports `SSE / SST` instead of `1 - SSE / SST`.

</details>

---

### 25. Question

In an unstandardized housing model, `sqft` has standard deviation `σ₁ = 300` with raw slope `w₁ = 0.05`, while `num_rooms` has standard deviation `σ₂ = 1.2` with raw slope `w₂ = 2.5`.

What is the ratio of `sqft`'s standardized coefficient magnitude (`|w₁ · σ₁|`) to `num_rooms`'s standardized coefficient magnitude (`|w₂ · σ₂|`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Step-by-step calculation:
1. Standardized magnitude of `sqft`: `|0.05 × 300| = 15.0`.
2. Standardized magnitude of `num_rooms`: `|2.5 × 1.2| = 3.0`.
3. Ratio = `15.0 / 3.0 = 5`.
   (Even though `w₂ = 2.5` looks `50x` larger than `w₁ = 0.05` in raw units, `sqft` actually drives `5x` more price variation per 1-standard-deviation move!)

</details>

---

### 26. Question

An analyst compares train and test metrics across three Ridge models on a 50-feature dataset:

```rust
Model               | Train R² | Test R² | Train RMSE | Test RMSE
Ridge(alpha=0.01)   | 0.994    | 0.780   | 0.95       | 5.75
Ridge(alpha=10.0)   | 0.952    | 0.918   | 2.68       | 3.51
Ridge(alpha=5000.0) | 0.580    | 0.562   | 7.92       | 8.10
```

Which quantitative conclusions accurately characterize these three models?

- [ ] **A.** `Ridge(alpha=0.01)` has the largest R² overfitting gap (`0.214`) and RMSE gap (`4.80`).
- [ ] **B.** `Ridge(alpha=10.0)` shrinks the R² gap from `0.214` down to `0.034` and cuts Test RMSE by `2.24` (`39.0%` reduction).
- [ ] **C.** `Ridge(alpha=5000.0)` has the smallest RMSE gap (`0.18`), yet its Test RMSE (`8.10`) is more than `2.3x` worse than `Ridge(alpha=10.0)` (`3.51`) due to underfitting.
- [ ] **D.** `Ridge(alpha=5000.0)` is optimal because `8.10 - 7.92 = 0.18` is the smallest gap.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.994 - 0.780 = 0.214` and `5.75 - 0.95 = 4.80`.
- **Option B (Correct):** At `alpha=10.0`, `0.952 - 0.918 = 0.034`, and Test RMSE falls by `5.75 - 3.51 = 2.24` (`2.24 / 5.75 ≈ 38.96% ≈ 39.0%`).
- **Option C (Correct):** `8.10 - 7.92 = 0.18`, and `8.10 / 3.51 ≈ 2.31x`.
- **Option D (Incorrect):** A tiny train-test gap at high error (`RMSE ≈ 8.0`, `R² ≈ 0.57`) reflects severe underfitting, not optimality.

</details>

---

### 27. Question

Look at the `Lasso` alpha sweep from `18. Regularization_Pre-Read.md` (`housing_extended.csv`, `17` predictors):

```rust
alpha | Test R² | Nonzero coefficients
0.01  | 0.920   | 17 / 17
0.1   | 0.935   | 15 / 17
1     | 0.957   | 9 / 17
5     | 0.958   | 5 / 17
10    | 0.949   | 4 / 17
```

Which step-by-step differences across consecutive rows are exact?

- [ ] **A.** Moving from `alpha=0.1` to `alpha=1` eliminates the single largest batch of features (`6` features dropped) while boosting Test R² by `+0.022`.
- [ ] **B.** Moving from `alpha=1` to `alpha=5` drops `4` more features and edges Test R² up by `+0.001` to its peak (`0.958`).
- [ ] **C.** Moving from `alpha=5` to `alpha=10` drops `1` additional feature and lowers Test R² by `-0.009`.
- [ ] **D.** Moving from `alpha=0.01` to `alpha=0.1` drops `4` features and lowers Test R² by `-0.015`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `15 - 9 = 6` features dropped (`6 > 2, 4, 1`), and `0.957 - 0.935 = +0.022`.
- **Option B (Correct):** `9 - 5 = 4` features dropped, and `0.958 - 0.957 = +0.001`.
- **Option C (Correct):** `5 - 4 = 1` feature dropped, and `0.949 - 0.958 = -0.009`.
- **Option D (Incorrect):** From `0.01` to `0.1`, `17 - 15 = 2` features dropped (not `4`), and Test R² *rose* by `+0.015` (`0.935 - 0.920`).

</details>

---

### 28. Question

In `regularisation.ipynb`, compare the `age_years` coefficients printed across all 10 random seeds (`1..10`):
- Cell 16 (`LinearRegression`): `[-0.047, -0.255, 0.093, -0.309, -0.597, -0.046, -0.367, -0.191, -0.381, -0.278]`
- Cell 24 (`Ridge(alpha=100)`): `[-0.027, -0.027, 0.042, -0.066, -0.084, 0.026, -0.059, -0.043, -0.043, -0.022]`

What is the exact `max - min` range (span) for `age_years` under OLS vs `Ridge(alpha=100)`, and by approximately what factor did Ridge reduce it?

- [ ] **A.** OLS span = `0.690`, Ridge span = `0.126` (~`5.48x` reduction)
- [ ] **B.** OLS span = `0.504`, Ridge span = `0.042` (~`12.0x` reduction)
- [ ] **C.** OLS span = `0.690`, Ridge span = `0.084` (~`8.21x` reduction)
- [ ] **D.** OLS span = `0.126`, Ridge span = `0.690` (~`5.48x` expansion)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For OLS: `max = +0.093` (seed 3), `min = -0.597` (seed 5), so span = `0.093 - (-0.597) = 0.690`. For Ridge: `max = +0.042` (seed 3), `min = -0.084` (seed 5), so span = `0.042 - (-0.084) = 0.126`. Ratio = `0.690 / 0.126 ≈ 5.48x`.
- **Option B (Incorrect):** `0.504` mistakenly takes `0.597 - 0.093` instead of `0.093 - (-0.597)`.
- **Option C (Incorrect):** `0.084` ignores the positive max `+0.042`.
- **Option D (Incorrect):** Reverses OLS and Ridge spans.

</details>

---

### 29. Question

Inspect the learned coefficient vectors from `regularisation.ipynb` Cell 15 (`LinearRegression`) and Cell 22 (`Ridge(alpha=1000)`):
- OLS: `w_ols = [0.048707, 2.325408, -0.309634, 0.529446]`
- Ridge: `w_ridge = [0.053529, 0.004022, -0.008054, 0.000960]`

Which approximate L1 (`∑ |wᵢ|`) and L2 (`√(∑ wᵢ²)`) norms match these two vectors?

- [ ] **A.** OLS: `L2 ≈ 2.405`, `L1 ≈ 3.213`; Ridge: `L2 ≈ 0.054`, `L1 ≈ 0.067`
- [ ] **B.** OLS: `L2 ≈ 3.213`, `L1 ≈ 2.405`; Ridge: `L2 ≈ 0.067`, `L1 ≈ 0.054`
- [ ] **C.** OLS: `L2 ≈ 5.786`, `L1 ≈ 2.594`; Ridge: `L2 ≈ 0.003`, `L1 ≈ 0.050`
- [ ] **D.** OLS: `L2 ≈ 2.405`, `L1 ≈ 2.594`; Ridge: `L2 ≈ 0.054`, `L1 ≈ 0.050`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - OLS L1: `0.048707 + 2.325408 + 0.309634 + 0.529446 = 3.213195 ≈ 3.213`.
  - OLS L2: `√(0.048707² + 2.325408² + (-0.309634)² + 0.529446²) = √5.7861 ≈ 2.4054 ≈ 2.405`.
  - Ridge L1: `0.053529 + 0.004022 + 0.008054 + 0.000960 = 0.066565 ≈ 0.067`.
  - Ridge L2: `√(0.053529² + 0.004022² + (-0.008054)² + 0.000960²) = √0.002947 ≈ 0.0543 ≈ 0.054`.
- **Option B (Incorrect):** Swaps L1 and L2 norms (note L1 norm `∑ |wᵢ|` is always `≥` L2 norm `√(∑ wᵢ²)`!).
- **Option C (Incorrect):** `5.786` is squared L2 norm `∑ wᵢ²`, and `2.594` forgets absolute value on `-0.309634`.
- **Option D (Incorrect):** Uses signed sums instead of `|wᵢ|` for L1.

</details>

---

### 30. Question

A benchmark script fits four models sequentially on `(X_train, y_train)` with `refit=True`:
1. Plain `LinearRegression()` (`1` fit)
2. `RidgeCV(alphas=[...], cv=5)` with `12` candidate alphas
3. `LassoCV(alphas=[...], cv=5)` with `15` candidate alphas
4. `GridSearchCV(ElasticNet(), param_grid, cv=5, refit=True)` with `5` alphas × `4` l1_ratios

Counting every fold fit plus every final refit across all four estimators, how many total model fits occur? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `239`

#### Explanations:
Step-by-step calculation:
1. Plain `LinearRegression`: `1` fit.
2. `RidgeCV`: `12 × 5 = 60` CV fits + `1` final refit = `61` fits.
3. `LassoCV`: `15 × 5 = 75` CV fits + `1` final refit = `76` fits.
4. `GridSearchCV(ElasticNet)`: `(5 × 4) × 5 = 100` CV fits + `1` final refit = `101` fits.
5. Grand total = `1 + 61 + 76 + 101 = 239` fits.

</details>

---

### 31. Question

Given `w = [2, -4, 4]` and a Lasso regularization strength `α_lasso = 3.0`,

What Ridge regularization strength `α_ridge` produces the exact same penalty value (`α_ridge · ∑ wᵢ² = α_lasso · ∑ |wᵢ|`) for this weight vector?

- [ ] **A.** `0.8333` (`5 / 6`)
- [ ] **B.** `1.2000` (`6 / 5`)
- [ ] **C.** `3.0000`
- [ ] **D.** `0.3000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `∑ |wᵢ| = |2| + |-4| + |4| = 10`, so Lasso penalty = `3.0 × 10 = 30`. `∑ wᵢ² = 2² + (-4)² + 4² = 4 + 16 + 16 = 36`. Setting `α_ridge × 36 = 30` yields `α_ridge = 30 / 36 = 5 / 6 ≈ 0.8333`.
- **Option B (Incorrect):** `6 / 5 = 1.2` inverts the fraction (`36 / 30`).
- **Option C (Incorrect):** `3.0` gives `3.0 × 36 = 108 ≠ 30`.
- **Option D (Incorrect):** `0.3` gives `0.3 × 36 = 10.8 ≠ 30`.

</details>

---

### 32. Question

A pipeline transforms `4` original predictors with `PolynomialFeatures(degree=2, include_bias=False)`, scales them with `StandardScaler()`, and tunes `Ridge` (`fit_intercept=True`) using `4`-fold CV over `5` candidate `alpha` values (`refit=True` disabled: `refit=False`).

Across all CV fold fits, how many total individual Ridge parameters (slopes + intercept) are estimated altogether?

- [ ] **A.** `300`
- [ ] **B.** `280`
- [ ] **C.** `100`
- [ ] **D.** `315`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `PolynomialFeatures(degree=2, include_bias=False)` on `4` features creates `4 + 4 + C(4, 2) = 14` features. Each `Ridge` model fits `14` slopes + `1` intercept = `15` parameters. Across `4 × 5 = 20` CV fits (`refit=False`), `20 × 15 = 300` parameters are estimated.
- **Option B (Incorrect):** `280` counts only the `14` slopes (`20 × 14`) and omits the intercept per fit.
- **Option C (Incorrect):** `100` uses `4 + 1 = 5` parameters instead of `15`.
- **Option D (Incorrect):** `315` includes a final refit (`21 × 15`), whereas `refit=False` was specified.

</details>

---

### 33. Question

On a test set of `n_test = 25` houses, total sum of squares `SST = 1000`. A `Lasso` model achieves `Test R² = 0.91`.

What are the exact `SSE`, `MSE`, and `RMSE` (rounded to 3 decimal places) on this test set?

- [ ] **A.** `SSE = 90`, `MSE = 3.6`, `RMSE = 1.897`
- [ ] **B.** `SSE = 910`, `MSE = 36.4`, `RMSE = 6.033`
- [ ] **C.** `SSE = 90`, `MSE = 90.0`, `RMSE = 9.487`
- [ ] **D.** `SSE = 9`, `MSE = 0.36`, `RMSE = 0.600`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** From `R² = 1 - SSE / SST`, `SSE = (1 - 0.91) × 1000 = 0.09 × 1000 = 90`. Then `MSE = 90 / 25 = 3.6`, and `RMSE = √3.6 ≈ 1.897`.
- **Option B (Incorrect):** `910` is `R² × SST` (`SSR` explained sum of squares), not `SSE`.
- **Option C (Incorrect):** Forgets to divide `SSE = 90` by `n_test = 25` before computing MSE and RMSE.
- **Option D (Incorrect):** Misplaces the decimal (`0.009` instead of `0.09`).

</details>

---

### 34. Question

Consider the 1D Lasso objective `L(w) = 0.5 · (w - 5)² + α · |w|`. Evaluate `L(w)` at the optimal soft-thresholded solution `w* = max(0, 5 - α)` when `α = 3.5` vs `α = 5.5`.

Which statements give the exact `w*` and `L(w*)` values?

- [ ] **A.** At `α = 3.5`, `w* = 1.5` and `L(1.5) = 11.375`.
- [ ] **B.** At `α = 5.5`, `w* = 0.0` and `L(0.0) = 12.500`.
- [ ] **C.** At `α = 3.5`, `L(0.0) = 12.500`, which is higher than `L(1.5) = 11.375`, confirming `w* = 1.5` is strictly optimal over `0`.
- [ ] **D.** At `α = 5.5`, `w* = -0.5` because `5 - 5.5 = -0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `w* = 5 - 3.5 = 1.5`. `L(1.5) = 0.5 × (1.5 - 5)² + 3.5 × 1.5 = 0.5 × 12.25 + 5.25 = 6.125 + 5.25 = 11.375`.
- **Option B (Correct):** Since `5 - 5.5 < 0`, Lasso clips `w*` to `0.0` (automatic zeroing!). `L(0) = 0.5 × (-5)² + 0 = 12.5`.
- **Option C (Correct):** Comparing `L(0) = 12.5` vs `L(1.5) = 11.375` confirms `1.5` minimizes `L` at `α = 3.5`.
- **Option D (Incorrect):** Soft-thresholding clips to `0`, never flipping a positive signal negative (`L(-0.5) = 0.5×30.25 + 2.75 = 17.875 > 12.5`).

</details>

---

### 35. Question

Suppose an ElasticNet grid search checks `alphas = [0.1, 1.0, 10.0]` and `l1_ratios = [0.1, 0.5, 0.9]` on weight vector `w = [2, -2, 1]`.

Which `(alpha, l1_ratio)` pair produces an ElasticNet penalty `α · [ l1_ratio · ∑ |wᵢ| + (1 - l1_ratio) · ∑ wᵢ² ]` equal to exactly `7.0`?

- [ ] **A.** `(alpha = 1.0, l1_ratio = 0.5)`
- [ ] **B.** `(alpha = 1.0, l1_ratio = 0.9)`
- [ ] **C.** `(alpha = 10.0, l1_ratio = 0.5)`
- [ ] **D.** `(alpha = 0.1, l1_ratio = 0.1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `∑ |wᵢ| = 2 + 2 + 1 = 5`, `∑ wᵢ² = 4 + 4 + 1 = 9`. At `alpha=1.0, l1_ratio=0.5`: `1.0 × (0.5 × 5 + 0.5 × 9) = 2.5 + 4.5 = 7.0`.
- **Option B (Incorrect):** `1.0 × (0.9 × 5 + 0.1 × 9) = 4.5 + 0.9 = 5.4`.
- **Option C (Incorrect):** `10.0 × 7.0 = 70.0`.
- **Option D (Incorrect):** `0.1 × (0.1 × 5 + 0.9 × 9) = 0.1 × 8.6 = 0.86`.

</details>

---

### 36. Question

Trace the prediction of the baseline `LinearRegression()` from `regularisation.ipynb` Cell 15 (`coef_ = [0.048707, 2.325408, -0.309634, 0.529446]`) on Row 0 from Cell 5 (`sqft=800, num_rooms=3, age_years=15, distance_center_km=12`), assuming `intercept_ = -2.0`.

```python
import numpy as np
coef = np.array([0.048707, 2.325408, -0.309634, 0.529446])
x0 = np.array([800, 3, 15, 12])
y_hat = -2.0 + np.dot(coef, x0)
print(round(y_hat, 4))
```

What exact value does `print(round(y_hat, 4))` output?

- [ ] **A.** `45.6507`
- [ ] **B.** `47.6507`
- [ ] **C.** `43.6507`
- [ ] **D.** `38.9656`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.048707×800 = 38.9656`; `2.325408×3 = 6.976224`; `-0.309634×15 = -4.64451`; `0.529446×12 = 6.353352`. Dot product = `38.9656 + 6.976224 - 4.64451 + 6.353352 = 47.650666`. Adding `intercept_ = -2.0` gives `45.650666`, which rounds to `45.6507`.
- **Option B (Incorrect):** `47.6507` omits `intercept_ = -2.0`.
- **Option C (Incorrect):** `43.6507` subtracts `4.0` instead of `2.0`.
- **Option D (Incorrect):** `38.9656` includes only the `sqft` term.

</details>

---

### 37. Question

Now trace `Ridge(alpha=1000)` from `regularisation.ipynb` Cell 22 (`coef_ = [0.053529, 0.004022, -0.008054, 0.000960]`) on Row 4 from Cell 5 (`sqft=2500, num_rooms=7, age_years=3, distance_center_km=2`), assuming `intercept_ = 0.5`.

```python
coef_ridge = np.array([0.053529, 0.004022, -0.008054, 0.000960])
x4 = np.array([2500, 7, 3, 2])
print(round(0.5 + np.dot(coef_ridge, x4), 4))
```

What exact output does this code print?

- [ ] **A.** `134.3284`
- [ ] **B.** `133.8284`
- [ ] **C.** `130.0000`
- [ ] **D.** `134.3767`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.053529×2500 = 133.8225`; `0.004022×7 = 0.028154`; `-0.008054×3 = -0.024162`; `0.000960×2 = 0.00192`. Sum = `133.828412`. Adding `0.5` gives `134.328412`, rounded to `134.3284`.
- **Option B (Incorrect):** `133.8284` forgets the `+ 0.5` intercept.
- **Option C (Incorrect):** `130.0000` is the actual `price_lakhs` of Row 4, not the Ridge prediction.
- **Option D (Incorrect):** `134.3767` flips `-0.008054` to `+0.008054`.

</details>

---

### 38. Question

Trace `Lasso(alpha=6)` from `regularisation.ipynb` Cell 28 (`coef_ = [0.053594, 0.0, -0.0, 0.0]`) on Row 2 (`sqft=1500, num_rooms=5, age_years=8, distance_center_km=7, price_lakhs=78`), assuming `intercept_ = -1.2`.

```python
y_pred = -1.2 + 0.053594 * 1500 + 0.0 * 5 + (-0.0) * 8 + 0.0 * 7
residual = 78 - y_pred
print(round(y_pred, 3), round(residual, 3))
```

What exact pair of numbers is printed?

- [ ] **A.** `79.191 -1.191`
- [ ] **B.** `79.191 1.191`
- [ ] **C.** `80.391 -2.391`
- [ ] **D.** `76.809 1.191`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.053594 × 1500 = 80.391`. Subtracting `1.2` gives `y_pred = 79.191`. Residual `78 - 79.191 = -1.191`.
- **Option B (Incorrect):** Reverses residual sign (`y_pred - y_true` instead of `y_true - y_pred`).
- **Option C (Incorrect):** `80.391` omits `intercept_ = -1.2`.
- **Option D (Incorrect):** Subtracts `3.582` instead of `1.2`.

</details>

---

### 39. Question

Trace the pre-read's nonzero counting expression on the following coefficient array:

```python
import numpy as np
coef = np.array([1.2, -0.0, 4e-7, -2.5, 0.0, 0.85, -1e-8])
nonzero = np.sum(np.abs(coef) > 1e-6)
print(nonzero)
```

What integer does `print(nonzero)` output? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
Step-by-step trace:
1. `np.abs(coef)` evaluates to `[1.2, 0.0, 4e-7, 2.5, 0.0, 0.85, 1e-8]`.
2. Comparing each element `> 1e-6` (`0.000001`):
   - `1.2 > 1e-6` -> `True`
   - `0.0 > 1e-6` -> `False`
   - `4e-7 > 1e-6` -> `False` (`0.0000004 < 0.000001`)
   - `2.5 > 1e-6` -> `True`
   - `0.0 > 1e-6` -> `False`
   - `0.85 > 1e-6` -> `True`
   - `1e-8 > 1e-6` -> `False`
3. `np.sum([True, False, False, True, False, True, False]) = 3`.

</details>

---

### 40. Question

Trace the row counts in a notebook resampling experiment modeled on Cell 16 & Cell 24 of `regularisation.ipynb`:

```python
# df has 100 rows
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
for seed in range(1, 11):
    sample = X_train.sample(frac=0.8, random_state=seed)
    y_sample = y_train.loc[sample.index]
```

What are the exact row counts of `X_train`, `X_test`, `sample`, and total subsample fits executed by the loop?

- [ ] **A.** `X_train`: `75` rows, `X_test`: `25` rows, `sample`: `60` rows, total loop fits: `10`
- [ ] **B.** `X_train`: `80` rows, `X_test`: `20` rows, `sample`: `64` rows, total loop fits: `10`
- [ ] **C.** `X_train`: `75` rows, `X_test`: `25` rows, `sample`: `60` rows, total loop fits: `11`
- [ ] **D.** `X_train`: `25` rows, `X_test`: `75` rows, `sample`: `20` rows, total loop fits: `9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size=0.25` on `100` rows gives `25` test rows and `75` train rows. `sample(frac=0.8)` takes `0.8 × 75 = 60` rows. `range(1, 11)` iterates `1..10` (`10` fits).
- **Option B (Incorrect):** Uses `test_size=0.20` (`80`/`20`) instead of `0.25`.
- **Option C (Incorrect):** `range(1, 11)` stops at `10`, so there are `10` iterations, not `11`.
- **Option D (Incorrect):** Swaps `X_train` and `X_test` and miscounts `range(1, 11)`.

</details>

---

### 41. Question

Trace Cell 29 of `regularisation.ipynb`:

```python
scores = [
    0.9978981429266268,  # alpha=0.001
    0.9978335342532304,  # alpha=0.01
    0.9966865755293042,  # alpha=0.1
    0.9949554694161997,  # alpha=0.5
    0.9949431707353723,  # alpha=2
    0.9949349566857507,  # alpha=3
]
print(round(scores[0] - scores[-1], 6))
print(round(scores[2] - scores[3], 6))
```

What exact outputs are printed on lines 1 and 2?

- [ ] **A.** `0.002963` and `0.001731`
- [ ] **B.** `0.001731` and `0.002963`
- [ ] **C.** `0.003963` and `0.000731`
- [ ] **D.** `-0.002963` and `-0.001731`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `scores[0] - scores[-1] = 0.99789814 - 0.99493496 = 0.00296318 ≈ 0.002963`. `scores[2] - scores[3] = 0.99668658 - 0.99495547 = 0.00173111 ≈ 0.001731`.
- **Option B (Incorrect):** Reverses the two printed differences.
- **Option C (Incorrect):** Arithmetic error in subtraction (`0.003963` vs `0.002963`).
- **Option D (Incorrect):** Negates the differences (`scores[0] > scores[-1]`, so `scores[0] - scores[-1] > 0`).

</details>

---

### 42. Question

Trace `PolynomialFeatures(degree=2, include_bias=False)` on a 1-row, 3-feature array:

```python
from sklearn.preprocessing import PolynomialFeatures
import numpy as np

X = np.array([[10, 2, 5]])
poly = PolynomialFeatures(degree=2, include_bias=False)
out = poly.fit_transform(X)[0]
print(out.tolist())
```

What exact Python list is printed?

- [ ] **A.** `[10.0, 2.0, 5.0, 100.0, 20.0, 50.0, 4.0, 10.0, 25.0]`
- [ ] **B.** `[1.0, 10.0, 2.0, 5.0, 100.0, 4.0, 25.0]`
- [ ] **C.** `[10.0, 2.0, 5.0, 100.0, 4.0, 25.0, 20.0, 50.0, 10.0]`
- [ ] **D.** `[100.0, 4.0, 25.0, 20.0, 50.0, 10.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-Learn's `PolynomialFeatures(degree=2, include_bias=False)` orders degree-1 `[x₀, x₁, x₂]` = `[10.0, 2.0, 5.0]`, followed by degree-2 in lexicographical pair order `[x₀², x₀x₁, x₀x₂, x₁², x₁x₂, x₂²]` = `[100.0, 20.0, 50.0, 4.0, 10.0, 25.0]`.
- **Option B (Incorrect):** Includes bias `1.0` and omits all cross-interaction terms (`20, 50, 10`).
- **Option C (Incorrect):** Groups all squares before interactions, which is not Scikit-Learn's ordering (`x₀², x₀x₁, x₀x₂, x₁², x₁x₂, x₂²`).
- **Option D (Incorrect):** Omits the original degree-1 terms (`10, 2, 5`).

</details>

---

### 43. Question

Trace this `StandardScaler` + `Ridge` inference pipeline step by step:

```python
from sklearn.preprocessing import StandardScaler
import numpy as np

X_train = np.array([[10.0, 1.0], [30.0, 3.0]])
X_test = np.array([[50.0, 5.0]])

scaler = StandardScaler()
scaler.fit(X_train)
X_test_scaled = scaler.transform(X_test)

# Suppose fitted Ridge weights on scaled data are coef = [2.0, -0.5], intercept = 10.0
pred = 10.0 + np.dot(np.array([2.0, -0.5]), X_test_scaled[0])
print(pred)
```

What exact float does `print(pred)` output?

- [ ] **A.** `14.5`
- [ ] **B.** `107.5`
- [ ] **C.** `13.0`
- [ ] **D.** `16.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On `X_train`: column means are `[20.0, 2.0]` and population stds (used by `StandardScaler`) are `[10.0, 1.0]`. Transforming `X_test = [[50.0, 5.0]]` gives `[(50 - 20)/10, (5 - 2)/1] = [3.0, 3.0]`. Then `pred = 10.0 + 2.0×3.0 + (-0.5)×3.0 = 10.0 + 6.0 - 1.5 = 14.5`.
- **Option B (Incorrect):** `107.5` applies scaled weights directly to unscaled `[50, 5]` (`10 + 100 - 2.5`).
- **Option C (Incorrect):** `13.0` uses `[(50-20)/15, ...]` or `2.0 × 2`.
- **Option D (Incorrect):** `16.0` ignores `-0.5 × 3.0`.

</details>

---

### 44. Question

Look at Cell 24 of `regularisation.ipynb` for `sqft` across the 10 seeds (`1..10`):
`sqft_coefs = [0.053, 0.053, 0.055, 0.052, 0.053, 0.054, 0.054, 0.053, 0.053, 0.054]`

What is the exact sample mean of these 10 `sqft` coefficients?

- [ ] **A.** `0.0534`
- [ ] **B.** `0.0530`
- [ ] **C.** `0.0538`
- [ ] **D.** `0.0540`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sum = `0.053 + 0.053 + 0.055 + 0.052 + 0.053 + 0.054 + 0.054 + 0.053 + 0.053 + 0.054 = 0.534`. Mean = `0.534 / 10 = 0.0534`.
- **Option B (Incorrect):** `0.0530` is the median/mode of the list, not the arithmetic mean.
- **Option C (Incorrect):** `0.0538` mis-sums the values (`0.538`).
- **Option D (Incorrect):** `0.0540` overstates the mean.

</details>

---

### 45. Question

Trace this `GridSearchCV` parameter dictionary and fit counter:

```python
from sklearn.linear_model import ElasticNet
from sklearn.model_selection import GridSearchCV

gs = GridSearchCV(
    ElasticNet(max_iter=10000),
    param_grid={"alpha": [0.1, 1.0, 10.0], "l1_ratio": [0.2, 0.5, 0.8]},
    cv=4,
    refit=True,
)
gs.fit(X_train, y_train)
```

Which values accurately trace `gs.cv_results_` and total executions?

- [ ] **A.** `len(gs.cv_results_["params"]) == 9`
- [ ] **B.** Each of the `9` parameter combinations has `4` split test scores (`split0_test_score` through `split3_test_score`).
- [ ] **C.** Total `ElasticNet` fits executed = `37` (`9 × 4 + 1` final refit).
- [ ] **D.** `gs.best_estimator_` is evaluated on `X_test` during `gs.fit(X_train, y_train)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `3` alphas × `3` l1_ratios = `9` candidate combinations in `cv_results_["params"]`.
- **Option B (Correct):** `cv=4` creates `4` validation split columns (`split0`..`split3`).
- **Option C (Correct):** `9 × 4 = 36` CV fits + `1` final refit (`refit=True`) = `37` total fits.
- **Option D (Incorrect):** `gs.fit(X_train, y_train)` never accesses `X_test`.

</details>

---

### 46. Question

Trace data shapes and cross-validation split sizes for `housing_extended.csv` (`60` rows, `18` columns including target `"PriceLakhs"`):

```python
X = df.drop(columns=["PriceLakhs"])
y = df["PriceLakhs"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=45)
ridge_cv = RidgeCV(alphas=[0.01, 0.1, 1, 10, 100], cv=6).fit(X_train, y_train)
```

How many rows sit in EACH validation fold inside `RidgeCV(..., cv=6)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
Step-by-step trace:
1. `df` has `60` rows; `test_size=0.2` puts `0.2 × 60 = 12` rows in `X_test` and `60 - 12 = 48` rows in `X_train`.
2. `RidgeCV(..., cv=6)` splits the `48` rows of `X_train` evenly into `6` folds.
3. Validation rows per fold = `48 / 6 = 8` rows (while each fold trains on `48 - 8 = 40` rows).

</details>

---

### 47. Question

Trace the output list produced by this ElasticNet penalty sweep over `l1_ratio` with `alpha = 2.0` and `w = np.array([2, -4, 0])`:

```python
import numpy as np
w = np.array([2, -4, 0])
alpha = 2.0
penalties = []
for ratio in [0.0, 0.25, 0.5, 0.75, 1.0]:
    p = alpha * (ratio * np.sum(np.abs(w)) + (1 - ratio) * np.sum(w ** 2))
    penalties.append(p)
print(penalties)
```

What exact list does `print(penalties)` display?

- [ ] **A.** `[40.0, 33.0, 26.0, 19.0, 12.0]`
- [ ] **B.** `[12.0, 19.0, 26.0, 33.0, 40.0]`
- [ ] **C.** `[20.0, 16.5, 13.0, 9.5, 6.0]`
- [ ] **D.** `[40.0, 32.0, 24.0, 16.0, 8.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.sum(np.abs(w)) = 2 + 4 + 0 = 6`, `np.sum(w ** 2) = 4 + 16 + 0 = 20`.
  - `ratio = 0.0`: `2.0 × (0 + 1.0×20) = 40.0`
  - `ratio = 0.25`: `2.0 × (1.5 + 15.0) = 33.0`
  - `ratio = 0.50`: `2.0 × (3.0 + 10.0) = 26.0`
  - `ratio = 0.75`: `2.0 × (4.5 + 5.0) = 19.0`
  - `ratio = 1.00`: `2.0 × (6.0 + 0) = 12.0`
- **Option B (Incorrect):** Reverses the order (`12.0` occurs at `ratio=1.0`, not `0.0`).
- **Option C (Incorrect):** Omits multiplying by `alpha = 2.0`.
- **Option D (Incorrect):** Miscomputes step size (`8.0` instead of `7.0` per `0.25` increment).

</details>

---

### 48. Question

Trace the 4×4 predictor correlation submatrix from `regularisation.ipynb` Cell 6:

```rust
                        sqft  num_rooms  age_years  distance_center_km
sqft                1.000000   0.979095  -0.928444           -0.967920
num_rooms           0.979095   1.000000  -0.915957           -0.947678
age_years          -0.928444  -0.915957   1.000000            0.973202
distance_center_km -0.967920  -0.947678   0.973202            1.000000
```

Out of the `6` unique off-diagonal predictor pairs, how many pairs have `|r| > 0.95`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
Step-by-step enumeration of all `C(4, 2) = 6` unique predictor pairs:
1. `(sqft, num_rooms)`: `|0.979095| > 0.95` (Yes — #1)
2. `(sqft, age_years)`: `|-0.928444| = 0.928444 ≤ 0.95` (No)
3. `(sqft, distance_center_km)`: `|-0.967920| = 0.967920 > 0.95` (Yes — #2)
4. `(num_rooms, age_years)`: `|-0.915957| = 0.915957 ≤ 0.95` (No)
5. `(num_rooms, distance_center_km)`: `|-0.947678| = 0.947678 ≤ 0.95` (No)
6. `(age_years, distance_center_km)`: `|0.973202| > 0.95` (Yes — #3)
Total unique pairs with `|r| > 0.95` = `3`.

</details>

---

### 49. Question

Trace the following code that summarizes `Lasso` feature elimination across `housing_extended.csv` (`17` predictors):

```python
nonzero_counts = [17, 15, 9, 5, 4]  # for alphas [0.01, 0.1, 1, 5, 10]
total_features = 17
eliminated = [total_features - nz for nz in nonzero_counts]
step_drops = [nonzero_counts[i] - nonzero_counts[i + 1] for i in range(len(nonzero_counts) - 1)]
print(eliminated)
print(step_drops)
```

What exact two lists are printed?

- [ ] **A.** `[0, 2, 8, 12, 13]` and `[2, 6, 4, 1]`
- [ ] **B.** `[0, 2, 6, 4, 1]` and `[2, 8, 12, 13]`
- [ ] **C.** `[17, 15, 9, 5, 4]` and `[2, 6, 4, 1]`
- [ ] **D.** `[0, 2, 8, 12, 13]` and `[2, 8, 12, 13]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `eliminated = [17-17, 17-15, 17-9, 17-5, 17-4] = [0, 2, 8, 12, 13]`. `step_drops = [17-15, 15-9, 9-5, 5-4] = [2, 6, 4, 1]`.
- **Option B (Incorrect):** Swaps cumulative `eliminated` and marginal `step_drops`.
- **Option C (Incorrect):** Prints `nonzero_counts` instead of `eliminated`.
- **Option D (Incorrect):** Repeats `[2, 8, 12, 13]` instead of consecutive differences.

</details>

---

### 50. Question

Trace this end-to-end Scikit-Learn pipeline and cross-validation configuration:

```python
# X has shape (200, 5), y has shape (200,)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
pipe = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),
    StandardScaler(),
    Ridge(fit_intercept=True)
)
gs = GridSearchCV(pipe, {"ridge__alpha": [0.1, 1.0, 10.0, 100.0]}, cv=5, refit=True)
gs.fit(X_train, y_train)
final_ridge = gs.best_estimator_.named_steps["ridge"]
```

Which statements accurately trace every dimension, parameter count, and fit count upon completion?

- [ ] **A.** `X_train` has shape `(160, 5)` and `X_test` has shape `(40, 5)`.
- [ ] **B.** `PolynomialFeatures(degree=2, include_bias=False)` expands `5` columns into `20` columns (`5 + 5 + 10`), so `len(final_ridge.coef_) == 20`.
- [ ] **C.** Including `final_ridge.intercept_`, the final fitted `Ridge` step contains `21` learned parameters.
- [ ] **D.** `gs.fit(X_train, y_train)` executes only `4` pipeline fits (`1` fit per `alpha`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `test_size=0.2` on `200` rows splits into `160` train rows and `40` test rows, each with `5` columns.
- **Option B (Correct):** `C(5 + 2, 2) - 1 = 21 - 1 = 20` polynomial terms (`5` linear + `5` squared + `10` pairwise interactions), so `len(final_ridge.coef_) == 20`.
- **Option C (Correct):** `20` feature weights + `1` intercept = `21` parameters.
- **Option D (Incorrect):** `4` alpha candidates × `5` CV folds = `20` fold fits, plus `1` final refit (`refit=True`) on all `160` training rows = `21` total pipeline fits, not `4`.

</details>
