# Random Forest Objective Test — Set 07

**Focus:** Random Forest Hyperparameter Tuning (`n_estimators`, `max_depth`, `min_samples_leaf`, `max_features`, `n_jobs`) (Questions 61–70)

---

### 61. Question

A data scientist increases `n_estimators` in a `RandomForestClassifier` from `10` to `300` while keeping `max_depth=10`, `min_samples_leaf=5`, and all other hyperparameters unchanged. A junior teammate warns that adding 290 more trees will cause severe overfitting.

What actually happens as `n_estimators` increases from `10` to `300`?

- [ ] **A.** The model overfits progressively worse because each new tree directly corrects the residual errors of the previous tree.
- [ ] **B.** Training time drops to one-thirtieth because more trees require fewer splits per tree.
- [ ] **C.** Ensemble variance decreases and validation performance stabilizes without increasing overfitting, though gains plateau while training/inference time and memory grow linearly with the number of trees.
- [ ] **D.** The Random Forest automatically shrinks `max_depth` to `1` once `n_estimators` exceeds `100`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Sequential error correction describes *Gradient Boosting* (where too many estimators can overfit), not Random Forest. Random Forest grows trees independently via bagging.
- **Option B (Incorrect):** Building `300` trees requires roughly `30×` more total tree-fitting work and memory than building `10` trees, not less.
- **Option C (Correct):** Averaging more independent bootstrap trees steadily reduces ensemble variance toward an asymptotic plateau without causing overfitting; the practical trade-off is diminishing metric returns against increased compute and model size.
- **Option D (Incorrect):** `n_estimators` and `max_depth` are independent hyperparameters; scikit-learn never alters `max_depth` automatically.

</details>

---

### 62. Question

An ML engineer configures a `RandomForestClassifier` with `max_features="sqrt"` on a tabular dataset containing `p = 36` input features.

How many candidate features does the algorithm evaluate, and when is that random subset chosen?

- [ ] **A.** `6` candidate features (`√36 = 6`), freshly sampled at random at every individual node split inside every tree.
- [ ] **B.** `6` candidate features, selected once at the start of training and reused identically across all 100 trees.
- [ ] **C.** `18` candidate features (`36 / 2`), selected once per tree and held fixed from root to leaves.
- [ ] **D.** All `36` features at the root node, then `1` fewer feature at each deeper level.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `max_features="sqrt"` and `p = 36`, `√36 = 6`. Crucially, Random Forest draws a brand-new random subset of `6` candidate features at *every split* of *every tree* (feature subsampling), preventing a single dominant predictor from appearing at every root and decorrelating the trees.
- **Option B (Incorrect):** Fixing the same 6 features across the entire forest would permanently discard 30 features and defeat the purpose of ensemble diversity.
- **Option C (Incorrect):** `36 / 2 = 18` corresponds to `max_features=0.5`, not `"sqrt"`, and sampling occurs per split rather than once per tree.
- **Option D (Incorrect):** Random Forest evaluates the same `max_features` count (`6`) at every split, not a linearly shrinking feature count.

</details>

---

### 63. Question

An analytics team benchmarks three values of `max_features` on a 25-feature classification dataset: `max_features=1`, `max_features="sqrt"` (`5` features), and `max_features=None` (all `25` features).

Which two statements accurately describe the trade-offs across these settings?

- [ ] **A.** Setting `max_features=None` maximizes tree diversity because every tree picks only a single random column at each split.
- [ ] **B.** Setting `max_features=None` evaluates all `25` features at every split, turning Random Forest into plain Bagging of trees where dominant predictors repeatedly win top splits and increase inter-tree correlation.
- [ ] **C.** Setting `max_features=1` always achieves the lowest bias because every split inspects the entire feature matrix.
- [ ] **D.** Setting `max_features="sqrt"` (`5` features) strikes a strong balance by decorrelating individual trees while still giving each split enough candidate features to avoid excessive individual-tree bias.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** `max_features=None` considers *all* `p = 25` features at every split, which *reduces* diversity across trees rather than maximizing it.
- **Option B (Correct):** Without per-split feature subsampling (`max_features=None`), Random Forest reduces to standard Bagging of Decision Trees. Strong predictors get selected near the root of almost every tree, increasing correlation between trees and limiting variance reduction.
- **Option C (Incorrect):** `max_features=1` forces each split to use a single randomly drawn feature (often a weak one), which significantly increases individual-tree bias even though trees are highly decorrelated.
- **Option D (Correct):** Evaluating `√25 = 5` random features per split lowers inter-tree correlation enough to cut ensemble variance while keeping individual trees accurate.

</details>

---

### 64. Question

To prevent deep memorization on a noisy dataset, an engineer restricts a Random Forest with `max_depth=4`.

What is the maximum number of leaf nodes any single binary decision tree inside this forest can possibly have?

