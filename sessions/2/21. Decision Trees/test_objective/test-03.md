# Decision Trees Objective Test — Set 03

**Focus:** Weighted Gini Impurity & Information Gain Calculations for Candidate Splits (Questions 21–30)

---

### 21. Question

A candidate split divides a parent node of `200` training samples into two child nodes:
- **Left child:** `N_left = 80` samples, `Gini(left) = 0.25`
- **Right child:** `N_right = 120` samples, `Gini(right) = 0.45`

What is the weighted Gini impurity of this split?

- [ ] **A.** `0.35`
- [ ] **B.** `0.37`
- [ ] **C.** `0.70`
- [ ] **D.** `0.20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.35` is the unweighted average `(0.25 + 0.45) / 2`, which wrongly ignores that the right child holds `60%` of the samples while the left child holds `40%`.
- **Option B (Correct):** `Weighted Gini = (80 / 200) × 0.25 + (120 / 200) × 0.45 = 0.4 × 0.25 + 0.6 × 0.45 = 0.10 + 0.27 = 0.37`.
- **Option C (Incorrect):** `0.70` simply adds the two child Gini values (`0.25 + 0.45`) without weighting them by sample proportions.
- **Option D (Incorrect):** `0.20` is the difference `0.45 − 0.25` between the two child impurities, not the weighted average.

</details>

---

### 22. Question

A payment-risk tree starts at a parent node containing `100` transactions (`50` Approved, `50` Declined), so `Gini(parent) = 0.500`. A candidate split produces:

- **Left child (`N = 60`):** `48` Approved, `12` Declined
- **Right child (`N = 40`):** `2` Approved, `38` Declined

What is the Information Gain (Gini impurity reduction) of this candidate split?

