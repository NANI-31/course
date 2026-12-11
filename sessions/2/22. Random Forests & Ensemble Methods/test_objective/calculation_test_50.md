# Calculation & Quantitative Tracing Test — Random Forests & Ensemble Methods (50 Questions)

### 1. Question

A small dataset contains `N = 20` training observations. A single bootstrap bag of size `20` is drawn uniformly with replacement.

What is the exact probability `(1 - 1/N)^N` that a specific observation is left Out-of-Bag (never selected in any of the 20 draws)?

- [ ] **A.** `0.3585`
- [ ] **B.** `0.3679`
- [ ] **C.** `0.6415`
- [ ] **D.** `0.0500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(1 - 1/20)²⁰ = (0.95)²⁰ = 0.3584859... ≈ 0.3585` (`35.85%`).
- **Option B (Incorrect):** `0.3679` is the asymptotic limit `e⁻¹` as `N -> ∞`, whereas for finite `N = 20` the exact value is `0.3585`.
- **Option C (Incorrect):** `1 - 0.3585 = 0.6415` is the probability that the observation *is* selected at least once (in-bag).
- **Option D (Incorrect):** `0.0500` (`1/20`) is the probability of selecting the row on a single draw, not missing it across all 20 draws.

</details>

---

### 2. Question

As noted in `Notes.md`, a dataset has `N = 1,000` observations and a full-size bootstrap sample of `1,000` rows is drawn with replacement.

Using `1 - (1 - 1/1000)¹⁰⁰⁰ ≈ 0.6323`, approximately how many *unique* observations are expected to appear in that bootstrap bag? (Enter a whole number rounded to the nearest integer)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `632`

#### Explanations:
1. Probability that a given row appears at least once = `1 - (1 - 1/1000)¹⁰⁰⁰ = 1 - 0.367695 = 0.632305`.
2. Expected number of unique rows = `1,000 × 0.632305 = 632.305`, which rounds to `632` unique observations (with the remaining `~368` rows left Out-of-Bag and the `1,000` slots filled by duplicates).

</details>

---

### 3. Question

A tiny dataset has `N = 4` rows `[r0, r1, r2, r3]`. You draw a bootstrap sample of size `4` with replacement.

What is the exact probability that row `r0` is NOT selected at all?

- [ ] **A.** `0.2500`
- [ ] **B.** `0.3164`
- [ ] **C.** `0.3679`
- [ ] **D.** `0.6836`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.25` is `1/4` (the probability of picking `r0` on one draw).
- **Option B (Correct):** Each draw has probability `3/4 = 0.75` of missing `r0`. Across 4 independent draws: `(3/4)⁴ = 81 / 256 = 0.31640625 ≈ 0.3164`.
- **Option C (Incorrect):** `0.3679` is the large-N limit `e⁻¹`, not the exact probability for `N = 4`.
- **Option D (Incorrect):** `1 - 0.3164 = 0.6836` is the probability that `r0` appears at least once.

</details>

---

### 4. Question

A `RandomForestClassifier` is trained on a dataset with `p = 81` features.

Which `max_features` settings match the exact number of candidate features evaluated at each split in scikit-learn? (Select all that apply)

- [ ] **A.** `max_features='sqrt'` -> `9` features
- [ ] **B.** `max_features='log2'` -> `6` features (`int(log2(81))`)
- [ ] **C.** `max_features=0.25` -> `20` features (`int(0.25 × 81)`)
- [ ] **D.** `max_features=None` -> `9` features

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `int(√81) = 9`.
- **Option B (Correct):** `log2(81) ≈ 6.3398`, and `int(log2(81)) = 6`.
- **Option C (Correct):** `int(0.25 × 81) = int(20.25) = 20`.
- **Option D (Incorrect):** `max_features=None` evaluates all `81` features at every split, not `9`.

</details>

---

### 5. Question

Consider a dataset with `p = 30` features (matching `load_breast_cancer()` in `RandomForest.ipynb`).

How many features per split does `RandomForestClassifier(max_features='sqrt')` evaluate, and how many does `RandomForestClassifier(max_features=0.3)` evaluate, respectively?

- [ ] **A.** `5` and `9`
- [ ] **B.** `6` and `10`
- [ ] **C.** `5` and `10`
- [ ] **D.** `30` and `9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `√30 ≈ 5.477`, so `int(√30) = 5` (matching `Notes.md`: "works out to about 5"). For `0.3`: `int(0.3 × 30) = 9`.
- **Option B (Incorrect):** Scikit-learn truncates with `int(...)` rather than rounding up `5.477` to `6`, and `0.3 × 30` is `9`.
- **Option C (Incorrect):** `0.3 × 30` equals `9`, not `10`.
- **Option D (Incorrect):** `30` corresponds to `max_features=None` or `1.0`.

</details>

---

### 6. Question

A decision tree node contains `20` training observations: `12` benign (`class 0`) and `8` malignant (`class 1`).

What is the Gini impurity of this node? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.48`

#### Explanations:
1. Class proportions: `p0 = 12 / 20 = 0.60`, `p1 = 8 / 20 = 0.40`.
2. Gini impurity = `1 - (0.60² + 0.40²) = 1 - (0.36 + 0.16) = 1 - 0.52 = 0.48`.

</details>

---

### 7. Question

A multiclass decision tree node on `load_iris()` contains `30` flowers evenly split across all 3 species: `10` Setosa, `10` Versicolor, and `10` Virginica.

What is the Gini impurity of this node?

- [ ] **A.** `0.3333`
- [ ] **B.** `0.5000`
- [ ] **C.** `0.6667`
- [ ] **D.** `1.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `1/3 = 0.3333` is `∑ pᵢ²`, not `1 - ∑ pᵢ²`.
- **Option B (Incorrect):** `0.5000` is the maximum Gini impurity for 2 classes, not 3 classes.
- **Option C (Correct):** `p = [1/3, 1/3, 1/3]`. `Gini = 1 - ( (1/3)² + (1/3)² + (1/3)² ) = 1 - 3/9 = 2/3 ≈ 0.6667`.
- **Option D (Incorrect):** Gini impurity for `K = 3` classes has a theoretical maximum of `1 - 1/3 = 0.6667`, never `1.0`.

</details>

---

### 8. Question

A `RandomForestClassifier` with `n_estimators = 15` uses hard majority voting on a single test patient. `9` trees predict `benign (1)` and `6` trees predict `malignant (0)`.

What proportion of trees voted for `benign`, and what is the ensemble's predicted class?

- [ ] **A.** `0.60` (`60%`); predicted class `benign (1)`
- [ ] **B.** `0.40` (`40%`); predicted class `malignant (0)`
- [ ] **C.** `0.67` (`66.7%`); predicted class `benign (1)`
- [ ] **D.** `0.50` (`50%`); tie cannot be broken

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `9 / 15 = 0.60` (`60%`). Since `9 > 6`, majority vote outputs `benign (1)`.
- **Option B (Incorrect):** `6 / 15 = 0.40` is the vote share for the losing class (`malignant`).
- **Option C (Incorrect):** `9 / 15` is `0.60`, not `0.67` (`10 / 15`).
- **Option D (Incorrect):** `9` vs `6` is not a tie.

