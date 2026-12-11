# Random Forest Objective Test — Set 05

**Focus:** Train/Test Splits, Single-Row 2D Prediction (`[[...]]`), `predict_proba` & Classification Metrics (`accuracy_score`, F1) (Questions 41–50)

---

### 41. Question

The Iris dataset has `150` flowers evenly distributed across 3 species (`50` Setosa, `50` Versicolor, `50` Virginica). An engineer splits the dataset with stratification enabled:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
```

What exact class counts appear in `y_test` and `y_train`?

- [ ] **A.** `y_test` contains exactly `10` Setosa, `10` Versicolor, and `10` Virginica (`30` total); `y_train` contains `40` of each (`120` total).
- [ ] **B.** `y_test` contains `30` Setosa flowers only, while `y_train` contains all Versicolor and Virginica flowers.
- [ ] **C.** `y_test` contains `20` of each species (`60` total) and `y_train` contains `30` of each (`90` total).
- [ ] **D.** `stratify=y` has no effect on class proportions and simply sets `random_state` to `y`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size=0.2` allocates `20%` of the `150` rows (`30` rows) to `y_test`. Setting `stratify=y` preserves the exact class distribution in both splits: `20% × 50 = 10` per species in `y_test`, and `80% × 50 = 40` per species in `y_train`.
- **Option B (Incorrect):** Putting only Setosa into `y_test` would destroy class balance and make test evaluation meaningless; `stratify=y` specifically prevents uneven class splits.
- **Option C (Incorrect):** `60 / 150 = 40%` (`test_size=0.4`), not `test_size=0.2`.
- **Option D (Incorrect):** `stratify=y` explicitly ensures each target class is sampled proportionally into train and test splits, which is especially crucial on small or imbalanced datasets.

</details>

---

### 42. Question

To classify a single newly measured Iris flower, a developer runs:

```python
new_flower = [5.1, 3.5, 1.4, 0.2]
prediction = model.predict(new_flower)
```

Execution immediately fails with:

```rust
ValueError: Expected 2D array, got 1D array instead:
array=[5.1 3.5 1.4 0.2].
```

Why did this error occur, and how should `new_flower` be formatted for `model.predict()`?

- [ ] **A.** `RandomForestClassifier` only accepts Python dictionaries, so `new_flower` must be converted to `{"sl": 5.1, "sw": 3.5, "pl": 1.4, "pw": 0.2}`.
- [ ] **B.** `model.predict()` refuses to predict fewer than 2 rows at a time, so the developer must duplicate the flower into 2 rows.
- [ ] **C.** Scikit-learn `.predict()` always expects a 2D matrix of shape `(n_samples, n_features)`; wrapping the row in double brackets `[[5.1, 3.5, 1.4, 0.2]]` (shape `(1, 4)`) resolves the error.
- [ ] **D.** Floating-point numbers are unsupported by `.predict()`, so every measurement must be cast to integers first.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn estimators expect 2D array-like inputs (lists of lists, 2D NumPy arrays, or pandas DataFrames), not raw Python dictionaries.
- **Option B (Incorrect):** Predicting a single sample (`n_samples = 1`) is completely supported as long as the input has 2 dimensions: `(1, 4)`.
- **Option C (Correct):** `[5.1, 3.5, 1.4, 0.2]` is 1D with shape `(4,)`, which is ambiguous between 4 samples of 1 feature vs. 1 sample of 4 features. Passing `[[5.1, 3.5, 1.4, 0.2]]` (or `np.array(new_flower).reshape(1, -1)`) explicitly specifies 1 sample and 4 features `(1, 4)`.
- **Option D (Incorrect):** Continuous floating-point features are standard in scikit-learn and fully supported by Random Forests.

</details>

---

### 43. Question

On the Iris dataset (`model.classes_ = array([0, 1, 2])` corresponding to `setosa`, `versicolor`, `virginica`), a fitted `RandomForestClassifier` outputs the following probabilities for a single flower:

```python
probs = model.predict_proba([[6.0, 2.7, 5.1, 1.6]])
print(probs)
```

```rust
[[0.00 0.34 0.66]]
```

How does scikit-learn compute `predict_proba`, and what class does `model.predict([[6.0, 2.7, 5.1, 1.6]])` return?

