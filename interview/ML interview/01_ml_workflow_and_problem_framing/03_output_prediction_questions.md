# Topic 01: Machine Learning Workflow & Problem Framing
## File 03: Code Tracing & Output Prediction Challenges

> **Curriculum Source**: Grounded strictly in [Session 15: ML Workflow & Problem Framing](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing)  
> **Orientation**: Mental code tracing, array dimension analysis, index tracking, parameter interpretation, and runtime mechanics without executing code.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Code Tracing Snippets, Prediction Questions, Verified Outputs, and Step-by-Step Mathematical Mechanics.

---

---

### Challenge 01: `customers.csv` Dimension & Shape Unpacking

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

# Mocking the 30-row customer dataset from Session 15
data = {
    "customer_id": [f"CUST_{i}" for i in range(1, 31)],
    "age": [20 + i for i in range(30)],
    "monthly_spend": [50.0 + (i * 2.0) for i in range(30)],
    "support_tickets": [i % 4 for i in range(30)],
    "tenure": [1 + (i % 6) for i in range(30)],
    "churned": [1] * 15 + [0] * 15
}
df = pd.DataFrame(data)

# Preprocessing and splitting
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)

print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)
print("y_train shape:", y_train.shape)
print("y_test shape:", y_test.shape)
```

#### Prediction Questions
1. What will be the exact printed output for `X_train.shape` and `X_test.shape`?
2. What will be the exact printed output for `y_train.shape` and `y_test.shape`?
3. How many total columns were in `df`, and how many columns remain in `X_train`?

#### Verified Output & Answers
```rust
X_train shape: (24, 4)
X_test shape: (6, 4)
y_train shape: (24,)
y_test shape: (6,)
```

#### Step-by-Step Mechanics
1. **Column Calculation**: `df` initially has 6 columns. `df.drop(["customer_id", "churned"], axis=1)` removes 2 columns, leaving exactly 4 feature columns (`age`, `monthly_spend`, `support_tickets`, `tenure`).
2. **Row Calculation**: Total rows = 30. `test_size=0.2` allocates `30 × 0.2 = 6` rows to the test set, leaving `30 - 6 = 24` rows for training.
3. **Dimensions**: `X_train` and `X_test` are 2D DataFrames with 4 columns: `(24, 4)` and `(6, 4)`. `y_train` and `y_test` are 1D Series: `(24,)` and `(6,)`.

---

### Challenge 02: Data Structures — DataFrame vs. Series Output Types

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.DataFrame({
    "age": [25, 30, 35, 40, 45],
    "spend": [100, 200, 150, 300, 250],
    "churned": [0, 1, 0, 1, 0]
})

# Scenario A: y extracted as single brackets
X_A = df.drop("churned", axis=1)
y_A = df["churned"]
X_tr_A, X_te_A, y_tr_A, y_te_A = train_test_split(X_A, y_A, test_size=0.4, random_state=42)

# Scenario B: y extracted with double brackets
X_B = df.drop("churned", axis=1)
y_B = df[["churned"]]
X_tr_B, X_te_B, y_tr_B, y_te_B = train_test_split(X_B, y_B, test_size=0.4, random_state=42)

print("Type A:", type(y_tr_A).__name__, "| Shape A:", y_tr_A.shape)
print("Type B:", type(y_tr_B).__name__, "| Shape B:", y_tr_B.shape)
```

#### Prediction Questions
1. What will be printed for `Type A` and `Shape A`?
2. What will be printed for `Type B` and `Shape B`?
3. What subtle bug or warning can arise in downstream Scikit-Learn estimators if `y` is passed as Scenario B instead of Scenario A?

#### Verified Output & Answers
```rust
Type A: Series | Shape A: (3,)
Type B: DataFrame | Shape B: (3, 1)
```

#### Step-by-Step Mechanics
1. In Pandas, single brackets `df["churned"]` extracts a 1D `pd.Series` with a 1D shape tuple `(3,)`.
2. Double brackets `df[["churned"]]` extracts a subset 2D `pd.DataFrame` with shape `(3, 1)`.
3. **Downstream Bug**: Passing Scenario B into Scikit-Learn estimators triggers a `DataConversionWarning: A column-vector y was passed when a 1d array was expected` because estimators expect a flat 1D target vector.

---

### Challenge 03: Row Index Tracking & Index Preservation

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

data = {
    "feature": [10, 20, 30, 40, 50],
    "target": [0, 1, 0, 1, 0]
}
df = pd.DataFrame(data, index=["row_a", "row_b", "row_c", "row_d", "row_e"])

X = df[["feature"]]
y = df["target"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=1)

