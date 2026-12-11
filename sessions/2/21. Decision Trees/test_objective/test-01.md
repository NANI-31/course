# Decision Trees Objective Test — Set 01

**Focus:** Tree Anatomy, Terminology & Non-Linear Decision Boundaries (Questions 1–10)

---

### 1. Question

A senior data analyst is walking a teammate through a diagram of a newly trained loan-approval decision tree. She points to the very top box that still contains all 10,000 training loan applications before any splitting condition has been applied.

Which term correctly identifies this box in decision tree terminology?

- [ ] **A.** Root node — the starting node holding the entire training dataset prior to any split.
- [ ] **B.** Leaf node — the terminal node where a class label is output.
- [ ] **C.** Intermediate decision node — a mid-tree node that receives an already-split subset of data.
- [ ] **D.** Branch — a labeled edge connecting one split outcome to the next node.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The root node sits at the very top of the tree and holds 100% of the training dataset before the first splitting rule is applied.
- **Option B (Incorrect):** Leaf (terminating) nodes sit at the bottom of the tree and produce final predictions rather than holding the full unsplit training dataset.
- **Option C (Incorrect):** Intermediate (decision) nodes sit below the root and further split subsets that have already passed through at least one prior condition.
- **Option D (Incorrect):** A branch is the connector (arrow/edge) representing the outcome of a test condition (such as `True` or `False`), not a node itself.

</details>

---

### 2. Question

A product manager needs an intuitive real-world analogy to explain to non-technical stakeholders how a decision tree routes a single customer record from input features to a final prediction.

Which real-world system best mirrors how a decision tree makes a prediction?

- [ ] **A.** A live weather radar map displaying continuous rainfall intensity across a region.
- [ ] **B.** An automated IVR customer-support phone menu that asks sequential yes/no or press-1/press-2 questions, routing each caller down a specific branch to a final department.
- [ ] **C.** A stock exchange ticker continuously averaging bid and ask prices every millisecond.
- [ ] **D.** A compass needle smoothly rotating toward magnetic north.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A continuous spatial heatmap does not represent a sequence of discrete conditional routing questions.
- **Option B (Correct):** Each split in a decision tree asks a simple conditional test (e.g., `tenure_months ≤ 8?`) and routes the observation down the left or right branch until it reaches a leaf—just like an IVR menu routing a caller step by step to a final destination.
- **Option C (Incorrect):** Continuous price averaging is not a branching hierarchy of conditional rules.
- **Option D (Incorrect):** Continuous angular alignment has no discrete decision nodes or terminal leaf outcomes.

</details>

---

### 3. Question

A fintech ML engineer plots two numerical applicant features (`debt_to_income` and `credit_utilization`) colored by `"safe"` vs `"risky"` repayment outcomes. The scatter plot shows that `"safe"` applicants cluster inside a central curved pocket surrounded on multiple sides by `"risky"` applicants.

Which modeling choice best matches this non-linear class separation?

- [ ] **A.** Linear regression, because it predicts a continuous line through the pocket.
- [ ] **B.** Standard Logistic Regression on the two raw features, because its sigmoid bends into arbitrary closed loops around pockets.
- [ ] **C.** A Decision Tree Classifier, because it combines multiple simple threshold splits to carve out non-linear rectangular decision regions around the pocket.
- [ ] **D.** A Decision Tree Regressor, because binary `"safe"`/`"risky"` labels are continuous numbers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Linear regression is for continuous numeric targets and produces a straight linear function, not a non-linear classification boundary.
- **Option B (Incorrect):** Logistic regression applies the sigmoid to a linear combination `z = w₁x₁ + w₂x₂ + b`, so its decision boundary (`z = 0`) is always a single straight line in 2D feature space—it cannot wrap around a central pocket without explicit feature engineering.
- **Option C (Correct):** By stacking axis-aligned threshold rules (`debt_to_income ≤ t₁`, `credit_utilization ≥ t₂`, etc.), a `DecisionTreeClassifier` naturally isolates non-linear pockets and curved regions for discrete class labels.
- **Option D (Incorrect):** `"safe"` vs `"risky"` is a discrete categorical target, requiring a classifier rather than a regressor.

</details>

---

### 4. Question

A healthcare analytics team has two separate modeling tasks:
- **Task 1:** Predict whether a patient's biopsy is `"benign"` or `"malignant"`.
- **Task 2:** Predict a patient's exact recovery cost in dollars (ranging from `1,200` to `48,500`).