- [ ] **A.** `4` leaf nodes
- [ ] **B.** `8` leaf nodes
- [ ] **C.** `12` leaf nodes
- [ ] **D.** `16` leaf nodes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `4` is the depth (maximum number of consecutive splits from root to leaf), not the leaf capacity.
- **Option B (Incorrect):** `2³ = 8` is the maximum number of leaves for `max_depth=3`, not `max_depth=4`.
- **Option C (Incorrect):** A full binary tree doubles its maximum node count at every level (`1 → 2 → 4 → 8 → 16`), not by adding `3` per level.
- **Option D (Correct):** Each level of binary splits can at most double the number of branches, so a tree with `max_depth = d` has at most `2ᵈ` leaves. For `d = 4`, `2⁴ = 16` maximum leaf nodes.

</details>

---

### 65. Question

A customer-churn Random Forest trained on `20,000` noisy rows with scikit-learn defaults (`max_depth=None`, `min_samples_leaf=1`) achieves `99.9%` training accuracy but only `79.2%` validation accuracy. The engineer changes `min_samples_leaf` from `1` to `20` and retrains.

What is the primary effect of increasing `min_samples_leaf` to `20`?

- [ ] **A.** It forces every split to sample `20` features instead of `√p`.
- [ ] **B.** It requires every terminal leaf to contain at least `20` training rows, preventing tiny 1-row leaves that memorize noise, smoothing predicted probabilities, lowering training accuracy slightly, and typically improving validation generalization.
- [ ] **C.** It discards all customers whose feature values are less than `20` before fitting.
- [ ] **D.** It restricts the forest to train at most `20` decision trees regardless of `n_estimators`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Feature count per split is controlled by `max_features`, not `min_samples_leaf`.
- **Option B (Correct):** With `min_samples_leaf=1`, trees can isolate individual noisy rows into pure 1-sample leaves (`99.9%` train accuracy, poor generalization). Raising `min_samples_leaf=20` prunes noisy micro-leaves so every leaf prediction averages at least `20` training observations, curbing variance.
- **Option C (Incorrect):** `min_samples_leaf` constrains node sample counts during splitting; it never filters rows out of the training set.
- **Option D (Incorrect):** The number of trees is controlled solely by `n_estimators`.

</details>

---

### 66. Question

A decision tree inside a Random Forest is configured with `min_samples_split=10` and `min_samples_leaf=5`. During training, an internal node contains `12` samples, and a candidate threshold split would send `9` samples to the left child and `3` samples to the right child.

Will scikit-learn permit this candidate split?

- [ ] **A.** No — although the parent node satisfies `min_samples_split=10` (`12 ≥ 10`), the right child has only `3` samples, which violates `min_samples_leaf=5`.
- [ ] **B.** Yes — because `12 ≥ 10`, `min_samples_split` overrides `min_samples_leaf`.
- [ ] **C.** Yes — because the average child size `(9 + 3) / 2 = 6` exceeds `5`.
- [ ] **D.** No — because `12` samples can only be split evenly into `6` and `6`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both constraints must hold simultaneously. The node is eligible to attempt splitting (`12 ≥ 10`), but every resulting child must contain at least `min_samples_leaf = 5` samples. Because `3 < 5`, this candidate threshold is rejected (though another threshold splitting `12` into `7` and `5`, or `6` and `6`, would be allowed).
- **Option B (Incorrect):** `min_samples_split` never overrides `min_samples_leaf`; both conditions are enforced strictly.
- **Option C (Incorrect):** `min_samples_leaf` applies to *each* individual child leaf, not to the average across both children.
- **Option D (Incorrect):** Uneven splits like `7` and `5` are completely valid as long as both sides satisfy `≥ 5`.

</details>

---

### 67. Question

A data engineer sets `n_jobs=-1` when instantiating a large Random Forest:

```python
rf = RandomForestClassifier(
    n_estimators=400,
    max_depth=12,
    random_state=42,
    n_jobs=-1
)
```

Which two statements about `n_jobs=-1` are correct?

- [ ] **A.** Because Random Forest grows its `400` trees independently in parallel, `n_jobs=-1` dispatches tree construction and prediction across all available CPU cores to reduce wall-clock runtime.
- [ ] **B.** Setting `n_jobs=-1` alters the Gini impurity math so the model achieves significantly higher test accuracy than `n_jobs=1`.
- [ ] **C.** With `random_state=42` fixed, `n_jobs=-1` yields the same deterministic ensemble predictions as `n_jobs=1`, only faster.
- [ ] **D.** Setting `n_jobs=-1` disables bootstrap sampling so every CPU core trains on the exact same full dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Bagging ensembles are embarrassingly parallel: Tree 1 through Tree 400 do not depend on each other, so `n_jobs=-1` utilizes all CPU cores simultaneously for faster `.fit()` and `.predict()`.
- **Option B (Incorrect):** `n_jobs` is purely a compute/parallelism parameter; it does not change the algorithm's splitting criterion or predictive accuracy.
- **Option C (Correct):** Scikit-learn deterministically seeds each tree from `random_state=42` regardless of how many worker threads/processes execute them, preserving reproducibility.
- **Option D (Incorrect):** Bootstrap sampling is controlled by `bootstrap=True` (default), completely unaffected by `n_jobs`.

</details>

---

### 68. Question

An ML engineer runs 5-fold cross-validation across four `RandomForestClassifier` configurations (`n_estimators=200` for all) on a customer-churn dataset:

