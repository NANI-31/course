# Mock Test — Random Forests & Ensemble Methods (125 Questions)

### 1. Question

A single decision tree is trained on a medical dataset with no depth limit. During training, it reaches a node with 20 observations (18 benign, 2 malignant) and splits on `gender == female` because one branch gets 18 benign / 0 malignant and the other gets 0 benign / 2 malignant.

Why does a decision tree take this split even though `gender` is not a generalizable medical predictor here?

- [ ] **A.** Decision trees use a greedy algorithm that maximizes immediate Gini impurity drop without lookahead
- [ ] **B.** Decision trees always prioritize categorical features over numerical features at deeper levels
- [ ] **C.** Decision trees automatically perform bootstrap resampling at every leaf node before stopping
- [ ] **D.** Decision trees require every leaf node to have a Gini impurity of exactly zero before halting

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A decision tree is a greedy learner that evaluates only the immediate Gini impurity reduction of candidate splits and picks the largest drop (here dropping Gini to 0 on both child nodes), even if the pattern is a dataset-specific quirk that fails to generalize.
- **Option B (Incorrect):** Trees evaluate all available features by impurity reduction rather than giving categorical features built-in priority over numerical ones.
- **Option C (Incorrect):** Single decision trees do not perform bootstrap resampling; bootstrap aggregation is introduced by bagging/Random Forests.
- **Option D (Incorrect):** A tree stops when no further impurity reduction is possible or stopping criteria (such as `max_depth` or `min_samples_leaf`) are triggered, not strictly because every leaf reaches Gini = 0.

</details>

---

### 2. Question

Consider how a greedy decision tree behaves as it continues growing without regularization constraints on training data.

Which statements accurately describe why unrestricted decision trees overfit? (Select all that apply)

- [ ] **A.** They continue splitting even when Gini impurity decreases by a tiny amount such as 0.03 to 0.02
- [ ] **B.** They optimize globally across all future tree depths before choosing the root split
- [ ] **C.** Deeper paths from root to leaf allow the tree to memorize noisy training patterns, yielding ~100% train accuracy but lower test accuracy
- [ ] **D.** They average predictions across multiple resampled subsets of rows, amplifying variance on the test set

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Because a decision tree is greedy, it accepts any split that lowers Gini impurity even marginally (e.g., 0.03 down to 0.02 or by 0.01), creating unnecessary branches.
- **Option B (Incorrect):** Decision trees do not plan ahead or perform global optimization across future depths; they only optimize the current split locally.
- **Option C (Correct):** Allowing long root-to-leaf paths lets the tree memorize training quirks, producing near-100% training accuracy while test accuracy degrades.
- **Option D (Incorrect):** Averaging across resampled subsets describes bagging/Random Forests, which reduces variance rather than describing a single unrestricted tree.

</details>

---

### 3. Question

A data scientist observes that a trained `DecisionTreeClassifier` has 100% training accuracy and 89% test accuracy. They consider either post-pruning the overgrown tree or setting `max_depth=4` before training.

Why is setting `max_depth` generally more practical than post-pruning an already-grown tree?

- [ ] **A.** Post-pruning requires retraining an ensemble of 100 trees, whereas `max_depth` trains only one tree
- [ ] **B.** Deciding which branches to cut back after a tree has grown large and complex is difficult, whereas `max_depth` prevents excessive depth from forming in the first place
- [ ] **C.** Setting `max_depth=4` guarantees that every leaf node will contain zero misclassified training samples
- [ ] **D.** Post-pruning is unsupported when the target variable is binary

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Post-pruning applies to a single grown tree, not an ensemble of 100 trees.
- **Option B (Correct):** As explained in the session notes, identifying which specific branches are unhelpful in a large overgrown tree is difficult, whereas pre-pruning with a hyperparameter like `max_depth` directly stops the tree from growing beyond the allowed depth.
- **Option C (Incorrect):** Limiting `max_depth` intentionally prevents memorizing every training sample, so leaves will typically still contain some mixed observations.
- **Option D (Incorrect):** Post-pruning techniques apply to binary and multiclass classification trees alike.

</details>

---

### 4. Question

In scikit-learn, hyperparameters allow the data scientist to control how aggressively a decision tree divides the training data.

Which hyperparameters directly restrict tree growth to prevent overfitting? (Select all that apply)

- [ ] **A.** `max_depth`
- [ ] **B.** `min_samples_split`
- [ ] **C.** `min_samples_leaf`
- [ ] **D.** `random_state`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `max_depth` caps the longest path from the root node to any leaf node.
- **Option B (Correct):** `min_samples_split` sets the minimum number of observations a node must have before it is allowed to split.
- **Option C (Correct):** `min_samples_leaf` sets the minimum number of observations a leaf node must contain after a split.
- **Option D (Incorrect):** `random_state` controls reproducibility of random sampling/tie-breaking; it does not constrain tree complexity or growth.

</details>

---

### 5. Question

Look at the train/test accuracy progression recorded while sweeping `max_depth` on a single `DecisionTreeClassifier`:

```rust
Depth 1: Train 60%, Test 50%
Depth 3: Train 90%, Test 85%
Depth 4: Train 95%, Test 87%
Depth 6+: Train increases toward 100%, Test decreases
```

What does the divergence starting beyond Depth 4 represent?

- [ ] **A.** Underfitting caused by insufficient tree capacity
- [ ] **B.** The overfitting region where the model memorizes training examples instead of generalizing
- [ ] **C.** Data leakage caused by `stratify=y` during `train_test_split`
- [ ] **D.** Convergence of Gini impurity to its theoretical maximum of 1.0

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Underfitting occurs at shallow depths (like Depth 1) where both train and test accuracy are low.
- **Option B (Correct):** Beyond the sweet spot (Depth 4 here), training accuracy continues rising toward 100% while test accuracy flattens or drops—the classic overfitting gap.
- **Option C (Incorrect):** `stratify=y` preserves class proportions across splits and does not cause overfitting or leakage.
- **Option D (Incorrect):** Maximum binary Gini impurity is 0.5 (not 1.0), and deeper trees reduce training Gini impurity toward 0 rather than increasing it.

</details>

---

### 6. Question

In a single decision tree leaf containing 265 observations where the malignant class dominates, the model outputs a predicted probability of `0.997` rather than `1.0`.

What does this probability output indicate about decision tree predictions?

- [ ] **A.** Predictions are probabilistic rather than 100% certain, reflecting a 0.3% chance of error in that leaf
- [ ] **B.** The model has failed to converge during gradient descent
- [ ] **C.** The tree must be pruned immediately because any probability below 1.0 indicates underfitting
- [ ] **D.** The leaf contains equal counts of benign and malignant observations

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A predicted probability of 0.997 reflects high confidence with a remaining 0.3% chance of error—predictions are never treated as 100% guaranteed certainty even in strongly dominated leaves.
- **Option B (Incorrect):** Decision trees are trained via greedy impurity-splitting, not gradient descent.
- **Option C (Incorrect):** Impure leaves with probabilities below 1.0 are normal and desirable when preventing overfitting.
- **Option D (Incorrect):** Equal class counts in a binary node would yield a 0.50 probability, not 0.997.

</details>

---

### 7. Question

Suppose you build a Random Forest using **bagging** alone (bootstrap sampling of rows) without **variable sampling** (feature subsets at each split).

What problem occurs when greedy trees are trained only on different bootstrap samples while still seeing all features at every split?

- [ ] **A.** Every tree becomes completely uncorrelated, causing test accuracy to drop to random guessing
- [ ] **B.** Greedy trees still tend to pick the same dominant predictor with the largest Gini drop at top splits, limiting tree diversity
- [ ] **C.** Bootstrap sampling prevents `DecisionTreeClassifier` from calculating Gini impurity
- [ ] **D.** Each tree can only train on a single row of the dataset

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Without feature subsampling, trees become *more* correlated (similar), not completely uncorrelated.
- **Option B (Correct):** As noted in the session materials, observation sampling alone is not enough diversity because greedy trees across different bags will still repeatedly select the same strongest feature at early splits.
- **Option C (Incorrect):** Gini impurity calculation works identically on bootstrapped datasets.
- **Option D (Incorrect):** Bootstrap samples draw multiple rows with replacement (typically matching the training set size or a large bag), not a single row.

</details>

---

### 8. Question

Which statement best captures the two sources of randomness combined in a Random Forest?

Select the correct equation/definition of a Random Forest.

- [ ] **A.** Random Forest = Post-pruning + Gradient Descent
- [ ] **B.** Random Forest = Bagging (bootstrap observation sampling) + Random variable (feature) sampling at each split
- [ ] **C.** Random Forest = Feature scaling + Logistic Regression voting
- [ ] **D.** Random Forest = Stratified train-test splitting + Single deep decision tree

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither post-pruning nor gradient descent defines the Random Forest algorithm.
- **Option B (Correct):** Random Forest combines bagging (each base tree trained on a bootstrap sample drawn with replacement) and variable sampling (each split considers only a random subset of features).
- **Option C (Incorrect):** Random Forests aggregate decision trees, not logistic regression models, and trees do not require feature scaling.
- **Option D (Incorrect):** Stratified splitting is a data-splitting practice, and Random Forest uses many trees rather than a single tree.

</details>

---

### 9. Question

During the construction of a single tree inside a `RandomForestClassifier`, how is variable (feature) sampling applied?

Choose every true statement about feature sampling in a Random Forest.

- [ ] **A.** A fresh random subset of features is sampled at every single split, not just once per tree
- [ ] **B.** Gini impurity is evaluated only on the features in that split's random subset
- [ ] **C.** An unsampled feature might have produced a larger Gini drop at that node, yet it is ignored for that split
- [ ] **D.** Once a feature is selected at the root split, it is permanently removed from all remaining trees in the forest

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At each individual split node, a new random subset of candidate features (`max_features`) is drawn independently.
- **Option B (Correct):** The split criterion (such as Gini impurity drop) is computed exclusively over the sampled subset of features for that split.
- **Option C (Correct):** Because excluded features are ignored at that split, a suboptimal feature from the sampled subset is chosen instead, creating structural diversity across trees.
- **Option D (Incorrect):** Features are never globally removed from other trees or future splits; they can be re-sampled at subsequent splits and in other trees.

</details>

---

### 10. Question

Consider the mental model of an ensemble as a panel of doctors giving independent opinions before a patient undergoes surgery.

Why does a Random Forest's majority vote typically outperform a single decision tree on unseen test data?

- [ ] **A.** Every tree in the forest is guaranteed to achieve 100% test accuracy individually
- [ ] **B.** Individual trees make different, partially uncorrelated errors due to bootstrap and feature sampling, so aggregating their votes averages out individual quirks
- [ ] **C.** Majority voting increases the variance of the final prediction so it fits training noise more closely
- [ ] **D.** The forest discards all trees except the one with the deepest root-to-leaf path

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Individual trees are intentionally imperfect (trained on partial/resampled views of rows and features) and frequently make mistakes on their own.
- **Option B (Correct):** Combining diverse base models via majority vote (classification) or averaging (regression) cancels out individual blind spots and reduces prediction variance.
- **Option C (Incorrect):** Ensembling reduces variance rather than increasing it.
- **Option D (Incorrect):** All `n_estimators` trees participate in the ensemble's vote; none are discarded.

</details>

---

### 11. Question

A student claims: *"In a Random Forest, every tree trains on the exact same rows and columns, and diversity comes solely from using a different random tie-breaker when two splits have identical Gini impurity."*

Why is this statement incorrect?

- [ ] **A.** Random Forests do not use decision trees as base estimators
- [ ] **B.** Each tree trains on a distinct bootstrap sample drawn with replacement and considers a distinct random subset of features at every split
- [ ] **C.** Random Forests split the training dataset into disjoint non-overlapping chunks without replacement, so no row can appear twice in any tree
- [ ] **D.** Scikit-learn forces every tree in `rf.estimators_` to have identical split thresholds when `random_state` is set

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decision trees are indeed the base estimators of a Random Forest.
- **Option B (Correct):** Deliberate diversity comes from both bootstrap row sampling (with replacement) and per-split random feature subsets—not from identical data with mere tie-breaking.
- **Option C (Incorrect):** Bootstrap sampling draws *with replacement*, meaning the same row can appear multiple times in one bag while other rows are left out.
- **Option D (Incorrect):** Setting `random_state` makes the sequence of *different* bootstrap samples and feature subsets reproducible across runs; it does not make the trees identical to one another.

</details>

---

### 12. Question

Look at the Pre-Read experiment sweeping `n_estimators` on the loan-approval dataset:

```rust
n_estimators=1:   train_acc=0.7083 test_acc=0.5333
n_estimators=5:   train_acc=0.8250 test_acc=0.5167
n_estimators=10:  train_acc=0.8792 test_acc=0.6000
n_estimators=50:  train_acc=0.9042 test_acc=0.5333
n_estimators=100: train_acc=0.9083 test_acc=0.6167
n_estimators=200: train_acc=0.8958 test_acc=0.6333
```

Which conclusions are supported by this output? (Select all that apply)

- [ ] **A.** Increasing `n_estimators` does not guarantee a strictly monotonic increase in test accuracy on a given dataset
- [ ] **B.** Performance gains exhibit diminishing returns and stabilize as `n_estimators` grows large, at the cost of extra training time
- [ ] **C.** `n_estimators=1` behaves like a single bootstrap-sampled decision tree
- [ ] **D.** Increasing `n_estimators` from 100 to 200 caused severe overfitting because training accuracy dropped from 0.9083 to 0.8958

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Notice that `n_estimators=50` scored 0.5333 on test accuracy, lower than `n_estimators=10` (0.6000), proving test accuracy can wobble non-monotonically.
- **Option B (Correct):** Larger forests generally stabilize prediction variance with diminishing accuracy returns while increasing compute/training time.
- **Option C (Correct):** With `n_estimators=1`, the forest builds only a single tree on one bootstrap sample with feature subsampling.
- **Option D (Incorrect):** A lower training accuracy (0.8958 vs 0.9083) paired with higher test accuracy (0.6333 vs 0.6167) reflects *better* generalization, not overfitting.

</details>

---

### 13. Question

In scikit-learn's `RandomForestClassifier`, what is the default value of `n_estimators`?

- [ ] **A.** `10`
- [ ] **B.** `50`
- [ ] **C.** `100`
- [ ] **D.** `200`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Older scikit-learn versions (< 0.22) used 10, but the current default covered in the notes and notebooks is 100.
- **Option B (Incorrect):** 50 is a tested value in tuning loops, not the default.
- **Option C (Correct):** Calling `RandomForestClassifier()` without arguments sets `n_estimators=100` by default.
- **Option D (Incorrect):** 200 is a tested value in the sweep, not the default.

</details>

---

### 14. Question

In scikit-learn's `RandomForestClassifier`, what is the default `max_features` setting?

- [ ] **A.** `'sqrt'`, which samples approximately √(total_features) features at each split
- [ ] **B.** `None`, which evaluates all features at every split
- [ ] **C.** `1`, which picks a single random feature at every split
- [ ] **D.** `0.5`, which always samples half of the total features

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By default, `RandomForestClassifier` uses `max_features='sqrt'`, considering √p features per split (e.g., for 30 features in Breast Cancer, √30 ≈ 5.48, which rounds/truncates to 5 features).
- **Option B (Incorrect):** `max_features=None` (all features) corresponds to pure bagging without variable subsampling, which is not the Random Forest default.
- **Option C (Incorrect):** Sampling 1 feature per split produces extremely randomized splits rather than the default √p rule.
- **Option D (Incorrect):** 0.5 is a fractional option, not the default for `RandomForestClassifier`.

</details>

---

### 15. Question

Compare `feature_importances_` computed by a `RandomForestClassifier` against `feature_importances_` from a single `DecisionTreeClassifier` trained on the same dataset.

Which statements are true about Random Forest `feature_importances_`? (Select all that apply)

- [ ] **A.** Each feature's importance is averaged across all trees in the forest
- [ ] **B.** The sum of `rf.feature_importances_` across all features equals `1.0` (up to floating-point rounding)
- [ ] **C.** Random Forest feature importances are generally more stable across random seeds than a single decision tree's importances
- [ ] **D.** Feature importances represent the exact correlation coefficient between each feature and the target

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Random Forest averages each feature's normalized impurity-reduction contribution across all `n_estimators` trees.
- **Option B (Correct):** As verified in the loan-approval and Iris examples, `rf.feature_importances_.sum()` equals `1.0`.
- **Option C (Correct):** Averaging over many trees reduces sensitivity to one tree's specific split choices or random seed shifts.
- **Option D (Incorrect):** Impurity-based feature importances measure normalized Gini/impurity reduction, not linear correlation coefficients.

</details>

---

### 16. Question

A bank is building a credit-scoring system where regulations require giving rejected loan applicants a clear, plain-language explanation of the exact decision path that led to their rejection.

Why might the team choose a shallow `DecisionTreeClassifier` over a 100-tree `RandomForestClassifier` despite the forest having higher test accuracy?

- [ ] **A.** A single decision tree cannot handle numerical features like `income` or `credit_score`
- [ ] **B.** A single decision tree provides one transparent root-to-leaf decision path, whereas explaining an aggregated vote across 100 trees is much harder
- [ ] **C.** Random Forests cannot output predicted class probabilities
- [ ] **D.** `RandomForestClassifier` cannot be saved to disk with `joblib`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decision trees naturally split on numerical features like `income` and `credit_score`.
- **Option B (Correct):** The Pre-Read highlights interpretability vs. performance: in regulated domains like loan approval, a single tree's exact root-to-leaf rules are directly traceable, whereas summarizing 100 voting trees is opaque.
- **Option C (Incorrect):** Random Forests support `predict_proba()` by averaging tree class probabilities.
- **Option D (Incorrect):** `RandomForestClassifier` models are routinely saved and loaded using `joblib.dump` and `joblib.load`.

</details>

---

### 17. Question

When deploying a trained scikit-learn `RandomForestClassifier` into a production web service, why is `joblib` preferred over Python's standard `pickle` module?

