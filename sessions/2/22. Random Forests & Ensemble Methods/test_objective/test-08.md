# Random Forest Objective Test — Set 08

**Focus:** `RandomForestRegressor` (Prediction Averaging, MSE/R²), Preprocessing (`pre_plain` vs `pre_scaled`) & Categorical Encoding (Questions 71–80)

---

### 71. Question

A 5-tree `RandomForestRegressor` predicts the sale price (in thousands of USD) of a new house listing. The 5 individual regression trees output:

```rust
Tree 1 → 310
Tree 2 → 340
Tree 3 → 295
Tree 4 → 335
Tree 5 → 320
```

What final price does the `RandomForestRegressor` predict, and by what mechanism?

- [ ] **A.** `340` thousand USD, because Random Forest regression selects the highest tree estimate to avoid underpricing.
- [ ] **B.** `320` thousand USD, because `RandomForestRegressor` combines individual tree predictions via arithmetic averaging: `(310 + 340 + 295 + 335 + 320) / 5 = 320`.
- [ ] **C.** `310` thousand USD, because Tree 1 is the primary estimator and Trees 2–5 only validate its sign.
- [ ] **D.** No single number — it performs majority voting and fails because all five prices are unique.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Random Forest regression never takes the maximum tree output; doing so would introduce strong upward bias.
- **Option B (Correct):** While `RandomForestClassifier` combines trees via majority vote (or averaged class probabilities), `RandomForestRegressor` computes the arithmetic mean across all trees: `1,600 / 5 = 320` thousand USD.
- **Option C (Incorrect):** All trees in a Random Forest carry equal weight (`1 / n_estimators`); Tree 1 has no special priority.
- **Option D (Incorrect):** Majority voting applies to discrete classification labels, not continuous regression outputs.

</details>

---

### 72. Question

A `RandomForestRegressor` is evaluated on 4 held-out test homes (prices in thousands of USD):

| Home | Actual Price (`y`) | Predicted Price (`ŷ`) |
| :---: | :---: | :---: |
| `1` | `200` | `200` |
| `2` | `250` | `240` |
| `3` | `300` | `320` |
| `4` | `350` | `330` |

What are the Mean Squared Error (MSE) and Root Mean Squared Error (RMSE) for these 4 predictions?

- [ ] **A.** `MSE = 225` and `RMSE = 15` (thousand USD).
- [ ] **B.** `MSE = 900` and `RMSE = 30` (thousand USD).
- [ ] **C.** `MSE = 12.5` and `RMSE = 3.54` (thousand USD).
- [ ] **D.** `MSE = 2.5` and `RMSE = 1.58` (thousand USD).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Compute residuals `y − ŷ`: `0`, `+10`, `−20`, `+20`. Square them: `0`, `100`, `400`, `400`. Sum of squared errors = `900`. Divide by `n = 4` observations: `MSE = 900 / 4 = 225`. Take the square root: `RMSE = √225 = 15` (thousand USD).
- **Option B (Incorrect):** `900` is the total Sum of Squared Errors (SSE), forgetting to divide by `n = 4` to obtain the mean.
- **Option C (Incorrect):** `12.5` is the Mean Absolute Error (`(0 + 10 + 20 + 20) / 4 = 50 / 4 = 12.5`), not the MSE.
- **Option D (Incorrect):** `2.5` is the signed mean error (`(0 + 10 − 20 + 20) / 4 = 10 / 4 = 2.5`), where positive and negative errors wrongly cancel out.

</details>

---

### 73. Question

On a test set of apartment sales, a `RandomForestRegressor` achieves a residual sum of squares `SS_res = ∑(yᵢ − ŷᵢ)² = 1,800`, while the total variance sum of squares around the test mean `ȳ` is `SS_tot = ∑(yᵢ − ȳ)² = 12,000`.

Using `R² = 1 − (SS_res / SS_tot)`:

What is the model's test `R²`, and how should it be interpreted?

