# Decision Trees Objective Test — Set 07

**Focus:** Entropy vs. Gini Impurity & Cost-Complexity Pruning (`ccp_alpha`) (Questions 61–70)

---

### 61. Question

A multi-class decision tree node contains `8` training samples distributed across three classes:
- Class A: `4` samples
- Class B: `2` samples
- Class C: `2` samples

Using base-2 logarithm (`H = − ∑ pₖ × log₂(pₖ)`):

What is the exact Shannon Entropy of this node?

- [ ] **A.** `0.625` bits
- [ ] **B.** `1.000` bit
- [ ] **C.** `1.500` bits
- [ ] **D.** `2.000` bits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.625` is the **Gini impurity** of this node (`1 − (0.5² + 0.25² + 0.25²) = 1 − 0.375 = 0.625`), not its Entropy.
- **Option B (Incorrect):** `1.000` bit is the maximum entropy for a balanced 2-class node (`50/50`), whereas this node has 3 active classes.
- **Option C (Correct):** The class proportions are `p_A = 4/8 = 0.5`, `p_B = 2/8 = 0.25`, and `p_C = 2/8 = 0.25`. Using `log₂(0.5) = −1` and `log₂(0.25) = −2`:
  `H = − [ 0.5 × (−1) + 0.25 × (−2) + 0.25 × (−2) ] = 0.5 + 0.5 + 0.5 = 1.500` bits.
- **Option D (Incorrect):** `2.000` bits requires at least `4` equally likely classes (`log₂(4) = 2.0`), which exceeds the maximum possible entropy for a 3-class node (`log₂(3) ≈ 1.585`).

</details>

---

### 62. Question

A root node holds `16` samples across three classes (`8` Class A, `4` Class B, `4` Class C), giving `H(root) = 1.50` bits. A candidate split partitions the root into two children:

- **Left child (`8` samples):** `8` Class A, `0` Class B, `0` Class C
- **Right child (`8` samples):** `0` Class A, `4` Class B, `4` Class C

What is the exact Information Gain (`IG = H(parent) − H_weighted(children)`) of this split?

- [ ] **A.** `1.00` bit
- [ ] **B.** `0.50` bits
- [ ] **C.** `1.50` bits
- [ ] **D.** `0.75` bits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The left child is pure (`H(left) = 0.00` bits). The right child is an exact 50/50 split between Class B and Class C (`H(right) = 1.00` bit). The weighted child entropy is `(8/16) × 0.00 + (8/16) × 1.00 = 0.50` bits. Subtracting from the root gives `IG = 1.50 − 0.50 = 1.00` bit.
- **Option B (Incorrect):** `0.50` bits is the weighted child entropy, before subtracting from `H(root) = 1.50`.
- **Option C (Incorrect):** `1.50` bits would only occur if **both** children were completely pure (`H_weighted = 0.00`), but the right child still has `H = 1.00` bit.
- **Option D (Incorrect):** `0.75` bits results from incorrectly halving the root entropy instead of computing the weighted child entropy.

</details>

---

### 63. Question

Two engineers debate whether to configure `DecisionTreeClassifier` with `criterion="gini"` (default) or `criterion="entropy"`.

Which three statements accurately compare Gini Impurity and Entropy?

- [ ] **A.** Gini avoids computing logarithms (`log₂`), making it slightly faster per candidate split than Entropy.
- [ ] **B.** For a binary classification node, Gini peaks at `0.50` (at a `50/50` split), whereas Entropy peaks at `1.00` bit (also at a `50/50` split).
- [ ] **C.** On most real-world tabular datasets, switching from Gini to Entropy consistently boosts test accuracy by `10%` to `15%`.
- [ ] **D.** Gini tends to isolate the single most frequent class in its own branch slightly more aggressively, whereas Entropy tends to produce slightly more balanced trees.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Gini only squares class proportions (`1 − ∑ pₖ²`), avoiding floating-point logarithm calls (`log₂(pₖ)`), which gives it a modest speed edge.
- **Option B (Correct):** Both metrics hit `0` at pure nodes (`p = 1`) and reach their binary maximum at `p = 0.5`, where `Gini = 0.5` and `Entropy = 1.0`.
- **Option C (Incorrect):** Empirical benchmarks show Gini and Entropy agree on roughly `98%` of splits and deliver nearly identical generalization accuracy on most tabular datasets.
- **Option D (Correct):** Because `−p log₂(p)` penalizes mid-range mixed distributions slightly differently than `p(1 − p)`, Entropy mildly favors balanced splits while Gini slightly favors peeling off the dominant class first.

</details>

---

### 64. Question

A node in a `4`-class image-tag decision tree contains an exact uniform distribution: `25%` each of Classes `0`, `1`, `2`, and `3`.

What are the exact Gini Impurity and Entropy of this maximally impure 4-class node?

- [ ] **A.** `Gini = 0.50`, `Entropy = 1.00`
- [ ] **B.** `Gini = 0.25`, `Entropy = 4.00`
- [ ] **C.** `Gini = 0.80`, `Entropy = 1.50`
- [ ] **D.** `Gini = 0.75`, `Entropy = 2.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `0.50` and `1.00` are the maximum values for a `2`-class node, not a `4`-class node.
- **Option B (Incorrect):** `0.25` is `∑ pₖ²` before subtracting from `1`, and `4.00` is the class count `K` rather than `log₂(K)`.
- **Option C (Incorrect):** Neither `0.80` (`1 − 1/5`, for `5` classes) nor `1.50` matches a uniform `4`-class distribution.
- **Option D (Correct):** For `K = 4` uniform classes (`pₖ = 0.25`):
  - `Gini = 1 − 4 × (0.25)² = 1 − 4 × 0.0625 = 1 − 0.25 = 0.75` (general formula: `1 − 1/K`).
  - `Entropy = − 4 × 0.25 × log₂(0.25) = − 1 × (−2) = 2.00` bits (general formula: `log₂(K)`).