print("X_train index:", list(X_train.index))
print("y_train index:", list(y_train.index))
print("Index match:", list(X_train.index) == list(y_train.index))
print("Does X_train reset to [0, 1, 2]?:", list(X_train.index) == [0, 1, 2])
```

#### Prediction Questions
1. Does `train_test_split()` reset the DataFrame index to sequential integers starting at 0, or does it preserve the original row index labels?
2. What will be printed for `Index match`?
3. What will be printed for `Does X_train reset to [0, 1, 2]?`?

#### Verified Output & Answers
```rust
X_train index: ['row_c', 'row_e', 'row_a']
y_train index: ['row_c', 'row_e', 'row_a']
Index match: True
Does X_train reset to [0, 1, 2]?: False
```

#### Step-by-Step Mechanics
1. `train_test_split()` **preserves the original DataFrame index labels**. It does NOT reset row indices to `0, 1, 2...`.
2. `X_train` and `y_train` maintain exact row-for-row index correspondence (`Index match: True`).
3. To inspect which original samples were assigned to train or test, an engineer checks `X_train.index` or `X_test.index`.

---

### Challenge 04: Integer vs. Float `test_size` Parameter Mechanics

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.DataFrame({
    "x": list(range(20)),
    "y": [0, 1] * 10
})
X = df[["x"]]
y = df["y"]

# Call 1: Float test_size
X_tr1, X_te1, _, _ = train_test_split(X, y, test_size=0.25, random_state=1)

# Call 2: Integer test_size
X_tr2, X_te2, _, _ = train_test_split(X, y, test_size=4, random_state=1)

print("Test size 0.25 count:", len(X_te1))
print("Test size 4 count:", len(X_te2))
print("Train size 1 count:", len(X_tr1))
print("Train size 2 count:", len(X_tr2))
```

#### Prediction Questions
1. How does Scikit-Learn interpret `test_size=0.25` versus `test_size=4`?
2. What will be the exact printed row counts for `len(X_te1)` and `len(X_te2)`?
3. What will be printed for `len(X_tr1)` and `len(X_tr2)`?

#### Verified Output & Answers
```rust
Test size 0.25 count: 5
Test size 4 count: 4
Train size 1 count: 15
Train size 2 count: 16
```

#### Step-by-Step Mechanics
1. When `test_size` is a float (`0.25`), it represents a proportion: `20 × 0.25 = 5` test rows, leaving `15` train rows.
2. When `test_size` is an integer (`4`), it represents the exact absolute number of test rows: `4` test rows, leaving `20 - 4 = 16` train rows.

---

### Challenge 05: Stratification Class Counts on Balanced Targets

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

# Session 15 balanced dataset: exactly 15 churned and 15 non-churned
churn_series = pd.Series([1] * 15 + [0] * 15)
features = pd.DataFrame({"feat": range(30)})

X_train, X_test, y_train, y_test = train_test_split(
    features, churn_series, test_size=0.2, random_state=1, stratify=churn_series
)

print("y_train counts:", y_train.value_counts().to_dict())
print("y_test counts:", y_test.value_counts().to_dict())
```

#### Prediction Questions
1. Given 30 total rows with a 1:1 class ratio (15 ones, 15 zeros) and `test_size=0.2`, what exact dictionary will be printed for `y_train counts`?
2. What exact dictionary will be printed for `y_test counts`?
3. If `stratify=churn_series` was omitted, is it guaranteed that `y_test` would have an equal class count? Why or why not?

#### Verified Output & Answers
```rust
y_train counts: {1: 12, 0: 12}
y_test counts: {1: 3, 0: 3}
```

#### Step-by-Step Mechanics
1. Total dataset has 30 rows: 15 class `1` and 15 class `0` (1:1 ratio).
2. `test_size=0.2` means 6 test rows and 24 train rows.
3. `stratify=churn_series` forces both partitions to preserve the 1:1 ratio:
   - `y_train` receives `24 / 2 = 12` of class 1 and `12` of class 0.
   - `y_test` receives `6 / 2 = 3` of class 1 and `3` of class 0.

---

### Challenge 06: Unstratified Split on Imbalanced Targets

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

# Imbalanced fraud dataset: 90 normal (0), 10 fraud (1)
y_imbalanced = pd.Series([0] * 90 + [1] * 10)
X_dummy = pd.DataFrame({"x": range(100)})

# Stratified Split
_, _, y_tr_strat, y_te_strat = train_test_split(
    X_dummy, y_imbalanced, test_size=0.2, random_state=42, stratify=y_imbalanced
)

print("Stratified test 1s count:", (y_te_strat == 1).sum())
print("Stratified test 0s count:", (y_te_strat == 0).sum())
```

#### Prediction Questions
1. In the stratified split with `test_size=0.2` on 100 total rows (where 10 are fraud and 90 are normal), how many fraud samples will end up in the test set?
2. How many normal samples will end up in the test set?
3. What is the ratio of fraud to normal in both the test set and the original dataset?

