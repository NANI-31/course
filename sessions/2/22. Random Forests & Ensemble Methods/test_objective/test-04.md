# Random Forest Objective Test — Set 04

**Focus:** Scikit-Learn `RandomForestClassifier` API, `n_estimators`, `random_state`, `estimators_` & Debugging (Questions 31–40)

---

### 31. Question

A beginner wants to import and instantiate a default `RandomForestClassifier` in scikit-learn.

Which import statement and default hyperparameter summary is accurate in modern scikit-learn?

- [ ] **A.** `from sklearn.tree import RandomForestClassifier` — defaults to `n_estimators=10`, `bootstrap=False`.
- [ ] **B.** `from sklearn.ensemble import RandomForestClassifier` — defaults to `n_estimators=100`, `criterion="gini"`, `bootstrap=True`, `max_features="sqrt"`.
- [ ] **C.** `from sklearn.linear_model import RandomForestClassifier` — defaults to `n_estimators=50`, `max_depth=3`.
- [ ] **D.** `from sklearn.ensemble import RandomForest` — defaults to `n_estimators=1000`, `oob_score=True`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `sklearn.tree` provides single-tree estimators such as `DecisionTreeClassifier`, not `RandomForestClassifier`; also, the modern defaults are `n_estimators=100` and `bootstrap=True`.
- **Option B (Correct):** `RandomForestClassifier` lives in `sklearn.ensemble` and defaults to `100` trees (`n_estimators=100`), Gini impurity (`criterion="gini"`), bootstrap sampling enabled (`bootstrap=True`), and `√p` features per split (`max_features="sqrt"`).
- **Option C (Incorrect):** `sklearn.linear_model` contains linear estimators like `LogisticRegression` and `Ridge`, not Random Forests.
- **Option D (Incorrect):** There is no class named `RandomForest` in `sklearn.ensemble`; scikit-learn separates classification (`RandomForestClassifier`) and regression (`RandomForestRegressor`), and `oob_score` defaults to `False`.

</details>

---

### 32. Question

An engineer trains a Random Forest on the Iris training split (`X_train` has `120` rows and `4` features; `y_train` has `3` distinct classes `0`, `1`, `2`):

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X_train, y_train)

print(len(model.estimators_))
print(model.n_features_in_)
print(len(model.classes_))
```

What three integers are printed to the console?

- [ ] **A.** `120`, `50`, `4`
- [ ] **B.** `4`, `120`, `3`
- [ ] **C.** `50`, `120`, `4`
- [ ] **D.** `50`, `4`, `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `model.estimators_` holds the fitted Decision Trees (`50`), not the training rows (`120`), and `n_features_in_` is the feature count (`4`), not `n_estimators`.
- **Option B (Incorrect):** This confuses the number of features (`4`) with `len(model.estimators_)` and mistakes training row count (`120`) for `n_features_in_`.
- **Option C (Incorrect):** `n_features_in_` counts input columns (`4`), not input rows (`120`), and `len(model.classes_)` counts target classes (`3`), not features (`4`).
- **Option D (Correct):** In scikit-learn, trailing-underscore attributes are learned during `.fit()`: `len(model.estimators_) = 50` (matching `n_estimators=50`), `model.n_features_in_ = 4` (the 4 Iris features), and `len(model.classes_) = 3` (the 3 species labels `0, 1, 2`).

</details>

---

### 33. Question

A student writes the following script to classify Iris test flowers, forgetting one crucial line:

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(n_estimators=100, random_state=42)
y_pred = model.predict(X_test)
```

What happens when line 4 executes?

- [ ] **A.** Scikit-learn raises a `NotFittedError` because `model.fit(X_train, y_train)` was never called before `.predict(X_test)`.
- [ ] **B.** Scikit-learn automatically fits the forest on `X_test` using unsupervised clustering and returns predictions.
- [ ] **C.** `y_pred` returns an array of all zeros without raising any error.
- [ ] **D.** `model.predict()` returns `None` until `n_estimators` is lowered below `50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `RandomForestClassifier(...)` only constructs an unfitted estimator object storing hyperparameters. Because `.fit(X_train, y_train)` was skipped, `estimators_` does not exist yet and `.predict()` raises `sklearn.exceptions.NotFittedError`.
- **Option B (Incorrect):** `.predict()` never fits a supervised model on `X_test` (nor does it have `y_train` labels to do so).
- **Option C (Incorrect):** Scikit-learn explicitly guards against predicting from unfitted models with `check_is_fitted()`, raising an exception rather than outputting silent zeros.
- **Option D (Incorrect):** The failure has nothing to do with `n_estimators=100`; any unfitted model raises `NotFittedError`.

</details>

---

### 34. Question

A teammate asks how `random_state=42` actually works inside `RandomForestClassifier(n_estimators=100, random_state=42)`.

Which two statements accurately describe the behavior of `random_state` in `RandomForestClassifier`?

