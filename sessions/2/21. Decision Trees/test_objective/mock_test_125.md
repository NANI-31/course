# Decision Trees — Comprehensive Mock Test (125 Questions)

### 1. Question

```rust
Session Transition:
Module 2: Logistic Regression  ──►  Module 2: Decision Trees
```

How does a Decision Tree fundamentally differ from Logistic Regression when separating two classes?

- [ ] **A.** Logistic Regression uses a sequence of threshold-based if/else rules, whereas a Decision Tree fits one smooth sigmoid hyperplane.
- [ ] **B.** Logistic Regression passes a linear combination of features through a sigmoid function to draw a linear boundary, whereas a Decision Tree applies a hierarchy of yes/no threshold questions.
- [ ] **C.** Both models require features to be scaled to mean 0 and variance 1 before computing any class boundary.
- [ ] **D.** Decision Trees can only separate datasets that are strictly linearly separable, whereas Logistic Regression handles curved boundaries.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the two models; Logistic Regression uses a single sigmoid hyperplane, while a Decision Tree uses threshold-based if/else questions.
- **Option B (Correct):** Logistic Regression computes `sigmoid(B₀ + B₁X₁ + ... + BₘXₘ)` producing a straight linear boundary, while a Decision Tree asks sequential yes/no questions (`feature <= threshold`) to partition data.
- **Option C (Incorrect):** Decision Trees are invariant to monotonic feature scaling because splits only compare feature values against thresholds.
- **Option D (Incorrect):** The opposite is true: Decision Trees capture non-linear boundaries using multiple axis-aligned splits, whereas standard Logistic Regression produces a linear boundary.

</details>

---

### 2. Question

```rust
Loan Officer Rule:
"Is credit score > 665? -> Yes -> Is income > ₹52,628? -> Yes -> Approve"
```

Which statements accurately describe why Decision Trees do NOT require feature scaling such as standardization or normalization?

- [ ] **A.** Multiplying every value in a column by 1,000 shifts the split threshold proportionally without changing which samples go left or right.
- [ ] **B.** Decision Trees only test whether a feature's value is above or below a split threshold, rather than computing weighted linear sums of feature magnitudes.
- [ ] **C.** Scikit-learn's `DecisionTreeClassifier` automatically applies `StandardScaler` inside `.fit()` before computing Gini impurity.
- [ ] **D.** Feature scaling would cause Gini impurity to exceed its theoretical maximum of 0.5 in binary classification.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Scaling a column by a positive constant leaves the relative ordering of values identical, so every sample still routes to the exact same child branch.
- **Option B (Correct):** Unlike linear or distance-based models, a Decision Tree makes axis-aligned threshold comparisons (`x <= t`) rather than summing scaled coefficients.
- **Option C (Incorrect):** `DecisionTreeClassifier` does not run `StandardScaler` internally; it operates directly on the raw feature thresholds.
- **Option D (Incorrect):** Gini impurity depends only on class proportions (`pᵢ`), not on feature magnitudes or scaling.

</details>

---

### 3. Question

```rust
           [ Root Node ]
           /           \
   [Decision Node]   [Decision Node]
     /        \         /        \
 [Leaf]     [Leaf]   [Leaf]     [Leaf]
```

Which statements correctly describe the standard structural components of a trained Decision Tree?

- [ ] **A.** The root node holds the entire training dataset before any split has been applied.
- [ ] **B.** Decision (intermediate) nodes apply further splitting conditions to the subset of samples that reaches them.
- [ ] **C.** Leaf (terminating) nodes sit at the bottom of the upside-down tree and output the final class prediction.
- [ ] **D.** A leaf node must always have a Gini impurity equal to 0 before the tree stops growing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The root sits at the top of the inverted tree and initially contains 100% of the training samples.
- **Option B (Correct):** Intermediate decision nodes evaluate a feature-threshold condition to further partition incoming samples.
- **Option C (Correct):** Terminating leaf nodes sit at the bottom and assign the predicted class (majority class) for samples arriving there.
- **Option D (Incorrect):** When hyperparameters like `max_depth` or `min_samples_split` stop tree growth early, leaf nodes can still contain mixed classes (Gini > 0).

</details>

---

### 4. Question

```rust
Formula: Gini = 1 - ∑ pᵢ²   (for i = 1 to n classes)
```

In a binary classification task, what do Gini impurity values of `0` and `0.5` represent respectively?

- [ ] **A.** `0` means 50/50 class split; `0.5` means every sample belongs to the same class.
- [ ] **B.** `0` means the node is perfectly pure (one class only); `0.5` means the node is maximally impure (50/50 split).
- [ ] **C.** `0` means the model has 0% training accuracy; `0.5` means 50% training accuracy.
- [ ] **D.** `0` means all features have equal importance; `0.5` means one feature dominates all splits.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the meanings of 0 and 0.5.
- **Option B (Correct):** If one class has proportion 1.0 and the other 0.0, `1 - (1² + 0²) = 0` (perfectly pure). If classes are 0.5 and 0.5, `1 - (0.5² + 0.5²) = 0.5` (maximally impure for 2 classes).
- **Option C (Incorrect):** Gini impurity measures class mixing inside a node, not directly the overall training accuracy.
- **Option D (Incorrect):** Feature importance is derived from impurity reductions across splits, not from a single node's Gini value.

</details>

---

### 5. Question

```rust
Real-World Analogies for Decision Trees:
1. IVR phone menu ("Press 1 for Support, Press 2 for Billing")
2. Doctor asking sequential symptom questions
3. Voting eligibility ("age <= 18 -> No, age > 18 -> Yes")
```

Why is a simple voting eligibility check ("if age <= 18, not eligible; if age > 18, eligible") analogous to a one-level Decision Tree?

- [ ] **A.** It computes a continuous probability score between 0 and 1 via a logistic curve.
- [ ] **B.** It applies a single binary threshold condition on one variable to route cases into two mutually exclusive outcomes.
- [ ] **C.** It averages predictions across hundreds of independent decision trees.
- [ ] **D.** It requires polynomial feature engineering to distinguish ages below and above 18.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A hard threshold rule makes a discrete yes/no split rather than fitting a sigmoid curve.
- **Option B (Correct):** One condition (`age <= 18`) producing two outcomes (not eligible vs eligible) is literally a depth-1 decision stump.
- **Option C (Incorrect):** Averaging many trees describes an ensemble like a Random Forest, not a single one-level tree.
- **Option D (Incorrect):** Threshold comparisons work directly on raw numeric values without polynomial transformations.

</details>

---

### 6. Question

```rust
Two candidate child nodes after a split:
Left child:  303 samples (Gini = 0.162)
Right child: 152 samples (Gini = 0.088)
```

Why does a Decision Tree compute Weighted Gini Impurity instead of taking a simple unweighted average `(0.162 + 0.088) / 2`?

- [ ] **A.** Because child nodes almost always contain unequal numbers of samples, so larger nodes must carry proportionally more weight.
- [ ] **B.** Because an unweighted average would always equal the parent node's Gini impurity.
- [ ] **C.** Because Weighted Gini ignores the purity of smaller child nodes completely.
- [ ] **D.** Because Scikit-learn forbids splits that produce different sample counts in left and right branches.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just as a cricket batter's strike rate over 10 balls cannot be equated blindly to 1 ball, a child node with 303 samples affects overall impurity much more than one with 152 samples (`(n_L/N)·G_L + (n_R/N)·G_R`).
- **Option B (Incorrect):** An unweighted average does not generally equal the parent's Gini; it simply distorts the true post-split impurity by treating unequal group sizes equally.
- **Option C (Incorrect):** Weighted Gini still includes the smaller node scaled by `n_R / N`; it does not ignore it.
- **Option D (Incorrect):** Unequal left and right sample counts are completely normal and expected in Decision Trees.

</details>

---

### 7. Question

```rust
Parent Node Gini = 0.470
Split Candidate A -> Weighted Gini = 0.400
Split Candidate B -> Weighted Gini = 0.137
Split Candidate C -> Weighted Gini = 0.310
```

Which statements about Information Gain (Gini Gain) and split selection are true?

- [ ] **A.** Information Gain is defined as `Gini(parent) - Weighted Gini(children)`.
- [ ] **B.** Among the three candidates shown, Split Candidate B produces the highest Information Gain (`0.333`).
- [ ] **C.** The Decision Tree selects the candidate split with the lowest Weighted Gini, which is equivalent to maximizing Information Gain.
- [ ] **D.** Split Candidate A is preferred because its Weighted Gini is closest to the parent node's Gini.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Impurity reduction (Information Gain / Gini Gain) equals `Gini(parent) - Weighted Gini(children)`.
- **Option B (Correct):** `0.470 - 0.137 = 0.333`, which is larger than Candidate A (`0.070`) and Candidate C (`0.160`).
- **Option C (Correct):** Because `Gini(parent)` is fixed for a given node, minimizing `Weighted Gini(children)` is mathematically identical to maximizing Information Gain.
- **Option D (Incorrect):** Being close to the parent Gini means the split barely improved purity, making it the worst choice among the three.

</details>

---

### 8. Question

```rust
Dataset: 30 numeric features (Breast Cancer dataset)
Algorithm step at a single node: evaluate candidate splits.
```

What two core questions does a Decision Tree answer simultaneously at every non-leaf node?

- [ ] **A.** Which input feature should this node split on, and what threshold value should it use?
- [ ] **B.** Which learning rate should gradient descent use, and how many epochs should it run?
- [ ] **C.** Which polynomial degree should expand the features, and what L2 alpha penalty should apply?
- [ ] **D.** Which samples should be dropped as outliers, and how should missing labels be imputed?

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At every node, the tree searches across all available features and candidate thresholds to pick the `(feature, threshold)` pair yielding the lowest weighted impurity.
- **Option B (Incorrect):** Decision Trees are not trained via gradient descent with learning rates and epochs.
- **Option C (Incorrect):** Polynomial degrees and L2 regularization (`alpha`) belong to linear/ridge regression, not tree splitting.
- **Option D (Incorrect):** Splitting does not drop outliers or impute target labels.

</details>

---

### 9. Question

```rust
Common Trap Check:
"My Decision Tree's root node has Gini = 0.12, so my finished classifier is guaranteed to generalize well on unseen test data!"
```

Why is the statement in the box above a misconception?

- [ ] **A.** Gini impurity is a local, per-split measure of class mixing in the training data and says nothing by itself about generalization to unseen test data.
- [ ] **B.** A low root Gini always implies `max_depth=None` was used during training.
- [ ] **C.** Generalization must be evaluated using held-out test performance (such as test accuracy), because deeper splits can still overfit even when the root node starts relatively imbalanced.
- [ ] **D.** Root Gini should be 0.5 for good generalization; any value below 0.5 causes underfitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Gini impurity only guides which split question to ask locally on training samples; it does not measure test-set generalization.
- **Option B (Incorrect):** Root node Gini depends solely on the class distribution of the full training set, before any depth limit takes effect.
- **Option C (Correct):** Checking held-out test metrics is necessary because a low root Gini (e.g., from class imbalance) neither proves predictive skill nor prevents downstream overfitting.
- **Option D (Incorrect):** A root Gini below 0.5 simply reflects an imbalanced class distribution, not underfitting.

</details>

---

### 10. Question

```rust
Depth Sweep on Loan Approval Dataset:
depth=1:    train_acc=0.6375  test_acc=0.6667
depth=3:    train_acc=0.7292  test_acc=0.6333
depth=5:    train_acc=0.8083  test_acc=0.5667
depth=None: train_acc=1.0000  test_acc=0.6333
```

Which conclusions are supported by the training vs. test accuracy pattern above?

- [ ] **A.** At `depth=None`, the tree achieves 100% training accuracy by memorizing the training set, yet test accuracy does not beat `depth=3`.
- [ ] **B.** Moving from `depth=3` to `depth=5` demonstrates classic overfitting: training accuracy rises from `0.7292` to `0.8083` while test accuracy drops from `0.6333` to `0.5667`.
- [ ] **C.** `depth=None` is strictly the best model because it has the highest training accuracy (`1.0000`).
- [ ] **D.** At `depth=1`, the tree is restricted to a single split and exhibits low training capacity (underfitting).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Unlimited depth lets the tree memorize training examples (`train_acc=1.0000`) without improving generalization (`test_acc=0.6333`).
- **Option B (Correct):** Diverging train (increasing) and test (decreasing) accuracy is the textbook signature of overfitting.
- **Option C (Incorrect):** Choosing a model solely by training accuracy is a common trap that selects an overfit tree.
- **Option D (Correct):** `depth=1` allows only one question, leaving the tree too shallow (`train_acc=0.6375`).

</details>

---

### 11. Question

```rust
Criterion Comparison in Decision Trees:
- Linear Regression / Logistic Regression: MSE or Log-loss
- DecisionTreeClassifier: criterion="gini" (default) or criterion="entropy"
```

Why is Mean Squared Error (MSE) used in Linear Regression NOT used as the split criterion in `DecisionTreeClassifier`?

- [ ] **A.** MSE is designed for continuous numeric target residuals rather than discrete class proportions in classification nodes.
- [ ] **B.** Classification trees need an impurity metric (such as Gini or Entropy) that measures how mixed discrete class labels are within each node.
- [ ] **C.** MSE cannot be computed on arrays with fewer than 100 samples.
- [ ] **D.** `DecisionTreeClassifier` uses Gini impurity by default, or Information Gain based on Entropy when `criterion="entropy"` is specified.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Standard MSE evaluates squared numeric distance between continuous targets and predictions, which does not capture multi-class categorical purity cleanly.
- **Option B (Correct):** Gini impurity and Entropy directly evaluate class probability mixtures (`pᵢ`) inside a classification node.
- **Option C (Incorrect):** MSE can be computed on any non-empty numeric array, even with 2 samples (as in `DecisionTreeRegressor`).
- **Option D (Correct):** Both `criterion="gini"` (default) and `criterion="entropy"` are supported in `DecisionTreeClassifier`.

</details>

---

### 12. Question

```rust
DecisionTreeClassifier Hyperparameters:
- max_depth
- min_samples_split
```

How does `min_samples_split` regularize a Decision Tree?

- [ ] **A.** It caps the total number of features the dataset can contain before training.
- [ ] **B.** It specifies the minimum number of samples an internal node must contain to be considered for further splitting, preventing tiny, unreliable groups from being split.
- [ ] **C.** It forces every leaf node in the trained tree to have Gini impurity equal to 0.
- [ ] **D.** It sets the proportion of samples placed in the test set during `train_test_split`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `min_samples_split` does not restrict dataset column counts.
- **Option B (Correct):** If a node has fewer samples than `min_samples_split`, the algorithm refuses to split it further and turns it into a leaf, curbing overfitting on small noisy subsets.
- **Option C (Incorrect):** Stopping splits early leaves nodes impure (`Gini > 0`), rather than forcing `Gini = 0`.
- **Option D (Incorrect):** Train/test split proportions are controlled by `test_size` in `train_test_split`.

</details>

---

### 13. Question

```python
for name, imp in zip(feature_cols, tree.feature_importances_):
    print(f"{name}: {imp:.4f}")
```
```rust
age: 0.1484
income: 0.3780
credit_score: 0.4486
loan_amount: 0.0250
Sum: 0.9999999999999999
```

What does `tree.feature_importances_` measure in a trained Scikit-learn Decision Tree?

- [ ] **A.** Each feature's normalized share of the total impurity reduction contributed across all splits in the tree.
- [ ] **B.** The linear regression slope coefficient `Bᵢ` assigned to each feature.
- [ ] **C.** The correlation coefficient between each feature and the target variable `y`.
- [ ] **D.** The exact number of times each feature appears in the test set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `feature_importances_` aggregates the weighted impurity decreases for every node that splits on a feature, normalized so all importances sum to 1.0 (within floating-point precision).
- **Option B (Incorrect):** Decision Trees do not learn linear slope coefficients `Bᵢ`.
- **Option C (Incorrect):** Feature importance reflects tree split impurity reduction, not Pearson correlation.
- **Option D (Incorrect):** Test-set sample counts do not determine `feature_importances_`.

</details>

---

### 14. Question

```rust
Root-to-Leaf Path Output:
Node 0: credit_score = 734.0 > 665.50
Node 8: income = 100414.0 > 52628.00
Node 12: loan_amount = 64425.0 <= 130353.50
Leaf node 13: predict class 1
```

Why are Decision Trees particularly valuable in regulated domains like loan approvals and medical decision support?

- [ ] **A.** Every individual prediction can be explained to a non-technical stakeholder as an auditable chain of plain-language comparisons.
- [ ] **B.** Even an unpruned tree can serve as a decision-support aid that highlights a likely diagnosis alongside a doctor's clinical judgment.
- [ ] **C.** Decision Trees never make false positive or false negative errors on unseen patients.
- [ ] **D.** `feature_importances_` provides a single ranked view of which features drive decisions overall across the tree.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Tracing the root-to-leaf path yields human-readable if/else reasons (e.g., credit score > 665.5 and income > 52,628).
- **Option B (Correct):** As noted in the Breast Cancer lesson, a tree classifier acts as decision-support for clinicians rather than replacing human judgment.
- **Option C (Incorrect):** No ML model is error-free on unseen data; for example, the unpruned Breast Cancer tree achieved ~90.35% test accuracy.
- **Option D (Correct):** `feature_importances_` summarizes overall feature contributions across all tree splits.

</details>

---

### 15. Question

```rust
Course Curriculum Roadmap:
Session 10.1: Logistic Regression
Session 11.1: Decision Trees
Upcoming Module: Random Forests & Ensemble Methods
```

Why does learning single Decision Trees directly set up Random Forests and Ensemble Methods in the next session?

- [ ] **A.** Random Forests combine many Decision Trees together to produce stronger, less overfit predictions than a single deep tree.
- [ ] **B.** Random Forests convert Decision Trees back into single-layer linear perceptrons.
- [ ] **C.** A single Decision Tree tends to overfit when grown deep, and averaging multiple trees helps stabilize predictions.
- [ ] **D.** Random Forests use `plot_tree` to merge all trees into a single depth-1 stump.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** As highlighted in the Pre-Read Mental Map, Random Forests combine many Decision Trees to build stronger, less overfit models.
- **Option B (Incorrect):** Random Forests are ensembles of trees, not linear perceptrons.
- **Option C (Correct):** Single deep trees memorize noise easily (overfitting), whereas ensembles aggregate diverse trees to reduce variance and improve generalization.
- **Option D (Incorrect):** `plot_tree` visualizes an individual tree; Random Forests do not collapse into a single depth-1 stump.

</details>

---

### 16. Question

```rust
Data points in 2D space (X₁, X₂):
"Safe" customers occupy a curved/non-linear region surrounded by "Risky" customers.
```

How does a Decision Tree approximate a curved or non-linear boundary between two classes?

- [ ] **A.** By fitting a quadratic kernel directly inside the sigmoid function.
- [ ] **B.** By chaining together many straight, axis-aligned binary splits (staircase/rectangular partitions) across `X₁` and `X₂`.
- [ ] **C.** By dropping one of the two features so the boundary becomes one-dimensional.
- [ ] **D.** By applying gradient descent to curve the root threshold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decision Trees do not use kernels or sigmoid functions.
- **Option B (Correct):** Each split is a straight axis-aligned cut (`X₁ <= t₁` or `X₂ <= t₂`); combining many such splits forms rectangular regions that approximate curved, non-linear boundaries.
- **Option C (Incorrect):** Dropping features reduces flexibility rather than modeling curved 2D boundaries.
- **Option D (Incorrect):** Thresholds are selected by searching candidate values for minimum impurity, not via gradient descent.

</details>

---

### 17. Question

```python
import numpy as np

def gini(y):
    p = np.bincount(y) / len(y)
    return 1 - np.sum(p ** 2)
```

What does `gini(np.array([1, 1, 1, 1, 1]))` evaluate to, and why?