- [ ] **A.** It multiplies each tree's probability by the flower's petal length; `.predict()` returns `array([1])` (`versicolor`).
- [ ] **B.** It averages the predicted class probability vectors across all trees in the forest (summing to `1.00`); `.predict()` returns `array([2])` (`virginica`), the class with the highest mean probability (`0.66`).
- [ ] **C.** It returns the raw Gini impurity of the first tree's root node; `.predict()` returns `array([0])` (`setosa`).
- [ ] **D.** It computes the Euclidean distance to each species centroid; `.predict()` returns `array([0])` (`setosa`) because `0.00` is the smallest distance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Probabilities are never multiplied by feature values, and index `1` (`0.34`) is lower than index `2` (`0.66`).
- **Option B (Correct):** `RandomForestClassifier.predict_proba()` averages each tree's leaf class probability vector across all `n_estimators` trees (`0.00 + 0.34 + 0.66 = 1.00`). Then `.predict()` selects the `argmax` class — index `2` (`virginica`, `66%`).
- **Option C (Incorrect):** `predict_proba` reflects ensemble class probability estimates for the query observation, not the root Gini impurity of Tree 0.
- **Option D (Incorrect):** Entries in `predict_proba` are class probabilities (higher is more likely), not distances where `0.00` wins.

</details>

---

### 44. Question

A 3-tree `RandomForestClassifier` with `min_samples_leaf=5` (so leaves are not pure) evaluates a single binary test sample (`Class 0` vs. `Class 1`). Each individual tree's leaf outputs the following class probabilities:

| Tree | `P(Class 0)` | `P(Class 1)` | Tree's Hard Class Vote |
| :--- | :---: | :---: | :---: |
| Tree 1 | `0.55` | `0.45` | `Class 0` |
| Tree 2 | `0.55` | `0.45` | `Class 0` |
| Tree 3 | `0.05` | `0.95` | `Class 1` |

How do hard majority voting and scikit-learn's `RandomForestClassifier.predict()` (soft probability averaging) compare on this sample?

- [ ] **A.** Both hard voting and scikit-learn predict `Class 0` with `100%` confidence.
- [ ] **B.** Both hard voting and scikit-learn predict `Class 1` because `0.95` is the highest single number in the table.
- [ ] **C.** Hard voting predicts `Class 1`, whereas scikit-learn predicts `Class 0` with average probability `0.6167`.
- [ ] **D.** Hard majority voting predicts `Class 0` (`2` votes to `1`), whereas scikit-learn's `RandomForestClassifier` averages probabilities (`P(Class 1) = (0.45 + 0.45 + 0.95) / 3 ≈ 0.6167`) and predicts `Class 1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Neither mechanism gives `100%` confidence, and scikit-learn's soft probability averaging actually favors `Class 1`.
- **Option B (Incorrect):** Hard majority voting counts individual tree winners (`Class 0` wins 2 trees vs. 1 tree for `Class 1`), so hard voting selects `Class 0`, not `Class 1`.
- **Option C (Incorrect):** This reverses both outcomes: hard voting favors `Class 0` (`2` vs. `1`), while probability averaging favors `Class 1` (`0.6167` vs. `0.3833`).
- **Option D (Correct):** Unlike pure hard majority voting (where `Class 0` wins `2` to `1`), scikit-learn's `RandomForestClassifier` aggregates trees by averaging their predicted class probabilities: `P(Class 0) = (0.55 + 0.55 + 0.05) / 3 = 1.15 / 3 ≈ 0.3833` and `P(Class 1) = (0.45 + 0.45 + 0.95) / 3 = 1.85 / 3 ≈ 0.6167`. Because `0.6167 > 0.3833`, `.predict()` returns `Class 1`.

</details>

---

### 45. Question

An analyst scores a batch of 3 new Iris flowers using a fitted `RandomForestClassifier`:

```python
new_flowers = [
    [5.1, 3.5, 1.4, 0.2],
    [6.0, 2.9, 4.5, 1.5],
    [6.9, 3.1, 5.4, 2.1],
]
preds = model.predict(new_flowers)        # array([0, 1, 2])
names = iris.target_names[preds]          # array(['setosa', 'versicolor', 'virginica'])
```

Which two statements about the array shapes and indexing in this code are correct?

- [ ] **A.** `new_flowers` is a valid 2D input of shape `(3, 4)` (3 samples, 4 features), so `model.predict(new_flowers)` returns a 1D integer array of length `3`.
- [ ] **B.** Writing `iris.target_names[preds[0]]` returns all three species names at once.
- [ ] **C.** Because `iris.target_names` is a NumPy array, indexing it with `preds` (`array([0, 1, 2])`) maps all three integer predictions to their species strings in a single vectorized step.
- [ ] **D.** Calling `model.predict_proba(new_flowers)` returns an array of shape `(3, 4)` matching the 4 Iris features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Three rows of 4 measurements form a `(3, 4)` matrix, and `.predict()` outputs one predicted label per row, giving shape `(3,)`.
- **Option B (Incorrect):** `preds[0]` is a single integer (`0`), so `iris.target_names[preds[0]]` returns only the single string `'setosa'`.
- **Option C (Correct):** NumPy fancy indexing lets `iris.target_names[array([0, 1, 2])]` resolve every predicted class index simultaneously into `array(['setosa', 'versicolor', 'virginica'])`.
- **Option D (Incorrect):** `predict_proba` returns shape `(n_samples, n_classes)`, which is `(3, 3)` for 3 flowers and 3 Iris species — never `(3, 4)`.

