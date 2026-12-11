### 1. Question

A Random Forest classifier with 5 decision trees evaluates a new Iris flower measurement. The 5 individual trees output the following predictions:

```rust
Tree 1 → Setosa
Tree 2 → Versicolor
Tree 3 → Setosa
Tree 4 → Setosa
Tree 5 → Virginica
```

What final class does the Random Forest predict, and by what mechanism?

### Options

- [ ] Versicolor, because Tree 2 appears in the middle of the alphabetic species order
- [x] **Setosa, because Random Forest combines tree predictions via majority vote (3 out of 5 trees voted Setosa)** _(Correct Answer)_
- [ ] Virginica, because the last tree in the forest overrides all earlier trees
- [ ] An average of all three species names, because Random Forest always averages outputs

### Answer Explanation

- **A:** Wrong — alphabetic species order plays no role in Random Forest classification; Versicolor received only 1 vote out of 5.
- **B (Correct):** Correct — for classification, a Random Forest collects predictions from all trees in the ensemble and chooses the majority class. Setosa won 3 of the 5 votes, so the forest predicts Setosa.
- **C:** Wrong — trees in a Random Forest are combined democratically (parallel bagging), not sequentially where the last tree overrides earlier ones.
- **D:** Wrong — numeric averaging is used for Random Forest *regression*; classification uses majority voting (or averaging predicted class probabilities).

---

### 2. Question

A data scientist creates a Random Forest model on the Iris dataset using the code below:

```python
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
```

What does the parameter `n_estimators=100` control?

### Options

- [ ] The maximum depth each individual decision tree is allowed to grow
- [ ] The percentage of the dataset reserved for the test split
- [x] **The total number of Decision Trees built and combined inside the Random Forest (100 trees)** _(Correct Answer)_
- [ ] The number of gradient descent epochs executed during training

### Answer Explanation

- **A:** Wrong — maximum tree depth is controlled by `max_depth`, not `n_estimators`.
- **B:** Wrong — the train/test split ratio is controlled by `test_size` inside `train_test_split`, not by `n_estimators`.
- **C (Correct):** Correct — `n_estimators=100` tells scikit-learn to train an ensemble of 100 individual Decision Trees whose predictions are combined via majority vote.
- **D:** Wrong — Random Forest does not train via gradient descent epochs; it grows independent trees on random samples of data and features.

---

### 3. Question

If a Random Forest trains 100 Decision Trees on the same `X_train` and `y_train`, a beginner asks why all 100 trees do not end up identical and make the exact same mistakes.

What makes the individual trees inside a Random Forest diverse from one another?

### Options

- [x] **Each tree learns from a slightly different random sample of the training data (bootstrap sampling) and random subsets of features at splits** _(Correct Answer)_
- [ ] Each tree is trained on a completely different target variable `y`
- [ ] Half of the trees use Linear Regression and the other half use K-Means
- [ ] Random Forest deletes 90% of the features permanently before building Tree 1

### Answer Explanation

- **A (Correct):** Correct — Random Forest introduces randomness at two levels: each tree is trained on a bootstrap random sample of rows, and each split considers a random subset of features (`max_features`). This diversity decorrelates tree errors and makes the ensemble far more robust than a single Decision Tree.
- **B:** Wrong — all trees predict the exact same target variable `y`.
- **C:** Wrong — every base learner inside a `RandomForestClassifier` is a Decision Tree.
- **D:** Wrong — features are sampled randomly *per split/tree*, not permanently deleted before training starts.

---

### 4. Question

An ML engineer splits the 150-row Iris dataset (`X`, `y`) before training a Random Forest classifier:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

Which two statements about this split are correct?

### Options

- [x] **`X_train` holds 120 flowers (80%) for learning, and `X_test` holds 30 unseen flowers (20%) for evaluation** _(Correct Answer)_
- [ ] `test_size=0.2` reserves 20 flowers for training and 130 flowers for testing
- [ ] `random_state=42` forces the model to achieve 100% test accuracy
- [x] **`random_state=42` fixes the random shuffle so re-running the code produces the exact same train/test split** _(Correct Answer)_

### Answer Explanation

