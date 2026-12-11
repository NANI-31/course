# Decision Trees Objective Test — Set 04

**Focus:** Greedy Split Search Across Multiple Features & Thresholds (CART Splitting Logic) (Questions 31–40)

---

### 31. Question

At an internal node of a loan-default decision tree (`Gini(parent) = 0.46`), the CART algorithm evaluates four candidate features at each feature's best threshold:

| Candidate Feature | Best Threshold | Weighted Gini |
| :---------------- | :------------- | :------------ |
| `credit_score` | `≤ 635` | `0.31` |
| `debt_to_income` | `≤ 0.38` | `0.35` |
| `years_employed` | `≤ 2.5` | `0.40` |
| `loan_amount` | `≤ 25,000` | `0.43` |

Which feature and threshold will CART select for this node, and why?

- [ ] **A.** `credit_score ≤ 635`, because it produces the lowest weighted Gini (`0.31`) and highest Information Gain (`0.15`).
- [ ] **B.** `loan_amount ≤ 25,000`, because its highest weighted Gini (`0.43`) indicates the highest Information Gain.
- [ ] **C.** `years_employed ≤ 2.5`, because its weighted Gini (`0.40`) is closest to the mean of all four candidates.
- [ ] **D.** `debt_to_income ≤ 0.38`, because features measured on a `0` to `1` scale are prioritized over larger-scale features like `credit_score`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** CART compares the best split across every candidate feature and picks the `(feature, threshold)` pair with the lowest weighted Gini (`0.31`), which maximizes Information Gain (`0.46 − 0.31 = 0.15`).
- **Option B (Incorrect):** `0.43` is the highest weighted Gini, giving the smallest drop from `0.46` (Information Gain of only `0.03`), making it the worst split here.
- **Option C (Incorrect):** CART minimizes weighted Gini rather than picking an average candidate.
- **Option D (Incorrect):** Decision tree splitting is scale-invariant and never prefers smaller numeric ranges over larger ones.

</details>

---

### 32. Question

A node in a binary classification tree contains `5` samples sorted by a continuous feature `age`:

| Sample | `age` | Class Label `y` |
| :----- | :---- | :-------------- |
| 1 | `20` | `0` |
| 2 | `24` | `0` |
| 3 | `30` | `1` |
| 4 | `40` | `1` |
| 5 | `50` | `1` |

How does standard CART choose candidate thresholds for `age`, and which threshold produces a completely pure split (`Weighted Gini = 0.00`)?

- [ ] **A.** CART tests only integer multiples of `10`, selecting `age ≤ 30`.
- [ ] **B.** CART tests only the mean of the column (`32.8`), selecting `age ≤ 32.8`.
- [ ] **C.** CART evaluates midpoints between adjacent distinct sorted values (`22`, `27`, `35`, `45`), selecting `age ≤ 27`.
- [ ] **D.** CART splits every single sample into its own branch simultaneously in a 5-way split.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** CART does not restrict thresholds to multiples of `10`, and `age ≤ 30` would put sample 3 (`age = 30, y = 1`) into the left child alongside the two `y = 0` samples, leaving the left child impure.
- **Option B (Incorrect):** Testing only the feature mean (`32.8`) would misclassify sample 3 (`age = 30, y = 1`) into the left child.
- **Option C (Correct):** For a continuous feature, CART sorts the distinct values and tests midpoints between adjacent pairs (`(20+24)/2 = 22`, `(24+30)/2 = 27`, `(30+40)/2 = 35`, `(40+50)/2 = 45`). Testing `age ≤ 27` puts `[20, 24]` (`y = [0, 0]`) in the left child and `[30, 40, 50]` (`y = [1, 1, 1]`) in the right child, yielding `Weighted Gini = 0.00`.
- **Option D (Incorrect):** Standard CART builds binary splits (`≤ t` vs `> t`), not multi-way splits per unique numeric value.

</details>

---

### 33. Question

A single numeric feature `credit_index` has `8` sorted training samples inside a node:

| `credit_index` | `10` | `20` | `30` | `40` | `50` | `60` | `70` | `80` |
| :------------- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Label `y`** | `0` | `0` | `0` | `0` | `1` | `0` | `1` | `1` |

