# Decision Trees Objective Test — Set 09

**Focus:** Preprocessing, Categorical Encoding, Scaling Invariance & Missing/Outlier Behavior in Decision Trees (Questions 81–90)

---

### 81. Question

A data scientist takes a strictly positive, heavily right-skewed numeric column `annual_income` (in USD) and transforms it with `np.log1p(annual_income)` before fitting a `DecisionTreeClassifier` (keeping `y`, `random_state`, and all other features unchanged).

How does this monotonic transformation affect the tree's sample partitioning and predictions?

- [ ] **A.** It dramatically increases Gini gain on `annual_income` because right-skewed features cannot be split accurately without log normalization.
- [ ] **B.** It causes the tree to completely drop `annual_income` because log values are smaller than raw currency values.
- [ ] **C.** It forces the tree to double its `max_depth` to recover the original scale.
- [ ] **D.** The sample partitioning and predictions remain identical (only the displayed split threshold shifts from `t` to `log1p(t)`), because any strictly monotonic increasing transformation preserves the rank ordering of observations.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Unlike linear models or distance-based algorithms, CART trees evaluate candidate thresholds purely by rank order (`x ≤ t`), so skewness does not distort impurity reduction.
- **Option B (Incorrect):** Decision trees are invariant to unit magnitude; smaller numeric ranges never make a feature less likely to be chosen.
- **Option C (Incorrect):** Tree depth and split topology are unaffected by strictly monotonic single-feature transformations.
- **Option D (Correct):** Because `xᵢ < xⱼ` if and only if `log1p(xᵢ) < log1p(xⱼ)`, every candidate split produces the exact same left/right sample subsets and identical Gini/Entropy values. Only the numeric threshold printed in the node changes (from `t` to `log1p(t)`).

</details>

---

### 82. Question

A dataset contains an unordered nominal column `city` with four categories: `"Austin"`, `"Boston"`, `"Chicago"`, and `"Denver"`. A teammate encodes `city` with `OrdinalEncoder` mapping them alphabetically to `0, 1, 2, 3`, and then trains a shallow `DecisionTreeClassifier(max_depth=2)`. Suppose `"Austin"` (`0`) and `"Denver"` (`3`) are high-risk, whereas `"Boston"` (`1`) and `"Chicago"` (`2`) are low-risk.

Why does this arbitrary ordinal encoding hurt the shallow decision tree?

- [ ] **A.** Because numeric threshold splits (`city ≤ t`) can only separate contiguous intervals of integers, isolating `{0, 3}` from `{1, 2}` requires at least two splits (`city ≤ 0.5` and `city ≤ 2.5`) instead of a single split, wasting tree depth on a fake alphabetical order.
- [ ] **B.** Because scikit-learn's `DecisionTreeClassifier` raises a `TypeError` whenever an integer column contains `0` and `3`.
- [ ] **C.** Because `OrdinalEncoder` scales values between `0` and `100`, making `city` dominate every other feature.
- [ ] **D.** Because decision trees can only split floating-point numbers, never integers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A single threshold `city ≤ t` cuts the ordered list `[0, 1, 2, 3]` into a prefix and suffix (e.g., `{0, 1}` vs `{2, 3}`). Grouping the two endpoints `{Austin=0, Denver=3}` together takes two sequential splits (`city ≤ 0.5`, then `city ≤ 2.5` on the right branch), burning depth capacity on a meaningless alphabetical ordering.
- **Option B (Incorrect):** Integer arrays are completely valid inputs to `DecisionTreeClassifier`.
- **Option C (Incorrect):** `OrdinalEncoder` assigns consecutive integers (`0, 1, 2, 3`), and trees are scale-invariant anyway.
- **Option D (Incorrect):** Scikit-learn internally casts numeric arrays to `float32` and splits integers seamlessly.

</details>

---

### 83. Question

An e-commerce churn model includes a `zip_code` column with `1,500` unique values. A junior analyst applies `OneHotEncoder()` to `zip_code`, expanding it into `1,500` sparse binary indicator columns, and fits a `DecisionTreeClassifier(max_depth=6)`.

What is the primary drawback of one-hot encoding a very high-cardinality categorical column for a CART decision tree?