- **A (Correct):** Correct — `20%` of 150 flowers is `30` test rows, leaving `80%` (`120` rows) in `X_train` and `y_train`.
- **B:** Wrong — `0.2` is a proportion (`20%` of 150 = 30 test rows), not 20 training rows.
- **C:** Wrong — `random_state` controls reproducibility, not model accuracy.
- **D (Correct):** Correct — fixing `random_state=42` ensures the exact same rows enter `X_train` and `X_test` every time the notebook runs.

---

### 5. Question

After calling `y_pred = model.predict(X_test)` on the 30 Iris test flowers, the engineer checks `accuracy_score(y_test, y_pred)` and finds that 28 predictions matched `y_test` while 2 were incorrect.

What accuracy value does `accuracy_score(y_test, y_pred)` return?

### Options

- [ ] `0.0667` (`6.67%`)
- [ ] `0.8000` (`80.00%`)
- [x] **`0.9333` (`93.33%`)** _(Correct Answer)_
- [ ] `1.0714` (`107.14%`)

### Answer Explanation

- **A:** Wrong — `2 / 30 = 0.0667` (`6.67%`) is the *error rate*, not the accuracy.
- **B:** Wrong — `80%` is the training split percentage (`120 / 150`), not the test accuracy.
- **C (Correct):** Correct — accuracy is `correct_predictions / total_predictions = 28 / 30 ≈ 0.9333` (`93.33%`).
- **D:** Wrong — `30 / 28 = 1.0714` inverts numerator and denominator; accuracy can never exceed `1.0` (`100%`).

---

### 6. Question

An analyst wants to predict the species of a single new Iris flower with measurements `sepal length = 5.1`, `sepal width = 3.5`, `petal length = 1.4`, `petal width = 0.2`:

```python
new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
print("Predicted species:", iris.target_names[prediction[0]])
```

The class mapping is `0 → setosa`, `1 → versicolor`, `2 → virginica`, and `prediction` returns `array([0])`.

Which two statements about this code are correct?

### Options

- [ ] Passing a 1D list `[5.1, 3.5, 1.4, 0.2]` works identically because scikit-learn expects 1D input for single rows
- [x] **Double brackets `[[5.1, 3.5, 1.4, 0.2]]` are required because `.predict()` expects a 2D array of shape `(n_samples, n_features) = (1, 4)`** _(Correct Answer)_
- [ ] `iris.target_names[prediction[0]]` prints `0`
- [x] **`iris.target_names[prediction[0]]` indexes the label name array using the predicted integer `0`, printing `setosa`** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — scikit-learn estimators raise a `ValueError` if given a 1D array `[5.1, 3.5, 1.4, 0.2]`; they always require 2D input `(n_samples, n_features)`.
- **B (Correct):** Correct — wrapping the single observation in double brackets gives shape `(1, 4)` (1 sample, 4 features), which matches what `.predict()` expects.
- **C:** Wrong — `prediction[0]` is `0`, and `iris.target_names[0]` maps integer `0` to the string `"setosa"`, not the number `0`.
- **D (Correct):** Correct — `prediction` is a 1-element NumPy array `[0]`, so `prediction[0]` extracts `0` and `iris.target_names[0]` resolves it to `"setosa"`.

---

### 7. Question

After fitting `model = RandomForestClassifier(n_estimators=100, random_state=42)` on `X_train, y_train`, a student runs:

```python
first_tree = model.estimators_[0]
print(len(model.estimators_))
```

What does `model.estimators_` contain, and what number does `len(model.estimators_)` print?

### Options

- [x] **It contains the list of all individual fitted `DecisionTreeClassifier` objects inside the forest, and `len(model.estimators_)` prints `100`** _(Correct Answer)_
- [ ] It contains the 4 Iris feature names, so `len(model.estimators_)` prints `4`
- [ ] It contains the 120 training rows, so `len(model.estimators_)` prints `120`
- [ ] It contains the 3 flower classes (`setosa`, `versicolor`, `virginica`), so `len(model.estimators_)` prints `3`

### Answer Explanation

- **A (Correct):** Correct — `model.estimators_` stores every single fitted `DecisionTreeClassifier` built during `.fit()`. Since `n_estimators=100`, `len(model.estimators_)` equals `100`, and `model.estimators_[0]` gives direct access to the first tree.
- **B:** Wrong — feature names are not stored in `estimators_`.
- **C:** Wrong — training row count is `len(X_train) = 120`, unrelated to `len(model.estimators_)`.
- **D:** Wrong — class labels are stored in `model.classes_` (length 3), not `model.estimators_`.

