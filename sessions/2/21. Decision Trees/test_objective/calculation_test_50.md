# Decision Trees — Quantitative Calculation & Tracing Test (50 Questions)

### 1. Question

```rust
Node Composition:
10 samples: 7 Passed, 3 Failed
Formula: Gini = 1 - ∑ pᵢ²
```

What is the Gini impurity of this 10-sample node?

- [ ] **A.** `0.42`
- [ ] **B.** `0.58`
- [ ] **C.** `0.21`
- [ ] **D.** `0.49`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p_Passed = 7 / 10 = 0.7`, `p_Failed = 3 / 10 = 0.3`. `Gini = 1 - (0.7² + 0.3²) = 1 - (0.49 + 0.09) = 1 - 0.58 = 0.42`.
- **Option B (Incorrect):** `0.58` is `∑ pᵢ²`, before subtracting from `1`.
- **Option C (Incorrect):** `0.21` is `p_Passed × p_Failed`, half of `2 × p₀ × p₁ = 0.42`.
- **Option D (Incorrect):** `0.49` is only `0.7²`.

</details>

---

### 2. Question

```rust
Node Composition:
20 samples: 18 Approved, 2 Rejected
```

What is the Gini impurity of this node? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.18`

#### Explanations:
- `p_Approved = 18 / 20 = 0.9`, `p_Rejected = 2 / 20 = 0.1`.
- `Gini = 1 - (0.9² + 0.1²) = 1 - (0.81 + 0.01) = 1 - 0.82 = 0.18`.

</details>

---

### 3. Question

```rust
Node Composition:
20 samples: 20 Benign, 0 Malignant
```

What is the Gini impurity of this node?

- [ ] **A.** `0.0`
- [ ] **B.** `1.0`
- [ ] **C.** `0.5`
- [ ] **D.** `0.05`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p_Benign = 20 / 20 = 1.0`, `p_Malignant = 0 / 20 = 0.0`. `Gini = 1 - (1² + 0²) = 0.0` (completely pure).
- **Option B (Incorrect):** `1.0` is `∑ pᵢ²`, not `1 - ∑ pᵢ²`.
- **Option C (Incorrect):** `0.5` is for a 50/50 binary split.
- **Option D (Incorrect):** Impurity does not equal `1 / N`.

</details>

---

### 4. Question

```rust
3-Class Node:
20 samples total:
- Setosa:     10
- Versicolor:  5
- Virginica:   5
```

What is the Gini impurity of this 3-class node?

- [ ] **A.** `0.375`
- [ ] **B.** `0.625`
- [ ] **C.** `0.500`
- [ ] **D.** `0.667`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.375` is `∑ pᵢ² = 0.5² + 0.25² + 0.25² = 0.25 + 0.0625 + 0.0625 = 0.375`.
- **Option B (Correct):** `Gini = 1 - (0.5² + 0.25² + 0.25²) = 1 - 0.375 = 0.625`.
- **Option C (Incorrect):** `0.500` is the binary maximum, whereas 3-class nodes can exceed `0.50`.
- **Option D (Incorrect):** `0.667` occurs only when all 3 classes are balanced (`1/3` each).

</details>

---

### 5. Question

```rust
4-Class Node:
20 samples total:
- Class A: 8
- Class B: 6
- Class C: 4
- Class D: 2
```

What is the exact Gini impurity of this 4-class node?

- [ ] **A.** `0.30`
- [ ] **B.** `0.70`
- [ ] **C.** `0.75`
- [ ] **D.** `0.60`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.30` is `∑ pᵢ² = 0.4² + 0.3² + 0.2² + 0.1² = 0.16 + 0.09 + 0.04 + 0.01 = 0.30`.
- **Option B (Correct):** `Gini = 1 - 0.30 = 0.70`.
- **Option C (Incorrect):** `0.75` is the balanced 4-class maximum (`1 - 4 × 0.25²`).
- **Option D (Incorrect):** Arithmetic error in summing squared proportions.

</details>

---

### 6. Question

```rust
Binary Node:
12 samples: 6 Class 0, 6 Class 1
Formula: Entropy H = - ∑ pᵢ · log₂(pᵢ)
```

What is the Entropy (in bits) of this node?

- [ ] **A.** `0.5`
- [ ] **B.** `1.0`
- [ ] **C.** `0.0`
- [ ] **D.** `2.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.5` is the Gini impurity of a 50/50 node, not its Entropy.
- **Option B (Correct):** `p₀ = 0.5`, `p₁ = 0.5`, and `log₂(0.5) = -1`. So `H = -(0.5(-1) + 0.5(-1)) = 1.0` bit.
- **Option C (Incorrect):** `0.0` occurs only for a pure node.
- **Option D (Incorrect):** `2.0` bits requires 4 balanced classes (`log₂(4)`).

</details>

---

### 7. Question

```rust
Pure Node:
8 samples: 8 Class 1, 0 Class 0
```

What is the Entropy (in bits) of this pure node?

- [ ] **A.** `0.0`
- [ ] **B.** `1.0`
- [ ] **C.** `0.125`
- [ ] **D.** `3.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Using the convention `0 · log₂(0) = 0`, `H = -(1.0 · log₂(1.0) + 0) = -(1.0 · 0) = 0.0` bits.
- **Option B (Incorrect):** `1.0` is for a 50/50 split.
- **Option C (Incorrect):** `1 / 8 = 0.125` is unrelated to Entropy.
- **Option D (Incorrect):** `3.0` is `log₂(8)` (maximum entropy for 8 balanced classes, not 8 identical-class samples).

</details>

---

### 8. Question

```rust
Imbalanced Binary Node:
16 samples: 12 Positive, 4 Negative
(Note: log₂(0.75) ≈ -0.4150, log₂(0.25) = -2.0)
```

What is the Entropy (in bits) of this node rounded to 4 decimal places?

- [ ] **A.** `0.3750`
- [ ] **B.** `0.8113`
- [ ] **C.** `0.6887`
- [ ] **D.** `0.9183`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.3750` is the Gini impurity (`1 - (0.75² + 0.25²)`), not Entropy.
- **Option B (Correct):** `H = -(0.75 × (-0.415037) + 0.25 × (-2.0)) = 0.311278 + 0.500000 = 0.8113` bits.
- **Option C (Incorrect):** `0.6887` is `1 - 0.3113`, which miscomputed the second term.
- **Option D (Incorrect):** `0.9183` corresponds to a `2/3` vs `1/3` split, not `3/4` vs `1/4`.

</details>

---

### 9. Question

```rust
3-Class Node:
16 samples: 8 Class 0, 4 Class 1, 4 Class 2
```

What is the exact Entropy (in bits) of this 3-class node?

- [ ] **A.** `1.5`
- [ ] **B.** `1.0`
- [ ] **C.** `1.585`
- [ ] **D.** `0.625`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p₀ = 8/16 = 0.5` (`log₂(0.5) = -1`), `p₁ = 4/16 = 0.25` (`log₂(0.25) = -2`), `p₂ = 0.25` (`log₂(0.25) = -2`). Thus `H = -(0.5(-1) + 0.25(-2) + 0.25(-2)) = 0.5 + 0.5 + 0.5 = 1.5` bits.
- **Option B (Incorrect):** `1.0` is for two balanced classes (`0.5, 0.5`).
- **Option C (Incorrect):** `1.585` (`log₂(3)`) occurs when all 3 classes are equal (`1/3, 1/3, 1/3`).
- **Option D (Incorrect):** `0.625` is the Gini impurity (`1 - (0.5² + 0.25² + 0.25²)`) of this node, not its Entropy.