Which scikit-learn tree estimator pairing is appropriate for Task 1 and Task 2?

- [ ] **A.** Task 1: `DecisionTreeRegressor`; Task 2: `DecisionTreeClassifier`.
- [ ] **B.** Task 1: `DecisionTreeRegressor`; Task 2: `DecisionTreeRegressor`.
- [ ] **C.** Task 1: `DecisionTreeClassifier`; Task 2: `DecisionTreeClassifier`.
- [ ] **D.** Task 1: `DecisionTreeClassifier`; Task 2: `DecisionTreeRegressor`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** This reverses classification and regression.
- **Option B (Incorrect):** Task 1 has discrete class categories (`"benign"` / `"malignant"`), which cannot be modeled properly with a regressor.
- **Option C (Incorrect):** Task 2 predicts a continuous numeric dollar amount, which requires a regressor rather than a classifier.
- **Option D (Correct):** Decision trees support both supervised paradigms: `DecisionTreeClassifier` handles discrete class labels (using impurity metrics like Gini), while `DecisionTreeRegressor` handles continuous numeric targets (using variance/MSE reduction).

</details>

---

### 5. Question

A junior analyst is reviewing a textbook diagram of a trained classification decision tree.

Which three statements accurately describe the structure and conventions of a decision tree diagram?

- [ ] **A.** Conventionally, the tree is drawn upside-down with the root node at the top and the leaf nodes at the bottom.
- [ ] **B.** Leaf nodes are interchangeable with decision nodes because both apply further feature splits to incoming data.
- [ ] **C.** Decision nodes (also called intermediate nodes) test a feature threshold condition and split arriving samples into child branches.
- [ ] **D.** Leaf nodes (also called terminating nodes) perform no further splits and output the final class prediction for any sample landing in them.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Decision tree diagrams universally place the root at the top and grow downward toward the leaves at the bottom.
- **Option B (Incorrect):** Decision nodes apply further splits; leaf nodes stop splitting and output predictions. The two terms are distinct and not interchangeable.
- **Option C (Correct):** Intermediate/decision nodes apply conditional tests (e.g., `tenure_months ≤ 8`) to partition incoming subsets.
- **Option D (Correct):** Leaf nodes terminate a path and assign the predicted class (typically the majority class of the training samples in that leaf).

</details>

---

### 6. Question

A small trained churn decision tree follows these rules:

```rust
Root: tenure_months <= 12
├── True  → Node L: support_tickets <= 2
│           ├── True  → Leaf 1: Predict "Retain"
│           └── False → Leaf 2: Predict "Churn"
└── False → Leaf 3: Predict "Retain"
```

A customer has `tenure_months = 7` and `support_tickets = 4`.

Which path does this customer follow, and what class does the tree predict?