</details>

---

### 9. Question

A binary `RandomForestClassifier` has `n_estimators = 4` trees. For a test observation `x`, the 4 trees produce class-1 predicted probabilities `[0.20, 0.70, 0.60, 0.90]`.

Using scikit-learn's soft probability averaging (`predict_proba`), what is the ensemble's predicted probability for class `1` and its final `predict()` label?

- [ ] **A.** Class-1 probability: `0.60`; predicted label: `1`
- [ ] **B.** Class-1 probability: `0.75`; predicted label: `1`
- [ ] **C.** Class-1 probability: `0.65`; predicted label: `1`
- [ ] **D.** Class-1 probability: `0.40`; predicted label: `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean class-1 probability = `(0.20 + 0.70 + 0.60 + 0.90) / 4 = 2.40 / 4 = 0.60`. Since `0.60 > 0.40` (class-0 prob `0.40`), `predict()` returns `1`.
- **Option B (Incorrect):** `0.75` (`3/4`) is the hard-voting fraction (3 trees > 0.5), not the soft-voting average of probabilities.
- **Option C (Incorrect):** `(0.2+0.7+0.6+0.9)/4 = 0.60`, not `0.65`.
- **Option D (Incorrect):** `0.40` is the averaged probability for class `0` (`1 - 0.60`), not class `1`.

</details>

---

### 10. Question

A `RandomForestRegressor` (`n_estimators = 6`) predicts a continuous target for a test observation. The 6 individual trees output `[42, 50, 48, 44, 52, 46]`.

What value does the `RandomForestRegressor` output? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `47`

#### Explanations:
1. `RandomForestRegressor` averages the individual tree predictions.
2. Sum = `42 + 50 + 48 + 44 + 52 + 46 = 282`.
3. Mean = `282 / 6 = 47`.

</details>

---

### 11. Question

Suppose `N = 18` completely **uncorrelated** trees (`ρ = 0`) each have prediction variance `σ² = 3.6`.

What is the variance of the averaged ensemble prediction `σ² / N`?

- [ ] **A.** `0.10`
- [ ] **B.** `0.20`
- [ ] **C.** `0.50`
- [ ] **D.** `3.60`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3.6 / 36 = 0.10`, not `3.6 / 18`.
- **Option B (Correct):** `Var_ensemble = σ² / N = 3.6 / 18 = 0.20`.
- **Option C (Incorrect):** `0.50` does not equal `3.6 / 18`.
- **Option D (Incorrect):** `3.60` is the variance of a single tree (`N = 1`), before averaging.

</details>

---

### 12. Question

Each tree in a Random Forest has individual prediction variance `σ² = 2.0`, and pairwise tree correlation is `ρ = 0.25`. You train `N = 10` trees.

Using `Var_ensemble = ρ·σ² + ((1 - ρ) / N)·σ²`, what is the ensemble variance?

- [ ] **A.** `0.20`
- [ ] **B.** `0.50`
- [ ] **C.** `0.65`
- [ ] **D.** `1.50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `2.0 / 10 = 0.20` ignores tree correlation `ρ = 0.25`.
- **Option B (Incorrect):** `0.25 × 2.0 = 0.50` is only the asymptotic floor `ρ·σ²` (`N -> ∞`), omitting the finite-N term `0.15`.
- **Option C (Correct):** `Var_ensemble = 0.25(2.0) + ((1 - 0.25) / 10)(2.0) = 0.50 + 0.075(2.0) = 0.50 + 0.15 = 0.65`.
- **Option D (Incorrect):** `(1 - 0.25) × 2.0 = 1.50` forgets to divide by `N = 10` and omits `ρ·σ²`.

</details>

---

### 13. Question

Across a fitted `RandomForestClassifier` with 4 features, the unnormalized mean impurity decreases are `[15.0, 45.0, 30.0, 10.0]`.

Which statements about the normalized `feature_importances_` array are true? (Select all that apply)

- [ ] **A.** Normalized importances are `[0.15, 0.45, 0.30, 0.10]`
- [ ] **B.** `rf.feature_importances_.sum()` equals `1.0`
- [ ] **C.** Feature 1 (index `1`) contributes `3×` as much normalized importance as Feature 0 (index `0`)
- [ ] **D.** Normalized importances are `[0.333, 1.000, 0.667, 0.222]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sum = `15 + 45 + 30 + 10 = 100`, so dividing by `100` gives `[0.15, 0.45, 0.30, 0.10]`.
- **Option B (Correct):** Normalized feature importances always sum to `1.0`.
- **Option C (Correct):** `0.45 / 0.15 = 3.0`.
- **Option D (Incorrect):** Dividing by the max (`45`) scales the max to `1.0` instead of making the sum equal `1.0`.

</details>

---

### 14. Question

A 4-feature `RandomForestClassifier` trained on the loan-approval dataset reports unrounded `feature_importances_` summing to `1.0`. Three of the values are `age = 0.1832`, `income = 0.2778`, and `credit_score = 0.3802`.

Based strictly on the sum-to-one constraint from those 3 displayed numbers (`1.0 - (0.1832 + 0.2778 + 0.3802)`), what is `loan_amount`'s importance? (Enter a decimal rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.1588`

#### Explanations:
1. Sum of the three known importances = `0.1832 + 0.2778 + 0.3802 = 0.8412`.
2. Because `feature_importances_` sums to `1.0`, the remaining feature is `1.0 - 0.8412 = 0.1588`. (In `Pre-Read.md`, the 4-decimal rounded display prints `0.1589` due to independent rounding of each value.)

</details>

---

### 15. Question

You run `GridSearchCV` (`cv = 5`, default `refit = True`) on `RandomForestClassifier` with:
- `n_estimators`: `[50, 100, 200]` (`3` values)
- `max_depth`: `[3, 4, 5, 6]` (`4` values)
- `max_features`: `['sqrt', 'log2']` (`2` values)

How many total `RandomForestClassifier` models are fitted during `grid.fit(X_train, y_train)` (including the final refit)?

- [ ] **A.** `24`
- [ ] **B.** `120`
- [ ] **C.** `121`
- [ ] **D.** `240`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `3 × 4 × 2 = 24` is only the number of hyperparameter combinations, before multiplying by `cv = 5`.
- **Option B (Incorrect):** `24 × 5 = 120` omits the `+ 1` final refit of the winning model on the full training set (`refit=True` is default).
- **Option C (Correct):** `(3 × 4 × 2) × 5 + 1 = 24 × 5 + 1 = 121` Random Forest model fits.
- **Option D (Incorrect):** `240` corresponds to `cv = 10`, not `cv = 5`.

</details>

---

### 16. Question

In another `GridSearchCV` run (`cv = 3`, `refit = False`) for `RandomForestClassifier`, the grid is:
- `n_estimators`: `[20, 80]`
- `max_depth`: `[3, 5, 7]`

How many total individual Decision Trees are trained across the entire `GridSearchCV` run?