</details>

---

### 46. Question

A payment processor evaluates a fraud-detection classifier on `10,000` unseen test transactions, of which `9,900` are legitimate (`0`) and `100` are fraudulent (`1`). A broken baseline classifier ignores all features and predicts `0` (legitimate) for every single transaction.

What `accuracy_score` and fraud-class `recall` does this naive classifier obtain, and what lesson does this illustrate?

- [ ] **A.** `accuracy_score = 99.0%` and fraud `recall = 0.0%` — demonstrating that accuracy alone hides complete failure on the minority class in imbalanced datasets, where Precision, Recall, and F1 are essential.
- [ ] **B.** `accuracy_score = 1.0%` and fraud `recall = 99.0%` — showing that predicting all zeros detects nearly all fraud.
- [ ] **C.** `accuracy_score = 50.0%` and fraud `recall = 50.0%` — because binary classifiers always score `50%` when predicting a constant class.
- [ ] **D.** `accuracy_score = 99.0%` and fraud `F1 = 0.99` — proving the model is ready for production deployment.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Correct predictions = `9,900 / 10,000 = 0.99` (`99.0%` accuracy), yet True Positives = `0`, so fraud Recall = `0 / 100 = 0.0%` and F1 = `0.00`. On imbalanced data, high accuracy can mask a completely useless classifier.
- **Option B (Incorrect):** Predicting all `0`s gets all `9,900` legitimate transactions right (`99.0%` accuracy) and catches `0` of the `100` frauds (`0.0%` recall).
- **Option C (Incorrect):** `50%` constant-class accuracy only occurs when classes are balanced `50 / 50`, not `99 / 1`.
- **Option D (Incorrect):** Because `TP = 0`, fraud F1 is `0.00`, not `0.99`; deploying this model would let 100% of fraud slip through.

</details>

---

### 47. Question

A binary `RandomForestClassifier` trained for disease screening (`1 = Disease`, `0 = Healthy`) produces the following confusion matrix on `200` test patients:

| | Predicted: `0` (Healthy) | Predicted: `1` (Disease) |
| :--- | :---: | :---: |
| **Actual: `0` (Healthy)** | `136` (TN) | `4` (FP) |
| **Actual: `1` (Disease)** | `24` (FN) | `36` (TP) |

What are the exact `Precision`, `Recall`, and `F1` score for the positive class (`1 = Disease`)?

- [ ] **A.** `Precision = 0.60`, `Recall = 0.90`, `F1 = 0.75`
- [ ] **B.** `Precision = 0.90`, `Recall = 0.60`, `F1 = 0.75`
- [ ] **C.** `Precision = 0.90`, `Recall = 0.60`, `F1 = 0.72`
- [ ] **D.** `Precision = 0.86`, `Recall = 0.86`, `F1 = 0.86`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** This swaps Precision (`0.90`) and Recall (`0.60`) and uses the arithmetic mean (`0.75`) instead of the harmonic mean (`0.72`).
- **Option B (Incorrect):** `0.75` is the *arithmetic* mean `(0.90 + 0.60) / 2`, whereas F1 is the *harmonic* mean of Precision and Recall.
- **Option C (Correct):**
  - `Precision = TP / (TP + FP) = 36 / (36 + 4) = 36 / 40 = 0.90`
  - `Recall = TP / (TP + FN) = 36 / (36 + 24) = 36 / 60 = 0.60`
  - `F1 = 2 × (Precision × Recall) / (Precision + Recall) = 2 × (0.90 × 0.60) / (0.90 + 0.60) = 1.08 / 1.50 = 0.72`
  - (Equivalently: `2 × TP / (2 × TP + FP + FN) = 72 / (72 + 4 + 24) = 72 / 100 = 0.72`.)
- **Option D (Incorrect):** `0.86` (`(136 + 36) / 200 = 172 / 200`) is overall `accuracy_score`, not Precision, Recall, or F1.

</details>

---

### 48. Question

In a clinical cancer-screening application, missing an actual cancer case (a False Negative) is far more dangerous than flagging a healthy patient for a secondary blood test (a False Positive). By default, `model.predict(X_test)` classifies a patient as positive when `model.predict_proba(X_test)[:, 1] ≥ 0.50`. The team lowers the decision threshold to `0.25`:

```python
probs_pos = model.predict_proba(X_test)[:, 1]
y_pred_sensitive = (probs_pos >= 0.25).astype(int)
```

