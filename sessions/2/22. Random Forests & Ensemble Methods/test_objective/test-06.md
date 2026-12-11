# Random Forest Objective Test — Set 06

**Focus:** `feature_importances_` Calculation, Interpretation, Limitations & Comparison with Logistic Coefficients (Questions 51–60)

---

### 51. Question

A simplified 3-tree `RandomForestClassifier` is trained on the Iris dataset. After each individual decision tree normalizes its own impurity-based feature importances (so each tree's importances sum to `1.00`), the feature `petal length (cm)` receives the following scores across the three trees:

```rust
Tree 1 → 0.42
Tree 2 → 0.51
Tree 3 → 0.39
```

How does scikit-learn compute the forest-level `feature_importances_` score for `petal length (cm)`, and what value does it produce?

- [ ] **A.** It takes the maximum across all trees, yielding `0.51`.
- [ ] **B.** It averages the normalized per-tree importances across all trees in the ensemble, yielding `(0.42 + 0.51 + 0.39) / 3 = 0.44`.
- [ ] **C.** It sums the raw scores across all trees without dividing by the number of trees, yielding `1.32`.
- [ ] **D.** It takes the median of the three trees' scores and multiplies by `100`, yielding `42.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Using only the single highest-scoring tree would ignore the remaining trees and allow one outlier tree to dominate feature ranking.
- **Option B (Correct):** In scikit-learn, each tree computes its normalized Mean Decrease in Impurity (MDI) per feature, and the Random Forest's `feature_importances_` is the arithmetic mean across all `n_estimators` trees: `(0.42 + 0.51 + 0.39) / 3 = 1.32 / 3 = 0.44`.
- **Option C (Incorrect):** Summing without averaging would violate the normalization invariant that `sum(model.feature_importances_) = 1.0`.
- **Option D (Incorrect):** Scikit-learn computes the mean (not the median) and reports proportions in `[0, 1]` rather than percentages scaled by `100`.

</details>

---

### 52. Question

Inside one tree of a Random Forest trained on `N_total = 200` samples, an internal node holding `N_node = 100` samples has a Gini impurity of `0.50`. Splitting this node on `tenure_months` produces two child nodes:

| Child Node | Sample Count | Gini Impurity |
| :--- | :---: | :---: |
| Left child (`tenure_months ≤ 12`) | `60` | `0.20` |
| Right child (`tenure_months > 12`) | `40` | `0.15` |

Using the standard node-weighted impurity decrease formula:
`ΔI_weighted = (N_node / N_total) × [Gini_parent − ((N_left / N_node) × Gini_left + (N_right / N_node) × Gini_right)]`

What sample-weighted impurity decrease does this single split contribute to `tenure_months`?

- [ ] **A.** `0.32`
- [ ] **B.** `0.18`
- [ ] **C.** `0.35`
- [ ] **D.** `0.16`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `0.32` is the *unweighted* impurity decrease at this node (`0.50 − 0.18 = 0.32`), forgetting to weight by the fraction of training samples reaching the node (`N_node / N_total = 100 / 200 = 0.50`).
- **Option B (Incorrect):** `0.18` is the weighted average Gini impurity of the two child nodes (`(60/100) × 0.20 + (40/100) × 0.15 = 0.12 + 0.06 = 0.18`), not the impurity *decrease*.
- **Option C (Incorrect):** `0.35` is simply `0.50 − 0.15`, ignoring both the left child's impurity and the sample-count weights.
- **Option D (Correct):** First compute the weighted child impurity: `(60/100) × 0.20 + (40/100) × 0.15 = 0.12 + 0.06 = 0.18`. The node's impurity reduction is `0.50 − 0.18 = 0.32`. Weighting by the proportion of total samples at this node (`100 / 200 = 0.50`) gives `0.50 × 0.32 = 0.16`.

</details>

---

### 53. Question

A telecom analytics team fits a `RandomForestClassifier` to predict customer churn (`1 = churn`, `0 = stay`) and inspects `model.feature_importances_`:

| Feature | `feature_importances_` |
| :--- | :---: |
| `contract_monthly` | `0.38` |
| `tenure_months` | `0.29` |
| `monthly_charges` | `0.21` |
| `support_calls` | `0.12` |

Which two interpretations are accurately supported by this table?

- [ ] **A.** Together, `contract_monthly` and `tenure_months` account for `67%` (`0.67`) of the total normalized impurity reduction across the forest.
- [ ] **B.** Increasing `tenure_months` by `1` month increases a customer's probability of churning by `29%`.
- [ ] **C.** Every score is non-negative (`≥ 0`) and the scores sum to `1.00`, ranking how strongly each feature contributed to splits without indicating whether it raises or lowers churn risk.
- [ ] **D.** Because `support_calls` has the lowest score (`0.12`), more support calls must decrease churn risk.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Adding the top two normalized scores yields `0.38 + 0.29 = 0.67` (`67%`), meaning two-thirds of the forest's weighted impurity decrease came from splits on `contract_monthly` and `tenure_months`.
- **Option B (Incorrect):** `feature_importances_` is not a regression slope and carries no direction; in telecom churn, longer `tenure_months` typically *reduces* churn risk rather than increasing it by `29%`.
- **Option C (Correct):** Mean Decrease in Impurity (MDI) scores are strictly non-negative, normalized to sum to `1.00` (`0.38 + 0.29 + 0.21 + 0.12 = 1.00`), and measure relative split utility rather than directional effect.
- **Option D (Incorrect):** A smaller positive importance (`0.12`) means `support_calls` contributed less total impurity reduction than the other three features; it does not mean a negative directional relationship with churn.

</details>

---

### 54. Question

A fraud detection team accidentally leaves a high-cardinality random identifier column (`session_token_num`, containing `10,000` unique random integers with zero real relationship to fraud) inside `X_train` when fitting an unconstrained `RandomForestClassifier`. When they inspect `model.feature_importances_`, `session_token_num` ranks #2 with an importance of `0.24`.

Why does impurity-based `feature_importances_` (MDI) exhibit this bias toward high-cardinality features?

- [ ] **A.** High-cardinality continuous or unique-value features offer thousands of candidate split thresholds, giving deep trees many chances to find accidental splits that lower training-set impurity and inflate MDI.
- [ ] **B.** Scikit-learn automatically multiplies a feature's importance by its number of unique values after training.
- [ ] **C.** Binary features (`0`/`1`) are mathematically banned from contributing to Gini impurity reduction.
- [ ] **D.** Random Forest only evaluates categorical features at leaf nodes, leaving numeric IDs to own the root node.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A well-known limitation of impurity-based feature importance (MDI) is its bias toward continuous and high-cardinality variables. Because `session_token_num` has thousands of distinct split points, deep trees can repeatedly carve off small training subsets to reduce in-sample Gini impurity purely by chance, inflating its training-based MDI score even though it is pure noise.
- **Option B (Incorrect):** Scikit-learn does not multiply importance by cardinality; the inflation emerges naturally from greedy split search on training data.
- **Option C (Incorrect):** Binary features regularly produce massive impurity reductions when they carry real predictive signal (such as `contract_monthly`).
- **Option D (Incorrect):** Random Forest considers both encoded categorical indicators and numeric columns at every split (subject to `max_features`).

</details>

---

### 55. Question

A credit-risk analyst trains a `RandomForestClassifier` using `annual_income` alongside 8 other features and records `annual_income` importance = `0.48`. Next, the analyst adds a perfectly collinear duplicate column `monthly_income` (`annual_income / 12`) and retrains the exact same forest. Now `annual_income` shows importance `0.23` and `monthly_income` shows `0.25`.

Why did `annual_income`'s reported importance drop roughly in half even though its true predictive signal did not weaken?

- [ ] **A.** Dividing by `12` changed the scale of income, which broke Gini splitting on `annual_income`.
- [ ] **B.** Adding a second income column caused the Random Forest to stop splitting on income altogether.
- [ ] **C.** Because both collinear columns carry identical predictive information, trees alternate between splitting on `annual_income` and `monthly_income` across bootstrap samples and `max_features` subsets, diluting their shared `0.48` importance across both columns.
- [ ] **D.** Scikit-learn detects collinearity and applies an L1 penalty that halves both importances.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Tree splits are completely invariant to positive scaling (`annual_income / 12` produces the exact same rank order as `annual_income`).
- **Option B (Incorrect):** Combined, the two income columns still hold `0.23 + 0.25 = 0.48` of the total importance, proving the forest still splits on income just as heavily.
- **Option C (Correct):** Under collinearity, correlated predictors act as interchangeable substitutes. Whenever a tree splits on `monthly_income`, `annual_income` is no longer needed for that split—so their combined importance (`0.48`) gets split roughly `50/50` (`0.23` and `0.25`), which can make strongly predictive correlated features appear less important individually.
- **Option D (Incorrect):** Random Forest does not apply L1 regularization to feature importances.

</details>

---

### 56. Question

An ML engineer wants to audit whether the top features reported by `model.feature_importances_` genuinely drive out-of-sample generalization, so they run `sklearn.inspection.permutation_importance(model, X_val, y_val, n_repeats=10, random_state=42)`.

Which two statements accurately compare validation-set `permutation_importance` with built-in impurity-based `feature_importances_` (MDI)?

- [ ] **A.** Built-in `feature_importances_` is always computed on `X_test`, whereas `permutation_importance` can only run on `X_train`.
- [ ] **B.** Validation-set `permutation_importance` measures the actual drop in a chosen validation metric (e.g., F1 or accuracy) when a feature's values are randomly shuffled, avoiding training-set memorization bias.
- [ ] **C.** `permutation_importance` is guaranteed to be strictly positive (`> 0`) for every feature in the dataset.
- [ ] **D.** A noisy high-cardinality column that looks falsely important under training MDI will typically score near `0` (or slightly negative) under validation `permutation_importance`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** The opposite is true—built-in MDI `feature_importances_` is computed strictly from training-time splits (`X_train`), whereas `permutation_importance` can (and should) be evaluated on a held-out validation set (`X_val, y_val`).
- **Option B (Correct):** Shuffling a genuinely predictive feature breaks its relationship with `y_val` and causes validation score to drop sharply; the magnitude of that drop directly reflects out-of-sample predictive utility.
- **Option C (Incorrect):** Permutation importance can be `0` (if shuffling has no effect) or slightly negative (if random shuffling accidentally removes noise and nudges validation score slightly upward).
- **Option D (Correct):** Because a random ID column does not help generalize to `X_val`, shuffling it does not hurt validation performance, immediately exposing the high-cardinality training MDI artifact.

</details>

---

### 57. Question

A hospital's clinical board asks the data science team for a readmission risk model that can answer two stakeholder questions directly from the fitted parameters:
1. *Which patient biomarkers are the strongest drivers of readmission?*
2. *Does a higher value of each biomarker push readmission risk UP or DOWN, and by how much?*

How do standardized `LogisticRegression` coefficients compare with `RandomForestClassifier.feature_importances_` for answering these two questions?

- [ ] **A.** Random Forest `feature_importances_` directly outputs signed positive/negative slopes per biomarker, whereas Logistic Regression only outputs unsigned rankings.
- [ ] **B.** Standardized Logistic Regression coefficients provide both exact direction (`+` increases log-odds, `−` decreases log-odds) and comparable per-standard-deviation magnitude, whereas Random Forest `feature_importances_` only ranks non-negative split contributions without giving direction.
- [ ] **C.** Neither model can identify which features are most influential.
- [ ] **D.** Both models produce identical numbers summing to `1.0` for every biomarker.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the two models; Random Forest `feature_importances_` is strictly non-negative and unsigned, while Logistic Regression outputs signed coefficients.
- **Option B (Correct):** When inputs are standardized (`StandardScaler`), Logistic Regression coefficients directly reveal both strength (`|coef|`) and sign (`+` vs `−`) on log-odds. Random Forest `feature_importances_` tells you *which* biomarkers the trees relied on most to reduce impurity, but cannot tell you whether higher values raise or lower risk without extra tools (like partial dependence or SHAP).
- **Option C (Incorrect):** Both models provide global feature influence information—standardized `|coef|` for Logistic Regression and `feature_importances_` (or permutation importance) for Random Forest.
- **Option D (Incorrect):** Logistic coefficients can be negative, zero, or greater than `1.0` and do not sum to `1.0`.

</details>

---

### 58. Question

An ML engineer fits a scikit-learn `Pipeline` containing a `ColumnTransformer` (named `"prep"`, which one-hot encodes 2 categorical columns into 8 binary columns and passes through 3 numeric columns) followed by a `RandomForestClassifier` (named `"rf"`). Afterward, they run:

```python
importances = pipe.named_steps["rf"].feature_importances_
for name, score in zip(X_train.columns, importances):
    print(f"{name}: {score:.3f}")
```

`X_train` has `5` raw columns, while `importances` has length `11`.

What bug exists in this code, and how should it be fixed?

- [ ] **A.** `RandomForestClassifier` should not be placed inside a `Pipeline` if you want to inspect `feature_importances_`.
- [ ] **B.** `importances` has length `11` because `n_estimators` was set to `11`.
- [ ] **C.** `zip()` automatically merges the 8 one-hot dummy importances back into their original 2 categorical column names.
- [ ] **D.** `zip(X_train.columns, importances)` silently pairs only the first `5` transformed importances with mismatched raw names and drops the remaining `6`; instead, retrieve the `11` transformed column names using `pipe.named_steps["prep"].get_feature_names_out()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Placing `RandomForestClassifier` inside a `Pipeline` is best practice; `pipe.named_steps["rf"].feature_importances_` works cleanly once paired with transformed feature names.
- **Option B (Incorrect):** The length of `feature_importances_` equals `n_features_in_` (`8` one-hot columns + `3` numeric columns = `11`), not `n_estimators`.
- **Option C (Incorrect):** Python's `zip()` simply stops at the shortest iterable (`len = 5`) and aligns positions blindly without grouping dummy variables.
- **Option D (Correct):** Because `ColumnTransformer` expanded `5` raw columns into `11` encoded features, `zip(X_train.columns, importances)` mismatches labels and truncates 6 features. Calling `pipe.named_steps["prep"].get_feature_names_out()` returns all `11` encoded feature names in exact order.

</details>

---

### 59. Question

Before final normalization, a single decision tree records the following unnormalized weighted impurity decreases across four features:

| Feature | Unnormalized Weighted Impurity Decrease |
| :--- | :---: |
| `f1` | `0.20` |
| `f2` | `0.12` |
| `f3` | `0.08` |
| `f4` | `0.00` |

What are the normalized `feature_importances_` values for `f1`, `f2`, `f3`, and `f4`?

- [ ] **A.** `f1 = 0.50`, `f2 = 0.30`, `f3 = 0.20`, `f4 = 0.00`
- [ ] **B.** `f1 = 0.20`, `f2 = 0.12`, `f3 = 0.08`, `f4 = 0.60`
- [ ] **C.** `f1 = 0.40`, `f2 = 0.30`, `f3 = 0.20`, `f4 = 0.10`
- [ ] **D.** `f1 = 0.50`, `f2 = 0.25`, `f3 = 0.25`, `f4 = 0.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sum the unnormalized decreases: `0.20 + 0.12 + 0.08 + 0.00 = 0.40`. Divide each feature's score by `0.40`: `f1 = 0.20 / 0.40 = 0.50`, `f2 = 0.12 / 0.40 = 0.30`, `f3 = 0.08 / 0.40 = 0.20`, and `f4 = 0.00 / 0.40 = 0.00`. They sum cleanly to `1.00`.
- **Option B (Incorrect):** A feature that was never split on (`0.00` impurity decrease) receives `0.00` normalized importance, never the residual `1 − 0.40 = 0.60`.
- **Option C (Incorrect):** Assigning `0.10` to `f4` invents importance for a feature that produced zero impurity reduction.
- **Option D (Incorrect):** `0.12 / 0.40 = 0.30` and `0.08 / 0.40 = 0.20`, not `0.25` and `0.25`.

</details>

---

### 60. Question

On a customer retention dataset, a standardized `LogisticRegression` model assigns `age` a near-zero coefficient (`−0.04`), suggesting `age` barely matters linearly. Yet a `RandomForestClassifier` trained on the exact same features ranks `age` as the #2 most important variable (`feature_importances_ = 0.28`).

Which three explanations could plausibly account for this discrepancy between Logistic Regression and Random Forest?

- [ ] **A.** `age` has a strong non-linear U-shaped relationship with churn (both very young and retired customers churn heavily while middle-aged customers stay), so positive and negative linear slopes cancel out in Logistic Regression while trees split easily on both tails.
- [ ] **B.** Random Forest automatically converts Logistic Regression log-odds into squared polynomials before computing Gini impurity.
- [ ] **C.** `age` participates in a strong interaction with another variable (e.g., `plan_type`), which nested decision tree splits capture naturally while a main-effects-only Logistic Regression misses.
- [ ] **D.** `age` has high cardinality (many unique integer values), so deep unregularized trees may be overfitting training splits on `age` and inflating training MDI—a possibility that should be verified with validation-set permutation importance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** A U-shaped or thresholded non-linear pattern can have nearly zero net linear slope, causing Logistic Regression to assign a near-zero coefficient while trees easily isolate both high-risk tails (`age ≤ 23` and `age ≥ 65`).
- **Option B (Incorrect):** Random Forest does not compute logistic log-odds or construct squared polynomials; it performs axis-aligned threshold splits based on impurity reduction.
- **Option C (Correct):** Decision trees naturally model conditional interactions (e.g., splitting on `plan_type` and then splitting on `age` differently inside each branch), giving `age` high importance even when its overall linear main effect is near zero.
- **Option D (Correct):** Because continuous/high-cardinality columns like `age` can be favored by training-set MDI in deep trees, confirming whether `age` retains high importance under validation `permutation_importance` distinguishes genuine non-linear signal from overfitting inflation.

</details>

---
