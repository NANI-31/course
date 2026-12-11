# Random Forest Objective Test — Set 10

**Focus:** End-to-End Applied Scenarios, Production Pipelines, Leakage Prevention & Mixed Capstone Review (Questions 91–100)

---

### 91. Question

A junior engineer writes the following workflow for a loan-default `RandomForestClassifier`:

```python
X_imputed = SimpleImputer(strategy="median").fit_transform(X_num)
X_encoded = OneHotEncoder(handle_unknown="ignore").fit_transform(X_cat)
X_all = hstack([X_imputed, X_encoded])

X_train, X_test, y_train, y_test = train_test_split(
    X_all, y, test_size=0.2, stratify=y, random_state=42
)
rf = RandomForestClassifier(n_estimators=200, random_state=42)
rf.fit(X_train, y_train)
```

What data leakage bug exists in this code, and what is the proper fix?

- [ ] **A.** Using `stratify=y` leaks class labels from `y_test` into `X_train`; remove `stratify=y`.
- [ ] **B.** `RandomForestClassifier` should be fitted before `train_test_split` so bootstrap samples cover all rows.
- [ ] **C.** `SimpleImputer(strategy="median")` is invalid for tree models because trees require `strategy="mean"`.
- [ ] **D.** Calling `.fit_transform()` on the full dataset *before* `train_test_split` leaks test-set medians and category vocabularies into training; instead, split raw `(X, y)` first and wrap the `ColumnTransformer` + `RandomForestClassifier` inside a single `Pipeline` so preprocessing fits strictly on `X_train` (and each CV training fold).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `stratify=y` only preserves class proportions across the train/test split; it does not leak test information into model parameters.
- **Option B (Incorrect):** Fitting a classifier before splitting causes total test-set memorization and destroys evaluation integrity.
- **Option C (Incorrect):** Median imputation is completely valid (and often more outlier-robust than mean imputation) for numeric features entering Random Forest.
- **Option D (Correct):** Any stateful preprocessing (`SimpleImputer`, `OneHotEncoder`, `StandardScaler`, feature selectors) must be fit strictly on training data only. Encapsulating `ColumnTransformer` and `RandomForestClassifier` inside a scikit-learn `Pipeline` guarantees zero preprocessing leakage during both train/test evaluation and cross-validation.

</details>

---

### 92. Question

A telecom churn `RandomForestClassifier` achieves a startling `99.4%` test accuracy on its very first run. Suspicious of the unusually high score, the senior ML engineer inspects `feature_importances_` and discovers that one column—`cancellation_ticket_days_ago` (`importance = 0.78`)—dominates the entire model. Checking the data dictionary reveals this column records how many days ago a customer opened a subscription cancellation ticket (populated only *after* the customer decided to cancel).

What problem did the engineer uncover, and what is the correct remediation?

- [ ] **A.** High-cardinality bias — apply `StandardScaler` to `cancellation_ticket_days_ago` and keep it in production.
- [ ] **B.** Target leakage — `cancellation_ticket_days_ago` encodes post-outcome information unavailable at prediction time; drop this column completely, retrain the pipeline, and re-evaluate honest generalization.
- [ ] **C.** Underfitting — increase `n_estimators` to `1,000` so the model achieves `100%` accuracy.
- [ ] **D.** Multicollinearity — duplicate `cancellation_ticket_days_ago` into two columns so its importance splits evenly.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scaling does not fix a leaky feature (and does not affect tree splits anyway); keeping it causes total failure in production when predicting churn *before* customers cancel.
- **Option B (Correct):** Target leakage occurs when an input column directly or indirectly reveals the future outcome that will not exist at scoring time. Removing `cancellation_ticket_days_ago` and retraining restores a valid, deployable churn model.
- **Option C (Incorrect):** `99.4%` accuracy driven by a post-outcome feature is leakage, not underfitting.
- **Option D (Incorrect):** Duplicating a leaky feature only spreads leakage across two columns instead of eliminating it.

</details>

---

### 93. Question

A fintech team builds a `RandomForestClassifier` on `10,000` card transactions where only `2%` (`200` rows) are fraudulent and `98%` (`9,800` rows) are legitimate.

Which two practices are essential for honest evaluation and modeling under this severe class imbalance?