</details>

---

### 10. Question

```rust
8-Class Perfectly Balanced Node:
32 samples total: 4 samples in each of 8 distinct classes
```

What is the exact Entropy (in bits) of this node? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
- Each of the 8 classes has proportion `pᵢ = 4 / 32 = 1 / 8`.
- `log₂(1 / 8) = -3`.
- `H = - ∑ᵢ₌₁⁸ (1 / 8) × (-3) = 8 × (3 / 8) = 3` bits (`log₂(8) = 3`).

</details>

---

### 11. Question

```rust
Regression Tree Node (DecisionTreeRegressor):
Target values in node: y = [5, 7, 9, 11]
Formula: MSE = (1 / N) ∑ (yᵢ - ȳ)²
```

What is the exact Mean Squared Error (node impurity) of this regression node?

- [ ] **A.** `5.0`
- [ ] **B.** `8.0`
- [ ] **C.** `20.0`
- [ ] **D.** `2.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean `ȳ = (5 + 7 + 9 + 11) / 4 = 8`. Squared deviations: `(5-8)² + (7-8)² + (9-8)² + (11-8)² = 9 + 1 + 1 + 9 = 20`. `MSE = 20 / 4 = 5.0`.
- **Option B (Incorrect):** `8.0` is the node's mean prediction `ȳ`, not its MSE.
- **Option C (Incorrect):** `20.0` is the sum of squared errors (SSE) before dividing by `N = 4`.
- **Option D (Incorrect):** `2.5` is half of the true MSE.

</details>

---

### 12. Question

```rust
Regression Tree Node (DecisionTreeRegressor):
Target values in node: y = [10, 10, 20, 20, 30]
```

What is the exact MSE of this 5-sample regression node? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `56`

#### Explanations:
- Mean `ȳ = (10 + 10 + 20 + 20 + 30) / 5 = 90 / 5 = 18`.
- Squared deviations from `18`:
  - `10 - 18 = -8` -> `64` (twice -> `128`)
  - `20 - 18 = +2` -> `4` (twice -> `8`)
  - `30 - 18 = +12` -> `144`
- Sum of squared errors = `128 + 8 + 144 = 280`.
- `MSE = 280 / 5 = 56`.

</details>

---

### 13. Question

```rust
Tree Structural Upper Bound:
Hyperparameter: max_depth = 5
```

What is the maximum number of leaf nodes a binary Decision Tree with `max_depth = 5` can contain?

- [ ] **A.** `10`
- [ ] **B.** `32`
- [ ] **C.** `63`
- [ ] **D.** `16`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2 × 5 = 10` is linear, whereas binary tree leaves grow exponentially as `2^d`.
- **Option B (Correct):** At depth `d = 5`, maximum leaf count is `2⁵ = 32`.
- **Option C (Incorrect):** `63` (`2⁶ - 1`) is the maximum *total* node count (internal + leaves), not leaf count.
- **Option D (Incorrect):** `16` is `2⁴` (`max_depth = 4`).

</details>

---

### 14. Question

```rust
Tree Structural Upper Bound:
Hyperparameter: max_depth = 5
```

What is the maximum total number of nodes (root + internal decision nodes + leaf nodes) in a binary tree of `max_depth = 5`?

- [ ] **A.** `31`
- [ ] **B.** `32`
- [ ] **C.** `63`
- [ ] **D.** `64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `31` is the maximum number of *internal* nodes (`32 - 1`), excluding the 32 leaves (or total nodes for `max_depth = 4`).
- **Option B (Incorrect):** `32` is the maximum leaf count at depth 5.
- **Option C (Correct):** `∑_{k=0}^{5} 2^k = 1 + 2 + 4 + 8 + 16 + 32 = 2⁶ - 1 = 63`.
- **Option D (Incorrect):** A binary tree always has an odd number of total nodes (`2L - 1`).

</details>

---

### 15. Question

```rust
Trained Tree Inspection:
tree.get_n_leaves() == 13
```

Given that every internal split produces exactly 2 children, what is `tree.tree_.node_count` when `tree.get_n_leaves() == 13`?

- [ ] **A.** `25`
- [ ] **B.** `26`
- [ ] **C.** `27`
- [ ] **D.** `12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `n_internal = n_leaves - 1 = 13 - 1 = 12`. Total `node_count = 12 + 13 = 25` (`2 × 13 - 1 = 25`).
- **Option B (Incorrect):** Total node count of a binary decision tree is always odd (`2L - 1`).
- **Option C (Incorrect):** `2 × 13 + 1 = 27` adds instead of subtracting 1.
- **Option D (Incorrect):** `12` is only the number of internal decision nodes.

</details>

---

### 16. Question

```rust
Feature Importance Accounting (4-Feature Tree):
tree.feature_importances_ = [0.41, 0.29, 0.18, x]
```

Using the invariant `∑ importance = 1.0`, what is the exact value of `x`?

- [ ] **A.** `0.12`
- [ ] **B.** `0.22`
- [ ] **C.** `0.08`
- [ ] **D.** `0.88`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.41 + 0.29 + 0.18 = 0.88`. Therefore `x = 1.00 - 0.88 = 0.12`.
- **Option B (Incorrect):** `0.88 + 0.22 = 1.10 > 1.0`.
- **Option C (Incorrect):** `0.88 + 0.08 = 0.96 < 1.0`.
- **Option D (Incorrect):** `0.88` is the sum of the first three features, not `x`.

</details>

---

### 17. Question

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
# X has 750 rows and 12 features
```

What are the exact shapes of `X_train` and `X_test`?

- [ ] **A.** `(600, 12)` and `(150, 12)`
- [ ] **B.** `(150, 12)` and `(600, 12)`
- [ ] **C.** `(569, 12)` and `(181, 12)`
- [ ] **D.** `(600, 10)` and `(150, 2)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.2 × 750 = 150` test rows and `750 - 150 = 600` training rows; both preserve all `12` feature columns.
- **Option B (Incorrect):** Reverses train and test row counts.
- **Option C (Incorrect):** `569` is Breast Cancer's total row count, unrelated here.
- **Option D (Incorrect):** `train_test_split` splits rows (samples), not feature columns.

</details>

---

### 18. Question

```rust
Iris Training Root Node:
120 samples: 40 Setosa, 41 Versicolor, 39 Virginica
```

What is the Gini impurity of this root node rounded to 4 decimal places?

- [ ] **A.** `0.6665`
- [ ] **B.** `0.6667`
- [ ] **C.** `0.3335`
- [ ] **D.** `0.4997`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `∑ pᵢ² = (40² + 41² + 39²) / 120² = (1600 + 1681 + 1521) / 14400 = 4802 / 14400 = 0.333472...`. `Gini = 1 - 0.333472... = 0.666528... ≈ 0.6665`.
- **Option B (Incorrect):** `0.6667` corresponds to an exact `40, 40, 40` split (`2/3`), whereas `41` and `39` make it slightly lower (`0.6665`).
- **Option C (Incorrect):** `0.3335` is `∑ pᵢ²`, before subtracting from `1`.
- **Option D (Incorrect):** `0.4997` is the right child's Gini after Setosa splits off (`41` vs `39`).

</details>

---

### 19. Question

```rust
Imbalanced Binary Node:
100 samples: 90 Class 0, 10 Class 1
```

Which statements about this node's Gini impurity are correct?