- [ ] **A.** `300`
- [ ] **B.** `600`
- [ ] **C.** `900`
- [ ] **D.** `1,800`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `300` is the number of trees trained in a *single* CV fold (`3 × (20 + 80) = 300`), before multiplying by `cv = 3`.
- **Option B (Incorrect):** `600` would correspond to `2` `max_depth` values (`2 × 100 × 3`), not `3`.
- **Option C (Correct):** Each fold fits `3` depths × `(20 + 80)` trees = `300` trees. Across `cv = 3` folds (with `refit=False`), total trees = `3 × 300 = 900`.
- **Option D (Incorrect):** `1,800` would correspond to `cv = 6` folds.

</details>

---

### 17. Question

In `RandomForest.ipynb` Cell 12 on the Breast Cancer test set (`114` rows):
- `DecisionTreeClassifier(max_depth=4, random_state=42)` scores `0.9385964912280702`.
- `RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)` scores `0.956140350877193`.

Which statements accurately reflect the exact integer counts on `y_test` (114 observations)? (Select all that apply)

- [ ] **A.** The single tree classified `107` out of `114` test rows correctly (`7` errors)
- [ ] **B.** The Random Forest classified `109` out of `114` test rows correctly (`5` errors)
- [ ] **C.** Each single test observation changes test accuracy by `1 / 114 ≈ 0.0088` (`0.88` percentage points)
- [ ] **D.** The Random Forest classified `112` out of `114` test rows correctly

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `107 / 114 = 0.9385964912280702` (`114 - 107 = 7` errors).
- **Option B (Correct):** `109 / 114 = 0.956140350877193` (`114 - 109 = 5` errors).
- **Option C (Correct):** `1 / 114 ≈ 0.00877` (`0.88%`).
- **Option D (Incorrect):** `112 / 114 = 0.9825`, which does not match `0.9561`.

</details>

---

### 18. Question

In `Pre-Read.md` Section B, the loan-approval dataset has `60` test observations (`X_test`). At `n_estimators = 200`, the Random Forest achieves `test_acc = 0.6333`.

How many of the `60` test applications did this model predict correctly? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `38`

#### Explanations:
1. Correct test predictions = `test_acc × 60 = 0.633333... × 60 = 38`.
2. Verification: `38 / 60 = 19 / 30 = 0.633333...`, which prints as `0.6333` with `:.4f`.

</details>

---

### 19. Question

A binary `DecisionTreeClassifier` inside a Random Forest is configured with `max_depth = 5`.

What is the maximum possible number of leaf nodes that this tree can contain?

- [ ] **A.** `10`
- [ ] **B.** `16`
- [ ] **C.** `31`
- [ ] **D.** `32`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `2 × 5 = 10` grows linearly rather than exponentially with depth.
- **Option B (Incorrect):** `16 = 2⁴` is the maximum leaf count at `max_depth = 4`.
- **Option C (Incorrect):** `31 = 2⁵ - 1` is the maximum number of *internal split nodes* (depths `0..4`), not leaf nodes.
- **Option D (Correct):** A full binary tree of depth `d` has up to `2ᵈ` leaves; at `d = 5`, `2⁵ = 32` leaves.

</details>

---

### 20. Question

A full binary decision tree has depth `4` (reaching `16` leaf nodes at depth `4`).

How many internal split (non-leaf) nodes does this full binary tree contain across depths `0` through `3`?

- [ ] **A.** `8`
- [ ] **B.** `15`
- [ ] **C.** `16`
- [ ] **D.** `31`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `8` is only the number of nodes at depth `3` alone.
- **Option B (Correct):** Number of internal nodes in a full binary tree of depth `d` is `1 + 2 + 4 + 8 = 2⁴ - 1 = 15`.
- **Option C (Incorrect):** `16` is the number of leaf nodes at depth `4`.
- **Option D (Incorrect):** `31` (`15 + 16`) is the *total* number of nodes (internal + leaf), not internal nodes alone.

</details>

---

### 21. Question

A parent decision tree node contains `20` samples (`12` class-0, `8` class-1). A candidate split divides it into:
- Left child (`10` samples): `10` class-0, `0` class-1
- Right child (`10` samples): `2` class-0, `8` class-1

Which statements about the Gini impurity calculation for this split are correct? (Select all that apply)

- [ ] **A.** Parent Gini impurity is `0.48`
- [ ] **B.** Left child Gini is `0.00` and Right child Gini is `0.32`
- [ ] **C.** Weighted child Gini is `0.16`, yielding a Gini reduction (gain) of `0.32`
- [ ] **D.** Weighted child Gini is `0.16`, yielding a Gini reduction of `0.16`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - ((12/20)² + (8/20)²) = 1 - (0.36 + 0.16) = 0.48`.
- **Option B (Correct):** Left: `1 - (1² + 0²) = 0.00`. Right: `1 - (0.2² + 0.8²) = 1 - (0.04 + 0.64) = 0.32`.
- **Option C (Correct):** Weighted child Gini = `(10/20)×0.00 + (10/20)×0.32 = 0.16`. Reduction = `0.48 - 0.16 = 0.32`.
- **Option D (Incorrect):** Reduction is `Parent - Weighted Child = 0.48 - 0.16 = 0.32`, not `0.16`.

</details>

---

### 22. Question

A tiny 2-tree `RandomForestClassifier` trains on 2 features (`f0, f1`):
- In Tree 0, total impurity decrease across its splits is `40` (`f0` accounts for `24`, `f1` accounts for `16`).
- In Tree 1, total impurity decrease across its splits is `60` (`f0` accounts for `18`, `f1` accounts for `42`).

Remember that scikit-learn normalizes `feature_importances_` *within each tree first*, and then averages across trees. **What is the forest's `feature_importances_` vector `[imp_f0, imp_f1]`?**

- [ ] **A.** `[0.42, 0.58]`
- [ ] **B.** `[0.45, 0.55]`
- [ ] **C.** `[0.50, 0.50]`
- [ ] **D.** `[0.30, 0.70]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[42/100, 58/100] = [0.42, 0.58]` pools raw sums across trees before normalizing, which differs from scikit-learn's per-tree normalization followed by tree averaging.
- **Option B (Correct):** Tree 0 normalized: `[24/40, 16/40] = [0.60, 0.40]`. Tree 1 normalized: `[18/60, 42/60] = [0.30, 0.70]`. Averaging across the 2 trees: `f0 = (0.60 + 0.30)/2 = 0.45`, `f1 = (0.40 + 0.70)/2 = 0.55`.
- **Option C (Incorrect):** `[0.50, 0.50]` assumes equal split contributions.
- **Option D (Incorrect):** `[0.30, 0.70]` is only Tree 1's importance vector.

</details>

---

### 23. Question

In an ensemble of correlated trees with individual variance `σ² = 1.0` and pairwise correlation `ρ = 0.40`, compare `N = 50` trees, `N = 100` trees, and the infinite-tree limit `N -> ∞` using `Var = ρ·σ² + ((1 - ρ) / N)·σ²`.

Which statements are quantitatively accurate? (Select all that apply)

- [ ] **A.** At `N = 50`, `Var = 0.412`
- [ ] **B.** At `N = 100`, `Var = 0.406`
- [ ] **C.** As `N -> ∞`, `Var` approaches the irreducible floor `0.400`, explaining why `n_estimators` shows diminishing returns after ~50–100 trees
- [ ] **D.** Doubling `N` from `50` to `100` cuts total ensemble variance cleanly in half (`0.206`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.40 + (0.60 / 50) = 0.40 + 0.012 = 0.412`.
- **Option B (Correct):** `0.40 + (0.60 / 100) = 0.40 + 0.006 = 0.406`.
- **Option C (Correct):** `lim(N->∞) Var = ρ·σ² = 0.400`; going from 50 to 100 trees only reduces variance by `0.006`.
- **Option D (Incorrect):** Only the `(1 - ρ)σ² / N` term is halved (`0.012 -> 0.006`), while `ρ·σ² = 0.40` remains constant.