- [ ] **A.** `0.230`
- [ ] **B.** `0.208`
- [ ] **C.** `0.270`
- [ ] **D.** `0.293`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.230` is the weighted child Gini itself, not the Information Gain (`Gini_parent − Weighted Gini`).
- **Option B (Incorrect):** `0.2075 ≈ 0.208` is the unweighted average of the two child impurities `(0.320 + 0.095) / 2`, ignoring the `60 / 40` sample split.
- **Option C (Correct):**
  - Left child: `p = (48/60, 12/60) = (0.8, 0.2)` → `Gini(left) = 1 − (0.64 + 0.04) = 0.320`.
  - Right child: `p = (2/40, 38/40) = (0.05, 0.95)` → `Gini(right) = 1 − (0.0025 + 0.9025) = 0.095`.
  - `Weighted Gini = 0.6 × 0.320 + 0.4 × 0.095 = 0.192 + 0.038 = 0.230`.
  - `Information Gain = 0.500 − 0.230 = 0.270`.
- **Option D (Incorrect):** `0.2925 ≈ 0.293` subtracts the incorrect unweighted average (`0.2075`) from `0.500`.

</details>

---

### 23. Question

A parent node contains `100` balanced samples (`50` Positive, `50` Negative; `Gini = 0.50`). A candidate split peels off just `2` Positive outliers into the left child (`N = 2`, `Gini = 0.00`) and leaves `98` heavily mixed samples in the right child (`48` Positive, `50` Negative; `Gini ≈ 0.4996`).

Why must a decision tree weight each child's Gini impurity by `N_child / N_parent` instead of taking a simple unweighted average `(Gini_left + Gini_right) / 2`?

- [ ] **A.** Without sample-size weighting, peeling off a tiny pure leaf of `2` samples while leaving `98%` of the data mixed would falsely appear to cut impurity in half (`0.25` instead of the true weighted Gini `≈ 0.49`).
- [ ] **B.** Because an unweighted average can produce negative Gini values whenever one child is pure.
- [ ] **C.** Because weighting forces every split to place exactly `50%` of the samples in each child node.
- [ ] **D.** Because scikit-learn cannot average floating-point numbers unless they are multiplied by integers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** An unweighted average gives `(0.00 + 0.4996) / 2 ≈ 0.250`, tricking the algorithm into favoring useless outlier-peeling splits. Weighting by sample share gives `0.02 × 0.00 + 0.98 × 0.4996 ≈ 0.4896`, accurately showing almost zero real gain (`≈ 0.0104`).
- **Option B (Incorrect):** Averaging two non-negative numbers can never yield a negative value.
- **Option C (Incorrect):** Weighting does not force equal `50 / 50` child sizes; unbalanced splits are allowed whenever they genuinely achieve strong overall purity.
- **Option D (Incorrect):** Weighting is a mathematical necessity for fair split scoring, not a floating-point software limitation.

</details>

---

### 24. Question

A subscription-churn tree evaluates a candidate split on a parent node with `500` customers (`300` Retain, `200` Churn), where `Gini(parent) = 1 − (0.6² + 0.4²) = 0.48`.

The split produces:
- **Left child (`N = 300`):** `240` Retain, `60` Churn → `p = (0.8, 0.2)`, `Gini(left) = 0.32`
- **Right child (`N = 200`):** `60` Retain, `140` Churn → `p = (0.3, 0.7)`, `Gini(right) = 0.42`

Which two statements are correct about this candidate split?

- [ ] **A.** The weighted Gini impurity of this split is `0.36`.
- [ ] **B.** The right child is purer than the left child because it holds fewer total customers (`200` vs `300`).
- [ ] **C.** Because the weighted Gini is lower than the parent's Gini (`0.48`), the split has negative Information Gain and must be rejected.
- [ ] **D.** The Information Gain of this split is `0.12`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** `Weighted Gini = (300 / 500) × 0.32 + (200 / 500) × 0.42 = 0.6 × 0.32 + 0.4 × 0.42 = 0.192 + 0.168 = 0.360`.
- **Option B (Incorrect):** Purity is determined by Gini value, not sample count. Since `0.32 < 0.42`, the left child is purer than the right child.
- **Option C (Incorrect):** A lower weighted Gini means impurity decreased, which yields positive Information Gain and indicates a useful split.
- **Option D (Correct):** `Information Gain = Gini(parent) − Weighted Gini = 0.48 − 0.36 = 0.12`.

</details>

---

### 25. Question

A parent node holds `200` customers (`120` Class A, `80` Class B; `Gini = 0.48`). An analyst tests a split on a randomly generated `customer_id` column, producing:
- **Left child (`N = 150`):** `90` Class A, `60` Class B (`Gini = 0.48`)
- **Right child (`N = 50`):** `30` Class A, `20` Class B (`Gini = 0.48`)

What is the Information Gain of this split, and what does it indicate?

- [ ] **A.** Information Gain is `0.48`, indicating a maximally informative split.
- [ ] **B.** Information Gain is `0.24`, because the left child is three times larger than the right child.
- [ ] **C.** Information Gain is `−0.48`, indicating the split increased disorder.
- [ ] **D.** Information Gain is `0.00`, meaning both children retain the exact `60% / 40%` parent class ratio and the split provides zero separation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `0.48` is the parent's Gini impurity; subtracting the weighted child Gini (`0.48`) yields `0.00`, not `0.48`.
- **Option B (Incorrect):** Unequal child sizes do not create Information Gain when both children have identical class proportions (`0.60 / 0.40`).
- **Option C (Incorrect):** Information Gain under Gini impurity can never be negative.
- **Option D (Correct):** `Weighted Gini = 0.75 × 0.48 + 0.25 × 0.48 = 0.48`, so `Information Gain = 0.48 − 0.48 = 0.00`. Splitting on an uninformative feature fails to improve purity.

</details>

---

### 26. Question

A parent node contains `80` samples (`40` Class 0, `40` Class 1; `Gini = 0.50`). A candidate threshold routes all `40` Class 0 samples into the left child and all `40` Class 1 samples into the right child.

What are the weighted Gini impurity and Information Gain of this split?

- [ ] **A.** `Weighted Gini = 0.00`; `Information Gain = 0.50`
- [ ] **B.** `Weighted Gini = 0.50`; `Information Gain = 0.00`
- [ ] **C.** `Weighted Gini = 0.25`; `Information Gain = 0.25`
- [ ] **D.** `Weighted Gini = 0.00`; `Information Gain = 1.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both children are completely pure (`Gini_left = 0.00`, `Gini_right = 0.00`), so `Weighted Gini = 0.5 × 0.00 + 0.5 × 0.00 = 0.00`, and `Information Gain = 0.50 − 0.00 = 0.50` (the maximum possible gain for this parent).
- **Option B (Incorrect):** This swaps the two values; a perfect split drops weighted Gini to `0.00` rather than keeping it at `0.50`.
- **Option C (Incorrect):** Neither child has any remaining impurity, so weighted Gini cannot be `0.25`.
- **Option D (Incorrect):** Information Gain cannot exceed the parent's starting Gini (`0.50`), because weighted child Gini cannot fall below `0.00`.