| Config | `max_depth` | `min_samples_leaf` | Train F1 | CV Mean F1 | CV Std |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Config A | `3` | `50` | `0.735` | `0.728` | `0.015` |
| Config B | `None` | `1` | `0.998` | `0.806` | `0.022` |
| Config C | `10` | `10` | `0.875` | `0.842` | `0.011` |
| Config D | `25` | `2` | `0.981` | `0.821` | `0.018` |

Which configuration offers the best generalization and bias-variance balance?

- [ ] **A.** Config A, because it has the smallest gap between Train F1 and CV Mean F1 (`0.007`).
- [ ] **B.** Config B, because it reaches near-perfect `0.998` Train F1.
- [ ] **C.** Config C, because it achieves the highest CV Mean F1 (`0.842`), the lowest cross-fold variance (`0.011`), and a healthy train-to-CV gap (`0.033`).
- [ ] **D.** Config D, because deeper trees (`max_depth=25`) always capture more signal than `max_depth=10`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A tiny train-CV gap at low scores (`0.735` vs `0.728`) indicates *underfitting* (high bias), not optimal generalization.
- **Option B (Incorrect):** `0.998` Train F1 paired with `0.806` CV F1 (`0.192` gap) is classic overfitting; Train F1 should never be used to pick the winner.
- **Option C (Correct):** Config C delivers the strongest out-of-sample performance (`CV Mean F1 = 0.842`), the tightest fold-to-fold stability (`CV Std = 0.011`), and controlled complexity (`0.875` train vs `0.842` CV).
- **Option D (Incorrect):** Config D's extra depth (`25`) and tiny leaves (`2`) overfit training noise, dropping CV F1 from `0.842` down to `0.821`.

</details>

---

### 69. Question

An engineer sets up `GridSearchCV` to tune a `RandomForestClassifier` with `cv=5` and default `refit=True`:

```python
param_grid = {
    "n_estimators": [100, 200],
    "max_depth": [6, 12, None],
    "min_samples_leaf": [1, 5, 15],
}
search = GridSearchCV(
    RandomForestClassifier(random_state=42, n_jobs=-1),
    param_grid=param_grid,
    cv=5,
    scoring="f1"
)
search.fit(X_train, y_train)
```

How many unique hyperparameter combinations are tested, and how many total Random Forest `.fit()` calls execute (including the final refit)?

- [ ] **A.** `8` combinations and `40` total `.fit()` calls.
- [ ] **B.** `18` combinations and `91` total `.fit()` calls (`90` cross-validation fits + `1` final refit on all of `X_train`).
- [ ] **C.** `18` combinations and `18` total `.fit()` calls.
- [ ] **D.** `90` combinations and `450` total `.fit()` calls.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding `2 + 3 + 3 = 8` instead of multiplying fails to compute the Cartesian product of the grid.
- **Option B (Correct):** The grid contains `2 × 3 × 3 = 18` hyperparameter combinations. Across `cv=5` folds, `GridSearchCV` performs `18 × 5 = 90` fold fits, plus `1` final refit of the winning configuration on 100% of `(X_train, y_train)` because `refit=True` by default: `90 + 1 = 91` total `.fit()` calls.
- **Option C (Incorrect):** `18` fits ignores the 5-fold cross-validation loop and final refit.
- **Option D (Incorrect):** `90` is the number of CV fits (`18 × 5`), not the number of distinct hyperparameter combinations.

</details>

---

### 70. Question

A data science team has a tight compute budget and an imbalanced binary classification dataset (`5%` positive class, `80,000` rows) to tune with `RandomForestClassifier`.

Which three tuning practices are technically sound?

- [ ] **A.** Lock `max_depth=1` and `n_estimators=5` so every tree is a single stump, guaranteeing peak F1 on complex non-linear interactions.
- [ ] **B.** Use `RandomizedSearchCV` first to explore wide ranges of `max_depth`, `min_samples_leaf`, and `max_features` efficiently before running a narrow local grid search.
- [ ] **C.** Test `class_weight="balanced"` (or `"balanced_subsample"`) so minority-class misclassifications receive proportionally higher weight during split selection.
- [ ] **D.** Tune tree-structure hyperparameters (`max_depth`, `min_samples_leaf`, `max_features`) with a moderate `n_estimators` (e.g., `100–150`), then increase `n_estimators` (e.g., `300–500`) on the final model for smoother variance reduction.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** Five depth-1 decision stumps severely underfit non-linear feature interactions (depth-1 stumps cannot model any two-feature interaction at all).
- **Option B (Correct):** `RandomizedSearchCV` samples across continuous/wide hyperparameter spaces far faster than dense grid search, quickly pinpointing promising regions under a compute budget.
- **Option C (Correct):** Under `5%` class imbalance, `class_weight="balanced"` inversely weights classes by frequency so splits actively separate the rare positive class instead of ignoring it.
- **Option D (Correct):** Because tree-structure optima (`max_depth`, `min_samples_leaf`, `max_features`) stabilize well before `500` trees, tuning at moderate `n_estimators` saves huge compute, and scaling `n_estimators` up afterward lowers final variance.

</details>

---