</details>

---

### 24. Question

Recall the bagging example in `Notes.md` and `video_summary.md`: an original dataset has `N = 1,000` observations, and each bag draws `M = 800` observations *with replacement*.

What is the approximate probability `(1 - 1/1000)⁸⁰⁰` that a given observation is excluded from a bag of size `800`, and roughly how many unique observations appear in that bag?

- [ ] **A.** Excluded prob `~0.4491` (`44.9%`); `~551` unique observations in-bag
- [ ] **B.** Excluded prob `~0.3677` (`36.8%`); `~632` unique observations in-bag
- [ ] **C.** Excluded prob `~0.2000` (`20.0%`); `800` unique observations in-bag
- [ ] **D.** Excluded prob `~0.8000` (`80.0%`); `~200` unique observations in-bag

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(1 - 1/1000)⁸⁰⁰ = 0.999⁸⁰⁰ ≈ 0.4491` (`≈ e⁻⁰·⁸`). Thus `1 - 0.4491 = 0.5509`, so `1,000 × 0.5509 ≈ 551` unique rows appear across the 800 draws (due to replacement duplicates).
- **Option B (Incorrect):** `0.3677` (`~632` unique) holds when bag size `M = N = 1,000`, not `M = 800`.
- **Option C (Incorrect):** `20%` excluded with `800` unique would occur only if sampling *without* replacement.
- **Option D (Incorrect):** `0.80` is `800 / 1,000`, not `(0.999)⁸⁰⁰`.

</details>

---

### 25. Question

A 6-sample training set (`S1` to `S6`) is fitted with a Random Forest (`oob_score=True`). Each sample's out-of-bag tree predictions (from trees that omitted that sample) are:

```rust
S1 (true y=0): OOB tree votes = [0, 0, 1]
S2 (true y=1): OOB tree votes = [1, 1, 0]
S3 (true y=1): OOB tree votes = [0, 0, 1]
S4 (true y=0): OOB tree votes = [1, 0, 1]
S5 (true y=1): OOB tree votes = [1, 1, 1]
S6 (true y=0): OOB tree votes = [0, 0, 0]
```

What is the exact `oob_score_` (rounded to 4 decimal places)? (Enter a decimal rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.6667`

#### Explanations:
1. Evaluate majority OOB vote per sample:
   - `S1`: majority `0` == true `0` (Correct)
   - `S2`: majority `1` == true `1` (Correct)
   - `S3`: majority `0` != true `1` (Incorrect)
   - `S4`: majority `1` != true `0` (Incorrect)
   - `S5`: majority `1` == true `1` (Correct)
   - `S6`: majority `0` == true `0` (Correct)
2. Total correct OOB predictions = `4` out of `6`.
3. `oob_score_ = 4 / 6 = 0.666666...`, rounded to 4 decimal places = `0.6667`.

</details>

---
### 26. Question

A 3-class `RandomForestClassifier` (`n_estimators = 4`, `classes_ = [0, 1, 2]`) produces the following class probability vectors for one test sample:
- Tree 0: `[0.60, 0.30, 0.10]`
- Tree 1: `[0.20, 0.50, 0.30]`
- Tree 2: `[0.30, 0.40, 0.30]`
- Tree 3: `[0.10, 0.60, 0.30]`

What are the ensemble's averaged `predict_proba` scores for `[class 0, class 1, class 2]` and its final `predict()` class?

- [ ] **A.** `[[0.30, 0.45, 0.25]]`; predicted class `1`
- [ ] **B.** `[[0.25, 0.75, 0.00]]`; predicted class `1`
- [ ] **C.** `[[0.45, 0.30, 0.25]]`; predicted class `0`
- [ ] **D.** `[[0.30, 0.40, 0.30]]`; predicted class `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Class 0: `(0.60+0.20+0.30+0.10)/4 = 1.20/4 = 0.30`. Class 1: `(0.30+0.50+0.40+0.60)/4 = 1.80/4 = 0.45`. Class 2: `(0.10+0.30+0.30+0.30)/4 = 1.00/4 = 0.25`. Highest probability is `0.45` at class `1`.
- **Option B (Incorrect):** `[0.25, 0.75, 0.00]` comes from counting hard votes `[1, 3, 0]` divided by `4`, rather than averaging probabilities.
- **Option C (Incorrect):** `0.45` belongs to class `1`, not class `0`.
- **Option D (Incorrect):** That is only Tree 2's probability vector, not the 4-tree average.

</details>

---

### 27. Question

Suppose a Gradient Boosting Regressor (`GradientBoostingRegressor`) starts from initial constant baseline prediction `F₀ = 50.0` with `learning_rate = 0.1` and fits 3 sequential trees. For a test point `x`, the 3 trees output residual adjustments `+20.0`, `+15.0`, and `-5.0`.

What is the final additive prediction `F₃(x) = F₀ + η · ∑ hₘ(x)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `53`

#### Explanations:
1. Sum of the 3 sequential tree adjustments = `20.0 + 15.0 - 5.0 = 30.0`.
2. Multiply by `learning_rate = 0.1`: `0.1 × 30.0 = 3.0`.
3. Add to initial baseline `F₀ = 50.0`: `50.0 + 3.0 = 53.0` (`53`).

</details>

---

### 28. Question

A 5-tree binary classifier (`classes_ = [0, 1]`) predicts on a test observation `x` with individual tree `predict_proba` outputs:
- Tree 0: `[0.55, 0.45]`
- Tree 1: `[0.52, 0.48]`
- Tree 2: `[0.51, 0.49]`
- Tree 3: `[0.05, 0.95]`
- Tree 4: `[0.07, 0.93]`

Compare hard majority voting against scikit-learn's soft probability averaging (`RandomForestClassifier.predict_proba` -> `argmax`). Which statements are true? (Select all that apply)

- [ ] **A.** Hard majority voting predicts class `0` (`3` votes for `0` vs `2` votes for `1`)
- [ ] **B.** Soft probability averaging gives `[[0.34, 0.66]]` and predicts class `1`
- [ ] **C.** Both hard voting and soft probability averaging agree on class `0`
- [ ] **D.** The strong confidence of Trees 3 and 4 (`0.95`, `0.93`) outweighs the weak `0.51–0.55` margins of Trees 0–2 under soft voting

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Trees 0, 1, and 2 each have class-0 prob > 0.50 (3 hard votes for `0`), while Trees 3 and 4 vote `1` (2 hard votes for `1`).
- **Option B (Correct):** Mean class-0 prob = `(0.55+0.52+0.51+0.05+0.07)/5 = 1.70/5 = 0.34`; mean class-1 prob = `(0.45+0.48+0.49+0.95+0.93)/5 = 3.30/5 = 0.66` -> predicts `1`.
- **Option C (Incorrect):** Hard voting predicts `0`, whereas soft probability averaging predicts `1`.
- **Option D (Correct):** Soft voting weights predictions by confidence probabilities rather than binary threshold counts.