- [ ] **A.** Use `stratify=y` in `train_test_split` (and `StratifiedKFold` during CV) so every train, validation, and test fold preserves the `2%` fraud ratio.
- [ ] **B.** Optimize and report `accuracy_score` as the sole KPI, because `98.0%` test accuracy proves the fraud detector is production-ready.
- [ ] **C.** Evaluate using Precision, Recall, F1, and PR-AUC, and tune the classification decision threshold on `predict_proba()[:, 1]` using a validation set (not `X_test`) to match business fraud-cost trade-offs.
- [ ] **D.** Run SMOTE oversampling on the entire `10,000`-row dataset *before* calling `train_test_split` so both train and test sets are `50/50` balanced.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Stratification prevents random splits from accidentally putting too few (or zero) rare fraud cases into a validation or test fold.
- **Option B (Incorrect):** A trivial dummy classifier predicting `"not fraud"` for every transaction already gets `98.0%` accuracy with `0%` fraud recall—making raw accuracy deeply misleading.
- **Option C (Correct):** Precision, Recall, F1, and PR-AUC directly measure minority-class detection quality, and tuning the probability threshold on a validation fold aligns alerts with business risk without leaking `X_test`.
- **Option D (Incorrect):** Oversampling before splitting leaks synthetic near-duplicates of training fraud cases into `X_test`, creating severely inflated test metrics. Oversampling, if used, must happen *only* inside each training fold.

</details>

---

### 94. Question

A medical screening `RandomForestClassifier` (`n_estimators=200`, pure leaves) evaluates a new patient record: `70` trees vote Positive (`1`) and `130` trees vote Negative (`0`), giving `model.predict_proba(x_patient)[:, 1] = 0.35`.

Because missing a serious disease is far more dangerous than running a follow-up lab test, the clinical team lowers the decision threshold from the scikit-learn default `0.50` to `0.30`.

What class does default `.predict()` output vs. the custom `0.30` threshold rule?

- [ ] **A.** Default `.predict()` outputs `0` (Negative, since `0.35 < 0.50`), whereas the custom threshold outputs `1` (Positive / flag for follow-up, since `0.35 ≥ 0.30`).
- [ ] **B.** Both output `1` (Positive), because `70` trees is more than `50`.
- [ ] **C.** Both output `0` (Negative), because a Random Forest can never override majority vote.
- [ ] **D.** Default `.predict()` outputs `0.35` directly, whereas the custom threshold outputs `0.30`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `70 / 200 = 0.35`. Under default `.predict()` (threshold `0.50`), `0.35 < 0.50 → 0` (Negative). Applying the tuned screening threshold `(probs >= 0.30).astype(int)` yields `0.35 ≥ 0.30 → 1` (Positive), boosting Recall for high-risk medical screening.
- **Option B (Incorrect):** `70` out of `200` is `35%`, not a majority (`> 100` out of `200`).
- **Option C (Incorrect):** Using `predict_proba()[:, 1] >= threshold` is the standard scikit-learn mechanism for customizing binary decision thresholds beyond `0.50`.
- **Option D (Incorrect):** `.predict()` returns discrete class labels (`0` or `1`), while `.predict_proba()` returns class probabilities.

</details>

---

### 95. Question

After training a `Pipeline` consisting of `("prep", pre_plain)` and `("rf", RandomForestClassifier(...))`, an engineer exports the model for a production REST API by running `joblib.dump(pipe.named_steps["rf"], "rf_only.joblib")`—saving only the bare Random Forest estimator without the `prep` `ColumnTransformer`.

Why is saving only `rf_only.joblib` a critical production deployment anti-pattern?

- [ ] **A.** `joblib.dump()` cannot serialize a `Pipeline` object in Python.
- [ ] **B.** Saving the bare Random Forest deletes `model.estimators_` from memory.
- [ ] **C.** Without the fitted `ColumnTransformer` bundled inside the serialized `Pipeline`, production inference cannot reproduce the exact training-time imputation values, one-hot category columns, and feature ordering—causing crashes or silent train-serve skew on raw incoming payloads.
- [ ] **D.** Saving the `Pipeline` makes `RandomForestClassifier` retrain from scratch on every API request.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `joblib.dump(pipe, "churn_pipeline.joblib")` seamlessly serializes the entire scikit-learn `Pipeline` (including all fitted transformers and the Random Forest) as a single artifact.
- **Option B (Incorrect):** `joblib.dump` preserves all fitted attributes of whichever object is passed; the bug is omitting the upstream preprocessing state.
- **Option C (Correct):** Serializing the end-to-end `Pipeline` guarantees that live production requests pass through the exact same fitted imputers, one-hot encoders (`handle_unknown="ignore"`), and column alignment learned during training, eliminating train-serve skew.
- **Option D (Incorrect):** Calling `loaded_pipe.predict(X_new)` only invokes `.transform()` on preprocessing steps and `.predict()` on the frozen forest—it never retrains.

</details>

---

### 96. Question

A retail analytics team trains a `RandomForestRegressor` on weekly store sales from `2022–2025` (where revenue has grown steadily by `+15%` per year) to forecast weekly sales in `2026`.