#### Verified Output & Answers
```rust
Stratified test 1s count: 2
Stratified test 0s count: 18
```

#### Step-by-Step Mechanics
1. Total dataset: 100 rows (90 class 0, 10 class 1 = 10% minority class).
2. With `test_size=0.2`, the test set has `100 × 0.2 = 20` samples.
3. Under stratification:
   - Minority class in test: `10 × 0.2 = 2` samples.
   - Majority class in test: `90 × 0.2 = 18` samples.
   - The test set exactly preserves the 10% minority ratio (`2 / 20 = 10%`).

---

### Challenge 07: The Identifier Column Retention Trap

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.DataFrame({
    "customer_id": [101, 102, 103, 104, 105],
    "age": [20, 30, 40, 50, 60],
    "tenure": [1, 2, 3, 4, 5],
    "churned": [0, 1, 0, 1, 0]
})

# Engineer drops target but forgets to drop customer_id
X = df.drop("churned", axis=1)
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

print("X_train columns:", list(X_train.columns))
print("Number of features:", X_train.shape[1])
print("Is customer_id present?:", "customer_id" in X_train.columns)
```

#### Prediction Questions
1. What will be printed for `X_train columns`?
2. What will be printed for `Number of features`?
3. Explain why keeping `customer_id` as a feature column is a dangerous modeling mistake.

#### Verified Output & Answers
```rust
X_train columns: ['customer_id', 'age', 'tenure']
Number of features: 3
Is customer_id present?: True
```

#### Step-by-Step Mechanics
1. `df.drop("churned", axis=1)` only dropped the target column. It failed to drop `customer_id`.
2. As a result, `X_train` has 3 columns instead of 2.
3. **Modeling Hazard**: The model will learn memorized splits on `customer_id` (e.g., `customer_id == 102 -> churned`), which completely breaks in production when new customer IDs appear.

---

### Challenge 08: `DummyClassifier(strategy='most_frequent')` Prediction Output

#### Code Snippet
```python
import pandas as pd
from sklearn.dummy import DummyClassifier

# Highly imbalanced training set: 95 normal (0), 5 fraud (1)
X_train = pd.DataFrame({"val": range(100)})
y_train = pd.Series([0] * 95 + [1] * 5)

# Test set: 18 normal (0), 2 fraud (1)
X_test = pd.DataFrame({"val": range(100, 120)})
y_test = pd.Series([0] * 18 + [1] * 2)

dummy = DummyClassifier(strategy="most_frequent")
dummy.fit(X_train, y_train)

preds = dummy.predict(X_test)
acc = dummy.score(X_test, y_test)

print("Unique predicted classes:", list(set(preds)))
print("Predictions count:", len(preds))
print("Test Accuracy:", round(acc, 2))
```

#### Prediction Questions
1. What will be printed for `Unique predicted classes`?
2. What will be printed for `Predictions count`?
3. What will be the exact numerical value of `Test Accuracy`?
4. How many of the 2 actual fraud cases in `y_test` did the model correctly identify?

#### Verified Output & Answers
```rust
Unique predicted classes: [0]
Predictions count: 20
Test Accuracy: 0.9
```

#### Step-by-Step Mechanics
1. `DummyClassifier(strategy="most_frequent")` inspects `y_train` and finds class `0` (95 occurrences) is the mode.
2. It outputs `0` for all 20 samples in `X_test`.
3. In `y_test`, 18 samples are class 0 and 2 are class 1.
4. Accuracy = `18 / 20 = 0.90` (90%).
5. **Missed Fraud**: The model caught **0 out of 2** actual fraud cases, yet scored 90% accuracy.

---

### Challenge 09: `DummyRegressor(strategy='mean')` Constant Value and MAE

#### Code Snippet
```python
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error

# Continuous training targets: 10, 20, 30, 40
X_train = pd.DataFrame({"sqft": [1000, 1500, 2000, 2500]})
y_train = pd.Series([10.0, 20.0, 30.0, 40.0])

# Test set targets: 20 and 50
X_test = pd.DataFrame({"sqft": [1800, 3000]})
y_test = pd.Series([20.0, 50.0])

reg = DummyRegressor(strategy="mean")
reg.fit(X_train, y_train)

test_preds = reg.predict(X_test)
mae = mean_absolute_error(y_test, test_preds)