</details>

---

### 29. Question

Compare the exact Out-of-Bag probability `(1 - 1/N)^N` for two training set sizes: `N = 100` vs. `N = 5,000`.

Which statement accurately compares the OOB proportions for `N = 100` and `N = 5,000`?

- [ ] **A.** Both are close to `e⁻¹ ≈ 0.3679`: `0.3660` for `N = 100` and `0.3678` for `N = 5,000`
- [ ] **B.** `N = 100` has OOB proportion `0.0100`, while `N = 5,000` has `0.0002`
- [ ] **C.** `N = 5,000` has a much smaller OOB proportion (`~0.05`) because larger datasets sample more rows
- [ ] **D.** `N = 100` has OOB proportion `0.6340`, while `N = 5,000` has `0.6322`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(1 - 1/100)¹⁰⁰ = 0.99¹⁰⁰ = 0.36603... ≈ 0.3660`, and `(1 - 1/5000)⁵⁰⁰⁰ = 0.36784... ≈ 0.3678`—rapidly converging to `e⁻¹ ≈ 0.3679` regardless of dataset size.
- **Option B (Incorrect):** `1/100` and `1/5000` are single-draw probabilities, not `N`-draw OOB probabilities.
- **Option C (Incorrect):** Because bootstrap bag size scales with `N`, the OOB proportion stays near `36.8%` for all large `N`.
- **Option D (Incorrect):** `0.6340` and `0.6322` are the *in-bag* unique proportions (`1 - OOB`).

</details>

---

### 30. Question

You compare two `GridSearchCV` experiments (both with `refit=False`):
- **Grid A:** `n_estimators=[50, 100]`, `max_depth=[3, 5, 7]`, `cv=5`
- **Grid B:** `n_estimators=[100]`, `max_depth=[3, 4, 5, 6, 7]`, `max_features=[3, 5, 7]`, `cv=3`

How many total Decision Trees are fitted in Grid A vs. Grid B, respectively?

- [ ] **A.** Grid A: `2,250` trees; Grid B: `4,500` trees
- [ ] **B.** Grid A: `3,000` trees; Grid B: `4,500` trees
- [ ] **C.** Grid A: `450` trees; Grid B: `1,500` trees
- [ ] **D.** Grid A: `2,250` trees; Grid B: `1,500` trees

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Grid A total trees = `(50 + 100) × 3 (depths) × 5 (folds) = 150 × 15 = 2,250`. Grid B total trees = `100 × 5 (depths) × 3 (max_features) × 3 (folds) = 100 × 45 = 4,500`.
- **Option B (Incorrect):** `3,000` treats both `n_estimators` values as `100` instead of `50 + 100 = 150`.
- **Option C (Incorrect):** `450` and `1,500` forgot to multiply by `cv` (`5` and `3`).
- **Option D (Incorrect):** Grid B multiplies `100 × 15 combos × 3 folds = 4,500`, not `1,500`.

</details>

---

### 31. Question

A dataset of `1,000` observations contains `650` benign (`class 0`) and `350` malignant (`class 1`) cases. You execute:
`X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`

What are the exact class counts in `y_train` and `y_test`? (Select all that apply)

- [ ] **A.** `y_train` has `800` total rows: `520` benign and `280` malignant
- [ ] **B.** `y_test` has `200` total rows: `130` benign and `70` malignant
- [ ] **C.** Both `y_train` and `y_test` maintain the exact `65% / 35%` class split
- [ ] **D.** `y_test` has `200` total rows split `100` benign and `100` malignant

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.8 × 650 = 520` benign, `0.8 × 350 = 280` malignant (`520 + 280 = 800`).
- **Option B (Correct):** `0.2 × 650 = 130` benign, `0.2 × 350 = 70` malignant (`130 + 70 = 200`).
- **Option C (Correct):** `520/800 = 0.65` and `130/200 = 0.65`, confirming `stratify=y` preserves proportions.
- **Option D (Incorrect):** `stratify=y` preserves original proportions (`65%/35%`), it does not rebalance classes to `50%/50%`.

</details>

---

### 32. Question

A `RandomForestRegressor` with `n_estimators = 4` predicts on a test observation whose true target is `y = 100`. The 4 individual trees predict `[88, 92, 108, 104]`.

What is the ensemble's squared error `(y - ŷ_ensemble)²`, and what is the average of the 4 trees' individual squared errors?

- [ ] **A.** Ensemble squared error: `4`; Average individual tree squared error: `72`
- [ ] **B.** Ensemble squared error: `2`; Average individual tree squared error: `36`
- [ ] **C.** Ensemble squared error: `72`; Average individual tree squared error: `4`
- [ ] **D.** Ensemble squared error: `0`; Average individual tree squared error: `64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Ensemble prediction = `(88 + 92 + 108 + 104)/4 = 392/4 = 98`. Ensemble squared error = `(100 - 98)² = 2² = 4`. Individual squared errors: `(100-88)²=144`, `(100-92)²=64`, `(100-108)²=64`, `(100-104)²=16`. Mean = `(144+64+64+16)/4 = 288/4 = 72`.
- **Option B (Incorrect):** `2` is absolute error `|100 - 98|`, not squared error `4`.
- **Option C (Incorrect):** Swaps ensemble and individual tree errors.
- **Option D (Incorrect):** The mean prediction is `98`, not `100`.

</details>

---

### 33. Question

In `RandomForest.ipynb`, `X_train` has `455` observations and `forest = RandomForestClassifier(n_estimators=100, oob_score=True, random_state=42)` is fitted.

Approximately how many of the `100` trees is any single training observation expected to be Out-of-Bag for (never included in that tree's bootstrap sample)? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `36.75`

#### Explanations:
1. For `N = 455`, the probability that a training row is omitted from any single tree's bootstrap bag is `(1 - 1/455)⁴⁵⁵ = 0.367474...`.
2. Across `100` independent trees, expected OOB tree count for that row = `100 × 0.367474 = 36.7474`, which rounds to `36.75` trees (or `~37` trees).

</details>

---

### 34. Question

Suppose a bagged ensemble uses **uncorrelated** trees (`ρ = 0`), each having prediction variance `σ² = 4.0`.

What is the minimum number of trees `N` (`n_estimators`) required so that the ensemble's prediction variance `σ² / N` is `<= 0.05`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `80`

#### Explanations:
1. Set up the inequality: `σ² / N <= 0.05`, with `σ² = 4.0`.
2. `4.0 / N <= 0.05` -> `N >= 4.0 / 0.05 = 80`.
3. Thus at least `80` uncorrelated trees are needed.

</details>

---

### 35. Question

Look at the Pre-Read loan-approval `n_estimators` sweep (`X_train` has `240` rows, `X_test` has `60` rows):
- `n_estimators=1`: `train_acc = 0.7083`, `test_acc = 0.5333`
- `n_estimators=100`: `train_acc = 0.9083`, `test_acc = 0.6167`

How many MORE training rows did `n_estimators=100` classify correctly compared to `n_estimators=1`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `48`

#### Explanations:
1. At `n_estimators=1`: `0.708333... × 240 = 170` correct training rows.
2. At `n_estimators=100`: `0.908333... × 240 = 218` correct training rows.
3. Difference = `218 - 170 = 48` additional correctly classified training observations (`48 / 240 = 0.2000`).

</details>

---

### 36. Question

Trace the exact execution of `RandomForest.ipynb` Cell 11 on `load_breast_cancer()` (`114` test samples):

```python
for n in [3, 4, 5, 6, 7]:
    f = RandomForestClassifier(n_estimators=50, max_depth=4, max_features=n, random_state=42)
    f.fit(X_train, y_train)
    print(f"max_features={n}: Test accuracy = {f.score(X_test, y_test):.4f}")