- [ ] **A.** `joblib` automatically retrains the forest on new incoming data upon loading
- [ ] **B.** `joblib` is optimized for objects containing large NumPy arrays (such as a forest's many trees), making it faster and more memory-efficient
- [ ] **C.** `pickle` strips out `feature_importances_` and `estimators_` during serialization
- [ ] **D.** `joblib` converts the Random Forest into a single decision tree for faster inference

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `joblib.load` restores the exact pre-fitted parameters without retraining.
- **Option B (Correct):** As highlighted in the Pre-Read, `joblib` is specifically optimized for Python objects holding large NumPy arrays, such as scikit-learn ensembles.
- **Option C (Incorrect):** `pickle` preserves attributes too, though less efficiently for large NumPy buffers.
- **Option D (Incorrect):** `joblib` preserves the exact 100-tree ensemble structure so predictions match identically (`np.array_equal(original_preds, loaded_preds) == True`).

</details>

---

### 18. Question

In `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`, what is the exact purpose of `stratify=y`?

- [ ] **A.** It balances the dataset by oversampling the minority class in `X_train`
- [ ] **B.** It preserves the class proportions of `y` in both the training set and the test set
- [ ] **C.** It standardizes all numerical features in `X` to zero mean and unit variance
- [ ] **D.** It restricts each bootstrap bag in the Random Forest to contain 80% of the rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `stratify=y` does not duplicate or oversample minority records; it only controls sampling proportions during the split.
- **Option B (Correct):** Using `stratify=y` ensures that if the original dataset is 62.7% benign and 37.3% malignant (or 60%/40%), both `y_train` and `y_test` preserve that same class ratio.
- **Option C (Incorrect):** Feature scaling is performed by scalers like `StandardScaler`, not `stratify=y`.
- **Option D (Incorrect):** `test_size=0.2` splits 80% train / 20% test, whereas bootstrap sampling happens internally inside `RandomForestClassifier.fit()`.

</details>

---

### 19. Question

If you omit `random_state` when instantiating `RandomForestClassifier()` and run the exact same training script twice on the same `X_train, y_train`, what typically happens?

- [ ] **A.** Scikit-learn raises a `ValueError` requiring `random_state` to be an integer
- [ ] **B.** Both bootstrap samples and per-split feature subsets change between runs, causing test accuracy to fluctuate slightly
- [ ] **C.** The forest builds only 1 tree instead of 100 trees
- [ ] **D.** `feature_importances_` are returned as all zeros

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `random_state` defaults to `None` and runs without error.
- **Option B (Correct):** Without a fixed `random_state`, each `.fit()` call uses fresh randomness for observation sampling and variable sampling, leading to slightly different trained trees and accuracy values.
- **Option C (Incorrect):** `n_estimators` still defaults to 100 regardless of `random_state`.
- **Option D (Incorrect):** Feature importances are still computed normally for the fitted trees.

</details>

---

### 20. Question

In ensemble terminology, what does the term **base model** (or base estimator) refer to in a Random Forest?

- [ ] **A.** The `train_test_split` function used to partition the dataset
- [ ] **B.** Each individual decision tree trained on a bootstrap bag inside the ensemble
- [ ] **C.** The single feature with the highest `feature_importances_` score
- [ ] **D.** A baseline Logistic Regression model compared against the Random Forest

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `train_test_split` is a data-splitting utility, not a model.
- **Option B (Correct):** In ensemble learning, each individual learner in the collection (here, each `DecisionTreeClassifier` in `rf.estimators_`) is called a base model or base estimator.
- **Option C (Incorrect):** Individual features are inputs, not base models.
- **Option D (Incorrect):** A comparison model is a benchmark/baseline, not a base estimator inside the ensemble.

</details>

---

### 21. Question

Which statements accurately describe **bagging** (bootstrap aggregation) as explained in the course notes? (Select all that apply)

- [ ] **A.** Each bag is generated by random sampling of training observations *with replacement*
- [ ] **B.** Because sampling is with replacement, a single observation can appear multiple times in one bag while other observations do not appear in that bag at all
- [ ] **C.** Each bag is used to train a separate decision tree independently
- [ ] **D.** Bagging trains trees sequentially so each new tree specifically corrects the errors of the previous tree

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Bootstrap sampling draws observations uniformly at random *with replacement* from the training dataset.
- **Option B (Correct):** Sampling with replacement means duplicates occur inside a bag while roughly 36.8% (for full-size N bootstraps) are omitted from that bag.
- **Option C (Correct):** Each bag trains its own decision tree independently (in parallel).
- **Option D (Incorrect):** Sequential error-correcting training describes **boosting** (such as Gradient Boosting), not bagging.

</details>

---

### 22. Question

When comparing a single decision tree, logistic regression, and a random forest on tabular datasets with hundreds or thousands of features (e.g., up to 4,000 features), which insights match the course notes? (Select all that apply)

- [ ] **A.** Random forests handle large datasets with thousands of features and complex interactions effectively without manual variable pre-selection
- [ ] **B.** Single decision trees and logistic regression tend to struggle more at very high feature counts compared to Random Forests
- [ ] **C.** Logistic regression gives the analyst more direct manual control over which specific variables enter the model
- [ ] **D.** Random forests require you to manually hand-pick the top 5 variables before calling `.fit()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Notes & video summary highlight that Random Forests excel with hundreds or even 4,000 features and complex interactions via automatic variable sampling.
- **Option B (Correct):** Notes explicitly state that single decision trees and logistic regression struggle more at such high feature scales.
- **Option C (Correct):** With logistic regression, the data scientist explicitly decides which variables enter the model, whereas Random Forests select splits automatically.
- **Option D (Incorrect):** Random Forests perform internal variable selection at splits and do not require hand-picking 5 variables beforehand.

</details>

---

### 23. Question

How is the **depth** of a decision tree defined in the course materials?

- [ ] **A.** The total number of leaf nodes divided by 2
- [ ] **B.** The longest path (number of split levels) from the root node to the furthest leaf node
- [ ] **C.** The total number of features present in the dataset
- [ ] **D.** The number of trees in `RandomForestClassifier`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Leaf count does not define depth (a balanced tree of depth 4 has up to 16 leaves, not 8).
- **Option B (Correct):** Tree depth is measured from the root node down to the furthest leaf node; `max_depth=4` caps the tree at 4 levels of splits.
- **Option C (Incorrect):** Feature count is `X.shape[1]`, unrelated to tree depth.
- **Option D (Incorrect):** Number of trees is controlled by `n_estimators`, not depth.

</details>

---

### 24. Question

In `RandomForestClassifier`, how does **prediction aggregation** work when `forest.predict(X_test)` is called on a new test observation?

- [ ] **A.** Only `estimators_[0]` is evaluated to save inference time
- [ ] **B.** The new observation is passed through all `n_estimators` trees, and their predictions are combined via majority vote (or averaged probabilities)
- [ ] **C.** The forest computes the median feature value across the training set and outputs the closest training label
- [ ] **D.** The tree with the lowest training Gini impurity casts the sole deciding vote

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** All trees in `estimators_` contribute to the prediction, not just the first tree.
- **Option B (Correct):** Each test observation traverses every tree in the forest; their individual outputs are aggregated (majority vote in conceptual description; scikit-learn averages predicted class probabilities across trees and picks argmax).
- **Option C (Incorrect):** That describes neither decision trees nor Random Forests.
- **Option D (Incorrect):** Trees are weighted equally in a Random Forest rather than letting one tree override the ensemble.

</details>

---

### 25. Question

After fitting a `RandomForestClassifier` (`rf`), you inspect `rf.estimators_[0]` and `rf.estimators_[1]` and notice both trees predict `[1., 1., 0., 0., 0.]` on the first 5 test rows, while `rf.predict(X_test.iloc[:5])` outputs `[1, 1, 0, 1, 1]`.

What does this observation directly demonstrate?

- [ ] **A.** `rf.predict()` has a bug because the forest must match its first two trees
- [ ] **B.** The forest's prediction aggregates votes across *all* trees in `rf.estimators_` (e.g., all 100 trees), so the full majority can differ from the first two trees
- [ ] **C.** `rf.estimators_[0]` and `rf.estimators_[1]` were trained on `X_test` instead of `X_train`
- [ ] **D.** The last two rows in `X_test.iloc[:5]` had missing values that only `rf.predict()` imputed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** There is no bug; two trees out of 100 do not dictate the forest's majority vote.
- **Option B (Correct):** As shown in Section D of the Pre-Read, individual trees disagree because each saw a different bootstrap sample and feature subsets; on rows 4 and 5, enough of the remaining 98 trees voted `1` to outweigh trees 0 and 1.
- **Option C (Incorrect):** All estimators in `rf.estimators_` are trained exclusively on `X_train, y_train`.
- **Option D (Incorrect):** Missing-value imputation is not why the ensemble disagrees with its first two trees.

</details>

---
### 26. Question

A student compares `DecisionTreeClassifier` and `RandomForestClassifier` on tabular data across several practical criteria.

Which statements correctly contrast the two models? (Select all that apply)

- [ ] **A.** A single decision tree trains faster than a 100-tree Random Forest
- [ ] **B.** A Random Forest generally achieves higher and more stable test accuracy than a single decision tree at the same `max_depth`
- [ ] **C.** A single decision tree is easier to trace root-to-leaf for explaining one individual prediction
- [ ] **D.** A single decision tree produces more stable `feature_importances_` across different random seeds than a Random Forest

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Fitting 1 tree requires roughly 1/100th the tree-building work of fitting 100 trees (before parallelism).
- **Option B (Correct):** Both the Pre-Read loan-approval benchmark (0.6167 vs 0.5667) and the Breast Cancer benchmark (0.9561 vs 0.9386) demonstrate higher test accuracy for Random Forest at matching depth.
- **Option C (Correct):** One root-to-leaf path can be read in plain English, whereas 100 paths cannot.
- **Option D (Incorrect):** Random Forest feature importances are *more* stable because they average impurity reductions across all trees in the ensemble.

</details>

---

### 27. Question

What does **Gini impurity** measure in a decision tree node?

- [ ] **A.** The Euclidean distance between training and test observations
- [ ] **B.** How mixed the class labels are inside that node, where `0` means completely pure (all samples belong to one class)
- [ ] **C.** The number of trees inside a Random Forest ensemble
- [ ] **D.** The total number of missing values in the feature columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decision trees do not measure Euclidean distances between samples.
- **Option B (Correct):** Gini impurity quantifies class mixture in a node (`1 - ∑ pᵢ²`). Smaller Gini means purer nodes, and `0` means every sample in the node belongs to the same class.
- **Option C (Incorrect):** Tree count is `n_estimators`, not Gini impurity.
- **Option D (Incorrect):** Gini impurity depends solely on target class proportions `pᵢ`, not missingness.

</details>

---

### 28. Question

In the Pre-Read loan-approval experiment, `RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)` achieved `train_acc=0.9083` and `test_acc=0.6167`, whereas `DecisionTreeClassifier(max_depth=5, random_state=42)` achieved `train_acc=0.8083` and `test_acc=0.5667`.

Why was the Random Forest able to achieve higher accuracy on BOTH training and test sets at the same `max_depth=5`?

- [ ] **A.** Combining 100 diverse depth-5 trees captures richer decision boundaries via ensemble voting while averaging out individual tree errors
- [ ] **B.** `RandomForestClassifier` ignores `max_depth=5` and grows trees to unlimited depth
- [ ] **C.** `RandomForestClassifier` peeks at `X_test` during `.fit()` to tune split thresholds
- [ ] **D.** `DecisionTreeClassifier` only uses 1 feature total when `max_depth=5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Even though each tree is capped at depth 5, aggregating 100 diverse trees builds a smoother, more expressive ensemble boundary that improves both fit and generalization compared to a single depth-5 tree.
- **Option B (Incorrect):** `RandomForestClassifier` strictly enforces `max_depth=5` on every estimator in `estimators_`.
- **Option C (Incorrect):** `fit(X_train, y_train)` never accesses `X_test`.
- **Option D (Incorrect):** A single decision tree considers all features at every split unless `max_features` is explicitly restricted.

</details>

---

### 29. Question

Which supervised learning tasks can `RandomForest` algorithms solve in scikit-learn?

- [ ] **A.** Binary and multiclass classification only
- [ ] **B.** Regression only
- [ ] **C.** Both classification (`RandomForestClassifier`) and regression (`RandomForestRegressor`)
- [ ] **D.** Unsupervised clustering only

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Random Forests are not limited to classification.
- **Option B (Incorrect):** Random Forests also handle classification tasks.
- **Option C (Correct):** As stated in `random forest.ipynb` and scikit-learn's ensemble module, Random Forest works for both classification (voting/averaging class probabilities) and regression (averaging numeric predictions across trees).
- **Option D (Incorrect):** Standard Random Forests are supervised models requiring labeled `y`.

</details>

---

### 30. Question

In `RandomForestRegressor`, how does the ensemble aggregate the predictions of its `n_estimators` trees for a test row?

- [ ] **A.** By taking the mode (most frequent exact decimal value) across all trees
- [ ] **B.** By computing the arithmetic mean (average) of the numeric predictions across all trees
- [ ] **C.** By summing the predictions of all trees without dividing by `n_estimators`
- [ ] **D.** By returning only the minimum predicted value among all trees

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Mode/majority voting applies to classification labels, not continuous regression outputs.
- **Option B (Correct):** For regression, bagging/Random Forest averages the continuous predictions produced by all trees in the ensemble.
- **Option C (Incorrect):** Summing without dividing by `n_estimators` would scale predictions by the number of trees.
- **Option D (Incorrect):** Taking the minimum would systematically underestimate the target rather than averaging out variance.

</details>

---

### 31. Question

How does **Boosting** (such as Gradient Boosting, mentioned in `random forest.ipynb`) fundamentally differ from **Bagging** (used in Random Forests)?

- [ ] **A.** Bagging builds trees independently in parallel on bootstrap samples to reduce variance, whereas boosting builds trees sequentially where each tree tries to correct prior errors
- [ ] **B.** Boosting trains every tree on identical data without weighting or residuals, whereas bagging trains trees sequentially
- [ ] **C.** Bagging can only be used with linear models, whereas boosting only uses neural networks
- [ ] **D.** Boosting uses `n_estimators=1` by definition, whereas bagging requires at least 1,000 trees

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Bagging trains independent trees in parallel on bootstrap samples (variance reduction), while boosting fits weak learners sequentially on residuals/reweighted errors to reduce bias.
- **Option B (Incorrect):** This reverses the sequential nature of boosting.
- **Option C (Incorrect):** Both bagging (Random Forest) and boosting (Gradient Boosting) primarily use decision trees as base learners.
- **Option D (Incorrect):** Both methods combine multiple estimators (`n_estimators > 1`).

</details>

---

### 32. Question

When tuning `n_estimators` in a Random Forest, why do practitioners look for the **stabilization point** (e.g., ~50–100 trees) rather than setting `n_estimators=50000`?

Select all valid reasons.

- [ ] **A.** Beyond the plateau, additional trees yield minimal or zero accuracy gain (diminishing returns)
- [ ] **B.** Training time, inference latency, and saved model size scale roughly linearly with `n_estimators`
- [ ] **C.** Larger `n_estimators` causes individual trees to become deeper than `max_depth`
- [ ] **D.** Random Forests become deterministic when `n_estimators` exceeds 1,000, losing all randomness

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** As seen in `RandomForest.ipynb` (`n_estimators` 50, 100, 200 all gave 0.9561 test accuracy), accuracy plateaus once enough trees stabilize the variance.
- **Option B (Correct):** Building and storing 50,000 trees wastes CPU time, RAM, and disk space for negligible gain.
- **Option C (Incorrect):** `n_estimators` never overrides `max_depth`.
- **Option D (Incorrect):** Every tree still uses bootstrap and feature sampling regardless of `n_estimators`.

</details>

---

### 33. Question

What are **Out-of-Bag (OOB)** observations in a Random Forest?

- [ ] **A.** Test rows held out by `train_test_split`
- [ ] **B.** Training observations that were *not* selected in a particular tree's bootstrap sample and can be used to evaluate that tree
- [ ] **C.** Features excluded by `max_features` at the root split of tree 0
- [ ] **D.** Outliers removed automatically by `DecisionTreeClassifier` before fitting

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Test rows from `train_test_split` are completely separate from training; OOB refers to training rows omitted from individual bootstrap bags.
- **Option B (Correct):** Because bootstrap sampling draws with replacement, roughly 36.8% of training observations are left out of each tree's bag and serve as a built-in validation set (oob_score) when `oob_score=True`.
- **Option C (Incorrect):** Excluded features at a split are not OOB observations.
- **Option D (Incorrect):** Decision trees do not automatically discard outliers prior to fitting.

</details>

---

### 34. Question

Consider the effect of `min_samples_split` and `min_samples_leaf` on a tree inside a Random Forest.

What happens when you increase `min_samples_leaf` from `1` to `20`?

- [ ] **A.** Trees grow deeper and become more likely to memorize single noisy training points
- [ ] **B.** Each leaf is forced to contain at least 20 training samples, producing shallower, smoother, more regularized trees
- [ ] **C.** The Random Forest automatically increases `n_estimators` by 20
- [ ] **D.** `max_features` is overridden so all features are evaluated at every split

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Increasing `min_samples_leaf` prevents tiny 1-sample leaves, reducing (not increasing) memorization.
- **Option B (Correct):** Requiring at least 20 observations in every resulting leaf blocks fine-grained splits on small pockets of data, curbing overfitting.
- **Option C (Incorrect):** `min_samples_leaf` has no effect on `n_estimators`.
- **Option D (Incorrect):** `min_samples_leaf` does not alter `max_features`.

</details>

---

### 35. Question

Look at the mental model table from the Pre-Read:

Which scenarios are best matched with choosing a Random Forest over a Single Decision Tree? (Select all that apply)

