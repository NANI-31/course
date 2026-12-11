# Random Forest Objective Test — Set 01

**Focus:** Ensemble Learning Fundamentals, Majority Voting & Decision Tree vs. Random Forest (Questions 1–10)

---

### 1. Question

A Random Forest classifier containing 7 individual Decision Trees evaluates a new Iris flower measurement. The 7 trees output the following individual class votes:

```rust
Tree 1 → Setosa
Tree 2 → Versicolor
Tree 3 → Setosa
Tree 4 → Virginica
Tree 5 → Setosa
Tree 6 → Versicolor
Tree 7 → Setosa
```

Under majority voting, what final species does the Random Forest predict, and why?

- [ ] **A.** Versicolor, because it is the alphabetically middle species among the three classes that received votes.
- [ ] **B.** Setosa, because it received 4 out of 7 votes, winning the majority across the ensemble.
- [ ] **C.** Virginica, because rare minority votes receive higher weight in a Random Forest.
- [ ] **D.** An average of the three species strings, because Random Forest always averages outputs numerically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Alphabetic ordering of class labels has no effect on Random Forest predictions; Versicolor received only 2 of the 7 votes.
- **Option B (Correct):** In conceptual majority voting for classification, each tree casts a vote for a class label and the forest selects the class with the most votes. Here, Setosa wins 4 votes against 2 for Versicolor and 1 for Virginica.
- **Option C (Incorrect):** Trees in a standard Random Forest are combined democratically with equal weight; minority votes are not upweighted to override the majority.
- **Option D (Incorrect):** Numeric averaging is how a Random Forest *regressor* combines continuous predictions. A *classifier* aggregates discrete class votes (or averaged class probabilities).

</details>

---

### 2. Question

A real-estate data scientist trains a `RandomForestRegressor` with 5 Decision Trees to predict home sale prices (in thousands of USD). For a newly listed property, the 5 trees output the following individual estimates:

| Tree | Predicted Price (thousands USD) |
| :--- | :---: |
| Tree 1 | `310` |
| Tree 2 | `340` |
| Tree 3 | `325` |
| Tree 4 | `360` |
| Tree 5 | `315` |

What final price does the Random Forest regressor output, and by what aggregation rule?

- [ ] **A.** `325` thousand USD, because Random Forest regression always returns the median tree prediction.
- [ ] **B.** `360` thousand USD, because the ensemble selects the maximum tree prediction to avoid underestimating prices.
- [ ] **C.** `330` thousand USD, because Random Forest regression computes the arithmetic mean of all individual tree predictions.
- [ ] **D.** No single number can be produced, because Random Forests only support categorical majority voting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Standard `RandomForestRegressor` averages tree outputs using the arithmetic mean, not the median (`325` is the sorted middle value, not the mean).
- **Option B (Incorrect):** Taking the maximum prediction (`360`) would amplify upward noise from an extreme tree rather than stabilizing predictions.
- **Option C (Correct):** For regression tasks, a Random Forest averages the numeric predictions from all trees: `(310 + 340 + 325 + 360 + 315) / 5 = 1650 / 5 = 330` thousand USD.
- **Option D (Incorrect):** Random Forests handle both classification (`RandomForestClassifier`) and continuous regression (`RandomForestRegressor`).

</details>

---

### 3. Question

An ML engineer compares a single deep `DecisionTreeClassifier` against a 100-tree `RandomForestClassifier` trained on the same tabular customer-churn dataset.

Which two statements accurately describe the differences between these two models?