```

Actual output:
```rust
max_features=3: Test accuracy = 0.9561
max_features=4: Test accuracy = 0.9561
max_features=5: Test accuracy = 0.9561
max_features=6: Test accuracy = 0.9474
max_features=7: Test accuracy = 0.9561
```

How many total Decision Trees were built across the entire `for` loop, and how many test predictions were correct at `max_features=6`?

- [ ] **A.** `250` trees total; `108` correct test predictions at `max_features=6`
- [ ] **B.** `5` trees total; `109` correct test predictions at `max_features=6`
- [ ] **C.** `250` trees total; `109` correct test predictions at `max_features=6`
- [ ] **D.** `350` trees total; `107` correct test predictions at `max_features=6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The loop runs `5` iterations (`[3, 4, 5, 6, 7]`), fitting `50` trees per iteration = `5 × 50 = 250` trees. At `max_features=6`, `108 / 114 = 0.947368... ≈ 0.9474`.
- **Option B (Incorrect):** Each iteration fits a 50-tree forest (`5 × 50 = 250` trees), and `109/114 = 0.9561`, not `0.9474`.
- **Option C (Incorrect):** `109/114` is `0.9561`, whereas `max_features=6` dropped by 1 sample to `108/114 = 0.9474`.
- **Option D (Incorrect):** `350` assumes 7 iterations, and `107/114 = 0.9386`.

</details>

---

### 37. Question

Trace the following code run on `load_breast_cancer()` (`X_train`: `455 × 30`, `X_test`: `114 × 30`, `stratify=y, random_state=42`):

```python
rf100 = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)
depths = [t.get_depth() for t in rf100.estimators_[:3]]
leaves = [int(t.get_n_leaves()) for t in rf100.estimators_[:3]]
print(depths, leaves)
```

Python execution yields `[7, 7, 5]` and `[18, 21, 12]`. **Which statements accurately interpret this trace? (Select all that apply)**

- [ ] **A.** `rf100.estimators_[0]` reached depth `7` with `18` leaf nodes (well below the theoretical binary max of `2⁷ = 128` leaves)
- [ ] **B.** Even with `max_depth=None`, individual trees stopped splitting by depths `5–7` once leaves became pure
- [ ] **C.** `len(depths)` is `3` because `rf100.estimators_[:3]` slices the first 3 trees
- [ ] **D.** `rf100.estimators_[2]` has `12` internal split nodes and `5` leaf nodes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Depth `7` allows up to `128` leaves, yet the fitted tree stopped with `18` pure leaves due to asymmetric early pure branches.
- **Option B (Correct):** When nodes hit Gini = 0 on pure subsets, growth terminates naturally even when `max_depth=None`.
- **Option C (Correct):** `[:3]` slices indices `0, 1, 2`, giving length `3`.
- **Option D (Incorrect):** `5` is `get_depth()`, and `12` is `get_n_leaves()` (in a binary tree with `12` leaves, internal split nodes equal `12 - 1 = 11`).

</details>

---

### 38. Question

Trace the Iris snippet from `test_objective/random forest.ipynb` (`150` rows, `4` features, `3` classes):

```python
iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(iris.data, iris.target, test_size=0.2, random_state=42)
rfi = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)

print(rfi.estimators_[0].max_features_)
print(rfi.predict_proba(X_test[:1]))
print(rfi.predict(X_test[:1]))
```

Actual output from scikit-learn:
```rust
2
[[0.   0.99 0.01]]
[1]
```

Which statements accurately explain every line of this output? (Select all that apply)

- [ ] **A.** `max_features_` is `2` because `max_features='sqrt'` on `4` Iris features gives `int(√4) = 2`
- [ ] **B.** Out of `100` trees on `X_test[0]`, `99` predicted class `1` (or averaged to `0.99`) and `1` tree contributed `0.01` to class `2`
- [ ] **C.** `rfi.predict(X_test[:1])` returns `[1]` (`versicolor`) because index `1` has the highest probability (`0.99`)
- [ ] **D.** `rfi.predict_proba(X_test[:1])` has shape `(3, 1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Iris has 4 features, so `√4 = 2` candidate features are evaluated per split.
- **Option B (Correct):** `[[0., 0.99, 0.01]]` across 100 pure-leaf trees reflects 99 trees predicting class `1` and 1 tree predicting class `2`.
- **Option C (Correct):** `argmax([0., 0.99, 0.01]) = 1`.
- **Option D (Incorrect):** `X_test[:1]` has 1 sample and 3 classes, so `predict_proba` has shape `(1, 3)`, not `(3, 1)`.

</details>

---

### 39. Question

Trace the following `RandomForestRegressor` code verified in scikit-learn:

```python
import numpy as np
from sklearn.ensemble import RandomForestRegressor

X_reg = np.array([[1], [2], [3], [4], [5], [6]])
y_reg = np.array([10.0, 20.0, 30.0, 40.0, 50.0, 60.0])

rfr = RandomForestRegressor(n_estimators=5, max_depth=2, random_state=42).fit(X_reg, y_reg)
tree_preds = [float(t.predict([[3.5]])[0]) for t in rfr.estimators_]
# tree_preds evaluates to [30.0, 25.0, 25.0, 25.0, 40.0]
print(rfr.predict([[3.5]])[0])
```

What exact float does `print(rfr.predict([[3.5]])[0])` output? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `29`

#### Explanations:
1. `RandomForestRegressor.predict` computes the arithmetic mean of all `5` tree predictions in `rfr.estimators_`.
2. Sum = `30.0 + 25.0 + 25.0 + 25.0 + 40.0 = 145.0`.
3. Mean = `145.0 / 5 = 29.0` (`29`).

</details>

---

### 40. Question

Trace this `GradientBoostingClassifier` execution on the 3-class Iris dataset (`n_estimators = 10`):

```python
from sklearn.ensemble import GradientBoostingClassifier