- [ ] **A.** You need maximum raw predictive accuracy on a complex tabular churn dataset
- [ ] **B.** You want `feature_importances_` rankings that do not swing wildly if you change the random seed
- [ ] **C.** You have a strict legal requirement to show a rejected customer the single exact `if-then` rule path behind their decision
- [ ] **D.** You have 2,500 correlated tabular features and want automatic variable subsampling at splits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Random Forest excels at raw predictive accuracy and generalization on tabular problems like churn, credit scoring, and fraud detection.
- **Option B (Correct):** Averaging feature importances across many trees stabilizes importance rankings across runs.
- **Option C (Incorrect):** Plain-language root-to-leaf traceability favors a single Decision Tree, not a 100-tree Random Forest.
- **Option D (Correct):** Random Forests thrive on high-dimensional tabular data (up to thousands of features) via random feature sampling.

</details>

---

### 36. Question

In `Notes.md` and `RandomForest.ipynb`, a single decision tree (`max_depth=4`) achieves `93.86%` test accuracy on the Breast Cancer test set (114 rows), while a Random Forest (`n_estimators=100, max_depth=4`) achieves `95.61%`.

Why does the session caution against treating every small accuracy gap (e.g., 95.6% vs 93.8%) as proof of massive superiority on this test set?

- [ ] **A.** Because `95.61%` minus `93.86%` equals just 2 observations out of 114 test samples, so small differences can stem from random sampling variance
- [ ] **B.** Because `DecisionTreeClassifier` always uses `X_test` during training, inflating its score
- [ ] **C.** Because `score()` returns R² instead of accuracy for `RandomForestClassifier`
- [ ] **D.** Because `114` test samples is too large for accuracy to ever change by less than 10%

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On 114 test samples, `107/114 = 0.9386` and `109/114 = 0.9561`—a difference of only 2 predictions. The notes explicitly warn that on ~114 test rows, 1–2 observations shift accuracy noticeably, so focus on broader stability patterns rather than minor decimal fluctuations.
- **Option B (Incorrect):** Neither model sees `X_test` during training.
- **Option C (Incorrect):** `RandomForestClassifier.score()` returns mean classification accuracy, not R².
- **Option D (Incorrect):** Larger test sets make per-sample percentage increments *smaller*, not larger (`1/114 ≈ 0.88%`).

</details>

---

### 37. Question

A healthcare startup trains a `RandomForestClassifier` on 1,000 patient records with 30 features (`X1` through `X30`). For one tree, the root node samples 10 features and splits on `X3`.

What happens when that same tree evaluates the left child node of the root for its next split?

- [ ] **A.** It must reuse the exact same 10 features that were drawn at the root node
- [ ] **B.** It draws a brand-new random subset of 10 features independently for that child split
- [ ] **C.** It evaluates all 30 features because feature sampling only applies to the root node
- [ ] **D.** It removes `X3` from the dataset permanently so no other node in the tree can split on `X3` again

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Feature subsets are not fixed once per tree; they are re-drawn at every split.
- **Option B (Correct):** As emphasized in `Notes.md` and `video_summary.md`, variable sampling occurs fresh at every individual split node, not once per tree.
- **Option C (Incorrect):** Variable sampling applies at every split throughout the tree, not just the root.
- **Option D (Incorrect):** `X3` remains eligible to be sampled again at deeper nodes (for example with a different threshold).

</details>

---

### 38. Question

An analyst builds a fraud-detection pipeline on imbalanced transactions (95% legitimate, 5% fraud) and forgets `stratify=y` in `train_test_split(X, y, test_size=0.2, random_state=7)` on a small 100-row pilot sample.

What risk does omitting `stratify=y` introduce here?

- [ ] **A.** `RandomForestClassifier` will refuse to fit when class proportions differ
- [ ] **B.** By random chance, nearly all (or zero) fraud cases could end up in `y_test`, making training or evaluation unreliable
- [ ] **C.** Bootstrap sampling inside the Random Forest will stop using replacement
- [ ] **D.** `max_depth` will automatically be reset to `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `RandomForestClassifier` fits without error regardless of class imbalance.
- **Option B (Correct):** Without `stratify=y`, random splitting on small or imbalanced datasets can skew class ratios so `y_train` or `y_test` receives disproportionately few or zero minority-class cases.
- **Option C (Incorrect):** `train_test_split` arguments do not alter `bootstrap=True` inside the forest.
- **Option D (Incorrect):** `max_depth` is unaffected by `stratify`.

</details>

---

### 39. Question

You run a `max_depth` tuning loop (`depths = range(1, 10)`) on a `DecisionTreeClassifier` and plot train vs. test accuracy. You observe:
- `d = 1..3`: both train and test accuracy rise together
- `d = 4..9`: train accuracy climbs from `0.97` to `1.00`, while test accuracy drops from `0.94` to `0.90`

Which conclusions and actions are appropriate? (Select all that apply)

- [ ] **A.** `d = 3` (or `4` depending on peak test score) represents the sweet spot balancing bias and variance
- [ ] **B.** Depths `4..9` lie in the overfitting region where the tree memorizes training data
- [ ] **C.** Increasing `max_depth` to `20` will resolve the drop in test accuracy
- [ ] **D.** Switching to a `RandomForestClassifier` can reduce this variance without needing an overly shallow single tree

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** The sweet spot is where test accuracy peaks right before the train-test gap widens.
- **Option B (Correct):** Rising train accuracy paired with falling test accuracy is the signature of overfitting.
- **Option C (Incorrect):** Allowing depth 20 only increases memorization and worsens or maintains the overfitting gap.
- **Option D (Correct):** Ensembling many trees via Random Forest averages away individual tree variance and improves generalization.

</details>

---

### 40. Question

A data scientist creates a dataset of 1,000 rows and manually constructs 6 bootstrap bags of 800 rows each by sampling **without replacement**, and trains 6 trees using all 30 features at every split.

Why does this setup fail to capture the full Random Forest mechanism described in the course?

Select all deviations from a standard Random Forest.

- [ ] **A.** Standard bootstrap sampling draws *with replacement* (typically N rows), not without replacement
- [ ] **B.** Using all 30 features at every split omits **variable sampling** (`max_features`), leaving trees strongly correlated when greedy splits pick the same top feature
- [ ] **C.** Combining 6 trees via majority vote is forbidden for classification
- [ ] **D.** A Random Forest requires at least 30 bags equal to the number of features

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Bootstrap sampling (the "B" in Bagging) specifically samples *with replacement*.
- **Option B (Correct):** Random Forest = Bagging + Variable Sampling (`max_features < total_features`); omitting feature subsampling is pure bagging/subsampling, not Random Forest.
- **Option C (Incorrect):** Majority voting is valid for any number of trees.
- **Option D (Incorrect):** `n_estimators` is independent of the number of features.

</details>

---

### 41. Question

A team has trained a `RandomForestClassifier` (`n_estimators=100, random_state=42`) on the Breast Cancer dataset (`train_acc = 1.0`, `test_acc = 0.9561`). They then add `max_depth=4` and observe `train_acc = 0.9934`, `test_acc = 0.9561`.

How should the team interpret this result?

- [ ] **A.** Adding `max_depth=4` ruined the model because training accuracy dropped from `1.0` to `0.9934`
- [ ] **B.** Constraining `max_depth=4` slightly reduced training memorization while maintaining identical `0.9561` generalization accuracy with shallower, faster trees
- [ ] **C.** Both models must have made identical predictions on every single training row
- [ ] **D.** The `max_depth=4` model is severely underfitting because training accuracy is below `1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A drop from 1.0 to 0.9934 on train accuracy with unchanged 0.9561 test accuracy indicates reduced overfitting, not degradation.
- **Option B (Correct):** Shallower trees (`max_depth=4`) train faster, use less memory, and avoid full memorization while preserving the exact same 95.61% test accuracy.
- **Option C (Incorrect):** Since training accuracy changed (455/455 vs 452/455), the two models made different predictions on 3 training samples.
- **Option D (Incorrect):** 99.34% training accuracy and 95.61% test accuracy is strong performance, nowhere near underfitting.

</details>

---

### 42. Question

In a medical imaging tabular workflow (4,000 extracted features, 10,000 patients), a colleague insists on using Logistic Regression without any regularization or feature selection, arguing "more models aren't needed if we just fit one hyperplane."

Why might a Random Forest outperform unregularized Logistic Regression in this high-dimensional scenario? (Select all that apply)

- [ ] **A.** Random Forests handle thousands of features effectively through per-split random feature subsampling (`max_features='sqrt'`)
- [ ] **B.** Random Forests naturally capture complex non-linear feature interactions without manual polynomial engineering
- [ ] **C.** Random Forests do not require hand-picking features beforehand to avoid multicollinearity/overparameterization issues
- [ ] **D.** Random Forests automatically convert tabular features into deep convolutional image layers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The notes specifically highlight Random Forests succeeding on up to 4,000 features where single trees and logistic regression struggle.
- **Option B (Correct):** Hierarchical tree splits capture non-linear thresholds and multi-feature interactions automatically.
- **Option C (Correct):** Unlike logistic regression where manual feature selection/regularization is critical at p = 4,000, Random Forests subsample features automatically at each split.
- **Option D (Incorrect):** Random Forests operate on tabular features and do not build convolutional layers.

</details>

---

### 43. Question

An engineer deploys a `RandomForestClassifier` for loan screening and saves it with `joblib.dump(rf, 'rf.joblib')`. Six months later, they want to verify that the reloaded model `loaded_rf = joblib.load('rf.joblib')` still behaves identically to `rf` on a validation batch `X_val`.

Which check directly verifies exact prediction parity?

- [ ] **A.** `loaded_rf.n_estimators == rf.n_estimators`
- [ ] **B.** `np.array_equal(rf.predict(X_val), loaded_rf.predict(X_val))`
- [ ] **C.** `len(loaded_rf.feature_importances_) == len(rf.feature_importances_)`
- [ ] **D.** `loaded_rf.random_state == rf.random_state`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Checking `n_estimators` only compares a single integer hyperparameter, not whether all trees' split thresholds and outputs match.
- **Option B (Correct):** As demonstrated in Section F of the Pre-Read, `np.array_equal(original_preds, loaded_preds)` verifies element-by-element exact equality across all predictions.
- **Option C (Incorrect):** Comparing length of feature importances only checks feature count.
- **Option D (Incorrect):** Checking `random_state` only checks a metadata attribute, not the fitted trees' predictions.

</details>

---

### 44. Question

Suppose a `RandomForestClassifier` with `n_estimators=10` classifies a single patient record using hard majority voting: 6 trees vote `benign` and 4 trees vote `malignant`.

What is the ensemble's majority-vote prediction, and what would happen if only 1 of those 6 benign trees had been used alone?

- [ ] **A.** The ensemble predicts `benign`; relying on one of the 4 malignant trees alone would have predicted `malignant`, illustrating how majority voting protects against single-model errors
- [ ] **B.** The ensemble predicts `malignant` because minority trees carry higher weight
- [ ] **C.** The ensemble abstains and returns `None` whenever votes are not unanimous (10–0)
- [ ] **D.** The ensemble averages `6` and `4` to output class `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With 6 benign vs 4 malignant votes, the majority vote is `benign`. Any individual tree in the 4-tree minority would have misclassified the patient if deployed alone.
- **Option B (Incorrect):** Majority voting gives equal weight to every tree, so 6 beats 4.
- **Option C (Incorrect):** Unanimity is not required; a simple plurality/majority decides the class.
- **Option D (Incorrect):** Classification voting counts votes per class, not arithmetic averages of vote counts.

</details>

---

### 45. Question

A teammate notices that in `RandomForest.ipynb`, sweeping `max_features` across `[3, 4, 5, 6, 7]` on the Breast Cancer dataset (with `n_estimators=50, max_depth=4, random_state=42`) gives:

```rust
max_features=3: Test accuracy = 0.9561
max_features=4: Test accuracy = 0.9561
max_features=5: Test accuracy = 0.9561
max_features=6: Test accuracy = 0.9474
max_features=7: Test accuracy = 0.9561
```

What insight from `video_summary.md` does this output illustrate?

- [ ] **A.** `max_features=6` causes catastrophic overfitting because 6 > √30
- [ ] **B.** Test accuracy often shows minimal difference across reasonable `max_features` values near the `sqrt(p)` default (`√30 ≈ 5.48`), with minor 1-row fluctuations
- [ ] **C.** `max_features=3` is strictly invalid because scikit-learn requires `max_features >= 5`
- [ ] **D.** Increasing `max_features` always lowers test accuracy monotonically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A drop from `0.9561` (109/114) to `0.9474` (108/114) is a single test sample difference, not catastrophic overfitting.
- **Option B (Correct):** As noted in `video_summary.md`, testing reasonable `max_features` values around the `√p` default (`3..7` for 30 features) typically yields minimal performance differences.
- **Option C (Incorrect):** Any positive integer `1 <= max_features <= n_features` is valid.
- **Option D (Incorrect):** Notice `max_features=7` returned back to `0.9561`, so it is not monotonically decreasing.

</details>

---

### 46. Question

An intern trains a `RandomForestClassifier(n_estimators=100, random_state=42)` on `load_breast_cancer`, then inspects `forest.score(X_train, y_train)` and sees `1.0` (100% training accuracy). They panic and claim: *"100% train accuracy proves the Random Forest has overfit just as badly as an unpruned single tree and must have terrible test accuracy!"*

Why is the intern's conclusion flawed?

- [ ] **A.** Because `RandomForestClassifier` has `max_depth=None` by default, individual trees can reach 100% train accuracy while their *averaged/voted* test predictions still generalize strongly (`0.9561` test accuracy here)
- [ ] **B.** Because `forest.score(X_train, y_train)` actually measures test accuracy on `X_test`
- [ ] **C.** Because a model with 100% training accuracy can never overfit in machine learning
- [ ] **D.** Because `RandomForestClassifier` always returns `1.0` from `.score()` regardless of predictions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Individual deep trees (`max_depth=None`) in a Random Forest have low bias and high variance, often fitting training data to 1.0, yet bagging + feature subsampling cancels out their variance on unseen test data (`0.9561` in `RandomForest.ipynb`).
- **Option B (Incorrect):** `score(X_train, y_train)` evaluates on the training split, not `X_test`.
- **Option C (Incorrect):** 100% train accuracy *can* indicate overfitting in a single tree, which is why you always verify test accuracy rather than assuming failure from train accuracy alone.
- **Option D (Incorrect):** `.score()` computes actual accuracy; for instance, with `max_depth=4`, train score was `0.9934` and test score was `0.9561`.

</details>

---

### 47. Question

Suppose you train a Random Forest on a dataset where 1 feature (`credit_score`) is strongly predictive and 3 other features (`age`, `income`, `loan_amount`) are moderately predictive. In one run of a single `DecisionTreeClassifier`, `credit_score` gets importance `0.62`, whereas in another run with a slightly different training subset it drops to `0.31`.

Why does `RandomForestClassifier` avoid such large swings in `feature_importances_`?

- [ ] **A.** Random Forest forces every feature to have equal importance (`0.25` each)
- [ ] **B.** Random Forest averages each feature's impurity reduction across many bootstrap samples and random feature subsets, smoothing out single-tree split instability
- [ ] **C.** Random Forest ignores `credit_score` whenever its importance exceeds `0.50`
- [ ] **D.** Random Forest computes `feature_importances_` on `y_test` instead of `X_train`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Features retain unequal importances reflecting their true contribution (e.g., `credit_score: 0.3802`, `loan_amount: 0.1589` in the Pre-Read).
- **Option B (Correct):** Averaging impurity reductions over 100 trees prevents one lucky or unlucky root split from distorting the importance scores.
- **Option C (Incorrect):** No cap or suppression is applied to strong predictors.
- **Option D (Incorrect):** Impurity-based `feature_importances_` are computed strictly from the fitted training splits.

</details>

---

### 48. Question

A data scientist writes a loop to tune `DecisionTreeClassifier` for `max_depth` from `1` to `10` (`Untitled6.ipynb`), and another loop to tune `RandomForestClassifier` for `max_depth` in `[3, 4, 5, 6, 7]` (`RandomForest.ipynb`).

Which practices are sound during hyperparameter tuning? (Select all that apply)

- [ ] **A.** Keeping `random_state` fixed across iterations so differences reflect the hyperparameter change rather than random seed noise
- [ ] **B.** Comparing both training and test (or validation) scores across candidate values to spot overfitting gaps
- [ ] **C.** Selecting hyperparameters by maximizing `train_score` alone without checking `test_score`
- [ ] **D.** Using `stratify=y` when splitting classification datasets so every class appears proportionally in train and test sets

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Fixing `random_state` isolates the effect of changing `max_depth` or `n_estimators` from random sampling variation.
- **Option B (Correct):** Tracking train vs. test curves reveals the sweet spot before overfitting begins.
- **Option C (Incorrect):** Maximizing training accuracy alone inevitably picks overly deep, overfitted trees.
- **Option D (Correct):** Stratified splitting guarantees consistent class distributions across train and test sets.

</details>

---

### 49. Question

Suppose a `RandomForestClassifier` is trained with `bootstrap=False` and `max_features=None` (using all features at every split) and `random_state=42`.

What happens to the 100 trees inside `rf.estimators_`?

- [ ] **A.** Every tree trains on the exact same full training set and evaluates all features at every split, eliminating almost all diversity between trees
- [ ] **B.** The model automatically switches to Gradient Boosting
- [ ] **C.** Each tree receives only 10% of the training rows without replacement
- [ ] **D.** Scikit-learn automatically forces `max_depth=1` to compensate

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Disabling both bagging (`bootstrap=False`) and feature subsampling (`max_features=None`) leaves all 100 trees seeing identical data and identical candidate features at every split, destroying ensemble diversity.
- **Option B (Incorrect):** `RandomForestClassifier` remains a parallel tree ensemble, never switching to Gradient Boosting.
- **Option C (Incorrect):** With `bootstrap=False`, each tree uses 100% of `X_train`.
- **Option D (Incorrect):** `max_depth` remains unchanged (`None` unless specified).

</details>

---

### 50. Question

You are reviewing two candidate models for a tabular fraud-flagging pipeline with 50,000 rows and 250 features:
- Model 1: Single `DecisionTreeClassifier(max_depth=5)`
- Model 2: `RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)`

Which statement best describes the trade-off when choosing Model 2 over Model 1?

- [ ] **A.** Model 2 sacrifices single-path human interpretability and requires more training compute in exchange for higher predictive accuracy and stability on complex interactions
- [ ] **B.** Model 2 trains 100× faster than Model 1 and gives a single plain-language rule per fraud flag
- [ ] **C.** Model 2 cannot be deployed via `joblib` and ignores 200 of the 250 features permanently
- [ ] **D.** Model 2 requires standardizing all 250 features with `StandardScaler` before `.fit()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Model 2 (Random Forest) trades away single-tree interpretability and fast 1-tree training for substantially stronger accuracy and variance reduction on 250 features.
- **Option B (Incorrect):** Training 100 trees is slower, not 100× faster, and loses single-path rule clarity.
- **Option C (Incorrect):** Random Forests save cleanly with `joblib`, and per-split feature sampling still allows all 250 features to participate across splits and trees.
- **Option D (Incorrect):** Tree-based ensembles are invariant to monotonic feature scaling and do not require `StandardScaler`.

