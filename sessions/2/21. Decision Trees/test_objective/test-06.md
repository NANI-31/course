# Decision Trees Objective Test — Set 06

**Focus:** Pre-Pruning Hyperparameters (`max_depth`, `min_samples_split`, `min_samples_leaf`, `max_leaf_nodes`, `max_features`) (Questions 51–60)

---

### 51. Question

A credit-risk engineer constrains a binary CART `DecisionTreeClassifier` by setting `max_depth=3` (where the root node sits at depth `0`) and leaves all other hyperparameters at their defaults.

What is the maximum number of leaf nodes this trained tree can possibly contain?

- [ ] **A.** `6` leaf nodes (`2 × 3`)
- [ ] **B.** `8` leaf nodes (`2³`)
- [ ] **C.** `15` leaf nodes (`2⁴ − 1`)
- [ ] **D.** `16` leaf nodes (`2⁴`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Doubling the depth (`2 × 3 = 6`) treats tree growth as linear rather than exponential; each level in a binary tree can double the number of nodes from the level above.
- **Option B (Correct):** A full binary tree of depth `d` has at most `2ᵈ` leaf nodes. With `max_depth=3` (root at depth `0`), the maximum leaf count is `2³ = 8` (along with at most `2³ − 1 = 7` internal nodes, totaling `15` nodes).
- **Option C (Incorrect):** `15` (`2⁴ − 1`) is the maximum total number of nodes (root + internal + leaf nodes combined) in a depth-`3` tree, not the number of leaf nodes alone.
- **Option D (Incorrect):** `16` (`2⁴`) is the maximum number of leaves for `max_depth=4`, not `max_depth=3`.

</details>

---

### 52. Question

During training, a decision tree with `min_samples_split=20` reaches an internal candidate node containing `18` training samples: `10` belong to Class `0` and `8` belong to Class `1` (`Gini ≈ 0.494`).

What does scikit-learn's `DecisionTreeClassifier` do at this node?

- [ ] **A.** It splits the node anyway because `Gini ≈ 0.494` is still far above `0`.
- [ ] **B.** It borrows `2` samples from its sibling node so that the node reaches `20` samples before splitting.
- [ ] **C.** It immediately stops expanding this branch and converts the node into a leaf predicting Class `0`.
- [ ] **D.** It raises a `ValueError` because `18 < min_samples_split`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `min_samples_split` is a hard pre-pruning eligibility constraint; even a maximally impure node cannot be split if its sample count is strictly below `min_samples_split`.
- **Option B (Incorrect):** Decision tree nodes partition data strictly top-down without transferring or borrowing rows across sibling branches.
- **Option C (Correct):** Because `18 < 20`, the node does not satisfy `min_samples_split=20`. It immediately becomes a terminal leaf node and outputs the majority class among its `18` samples (`Class 0`, with `10/18` support).
- **Option D (Incorrect):** Reaching a node with fewer samples than `min_samples_split` is normal stopping behavior during tree growth, not an error condition.

</details>

---

### 53. Question

A data scientist trains a `DecisionTreeClassifier(min_samples_split=20, min_samples_leaf=10)` and inspects an eligible node containing `24` samples. Two candidate splits decrease impurity:

| Candidate Split | Left Child Samples | Right Child Samples | Weighted Child Gini |
| :--- | :---: | :---: | :---: |
| Split 1 (`tenure ≤ 3`) | 6 | 18 | 0.21 |
| Split 2 (`charges ≤ 70`) | 11 | 13 | 0.28 |

Which action does the algorithm take at this node?

- [ ] **A.** It rejects Split 1 because its left child has `6 < 10` samples, and chooses Split 2 (`11` and `13` samples both satisfy `min_samples_leaf=10`).
- [ ] **B.** It chooses Split 1 because `0.21 < 0.28`, and then pads the left leaf to `10` samples by duplicating `4` rows.
- [ ] **C.** It rejects both splits because `24` is too close to `min_samples_split=20` to form two children.
- [ ] **D.** It accepts Split 1 because the combined sample count (`6 + 18 = 24`) is at least `min_samples_leaf=10`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Although `24 ≥ 20` makes the parent eligible to split, `min_samples_leaf=10` requires **both** resulting child nodes to contain at least `10` samples. Split 1 fails (`6 < 10`), so it is filtered out; Split 2 satisfies `11 ≥ 10` and `13 ≥ 10` and is selected.
- **Option B (Incorrect):** CART never duplicates rows to meet `min_samples_leaf`; invalid candidate thresholds are simply excluded from consideration.
- **Option C (Incorrect):** Any node with `N ≥ 20` (and at least `2 × min_samples_leaf = 20`) can legally split as long as a threshold puts at least `10` samples on each side.
- **Option D (Incorrect):** `min_samples_leaf` applies independently to every child leaf created by the split, not to the sum of samples in the parent.

</details>

---

### 54. Question

A machine learning engineer is explaining how `max_depth` controls the bias-variance tradeoff in a `DecisionTreeClassifier`.

Which three statements are correct?

- [ ] **A.** Setting `max_depth=1` produces a single-split "decision stump" that typically exhibits high bias (underfitting) on complex datasets.
- [ ] **B.** Setting `max_depth=4` forces every single root-to-leaf path in the trained tree to have an exact depth of `4`.
- [ ] **C.** Leaving `max_depth=None` allows the tree to grow until every leaf is pure or contains fewer than `min_samples_split` samples, frequently causing high variance (overfitting).
- [ ] **D.** Lowering `max_depth` restricts the maximum number of sequential feature interactions the tree can model along any single decision path.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** A depth-`1` tree can only apply one condition on one feature, giving it very low capacity and typically high bias on non-trivial problems.
- **Option B (Incorrect):** `max_depth=4` sets an **upper bound**, not a mandatory exact depth; any branch that becomes pure (`Gini = 0`) or hits `min_samples_split` at depth `2` or `3` terminates early.
- **Option C (Correct):** An unconstrained tree (`max_depth=None`, `min_samples_leaf=1`) can carve out tiny leaves around individual training points and label noise, memorizing the training set and inflating variance.
- **Option D (Correct):** Because each level adds one conditional test, a path of depth `d` can capture at most `d`-way feature interactions.

</details>

---

### 55. Question

In scikit-learn, `min_samples_leaf` can be supplied either as an integer or as a floating-point fraction of total training samples `N`. An analyst fits a `DecisionTreeClassifier(min_samples_leaf=0.02)` on a training set containing `N = 820` rows.

What is the exact minimum number of training samples required in every leaf node?

- [ ] **A.** `2` samples
- [ ] **B.** `16` samples
- [ ] **C.** `20` samples
- [ ] **D.** `17` samples

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `0.02` represents `2%` of the training rows (`0.02 × 820`), not an absolute count of `2` rows.
- **Option B (Incorrect):** `0.02 × 820 = 16.4`, and scikit-learn uses the ceiling (`ceil`), not floor or standard rounding down, so `16` is one sample too small.
- **Option C (Incorrect):** `20` would correspond to `N = 1,000` (since `0.02 × 1,000 = 20`), not `N = 820`.
- **Option D (Correct):** When `min_samples_leaf` is a float, scikit-learn enforces `ceil(min_samples_leaf × N) = ceil(0.02 × 820) = ceil(16.4) = 17` samples per leaf.

</details>

---

### 56. Question

An analytics team trains a `DecisionTreeClassifier(max_leaf_nodes=6)` without setting `max_depth`.

How does scikit-learn construct this tree, and how many internal decision nodes will it have if it reaches the full 6-leaf budget?

- [ ] **A.** It builds depth-first from left to right until 6 leaves exist, creating `6` internal decision nodes.
- [ ] **B.** It grows best-first by repeatedly splitting whichever frontier leaf yields the largest impurity reduction, creating `5` internal decision nodes.
- [ ] **C.** It grows strictly breadth-first level by level so all leaves sit at the same depth, creating `3` internal decision nodes.
- [ ] **D.** It grows an unconstrained tree first and then randomly deletes leaves until only 6 remain, creating `7` internal decision nodes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** When `max_leaf_nodes` is specified, scikit-learn switches from depth-first expansion to best-first expansion, and a binary tree with `L = 6` leaves has `L − 1 = 5` internal nodes, not `6`.
- **Option B (Correct):** With `max_leaf_nodes` set, scikit-learn maintains a priority queue of candidate frontier splits and expands the node offering the highest weighted impurity reduction at each step. Each binary split replaces 1 leaf with 2 leaves (net `+1` leaf and `+1` internal node), so reaching `6` leaves takes exactly `6 − 1 = 5` internal splits.
- **Option C (Incorrect):** Best-first expansion can expand one side deeper than another if impurity drops faster there; it does not enforce uniform leaf depth.
- **Option D (Incorrect):** `max_leaf_nodes` is a pre-pruning best-first growth constraint, not random post-hoc leaf deletion.

</details>

---

### 57. Question

A data scientist sets `max_features="sqrt"` inside a `DecisionTreeClassifier` trained on a dataset with `36` input features.

Which two statements accurately describe the effect of this setting?

- [ ] **A.** Before training starts, the tree permanently discards `30` features and uses the exact same `6` features for every split in the entire tree.
- [ ] **B.** At each individual node split, the tree randomly selects `√36 = 6` candidate features and searches for the best split only among those `6`.
- [ ] **C.** Setting `max_features="sqrt"` makes training deterministic even when `random_state=None`.
- [ ] **D.** Compared to `max_features=None`, training each split is faster, and `random_state` should be fixed if exact reproducibility is required.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** Feature subsampling happens freshly at **every node**, so all `36` features still have an opportunity to be selected somewhere in the tree.
- **Option B (Correct):** `max_features="sqrt"` evaluates `int(√d) = 6` randomly chosen features at every candidate split (the same mechanism popularized by Random Forests).
- **Option C (Incorrect):** Randomly subsampling `6` features per node introduces stochasticity, making results vary across runs unless `random_state` is fixed.
- **Option D (Correct):** Scanning `6` features instead of `36` speeds up split search by roughly `6×`, and pinning `random_state` guarantees reproducible random feature draws.

</details>

---

### 58. Question

A `DecisionTreeClassifier` is trained on `N = 200` total rows with `min_impurity_decrease=0.05`. At a mid-tree node containing `N_t = 50` samples and parent impurity `I_parent = 0.48`, the best candidate split partitions the node into:

- **Left child:** `N_L = 30` samples, `I_L = 0.30`
- **Right child:** `N_R = 20` samples, `I_R = 0.40`

Scikit-learn accepts a split only when the sample-weighted impurity decrease satisfies:
`ΔI_weighted = (N_t / N) × [ I_parent − (N_L / N_t) × I_L − (N_R / N_t) × I_R ] ≥ min_impurity_decrease`

What is `ΔI_weighted`, and is this split accepted or rejected?

- [ ] **A.** `ΔI_weighted = 0.140` — accepted because `0.140 ≥ 0.05`
- [ ] **B.** `ΔI_weighted = 0.340` — accepted because `0.340 ≥ 0.05`
- [ ] **C.** `ΔI_weighted = 0.035` — rejected because `0.035 < 0.05`
- [ ] **D.** `ΔI_weighted = 0.070` — accepted because `0.070 ≥ 0.05`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.140` is the local unscaled drop (`0.48 − 0.34 = 0.14`), omitting the crucial global sample-proportion weight `N_t / N = 50 / 200 = 0.25`.
- **Option B (Incorrect):** `0.340` is the weighted child impurity `(30/50) × 0.30 + (20/50) × 0.40 = 0.18 + 0.16 = 0.34`, not the impurity decrease.
- **Option C (Correct):** First compute the child weighted Gini: `(30 / 50) × 0.30 + (20 / 50) × 0.40 = 0.18 + 0.16 = 0.34`. The local drop is `0.48 − 0.34 = 0.14`. Scaling by the node's fraction of the full dataset (`50 / 200 = 0.25`) gives `ΔI_weighted = 0.25 × 0.14 = 0.035`. Because `0.035 < 0.05`, the split is rejected.
- **Option D (Incorrect):** `0.070` mistakenly multiplies by `0.50` instead of `50 / 200 = 0.25`.

</details>

---

### 59. Question

An ML engineer sweeps `max_depth` for a customer-churn `DecisionTreeClassifier` using 5-fold cross-validation and logs the following table:

| `max_depth` | Mean Train Accuracy | Mean CV Validation Accuracy | Average Leaf Count |
| :---: | :---: | :---: | :---: |
| 1 | 0.72 | 0.71 | 2 |
| 3 | 0.83 | 0.82 | 8 |
| 5 | 0.90 | 0.88 | 24 |
| 9 | 0.97 | 0.84 | 135 |
| 18 | 1.00 | 0.79 | 612 |

Which `max_depth` value best balances the bias-variance tradeoff based on these results?

- [ ] **A.** `max_depth=5`, where validation accuracy peaks (`0.88`) with only a small generalization gap (`0.02`) and compact structure (`24` leaves).
- [ ] **B.** `max_depth=18`, because it achieves perfect `1.00` training accuracy.
- [ ] **C.** `max_depth=1`, because it has the smallest gap between training and validation accuracy (`0.01`).
- [ ] **D.** `max_depth=9`, because having over `100` leaves guarantees stronger real-world recall.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `max_depth=5`, CV validation accuracy reaches its highest value (`0.88`) while keeping the train-validation gap small (`0.90 − 0.88 = 0.02`). Going deeper (`9` or `18`) memorizes training noise and degrades validation accuracy.
- **Option B (Incorrect):** `max_depth=18` severely overfits (`1.00` train vs `0.79` CV validation — a `0.21` gap).
- **Option C (Incorrect):** A tiny train-validation gap at `0.72` / `0.71` signals high bias (underfitting), leaving `17` percentage points of validation accuracy on the table compared to `max_depth=5`.
- **Option D (Incorrect):** Expanding from `24` to `135` leaves drops CV accuracy from `0.88` to `0.84`, indicating overfitting rather than improvement.

</details>

---

### 60. Question

A senior practitioner warns her team about the limitations of relying solely on aggressive pre-pruning (`max_depth`, `min_impurity_decrease`, `min_samples_split`) when training decision trees.

Which three statements accurately describe pre-pruning and its trade-offs?

- [ ] **A.** Pre-pruning suffers from the "horizon effect": stopping early on a split with small immediate impurity gain can prevent the tree from discovering a much stronger split one level deeper (such as an XOR-style interaction).
- [ ] **B.** Pre-pruning reduces training time because branches terminate early instead of expanding to full depth.
- [ ] **C.** Pre-pruning mathematically guarantees finding the globally optimal subtree across all possible depths in a single pass.
- [ ] **D.** Because pre-pruning thresholds (`max_depth`, `min_samples_leaf`, `min_impurity_decrease`) interact with one another, tuning them requires cross-validation rather than fixed universal defaults.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Because greedy tree builders look only one split ahead, a strict pre-pruning threshold like `min_impurity_decrease` can abort a node before a two-step interaction becomes visible.
- **Option B (Correct):** Stopping expansion early avoids computing splits for hundreds of deep sub-nodes, speeding up `fit()`.
- **Option C (Incorrect):** Greedy top-down pre-pruning is myopic and offers no guarantee of finding the globally optimal subtree; post-pruning (`ccp_alpha`) is often used specifically to mitigate early-stopping myopia.
- **Option D (Correct):** The optimal pre-pruning values depend heavily on dataset size, noise level, and class balance, so they must be tuned via cross-validation.

</details>

---