- [ ] **A.** `0.5`, because there are 5 samples of class 1.
- [ ] **B.** `0.0`, because `p = [0.0, 1.0]` and `1 - (0² + 1²) = 0.0` (completely pure node).
- [ ] **C.** `1.0`, because all 5 samples belong to class 1.
- [ ] **D.** `0.2`, because `1 / 5 = 0.2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.5` occurs only for a balanced 50/50 binary split, not a single-class node.
- **Option B (Correct):** `np.bincount([1, 1, 1, 1, 1])` returns `[0, 5]`; dividing by 5 gives `p = [0.0, 1.0]`, so `1 - (0² + 1²) = 0.0`.
- **Option C (Incorrect):** Gini impurity is `1 - ∑ pᵢ²`, which equals 0 when one class has probability 1.
- **Option D (Incorrect):** Impurity depends on class proportions, not `1 / N`.

</details>

---

### 18. Question

```rust
Node A: 10 samples (10 Passed, 0 Failed)
Node B: 10 samples (8 Passed, 2 Failed)
Node C: 10 samples (5 Passed, 5 Failed)
```

Which statements correctly compare the Gini impurities of Nodes A, B, and C?

- [ ] **A.** Node A has Gini = `0.00` (lowest impurity, completely pure).
- [ ] **B.** Node B has Gini = `0.32` (`1 - (0.8² + 0.2²)`), which is less impure than Node C.
- [ ] **C.** Node C has Gini = `0.50` (maximally impure for two classes).
- [ ] **D.** Node B has a higher Gini impurity than Node C because one class is dominant.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - (1² + 0²) = 0`.
- **Option B (Correct):** `1 - (0.64 + 0.04) = 1 - 0.68 = 0.32`, which is lower than `0.50`.
- **Option C (Correct):** `1 - (0.5² + 0.5²) = 1 - 0.5 = 0.50`.
- **Option D (Incorrect):** As one class becomes dominant, Gini impurity *decreases* toward 0 rather than increasing.

</details>

---

### 19. Question

```rust
Scenario:
Feature `loan_amount` has the lowest feature importance (0.0250) in a depth-3 Decision Tree.
```

If a feature has a small non-zero importance such as `0.0250`, why should you NOT automatically drop it without checking?

- [ ] **A.** A feature with low overall importance may still provide a critical split on a specific subgroup near the bottom of the tree (e.g., deciding borderline cases).
- [ ] **B.** Removing a low-importance feature could lower test accuracy or alter the decision path for certain applicants.
- [ ] **C.** Removing any feature from `X` causes `DecisionTreeClassifier` to throw a `ZeroDivisionError`.
- [ ] **D.** Importances depend on the chosen `max_depth` and training split, so a feature with `0.0250` at `max_depth=3` might contribute differently at another depth or on slightly different data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** In the Pre-Read example, `loan_amount` (importance `0.0250`) still served as the final Node 12 split (`<= 130353.50`) that decided the applicant's approval!
- **Option B (Correct):** Dropping features without validating on a held-out test set can hurt predictive accuracy on edge-case subgroups.
- **Option C (Incorrect):** Removing a column simply reduces `X.shape[1]`; it does not cause a `ZeroDivisionError`.
- **Option D (Correct):** Impurity-based importances are tied to the specific tree structure (`max_depth`, splits chosen on `X_train`), not an immutable property of the feature.

</details>

---

### 20. Question

```rust
Candidate Splits at a Single Node (Age variable):
Age values: 20, 22, 24, 26, 28, 30, 32
```

How does a Decision Tree algorithm choose the splitting threshold on a continuous variable like `Age`?

- [ ] **A.** It picks the mean of `Age` (`26`) without checking class labels.
- [ ] **B.** It tests candidate split thresholds between sorted values, computes the weighted Gini for each resulting left/right partition, and keeps the threshold with the lowest weighted Gini.
- [ ] **C.** It always chooses the minimum value (`20`) as the root threshold and increments by 2 at each deeper level.
- [ ] **D.** It fits a linear regression line on `Age` and sets the threshold where `ŷ = 0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Splits are chosen using target class purity, not unconditionally at the feature mean.
- **Option B (Correct):** The algorithm evaluates candidate thresholds, computes each split's weighted Gini (or entropy), and selects the threshold minimizing weighted impurity (maximizing information gain).
- **Option C (Incorrect):** Thresholds are data-driven based on impurity reduction, not fixed increments.
- **Option D (Incorrect):** Decision Trees do not fit linear regressions to choose split points.

</details>

---

### 21. Question

```rust
Breast Cancer Dataset ("Suitcase" Analogy):
- data   -> 30 numeric input features per patient (radius, area, concavity, etc.)
- target -> pathologist's historical diagnosis (benign or malignant)
```

Which statements accurately reflect how the Breast Cancer dataset is framed for Decision Tree classification?

- [ ] **A.** Because the target labels are discrete categories (`benign` or `malignant`), `DecisionTreeClassifier` is used rather than `DecisionTreeRegressor`.
- [ ] **B.** The tree learns supervised rules directly from historical human-labeled diagnoses (`y`).
- [ ] **C.** Every feature in `data` must be categorical before `DecisionTreeClassifier` can split on it.
- [ ] **D.** At prediction time, a new patient's 30 measurements travel from the root node down through threshold conditions until reaching a leaf node.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Binary categorical labels require a classifier (`DecisionTreeClassifier`), not a regressor.
- **Option B (Correct):** Supervised learning learns patterns from human-labeled ground truth (`target`).
- **Option C (Incorrect):** All 30 breast cancer features are continuous numeric measurements, which `DecisionTreeClassifier` handles natively via `<= threshold` splits.
- **Option D (Correct):** Inference routes the sample through a chain of comparisons from root to leaf, outputting the leaf's class.

</details>

---

### 22. Question

```rust
Tree Tuning Scenarios:
1. train_acc = 0.99, test_acc = 0.62
2. train_acc = 0.58, test_acc = 0.56
```

Which parameter adjustments correctly match Scenario 1 and Scenario 2?

- [ ] **A.** Scenario 1 (overfitting): lower `max_depth` or raise `min_samples_split`; Scenario 2 (underfitting): raise `max_depth`.
- [ ] **B.** Scenario 1 (underfitting): raise `max_depth`; Scenario 2 (overfitting): lower `max_depth`.
- [ ] **C.** Both scenarios require setting `max_depth=None` to maximize training accuracy.
- [ ] **D.** Scenario 1 requires `StandardScaler`; Scenario 2 requires `MinMaxScaler`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** High train / low test accuracy indicates overfitting (simplify the tree by lowering `max_depth` or raising `min_samples_split`). Low train and low test accuracy indicates underfitting (allow a deeper tree by raising `max_depth`).
- **Option B (Incorrect):** This swaps overfitting and underfitting.
- **Option C (Incorrect):** `max_depth=None` worsens Scenario 1's overfitting.
- **Option D (Incorrect):** Feature scaling has no effect on Decision Tree splits.

</details>

---

### 23. Question

```rust
Tree Growth Property:
Root split uses "worst concave points <= 0.1465"
Child split uses "worst perimeter <= ..."
Can a feature be used again deeper in the tree?
```

Which statements about feature reuse and greedy splitting in Decision Trees are true?

- [ ] **A.** A Decision Tree can split on the same feature multiple times at different thresholds along a root-to-leaf path or across different branches.
- [ ] **B.** Decision Tree construction is greedy because it picks the best local split at the current node without guaranteeing a globally optimal tree across all future levels.
- [ ] **C.** Once a feature is used at the root node, Scikit-learn removes that column from all child nodes.
- [ ] **D.** Different branches of the same tree can split on completely different features at the same depth.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Continuous features (like `petal length` in Iris or `worst concave points` in Breast Cancer) can be split again at tighter thresholds deeper in the tree.
- **Option B (Correct):** Standard CART trees make locally optimal greedy splits at each node rather than exhaustively searching all possible multi-level trees.
- **Option C (Incorrect):** Features remain available to all child nodes unless the feature is constant inside a node's subset.
- **Option D (Correct):** Each child node conducts its own independent competition across all features, so left and right branches frequently choose different splitting features.

</details>

---

### 24. Question

```python
from sklearn.tree import DecisionTreeClassifier

tree_gini = DecisionTreeClassifier(criterion="gini", random_state=42)
tree_ent  = DecisionTreeClassifier(criterion="entropy", random_state=42)
```

What changes when switching `criterion` from `"gini"` to `"entropy"` in `DecisionTreeClassifier`?

- [ ] **A.** The tree switches from classification to continuous regression.
- [ ] **B.** Splits are evaluated using Information Gain based on Shannon Entropy (`- ∑ pᵢ · log₂(pᵢ)`) instead of Gini impurity (`1 - ∑ pᵢ²`).
- [ ] **C.** A pure node still has impurity equal to `0` under both criteria.
- [ ] **D.** The model now requires `StandardScaler` on numeric features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** Both `"gini"` and `"entropy"` are classification criteria inside `DecisionTreeClassifier`.
- **Option B (Correct):** `criterion="entropy"` evaluates node impurity via Shannon Entropy and maximizes Information Gain.
- **Option C (Correct):** When one class has `p = 1.0`, both Gini (`1 - 1² = 0`) and Entropy (`-1·log₂(1) = 0`) evaluate to `0`.
- **Option D (Incorrect):** Neither Gini nor Entropy depends on feature scaling.

</details>

---

### 25. Question

```rust
3-Class Iris Node:
Setosa = 10, Versicolor = 10, Virginica = 10 (Total = 30)
```

Why is the Gini impurity of a balanced 3-class node equal to `0.6667` rather than `0.50`?

- [ ] **A.** Because for `K` equally represented classes, `pᵢ = 1/K`, so maximum Gini impurity is `1 - K · (1/K)² = 1 - 1/K`; for `K = 3`, `1 - 1/3 ≈ 0.6667`.
- [ ] **B.** Because `0.50` is the maximum Gini only when there are `K = 2` classes (`1 - 1/2 = 0.50`).
- [ ] **C.** Because Gini impurity increases by `0.1667` for every 10 samples added to a node.
- [ ] **D.** Because Iris features are unscaled and inflate Gini above `0.50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** With `p₁ = p₂ = p₃ = 1/3`, `Gini = 1 - 3 × (1/3)² = 1 - 1/3 = 2/3 ≈ 0.6667`.
- **Option B (Correct):** The upper bound `0.5` applies specifically to binary classification (`K = 2`).
- **Option C (Incorrect):** Gini depends strictly on class proportions, not total sample count `N`.
- **Option D (Incorrect):** Feature scaling never affects Gini impurity.

</details>

---
### 26. Question

```rust
Scenario:
A parent node contains 10 students: 6 Passed, 4 Failed (Gini = 0.48).
A split creates:
- Left child:  6 students (4 Passed, 2 Failed -> Gini = 0.4444)
- Right child: 4 students (2 Passed, 2 Failed -> Gini = 0.5000)
```

What does the presence of `Gini = 0.5000` in the right child tell you about this candidate split?

- [ ] **A.** The split is invalid in Scikit-learn because child Gini cannot exceed parent Gini.
- [ ] **B.** Even though the right child became maximally mixed (`0.5000`), the overall split can still slightly reduce weighted impurity (`0.4667 < 0.4800`) because the larger left child dropped to `0.4444`.
- [ ] **C.** Weighted Gini equals `0.5000` because the right child has `0.5000`.
- [ ] **D.** The tree must discard this feature entirely from all future nodes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A single child node can legally have a higher Gini than the parent as long as the weighted average across both children drops (or is evaluated against other candidates).
- **Option B (Correct):** `(6/10)(0.4444) + (4/10)(0.5) = 0.2666 + 0.2 = 0.4667 < 0.48`, yielding a small positive Gini Gain of `0.0133`.
- **Option C (Incorrect):** Weighted Gini averages both children proportionally by sample size, not just the right child.
- **Option D (Incorrect):** The algorithm simply compares this split's Weighted Gini against all other candidate splits and chooses the lowest.

</details>

---

### 27. Question

```rust
Decision Tree Visualization:
plot_tree(tree, feature_names=feature_cols, class_names=['Rejected', 'Approved'], filled=True)
```

What information does `plot_tree(..., filled=True)` display inside a non-leaf box?

- [ ] **A.** The split condition (`feature <= threshold`), the Gini impurity at that node, the number of samples reaching that node, and the class value counts/proportions.
- [ ] **B.** Background shading colored according to each node's dominant/predicted class.
- [ ] **C.** The exact test-set accuracy achieved by every individual node.
- [ ] **D.** Only the final leaf nodes, hiding all intermediate decision nodes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Non-leaf nodes show the split rule, node impurity (`gini`), `samples`, `value`, and majority `class`.
- **Option B (Correct):** `filled=True` colors boxes by majority class (with deeper saturation for purer nodes).
- **Option C (Incorrect):** `plot_tree` summarizes training statistics stored in `tree_`, not test-set accuracy per node.
- **Option D (Incorrect):** `plot_tree` renders the entire hierarchy from root node through intermediate nodes down to leaves.

</details>

---

### 28. Question

```rust
Workflow Pattern in Supervised ML:
1. model.fit(X_train, y_train)
2. y_pred = model.predict(X_test)
3. accuracy_score(y_test, y_pred)
```

Which statements correctly describe the roles of `X_train`, `y_train`, `X_test`, and `y_test` in this workflow?

- [ ] **A.** `model.fit(X_train, y_train)` searches for optimal feature thresholds using only the training data.
- [ ] **B.** `X_test` is withheld during fitting so `model.predict(X_test)` simulates unseen data at inference time.
- [ ] **C.** `accuracy_score(y_test, y_pred)` computes the fraction of test predictions matching the true test labels, identical to `model.score(X_test, y_test)`.
- [ ] **D.** `model.fit()` automatically evaluates test accuracy on `y_test` if `test_size=0.2` was used earlier.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Training occurs exclusively on `(X_train, y_train)`.
- **Option B (Correct):** Keeping `X_test` unseen until evaluation checks whether the tree generalizes beyond memorized training points.
- **Option C (Correct):** For `DecisionTreeClassifier`, `.score(X_test, y_test)` computes mean accuracy, matching `accuracy_score(y_test, model.predict(X_test))`.
- **Option D (Incorrect):** `.fit()` does not know about `X_test` or `y_test`.

</details>

---

### 29. Question

```rust
Feature Competition at Node 0 (30 features in Breast Cancer dataset):
Each feature j in {0..29} finds its best threshold t_j*.
```

How does the tree select the winning split at Node 0 across all 30 candidate features?

- [ ] **A.** It picks whichever feature has the largest mean value across the 455 training patients.
- [ ] **B.** For each feature, it finds the threshold with the lowest Weighted Gini, and then picks the feature whose best threshold achieves the lowest Weighted Gini (highest Information Gain) overall.
- [ ] **C.** It splits on all 30 features simultaneously at Node 0, creating 30 child branches.
- [ ] **D.** It cycles through features in column index order (Feature 0 at depth 0, Feature 1 at depth 1, etc.).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Raw feature magnitudes have no bearing on split selection.
- **Option B (Correct):** Every feature competes on equal footing; the `(feature, threshold)` pair yielding the minimum Weighted Gini (maximum Gini reduction) wins Node 0.
- **Option C (Incorrect):** Standard CART Decision Trees are binary trees, producing two child branches (left `<= threshold`, right `> threshold`) per split.
- **Option D (Incorrect):** Column order does not dictate split selection; `worst concave points` (column 27) won the Breast Cancer root split.

</details>

---

### 30. Question

```rust
Note from Lesson:
"A very deep, unpruned tree that uses all available features can reach 100% training accuracy while scoring noticeably lower on test data."
```

Why can an unpruned Decision Tree easily reach `100%` training accuracy?

- [ ] **A.** Because without constraints like `max_depth` or `min_samples_split`, the tree can keep splitting until every leaf holds pure samples (even single training points), memorizing noise and outliers.
- [ ] **B.** Because `DecisionTreeClassifier` cheats by reading `y_test` during `.fit()`.
- [ ] **C.** Because Gini impurity is always 0 at the root node when all 30 features are included.
- [ ] **D.** Because unpruned trees automatically remove mislabeled training points from `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As long as training samples have distinct feature values, recursive binary splitting can isolate every sample (or pure group) into zero-impurity leaves, yielding 100% training accuracy.
- **Option B (Incorrect):** `.fit()` only sees `X_train` and `y_train`.
- **Option C (Incorrect):** Root Gini depends on target class proportions in `y_train`, regardless of feature count.
- **Option D (Incorrect):** Trees do not delete training rows; instead, they carve narrow rules around them.

</details>

---

### 31. Question

```rust
Model Comparison:
1. DecisionTreeClassifier(max_depth=3, random_state=42)
2. LogisticRegression()
```

In which scenario is a Decision Tree typically more appropriate than standard Logistic Regression without manual feature engineering?

- [ ] **A.** When classes are separated by rectangular, interaction-based, or non-linear boundaries (e.g., "young AND low salary" vs all others).
- [ ] **B.** When stakeholders require an explicit human-readable flowchart of if/else thresholds for each individual prediction.
- [ ] **C.** When input features span vastly different scales (e.g., age in years vs loan amount in lakhs) and no scaler is applied in the pipeline.
- [ ] **D.** When the true boundary is a single smooth diagonal line `2·X₁ + 3·X₂ = 10` and interpretability as linear weights is desired.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Decision Trees naturally capture non-linear and interaction boundaries via chained axis-aligned splits, where Logistic Regression draws only one straight line.
- **Option B (Correct):** Root-to-leaf paths translate directly into plain-language decision rules.
- **Option C (Correct):** Trees are unaffected by unscaled columns, whereas unscaled features can slow or skew regularized Logistic Regression.
- **Option D (Incorrect):** A diagonal linear hyperplane is the exact strength of Logistic Regression, whereas a Decision Tree must approximate a diagonal line with many staircase splits.

</details>

---

### 32. Question

```rust
Decision Tree Hyperparameter Defaults in Scikit-Learn:
DecisionTreeClassifier(criterion='gini', max_depth=None, min_samples_split=2, min_samples_leaf=1)
```

What happens when you instantiate `DecisionTreeClassifier()` with all default arguments on a noisy dataset?

- [ ] **A.** The tree stops at depth 3 by default to prevent overfitting.
- [ ] **B.** Nodes continue splitting as long as they have at least 2 samples and remain impure, often growing deep and overfitting the training set.
- [ ] **C.** The model uses `criterion="entropy"` by default.
- [ ] **D.** Every leaf node is forced to contain at least 10 samples.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Default `max_depth` is `None` (unlimited), not 3.
- **Option B (Correct):** With `max_depth=None`, `min_samples_split=2`, and `min_samples_leaf=1`, the tree expands until leaves are pure (or features are identical), frequently overfitting noisy data.
- **Option C (Incorrect):** Default `criterion` is `"gini"`.
- **Option D (Incorrect):** Default `min_samples_leaf` is `1`, not `10`.

</details>

---

### 33. Question

```rust
Practice Exercise Prompt from Notes:
"Retrain the decision tree classifier using only the first ten of the thirty available features (X_new = X[:, :10]), then compare its test accuracy against the full thirty-feature model."
```

What is the core learning objective of retraining on `X[:, :10]` vs all 30 features in the Breast Cancer lesson?

- [ ] **A.** Observing how reducing the number of candidate features affects the tree's tendency to overfit and changes test accuracy.
- [ ] **B.** Proving that `DecisionTreeClassifier` crashes whenever fewer than 30 features are supplied.
- [ ] **C.** Demonstrating that slicing `X[:, :10]` automatically scales the remaining 10 features.
- [ ] **D.** Guaranteeing that test accuracy increases to 100% whenever features are removed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explain that using all 30 features allowed the unpruned tree to memorize narrow training rules; testing `X[:, :10]` lets students observe the effect of feature dimensionality on overfitting and generalization.
- **Option B (Incorrect):** `DecisionTreeClassifier` works with any positive number of features (including 1, 4, 10, or 30).
- **Option C (Incorrect):** Column slicing does not scale feature values.
- **Option D (Incorrect):** Removing features may help, hurt, or leave test accuracy unchanged depending on whether informative predictors were removed.