</details>

---
### 51. Question

A data science team trains a `RandomForestClassifier` with `n_estimators=100` on 1,000 customer records. A junior analyst inspects `rf.estimators_[0]` and `rf.estimators_[1]` and asks why some customer IDs from the original 1,000 records never appear in `estimators_[0]`'s training bag while other IDs appear two or three times.

How should you explain this behavior?

- [ ] **A.** It is a data-loading bug in `train_test_split` that duplicates records randomly
- [ ] **B.** It is the expected outcome of bootstrap sampling (*sampling with replacement*), where each tree's bag draws rows with replacement from the training set
- [ ] **C.** `RandomForestClassifier` automatically drops duplicate rows only from `estimators_[1]`
- [ ] **D.** The missing rows were automatically moved into `X_test` during `.fit()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `train_test_split` samples without replacement; duplicates within a tree's bag come from bootstrapping inside `RandomForestClassifier`.
- **Option B (Correct):** As explained in `Pre-Read.md` and `Notes.md`, bootstrap sampling draws with replacement, so roughly 63.2% of unique rows appear (some multiple times) while ~36.8% are omitted (Out-of-Bag) per tree.
- **Option C (Incorrect):** All trees in the forest use the same bootstrap mechanism.
- **Option D (Incorrect):** `.fit()` never alters `X_test`.

</details>

---

### 52. Question

A healthcare analytics team is choosing between `RandomForestClassifier`, `DecisionTreeClassifier`, and `LogisticRegression` on a clinical dataset.

Which pairings of project constraint to model choice are most appropriate? (Select all that apply)

- [ ] **A.** Need full transparency to trace a single patient's exact rule path -> Shallow `DecisionTreeClassifier`
- [ ] **B.** Need highest out-of-the-box tabular accuracy across 30+ correlated biomarkers -> `RandomForestClassifier`
- [ ] **C.** Need manual, explicit control over which exact features enter a linear decision equation -> `LogisticRegression`
- [ ] **D.** Need guaranteed 100% test accuracy on unseen patients -> Unpruned `DecisionTreeClassifier`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A shallow single decision tree yields one human-readable root-to-leaf path.
- **Option B (Correct):** Random Forest provides strong, stable accuracy on multi-feature tabular datasets without heavy tuning.
- **Option C (Correct):** As noted in `Notes.md` and `video_summary.md`, logistic regression gives the practitioner direct control over variable selection.
- **Option D (Incorrect):** Unpruned decision trees memorize training data (reaching ~100% train accuracy) while overfitting and performing worse on unseen test patients.

</details>

---

### 53. Question

Suppose a binary `RandomForestClassifier` (`n_estimators=100`) evaluates a new loan application and outputs `predict_proba` equal to `[0.35, 0.65]` (for classes `[0, 1]`).

How does scikit-learn determine the output of `rf.predict()` for this loan application?

- [ ] **A.** It compares the averaged class probabilities `0.35` vs `0.65` across all 100 trees and predicts class `1` (the highest mean probability)
- [ ] **B.** It returns `[0.35, 0.65]` directly from `rf.predict()`
- [ ] **C.** It discards class `1` because `0.65 < 0.997`
- [ ] **D.** It checks only `rf.estimators_[0].predict()` to break ties below `0.70`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In scikit-learn's `RandomForestClassifier`, `predict_proba()` averages each tree's predicted class probabilities across the 100 trees, and `predict()` selects the class with the highest average probability (`1` here since `0.65 > 0.35`).
- **Option B (Incorrect):** `predict()` returns discrete class labels (e.g., `1`), whereas `predict_proba()` returns the probability array.
- **Option C (Incorrect):** Default binary classification threshold is `0.50`, not `0.997`.
- **Option D (Incorrect):** `0.65` vs `0.35` is not a tie, and `estimators_[0]` does not override the ensemble.

</details>

---

### 54. Question

During a code review, a colleague notices `RandomForestClassifier` has `oob_score=False` by default. You enable `oob_score=True` when fitting on `X_train, y_train`.

Which statements about Out-of-Bag (`oob_score_`) evaluation are true? (Select all that apply)

- [ ] **A.** Each training sample is evaluated using only the subset of trees whose bootstrap bag did *not* include that sample
- [ ] **B.** OOB scoring provides an internal validation estimate using the training set without needing a separate validation split
- [ ] **C.** Enabling `oob_score=True` requires `bootstrap=True` (cannot be used when `bootstrap=False`)
- [ ] **D.** `oob_score_` automatically evaluates the model on `X_test, y_test`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** OOB predictions for observation `i` aggregate votes/probabilities only from trees that excluded observation `i` from their bootstrap sample.
- **Option B (Correct):** This gives a nearly unbiased validation estimate directly from `X_train`.
- **Option C (Correct):** If `bootstrap=False`, every tree sees 100% of `X_train` and there are zero out-of-bag samples, so scikit-learn raises a `ValueError` if `oob_score=True` with `bootstrap=False`.
- **Option D (Incorrect):** `oob_score_` is computed strictly during `.fit()` on `X_train, y_train` and never touches `X_test`.

</details>

---

### 55. Question

A retail bank trains a `RandomForestClassifier` with `n_estimators=50` on 4 features: `age`, `income`, `credit_score`, and `loan_amount`. After deployment, they retrain on an updated training extract with `random_state=99` and check `feature_importances_`.

What should they expect compared to retraining a single `DecisionTreeClassifier` with `random_state=99`?

- [ ] **A.** The Random Forest's `feature_importances_` ranking will be more stable across seed/sample changes than the single decision tree's ranking
- [ ] **B.** The Random Forest's `feature_importances_` will sum to `50.0` (one per tree) instead of `1.0`
- [ ] **C.** The single decision tree's `feature_importances_` will remain strictly identical for every seed
- [ ] **D.** Both models will refuse to compute `feature_importances_` when `n_estimators=50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Averaging feature importances across 50 trees smooths out seed-to-seed variance compared to a single greedy tree.
- **Option B (Incorrect):** `feature_importances_` are always normalized to sum to `1.0`.
- **Option C (Incorrect):** Changing `random_state` or data subsamples can shift a single tree's splits and importances noticeably.
- **Option D (Incorrect):** Both `DecisionTreeClassifier` and `RandomForestClassifier` expose `feature_importances_` after fitting.

</details>

---

### 56. Question

In a multiclass classification problem (`load_iris`, 3 classes: Setosa `0`, Versicolor `1`, Virginica `2`), a `RandomForestClassifier` with `n_estimators=5` evaluates one flower and produces individual tree predictions:

```rust
Tree 1 -> Setosa (0)
Tree 2 -> Setosa (0)
Tree 3 -> Versicolor (1)
Tree 4 -> Setosa (0)
Tree 5 -> Setosa (0)
```

What is the ensemble's final prediction, and what happens if instead 2 trees vote Setosa, 2 vote Versicolor, and 1 votes Virginica in hard voting?