</details>

---

### 65. Question

Minimal Cost-Complexity Pruning evaluates every candidate pruned subtree `T` using the penalized objective:

`R_α(T) = R(T) + α × |T|`

where `R(T)` is the total sample-weighted leaf impurity of subtree `T`, `|T|` is the number of terminal leaf nodes, and `α ≥ 0` is scikit-learn's `ccp_alpha` parameter.

What happens as `ccp_alpha` is increased from `0` toward progressively larger positive values?

- [ ] **A.** The tree adds more leaves to minimize `α × |T|`, increasing depth and variance.
- [ ] **B.** Each extra leaf becomes more expensive, causing weaker subtrees to be pruned away — reducing `|T|`, lowering variance, and eventually collapsing the tree to a single root leaf.
- [ ] **C.** Only `max_features` changes, while the number of leaf nodes `|T|` remains completely constant.
- [ ] **D.** Training accuracy strictly increases as `ccp_alpha` increases because noisy leaves are removed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding leaves increases `|T|` and therefore **increases** the penalty `α × |T|`, moving opposite to minimization.
- **Option B (Correct):** Larger `α` increases the per-leaf complexity penalty. Subtrees whose impurity reduction does not justify their extra leaves are collapsed into single leaves, shrinking tree size and variance until, for sufficiently large `α`, only the root node remains (`|T| = 1`).
- **Option C (Incorrect):** `ccp_alpha` directly controls post-pruning of nodes/leaves and does not modify `max_features`.
- **Option D (Incorrect):** Pruning merges leaves and increases (or maintains) training impurity `R(T)`, so training accuracy monotonically decreases or stays flat — it is **validation/test** accuracy that can improve when overfitting is reduced.

</details>

---

### 66. Question

An internal node `t` in a trained decision tree currently anchors a subtree `T_t` containing `|T_t| = 4` terminal leaves with a combined weighted leaf impurity of `R(T_t) = 0.06`. If `T_t` is pruned away and node `t` itself becomes a single leaf, its weighted impurity is `R(t) = 0.15`.

Recall the effective alpha threshold formula:
`α_eff(t) = (R(t) − R(T_t)) / (|T_t| − 1)`

At what exact `ccp_alpha` threshold (`α_eff`) does collapsing subtree `T_t` into leaf `t` become optimal?