- [ ] **A.** A single unpruned Decision Tree is prone to high variance and overfitting training noise, whereas a Random Forest reduces variance by combining many diverse trees.
- [ ] **B.** A Random Forest requires only one split per feature, so it always runs faster and uses less memory than a single Decision Tree.
- [ ] **C.** A single Decision Tree cannot perform multi-class classification, whereas a Random Forest supports three or more classes.
- [ ] **D.** A single shallow Decision Tree is straightforward to inspect as human-readable if-then rules, whereas a 100-tree Random Forest trades direct rule readability for stronger generalization.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** Deep single trees easily memorize quirks in training data, causing predictions to fluctuate heavily if the training set changes slightly. Averaging/voting across many decorrelated trees cancels out individual errors and lowers variance.
- **Option B (Incorrect):** Building and storing 100 full trees takes significantly *more* computation and memory than building a single tree.
- **Option C (Incorrect):** Both `DecisionTreeClassifier` and `RandomForestClassifier` natively support binary and multi-class classification (such as the 3-class Iris dataset).
- **Option D (Correct):** Humans can easily trace a single shallow tree from root to leaf, but reading 100 separate trees is impractical; Random Forests rely on global summaries like `feature_importances_` instead of a single rule diagram.

</details>

---

### 4. Question

Two colleagues are contrasting ensemble architectures for a tabular credit-risk classification project:

```rust
Architecture X (Random Forest):
  Data ──┬──> Tree 1 (independent) ──┐
         ├──> Tree 2 (independent) ──┼──> Majority Vote → Prediction
         └──> Tree N (independent) ──┘

Architecture Y (Gradient Boosting):
  Data ──> Tree 1 ──> Residuals ──> Tree 2 ──> Residuals ──> ... ──> Tree N
```

Which statement correctly characterizes how Random Forest builds its ensemble?

- [ ] **A.** Random Forest is a parallel bagging-based ensemble where every tree is trained independently on randomized data and feature subsets, then combined at prediction time.
- [ ] **B.** Random Forest is a sequential boosting ensemble where Tree `k` is trained exclusively on the misclassified rows of Tree `k − 1`.
- [ ] **C.** Random Forest uses gradient descent to update the weights of Tree 1 after inspecting the errors of Tree 100.
- [ ] **D.** Random Forest trains one tree per target class and assigns each test row to the tree with the deepest leaf.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Random Forest extends bagging (parallel ensemble learning). Each tree is grown independently on its own bootstrap sample with random feature selection at splits, and all trees vote together at inference time.
- **Option B (Incorrect):** Training trees sequentially to focus on previous trees' errors describes boosting algorithms (such as AdaBoost or Gradient Boosting), not Random Forest.
- **Option C (Incorrect):** Random Forest does not perform gradient descent across trees, nor does Tree 100 backpropagate updates to Tree 1.
- **Option D (Incorrect):** Every tree in a `RandomForestClassifier` is trained to distinguish *all* target classes, not one tree per class.

</details>

---

### 5. Question

To illustrate why combining independent models improves accuracy, an instructor builds a toy ensemble of **3 completely independent** binary classifiers. Each individual classifier has an accuracy of `0.70` (`70%`) and makes an error with probability `0.30` (`30%`) on any unseen sample. The ensemble predicts the correct class whenever a majority (**at least 2 out of 3**) of the classifiers are correct.

What is the overall accuracy of this 3-classifier majority-vote ensemble?