What is the expected trade-off of lowering the classification threshold from `0.50` to `0.25`?

- [ ] **A.** Recall decreases while Precision increases, causing more cancer cases to be missed.
- [ ] **B.** More borderline patients are predicted positive, so Recall increases (fewer False Negatives), typically at the cost of more False Positives and lower Precision.
- [ ] **C.** Neither Recall nor Precision changes because threshold changes only affect `RandomForestRegressor`.
- [ ] **D.** The Random Forest automatically retrains all 100 trees with deeper leaves.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Raising the threshold (e.g., `0.50 → 0.80`) lowers Recall and raises Precision; *lowering* the threshold does the opposite.
- **Option B (Correct):** Lowering the threshold from `0.50` to `0.25` makes the classifier more eager to flag positive cases (`probs_pos ≥ 0.25`). This catches more true disease cases (higher Recall, fewer False Negatives) while typically flagging more healthy patients as false alarms (more False Positives, lower Precision).
- **Option C (Incorrect):** Probability decision thresholds apply specifically to classification (`predict_proba`), not regression.
- **Option D (Incorrect):** Thresholding `predict_proba` is a pure post-processing decision step at inference time; it never retrains the trees.

</details>

---

### 49. Question

A 3-class `RandomForestClassifier` is evaluated on an imbalanced test set of `100` items with the per-class F1 scores shown below:

| Class | Test Support (Rows) | Class F1 Score |
| :--- | :---: | :---: |
| Class A | `80` | `0.90` |
| Class B | `10` | `0.60` |
| Class C | `10` | `0.30` |

Which two statements about `f1_score(..., average="macro")` and `f1_score(..., average="weighted")` are mathematically correct?

- [ ] **A.** Macro F1 equals `0.81` because it weights each class by its number of test rows.
- [ ] **B.** Macro F1 equals `0.60`, giving all three classes equal weight (`1/3` each) and exposing weak performance on minority Class C.
- [ ] **C.** Weighted F1 equals `0.60`, giving minority Class C the exact same influence as majority Class A.
- [ ] **D.** Weighted F1 equals `0.81`, computed by weighting each class's F1 score by its share of test samples (`0.80`, `0.10`, `0.10`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** Weighting by test support describes *weighted* F1 (`0.81`), not macro F1.
- **Option B (Correct):** Macro F1 is the unweighted mean across all classes: `(0.90 + 0.60 + 0.30) / 3 = 1.80 / 3 = 0.60`. Because minority classes count equally, macro F1 clearly flags poor performance on Class C (`0.30`).
- **Option C (Incorrect):** Giving all classes equal influence describes *macro* F1 (`0.60`), not weighted F1.
- **Option D (Correct):** Weighted F1 averages class F1 scores weighted by support: `(80 × 0.90 + 10 × 0.60 + 10 × 0.30) / 100 = (72 + 6 + 3) / 100 = 81 / 100 = 0.81`.

</details>

---

### 50. Question

An engineer builds a Random Forest classification pipeline on a dataset with missing values, writing the following code:

```python
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

imputer = SimpleImputer(strategy="median")
X_imputed = imputer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_imputed, y, test_size=0.2, stratify=y, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("F1:", f1_score(y_test, y_pred))
```

What methodological flaw exists in this workflow, and how should it be corrected?

- [ ] **A.** `SimpleImputer` cannot be used with `RandomForestClassifier`, so all rows with missing values must always be dropped.
- [ ] **B.** `f1_score` must be computed on `(y_train, model.predict(X_train))` instead of `(y_test, y_pred)`.
- [ ] **C.** `train_test_split` should be called *after* `model.fit(X_imputed, y)` so the forest sees the full dataset first.
- [ ] **D.** Calling `imputer.fit_transform(X)` before `train_test_split` causes data leakage by computing medians using `X_test`; the fix is to split first and place `SimpleImputer` and `RandomForestClassifier` inside a scikit-learn `Pipeline` fitted strictly on `(X_train, y_train)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `SimpleImputer` pairs seamlessly with `RandomForestClassifier` inside a `Pipeline` and avoids throwing away valuable rows.
- **Option B (Incorrect):** Evaluating on training data measures memorization rather than generalization; evaluation must remain on unseen `X_test`.
- **Option C (Incorrect):** Fitting on the full dataset before splitting causes complete target/row leakage and invalidates test metrics.
- **Option D (Correct):** Fitting preprocessing transformers (`SimpleImputer`, scalers, encoders, feature selectors) on the full dataset before splitting leaks test-set statistics into training. Splitting *first* and wrapping preprocessing plus `RandomForestClassifier` inside a `Pipeline` ensures `.fit(X_train, y_train)` learns medians solely from `X_train` and applies those same training medians to `X_test`.

</details>

---
