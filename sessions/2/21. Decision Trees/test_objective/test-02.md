# Decision Trees Objective Test — Set 02

**Focus:** Gini Impurity Math, Purity Bounds (`0` to `0.5` binary, `1 − 1/K` multi-class) & Why Gini Replaces MSE (Questions 11–20)

---

### 11. Question

A senior fraud analyst is inspecting a single node inside a binary classification decision tree. The node contains `50` transactions: `40` are labeled `"legitimate"` and `10` are labeled `"fraudulent"`.

What is the Gini impurity of this node, rounded to two decimal places?

- [ ] **A.** `0.50` — the maximum impurity for a two-class node.
- [ ] **B.** `0.20` — the proportion of fraudulent transactions in the node.
- [ ] **C.** `0.32` — computed as `1 − (0.8² + 0.2²)`.
- [ ] **D.** `0.68` — the sum of the squared class proportions `0.8² + 0.2²`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.50` is the maximum Gini impurity for a two-class node, reached only at an exact `50% / 50%` split (`25` vs `25`), not an `80% / 20%` split.
- **Option B (Incorrect):** `0.20` is merely the fraction of fraudulent transactions (`10 / 50`), skipping the squaring and subtraction steps of the Gini formula.
- **Option C (Correct):** The class proportions are `p_legit = 40 / 50 = 0.8` and `p_fraud = 10 / 50 = 0.2`. Applying `Gini = 1 − ∑ pᵢ²` gives `1 − (0.8² + 0.2²) = 1 − (0.64 + 0.04) = 1 − 0.68 = 0.32`.
- **Option D (Incorrect):** `0.68` is the intermediate sum of squared proportions (`0.64 + 0.04`) before subtracting from `1`.

</details>

---

### 12. Question

A spam-filtering decision tree has a node containing `60` emails: `45` are `"ham"` (not spam) and `15` are `"spam"`.

What is the exact Gini impurity of this node?

- [ ] **A.** `0.375`
- [ ] **B.** `0.625`
- [ ] **C.** `0.250`
- [ ] **D.** `0.500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p_ham = 45 / 60 = 0.75` and `p_spam = 15 / 60 = 0.25`. Therefore, `Gini = 1 − (0.75² + 0.25²) = 1 − (0.5625 + 0.0625) = 1 − 0.625 = 0.375`.
- **Option B (Incorrect):** `0.625` is `0.75² + 0.25²`, forgetting to subtract the sum from `1`.
- **Option C (Incorrect):** `0.250` is only the minority class proportion (`15 / 60`), not the Gini impurity.
- **Option D (Incorrect):** `0.500` occurs only when both classes are equally split (`30` ham and `30` spam).

</details>

---

### 13. Question

During tree construction on a credit-approval dataset, a branch routes `37` `"approved"` applications and `0` `"rejected"` applications into a child node.

What is the Gini impurity of this child node, and what does it tell the algorithm?

- [ ] **A.** `Gini = 1.0`, meaning the node is maximally impure and must be split immediately.
- [ ] **B.** `Gini = 0.0`, meaning the node is completely pure and requires no further splitting.
- [ ] **C.** `Gini = 0.5`, meaning the node is balanced and must be split one more time.
- [ ] **D.** Undefined, because `0` rejected samples causes division by zero in the Gini formula.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A Gini value of `1.0` can never even be reached by a finite number of classes; a single-class node has minimum impurity (`0.0`), not maximum impurity.
- **Option B (Correct):** `p_approved = 37 / 37 = 1.0` and `p_rejected = 0 / 37 = 0.0`. Thus `Gini = 1 − (1.0² + 0.0²) = 1 − 1 = 0.0`. Because every sample belongs to one class, the node is pure and becomes a leaf.
- **Option C (Incorrect):** `0.5` is the worst-case (`50 / 50`) impurity for binary classification, the exact opposite of a pure node.
- **Option D (Incorrect):** The denominator is the total sample count (`37`), not the minority class count (`0`), so `0 / 37 = 0.0` is completely valid.

</details>

---

### 14. Question

An analyst inspects four candidate nodes from a binary classification tree (`Class 0` vs `Class 1`):

| Node | `Class 0` Count | `Class 1` Count | Total Samples |
| :--- | :-------------- | :-------------- | :------------ |
| Node W | `90` | `10` | `100` |
| Node X | `60` | `40` | `100` |
| Node Y | `200` | `0` | `200` |
| Node Z | `25` | `25` | `50` |

Which node has the highest Gini impurity?

- [ ] **A.** Node W, because `90` samples dominate one class.
- [ ] **B.** Node X, because it holds the largest number of mixed samples (`100` total).
- [ ] **C.** Node Y, because it contains the highest total sample count (`200`).
- [ ] **D.** Node Z, because its `50% / 50%` class balance reaches the binary Gini maximum of `0.50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Node W has `p = (0.9, 0.1)`, giving `Gini = 1 − (0.81 + 0.01) = 0.18` (relatively pure).
- **Option B (Incorrect):** Node X has `p = (0.6, 0.4)`, giving `Gini = 1 − (0.36 + 0.16) = 0.48`, which is high but strictly below `0.50`. Total sample count alone does not increase a node's Gini impurity.
- **Option C (Incorrect):** Node Y is 100% `Class 0`, so its Gini impurity is `1 − (1.0² + 0.0²) = 0.00` (perfectly pure).
- **Option D (Correct):** Gini impurity depends strictly on class proportions, not total sample size. Node Z has `p = (0.5, 0.5)`, giving `Gini = 1 − (0.25 + 0.25) = 0.50`, the maximum possible value for a two-class node.

