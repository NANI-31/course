# Clustering Objective Test — Set 08

**Focus:** Preprocessing Pipelines (`ColumnTransformer`, `StandardScaler`, `OneHotEncoder(drop="if_binary")`) Across Models (Questions 71–80)

---

### 71. Question

An ML engineer builds two `ColumnTransformer` preprocessors for a customer analytics benchmark:
- `pre_scaled`: one-hot encodes categorical columns and standard-scales numeric columns.
- `pre_plain`: one-hot encodes categorical columns and passes numeric columns through unscaled.

The benchmark includes four estimators: `LogisticRegression`, `KMeans`, `DecisionTreeClassifier`, and `RandomForestClassifier`.

Which two preprocessor assignments follow best practices?

- [ ] **A.** Assign `pre_scaled` to `LogisticRegression` and `KMeans`, because both rely on numeric feature magnitudes (gradient optimization/regularization and Euclidean distance).
- [ ] **B.** Assign `pre_plain` to `KMeans` and `LogisticRegression`, because one-hot encoding alone handles all scale differences.
- [ ] **C.** Assign `pre_plain` to `DecisionTreeClassifier` and `RandomForestClassifier`, because threshold splits (`feature ≤ threshold`) are unaffected by feature scale.
- [ ] **D.** Assign `pre_scaled` exclusively to `RandomForestClassifier`, because ensembles of trees crash on unscaled numeric columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** `LogisticRegression` uses gradient-based optimization (and L2/L1 penalties), and `KMeans` uses Euclidean distances—both require standardized numeric features (`pre_scaled`).
- **Option B (Incorrect):** Leaving numeric features unscaled harms both `KMeans` (large-range features dominate distance) and `LogisticRegression` (slow convergence, distorted regularized coefficients).
- **Option C (Correct):** Decision trees and random forests partition data using monotonic axis-aligned threshold rules like `tenure_months ≤ 12`. Rescaling a column shifts the threshold identically without changing which samples go left or right, so `pre_plain` is sufficient.
- **Option D (Incorrect):** Random forests never crash on unscaled numeric columns and do not need numeric scaling.

</details>

---

### 72. Question

Why are `DecisionTreeClassifier` and `RandomForestClassifier` unaffected when a numeric feature like `annual_spend` is multiplied by `100` (e.g., converting dollars to cents)?

- [ ] **A.** Because scikit-learn tree models automatically call `StandardScaler()` internally on every numeric column before splitting.
- [ ] **B.** Because trees split on order-based threshold rules (`x ≤ t`); multiplying every value by `100` simply multiplies the split threshold by `100` while producing the exact same sample partitions and Gini impurity gains.
- [ ] **C.** Because tree models ignore numeric features and split solely on one-hot encoded categorical columns.
- [ ] **D.** Because decision trees compute cosine similarity instead of Euclidean distance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn tree estimators do not call `StandardScaler()` internally—they simply do not need it.
- **Option B (Correct):** Tree splits depend purely on rank ordering (`x ≤ t`). Any strictly positive monotonic scaling (`100 × x ≤ 100 × t`) preserves the exact ordering of observations, yielding identical splits, identical leaf purities, and identical predictions.
- **Option C (Incorrect):** Trees work extensively with continuous numeric columns.
- **Option D (Incorrect):** Decision trees use impurity-reduction threshold splits (Gini or Entropy), not cosine similarity.

</details>

---

### 73. Question

A junior analyst remembers that *"tree models skip scaling"* and therefore passes raw DataFrame columns—including string categoricals like `contract_type` (`"monthly"`, `"annual"`)—directly into `RandomForestClassifier().fit(X_train, y_train)`.

What happens, and what misconception caused this?