Which two statements reflect sound time-series forecasting discipline with `RandomForestRegressor`?

- [ ] **A.** Use `train_test_split(..., shuffle=True)` across all `2022–2025` rows so future `2025` weeks help the trees learn `2023` sales patterns accurately.
- [ ] **B.** Split chronologically (e.g., train on `2022–2024`, test on `2025`, or use `TimeSeriesSplit`) so the model never peeks at future observations during training or validation.
- [ ] **C.** Rely on `RandomForestRegressor` alone to extrapolate the `+15%` annual upward trend smoothly to brand-new record-high sales levels in `2026`.
- [ ] **D.** Because `RandomForestRegressor` cannot extrapolate above the maximum historical training target, engineer detrended/growth targets (such as week-over-week or year-over-year percentage change) or pair the forest with a linear trend component.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** Random shuffling across time leaks future information into training folds and produces wildly optimistic validation errors that collapse in real forward-looking forecasting.
- **Option B (Correct):** Chronological splits and `TimeSeriesSplit` respect temporal order and evaluate honest future generalization.
- **Option C (Incorrect):** Tree leaves average historical training targets, so a raw `RandomForestRegressor` flattens out at the `2022–2024` ceiling and systematically under-predicts growing `2026` demand.
- **Option D (Correct):** Predicting stationary residuals/growth rates or combining a trend model with a Random Forest on residuals overcomes the tree extrapolation ceiling cleanly.

</details>

---

### 97. Question

An ML engineer runs `GridSearchCV` over a `Pipeline` containing a `ColumnTransformer` (`"prep"`) and a `RandomForestClassifier` (`"rf"`):

```python
pipe = Pipeline([
    ("prep", pre_plain),
    ("rf", RandomForestClassifier(random_state=42, n_jobs=-1))
])

param_grid = {
    "n_estimators": [100, 300],
    "max_depth": [8, 16]
}

search = GridSearchCV(pipe, param_grid=param_grid, cv=5, scoring="f1")
search.fit(X_train, y_train)
```

Executing `search.fit(X_train, y_train)` immediately raises:
`ValueError: Invalid parameter 'n_estimators' for estimator Pipeline(...)`.

What caused this error, and how do you fix `param_grid`?

- [ ] **A.** `GridSearchCV` does not support `Pipeline` objects; remove the `Pipeline` and tune raw `RandomForestClassifier` directly.
- [ ] **B.** Inside a `Pipeline`, hyperparameter keys must be prefixed with the step name followed by a double underscore (`__`): `"rf__n_estimators"` and `"rf__max_depth"`.
- [ ] **C.** `scoring="f1"` is incompatible with `RandomForestClassifier`; change it to `scoring="r2"`.
- [ ] **D.** `n_estimators` must be spelled `"n_trees"` inside a `Pipeline`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Wrapping `Pipeline` inside `GridSearchCV` is the gold-standard leak-free workflow in scikit-learn.
- **Option B (Correct):** Scikit-learn routes `Pipeline` parameters using `<step_name>__<param_name>` syntax. Because the classifier step is named `"rf"`, the grid keys must be `"rf__n_estimators"` and `"rf__max_depth"`.
- **Option C (Incorrect):** `scoring="f1"` is completely valid for binary classification, whereas `"r2"` is a regression metric.
- **Option D (Incorrect):** The parameter name on `RandomForestClassifier` is always `n_estimators`, never `n_trees`.

</details>

---

### 98. Question

A finalized `RandomForestClassifier` pipeline is evaluated on `100` untouched test customers (`1 = churn`, `0 = stay`), producing the confusion matrix below:

| | Predicted: Stay (`0`) | Predicted: Churn (`1`) |
| :--- | :---: | :---: |
| **Actual: Stay (`0`)** | `TN = 46` | `FP = 4` |
| **Actual: Churn (`1`)** | `FN = 14` | `TP = 36` |

What are the test Precision, Recall, and F1 Score for the positive (`Churn = 1`) class?

- [ ] **A.** `Precision = 0.72`, `Recall = 0.90`, `F1 = 0.80`
- [ ] **B.** `Precision = 0.82`, `Recall = 0.72`, `F1 = 0.77`
- [ ] **C.** `Precision = 0.90`, `Recall = 0.82`, `F1 = 0.86`
- [ ] **D.** `Precision = 0.90`, `Recall = 0.72`, `F1 = 0.80`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** This swaps Precision and Recall (`TP / (TP + FP) = 36 / 40 = 0.90` is Precision, not Recall).
- **Option B (Incorrect):** `0.82` is overall Accuracy (`(36 + 46) / 100 = 0.82`), not Precision.
- **Option C (Incorrect):** Recall divides `TP` by all actual positives (`TP + FN = 36 + 14 = 50`), giving `0.72`, not `0.82`.
- **Option D (Correct):**
  - `Precision = TP / (TP + FP) = 36 / (36 + 4) = 36 / 40 = 0.90`
  - `Recall = TP / (TP + FN) = 36 / (36 + 14) = 36 / 50 = 0.72`
  - `F1 = 2 × (0.90 × 0.72) / (0.90 + 0.72) = 1.296 / 1.62 = 0.80`