</details>

---

### 15. Question

A product manager and a data scientist are reviewing why classification decision trees use Gini impurity instead of the Mean Squared Error (MSE) objective seen in linear regression.

Which two statements about Gini impurity are correct?

- [ ] **A.** Gini impurity replaces MSE in classification trees because MSE measures continuous numeric error rather than categorical class mixture purity.
- [ ] **B.** Gini impurity ranges from `−1.0` to `+1.0`, where negative values indicate purer nodes.
- [ ] **C.** For any node with exactly two classes (`K = 2`), Gini impurity is bounded between `0` (pure) and `0.5` (exact `50 / 50` split).
- [ ] **D.** The Gini impurity formula works only when a node has exactly two classes and fails for multi-class problems.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** MSE computes squared residuals between continuous targets and numeric predictions; for discrete class labels, Gini impurity directly measures how mixed the classes inside a node are.
- **Option B (Incorrect):** Because each class proportion satisfies `0 ≤ pᵢ ≤ 1` and `∑ pᵢ = 1`, `∑ pᵢ²` always lies in `(0, 1]`, so `Gini = 1 − ∑ pᵢ²` is always non-negative (`≥ 0`).
- **Option C (Correct):** In binary classification (`p` and `1 − p`), `Gini = 1 − p² − (1 − p)² = 2p(1 − p)`, which achieves its minimum `0` at `p = 0` or `p = 1` and its maximum `0.5` at `p = 0.5`.
- **Option D (Incorrect):** The general formula `Gini = 1 − ∑ pᵢ²` sums over all `K` classes present in the node and works cleanly for any `K ≥ 2`.

</details>

---

### 16. Question

A hospital triage decision tree classifies incoming patients into three urgency categories (`K = 3`). A particular node holds `100` patients: `50` `"Low"`, `30` `"Medium"`, and `20` `"High"`.

What is the Gini impurity of this three-class node?