- [ ] **A.** For the 5-tree example shown, Setosa (4 votes) wins; in a 2-2-1 tie under scikit-learn's `predict_proba` averaging or tie-breaking, class probabilities (or lowest class index on an exact probability tie) resolve the tie
- [ ] **B.** Setosa wins only if all 5 trees agree; 4-out-of-5 triggers an error
- [ ] **C.** In a 2-2-1 tie, the forest outputs `[0, 1]` as a two-label prediction
- [ ] **D.** Virginica wins the 2-2-1 tie because it has the highest integer label (`2`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** 4 votes for Setosa vs 1 for Versicolor yields Setosa (`0`). When class vote counts tie in hard voting (2-2-1), scikit-learn's `RandomForestClassifier` actually averages `predict_proba` across trees (soft voting), and if averaged probabilities themselves tie exactly, `np.argmax` selects the first (lowest-index) class.
- **Option B (Incorrect):** Plurality/majority wins; unanimity is never required.
- **Option C (Incorrect):** `predict()` always returns a single scalar class label per sample.
- **Option D (Incorrect):** Tie-breaking never favors the highest class index.

</details>

---

### 57. Question

A student builds an ensemble of 100 completely identical `DecisionTreeClassifier` models trained on the exact same `X_train, y_train` without bootstrapping and without `max_features` subsampling (and identical `random_state=42`).

Why does this ensemble provide zero accuracy benefit over a single `DecisionTreeClassifier`?

- [ ] **A.** Because averaging 100 identical predictions gives the exact same prediction as 1 model—ensemble gains require diversity among base models
- [ ] **B.** Because 100 trees automatically underfit when `bootstrap=False`
- [ ] **C.** Because scikit-learn disables `predict()` when all estimators are identical
- [ ] **D.** Because Gini impurity becomes negative when averaged over 100 trees

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As emphasized in `Notes.md`, if every tree sees the exact same data and uses the same greedy logic, every tree learns identical splits—there is no diversity, so combining their votes adds nothing.
- **Option B (Incorrect):** Identical unpruned trees still overfit identically to the single tree, not underfit.
- **Option C (Incorrect):** `predict()` still runs, it just repeats the identical vote 100 times.
- **Option D (Incorrect):** Gini impurity is always between `0` and `1 - 1/K` (0.5 for binary).

</details>

---

### 58. Question

A modeler deploys a `RandomForestClassifier` trained on loan data with `joblib.dump(rf, 'loan_rf.joblib')`, then upgrades their script to load it via `joblib.load('loan_rf.joblib')`.

Which statements about `joblib` serialization in this workflow are true? (Select all that apply)

- [ ] **A.** `joblib.load` restores all fitted trees (`estimators_`), split thresholds, and `feature_importances_` without calling `.fit()` again
- [ ] **B.** Predictions from the reloaded model match the original model (`np.array_equal` returns `True`)
- [ ] **C.** Using `joblib` is more memory-efficient and faster than standard `pickle` for scikit-learn models backed by large NumPy arrays
- [ ] **D.** `joblib.dump` automatically encrypts `X_train` inside the `.joblib` file so you can recover all original training rows directly from `rf.classes_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Serializing the fitted estimator preserves the entire trained ensemble structure for immediate inference.
- **Option B (Correct):** As verified in `Pre-Read.md` Section F, `np.array_equal(original_preds, loaded_preds)` evaluates to `True`.
- **Option C (Correct):** `joblib` is specifically optimized for large NumPy arrays inside scikit-learn objects.
- **Option D (Incorrect):** `joblib.dump` does not encrypt `X_train`, and `rf.classes_` only stores the unique target class labels.

</details>

---

### 59. Question

You are diagnosing two models trained on `load_breast_cancer()` (455 train rows, 114 test rows):
- Model X: `DecisionTreeClassifier(random_state=0)` -> Train accuracy `1.000`, Test accuracy `0.9035`
- Model Y: `DecisionTreeClassifier(max_depth=3, random_state=0)` -> Train accuracy `0.9692`, Test accuracy `0.9298`

What explains why Model Y achieved higher test accuracy despite having lower training accuracy?

- [ ] **A.** Limiting `max_depth=3` prevented the greedy tree from growing deep memorization branches, reducing overfitting and improving generalization
- [ ] **B.** Model Y used bootstrap sampling while Model X did not
- [ ] **C.** Model X underfit the training data because `max_depth=None` stopped at depth 1
- [ ] **D.** `random_state=0` turns `DecisionTreeClassifier` into a Random Forest when `max_depth=3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** These exact numbers come from `Untitled6.ipynb`: capping `max_depth=3` curtailed overfitting (reducing train score from `1.0` to `0.9692`) and raised test accuracy from `0.9035` to `0.9298`.
- **Option B (Incorrect):** Both models are single `DecisionTreeClassifier` instances without bootstrap sampling.
- **Option C (Incorrect):** Model X had `1.0` train accuracy—the opposite of underfitting.
- **Option D (Incorrect):** `DecisionTreeClassifier` always builds a single tree regardless of `random_state` or `max_depth`.

</details>

---

### 60. Question

Suppose you train a `RandomForestClassifier` on a dataset with 30 features (`X1..X30`) and `max_features='sqrt'`. At a particular node inside Tree 7, the randomly sampled subset happens to exclude the single globally strongest feature `X1`.

What happens at that node in Tree 7?

- [ ] **A.** Tree 7 skips the node and makes it a leaf immediately
- [ ] **B.** Tree 7 computes Gini impurity reduction across only the sampled subset (say, 5 features) and splits on whichever feature in that subset gives the best Gini drop
- [ ] **C.** Tree 7 pauses and requests `X1` from Tree 6
- [ ] **D.** `RandomForestClassifier` throws a warning and resets `max_features=30`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The node still splits using the best available feature among the sampled subset (unless no sampled feature improves impurity).
- **Option B (Correct):** As detailed in `Notes.md` (where `X3` wins among sampled features even when an unsampled variable might have given a larger drop), the tree selects the best split from the sampled subset, forcing trees to discover alternative predictive patterns.
- **Option C (Incorrect):** Trees train independently without borrowing features from other trees.
- **Option D (Incorrect):** Excluding the top feature at some splits is intentional and never alters `max_features`.

</details>

---

### 61. Question

A data scientist wants to speed up training of a `RandomForestClassifier(n_estimators=200)` on an 8-core workstation without changing any model predictions.

Which parameter can parallelize tree building across all available CPU cores?

- [ ] **A.** `n_jobs=-1`
- [ ] **B.** `max_depth=-1`
- [ ] **C.** `max_features=-1`
- [ ] **D.** `random_state=-1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because trees in a bagged ensemble are independent of one another, `n_jobs=-1` tells scikit-learn to fit and predict trees in parallel across all CPU cores without changing the mathematical result (when `random_state` is fixed).
- **Option B (Incorrect):** `max_depth` must be `None` or a positive integer `>= 1`.
- **Option C (Incorrect):** `-1` is not a valid `max_features` value in scikit-learn.
- **Option D (Incorrect):** `random_state` must be `None` or a non-negative integer `>= 0`.

</details>

---

### 62. Question

Consider a dataset of 500 observations where 100 features exist, and 95 of those features are pure random noise uncorrelated with the target while 5 features are truly informative.

If you compare `max_features=1` vs `max_features='sqrt'` (`10`) on this noisy dataset, what issue can `max_features=1` cause?

- [ ] **A.** At most splits, the single randomly chosen feature will be pure noise (95% chance), degrading individual tree quality and overall forest accuracy
- [ ] **B.** `max_features=1` will evaluate all 100 features at every split, causing overfitting
- [ ] **C.** `max_features=1` forces `n_estimators` to equal `1`
- [ ] **D.** `max_features=1` guarantees every tree reaches `100%` test accuracy

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When most features are uninformative noise, sampling only 1 candidate feature per split frequently forces the tree to split on useless noise (`95/100 = 95%` chance at a given split), hurting predictive accuracy compared to `sqrt(100) = 10` candidates.
- **Option B (Incorrect):** `max_features=1` evaluates 1 feature per split, not all 100.
- **Option C (Incorrect):** `n_estimators` is independent of `max_features`.
- **Option D (Incorrect):** Splitting on noise hurts rather than helps test accuracy.

</details>

---

### 63. Question

Which real-world tabular use cases are explicitly identified in the Pre-Read as standard applications where Random Forests serve as a reliable go-to classifier? (Select all that apply)

- [ ] **A.** Credit scoring
- [ ] **B.** Customer churn prediction
- [ ] **C.** Fraud flagging
- [ ] **D.** Generating high-resolution 3D photorealistic video frames from text prompts

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Credit scoring is listed directly in the Mental Map under Real-Life Value.
- **Option B (Correct):** Churn prediction is listed directly in the Mental Map under Real-Life Value.
- **Option C (Correct):** Fraud flags are listed directly in the Mental Map under Real-Life Value.
- **Option D (Incorrect):** Generative video synthesis requires deep generative neural models, not tabular Random Forests.

</details>

---

### 64. Question

A student checks `len(model.estimators_)` on a fitted `RandomForestClassifier` and gets `100`. They then ask: *"What Python object type is `model.estimators_[0]`?"*

What is the exact class of each element inside `rf.estimators_` for a fitted `RandomForestClassifier`?

- [ ] **A.** `DecisionTreeClassifier`
- [ ] **B.** `RandomForestClassifier`
- [ ] **C.** `LogisticRegression`
- [ ] **D.** `numpy.ndarray` of floats

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each base estimator inside a fitted `RandomForestClassifier` is a `DecisionTreeClassifier` instance (shown in `random forest.ipynb` Cell 23 and `Pre-Read.md` Section D).
- **Option B (Incorrect):** A Random Forest contains decision trees, not nested Random Forests.
- **Option C (Incorrect):** Random Forests do not use logistic regression as base estimators.
- **Option D (Incorrect):** `estimators_` is a Python `list` of fitted `DecisionTreeClassifier` objects, not a NumPy float array.

</details>

---

### 65. Question

Suppose a `RandomForestClassifier` (`max_depth=4`) is trained on a dataset where two features (`petal length` and `petal width`) carry almost all the predictive signal, while two features (`sepal length`, `sepal width`) carry little signal.

Which pattern would you expect in `model.feature_importances_` (as seen in `random forest.ipynb`)?

- [ ] **A.** `petal length` and `petal width` receive the largest importance shares (e.g., ~0.44 and ~0.42), while `sepal length` and `sepal width` receive small shares (~0.11 and ~0.03), all summing to `1.0`
- [ ] **B.** All four features receive exact equal shares (`0.25, 0.25, 0.25, 0.25`) because variable sampling gives each feature equal time
- [ ] **C.** Only one feature can have a non-zero importance; the other three must be `0.0`
- [ ] **D.** `sepal width` receives a negative importance score because it is weak

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `random forest.ipynb` Cell 29, the exact printed values are `sepal length: 0.108`, `sepal width: 0.030`, `petal length: 0.440`, `petal width: 0.422` (sum = `1.000`).
- **Option B (Incorrect):** Features that yield larger impurity reductions across splits receive larger importance weights.
- **Option C (Incorrect):** Multiple features contribute to splits across 100 trees, so all receive non-negative shares summing to `1.0`.
- **Option D (Incorrect):** Impurity-based `feature_importances_` are strictly non-negative (`>= 0.0`).

</details>

---

### 66. Question

An analyst trains a `RandomForestRegressor` to predict house prices using 100 trees (`n_estimators=100`). For one house, 60 trees predict `$300,000` and 40 trees predict `$350,000`.

What value does `RandomForestRegressor.predict()` output for this house?

- [ ] **A.** `$300,000` (majority vote)
- [ ] **B.** `$320,000` (mean across all 100 trees)
- [ ] **C.** `$325,000` (midpoint of distinct predictions)
- [ ] **D.** `$350,000` (maximum tree prediction)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Regression trees average numeric outputs rather than taking majority vote.
- **Option B (Correct):** `(60 × 300,000 + 40 × 350,000) / 100 = (18,000,000 + 14,000,000) / 100 = 32,000,000 / 100 = $320,000`.
- **Option C (Incorrect):** Trees are weighted equally (each tree has weight `1/100`), not weighted by distinct unique values.
- **Option D (Incorrect):** Random Forest regression takes the mean, not the maximum.

</details>

---

### 67. Question

When comparing ensemble variance reduction mathematically, why does adding more **uncorrelated** trees reduce ensemble variance (`σ² / N`), whereas real Random Forest trees plateau above zero variance (`ρ · σ² + ((1 - ρ) / N) · σ²`)?

Which statements accurately explain this phenomenon? (Select all that apply)

- [ ] **A.** Trees trained on bootstrap samples from the *same* training dataset share positive pairwise correlation `ρ > 0`
- [ ] **B.** As `N` (`n_estimators`) grows very large, the second term `((1 - ρ) / N) · σ²` shrinks toward `0`, leaving a variance floor of `ρ · σ²`
- [ ] **C.** Variable sampling (`max_features`) lowers `ρ` between trees, allowing the ensemble to reduce variance further than bagging alone
- [ ] **D.** Increasing `N` changes `ρ` to `-1.0`, making ensemble variance negative

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Because all bootstrap bags draw from the same underlying dataset, tree predictions remain positively correlated (`ρ > 0`).
- **Option B (Correct):** Taking `N -> ∞` eliminates `(1 - ρ)σ² / N`, explaining why accuracy plateaus after ~50–200 trees (`ρ · σ²` cannot be reduced further by adding more trees).
- **Option C (Correct):** Subsampling features at each split decorrelates the trees (reduces `ρ`), tightening the variance floor.
- **Option D (Incorrect):** Pairwise correlation among identically distributed bagged trees is non-negative, and variance is never negative.

</details>

---

### 68. Question

A teammate wants to inspect the visual structure of a single tree inside a fitted `RandomForestClassifier` (`rf`) using scikit-learn's `plot_tree` (as used in `Untitled6.ipynb`).

Which call correctly plots the first tree in the forest?

- [ ] **A.** `plot_tree(rf, filled=True)`
- [ ] **B.** `plot_tree(rf.estimators_[0], feature_names=data.feature_names, class_names=data.target_names, filled=True)`
- [ ] **C.** `plot_tree(rf.feature_importances_, filled=True)`
- [ ] **D.** `rf.plot_tree(index=0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plot_tree` expects a single `DecisionTreeClassifier`/`DecisionTreeRegressor`, not a `RandomForestClassifier`.
- **Option B (Correct):** Indexing `rf.estimators_[0]` retrieves a fitted `DecisionTreeClassifier` instance, which works directly with `plot_tree(...)`.
- **Option C (Incorrect):** `feature_importances_` is a 1D NumPy array, not a fitted tree.
- **Option D (Incorrect):** `RandomForestClassifier` has no `.plot_tree()` method.

</details>

---

### 69. Question

In `Pre-Read.md` Section B, a `DecisionTreeClassifier(max_depth=5, random_state=42)` is compared against `RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)`. Why is keeping `max_depth=5` identical in both models important for a fair conceptual comparison?

- [ ] **A.** It ensures the comparison isolates the effect of ensembling (100 diverse trees via bagging + feature sampling) rather than giving the forest deeper individual trees
- [ ] **B.** It forces `DecisionTreeClassifier` to run 100 bootstrap iterations
- [ ] **C.** `RandomForestClassifier` raises an error if `max_depth` differs from a previously created `DecisionTreeClassifier`
- [ ] **D.** Setting `max_depth=5` guarantees both models get identical training accuracy

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Holding `max_depth=5` constant (just as `RandomForest.ipynb` Cell 12 holds `max_depth=4` constant) isolates the benefit of ensembling multiple diverse trees over relying on a single tree of the same depth.
- **Option B (Incorrect):** `DecisionTreeClassifier` never runs bootstrap iterations.
- **Option C (Incorrect):** Two separate model instances have no coupling or dependency on each other's hyperparameters.
- **Option D (Incorrect):** Their training accuracies differed (`0.8083` vs `0.9083` in the Pre-Read).

</details>

---

### 70. Question

Suppose you train a Random Forest on a binary target where class `0` is `benign` and class `1` is `malignant`. After training, you realize your input features are on wildly different scales (`age` in `18..80`, `income` in `20,000..500,000`).

Should you retrain the Random Forest after applying `StandardScaler` to improve its Gini split accuracy?

- [ ] **A.** Yes, because Gini impurity is computed using Euclidean distances between scaled features
- [ ] **B.** No, because decision tree splits only depend on monotonic rank orderings (`x <= threshold`) of each single feature, making Random Forests invariant to monotonic feature scaling
- [ ] **C.** Yes, because `RandomForestClassifier` refuses to fit if any feature exceeds `1000`
- [ ] **D.** No, because `RandomForestClassifier` automatically runs `StandardScaler` inside `.fit()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decision trees split on feature thresholds using class counts (Gini impurity), never Euclidean distances.
- **Option B (Correct):** Scaling a feature positively preserves the exact sort order of its values, so every threshold split produces the exact same left/right partition and identical Gini drop.
- **Option C (Incorrect):** Trees handle arbitrarily large numerical ranges without error.
- **Option D (Incorrect):** `RandomForestClassifier` does not perform internal scaling; it simply does not need it.

</details>

---

### 71. Question

Consider the exact code from `RandomForest.ipynb` (Cells 0–4):

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

data = load_breast_cancer()
X, y = data.data, data.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

forest = RandomForestClassifier(n_estimators=100, random_state=42)
forest.fit(X_train, y_train)
print("Train accuracy:", forest.score(X_train, y_train))
print("Test accuracy:", forest.score(X_test, y_test))
```

What is the exact shape of `X_train` and `X_test`, and what train/test accuracies are printed?

- [ ] **A.** `X_train`: `(455, 30)`, `X_test`: `(114, 30)`; Train accuracy: `1.0`, Test accuracy: `~0.9561`
- [ ] **B.** `X_train`: `(400, 30)`, `X_test`: `(169, 30)`; Train accuracy: `0.9561`, Test accuracy: `1.0`
- [ ] **C.** `X_train`: `(120, 4)`, `X_test`: `(30, 4)`; Train accuracy: `1.0`, Test accuracy: `1.0`
- [ ] **D.** `X_train`: `(455, 29)`, `X_test`: `(114, 29)`; Train accuracy: `0.9386`, Test accuracy: `0.9561`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `load_breast_cancer` has 569 samples and 30 features (`80%` train = `455`, `20%` test = `114`). In `RandomForest.ipynb` Cell 4, `Train accuracy: 1.0` and `Test accuracy: 0.956140350877193` (`109/114`).
- **Option B (Incorrect):** `test_size=0.2` of 569 is 114, not 169, and train accuracy is `1.0`.
- **Option C (Incorrect):** `(120, 4)` and `(30, 4)` are the split shapes of `load_iris`, not `load_breast_cancer`.
- **Option D (Incorrect):** All 30 features are in `data.data` (`30`, not `29`), and `0.9386` was the single depth-4 decision tree's test score.

</details>

---

### 72. Question

Look closely at Cell 11 of `Untitled6.ipynb`:

```python
import numpy as np

def gini(y):
  p = np.bincount(y)/len(y)
  return 1 - np.sum(p**2)

print("gini of a node:"), gini(y_train)
```

What does this exact line `print("gini of a node:"), gini(y_train)` evaluate to in a Jupyter notebook cell, and why?

- [ ] **A.** It prints `gini of a node:` on one line and displays `(None, np.float64(0.4702...))` as the cell's return expression because the comma outside `print(...)` forms a 2-tuple `(print(...), gini(y_train))`
- [ ] **B.** It prints `gini of a node: 0.4702` cleanly as a single string without `None`
- [ ] **C.** It raises a `SyntaxError` because a comma cannot follow a `print()` call
- [ ] **D.** It returns `0.0` because `np.bincount(y)` always sums to zero

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Observed directly in `Untitled6.ipynb` Cell 11: `print("gini of a node:")` returns `None`, and the trailing comma creates a Python tuple `(None, np.float64(0.4702427243086583))`, which Jupyter displays as the last expression! To print inline, `gini(y_train)` needed to be inside `print("gini of a node:", gini(y_train))`.
- **Option B (Incorrect):** Putting `, gini(y_train)` outside the closing parenthesis produces a tuple containing `None`, not a formatted print line.
- **Option C (Incorrect):** Comma-separated expressions are valid tuple syntax in Python.
- **Option D (Incorrect):** `np.bincount(y_train) / len(y_train)` yields `[172/455, 283/455]` summing to `1.0`, giving `1 - ∑ p² ≈ 0.4702`.

</details>

---

### 73. Question

Examine the Iris Random Forest code from `test_objective/random forest.ipynb`:

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
print("Predicted species:", iris.target_names[prediction[0]])
```

What happens if you pass `new_flower = [5.1, 3.5, 1.4, 0.2]` (1D list) instead of `[[5.1, 3.5, 1.4, 0.2]]` (2D list) to `model.predict(new_flower)`?

- [ ] **A.** Scikit-learn raises a `ValueError` expecting a 2D array `(n_samples, n_features)` instead of a 1D array
- [ ] **B.** Scikit-learn treats the 4 numbers as 4 separate flowers with 1 feature each and succeeds
- [ ] **C.** Scikit-learn automatically reshapes it and prints `Predicted species: setosa`
- [ ] **D.** `prediction[0]` returns `'setosa'` as a string directly instead of an integer index

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `model.predict()` requires a 2D array-like input of shape `(n_samples, n_features)`. Passing a 1D list of 4 values triggers `ValueError: Expected 2D array, got 1D array instead`.
- **Option B (Incorrect):** Even if reshaped to `(4, 1)`, 1 feature would mismatch the 4 features the model was trained on.
- **Option C (Incorrect):** Scikit-learn deliberately does not auto-reshape 1D inputs to avoid ambiguity between 1 sample × 4 features and 4 samples × 1 feature.
- **Option D (Incorrect):** `y` is integer-encoded (`0, 1, 2`), so `model.predict()` returns integer class indices, not species strings.

</details>

---

### 74. Question

In `Pre-Read.md` Section D, notice the subtle difference in how `tree0` and `rf` are called:

```python
tree0 = rf.estimators_[0]
tree1 = rf.estimators_[1]

print("Tree 0 predictions on first 5 test rows:", tree0.predict(X_test.iloc[:5].values))
print("Tree 1 predictions on first 5 test rows:", tree1.predict(X_test.iloc[:5].values))
print("Forest (majority vote) predictions on first 5 test rows:", rf.predict(X_test.iloc[:5]))
```

Actual output:
```rust
Tree 0 predictions on first 5 test rows: [1. 1. 0. 0. 0.]
Tree 1 predictions on first 5 test rows: [1. 1. 0. 0. 0.]
Forest (majority vote) predictions on first 5 test rows: [1 1 0 1 1]
```

Which details about this snippet and output are accurate? (Select all that apply)

- [ ] **A.** `tree0.predict(...)` receives `.values` (a NumPy array) because individual estimators inside `RandomForestClassifier` are fitted on NumPy arrays without DataFrame column names
- [ ] **B.** `tree0.predict(...)` outputs float values (`1.`, `0.`) while `rf.predict(...)` outputs integer labels (`1`, `0`) mapped back through `rf.classes_`
- [ ] **C.** Both `tree0` and `tree1` predicted `0` on rows index 3 and 4, yet the full 100-tree forest voted `1` on those rows
- [ ] **D.** Passing `X_test.iloc[:5]` directly to `rf.predict(...)` fails because `rf` was trained on a DataFrame

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Internally `RandomForestClassifier` fits its base `DecisionTreeClassifier` estimators on stripped NumPy arrays, so passing a DataFrame directly to `tree0.predict(X_test.iloc[:5])` triggers a feature-names warning (avoided by `.values`).
- **Option B (Correct):** As shown in the actual output, `tree0`/`tree1` return float64 arrays `[1. 1. 0. 0. 0.]` while `rf.predict` maps back to integer class dtype `[1 1 0 1 1]`.
- **Option C (Correct):** Rows 3 and 4 (0-indexed) flipped from `0` in trees 0 and 1 to `1` in the full 100-tree vote.
- **Option D (Incorrect):** `rf.predict(X_test.iloc[:5])` runs cleanly and produces `[1 1 0 1 1]`.

</details>

---

### 75. Question

Look at `RandomForest.ipynb` Cell 12:

```python
single_tree = DecisionTreeClassifier(max_depth=4, random_state=42)
single_tree.fit(X_train, y_train)

best_forest = RandomForestClassifier(
    n_estimators=100,
    max_depth=4,
    random_state=42
)
best_forest.fit(X_train, y_train)

print("Single Tree - Test:", single_tree.score(X_test, y_test))
print("Random Forest - Test:", best_forest.score(X_test, y_test))
```

Output:
```rust
Single Tree - Test: 0.9385964912280702
Random Forest - Test: 0.956140350877193
```

On this 114-sample Breast Cancer test set, how many MORE test patients did `best_forest` classify correctly compared to `single_tree`?

- [ ] **A.** 1 patient
- [ ] **B.** 2 patients
- [ ] **C.** 5 patients
- [ ] **D.** 18 patients

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** 1 patient out of 114 is `1 / 114 ≈ 0.00877`, whereas `0.956140 - 0.938596 = 0.017544`.
- **Option B (Correct):** `0.9385964912280702 × 114 = 107` correct predictions; `0.956140350877193 × 114 = 109` correct predictions. `109 - 107 = 2` more patients classified correctly.
- **Option C (Incorrect):** 5 patients would correspond to a `5 / 114 ≈ 4.39%` gap.
- **Option D (Incorrect):** 18 patients would be a `15.8%` gap.

</details>

---
### 76. Question

Examine the `max_depth` loop in `Untitled6.ipynb` Cell 14:

```python
depths = range(1, 10)
train_scores, test_scores = [], []

for d in depths:
    t = DecisionTreeClassifier(max_depth=d, random_state=42)
    t.fit(X_train, y_train)

    train_scores.append(t.score(X_train, y_train))
    test_scores.append(t.score(X_test, y_test))
```

How many `DecisionTreeClassifier` models are trained in total, and what is `len(train_scores)` after the loop completes?

- [ ] **A.** 10 models; `len(train_scores) == 10`
- [ ] **B.** 9 models; `len(train_scores) == 9`
- [ ] **C.** 8 models; `len(train_scores) == 8`
- [ ] **D.** 1 model overwritten 9 times; `len(train_scores) == 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python's `range(1, 10)` excludes the upper bound `10`, yielding `[1, 2, 3, 4, 5, 6, 7, 8, 9]`.
- **Option B (Correct):** `range(1, 10)` has 9 elements (`1` through `9`), so 9 separate trees are fitted and 9 scores are appended to `train_scores` and `test_scores`.
- **Option C (Incorrect):** `range(1, 10)` includes `9`, giving 9 iterations, not 8.
- **Option D (Incorrect):** A new `DecisionTreeClassifier` is created and appended on every iteration, so `len(train_scores)` is `9`.

</details>

---

### 77. Question

Look at the `n_estimators` tuning loop from `RandomForest.ipynb` Cell 9:

```python
for n in [1, 5, 10, 50, 100, 200]:
    f = RandomForestClassifier(n_estimators=n, random_state=42)
    f.fit(X_train, y_train)

    print(f"n_estimators={n}: Test accuracy = {f.score(X_test, y_test):.4f}")
```

Actual output:
```rust
n_estimators=1: Test accuracy = 0.9474
n_estimators=5: Test accuracy = 0.9386
n_estimators=10: Test accuracy = 0.9386
n_estimators=50: Test accuracy = 0.9561
n_estimators=100: Test accuracy = 0.9561
n_estimators=200: Test accuracy = 0.9561
```

What does `f.score(X_test, y_test)` compute internally, and why did `n=50`, `100`, and `200` print the exact same `0.9561`?

Select all correct statements.

- [ ] **A.** `f.score(X_test, y_test)` computes mean accuracy on `(X_test, y_test)`, equivalent to `accuracy_score(y_test, f.predict(X_test))`
- [ ] **B.** Once `n_estimators` reached `50`, the ensemble stabilized at `109 / 114 = 0.95614...` correct test predictions, and adding trees up to 200 did not change any test classification
- [ ] **C.** `RandomForestClassifier` caps internal tree building at `50` regardless of `n_estimators`
- [ ] **D.** Passing `random_state=42` inside the loop ensures the first `n` trees in larger forests start from the same seed sequence

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** For classifiers in scikit-learn, `.score(X, y)` returns mean classification accuracy.
- **Option B (Correct):** Beyond 50 trees on this dataset, test accuracy plateaued at `109/114 ≈ 0.9561`.
- **Option C (Incorrect):** `f.estimators_` actually contains `100` and `200` trees respectively; the predictions just stabilized at the same 109/114 accuracy.
- **Option D (Correct):** With `random_state=42`, scikit-learn generates the estimator sequence deterministically from the same seed.

</details>

---

### 78. Question

Look at Cell 27 of `test_objective/random forest.ipynb`:

```python
for feature, importance in zip(
    iris.feature_names,
    model.feature_importances_
):
    print(f"{feature}: {importance:.3f}")
```

What happens if you accidentally pass `iris.target_names` instead of `iris.feature_names` to `zip(...)`?

- [ ] **A.** `zip` stops after 3 iterations (matching the 3 Iris classes) and silently drops the 4th feature's importance while labeling the first 3 importances with species names (`setosa`, `versicolor`, `virginica`)
- [ ] **B.** `zip` raises a `ValueError` because `len(iris.target_names)` (3) != `len(model.feature_importances_)` (4)
- [ ] **C.** `model.feature_importances_` automatically resizes to length 3
- [ ] **D.** Python pads `iris.target_names` with `None` for the 4th feature

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By default (`strict=False`), Python's `zip()` stops at the shortest iterable (`len(iris.target_names) == 3`), silently mislabeling the first 3 feature importances with target names and omitting the 4th!
- **Option B (Incorrect):** `zip()` only raises `ValueError` if `strict=True` is explicitly passed in Python 3.10+.
- **Option C (Incorrect):** `model.feature_importances_` always has length equal to `n_features_in_` (4).
- **Option D (Incorrect):** `itertools.zip_longest` pads with `None`, not built-in `zip`.

</details>

---

### 79. Question

Compare the two `train_test_split` calls across `RandomForest.ipynb` and `Untitled6.ipynb`:

```python
# RandomForest.ipynb (Cell 2)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Untitled6.ipynb (Cell 4)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=3
)
```

Which statements accurately compare these two splits on `load_breast_cancer()` (212 class-0, 357 class-1)? (Select all that apply)

- [ ] **A.** Both produce `X_train` with 455 rows and `X_test` with 114 rows
- [ ] **B.** The `RandomForest.ipynb` split uses `stratify=y`, keeping class-0 at ~37% in both train (`170/455`) and test (`42/114`)
- [ ] **C.** The `Untitled6.ipynb` split omits `stratify=y`, so `y_train` (`172/455`) and `y_test` (`40/114`) can deviate slightly from the exact dataset class ratio
- [ ] **D.** Omitting `stratify=y` converts the dataset from binary classification into regression

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both use `test_size=0.2` on 569 rows, giving 455 train and 114 test samples.
- **Option B (Correct):** Stratified splitting preserves `212/569 = 37.26%` class-0 (`170/455 = 37.36%`, `42/114 = 36.84%`).
- **Option C (Correct):** Without stratification (`random_state=3`), class counts landed at `172/283` in train and `40/74` in test (`40/114 = 35.09%`).
- **Option D (Incorrect):** `y` remains binary `{0, 1}` regardless of `stratify`.

</details>

---

### 80. Question

Suppose you run the code from `Pre-Read.md` Section F:

```python
import joblib
import numpy as np

