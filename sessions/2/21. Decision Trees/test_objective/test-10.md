# Decision Trees Objective Test — Set 10

**Focus:** End-to-End Applied Scenarios, Edge Cases & Mixed Decision Tree Capstone Review (Questions 91–100)

---

### 91. Question

A data science team randomly removes just `3%` of the rows from `X_train` and retrains an unpruned `DecisionTreeClassifier`. When they compare the two trees side by side, even the **root split feature** has changed, and almost every downstream branch looks completely different.

Which fundamental property of CART decision trees explains this behavior?

- [ ] **A.** Decision trees are high-bias, low-variance models whose predictions barely change when data changes.
- [ ] **B.** Removing `3%` of the rows invalidates Gini impurity and forces scikit-learn to switch to random splits.
- [ ] **C.** Greedy top-down hierarchical splitting makes a single decision tree high-variance (unstable): a small data perturbation can flip a close root split, cascading into completely different subtrees below.
- [ ] **D.** `DecisionTreeClassifier` always selects a brand-new root feature each time `.fit()` is called, regardless of the data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Unpruned decision trees are the exact opposite: low-bias, **high-variance** models.
- **Option B (Incorrect):** Gini impurity remains valid and deterministic; the tree is still performing greedy optimal splits on the slightly altered training set.
- **Option C (Correct):** Because every child split depends strictly on the parent partition above it, a tiny shift in training rows that swaps two close root-split contenders changes the entire hierarchy underneath. This structural instability is the core motivation behind bagging and Random Forests.
- **Option D (Incorrect):** On the exact same dataset with a fixed `random_state`, `.fit()` reproduces the exact same root split every time.

</details>

---

### 92. Question

A `DecisionTreeRegressor(criterion="squared_error")` evaluates a candidate split on a parent node containing `4` training samples with target values `y = [4, 4, 10, 10]` (parent mean = `7.0`, parent MSE = `9.0`).

The candidate split produces:
- **Left child (`3` samples):** `y = [4, 4, 10]`
- **Right child (`1` sample):** `y = [10]`

What are the weighted child MSE and the MSE (variance) reduction of this split?

- [ ] **A.** Weighted child MSE = `8.0`; Variance reduction = `1.0`
- [ ] **B.** Weighted child MSE = `6.0`; Variance reduction = `3.0`
- [ ] **C.** Weighted child MSE = `4.0`; Variance reduction = `5.0`
- [ ] **D.** Weighted child MSE = `0.0`; Variance reduction = `9.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `8.0` is the MSE of the left child alone, forgetting to weight by `3/4` and combine with the right child (`0.0` weighted by `1/4`).
- **Option B (Correct):** Compute each child's MSE:
  - Left child `[4, 4, 10]`: mean = `(4 + 4 + 10) / 3 = 6.0`. Squared errors: `(4 − 6)² + (4 − 6)² + (10 − 6)² = 4 + 4 + 16 = 24`. `MSE(left) = 24 / 3 = 8.0`.
  - Right child `[10]`: mean = `10.0`, so `MSE(right) = 0.0`.
  - Weighted child MSE = `(3/4) × 8.0 + (1/4) × 0.0 = 6.0`.
  - Variance (MSE) reduction = `9.0 − 6.0 = 3.0`.
- **Option C (Incorrect):** `4.0` results from averaging `8.0` and `0.0` with equal `50/50` weights instead of the actual `3/4` and `1/4` sample weights.
- **Option D (Incorrect):** `0.0` weighted MSE would only occur for the cleaner split `[4, 4]` vs `[10, 10]`, not for `[4, 4, 10]` vs `[10]`.

</details>

---

### 93. Question

A hospital builds a binary `DecisionTreeClassifier` to screen patients for a high-risk sepsis condition (`Class 1`). Missing a true sepsis case (False Negative) is `10×` more costly than triggering an extra blood test (False Positive).

What is the strongest deployment adjustment using the trained tree's outputs?

- [ ] **A.** Regularize the tree (`min_samples_leaf`, `ccp_alpha`) so leaf probabilities are well-behaved, then use `clf.predict_proba(X)[:, 1]` with a lower decision threshold (e.g., `0.15`–`0.25`) tuned on a validation cost / Precision-Recall curve instead of the default `0.50` threshold in `clf.predict(X)`.
- [ ] **B.** Keep an unpruned `max_depth=None` tree and raise the decision threshold from `0.50` to `0.95` to catch more sepsis cases.
- [ ] **C.** Switch from `DecisionTreeClassifier` to `DecisionTreeRegressor` so all predictions are positive numbers.
- [ ] **D.** Delete all negative (`Class 0`) patients from the validation set so recall reaches `100%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `clf.predict()` hard-codes a `0.50` threshold, which assumes equal False Positive and False Negative costs. Lowering the probability threshold on well-regularized `predict_proba[:, 1]` outputs directly trades extra low-cost alerts for much higher sepsis recall, minimizing expected clinical cost.
- **Option B (Incorrect):** Raising the threshold to `0.95` makes positive predictions **rarer**, drastically lowering recall and missing far more sepsis cases.
- **Option C (Incorrect):** Sepsis screening is a binary classification task, not a continuous regression problem.
- **Option D (Incorrect):** Removing `Class 0` patients from validation corrupts evaluation and hides the false-positive rate.