</details>

---

### 34. Question

```rust
Suppose a node has 12 samples: 12 Benign, 0 Malignant.
```

Which statements are true about this node during Decision Tree training?

- [ ] **A.** Its Gini impurity is `0.0`.
- [ ] **B.** Its Entropy is `0.0`.
- [ ] **C.** No further split can achieve a lower weighted impurity, so this node becomes a leaf node.
- [ ] **D.** The algorithm will still split this node if `min_samples_split=2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - (1² + 0²) = 0.0`.
- **Option B (Correct):** `-(1 · log₂(1)) = 0.0`.
- **Option C (Correct):** Because impurity is already at the global minimum (`0.0`), zero positive Information Gain is possible, so splitting stops and the node becomes a leaf.
- **Option D (Incorrect):** Even though `12 >= 2`, Scikit-learn stops splitting pure nodes (`impurity == 0`).

</details>

---

### 35. Question

```rust
Path Inspection APIs in Scikit-learn:
- tree.feature_importances_
- tree.apply(sample)
- tree.decision_path(sample)
```

How do `apply(sample)` and `decision_path(sample)` differ from `feature_importances_`?

- [ ] **A.** `feature_importances_` summarizes global feature contributions across the entire tree, whereas `apply()` returns the leaf node ID and `decision_path()` returns all nodes visited for a specific sample.
- [ ] **B.** `apply(sample)` retrains the tree on `sample`, whereas `decision_path()` plots the tree.
- [ ] **C.** `decision_path(sample)` always returns `0` for every node regardless of `sample`.
- [ ] **D.** `apply(sample)` outputs class probabilities, whereas `feature_importances_` outputs leaf indices.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `feature_importances_` is a model-level global array of length `n_features`, while `apply(sample)` returns the terminal leaf ID for each sample and `decision_path(sample)` returns a sparse indicator matrix marking every node along the root-to-leaf path.
- **Option B (Incorrect):** Neither method retrains the model or draws plots.
- **Option C (Incorrect):** `decision_path` marks every visited node ID from root (`0`) down to the reached leaf.
- **Option D (Incorrect):** `predict_proba` outputs class probabilities, whereas `apply` returns integer leaf node IDs.

</details>

---

### 36. Question

```rust
Loan Approval Applicant:
age = 22.6, income = 100414.0, credit_score = 734.0, loan_amount = 64425.0

Trained Tree Path:
Node 0:  credit_score <= 665.50  (False -> go right to Node 8)
Node 8:  income       <= 52628.00 (False -> go right to Node 12)
Node 12: loan_amount  <= 130353.50 (True -> go left to Leaf 13: Approved)
```

Suppose a second applicant has `age = 45.0, income = 100414.0, credit_score = 734.0, loan_amount = 150000.0`. How will this second applicant travel through the exact nodes shown above?

- [ ] **A.** Node 0 -> right -> Node 8 -> right -> Node 12 -> right (the other child of Node 12, NOT Leaf 13).
- [ ] **B.** Node 0 -> left, because `age` changed from `22.6` to `45.0`.
- [ ] **C.** Node 0 -> right -> Node 8 -> left, because `loan_amount` increased.
- [ ] **D.** Node 0 -> right -> Node 8 -> right -> Node 12 -> left -> Leaf 13: Approved.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `credit_score = 734.0 > 665.50` goes right to Node 8; `income = 100414.0 > 52628.00` goes right to Node 12; `loan_amount = 150000.0 > 130353.50` fails `<= 130353.50` and goes right instead of left to Leaf 13.
- **Option B (Incorrect):** Node 0 checks `credit_score`, not `age`.
- **Option C (Incorrect):** Node 8 checks `income`, which is still `100414.0 > 52628.00`.
- **Option D (Incorrect):** At Node 12, `150000.0 <= 130353.50` is False, so it cannot go left to Leaf 13.

</details>

---

### 37. Question

```rust
Scenario:
A bank deploys a Decision Tree (`max_depth=3`) for loan approvals.
An analyst scales `income` from Rupees to Lakhs (dividing `income` by 100,000) and retrains `DecisionTreeClassifier(max_depth=3, random_state=42)` on the identical split.
```

How will the retrained tree's test accuracy and split thresholds compare to the original unscaled tree?

- [ ] **A.** Test accuracy stays identical, and every split threshold on `income` is simply divided by `100,000` (e.g., `52628.00` becomes `0.52628`).
- [ ] **B.** Test accuracy drops dramatically because `income` now has smaller numeric magnitude than `credit_score`.
- [ ] **C.** `credit_score` immediately drops to zero importance because its numbers are larger than `income`.
- [ ] **D.** The tree switches its root split from `credit_score` to `loan_amount`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because Decision Trees are strictly invariant to positive monotonic feature scaling, every sample partition, Gini gain, tree structure, and test prediction remains identical, with `income` thresholds scaled by `1 / 100,000`.
- **Option B (Incorrect):** Magnitude differences across columns do not bias Decision Tree split selection.
- **Option C (Incorrect):** Impurity reductions are unchanged, so `feature_importances_` remains identical.
- **Option D (Incorrect):** Scaling `income` does not alter the winning root split.

</details>

---

### 38. Question

```rust
Breast Cancer Dataset Worked Example (455 Training Samples):
Root: 283 Benign, 172 Malignant
Split: "worst concave points <= 0.1465"
- Left child:  303 samples (276 Benign, 27 Malignant)
- Right child: 152 samples (7 Benign, 145 Malignant)
```

If a new patient arrives at the root node with `worst concave points = 0.1465`, which branch does Scikit-learn send this patient to, and what would a depth-1 stump predict?

- [ ] **A.** Right child; predicts `malignant`.
- [ ] **B.** Left child (since `0.1465 <= 0.1465` is True); predicts `benign`.
- [ ] **C.** The sample stays at the root node and returns `None`.
- [ ] **D.** It is split fractionally (`0.5` left and `0.5` right).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Strictly greater (`> 0.1465`) goes right; exact equality goes left.
- **Option B (Correct):** Scikit-learn decision nodes test `feature <= threshold` for the left branch (`0.1465 <= 0.1465` is True). In the left child, `benign` (276) dominates `malignant` (27), so a depth-1 stump predicts `benign`.
- **Option C (Incorrect):** Every sample routes deterministically down to a leaf.
- **Option D (Incorrect):** Non-missing numeric values are never split fractionally across both branches.

</details>

---

### 39. Question

```rust
Iris Decision Tree Conceptual Flowchart (from Notebook):
Is petal length <= 2.45?
├── Yes -> Setosa
└── No  -> Is petal width <= 1.75?
           ├── Yes -> Versicolor
           └── No  -> Virginica
```

Based on this tree, how will a flower with `sepal length = 6.5, sepal width = 3.0, petal length = 5.1, petal width = 1.75` be classified?

- [ ] **A.** Setosa
- [ ] **B.** Versicolor
- [ ] **C.** Virginica
- [ ] **D.** Cannot be classified because `sepal length` is not tested by the tree.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `petal length = 5.1 <= 2.45` is False, so it takes the `No` branch.
- **Option B (Correct):** Taking `No` at the root leads to `petal width <= 1.75?`. Since `1.75 <= 1.75` is True (`Yes`), it predicts `Versicolor`.
- **Option C (Incorrect):** `Virginica` corresponds to `petal width > 1.75`.
- **Option D (Incorrect):** A trained tree ignores features not used along the sample's path; unused features do not prevent prediction.

</details>

---

### 40. Question

```rust
Scenario:
In a customer churn dataset (1,000 rows), a tree grows without depth limits (`max_depth=None`).
At level 9, a node has only 3 customers (2 churned, 1 stayed), and splits into:
- Leaf A: 2 churned
- Leaf B: 1 stayed
Train accuracy = 100.0%, Test accuracy = 64.0%.
```

Which statements explain why this split is harmful and how to prevent it?

- [ ] **A.** Splitting a 3-sample node isolates tiny, noisy subgroups that likely reflect training-set quirks rather than generalizable churn behavior.
- [ ] **B.** Setting `min_samples_split=20` (or `min_samples_leaf=10`) would prevent this 3-sample node from splitting further.
- [ ] **C.** Lowering `max_depth` (for example from `None` to `4` or `5`) restricts deep noise-fitting branches.
- [ ] **D.** Setting `criterion="entropy"` guarantees 100% test accuracy on noisy 3-sample leaves.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Deep splits on tiny sample counts memorize individual anomalies, driving train accuracy to 100% while hurting test accuracy.
- **Option B (Correct):** With `min_samples_split=20`, a 3-sample node (`3 < 20`) cannot split and becomes a leaf.
- **Option C (Correct):** Capping `max_depth` prevents the tree from reaching level-9 micro-splits.
- **Option D (Incorrect):** Both Gini and Entropy overfit equally when `max_depth=None` and `min_samples_split=2`.

</details>

---

### 41. Question

```rust
Hospital Triage Scenario:
A hospital builds a DecisionTreeClassifier on patient vitals (`age`, `fever_days`, `bp`, `cough`) to flag high-risk infections.
Train accuracy = 0.99, Test accuracy = 0.72.
```

Which practical steps should the ML team take next?

- [ ] **A.** Sweep `max_depth` (e.g., `2, 3, 4, 5, 6`) and `min_samples_split` and pick the configuration with the best validation/test performance rather than 0.99 training accuracy.
- [ ] **B.** Use the resulting shallower tree's `decision_path` as a transparent decision-support aid alongside doctors' clinical judgment.
- [ ] **C.** Deploy the `0.99` train-accuracy tree blindly without checking test metrics, assuming hospital data has zero noise.
- [ ] **D.** Standardize `fever_days` and `bp` with `StandardScaler` to fix the `0.99 vs 0.72` overfitting gap.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** A `0.99` vs `0.72` gap signals overfitting; tuning `max_depth` and `min_samples_split` on held-out/validation data finds a better bias-variance balance.
- **Option B (Correct):** Clinicians benefit from readable decision paths as decision support, never as a blind replacement for medical judgment.
- **Option C (Incorrect):** Deploying an overfit model blindly risks poor real-world triage decisions.
- **Option D (Incorrect):** Feature scaling does not change Decision Tree splits or fix overfitting.

</details>

---

### 42. Question

```rust
Edge Case: Class Imbalance at Root
Dataset: 950 "Approved" (Class 1), 50 "Rejected" (Class 0).
```

Before any splits occur, what is true about the root node's Gini impurity and a trivial majority-class baseline?

- [ ] **A.** Root Gini impurity is `0.095`, which is close to 0 solely because 95% of samples belong to one class.
- [ ] **B.** A low root Gini (`0.095`) proves the tree has already learned a high-precision rule for catching rejected loans.
- [ ] **C.** Predicting Class 1 for every sample gives 95% accuracy even with zero splits, so root Gini alone cannot tell you whether the tree separates Class 0 well.
- [ ] **D.** Root Gini impurity is `0.95` because Class 1 makes up 95% of the data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** `1 - (0.95² + 0.05²) = 1 - (0.9025 + 0.0025) = 0.095`.
- **Option B (Incorrect):** Low root Gini from class imbalance says nothing about the model's ability to isolate the minority class.
- **Option C (Correct):** Always check held-out test metrics (and minority-class performance) rather than assuming low root Gini means a strong classifier.
- **Option D (Incorrect):** `0.95` is the proportion `p₁`, not `1 - (p₁² + p₀²)`.

</details>

---

### 43. Question

```rust
Edge Case: Identical Feature Vectors with Conflicting Labels
Node contains 4 training rows:
Row 1: X = [30, 50000], y = 0
Row 2: X = [30, 50000], y = 0
Row 3: X = [30, 50000], y = 1
Row 4: X = [30, 50000], y = 0
```

What happens when `DecisionTreeClassifier(max_depth=None, min_samples_split=2)` reaches this 4-row node?

- [ ] **A.** It throws a `ValueError` because two classes share identical feature values.
- [ ] **B.** No threshold on either feature can separate the 4 rows (`<= threshold` sends all 4 rows to the same side), so the node stops splitting and becomes an impure leaf (`Gini = 0.375`) predicting class `0`.
- [ ] **C.** It randomly assigns Row 3 to the right branch so training accuracy hits 100%.
- [ ] **D.** It automatically drops Row 3 from the dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Identical `X` rows with noisy/conflicting `y` labels are valid inputs and do not raise an error.
- **Option B (Correct):** Because every sample has identical feature values, no valid split exists that sends at least one sample left and one right; splitting terminates and the leaf predicts the majority class `0` (`3/4` vs `1/4`, `Gini = 1 - (0.75² + 0.25²) = 0.375`).
- **Option C (Incorrect):** Splits are strictly deterministic feature comparisons, never random row routing.
- **Option D (Incorrect):** Training rows are never deleted during tree fitting.

</details>

---

### 44. Question

```rust
Loan Depth Sweep (from Pre-Read):
depth=1: train=0.6375, test=0.6667
depth=2: train=0.6750, test=0.6167
depth=3: train=0.7292, test=0.6333
depth=5: train=0.8083, test=0.5667
depth=8: train=0.9375, test=0.6167
depth=None: train=1.0000, test=0.6333
```

Notice that `depth=1` scored `test_acc = 0.6667` while `train_acc = 0.6375` on this 60-sample test split. Which interpretation is most sound?

- [ ] **A.** Having `test_acc` slightly above `train_acc` at `depth=1` can happen on a small 60-sample test split, yet `train_acc = 0.6375` shows the depth-1 stump is still underfitting (too simple to capture income/loan interactions).
- [ ] **B.** `depth=1` proves that a single split permanently outperforms every deeper model on any future dataset of size 100,000.
- [ ] **C.** `depth=5` is clearly better than `depth=3` because its training accuracy jumped from `0.7292` to `0.8083`.
- [ ] **D.** `depth=8` is guaranteed not to be overfitting because `0.9375 < 1.0000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On small test sets (`N = 60`), sampling variance can make `depth=1` test accuracy look slightly higher than train accuracy, even though a single-question tree lacks capacity (`train_acc = 0.6375`).
- **Option B (Incorrect):** A 60-sample test split does not prove universal superiority on 100,000 samples.
- **Option C (Incorrect):** At `depth=5`, test accuracy fell sharply to `0.5667`, indicating overfitting.
- **Option D (Incorrect):** A `0.9375` train vs `0.6167` test gap (over 32 percentage points!) is severe overfitting even below `1.0000`.

</details>

---

### 45. Question

```rust
Scenario:
A dataset has an ID column `customer_id` (unique integers 1..1000) left inside `X_train` by mistake, along with `income` and `credit_score`.
```

What is the likely consequence of leaving a unique `customer_id` column in `X_train` when fitting an unpruned `DecisionTreeClassifier`?

- [ ] **A.** The tree can memorize specific `customer_id` ranges/thresholds to isolate individual training customers (`100%` train accuracy), creating spurious rules that fail completely on unseen test customers.
- [ ] **B.** `DecisionTreeClassifier` automatically detects columns named `*_id` and drops them.
- [ ] **C.** `customer_id` always has `feature_importances_ == 0.0` in an unpruned tree.
- [ ] **D.** `customer_id` causes `Gini` to become negative.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `customer_id` takes a unique value per row, a greedy tree can exploit ID intervals to purify training nodes, leading to severe overfitting and meaningless rules on new IDs.
- **Option B (Incorrect):** Scikit-learn treats all columns in `X` identically as numeric features.
- **Option C (Incorrect):** If the tree splits on `customer_id` to reduce impurity on `X_train`, its importance will be strictly positive.
- **Option D (Incorrect):** Gini impurity is always non-negative (`>= 0`).

</details>

---

### 46. Question

```rust
Two Trees Trained on the Same Data:
Tree 1: max_depth=3, random_state=42
Tree 2: max_depth=8, random_state=42
```

Which statements comparing Tree 1 and Tree 2 are generally true?

- [ ] **A.** Tree 2 can achieve higher or equal training accuracy compared to Tree 1 because every split allowed in Tree 1 is also reachable within depth 8.
- [ ] **B.** Tree 1 is easier to read and explain to a non-technical stakeholder with `plot_tree` than Tree 2.
- [ ] **C.** Tree 2 is always guaranteed to have higher test accuracy than Tree 1.
- [ ] **D.** Tree 1 and Tree 2 may produce different `feature_importances_` rankings because Tree 2 performs many additional splits at depths 4–8.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Allowing deeper splits never lowers training accuracy (at worst it matches if all leaves were already pure by depth 3).
- **Option B (Correct):** A depth-3 tree has at most 8 leaves, making its visual flowchart far cleaner than a depth-8 tree (up to 256 leaves).
- **Option C (Incorrect):** Deeper trees frequently overfit and score *lower* on test data.
- **Option D (Correct):** Additional splits in depths 4–8 redistribute impurity-reduction credit across features, changing `feature_importances_`.

</details>

---

### 47. Question

```rust
Scenario: Categorical Feature Encoded as Ordinal vs One-Hot
A column `city` has values {"Delhi", "Mumbai", "Pune"}.
```

Why does `DecisionTreeClassifier` in Scikit-learn require `city` to be numerically encoded (e.g., One-Hot or Ordinal encoding) before `.fit()`?

- [ ] **A.** Scikit-learn's `DecisionTreeClassifier` expects numeric arrays and performs numerical `<= threshold` comparisons, raising a `ValueError` on raw string labels inside `X`.
- [ ] **B.** Once `city` is one-hot encoded (`is_Delhi`, `is_Mumbai`, `is_Pune` as 0/1), a tree split such as `is_Mumbai <= 0.5` cleanly separates Mumbai from non-Mumbai.
- [ ] **C.** Decision Trees cannot split on binary `0/1` features.
- [ ] **D.** Strings work natively in `DecisionTreeClassifier` only when `criterion="entropy"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Scikit-learn's `DecisionTreeClassifier` converts `X` to float internally and fails with `ValueError: could not convert string to float` on raw strings.
- **Option B (Correct):** One-hot encoding lets `feature <= 0.5` isolate `0` (False) vs `1` (True) cleanly.
- **Option C (Incorrect):** Binary `0/1` features are ideal for `<= 0.5` threshold splits.
- **Option D (Incorrect):** Both `"gini"` and `"entropy"` require numeric input arrays in Scikit-learn.

</details>

---

### 48. Question

```rust
Scenario: Evaluating Candidate Splits at a Root Node (100 samples: 50 Class A, 50 Class B)
- Candidate Split 1: Left = (50 A, 0 B), Right = (0 A, 50 B)
- Candidate Split 2: Left = (25 A, 25 B), Right = (25 A, 25 B)
```

What are the Information Gains (Gini reductions) of Candidate Split 1 and Candidate Split 2?

- [ ] **A.** Split 1 gives maximum possible Information Gain (`0.50`), whereas Split 2 gives zero Information Gain (`0.00`).
- [ ] **B.** Split 1 gives `0.00`, whereas Split 2 gives `0.50`.
- [ ] **C.** Both splits give `0.25` because each child has 50 samples.
- [ ] **D.** Split 2 gives `0.50` because both children are balanced 50/50.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Parent Gini = `0.50`. For Split 1, both children are pure (`G_L = 0, G_R = 0`), so Weighted Gini = `0` and Gain = `0.50 - 0 = 0.50`. For Split 2, both children remain 50/50 (`G_L = 0.5, G_R = 0.5`), so Weighted Gini = `0.50` and Gain = `0.50 - 0.50 = 0.00`.
- **Option B (Incorrect):** This reverses the two splits.
- **Option C (Incorrect):** Child counts (`50/50`) weight the child impurities, which are `0` for Split 1 and `0.5` for Split 2.
- **Option D (Incorrect):** Having 50/50 children means the split accomplished zero class separation.