</details>

---

### 99. Question

A deployed Iris `RandomForestClassifier` was trained on a `pandas.DataFrame` whose columns were ordered `[sepal_length, sepal_width, petal_length, petal_width]`. During a microservice refactor, a developer sends a single raw 2D NumPy array `[[1.4, 0.2, 5.1, 3.5]]` where the petal measurements were accidentally placed first and the sepal measurements last.

What happens when `model.predict([[1.4, 0.2, 5.1, 3.5]])` executes, and how do production ML pipelines prevent this failure mode?

- [ ] **A.** Scikit-learn inspects the numbers, recognizes that `5.1` looks like a sepal length, and automatically reorders the columns before routing through the trees.
- [ ] **B.** Scikit-learn immediately throws a fatal `ColumnOrderError` and refuses to return any prediction.
- [ ] **C.** Because a raw list/NumPy array carries no column names, the forest silently evaluates `1.4` against `sepal_length` thresholds and `5.1` against `petal_length` thresholds—returning silently corrupted predictions (with only a feature-names warning); passing a schema-validated `DataFrame` with explicit column names prevents silent column-order bugs.
- [ ] **D.** Random Forest is permutation-invariant to column order at inference time because it averages across all features equally.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn never guesses or auto-reorders unnamed numeric arrays; it indexes strictly by position (`col 0`, `col 1`, `col 2`, `col 3`).
- **Option B (Incorrect):** Scikit-learn emits a `UserWarning` about missing valid feature names but still returns a prediction—making this a dangerous silent failure unless caught by schema validation.
- **Option C (Correct):** Passing unnamed arrays relies purely on positional alignment; swapping columns feeds petal values into sepal split thresholds and corrupts predictions. Enforcing a typed input schema (e.g., Pydantic + explicit `DataFrame` column selection/reordering) eliminates silent positional drift.
- **Option D (Incorrect):** Every tree split node references a specific feature index (`feature_idx ≤ threshold`), so column order matters strictly at inference time.

</details>

---

### 100. Question

**Mixed Capstone Review:** Across the full Random Forest curriculum (fundamentals, bagging, feature importances, tuning, regression, preprocessing, explainability, and production pipelines), which three statements are completely accurate?

- [ ] **A.** Random Forest grows independent Decision Trees in parallel using bootstrap row sampling and per-split feature subsampling (`max_features`), aggregating predictions via majority vote / averaged probabilities for classification or arithmetic averaging for regression.
- [ ] **B.** Random Forest skips numeric feature scaling (`pre_plain` is sufficient), still requires encoding string categoricals (`OneHotEncoder`), and must encapsulate all preprocessing inside a `Pipeline` to prevent leakage and train-serve skew.
- [ ] **C.** Random Forest impurity-based `feature_importances_` directly reports signed positive/negative linear slopes like standardized Logistic Regression coefficients, and `RandomForestRegressor` freely extrapolates linear growth trends beyond training target bounds.
- [ ] **D.** Controlling overfitting relies on cross-validated complexity tuning (`max_depth`, `min_samples_leaf`, `max_features`), and when validation F1 ties with a simpler model like Logistic Regression, explainability, asymmetric error costs, and latency serve as principled tie-breakers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** This accurately summarizes the core architecture of both `RandomForestClassifier` and `RandomForestRegressor` (parallel bagging + feature subsampling + task-appropriate aggregation).
- **Option B (Correct):** Tree threshold splits are invariant to numeric scaling (`pre_plain`), still require numeric encoding of strings, and must be bundled in a `Pipeline` for leak-free CV and consistent production serving.
- **Option C (Incorrect):** Both claims are false: `feature_importances_` is unsigned (`≥ 0`) and non-directional (unlike signed logistic coefficients), and `RandomForestRegressor` cannot extrapolate beyond `[min(y_train), max(y_train)]`.
- **Option D (Correct):** Regularizing individual tree complexity prevents memorizing noisy leaves, and disciplined tie-breaking (explainability, business cost alignment, and serving latency) separates production-grade ML engineering from naive leaderboard chasing.

</details>

---