joblib.dump(rf, 'random_forest_model.joblib')
loaded_rf = joblib.load('random_forest_model.joblib')

original_preds = rf.predict(X_test)
loaded_preds = loaded_rf.predict(X_test)
print(np.array_equal(original_preds, loaded_preds))
```

What happens if you instead call `joblib.dump(rf, 'random_forest_model.joblib')` BEFORE calling `rf.fit(X_train, y_train)`?

- [ ] **A.** `joblib.dump` succeeds, but calling `loaded_rf.predict(X_test)` raises `NotFittedError` because `rf` was never fitted before saving
- [ ] **B.** `joblib.dump` automatically fits `rf` on `X_train, y_train` before writing the file
- [ ] **C.** `joblib.load` returns `None` if a model has not been fitted yet
- [ ] **D.** `loaded_rf.predict(X_test)` outputs all zeros silently

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `joblib` serializes the object's current state; an unfitted `RandomForestClassifier` has no `estimators_` attribute, so `loaded_rf.predict(X_test)` raises `sklearn.exceptions.NotFittedError`.
- **Option B (Incorrect):** `joblib.dump` has no access to training data and never runs `.fit()`.
- **Option C (Incorrect):** `joblib.load` restores the unfitted `RandomForestClassifier` instance, not `None`.
- **Option D (Incorrect):** Scikit-learn always raises `NotFittedError` rather than silently returning zeros.

</details>

---

### 81. Question

Consider Cell 13 of `Untitled6.ipynb`:

```python
tree2 = DecisionTreeClassifier(random_state=0, max_depth=4)
tree2.fit(X_train, y_train)

plot_tree(
    tree2,
    feature_names=data.feature_names,
    class_names=data.target_names,
    filled=True,
    fontsize=8
)
```

What does `filled=True` do in `plot_tree`?

- [ ] **A.** It fills missing values in `X_train` with the column median
- [ ] **B.** It colors each plotted node box according to its majority class and class purity (deeper color = lower Gini impurity)
- [ ] **C.** It forces every leaf node to reach 100% purity by ignoring `max_depth=4`
- [ ] **D.** It replaces `gini` values with `entropy` in the diagram

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `plot_tree` is purely a visualization function and never imputes data.
- **Option B (Correct):** `filled=True` shades node boxes by dominant class (e.g., orange vs blue for binary classes) with color saturation reflecting purity.
- **Option C (Incorrect):** `plot_tree` visualizes an already-fitted tree and cannot change `max_depth=4`.
- **Option D (Incorrect):** Impurity metric is controlled by `criterion` in `DecisionTreeClassifier`, not `filled=True`.

</details>

---

### 82. Question

Look at `RandomForest.ipynb` Cell 10:

```python
for n in [3, 4, 5, 6, 7]:
    f = RandomForestClassifier(n_estimators=50, max_depth=n, random_state=42)
    f.fit(X_train, y_train)

    print(f"max_depth={n}: Test accuracy = {f.score(X_test, y_test):.4f}")
```

If you wanted to inspect the maximum depth actually reached by the *first* tree of the last fitted forest (`n=7`), which expression returns it in scikit-learn?

- [ ] **A.** `f.estimators_[0].get_depth()`
- [ ] **B.** `f.max_depth()`
- [ ] **C.** `len(f.estimators_[0])`
- [ ] **D.** `f.score(X_test, y_test)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each element in `f.estimators_` is a `DecisionTreeClassifier`, which provides `.get_depth()` to return the actual depth of that fitted tree (`<= 7`).
- **Option B (Incorrect):** `f.max_depth` is an integer hyperparameter attribute (`7`), not a callable method, and does not report the realized depth of individual trees.
- **Option C (Incorrect):** `DecisionTreeClassifier` does not implement `__len__`.
- **Option D (Incorrect):** `.score()` returns accuracy, not tree depth.

</details>

---

### 83. Question

Look at the custom `gini(y)` function in `Untitled6.ipynb` Cell 11:

```python
def gini(y):
  p = np.bincount(y)/len(y)
  return 1 - np.sum(p**2)
```

If `y = np.array([0, 0, 1, 1])`, what does `gini(y)` return?

- [ ] **A.** `0.0`
- [ ] **B.** `0.25`
- [ ] **C.** `0.5`
- [ ] **D.** `1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.0` occurs only when all samples belong to a single class (pure node).
- **Option B (Incorrect):** `p = [0.5, 0.5]`, `p**2 = [0.25, 0.25]`, `sum = 0.5`, `1 - 0.5 = 0.5` (not `0.25`).
- **Option C (Correct):** `np.bincount([0, 0, 1, 1])` gives `[2, 2]`; dividing by `len(y) = 4` gives `p = [0.5, 0.5]`; `1 - (0.5² + 0.5²) = 1 - 0.5 = 0.5`.
- **Option D (Incorrect):** Gini impurity can never reach `1.0` for finite classes (`max = 1 - 1/K = 0.5` for 2 classes).

</details>

---

### 84. Question

What bug occurs if you call `gini(y)` from `Untitled6.ipynb` on string labels `y = np.array(['benign', 'malignant', 'benign'])`?

- [ ] **A.** `np.bincount(y)` raises a `TypeError` (or `ValueError`) because `np.bincount` only accepts non-negative integer arrays, not strings
- [ ] **B.** `gini(y)` returns `0.4444` automatically
- [ ] **C.** `np.sum(p**2)` converts strings to ASCII values and returns `0.5`
- [ ] **D.** `len(y)` returns `0` for string arrays

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.bincount` requires 1D arrays of non-negative integers; passing strings fails with a type conversion error. (`np.unique(y, return_counts=True)` would be needed for string labels.)
- **Option B (Incorrect):** It crashes inside `np.bincount(y)` before computing proportions.
- **Option C (Incorrect):** `np.bincount` does not convert arbitrary strings to ASCII integers.
- **Option D (Incorrect):** `len(y)` works (`3`), while `np.bincount(y)` fails.

</details>

---

### 85. Question

In `RandomForest.ipynb` Cell 5–6, a `RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)` is trained on `X_train` (455 rows) and achieves:

```rust
Train accuracy: 0.9934065934065934
Test accuracy: 0.956140350877193
```

What happens in `RandomForest.ipynb` Cell 7–8 when `y_pred = forest.predict(X_test)` is run?

- [ ] **A.** `y_pred` is a 1D NumPy array of length `114` containing predicted integer labels `0` and `1`
- [ ] **B.** `y_pred` is a 2D array of shape `(114, 2)` containing class probabilities
- [ ] **C.** `y_pred` is a 1D array of length `455` containing training predictions
- [ ] **D.** `y_pred` is a single scalar float equal to `0.9561`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 8 output confirms `y_pred` is a 1D array of `0`s and `1`s with length `114` (matching `X_test.shape[0]`).
- **Option B (Incorrect):** A `(114, 2)` probability matrix is returned by `forest.predict_proba(X_test)`, not `forest.predict(X_test)`.
- **Option C (Incorrect):** `455` is the length of `X_train`, whereas `predict(X_test)` predicts for the `114` test rows.
- **Option D (Incorrect):** `0.9561` is returned by `forest.score(X_test, y_test)`, not `predict`.

</details>

---

### 86. Question

Look at `test_objective/random forest.ipynb` Cell 29:

```python
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2%}")
```

If `y_test` has 30 flowers and the Random Forest predicts 28 correctly, what exact string does `print(f"Accuracy: {accuracy:.2%}")` output?

- [ ] **A.** `Accuracy: 0.93%`
- [ ] **B.** `Accuracy: 93.33%`
- [ ] **C.** `Accuracy: 93.33`
- [ ] **D.** `Accuracy: 28/30`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python's `:.2%` format specifier automatically multiplies the proportion (`28/30 = 0.93333...`) by `100` and appends `%`.
- **Option B (Correct):** `28 / 30 = 0.933333...`, formatted with `:.2%` gives `93.33%` (matching the notebook's Cell 18 markdown note).
- **Option C (Incorrect):** `:.2%` includes the trailing `%` symbol.
- **Option D (Incorrect):** `accuracy_score` returns a float proportion, not a fraction string.

</details>

---

### 87. Question

Suppose a `RandomForestClassifier` (`rf`) is fitted on the Iris dataset (`n_estimators=100, random_state=42`). Which expressions are valid and evaluate without error? (Select all that apply)

- [ ] **A.** `len(rf.estimators_) == 100`
- [ ] **B.** `rf.feature_importances_.shape == (4,)`
- [ ] **C.** `rf.predict_proba([[5.1, 3.5, 1.4, 0.2]]).shape == (1, 3)`
- [ ] **D.** `rf.estimators_[100].predict([[5.1, 3.5, 1.4, 0.2]])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `rf.estimators_` has length equal to `n_estimators` (`100`).
- **Option B (Correct):** Iris has 4 features, so `feature_importances_` has shape `(4,)`.
- **Option C (Correct):** Iris has 3 classes (`0, 1, 2`), so `predict_proba` for 1 sample returns shape `(1, 3)` (specifically `[[1., 0., 0.]]`).
- **Option D (Incorrect):** Python lists are 0-indexed (`0` to `99`), so `rf.estimators_[100]` raises an `IndexError`.

</details>

---

### 88. Question

A developer inspects the trained `RandomForestClassifier` from `Pre-Read.md` (`feature_cols = ['age', 'income', 'credit_score', 'loan_amount']`) and prints:

```rust
age: 0.1832
income: 0.2778
credit_score: 0.3802
loan_amount: 0.1589
```

Which line of Python code accurately extracts the name of the single most important feature (`'credit_score'`) programmatically?

- [ ] **A.** `feature_cols[np.argmax(rf.feature_importances_)]`
- [ ] **B.** `feature_cols[np.argmin(rf.feature_importances_)]`
- [ ] **C.** `rf.feature_importances_[0]`
- [ ] **D.** `max(rf.feature_importances_)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.argmax(rf.feature_importances_)` returns index `2` (the position of `0.3802`), and `feature_cols[2]` returns `'credit_score'`.
- **Option B (Incorrect):** `np.argmin` returns index `3` (`'loan_amount'`, the least important feature).
- **Option C (Incorrect):** `rf.feature_importances_[0]` returns the float `0.1832` (for `'age'`), not the highest feature's name.
- **Option D (Incorrect):** `max(rf.feature_importances_)` returns the float `0.3802`, not the feature name string.

</details>

---

### 89. Question

You run `RandomForestClassifier(n_estimators=100, oob_score=True, random_state=42).fit(X_train, y_train)` on the stratified Breast Cancer split (`X_train` shape `(455, 30)`).

After fitting, what does `rf.oob_decision_function_` contain?

- [ ] **A.** An array of shape `(455, 2)` giving each training sample's out-of-bag predicted probability for class `0` and class `1`
- [ ] **B.** An array of shape `(114, 2)` giving test-set probabilities
- [ ] **C.** A single scalar float representing the forest's OOB accuracy
- [ ] **D.** The 30 feature importance scores

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When `oob_score=True`, `oob_decision_function_` has shape `(n_train_samples, n_classes)` = `(455, 2)`, holding averaged OOB class probabilities for each training sample.
- **Option B (Incorrect):** OOB attributes are computed on `X_train` (455 rows), never `X_test` (114 rows).
- **Option C (Incorrect):** The single scalar OOB accuracy is stored in `rf.oob_score_` (`0.9538` here), whereas `oob_decision_function_` stores per-sample class probabilities.
- **Option D (Incorrect):** Feature importances are stored in `rf.feature_importances_`.

</details>

---

### 90. Question

Consider the following code using `DecisionTreeClassifier` and `RandomForestClassifier`:

```python
from sklearn.ensemble import RandomForestClassifier

rf = RandomForestClassifier(n_estimators=50, max_depth=4, bootstrap=False, oob_score=True, random_state=42)
rf.fit(X_train, y_train)
```

What happens when `.fit(X_train, y_train)` executes?

- [ ] **A.** It raises a `ValueError` because `oob_score=True` is only available when `bootstrap=True`
- [ ] **B.** It fits silently and sets `rf.oob_score_ = 1.0`
- [ ] **C.** It ignores `bootstrap=False` and forces `bootstrap=True` automatically
- [ ] **D.** It computes `oob_score_` using `X_test` instead

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without bootstrap sampling (`bootstrap=False`), every tree trains on 100% of `X_train`, leaving zero out-of-bag rows; scikit-learn raises `ValueError: Out of bag estimation only available if bootstrap=True`.
- **Option B (Incorrect):** Scikit-learn explicitly forbids this contradictory combination via an exception.
- **Option C (Incorrect):** Scikit-learn does not silently override `bootstrap=False`.
- **Option D (Incorrect):** `.fit()` has no reference to `X_test`.

</details>

---

### 91. Question

A student tries to inspect the trees inside `RandomForestClassifier` before calling `.fit()`:

```python
rf = RandomForestClassifier(n_estimators=100, random_state=42)
print(len(rf.estimators_))
```

What is the result of running this snippet?

- [ ] **A.** It prints `100`
- [ ] **B.** It prints `0`
- [ ] **C.** It raises an `AttributeError` because `estimators_` is only created during `.fit()`
- [ ] **D.** It prints `None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** In scikit-learn, attributes ending with a trailing underscore (`estimators_`, `feature_importances_`, `classes_`) do not exist until `.fit()` is called.
- **Option B (Incorrect):** The attribute does not exist yet, so `len(...)` cannot evaluate to `0`.
- **Option C (Correct):** Accessing `rf.estimators_` prior to `.fit()` raises `AttributeError: 'RandomForestClassifier' object has no attribute 'estimators_'`.
- **Option D (Incorrect):** No `None` value is pre-assigned to `estimators_`.

</details>

---

### 92. Question

Examine the following two snippets trained on the same `(X_train, y_train)`:

```python
# Model A
mA = RandomForestClassifier(n_estimators=100, max_features='sqrt', random_state=42)
mA.fit(X_train, y_train)