print("Predictions:", list(test_preds))
print("MAE:", mae)
```

#### Prediction Questions
1. What is the mean value of `y_train`?
2. What will be the exact values printed for `Predictions`?
3. Calculate the MAE manually from `y_test = [20.0, 50.0]` and predict the exact printed `MAE`.

#### Verified Output & Answers
```rust
Predictions: [25.0, 25.0]
MAE: 15.0
```

#### Step-by-Step Mechanics
1. Training mean: `(10.0 + 20.0 + 30.0 + 40.0) / 4 = 100.0 / 4 = 25.0`.
2. The dummy regressor outputs `25.0` for all test rows: `[25.0, 25.0]`.
3. Test targets: `[20.0, 50.0]`.
4. Absolute errors:
   - Row 1: `|20.0 - 25.0| = 5.0`
   - Row 2: `|50.0 - 25.0| = 25.0`
5. `MAE = (5.0 + 25.0) / 2 = 30.0 / 2 = 15.0`.

---

### Challenge 10: `cross_val_score()` Output Array Shape and Type

#### Code Snippet
```python
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import cross_val_score

X = pd.DataFrame({"f1": range(50), "f2": range(50)})
y = pd.Series([1] * 25 + [0] * 25)

model = DummyClassifier(strategy="most_frequent")

# 5-fold cross-validation
scores_5 = cross_val_score(model, X, y, cv=5)

# 3-fold cross-validation
scores_3 = cross_val_score(model, X, y, cv=3)

print("Length of scores_5:", len(scores_5))
print("Length of scores_3:", len(scores_3))
print("Type of scores_5:", type(scores_5).__name__)
```

#### Prediction Questions
1. What will be the printed integer value for `Length of scores_5`?
2. What will be the printed integer value for `Length of scores_3`?
3. What is the data type of the returned scores object?
4. What does each individual number inside `scores_5` represent?

#### Verified Output & Answers
```rust
Length of scores_5: 5
Length of scores_3: 3
Type of scores_5: ndarray
```

#### Step-by-Step Mechanics
1. `cross_val_score()` returns an array with one score per fold: `len(scores_5) = 5`, `len(scores_3) = 3`.
2. Under the hood, Scikit-Learn returns an `ndarray` container of floats.
3. Each individual number represents the evaluation metric (default accuracy for classifiers) evaluated on that iteration's test fold.

---

### Challenge 11: `random_state` Seed Freezing Equality Check

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.DataFrame({"feature": range(20), "target": [0, 1] * 10})
X = df[["feature"]]
y = df["target"]

# Run A and Run B use the same seed (42)
X_tr_A, _, _, _ = train_test_split(X, y, test_size=0.2, random_state=42)
X_tr_B, _, _, _ = train_test_split(X, y, test_size=0.2, random_state=42)

# Run C uses a different seed (99)
X_tr_C, _, _, _ = train_test_split(X, y, test_size=0.2, random_state=99)

print("Check 1 (Seed 42 vs 42):", list(X_tr_A.index) == list(X_tr_B.index))
print("Check 2 (Seed 42 vs 99):", list(X_tr_A.index) == list(X_tr_C.index))
```

#### Prediction Questions
1. What will be the printed boolean for `Check 1 (Seed 42 vs 42)`?
2. What will be the printed boolean for `Check 2 (Seed 42 vs 99)`?
3. Explain the mechanism of `random_state` that causes this behavior.

#### Verified Output & Answers
```rust
Check 1 (Seed 42 vs 42): True
Check 2 (Seed 42 vs 99): False
```

#### Step-by-Step Mechanics
1. When identical seeds (`42` and `42`) are provided, Scikit-Learn initializes the pseudorandom shuffle identically, producing the exact same row partitions (`True`).
2. When different seeds (`42` and `99`) are provided, a different permutation is generated, resulting in non-identical partitions (`False`).

---

### Challenge 12: Syntax Bug — Missing List Brackets in `df.drop()`

#### Code Snippet
```python
import pandas as pd

df = pd.DataFrame({
    "customer_id": [1, 2, 3],
    "age": [20, 30, 40],
    "churned": [0, 1, 0]
})

try:
    # Notice: two strings passed directly without list brackets!
    X = df.drop("customer_id", "churned", axis=1)
    print("Success")
except Exception as e:
    print("Error Raised:", type(e).__name__)
```

#### Prediction Questions
1. Will this code print `"Success"` or raise an exception?
2. What is the second positional argument of `DataFrame.drop()` in Pandas?
3. Why does passing `"customer_id", "churned"` without brackets trigger an error, and what is the exact corrected syntax?

#### Verified Output & Answers
```rust
Error Raised: ValueError
```

#### Step-by-Step Mechanics
1. In Pandas, the method signature for `df.drop(labels=None, axis=0, ...)` takes `axis` as its second positional parameter.
2. Passing `"customer_id", "churned"` without brackets passes `"churned"` as the second positional argument (the `axis`).
3. Pandas attempts to parse `"churned"` as an axis (expecting `0`, `1`, `"index"`, or `"columns"`) and immediately raises `ValueError: No axis named churned for object type DataFrame`.
4. **Correction**: Wrap multiple column names in a Python list: `df.drop(["customer_id", "churned"], axis=1)`.

---