- [ ] **A.** Setting `random_state=42` fixes the pseudo-random number generator used for bootstrap sampling and per-split feature subsampling, ensuring reproducible results across runs.
- [ ] **B.** Setting `random_state=42` passes the exact same seed `42` to all 100 trees, causing all 100 trees in `model.estimators_` to become identical clones.
- [ ] **C.** Leaving `random_state=None` (the default) uses fresh entropy on every `.fit()` call, so `feature_importances_` and test accuracy can vary slightly between runs.
- [ ] **D.** Setting `random_state=42` is mathematically proven to yield higher test accuracy than `random_state=7`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Fixing `random_state` to an integer makes both bootstrap row draws and split-level feature draws deterministic, allowing experiments and notebooks to be reproduced exactly.
- **Option B (Incorrect):** This is a classic misconception. Scikit-learn uses the forest's `random_state` to deterministically spawn *100 distinct per-tree seeds* for `estimators_[0]` through `estimators_[99]`, preserving full tree diversity while remaining reproducible.
- **Option C (Correct):** When `random_state=None`, each `.fit()` call draws new bootstrap samples and feature subsets, producing minor run-to-run fluctuations.
- **Option D (Incorrect):** `42` is merely a popular cultural convention; no particular integer seed guarantees better generalization than any other seed.

</details>

---

### 35. Question

After training `model` on the 4-feature Iris dataset (`sepal length`, `sepal width`, `petal length`, `petal width`), an API developer sends a single flower payload missing `petal width`:

```python
payload = [[5.1, 3.5, 1.4]]
prediction = model.predict(payload)
```

What is the result of executing `model.predict(payload)`?

- [ ] **A.** The model silently fills the missing 4th feature with `0.0` and predicts `setosa`.
- [ ] **B.** The model drops the 4th feature from all 100 trees on the fly and predicts using the remaining 3 features.
- [ ] **C.** Scikit-learn raises a `ValueError` stating that `X` has `3` features, whereas `RandomForestClassifier` expects `4` features.
- [ ] **D.** `prediction` returns `array([-1])` to signal an incomplete input row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn never fabricates missing columns by padding with zeros; passing the wrong column count is treated as a schema error.
- **Option B (Incorrect):** Fitted trees store split indices referencing all 4 columns (`0, 1, 2, 3`) and cannot dynamically re-index around a missing column.
- **Option C (Correct):** `model.n_features_in_` was recorded as `4` during `.fit()`. Passing shape `(1, 3)` triggers `ValueError: X has 3 features, but RandomForestClassifier is expecting 4 features as input.`
- **Option D (Incorrect):** `RandomForestClassifier` raises an explicit exception instead of returning a sentinel label like `-1`.

</details>

---

### 36. Question

After fitting `model = RandomForestClassifier(n_estimators=100, random_state=42)` on the Iris dataset, a student inspects the first tree in the ensemble:

```python
first_tree = model.estimators_[0]
print(type(first_tree).__name__)
print(first_tree.get_depth())
```

What does this snippet demonstrate about `model.estimators_[0]`?

- [ ] **A.** `first_tree` is a Python dictionary mapping feature names to linear regression coefficients.
- [ ] **B.** `first_tree` is a fitted `DecisionTreeClassifier` object whose individual structure (such as depth, leaf count, and split rules) can be inspected or plotted directly.
- [ ] **C.** `first_tree` is a NumPy array holding the 100 predicted labels of the forest.
- [ ] **D.** Indexing `model.estimators_[0]` deletes the first tree from the forest so only 99 trees remain.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decision trees do not store linear regression coefficients in a dictionary.
- **Option B (Correct):** Each element in `model.estimators_` is an actual fitted `DecisionTreeClassifier` instance. Calling `type(first_tree).__name__` prints `"DecisionTreeClassifier"`, and methods like `.get_depth()`, `.get_n_leaves()`, or `sklearn.tree.plot_tree(first_tree)` let you inspect that individual tree directly.
- **Option C (Incorrect):** Predictions are returned by `.predict()`, not stored inside `model.estimators_`.
- **Option D (Incorrect):** Standard list indexing `[0]` only reads a reference to the first tree; it never mutates or removes trees from `model.estimators_`.

</details>

---

### 37. Question

A data engineer fits a large Random Forest (`n_estimators=500`) on a `200,000`-row dataset using an 8-core workstation and observes in system monitoring that only 1 CPU core is busy while the other 7 sit idle.

```python
model = RandomForestClassifier(
    n_estimators=500,
    random_state=42
)
model.fit(X_train, y_train)
```

Which parameter change enables multi-core parallel training across all 8 CPU cores?