- [ ] **A.** One-hot encoding introduces multicollinearity that causes matrix inversion inside `DecisionTreeClassifier` to fail.
- [ ] **B.** Each individual binary column (`zip_code == X`) can only peel off one tiny zip code at a time, starving high-level splits of impurity gain, creating fragmented deep paths, and slowing training across `1,500` sparse columns.
- [ ] **C.** Binary `{0, 1}` columns always have `Gini = 0.50` and can never be selected as a split.
- [ ] **D.** `DecisionTreeClassifier` rejects input matrices with more than `100` columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decision trees never invert feature matrices (`XᵀX`), so multicollinearity does not cause numerical failure.
- **Option B (Correct):** Because each one-hot indicator isolates only a single category (`~0.07%` of rows), its sample-weighted impurity drop is tiny compared to dense numeric features, preventing the tree from grouping many zip codes cleanly within `max_depth=6`. Out-of-fold target encoding, frequency encoding, or geographic region aggregation works far better here.
- **Option C (Incorrect):** Binary columns are routinely selected by decision trees whenever they carry real predictive signal.
- **Option D (Incorrect):** Scikit-learn decision trees accept matrices with thousands of columns without a `100`-column cap.

</details>

---

### 84. Question

A data science team evaluates how extreme outliers affect decision trees in both classification and regression tasks.

Which three statements are true?

- [ ] **A.** An extreme outlier in an input feature `X` (e.g., `age = 999` instead of `45`) has minimal impact on split thresholds for the rest of the dataset in a `DecisionTreeClassifier`, because splits depend on rank ordering rather than feature distance.
- [ ] **B.** An extreme outlier in the continuous target `y` (e.g., one house price recorded as `50,000,000` USD in a `300,000` USD neighborhood) has zero effect on `DecisionTreeRegressor(criterion="squared_error")`.
- [ ] **C.** Switching a `DecisionTreeRegressor` from `criterion="squared_error"` to `criterion="absolute_error"` makes both split selection and leaf predictions (medians) substantially more robust to target `y` outliers.
- [ ] **D.** In classification, noisy or mislabeled targets (`y` label errors) can still cause an unpruned tree to create tiny, overfitted leaves chasing those mislabeled rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Whether the largest `age` is `85` or `999`, every threshold below `85` assigns that observation to the exact same right branch (`age > t`), leaving impurity scores for those thresholds completely unchanged.
- **Option B (Incorrect):** Under `criterion="squared_error"`, a single massive outlier in `y` explodes the squared residual `(yᵢ − ȳ)²`, heavily distorting both which split minimizes MSE and the resulting leaf mean prediction.
- **Option C (Correct):** `"absolute_error"` minimizes L1 residuals (`|yᵢ − median|`) and predicts the leaf median, dampening the pull of extreme target outliers.
- **Option D (Correct):** While trees resist `X` outliers, unpruned trees readily overfit `y` label noise unless regularized (`min_samples_leaf`, `max_depth`, `ccp_alpha`).

</details>

---

### 85. Question

In modern scikit-learn (`>= 1.3`), `DecisionTreeClassifier` and `DecisionTreeRegressor` support native `np.nan` missing values in numeric features without mandatory imputation.

When evaluating a candidate threshold on a feature that contains `NaN` values during training, how does scikit-learn route the `NaN` samples?

- [ ] **A.** It silently drops every training row containing `NaN` from the dataset before `fit()` begins.
- [ ] **B.** It replaces every `NaN` with `0.0` before searching for thresholds.
- [ ] **C.** For each candidate split, it evaluates routing all `NaN` rows to the left child versus all `NaN` rows to the right child, and permanently learns whichever direction yields the greater impurity reduction at that node.
- [ ] **D.** It sends half of the `NaN` rows left and half right uniformly at random.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Rows with `NaN` are kept in training and actively used to learn optimal missing-value routing.
- **Option B (Incorrect):** Zero-imputation would distort threshold selection when `0.0` is a valid business value; scikit-learn handles `NaN` natively instead.
- **Option C (Correct):** Inspired by XGBoost/LightGBM, scikit-learn's native missing-value support checks both candidate directions (`NaN → left` and `NaN → right`) during split search and stores the winning direction (`missing_go_to_left`) per node. If a feature had no `NaN` during training but sees one at inference time, it routes to whichever child held more training samples.
- **Option D (Incorrect):** Missing values are routed deterministically down the learned default direction, not split 50/50 randomly.