</details>

---

### 27. Question

Two candidate splits are tested on the same parent node (`N = 100`, `Gini(parent) = 0.48`):

| Candidate Split | Left Child (`N_L`, `Gini_L`) | Right Child (`N_R`, `Gini_R`) |
| :-------------- | :--------------------------- | :---------------------------- |
| Split 1 | `N_L = 50`, `Gini_L = 0.18` | `N_R = 50`, `Gini_R = 0.50` |
| Split 2 | `N_L = 70`, `Gini_L = 0.30` | `N_R = 30`, `Gini_R = 0.30` |

Which split will the decision tree choose, and why?

- [ ] **A.** Split 1, because its left child achieves a lower individual Gini (`0.18`) than either child of Split 2.
- [ ] **B.** Split 1, because its `50 / 50` sample balance is more symmetric than Split 2's `70 / 30` split.
- [ ] **C.** Split 2, because its weighted Gini (`0.30`) is lower than Split 1's weighted Gini (`0.34`), yielding higher Information Gain (`0.18` vs `0.14`).
- [ ] **D.** Neither split can be chosen because Split 2 has equal Gini values on both sides.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Selecting based only on the single purest child ignores the severely impure right child (`0.50`) in Split 1.
- **Option B (Incorrect):** CART minimizes weighted child impurity, not sample-count symmetry.
- **Option C (Correct):**
  - Split 1: `Weighted Gini = 0.5 × 0.18 + 0.5 × 0.50 = 0.09 + 0.25 = 0.34` → `Gain = 0.48 − 0.34 = 0.14`.
  - Split 2: `Weighted Gini = 0.7 × 0.30 + 0.3 × 0.30 = 0.21 + 0.09 = 0.30` → `Gain = 0.48 − 0.30 = 0.18`.
  - Split 2 wins cleanly with a lower weighted Gini and higher Information Gain.
- **Option D (Incorrect):** Equal child Ginis (`0.30` and `0.30`) are completely valid—for instance, `82% / 18%` in one child and `18% / 82%` in the other—and still achieve a substantial drop from `0.48`.

</details>

---

### 28. Question

A machine learning engineer is writing unit tests to verify a custom CART Gini-splitting implementation from scratch.

Which two mathematical properties must hold for every valid binary split of a parent node under Gini impurity?

- [ ] **A.** A bad split can produce a weighted child Gini strictly greater than the parent's Gini (negative Information Gain).
- [ ] **B.** The weighted child Gini is always less than or equal to the parent's Gini (`Weighted Gini ≤ Gini_parent`), so Information Gain is always `≥ 0`.
- [ ] **C.** For a fixed parent node, minimizing `Weighted Gini` across candidate splits always chooses the exact same split as maximizing `Information Gain`.
- [ ] **D.** Both child nodes must individually have a strictly lower Gini impurity than the parent node for Information Gain to be positive.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** Because Gini impurity is a concave function of class probabilities, Jensen's inequality guarantees that `Weighted Gini ≤ Gini_parent` for every possible partition; negative Information Gain is mathematically impossible.
- **Option B (Correct):** At worst (identical class proportions in both children), `Weighted Gini = Gini_parent` and `Gain = 0`; any shift in class ratios strictly lowers the weighted Gini.
- **Option C (Correct):** Since `Information Gain = Gini_parent − Weighted Gini` and `Gini_parent` is a fixed constant for every candidate split at that node, minimizing `Weighted Gini` is algebraically identical to maximizing `Information Gain`.
- **Option D (Incorrect):** One child can be more impure than the parent while the other child becomes much purer, still yielding a lower weighted average and positive Information Gain.

