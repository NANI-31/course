# Random Forest Objective Test — Set 03

**Focus:** Feature Randomness (`max_features`), Tree Decorrelation & Variance Reduction (Questions 21–30)

---

### 21. Question

A credit-scoring dataset has 20 features, where one feature (`credit_score`) is overwhelmingly more predictive than the other 19. An analyst compares plain Bagging of 100 Decision Trees (evaluating all 20 features at every split) against a 100-tree Random Forest (evaluating a random subset of features at every split).

Why does plain Bagging often produce weaker variance reduction than Random Forest on such a dataset?

- [ ] **A.** Plain Bagging drops `credit_score` completely before training begins, losing the strongest signal.
- [ ] **B.** Plain Bagging cannot compute Gini impurity when one feature is stronger than the others.
- [ ] **C.** Under plain Bagging, almost every tree picks `credit_score` at the root and top splits, producing structurally similar, highly correlated trees whose errors fail to cancel out.
- [ ] **D.** Under plain Bagging, each tree is restricted to `max_depth=1`, causing severe underfitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Plain Bagging keeps all 20 features available at every split; it never drops `credit_score`.
- **Option B (Incorrect):** Gini impurity works normally regardless of how predictive a feature is.
- **Option C (Correct):** Even with different bootstrap row samples, a dominant predictor like `credit_score` wins the top split in almost every bagged tree. This makes the trees strongly correlated, limiting variance reduction. Random Forest's `max_features` subsampling excludes `credit_score` from many splits, allowing secondary predictors to surface and decorrelating the trees.
- **Option D (Incorrect):** Plain Bagging grows full unpruned Decision Trees by default, not depth-1 stumps.

</details>

---

### 22. Question

A `RandomForestClassifier` is configured with its default `max_features="sqrt"` on a tabular dataset containing `p = 25` input features.

How many candidate features are randomly chosen, and *when* does this random feature selection happen?

- [ ] **A.** `5` features are randomly chosen **once per tree** before that tree starts growing, and the other 20 features are never seen by that tree.
- [ ] **B.** `5` features (`√25 = 5`) are randomly chosen **independently at every node split** inside every tree.
- [ ] **C.** `12` features are randomly chosen once for the entire forest before Tree 1 begins training.
- [ ] **D.** All `25` features are always evaluated at the root node, and `5` features are only used at leaf nodes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Selecting a fixed feature subset once per tree is called *random subspaces* (like `max_features` in `BaggingClassifier`), not standard Random Forest. In `RandomForestClassifier`, a fresh random subset is drawn at *every split*.
- **Option B (Correct):** With `max_features="sqrt"` and `p = 25`, scikit-learn draws `√25 = 5` candidate features independently at *each split of each tree* and chooses the best threshold among those 5 candidates.
- **Option C (Incorrect):** Drawing features once for the whole forest would discard half the dataset permanently and provide zero per-tree feature diversity.
- **Option D (Incorrect):** Leaf nodes do not split at all, and the root node itself uses the `max_features` random subset just like every other internal node.

</details>

---

### 23. Question

An ML engineer experiments with three `max_features` settings in `RandomForestClassifier` on a genomics dataset containing `p = 64` features:

1. `max_features="sqrt"`
2. `max_features="log2"`
3. `max_features=None`

How many candidate features are evaluated at each split under Settings 1, 2, and 3 respectively?

