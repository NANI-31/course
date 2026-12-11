# Decision Trees Objective Test — Set 08

**Focus:** Scikit-Learn `DecisionTreeClassifier` & `DecisionTreeRegressor` API, `predict_proba`, `feature_importances_` & Debugging (Questions 71–80)

---

### 71. Question

A test sample routed through a trained 3-class `DecisionTreeClassifier` (classes `[0, 1, 2]`) arrives at a leaf node whose training class count vector is `value = [15, 35, 0]`.

What do `clf.predict_proba(x)` and `clf.predict(x)` return for this sample?

- [ ] **A.** `predict_proba`: `[0.15, 0.35, 0.50]`; `predict`: `2`
- [ ] **B.** `predict_proba`: `[0.30, 0.70, 0.00]`; `predict`: `1`
- [ ] **C.** `predict_proba`: `[0.33, 0.67, 0.00]`; `predict`: `1`
- [ ] **D.** `predict_proba`: `[15.0, 35.0, 0.0]`; `predict`: `35`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Raw counts are divided by the leaf's total sample count (`50`), not by `100`, and Class `2` has `0` training samples in this leaf, not `50%`.
- **Option B (Correct):** Total samples in the leaf = `15 + 35 + 0 = 50`. The empirical class probabilities are `15/50 = 0.30`, `35/50 = 0.70`, and `0/50 = 0.00`. `predict` returns the argmax class label, which is `1`.
- **Option C (Incorrect):** `15/50 = 0.30` and `35/50 = 0.70`, not `0.33` and `0.67`.
- **Option D (Incorrect):** `predict_proba` normalizes counts into probabilities summing to `1.0`, and `predict` outputs the class index (`1`), not the count (`35`).

</details>

---

### 72. Question

A leaf node in a `DecisionTreeRegressor` contains `5` training rows whose target values are `[10, 12, 14, 14, 50]`.

What value does this leaf predict under `criterion="squared_error"` (default) versus `criterion="absolute_error"`?

- [ ] **A.** `squared_error` predicts `20.0` (the mean); `absolute_error` predicts `14.0` (the median).
- [ ] **B.** `squared_error` predicts `14.0` (the median); `absolute_error` predicts `20.0` (the mean).
- [ ] **C.** Both criteria predict `20.0` because regression leaves always output the arithmetic mean.
- [ ] **D.** `squared_error` predicts `14.0` (the mode); `absolute_error` predicts `10.0` (the minimum).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The constant that minimizes squared error (L2 loss) in a leaf is the **mean**: `(10 + 12 + 14 + 14 + 50) / 5 = 100 / 5 = 20.0`. The constant that minimizes absolute error (L1 loss) is the **median** of the sorted values `[10, 12, 14, 14, 50]`, which is `14.0`.
- **Option B (Incorrect):** This reverses L2 (mean) and L1 (median) optimal estimators.
- **Option C (Incorrect):** `DecisionTreeRegressor` matches its leaf summary statistic to the chosen loss criterion; under `"absolute_error"`, leaves output the median, not the mean.
- **Option D (Incorrect):** Regression trees do not predict the mode or the minimum.

</details>

---

### 73. Question

A retail analyst trains a `DecisionTreeRegressor` on historical monthly sales from `2016` to `2023`, where sales grew linearly from `100` to `500` thousand units. When the analyst queries the model for `2025`, `2026`, and `2027`, the model outputs the exact same constant prediction (`485` thousand units) for all three future years.

Why does this happen?