- [ ] **A.** `0.0225`
- [ ] **B.** `0.0900`
- [ ] **C.** `0.0300`
- [ ] **D.** `0.0450`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.0225 = 0.09 / 4` mistakenly divides by `|T_t| = 4` instead of the net reduction in leaf count `|T_t| − 1 = 3`.
- **Option B (Incorrect):** `0.0900 = 0.15 − 0.06` is the raw impurity difference without normalizing per removed leaf.
- **Option C (Correct):** Collapsing `T_t` eliminates `|T_t| − 1 = 4 − 1 = 3` leaves at an impurity cost of `0.15 − 0.06 = 0.09`, so `α_eff = 0.09 / 3 = 0.0300`. Verify: at `α = 0.03`, `R_α(T_t) = 0.06 + 0.03 × 4 = 0.18` and `R_α(t) = 0.15 + 0.03 × 1 = 0.18`; for any `ccp_alpha ≥ 0.03`, pruning is preferred.
- **Option D (Incorrect):** `0.0450 = 0.09 / 2` divides by `2` instead of `4 − 1 = 3`.

</details>

---

### 67. Question

A freshly grown unpruned tree contains two candidate internal nodes that could be collapsed during the first step of weakest-link cost-complexity pruning:

| Subtree | Collapsed Node Impurity `R(t)` | Subtree Leaf Impurity `R(T_t)` | Subtree Leaves `\|T_t\|` |
| :--- | :---: | :---: | :---: |
| Subtree `T₁` | 0.20 | 0.14 | 3 |
| Subtree `T₂` | 0.18 | 0.10 | 5 |

Which subtree is the "weakest link" pruned FIRST as `ccp_alpha` increases above `0`, and why?

- [ ] **A.** Subtree `T₂`, because its effective alpha `α_eff(T₂) = 0.02` is lower than `α_eff(T₁) = 0.03` (less impurity reduction per extra leaf).
- [ ] **B.** Subtree `T₁`, because its total impurity reduction (`0.06`) is smaller than Subtree `T₂`'s total impurity reduction (`0.08`).
- [ ] **C.** Subtree `T₁`, because it has fewer leaves (`3 < 5`), so smaller subtrees are always pruned first.
- [ ] **D.** Neither is pruned until `ccp_alpha` exceeds `0.20`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Compute `α_eff = (R(t) − R(T_t)) / (|T_t| − 1)` for both:
  - `α_eff(T₁) = (0.20 − 0.14) / (3 − 1) = 0.06 / 2 = 0.03`.
  - `α_eff(T₂) = (0.18 − 0.10) / (5 − 1) = 0.08 / 4 = 0.02`.
  Weakest-link pruning always removes the subtree with the **smallest** `α_eff` first, because it delivers the least impurity improvement per added leaf (`0.02 < 0.03`).
- **Option B (Incorrect):** Looking only at raw drop (`0.06` vs `0.08`) ignores that `T₂` consumes `4` extra leaves whereas `T₁` consumes only `2`.
- **Option C (Incorrect):** Leaf count alone does not determine pruning order; a larger subtree with modest gain per leaf is pruned before a compact subtree with high gain per leaf.
- **Option D (Incorrect):** Pruning begins as soon as `ccp_alpha` reaches the minimum effective alpha (`0.02`), far below `0.20`.

</details>

---

### 68. Question

An ML engineer runs the following scikit-learn snippet to inspect post-pruning candidates:

```python
clf = DecisionTreeClassifier(random_state=42)
path = clf.cost_complexity_pruning_path(X_train, y_train)
ccp_alphas, impurities = path.ccp_alphas, path.impurities
```

Which two statements accurately describe `ccp_alphas` and `impurities`?

- [ ] **A.** Both `ccp_alphas` and `impurities` are monotonically non-decreasing, ending with the alpha value that collapses the entire tree down to a single root node.
- [ ] **B.** Calling `cost_complexity_pruning_path(X_train, y_train)` automatically evaluates `X_test` via 5-fold cross-validation and returns only the single best `ccp_alpha`.
- [ ] **C.** Practitioners commonly slice `ccp_alphas[:-1]` when fitting candidate pruned trees so they exclude the trivial single-node root tree at the very end.
- [ ] **D.** Setting `ccp_alpha = 0.0` prunes every branch and leaves only the root node.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** As pruning progresses from the full tree (`ccp_alpha = 0`) to the root-only tree, each step removes the weakest link, monotonically increasing both the effective alpha threshold and total training leaf impurity.
- **Option B (Incorrect):** `cost_complexity_pruning_path` computes all critical pruning thresholds strictly from `X_train, y_train`; selecting the best alpha still requires cross-validation or a separate validation set.
- **Option C (Correct):** The last element in `ccp_alphas` corresponds to the degenerate 1-node tree (majority-class constant predictor), so dropping it via `ccp_alphas[:-1]` is standard practice.
- **Option D (Incorrect):** `ccp_alpha = 0.0` is the default setting and applies **no** cost-complexity post-pruning at all.

</details>

---

### 69. Question

A fraud-detection dataset contains a clean XOR-style interaction between two features (`device_new` and `international_tx`): neither feature reduces Gini impurity significantly on its own at the root, but splitting on `device_new` first followed by `international_tx` separates fraudulent from legitimate transactions cleanly.

Why does post-pruning (`ccp_alpha`) outperform aggressive pre-pruning (`min_impurity_decrease=0.05`) on this dataset?

- [ ] **A.** Because post-pruning transforms `device_new` and `international_tx` into polynomial interaction terms automatically before building the tree.
- [ ] **B.** Because post-pruning disables Gini impurity and uses Euclidean distance instead.
- [ ] **C.** Because post-pruning guarantees zero training error even when `ccp_alpha` is very large.
- [ ] **D.** Because post-pruning allows the full tree to grow past the low-gain first split so the strong second-level interaction is discovered, then prunes back only genuinely noisy branches afterward.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Cost-complexity pruning does not engineer polynomial features; it operates purely by growing a CART tree and pruning subtrees afterward.
- **Option B (Incorrect):** CART post-pruning continues to use Gini/Entropy (classification) or MSE/MAE (regression), never Euclidean distance.
- **Option C (Incorrect):** Large `ccp_alpha` values prune leaves and increase training error; the goal is better generalization, not zero training error.
- **Option D (Correct):** Pre-pruning with `min_impurity_decrease=0.05` halts right at the root due to the horizon effect. Growing first and post-pruning with `ccp_alpha` evaluates the combined impurity drop of the entire 2-level subtree, preserving the valuable interaction while trimming noisy leaves elsewhere.

</details>

---

### 70. Question

After running `cost_complexity_pruning_path`, a data scientist fits `DecisionTreeClassifier(ccp_alpha=a)` for four candidate values and evaluates them on a hold-out validation set:

| `ccp_alpha` | Total Nodes | Train Accuracy | Validation Accuracy |
| :---: | :---: | :---: | :---: |
| 0.000 | 389 | 1.00 | 0.81 |
| 0.004 | 57 | 0.94 | 0.87 |
| 0.012 | 19 | 0.90 | 0.89 |
| 0.085 | 1 | 0.56 | 0.55 |

Which three conclusions are supported by this pruning table?

- [ ] **A.** `ccp_alpha=0.000` is the best production model because it achieves `1.00` training accuracy.
- [ ] **B.** `ccp_alpha=0.012` achieves the highest validation accuracy (`0.89`) while shrinking the tree from `389` nodes down to `19` nodes (a `95%` reduction in size).
- [ ] **C.** `ccp_alpha=0.085` has over-pruned the tree all the way down to a single root node (`1` node), resulting in severe underfitting.
- [ ] **D.** Increasing `ccp_alpha` monotonically reduces tree node count and training accuracy, while validation accuracy rises to an optimum before falling.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** `ccp_alpha=0.000` exhibits a `0.19` train-validation accuracy gap (`1.00` vs `0.81`), showing classic overfitting.
- **Option B (Correct):** At `ccp_alpha=0.012`, validation accuracy peaks at `0.89` with only `19` nodes (`(389 − 19) / 389 ≈ 95.1%` fewer nodes), delivering both stronger generalization and far easier interpretability.
- **Option C (Correct):** `Total Nodes = 1` indicates only the root leaf remains, predicting the majority class (`0.56` train / `0.55` val) for every sample.
- **Option D (Correct):** Across the table, nodes drop (`389 → 57 → 19 → 1`) and training accuracy drops (`1.00 → 0.94 → 0.90 → 0.56`), whereas validation accuracy follows the classic U-shaped error curve (`0.81 → 0.87 → 0.89 → 0.55`).

</details>

---