An analyst compares two candidate thresholds on `credit_index`:
- **Candidate T1:** `credit_index ≤ 45`
- **Candidate T2:** `credit_index ≤ 65`

Which candidate threshold achieves the lower weighted Gini impurity, and what is its exact weighted Gini?

- [ ] **A.** Candidate T2 (`≤ 65`), with weighted Gini `≈ 0.1250`.
- [ ] **B.** Candidate T2 (`≤ 65`), with weighted Gini `≈ 0.1875`.
- [ ] **C.** Both T1 and T2 tie with identical weighted Gini `= 0.2500`.
- [ ] **D.** Candidate T1 (`≤ 45`), with weighted Gini `= 0.1875`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Candidate T2 gives `Weighted Gini ≈ 0.2083`, not `0.1250`.
- **Option B (Incorrect):** `0.1875` is the weighted Gini of T1 (`≤ 45`), not T2 (`≤ 65`).
- **Option C (Incorrect):** T1 and T2 do not tie; T1 produces strictly lower weighted impurity.
- **Option D (Correct):**
  - **T1 (`≤ 45`):** Left has `4` samples `[0, 0, 0, 0]` (`Gini_L = 0.0000`). Right has `4` samples `[1, 0, 1, 1]` (`p = 3/4, 1/4` → `Gini_R = 1 − (0.75² + 0.25²) = 0.3750`). `Weighted Gini(T1) = (4/8) × 0 + (4/8) × 0.3750 = 0.1875`.
  - **T2 (`≤ 65`):** Left has `6` samples `[0, 0, 0, 0, 1, 0]` (`p = 5/6, 1/6` → `Gini_L = 1 − (25/36 + 1/36) = 10/36 ≈ 0.2778`). Right has `2` samples `[1, 1]` (`Gini_R = 0.0000`). `Weighted Gini(T2) = (6/8) × (10/36) + (2/8) × 0 = 5/24 ≈ 0.2083`.
  - Because `0.1875 < 0.2083`, CART chooses Candidate T1 (`credit_index ≤ 45`).

</details>

---

### 34. Question

In algorithm design, CART tree construction is formally described as a **greedy top-down recursive partitioning** algorithm.

Which two statements accurately explain what "greedy" means in CART split selection?

- [ ] **A.** At each node, CART picks the single `(feature, threshold)` split that minimizes immediate weighted child impurity without looking ahead to see whether a slightly worse split now could unlock a better tree several levels deeper.
- [ ] **B.** Finding the globally optimal decision tree over all possible multi-level feature and threshold combinations is computationally intractable (NP-complete), so greedy local optimization is used as an efficient practical heuristic.
- [ ] **C.** "Greedy" means the algorithm combines all available features into a single joint split at the root node simultaneously.
- [ ] **D.** "Greedy" guarantees discovering the smallest possible tree with the highest possible test accuracy on every dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** CART makes the locally optimal split at the current node immediately and never backtracks to revise earlier splits even if a different top split would yield better downstream splits.
- **Option B (Correct):** Exhaustively searching every possible multi-level tree topology grows exponentially with features, thresholds, and depth; top-down greedy search makes training fast and tractable.
- **Option C (Incorrect):** Each CART node splits on a single feature and threshold, never all features at once.
- **Option D (Incorrect):** Because greedy choices are locally optimal rather than globally optimal, CART is not guaranteed to find the globally smallest or most accurate tree.

</details>

---

### 35. Question

While inspecting a trained churn tree, a teammate notices that the root node splits on `tenure_months ≤ 12`. The teammate remarks, "Now that `tenure_months` has been used at the root, it is removed from the candidate pool and cannot appear in any deeper node."

Is the teammate's statement correct for a numeric feature in CART?