- [ ] **A.** `8`, `6`, and `64`
- [ ] **B.** `6`, `8`, and `1`
- [ ] **C.** `32`, `16`, and `64`
- [ ] **D.** `8`, `6`, and `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `p = 64`: `"sqrt"` evaluates `√64 = 8` features per split; `"log2"` evaluates `log₂(64) = 6` features per split (since `2⁶ = 64`); and `None` evaluates all `p = 64` features per split.
- **Option B (Incorrect):** This swaps `"sqrt"` (`8`) and `"log2"` (`6`), and wrongly claims `None` evaluates `1` feature (`None` means *no cap*, i.e., all `64` features).
- **Option C (Incorrect):** `32` corresponds to `max_features=0.5`, not `"sqrt"`, and `16` corresponds to `0.25`, not `"log2"`.
- **Option D (Incorrect):** Evaluating `0` features would make splitting impossible; `max_features=None` evaluates all `64` features.

</details>

---

### 24. Question

The variance of the average of `B` identically distributed trees — each with individual variance `σ²` and average pairwise correlation `ρ` — is given by:

```rust
Var(ensemble) = ρ × σ² + ((1 − ρ) / B) × σ²
```

Suppose a Random Forest uses `B = 100` trees, where each tree has individual variance `σ² = 100` and pairwise correlation `ρ = 0.20`.

What is the ensemble variance `Var(ensemble)` at `B = 100`, and what lower bound does it approach as `B → ∞`?

- [ ] **A.** `Var(ensemble) = 1.0`, approaching `0.0` as `B → ∞`.
- [ ] **B.** `Var(ensemble) = 80.0`, approaching `80.0` as `B → ∞`.
- [ ] **C.** `Var(ensemble) = 20.0`, approaching `0.8` as `B → ∞`.
- [ ] **D.** `Var(ensemble) = 20.8`, approaching a correlation floor of `20.0` as `B → ∞`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `σ² / B = 100 / 100 = 1.0` only holds when trees are completely uncorrelated (`ρ = 0`), which does not occur when trees share training data.
- **Option B (Incorrect):** `80.0` mistakenly substitutes `1 − ρ = 0.80` into the first term instead of `ρ = 0.20`.
- **Option C (Incorrect):** This omits the second term `0.8` at `B = 100` and swaps the vanishing term with the asymptotic limit.
- **Option D (Correct):** Substituting `ρ = 0.20`, `σ² = 100`, and `B = 100`: `Var(ensemble) = (0.20 × 100) + ((1 − 0.20) / 100) × 100 = 20.0 + 0.8 = 20.8`. As `B → ∞`, `((1 − ρ) / B) × σ² → 0`, leaving an irreducible correlation floor of `ρ × σ² = 20.0`.

</details>

---

### 25. Question

Using the same ensemble variance relationship `Var(ensemble) = ρ × σ² + ((1 − ρ) / B) × σ²`:

Which two conclusions are mathematically accurate for a Random Forest?

- [ ] **A.** Increasing the number of trees `B` shrinks the second term toward `0`, but cannot push ensemble variance below the correlation floor `ρ × σ²`.
- [ ] **B.** Increasing `B` past `100` causes ensemble variance to rise again, forcing the Random Forest to overfit severely.
- [ ] **C.** Even if all trees are perfectly correlated (`ρ = 1.0`), averaging `B = 1,000` trees reduces ensemble variance by a factor of `1,000`.
- [ ] **D.** Lowering pairwise tree correlation `ρ` through feature subsampling (`max_features`) directly reduces the asymptotic variance floor `ρ × σ²`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** As `B` grows, `((1 − ρ) / B) × σ²` approaches `0`, so the variance converges monotonically down to `ρ × σ²` and cannot go lower simply by adding more trees.
- **Option B (Incorrect):** Because `(1 − ρ) / B` strictly decreases as `B` increases (for `ρ < 1`), adding more independent trees to a Random Forest stabilizes variance rather than causing overfitting.
- **Option C (Incorrect):** Plugging `ρ = 1.0` gives `Var(ensemble) = 1.0 × σ² + (0 / 1000) × σ² = σ²` — zero variance reduction regardless of `B`.
- **Option D (Correct):** That is the central insight of Random Forest: shrinking `ρ` via `max_features` lowers the `ρ × σ²` floor that adding more trees alone cannot cross.

</details>

---

### 26. Question

An analyst trains a `RandomForestClassifier(n_estimators=200, bootstrap=True, max_features=None, random_state=42)` on a 30-feature dataset.

What does setting `max_features=None` effectively turn this model into?

- [ ] **A.** A single Decision Tree with depth 200.
- [ ] **B.** A linear classifier using Ridge regularization.
- [ ] **C.** Standard Bagging of Decision Trees, because every split now evaluates all 30 features without feature subsampling.
- [ ] **D.** A K-Nearest Neighbors ensemble with `K = 30`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The model still builds `200` separate Decision Trees on `200` bootstrap row samples, not one tree of depth 200.
- **Option B (Incorrect):** Changing `max_features` never converts Decision Trees into a linear model.
- **Option C (Correct):** With `bootstrap=True` and `max_features=None`, row bootstrapping remains active while per-split feature randomness is turned off (all `p = 30` features are considered at every split). That is the exact definition of Bagging of Decision Trees.
- **Option D (Incorrect):** `RandomForestClassifier` is always tree-based and unrelated to K-Nearest Neighbors.

</details>

---

### 27. Question

A dataset contains `50` features, of which only `5` carry genuine predictive signal and `45` are pure random noise. A data scientist sets `max_features=1` in `RandomForestClassifier` hoping to minimize tree correlation `ρ` as aggressively as possible.

What is the likely consequence of setting `max_features=1` on this noisy dataset?

- [ ] **A.** Test accuracy will peak at `100%` because `max_features=1` automatically identifies and ignores all 45 noise columns.
- [ ] **B.** At `90%` of node splits (`45 / 50`), the lone candidate feature will be pure noise, producing weak, high-bias trees and degraded accuracy despite very low tree correlation.
- [ ] **C.** Scikit-learn will raise an error because `max_features` must always be at least `2`.
- [ ] **D.** Each tree will evaluate all `50` features anyway because `1` means `100%` of features in scikit-learn.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Feature subsampling picks candidates uniformly at random without knowing which columns are signal versus noise.
- **Option B (Correct):** Decreasing `max_features` creates a bias–variance trade-off: it lowers correlation `ρ` (good for variance), but when most columns are noise (`45 / 50 = 90%`), picking only `1` feature per split forces trees to split on noise almost everywhere, severely increasing individual tree bias and hurting performance.
- **Option C (Incorrect):** Integer `max_features=1` is completely valid in scikit-learn (valid integer range is `[1, p]`).
- **Option D (Incorrect):** In scikit-learn, integer `1` means *exactly 1 feature*, whereas float `1.0` means *100% of features*.

</details>

---

### 28. Question

A health-analytics dataset accidentally includes two perfectly collinear columns: `patient_height_cm` and `patient_height_inches` (where `patient_height_cm = 2.54 × patient_height_inches`). A `RandomForestClassifier` is fitted on this dataset with `max_features="sqrt"`.

Which two effects accurately describe how the Random Forest behaves in the presence of these two collinear features?

- [ ] **A.** `.fit()` crashes with a singular matrix `LinAlgError`, just like unregularized OLS linear regression.
- [ ] **B.** Predictive accuracy remains largely unaffected because Decision Trees split on single-feature thresholds without inverting a covariance matrix.
- [ ] **C.** Built-in `feature_importances_` splits the predictive credit of height across both `patient_height_cm` and `patient_height_inches`, diluting each column's individual importance score.
- [ ] **D.** The values in `model.feature_importances_` will sum to `2.0` instead of `1.0` because height is counted twice.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** Tree-based ensembles perform greedy univariate threshold splits; they never invert `XᵀX` and do not suffer from multicollinearity matrix crashes.
- **Option B (Correct):** If `patient_height_cm` is absent from a split's random candidate subset, a tree can still split identically using `patient_height_inches`, keeping predictive performance intact.
- **Option C (Correct):** Because both columns provide identical impurity reductions whenever sampled, the total impurity reduction attributed to height gets divided between the two columns, making each look roughly half as important individually.
- **Option D (Incorrect):** Scikit-learn always normalizes `feature_importances_` across all columns so that their sum equals `1.0`.

</details>

---

### 29. Question

An e-commerce fraud model includes a unique continuous random noise column `session_hash_num` (thousands of distinct values) alongside genuine low-cardinality flags like `is_international` (`0` or `1`). After fitting a deep `RandomForestClassifier`, the team inspects built-in `model.feature_importances_` (Mean Decrease in Impurity, MDI) and sees `session_hash_num` ranked surprisingly high — even though it has zero true relationship with fraud.

Why did built-in MDI overstate the importance of `session_hash_num`, and how can the team measure true predictive contribution more reliably?

- [ ] **A.** Built-in MDI is calculated on training splits and favors high-cardinality features that offer many candidate thresholds to overfit training noise; computing `permutation_importance` on a held-out validation/test set exposes `session_hash_num` as having near-zero (or negative) importance.
- [ ] **B.** Built-in MDI only measures importance on binary `0/1` features, so continuous columns default to `0.50`.
- [ ] **C.** Built-in MDI always ranks the rightmost column in the DataFrame highest regardless of impurity reduction.
- [ ] **D.** Increasing `n_estimators` to `10,000` forces built-in MDI of `session_hash_num` to drop to exactly `0.000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** High-cardinality continuous features offer vastly more split points for deep trees to carve out pure training leaves by pure chance, inflating training-set MDI. Permutation importance shuffles one column at a time on *unseen* validation/test data and measures the actual drop in score — shuffling pure noise produces zero (or near-zero) drop.
- **Option B (Incorrect):** MDI handles both continuous and binary features; in fact, it is biased *toward* high-cardinality continuous features, not restricted to binary ones.
- **Option C (Incorrect):** Column position does not determine MDI rank (except minor tie-breaking).
- **Option D (Incorrect):** Adding more trees makes the biased MDI estimate *more stable*, not unbiased; a noise column with high cardinality still accumulates non-zero training split impurity reduction across all 10,000 trees.

