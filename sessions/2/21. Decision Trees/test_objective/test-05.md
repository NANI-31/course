# Decision Trees Objective Test — Set 05

**Focus:** Overfitting vs. Underfitting, Train/Test Accuracy Gaps & Feature Count Effects (Questions 41–50)

---

### 41. Question

A machine learning engineer trains a default `DecisionTreeClassifier()` on a clinical diagnosis dataset and evaluates both splits:

```python
print(f"Train accuracy: {tree.score(X_train, y_train):.2f}")
print(f"Test accuracy:  {tree.score(X_test, y_test):.2f}")
```

Terminal output:

```rust
Train accuracy: 1.00
Test accuracy:  0.86
```

What does this accuracy gap most strongly indicate?

- [ ] **A.** The tree is underfitting, because `0.86` test accuracy is too high for a linear model.
- [ ] **B.** `train_test_split` must be buggy, because a `14%` gap between train and test accuracy cannot occur in a valid pipeline.
- [ ] **C.** Test accuracy is guaranteed to drop lower every time the exact same script is re-run.
- [ ] **D.** The tree has overfit the training data, memorizing training-specific patterns and noise that do not generalize cleanly to unseen test cases.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Underfitting occurs when a model performs poorly on *both* training and test sets; a perfect `1.00` training score rules out underfitting.
- **Option B (Incorrect):** A large train-vs-test gap (`1.00` vs `0.86`) is the textbook behavior of an unconstrained decision tree, not evidence of a broken train/test split.
- **Option C (Incorrect):** Retraining on the same fixed split does not cause accuracy to drift steadily downward across runs.
- **Option D (Correct):** Perfect `1.00` training accuracy paired with a noticeably lower `0.86` test accuracy is the classic signature of overfitting: the tree grew deep enough to memorize training quirks instead of generalizable rules.

</details>

---

### 42. Question

A data scientist sweeps `max_depth` on a credit-risk dataset and logs the following performance table:

| Model | `max_depth` | Train Accuracy | Test Accuracy |
| :---- | :---------- | :------------- | :------------ |
| Model 1 | `1` | `0.64` | `0.63` |
| Model 2 | `4` | `0.91` | `0.90` |
| Model 3 | `8` | `0.98` | `0.88` |
| Model 4 | `None` | `1.00` | `0.83` |

Which model exhibits classic underfitting, and why?

- [ ] **A.** Model 4 (`max_depth=None`), because it has the lowest gap between `1.00` and `1.00`.
- [ ] **B.** Model 1 (`max_depth=1`), because both training accuracy (`0.64`) and test accuracy (`0.63`) are low—a single-split decision stump is too simple to capture the underlying signal.
- [ ] **C.** Model 2 (`max_depth=4`), because its train accuracy (`0.91`) failed to reach `1.00`.
- [ ] **D.** Model 3 (`max_depth=8`), because its test accuracy dropped below `0.90`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Model 4 has the *largest* train–test gap (`1.00 − 0.83 = 0.17`), which is severe overfitting, not underfitting.
- **Option B (Correct):** Underfitting (high bias) appears when the model is overly constrained and fails to fit even the training data well (`0.64`), leaving both training and test accuracy far below what a well-tuned tree achieves (`0.90`).
- **Option C (Incorrect):** Model 2 achieves the highest test accuracy (`0.90`) with almost no train–test gap (`0.01`), representing the best-generalizing fit.
- **Option D (Incorrect):** Model 3's high training score (`0.98`) paired with a `0.10` drop on test (`0.88`) indicates the onset of overfitting, not underfitting.

</details>

---

### 43. Question

An analytics team evaluates four `max_depth` settings for a customer-churn `DecisionTreeClassifier` using a held-out validation set:

| `max_depth` | Train Accuracy | Validation Accuracy | Train–Val Gap |
| :---------- | :------------- | :------------------ | :------------ |
| `2` | `0.76` | `0.75` | `0.01` |
| `5` | `0.90` | `0.89` | `0.01` |
| `12` | `0.99` | `0.84` | `0.15` |
| `None` | `1.00` | `0.81` | `0.19` |

Which `max_depth` setting offers the best bias–variance tradeoff for deployment?

- [ ] **A.** `max_depth=2`, because it is the shallowest tree and has a `0.01` gap.
- [ ] **B.** `max_depth=None`, because it achieves `1.00` training accuracy.
- [ ] **C.** `max_depth=5`, because it achieves the highest validation accuracy (`0.89`) while preserving a tight `0.01` train–validation gap.
- [ ] **D.** `max_depth=12`, because it sits halfway between `0.99` and `0.81`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Although `max_depth=2` has a tiny gap, its validation accuracy (`0.75`) is `14` percentage points lower than `max_depth=5` (`0.89`), indicating underfitting.
- **Option B (Incorrect):** `max_depth=None` achieves the worst generalization (`0.81`) despite `1.00` training accuracy—a clear case of severe overfitting.
- **Option C (Correct):** `max_depth=5` hits the sweet spot of the bias–variance curve: enough depth to capture real churn patterns (`0.89` validation accuracy) without memorizing noise (`0.01` gap).
- **Option D (Incorrect):** At `max_depth=12`, validation accuracy has already degraded from `0.89` to `0.84` as the tree begins overfitting.