</details>

---

### 94. Question

An infrastructure architect reviews the computational scaling of a CART decision tree trained on `N` samples and `d` numeric features with resulting tree depth `h`.

Which three statements accurately describe training versus inference complexity?

- [ ] **A.** Inference for a single incoming observation traverses one root-to-leaf path, requiring only `O(h)` threshold comparisons — typically microseconds even if the tree was trained on millions of rows.
- [ ] **B.** Training is far more expensive than inference because building the tree scans candidate splits across up to `d` features and sorts/partitions up to `N` samples (`O(d × N log N)` for balanced trees, up to `O(d × N²)` in degenerate worst cases).
- [ ] **C.** Inference time grows linearly with training set size `O(N)` because the tree must compute distances against every stored training row like K-Nearest Neighbors.
- [ ] **D.** Constraining `max_depth` or setting `max_features="sqrt"` directly lowers training time by reducing the number of levels expanded or features scanned per node.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Once trained, predicting a row requires only one scalar comparison per level down to a leaf (`O(h)`), making decision trees ultra-fast for low-latency serving.
- **Option B (Correct):** Evaluating all candidate thresholds across `d` features over `N` samples dominates training compute (`O(d × N log N)` typical with presorting, degrading toward `O(d × N²)` on deeply unbalanced trees).
- **Option C (Incorrect):** Unlike lazy learners (KNN), decision trees discard individual training rows after `fit()` and store only compact node thresholds and leaf summaries.
- **Option D (Correct):** Fewer levels (`max_depth`) and fewer candidate features per split (`max_features`) directly shrink the inner split-search loops during `fit()`.

</details>

---

### 95. Question

A training set `X_train` contains two rows with **exact identical feature values** (`age = 35, income = 60000, tenure = 2`), yet Row 1 has label `y = 0` and Row 2 has label `y = 1`. An engineer fits a completely unconstrained `DecisionTreeClassifier(max_depth=None, min_samples_split=2, min_samples_leaf=1)`.

What happens to these two rows during training, and what does it imply about training accuracy?

- [ ] **A.** Scikit-learn raises a `ValueError: Contradictory labels detected` and refuses to fit.
- [ ] **B.** The tree invents a hidden tie-breaker column using the row index so it still achieves `100%` training accuracy.
- [ ] **C.** The tree deletes both rows from `X_train` automatically so the remaining leaves are pure.
- [ ] **D.** No feature threshold can separate identical feature vectors, so both rows land in the same terminal leaf (`Gini = 0.50`), and training accuracy is strictly less than `100%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Conflicting labels on duplicate feature vectors are common in real noisy data; `fit()` handles them gracefully without raising an error.
- **Option B (Incorrect):** Decision trees only split on columns present in `X_train`, never on hidden row indices.
- **Option C (Incorrect):** Scikit-learn never silently drops training samples.
- **Option D (Correct):** Because every feature satisfies `x₁ == x₂`, any split `xⱼ ≤ t` routes both rows to the exact same side. Splitting stops when no feature has non-zero variance in that node, leaving an impure leaf (`[1, 1]`, `Gini = 0.50`) that misclassifies one of the two training rows — proving that even an unconstrained tree cannot reach `100%` training accuracy when contradictory duplicates exist.

</details>

---

### 96. Question

A regulated insurance underwriter must deploy a claim-triage model that satisfies two strict requirements:
1. It must capture a non-linear interaction between `driver_age` and `vehicle_value`.
2. Every decision must be printed as a single, fully auditable human-readable flowchart with at most `8` outcome buckets for legal sign-off.

Which model choice best meets both requirements?

- [ ] **A.** Standard Logistic Regression on raw `(driver_age, vehicle_value)` without interaction terms.
- [ ] **B.** A `300`-tree Random Forest Classifier.
- [ ] **C.** A regularized single `DecisionTreeClassifier(max_depth=3, max_leaf_nodes=8)` exported via `export_text` / `plot_tree`.
- [ ] **D.** K-Means clustering (`k = 8`) on `(driver_age, vehicle_value)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Raw linear Logistic Regression cannot model non-linear interactions without explicit manual feature engineering, and its additive log-odds weights are not a branching flowchart.
- **Option B (Incorrect):** Averaging votes across `300` deep trees destroys single-flowchart human auditability.
- **Option C (Correct):** A single `DecisionTreeClassifier` constrained to `max_depth=3` / `max_leaf_nodes=8` natively captures non-linear interactions (`driver_age ≤ 25` combined with `vehicle_value > 45000`) while exporting to an exact, auditable rule flowchart with at most `8` leaf buckets.
- **Option D (Incorrect):** K-Means is an unsupervised clustering algorithm that ignores claim labels `y`.