</details>

---

### 49. Question

```rust
Scenario: Breast Cancer Tree Visualization Readability
A student runs:
plot_tree(tree, feature_names=data.feature_names, class_names=["benign", "malignant"], filled=True)
on an unpruned depth-9 tree with 43 nodes, and the text inside boxes is unreadable.
```

Which changes directly improve the readability of this visualization?

- [ ] **A.** Increase `plt.figure(figsize=(20, 12))` and/or set `fontsize=8` (or higher `dpi`) in `plot_tree`.
- [ ] **B.** Set `max_depth=3` inside `plot_tree(...)` to truncate the plotted display depth (or train a shallower tree with `max_depth=3`).
- [ ] **C.** Remove `filled=True` and replace `DecisionTreeClassifier` with `LogisticRegression`.
- [ ] **D.** Pass `random_state=999` to `plot_tree` to make the font larger.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `Notes` explicitly recommends larger `figsize` (e.g., `(15, 10)`) and `fontsize`, and `.ipynb` demonstrates `dpi=1200` for crisp plots.
- **Option B (Correct):** `plot_tree` supports a `max_depth` display parameter, and training a `max_depth=3` tree yields a much smaller, readable flowchart.
- **Option C (Incorrect):** `LogisticRegression` cannot be passed to `plot_tree`.
- **Option D (Incorrect):** `plot_tree` does not take a `random_state` font parameter.

</details>

---

### 50. Question

```rust
Scenario: Two Features with Identical Gini Gain at Root
Suppose feature X₁ and feature X₂ happen to produce the exact same lowest Weighted Gini at the root node.
```

Why does Scikit-learn accept `random_state=42` in `DecisionTreeClassifier(random_state=42)`?

- [ ] **A.** To break ties deterministically when multiple candidate splits or feature orders yield identical impurity reduction, ensuring reproducible trees across runs.
- [ ] **B.** Because Decision Trees initialize feature weights randomly using a normal distribution before gradient descent.
- [ ] **C.** Because `DecisionTreeClassifier` randomly drops 20% of the training rows on every run unless `random_state` is set.
- [ ] **D.** To force `train_test_split` to use the exact same 80/20 split without passing `random_state` to `train_test_split`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Scikit-learn, `DecisionTreeClassifier` permutes feature order randomly at each split to break exact ties; setting `random_state` makes tie-breaking reproducible.
- **Option B (Incorrect):** Decision Trees have no gradient-descent weights.
- **Option C (Incorrect):** A single `DecisionTreeClassifier` uses 100% of `X_train` (row subsampling happens in ensembles like Random Forests, not a single standard tree).
- **Option D (Incorrect):** `DecisionTreeClassifier(random_state=...)` does not affect `train_test_split(...)`.

</details>

---
### 51. Question

```rust
Scenario: Comparing Three Candidate Splits at a Decision Node
Parent node: 50 samples (25 Approved, 25 Rejected) -> Gini = 0.50
- Split X: Weighted Gini = 0.42
- Split Y: Weighted Gini = 0.24
- Split Z: Weighted Gini = 0.35
```

Which split will the Decision Tree algorithm select at this node, and why?

- [ ] **A.** Split X, because it has the highest Weighted Gini (`0.42`).
- [ ] **B.** Split Y, because it has the lowest Weighted Gini (`0.24`), producing the largest impurity reduction (`0.26`).
- [ ] **C.** Split Z, because its Weighted Gini (`0.35`) is closest to the median of the three candidates.
- [ ] **D.** None of them, because every Weighted Gini must be `0.0` before a split is accepted.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** High Weighted Gini means the child nodes remain heavily mixed; the algorithm minimizes Weighted Gini.
- **Option B (Correct):** Lowest Weighted Gini (`0.24`) yields the highest Information Gain (`0.50 - 0.24 = 0.26`), producing the purest child nodes overall.
- **Option C (Incorrect):** Splits are selected by minimizing Weighted Gini, not choosing the median candidate.
- **Option D (Incorrect):** Weighted Gini rarely drops to `0.0` on a single intermediate split; any positive impurity reduction can be selected.

</details>

---

### 52. Question

```rust
Scenario: Handling a Skewed Split
Parent: 100 samples (50 Class 0, 50 Class 1)
Candidate Split:
- Left child:  1 sample  (1 Class 0, 0 Class 1) -> Gini = 0.000
- Right child: 99 samples (49 Class 0, 50 Class 1) -> Gini ≈ 0.500
```

Why does Weighted Gini prevent a Decision Tree from being fooled by a split that isolates just 1 pure sample on the left?

- [ ] **A.** Because the pure left child receives weight `1/100 = 0.01`, while the impure right child receives weight `99/100 = 0.99`, making Weighted Gini `≈ 0.495` (almost no gain).
- [ ] **B.** Because Scikit-learn ignores any child node with `Gini = 0.0`.
- [ ] **C.** Because an unweighted average `(0 + 0.5)/2 = 0.25` is used instead.
- [ ] **D.** Because `DecisionTreeClassifier` always forces `N_left == N_right`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sample-size weighting gives `0.01 × 0 + 0.99 × 0.49995 ≈ 0.495`, accurately reflecting that 99% of samples remain nearly 50/50 mixed.
- **Option B (Incorrect):** Pure nodes are not ignored; they simply contribute `0` weighted by their fraction `n_L / N`.
- **Option C (Incorrect):** An unweighted average `(0 + 0.5)/2 = 0.25` would be severely misleading here, which is precisely why Weighted Gini is used.
- **Option D (Incorrect):** Equal-sized splits are not required.

</details>

---

### 53. Question

```rust
Scenario: Medical Triage Tree with min_samples_leaf
A data scientist sets DecisionTreeClassifier(min_samples_leaf=15, random_state=42).
At a candidate split on a 25-sample node:
- Threshold T₁ sends 18 samples left, 7 samples right.
- Threshold T₂ sends 15 samples left, 10 samples right.
- Threshold T₃ sends 12 samples left, 13 samples right.
```

How does `min_samples_leaf=15` treat candidate thresholds `T₁`, `T₂`, and `T₃`?

- [ ] **A.** Only `T₂` is eligible because both children have at least 15 samples.
- [ ] **B.** None of `T₁`, `T₂`, or `T₃` is eligible because in all three cases at least one child node has fewer than 15 samples (`7 < 15`, `10 < 15`, `12 < 15`).
- [ ] **C.** All three thresholds are eligible because `18 + 7 = 25 >= 15`.
- [ ] **D.** `T₁` is eligible because the left child has `18 >= 15`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** For `T₂`, the right child has only `10 < 15` samples, violating `min_samples_leaf=15`.
- **Option B (Correct):** `min_samples_leaf=15` requires *both* the left and right child nodes to contain at least 15 samples (`N_left >= 15` AND `N_right >= 15`). Since the parent only has 25 samples (`< 30`), no split can ever give both children `>= 15` samples!
- **Option C (Incorrect):** Parent sample count `25 >= 15` governs `min_samples_split`, not `min_samples_leaf`.
- **Option D (Incorrect):** Both children must satisfy `>= min_samples_leaf`, not just one child.

</details>

---

### 54. Question

```rust
Scenario: Breast Cancer Feature Reduction Practice Exercise
Model Full: DecisionTreeClassifier(random_state=0) trained on all 30 features (X)
Model Ten:  DecisionTreeClassifier(random_state=0) trained on X[:, :10]
```

Which outcomes are realistic and worth checking when comparing `Model Ten` against `Model Full`?

- [ ] **A.** Comparing train vs test accuracy on both models reveals whether dropping 20 features reduces overfitting or loses key predictive signals (like `worst concave points`).
- [ ] **B.** Because `worst concave points` (which was the root split in `Model Full`) lies outside the first 10 columns, `Model Ten` must choose a different root splitting feature.
- [ ] **C.** `Model Ten` is guaranteed to achieve 100% test accuracy because fewer features always eliminate all classification errors.
- [ ] **D.** Both models remain invariant to feature scaling on their respective input columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** That is the exact diagnostic purpose of the `X[:, :10]` practice exercise in `Notes`.
- **Option B (Correct):** `load_breast_cancer()` orders features as `mean` (0–9), `error` (10–19), `worst` (20–29), so `worst concave points` is not in `X[:, :10]`, forcing `Model Ten` to split on one of the first 10 features instead.
- **Option C (Incorrect):** Removing informative `worst` features can actually reduce accuracy rather than guaranteeing 100%.
- **Option D (Correct):** Decision Trees never depend on feature scaling regardless of whether 10 or 30 features are used.

</details>

---

### 55. Question

```rust
Scenario: Tree Depth vs Interpretability Trade-off
A credit-risk team tests two models on a 4-feature loan dataset:
- Model A: DecisionTreeClassifier(max_depth=3, random_state=42) -> test_acc = 0.6333
- Model B: DecisionTreeClassifier(max_depth=None, random_state=42) -> test_acc = 0.6333, train_acc = 1.0000
```

Why should the team prefer Model A over Model B?

- [ ] **A.** Both models achieve identical test accuracy (`0.6333`), while Model A is far simpler, avoids memorizing noise (`train_acc = 0.7292` vs `1.0000`), and yields concise 3-step explanations for loan applicants.
- [ ] **B.** Model B cannot generate predictions with `.predict()` when `max_depth=None`.
- [ ] **C.** Model A automatically converts Gini impurity into Logistic Regression odds ratios.
- [ ] **D.** Model B is guaranteed to crash `plot_tree` with a `MemoryError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When test performance is tied, the shallower regularized model (`max_depth=3`) is strongly preferred for lower variance (less overfitting) and dramatically better human interpretability.
- **Option B (Incorrect):** `.predict()` works identically for `max_depth=None`.
- **Option C (Incorrect):** Trees do not compute odds ratios.
- **Option D (Incorrect):** `plot_tree` renders deep trees without crashing, though the diagram is much harder to read.

</details>

---

### 56. Question

```rust
Scenario: Multi-class Iris Tree
Training set has 120 flowers: 40 Setosa (0), 41 Versicolor (1), 39 Virginica (2).
Root split: petal length (cm) <= 2.45
- Left child:  40 flowers (40 Setosa, 0 Versicolor, 0 Virginica)
- Right child: 80 flowers (0 Setosa, 41 Versicolor, 39 Virginica)
```

What happens inside the left child (`petal length <= 2.45`) during further tree growth?

- [ ] **A.** The tree continues splitting the left child up to `max_depth=3` using `sepal width`.
- [ ] **B.** The left child has Gini = `0.0` (100% Setosa), so splitting immediately stops and it becomes a terminal leaf node predicting `Setosa` regardless of `max_depth=3`.
- [ ] **C.** The left child is discarded because it contains only one class.
- [ ] **D.** The left child passes half its Setosa samples to the right branch to balance the node sizes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pure nodes (`Gini = 0.0`) never split further.
- **Option B (Correct):** `max_depth=3` is an *upper bound*; once a node becomes completely pure (`40/40` Setosa, `Gini = 0.0`), no split can reduce impurity further, so it terminates immediately as a depth-1 leaf.
- **Option C (Incorrect):** Pure nodes become predictive leaf nodes, not discarded nodes.
- **Option D (Incorrect):** Samples are routed deterministically by threshold, never redistributed to balance sizes.

</details>

---

### 57. Question

```rust
Edge Case: Missing vs Constant Feature
A training node has 20 samples where feature `f3` equals `5.0` for all 20 samples, while `y` has 10 zeros and 10 ones.
```

Can the Decision Tree split this node using feature `f3`?

- [ ] **A.** Yes, it splits at `f3 <= 5.0` sending 10 samples left and 10 samples right.
- [ ] **B.** No, because every sample has `f3 == 5.0`, any threshold sends all 20 samples to one side and 0 to the other, yielding zero impurity reduction; the tree must use another feature (or stop if none can split).
- [ ] **C.** Yes, `DecisionTreeClassifier` randomly assigns half the ties left and half right.
- [ ] **D.** Yes, by setting `Gini(f3) = 0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `5.0 <= 5.0` is True for all 20 samples, leaving the right child empty (`0` samples).
- **Option B (Correct):** A constant feature inside a node cannot partition the samples into two non-empty groups, so it produces zero valid splits.
- **Option C (Incorrect):** Deterministic threshold tests never split identical values randomly across branches.
- **Option D (Incorrect):** Features do not have their own node Gini; nodes have Gini over `y`.

</details>

---

### 58. Question

```rust
Scenario: Negative Values in Features
Suppose a temperature-anomaly feature ranges from -12.5 to +8.4.
```

How does `DecisionTreeClassifier` handle negative feature values when finding thresholds?