- [ ] **A.** Yes — each feature may appear at most once anywhere in a decision tree.
- [ ] **B.** No — numeric features remain eligible at deeper nodes and can be split again on narrower thresholds (for example, `tenure_months ≤ 4` inside the `≤ 12` branch) whenever they again yield the lowest weighted Gini.
- [ ] **C.** Yes — reusing a feature at two depths causes infinite recursion in `DecisionTreeClassifier`.
- [ ] **D.** No — a feature can be reused, but only if it appears in the opposite branch (`> 12`), never inside the `≤ 12` branch.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Numeric features are routinely split multiple times along the same root-to-leaf path to isolate intervals (such as `4 < tenure_months ≤ 12`).
- **Option B (Correct):** At every child node, CART re-evaluates all features on that child's subset. If `tenure_months ≤ 4` produces the lowest weighted Gini among customers with `tenure_months ≤ 12`, CART gladly splits on `tenure_months` again.
- **Option C (Incorrect):** Reusing a numeric feature with a narrower threshold strictly partitions the subset into smaller non-empty groups and never causes infinite recursion.
- **Option D (Incorrect):** A numeric feature can be reused in either or both child branches (e.g., `tenure_months ≤ 4` on the left and `tenure_months ≤ 36` on the right).

</details>

---

### 36. Question

An unconstrained `DecisionTreeClassifier` splits the root node (`300` samples) into two children:
- **Left child:** `90` samples, `Gini = 0.00`
- **Right child:** `210` samples, `Gini = 0.44`

What does the CART algorithm do immediately after creating these two children?

- [ ] **A.** It turns the Left child into a terminal leaf node (since `Gini = 0.00`) and recursively executes the same multi-feature, multi-threshold split search on the Right child's `210` samples.
- [ ] **B.** It stops growing the entire tree because at least one child reached `Gini = 0.00`.
- [ ] **C.** It splits the Left child one more time to ensure both branches have identical depth.
- [ ] **D.** It merges the `90` pure samples back into the Right child so all `300` samples can be re-evaluated together.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Once a node reaches `Gini = 0.00`, no split can reduce impurity further, so it immediately becomes a leaf. Meanwhile, the impure Right child (`0.44`) continues splitting recursively on its `210` samples.
- **Option B (Incorrect):** Stopping on one branch never halts splitting on other impure branches; decision trees are frequently asymmetric in depth.
- **Option C (Incorrect):** Decision trees do not require balanced depths, and splitting a pure node yields zero Information Gain.
- **Option D (Incorrect):** Child partitions are permanent during top-down tree growth; samples are never merged back upward during splitting.

</details>

---

### 37. Question

Suppose you train a default `DecisionTreeClassifier()` in scikit-learn (`splitter='best'`, `max_features=None`, `criterion='gini'`) on a dataset with `d` numeric features.

Which three statements accurately describe how CART selects the split at any internal decision node?

- [ ] **A.** It only inspects the single feature that had the strongest global correlation with `y` at the root, skipping all other `d − 1` features at deeper nodes.
- [ ] **B.** It evaluates every candidate feature and candidate threshold using only the subset of training samples currently inside that node.
- [ ] **C.** It selects the `(feature, threshold)` pair that achieves the lowest weighted child Gini impurity (equivalently, the highest Information Gain).
- [ ] **D.** It applies the exact same greedy split-search algorithm at intermediate nodes as it does at the root node—evaluating multiple candidate features does not switch to a different algorithm.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** With `max_features=None`, CART re-evaluates all `d` features fresh at every internal node, because a feature that was weak globally can become the sharpest discriminator within a specific subgroup.
- **Option B (Correct):** Impurity calculations at any internal node are strictly local to the training observations routed to that node.
- **Option C (Correct):** Among all `(feature, threshold)` pairs tested at the node, `splitter='best'` selects the one minimizing weighted child Gini impurity.
- **Option D (Correct):** CART is recursive: the root node and every intermediate decision node run the exact same greedy search over all features and thresholds.

</details>

---

### 38. Question

During recursive splitting, an internal node receives `4` training records that have completely identical feature values (`age = 35`, `income_k = 60`), yet `3` of them have label `"Approve"` and `1` has label `"Deny"` (`Gini = 0.375`).

What happens at this node during unconstrained CART training?