- [ ] **A.** `0.343` (`34.3%`)
- [ ] **B.** `0.441` (`44.1%`)
- [ ] **C.** `0.700` (`70.0%`)
- [ ] **D.** `0.784` (`78.4%`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `0.70³ = 0.343` is only the probability that *all 3* classifiers are simultaneously correct; it omits the cases where exactly 2 of the 3 are correct.
- **Option B (Incorrect):** `3 × 0.70² × 0.30 = 0.441` is only the probability that *exactly 2* classifiers are correct; it omits the case where all 3 are correct.
- **Option C (Incorrect):** `0.700` is the accuracy of a single classifier. Because the 3 classifiers make independent errors, majority voting boosts ensemble accuracy above `70%`.
- **Option D (Correct):** The ensemble is right if either all 3 vote correctly or any 2 of the 3 vote correctly: `P(correct) = 0.70³ + 3 × 0.70² × 0.30 = 0.343 + 0.441 = 0.784` (`78.4%`), an `+8.4` percentage-point gain over a single model.

</details>

---

### 6. Question

A student implements a custom "forest" by training 100 identical deterministic Decision Trees on the exact same full training set `X_train, y_train` with all features considered at every split and zero randomness, then takes a majority vote across the 100 trees.

How will this 100-tree ensemble perform compared to a single Decision Tree trained on the same data?

- [ ] **A.** Its test accuracy will be roughly 10 times higher because 100 votes always suppress errors.
- [ ] **B.** Its variance will drop by a factor of `100` regardless of whether the trees differ.
- [ ] **C.** It will produce the exact same predictions and the exact same errors as a single Decision Tree, providing zero ensemble benefit.
- [ ] **D.** It will automatically switch to linear decision boundaries once `n_estimators` exceeds `50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Voting 100 identical copies of the same prediction cannot change any outcome — if Tree 1 is wrong on a sample, all 100 identical trees are wrong together.
- **Option B (Incorrect):** Variance reduction only occurs when base learners make *diverse*, imperfectly correlated errors. Perfectly identical trees have correlation `1.0`, yielding zero variance reduction.
- **Option C (Correct):** Ensemble learning relies on diversity. Without bootstrap sampling or random feature subsets (as in a true Random Forest), 100 deterministic trees on the same dataset are duplicates and behave identically to a single tree while wasting `100×` compute.
- **Option D (Incorrect):** Combining axis-aligned Decision Trees never turns the ensemble into a linear classifier; identical trees preserve the exact same piecewise-constant boundaries.

</details>

---

### 7. Question

A data science team is preparing a tabular dataset containing mixed numeric scales (`age` from `18` to `85`, `annual_income` from `25,000` to `450,000` USD) for a `RandomForestClassifier`.

Which two statements about Random Forest base learners and feature scaling are correct?

- [ ] **A.** A `RandomForestClassifier` mixes Decision Trees, Logistic Regression models, and K-Nearest Neighbors inside the same forest.
- [ ] **B.** Every base estimator inside a `RandomForestClassifier` is a Decision Tree (`DecisionTreeClassifier`).
- [ ] **C.** Because Decision Trees partition data using monotonic threshold splits (e.g., `annual_income ≤ 80000`), Random Forests do not require `StandardScaler` or `MinMaxScaler` for accurate splits.
- [ ] **D.** Random Forests require every input column to follow a strict Gaussian (normal) distribution before calling `.fit()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** Combining heterogeneous model families (e.g., Logistic Regression + KNN + Trees) is known as *stacking* or a *VotingClassifier*, not a Random Forest.
- **Option B (Correct):** A Random Forest is a homogeneous ensemble composed exclusively of Decision Trees.
- **Option C (Correct):** Tree splits depend only on the relative ordering of values within each feature, not Euclidean distances or gradient magnitudes. Rescaling `annual_income` by `1,000` simply shifts the split threshold proportionally without changing the partition.
- **Option D (Incorrect):** Decision Trees and Random Forests are non-parametric models and make no normality assumption about input features.

</details>

---

### 8. Question

From a bias–variance perspective, an ML textbook explains why Random Forests typically combine **deep, unpruned** Decision Trees rather than very shallow 1-split stumps.

What is the primary statistical effect of aggregating many diverse, deep Decision Trees in a Random Forest?

- [ ] **A.** Each deep tree has low bias and high variance; aggregating many decorrelated trees preserves low bias while substantially reducing overall variance.
- [ ] **B.** Aggregating deep trees increases variance dramatically while forcing bias to drop to exactly zero on unseen test data.
- [ ] **C.** Deep trees have high bias and zero variance, so Random Forest focuses purely on reducing bias through sequential boosting.
- [ ] **D.** Random Forest eliminates both irreducible noise and bias completely once `n_estimators ≥ 100`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unpruned trees flexibly capture complex nonlinear patterns (low bias) at the cost of high sensitivity to training noise (high variance). Averaging or voting across many diverse trees dramatically shrinks that variance while keeping bias nearly as low as a single deep tree.
- **Option B (Incorrect):** Combining diverse trees *reduces* variance rather than increasing it, and no model guarantees zero bias on unseen data.
- **Option C (Incorrect):** High bias / low variance describes shallow stumps (used in boosting), not deep unpruned trees; moreover, Random Forest is bagging-based, not sequential boosting.
- **Option D (Incorrect):** Irreducible noise inherent in the data-generating process can never be eliminated by any model, regardless of `n_estimators`.

</details>

---

### 9. Question

A healthcare analytics team compares two candidate models on a 25,000-patient triage dataset:

| Model | Test Accuracy | Training Time | Prediction Latency | Rule Transparency |
| :--- | :---: | :---: | :---: | :--- |
| Single Decision Tree (`max_depth=4`) | `81.2%` | `0.02 s` | Very Fast | One small printable flowchart |
| Random Forest (`n_estimators=500`) | `91.8%` | `4.10 s` | Moderate | Requires post-hoc importance / SHAP |

Which conclusion accurately captures the practical engineering trade-off shown in this comparison?

- [ ] **A.** The single Decision Tree must have been trained on corrupted labels because a single tree should always beat a Random Forest in accuracy.
- [ ] **B.** The Random Forest is always strictly superior on every operational criterion, including simplicity of human rule auditing and memory footprint.
- [ ] **C.** Increasing `max_depth=4` to `max_depth=50` on the single tree is guaranteed to beat the 500-tree Random Forest on unseen test patients.
- [ ] **D.** The Random Forest delivers a substantial accuracy gain (`+10.6` percentage points) and greater stability, at the cost of higher compute, larger model size, and reduced direct rule interpretability.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Random Forests routinely outperform single trees by wide margins on complex tabular datasets because they reduce overfitting variance and approximate smoother nonlinear boundaries.
- **Option B (Incorrect):** A 500-tree Random Forest is clearly heavier in training time, memory, and latency, and cannot be audited as a single flowchart like a depth-4 tree.
- **Option C (Incorrect):** Letting a single tree grow to `max_depth=50` typically causes severe overfitting to training noise, often *hurting* test accuracy rather than beating a 500-tree forest.
- **Option D (Correct):** This accurately summarizes the real-world trade-off: Random Forest achieves `+10.6` percentage points higher accuracy (`91.8% − 81.2%`) in exchange for higher runtime/memory cost and requiring feature-importance or SHAP explanations instead of one simple rule tree.

</details>

---

### 10. Question

Review the high-level Random Forest workflow diagram below:

```rust
                 Random Forest
                /      |      \
             Tree 1  Tree 2  Tree 3 ... Tree N
                \      |      /
                 \     |     /
                  Aggregation
                       ↓
                Final Prediction
```

Which three statements accurately describe this Random Forest architecture?

- [ ] **A.** For regression tasks, the aggregation step averages the numeric predictions from Trees 1 through `N`.
- [ ] **B.** Because Trees 1 through `N` do not depend on one another during training, they can be built concurrently across multiple CPU cores.
- [ ] **C.** Tree `N` cannot begin training until Tree `N − 1` finishes computing gradient errors on the training labels.
- [ ] **D.** Small changes to a handful of training rows are far less likely to destabilize the ensemble's predictions than they would a single Decision Tree.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** In `RandomForestRegressor`, each tree outputs a real number and the forest aggregates them by taking their arithmetic mean.
- **Option B (Correct):** Independent tree construction is a major engineering strength of Random Forests, enabling parallel training via `n_jobs=-1`.
- **Option C (Incorrect):** Sequential error dependency between consecutive trees is a hallmark of Gradient Boosting, not Random Forest.
- **Option D (Correct):** Because each row is omitted from roughly a third of the trees (via bootstrap sampling) and predictions are pooled across all `N` trees, minor dataset perturbations rarely flip the ensemble's output.

</details>

---