- [ ] **A.** It raises a `ValueError` because Gini impurity cannot accept negative features.
- [ ] **B.** It evaluates midpoint thresholds across negative and positive values identically (e.g., `temp <= -3.25`), because threshold comparisons `<=` work on any real number.
- [ ] **C.** It shifts all values by `+12.5` automatically using `MinMaxScaler`.
- [ ] **D.** It treats all negative numbers as missing (`NaN`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Gini impurity depends on target class proportions `pᵢ`, not the sign of input features `X`.
- **Option B (Correct):** Real-valued `<= threshold` comparisons work seamlessly on negative, zero, and positive numbers alike.
- **Option C (Incorrect):** `DecisionTreeClassifier` does not run `MinMaxScaler`.
- **Option D (Incorrect):** Negative numbers are ordinary numeric values, not `NaN`.

</details>

---

### 59. Question

```rust
Scenario: Monotonic Non-Linear Transformation of a Single Feature
An analyst replaces `income` with `np.log1p(income)` (a strictly increasing transformation for positive incomes) and trains `DecisionTreeClassifier(max_depth=3, random_state=42)` on the same train/test split.
```

Assuming all incomes are positive and distinct, how will the resulting tree's predictions and accuracy compare to training on raw `income`?

- [ ] **A.** Identical predictions and accuracy, because any strictly increasing transformation preserves sample ordering and simply maps every split threshold `t` to `np.log1p(t)`.
- [ ] **B.** Completely different predictions, because Decision Trees assume normally distributed features.
- [ ] **C.** Gini impurity doubles because logarithms compress large values.
- [ ] **D.** Feature importance of `income` drops to `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `log1p` is strictly monotonic on positive numbers, `x <= t` holds if and only if `log1p(x) <= log1p(t)`. Every partition, impurity reduction, and leaf assignment stays unchanged (only midpoint numeric threshold values shift monotonically).
- **Option B (Incorrect):** Decision Trees are non-parametric and make zero normality assumptions.
- **Option C (Incorrect):** Gini depends strictly on class counts in each partition, which do not change.
- **Option D (Incorrect):** Impurity reductions are identical, so `feature_importances_` is unchanged.

</details>

---

### 60. Question

```rust
Scenario: Binary vs Multi-class Root Impurity
Dataset 1 (Loan Approval): 2 classes (Approved / Rejected)
Dataset 2 (Iris Species): 3 classes (Setosa / Versicolor / Virginica)
```

Which statements accurately compare Gini impurity across Dataset 1 and Dataset 2?

- [ ] **A.** In Dataset 1 (2 classes), maximum possible Gini impurity is `0.50`.
- [ ] **B.** In Dataset 2 (3 classes), Gini impurity can exceed `0.50` and reach up to `0.6667` when all three species are equally represented.
- [ ] **C.** In both datasets, a completely pure node containing only one class has Gini = `0.0`.
- [ ] **D.** Because Dataset 2 has 3 classes, its Gini impurity at a pure Setosa leaf is `0.3333`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** For 2 classes, `1 - (0.5² + 0.5²) = 0.50`.
- **Option B (Correct):** For 3 balanced classes, `1 - 3 × (1/3)² = 2/3 ≈ 0.6667 > 0.50`.
- **Option C (Correct):** Any pure node (`p = 1` for one class, `0` for others) always has `1 - 1² = 0.0` regardless of `K`.
- **Option D (Incorrect):** A pure Setosa leaf has `p = [1, 0, 0]`, giving `1 - 1 = 0.0`, not `0.3333`.

</details>

---

### 61. Question

```rust
Scenario: Unseen Extreme Outlier at Inference Time
During training on Loan Approval, `credit_score` ranged from 500 to 800, and the root split is `credit_score <= 665.5`.
At test time, an applicant has `credit_score = 9999` (a data entry error or extreme outlier).
```

How does the trained Decision Tree handle `credit_score = 9999` compared to a linear model?

- [ ] **A.** It simply evaluates `9999 <= 665.5` (False), routes the applicant down the right branch just like `credit_score = 734`, and predicts a valid trained leaf class without exploding outputs.
- [ ] **B.** It predicts a probability far above `1.0` or explodes linearly like an unclipped regression score.
- [ ] **C.** It crashes with `IndexError: threshold exceeded`.
- [ ] **D.** It dynamically adds a new node for `9999` during `.predict()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Threshold comparisons are bounded by leaf predictions: any value above `665.5` takes the right branch regardless of how extreme `9999` is.
- **Option B (Incorrect):** Decision Trees never extrapolate linearly outside training target labels.
- **Option C (Incorrect):** Outliers do not cause an `IndexError`.
- **Option D (Incorrect):** `.predict()` never modifies tree structure.

</details>

---

### 62. Question

```rust
Scenario: Regression vs Classification Tree Choice
Task A: Predict exact house sale price in INR (e.g., 45,20,000)
Task B: Predict whether a tumor is benign (0) or malignant (1)
```

Which Scikit-learn classes match Task A and Task B respectively?

- [ ] **A.** Task A -> `DecisionTreeClassifier`; Task B -> `DecisionTreeRegressor`
- [ ] **B.** Task A -> `DecisionTreeRegressor`; Task B -> `DecisionTreeClassifier`
- [ ] **C.** Both tasks use `DecisionTreeClassifier(criterion="mse")`
- [ ] **D.** Both tasks use `DecisionTreeRegressor(criterion="gini")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps regression and classification.
- **Option B (Correct):** Continuous numeric targets (`house price`) use `DecisionTreeRegressor` (which minimizes MSE/variance), whereas discrete categorical targets (`benign/malignant`) use `DecisionTreeClassifier` (which minimizes Gini/Entropy).
- **Option C (Incorrect):** `DecisionTreeClassifier` does not support `"mse"`.
- **Option D (Incorrect):** `DecisionTreeRegressor` does not support `"gini"`.

</details>

---

### 63. Question

```rust
Scenario: Feature Importance Disagreement Between Two Trees
Analyst 1 trains DecisionTreeClassifier(max_depth=3, random_state=42) on a loan dataset.
Analyst 2 trains DecisionTreeClassifier(max_depth=3, random_state=42) on a slightly different 80/20 split (`random_state=7`).
They observe different feature importance rankings (`income` first vs `credit_score` first).
```

Why can two Decision Trees trained on different 80/20 splits of the same dataset produce different `feature_importances_` rankings?

- [ ] **A.** Decision Trees are greedy and sensitive to small shifts in training samples: if a slightly different sample split flips the root split (e.g., `income` vs `credit_score`), the entire downstream tree and impurity-reduction shares can change.
- [ ] **B.** `feature_importances_` uses `random_state` to assign random numbers unrelated to the splits.
- [ ] **C.** `train_test_split` shuffles feature columns so `income` and `credit_score` swap positions.
- [ ] **D.** When two features carry overlapping/correlated information, minor data perturbations easily shift which one wins early high-weighted splits.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** Because each split greedily optimizes local impurity on `X_train`, changing 20% of the training rows can alter top splits and cascade down the tree, shifting feature importances.
- **Option B (Incorrect):** `feature_importances_` is deterministically computed from actual node impurity reductions of the fitted tree, not random numbers.
- **Option C (Incorrect):** `train_test_split` shuffles rows (samples), never columns.
- **Option D (Correct):** Correlated predictors compete closely at splits, making single-tree importance rankings sensitive to sampling variations (a motivation for Random Forests!).

</details>

---

### 64. Question

```rust
Scenario: Node Counts in a Trained Tree
Suppose a binary Decision Tree has `max_depth = 3` and grows as a complete binary tree down to depth 3 (every path has length 3).
```

What is the exact maximum number of leaf nodes such a depth-3 binary tree can contain? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
- At depth `d = 0` (root): up to `2⁰ = 1` node.
- At depth `d = 1`: up to `2¹ = 2` nodes.
- At depth `d = 2`: up to `2² = 4` nodes.
- At depth `d = 3`: up to `2³ = 8` leaf nodes.
- Therefore, the maximum number of leaf nodes for `max_depth = 3` is `2³ = 8`.

</details>

---

### 65. Question

```rust
Scenario: Feature Importance Accounting
A trained 4-feature DecisionTreeClassifier reports:
age: 0.15, income: 0.37, credit_score: 0.45, loan_amount: ?
```

What must the approximate importance of `loan_amount` be? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.03`

#### Explanations:
- In Scikit-learn, all `feature_importances_` across a fitted tree sum to `1.0` (provided the tree made at least one split).
- `1.00 - (0.15 + 0.37 + 0.45) = 1.00 - 0.97 = 0.03`.

</details>

---

### 66. Question

```rust
Scenario: Splitting Rule Boundary
A node has `min_samples_split = 10` (as in the Pre-Read loan tree).
During growth, a decision node receives exactly 9 samples (5 Approved, 4 Rejected).
```

What does the algorithm do at this 9-sample node?

- [ ] **A.** It splits the node once more because `5 != 4` (the node is still impure).
- [ ] **B.** It refuses to split because `9 < 10` (`min_samples_split`), converting the node into a leaf that predicts `Approved`.
- [ ] **C.** It borrows 1 sample from its sibling node so it reaches 10 samples.
- [ ] **D.** It deletes the 4 Rejected samples to make the node pure.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Eligibility requires `n_node_samples >= min_samples_split`; impurity alone cannot override `min_samples_split`.
- **Option B (Correct):** Because `9 < 10`, splitting is blocked and the node becomes a leaf predicting the majority class (`5 Approved > 4 Rejected`).
- **Option C (Incorrect):** Nodes never borrow samples from siblings.
- **Option D (Incorrect):** Training samples are never deleted.

</details>

---

### 67. Question

```rust
Scenario: Predict Probability vs Hard Class in Decision Trees
A leaf node in a depth-3 loan tree contains 20 training samples:
15 Approved (Class 1) and 5 Rejected (Class 0).
```

What do `tree.predict(x)` and `tree.predict_proba(x)` return for a test applicant landing in this leaf?

- [ ] **A.** `predict` returns `[1]` (Approved); `predict_proba` returns `[[0.25, 0.75]]`.
- [ ] **B.** `predict` returns `[0]` (Rejected); `predict_proba` returns `[[0.75, 0.25]]`.
- [ ] **C.** `predict` returns `[0.75]`; `predict_proba` raises `AttributeError` because Decision Trees have no probabilities.
- [ ] **D.** `predict_proba` returns `[[0.50, 0.50]]` for every leaf node.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Inside the leaf, `p₀ = 5/20 = 0.25` and `p₁ = 15/20 = 0.75`. `predict_proba` outputs the leaf's class proportions `[[0.25, 0.75]]`, and `predict` outputs the majority class `[1]`.
- **Option B (Incorrect):** Class 1 (15) outnumbers Class 0 (5).
- **Option C (Incorrect):** `DecisionTreeClassifier` implements `predict_proba` using leaf class frequencies; `predict` returns integer class labels (`1`), not `0.75`.
- **Option D (Incorrect):** `predict_proba` uses the actual class counts inside the specific leaf, not `0.50/0.50`.

</details>

---

### 68. Question

```rust
Scenario: Why Can Logistic Regression Outperform a Single Decision Tree?
Dataset: Two features (X₁, X₂), where Class 1 occurs strictly whenever `X₁ + X₂ > 10` (a clean 45-degree diagonal boundary).
```

Why does a shallow Decision Tree struggle relative to Logistic Regression on a clean diagonal boundary `X₁ + X₂ > 10`?

- [ ] **A.** Decision Trees can only make axis-aligned cuts (`X₁ <= t₁` or `X₂ <= t₂`), so approximating a diagonal line requires a deep staircase of many splits, whereas Logistic Regression captures `B₀ + B₁X₁ + B₂X₂ = 0` in one equation.
- [ ] **B.** Decision Trees cannot accept two features simultaneously.
- [ ] **C.** Logistic Regression uses Gini impurity to rotate axes automatically.
- [ ] **D.** Decision Trees always score 0% accuracy when `X₁` and `X₂` are summed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Axis-aligned rectangular splits struggle with diagonal linear boundaries unless the tree grows deep enough to build a fine staircase approximation, whereas Logistic Regression draws diagonal linear hyperplanes directly.
- **Option B (Incorrect):** Trees accept any number of features, though each individual split tests only one feature at a time.
- **Option C (Incorrect):** Logistic Regression minimizes log-loss over linear combinations, not Gini impurity.
- **Option D (Incorrect):** Trees can still achieve reasonable staircase approximations rather than 0% accuracy.

</details>

---

### 69. Question

```rust
Scenario: Breast Cancer Tree Overfitting Check
Notes result:
- Training accuracy: 1.0000 (100%)
- Test accuracy:     0.9035 (90.35%)
```

Which statements accurately reflect the practical diagnostic conclusion from these two numbers?

- [ ] **A.** A 100% training score is an immediate warning sign of overfitting, not proof of a perfect model, and the ~9.65 percentage point drop to test accuracy confirms it.
- [ ] **B.** Adding `max_depth` or `min_samples_split` constraints should be tested to see if pruning improves or maintains test accuracy with a much simpler tree.
- [ ] **C.** Because test accuracy is `90.35%`, the tree is completely useless even as a clinician decision-support tool.
- [ ] **D.** The gap proves `train_test_split` leaked test rows into `X_train`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `Notes` warns explicitly that 100% training accuracy alongside ~90% test accuracy is a clear symptom of overfitting.
- **Option B (Correct):** Pruning hyperparameters (`max_depth`, `min_samples_split`) control tree complexity to reduce overfitting.
- **Option C (Incorrect):** `Notes` explicitly emphasizes that a 90%-accurate classifier still holds practical value as a clinical decision-support aid alongside a doctor's judgment.
- **Option D (Incorrect):** Test leakage would artificially *inflate* test accuracy toward 100%, not drop it to 90.35%.

</details>

---

### 70. Question

```rust
Scenario: Zero-Split Tree (Root = Leaf)
Suppose `DecisionTreeClassifier(min_samples_split=500)` is fit on the 455-sample Breast Cancer training set (`X_train.shape = (455, 30)`).
```

What tree structure results from `min_samples_split=500` on 455 training samples?

- [ ] **A.** A depth-0 single-node tree where the root node itself is a leaf predicting the majority class (`benign`) for every test sample, and all `feature_importances_` are `0.0`.
- [ ] **B.** A depth-1 tree that splits once at the root and then stops.
- [ ] **C.** A `ValueError` because `min_samples_split` cannot exceed `len(X_train)`.
- [ ] **D.** A tree that duplicates 45 samples to reach 500 before splitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since `455 < 500`, the root node fails `min_samples_split`, never splits, has `get_depth() == 0` and `get_n_leaves() == 1`, predicts the majority training class constantly, and assigns `0.0` importance to every feature.
- **Option B (Incorrect):** Even the first root split requires `n_samples >= min_samples_split`.
- **Option C (Incorrect):** Scikit-learn allows `min_samples_split > n_samples` cleanly without raising an error.
- **Option D (Incorrect):** Scikit-learn never duplicates samples to satisfy `min_samples_split`.

</details>

---

### 71. Question

```python
from sklearn.datasets import load_iris, load_breast_cancer
from sklearn.model_selection import train_test_split

data1 = load_iris()
data2 = load_breast_cancer()
X = data2.data
y = data2.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=3
)
print(X_train.shape, X_test.shape)
```

What does `print(X_train.shape, X_test.shape)` output when executed in the notebook?

- [ ] **A.** `(120, 4) (30, 4)`
- [ ] **B.** `(455, 30) (114, 30)`
- [ ] **C.** `(569, 30) (114, 30)`
- [ ] **D.** `(455, 4) (114, 4)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(120, 4)` and `(30, 4)` are the 80/20 split shapes for `load_iris()` (`data1`), whereas `X` was assigned `data2.data` (`load_breast_cancer()`).
- **Option B (Correct):** `load_breast_cancer()` has 569 samples and 30 features; `test_size=0.2` puts `round(0.2 × 569) = 114` samples in `X_test` and `569 - 114 = 455` samples in `X_train`.
- **Option C (Incorrect):** `X_train` holds 80% of 569 (`455`), not all 569 rows.
- **Option D (Incorrect):** Breast cancer has `30` features, not `4`.

</details>

---

### 72. Question

```python
# Excerpt from test_objective/.ipynb (Cells 3, 5, 7, 9, 17):
data2 = load_breast_cancer()
X, y = data2.data, data2.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=3)
model = DecisionTreeClassifier(random_state=0)
model.fit(X_train, y_train)

new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
```

If all cells above are executed sequentially in a fresh Python kernel, what happens at `model.predict(new_flower)`?

- [ ] **A.** It prints `[0]` and maps cleanly to `"setosa"`.
- [ ] **B.** It raises a `ValueError` because `model` was fitted on 30 features (Breast Cancer), whereas `new_flower` has only 4 features (Iris).
- [ ] **C.** It pads `new_flower` with 26 zeros automatically and predicts `"benign"`.
- [ ] **D.** It automatically switches `model` back to `data1` (`load_iris()`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That only works when `model` is trained on `load_iris()` (4 features), as in Cell 21's complete Iris example.
- **Option B (Correct):** In the notebook's top section, `X` and `y` were switched to `load_breast_cancer()` (`30` features) while Cell 17 still passed a 4-feature Iris row `[[5.1, 3.5, 1.4, 0.2]]`, triggering `ValueError: X has 4 features, but DecisionTreeClassifier is expecting 30 features as input`.
- **Option C (Incorrect):** Scikit-learn never zero-pads mismatched feature dimensions.
- **Option D (Incorrect):** Python objects do not revert to unused variables (`data1`).

</details>

---

### 73. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
print("Predicted species:", iris.target_names[prediction[0]])
```

What exact output does the `print` statement produce?

- [ ] **A.** `Predicted species: [0]`
- [ ] **B.** `Predicted species: setosa`
- [ ] **C.** `Predicted species: versicolor`
- [ ] **D.** `Predicted species: virginica`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `iris.target_names[0]` resolves the integer index `0` to its string species name `"setosa"`.
- **Option B (Correct):** `petal length = 1.4 <= 2.45` routes `new_flower` directly into the pure Setosa leaf (`class 0`), and `iris.target_names[0]` is `'setosa'`.
- **Option C (Incorrect):** Versicolor (`1`) requires `petal length > 2.45` and `petal width <= 1.75`.
- **Option D (Incorrect):** Virginica (`2`) requires `petal length > 2.45`.

</details>

---

### 74. Question

```python
from sklearn.tree import DecisionTreeClassifier

tree = DecisionTreeClassifier(max_depth=3, min_samples_split=10, random_state=42)
tree.fit(X_train, y_train)

print("Root node Gini impurity:", round(tree.tree_.impurity[0], 4))
print("Root node samples:", tree.tree_.n_node_samples[0])
```
```rust
Root node Gini impurity: 0.4708
Root node samples: 240
```

In Scikit-learn's internal `tree_` object, what do index `[0]` and `tree.tree_.value[0]` represent?

- [ ] **A.** Index `0` always refers to the root node, and `tree.tree_.value[0]` stores the class distribution at the root node (normalized proportions in Scikit-learn >= 1.4 or raw counts in older versions).
- [ ] **B.** Index `0` refers to the first leaf node on the left, and `tree.tree_.value[0]` stores the test set labels.
- [ ] **C.** Index `0` refers to the feature with lowest importance, and `tree.tree_.value[0]` stores its split threshold.
- [ ] **D.** `tree.tree_.impurity[0]` stores the average test-set Gini impurity across all leaves.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Node `0` is always the root node in Scikit-learn's `Tree` structure, holding all `n_node_samples[0]` training samples and their class distribution in `tree_.value[0]`.
- **Option B (Incorrect):** Node `0` is the root, not a leaf (unless the tree has 1 node), and `tree_` never stores test-set labels.
- **Option C (Incorrect):** Split thresholds are stored in `tree_.threshold`, not `tree_.value`.
- **Option D (Incorrect):** `tree_.impurity[0]` is specifically the training impurity of node `0` (the root).

</details>

---

### 75. Question

```python
def gini_impurity(y):
    classes, counts = np.unique(y, return_counts=True)
    probabilities = counts / len(y)
    gini = 1 - np.sum(probabilities ** 2)
    return gini
```

Suppose `y = np.array(["A", "A", "B", "C", "C", "C"])`. How does `gini_impurity(y)` above behave compared to a function using `np.bincount(y)`?

- [ ] **A.** Both functions fail on string labels because `np.unique` only accepts integers.
- [ ] **B.** `gini_impurity(y)` works cleanly on string labels via `np.unique(..., return_counts=True)` and returns `0.6111`, whereas `np.bincount(y)` raises a `TypeError` on non-integer arrays.
- [ ] **C.** `np.bincount(y)` works on strings, whereas `np.unique` returns `0.0`.
- [ ] **D.** `gini_impurity(y)` returns `-0.6111` because `len(y) = 6`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `np.unique` works natively on strings, floats, and integers.
- **Option B (Correct):** `counts = [2, 1, 3]`, `probabilities = [2/6, 1/6, 3/6]`, `gini = 1 - (4/36 + 1/36 + 9/36) = 1 - 14/36 = 22/36 ≈ 0.6111`. Meanwhile `np.bincount` only accepts 1D arrays of non-negative integers.
- **Option C (Incorrect):** `np.bincount` rejects string arrays with a `TypeError`.
- **Option D (Incorrect):** `1 - 14/36 = +0.6111`, never negative.

</details>

---
### 76. Question

```python
# Notebook Cell 7 & Cell 8:
model = DecisionTreeClassifier(
    # max_depth=3,
    random_state=0
)
```
```rust
Markdown Cell 8 states:
"`max_depth=3` means that we allow the tree to have a maximum depth of 3 levels."
```

What happens when Cell 7 is executed exactly as written above on the Breast Cancer training set?

- [ ] **A.** The model is constrained to `max_depth=3` because Markdown Cell 8 specifies it.
- [ ] **B.** Because `# max_depth=3` is commented out, `DecisionTreeClassifier` defaults to `max_depth=None` and grows an unconstrained tree until leaves are pure (achieving 100% training accuracy).
- [ ] **C.** Python raises a `SyntaxError` due to the trailing comma after the comment.
- [ ] **D.** `random_state=0` automatically sets `max_depth=3`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Markdown cells are documentation only and have zero runtime effect on Python execution.
- **Option B (Correct):** Commenting out `# max_depth=3` leaves `max_depth` at its default `None`, allowing the tree to grow deep (depth 8 on `random_state=3` in the notebook) instead of stopping at depth 3.
- **Option C (Incorrect):** `# max_depth=3,` is a valid inline comment; `random_state=0` is a valid keyword argument.
- **Option D (Incorrect):** `random_state` controls tie-breaking randomness, not depth.

</details>

---

### 77. Question

```python
from sklearn.datasets import load_breast_cancer
from sklearn.tree import DecisionTreeClassifier, plot_tree

data = load_breast_cancer()
# data.target_names is array(['malignant', 'benign']) -> 0=malignant, 1=benign
tree = DecisionTreeClassifier(max_depth=2, random_state=0).fit(data.data, data.target)

plot_tree(tree, feature_names=data.feature_names, class_names=["benign", "malignant"], filled=True)
```

What subtle bug occurs in the `plot_tree` visualization above compared to `data.target_names`?

- [ ] **A.** `load_breast_cancer().target_names` maps class `0` to `'malignant'` and class `1` to `'benign'`, so passing `class_names=["benign", "malignant"]` swaps the displayed class names on the plotted boxes without changing `tree.predict()`'s numeric outputs.
- [ ] **B.** `plot_tree` detects the mismatch and automatically reverses `class_names` back to `['malignant', 'benign']`.
- [ ] **C.** `tree.predict()` flips its binary predictions from `0/1` to `1/0`.
- [ ] **D.** `plot_tree` raises a `ValueError` because `"benign"` comes before `"malignant"` alphabetically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `plot_tree` labels index `0` with `class_names[0]` and index `1` with `class_names[1]`. Because `load_breast_cancer()` encodes `0='malignant'` and `1='benign'`, manually passing `["benign", "malignant"]` mislabels the boxes visually while leaving the trained model untouched.
- **Option B (Incorrect):** `plot_tree` trusts whatever `class_names` list the user passes in order.
- **Option C (Incorrect):** `plot_tree` is purely read-only visualization and never alters `tree.predict()`.
- **Option D (Incorrect):** Alphabetical order is not enforced by `plot_tree`.

</details>

---

### 78. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
dp = m.decision_path(X_test[:2])
print(dp.shape, dp.indptr.tolist(), dp.indices.tolist())
```
```rust
(2, 9) [0, 4, 6] [0, 2, 3, 4, 0, 1]
```

Using the CSR sparse matrix output above, which nodes did the second test sample (`X_test[1]`) visit, and which leaf ID did it land in?

- [ ] **A.** Nodes `[0, 2, 3, 4]`, landing in leaf `4`.
- [ ] **B.** Nodes `[0, 1]`, landing in leaf `1`.
- [ ] **C.** Nodes `[4, 6]`, landing in leaf `6`.
- [ ] **D.** Nodes `[0, 2, 3, 4, 0, 1]`, landing in leaf `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `dp.indices[dp.indptr[0]:dp.indptr[1]] = dp.indices[0:4] = [0, 2, 3, 4]` is the path for the *first* sample (`X_test[0]`).
- **Option B (Correct):** For row `i = 1`, `dp.indices[dp.indptr[1]:dp.indptr[2]] = dp.indices[4:6] = [0, 1]`. It started at root `0` and ended at leaf `1`.
- **Option C (Incorrect):** `[4, 6]` are the CSR `indptr` slice offsets for row 1, not node IDs.
- **Option D (Incorrect):** `[0, 2, 3, 4, 0, 1]` concatenates the paths of *both* samples.

</details>

---

### 79. Question

```python
# From Cell 15 of .ipynb:
plt.figure(figsize=(15, 8), dpi=1200)
plot_tree(model, feature_names=data2.feature_names, class_names=data2.target_names, filled=True)
plt.show()
```
```rust
<Figure size 18000x9600 with 1 Axes>
```

Why does Matplotlib report `<Figure size 18000x9600 with 1 Axes>` for this `plot_tree` figure?

- [ ] **A.** Pixel width equals `15 × 1200 = 18000` and pixel height equals `8 × 1200 = 9600` (`figsize` in inches multiplied by `dpi`).
- [ ] **B.** `plot_tree` generates 18,000 nodes across 9,600 tree depths.
- [ ] **C.** `load_breast_cancer()` contains 18,000 rows and 9,600 features.
- [ ] **D.** `figsize=(15, 8)` specifies millimeters, which Matplotlib converts to pixels by multiplying by `1200`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `figsize=(15, 8)` sets width=15 inches and height=8 inches; at `dpi=1200` pixels per inch, the rendered figure size is `18000 × 9600` pixels.
- **Option B (Incorrect):** The unpruned Breast Cancer tree has 43 nodes (depth 8), not 18,000 nodes.
- **Option C (Incorrect):** `load_breast_cancer()` has 569 rows and 30 features.
- **Option D (Incorrect):** Matplotlib's `figsize` parameter is always in inches, not millimeters.

</details>

---

### 80. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
print(m.get_depth(), m.get_n_leaves(), m.tree_.node_count)
```

Given that `m` splits Iris (`120` training rows) up to `max_depth=3` with 5 terminal leaf nodes, what is `m.tree_.node_count`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9`

#### Explanations:
- In any strict binary tree where every internal (decision) node has exactly 2 children, `total_nodes = 2 × n_leaves - 1` (equivalently, `n_internal = n_leaves - 1`).
- With `n_leaves = 5`, `n_internal = 4`, so `m.tree_.node_count = 5 + 4 = 9`.

</details>

---

### 81. Question

```python
feature = tree.tree_.feature
threshold = tree.tree_.threshold
for node_id in range(tree.tree_.node_count):
    print(node_id, feature[node_id], threshold[node_id])
```

When iterating over `tree.tree_.feature` and `tree.tree_.threshold` in Scikit-learn, what values indicate that `node_id` is a leaf node?

- [ ] **A.** `feature[node_id] == -2` and `threshold[node_id] == -2.0` (and `children_left[node_id] == -1`).
- [ ] **B.** `feature[node_id] == 0` and `threshold[node_id] == 0.0`.
- [ ] **C.** `feature[node_id] == None` and `threshold[node_id] == np.nan`.
- [ ] **D.** `feature[node_id] == -1` and `threshold[node_id] == float('inf')`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-learn uses the sentinel `-2` (`TREE_UNDEFINED`) in `tree_.feature` and `-2.0` in `tree_.threshold` to mark leaf nodes (while `children_left` and `children_right` use `-1` for `TREE_LEAF`).
- **Option B (Incorrect):** `feature == 0` refers to column index `0` (the first feature), not a leaf!
- **Option C (Incorrect):** `tree_.feature` is an integer NumPy array (`int64`), so it cannot hold `None`.
- **Option D (Incorrect):** `-1` is used in `children_left`/`children_right`, whereas `feature` and `threshold` use `-2` / `-2.0`.

</details>

---

### 82. Question

```python
def weighted_gini(left, right):
    total = len(left) + len(right)
    gini_left = gini_impurity(left)
    gini_right = gini_impurity(right)
    weighted = (len(left) / total) * gini_left + (len(right) / total) * gini_right
    return weighted

print(round(weighted_gini([1, 1, 0, 0], [1, 1, 1, 1]), 4))
```

What does the `print` statement output?

- [ ] **A.** `0.0`
- [ ] **B.** `0.25`
- [ ] **C.** `0.5`
- [ ] **D.** `0.3333`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The left branch is mixed (`[1, 1, 0, 0]`), so weighted Gini cannot be `0.0`.
- **Option B (Correct):** `len(left) = 4`, `gini_left = 1 - (0.5² + 0.5²) = 0.5`. `len(right) = 4`, `gini_right = 1 - 1² = 0.0`. Weighted Gini = `(4/8)·0.5 + (4/8)·0.0 = 0.25`.
- **Option C (Incorrect):** `0.5` ignores the pure right child (`0.0`).
- **Option D (Incorrect):** `(4/8)·0.5 + (4/8)·0.0 = 0.25`, not `0.3333`.

</details>

---

### 83. Question

```python
from sklearn.tree import DecisionTreeClassifier

clf = DecisionTreeClassifier(max_depth=0)
clf.fit(X_train, y_train)
```

What happens when `clf.fit(X_train, y_train)` executes with `max_depth=0` in Scikit-learn?

- [ ] **A.** It creates a depth-0 root-only tree predicting the majority class.
- [ ] **B.** It raises an `InvalidParameterError` (subclass of `ValueError`) because `max_depth` must be an integer `>= 1` or `None`.
- [ ] **C.** It treats `max_depth=0` identically to `max_depth=None`.
- [ ] **D.** It sets `min_samples_split=0` automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** While mathematically a root-only tree has depth 0, Scikit-learn explicitly forbids passing `max_depth=0`.
- **Option B (Correct):** Scikit-learn parameter validation requires `max_depth` to be an int in `[1, inf)` or `None`, raising `InvalidParameterError` on `0`.
- **Option C (Incorrect):** Unlimited depth is `max_depth=None`, not `0`.
- **Option D (Incorrect):** `min_samples_split` must be `>= 2` (int) or in `(0.0, 1.0]` (float).

</details>

---

### 84. Question

```python
from sklearn.tree import DecisionTreeClassifier

clf = DecisionTreeClassifier(min_samples_split=1)
clf.fit(X_train, y_train)
```

What happens when fitting `DecisionTreeClassifier(min_samples_split=1)` in Scikit-learn?

- [ ] **A.** It allows even a 1-sample node to split into two 0.5-sample nodes.
- [ ] **B.** It raises an `InvalidParameterError` because an integer `min_samples_split` must be at least `2` (or a float in `(0.0, 1.0]`).
- [ ] **C.** It treats `1` as `100%` of the training samples (producing a 1-node tree).
- [ ] **D.** It silently rounds `min_samples_split` up to `2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A 1-sample node cannot physically be split into two non-empty children.
- **Option B (Correct):** Scikit-learn enforces `int >= 2` or `float in (0.0, 1.0]`; passing integer `1` triggers `InvalidParameterError` (note: passing float `1.0` means 100% of samples!).
- **Option C (Incorrect):** Only float `1.0` means fraction `100%`; integer `1` is rejected.
- **Option D (Incorrect):** Scikit-learn raises an error rather than silently altering the integer parameter.

</details>

---

### 85. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
print([round(x, 4) for x in m.feature_importances_])
```
```rust
[0.0, 0.0, 0.9346, 0.0654]
```

Which statements accurately interpret this exact `feature_importances_` output on the Iris dataset?

- [ ] **A.** `sepal length (cm)` (index 0) and `sepal width (cm)` (index 1) were never used in any split of this depth-3 tree.
- [ ] **B.** `petal length (cm)` (index 2) accounts for `93.46%` of the total weighted impurity reduction across the tree.
- [ ] **C.** `petal width (cm)` (index 3) accounts for the remaining `6.54%` of total impurity reduction.
- [ ] **D.** `sepal length` and `sepal width` must be negative in `X_train` because their importance is `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Any feature never selected for a split receives `0.0` importance.
- **Option B (Correct):** Index 2 (`petal length (cm)`) drives `0.9346` (93.46%) of total impurity reduction.
- **Option C (Correct):** Index 3 (`petal width (cm)`) contributes `0.0654` (`0.9346 + 0.0654 = 1.0000`).
- **Option D (Incorrect):** `0.0` importance means the feature was not used for any split, not that its values are negative.

</details>

---

### 86. Question

```python
# Tracing Pre-Read decision_path loop:
leaf_id = tree.apply(sample)
node_indicator = tree.decision_path(sample)
node_index = node_indicator.indices[node_indicator.indptr[0]:node_indicator.indptr[1]]

for node_id in node_index:
    if leaf_id[0] == node_id:
        print(f"Leaf node {node_id}: predict class {tree.predict(sample)[0]}")
        continue
    val = sample.iloc[0, tree.tree_.feature[node_id]]
    fname = feature_cols[tree.tree_.feature[node_id]]
    sign = "<=" if val <= tree.tree_.threshold[node_id] else ">"
    print(f"Node {node_id}: {fname} = {val} {sign} {tree.tree_.threshold[node_id]:.2f}")
```

Why is the `if leaf_id[0] == node_id: ... continue` check required inside this `for` loop?

- [ ] **A.** Because `node_index` includes the terminal leaf node itself, where `tree.tree_.feature[node_id]` is `-2`; without `continue`, indexing `sample.iloc[0, -2]` and `feature_cols[-2]` would read the wrong feature and print an invalid threshold `-2.00`.
- [ ] **B.** Because `tree.apply(sample)` returns `-1` for every internal node.
- [ ] **C.** Because `decision_path` skips the root node unless `continue` is present.
- [ ] **D.** Because `sample.iloc` throws an `AttributeError` if `leaf_id[0]` is not checked first.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `decision_path` includes the leaf node at the end of `node_index`. At a leaf node, `tree_.feature[node_id]` equals `-2` (sentinel for leaf), which in Python negative indexing would silently grab the second-to-last column (`loan_amount` / `credit_score`) and print threshold `-2.00`!
- **Option B (Incorrect):** `tree.apply(sample)` returns only the final leaf node ID for each sample.
- **Option C (Incorrect):** `decision_path` always starts at root node `0`.
- **Option D (Incorrect):** `sample.iloc[0, -2]` wouldn't raise `AttributeError`; it would silently index the wrong column!

</details>

---

### 87. Question

```python
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
m = DecisionTreeClassifier(max_depth=3, random_state=42)
preds = m.predict(iris.data[:5])
```

What happens when executing the snippet above?

- [ ] **A.** It prints `[0, 0, 0, 0, 0]` because `max_depth=3` initializes default predictions.
- [ ] **B.** It raises a `NotFittedError` because `m.fit(...)` was never called before `m.predict(...)`.
- [ ] **C.** It automatically calls `m.fit(iris.data, iris.target)` inside `.predict()`.
- [ ] **D.** It returns `None`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Instantiating `DecisionTreeClassifier` creates an unfitted estimator without any learned `tree_` structure.
- **Option B (Correct):** Following the `fit -> predict -> evaluate` pattern, calling `.predict()` before `.fit()` raises Scikit-learn's `NotFittedError`.
- **Option C (Incorrect):** `.predict()` never trains the model implicitly.
- **Option D (Incorrect):** An exception is raised; `None` is not returned.

</details>

---

### 88. Question

```python
from sklearn.metrics import accuracy_score

y_true = [0, 1, 1, 0, 1, 0, 1, 1]
y_pred = [0, 1, 0, 0, 1, 1, 1, 1]
print(f"Accuracy: {accuracy_score(y_true, y_pred):.2%}")
```

What exact string is printed by this code?

- [ ] **A.** `Accuracy: 75.00%`
- [ ] **B.** `Accuracy: 0.75%`
- [ ] **C.** `Accuracy: 87.50%`
- [ ] **D.** `Accuracy: 62.50%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Comparing element-by-element: indices 0 (`0==0`), 1 (`1==1`), 3 (`0==0`), 4 (`1==1`), 6 (`1==1`), 7 (`1==1`) match -> `6 / 8 = 0.75`. Python's `:.2%` format multiplies by 100 and appends `%`, printing `Accuracy: 75.00%`.
- **Option B (Incorrect):** `:.2%` multiplies `0.75` by 100 to give `75.00%`, not `0.75%`.
- **Option C (Incorrect):** `87.50%` corresponds to `7 / 8`, whereas 2 predictions (indices 2 and 5) are wrong.
- **Option D (Incorrect):** `62.50%` corresponds to `5 / 8`.

</details>

---

### 89. Question

```python
import numpy as np
from sklearn.tree import DecisionTreeClassifier

X = np.array([[1, 10], [2, 20], [3, 15], [4, 30], [5, 25], [6, 40], [7, 35], [8, 50]])
y = np.array([0, 0, 0, 0, 1, 1, 1, 1])

clf = DecisionTreeClassifier(max_depth=2, random_state=42).fit(X, y)
print(clf.tree_.feature[0], clf.tree_.threshold[0], clf.get_n_leaves())
```

What exact root feature index, threshold, and leaf count does `print(clf.tree_.feature[0], clf.tree_.threshold[0], clf.get_n_leaves())` output?

- [ ] **A.** `0 4.5 2`
- [ ] **B.** `1 27.5 4`
- [ ] **C.** `0 4.0 3`
- [ ] **D.** `1 25.0 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Look at feature 0 (`[1, 2, 3, 4, 5, 6, 7, 8]`): midpoint `(4 + 5) / 2 = 4.5` separates `y = [0, 0, 0, 0]` (`<= 4.5`) from `y = [1, 1, 1, 1]` (`> 4.5`) into two 100% pure leaves (`Gini = 0.0`). Even though `max_depth=2`, both children are pure so growth stops at depth 1 with `2` leaves.
- **Option B (Incorrect):** Feature 1 (`[10, 20, 15, 30, 25, 40, 35, 50]`) does not separate classes cleanly in one split because `30` (class 0) > `25` (class 1).
- **Option C (Incorrect):** Scikit-learn chooses midpoint `(4 + 5) / 2 = 4.5`, not `4.0`, and stops at 2 leaves.
- **Option D (Incorrect):** Splitting at feature 1 `<= 25.0` leaves class 0 (`30`) on the right and class 1 (`25`) on the left, which is impure.

</details>

---

### 90. Question

```python
import numpy as np
from sklearn.tree import DecisionTreeRegressor

X = np.array([[1], [2], [3], [4], [5], [6]])
y = np.array([10.0, 12.0, 14.0, 24.0, 26.0, 28.0])

reg = DecisionTreeRegressor(max_depth=1, random_state=0).fit(X, y)
print(reg.predict([[3.5]])[0])
```

What exact value does `reg.predict([[3.5]])[0]` print? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
- The optimal split separating `[10, 12, 14]` from `[24, 26, 28]` is at midpoint `X = (3 + 4) / 2 = 3.5`.
- Because Scikit-learn tests `X <= threshold` (`3.5 <= 3.5` is True), the test point `[[3.5]]` goes to the **left** leaf (`X in {1, 2, 3}`).
- A `DecisionTreeRegressor` predicts the mean of target values in the reached leaf: `(10 + 12 + 14) / 3 = 36 / 3 = 12.0` (`12`).

</details>

---

### 91. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)

m_gini = DecisionTreeClassifier(criterion="gini", max_depth=3, random_state=42).fit(X_train, y_train)
m_ent  = DecisionTreeClassifier(criterion="entropy", max_depth=3, random_state=42).fit(X_train, y_train)

print(round(m_gini.tree_.impurity[0], 4), round(m_ent.tree_.impurity[0], 4))
```

Which statements accurately compare `m_gini` and `m_ent` in the code above?

- [ ] **A.** `m_gini.tree_.impurity[0]` is `0.6665`, whereas `m_ent.tree_.impurity[0]` is `1.5847` (since balanced 3-class Entropy is `log₂(3) ≈ 1.585`).
- [ ] **B.** Both `m_gini` and `m_ent` achieve `1.0000` (`100%`) test accuracy on `X_test`.
- [ ] **C.** `m_ent.tree_.impurity[0]` must be `<= 0.5` because `criterion="entropy"` scales impurity to `[0, 0.5]`.
- [ ] **D.** Both models assign `0.0` importance to `sepal length` and `sepal width` at `max_depth=3`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** In the 120-sample Iris training split (`40, 41, 39`), Gini is `1 - ((40/120)² + (41/120)² + (39/120)²) = 0.6665`, while Entropy is `-∑ pᵢ log₂(pᵢ) = 1.5847`.
- **Option B (Correct):** Both depth-3 trees achieve `1.0000` test accuracy on this 30-sample `random_state=42` test split.
- **Option C (Incorrect):** Entropy is measured in bits and ranges up to `log₂(K)` (`log₂(3) ≈ 1.585` for 3 classes), not `[0, 0.5]`.
- **Option D (Correct):** Both models split exclusively on `petal length` (`0.9346` gini / `0.9181` entropy) and `petal width` (`0.0654` gini / `0.0819` entropy), giving `0.0` to both sepal features.

</details>

---

### 92. Question

```python
# In Pre-Read:
tree = DecisionTreeClassifier(max_depth=3, min_samples_split=10, random_state=42)
tree.fit(X_train, y_train)
print("Root node class proportions:", tree.tree_.value[0])
```
```rust
Root node class proportions: [[0.37916667 0.62083333]]
```

Why does `tree.tree_.value[0]` print `[[0.37916667 0.62083333]]` (numbers summing to 1.0) rather than integer sample counts `[[91, 149]]`?

- [ ] **A.** In newer Scikit-learn versions (>= 1.4, including 1.9), `tree_.value` stores normalized class proportions per node (which multiply by `n_node_samples` to recover integer counts: `0.37916667 × 240 = 91`, `0.62083333 × 240 = 149`).
- [ ] **B.** Because `DecisionTreeClassifier` only accepts floating-point proportions as `y_train`.
- [ ] **C.** Because `min_samples_split=10` divides all node counts by 240.
- [ ] **D.** Because `tree_.value[0]` stores Gini impurity on the left and Entropy on the right.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Since Scikit-learn 1.4, `tree_.value` stores weighted/normalized class fractions per node (summing to `1.0`), whereas `tree_.n_node_samples[0]` (`240`) gives the sample count (`240 × 0.37916667 = 91` and `240 × 0.62083333 = 149`).
- **Option B (Incorrect):** `y_train` contains discrete integer/categorical class labels (`0` and `1`).
- **Option C (Incorrect):** `min_samples_split` does not normalize `tree_.value`.
- **Option D (Incorrect):** `tree_.value[0]` stores class distributions, not impurity metrics.

</details>

---

### 93. Question

```python
p0, p1 = 0.37916667, 0.62083333
manual_gini = 1 - p0**2 - p1**2
print(manual_gini)
print(tree.tree_.impurity[0])
```
```rust
0.4707986127222223
0.4707986111111111
```

Why do `manual_gini` and `tree.tree_.impurity[0]` differ slightly in the 9th decimal place (`~1.6 × 10⁻⁹`)?

- [ ] **A.** `manual_gini` squared proportions rounded to 8 decimal places (`0.37916667`, `0.62083333`), whereas Scikit-learn computes `1 - (91/240)² - (149/240)²` internally using full double precision.
- [ ] **B.** Scikit-learn adds a random `1.6 × 10⁻⁹` regularization noise term to every node's Gini impurity.
- [ ] **C.** `tree.tree_.impurity[0]` uses Entropy instead of Gini.
- [ ] **D.** Python's `**2` operator uses single-precision floats by default.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the Pre-Read, rounding `91/240` and `149/240` to 8 decimal places before squaring introduces a `~1.6 × 10⁻⁹` truncation difference relative to exact full-precision arithmetic.
- **Option B (Incorrect):** Scikit-learn adds no random noise to Gini calculations.
- **Option C (Incorrect):** Default `criterion` is `"gini"`.
- **Option D (Incorrect):** Python `float` is IEEE-754 double precision (64-bit).

</details>

---

### 94. Question

```python
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
m1 = DecisionTreeClassifier(max_depth=3, random_state=42).fit(iris.data, iris.target)
m2 = DecisionTreeClassifier(max_depth=3, random_state=42).fit(iris.data * 1000, iris.target)
print((m1.predict(iris.data) == m2.predict(iris.data * 1000)).all())
```

What does this snippet print, and what does it verify?

- [ ] **A.** `True`, verifying that multiplying all features by 1,000 leaves every split decision and prediction completely unchanged.
- [ ] **B.** `False`, because multiplying by 1,000 causes Gini impurity to overflow.
- [ ] **C.** `False`, because `m2` uses different features at the root node.
- [ ] **D.** `ValueError`, because Iris measurements cannot exceed `100`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scaling every column of `X` by `1000` scales all split thresholds by `1000` without changing any sample routing, impurity, or prediction, so every element matches (`True`).
- **Option B (Incorrect):** Gini depends on target class proportions, never feature magnitudes.
- **Option C (Incorrect):** All feature rankings and impurity gains stay identical.
- **Option D (Incorrect):** `DecisionTreeClassifier` places no upper bound on numeric feature magnitudes.

</details>

---

### 95. Question

```python
from sklearn.tree import DecisionTreeClassifier
import numpy as np

X = np.array([[2, 3], [3, 4], [4, 2], [5, 8], [6, 9], [7, 3], [8, 7], [9, 8], [1, 7], [2, 8]])
y = np.array([0, 0, 0, 1, 1, 0, 1, 1, 1, 1])

clf = DecisionTreeClassifier(max_depth=2, random_state=0).fit(X, y)
print(clf.get_depth(), clf.get_n_leaves(), clf.apply([[3, 6]])[0], clf.predict([[3, 6]])[0])
```

Tracing the split on `X` and `y` above (`col 0` vs `col 1`), what does the `print` statement output?

- [ ] **A.** `1 2 2 1` (depth 1, 2 leaves, `X[:, 1] <= 5.5` cleanly separates all 10 points; `[3, 6]` goes right to node `2` predicting `1`)
- [ ] **B.** `2 4 3 0`
- [ ] **C.** `2 3 4 1`
- [ ] **D.** `1 2 1 0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notice that every class `0` sample has `X[:, 1] <= 4` (`3, 4, 2, 3`), while every class `1` sample has `X[:, 1] >= 7` (`8, 9, 7, 8, 7, 8`). Thus a single split at `feature 1 <= (4 + 7)/2 = 5.5` creates two 100% pure leaves (node 1: 4 zeros; node 2: 6 ones), stopping at depth `1` with `2` leaves. For `[3, 6]`, `6 > 5.5` routes right to leaf `2` predicting `1`.
- **Option B (Incorrect):** No second-level split is needed because depth 1 already achieves `Gini = 0.0` in both leaves.
- **Option C (Incorrect):** Only 2 leaves are created, not 3.
- **Option D (Incorrect):** `[3, 6]` has `6 > 5.5`, so it goes to right leaf `2` (class `1`), not left leaf `1` (class `0`).

</details>

---

### 96. Question

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

bc = load_breast_cancer()
X_tr, X_te, y_tr, y_te = train_test_split(bc.data, bc.target, test_size=0.2, random_state=0)
m = DecisionTreeClassifier(random_state=0).fit(X_tr, y_tr)

print("Train:", round(m.score(X_tr, y_tr), 4))
print("Test:", round(m.score(X_te, y_te), 4))
print("Depth:", m.get_depth(), "Leaves:", m.get_n_leaves())
```

Which statements are true about running this unpruned Breast Cancer classifier?

- [ ] **A.** `m.score(X_tr, y_tr)` equals `1.0` (`100%` training accuracy) because `max_depth=None` allows every training leaf to become pure.
- [ ] **B.** `m.score(X_te, y_te)` is noticeably lower than `1.0` (around `0.90–0.91`), illustrating overfitting relative to the training score.
- [ ] **C.** `m.get_n_leaves()` equals `1` because `random_state=0` disables all splits.
- [ ] **D.** The number of nodes (`m.tree_.node_count`) equals `2 * m.get_n_leaves() - 1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Without `max_depth` or `min_samples_split` limits, the tree fits the 455 training rows completely (`1.0`).
- **Option B (Correct):** Generalization accuracy on the 114 test rows drops to ~`0.9123` (or `0.9035` in `Notes`/`random_state=3`), confirming overfitting.
- **Option C (Incorrect):** `random_state=0` only fixes tie-breaking; the full tree grows ~22 leaves (depth 9).
- **Option D (Correct):** Every binary decision tree satisfies `node_count = 2 * n_leaves - 1`.

</details>

---

### 97. Question

```python
# Compare two calls on the same fitted DecisionTreeClassifier `tree`:
y_pred = tree.predict(X_test)
acc1 = tree.score(X_test, y_test)
acc2 = accuracy_score(y_test, y_pred)
```

Which statement accurately describes `acc1` and `acc2`?

- [ ] **A.** `acc1` and `acc2` are always identical because `DecisionTreeClassifier.score(X, y)` computes mean classification accuracy of `self.predict(X)` against `y`.
- [ ] **B.** `acc1` returns Gini impurity while `acc2` returns percentage accuracy.
- [ ] **C.** `acc1` computes `R²` score while `acc2` computes accuracy.
- [ ] **D.** `acc1` evaluates `X_train` even when `X_test` is passed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As stated in `Notes`, `accuracy_score(y_test, y_pred)` returns the exact same value as `tree.score(X_test, y_test)`.
- **Option B (Incorrect):** Both return classification accuracy in `[0.0, 1.0]`.
- **Option C (Incorrect):** `R²` is returned by `.score()` on `DecisionTreeRegressor`, not `DecisionTreeClassifier`.
- **Option D (Incorrect):** `.score(X_test, y_test)` strictly evaluates the arrays passed to it.

</details>

---

### 98. Question

```python
# In Cell 19 of .ipynb:
new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
print("Predicted species:", data2.target_names[prediction[0]])
```
```rust
Saved output in notebook Cell 19:
Predicted species: setosa
```

Why did Cell 19 display `Predicted species: setosa` in the saved `.ipynb` file even though Cell 3 currently sets `data2 = load_breast_cancer()`?

- [ ] **A.** The notebook was earlier run when `data2` held `load_iris()`, and Cell 3 was later edited to `load_breast_cancer()` without re-running Cells 17–19 top-to-bottom.
- [ ] **B.** `load_breast_cancer().target_names` contains `'setosa'` as class 0.
- [ ] **C.** Scikit-learn converts `'malignant'` to `'setosa'` automatically when `new_flower` has 4 values.
- [ ] **D.** `prediction[0]` was a string `'setosa'` rather than an integer.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Jupyter notebooks store cached cell outputs from prior executions. Originally `data2` was Iris (matching Cell 4's Iris markdown and Cell 19's `setosa` output); editing Cell 3 to `load_breast_cancer()` without re-running Cells 17–19 left stale Iris outputs below!
- **Option B (Incorrect):** `load_breast_cancer().target_names` is `['malignant', 'benign']`.
- **Option C (Incorrect):** Scikit-learn raises `ValueError` on 4 vs 30 features if re-run top-to-bottom.
- **Option D (Incorrect):** `prediction[0]` is integer `0`, used to index `target_names[0]`.

</details>

---

### 99. Question

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)
m = DecisionTreeClassifier(min_samples_split=40, random_state=42).fit(X_train, y_train)
```
```rust
Tree nodes:
Node 0: feat=2 (petal length <= 2.45), n=120 -> Left: Node 1 (leaf, n=40), Right: Node 2 (n=80)
Node 2: feat=2 (petal length <= 4.75), n=80  -> Left: Node 3 (n=37),       Right: Node 4 (n=43)
Node 4: feat=3 (petal width  <= 1.75), n=43  -> Left: Node 5 (leaf, n=8),  Right: Node 6 (leaf, n=35)
```

Why did `Node 3` (`n=37`, impure with `Gini = 0.0526`) become a leaf node while `Node 4` (`n=43`) split further into Nodes 5 and 6?

- [ ] **A.** Because `Node 3` has `37 < 40` (`min_samples_split=40`), blocking further splits, whereas `Node 4` has `43 >= 40` and is still eligible to split.
- [ ] **B.** Because `Node 3` has `Gini = 0.0`.
- [ ] **C.** Because `min_samples_split=40` forces `max_depth=2` on the left branch only.
- [ ] **D.** Because `Node 5` has `8` samples, which is less than `37`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `min_samples_split=40` checks each candidate parent node's sample count independently: `37 < 40` stops `Node 3`, while `43 >= 40` allows `Node 4` to split into Nodes 5 (`n=8`) and 6 (`n=35`).
- **Option B (Incorrect):** The trace explicitly shows `Node 3` has `Gini = 0.0526` (impure), not `0.0`.
- **Option C (Incorrect):** `min_samples_split` checks sample counts per node, not branch-specific `max_depth`.
- **Option D (Incorrect):** Child sample sizes after splitting `Node 4` (`8` and `35`) do not govern `Node 3`'s eligibility; `min_samples_leaf` defaults to `1`.

</details>

---

### 100. Question

```python
import numpy as np
from sklearn.tree import DecisionTreeClassifier

X = np.array([
    [1, 1], [1, 2], [2, 1], [2, 2],
    [1, 8], [2, 9],
    [8, 1], [8, 2], [9, 8], [9, 9]
])
y = np.array([0, 0, 0, 0, 1, 1, 1, 1, 1, 1])

clf = DecisionTreeClassifier(min_samples_leaf=3, random_state=0).fit(X, y)
print(clf.get_n_leaves(), clf.predict([[1, 1]])[0], clf.predict([[1, 8]])[0])
```

Notice that `clf` uses `min_samples_leaf=3`. After the root splits `X[:, 1] <= 5.0` (sending 6 points left: 4 zeros and 2 ones; and 4 points right: 4 ones), why does the left child split at `X[:, 1] <= 1.5` into two impure leaves of 3 samples each instead of isolating the 4 zeros cleanly?

- [ ] **A.** Separating the 4 class-0 points (`X[:, 1] <= 2`) from the 2 class-1 points (`X[:, 1] >= 8`) would create a right leaf of size `2 < 3`, which violates `min_samples_leaf=3`; the only valid splits on 6 samples are 3-and-3!
- [ ] **B.** Because `DecisionTreeClassifier` always prefers impure leaves when `random_state=0`.
- [ ] **C.** Because `min_samples_leaf=3` forces every split threshold to equal `1.5`.
- [ ] **D.** Because `X[:, 0]` is ignored when `min_samples_leaf > 1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Separating the 4 class-0 points (`X[:, 0] <= 2`) from the 2 class-1 points (`[8, 1], [8, 2]`) at `X[:, 0] <= 5.0` would create a child leaf of size `2 < 3`, violating `min_samples_leaf=3`. Among these 6 samples, only a `3` vs `3` split (`X[:, 1] <= 1.5`) satisfies `min_samples_leaf=3` on both children.
- **Option B (Incorrect):** Trees maximize purity subject to constraints, never preferring impurity.
- **Option C (Incorrect):** Threshold `1.5` arises specifically from the midpoint `(1 + 2)/2` on `X[:, 1]` for the 6 samples in the left branch (`[1,1], [1,2], [2,1], [2,2], [8,1], [8,2]`), not as a universal constant forced by `min_samples_leaf=3`.
- **Option D (Incorrect):** `X[:, 0]` is still evaluated, but its `<= 5.0` split is rejected because one child gets only 2 samples (`< 3`).

</details>

---
### 101. Question

```rust
Node Composition:
12 loan applicants: 9 Approved, 3 Rejected.
```

What is the Gini impurity of this 12-sample node? (Enter a decimal rounded to 3 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.375`

#### Explanations:
- Class proportions: `p_Approved = 9 / 12 = 0.75`, `p_Rejected = 3 / 12 = 0.25`.
- `Gini = 1 - (0.75² + 0.25²) = 1 - (0.5625 + 0.0625) = 1 - 0.625 = 0.375`.

</details>

---

### 102. Question

```rust
Multi-class Node Composition:
20 samples across 3 classes:
- Class 0: 10 samples
- Class 1: 6 samples
- Class 2: 4 samples
```

What is the exact Gini impurity of this 3-class node?

- [ ] **A.** `0.38`
- [ ] **B.** `0.62`
- [ ] **C.** `0.50`
- [ ] **D.** `0.6667`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.38` is `∑ pᵢ² = 0.5² + 0.3² + 0.2² = 0.25 + 0.09 + 0.04 = 0.38`, before subtracting from `1`.
- **Option B (Correct):** `Gini = 1 - (0.5² + 0.3² + 0.2²) = 1 - (0.25 + 0.09 + 0.04) = 1 - 0.38 = 0.62`.
- **Option C (Incorrect):** `0.50` is the maximum binary Gini, not the value for `[0.5, 0.3, 0.2]`.
- **Option D (Incorrect):** `0.6667` occurs only when all 3 classes are equally split (`1/3, 1/3, 1/3`).

</details>

---

### 103. Question

```rust
Parent Node: 20 samples (10 Class 0, 10 Class 1) -> Gini = 0.50
Split produces:
- Left child:  8 samples  (7 Class 0, 1 Class 1)
- Right child: 12 samples (3 Class 0, 9 Class 1)
```

What are the Weighted Gini and Information Gain (Gini Gain) of this split?

- [ ] **A.** Weighted Gini = `0.3125`, Information Gain = `0.1875`
- [ ] **B.** Weighted Gini = `0.1875`, Information Gain = `0.3125`
- [ ] **C.** Weighted Gini = `0.2969`, Information Gain = `0.2031`
- [ ] **D.** Weighted Gini = `0.5000`, Information Gain = `0.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Gini_L = 1 - ((7/8)² + (1/8)²) = 1 - 50/64 = 14/64 = 0.21875`. `Gini_R = 1 - ((3/12)² + (9/12)²) = 1 - (0.0625 + 0.5625) = 0.375`. `Weighted Gini = (8/20)(0.21875) + (12/20)(0.375) = 0.0875 + 0.225 = 0.3125`. `Information Gain = 0.50 - 0.3125 = 0.1875`.
- **Option B (Incorrect):** This swaps Weighted Gini and Information Gain.
- **Option C (Incorrect):** `0.2969` is the unweighted average `(0.21875 + 0.375) / 2`, which ignores unequal node sizes (`8` vs `12`).
- **Option D (Incorrect):** Both children became purer than `0.50`, so Information Gain is strictly positive.

</details>

---

### 104. Question

```rust
Binary Node: 16 samples (12 Class A, 4 Class B)
Criterion: "entropy" -> H = - ∑ pᵢ · log₂(pᵢ)
(Note: log₂(3/4) ≈ -0.4150, log₂(1/4) = -2.0)
```

Which statements accurately evaluate the Entropy and Gini impurity of this node?

- [ ] **A.** Entropy equals `-(0.75 × (-0.4150) + 0.25 × (-2.0)) = 0.3113 + 0.5000 = 0.8113` bits.
- [ ] **B.** Gini impurity equals `1 - (0.75² + 0.25²) = 0.375`.
- [ ] **C.** Because Class A is dominant (75%), Entropy is strictly less than the binary maximum of `1.0` bit.
- [ ] **D.** Entropy exceeds `1.0` bit whenever Class A exceeds 50%.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `-(0.75 · log₂(0.75) + 0.25 · log₂(0.25)) ≈ 0.8113` bits.
- **Option B (Correct):** `1 - (0.5625 + 0.0625) = 0.375`.
- **Option C (Correct):** Binary Entropy peaks at `1.0` bit for a 50/50 split and decreases as one class dominates.
- **Option D (Incorrect):** Binary Entropy can never exceed `1.0` bit.

</details>

---

### 105. Question

```rust
Parent Node: 16 samples (8 Class 0, 8 Class 1) -> Entropy = 1.0 bit
- Split 1: Left (8 Class 0, 0 Class 1), Right (0 Class 0, 8 Class 1)
- Split 2: Left (4 Class 0, 4 Class 1), Right (4 Class 0, 4 Class 1)
```

What is the Entropy Information Gain of Split 1 minus the Entropy Information Gain of Split 2? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1`

#### Explanations:
- Split 1 creates two completely pure leaves (`H_L = 0`, `H_R = 0`), so `Weighted Entropy = 0` and `IG(Split 1) = 1.0 - 0.0 = 1.0`.
- Split 2 keeps both children 50/50 (`H_L = 1.0`, `H_R = 1.0`), so `Weighted Entropy = 1.0` and `IG(Split 2) = 1.0 - 1.0 = 0.0`.
- Difference: `1.0 - 0.0 = 1`.

</details>

---

### 106. Question

```rust
Worked Example from gini.md:
Parent: 10 students (6 Passed, 4 Failed)
- Left child:  6 students (4 Passed, 2 Failed)
- Right child: 4 students (2 Passed, 2 Failed)
```

Which statements match the exact quantitative calculations for this split?

- [ ] **A.** Parent Gini is `0.48` (`1 - (0.6² + 0.4²)`).
- [ ] **B.** Left child Gini is `0.4444` (`4/9`) and Right child Gini is `0.50`.
- [ ] **C.** Weighted Gini is `(6/10)(0.4444) + (4/10)(0.50) = 0.4667`.
- [ ] **D.** Gini Gain is `0.48 - 0.4667 = 0.1333`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - (0.36 + 0.16) = 0.48`.
- **Option B (Correct):** `1 - ((4/6)² + (2/6)²) = 1 - 20/36 = 16/36 = 0.4444`; `1 - (0.5² + 0.5²) = 0.50`.
- **Option C (Correct):** `0.6 × (4/9) + 0.4 × 0.5 = 0.2667 + 0.2000 = 0.4667`.
- **Option D (Incorrect):** `0.48 - 0.4667 = 0.0133` (not `0.1333`, which is off by a factor of 10!).

</details>

---

### 107. Question

```rust
Breast Cancer Root Split (from Notes):
Parent (N = 455): 283 Benign, 172 Malignant -> Gini(root) ≈ 0.470
Left   (N = 303): 276 Benign, 27 Malignant  -> Gini(left) ≈ 0.162
Right  (N = 152):   7 Benign, 145 Malignant -> Gini(right) ≈ 0.088
```

Using the rounded values shown above, what are the Weighted Gini and Information Gain of this root split?

- [ ] **A.** Weighted Gini = `0.125`, Information Gain = `0.345`
- [ ] **B.** Weighted Gini = `0.137`, Information Gain = `0.333`
- [ ] **C.** Weighted Gini = `0.333`, Information Gain = `0.137`
- [ ] **D.** Weighted Gini = `0.250`, Information Gain = `0.220`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.125` is the unweighted average `(0.162 + 0.088) / 2`.
- **Option B (Correct):** `Weighted Gini = (303 × 0.162 + 152 × 0.088) / 455 = (49.086 + 13.376) / 455 ≈ 0.137`. `Information Gain = 0.470 - 0.137 = 0.333`.
- **Option C (Incorrect):** This reverses Weighted Gini and Information Gain.
- **Option D (Incorrect):** Neither weighted Gini nor gain equals `0.250`.

</details>

---

### 108. Question

```rust
Regression Tree Node Split:
Parent y values: [4, 6, 8, 18, 20, 22]  (mean = 13)
Split produces:
- Left child y:  [4, 6, 8]   (mean = 6)
- Right child y: [18, 20, 22] (mean = 20)
```

What is the Weighted MSE of the two child nodes after this split?

- [ ] **A.** `2.6667`
- [ ] **B.** `51.6667`
- [ ] **C.** `49.0000`
- [ ] **D.** `8.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `MSE_left = ((4-6)² + (6-6)² + (8-6)²) / 3 = (4 + 0 + 4) / 3 = 8/3 ≈ 2.6667`. `MSE_right = ((18-20)² + (20-20)² + (22-20)²) / 3 = 8/3 ≈ 2.6667`. `Weighted MSE = (3/6)(8/3) + (3/6)(8/3) = 8/3 ≈ 2.6667`.
- **Option B (Incorrect):** `51.6667` (`310 / 6`) is the *parent* MSE before splitting!
- **Option C (Incorrect):** `49.0000` (`51.6667 - 2.6667`) is the MSE *reduction*, not the weighted child MSE.
- **Option D (Incorrect):** `8.0` is the sum of squared errors in one child before dividing by `3`.

</details>

---

### 109. Question

```rust
Binary Decision Tree Bounds:
Suppose a binary Decision Tree has `max_depth = 4`.
```

What are the maximum possible number of leaf nodes and maximum total number of nodes (root + internal + leaves) in a depth-4 binary tree?

- [ ] **A.** Max leaves = `8`, max total nodes = `15`
- [ ] **B.** Max leaves = `16`, max total nodes = `31`
- [ ] **C.** Max leaves = `16`, max total nodes = `32`
- [ ] **D.** Max leaves = `32`, max total nodes = `63`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `8` leaves and `15` total nodes correspond to `max_depth = 3`.
- **Option B (Correct):** At `d = 4`, maximum leaves = `2⁴ = 16`, and maximum total nodes = `2^(4+1) - 1 = 32 - 1 = 31` (`1 + 2 + 4 + 8 + 16 = 31`).
- **Option C (Incorrect):** A binary tree with `16` leaves always has `2 × 16 - 1 = 31` nodes (an odd number), never `32`.
- **Option D (Incorrect):** `32` leaves and `63` nodes correspond to `max_depth = 5`.

</details>

---

### 110. Question

```rust
Node Eligibility Check:
A training node contains 14 samples.
Hyperparameters: min_samples_split = 15, min_samples_leaf = 4.
```

How many candidate split thresholds at this 14-sample node are eligible to be executed? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0`

#### Explanations:
- Before any candidate threshold is evaluated, Scikit-learn checks `n_node_samples >= min_samples_split`.
- Here `14 < 15`, so the node is ineligible to split regardless of its class impurity or `min_samples_leaf`.
- Thus `0` candidate splits can be executed; the node immediately becomes a leaf.

</details>

---

### 111. Question

```rust
Dataset Dimensions & Split Sizes:
1. Loan dataset: 300 total rows -> 240 train rows, 60 test rows
2. Breast Cancer dataset: 569 total rows -> test_size=0.2
3. Iris dataset: 150 total rows -> test_size=0.2
```

Which statements about the train/test sample counts across these three datasets are true?

- [ ] **A.** The Loan dataset uses an 80/20 split (`240 / 300 = 0.80` train, `60 / 300 = 0.20` test).
- [ ] **B.** On Breast Cancer with `test_size=0.2`, `X_train` has `455` rows and `X_test` has `114` rows.
- [ ] **C.** On Iris with `test_size=0.2`, `X_train` has `120` rows and `X_test` has `30` rows.
- [ ] **D.** All three datasets have the same number of input features (`30`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `240 / 300 = 80%` train and `60 / 300 = 20%` test.
- **Option B (Correct):** `569 × 0.2 = 113.8`, which Scikit-learn rounds up to `114` test rows and `455` train rows.
- **Option C (Correct):** `150 × 0.2 = 30` test rows and `120` train rows.
- **Option D (Incorrect):** Loan has 4 features, Iris has 4 features, and Breast Cancer has 30 features.

</details>

---

### 112. Question

```rust
Comparing Three Candidate Splits on a 20-Sample Node (12 Pos, 8 Neg -> Parent Gini = 0.48):
- Split A: Left (12 Pos, 0 Neg), Right (0 Pos, 8 Neg)
- Split B: Left (10 Pos, 2 Neg), Right (2 Pos, 6 Neg)
- Split C: Left (8 Pos, 4 Neg),  Right (4 Pos, 4 Neg)
```

Which statements accurately rank and quantify these three splits?

- [ ] **A.** Split A has Weighted Gini = `0.0000` and Information Gain = `0.4800` (best split).
- [ ] **B.** Split B has Weighted Gini = `0.3167` and Information Gain = `0.1633`.
- [ ] **C.** Split C has Weighted Gini = `0.4667` and Information Gain = `0.0133` (worst split).
- [ ] **D.** Split C beats Split B because Split C's right child has exact 50/50 class balance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both children in Split A are pure (`G_L = 0`, `G_R = 0`), giving Weighted Gini `0.0` and full Gain `0.48`.
- **Option B (Correct):** `G_L = 1 - ((10/12)² + (2/12)²) = 40/144 = 5/18 ≈ 0.2778`; `G_R = 1 - ((2/8)² + (6/8)²) = 0.375`. Weighted = `(12/20)(5/18) + (8/20)(0.375) = 1/6 + 0.15 = 0.3167`; Gain = `0.48 - 0.3167 = 0.1633`.
- **Option C (Correct):** `G_L = 1 - ((8/12)² + (4/12)²) = 4/9 ≈ 0.4444`; `G_R = 0.5`. Weighted = `0.6(4/9) + 0.4(0.5) = 0.4667`; Gain = `0.48 - 0.4667 = 0.0133`.
- **Option D (Incorrect):** A 50/50 child is maximally impure (`0.50`), making Split C the worst of the three.

</details>

---

### 113. Question

```rust
Leaf Count vs Internal Node Count:
A trained DecisionTreeClassifier has 17 terminal leaf nodes (every internal node splits into exactly 2 children).
```

How many internal decision nodes (including the root) and how many total nodes does this tree have?

- [ ] **A.** `16` internal nodes, `33` total nodes
- [ ] **B.** `17` internal nodes, `34` total nodes
- [ ] **C.** `18` internal nodes, `35` total nodes
- [ ] **D.** `8` internal nodes, `25` total nodes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In any full binary tree, `n_internal = n_leaves - 1 = 17 - 1 = 16`, and `total_nodes = n_internal + n_leaves = 16 + 17 = 33` (or `2 × 17 - 1 = 33`).
- **Option B (Incorrect):** A non-empty full binary tree always has an odd number of total nodes, never `34`.
- **Option C (Incorrect):** `n_internal` is `n_leaves - 1`, not `n_leaves + 1`.
- **Option D (Incorrect):** `8 + 17 = 25` violates the binary tree invariant `n_internal = n_leaves - 1`.

</details>

---

### 114. Question

```rust
Iris Root Split (120 training samples):
Parent: [40 Setosa, 41 Versicolor, 39 Virginica] -> Gini = 0.6665
Root split: petal length <= 2.45
- Left child:  [40 Setosa, 0 Versicolor, 0 Virginica] (n = 40)
- Right child: [0 Setosa, 41 Versicolor, 39 Virginica] (n = 80)
```

What is the Information Gain (Gini reduction) of the Iris root split rounded to 4 decimal places?

- [ ] **A.** `0.1668`
- [ ] **B.** `0.3334`
- [ ] **C.** `0.4997`
- [ ] **D.** `0.6665`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.6665 - 0.4997 = 0.1668` forgets to multiply `Gini(right)` by `80 / 120`.
- **Option B (Correct):** `Gini_L = 0.0`. `Gini_R = 1 - ((41/80)² + (39/80)²) = 1 - (3202 / 6400) = 3198 / 6400 ≈ 0.4997`. `Weighted Gini = (40/120)(0) + (80/120)(0.4996875) = 0.3331`. `Information Gain = 0.6665 - 0.3331 = 0.3334`.
- **Option C (Incorrect):** `0.4997` is `Gini(right)`, not the Information Gain.
- **Option D (Incorrect):** `0.6665` is `Gini(parent)`, which would only equal the gain if both children were pure.

</details>

---

### 115. Question

```rust
Pre-Read Accuracy Comparison:
In the 60-sample loan test set:
- At max_depth = 3: test_acc = 0.6333
- At max_depth = 5: test_acc = 0.5667
```

Approximately how many fewer test applicants did `max_depth = 5` classify correctly compared to `max_depth = 3` out of the 60 test samples? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- At `max_depth = 3`: `0.6333 × 60 ≈ 38` correct test predictions (`38 / 60 = 0.63333...`).
- At `max_depth = 5`: `0.5667 × 60 ≈ 34` correct test predictions (`34 / 60 = 0.56667...`).
- Difference: `38 - 34 = 4` fewer correct test predictions.

</details>

---

### 116. Question

```rust
Feature Importance Calculation on a 2-Feature Tree (N = 100 samples):
- Node 0 (Root, N=100, Gini=0.50) splits on Feature 0 into:
    Left  (N=60, Gini=0.25)
    Right (N=40, Gini=0.25)
- Left child (N=60, Gini=0.25) splits on Feature 1 into two pure leaves (Gini=0.0, Gini=0.0).
- Right child (N=40, Gini=0.25) does not split further (leaf).
```

What are the normalized Scikit-learn `feature_importances_` for `[Feature 0, Feature 1]`?

- [ ] **A.** `[0.625, 0.375]`
- [ ] **B.** `[0.500, 0.500]`
- [ ] **C.** `[0.250, 0.150]`
- [ ] **D.** `[0.750, 0.250]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Weighted impurity decrease at Node 0 (Feature 0) = `(100/100)·0.50 - (60/100)·0.25 - (40/100)·0.25 = 0.50 - 0.15 - 0.10 = 0.25`. Weighted impurity decrease at Left child (Feature 1) = `(60/100)·0.25 - 0 - 0 = 0.15`. Total decrease = `0.25 + 0.15 = 0.40`. Normalizing: `Feature 0 = 0.25 / 0.40 = 0.625`, `Feature 1 = 0.15 / 0.40 = 0.375` (`0.625 + 0.375 = 1.0`).
- **Option B (Incorrect):** Each feature split once, but Node 0 impacted 100 samples (`0.25` decrease) while Node 1 impacted 60 samples (`0.15` decrease).
- **Option C (Incorrect):** `[0.250, 0.150]` are the *unnormalized* weighted reductions (summing to `0.40`, not `1.0`).
- **Option D (Incorrect):** `0.25 / 0.40 = 0.625`, not `0.750`.

</details>

---

### 117. Question

```rust
Loan Tree Node Counts Check:
Root Node 0: n_node_samples = 240, proportions = [[0.37916667, 0.62083333]]
```

Which statements accurately recover the underlying integer class counts at Node 0?

- [ ] **A.** Class 0 (Rejected) has `round(240 × 0.37916667) = 91` samples.
- [ ] **B.** Class 1 (Approved) has `round(240 × 0.62083333) = 149` samples.
- [ ] **C.** Exact root Gini from integer counts is `1 - ((91/240)² + (149/240)²) = 0.4707986111...`.
- [ ] **D.** The training split must have had `60` samples because `240 / 4 = 60`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `240 × 0.37916667 = 91.0000008 → 91`.
- **Option B (Correct):** `240 × 0.62083333 = 148.9999992 → 149` (`91 + 149 = 240`).
- **Option C (Correct):** Matches `tree.tree_.impurity[0]` (`0.4707986111111111`) from the Pre-Read exactly.
- **Option D (Incorrect):** `240` is the training set size itself (80% of 300), while `60` is the test set size.

</details>

---

### 118. Question

```rust
4-Class Balanced Node:
20 samples: 5 Class A, 5 Class B, 5 Class C, 5 Class D.
```

What are the exact Entropy (in bits) and Gini impurity of this balanced 4-class node?

- [ ] **A.** Entropy = `2.0` bits, Gini = `0.75`
- [ ] **B.** Entropy = `1.0` bit, Gini = `0.50`
- [ ] **C.** Entropy = `4.0` bits, Gini = `0.25`
- [ ] **D.** Entropy = `1.5` bits, Gini = `0.6667`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each class has `pᵢ = 5/20 = 0.25 = 1/4`. `Entropy = -4 × (1/4) × log₂(1/4) = -(-2) = 2.0` bits. `Gini = 1 - 4 × (0.25)² = 1 - 0.25 = 0.75`.
- **Option B (Incorrect):** `1.0` bit and `0.50` Gini apply to 2 balanced classes, not 4.
- **Option C (Incorrect):** Entropy of `K` balanced classes is `log₂(K) = 2`, not `K = 4`.
- **Option D (Incorrect):** `0.6667` applies to 3 balanced classes.

</details>

---

### 119. Question

```rust
Candidate Split Eligibility Under Joint Constraints:
Node has 30 samples (15 Class 0, 15 Class 1).
Hyperparameters: min_samples_split = 20, min_samples_leaf = 8.
Candidate splits on feature X:
- T₁: Left = 5 samples,  Right = 25 samples
- T₂: Left = 8 samples,  Right = 22 samples
- T₃: Left = 14 samples, Right = 16 samples
- T₄: Left = 24 samples, Right = 6 samples
```

Which candidate thresholds pass BOTH `min_samples_split=20` and `min_samples_leaf=8`?

- [ ] **A.** `T₂` and `T₃`
- [ ] **B.** `T₁`, `T₂`, `T₃`, and `T₄`
- [ ] **C.** `T₃` only
- [ ] **D.** `T₁` and `T₄`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The parent has `30 >= 20`, so it passes `min_samples_split`. Now both children must have `>= 8` (`min_samples_leaf=8`): `T₁` fails (`5 < 8`), `T₂` passes (`8 >= 8` and `22 >= 8`), `T₃` passes (`14 >= 8` and `16 >= 8`), and `T₄` fails (`6 < 8`).
- **Option B (Incorrect):** `T₁` and `T₄` violate `min_samples_leaf=8`.
- **Option C (Incorrect):** `T₂` has `min(8, 22) = 8 >= 8`, so `T₂` is also eligible.
- **Option D (Incorrect):** `T₁` and `T₄` are the exact two invalid splits.

</details>

---

### 120. Question

```rust
Regression Tree MSE Reduction:
Node y values: [2, 4, 6, 14, 16] (N = 5, mean = 8.4, MSE = 31.04)
Split creates:
- Left child:  [2, 4, 6]  (N = 3, mean = 4)
- Right child: [14, 16]   (N = 2, mean = 15)
```

What is the exact Weighted MSE of the children and the MSE reduction achieved by this split?

- [ ] **A.** Weighted MSE = `2.00`, MSE reduction = `29.04`
- [ ] **B.** Weighted MSE = `1.8333`, MSE reduction = `29.2067`
- [ ] **C.** Weighted MSE = `3.6667`, MSE reduction = `27.3733`
- [ ] **D.** Weighted MSE = `29.04`, MSE reduction = `2.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `MSE_L = ((2-4)² + (4-4)² + (6-4)²) / 3 = (4 + 0 + 4) / 3 = 8/3`. `MSE_R = ((14-15)² + (16-15)²) / 2 = (1 + 1) / 2 = 1.0`. `Weighted MSE = (3/5)(8/3) + (2/5)(1.0) = 1.6 + 0.4 = 2.00`. `MSE reduction = 31.04 - 2.00 = 29.04`.
- **Option B (Incorrect):** `1.8333` is the unweighted average `(2.6667 + 1.0) / 2`.
- **Option C (Incorrect):** `3.6667` is `MSE_L + MSE_R` without sample weights.
- **Option D (Incorrect):** This swaps Weighted MSE and MSE reduction.

</details>

---

### 121. Question

```rust
Multi-Concept Synthesis — Breast Cancer vs Iris Workflows:
- Iris: 150 rows, 4 features, 3 classes, max_depth=3 -> test_acc = 1.0000
- Breast Cancer: 569 rows, 30 features, 2 classes, max_depth=None -> train_acc = 1.0000, test_acc = 0.9035
```

Which statements accurately synthesize why `max_depth=3` hit 100% test accuracy on Iris while `max_depth=None` overfit on Breast Cancer?

- [ ] **A.** Iris has only 4 well-separated features where `petal length` and `petal width` cleanly partition the 3 species within 3 levels (`5` leaves), whereas Breast Cancer has 30 overlapping continuous measurements where growing unpruned (`~21–22` leaves) memorizes training noise.
- [ ] **B.** Reaching `train_acc = 1.0000` on Breast Cancer guarantees better generalization than `max_depth=3`, even if test accuracy drops.
- [ ] **C.** In both datasets, `train_test_split(..., test_size=0.2)` holds out 20% of samples strictly for unseen evaluation.
- [ ] **D.** Feature scaling is unnecessary for both Iris and Breast Cancer Decision Trees.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Iris's petal features separate cleanly in 3 splits, whereas Breast Cancer's 30 features invite deep memorization when `max_depth=None`.
- **Option B (Incorrect):** `train_acc = 1.0000` with lower test accuracy is the classic trap of overfitting, never a guarantee of superior generalization.
- **Option C (Correct):** Both pipelines reserve 20% (`30` Iris rows, `114` Breast Cancer rows) for test evaluation.
- **Option D (Correct):** Threshold comparisons are scale-invariant in both 4-feature and 30-feature trees.

</details>

---

### 122. Question

```rust
Entropy Information Gain Calculation:
Parent Node: 12 samples (9 Class 1, 3 Class 0) -> Entropy ≈ 0.8113 bits
Split creates:
- Left child:  6 samples (6 Class 1, 0 Class 0)
- Right child: 6 samples (3 Class 1, 3 Class 0)
```

What is the Weighted Entropy of the children, and what is the Information Gain?

- [ ] **A.** Weighted Entropy = `0.5000`, Information Gain = `0.3113`
- [ ] **B.** Weighted Entropy = `0.3113`, Information Gain = `0.5000`
- [ ] **C.** Weighted Entropy = `1.0000`, Information Gain = `-0.1887`
- [ ] **D.** Weighted Entropy = `0.0000`, Information Gain = `0.8113`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `H_L = 0.0` (pure: 6/6 Class 1). `H_R = 1.0` bit (50/50 split: 3 vs 3). `Weighted Entropy = (6/12)(0.0) + (6/12)(1.0) = 0.5000`. `Information Gain = 0.8113 - 0.5000 = 0.3113` bits.
- **Option B (Incorrect):** Swaps Weighted Entropy and Information Gain.
- **Option C (Incorrect):** `1.0` is only `H_R`, ignoring the pure left child.
- **Option D (Incorrect):** `0.0` ignores the impure right child.

</details>

---

### 123. Question

```rust
Depth-2 Regression Tree Trace:
X = [[1], [2], [3], [4], [5], [6], [7], [8]]
y = [10.0, 10.0, 14.0, 14.0, 30.0, 30.0, 50.0, 50.0]
Model: DecisionTreeRegressor(max_depth=2, random_state=0).fit(X, y)
```

What is the exact MSE of the root node (before any split) across all 8 values of `y`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `248`

#### Explanations:
- Mean of `y`: `(10 + 10 + 14 + 14 + 30 + 30 + 50 + 50) / 8 = 208 / 8 = 26.0`.
- Squared deviations from `26`:
  - `10 - 26 = -16` -> `(-16)² = 256` (appears 2 times -> `512`)
  - `14 - 26 = -12` -> `(-12)² = 144` (appears 2 times -> `288`)
  - `30 - 26 = +4` -> `4² = 16` (appears 2 times -> `32`)
  - `50 - 26 = +24` -> `24² = 576` (appears 2 times -> `1152`)
- Sum of squared deviations = `512 + 288 + 32 + 1152 = 1984`.
- `MSE(root) = 1984 / 8 = 248`.

</details>

---

### 124. Question

```rust
Multi-Concept Synthesis — Node Purity & Hyperparameters:
Suppose a DecisionTreeClassifier is trained with `max_depth=3, min_samples_split=10, random_state=42`.
```

Which statements about the finished tree's properties are ALWAYS guaranteed to hold?

- [ ] **A.** `tree.get_depth() <= 3` and `tree.get_n_leaves() <= 8`.
- [ ] **B.** Every non-leaf (decision) node in the trained tree had at least `10` training samples before splitting.
- [ ] **C.** Every leaf node in the trained tree must have `Gini = 0.0`.
- [ ] **D.** Provided at least one split occurred, `sum(tree.feature_importances_)` equals `1.0` (up to floating-point rounding).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Depth cannot exceed `max_depth = 3`, and a binary tree of depth `<= 3` has at most `2³ = 8` leaves.
- **Option B (Correct):** `min_samples_split=10` guarantees no node with `< 10` samples was split.
- **Option C (Incorrect):** Stopping early due to `max_depth=3` or `min_samples_split=10` frequently leaves impure leaf nodes (`Gini > 0`).
- **Option D (Correct):** Normalized feature importances always sum to `1.0` whenever the tree contains at least one split.

</details>

---

### 125. Question

```rust
Multi-Concept Synthesis — Complete Tree Accounting:
A binary DecisionTreeClassifier (`max_depth=4`, `min_samples_split=2`) stops growing early and produces `11` leaf nodes.
```

What is the exact total number of nodes (`tree_.node_count`) in this trained tree? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21`

#### Explanations:
- Every split in a binary Decision Tree replaces 1 leaf with 2 new leaves (net +1 leaf and +2 total nodes per internal split).
- Starting from 1 root node, reaching `11` leaves requires `11 - 1 = 10` internal decision nodes.
- Total nodes = `10` internal nodes + `11` leaf nodes = `21` (`2 × 11 - 1 = 21`).

</details>