---

### 8. Question

After fitting the Iris Random Forest, the engineer prints `model.feature_importances_` paired with `iris.feature_names`:

| Feature | Importance |
| :--- | :---: |
| `sepal length (cm)` | 0.108 |
| `sepal width (cm)` | 0.030 |
| `petal length (cm)` | 0.440 |
| `petal width (cm)` | 0.422 |

Which two conclusions are accurately supported by this output?

### Options

- [x] **Petal dimensions (`petal length` and `petal width`) contribute the vast majority (`86.2%`) of split importance in this fitted Random Forest** _(Correct Answer)_
- [ ] `petal length` has a positive linear slope of `+0.440` per centimeter on the flower species label
- [x] **`sepal width (cm)` contributed the least (`0.030`) among the four features to the trees' decisions in this model** _(Correct Answer)_
- [ ] The importances are invalid because they sum to `1.000` instead of `100`

### Answer Explanation

- **A (Correct):** Correct — `0.440 + 0.422 = 0.862` (`86.2%`), showing that the trees relied predominantly on petal length and petal width to separate the three Iris species.
- **B:** Wrong — Random Forest feature importances rank relative impurity reduction across splits; they are **not** linear regression slopes and do not specify a directional per-unit effect.
- **C (Correct):** Correct — `0.030` is the smallest importance score among the four features.
- **D:** Wrong — scikit-learn normalizes `feature_importances_` so they always sum to `1.000` (`0.108 + 0.030 + 0.440 + 0.422 = 1.000`).

---

### 9. Question

Compare a single `DecisionTreeClassifier` against a `RandomForestClassifier` trained on the same tabular classification dataset.

What is the core architectural advantage of using a Random Forest over a single Decision Tree?

### Options

- [ ] A Random Forest uses only one shallower split so it always trains faster than one Decision Tree
- [ ] A Random Forest removes the need to ever split data into training and testing sets
- [ ] A Random Forest guarantees easier human reading of every individual rule than a single shallow tree
- [x] **A Random Forest aggregates predictions across many diverse Decision Trees via majority vote, reducing overfitting variance and producing more robust predictions than relying on a single tree** _(Correct Answer)_

### Answer Explanation

- **A:** Wrong — training 100 trees takes *more* compute and memory than training a single Decision Tree.
- **B:** Wrong — Random Forest is a supervised learning algorithm and still requires proper train/test (or cross-validation) evaluation.
- **C:** Wrong — reading 100 separate trees is much harder than inspecting one shallow tree; Random Forest trades single-tree interpretability for higher robustness and generalization.
- **D (Correct):** Correct — a single deep Decision Tree easily overfits training noise; combining many decorrelated trees via majority voting cancels out individual tree errors and greatly improves generalization.

---

### 10. Question

Review the standard supervised scikit-learn evaluation pattern demonstrated in the Random Forest workflow:

```python
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
```

Why must `model.fit()` be called on `(X_train, y_train)` rather than on the full dataset `(X, y)` before calling `model.predict(X_test)`?

### Options

- [ ] Because `model.fit()` crashes if passed more than 120 rows
- [x] **Because fitting on `X_test` would let the trees memorize the test flowers, producing an inflated, leaky accuracy score that fails to measure true generalization on unseen data** _(Correct Answer)_
- [ ] Because `accuracy_score()` automatically retrains the model on `X_test`
- [ ] Because Random Forest cannot predict on rows it has seen before

### Answer Explanation

- **A:** Wrong — `RandomForestClassifier` handles datasets with thousands or millions of rows easily.
- **B (Correct):** Correct — keeping `X_test` strictly unseen during `.fit()` ensures `accuracy_score(y_test, y_pred)` reflects genuine out-of-sample generalization rather than memorization.
- **C:** Wrong — `accuracy_score()` only compares predicted labels `y_pred` against true labels `y_test`; it never trains a model.
- **D:** Wrong — a fitted Random Forest can predict on training rows (and typically gets near-100% accuracy on them), which is precisely why evaluating on unseen `X_test` is mandatory.

---
