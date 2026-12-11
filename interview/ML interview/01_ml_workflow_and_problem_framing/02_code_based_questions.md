# Topic 01: Machine Learning Workflow & Problem Framing
## File 02: Hands-on Scikit-Learn Coding Challenges

> **Curriculum Source**: Grounded strictly in [Session 15: ML Workflow & Problem Framing](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing)  
> **Orientation**: Practical applied data preparation, identifier dropping, stratified splitting, baseline creation, and cross-validation integrity.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Question Prompts, Starter Templates, Test Suites, and Verified Reference Solutions.

---

---

### Challenge 01: Stratified Train-Test Split with Identifier Dropping

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Data Preparation & Feature Separation |
| **Core Skills** | `pandas.DataFrame.drop`, `train_test_split`, `stratify=y` |

#### Problem Statement
In [Session 15](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing), you worked with `customers.csv`, which contains customer records with columns `customer_id`, `age`, `monthly_spend`, `support_tickets`, `tenure`, and the target `churned`. Unique identifier columns carry no generalizable pattern and must be dropped before splitting.

Write a function named `prepare_and_split_churn_data` that takes a raw customer DataFrame, drops the non-predictive identifier column, separates features (`X`) from the target (`y`), and performs an 80:20 stratified train-test split.

#### Function Signature
```python
def prepare_and_split_churn_data(
    df: pd.DataFrame, 
    id_col: str = "customer_id", 
    target_col: str = "churned", 
    test_size: float = 0.2, 
    random_state: int = 1
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`. Use only `pandas` and `sklearn.model_selection.train_test_split`.
2. The function must return exactly four elements in the standard order: `X_train`, `X_test`, `y_train`, `y_test`.
3. `X_train` and `X_test` must be 2D `pd.DataFrame` objects and must NOT contain `id_col` or `target_col`.
4. `y_train` and `y_test` must be 1D `pd.Series` objects.
5. The split must strictly preserve class ratios using `stratify=y`.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def prepare_and_split_churn_data(
    df: pd.DataFrame, 
    id_col: str = "customer_id", 
    target_col: str = "churned", 
    test_size: float = 0.2, 
    random_state: int = 1
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    # TODO: Separate features X (dropping id_col and target_col) and target y
    # TODO: Perform stratified train_test_split
    # TODO: Return (X_train, X_test, y_train, y_test)
    pass
```

#### Test Scenario & Verification
```python
# Sample 30-row mock dataset matching Session 15 customers.csv
data = {
    "customer_id": [f"CUST_{i}" for i in range(1, 31)],
    "age": [20 + (i * 2) for i in range(30)],
    "monthly_spend": [50.0 + (i * 3.5) for i in range(30)],
    "support_tickets": [i % 5 for i in range(30)],
    "tenure": [1 + (i % 12) for i in range(30)],
    "churned": [1] * 15 + [0] * 15
}
sample_df = pd.DataFrame(data)

X_train, X_test, y_train, y_test = prepare_and_split_churn_data(sample_df)

assert X_train.shape == (24, 4), f"Expected X_train shape (24, 4), got {X_train.shape}"
assert X_test.shape == (6, 4), f"Expected X_test shape (6, 4), got {X_test.shape}"
assert len(y_train) == 24
assert len(y_test) == 6
assert "customer_id" not in X_train.columns
assert "churned" not in X_train.columns
assert y_train.value_counts().to_dict() == {1: 12, 0: 12}
assert y_test.value_counts().to_dict() == {1: 3, 0: 3}
print("Challenge 01 Passed!")
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def prepare_and_split_churn_data(
    df: pd.DataFrame, 
    id_col: str = "customer_id", 
    target_col: str = "churned", 
    test_size: float = 0.2, 
    random_state: int = 1
) -> tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """
    Drops non-predictive identifier column, extracts features and target,
    and performs a stratified train-test split.
    """
    # Drop identifier and target column to isolate predictor features X
    X = df.drop([id_col, target_col], axis=1)
    
    # Extract target variable as 1D Series
    y = df[target_col]
    
    # Perform stratified split to preserve class balance
    X_train, X_test, y_train, y_test = train_test_split(
        X, 
        y, 
        test_size=test_size, 
        random_state=random_state, 
        stratify=y
    )
    
    return X_train, X_test, y_train, y_test
```

#### Code Explanation & Mechanics
- `df.drop([id_col, target_col], axis=1)`: Drops both columns in a single vectorized Pandas operation along `axis=1` (columns). This guarantees that `id_col` does not leak into the features and `target_col` is not trivially memorized.
- `stratify=y`: Groups the dataset by the values of `y` before partitioning, ensuring that if 50% of customers churned in `df`, exactly 50% churn in `y_train` and 50% churn in `y_test`.
- `random_state=1`: Freezes the pseudorandom split seed, reproducing identical train and test indices across runs.

#### Automated Test Suite
```python
data = {
    "customer_id": [f"CUST_{i}" for i in range(1, 31)],
    "age": [20 + (i * 2) for i in range(30)],
    "monthly_spend": [50.0 + (i * 3.5) for i in range(30)],
    "support_tickets": [i % 5 for i in range(30)],
    "tenure": [1 + (i % 12) for i in range(30)],
    "churned": [1] * 15 + [0] * 15
}
sample_df = pd.DataFrame(data)

X_train, X_test, y_train, y_test = prepare_and_split_churn_data(sample_df)

assert X_train.shape == (24, 4), f"Expected X_train shape (24, 4), got {X_train.shape}"
assert X_test.shape == (6, 4), f"Expected X_test shape (6, 4), got {X_test.shape}"
assert len(y_train) == 24
assert len(y_test) == 6
assert "customer_id" not in X_train.columns
assert "churned" not in X_train.columns
assert y_train.value_counts().to_dict() == {1: 12, 0: 12}
assert y_test.value_counts().to_dict() == {1: 3, 0: 3}
print("Challenge 01 Verified!")
```

---

### Challenge 02: Class Distribution Verification Utility

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Stratification & Validation Hygiene |
| **Core Skills** | `pd.Series.value_counts(normalize=True)`, tolerance verification |

#### Problem Statement
In [Session 15](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing), the instructor emphasized that skipping `stratify=y` can quietly produce a lopsided test set purely by chance.

Write a diagnostic utility function named `verify_stratification` that accepts `y_train`, `y_test`, and an optional floating-point `tolerance`. The function must compute the normalized class proportions for each class in both sets and verify whether all class proportions match within the specified tolerance.

#### Function Signature
```python
def verify_stratification(
    y_train: pd.Series, 
    y_test: pd.Series, 
    tolerance: float = 0.05
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`. Use pure Python built-in `abs()` and Pandas methods.
2. The function must return a dictionary with:
   - `"is_stratified"`: boolean (`True` if the maximum difference across all classes <= `tolerance`, else `False`).
   - `"train_proportions"`: dictionary of `{class_label: proportion}` rounded to 4 decimals.
   - `"test_proportions"`: dictionary of `{class_label: proportion}` rounded to 4 decimals.
   - `"max_difference"`: float representing the maximum absolute proportion difference across classes.

#### Starter Template
```python
import pandas as pd

def verify_stratification(
    y_train: pd.Series, 
    y_test: pd.Series, 
    tolerance: float = 0.05
) -> dict:
    # TODO: Compute normalized value_counts for y_train and y_test
    # TODO: Iterate through unique classes and compute absolute differences
    # TODO: Return result dictionary
    pass
```

#### Test Scenario & Verification
```python
y_train_balanced = pd.Series([1] * 80 + [0] * 80)
y_test_balanced = pd.Series([1] * 20 + [0] * 20)

result = verify_stratification(y_train_balanced, y_test_balanced, tolerance=0.01)
assert result["is_stratified"] is True
assert result["max_difference"] == 0.0

# Lopsided test split test
y_test_lopsided = pd.Series([1] * 35 + [0] * 5)
bad_result = verify_stratification(y_train_balanced, y_test_lopsided, tolerance=0.05)
assert bad_result["is_stratified"] is False
assert bad_result["max_difference"] > 0.05
print("Challenge 02 Passed!")
```

#### Verified Implementation
```python
import pandas as pd

def verify_stratification(
    y_train: pd.Series, 
    y_test: pd.Series, 
    tolerance: float = 0.05
) -> dict:
    """
    Computes normalized value counts for train and test labels and asserts
    that class proportions match within the specified absolute tolerance.
    """
    # Compute relative proportions (normalized frequencies)
    train_prop = y_train.value_counts(normalize=True).to_dict()
    test_prop = y_test.value_counts(normalize=True).to_dict()
    
    # Collect all unique class labels across both partitions
    all_classes = set(train_prop.keys()) | set(test_prop.keys())
    
    max_diff = 0.0
    for cls in all_classes:
        p_tr = train_prop.get(cls, 0.0)
        p_te = test_prop.get(cls, 0.0)
        diff = abs(p_tr - p_te)
        if diff > max_diff:
            max_diff = diff
            
    is_stratified = max_diff <= tolerance
    
    return {
        "is_stratified": is_stratified,
        "train_proportions": {k: round(v, 4) for k, v in train_prop.items()},
        "test_proportions": {k: round(v, 4) for k, v in test_prop.items()},
        "max_difference": round(max_diff, 4)
    }
```

#### Code Explanation & Mechanics
- `.value_counts(normalize=True)`: Directly computes the empirical probability distribution of classes (fractions summing to 1.0) without requiring manual division or NumPy.
- `set(train_prop.keys()) | set(test_prop.keys())`: Safely handles cases where a class is completely missing from one set (e.g., an unstratified split leaving 0 minority samples in the test set), using `.get(cls, 0.0)` to catch missing keys.

#### Automated Test Suite
```python
y_train_balanced = pd.Series([1] * 80 + [0] * 80)
y_test_balanced = pd.Series([1] * 20 + [0] * 20)

result = verify_stratification(y_train_balanced, y_test_balanced, tolerance=0.01)
assert result["is_stratified"] is True
assert result["max_difference"] == 0.0

# Test on skewed/lopsided split
y_test_lopsided = pd.Series([1] * 35 + [0] * 5)
bad_result = verify_stratification(y_train_balanced, y_test_lopsided, tolerance=0.05)
assert bad_result["is_stratified"] is False
assert bad_result["max_difference"] > 0.05
print("Challenge 02 Verified!")
```

---

### Challenge 03: Pure Python Majority Baseline Classifier

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Benchmark Engineering & Zero-Rule Classifiers |
| **Core Skills** | `pd.Series.mode`, baseline prediction, accuracy calculation |

#### Problem Statement
Before training any machine learning model, an applied engineer must always evaluate a baseline. The simplest classification baseline is the "majority class classifier" (Zero-Rule), which simply observes the most frequent label in the training set and predicts that constant value for all test instances.

Write a function named `majority_baseline_predict_and_score` that computes the majority class from `y_train`, generates predictions for `X_test`, and calculates the classification accuracy against `y_test`.

#### Function Signature
```python
def majority_baseline_predict_and_score(
    y_train: pd.Series, 
    y_test: pd.Series
) -> tuple[int | str, list, float]:
    ...
```

#### Constraints
1. Do NOT import `numpy` or `sklearn.metrics.accuracy_score`.
2. Compute the accuracy directly using pure Python: `sum(1 for yt, yp in zip(y_test, y_pred) if yt == yp) / len(y_test)`.
3. Return a tuple containing `(majority_class, y_pred_list, accuracy)`.

#### Starter Template
```python
import pandas as pd

def majority_baseline_predict_and_score(
    y_train: pd.Series, 
    y_test: pd.Series
) -> tuple[int | str, list, float]:
    # TODO: Identify most frequent class in y_train
    # TODO: Generate prediction list matching length of y_test
    # TODO: Calculate accuracy score
    # TODO: Return (majority_class, y_pred, accuracy)
    pass
```

#### Test Scenario & Verification
```python
y_train_fraud = pd.Series([0] * 95 + [1] * 5)
y_test_fraud = pd.Series([0] * 19 + [1] * 1)

majority_class, preds, acc = majority_baseline_predict_and_score(y_train_fraud, y_test_fraud)
assert majority_class == 0
assert len(preds) == 20
assert all(p == 0 for p in preds)
assert acc == 0.95
print("Challenge 03 Passed!")
```

#### Verified Implementation
```python
import pandas as pd

def majority_baseline_predict_and_score(
    y_train: pd.Series, 
    y_test: pd.Series
) -> tuple[int | str, list, float]:
    """
    Implements a zero-rule majority class baseline predictor using pure Python and Pandas.
    """
    # Extract the most frequent class (mode) from training labels
    majority_class = y_train.mode()[0]
    
    # Generate constant predictions for every sample in the test set
    y_pred = [majority_class] * len(y_test)
    
    # Calculate classification accuracy directly
    correct_count = sum(1 for yt, yp in zip(y_test, y_pred) if yt == yp)
    accuracy = correct_count / len(y_test)
    
    return majority_class, y_pred, accuracy
```

#### Code Explanation & Mechanics
- `y_train.mode()[0]`: Calculates the statistical mode of the training target Series. Using `y_train` ensures that test set labels are never leaked into the baseline rule.
- `[majority_class] * len(y_test)`: Generates a list of constant predictions matching the test set length via Python list multiplication.
- `sum(1 for yt, yp in zip(y_test, y_pred) if yt == yp)`: Evaluates exact match accuracy in `O(N)` time with zero external library dependencies.

#### Automated Test Suite
```python
y_train_fraud = pd.Series([0] * 95 + [1] * 5)
y_test_fraud = pd.Series([0] * 19 + [1] * 1)

majority_class, preds, acc = majority_baseline_predict_and_score(y_train_fraud, y_test_fraud)
assert majority_class == 0
assert len(preds) == 20
assert all(p == 0 for p in preds)
assert acc == 0.95
print("Challenge 03 Verified!")
```

---

### Challenge 04: Scikit-Learn `DummyClassifier` Benchmark Suite

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Scikit-Learn Estimators & Baselines |
| **Core Skills** | `sklearn.dummy.DummyClassifier`, `.fit()`, `.predict()`, `score()` |

#### Problem Statement
Scikit-Learn provides `DummyClassifier` in the `sklearn.dummy` module to formalize baseline comparisons. Write a function named `run_dummy_classifier_benchmark` that fits a `DummyClassifier` using a specified strategy (`"most_frequent"`, `"stratified"`, or `"uniform"`) and returns the fitted model, test predictions, and test accuracy score.

#### Function Signature
```python
def run_dummy_classifier_benchmark(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    strategy: str = "most_frequent", 
    random_state: int = 42
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Use `sklearn.dummy.DummyClassifier`.
3. The function must return a dictionary with keys: `"model"`, `"strategy"`, `"predictions"`, and `"test_accuracy"`.

#### Starter Template
```python
import pandas as pd
from sklearn.dummy import DummyClassifier

def run_dummy_classifier_benchmark(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    strategy: str = "most_frequent", 
    random_state: int = 42
) -> dict:
    # TODO: Instantiate DummyClassifier with given strategy and random_state
    # TODO: Fit model on (X_train, y_train)
    # TODO: Generate predictions on X_test
    # TODO: Compute score on (X_test, y_test)
    # TODO: Return result dictionary
    pass
```

#### Test Scenario & Verification
```python
X_tr = pd.DataFrame({"feat1": [1, 2, 3, 4], "feat2": [10, 20, 30, 40]})
y_tr = pd.Series([1, 1, 1, 0])
X_te = pd.DataFrame({"feat1": [5, 6], "feat2": [50, 60]})
y_te = pd.Series([1, 0])

res = run_dummy_classifier_benchmark(X_tr, y_tr, X_te, y_te, strategy="most_frequent")
assert res["strategy"] == "most_frequent"
assert list(res["predictions"]) == [1, 1]
assert res["test_accuracy"] == 0.5
print("Challenge 04 Passed!")
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.dummy import DummyClassifier

def run_dummy_classifier_benchmark(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    strategy: str = "most_frequent", 
    random_state: int = 42
) -> dict:
    """
    Fits Scikit-Learn's DummyClassifier on training data and evaluates on test data.
    """
    model = DummyClassifier(strategy=strategy, random_state=random_state)
    model.fit(X_train, y_train)
    
    predictions = list(model.predict(X_test))
    accuracy = float(model.score(X_test, y_test))
    
    return {
        "model": model,
        "strategy": strategy,
        "predictions": predictions,
        "test_accuracy": accuracy
    }
```

#### Code Explanation & Mechanics
- `DummyClassifier(strategy="most_frequent")`: Scikit-Learn's official estimator for the zero-rule majority baseline. It ignores `X` completely and learns the marginal distribution of `y_train`.
- `model.score(X_test, y_test)`: Evaluates test mean accuracy directly against ground-truth test labels.

#### Automated Test Suite
```python
X_tr = pd.DataFrame({"feat1": [1, 2, 3, 4], "feat2": [10, 20, 30, 40]})
y_tr = pd.Series([1, 1, 1, 0])
X_te = pd.DataFrame({"feat1": [5, 6], "feat2": [50, 60]})
y_te = pd.Series([1, 0])

res = run_dummy_classifier_benchmark(X_tr, y_tr, X_te, y_te, strategy="most_frequent")
assert res["strategy"] == "most_frequent"
assert list(res["predictions"]) == [1, 1]
assert res["test_accuracy"] == 0.5
print("Challenge 04 Verified!")
```

---

### Challenge 05: Continuous Target Mean Baseline Regressor

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior / Mid-Level |
| **Topic Area** | Regression Baselines & Error Computation |
| **Core Skills** | `sklearn.dummy.DummyRegressor`, `mean_absolute_error` |

#### Problem Statement
For regression problems (such as predicting house prices or sales volume), the standard baseline predicts the mean or median of the training target. Write a function named `evaluate_regression_baseline` that fits a `DummyRegressor` on continuous training targets and calculates both the Mean Absolute Error (MAE) and the constant value predicted.

#### Function Signature
```python
def evaluate_regression_baseline(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    strategy: str = "mean"
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Compute MAE using pure Python or `sklearn.metrics.mean_absolute_error`:
   `MAE = sum(abs(yt - yp) for yt, yp in zip(y_test, y_pred)) / len(y_test)`.
3. Return a dictionary containing `"strategy"`, `"constant_prediction"`, `"mae"`, and `"predictions"`.

#### Starter Template
```python
import pandas as pd
from sklearn.dummy import DummyRegressor

def evaluate_regression_baseline(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    strategy: str = "mean"
) -> dict:
    # TODO: Fit DummyRegressor(strategy=strategy) on X_train, y_train
    # TODO: Predict on X_test
    # TODO: Compute MAE
    # TODO: Return result dictionary
    pass
```

#### Test Scenario & Verification
```python
X_tr = pd.DataFrame({"size": [100, 200, 300, 400]})
y_tr = pd.Series([100.0, 200.0, 300.0, 400.0]) # Mean is 250.0
X_te = pd.DataFrame({"size": [500, 600]})
y_te = pd.Series([500.0, 600.0])

reg_res = evaluate_regression_baseline(X_tr, y_tr, X_te, y_te, strategy="mean")
assert reg_res["constant_prediction"] == 250.0
# Errors: abs(500 - 250) = 250, abs(600 - 250) = 350. Average = 300.0
assert reg_res["mae"] == 300.0
print("Challenge 05 Passed!")
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.dummy import DummyRegressor

def evaluate_regression_baseline(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    strategy: str = "mean"
) -> dict:
    """
    Fits DummyRegressor on continuous training targets and calculates MAE manually.
    """
    model = DummyRegressor(strategy=strategy)
    model.fit(X_train, y_train)
    
    predictions = [float(val) for val in model.predict(X_test)]
    constant_pred = float(predictions[0])
    
    # Calculate MAE manually: (1/n) * sum(|actual - predicted|)
    mae = sum(abs(yt - yp) for yt, yp in zip(y_test, predictions)) / len(y_test)
    
    return {
        "strategy": strategy,
        "constant_prediction": constant_pred,
        "mae": round(mae, 4),
        "predictions": predictions
    }
```

#### Code Explanation & Mechanics
- `DummyRegressor(strategy="mean")`: Calculates the mathematical mean `ȳ = (1/n) · ∑ yᵢ` on `y_train` during `.fit()`. It outputs `ȳ` for all rows in `X_test`.
- `sum(abs(yt - yp) ... ) / len(y_test)`: Computes the Mean Absolute Error directly using Python's built-in `abs()` and generator comprehension, adhering strictly to the Zero NumPy constraint.

#### Automated Test Suite
```python
X_tr = pd.DataFrame({"size": [100, 200, 300, 400]})
y_tr = pd.Series([100.0, 200.0, 300.0, 400.0]) # Mean = 250.0
X_te = pd.DataFrame({"size": [500, 600]})
y_te = pd.Series([500.0, 600.0])

reg_res = evaluate_regression_baseline(X_tr, y_tr, X_te, y_te, strategy="mean")
assert reg_res["constant_prediction"] == 250.0
assert reg_res["mae"] == 300.0
print("Challenge 05 Verified!")
```

---

### Challenge 06: Partition Dimension and Type Validator

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Data Type & Shape Hygiene |
| **Core Skills** | `isinstance`, `shape`, `Index` matching |

#### Problem Statement
In [Session 15](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing), the lecture demonstrated that `train_test_split` returns features as 2D DataFrames and targets as 1D Series, while maintaining exact index correspondence between `X_train` and `y_train`.

Write an automated test utility named `validate_split_hygiene` that checks whether a candidate's train-test split satisfies all dimensional, structural, and index integrity constraints.

#### Function Signature
```python
def validate_split_hygiene(
    X_train: pd.DataFrame, 
    X_test: pd.DataFrame, 
    y_train: pd.Series, 
    y_test: pd.Series, 
    original_row_count: int
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Verify:
   - `X_train` and `X_test` are instances of `pd.DataFrame`.
   - `y_train` and `y_test` are instances of `pd.Series`.
   - `len(X_train) == len(y_train)` and `len(X_test) == len(y_test)`.
   - `len(X_train) + len(X_test) == original_row_count`.
   - `list(X_train.index) == list(y_train.index)` and `list(X_test.index) == list(y_test.index)`.
   - The intersection of `set(X_train.index)` and `set(X_test.index)` is empty (zero overlap).
3. Return a dictionary with boolean flags for each check and an overall `"is_valid"` boolean.

#### Starter Template
```python
import pandas as pd

def validate_split_hygiene(
    X_train: pd.DataFrame, 
    X_test: pd.DataFrame, 
    y_train: pd.Series, 
    y_test: pd.Series, 
    original_row_count: int
) -> dict:
    # TODO: Implement all structural, type, and index checks
    # TODO: Return results dictionary
    pass
```

#### Test Scenario & Verification
```python
df = pd.DataFrame({"a": range(10), "b": range(10)})
y = pd.Series([0, 1] * 5)
from sklearn.model_selection import train_test_split
X_tr, X_te, y_tr, y_te = train_test_split(df, y, test_size=0.2, random_state=1)

audit = validate_split_hygiene(X_tr, X_te, y_tr, y_te, original_row_count=10)
assert audit["is_valid"] is True
assert audit["zero_index_overlap"] is True
print("Challenge 06 Passed!")
```

#### Verified Implementation
```python
import pandas as pd

def validate_split_hygiene(
    X_train: pd.DataFrame, 
    X_test: pd.DataFrame, 
    y_train: pd.Series, 
    y_test: pd.Series, 
    original_row_count: int
) -> dict:
    """
    Validates structural dimensions, data types, and index integrity across split partitions.
    """
    is_df = isinstance(X_train, pd.DataFrame) and isinstance(X_test, pd.DataFrame)
    is_series = isinstance(y_train, pd.Series) and isinstance(y_test, pd.Series)
    
    lengths_match = (len(X_train) == len(y_train)) and (len(X_test) == len(y_test))
    total_rows_correct = (len(X_train) + len(X_test)) == original_row_count
    
    indices_aligned = (list(X_train.index) == list(y_train.index)) and \
                      (list(X_test.index) == list(y_test.index))
                      
    zero_overlap = len(set(X_train.index) & set(X_test.index)) == 0
    
    is_valid = all([
        is_df, 
        is_series, 
        lengths_match, 
        total_rows_correct, 
        indices_aligned, 
        zero_overlap
    ])
    
    return {
        "is_dataframe": is_df,
        "is_series": is_series,
        "lengths_match": lengths_match,
        "total_rows_correct": total_rows_correct,
        "indices_aligned": indices_aligned,
        "zero_index_overlap": zero_overlap,
        "is_valid": is_valid
    }
```

#### Code Explanation & Mechanics
- `set(X_train.index) & set(X_test.index)`: Computes the set intersection of row indices. If the length of this intersection is greater than 0, sample leakage has occurred (rows exist in both train and test sets).
- `list(X_train.index) == list(y_train.index)`: Guarantees that feature rows map to their exact corresponding ground-truth target values without index dislocation.

#### Automated Test Suite
```python
df = pd.DataFrame({"a": range(10), "b": range(10)})
y = pd.Series([0, 1] * 5)
from sklearn.model_selection import train_test_split
X_tr, X_te, y_tr, y_te = train_test_split(df, y, test_size=0.2, random_state=1)

audit = validate_split_hygiene(X_tr, X_te, y_tr, y_te, original_row_count=10)
assert audit["is_valid"] is True
assert audit["zero_index_overlap"] is True
print("Challenge 06 Verified!")
```

---

### Challenge 07: `random_state` Reproducibility Audit Function

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Experimental Reproducibility |
| **Core Skills** | `train_test_split`, seed verification |

#### Problem Statement
In [Session 15](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing), an experiment demonstrated that omitting `random_state` produces different row assignments on every run, whereas fixing it ensures identical splits.

Write a diagnostic auditing function named `verify_random_state_impact` that takes a dataset, performs splits under three conditions (Run 1 with `seed=42`, Run 2 with `seed=42`, and Run 3 with `seed=99`), and validates row index equality across the runs.

#### Function Signature
```python
def verify_random_state_impact(
    X: pd.DataFrame, 
    y: pd.Series, 
    test_size: float = 0.2
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Compare index lists using Python `==` checks.
3. Return a dictionary containing:
   - `"identical_seeds_match"`: bool (`True` if Run 1 indices == Run 2 indices).
   - `"different_seeds_differ"`: bool (`True` if Run 1 indices != Run 3 indices).
   - `"run1_test_indices"`: list of indices.
   - `"run2_test_indices"`: list of indices.
   - `"run3_test_indices"`: list of indices.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def verify_random_state_impact(
    X: pd.DataFrame, 
    y: pd.Series, 
    test_size: float = 0.2
) -> dict:
    # TODO: Run split with random_state=42 (Run 1)
    # TODO: Run split with random_state=42 (Run 2)
    # TODO: Run split with random_state=99 (Run 3)
    # TODO: Compare test indices and return results
    pass
```

#### Test Scenario & Verification
```python
df = pd.DataFrame({"feature": range(100)})
y = pd.Series([0, 1] * 50)

audit_res = verify_random_state_impact(df, y)
assert audit_res["identical_seeds_match"] is True
assert audit_res["different_seeds_differ"] is True
print("Challenge 07 Passed!")
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def verify_random_state_impact(
    X: pd.DataFrame, 
    y: pd.Series, 
    test_size: float = 0.2
) -> dict:
    """
    Audits the deterministic impact of random_state across repeated splits.
    """
    # Run 1 with seed 42
    _, X_te1, _, _ = train_test_split(X, y, test_size=test_size, random_state=42)
    # Run 2 with seed 42 (identical seed)
    _, X_te2, _, _ = train_test_split(X, y, test_size=test_size, random_state=42)
    # Run 3 with seed 99 (different seed)
    _, X_te3, _, _ = train_test_split(X, y, test_size=test_size, random_state=99)
    
    run1_idx = list(X_te1.index)
    run2_idx = list(X_te2.index)
    run3_idx = list(X_te3.index)
    
    return {
        "identical_seeds_match": run1_idx == run2_idx,
        "different_seeds_differ": run1_idx != run3_idx,
        "run1_test_indices": run1_idx,
        "run2_test_indices": run2_idx,
        "run3_test_indices": run3_idx
    }
```

#### Code Explanation & Mechanics
- When `random_state` is set to the same integer (42), Scikit-Learn initializes the pseudorandom shuffle with the exact same seed, resulting in `run1_idx == run2_idx`.
- When set to a different integer (99), a different random permutation is generated, resulting in `run1_idx != run3_idx`.

#### Automated Test Suite
```python
df = pd.DataFrame({"feature": range(100)})
y = pd.Series([0, 1] * 50)

audit_res = verify_random_state_impact(df, y)
assert audit_res["identical_seeds_match"] is True
assert audit_res["different_seeds_differ"] is True
print("Challenge 07 Verified!")
```

---

### Challenge 08: Pure Python Cross-Validation Score Summarizer

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior / Mid-Level |
| **Topic Area** | Cross-Validation Mechanics |
| **Core Skills** | `cross_val_score`, score averaging, variance analysis |

#### Problem Statement
`cross_val_score()` returns an array containing the evaluation score for each fold. An applied engineer must summarize this array into an average performance metric and evaluate fold variance to check for instability.

Write a function named `summarize_cv_scores` that executes 5-fold cross-validation on an estimator and computes the mean score, minimum score, maximum score, and score spread (range) without using NumPy.

#### Function Signature
```python
def summarize_cv_scores(
    estimator, 
    X: pd.DataFrame, 
    y: pd.Series, 
    cv: int = 5, 
    scoring: str = "accuracy"
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Convert the Scikit-Learn score array to a standard Python list: `scores = list(cross_val_score(...))`.
3. Compute the mean score using pure Python arithmetic: `sum(scores) / len(scores)`.
4. Return a dictionary containing `"fold_scores"`, `"mean_score"`, `"min_score"`, `"max_score"`, and `"spread"`.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import cross_val_score

def summarize_cv_scores(
    estimator, 
    X: pd.DataFrame, 
    y: pd.Series, 
    cv: int = 5, 
    scoring: str = "accuracy"
) -> dict:
    # TODO: Run cross_val_score
    # TODO: Convert to Python list and compute summary metrics without NumPy
    # TODO: Return result dictionary
    pass
```

#### Test Scenario & Verification
```python
from sklearn.dummy import DummyClassifier
X_mock = pd.DataFrame({"f1": range(50), "f2": range(50)})
y_mock = pd.Series([1] * 30 + [0] * 20)

model = DummyClassifier(strategy="most_frequent")
summary = summarize_cv_scores(model, X_mock, y_mock, cv=5)

assert len(summary["fold_scores"]) == 5
assert isinstance(summary["fold_scores"], list)
assert isinstance(summary["mean_score"], float)
assert summary["spread"] == summary["max_score"] - summary["min_score"]
print("Challenge 08 Passed!")
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.model_selection import cross_val_score

def summarize_cv_scores(
    estimator, 
    X: pd.DataFrame, 
    y: pd.Series, 
    cv: int = 5, 
    scoring: str = "accuracy"
) -> dict:
    """
    Summarizes cross-validation array outputs using pure Python arithmetic.
    """
    raw_scores = cross_val_score(estimator, X, y, cv=cv, scoring=scoring)
    scores = [float(s) for s in raw_scores]
    
    mean_val = sum(scores) / len(scores)
    min_val = min(scores)
    max_val = max(scores)
    spread = max_val - min_val
    
    return {
        "fold_scores": scores,
        "mean_score": round(mean_val, 4),
        "min_score": round(min_val, 4),
        "max_score": round(max_val, 4),
        "spread": round(spread, 4)
    }
```

#### Code Explanation & Mechanics
- `[float(s) for s in raw_scores]`: Converts the raw Scikit-Learn array into standard Python floats, allowing standard library functions (`sum`, `min`, `max`, `len`) to compute summary statistics without importing NumPy.
- `spread`: Measures the gap between best and worst fold performance, highlighting fold variance.

#### Automated Test Suite
```python
from sklearn.dummy import DummyClassifier
X_mock = pd.DataFrame({"f1": range(50), "f2": range(50)})
y_mock = pd.Series([1] * 30 + [0] * 20)

model = DummyClassifier(strategy="most_frequent")
summary = summarize_cv_scores(model, X_mock, y_mock, cv=5)

assert len(summary["fold_scores"]) == 5
assert isinstance(summary["fold_scores"], list)
assert isinstance(summary["mean_score"], float)
assert summary["spread"] == round(summary["max_score"] - summary["min_score"], 4)
print("Challenge 08 Verified!")
```

---

### Challenge 09: Stratified K-Fold Fold-Level Class Balance Auditor

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Advanced Partitioning & Fold Hygiene |
| **Core Skills** | `sklearn.model_selection.StratifiedKFold`, `.split()` |

#### Problem Statement
In classification problems, `StratifiedKFold` ensures that every single validation fold has the same percentage of samples of each target class as the complete dataset.

Write an auditing function named `audit_stratified_kfold_proportions` that accepts `X`, `y`, and `n_splits`, iterates through each fold generated by `StratifiedKFold(shuffle=True, random_state=42)`, and asserts that each fold's validation target preserves the original class ratio within a tolerance of 0.05.

#### Function Signature
```python
def audit_stratified_kfold_proportions(
    X: pd.DataFrame, 
    y: pd.Series, 
    n_splits: int = 5, 
    tolerance: float = 0.05
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Use `sklearn.model_selection.StratifiedKFold`.
3. Return a dictionary with:
   - `"n_splits"`: int.
   - `"original_class_ratio"`: dict of normalized class frequencies.
   - `"fold_reports"`: list of dicts for each fold showing validation size and class ratios.
   - `"all_folds_valid"`: bool (`True` if all folds meet the tolerance).

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import StratifiedKFold

def audit_stratified_kfold_proportions(
    X: pd.DataFrame, 
    y: pd.Series, 
    n_splits: int = 5, 
    tolerance: float = 0.05
) -> dict:
    # TODO: Compute original class ratio on y
    # TODO: Iterate through StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42).split(X, y)
    # TODO: Validate class ratios in each fold
    # TODO: Return result dictionary
    pass
```

#### Test Scenario & Verification
```python
df_large = pd.DataFrame({"x": range(100)})
y_imbalanced = pd.Series([1] * 20 + [0] * 80) # 20% class 1, 80% class 0

skf_audit = audit_stratified_kfold_proportions(df_large, y_imbalanced, n_splits=5, tolerance=0.02)
assert skf_audit["all_folds_valid"] is True
assert len(skf_audit["fold_reports"]) == 5
print("Challenge 09 Passed!")
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.model_selection import StratifiedKFold

def audit_stratified_kfold_proportions(
    X: pd.DataFrame, 
    y: pd.Series, 
    n_splits: int = 5, 
    tolerance: float = 0.05
) -> dict:
    """
    Iterates through StratifiedKFold splits and verifies class proportion preservation per fold.
    """
    orig_prop = y.value_counts(normalize=True).to_dict()
    skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
    
    reports = []
    all_folds_valid = True
    
    for fold_num, (_, val_idx) in enumerate(skf.split(X, y), start=1):
        y_val = y.iloc[val_idx]
        val_prop = y_val.value_counts(normalize=True).to_dict()
        
        # Calculate maximum absolute deviation across all classes
        max_diff = max(abs(orig_prop.get(c, 0.0) - val_prop.get(c, 0.0)) for c in orig_prop)
        if max_diff > tolerance:
            all_folds_valid = False
            
        reports.append({
            "fold": fold_num,
            "val_size": len(y_val),
            "proportions": {k: round(v, 4) for k, v in val_prop.items()},
            "max_diff": round(max_diff, 4)
        })
        
    return {
        "n_splits": n_splits,
        "original_class_ratio": {k: round(v, 4) for k, v in orig_prop.items()},
        "fold_reports": reports,
        "all_folds_valid": all_folds_valid
    }
```

#### Code Explanation & Mechanics
- `skf.split(X, y)`: Generates pair iterators `(train_idx, val_idx)` for each fold.
- `y.iloc[val_idx]`: Uses position-based indexing via `.iloc` to slice the validation Series cleanly, computing normalized value counts for each fold.

#### Automated Test Suite
```python
df_large = pd.DataFrame({"x": range(100)})
y_imbalanced = pd.Series([1] * 20 + [0] * 80)

skf_audit = audit_stratified_kfold_proportions(df_large, y_imbalanced, n_splits=5, tolerance=0.02)
assert skf_audit["all_folds_valid"] is True
assert len(skf_audit["fold_reports"]) == 5
print("Challenge 09 Verified!")
```

---

### Challenge 10: Asymmetric Error Cost Evaluator

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior / Mid-Level |
| **Topic Area** | Business Decision Alignment & Error Asymmetry |
| **Core Skills** | Confusion matrix logic, cost weighting without NumPy |

#### Problem Statement
Question 4 of the Session 15 Problem Framing Checklist asks: *"What does a wrong prediction cost?"* A model cannot be judged on raw accuracy alone when a False Negative (e.g., missed fraud or missed disease) costs \\$100 while a False Positive (false alarm) costs only \$10.

Write a custom evaluation function named `calculate_asymmetric_error_cost` that accepts true binary labels, predicted binary labels, a unit cost for False Positives (`cost_fp`), and a unit cost for False Negatives (`cost_fn`), returning the exact count of each error type and the total monetary cost.

#### Function Signature
```python
def calculate_asymmetric_error_cost(
    y_true: pd.Series, 
    y_pred: list | pd.Series, 
    cost_fp: float = 10.0, 
    cost_fn: float = 100.0
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy` or `sklearn.metrics.confusion_matrix`.
2. Count True Positives (`yt == 1 and yp == 1`), False Positives (`yt == 0 and yp == 1`), False Negatives (`yt == 1 and yp == 0`), and True Negatives (`yt == 0 and yp == 0`) using pure Python iteration or list comprehensions.
3. Total cost formula: `total_cost = (fp_count * cost_fp) + (fn_count * cost_fn)`.
4. Return a dictionary containing `"fp_count"`, `"fn_count"`, `"cost_fp_total"`, `"cost_fn_total"`, and `"total_cost"`.

#### Starter Template
```python
import pandas as pd

def calculate_asymmetric_error_cost(
    y_true: pd.Series, 
    y_pred: list | pd.Series, 
    cost_fp: float = 10.0, 
    cost_fn: float = 100.0
) -> dict:
    # TODO: Count FP and FN
    # TODO: Compute total costs
    # TODO: Return result dictionary
    pass
```

#### Test Scenario & Verification
```python
y_actual = pd.Series([1, 1, 0, 0, 1, 0])
# Model A: 1 False Negative (missed class 1), 0 False Positives
model_a_preds = [1, 0, 0, 0, 1, 0]
cost_a = calculate_asymmetric_error_cost(y_actual, model_a_preds, cost_fp=10.0, cost_fn=100.0)
assert cost_a["fn_count"] == 1
assert cost_a["fp_count"] == 0
assert cost_a["total_cost"] == 100.0

# Model B: 0 False Negatives, 3 False Positives (over-flagged)
model_b_preds = [1, 1, 1, 1, 1, 1]
cost_b = calculate_asymmetric_error_cost(y_actual, model_b_preds, cost_fp=10.0, cost_fn=100.0)
assert cost_b["fn_count"] == 0
assert cost_b["fp_count"] == 3
assert cost_b["total_cost"] == 30.0 # Cheaper despite lower raw accuracy!
print("Challenge 10 Passed!")
```

#### Verified Implementation
```python
import pandas as pd

def calculate_asymmetric_error_cost(
    y_true: pd.Series, 
    y_pred: list | pd.Series, 
    cost_fp: float = 10.0, 
    cost_fn: float = 100.0
) -> dict:
    """
    Computes total operational dollar loss from False Positives and False Negatives.
    """
    fp_count = 0
    fn_count = 0
    
    for yt, yp in zip(y_true, y_pred):
        if yt == 0 and yp == 1:
            fp_count += 1
        elif yt == 1 and yp == 0:
            fn_count += 1
            
    cost_fp_total = fp_count * cost_fp
    cost_fn_total = fn_count * cost_fn
    total_cost = cost_fp_total + cost_fn_total
    
    return {
        "fp_count": fp_count,
        "fn_count": fn_count,
        "cost_fp_total": cost_fp_total,
        "cost_fn_total": cost_fn_total,
        "total_cost": total_cost
    }
```

#### Code Explanation & Mechanics
- Iterates through `zip(y_true, y_pred)` in `O(N)` linear time.
- Implements Question 4 of the Framing Checklist directly: calculates the total business penalty `(FP × \$10) + (FN × \\$100)`, proving why a model with lower accuracy can be substantially cheaper for the business.

#### Automated Test Suite
```python
y_actual = pd.Series([1, 1, 0, 0, 1, 0])
model_a_preds = [1, 0, 0, 0, 1, 0] # 1 FN, 0 FP
cost_a = calculate_asymmetric_error_cost(y_actual, model_a_preds, cost_fp=10.0, cost_fn=100.0)
assert cost_a["fn_count"] == 1
assert cost_a["fp_count"] == 0
assert cost_a["total_cost"] == 100.0

model_b_preds = [1, 1, 1, 1, 1, 1] # 0 FN, 3 FP
cost_b = calculate_asymmetric_error_cost(y_actual, model_b_preds, cost_fp=10.0, cost_fn=100.0)
assert cost_b["fn_count"] == 0
assert cost_b["fp_count"] == 3
assert cost_b["total_cost"] == 30.0
print("Challenge 10 Verified!")
```

---

### Challenge 11: End-to-End Problem Framing Preprocessing Pipeline

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Complete Data Preparation Function |
| **Core Skills** | End-to-end integration, routing checklist, automated validation |

#### Problem Statement
Combine all Session 15 data preparation concepts into a single robust preprocessing function named `build_problem_framing_split_pipeline`. The function accepts a raw DataFrame and a configuration dictionary specifying the target column, columns to drop, problem type (`"classification"` or `"regression"`), test size, and random seed.

The function must:
1. Validate that the target column exists in the DataFrame.
2. Drop all specified identifier columns that exist in the DataFrame.
3. Automatically apply `stratify=y` if `problem_type == "classification"`, and `stratify=None` if `problem_type == "regression"`.
4. Perform the split and return a packaged dictionary containing the split datasets and an audit metadata summary.

#### Function Signature
```python
def build_problem_framing_split_pipeline(
    df: pd.DataFrame, 
    config: dict
) -> dict:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Raise a `ValueError` if `config["target_col"]` is not found in `df.columns`.
3. Return a dictionary containing:
   - `"X_train"`: `pd.DataFrame`
   - `"X_test"`: `pd.DataFrame`
   - `"y_train"`: `pd.Series`
   - `"y_test"`: `pd.Series`
   - `"metadata"`: dict containing `"problem_type"`, `"train_rows"`, `"test_rows"`, `"feature_count"`, and `"stratified"`.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def build_problem_framing_split_pipeline(
    df: pd.DataFrame, 
    config: dict
) -> dict:
    # TODO: Validate target_col existence
    # TODO: Drop specified columns
    # TODO: Split based on problem_type
    # TODO: Return result dictionary
    pass
```

#### Test Scenario & Verification
```python
raw_df = pd.DataFrame({
    "id": range(40),
    "feature_a": [x * 1.5 for x in range(40)],
    "feature_b": [x * 10 for x in range(40)],
    "label": [1] * 20 + [0] * 20
})

pipeline_config = {
    "target_col": "label",
    "drop_cols": ["id"],
    "problem_type": "classification",
    "test_size": 0.25,
    "seed": 42
}

output = build_problem_framing_split_pipeline(raw_df, pipeline_config)
assert output["X_train"].shape == (30, 2)
assert output["X_test"].shape == (10, 2)
assert len(output["y_train"]) == 30
assert len(output["y_test"]) == 10
assert output["metadata"]["stratified"] is True
assert output["metadata"]["feature_count"] == 2
assert "id" not in output["X_train"].columns
print("Challenge 11 Passed!")
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def build_problem_framing_split_pipeline(
    df: pd.DataFrame, 
    config: dict
) -> dict:
    """
    Executes a complete, validated data preparation and splitting pipeline.
    """
    target_col = config.get("target_col")
    if not target_col or target_col not in df.columns:
        raise ValueError(f"Target column '{target_col}' not found in DataFrame.")
        
    drop_cols = [c for c in config.get("drop_cols", []) if c in df.columns]
    to_drop = list(set(drop_cols + [target_col]))
    
    # Isolate feature matrix X and target Series y
    X = df.drop(to_drop, axis=1)
    y = df[target_col]
    
    problem_type = config.get("problem_type", "classification")
    test_size = config.get("test_size", 0.2)
    seed = config.get("seed", 42)
    
    # Apply stratification only for classification
    stratify_target = y if problem_type == "classification" else None
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, 
        y, 
        test_size=test_size, 
        random_state=seed, 
        stratify=stratify_target
    )
    
    return {
        "X_train": X_train,
        "X_test": X_test,
        "y_train": y_train,
        "y_test": y_test,
        "metadata": {
            "problem_type": problem_type,
            "train_rows": len(X_train),
            "test_rows": len(X_test),
            "feature_count": X_train.shape[1],
            "stratified": stratify_target is not None
        }
    }
```

#### Code Explanation & Mechanics
- Validates target presence up front, raising an explicit `ValueError` if missing.
- Dynamically checks `problem_type`: automatically routes classification to `stratify=y` and regression to `stratify=None`, preventing single-member class crashes.

#### Automated Test Suite
```python
raw_df = pd.DataFrame({
    "id": range(40),
    "feature_a": [x * 1.5 for x in range(40)],
    "feature_b": [x * 10 for x in range(40)],
    "label": [1] * 20 + [0] * 20
})

pipeline_config = {
    "target_col": "label",
    "drop_cols": ["id"],
    "problem_type": "classification",
    "test_size": 0.25,
    "seed": 42
}

output = build_problem_framing_split_pipeline(raw_df, pipeline_config)
assert output["X_train"].shape == (30, 2)
assert output["X_test"].shape == (10, 2)
assert len(output["y_train"]) == 30
assert len(output["y_test"]) == 10
assert output["metadata"]["stratified"] is True
assert output["metadata"]["feature_count"] == 2
assert "id" not in output["X_train"].columns
print("Challenge 11 Verified!")
```

---

### Challenge 12: Split Size Sensitivity Analyzer

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Split Size Trade-offs |
| **Core Skills** | Parameter looping, metric tracking without NumPy |

#### Problem Statement
In [Session 15](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing), the lecture explained why an 80:20 or 70:30 split is the research-backed convention. If the test set is too small (e.g., 5%), evaluation variance is high; if the test set is too large (e.g., 50%), the model starves for training data.

Write a function named `analyze_split_size_tradeoffs` that takes `X`, `y`, an estimator, and a list of test size fractions (e.g., `[0.1, 0.2, 0.3, 0.4, 0.5]`). For each test size, perform a split using `random_state=42` (and `stratify=y`), fit the estimator on `X_train`, and compute the accuracy on both `X_train` and `X_test`.

#### Function Signature
```python
def analyze_split_size_tradeoffs(
    X: pd.DataFrame, 
    y: pd.Series, 
    estimator, 
    test_sizes: list[float] = [0.1, 0.2, 0.3, 0.4, 0.5], 
    seed: int = 42
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Return a `pd.DataFrame` indexed by `test_size` with columns:
   - `"train_rows"`: int
   - `"test_rows"`: int
   - `"train_score"`: float rounded to 4 decimals
   - `"test_score"`: float rounded to 4 decimals
   - `"generalization_gap"`: `abs(train_score - test_score)` rounded to 4 decimals.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def analyze_split_size_tradeoffs(
    X: pd.DataFrame, 
    y: pd.Series, 
    estimator, 
    test_sizes: list[float] = [0.1, 0.2, 0.3, 0.4, 0.5], 
    seed: int = 42
) -> pd.DataFrame:
    # TODO: Loop over test_sizes
    # TODO: Perform train_test_split with stratify=y
    # TODO: Fit estimator on X_train, y_train
    # TODO: Score on train and test
    # TODO: Return structured DataFrame
    pass
```

#### Test Scenario & Verification
```python
from sklearn.dummy import DummyClassifier
df_sim = pd.DataFrame({"feat": range(100)})
y_sim = pd.Series([1] * 50 + [0] * 50)

model = DummyClassifier(strategy="most_frequent")
tradeoff_df = analyze_split_size_tradeoffs(df_sim, y_sim, model, test_sizes=[0.2, 0.3])

assert isinstance(tradeoff_df, pd.DataFrame)
assert len(tradeoff_df) == 2
assert list(tradeoff_df["train_rows"]) == [80, 70]
assert list(tradeoff_df["test_rows"]) == [20, 30]
print("Challenge 12 Passed!")
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def analyze_split_size_tradeoffs(
    X: pd.DataFrame, 
    y: pd.Series, 
    estimator, 
    test_sizes: list[float] = [0.1, 0.2, 0.3, 0.4, 0.5], 
    seed: int = 42
) -> pd.DataFrame:
    """
    Loops across multiple test_size proportions to evaluate train vs. test generalization gap.
    """
    results = []
    
    for ts in test_sizes:
        X_tr, X_te, y_tr, y_te = train_test_split(
            X, y, test_size=ts, random_state=seed, stratify=y
        )
        
        # Fit estimator on training partition
        estimator.fit(X_tr, y_tr)
        
        train_acc = float(estimator.score(X_tr, y_tr))
        test_acc = float(estimator.score(X_te, y_te))
        gap = abs(train_acc - test_acc)
        
        results.append({
            "test_size": ts,
            "train_rows": len(X_tr),
            "test_rows": len(X_te),
            "train_score": round(train_acc, 4),
            "test_score": round(test_acc, 4),
            "generalization_gap": round(gap, 4)
        })
        
    return pd.DataFrame(results).set_index("test_size")
```

#### Code Explanation & Mechanics
- Systematically demonstrates the 80:20 trade-off by tracking `generalization_gap = |train_score - test_score|` across split fractions.
- Returns a cleanly indexed Pandas DataFrame without using NumPy.

#### Automated Test Suite
```python
from sklearn.dummy import DummyClassifier
df_sim = pd.DataFrame({"feat": range(100)})
y_sim = pd.Series([1] * 50 + [0] * 50)

model = DummyClassifier(strategy="most_frequent")
tradeoff_df = analyze_split_size_tradeoffs(df_sim, y_sim, model, test_sizes=[0.2, 0.3])

assert isinstance(tradeoff_df, pd.DataFrame)
assert len(tradeoff_df) == 2
assert list(tradeoff_df["train_rows"]) == [80, 70]
assert list(tradeoff_df["test_rows"]) == [20, 30]
print("Challenge 12 Verified!")
```

---