gbc = GradientBoostingClassifier(n_estimators=10, max_depth=2, learning_rate=0.1, random_state=42)
gbc.fit(X_train, y_train)
print(gbc.estimators_.shape)
```

What does `gbc.estimators_.shape` print, and how many total decision trees are stored inside `gbc.estimators_`?

- [ ] **A.** `(10, 3)`; `30` trees total (one tree per class at each of the `10` boosting stages)
- [ ] **B.** `(10,)`; `10` trees total
- [ ] **C.** `(3, 10)`; `30` trees total
- [ ] **D.** `(10, 4)`; `40` trees total (one per feature)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For multiclass classification with `K = 3` classes (Iris), `GradientBoostingClassifier` builds `K = 3` regression trees at each boosting iteration, giving `estimators_.shape == (n_estimators, n_classes) = (10, 3)` (`30` trees).
- **Option B (Incorrect):** `(10,)` (or `(10, 1)`) only applies to binary classification (`(n_estimators, 1)`), not 3-class Iris.
- **Option C (Incorrect):** Rows are boosting stages (`10`) and columns are classes (`3`).
- **Option D (Incorrect):** The second axis is `n_classes` (`3`), not `n_features` (`4`).

</details>

---

### 41. Question

Trace the `gini(y)` function from `Untitled6.ipynb` Cell 11 on a 6-element multiclass array:

```python
import numpy as np

def gini(y):
    p = np.bincount(y) / len(y)
    return 1 - np.sum(p**2)

y_node = np.array([0, 0, 0, 1, 1, 2])
print(round(float(gini(y_node)), 4))
```

What exact value is printed?

- [ ] **A.** `0.3889`
- [ ] **B.** `0.5000`
- [ ] **C.** `0.6111`
- [ ] **D.** `0.6667`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.3889` is `∑ pᵢ²` (`(3/6)² + (2/6)² + (1/6)² = 9/36 + 4/36 + 1/36 = 14/36`), before subtracting from `1`.
- **Option B (Incorrect):** `0.5000` is the maximum Gini for 2 classes, not `[3, 2, 1]`.
- **Option C (Correct):** `np.bincount(y_node)` = `[3, 2, 1]`; `p = [3/6, 2/6, 1/6]`; `∑ p² = (9 + 4 + 1)/36 = 14/36`; `1 - 14/36 = 22/36 = 11/18 = 0.6111...`.
- **Option D (Incorrect):** `0.6667` (`2/3`) occurs only when the 3 classes are balanced `[2, 2, 2]`.

</details>

---

### 42. Question

Trace the `RandomForestClassifier` with `oob_score=True` on the stratified Breast Cancer split (`X_train`: `455 × 30`, `X_test`: `114 × 30`):

```python
rf_oob = RandomForestClassifier(n_estimators=50, random_state=42, oob_score=True).fit(X_train, y_train)
print(round(rf_oob.oob_score_, 4), rf_oob.oob_decision_function_.shape)
```

Actual verified output: `0.9451 (455, 2)`.

Why is `rf_oob.oob_decision_function_.shape` equal to `(455, 2)` and approximately how many training rows did `rf_oob` misclassify out-of-bag?

- [ ] **A.** `455` training rows × `2` classes; `25` out-of-bag training rows misclassified (`430 / 455 ≈ 0.9451`)
- [ ] **B.** `455` training rows × `2` classes; `6` out-of-bag rows misclassified
- [ ] **C.** `114` test rows × `4` features; `25` test rows misclassified
- [ ] **D.** `455` training rows × `2` classes; `430` rows misclassified

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `oob_decision_function_` stores out-of-bag probabilities over `X_train` (`455` rows, `2` classes). `0.9451 × 455 ≈ 430` correct OOB classifications -> `455 - 430 = 25` misclassified (`430/455 = 0.945055`).
- **Option B (Incorrect):** `6` errors would give `449/455 = 0.9868`.
- **Option C (Incorrect):** OOB scoring uses `X_train` (`455`), never `X_test` (`114`).
- **Option D (Incorrect):** `430` is the number *correctly* classified, not misclassified.

</details>

---

### 43. Question

Trace the `RandomForest.ipynb` Cell 9 sweep output:

```python
scores = []
for n in [1, 5, 10, 50, 100, 200]:
    f = RandomForestClassifier(n_estimators=n, random_state=42)
    f.fit(X_train, y_train)
    scores.append(round(f.score(X_test, y_test), 4))
print(scores)
```

`scores` evaluates to `[0.9474, 0.9386, 0.9386, 0.9561, 0.9561, 0.9561]`.
What does `len(scores)` equal, what is the index of the first `0.9561` in `scores`, and how many total trees were trained across the entire loop?

- [ ] **A.** `len = 6`, first index = `3`, total trees = `366`
- [ ] **B.** `len = 6`, first index = `4`, total trees = `366`
- [ ] **C.** `len = 5`, first index = `3`, total trees = `200`
- [ ] **D.** `len = 6`, first index = `3`, total trees = `200`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `scores` has `6` entries. Indexing from `0`: `0 -> 0.9474`, `1 -> 0.9386`, `2 -> 0.9386`, `3 -> 0.9561` (corresponding to `n=50`). Total trees built = `1 + 5 + 10 + 50 + 100 + 200 = 366`.
- **Option B (Incorrect):** Index `4` corresponds to `n=100`, whereas `0.9561` first appears at index `3` (`n=50`).
- **Option C (Incorrect):** There are 6 elements in `[1, 5, 10, 50, 100, 200]`, and `366` total trees.
- **Option D (Incorrect):** `200` is only the last iteration's tree count, not the loop total (`366`).

</details>

---

### 44. Question

Trace the `Pre-Read.md` Section D snippet:

```python
tree0 = rf.estimators_[0]
tree1 = rf.estimators_[1]

p0 = tree0.predict(X_test.iloc[:5].values)   # [1. 1. 0. 0. 0.]
p1 = tree1.predict(X_test.iloc[:5].values)   # [1. 1. 0. 0. 0.]
pf = rf.predict(X_test.iloc[:5])             # [1  1  0  1  1]

print(np.sum(p0 == pf), p0.dtype, pf.dtype)
```

What does `print(np.sum(p0 == pf), ...)` print for the integer count of matching predictions among these 5 rows, and why?

- [ ] **A.** `3`, because indices `0, 1, 2` match (`1, 1, 0`) while indices `3, 4` differ (`0.0 != 1`)
- [ ] **B.** `5`, because `p0` and `p1` agree on all 5 rows
- [ ] **C.** `0`, because `float64` `1.0` never equals `int64` `1` in NumPy
- [ ] **D.** `2`, because only indices `3, 4` match

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Comparing element-wise: `[1.==1, 1.==1, 0.==0, 0.==1, 0.==1]` yields `[True, True, True, False, False]`, whose sum is `3`. (`1.0 == 1` is `True` in NumPy/Python numeric comparison.)
- **Option B (Incorrect):** `p0` is compared against `pf` (the full forest), not against `p1`.
- **Option C (Incorrect):** NumPy promotes numeric types for equality comparison (`1.0 == 1` is `True`).
- **Option D (Incorrect):** `2` is the number of *mismatches*, not matches.

</details>

---

### 45. Question

Trace the `test_objective/random forest.ipynb` Cell 29 complete example on `load_iris()`:

```python
iris = load_iris()
X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
```

Which statements about the array shapes and outputs in this exact run are true? (Select all that apply)