</details>

---

### 29. Question

A medical screening node contains `100` patients (`70` Healthy, `30` Sick), giving `Gini(parent) = 1 − (0.7² + 0.3²) = 0.42`. A candidate biomarker split produces:

- **Left child (`N = 40`):** `40` Healthy, `0` Sick (`Gini = 0.00`)
- **Right child (`N = 60`):** `30` Healthy, `30` Sick (`Gini = 0.50`)

A junior analyst worries that the split should be discarded because the right child's Gini (`0.50`) is worse than the parent's Gini (`0.42`).

How should you evaluate this split?

- [ ] **A.** Discard it — any split that creates a child with Gini higher than the parent reduces overall model purity.
- [ ] **B.** Keep it as a strong candidate — its weighted Gini is `0.30` (below `0.42`), producing a positive Information Gain of `0.12` because `40%` of the patients are cleanly isolated as Healthy.
- [ ] **C.** Discard it — its weighted Gini is `0.25`, which exceeds the `0.12` threshold.
- [ ] **D.** Keep it only because the left child is smaller than the right child.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Individual child Gini values can exceed the parent's Gini while overall weighted impurity drops substantially.
- **Option B (Correct):** `Weighted Gini = (40 / 100) × 0.00 + (60 / 100) × 0.50 = 0.00 + 0.30 = 0.30`. The Information Gain is `0.42 − 0.30 = 0.12`. Isolating a large pure leaf (`40` Healthy) while concentrating the uncertain cases in the right branch for further splitting is a hallmark of effective tree splits.
- **Option C (Incorrect):** `0.25` is the unweighted average `(0.00 + 0.50) / 2`, not the weighted Gini (`0.30`), and there is no `0.12` maximum threshold rule.
- **Option D (Incorrect):** Child size ordering has nothing to do with split validity; the positive Information Gain (`0.12`) justifies the split.

</details>

---

### 30. Question

A three-class (`K = 3`) quality-inspection node contains `60` manufactured parts: `20` `"Pass"`, `20` `"Rework"`, and `20` `"Scrap"`. A candidate sensor split routes:

- **Left child (`N = 20`):** `20` `"Pass"`, `0` `"Rework"`, `0` `"Scrap"`
- **Right child (`N = 40`):** `0` `"Pass"`, `20` `"Rework"`, `20` `"Scrap"`

Which three statements are mathematically accurate for this multi-class split?

- [ ] **A.** The parent node's Gini impurity is `2/3 ≈ 0.667`.
- [ ] **B.** The weighted Gini of the split is `0.250`, equal to the simple average of `0.000` and `0.500`.
- [ ] **C.** The weighted Gini of the split is `1/3 ≈ 0.333`, cutting the parent's impurity exactly in half.
- [ ] **D.** The Information Gain of the split is `1/3 ≈ 0.333`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** With `20 / 60 = 1/3` in each of the 3 classes, `Gini(parent) = 1 − 3 × (1/3)² = 1 − 1/3 = 2/3 ≈ 0.667`.
- **Option B (Incorrect):** `0.250` is the unweighted average `(0.000 + 0.500) / 2`, which ignores that the right child contains twice as many samples (`40`) as the left child (`20`).
- **Option C (Correct):** `Gini(left) = 0.000` and `Gini(right) = 1 − (0.5² + 0.5²) = 0.500`. Weighting by sample sizes gives `Weighted Gini = (20 / 60) × 0.000 + (40 / 60) × 0.500 = (2/3) × 0.500 = 1/3 ≈ 0.333`.
- **Option D (Correct):** `Information Gain = 2/3 − 1/3 = 1/3 ≈ 0.333`.

</details>

---