- [ ] **A.** Add `n_jobs=-1` inside `RandomForestClassifier(...)`.
- [ ] **B.** Add `bootstrap=False` inside `RandomForestClassifier(...)`.
- [ ] **C.** Add `verbose=8` inside `RandomForestClassifier(...)`.
- [ ] **D.** Add `max_leaf_nodes=8` inside `RandomForestClassifier(...)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By default `n_jobs=None` runs on a single CPU core. Setting `n_jobs=-1` instructs scikit-learn (via joblib) to parallelize independent tree fitting and prediction across all available CPU cores.
- **Option B (Incorrect):** `bootstrap=False` disables row sampling with replacement; it does not control CPU parallelism.
- **Option C (Incorrect):** `verbose` only controls how much progress logging is printed to the console, not the number of worker threads/processes.
- **Option D (Incorrect):** `max_leaf_nodes=8` caps the size of each Decision Tree to at most 8 leaves; it has nothing to do with CPU cores.

</details>

---

### 38. Question

An engineer migrates a legacy 2021 tutorial script to modern scikit-learn (version `1.3+`) and hits the following traceback when fitting a Random Forest classifier:

```python
model = RandomForestClassifier(
    n_estimators=100,
    max_features="auto",
    random_state=42
)
model.fit(X_train, y_train)
```

```rust
InvalidParameterError: The 'max_features' parameter of RandomForestClassifier must be an int in the range [1, inf), a float in the range (0.0, 1.0], a str among {'log2', 'sqrt'} or None. Got 'auto' instead.
```

What is the cleanest fix that preserves the exact historical behavior of `max_features="auto"` for `RandomForestClassifier`?

- [ ] **A.** Change `max_features="auto"` to `max_features=1`.
- [ ] **B.** Change `max_features="auto"` to `max_features=0.0`.
- [ ] **C.** Change `max_features="auto"` to `max_features="log2"`.
- [ ] **D.** Change `max_features="auto"` to `max_features="sqrt"` (or omit `max_features`, since `"sqrt"` is the default).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Integer `max_features=1` evaluates only 1 feature per split rather than `√p`.
- **Option B (Incorrect):** As the error message indicates, float values must be strictly greater than `0.0` (range `(0.0, 1.0]`), so `0.0` raises another `InvalidParameterError`.
- **Option C (Incorrect):** `"log2"` evaluates `log₂(p)` features per split, whereas historical `"auto"` for `RandomForestClassifier` was always an alias for `"sqrt"`.
- **Option D (Correct):** In older scikit-learn versions, `max_features="auto"` was an alias for `"sqrt"` in `RandomForestClassifier`. It was removed in scikit-learn `1.3` to eliminate confusion; replacing it with `max_features="sqrt"` (or relying on the default) restores the exact intended behavior.

</details>

---

### 39. Question

An ML practitioner scales a `RandomForestClassifier` on a 10,000-row dataset from `n_estimators=10` up to `n_estimators=300` while keeping all other hyperparameters fixed.

Which two consequences are accurately expected from increasing `n_estimators` from `10` to `300`?

- [ ] **A.** Each individual tree automatically doubles its `max_depth` to match the larger forest.
- [ ] **B.** Both training runtime and serialized model size in memory increase roughly linearly (around `30×` more trees to build and store).
- [ ] **C.** Test accuracy is guaranteed to collapse sharply once `n_estimators` passes `100` due to ensemble overfitting.
- [ ] **D.** Prediction variance stabilizes and generalization typically improves until reaching a plateau of diminishing returns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** `n_estimators` only changes *how many* trees are built; it has zero effect on the depth distribution of individual trees.
- **Option B (Correct):** Because each tree is trained independently with similar complexity, `300` trees require roughly `30×` the training time (before parallelization) and `30×` the memory of `10` trees.
- **Option C (Incorrect):** Unlike boosting (where too many sequential trees can overfit noise), adding more independent trees to a Random Forest lowers the `((1 − ρ) / B) × σ²` variance term and does *not* induce ensemble overfitting.
- **Option D (Correct):** Moving from `10` to `300` trees smooths out bootstrap and feature-sampling noise; gains are usually large early on (e.g., `10 → 100`) and flatten out once `B` is sufficiently large.

</details>

---

### 40. Question

A junior analyst runs the following evaluation script on the 150-row Iris dataset (`X_train` has `120` rows; `X_test` and `y_test` have `30` rows):

```python
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_train)
accuracy = accuracy_score(y_test, y_pred)
print(f"Test Accuracy: {accuracy:.2%}")
```

What happens when `accuracy_score(y_test, y_pred)` executes, and how should the bug be fixed?

- [ ] **A.** It silently prints `100.00%` by slicing only the first 30 entries of `y_pred`.
- [ ] **B.** It returns `0.25` (`30 / 120`) because `y_test` is one-quarter the length of `y_pred`.
- [ ] **C.** It raises a `ValueError` for inconsistent sample counts (`[30, 120]`); line 4 must be changed to `y_pred = model.predict(X_test)`.
- [ ] **D.** It succeeds only if `y_test` and `y_pred` are swapped to `accuracy_score(y_pred, y_test)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `accuracy_score` never silently slices arrays of mismatched lengths.
- **Option B (Incorrect):** `accuracy_score` compares predictions element-by-element against true labels and requires identical lengths; it does not divide array lengths.
- **Option C (Correct):** Predicting on `X_train` produced `120` predictions in `y_pred`, while `y_test` has only `30` labels. Scikit-learn raises `ValueError: Found input variables with inconsistent numbers of samples: [30, 120]`. Fixing line 4 to `y_pred = model.predict(X_test)` evaluates the model properly on the 30 unseen test flowers.
- **Option D (Incorrect):** Swapping arguments simply reverses the reported mismatch to `[120, 30]` and still raises `ValueError`.

</details>

---