# Model B
mB = RandomForestClassifier(n_estimators=100, max_features=None, random_state=42)
mB.fit(X_train, y_train)
```

Suppose `X_train` has 30 features (`load_breast_cancer`). **Which statement accurately describes the difference between `mA` and `mB`?**

- [ ] **A.** `mA` considers `5` (`int(sqrt(30))`) random features per split (Random Forest), whereas `mB` considers all `30` features at every split (pure Bagging of decision trees)
- [ ] **B.** `mB` raises a `ValueError` because `max_features=None` disables tree splitting completely
- [ ] **C.** `mA` builds 5 trees while `mB` builds 30 trees
- [ ] **D.** `mA` samples rows with replacement while `mB` samples rows without replacement

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In scikit-learn (`>= 1.1`), `max_features='sqrt'` selects `int(sqrt(30)) = 5` features per split, whereas `max_features=None` (or `1.0`) considers all `30` features at every split—reducing Random Forest to pure Bagging.
- **Option B (Incorrect):** `max_features=None` is completely valid and means "use all `n_features` at each split."
- **Option C (Incorrect):** Both build `n_estimators=100` trees.
- **Option D (Incorrect):** Both use `bootstrap=True` (sampling rows with replacement) by default.

</details>

---

### 93. Question

Look at the following scikit-learn pipeline check:

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV

param_grid = {
    'n_estimators': [50, 100],
    'max_depth': [3, 4, 5],
    'max_features': ['sqrt', 'log2']
}

grid = GridSearchCV(RandomForestClassifier(random_state=42), param_grid, cv=5)
grid.fit(X_train, y_train)
```

Which statements about this `GridSearchCV` execution are true? (Select all that apply)