- [ ] **A.** The algorithm throws a `ZeroDivisionError` and crashes training.
- [ ] **B.** The algorithm splits randomly on `age ≤ 35`, putting `2` rows left and `2` rows right.
- [ ] **C.** Because all `4` rows have identical values on every feature, no valid threshold can separate them into two non-empty children; the node stops splitting and becomes a leaf predicting the majority class (`"Approve"`).
- [ ] **D.** The algorithm automatically deletes the minority `"Deny"` sample from the training DataFrame so the node becomes pure.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** CART gracefully handles identical feature vectors with conflicting labels without crashing.
- **Option B (Incorrect):** The condition `age ≤ 35` evaluates to `True` for all `4` rows, leaving the right child empty (`0` samples), so it is not a valid split.
- **Option C (Correct):** When feature values are identical across all samples in a node, zero impurity reduction is possible. CART terminates that branch as an impure leaf (`Gini = 0.375`) and predicts the majority class (`"Approve"`, probability `0.75`).
- **Option D (Incorrect):** Decision tree fitting never mutates or deletes rows from the training dataset.

</details>

---

### 39. Question

An ML engineer notices that scikit-learn's `DecisionTreeClassifier` defaults to `criterion='gini'` rather than `criterion='entropy'`.

What is the primary practical difference between `gini` and `entropy` during greedy split search?

- [ ] **A.** `entropy` is only for regression trees, while `gini` is only for classification trees.
- [ ] **B.** `gini` builds linear boundaries, while `entropy` builds curved non-linear boundaries.
- [ ] **C.** `entropy` automatically prevents overfitting so `max_depth` is never needed.
- [ ] **D.** Both measure node impurity and usually build very similar trees, but `gini` avoids computing logarithms (`−∑ pᵢ log₂(pᵢ)`) at every candidate split, making it slightly faster—which is why it is scikit-learn's default.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Both `gini` and `entropy` (and `log_loss`) are classification impurity criteria; regression trees use squared error or absolute error criteria.
- **Option B (Incorrect):** Both criteria produce axis-aligned rectangular splits that form non-linear step-like boundaries.
- **Option C (Incorrect):** An unconstrained tree using `entropy` overfits just as aggressively as one using `gini`; depth/leaf constraints are still required.
- **Option D (Correct):** Empirically, `gini` and `entropy` agree on split choices in the vast majority of cases, while `gini` only requires squaring and summing proportions instead of evaluating `log₂` across thousands of candidate thresholds.

</details>

---

### 40. Question

Consider the following diagnostic summary of a small fitted CART binary classification tree (`Class 0` vs `Class 1`):

```rust
Root: monthly_charges <= 70.0  | samples=100 | value=[60, 40] | gini=0.480
├── True  → Left:  tenure <= 6.0 | samples=50  | value=[45, 5]  | gini=0.180
│           ├── True  → Leaf 1   | samples=10  | value=[5, 5]   | gini=0.500
│           └── False → Leaf 2   | samples=40  | value=[40, 0]  | gini=0.000
└── False → Leaf 3               | samples=50  | value=[15, 35] | gini=0.420
```

Which two statements are strictly accurate based on this tree summary?

- [ ] **A.** The root split (`monthly_charges ≤ 70.0`) achieves a weighted Gini of `0.300` and an Information Gain of `0.180`.
- [ ] **B.** Leaf 3 predicts `Class 0` because `Class 0` was the majority class at the root node.
- [ ] **C.** The split `tenure ≤ 6.0` inside the Left node lowers weighted Gini from `0.180` to `0.100` (Information Gain `= 0.080`), even though Leaf 1 has a higher individual Gini (`0.500`) than its parent (`0.180`).
- [ ] **D.** Leaf 2 requires additional splitting because it still contains `40` samples.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** At the Root, `Weighted Gini = (50 / 100) × 0.180 + (50 / 100) × 0.420 = 0.090 + 0.210 = 0.300`, giving `Information Gain = 0.480 − 0.300 = 0.180`.
- **Option B (Incorrect):** Every leaf predicts the majority class of its *own* samples, not the root's majority. Leaf 3 has `value=[15, 35]`, so it predicts `Class 1`.
- **Option C (Correct):** Inside the Left node (`samples=50, gini=0.180`), `Weighted Gini = (10 / 50) × 0.500 + (40 / 50) × 0.000 = 0.100`, giving `Information Gain = 0.180 − 0.100 = 0.080`. Isolating `40` pure `Class 0` samples in Leaf 2 easily outweighs Leaf 1's `0.500` Gini on `10` samples.
- **Option D (Incorrect):** Leaf 2 has `value=[40, 0]` and `gini=0.000`; because it is already completely pure, no further split can improve it regardless of sample size.

</details>

---