- [ ] **A.** Because `DecisionTreeRegressor` automatically freezes predictions after `2023` whenever it detects a calendar year column.
- [ ] **B.** Because `max_depth` was set too high, forcing all future years into the root node.
- [ ] **C.** Because every leaf in a decision tree predicts a constant summary statistic (mean/median) of the training targets inside that leaf, so a decision tree cannot extrapolate trends outside the training target range.
- [ ] **D.** Because `DecisionTreeRegressor` clips all outputs at `500` by default.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Decision trees treat `year` as an ordinary numeric feature without any special calendar-freezing logic.
- **Option B (Incorrect):** Future years do not stop at the root; they traverse all the way down to the rightmost leaf (`year > 2022.5`).
- **Option C (Correct):** All years beyond the largest training split threshold land in the rightmost leaf, which outputs the constant mean of the training observations in that leaf (`485`). Unlike linear regression, decision trees produce piecewise-constant step functions and cannot extrapolate linearly beyond observed training `y` values.
- **Option D (Incorrect):** There is no hard-coded `500` cap; the ceiling is simply the maximum leaf average present in the training data.

</details>

---

### 74. Question

A data scientist inspects `clf.feature_importances_` (Mean Decrease in Impurity, or MDI) after fitting a `DecisionTreeClassifier` on a customer dataset.

Which three statements about `feature_importances_` are accurate?

- [ ] **A.** For any fitted tree that performs at least one split, the entries of `clf.feature_importances_` are non-negative and sum to `1.0`.
- [ ] **B.** Each feature's importance equals its normalized share of total sample-weighted impurity reduction across all nodes that split on that feature.
- [ ] **C.** If a feature has `feature_importances_ == 0.0`, it is mathematically guaranteed to have zero correlation with the target variable.
- [ ] **D.** High-cardinality continuous features can receive inflated MDI scores because they expose many candidate split points that can fit training noise.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Scikit-learn normalizes raw feature impurity reductions by their total sum, ensuring all values lie in `[0, 1]` and sum to `1.0` (unless the tree has zero splits, in which case all importances are `0.0`).
- **Option B (Correct):** At every decision node `t`, the weighted impurity drop `(N_t / N) × (I_t − (N_L/N_t)I_L − (N_R/N_t)I_R)` is credited to the splitting feature, then normalized across all features.
- **Option C (Incorrect):** A feature strongly correlated with `y` can still get `0.0` importance if another collinear feature wins every split by a tiny margin and absorbs all the credit.
- **Option D (Correct):** Because MDI is computed on the training set and continuous/high-cardinality columns offer far more candidate thresholds than binary columns, they can appear disproportionately important; permutation importance on a validation set avoids this bias.

</details>

---

### 75. Question

A small `DecisionTreeClassifier` trained on `N = 100` samples contains only **two** decision nodes (all other nodes are leaves):

- **Root node** (`N_t = 100`, splits on `feature_A`): parent Gini = `0.50`, weighted child Gini = `0.32`.
- **Left child** (`N_t = 50`, splits on `feature_B`): parent Gini = `0.36`, weighted child Gini = `0.24`.
- **Right child** is a leaf (no split).

What exact values will `clf.feature_importances_` report for `[feature_A, feature_B]`?

- [ ] **A.** `[0.60, 0.40]`
- [ ] **B.** `[0.50, 0.50]`
- [ ] **C.** `[0.67, 0.33]`
- [ ] **D.** `[0.75, 0.25]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `[0.60, 0.40]` comes from ignoring node sample weights (`0.18 / (0.18 + 0.12) = 0.18 / 0.30 = 0.60`), forgetting to weight `feature_B`'s split by `50 / 100 = 0.50`.
- **Option B (Incorrect):** Importance is weighted by impurity reduction and node sample fraction, not by simply counting how many nodes each feature appeared in (`1` vs `1`).
- **Option C (Incorrect):** Neither raw nor weighted impurity drops yield a `2:1` ratio (`0.67` vs `0.33`).
- **Option D (Correct):** Compute weighted impurity decrease per node:
  - `feature_A`: `(100 / 100) × (0.50 − 0.32) = 1.0 × 0.18 = 0.18`.
  - `feature_B`: `(50 / 100) × (0.36 − 0.24) = 0.5 × 0.12 = 0.06`.
  - Total = `0.18 + 0.06 = 0.24`.
  - Normalized importances: `feature_A = 0.18 / 0.24 = 0.75`, `feature_B = 0.06 / 0.24 = 0.25`.

</details>

---

### 76. Question

A junior engineer runs the following evaluation script on a binary classification problem (`y` contains `0` and `1`) and hits a `ValueError` on the last line:

```python
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import roc_auc_score