- [ ] **A.** `R² = 0.15` — the model explains `15%` of the variance in apartment prices.
- [ ] **B.** `R² = 6.67` — the model is `6.67×` better than linear regression.
- [ ] **C.** `R² = −0.85` — the model performs worse than predicting the mean price.
- [ ] **D.** `R² = 0.85` — the model explains `85%` of the variance in test apartment prices relative to a constant mean-price baseline.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `1,800 / 12,000 = 0.15` is the *unexplained* fraction of variance (`SS_res / SS_tot`), not `R²`.
- **Option B (Incorrect):** `12,000 / 1,800 ≈ 6.67` inverts the ratio; `R²` can never exceed `1.0`.
- **Option C (Incorrect):** `R²` is negative only when `SS_res > SS_tot` (worse than always predicting `ȳ`). Here `SS_res < SS_tot`, so `R²` is strongly positive.
- **Option D (Correct):** `R² = 1 − (1,800 / 12,000) = 1 − 0.15 = 0.85`, meaning the `RandomForestRegressor` captures `85%` of the test-set target variance compared with simply predicting the mean price `ȳ`.

</details>

---

### 74. Question

A real-estate `RandomForestRegressor` is trained on apartments ranging from `500` to `2,500` sq ft with historical sale prices between `120,000` (USD) and `600,000` (USD). After deployment, a rare `6,000` sq ft penthouse listing arrives for price estimation.

What fundamental limitation governs the `RandomForestRegressor` prediction for this `6,000` sq ft penthouse?

- [ ] **A.** It will automatically fit a linear slope beyond `2,500` sq ft and predict approximately `1,400,000` (USD).
- [ ] **B.** It will raise a `ValueError` whenever any numeric input exceeds the maximum value seen in `X_train`.
- [ ] **C.** It cannot predict above the highest training target value (`600,000` USD), because every regression tree leaf outputs an average of training targets, making Random Forest unable to extrapolate beyond the training target range.
- [ ] **D.** It will predict `0` (USD) because `6,000` sq ft falls outside all tree splits.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Linear extrapolation requires parametric trend models (like Linear/Ridge Regression); decision trees have piecewise-constant flat leaves with zero slope.
- **Option B (Incorrect):** Tree models route `6,000` sq ft cleanly down the rightmost `sqft > threshold` branches without throwing an error.
- **Option C (Correct):** Each leaf in a regression tree outputs the arithmetic mean of the training `y` values in that leaf, and the forest averages those leaf means. Consequently, a `RandomForestRegressor`'s predictions are strictly bounded within `[min(y_train), max(y_train)]` (`120,000` to `600,000` USD) and cannot extrapolate upward trends.
- **Option D (Incorrect):** The listing routes into high-square-footage leaves (near `500,000–600,000` USD), not `0`.

</details>

---

### 75. Question

An ML engineer builds two reusable `ColumnTransformer` preprocessors for a multi-model tabular benchmark:
- `pre_plain`: applies `OneHotEncoder(drop="if_binary", handle_unknown="ignore")` to categorical columns and `"passthrough"` to numeric columns.
- `pre_scaled`: applies `OneHotEncoder(drop="if_binary", handle_unknown="ignore")` to categorical columns and `StandardScaler()` to numeric columns.

Which two statements correctly describe when to pair `pre_plain` vs. `pre_scaled` with candidate models?

- [ ] **A.** Pair `pre_plain` with `RandomForestRegressor` and `RandomForestClassifier`, because axis-aligned threshold splits (`x ≤ t`) are invariant to monotonic numeric scaling.
- [ ] **B.** Never pair `pre_scaled` with `RandomForestRegressor`, because negative z-scores crash decision tree variance calculations.
- [ ] **C.** Because Random Forest skips numeric scaling, `pre_plain` should also pass raw string categorical columns directly through without encoding.
- [ ] **D.** Pair `pre_scaled` with scale-sensitive models (`Ridge`, `Lasso`, `LogisticRegression`, `KMeans`, `KNN`), while using `pre_plain` for tree ensembles like Random Forest.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** Decision trees split solely on rank ordering (`feature ≤ threshold`). Multiplying or shifting a numeric feature via `StandardScaler` shifts the threshold identically without altering sample partitions, so `pre_plain` is clean and sufficient for Random Forest.
- **Option B (Incorrect):** Negative z-scores do not crash Random Forest—scaling is simply *unnecessary* for trees, not harmful or illegal.
- **Option C (Incorrect):** Skipping *scaling* is not skipping *encoding*; scikit-learn Random Forest requires numeric inputs and will raise a `ValueError` on raw text strings unless categoricals are encoded.
- **Option D (Correct):** Regularized linear models (`Ridge`, `Lasso`, `LogisticRegression`) and distance-based models (`KMeans`, `KNN`) depend heavily on numeric magnitudes and require `pre_scaled`, whereas tree models only need categorical encoding (`pre_plain`).