</details>

---

### 30. Question

A `RandomForestClassifier` with `n_estimators=15`, `max_depth=None`, and `min_samples_leaf=1` achieves `100.0%` training accuracy but only `73.5%` validation accuracy, indicating significant overfitting / high variance.

Which three hyperparameter adjustments directly help reduce variance and improve generalization?

- [ ] **A.** Constraining tree depth (for example, setting `max_depth=8` or `max_depth=10`) so individual trees stop memorizing noisy edge cases.
- [ ] **B.** Setting `bootstrap=False` and `max_features=None` so every tree trains on all rows and evaluates all features at every split.
- [ ] **C.** Increasing `min_samples_leaf` (for example, from `1` to `10`) so every leaf prediction averages at least 10 training samples.
- [ ] **D.** Increasing `n_estimators` (for example, from `15` to `200`) and tuning `max_features` to keep trees decorrelated.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Capping `max_depth` regularizes each individual tree, preventing it from creating tiny, noise-memorizing leaves.
- **Option B (Incorrect):** Removing both bootstrap sampling and feature randomness makes every tree nearly identical (correlation `ρ → 1`), which *increases* variance and worsens overfitting.
- **Option C (Correct):** Increasing `min_samples_leaf` smooths leaf probability estimates and prevents single outlier observations from forming their own pure leaves.
- **Option D (Correct):** Growing from `15` to `200` trees substantially reduces the `((1 − ρ) / B) × σ²` variance component while proper `max_features` maintains tree diversity.

</details>

---