clf = DecisionTreeClassifier(max_depth=4, random_state=42)
clf.fit(X_train, y_train)
probs = clf.predict_proba(X_test)
auc = roc_auc_score(y_test, probs)
```

What caused the error, and how should the code be fixed?

- [ ] **A.** `DecisionTreeClassifier` does not support `predict_proba`; replace it with `clf.decision_function(X_test)`.
- [ ] **B.** `clf.predict_proba(X_test)` returns a 2D array of shape `(n_samples, 2)` for binary targets; pass only the positive-class column `probs[:, 1]` to `roc_auc_score`.
- [ ] **C.** `roc_auc_score` requires hard integer predictions from `clf.predict(X_test)` instead of probabilities.
- [ ] **D.** `max_depth=4` is too small to compute ROC-AUC; set `max_depth=None`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `DecisionTreeClassifier` does implement `predict_proba` (and does **not** implement `decision_function`).
- **Option B (Correct):** For binary classification, `predict_proba(X_test)` returns two columns `[P(y=0), P(y=1)]`. `roc_auc_score` expects a 1D score array for binary targets, so passing `probs[:, 1]` fixes the shape mismatch error.
- **Option C (Incorrect):** Passing hard `0/1` labels from `predict()` collapses the ROC curve to a single threshold point and understates true ranking quality; `roc_auc_score` is designed for continuous probability scores (`probs[:, 1]`).
- **Option D (Incorrect):** ROC-AUC works for any tree depth; depth has nothing to do with the 2D array `ValueError`.

</details>

---

### 77. Question

A fraud dataset contains `98%` legitimate transactions (`Class 0`) and `2%` fraudulent transactions (`Class 1`). An engineer fits `DecisionTreeClassifier(max_depth=5, class_weight="balanced")`.

What does `class_weight="balanced"` do internally during training and prediction?

- [ ] **A.** It assigns per-sample weights inversely proportional to class frequency (`N / (2 × N_c)`), up-weighting minority-class errors in both node impurity calculations and leaf probability/class decisions without duplicating rows in memory.
- [ ] **B.** It randomly deletes `96%` of the legitimate rows from `X_train` before building the tree.
- [ ] **C.** It synthesizes artificial fraud rows via SMOTE interpolation inside `fit()`.
- [ ] **D.** It forces every leaf node to contain an exact `50/50` count of legitimate and fraudulent training rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `class_weight="balanced"` computes weight `w_c = N / (K × N_c)` (`≈ 0.51` for legitimate, `25.0` for fraud). Every split's weighted Gini/Entropy and every leaf's weighted vote use these weights, focusing splits on separating rare fraud cases without discarding majority data or duplicating memory.
- **Option B (Incorrect):** No training rows are deleted; all rows remain active with adjusted weights.
- **Option C (Incorrect):** `DecisionTreeClassifier` never generates synthetic SMOTE observations.
- **Option D (Incorrect):** Leaves are not forced to have `50/50` raw row counts; rather, each minority row carries heavier weight when evaluating purity and majority class.

</details>

---

### 78. Question

An analyst trains `DecisionTreeClassifier()` twice on the exact same `X_train` and `y_train` without passing `random_state` and notices slightly different tree depths and validation scores across the two runs.

Which three reasons explain why `DecisionTreeClassifier` can exhibit non-determinism when `random_state=None`?

- [ ] **A.** Even with `max_features=None` (default), scikit-learn randomly permutes the feature search order at every split to break exact impurity-gain ties without favoring earlier columns.
- [ ] **B.** `DecisionTreeClassifier` initializes random neural weights and optimizes them with mini-batch stochastic gradient descent.
- [ ] **C.** When `max_features` is set to `"sqrt"`, `"log2"`, or a fraction `< 1.0`, a random subset of candidate features is sampled at each node.
- [ ] **D.** When `splitter="random"` is configured, the tree draws random candidate split thresholds for each feature rather than exhaustively testing all midpoints.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** To prevent systematic bias toward column index `0` whenever two features produce identical impurity reduction, scikit-learn shuffles feature evaluation order at each node using its RNG.
- **Option B (Incorrect):** Decision trees are non-parametric recursive partitioners and never use neural weights or stochastic gradient descent.
- **Option C (Correct):** Subsampling features at every node relies directly on the internal random number generator.
- **Option D (Correct):** `splitter="random"` (used in Extra-Trees and available in `DecisionTreeClassifier`) selects random thresholds per feature, making `random_state` essential for reproducibility.

</details>

---

### 79. Question

After fitting a binary `DecisionTreeClassifier`, you check `clf.get_n_leaves()` and receive `12`.

What must `clf.tree_.node_count` (the total number of nodes in the fitted tree) equal?

- [ ] **A.** `12`
- [ ] **B.** `24`
- [ ] **C.** `23`
- [ ] **D.** `13`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `12` counts only the terminal leaf nodes, omitting all internal decision nodes and the root.
- **Option B (Incorrect):** A full binary tree always has an **odd** total node count (`2L − 1`), never an even number like `24`.
- **Option C (Correct):** In every full binary tree (where every internal node has exactly `2` children), if there are `L` leaves, there are `L − 1` internal nodes, giving `node_count = L + (L − 1) = 2L − 1`. For `L = 12`, `node_count = 2 × 12 − 1 = 23`.
- **Option D (Incorrect):** `13` would imply only `1` internal node (the root), which can only yield `2` leaves, not `12`.

</details>

---

### 80. Question

An engineer fits an unpruned `DecisionTreeClassifier(max_depth=None, min_samples_leaf=1)` on a noisy loan-default dataset and calls `clf.predict_proba(X_test)`. Almost every single row returns `[1.0, 0.0]` or `[0.0, 1.0]`, resulting in an awful Brier score and log-loss despite decent accuracy.

Which two statements correctly diagnose and fix this probability-calibration issue?

- [ ] **A.** `predict_proba` in `DecisionTreeClassifier` is only an alias for `predict` and can never output values between `0.0` and `1.0`.
- [ ] **B.** Because the unpruned tree grows until every leaf is `100%` pure on `X_train` (`Gini = 0`), every leaf's empirical class fraction is literally `0.0` or `1.0`, creating wildly overconfident probabilities.
- [ ] **C.** Regularizing the tree (`min_samples_leaf`, `max_depth`, or `ccp_alpha`) creates larger, mixed leaves with smoother probability estimates, and post-hoc calibration (`CalibratedClassifierCV`) can further improve probability quality.
- [ ] **D.** Wrapping the tree in a `Pipeline` with `StandardScaler` will convert `[0.0, 1.0]` leaf probabilities into smooth continuous probabilities.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** `predict_proba` returns exact leaf class proportions (e.g., `[0.28, 0.72]`) whenever a leaf contains mixed classes.
- **Option B (Correct):** Pure training leaves (`[k, 0]` or `[0, k]`) necessarily yield empirical probabilities of `1.0` or `0.0`. Because an overconfident `1.0` prediction that turns out wrong incurs infinite/huge log-loss penalty, unpruned trees are notoriously poorly calibrated.
- **Option C (Correct):** Enforcing larger leaves (e.g., `min_samples_leaf=20`) or pruning with `ccp_alpha` yields non-degenerate class fractions, and isotonic or sigmoid calibration via `CalibratedClassifierCV` refines them further.
- **Option D (Incorrect):** Scaling numeric features does not alter a decision tree's splits or leaf purities at all.

</details>

---