</details>

---

### 76. Question

In `RandomForestClassifier`, each tree split typically minimizes weighted Gini impurity or Entropy.

In `RandomForestRegressor` (using default `criterion="squared_error"`), how does an individual regression tree select the best split at an internal node?

- [ ] **A.** It picks the split that maximizes the Gini impurity of the continuous target values.
- [ ] **B.** It picks the feature and threshold that maximizes the weighted reduction in target variance (equivalently minimizing weighted Mean Squared Error / SSE inside the left and right child nodes).
- [ ] **C.** It fits an Ordinary Least Squares regression line inside every leaf and chooses the steepest slope.
- [ ] **D.** It computes the Euclidean distance between each row and the nearest K-Means centroid.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Gini impurity measures class-label mixing for discrete classification targets, not continuous regression targets.
- **Option B (Correct):** Under `criterion="squared_error"`, each regression tree evaluates candidate splits to find the partition that makes target values inside the left child and inside the right child as homogeneous (low-variance / low-MSE around each child's mean) as possible.
- **Option C (Incorrect):** Standard CART regression trees in scikit-learn predict a single constant (the leaf sample mean) per leaf, not an OLS regression line.
- **Option D (Incorrect):** K-Means centroids are an unsupervised clustering mechanism unrelated to supervised regression tree splitting.

</details>

---

### 77. Question

A housing dataset fed into `pre_plain` has three raw columns:
- `has_garage`: binary string categorical (`"yes"`, `"no"`)
- `neighborhood`: 4-category nominal string (`"North"`, `"South"`, `"East"`, `"West"`)
- `floor_area_sqft`: continuous numeric feature

`pre_plain` applies `OneHotEncoder(drop="if_binary", handle_unknown="ignore")` to `[has_garage, neighborhood]` and `"passthrough"` to `[floor_area_sqft]`.

How many total columns enter the downstream `RandomForestRegressor`?

- [ ] **A.** `6` columns (`1` for `has_garage` + `4` for `neighborhood` + `1` for `floor_area_sqft`).
- [ ] **B.** `7` columns (`2` for `has_garage` + `4` for `neighborhood` + `1` for `floor_area_sqft`).
- [ ] **C.** `5` columns (`1` for `has_garage` + `3` for `neighborhood` + `1` for `floor_area_sqft`).
- [ ] **D.** `3` columns, because `OneHotEncoder` replaces strings in place without adding columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `drop="if_binary"` drops one redundant column *only* for features with exactly 2 categories (`has_garage` → `1` column), while keeping all columns for multi-category features (`neighborhood` → `4` columns). Adding the `1` passthrough numeric column (`floor_area_sqft`) gives `1 + 4 + 1 = 6` columns.
- **Option B (Incorrect):** `7` columns would occur with `drop=None`, not `drop="if_binary"`.
- **Option C (Incorrect):** `5` columns would occur with `drop="first"`, which drops one category from *every* categorical column (including `neighborhood` → `3` columns).
- **Option D (Incorrect):** Replacing categories in place into single columns describes `OrdinalEncoder`, not `OneHotEncoder`.

</details>

---

### 78. Question

An ML engineer is comparing categorical encoding choices for a production `RandomForestRegressor` pipeline where a nominal column `region` has 5 known training regions (`"North"`, `"South"`, `"East"`, `"West"`, `"Central"`).

Which two statements about categorical encoding for Random Forest are accurate?

- [ ] **A.** Leaving `handle_unknown="error"` (the default) automatically maps any unseen production category like `"Island"` to the average training target value.
- [ ] **B.** Configuring `OneHotEncoder(handle_unknown="ignore")` prevents production crashes when an unseen category `"Island"` arrives at inference time by encoding it as all `0`s across the known dummy columns.
- [ ] **C.** Using `OrdinalEncoder` on an unordered nominal column like `region` assigns arbitrary integers (`0`–`4`), forcing trees to use awkward multi-step threshold splits to isolate middle categories—making `OneHotEncoder` cleaner for low-cardinality nominal columns.
- [ ] **D.** `OneHotEncoder(drop="first")` is strictly mandatory for Random Forest because tree splits fail mathematically if dummy columns are collinear.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** `handle_unknown="error"` raises an immediate `ValueError` when an unseen category appears in `X_test` or production; it does not perform target encoding.
- **Option B (Correct):** `handle_unknown="ignore"` gracefully emits an all-zero vector for any brand-new category so the deployed Random Forest pipeline continues serving without crashing.
- **Option C (Correct):** Arbitrary integer codes (`0, 1, 2, 3, 4`) imply a false order; isolating `"East"` (`2`) requires two separate splits (`region > 1.5` and `region ≤ 2.5`) instead of a single clean dummy split (`region_East == 1`).
- **Option D (Incorrect):** Unlike unregularized OLS linear regression (dummy variable trap), Random Forest has no matrix-inversion collinearity issue—keeping all dummies for multi-class categories (e.g., `drop="if_binary"` or `drop=None`) is actually helpful for tree splitting.

</details>

---

### 79. Question

An engineer builds both a `RandomForestClassifier()` and a `RandomForestRegressor()` in modern scikit-learn (v1.1+) on a dataset with `p = 16` features without explicitly passing `max_features`.

What default `max_features` behavior does scikit-learn apply to each estimator?

- [ ] **A.** Both estimators default to `max_features="log2"` (`4` features per split).
- [ ] **B.** `RandomForestClassifier` defaults to `max_features=1.0` (`16` features), while `RandomForestRegressor` defaults to `max_features="sqrt"` (`4` features).
- [ ] **C.** Both estimators default to `max_features=1` (`1` feature per split).
- [ ] **D.** `RandomForestClassifier` defaults to `max_features="sqrt"` (`4` features per split), whereas `RandomForestRegressor` defaults to `max_features=1.0` (all `16` features per split, though tuning smaller fractions like `"sqrt"` or `0.5` often helps reduce variance).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Neither estimator defaults to `"log2"` in scikit-learn.
- **Option B (Incorrect):** This swaps the defaults of the classifier and regressor.
- **Option C (Incorrect):** `max_features=1` would induce severe individual-tree bias and is never the default.
- **Option D (Correct):** In modern scikit-learn, `RandomForestClassifier` defaults to `max_features="sqrt"` (`√16 = 4`), while `RandomForestRegressor` defaults to `max_features=1.0` (all `16` features per split). In practice, tuning `max_features` below `1.0` (such as `0.33`, `0.5`, or `"sqrt"`) on a regressor is a high-leverage way to decorrelate trees and curb overfitting.

</details>

---

### 80. Question

An engineer fits two pipelines on the exact same training/test split using `RandomForestRegressor(n_estimators=200, random_state=42)`:
- **Pipeline 1:** `Pipeline([("prep", pre_plain), ("rf", rf)])`
- **Pipeline 2:** `Pipeline([("prep", pre_scaled), ("rf", rf)])`

Which two statements accurately compare Pipeline 1 (`pre_plain`) and Pipeline 2 (`pre_scaled`)?

- [ ] **A.** Both pipelines produce essentially identical test `R²` and `RMSE`, because `StandardScaler` is a strictly increasing linear transformation that leaves every numeric split partition unchanged.
- [ ] **B.** Pipeline 2 (`pre_scaled`) drastically reduces `RMSE` because regression tree MSE splits rely on Euclidean distance across scaled features.
- [ ] **C.** Pipeline 1 (`pre_plain`) avoids unnecessary scaling steps and keeps individual tree split thresholds directly interpretable in original domain units (e.g., `floor_area_sqft ≤ 1850` rather than `z_score ≤ 0.62`).
- [ ] **D.** Pipeline 1 (`pre_plain`) disables `.feature_importances_` because unscaled features cannot be normalized to sum to `1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Because `z = (x − μ) / σ` with `σ > 0` preserves exact rank order among observations, every tree finds the exact same splits (up to tiny floating-point rounding), producing virtually identical `R²` and `RMSE`.
- **Option B (Incorrect):** Regression trees split one feature at a time using target-variable MSE reduction, not multi-feature Euclidean distances in input space.
- **Option C (Correct):** Skipping `StandardScaler` via `pre_plain` simplifies the pipeline and preserves human-readable thresholds in original units when inspecting individual trees (`estimators_[0]`).
- **Option D (Incorrect):** Impurity-based `feature_importances_` depends on reductions in target variance/impurity, which are independent of input feature scaling and always normalize to `1.0`.

</details>

---