</details>

---

### 97. Question

A team uses `GridSearchCV` to tune `max_depth`, `min_samples_leaf`, and `ccp_alpha` for a `DecisionTreeClassifier` on an imbalanced fraud dataset (`95%` non-fraud, `5%` fraud).

Which two practices are methodologically sound?

- [ ] **A.** Run `GridSearchCV` strictly inside `(X_train, y_train)` using a `Pipeline`, reserving `(X_test, y_test)` untouched for one final unbiased evaluation after hyperparameter selection is complete.
- [ ] **B.** Loop over `max_depth` directly on `(X_test, y_test)` until test accuracy peaks, then report that peak score as your unbiased production metric.
- [ ] **C.** Configure `GridSearchCV` with `StratifiedKFold` and an imbalance-aware metric such as `scoring="average_precision"` (PR-AUC) or `scoring="roc_auc"` rather than default `"accuracy"`.
- [ ] **D.** Fit `DecisionTreeClassifier` using unshuffled `KFold` on a time-sorted fraud stream so future transactions train the model to predict past transactions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Keeping `X_test` strictly locked away until hyperparameter tuning finishes prevents test-set leakage and optimistic bias.
- **Option B (Incorrect):** Tuning hyperparameters directly on `X_test` overfits the test set and invalidates it as an unbiased generalization estimate.
- **Option C (Correct):** On a `95/5` imbalanced dataset, a trivial constant predictor achieves `95%` accuracy; `StratifiedKFold` preserves the `5%` fraud rate in every fold, and `average_precision` / `roc_auc` properly evaluates ranking of rare fraud events.
- **Option D (Incorrect):** Training on future transactions to score earlier ones causes temporal data leakage; time-ordered data requires `TimeSeriesSplit` or chronological hold-outs.

</details>

---

### 98. Question

A data scientist trains a single `DecisionTreeClassifier(max_depth=4)` on a `4`-class product-tier dataset (`Classes 0, 1, 2, 3`). A colleague asks whether scikit-learn secretly trains `4` separate One-vs-Rest binary trees behind the scenes and combines them.

Which statement is correct?

- [ ] **A.** Yes — CART trees only work for binary targets, so scikit-learn trains `4` independent One-vs-Rest trees automatically.
- [ ] **B.** No — a single `DecisionTreeClassifier` natively handles all `K = 4` classes in one tree by computing multi-class Gini (`1 − ∑ pₖ²`) or multi-class Entropy (`− ∑ pₖ log₂(pₖ)`) at every node and predicting the majority class at each leaf.
- [ ] **C.** Yes — scikit-learn trains `6` pairwise One-vs-One trees (`4 × 3 / 2`) internally.
- [ ] **D.** No — `DecisionTreeClassifier` converts the `4` classes into a continuous regression target (`0.0` to `3.0`) and fits a `DecisionTreeRegressor`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unlike binary linear SVMs or older OvR wrappers, CART decision trees support multi-class targets natively in one unified tree.
- **Option B (Correct):** Both Gini impurity and Shannon Entropy generalize directly to `K` classes (`k = 1, …, K`). Each leaf stores a `K`-element class distribution vector (`value`), returning `K` class probabilities in `predict_proba` and the single highest-count class in `predict`.
- **Option C (Incorrect):** No One-vs-One ensemble is constructed by default.
- **Option D (Incorrect):** Treating unordered class labels as continuous regression numbers would impose false numeric spacing (`Class 3` "greater than" `Class 0`).