- [ ] **A.** There are `2 × 3 × 2 = 12` unique hyperparameter combinations in `param_grid`
- [ ] **B.** With 5-fold CV (`cv=5`), `GridSearchCV` fits `60` Random Forest models during cross-validation (plus `1` final refit of the best model on full `X_train` since `refit=True` by default)
- [ ] **C.** `grid.best_estimator_` is a fitted `RandomForestClassifier` ready for `grid.predict(X_test)`
- [ ] **D.** `GridSearchCV` evaluates every parameter combination directly on `(X_test, y_test)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `2 (n_estimators) × 3 (max_depth) × 2 (max_features) = 12` configurations.
- **Option B (Correct):** `12 × 5 = 60` CV folds are fitted, and with default `refit=True`, 1 additional forest is fitted on the full `X_train` using `best_params_`.
- **Option C (Correct):** `grid.best_estimator_` holds the refitted `RandomForestClassifier`, and `grid.predict(X_test)` delegates to it.
- **Option D (Incorrect):** `GridSearchCV.fit(X_train, y_train)` uses internal folds of `X_train` and never sees `X_test`.

</details>

---

### 94. Question

Consider a binary `RandomForestClassifier` with `n_estimators=4` and `classes_ = array([0, 1])`. For a single test sample `x`, the 4 trees return `predict_proba` vectors:

- Tree 0: `[0.80, 0.20]`
- Tree 1: `[0.60, 0.40]`
- Tree 2: `[0.45, 0.55]`
- Tree 3: `[0.35, 0.65]`

What do `rf.predict_proba([x])` and `rf.predict([x])` return in scikit-learn?

- [ ] **A.** `predict_proba`: `[[0.55, 0.45]]`; `predict`: `[0]`
- [ ] **B.** `predict_proba`: `[[0.50, 0.50]]`; `predict`: `[0]`
- [ ] **C.** `predict_proba`: `[[0.45, 0.55]]`; `predict`: `[1]`
- [ ] **D.** `predict_proba`: `[[0.80, 0.65]]`; `predict`: `[0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Average probability for class `0` = `(0.80 + 0.60 + 0.45 + 0.35) / 4 = 2.20 / 4 = 0.55`. Average probability for class `1` = `(0.20 + 0.40 + 0.55 + 0.65) / 4 = 1.80 / 4 = 0.45`. Since `0.55 > 0.45`, `predict` outputs `[0]`. (Note that hard-majority vote of `[0, 0, 1, 1]` would have been a 2-2 tie, whereas scikit-learn's probability averaging resolves it cleanly to `0`!)
- **Option B (Incorrect):** `0.50` is what hard vote proportions `[2/4, 2/4]` would give, not soft averaged probabilities.
- **Option C (Incorrect):** Class `0` average is `0.55`, not `0.45`.
- **Option D (Incorrect):** Averaged probabilities must sum to `1.0`; taking column-wise max gives `0.80 + 0.65 = 1.45`.

</details>

---

### 95. Question

Look at `Untitled6.ipynb` Cell 4–6 vs `RandomForest.ipynb` Cell 2–4:
In `Untitled6.ipynb`:
- `DecisionTreeClassifier(random_state=0)` got `Train Accuracy: 1.0`, `Test Accuracy: 0.9035` (`103/114`)
In `RandomForest.ipynb`:
- `RandomForestClassifier(n_estimators=100, random_state=42)` got `Train accuracy: 1.0`, `Test accuracy: 0.9561` (`109/114`)

Why should you be cautious before attributing the entire `0.9561 - 0.9035 = 5.26%` difference solely to Random Forest vs. Decision Tree across these two specific cells?

- [ ] **A.** They used different `train_test_split` configurations (`random_state=3` without `stratify` in `Untitled6.ipynb` vs. `random_state=42` with `stratify=y` in `RandomForest.ipynb`), so the two models were evaluated on different test sets
- [ ] **B.** `Untitled6.ipynb` used `load_iris()` while `RandomForest.ipynb` used `load_breast_cancer()`
- [ ] **C.** `DecisionTreeClassifier` defaults to `n_estimators=100`
- [ ] **D.** `accuracy_score` and `.score()` compute different metrics

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A fair comparison requires identical `X_train, X_test, y_train, y_test` splits (as done properly in `RandomForest.ipynb` Cell 12, where both `single_tree` and `best_forest` share the exact `stratify=y, random_state=42` split, yielding `0.9386` vs `0.9561`).
- **Option B (Incorrect):** Both notebooks used `load_breast_cancer()`.
- **Option C (Incorrect):** `DecisionTreeClassifier` is always a single tree and has no `n_estimators` parameter.
- **Option D (Incorrect):** For classification, `accuracy_score(y_test, y_pred)` and `.score(X_test, y_test)` compute the exact same accuracy metric.

</details>

---

### 96. Question

In `Pre-Read.md` Section B, `RandomForestClassifier` is initialized with `max_depth=5`, whereas in `RandomForest.ipynb` Cell 5 it is initialized with `max_depth=4`. What happens if `max_depth` is **omitted** (left as default `max_depth=None`)?

- [ ] **A.** Each tree in the forest expands nodes until all leaves are pure (Gini = 0) or until all leaves contain fewer than `min_samples_split` samples
- [ ] **B.** Each tree stops at depth `3` by default
- [ ] **C.** `RandomForestClassifier` refuses to run unless `max_depth` is explicitly supplied
- [ ] **D.** Every tree in the forest becomes a linear logistic model

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By default, `max_depth=None`, letting each bootstrap tree grow deeply until leaves are pure or hit `min_samples_split` / `min_samples_leaf` limits (producing `Train accuracy: 1.0` in `RandomForest.ipynb` Cell 4).
- **Option B (Incorrect):** There is no implicit depth limit of `3`.
- **Option C (Incorrect):** `max_depth` is optional and defaults to `None`.
- **Option D (Incorrect):** Trees remain decision trees regardless of `max_depth`.

</details>

---

### 97. Question

Look at `RandomForest.ipynb` Cell 7–9 and `Untitled6.ipynb` Cell 8. Suppose you run:

```python
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
```

Which attributes are available on `rf` after `.fit()` completes? (Select all that apply)

- [ ] **A.** `rf.estimators_` (list of 100 fitted `DecisionTreeClassifier` objects)
- [ ] **B.** `rf.feature_importances_` (1D NumPy array of shape `(n_features,)`)
- [ ] **C.** `rf.classes_` (array of unique target labels seen in `y_train`)
- [ ] **D.** `rf.n_features_in_` (number of input features seen during `.fit()`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `estimators_` stores all `n_estimators` fitted base trees.
- **Option B (Correct):** `feature_importances_` stores the normalized mean impurity reduction per feature.
- **Option C (Correct):** `classes_` stores the sorted unique class labels (e.g., `array([0, 1])` for Breast Cancer, `array([0, 1, 2])` for Iris).
- **Option D (Correct):** `n_features_in_` stores the integer number of features (`30` for Breast Cancer, `4` for Iris).

</details>

---

### 98. Question

Suppose a `RandomForestClassifier` is trained with `max_features='log2'` on a dataset with `64` features.

How many candidate features does each tree evaluate at every split?

- [ ] **A.** `8` features
- [ ] **B.** `6` features
- [ ] **C.** `16` features
- [ ] **D.** `64` features

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `8` corresponds to `max_features='sqrt'` (`√64 = 8`), not `'log2'`.
- **Option B (Correct):** `log2(64) = 6`, because `2⁶ = 64`. So `max_features='log2'` selects 6 features at each split.
- **Option C (Incorrect):** `16` corresponds to `max_features=0.25` (`0.25 × 64 = 16`).
- **Option D (Incorrect):** `64` corresponds to `max_features=None` or `1.0`.

</details>

---

### 99. Question

A data scientist writes:

```python
rf1 = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)
rf2 = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)
```

Assuming `X_train` and `y_train` are unchanged, **what will `np.array_equal(rf1.predict(X_test), rf2.predict(X_test))` and `np.allclose(rf1.feature_importances_, rf2.feature_importances_)` evaluate to?**

- [ ] **A.** Both `True`, because `random_state=42` makes both bootstrap sampling and per-split feature sampling completely reproducible
- [ ] **B.** Both `False`, because Random Forests ignore `random_state` for bootstrap sampling
- [ ] **C.** `True` for `predict`, `False` for `feature_importances_`
- [ ] **D.** `False` for `predict`, `True` for `feature_importances_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Fixing `random_state=42` on identical training data produces identical bootstrap bags, identical feature subsets at every split, identical trees, identical `feature_importances_`, and identical test predictions.
- **Option B (Incorrect):** `random_state` explicitly seeds all randomness inside `RandomForestClassifier`.
- **Option C (Incorrect):** Since the fitted trees are identical, `feature_importances_` are identical too.
- **Option D (Incorrect):** Both predictions and importances match identically.

</details>

---

### 100. Question

In `Pre-Read.md` Section B, `RandomForestClassifier(n_estimators=n_est, max_depth=5, random_state=42)` was trained on a loan-approval dataset (`X_train` has `240` rows, `X_test` has `60` rows—check: `0.7083 * 240 = 170`, `0.5333 * 60 = 32`).

Look at the reported test accuracies:
- `n_estimators=10`: `test_acc = 0.6000`
- `n_estimators=50`: `test_acc = 0.5333`
- `n_estimators=100`: `test_acc = 0.6167`

On this 60-sample test set, how many test rows changed classification between `n_estimators=50` and `n_estimators=100` (net increase in correct predictions)?

- [ ] **A.** 3 more correct predictions
- [ ] **B.** 5 more correct predictions
- [ ] **C.** 8 more correct predictions
- [ ] **D.** 10 more correct predictions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3 / 60 = 0.0500` (`5.00%`), whereas `0.6167 - 0.5333 = 0.0834`.
- **Option B (Correct):** `0.5333 × 60 = 32` correct predictions; `0.6167 × 60 = 37` correct predictions. `37 - 32 = 5` net additional correct test predictions (`5 / 60 = 0.0833`).
- **Option C (Incorrect):** `8 / 60 = 0.1333`.
- **Option D (Incorrect):** `10 / 60 = 0.1667`.

</details>

---
### 101. Question

A training dataset has `N = 500` observations. A single tree in a `RandomForestClassifier` trains on a bootstrap sample of size `500` drawn uniformly with replacement.

What is the exact asymptotic probability (using `1 / e ≈ 0.3679` or `(1 - 1/500)⁵⁰⁰`) that any specific training observation is left Out-of-Bag (never selected in that tree's bootstrap sample)?

- [ ] **A.** `~0.1353` (`13.5%`)
- [ ] **B.** `~0.3675` (`36.8%`)
- [ ] **C.** `~0.5000` (`50.0%`)
- [ ] **D.** `~0.6325` (`63.2%`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.1353` equals `e⁻²`, not `e⁻¹`.
- **Option B (Correct):** Each draw has probability `1 - 1/500 = 0.998` of missing a given row. Across `500` independent draws with replacement, `(1 - 1/500)⁵⁰⁰ ≈ 0.3675` (`≈ e⁻¹ ≈ 36.8%`).
- **Option C (Incorrect):** `0.50` ignores the repeated-draw nature of sampling with replacement.
- **Option D (Incorrect):** `1 - 0.3675 = 0.6325` (`~63.2%`) is the probability that the observation *is* selected at least once (in-bag), not Out-of-Bag.

</details>

---

### 102. Question

A small dataset contains `N = 10` observations, and a bootstrap sample of size `10` is drawn with replacement.

What is the probability that observation #1 is NOT selected at all in that bootstrap sample? (Enter a decimal rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.3487`

#### Explanations:
1. On any single draw, the probability of picking observation #1 is `1 / 10 = 0.1`, so the probability of *not* picking observation #1 is `1 - 1/10 = 0.9`.
2. Because all `10` draws are independent and with replacement, the probability of missing observation #1 on every draw is `(0.9)¹⁰`.
3. Computing `(0.9)¹⁰ = 0.3486784401`, which rounds to `0.3487`.

</details>

---

### 103. Question

Recall the concrete example in `Notes.md`: a node contains `20` observations (`18` benign, `2` malignant).

What is the exact Gini impurity of this parent node before splitting? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.18`

#### Explanations:
1. Total observations `n = 20`. Class proportions are `p_benign = 18 / 20 = 0.90` and `p_malignant = 2 / 20 = 0.10`.
2. Gini impurity formula: `G = 1 - (p_benign² + p_malignant²)`.
3. `G = 1 - (0.90² + 0.10²) = 1 - (0.81 + 0.01) = 1 - 0.82 = 0.18`.

</details>

---

### 104. Question

In the same `20`-observation node (`18` benign, `2` malignant) from `Notes.md`, splitting on `gender == female` creates two child leaves: Left leaf (`18` benign, `0` malignant) and Right leaf (`0` benign, `2` malignant).

Which statements about the Gini calculation for this split are true? (Select all that apply)

- [ ] **A.** Left leaf Gini impurity is `0.0`
- [ ] **B.** Right leaf Gini impurity is `0.0`
- [ ] **C.** Weighted child Gini impurity is `0.0`, yielding a Gini impurity reduction of `0.18`
- [ ] **D.** Weighted child Gini impurity is `0.50` because there are two leaves

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - (1² + 0²) = 0.0`.
- **Option B (Correct):** `1 - (0² + 1²) = 0.0`.
- **Option C (Correct):** `(18/20)×0 + (2/20)×0 = 0.0`, so impurity reduction = `0.18 - 0.0 = 0.18`.
- **Option D (Incorrect):** Both child leaves are completely pure, so weighted Gini is `0.0`, not `0.50`.

</details>

---

### 105. Question

A tabular dataset has `p = 49` features. You compare four different `max_features` configurations in `RandomForestClassifier`.

Which feature counts per split match scikit-learn's behavior for `p = 49`? (Select all that apply)

- [ ] **A.** `max_features='sqrt'` -> `7` features per split
- [ ] **B.** `max_features='log2'` -> `5` features per split (`int(log2(49))`)
- [ ] **C.** `max_features=0.2` -> `9` features per split (`max(1, int(0.2 × 49))`)
- [ ] **D.** `max_features=None` -> `1` feature per split

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `int(√49) = 7`.
- **Option B (Correct):** `log2(49) ≈ 5.6147`, and `int(log2(49)) = 5`.
- **Option C (Correct):** `int(0.2 × 49) = int(9.8) = 9` (or `max(1, int(max_features * n_features))`).
- **Option D (Incorrect):** `max_features=None` evaluates all `49` features at each split, not `1`.

</details>

---

### 106. Question

You run `GridSearchCV` with `cv=5` (and default `refit=True`) on the following parameter grid for `RandomForestClassifier`:

```python
param_grid = {
    'n_estimators': [50, 100, 200],
    'max_depth': [3, 5],
    'max_features': ['sqrt', 'log2']
}
```

How many individual Decision Trees are trained across all 5 cross-validation folds (excluding the final `refit=True` model)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7000`

#### Explanations:
1. There are `2 (max_depth) × 2 (max_features) = 4` combinations for each value of `n_estimators`.
2. For each fold, the sum of trees across all 12 parameter combinations is `4 × (50 + 100 + 200) = 4 × 350 = 1400` trees.
3. Across `cv = 5` folds, total trees built during cross-validation = `5 × 1400 = 7000` trees.

</details>

---

### 107. Question

A 3-class `RandomForestClassifier` (`classes_ = [0, 1, 2]`) has `n_estimators = 5`. For a single test flower, the 5 trees output the following `predict_proba` vectors:

- Tree 0: `[0.7, 0.2, 0.1]`
- Tree 1: `[0.4, 0.5, 0.1]`
- Tree 2: `[0.3, 0.6, 0.1]`
- Tree 3: `[0.6, 0.3, 0.1]`
- Tree 4: `[0.5, 0.4, 0.1]`

What are the ensemble's averaged `predict_proba` values and final `predict()` output?

- [ ] **A.** `predict_proba`: `[[0.50, 0.40, 0.10]]`; `predict`: `[0]`
- [ ] **B.** `predict_proba`: `[[0.60, 0.40, 0.00]]`; `predict`: `[0]`
- [ ] **C.** `predict_proba`: `[[0.40, 0.50, 0.10]]`; `predict`: `[1]`
- [ ] **D.** `predict_proba`: `[[0.50, 0.40, 0.10]]`; `predict`: `[1]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Class 0 mean = `(0.7+0.4+0.3+0.6+0.5)/5 = 2.5/5 = 0.50`; Class 1 mean = `(0.2+0.5+0.6+0.3+0.4)/5 = 2.0/5 = 0.40`; Class 2 mean = `0.10`. Since `0.50` is highest, `predict` returns `[0]`.
- **Option B (Incorrect):** Hard vote counts would be `[3/5, 2/5, 0] = [0.60, 0.40, 0.00]`, whereas scikit-learn's `RandomForestClassifier` averages predicted probabilities (`[0.50, 0.40, 0.10]`).
- **Option C (Incorrect):** Class 0 mean (`0.50`) exceeds Class 1 mean (`0.40`).
- **Option D (Incorrect):** `argmax([0.50, 0.40, 0.10])` is class `0`, not `1`.

</details>

---

### 108. Question

A `RandomForestRegressor` contains `n_estimators = 5` trees. For a single house, the 5 trees predict `[120, 145, 130, 160, 145]` (in thousands of dollars).

What is the ensemble's predicted value? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `140`

#### Explanations:
1. `RandomForestRegressor` averages the numeric outputs across all `n_estimators` trees.
2. Sum of tree predictions = `120 + 145 + 130 + 160 + 145 = 700`.
3. Mean = `700 / 5 = 140`.

</details>

---

### 109. Question

Each individual decision tree in a bagged ensemble has prediction variance `σ² = 1.0`. You build an ensemble of `N = 25` trees.

Compare the ensemble prediction variance when trees are completely uncorrelated (`ρ = 0`) vs. positively correlated (`ρ = 0.2`) using `Var_ensemble = ρ·σ² + ((1 - ρ) / N)·σ²`.

- [ ] **A.** Uncorrelated: `0.040`; Correlated (`ρ = 0.2`): `0.232`
- [ ] **B.** Uncorrelated: `0.200`; Correlated (`ρ = 0.2`): `0.200`
- [ ] **C.** Uncorrelated: `0.040`; Correlated (`ρ = 0.2`): `0.008`
- [ ] **D.** Uncorrelated: `1.000`; Correlated (`ρ = 0.2`): `0.800`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When `ρ = 0`: `Var = σ² / N = 1.0 / 25 = 0.040`. When `ρ = 0.2`: `Var = 0.2(1.0) + (0.8 / 25)(1.0) = 0.200 + 0.032 = 0.232`.
- **Option B (Incorrect):** `1.0 / 25` is `0.04`, not `0.20` (`1 / √25`).
- **Option C (Incorrect):** Correlation increases variance (`0.232 > 0.040`), never lowers it below `σ² / N`.
- **Option D (Incorrect):** Averaging 25 trees reduces variance well below `1.0`.

</details>

---

### 110. Question

Inside a `RandomForestClassifier` with 4 features `[f0, f1, f2, f3]`, the mean unnormalized impurity decreases across the forest are `[12.0, 24.0, 6.0, 18.0]`.

What normalized `feature_importances_` array does scikit-learn store?

- [ ] **A.** `[0.20, 0.40, 0.10, 0.30]`
- [ ] **B.** `[0.12, 0.24, 0.06, 0.18]`
- [ ] **C.** `[0.25, 0.25, 0.25, 0.25]`
- [ ] **D.** `[0.50, 1.00, 0.25, 0.75]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total = `12.0 + 24.0 + 6.0 + 18.0 = 60.0`. Dividing each element by `60.0` gives `[12/60, 24/60, 6/60, 18/60] = [0.20, 0.40, 0.10, 0.30]`, summing to `1.0`.
- **Option B (Incorrect):** Dividing by `100` does not sum to `1.0` (`0.60 != 1.0`).
- **Option C (Incorrect):** Normalization preserves relative feature ratios rather than making them uniform.
- **Option D (Incorrect):** Dividing by the max (`24.0`) sums to `2.50`, not `1.0`.

</details>

---

### 111. Question

A tiny training set of 5 observations (`S1` to `S5`) is used to fit a 5-tree Random Forest with `oob_score=True`. After fitting, the out-of-bag predictions from only the trees that *excluded* each sample are:

```rust
S1 (true y=1): OOB tree votes = [1, 1, 0]
S2 (true y=0): OOB tree votes = [0, 0, 1]
S3 (true y=1): OOB tree votes = [0, 0]
S4 (true y=1): OOB tree votes = [1, 1, 1]
S5 (true y=0): OOB tree votes = [0, 0]
```

What is the resulting `oob_score_` (accuracy) for this 5-sample dataset? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.80`

#### Explanations:
1. Determine the OOB majority prediction per sample:
   - `S1`: `[1, 1, 0]` -> OOB pred `1` (matches true `1`) -> Correct
   - `S2`: `[0, 0, 1]` -> OOB pred `0` (matches true `0`) -> Correct
   - `S3`: `[0, 0]` -> OOB pred `0` (true `1`) -> Incorrect
   - `S4`: `[1, 1, 1]` -> OOB pred `1` (matches true `1`) -> Correct
   - `S5`: `[0, 0]` -> OOB pred `0` (matches true `0`) -> Correct
2. Total correct OOB predictions = `4` out of `5`.
3. `oob_score_ = 4 / 5 = 0.80`.

</details>

---

### 112. Question

In `RandomForest.ipynb` Cell 6, `RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)` trained on the Breast Cancer `X_train` (455 observations) reports:
`Train accuracy: 0.9934065934065934`.

How many training observations out of 455 did this forest misclassify? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
1. Number of correctly classified training rows = `0.9934065934065934 × 455 = 452`.
2. Number of misclassified training rows = `455 - 452 = 3`.

</details>

---

### 113. Question

Suppose you load `load_breast_cancer()` (`569` samples, `30` features, `2` classes) and run:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
rf.fit(X_train, y_train)
```

Which statements about the resulting shapes and values are correct? (Select all that apply)

- [ ] **A.** `rf.n_features_in_` equals `30`
- [ ] **B.** `rf.feature_importances_.shape` equals `(30,)`
- [ ] **C.** `rf.predict_proba(X_test).shape` equals `(114, 2)`
- [ ] **D.** `len(rf.estimators_)` equals `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Breast Cancer dataset has `30` features.
- **Option B (Correct):** One importance score is computed per input feature -> `(30,)`.
- **Option C (Correct):** `X_test` has `114` rows (`0.2 × 569 ≈ 114`) and `2` classes, giving `(114, 2)`.
- **Option D (Incorrect):** `len(rf.estimators_)` equals `n_estimators` (`100`), not `max_depth` (`4`).

</details>

---

### 114. Question

Consider a binary classification node with `10` class-0 samples and `0` class-1 samples, and another node with `5` class-0 samples and `5` class-1 samples.

What are the exact Gini impurities of these two nodes, respectively?

- [ ] **A.** `0.0` and `0.5`
- [ ] **B.** `1.0` and `0.5`
- [ ] **C.** `0.0` and `1.0`
- [ ] **D.** `0.5` and `0.25`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pure node `(10, 0)`: `1 - (1.0² + 0.0²) = 0.0`. Maximally mixed binary node `(5, 5)`: `1 - (0.5² + 0.5²) = 1 - 0.5 = 0.5`.
- **Option B (Incorrect):** A pure node has Gini `0.0`, never `1.0`.
- **Option C (Incorrect):** Binary Gini impurity reaches its maximum at `0.5`, never `1.0`.
- **Option D (Incorrect):** `(10, 0)` is pure (`0.0`).

</details>

---

### 115. Question

In `Pre-Read.md` Section C, the loan-approval `RandomForestClassifier` prints:

```rust
age: 0.1832
income: 0.2778
credit_score: 0.3802
loan_amount: 0.1589
```

Which statements about these feature importances are true? (Select all that apply)

- [ ] **A.** Together, `credit_score` and `income` account for `65.80%` (`0.6580`) of total impurity reduction
- [ ] **B.** `loan_amount` contributes the smallest share (`15.89%`) among the four features
- [ ] **C.** Because the rounded four values print `0.1832 + 0.2778 + 0.3802 + 0.1589 = 1.0001`, scikit-learn's unrounded `rf.feature_importances_.sum()` actually equals `1.0`
- [ ] **D.** Increasing `n_estimators` to `200` would make `rf.feature_importances_.sum()` equal `2.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.3802 + 0.2778 = 0.6580` (`65.80%`).
- **Option B (Correct):** `0.1589` is the lowest of the four importances.
- **Option C (Correct):** Display rounding to 4 decimal places introduces `0.0001` rounding discrepancy, while the Pre-Read output confirms `Sum: 1.0`.
- **Option D (Incorrect):** Regardless of `n_estimators`, `feature_importances_` always sums to `1.0`.

</details>

---

### 116. Question

A dataset has `N = 1,000` training rows and `p = 36` features. You build a `RandomForestClassifier` with `n_estimators = 50` and `max_features = 'sqrt'`.

How many candidate features are evaluated at each individual split, and approximately how many unique training rows appear in each tree's bootstrap bag (`~63.2%`)?

- [ ] **A.** `6` candidate features per split; `~632` unique training rows per bag
- [ ] **B.** `36` candidate features per split; `~368` unique training rows per bag
- [ ] **C.** `6` candidate features per split; `~368` unique training rows per bag
- [ ] **D.** `18` candidate features per split; `1,000` unique training rows per bag

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `√36 = 6` candidate features per split. Expected fraction of unique rows in a size-N bootstrap sample is `1 - (1 - 1/1000)¹⁰⁰⁰ ≈ 0.6323`, so `~632` unique rows (drawn across `1,000` total draws with duplicates).
- **Option B (Incorrect):** `36` uses all features, and `368` is the *Out-of-Bag* count, not the in-bag unique count.
- **Option C (Incorrect):** `368` are the omitted (OOB) rows.
- **Option D (Incorrect):** `18` is `50%` of features, and sampling with replacement never puts all `1,000` unique rows in a size-1000 bag (unless by astronomically zero probability).

</details>

---

### 117. Question

Look at the `load_iris()` Random Forest workflow in `test_objective/random forest.ipynb`:
- `150` total flowers (`50` Setosa, `50` Versicolor, `50` Virginica), `4` features.
- `train_test_split(X, y, test_size=0.2, random_state=42)` (no `stratify`).
- `RandomForestClassifier(n_estimators=100, random_state=42)`.

How many test samples (`len(y_test)`) are evaluated, and if `y_pred` gets `29` out of `30` correct, what does `accuracy_score(y_test, y_pred)` return rounded to 4 decimal places? (Enter a decimal rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.9667`

#### Explanations:
1. `test_size=0.2` on `150` samples produces `0.2 × 150 = 30` test samples (`120` training samples).
2. `29 / 30 = 0.966666...`, which rounds to `0.9667`.

</details>

---

### 118. Question

Suppose a binary `DecisionTreeClassifier` is restricted to `max_depth = 3`.

What is the maximum possible number of leaf nodes that a binary tree of depth `3` can have? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
1. Each internal node in a scikit-learn CART binary decision tree splits into at most `2` child nodes.
2. At depth `0` (root): at most `2⁰ = 1` node. At depth `1`: `2¹ = 2`. At depth `2`: `2² = 4`. At depth `3`: at most `2³ = 8` leaf nodes.

</details>

---

### 119. Question

A `RandomForestClassifier` (`n_estimators = 10`, `classes_ = [0, 1]`) predicts on two test samples `x1` and `x2`:
- For `x1`: 7 trees predict `1` (each with leaf prob `[0.1, 0.9]`), 3 trees predict `0` (each with leaf prob `[0.8, 0.2]`).
- For `x2`: 5 trees predict `1` (each with leaf prob `[0.2, 0.8]`), 5 trees predict `0` (each with leaf prob `[0.6, 0.4]`).

Which statements accurately describe scikit-learn's `predict_proba` and `predict` outputs for `x1` and `x2`? (Select all that apply)

- [ ] **A.** For `x1`, averaged `predict_proba` is `[0.31, 0.69]`, so `predict` outputs `1`
- [ ] **B.** For `x2`, averaged `predict_proba` for class `1` is `(5×0.8 + 5×0.4) / 10 = 0.60`, so `predict` outputs `1`
- [ ] **C.** For `x2`, hard majority voting has a `5–5` tie, whereas scikit-learn's soft probability averaging cleanly favors class `1` (`0.60` vs `0.40`)
- [ ] **D.** For `x1`, `predict_proba` is `[0.30, 0.70]` because scikit-learn ignores leaf proportions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Class 0: `(7×0.1 + 3×0.8)/10 = (0.7 + 2.4)/10 = 0.31`; Class 1: `(7×0.9 + 3×0.2)/10 = (6.3 + 0.6)/10 = 0.69`. Predicts `1`.
- **Option B (Correct):** Class 0: `(5×0.2 + 5×0.6)/10 = 4.0/10 = 0.40`; Class 1: `(5×0.8 + 5×0.4)/10 = 6.0/10 = 0.60`. Predicts `1`.
- **Option C (Correct):** Even though hard votes tie `5–5`, trees predicting class `1` were more confident (`0.8` vs `0.6`), breaking the tie via soft probability averaging.
- **Option D (Incorrect):** Scikit-learn averages the actual leaf class probabilities (`predict_proba`), not binary 0/1 hard votes.

</details>

---

### 120. Question

You have `16` input features and compare `RandomForestClassifier(max_features='sqrt')` against `RandomForestClassifier(max_features='log2')`.

How many features does each configuration sample per split (`'sqrt'` vs `'log2'`), respectively?

- [ ] **A.** `4` and `4` (identical for `p = 16`)
- [ ] **B.** `4` and `8`
- [ ] **C.** `8` and `4`
- [ ] **D.** `16` and `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `p = 16`, `√16 = 4` and `log2(16) = 4` (since `2⁴ = 16`), so both sample `4` features per split!
- **Option B (Incorrect):** `log2(16)` is `4`, not `8`.
- **Option C (Incorrect):** `√16` is `4`, not `8`.
- **Option D (Incorrect):** `16` would be `max_features=None` or `1.0`.

</details>

---

### 121. Question

A data scientist trains a `RandomForestClassifier` (`n_estimators=100, random_state=42`) on a dataset with `400` training samples and `25` features. They accidentally set `max_features=1.0` instead of `max_features='sqrt'`.

How many features are evaluated at each split under `max_features=1.0`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `25`

#### Explanations:
1. In scikit-learn, passing a float `max_features` in `(0.0, 1.0]` specifies a fraction of `n_features`: `max(1, int(max_features * n_features))`.
2. Here `int(1.0 × 25) = 25` (all 25 features are evaluated at every split, turning the model into pure Bagging). Note that integer `1` means 1 feature, whereas float `1.0` means 100% of features!

</details>

---

### 122. Question

Look closely at the distinction between `max_features=1` (`int`) and `max_features=1.0` (`float`) in scikit-learn's `RandomForestClassifier` on a 30-feature dataset (`load_breast_cancer`).

Which statements are true? (Select all that apply)

- [ ] **A.** `max_features=1` samples exactly `1` random feature at every split
- [ ] **B.** `max_features=1.0` samples `100%` (`30`) of the features at every split
- [ ] **C.** `max_features=0.5` samples `15` features (`int(0.5 × 30)`) at every split
- [ ] **D.** `max_features=1` and `max_features=1.0` behave identically in scikit-learn

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** An integer `k >= 1` specifies the exact number of features (`1`).
- **Option B (Correct):** A float `f` in `(0.0, 1.0]` specifies a fraction of `n_features` (`1.0 × 30 = 30`).
- **Option C (Correct):** `int(0.5 × 30) = 15` candidate features per split.
- **Option D (Incorrect):** `1` (int) vs `1.0` (float) is a classic scikit-learn gotcha (`1` feature vs all `30` features).

</details>

---

### 123. Question

In `Untitled6.ipynb` Cell 4, `load_breast_cancer()` (`212` class-0, `357` class-1) is split without `stratify`, yielding `y_train` (`len = 455`) with `172` class-0 samples and `283` class-1 samples.

Using the `gini(y)` formula `1 - ∑ pᵢ²`, what is the approximate Gini impurity of `y_train`? (Enter a decimal rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.4702`

#### Explanations:
1. Proportions in `y_train`: `p0 = 172 / 455 ≈ 0.378022`, `p1 = 283 / 455 ≈ 0.621978`.
2. `p0² + p1² = (172/455)² + (283/455)² = (29584 + 80089) / 207025 = 109673 / 207025 ≈ 0.529757`.
3. `Gini = 1 - 0.529757 = 0.470243`, which rounds to `0.4702` (matching `Untitled6.ipynb` Cell 11's exact output `0.4702427243086583`!).

</details>

---

### 124. Question

A multi-stage ML pipeline runs `GridSearchCV` with `cv = 4` and `refit = True` over:
- `n_estimators`: `[10, 50]`
- `max_depth`: `[3, 4, 5]`

How many total `RandomForestClassifier` `.fit()` calls occur in `grid.fit(X_train, y_train)` (including the final `refit=True` fit)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `25`

#### Explanations:
1. Total parameter combinations = `2 (n_estimators) × 3 (max_depth) = 6`.
2. Cross-validation fits = `6 combinations × 4 folds = 24` Random Forest fits.
3. With `refit = True`, scikit-learn performs `1` additional fit of the winning configuration on the full `X_train`.
4. Total `RandomForestClassifier` fits = `24 + 1 = 25`.

</details>

---

### 125. Question

Suppose a regression dataset has target values `[10, 20, 30]` and a `RandomForestRegressor` (`n_estimators=3`) has individual trees predicting `14.0`, `19.0`, and `21.0` for a test point whose true target is `20.0`.

Which statements about the ensemble's prediction and squared error vs. the individual trees are correct? (Select all that apply)

- [ ] **A.** The ensemble predicts `(14.0 + 19.0 + 21.0) / 3 = 18.0`
- [ ] **B.** The ensemble's squared error `(20.0 - 18.0)² = 4.0` is strictly smaller than the average of the three trees' individual squared errors `((6² + 1² + 1²) / 3 = 12.67)`
- [ ] **C.** Tree 1 alone (`19.0`) happened to have smaller error on this single point, yet averaging across trees protects against selecting Tree 0 (`14.0`) alone
- [ ] **D.** The ensemble outputs `19.0` because `RandomForestRegressor` takes the median of tree predictions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(14.0 + 19.0 + 21.0) / 3 = 54.0 / 3 = 18.0`.
- **Option B (Correct):** By Jensen's inequality (`(E[ŷ] - y)² <= E[(ŷ - y)²]`), averaging diverse trees strictly reduces squared error whenever tree predictions vary (`4.0 < 12.67`).
- **Option C (Correct):** While one lucky tree might be closer on one sample, averaging prevents catastrophic single-tree errors (`14.0`, squared error `36.0`).
- **Option D (Incorrect):** `RandomForestRegressor` computes the arithmetic mean (`18.0`), not the median (`19.0`).

</details>