- [ ] **A.** The model runs smoothly because tree splits natively handle raw text strings in scikit-learn.
- [ ] **B.** The model runs, but it automatically drops `contract_type` without warning.
- [ ] **C.** The model applies `StandardScaler` to `"monthly"` and `"annual"` automatically.
- [ ] **D.** Scikit-learn raises a `ValueError: could not convert string to float`; trees can skip *scaling* numeric columns, but they still require *encoding* categorical string columns (e.g., via `OneHotEncoder`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn's `DecisionTreeClassifier` and `RandomForestClassifier` require numeric matrices and do not parse raw Python strings.
- **Option B (Incorrect):** Scikit-learn raises an immediate `ValueError` rather than silently dropping columns.
- **Option C (Incorrect):** `StandardScaler` also requires numeric inputs and cannot scale text strings.
- **Option D (Correct):** Skipping *scaling* (`StandardScaler`) is not the same as skipping *encoding* (`OneHotEncoder`). Tree pipelines still encode categorical strings into numeric indicators (`pre_plain`).

</details>

---

### 74. Question

A customer churn table has two categorical columns:
- `used_mobile_app` with 2 unique values (`"yes"`, `"no"`)
- `contract_type` with 3 unique values (`"monthly"`, `"one_year"`, `"two_year"`)

An engineer configures `OneHotEncoder(drop="if_binary")` on these two columns.

How many output dummy columns will the encoder produce in total?

- [ ] **A.** `2` columns (`1` for `used_mobile_app` + `1` for `contract_type`).
- [ ] **B.** `5` columns (`2` for `used_mobile_app` + `3` for `contract_type`).
- [ ] **C.** `4` columns (`1` for `used_mobile_app` + `3` for `contract_type`).
- [ ] **D.** `3` columns (`1` for `used_mobile_app` + `2` for `contract_type`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `drop="if_binary"` does not collapse a 3-category column into 1 dummy column.
- **Option B (Incorrect):** `5` columns would be produced with `drop=None` (keeping both dummy columns for `used_mobile_app`).
- **Option C (Correct):** `drop="if_binary"` drops one redundant dummy column *only* for features with exactly 2 categories (`used_mobile_app` → 1 column) while keeping all dummy columns for features with 3 or more categories (`contract_type` → 3 columns), totaling `1 + 3 = 4` columns.
- **Option D (Incorrect):** `3` columns (`1 + 2`) is what `drop="first"` produces (dropping one category from *every* categorical feature, not only binary ones).

</details>

---

### 75. Question

A senior analyst refactors separate manual preprocessing steps into a single scikit-learn `ColumnTransformer`:

```python
pre_scaled = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), ["contract_type", "used_mobile_app"]),
    ("num", StandardScaler(), ["age", "monthly_spend", "tenure_months", "support_tickets"]),
])
```

What is the primary architectural advantage of wrapping both steps in one `ColumnTransformer`?

- [ ] **A.** It applies distinct transformations to different column subsets inside a single reusable object that plugs directly into a scikit-learn `Pipeline`, ensuring identical train/test preprocessing with zero manual array stitching.
- [ ] **B.** It replaces the need to choose an estimator like `LogisticRegression` or `KMeans`.
- [ ] **C.** It automatically converts unsupervised clustering problems into supervised classification problems.
- [ ] **D.** It forces `StandardScaler` to also standardize the one-hot encoded categorical columns before encoding.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ColumnTransformer` routes categorical columns to `OneHotEncoder` and numeric columns to `StandardScaler` in parallel, concatenating the outputs cleanly inside a single object that obeys `.fit()` / `.transform()` seamlessly inside a `Pipeline`.
- **Option B (Incorrect):** `ColumnTransformer` is purely a feature preprocessor; you still pair it with an estimator.
- **Option C (Incorrect):** Preprocessing does not change the ML task paradigm.
- **Option D (Incorrect):** Each tuple inside `ColumnTransformer` operates independently on its assigned column list (`cat` gets OHE; `num` gets `StandardScaler`).

</details>

---

### 76. Question

An engineer builds `pre_plain` for a Random Forest churn model intending to one-hot encode `cat_cols` and pass `num_cols` through unscaled, but writes:

```python
pre_plain = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
])
```

What unintended bug occurs when `pre_plain.fit_transform(X_train)` executes?

- [ ] **A.** `ColumnTransformer` automatically standard-scales `num_cols` even though they were not listed.
- [ ] **B.** `ColumnTransformer` raises a `SyntaxError` because at least two transformers are required.
- [ ] **C.** `OneHotEncoder` one-hot encodes all numeric columns by default.
- [ ] **D.** Because `ColumnTransformer` defaults to `remainder="drop"`, all unlisted numeric columns (`num_cols`) are silently dropped from the transformed feature matrix.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Unlisted columns are never auto-scaled; by default they are dropped.
- **Option B (Incorrect):** A `ColumnTransformer` with a single transformer tuple is completely valid Python syntax.
- **Option C (Incorrect):** `OneHotEncoder` only touches `cat_cols` as specified.
- **Option D (Correct):** In scikit-learn, `ColumnTransformer(..., remainder="drop")` is the default. To keep `num_cols` unscaled, you must either add `("num", "passthrough", num_cols)` explicitly or set `remainder="passthrough"`.

</details>

---

### 77. Question

A data scientist compares two workflows for evaluating a churn `LogisticRegression` model:
- **Workflow 1:** Fit `pre_scaled` on the entire dataset `X` first, then call `train_test_split`, then fit `LogisticRegression` on `X_train_scaled`.
- **Workflow 2:** Call `train_test_split(X, y)` first, then fit `Pipeline([("prep", pre_scaled), ("clf", LogisticRegression())])` on `(X_train, y_train)` and evaluate on `(X_test, y_test)`.

Why is Workflow 2 strictly superior to Workflow 1?

- [ ] **A.** Workflow 2 runs 10× faster because `Pipeline` skips scaling `X_test`.
- [ ] **B.** Workflow 2 prevents data leakage by fitting `StandardScaler` means/stds and `OneHotEncoder` categories exclusively on `X_train`, then applying `.transform()` only to `X_test`.
- [ ] **C.** Workflow 1 cannot run in scikit-learn because `train_test_split` rejects scaled arrays.
- [ ] **D.** Workflow 2 automatically tunes regularization strength `C` without cross-validation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Pipeline` *does* call `.transform()` on `X_test` using the training parameters—it never skips scaling test data.
- **Option B (Correct):** Fitting `StandardScaler` before `train_test_split` leaks test-set mean and variance statistics into the training features. Placing `pre_scaled` inside a `Pipeline` after splitting guarantees zero train/test preprocessing leakage.
- **Option C (Incorrect):** `train_test_split` accepts scaled arrays without error, which is why leakage bugs go unnoticed unless prevented by design.
- **Option D (Incorrect):** `Pipeline` chains preprocessing and modeling; hyperparameter tuning still requires `GridSearchCV` or similar.