- [ ] **A.** Root (`False`) → Leaf 3 → Predict `"Retain"`
- [ ] **B.** Root (`True`) → Node L (`False`) → Leaf 2 → Predict `"Churn"`
- [ ] **C.** Root (`True`) → Node L (`True`) → Leaf 1 → Predict `"Retain"`
- [ ] **D.** Root (`False`) → Node L (`False`) → Leaf 2 → Predict `"Churn"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `tenure_months = 7` satisfies `7 ≤ 12` (`True`), so the customer goes to the left branch (`Node L`), not to Leaf 3.
- **Option B (Correct):** At the Root, `7 ≤ 12` is `True` → route to `Node L`. At `Node L`, `support_tickets = 4 ≤ 2` is `False` → route to `Leaf 2` → Predict `"Churn"`.
- **Option C (Incorrect):** `support_tickets = 4` is greater than `2`, so `support_tickets ≤ 2` evaluates to `False`, not `True`.
- **Option D (Incorrect):** Going `False` at the Root leads directly to `Leaf 3`, not to `Node L`.

</details>

---

### 7. Question

A teammate asks how a decision tree can model a curved, non-linear boundary if every individual node only tests a single feature threshold like `x₁ ≤ 5.2` or `x₂ ≤ 14.0`.

What is the clearest geometric explanation?

- [ ] **A.** Each node secretly multiplies all features together into a high-degree polynomial curve.
- [ ] **B.** Decision trees rotate the feature axes into polar coordinates before fitting.
- [ ] **C.** By chaining multiple axis-aligned straight cuts in sequence, the tree partitions the feature space into a staircase of rectangular regions that can approximate arbitrarily complex non-linear boundaries.
- [ ] **D.** Decision trees apply a sigmoid activation function to every leaf node to bend the boundary.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Standard CART decision trees do not construct polynomial combinations; every split tests a single raw feature against a threshold.
- **Option B (Incorrect):** Standard decision trees operate directly on the original coordinate axes (axis-aligned splits).
- **Option C (Correct):** Each split cuts the current region parallel to one coordinate axis. Combining many vertical and horizontal cuts builds step-like rectangular regions that closely approximate curved, non-linear class boundaries.
- **Option D (Incorrect):** Sigmoid activations belong to logistic regression and neural networks, not decision tree leaf predictions.

</details>

---

### 8. Question

An engineer builds a `DecisionTreeClassifier` on raw numeric features (`annual_spend` in tens of thousands and `loyalty_years` from 1 to 8). A colleague warns that failing to apply `StandardScaler` will cause `annual_spend` to dominate every tree split, just like in K-Means.

Why is the colleague's warning incorrect for a Decision Tree?

- [ ] **A.** Because decision trees split on rank-ordered threshold conditions (`x ≤ t`) evaluated independently per feature using impurity reduction, so feature unit magnitude does not bias split selection.
- [ ] **B.** Because decision trees automatically drop any column whose maximum exceeds `100`.
- [ ] **C.** Because decision trees only use `loyalty_years` and ignore currency features.
- [ ] **D.** Because decision trees compute Euclidean distance only on the smallest-scale feature.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unlike K-Means (which adds squared coordinate differences across columns), a decision tree evaluates each feature's candidate thresholds based purely on class purity (Gini/Entropy). Scaling a feature monotonically never alters the sample ordering or resulting Gini gain.
- **Option B (Incorrect):** Decision trees use numeric columns of any magnitude without dropping them.
- **Option C (Incorrect):** Currency columns like `annual_spend` are routinely among the most informative splits in a decision tree.
- **Option D (Incorrect):** Decision trees do not compute Euclidean distances at all.

</details>

---

### 9. Question

A data science intern inspects a trained binary classification tree with depth `3`.

Which three statements are always true for any standard CART decision tree?

- [ ] **A.** Every incoming observation follows exactly one unique path from the root node down to a single leaf node.
- [ ] **B.** Every non-leaf node splits its incoming data into two mutually exclusive child subsets (left = condition `True`, right = condition `False`).
- [ ] **C.** Every leaf node must contain the exact same number of training samples.
- [ ] **D.** The total number of samples across all leaf nodes equals the exact number of training samples that entered the root node.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Because child branches at every split are mutually exclusive and exhaustive (`≤ t` vs `> t`), every observation follows one unambiguous path to one leaf.
- **Option B (Correct):** Standard CART decision trees (used in scikit-learn) perform binary splits (`True` vs `False`) at every decision node.
- **Option C (Incorrect):** Leaf sample sizes vary widely depending on where impurity drops fastest; leaves are rarely equal in size.
- **Option D (Correct):** Splits partition training rows without duplicating or discarding them, so summing sample counts across all leaves recovers 100% of the root training set.

</details>

---

### 10. Question

A regulated lending team compares a shallow `DecisionTreeClassifier(max_depth=3)` against a deep neural network when both achieve similar test accuracy.

Why do business auditors often favor the shallow Decision Tree in this scenario?

- [ ] **A.** Because a shallow Decision Tree always achieves `100%` training accuracy.
- [ ] **B.** Because a shallow Decision Tree requires GPU acceleration to run inference.
- [ ] **C.** Because a shallow Decision Tree never requires labeled training data.
- [ ] **D.** Because its entire prediction logic can be exported and audited as a concise, transparent set of human-readable `if / else` rules in original business units.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Limiting `max_depth=3` intentionally prevents memorizing the training set, so training accuracy is typically below `100%` (which helps prevent overfitting).
- **Option B (Incorrect):** Decision trees run extremely fast on standard CPUs with no GPU required.
- **Option C (Incorrect):** Decision trees are supervised algorithms and strictly require labeled training data `(X, y)`.
- **Option D (Correct):** A depth-3 tree has at most `2³ = 8` leaves, allowing auditors and compliance officers to inspect every exact threshold rule (`credit_score ≤ 640`, `debt_ratio > 0.42`) in plain original units.

</details>

---