</details>

---

### 99. Question

An ML engineer benchmarks four `DecisionTreeClassifier` configurations on a `10,000`-row tabular churn dataset (`5`-fold CV) and reviews the summary table:

| Model | Hyperparameters | Train Acc | 5-Fold CV Acc | Depth | Leaves |
| :--- | :--- | :---: | :---: | :---: | :---: |
| Model 1 | `max_depth=1` | 0.71 | 0.70 | 1 | 2 |
| Model 2 | `max_depth=None, ccp_alpha=0.0` | 1.00 | 0.78 | 24 | 1,420 |
| Model 3 | `max_depth=6, min_samples_leaf=25, ccp_alpha=0.002` | 0.88 | 0.86 | 6 | 22 |
| Model 4 | `ccp_alpha=0.15` | 0.62 | 0.62 | 0 | 1 |

Which diagnosis and deployment decision accurately summarizes all four models?

- [ ] **A.** Deploy Model 3 (`0.86` CV, `22` leaves) for the best bias-variance balance; Model 1 (`max_depth=1`) and Model 4 (over-pruned root-only tree) are underfitting, while Model 2 (`1,420` leaves, `0.22` gap) is severely overfitting.
- [ ] **B.** Deploy Model 2 because `1.00` training accuracy proves it extracted every meaningful pattern.
- [ ] **C.** Deploy Model 4 because `Train Acc == CV Acc` (`0.62`) proves zero generalization error.
- [ ] **D.** Deploy Model 1 because a 2-leaf decision stump always outperforms deeper trees in production.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Model 3 delivers the highest CV accuracy (`0.86`) with a tight `0.02` train-CV gap and only `22` leaves. Model 1 (`2` leaves, `0.70` CV) and Model 4 (`1` leaf, depth `0`, majority-class baseline at `0.62`) suffer from high bias (underfitting), whereas Model 2 memorizes training data (`1.00` train vs `0.78` CV across `1,420` leaves), showing classic high variance (overfitting).
- **Option B (Incorrect):** Memorizing training rows with `1,420` leaves collapses CV accuracy by `8` percentage points below Model 3.
- **Option C (Incorrect):** Zero train-CV gap at `0.62` accuracy with `1` leaf (depth `0`) means the model makes zero splits and simply predicts the majority class for every customer.
- **Option D (Incorrect):** Model 1 trails Model 3 by `16` percentage points on CV accuracy (`0.70` vs `0.86`).

</details>

---

### 100. Question

As a capstone synthesis, a senior ML engineer explains when a team should graduate from a single regularized Decision Tree to a tree ensemble (such as a Random Forest or Gradient Boosted Decision Trees).

Which three reasons validly justify upgrading from a single Decision Tree to a tree ensemble?

- [ ] **A.** Cross-validation reveals high fold-to-fold variance (small training-set shifts cause large swings in tree structure and test metrics), and maximum predictive performance outweighs needing a single human-readable flowchart.
- [ ] **B.** In regression, the true target surface is smooth and continuous, so averaging/boosting many trees smooths out the coarse piecewise-constant staircase predictions of a single tree and lowers RMSE.
- [ ] **C.** Tree ensembles such as Random Forest and XGBoost can linearly extrapolate rising time-series trends far above the maximum observed training target `y`.
- [ ] **D.** Bagging decorrelated trees (Random Forest) dramatically cuts variance without inflating bias, while sequential residual boosting (GBDT) reduces both bias and variance on complex tabular datasets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** When a single tree's structural instability limits generalization and stakeholders do not strictly require one visual flowchart, ensembles reliably outperform a single tree.
- **Option B (Correct):** Averaging or summing predictions across hundreds of slightly different partition boundaries produces much finer step approximations to smooth continuous regression functions.
- **Option C (Incorrect):** Tree ensembles still aggregate bounded leaf constants learned from training observations; like a single decision tree, neither Random Forest nor standard GBDT can extrapolate linear trends beyond the training `y` range.
- **Option D (Correct):** Ensembles directly cure the two core weaknesses of single trees: Random Forests average out high variance, and Gradient Boosted Trees iteratively correct residual bias while controlling variance via shrinkage and shallow depth.

</details>

---