- [ ] **A.** `0.38`
- [ ] **B.** `0.62`
- [ ] **C.** `0.50`
- [ ] **D.** `0.67`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.38` is the sum of squared proportions (`0.25 + 0.09 + 0.04`) before subtracting from `1`.
- **Option B (Correct):** The proportions are `0.5`, `0.3`, and `0.2`. Therefore, `Gini = 1 − (0.5² + 0.3² + 0.2²) = 1 − (0.25 + 0.09 + 0.04) = 1 − 0.38 = 0.62`. Notice that in multi-class problems (`K > 2`), Gini impurity can exceed `0.50`.
- **Option C (Incorrect):** `0.50` is the ceiling only for binary (`K = 2`) nodes, not for three-class nodes.
- **Option D (Incorrect):** `0.67` (`2/3`) is the maximum Gini for a perfectly balanced 3-class node (`33.3% / 33.3% / 33.3%`), whereas this node is skewed (`50 / 30 / 20`).

</details>

---

### 17. Question

An e-commerce catalog classifier assigns products into `K = 4` categories (`Electronics`, `Apparel`, `Home`, `Books`). At the root node, all four categories are represented equally with `25` products each (`100` products total).

What is the Gini impurity of this maximally mixed four-class node?

- [ ] **A.** `0.75`
- [ ] **B.** `0.50`
- [ ] **C.** `0.25`
- [ ] **D.** `0.80`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each of the 4 classes has proportion `pᵢ = 25 / 100 = 0.25`. Thus `Gini = 1 − 4 × (0.25²) = 1 − 4 × 0.0625 = 1 − 0.25 = 0.75`, matching the general multi-class upper bound `1 − 1/K = 1 − 1/4 = 0.75`.
- **Option B (Incorrect):** `0.50` is the maximum Gini for `K = 2`, not `K = 4`.
- **Option C (Incorrect):** `0.25` is the sum of squared proportions (`4 × 0.0625`), not `1` minus that sum.
- **Option D (Incorrect):** `0.80` (`1 − 1/5`) is the maximum Gini for a 5-class node, not a 4-class node.

</details>

---

### 18. Question

A colleague asks what the expression `Gini = 1 − ∑ pᵢ²` (equivalently `∑ pᵢ(1 − pᵢ)`) actually means intuitively in probability terms.

Which probabilistic interpretation accurately defines Gini impurity for a node?

- [ ] **A.** The fraction of training samples in the node that belong to the minority class.
- [ ] **B.** The average Euclidean distance between every pair of samples inside the node.
- [ ] **C.** The probability of misclassifying a randomly drawn sample from the node if its label were randomly guessed according to the node's own class distribution.
- [ ] **D.** The probability that a new test sample will be routed to the left branch rather than the right branch.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Minority class fraction (`min(pᵢ)`) is classification error (`1 − max(pᵢ)`), not Gini impurity. For example, an `80 / 20` split has minority fraction `0.20`, whereas its Gini impurity is `0.32`.
- **Option B (Incorrect):** Gini impurity depends solely on class proportions and does not use Euclidean feature distances.
- **Option C (Correct):** If a sample belongs to class `i` (with probability `pᵢ`) and we assign a random label drawn from the node's distribution, the probability of choosing a different (wrong) class is `1 − pᵢ`. Summing across all classes gives `∑ pᵢ(1 − pᵢ) = ∑ pᵢ − ∑ pᵢ² = 1 − ∑ pᵢ²`.
- **Option D (Incorrect):** Branch routing probabilities depend on feature thresholds, whereas Gini impurity measures label homogeneity inside a single node.

</details>

---

### 19. Question

A data science study group is verifying the mathematical behavior of the general Gini impurity formula `Gini = 1 − ∑ pᵢ²` across different numbers of classes `K`.

Which three statements are mathematically true?

- [ ] **A.** No matter how large `K` becomes, Gini impurity can never exceed `0.50`.
- [ ] **B.** When all `K` classes are equally balanced (`pᵢ = 1/K`), Gini impurity reaches its maximum value of `1 − 1/K` (e.g., `0.50` for `K = 2`, `0.667` for `K = 3`, `0.75` for `K = 4`).
- [ ] **C.** As the number of equally balanced classes `K` grows arbitrarily large, the maximum possible Gini impurity approaches `1` (while always remaining strictly less than `1`).
- [ ] **D.** Even in a 10-class problem, if every sample inside a node belongs to a single class, that node's Gini impurity is still `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** `0.50` is the ceiling only for `K = 2`. Once `K ≥ 3`, balanced nodes exceed `0.50` (for example, `0.667` for `K = 3` and `0.75` for `K = 4`).
- **Option B (Correct):** Substituting `pᵢ = 1/K` into `1 − ∑ pᵢ²` gives `1 − K × (1/K²) = 1 − 1/K`, which is the exact maximum impurity for `K` classes.
- **Option C (Correct):** As `K → ∞`, `1/K → 0`, so `1 − 1/K → 1` from below, never equaling `1` for any finite `K`.
- **Option D (Correct):** When one class has `p = 1` and all other `9` classes have `p = 0`, `Gini = 1 − (1² + 0 + ... + 0) = 0`, regardless of how many classes exist globally.

</details>

---

### 20. Question

A junior engineer encodes three nominal animal classes as integers (`0 = "Cat"`, `1 = "Dog"`, `2 = "Bird"`) and asks why they should not simply fit a `DecisionTreeRegressor` using MSE on these integer codes instead of a `DecisionTreeClassifier` using Gini impurity.

Why does MSE fail conceptually here while Gini impurity handles the task properly?

- [ ] **A.** Because MSE cannot be computed on integers `0`, `1`, and `2` in Python.
- [ ] **B.** Because Gini impurity requires the class labels to be strictly ordered from smallest to largest.
- [ ] **C.** Because `DecisionTreeRegressor` ignores all numeric input features and only reads text strings.
- [ ] **D.** Because MSE treats `"Bird" (2)` as twice as far from `"Cat" (0)` as `"Dog" (1)` is—imposing an arbitrary numerical ordering—whereas Gini impurity depends only on class proportions and is invariant to how classes are numbered.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Python will happily compute MSE on `[0, 1, 2]`, which is precisely why this modeling mistake can silently produce broken splits.
- **Option B (Incorrect):** Gini impurity does not require or use any ordering among class labels; permuting the label IDs leaves every class proportion `pᵢ` and the Gini value identical.
- **Option C (Incorrect):** `DecisionTreeRegressor` operates on numeric input features just like `DecisionTreeClassifier`; the difference lies in the target type and splitting criterion.
- **Option D (Correct):** MSE penalizes `(2 − 0)² = 4` four times more heavily than `(1 − 0)² = 1`, fabricating a fake distance hierarchy among nominal categories. Gini impurity evaluates only `1 − ∑ pᵢ²`, treating all distinct categories symmetrically.

</details>

---