</details>

---

### 78. Question

Why does `OneHotEncoder(drop="if_binary")` keep only **one** dummy column for `used_mobile_app` (`"yes"` / `"no"`)?

- [ ] **A.** Because the two binary indicator columns are perfectly redundant (`is_yes + is_no = 1` for every row), so keeping one column preserves 100% of the information while avoiding collinearity.
- [ ] **B.** Because dropping one column deletes all rows where `used_mobile_app == "no"`.
- [ ] **C.** Because `LogisticRegression` crashes whenever a column contains zeros.
- [ ] **D.** Because binary columns cannot be stored alongside numeric columns in a `ColumnTransformer`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** If `used_mobile_app_yes == 1`, the customer necessarily has `used_mobile_app_no == 0`, and vice versa. Keeping both columns adds zero new information and introduces exact linear dependence (dummy variable trap).
- **Option B (Incorrect):** Dropping one *column* keeps 100% of the *rows*; `"no"` rows are simply represented by `0` in the remaining `"yes"` column.
- **Option C (Incorrect):** Zero values are completely normal and expected in binary and scaled features.
- **Option D (Incorrect):** Binary dummy columns combine seamlessly with numeric columns in `ColumnTransformer`.

</details>

---

### 79. Question

A churn pipeline trained on historical customers saw three `contract_type` values (`"monthly"`, `"one_year"`, `"two_year"`). Six months later in production, marketing introduces a new `"quarterly"` plan and a row with `contract_type = "quarterly"` arrives at `pipe.predict(X_live)`.

Which `OneHotEncoder` setting prevents the production pipeline from raising a `ValueError` on this unseen category?

- [ ] **A.** `drop="if_binary"`
- [ ] **B.** `sparse_output=False`
- [ ] **C.** `handle_unknown="ignore"`
- [ ] **D.** `dtype=int`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `drop="if_binary"` only affects binary columns during fitting and does not prevent unknown-category errors at inference.
- **Option B (Incorrect):** `sparse_output=False` controls whether the output is a dense NumPy array vs sparse matrix, not unseen category handling.
- **Option C (Correct):** By default `handle_unknown="error"` raises a `ValueError` upon seeing an unseen category like `"quarterly"`. Setting `handle_unknown="ignore"` encodes unseen categories cleanly as an all-zero vector across the known dummy columns without crashing production inference.
- **Option D (Incorrect):** `dtype=int` only changes the numeric data type of the encoded matrix.

</details>

---

### 80. Question

A data science team compiles a quick-reference preprocessing matrix for four algorithms on mixed tabular data (numeric + categorical columns):

| Model | Needs Categorical Encoding? | Needs Numeric Scaling? |
| :--- | :---: | :---: |
| Logistic Regression | Yes | Yes |
| K-Means Clustering | Yes (if categoricals included) | Yes |
| Decision Tree | Yes | No |
| Random Forest | Yes | No |

Which three statements accurately summarize why this matrix is structured this way?

- [ ] **A.** All four standard scikit-learn estimators require numeric inputs, so string categoricals must be encoded for every model in the table.
- [ ] **B.** Distance-based models (`KMeans`) and derivative/regularized linear models (`LogisticRegression`) depend directly on feature magnitudes, making numeric scaling essential.
- [ ] **C.** Applying `StandardScaler` to a `DecisionTreeClassifier` severely degrades its F1 score and causes it to fail.
- [ ] **D.** Scaling is unnecessary for `DecisionTreeClassifier` and `RandomForestClassifier` because their split rules (`X_j ≤ K`) depend solely on feature ordering, though scaling them does no mathematical harm.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Standard scikit-learn implementations of all four models operate on numeric arrays and require encoding raw string categories.
- **Option B (Correct):** Unscaled features distort Euclidean distances in K-Means and skew optimization/penalties/coefficient comparison in Logistic Regression.
- **Option C (Incorrect):** Scaling a decision tree is *unnecessary*, not harmful—monotonic scaling produces essentially identical threshold splits and F1 score.
- **Option D (Correct):** Threshold rules are invariant to scale; skipping scaling (`pre_plain`) keeps tree split thresholds directly readable in original business units while doing zero harm if scaled.

</details>

---