- [ ] **A.** Gini impurity is `1 - (0.9² + 0.1²) = 0.18`.
- [ ] **B.** A node with `90` Class 1 and `10` Class 0 has the exact same Gini impurity (`0.18`).
- [ ] **C.** Gini impurity is `0.90` because Class 0 forms 90% of the node.
- [ ] **D.** The node is closer to perfectly pure (`0.0`) than to maximally impure (`0.5`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `1 - (0.81 + 0.01) = 0.18`.
- **Option B (Correct):** Gini impurity is symmetric with respect to class permutations (`1 - (0.1² + 0.9²) = 0.18`).
- **Option C (Incorrect):** `0.90` is `p₀`, not Gini impurity.
- **Option D (Correct):** `0.18` is closer to `0.0` (distance `0.18`) than to `0.50` (distance `0.32`).

</details>

---

### 20. Question

```rust
Balanced K-Class Formula Check:
50 samples equally split across 5 classes (10 samples per class).
```

What is the Gini impurity of this balanced 5-class node?

- [ ] **A.** `0.80`
- [ ] **B.** `0.20`
- [ ] **C.** `0.75`
- [ ] **D.** `0.50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `K = 5` equal classes, `pᵢ = 1/5 = 0.2`. `Gini = 1 - 5 × (0.2)² = 1 - 5 × 0.04 = 1 - 0.20 = 0.80` (equivalently `1 - 1/K = 1 - 1/5 = 0.80`).
- **Option B (Incorrect):** `0.20` is `∑ pᵢ² = 1/K`, before subtracting from `1`.
- **Option C (Incorrect):** `0.75` is for 4 balanced classes.
- **Option D (Incorrect):** `0.50` is for 2 balanced classes.

</details>

---

### 21. Question

```rust
Parent Node: 20 samples (9 Class 0, 11 Class 1) -> Gini(parent) = 0.495
Split produces:
- Left child:  10 samples (8 Class 0, 2 Class 1)
- Right child: 10 samples (1 Class 0, 9 Class 1)
```

What are the Weighted Gini and Information Gain (Gini reduction) of this split?

- [ ] **A.** Weighted Gini = `0.250`, Information Gain = `0.245`
- [ ] **B.** Weighted Gini = `0.245`, Information Gain = `0.250`
- [ ] **C.** Weighted Gini = `0.320`, Information Gain = `0.175`
- [ ] **D.** Weighted Gini = `0.180`, Information Gain = `0.315`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Gini_L = 1 - (0.8² + 0.2²) = 1 - 0.68 = 0.32`. `Gini_R = 1 - (0.1² + 0.9²) = 1 - 0.82 = 0.18`. `Weighted Gini = (10/20)(0.32) + (10/20)(0.18) = 0.16 + 0.09 = 0.250`. `Information Gain = 0.495 - 0.250 = 0.245`.
- **Option B (Incorrect):** Swaps Weighted Gini and Information Gain.
- **Option C (Incorrect):** `0.320` is only `Gini_L`.
- **Option D (Incorrect):** `0.180` is only `Gini_R`.

</details>

---

### 22. Question

```rust
Unequal-Size Split:
Parent Node: 20 samples (8 Class 0, 12 Class 1) -> Gini(parent) = 0.48
Split produces:
- Left child:   6 samples (6 Class 0, 0 Class 1)
- Right child: 14 samples (2 Class 0, 12 Class 1)
```

What are the Weighted Gini and Information Gain of this split rounded to 4 decimal places?

- [ ] **A.** Weighted Gini = `0.1714`, Information Gain = `0.3086`
- [ ] **B.** Weighted Gini = `0.1224`, Information Gain = `0.3576`
- [ ] **C.** Weighted Gini = `0.2449`, Information Gain = `0.2351`
- [ ] **D.** Weighted Gini = `0.3086`, Information Gain = `0.1714`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Gini_L = 0.0`. `Gini_R = 1 - ((2/14)² + (12/14)²) = 1 - (4 + 144)/196 = 48/196 = 12/49 ≈ 0.244898`. `Weighted Gini = (6/20)(0) + (14/20)(12/49) = 0.7 × (12/49) = 12/70 ≈ 0.1714`. `Information Gain = 0.48 - 0.1714 = 0.3086`.
- **Option B (Incorrect):** `0.1224` is the unweighted average `(0 + 0.2449) / 2`.
- **Option C (Incorrect):** `0.2449` is `Gini_R` before weighting by `14 / 20`.
- **Option D (Incorrect):** Swaps Weighted Gini and Information Gain.

</details>

---

### 23. Question

```rust
Comparing Three Candidate Splits at a 20-Sample Node (12 Positive, 8 Negative -> Parent Gini = 0.48):
- Split 1: Left (9 Pos, 1 Neg),  Right (3 Pos, 7 Neg)
- Split 2: Left (7 Pos, 3 Neg),  Right (5 Pos, 5 Neg)
- Split 3: Left (10 Pos, 2 Neg), Right (2 Pos, 6 Neg)
```

Which statements accurately compare Splits 1, 2, and 3?

- [ ] **A.** Split 1 has Weighted Gini = `0.3000` (`IG = 0.1800`) and wins as the best split.
- [ ] **B.** Split 2 has Weighted Gini = `0.4600` (`IG = 0.0200`) and is the weakest split.
- [ ] **C.** Split 3 has Weighted Gini = `0.3167` (`IG = 0.1633`), beating Split 2 but losing to Split 1.
- [ ] **D.** Split 3 beats Split 1 because its left child has more Positive samples (`10 > 9`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Split 1: `G_L = 1 - (0.9² + 0.1²) = 0.18`; `G_R = 1 - (0.3² + 0.7²) = 0.42`; `WG = 0.5(0.18) + 0.5(0.42) = 0.3000`, `IG = 0.48 - 0.30 = 0.1800`.
- **Option B (Correct):** Split 2: `G_L = 1 - (0.7² + 0.3²) = 0.42`; `G_R = 0.50`; `WG = 0.5(0.42) + 0.5(0.50) = 0.4600`, `IG = 0.0200`.
- **Option C (Correct):** Split 3: `G_L = 1 - ((10/12)² + (2/12)²) = 40/144 ≈ 0.2778`; `G_R = 1 - (0.25² + 0.75²) = 0.375`; `WG = (12/20)(5/18) + (8/20)(0.375) = 0.1667 + 0.15 = 0.3167`, `IG = 0.1633`.
- **Option D (Incorrect):** Split quality depends on Weighted Gini across both branches (`0.3000 < 0.3167`), not solely one child's count.

</details>

---

### 24. Question

```rust
Entropy Split Calculation:
Parent Node: 16 samples (12 Class A, 4 Class B) -> H(parent) ≈ 0.8113 bits
Split creates:
- Left child:  8 samples (8 Class A, 0 Class B)
- Right child: 8 samples (4 Class A, 4 Class B)
```

What is the Entropy Information Gain of this split rounded to 4 decimal places?

- [ ] **A.** `0.5000`
- [ ] **B.** `0.3113`
- [ ] **C.** `0.8113`
- [ ] **D.** `0.1887`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.5000` is the Weighted Entropy `(8/16)(0) + (8/16)(1.0)`, not the Information Gain.
- **Option B (Correct):** `H_L = 0.0`, `H_R = 1.0`. `Weighted Entropy = 0.5(0) + 0.5(1.0) = 0.5000`. `Information Gain = 0.8113 - 0.5000 = 0.3113` bits.
- **Option C (Incorrect):** `0.8113` is `H(parent)` before subtracting `Weighted Entropy`.
- **Option D (Incorrect):** `1.0 - 0.8113 = 0.1887` subtracts from `1.0` instead of `0.8113 - 0.5000`.

</details>

---

### 25. Question

```rust
3-Class Entropy Information Gain:
Parent Node: 16 samples (8 Setosa, 4 Versicolor, 4 Virginica) -> H(parent) = 1.5 bits
Split produces:
- Left child:  8 samples (8 Setosa, 0 Versicolor, 0 Virginica)
- Right child: 8 samples (0 Setosa, 4 Versicolor, 4 Virginica)
```

What is the exact Entropy Information Gain (in bits) of this split?

- [ ] **A.** `0.5`
- [ ] **B.** `1.0`
- [ ] **C.** `1.5`
- [ ] **D.** `0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.5` is the Weighted Entropy `(8/16)(0) + (8/16)(1.0) = 0.5` bits.
- **Option B (Correct):** `H_L = 0.0` bits (pure Setosa), `H_R = 1.0` bit (4 vs 4 binary split). `Weighted Entropy = 0.5(0) + 0.5(1.0) = 0.5` bits. `Information Gain = 1.5 - 0.5 = 1.0` bit.
- **Option C (Incorrect):** `1.5` is `H(parent)`.
- **Option D (Incorrect):** Splitting off pure Setosa removes uncertainty, yielding strictly positive gain (`1.0` bit).

</details>

---
### 26. Question

```rust
Regression Tree MSE Reduction:
Parent y = [2, 4, 6, 8, 18, 22] (N = 6, mean = 10, Parent MSE = 54.6667)
Split produces:
- Left child y:  [2, 4, 6, 8] (N = 4, mean = 5)
- Right child y: [18, 22]     (N = 2, mean = 20)
```

What is the exact MSE reduction achieved by this split? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `50`

#### Explanations:
- Left child MSE: `((2-5)² + (4-5)² + (6-5)² + (8-5)²) / 4 = (9 + 1 + 1 + 9) / 4 = 20 / 4 = 5.0`.
- Right child MSE: `((18-20)² + (22-20)²) / 2 = (4 + 4) / 2 = 4.0`.
- Weighted child MSE: `(4 / 6) × 5.0 + (2 / 6) × 4.0 = 20/6 + 8/6 = 28/6 = 4.6667`.
- MSE reduction: `54.6667 - 4.6667 = 50.0` (`50`).

</details>

---

### 27. Question

```rust
Regression Tree Variance/MSE Reduction:
Parent y = [10, 12, 14, 16, 30, 32, 34, 36] (N = 8, mean = 23, Parent MSE = 105.0)
Split produces:
- Left child y:  [10, 12, 14, 16] (N = 4)
- Right child y: [30, 32, 34, 36] (N = 4)
```

What are the Weighted child MSE and the MSE reduction for this split?

- [ ] **A.** Weighted MSE = `5.0`, MSE reduction = `100.0`
- [ ] **B.** Weighted MSE = `10.0`, MSE reduction = `95.0`
- [ ] **C.** Weighted MSE = `20.0`, MSE reduction = `85.0`
- [ ] **D.** Weighted MSE = `100.0`, MSE reduction = `5.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Left mean = `13` -> `MSE_L = ((10-13)² + (12-13)² + (14-13)² + (16-13)²) / 4 = (9+1+1+9)/4 = 5.0`. Right mean = `33` -> `MSE_R = 5.0`. `Weighted MSE = 0.5(5.0) + 0.5(5.0) = 5.0`. `MSE reduction = 105.0 - 5.0 = 100.0`.
- **Option B (Incorrect):** `10.0` sums `MSE_L + MSE_R` instead of taking their weighted average.
- **Option C (Incorrect):** `20.0` is the sum of squared errors in one child before dividing by `4`.
- **Option D (Incorrect):** Swaps Weighted MSE and MSE reduction.

</details>

---

### 28. Question

```rust
Feature Importance Calculation (N = 40 total training samples):
- Node 0 (Root, N=40, Gini=0.500) splits on Feature 0 into:
    Left  (N=24: 18 Class 0, 6 Class 1 -> Gini = 0.3750)
    Right (N=16:  2 Class 0, 14 Class 1 -> Gini = 0.21875)
- Left child (N=24) splits on Feature 1 into two pure leaves (Gini = 0.0).
- Right child (N=16) becomes a leaf without further splitting.
```

What are the Scikit-learn normalized `feature_importances_` for `[Feature 0, Feature 1]` rounded to 4 decimal places?

- [ ] **A.** `[0.4545, 0.5455]`
- [ ] **B.** `[0.5455, 0.4545]`
- [ ] **C.** `[0.1875, 0.2250]`
- [ ] **D.** `[0.6000, 0.4000]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Weighted impurity decrease at Node 0 (Feature 0): `(40/40)(0.500) - (24/40)(0.375) - (16/40)(0.21875) = 0.500 - 0.225 - 0.0875 = 0.1875`. Weighted impurity decrease at Left child (Feature 1): `(24/40)(0.375) - 0 - 0 = 0.2250`. Total decrease = `0.1875 + 0.2250 = 0.4125`. Normalized: `Feature 0 = 0.1875 / 0.4125 = 5 / 11 ≈ 0.4545`; `Feature 1 = 0.2250 / 0.4125 = 6 / 11 ≈ 0.5455`.
- **Option B (Incorrect):** Reverses Feature 0 and Feature 1 importances.
- **Option C (Incorrect):** `[0.1875, 0.2250]` are the unnormalized impurity reductions before dividing by `0.4125`.
- **Option D (Incorrect):** `[0.60, 0.40]` reflects only the sample fraction `(24/40, 16/40)` at Node 0, not impurity reductions.

</details>

---

### 29. Question

```rust
Why Weighting Matters Quantitatively:
Parent: 100 samples (50 Class 0, 50 Class 1 -> Gini = 0.50)
Split creates:
- Left child:   2 samples (2 Class 0, 0 Class 1 -> Gini = 0.00)
- Right child: 98 samples (49 Class 0, 49 Class 1 -> Gini = 0.50)
```

By how much does an erroneous unweighted average overestimate the Information Gain compared to the true Weighted Gini Information Gain?

- [ ] **A.** Unweighted gives Gain = `0.25`, true Weighted gives Gain = `0.01`, overestimating by `0.24`.
- [ ] **B.** Unweighted gives Gain = `0.49`, true Weighted gives Gain = `0.25`, overestimating by `0.24`.
- [ ] **C.** Both unweighted and weighted give Gain = `0.01`.
- [ ] **D.** True Weighted Gini equals `0.25` and unweighted equals `0.49`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Erroneous unweighted average child Gini = `(0.00 + 0.50) / 2 = 0.25`, falsely claiming Gain = `0.50 - 0.25 = 0.25`. True Weighted Gini = `(2/100)(0.00) + (98/100)(0.50) = 0.49`, giving true Gain = `0.50 - 0.49 = 0.01`. Difference = `0.25 - 0.01 = 0.24`.
- **Option B (Incorrect):** `0.49` is the true Weighted Gini, not the unweighted Gain.
- **Option C (Incorrect):** Unweighted averaging ignores `2` vs `98` sample counts.
- **Option D (Incorrect):** Reverses unweighted and weighted Gini values.

</details>

---

### 30. Question

```rust
Split Eligibility Under Joint Constraints:
Node has 30 samples (15 Pos, 15 Neg).
Hyperparameters: min_samples_split = 25, min_samples_leaf = 7.
Candidate splits:
- Split A: Left = 6,  Right = 24
- Split B: Left = 7,  Right = 23
- Split C: Left = 15, Right = 15
- Split D: Left = 24, Right = 6
```

Which candidate splits are valid under BOTH `min_samples_split = 25` and `min_samples_leaf = 7`?

- [ ] **A.** Split B and Split C
- [ ] **B.** Split A and Split D
- [ ] **C.** All four splits (A, B, C, D)
- [ ] **D.** Split C only

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Parent has `30 >= 25` (`min_samples_split` satisfied). For `min_samples_leaf = 7`, both children must be `>= 7`: Split A fails (`6 < 7`), Split B passes (`7 >= 7` and `23 >= 7`), Split C passes (`15 >= 7` and `15 >= 7`), and Split D fails (`6 < 7`).
- **Option B (Incorrect):** Splits A and D each have a 6-sample child (`< 7`).
- **Option C (Incorrect):** Splits A and D violate `min_samples_leaf = 7`.
- **Option D (Incorrect):** Split B also satisfies `min(7, 23) >= 7`.

</details>

---

### 31. Question

```rust
Pre-Read Loan Root Node Exact Check:
240 training samples: 91 Rejected, 149 Approved
```

Using full precision `1 - ((91/240)² + (149/240)²)` vs 8-decimal proportions `0.37916667` and `0.62083333`, which statements are true?

- [ ] **A.** Exact full-precision Gini is `0.4707986111...`.
- [ ] **B.** `240 × 0.37916667` rounds to `91` Rejected samples, and `240 × 0.62083333` rounds to `149` Approved samples.
- [ ] **C.** Maximum Gini for this 2-class problem is `0.50`, so `0.4708` indicates high initial class mixing.
- [ ] **D.** Exact Gini impurity equals `0.6208` because Class 1 has proportion `0.6208`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - (91² + 149²) / 240² = 1 - (8281 + 22201) / 57600 = 1 - 30482 / 57600 = 27118 / 57600 = 0.4707986111...`.
- **Option B (Correct):** Recovering raw counts from normalized proportions multiplies by `n_node_samples = 240`.
- **Option C (Correct):** `0.4708` is close to the binary maximum `0.50`.
- **Option D (Incorrect):** `0.6208` is the proportion of Approved loans, not Gini impurity.

</details>

---

### 32. Question

```rust
Breast Cancer Root Split (from Notes):
Parent (455): 283 Benign, 172 Malignant
Split: worst concave points <= 0.1465
- Left  (303): 276 Benign,  27 Malignant
- Right (152):   7 Benign, 145 Malignant
```

Computing directly from the integer counts above (rounded to 4 decimal places), what is the exact Information Gain `Gini(parent) - Weighted Gini(children)`?

- [ ] **A.** `0.3328`
- [ ] **B.** `0.1375`
- [ ] **C.** `0.4702`
- [ ] **D.** `0.2500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - `Gini(parent) = 1 - ((283/455)² + (172/455)²) ≈ 0.4702`.
  - `Gini(left) = 1 - ((276/303)² + (27/303)²) ≈ 0.1623`.
  - `Gini(right) = 1 - ((7/152)² + (145/152)²) ≈ 0.0879`.
  - `Weighted Gini = (303/455)(0.1623) + (152/455)(0.0879) ≈ 0.1375`.
  - `Information Gain = 0.4702 - 0.1375 = 0.3328` (which rounds to `0.333` in the Notes!).
- **Option B (Incorrect):** `0.1375` is the Weighted Gini of the children, not the Information Gain.
- **Option C (Incorrect):** `0.4702` is `Gini(parent)`.
- **Option D (Incorrect):** `0.2500` does not match the weighted split calculation.

</details>

---

### 33. Question

```rust
Reverse Calculation — Minimum Depth Required for N Leaves:
A dataset requires at least 20 distinct pure leaf regions to separate complex non-linear clusters.
```

What is the smallest integer `max_depth` in `DecisionTreeClassifier` that allows at least 20 leaf nodes?
(Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- Maximum leaves at depth `d` is `2^d`:
  - `d = 4`: `2⁴ = 16` leaves (`16 < 20`, insufficient).
  - `d = 5`: `2⁵ = 32` leaves (`32 >= 20`, sufficient).
- Therefore, the smallest integer `max_depth` capable of holding at least 20 leaves is `5`.

</details>

---

### 34. Question

```rust
Accuracy & Error Count Conversion:
Dataset test split: 114 Breast Cancer patients
Model test accuracy: 90.35% (specifically 103 / 114)
```

How many test patients were misclassified, and how many more patients would need to be correctly classified to reach `96.49%` (`110 / 114`)?

- [ ] **A.** `11` misclassified; `7` more correct predictions needed
- [ ] **B.** `10` misclassified; `6` more correct predictions needed
- [ ] **C.** `11` misclassified; `11` more correct predictions needed
- [ ] **D.** `9` misclassified; `7` more correct predictions needed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Misclassified patients = `114 - 103 = 11`. Going from `103` to `110` correct predictions requires `110 - 103 = 7` additional correct predictions (`110 / 114 = 0.96491...`).
- **Option B (Incorrect):** `114 - 103 = 11`, not `10`.
- **Option C (Incorrect):** `11` more correct predictions would yield `114 / 114 = 100%`, not `96.49%`.
- **Option D (Incorrect):** `114 - 103 = 11`, not `9`.

</details>

---

### 35. Question

```rust
Comparing Two Candidate Splits on a 50-Sample Node (25 Pos, 25 Neg -> Parent Gini = 0.50):
- Split P: Left (20 Pos, 5 Neg),  Right (5 Pos, 20 Neg)
- Split Q: Left (25 Pos, 10 Neg), Right (0 Pos, 15 Neg)
```

Which split produces the lower Weighted Gini (and higher Information Gain), and by how much?

- [ ] **A.** Split Q wins (`WG = 0.2857`) over Split P (`WG = 0.3200`) by `0.0343` in Information Gain.
- [ ] **B.** Split P wins (`WG = 0.3200`) over Split Q (`WG = 0.2857`) by `0.0343`.
- [ ] **C.** Both splits tie at `WG = 0.3000`.
- [ ] **D.** Split Q wins (`WG = 0.2041`) over Split P (`WG = 0.3200`) by `0.1159`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Split P: `G_L = 1 - (0.8² + 0.2²) = 0.32`; `G_R = 0.32`; `WG_P = 0.5(0.32) + 0.5(0.32) = 0.3200`.
  - Split Q: `G_L = 1 - ((25/35)² + (10/35)²) = 1 - (625 + 100)/1225 = 500/1225 = 20/49 ≈ 0.40816`; `G_R = 0.0`. `WG_Q = (35/50)(20/49) + (15/50)(0) = 0.7 × (20/49) = 2/7 ≈ 0.2857`.
  - Difference in Weighted Gini (and Gain): `0.3200 - 0.2857 = 0.0343` in favor of Split Q!
- **Option B (Incorrect):** Lower Weighted Gini wins, not higher.
- **Option C (Incorrect):** Neither equals `0.3000`.
- **Option D (Incorrect):** `0.2041` is the unweighted average `(0.40816 + 0)/2` for Split Q, ignoring the `35/50` weight.

</details>

---

### 36. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X_train, y_train)
print(m.get_n_leaves(), m.tree_.node_count, round(m.score(X_train, y_train), 4), round(m.score(X_test, y_test), 4))
```

What exact output does this Iris `max_depth=2` pipeline print?

- [ ] **A.** `3 5 0.95 0.9667`
- [ ] **B.** `4 7 0.95 0.9667`
- [ ] **C.** `5 9 0.9583 1.0`
- [ ] **D.** `2 3 0.675 0.6333`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `max_depth=2`: Node 0 splits `petal length <= 2.45` into pure Setosa leaf (`40` samples) and Node 2 (`80` samples). Node 2 splits `petal length <= 4.75` into two depth-2 leaves (`37` samples and `43` samples). Total leaves = `3`, total nodes = `2 × 3 - 1 = 5`. Training accuracy = `114 / 120 = 0.95`, and test accuracy = `29 / 30 = 0.9667`.
- **Option B (Incorrect):** `4` leaves would occur only if the pure Setosa leaf also split at depth 2.
- **Option C (Incorrect):** `5 9 0.9583 1.0` is the output for `max_depth=3`, not `max_depth=2`.
- **Option D (Incorrect):** `2 3 0.675 0.6333` is the output for `max_depth=1`.

</details>

---

### 37. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
sample = [[5.9, 3.0, 5.1, 1.8]]
print(m.decision_path(sample).indices.tolist(), m.apply(sample).tolist(), m.predict(sample).tolist())
```
```rust
Tree Node Layout (m):
Node 0: petal length <= 2.45 -> Left: Node 1 (leaf), Right: Node 2
Node 2: petal length <= 4.75 -> Left: Node 3,        Right: Node 6
Node 6: petal width  <= 1.75 -> Left: Node 7 (leaf), Right: Node 8 (leaf, predict 2)
```

What exact output does the `print` statement produce for `sample = [[5.9, 3.0, 5.1, 1.8]]`?

- [ ] **A.** `[0, 2, 6, 8] [8] [2]`
- [ ] **B.** `[0, 2, 6, 7] [7] [1]`
- [ ] **C.** `[0, 1] [1] [0]`
- [ ] **D.** `[0, 2, 3, 4] [4] [1]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `[[5.9, 3.0, 5.1, 1.8]]`: Node 0 checks `petal length = 5.1 <= 2.45` (False -> Node 2); Node 2 checks `5.1 <= 4.75` (False -> Node 6); Node 6 checks `petal width = 1.8 <= 1.75` (False -> Node 8, predicting class `2` Virginica). Path = `[0, 2, 6, 8]`, leaf = `[8]`, prediction = `[2]`.
- **Option B (Incorrect):** `petal width = 1.8` is `> 1.75`, so it goes right to Node 8, not left to Node 7.
- **Option C (Incorrect):** Node 1 is for `petal length <= 2.45` (Setosa).
- **Option D (Incorrect):** `[0, 2, 3, 4]` is for `petal length <= 4.75` (Versicolor).

</details>

---

### 38. Question

```python
import numpy as np
from sklearn.tree import DecisionTreeClassifier

X = np.array([[1, 2], [2, 3], [3, 1], [4, 5], [5, 6], [6, 4], [7, 8], [8, 7]])
y = np.array([0, 0, 0, 1, 1, 0, 1, 1])

clf = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X, y)
print(clf.get_depth(), clf.get_n_leaves(), clf.predict([[4, 4]])[0])
```

Tracing `clf` on `X` and `y` above, what does the `print` statement output?

- [ ] **A.** `1 2 0`
- [ ] **B.** `1 2 1`
- [ ] **C.** `2 4 0`
- [ ] **D.** `2 3 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Observe column 1 (`X[:, 1]`): all class `0` points have `X[:, 1] in {2, 3, 1, 4}` (`<= 4`), while all class `1` points have `X[:, 1] in {5, 6, 8, 7}` (`>= 5`). A single root split on `X[:, 1] <= (4 + 5) / 2 = 4.5` yields two 100% pure leaves (depth `1`, leaves `2`). For `[4, 4]`, `X[:, 1] = 4 <= 4.5` routes left to the class `0` leaf.
- **Option B (Incorrect):** `[4, 4]` has `X[:, 1] = 4 <= 4.5`, predicting `0`, not `1`.
- **Option C (Incorrect):** No depth-2 split occurs because depth 1 already achieves `Gini = 0.0` in both leaves.
- **Option D (Incorrect):** Both leaves are pure at depth 1 (`2` leaves total).

</details>

---

### 39. Question

```python
import numpy as np
from sklearn.tree import DecisionTreeRegressor

X = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
y = np.array([4.0, 6.0, 8.0, 10.0, 20.0, 22.0, 24.0, 26.0])

reg = DecisionTreeRegressor(max_depth=1, random_state=0).fit(X, y)
print(reg.tree_.threshold[0], reg.predict([[4.5], [6.0]]).tolist())
```

What exact output does this `DecisionTreeRegressor` snippet print?

- [ ] **A.** `4.5 [7.0, 23.0]`
- [ ] **B.** `4.5 [23.0, 23.0]`
- [ ] **C.** `4.0 [7.0, 23.0]`
- [ ] **D.** `4.5 [15.0, 23.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The optimal split separating `[4, 6, 8, 10]` from `[20, 22, 24, 26]` is midpoint `(4 + 5) / 2 = 4.5`. Left leaf mean = `(4+6+8+10)/4 = 7.0`; right leaf mean = `(20+22+24+26)/4 = 23.0`. Since `4.5 <= 4.5` is True, `[4.5]` goes left (`7.0`), and `6.0 > 4.5` goes right (`23.0`).
- **Option B (Incorrect):** Exact equality `4.5 <= 4.5` routes to the left leaf (`7.0`), not right (`23.0`).
- **Option C (Incorrect):** Scikit-learn places thresholds at the midpoint `(4 + 5)/2 = 4.5`, not `4.0`.
- **Option D (Incorrect):** `15.0` is the global root mean, not the left leaf mean.

</details>

---

### 40. Question

```python
import numpy as np
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error

X = np.array([[1], [2], [3], [4], [5], [6], [7], [8]])
y = np.array([4.0, 6.0, 8.0, 10.0, 20.0, 22.0, 24.0, 26.0])

reg2 = DecisionTreeRegressor(max_depth=2, random_state=0).fit(X, y)
print(reg2.get_n_leaves(), mean_squared_error(y, reg2.predict(X)))
```

What exact leaf count and training MSE does `reg2` produce at `max_depth=2`?

- [ ] **A.** `4 1.0`
- [ ] **B.** `4 5.0`
- [ ] **C.** `2 5.0`
- [ ] **D.** `4 0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Depth 1 splits into `[4, 6, 8, 10]` and `[20, 22, 24, 26]`. Depth 2 splits each half in two: `[4, 6]` (pred `5.0`), `[8, 10]` (pred `9.0`), `[20, 22]` (pred `21.0`), `[24, 26]` (pred `25.0`) -> `4` leaves. In every 2-point leaf `(a, a+2)`, squared errors are `(-1)² + (+1)² = 2`, so leaf MSE is `2 / 2 = 1.0`, making overall training MSE = `1.0`.
- **Option B (Incorrect):** `5.0` is the training MSE at `max_depth=1`, before the second split.
- **Option C (Incorrect):** At `max_depth=2`, all 4 branches split, yielding `4` leaves.
- **Option D (Incorrect):** `0.0` MSE requires `8` leaves (`max_depth=3`) so each point sits alone.

</details>

---

### 41. Question

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

bc = load_breast_cancer()
X_tr, X_te, y_tr, y_te = train_test_split(bc.data, bc.target, test_size=0.2, random_state=0)
m = DecisionTreeClassifier(max_depth=3, random_state=0).fit(X_tr, y_tr)
print(m.get_depth(), m.get_n_leaves(), m.tree_.node_count)
```

Given that `m` reaches full `max_depth=3` on every branch (no early pure leaf at depth 1 or 2), what is `m.tree_.node_count`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15`

#### Explanations:
- A complete binary tree of depth `3` has `2³ = 8` leaves (`m.get_n_leaves() == 8`).
- Total nodes in a complete binary tree of depth `3`: `2^(3+1) - 1 = 16 - 1 = 15` (equivalently `2 × 8 - 1 = 15`).

</details>

---

### 42. Question

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

bc = load_breast_cancer()
X_tr, X_te, y_tr, y_te = train_test_split(bc.data, bc.target, test_size=0.2, random_state=0)
m = DecisionTreeClassifier(min_samples_split=100, random_state=0).fit(X_tr, y_tr)
print(m.get_n_leaves(), m.tree_.node_count)
```
```rust
Output:
13 25
```

Why can `m` produce `13` leaves (`25` nodes) even though `X_tr` only has `455` samples and `min_samples_split=100`?

- [ ] **A.** Because `min_samples_split=100` checks the parent node's size *before* splitting: if successive splits peel off tiny pure or small groups (e.g., `455 -> 303 -> 288 -> 269 -> 268 -> 265 ...`), the remaining large branch stays `>= 100` for many levels and keeps spawning new leaves!
- [ ] **B.** Because `min_samples_split=100` means at least 100 samples must be in the *test* set.
- [ ] **C.** Because `min_samples_split=100` sets `min_samples_leaf=100`, which forces 13 leaves of 100 samples each.
- [ ] **D.** Because Scikit-learn ignores `min_samples_split` when `random_state=0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `min_samples_split` does *not* restrict child sizes (`min_samples_leaf=1` by default). Highly asymmetric splits keep the main branch above `100` across many depths, creating numerous small leaves along the way.
- **Option B (Incorrect):** `min_samples_split` operates strictly on training nodes during `.fit()`.
- **Option C (Incorrect):** `13 × 100 = 1,300 > 455`; `min_samples_split` does not enforce `min_samples_leaf`.
- **Option D (Incorrect):** `random_state=0` never disables `min_samples_split`.

</details>

---

### 43. Question

```python
import numpy as np

def gini_impurity(y):
    classes, counts = np.unique(y, return_counts=True)
    probabilities = counts / len(y)
    return 1 - np.sum(probabilities ** 2)

y = np.array([0, 0, 1, 1, 1, 2, 2, 2, 2, 2])
print(round(gini_impurity(y), 4))
```

What exact value does `print(round(gini_impurity(y), 4))` output? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.62`

#### Explanations:
- Counts: `0 -> 2`, `1 -> 3`, `2 -> 5` (total `10`).
- Probabilities: `[0.2, 0.3, 0.5]`.
- `Gini = 1 - (0.2² + 0.3² + 0.5²) = 1 - (0.04 + 0.09 + 0.25) = 1 - 0.38 = 0.62`.

</details>

---

### 44. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m1 = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
m2 = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train * 10, y_train)

print(round(m1.tree_.threshold[0], 2), round(m2.tree_.threshold[0], 2))
print([round(x, 4) for x in m1.feature_importances_] == [round(x, 4) for x in m2.feature_importances_])
```

What exact two lines does this script print?

- [ ] **A.** `2.45 24.5` and `True`
- [ ] **B.** `2.45 2.45` and `True`
- [ ] **C.** `2.45 24.5` and `False`
- [ ] **D.** `24.5 2.45` and `False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scaling `X_train` by `10` scales the Iris root threshold `petal length <= 2.45` by `10` to `24.5`, while every split's sample partition and impurity reduction stays identical, making `feature_importances_` equal (`True`).
- **Option B (Incorrect):** `m2` sees values scaled by `10`, so its threshold is `24.5`, not `2.45`.
- **Option C (Incorrect):** `feature_importances_` is scale-invariant, so the comparison returns `True`.
- **Option D (Incorrect):** Reverses `m1` and `m2` thresholds and gives wrong boolean.

</details>

---

### 45. Question

```python
import numpy as np
from sklearn.tree import DecisionTreeClassifier

X = np.array([
    [1, 1], [1, 2], [2, 1], [2, 2],
    [1, 8], [2, 9],
    [8, 1], [8, 2], [9, 8], [9, 9]
])
y = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

clf = DecisionTreeClassifier(random_state=0).fit(X, y)
print([round(x, 4) for x in clf.feature_importances_])
print(clf.apply([[1, 2], [8, 1], [9, 9]]).tolist())
print(clf.predict([[1, 2], [8, 1], [9, 9]]).tolist())
```
```rust
Tree structure:
Node 0: X[:, 1] <= 5.0 -> Left: Node 1 (6 samples), Right: Node 4 (leaf, 4 samples, class 1)
Node 1: X[:, 0] <= 5.0 -> Left: Node 2 (leaf, 4 samples, class 0), Right: Node 3 (leaf, 2 samples, class 1)
```

What exact three lines does this code print?

- [ ] **A.** `[0.5556, 0.4444]`, `[2, 3, 4]`, `[0, 1, 1]`
- [ ] **B.** `[0.4444, 0.5556]`, `[2, 3, 4]`, `[0, 1, 1]`
- [ ] **C.** `[0.5556, 0.4444]`, `[1, 2, 4]`, `[0, 0, 1]`
- [ ] **D.** `[0.5000, 0.5000]`, `[2, 3, 4]`, `[0, 1, 1]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Root (Node 0, Feature 1): `N=10, G=0.48` -> Left (`N=6, G=4/9`), Right (`N=4, G=0`). Reduction = `0.48 - 0.6(4/9) = 0.48 - 0.2667 = 0.2133`.
  - Node 1 (Feature 0): `N=6, G=4/9` -> Left (`N=4, G=0`), Right (`N=2, G=0`). Reduction = `0.6(4/9) = 0.2667`.
  - Total reduction = `0.48`. Normalized: Feature 0 = `0.2667 / 0.48 = 5/9 = 0.5556`, Feature 1 = `0.2133 / 0.48 = 4/9 = 0.4444`.
  - Routing: `[1, 2]` (`X₁=2<=5, X₀=1<=5`) -> leaf `2` (class `0`); `[8, 1]` (`X₁=1<=5, X₀=8>5`) -> leaf `3` (class `1`); `[9, 9]` (`X₁=9>5`) -> leaf `4` (class `1`).
- **Option B (Incorrect):** Swaps Feature 0 and Feature 1 importances.
- **Option C (Incorrect):** Node 1 is an internal node, not a leaf, and `[8, 1]` predicts `1`.
- **Option D (Incorrect):** The two splits contribute unequally (`0.2667` vs `0.2133`).

</details>

---

### 46. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m = DecisionTreeClassifier(min_samples_split=0.5, random_state=42).fit(X_train, y_train)
print(m.get_depth(), m.get_n_leaves(), m.tree_.node_count)
```

When `min_samples_split=0.5` (a float!) is passed on `120` Iris training samples, what does the `print` statement output?

- [ ] **A.** `2 3 5` (since `min_samples_split=0.5` requires `ceil(0.5 × 120) = 60` samples to split: Root `120 >= 60` splits into `40` and `80`; `80 >= 60` splits into `37` and `43`, then stops)
- [ ] **B.** `InvalidParameterError` because `min_samples_split` must be `>= 2`.
- [ ] **C.** `1 2 3` because `0.5` rounds down to `0` and triggers 1 split.
- [ ] **D.** `3 5 9` because float `0.5` is ignored.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Scikit-learn, a float `min_samples_split` in `(0.0, 1.0]` represents a fraction of `n_samples` (`ceil(0.5 × 120) = 60`). Root (`120 >= 60`) splits into `40` (pure leaf) and `80` (`>= 60`). Node `80` splits into `37` (`< 60`, leaf) and `43` (`< 60`, leaf), stopping at depth `2`, `3` leaves, `5` total nodes!
- **Option B (Incorrect):** Only integer `1` (or `<= 0`) triggers `InvalidParameterError`; floats in `(0.0, 1.0]` are valid fractions.
- **Option C (Incorrect):** `0.5` of `120` is `60`, allowing Node `80` to split once more.
- **Option D (Incorrect):** Node `43` is blocked because `43 < 60`, preventing depth `3`.

</details>

---

### 47. Question

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

bc = load_breast_cancer()
X_tr, X_te, y_tr, y_te = train_test_split(bc.data, bc.target, test_size=0.2, random_state=0)
m = DecisionTreeClassifier(min_samples_split=200, random_state=0).fit(X_tr, y_tr)
```
```rust
Partial Tree Trace:
Node 0 (n=455) -> Left: Node 1 (n=303), Right: Node 16 (n=152)
Node 1 (n=303) -> continues splitting on the left branch down to n=256 -> ...
```

Why does `Node 16` (`n=152`, `impurity=0.1343`) immediately become a leaf while the left branch (`Node 1`) continues splitting down to depth 8?

- [ ] **A.** Because `152 < 200` (`min_samples_split=200`), blocking `Node 16` from splitting, whereas `Node 1` (`303 >= 200`) keeps spinning off small 1–19 sample leaves so the remaining main branch stays `>= 200` down to depth 8.
- [ ] **B.** Because `Node 16` has `Gini = 0.0`.
- [ ] **C.** Because `min_samples_split=200` only applies to right children.
- [ ] **D.** Because `max_depth` automatically becomes `1` on the right branch.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Every node checks `n_node_samples >= 200`: `152 < 200` halts `Node 16` right away, while `303 -> 288 -> 269 -> 268 -> 265 -> 262 -> 256` stays `>= 200` across multiple levels by peeling off small side leaves.
- **Option B (Incorrect):** `Node 16` has `impurity = 0.1343 > 0`.
- **Option C (Incorrect):** `min_samples_split` applies uniformly to every node in the tree.
- **Option D (Incorrect):** There is no branch-specific `max_depth`.

</details>

---

### 48. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m = DecisionTreeClassifier(criterion="entropy", max_depth=3, random_state=42).fit(X_train, y_train)
x_new = [[6.1, 2.8, 4.7, 1.2]]
print(m.decision_path(x_new).indices.tolist(), m.predict(x_new).tolist(), m.predict_proba(x_new).tolist())
```
```rust
Iris Entropy Tree (max_depth=3) Path for x_new:
Node 0 (petal length <= 2.45): False -> Node 2
Node 2 (petal length <= 4.75): True  -> Node 3
Node 3 (petal width  <= 1.65): True  -> Node 4 (leaf: 36 Versicolor, 0 Setosa, 0 Virginica)
```

What exact output does the `print` statement produce for `x_new`?

- [ ] **A.** `[0, 2, 3, 4] [1] [[0.0, 1.0, 0.0]]`
- [ ] **B.** `[0, 2, 3, 5] [2] [[0.0, 0.0, 1.0]]`
- [ ] **C.** `[0, 1] [0] [[1.0, 0.0, 0.0]]`
- [ ] **D.** `[0, 2, 3, 4] [1] [[0.0, 0.973, 0.027]]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `4.7 <= 2.45` is False (Node 2); `4.7 <= 4.75` is True (Node 3); `1.2 <= 1.65` is True (Node 4, pure Versicolor leaf with `36/36` class `1`). Thus path = `[0, 2, 3, 4]`, prediction = `[1]`, and `predict_proba` = `[[0.0, 1.0, 0.0]]`.
- **Option B (Incorrect):** `petal width = 1.2 <= 1.65`, so it goes to Node 4, not Node 5.
- **Option C (Incorrect):** `petal length = 4.7 > 2.45`.
- **Option D (Incorrect):** `[[0.0, 0.973, 0.027]]` is the class distribution of parent Node 3 (`36/37` vs `1/37`) *before* splitting into pure leaf Node 4.

</details>

---

### 49. Question

```python
import numpy as np
from sklearn.tree import DecisionTreeRegressor

X = np.array([[1], [2], [3], [4], [5], [6]])
y = np.array([10.0, 12.0, 14.0, 24.0, 26.0, 28.0])

reg = DecisionTreeRegressor(max_depth=1, random_state=0).fit(X, y)
print(round(reg.score(X, y), 4))
```

Given `MSE(root) = 51.6667` and `MSE(train_predictions) = 2.6667`, what exact `R²` score does `round(reg.score(X, y), 4)` print? (Enter a decimal rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.9484`

#### Explanations:
- For `DecisionTreeRegressor`, `.score(X, y)` computes the coefficient of determination `R² = 1 - (MSE_model / MSE_baseline) = 1 - (SS_res / SS_tot)`.
- Using exact fractions: `MSE_baseline = 310 / 6 = 51.6667`, `MSE_model = 8 / 3 = 16 / 6 = 2.6667`.
- `R² = 1 - (16 / 310) = 294 / 310 = 147 / 155 ≈ 0.948387...`, which rounds to `0.9484`.

</details>

---

### 50. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)

depths = [1, 2, 3, None]
results = []
for d in depths:
    m = DecisionTreeClassifier(max_depth=d, random_state=42).fit(X_train, y_train)
    results.append((d, m.get_depth(), m.get_n_leaves(), m.tree_.node_count))
print(results)
```

Which tuple sequence accurately matches `results` for `depths = [1, 2, 3, None]` on this Iris split?

- [ ] **A.** `[(1, 1, 2, 3), (2, 2, 3, 5), (3, 3, 5, 9), (None, 6, 10, 19)]`
- [ ] **B.** `[(1, 1, 2, 3), (2, 2, 4, 7), (3, 3, 8, 15), (None, 6, 10, 19)]`
- [ ] **C.** `[(1, 1, 2, 3), (2, 2, 3, 5), (3, 3, 5, 9), (None, 3, 5, 9)]`
- [ ] **D.** `[(1, 1, 2, 4), (2, 2, 3, 6), (3, 3, 5, 10), (None, 6, 10, 20)]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `d=1`: 1 split -> `2` leaves, `3` nodes. At `d=2`: Setosa leaf stays at depth 1, only right branch splits -> `3` leaves, `5` nodes. At `d=3`: right branch splits into `4` leaves + `1` Setosa leaf = `5` leaves, `9` nodes. At `d=None`: tree grows to depth `6` with `10` leaves and `19` nodes to reach 100% training purity (`2 × L - 1` holds for every tuple).
- **Option B (Incorrect):** Assumes full complete binary trees (`4` and `8` leaves), ignoring that Setosa becomes a pure leaf at depth 1 and stops splitting.
- **Option C (Incorrect):** At `max_depth=3`, `train_acc = 0.9583 < 1.0`, so `max_depth=None` continues growing deeper (`depth=6`) to achieve `train_acc = 1.0`.
- **Option D (Incorrect):** Node count in a binary tree is always `2L - 1` (odd), never even (`4, 6, 10, 20`).

</details>