- [ ] **A.** `X_train.shape == (120, 4)` and `X_test.shape == (30, 4)`
- [ ] **B.** `y_pred.shape == (30,)` and `accuracy_score(y_test, y_pred) == 1.0`
- [ ] **C.** `model.classes_` equals `array([0, 1, 2])` and `len(model.estimators_) == 100`
- [ ] **D.** `model.feature_importances_` has shape `(3,)` corresponding to the 3 Iris species

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `150` flowers split 80/20 gives `120` train and `30` test rows, each with `4` features.
- **Option B (Correct):** `y_pred` has `30` labels and Cell 29 prints `Accuracy: 100.00%` (`1.0`).
- **Option C (Correct):** Iris has 3 integer classes `[0, 1, 2]` and `n_estimators=100`.
- **Option D (Incorrect):** `feature_importances_` has length `n_features_in_ = 4`, not `n_classes = 3`.

</details>

---

### 46. Question

Trace the `joblib` save/load parity check from `Pre-Read.md` Section F:

```python
import joblib, numpy as np

rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42).fit(X_train, y_train)
joblib.dump(rf, 'model.joblib')
loaded_rf = joblib.load('model.joblib')

diffs = np.sum(rf.predict(X_test) != loaded_rf.predict(X_test))
max_prob_diff = np.max(np.abs(rf.predict_proba(X_test) - loaded_rf.predict_proba(X_test)))
print(diffs, max_prob_diff)
```

What exact values do `diffs` and `max_prob_diff` evaluate to?

- [ ] **A.** `0` and `0.0`
- [ ] **B.** `1` and `0.01`
- [ ] **C.** `0` and `0.5`
- [ ] **D.** Raises `AttributeError` because `loaded_rf` loses `predict_proba`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `joblib` serializes all learned tree structures and floating-point thresholds bit-for-bit, so predictions and predicted probabilities match identically (`0` differences, `0.0` max probability difference).
- **Option B (Incorrect):** There is zero randomness during inference or serialization.
- **Option C (Incorrect):** Probabilities are preserved identically just like class predictions.
- **Option D (Incorrect):** `loaded_rf` is a complete `RandomForestClassifier` instance retaining all methods and attributes.

</details>

---

### 47. Question

Trace the following tuning script that builds both a `DecisionTreeClassifier` sweep and a `RandomForestClassifier` sweep on `(X_train, y_train)` (`455 × 30`):

```python
dt_models = [DecisionTreeClassifier(max_depth=d, random_state=42).fit(X_train, y_train) for d in range(1, 10)]
rf_models = [RandomForestClassifier(n_estimators=n, max_depth=4, random_state=42).fit(X_train, y_train) for n in [10, 50, 100]]
total_trees = len(dt_models) + sum(len(m.estimators_) for m in rf_models)
print(total_trees)
```

What exact integer does `print(total_trees)` output? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `169`

#### Explanations:
1. `range(1, 10)` creates `9` `DecisionTreeClassifier` models (`1` tree each = `9` trees).
2. `[10, 50, 100]` creates `3` `RandomForestClassifier` models with `10 + 50 + 100 = 160` trees.
3. `total_trees = 9 + 160 = 169`.

</details>

---

### 48. Question

Trace what happens in `Untitled6.ipynb` Cell 11 if the typo is left vs fixed:

```python
def gini(y):
    p = np.bincount(y) / len(y)
    return 1 - np.sum(p**2)

res_typo = (print("gini:"), gini(np.array([0, 1, 0, 1])))
print("len:", len(res_typo), "idx0:", res_typo[0], "idx1:", res_typo[1])
```

What does the second `print(...)` line output?

- [ ] **A.** `len: 2 idx0: None idx1: 0.5`
- [ ] **B.** `len: 2 idx0: gini: idx1: 0.5`
- [ ] **C.** `len: 1 idx0: 0.5`
- [ ] **D.** Raises `TypeError` because `print()` cannot be placed inside a tuple

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `print("gini:")` prints `"gini:"` to stdout and returns `None`. `gini([0, 1, 0, 1])` returns `0.5`. Thus `res_typo` is the 2-tuple `(None, 0.5)`, printing `len: 2 idx0: None idx1: 0.5`.
- **Option B (Incorrect):** `print(...)` returns `None`, not the string `"gini:"`.
- **Option C (Incorrect):** `res_typo` has 2 elements `(None, 0.5)`.
- **Option D (Incorrect):** Calling `print()` inside a tuple expression is completely valid Python.

</details>

---

### 49. Question

Trace the following code checking `feature_importances_` across Iris (`model` from `test_objective/random forest.ipynb`):

```python
# sepal length: 0.108, sepal width: 0.030, petal length: 0.440, petal width: 0.422
imps = model.feature_importances_
order = np.argsort(imps)[::-1]
names = np.array(iris.feature_names)[order]
print(list(names))
```

What exact list is printed?

- [ ] **A.** `['petal length (cm)', 'petal width (cm)', 'sepal length (cm)', 'sepal width (cm)']`
- [ ] **B.** `['sepal width (cm)', 'sepal length (cm)', 'petal width (cm)', 'petal length (cm)']`
- [ ] **C.** `['petal width (cm)', 'petal length (cm)', 'sepal length (cm)', 'sepal width (cm)']`
- [ ] **D.** `['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.argsort(imps)` sorts ascending (`[1, 0, 3, 2]` corresponding to `0.030, 0.108, 0.422, 0.440`), and `[::-1]` reverses to descending (`[2, 3, 0, 1]`), indexing `['petal length (cm)', 'petal width (cm)', 'sepal length (cm)', 'sepal width (cm)']`.
- **Option B (Incorrect):** That is ascending order without `[::-1]`.
- **Option C (Incorrect):** `petal length (0.440)` is higher than `petal width (0.422)`.
- **Option D (Incorrect):** That is the original unsorted `iris.feature_names` order.

</details>

---

### 50. Question

Trace this multi-step pipeline combining `train_test_split`, `RandomForestClassifier`, and manual probability-to-label conversion on `load_breast_cancer()` (`569` rows):

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
rf.fit(X_train, y_train)

probs = rf.predict_proba(X_test)
manual_preds = (probs[:, 1] >= 0.5).astype(int)
print(probs.shape, np.array_equal(manual_preds, rf.predict(X_test)), int(np.sum(manual_preds == y_test)))
```

Which statements accurately reflect what this code prints? (Select all that apply)

- [ ] **A.** `probs.shape` is `(114, 2)`
- [ ] **B.** `np.array_equal(manual_preds, rf.predict(X_test))` is `True`
- [ ] **C.** `np.sum(manual_preds == y_test)` equals `109` (matching `0.956140350877193 × 114`)
- [ ] **D.** `probs[:, 1]` holds predicted probabilities for `y = 0` (`malignant`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `114` test samples × `2` classes gives shape `(114, 2)`.
- **Option B (Correct):** Because `probs[:, 0] + probs[:, 1] == 1.0`, `probs[:, 1] > 0.5` is equivalent to `argmax` predicting `1`, and no test sample hits an exact `0.50` tie here, so `manual_preds` equals `rf.predict(X_test)`.
- **Option C (Correct):** `RandomForest.ipynb` Cell 6 reports `Test accuracy: 0.956140350877193`, which equals `109 / 114`.
- **Option D (Incorrect):** Since `rf.classes_` is `[0, 1]`, column `0` (`probs[:, 0]`) is class `0` and column `1` (`probs[:, 1]`) is class `1`.

</details>