</details>

---

### 44. Question

Why does an unconstrained `DecisionTreeClassifier()` (default `max_depth=None`, `min_samples_leaf=1`) almost always reach `1.00` (`100%`) training accuracy on a dataset with continuous numeric features?

- [ ] **A.** Because it keeps splitting recursively until every leaf is pure (`Gini = 0.00`)—often creating tiny leaves holding just `1` or `2` training samples—effectively memorizing the entire training set, including label noise.
- [ ] **B.** Because scikit-learn artificially sets `train_score = 1.0` whenever `max_depth=None`.
- [ ] **C.** Because continuous numeric features are always linearly separable in high dimensions.
- [ ] **D.** Because Gini impurity forces the tree to discard misclassified training rows before computing accuracy.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without stopping constraints, CART continues partitioning any impure node until every leaf contains samples of a single class (unless two identical feature vectors carry conflicting labels). That memorizes training points and noise alike, pushing training accuracy to `1.00` while hurting test accuracy.
- **Option B (Incorrect):** `tree.score(X_train, y_train)` genuinely evaluates predictions on every training row; it is never hardcoded to `1.0`.
- **Option C (Incorrect):** Decision trees do not require linear separability; they carve out axis-aligned boxes around individual points.
- **Option D (Incorrect):** Decision trees never drop training rows when scoring accuracy.

</details>

---

### 45. Question

A biomedical data scientist trains an unconstrained `DecisionTreeClassifier()` on all `30` available tumor measurements and observes `1.00` training accuracy but `0.89` test accuracy (a `0.11` gap). She then retrains the classifier using only the `10` most clinically informative measurements and observes `0.96` training accuracy and `0.94` test accuracy (a `0.02` gap).

Why did reducing the feature count from `30` to `10` narrow the train–test gap and improve test accuracy?

- [ ] **A.** Because decision trees cannot mathematically compute Gini impurity when given more than `10` features.
- [ ] **B.** Because removing redundant or noisy measurements eliminated spurious split opportunities that previously let the deep tree memorize training-set idiosyncrasies, improving generalization to unseen patients.
- [ ] **C.** Because dropping `20` features forced the tree to switch from Gini impurity to Mean Squared Error.
- [ ] **D.** Because fewer features always guarantee `1.00` test accuracy on every dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** CART computes Gini impurity cleanly on `30`, `300`, or `3,000` features; the issue is statistical overfitting, not a computational limit.
- **Option B (Correct):** With `30` features—many correlated or noisy—greedy search finds chance splits deep in the tree that perfectly separate training points by accident. Restricting to the `10` core clinical features reduces spurious splits and narrows the overfitting gap (`0.11 → 0.02`) while lifting test accuracy (`0.89 → 0.94`).
- **Option C (Incorrect):** Changing the number of input features never alters the estimator's splitting criterion.
- **Option D (Incorrect):** Dropping *informative* features can hurt test accuracy (underfitting); reducing features helps specifically when it removes noisy or redundant split candidates.

</details>

---

### 46. Question

A baseline unconstrained decision tree produces `1.00` training accuracy and `0.85` test accuracy. An engineer applies feature selection and tree pruning to address this overfitting gap.

Which three outcomes after retraining would indicate that these changes genuinely reduced overfitting and improved generalization?

- [ ] **A.** Test accuracy rises (for example, from `0.85` to `0.92`) even though training accuracy dips slightly (for example, from `1.00` to `0.94`).
- [ ] **B.** Training accuracy collapses to `0.52` and test accuracy drops to `0.50`, eliminating the gap between them.
- [ ] **C.** The train–test accuracy gap shrinks substantially (for example, from `0.15` down to `0.02`) without degrading test performance.
- [ ] **D.** Tree depth and leaf count drop noticeably, so each leaf bases its prediction on a larger, more reliable group of training samples instead of single-sample noise pockets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Trading a modest drop in training accuracy (`1.00 → 0.94`) for a meaningful gain in unseen test accuracy (`0.85 → 0.92`) is the textbook definition of curing overfitting.
- **Option B (Incorrect):** Collapsing both train and test accuracy to near coin-flip levels (`0.52 / 0.50`) means the model was over-constrained into severe underfitting, not properly regularized.
- **Option C (Correct):** A much smaller train–test gap paired with strong test accuracy confirms that the learned rules generalize well beyond the training set.
- **Option D (Correct):** Fewer, larger leaves prevent the tree from fitting isolated outlier points and stabilize out-of-sample predictions.

</details>

---

### 47. Question

An analyst starts with a clean `200`-row binary classification dataset containing `5` strong predictive features. Before fitting an unconstrained `DecisionTreeClassifier()`, the analyst accidentally appends `40` extra columns filled with pure random Gaussian noise.

What is the most likely effect of these `40` noise columns on the unconstrained tree?