</details>

---

### 86. Question

An analyst builds a churn model using the following workflow:

```python
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

imputer = SimpleImputer(strategy="median")
X_clean = imputer.fit_transform(X)
X_train, X_test, y_train, y_test = train_test_split(X_clean, y, test_size=0.2, random_state=42)

clf = DecisionTreeClassifier(max_depth=5, random_state=42)
clf.fit(X_train, y_train)
print(clf.score(X_test, y_test))
```

What methodological flaw is present in this script, and how should it be corrected?

- [ ] **A.** `SimpleImputer` cannot be used with `DecisionTreeClassifier`; replace it with `StandardScaler`.
- [ ] **B.** Calling `imputer.fit_transform(X)` before `train_test_split` leaks test-set medians into the training features; wrap `SimpleImputer` and `DecisionTreeClassifier` inside a scikit-learn `Pipeline` and fit it strictly on `(X_train, y_train)` (or rely on native `NaN` support).
- [ ] **C.** `test_size=0.2` is invalid for `DecisionTreeClassifier`; it must be `0.5`.
- [ ] **D.** `SimpleImputer` alters the row order of `X`, misaligning `X_clean` with `y`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SimpleImputer` works fine with trees when fit properly on training data, whereas `StandardScaler` does not handle missing values and is unnecessary for trees.
- **Option B (Correct):** Fitting any stateful transformer (`SimpleImputer`, `TargetEncoder`, `KBinsDiscretizer`) on the combined dataset before splitting leaks distributional information from `X_test` into `X_train` (and into cross-validation folds). Putting preprocessing inside a `Pipeline` ensures `.fit()` sees only training folds.
- **Option C (Incorrect):** An `80/20` split (`test_size=0.2`) is completely standard.
- **Option D (Incorrect):** `SimpleImputer.fit_transform(X)` preserves exact row ordering.

</details>

---

### 87. Question

A machine learning engineer is designing a `ColumnTransformer` preprocessing pipeline feeding a `DecisionTreeClassifier`.

Which two preprocessing choices represent sound best practices for Decision Trees?

- [ ] **A.** Encode genuinely ordered features like `education_level` (`"HighSchool" < "Bachelors" < "Masters" < "PhD"`) explicitly as `0, 1, 2, 3` via `OrdinalEncoder(categories=[...])`, since threshold splits like `education_level ≤ 1` remain domain-meaningful.
- [ ] **B.** Encode low-cardinality unordered nominal features like `payment_method` (`"Card"`, `"Bank"`, `"Cash"`) with `OneHotEncoder` (keeping all categories without `drop="first"`) so the tree can isolate any single category in one split.
- [ ] **C.** Always pass `drop="first"` to `OneHotEncoder` for Decision Trees to avoid singular matrix inversion errors.
- [ ] **D.** Always apply `MinMaxScaler()` after `OneHotEncoder` so continuous numeric columns and binary dummy columns share the `[0, 1]` range.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Explicit domain-ordered integer encoding lets a single threshold (`≤ 1`, `≤ 2`) partition ordered tiers cleanly while keeping dimensionality low.
- **Option B (Correct):** For low-cardinality nominal features, keeping all one-hot columns lets the tree split off any individual category (including what would have been the dropped baseline category) in a single step, rather than needing `K − 1` splits to reconstruct the dropped category.
- **Option C (Incorrect):** `drop="first"` exists to prevent the dummy-variable trap in unregularized linear/logistic models that invert `XᵀX`; decision trees do not suffer from multicollinearity inversion errors.
- **Option D (Incorrect):** Decision trees are completely invariant to feature scaling, so `MinMaxScaler()` adds zero predictive benefit.

</details>

---

### 88. Question

A subscription business labels accounts as `"profitable"` whenever `monthly_revenue − monthly_cost > 0`, which forms a clean 45-degree diagonal boundary in `(monthly_revenue, monthly_cost)` space. A `DecisionTreeClassifier(max_depth=3)` trained on the two raw columns struggles (`74%` test accuracy), yet after adding a single derived feature `net_margin = monthly_revenue − monthly_cost`, the exact same `max_depth=3` tree jumps to `99.8%` test accuracy using only a single root split.

Why did this simple engineered feature make such a dramatic difference?

- [ ] **A.** Because decision trees cannot accept negative numbers unless they are subtracted first.
- [ ] **B.** Because `monthly_revenue` and `monthly_cost` had different scales and needed subtraction to normalize them.
- [ ] **C.** Because adding any third column automatically increases `max_depth` from `3` to `9`.
- [ ] **D.** Because standard CART trees only make axis-aligned cuts (`x₁ ≤ t₁` or `x₂ ≤ t₂`), requiring a deep, jagged staircase of many splits to approximate a diagonal boundary, whereas `net_margin = monthly_revenue − monthly_cost` aligns the boundary with a single coordinate axis (`net_margin ≤ 0`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Decision trees handle positive, zero, and negative numeric inputs effortlessly.
- **Option B (Incorrect):** Both columns are already in the same currency unit, and trees are scale-invariant; the difficulty was geometric orientation, not scale.
- **Option C (Incorrect):** Adding a column does not alter the `max_depth=3` hyperparameter.
- **Option D (Correct):** Axis-aligned trees struggle to represent diagonal linear combinations (`w₁x₁ + w₂x₂ > c`) efficiently within shallow depth. Engineering domain-meaningful ratios or differences (`revenue − cost`, `debt / income`) rotates the boundary onto a single axis so a single root split solves it cleanly.

</details>

---

### 89. Question

A production inference pipeline feeds a `OneHotEncoder` into a `DecisionTreeClassifier`. Three months after deployment, a new customer record arrives with `country = "Iceland"`, a category that never appeared in `X_train`. With default `OneHotEncoder(handle_unknown="error")`, the inference service crashes with a `ValueError`.

What happens when the engineer switches to `OneHotEncoder(handle_unknown="ignore")`?

- [ ] **A.** `"Iceland"` is encoded as an all-zero vector across all learned country dummy columns, allowing the pipeline to route the record cleanly through the tree without crashing.
- [ ] **B.** The encoder dynamically appends a brand-new `country_Iceland` column at inference time and automatically retrains the decision tree on the fly.
- [ ] **C.** The encoder drops the entire customer record and returns `None` instead of a prediction.
- [ ] **D.** The encoder assigns `"Iceland"` a random existing country code on every request.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `handle_unknown="ignore"` outputs `0` for every known category indicator column whenever an unseen category appears, keeping the feature vector's exact expected shape so the fitted tree can score the observation safely.
- **Option B (Incorrect):** Scikit-learn encoders never change output dimensionality or trigger retraining during `.transform()` / `.predict()`.
- **Option C (Incorrect):** `.transform()` outputs one encoded row per input row and never drops records.
- **Option D (Incorrect):** The encoding is completely deterministic (all zeros), never random.

</details>

---

### 90. Question

An analyst inspects how redundant, constant, and pure-noise columns affect a `DecisionTreeClassifier`.

Which three statements are accurate?

- [ ] **A.** Including two identical copies of the same numeric feature causes `DecisionTreeClassifier.fit()` to crash with a `LinAlgError: Singular matrix`.
- [ ] **B.** A constant zero-variance column (same value in every row) yields zero impurity decrease for every threshold and is never chosen as a split.
- [ ] **C.** Exact duplicate features do not crash training, but they can split `feature_importances_` unpredictably between the copies depending on random tie-breaking (`random_state`).
- [ ] **D.** Adding hundreds of pure random noise features can degrade an unpruned tree's generalization accuracy because, deep in the tree where node sample sizes are small, a noise feature can beat real features purely by chance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** Decision trees do not perform matrix inversion, so duplicate/collinear features never trigger a `LinAlgError`.
- **Option B (Correct):** Because every sample shares the exact same value, no threshold can separate the node into two non-empty subsets, yielding zero gain.
- **Option C (Correct):** Whenever two identical features tie for best gain, scikit-learn breaks the tie randomly using `random_state`, dividing MDI credit unevenly between them across splits or runs.
- **Option D (Correct):** With many noise columns and small leaf sample counts (`min_samples_leaf=1`), spurious training correlations frequently win deep splits, increasing overfitting unless regularized or feature-selected.

</details>

---