- [ ] **A.** Both training accuracy and test accuracy will improve because more features always give trees more information.
- [ ] **B.** Both training accuracy and test accuracy will remain completely unchanged because Gini impurity is mathematically immune to random noise columns.
- [ ] **C.** Training accuracy will drop to `0.50` while test accuracy stays at `0.95`.
- [ ] **D.** Training accuracy will remain at or near `1.00`, while test accuracy will degrade because greedy split search will occasionally pick chance impurity drops on the `40` random columns—especially in smaller deeper nodes—creating meaningless rules that fail on unseen data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Pure noise columns carry zero true predictive signal and cannot improve genuine generalization.
- **Option B (Incorrect):** In finite samples—especially inside smaller nodes deeper in the tree—testing `40` random columns across dozens of candidate thresholds virtually guarantees that a noise column will beat true features by pure chance.
- **Option C (Incorrect):** An unconstrained tree will still memorize the training set (`≈ 1.00`), not drop to `0.50` training accuracy.
- **Option D (Correct):** Adding many irrelevant features increases the risk of spurious greedy splits, inflating variance and widening the train–test overfitting gap.

</details>

---

### 48. Question

An ML engineer wants to stop a `DecisionTreeClassifier` from overfitting a noisy tabular dataset using scikit-learn's built-in regularization (pruning) hyperparameters.

Which two parameter adjustments help constrain tree complexity and reduce overfitting?

- [ ] **A.** Setting `max_depth=None` and `min_samples_leaf=1`.
- [ ] **B.** Increasing `min_samples_leaf` (for example, from `1` to `15`) so no leaf can be created around tiny outlier pockets.
- [ ] **C.** Decreasing `min_samples_split` down to `2` so even two-sample nodes can still be split.
- [ ] **D.** Capping `max_depth` (for example, `max_depth=5`) or setting positive cost-complexity pruning (`ccp_alpha > 0`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** `max_depth=None` and `min_samples_leaf=1` are the unconstrained defaults that allow maximum overfitting.
- **Option B (Correct):** Requiring at least `15` samples in every leaf prevents the tree from carving out hyper-specific single-row leaves for noise or outliers.
- **Option C (Incorrect):** `min_samples_split=2` is the least restrictive setting possible and encourages deep memorization.
- **Option D (Correct):** Limiting `max_depth` (pre-pruning) or increasing `ccp_alpha` (minimal cost-complexity post-pruning) directly curtails unnecessary branches that do not justify their complexity.

</details>

---

### 49. Question

A data scientist removes just `3%` of rows from a training dataset and refits an unconstrained `DecisionTreeClassifier()`. Surprisingly, the root split switches to a completely different feature, the downstream branches look dramatically different, and test accuracy swings noticeably across different random splits.

Which core property of deep, unconstrained decision trees explains this sensitivity?

- [ ] **A.** High variance: greedy top-down splits depend heavily on the exact training sample at the top of the tree, so small data perturbations near the root cascade downward and reshape the entire downstream tree.
- [ ] **B.** High bias: unconstrained trees are too rigid to adapt to changes in training data.
- [ ] **C.** Feature-scale distortion: removing `3%` of rows changes Euclidean distances between features.
- [ ] **D.** Label leakage: removing rows forces `DecisionTreeClassifier` to peek at `y_test`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Deep single decision trees are low-bias, high-variance estimators. Because every child split depends on all parent splits above it, a small perturbation that flips an early split alters every subset below it (which is why ensembles like Random Forests average many trees to tame variance).
- **Option B (Incorrect):** High bias describes overly simple models (like a depth-1 stump) that barely change across training samples, the opposite of what is observed here.
- **Option C (Incorrect):** Decision trees do not compute Euclidean distances.
- **Option D (Incorrect):** Removing training rows does not cause scikit-learn to access `y_test`.

</details>

---

### 50. Question

A team lead is preparing a short review sheet summarizing generalization behavior in `DecisionTreeClassifier` models.

Which two statements are accurate?

- [ ] **A.** As allowed tree depth increases, training accuracy monotonically rises (or stays flat), whereas test accuracy typically improves initially and then declines once the tree starts fitting training noise.
- [ ] **B.** Achieving `1.00` (`100%`) training accuracy proves that a decision tree has learned the true underlying boundary and will outperform every shallower tree on unseen data.
- [ ] **C.** When a dataset contains many noisy or redundant features, combining tree pruning (`max_depth`, `min_samples_leaf`) with selecting a focused subset of informative features helps close the train–test accuracy gap.
- [ ] **D.** Underfitting is diagnosed whenever training accuracy is `1.00` and test accuracy is `0.82`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Deeper trees strictly expand hypothesis capacity, so training accuracy never decreases with depth, while unseen test accuracy follows an inverted-U curve—rising out of underfitting, peaking at the optimal complexity, and falling into overfitting.
- **Option B (Incorrect):** `1.00` training accuracy on noisy real-world data is almost always a red flag for overfitting rather than proof of superior generalization.
- **Option C (Correct):** Both structural regularization (limiting depth/leaf size) and removing noisy split candidates directly curb variance and narrow the train–test gap.
- **Option D (Incorrect):** `1.00` train vs `0.82` test is the signature of **overfitting**, not underfitting.

</details>

---
