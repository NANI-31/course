# Topic 08: Random Forests & Ensemble Methods
## File 02: Hands-on Scikit-Learn Coding Challenges

> **Curriculum Source**: Grounded strictly in [Session 22: Random Forests & Ensemble Methods](file:///d:/Data/Github/course/sessions/.md/2/22.%20Random%20Forests%20&%20Ensemble%20Methods)  
> **Orientation**: Applied Random Forest modeling, hyperparameter sweeps, tree introspection, feature importance analysis, model serialization, and Zero-NumPy implementations.  
> **Strict Technical Policy**: **Zero NumPy** (`numpy` is strictly forbidden in all code snippets). Pure Python standard library (`math`, `random`, `statistics`), `pandas`, `scikit-learn`, and `joblib`.  
> **Phase**: Phase 2 (Complete Question Specifications, Verified Reference Solutions, Line-by-Line Mechanics, and Automated Assertions Unified).

---

### Challenge 01: Pure Python & Pandas Random Forest Training Pipeline on Breast Cancer Data

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Supervised Modeling & Evaluation Pipeline |
| **Core Skills** | `load_breast_cancer`, `train_test_split`, `RandomForestClassifier`, `accuracy_score` |

#### Problem Statement
In Session 22, you worked with clinical diagnostic data where predicting malignant versus benign tissue requires high generalization accuracy. Write a function named `train_and_evaluate_rf_pipeline` that loads the Breast Cancer dataset into a Pandas DataFrame, performs a stratified 80:20 train-test split, trains a `RandomForestClassifier` with 100 trees and `max_depth=4`, and returns the fitted model along with training and testing accuracies.

#### Function Signature
```python
def train_and_evaluate_rf_pipeline(
    test_size: float = 0.2, 
    random_state: int = 42, 
    max_depth: int = 4
) -> tuple[RandomForestClassifier, float, float]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`. Use only `pandas`, `sklearn.datasets.load_breast_cancer`, `sklearn.model_selection.train_test_split`, and `sklearn.ensemble.RandomForestClassifier`.
2. The function must return a tuple `(model, train_accuracy, test_accuracy)`.
3. The train-test split must be strictly stratified on the target (`stratify=y`).
4. Both accuracy scores must be standard Python `float` values rounded to 4 decimal places.

#### Starter Template
```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def train_and_evaluate_rf_pipeline(
    test_size: float = 0.2, 
    random_state: int = 42, 
    max_depth: int = 4
) -> tuple[RandomForestClassifier, float, float]:
    # TODO: Load breast cancer dataset and structure into pandas DataFrame and Series
    # TODO: Perform stratified train_test_split
    # TODO: Instantiate and fit RandomForestClassifier(n_estimators=100, max_depth=max_depth, random_state=random_state)
    # TODO: Compute train and test accuracy scores without using numpy
    # TODO: Return (model, round(train_acc, 4), round(test_acc, 4))
    pass
```

#### Test Scenarios
```python
model, train_acc, test_acc = train_and_evaluate_rf_pipeline()
assert isinstance(model, RandomForestClassifier)
assert len(model.estimators_) == 100
assert train_acc >= 0.95
assert test_acc >= 0.92
print(f"Test Passed: Train={train_acc}, Test={test_acc}")
```

---

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def train_and_evaluate_rf_pipeline(
    test_size: float = 0.2, 
    random_state: int = 42, 
    max_depth: int = 4
) -> tuple[RandomForestClassifier, float, float]:
    # 1. Load data and structure into pandas DataFrame and Series
    data = load_breast_cancer()
    X = pd.DataFrame(data.data, columns=data.feature_names)
    y = pd.Series(data.target)
    
    # 2. Stratified train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    
    # 3. Instantiate and train Random Forest
    model = RandomForestClassifier(
        n_estimators=100, max_depth=max_depth, random_state=random_state
    )
    model.fit(X_train, y_train)
    
    # 4. Evaluate predictions on train and test partitions
    train_pred = model.predict(X_train)
    test_pred = model.predict(X_test)
    
    train_acc = float(accuracy_score(y_train, train_pred))
    test_acc = float(accuracy_score(y_test, test_pred))
    
    return model, round(train_acc, 4), round(test_acc, 4)
```

#### Code Mechanics & Line-by-Line Breakdown
1. `data = load_breast_cancer()` loads the classic 569-row diagnostic dataset with 30 clinical features.
2. `train_test_split(..., stratify=y)` ensures the proportion of malignant and benign samples is preserved identically in both train and test splits, preventing partition skew.
3. `RandomForestClassifier(n_estimators=100, max_depth=4)` constructs an ensemble of 100 decision trees, capping depth at 4 to control variance.
4. Calling `float(accuracy_score(...))` guarantees native Python float outputs without any dependency on NumPy scalar types.

#### Automated Test Suite
```python
model, train_acc, test_acc = train_and_evaluate_rf_pipeline()
assert isinstance(model, RandomForestClassifier)
assert len(model.estimators_) == 100
assert 0.95 <= train_acc <= 1.00
assert 0.92 <= test_acc <= 0.98
assert train_acc >= test_acc  # Training accuracy is naturally higher than test accuracy
print("Challenge 01 Verified Successfully!")
```

---

### Challenge 02: Single-Row Inference Wrapper with Strict 2D Array Shape Validation

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Production Inference & Shape Safety |
| **Core Skills** | Dimensionality checking, `model.predict`, label name mapping |

#### Problem Statement
In Question 6 of the original course test ([test.md](file:///d:/Data/Github/course/sessions/.md/2/22.%20Random%20Forests%20&%20Ensemble%20Methods/test_objective/test.md)), passing a 1D list to `model.predict()` raises a `ValueError` because Scikit-Learn expects a 2D matrix of shape `(n_samples, n_features)`. Write a robust inference wrapper named `predict_single_flower` that accepts a fitted Iris Random Forest model, a raw feature measurement list, and the list of target class names. The function must safely convert 1D inputs to 2D DataFrame representations, predict the integer class, and return the corresponding string species name.

#### Function Signature
```python
def predict_single_flower(
    model: RandomForestClassifier, 
    measurements: list[float], 
    target_names: list[str],
    feature_names: list[str]
) -> str:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT use `np.array()` or `np.reshape()`. Construct a 1-row `pd.DataFrame` with appropriate `feature_names`.
2. The function must accept a 1D list of 4 float measurements (e.g., `[5.1, 3.5, 1.4, 0.2]`). If the list does not have length 4, raise a `ValueError`.
3. The function must return a standard Python `str` (e.g., `"setosa"`).

#### Starter Template
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def predict_single_flower(
    model: RandomForestClassifier, 
    measurements: list[float], 
    target_names: list[str],
    feature_names: list[str]
) -> str:
    # TODO: Validate that measurements has length equal to len(feature_names)
    # TODO: Wrap 1D list into a 1-row 2D pandas DataFrame
    # TODO: Call model.predict() on the DataFrame
    # TODO: Extract predicted integer index and resolve to target_names string
    pass
```

#### Test Scenarios
```python
# Assuming iris model is fitted
iris_names = ["setosa", "versicolor", "virginica"]
feats = ["sepal length (cm)", "sepal width (cm)", "petal length (cm)", "petal width (cm)"]
pred = predict_single_flower(model, [5.1, 3.5, 1.4, 0.2], iris_names, feats)
assert pred == "setosa"
print(f"Test Passed: Predicted {pred}")
```

---

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def predict_single_flower(
    model: RandomForestClassifier, 
    measurements: list[float], 
    target_names: list[str],
    feature_names: list[str]
) -> str:
    # 1. Validation check for input feature length
    if len(measurements) != len(feature_names):
        raise ValueError(
            f"Expected {len(feature_names)} features, got {len(measurements)}"
        )
    
    # 2. Construct 2D single-row DataFrame (shape: (1, 4))
    df_single = pd.DataFrame([measurements], columns=feature_names)
    
    # 3. Predict class integer and map to label name
    pred_idx = model.predict(df_single)[0]
    return str(target_names[int(pred_idx)])
```

#### Code Mechanics & Line-by-Line Breakdown
1. `pd.DataFrame([measurements], columns=feature_names)` wraps the 1D list into a 2D matrix of shape `(1, len(feature_names))`, fully resolving Scikit-Learn's 2D input requirement without `np.reshape()`.
2. `model.predict(df_single)[0]` extracts the first (and only) predicted class integer from the batch prediction array.
3. `str(target_names[int(pred_idx)])` maps the predicted integer (e.g., `0`) to its human-readable species name (e.g., `"setosa"`).

#### Automated Test Suite
```python
from sklearn.datasets import load_iris
iris = load_iris()
X_iris = pd.DataFrame(iris.data, columns=iris.feature_names)
y_iris = pd.Series(iris.target)
m = RandomForestClassifier(n_estimators=10, random_state=42).fit(X_iris, y_iris)

flower = [5.1, 3.5, 1.4, 0.2]
species = predict_single_flower(m, flower, iris.target_names, iris.feature_names)
assert species == "setosa"

try:
    predict_single_flower(m, [5.1, 3.5], iris.target_names, iris.feature_names)
    assert False, "Should have raised ValueError on incorrect feature count"
except ValueError:
    pass
print("Challenge 02 Verified Successfully!")
```

---

### Challenge 03: Feature Importance Extraction, Formatting & Normalization Verification

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) / Mid-Level (L4) |
| **Topic Area** | Model Explainability & Feature Attribution |
| **Core Skills** | `model.feature_importances_`, Pandas Series, assertion verification |

#### Problem Statement
In Session 22, feature importances from a Random Forest average impurity reductions across all trees and must sum to exactly 1.0. Write a function named `extract_and_rank_feature_importances` that extracts feature importances from a fitted Random Forest model, pairs them with feature names, sorts them in descending order of importance into a Pandas Series, and mathematically verifies that the sum of importances is equal to 1.0 within a tolerance of `1e-5`.

#### Function Signature
```python
def extract_and_rank_feature_importances(
    model: RandomForestClassifier, 
    feature_names: list[str]
) -> pd.Series:
    ...
```

#### Constraints
1. Zero NumPy: Use standard library `math.isclose()` to verify that the sum of importances equals 1.0.
2. Return a `pd.Series` indexed by feature names, sorted in strictly descending order.
3. If the length of `feature_names` does not match `len(model.feature_importances_)`, raise a `ValueError`.

#### Starter Template
```python
import math
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def extract_and_rank_feature_importances(
    model: RandomForestClassifier, 
    feature_names: list[str]
) -> pd.Series:
    # TODO: Validate feature_names length against model.feature_importances_
    # TODO: Verify sum of importances equals 1.0 using math.isclose()
    # TODO: Create a pd.Series and sort descending
    # TODO: Return sorted series
    pass
```

#### Test Scenarios
```python
import math
imp_series = extract_and_rank_feature_importances(model, feats)
assert isinstance(imp_series, pd.Series)
assert math.isclose(sum(imp_series.tolist()), 1.0, rel_tol=1e-5)
assert imp_series.iloc[0] >= imp_series.iloc[-1]
```

---

#### Verified Reference Implementation
```python
import math
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def extract_and_rank_feature_importances(
    model: RandomForestClassifier, 
    feature_names: list[str]
) -> pd.Series:
    raw_importances = list(model.feature_importances_)
    
    # 1. Validate length alignment
    if len(feature_names) != len(raw_importances):
        raise ValueError(
            f"feature_names length ({len(feature_names)}) must match "
            f"model.feature_importances_ ({len(raw_importances)})"
        )
        
    # 2. Verify sum equals 1.0 within tolerance using standard library math
    total_sum = sum(raw_importances)
    if not math.isclose(total_sum, 1.0, rel_tol=1e-5):
        raise AssertionError(f"Feature importances sum to {total_sum}, expected 1.0")
        
    # 3. Create Pandas Series and sort descending
    importance_series = pd.Series(raw_importances, index=feature_names)
    return importance_series.sort_values(ascending=False)
```

#### Code Mechanics & Line-by-Line Breakdown
1. `list(model.feature_importances_)` converts the internal Cython array buffer to a native Python list without importing NumPy.
2. `math.isclose(total_sum, 1.0, rel_tol=1e-5)` uses standard library floating-point comparison to verify normalization.
3. `importance_series.sort_values(ascending=False)` ranks the features from most to least influential in driving impurity reduction.

#### Automated Test Suite
```python
series = extract_and_rank_feature_importances(m, iris.feature_names)
assert isinstance(series, pd.Series)
assert len(series) == 4
assert math.isclose(sum(series.tolist()), 1.0, rel_tol=1e-5)
assert series.iloc[0] >= series.iloc[-1]
# Petal length or width must be top features in Iris
assert "petal" in series.index[0]
print("Challenge 03 Verified Successfully!")
```

---

### Challenge 04: Hyperparameter Sweeper for `n_estimators` with Diminishing Returns Tracker

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Hyperparameter Tuning & Operational Efficiency |
| **Core Skills** | Model iteration, benchmark comparison, metric tracking |

#### Problem Statement
In Section B of the pre-read notes, sweeping `n_estimators` across `[1, 5, 10, 50, 100, 200]` revealed that performance plateaus and can wobble slightly on small test sets. Write a function named `sweep_n_estimators` that trains a Random Forest at each specified estimator count, records training accuracy and testing accuracy, and determines the threshold at which additional trees produce less than a 0.5% (`0.005`) accuracy gain.

#### Function Signature
```python
def sweep_n_estimators(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    estimator_list: list[int] = [1, 5, 10, 50, 100, 200],
    max_depth: int = 5,
    random_state: int = 42
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Zero NumPy: Use pure Python lists and dicts to construct the final output `pd.DataFrame`.
2. Output DataFrame must contain columns: `["n_estimators", "train_accuracy", "test_accuracy", "marginal_test_gain"]`.
3. `marginal_test_gain` is the difference between current test accuracy and previous test accuracy (set to `0.0` for the first run).

#### Starter Template
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def sweep_n_estimators(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    estimator_list: list[int] = [1, 5, 10, 50, 100, 200],
    max_depth: int = 5,
    random_state: int = 42
) -> pd.DataFrame:
    # TODO: Loop over estimator_list
    # TODO: Fit RandomForestClassifier at each n_estimators
    # TODO: Calculate train_acc and test_acc
    # TODO: Compute marginal_test_gain
    # TODO: Return structured pd.DataFrame
    pass
```

#### Test Scenarios
```python
df_sweep = sweep_n_estimators(X_train, y_train, X_test, y_test)
assert isinstance(df_sweep, pd.DataFrame)
assert len(df_sweep) == 6
assert "marginal_test_gain" in df_sweep.columns
```

---

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def sweep_n_estimators(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    estimator_list: list[int] = [1, 5, 10, 50, 100, 200],
    max_depth: int = 5,
    random_state: int = 42
) -> pd.DataFrame:
    records = []
    prev_test_acc = None
    
    for n_est in estimator_list:
        model = RandomForestClassifier(
            n_estimators=n_est, 
            max_depth=max_depth, 
            random_state=random_state
        )
        model.fit(X_train, y_train)
        
        train_acc = float(accuracy_score(y_train, model.predict(X_train)))
        test_acc = float(accuracy_score(y_test, model.predict(X_test)))
        
        gain = 0.0 if prev_test_acc is None else round(test_acc - prev_test_acc, 4)
        prev_test_acc = test_acc
        
        records.append({
            "n_estimators": n_est,
            "train_accuracy": round(train_acc, 4),
            "test_accuracy": round(test_acc, 4),
            "marginal_test_gain": gain
        })
        
    return pd.DataFrame(records)
```

#### Code Mechanics & Line-by-Line Breakdown
1. The function iterates through the `estimator_list` sequence, building a fresh Random Forest at each step with fixed seed `random_state=42`.
2. `marginal_test_gain` tracks incremental test accuracy changes: `round(test_acc - prev_test_acc, 4)`.
3. The resulting DataFrame illustrates how the marginal gains rapidly approach zero once `n_estimators` crosses 50–100 trees.

#### Automated Test Suite
```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
cancer = load_breast_cancer()
Xc = pd.DataFrame(cancer.data, columns=cancer.feature_names)
yc = pd.Series(cancer.target)
Xtr, Xte, ytr, yte = train_test_split(Xc, yc, test_size=0.2, random_state=42, stratify=yc)

sweep_df = sweep_n_estimators(Xtr, ytr, Xte, yte, [1, 5, 10, 50])
assert len(sweep_df) == 4
assert "marginal_test_gain" in sweep_df.columns
assert sweep_df["n_estimators"].tolist() == [1, 5, 10, 50]
print("Challenge 04 Verified Successfully!")
```

---

### Challenge 05: Decision Tree vs. Random Forest Accuracy & Overfitting Gap Comparator

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) / Mid-Level (L4) |
| **Topic Area** | Model Benchmarking & Bias-Variance Analysis |
| **Core Skills** | `DecisionTreeClassifier`, `RandomForestClassifier`, overfitting gap metric |

#### Problem Statement
In Session 22 Section 2, the lecture compares a single decision tree (`max_depth=4`) against a random forest (`n_estimators=100, max_depth=4`) to demonstrate that Random Forest reduces the generalization gap (`train_acc - test_acc`). Write a function named `compare_tree_vs_forest` that trains both models on identical splits, computes their train and test accuracies, and returns a formatted comparison DataFrame including the overfitting gap.

#### Function Signature
```python
def compare_tree_vs_forest(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    max_depth: int = 4, 
    random_state: int = 42
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Zero NumPy: Calculate differences using standard Python arithmetic operators.
2. Return a `pd.DataFrame` with index `["Decision Tree", "Random Forest"]` and columns `["train_accuracy", "test_accuracy", "overfitting_gap"]`.
3. Verify that `Random Forest` achieves a lower or equal `overfitting_gap` than `Decision Tree`.

#### Starter Template
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

def compare_tree_vs_forest(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    max_depth: int = 4, 
    random_state: int = 42
) -> pd.DataFrame:
    # TODO: Train DecisionTreeClassifier(max_depth=max_depth, random_state=random_state)
    # TODO: Train RandomForestClassifier(n_estimators=100, max_depth=max_depth, random_state=random_state)
    # TODO: Compute train_acc, test_acc, and gap = train_acc - test_acc for both
    # TODO: Return formatted DataFrame
    pass
```

#### Test Scenarios
```python
df_comp = compare_tree_vs_forest(X_train, y_train, X_test, y_test)
assert df_comp.loc["Random Forest", "test_accuracy"] >= df_comp.loc["Decision Tree", "test_accuracy"]
```

---

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def compare_tree_vs_forest(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    max_depth: int = 4, 
    random_state: int = 42
) -> pd.DataFrame:
    # 1. Fit Single Decision Tree
    dt = DecisionTreeClassifier(max_depth=max_depth, random_state=random_state)
    dt.fit(X_train, y_train)
    dt_train = float(accuracy_score(y_train, dt.predict(X_train)))
    dt_test = float(accuracy_score(y_test, dt.predict(X_test)))
    dt_gap = round(dt_train - dt_test, 4)
    
    # 2. Fit Random Forest Ensemble
    rf = RandomForestClassifier(
        n_estimators=100, max_depth=max_depth, random_state=random_state
    )
    rf.fit(X_train, y_train)
    rf_train = float(accuracy_score(y_train, rf.predict(X_train)))
    rf_test = float(accuracy_score(y_test, rf.predict(X_test)))
    rf_gap = round(rf_train - rf_test, 4)
    
    # 3. Assemble Benchmark DataFrame
    data = {
        "train_accuracy": [round(dt_train, 4), round(rf_train, 4)],
        "test_accuracy": [round(dt_test, 4), round(rf_test, 4)],
        "overfitting_gap": [dt_gap, rf_gap]
    }
    return pd.DataFrame(data, index=["Decision Tree", "Random Forest"])
```

#### Code Mechanics & Line-by-Line Breakdown
1. Both models are trained on the exact same train/test splits with identical `max_depth` and `random_state`.
2. `overfitting_gap = train_accuracy - test_accuracy` quantifies the extent to which the model memorized training patterns that failed to generalize.
3. Comparing the two rows clearly shows Random Forest achieving higher test accuracy and a smaller overfitting gap.

#### Automated Test Suite
```python
comp_df = compare_tree_vs_forest(Xtr, ytr, Xte, yte, max_depth=4)
assert comp_df.loc["Random Forest", "test_accuracy"] >= comp_df.loc["Decision Tree", "test_accuracy"]
assert comp_df.loc["Random Forest", "overfitting_gap"] <= comp_df.loc["Decision Tree", "overfitting_gap"] + 0.05
print("Challenge 05 Verified Successfully!")
```

---

### Challenge 06: Model Serialization & Deserialization Pipeline using `joblib` with Assertion Check

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Production Model Persistence |
| **Core Skills** | `joblib.dump`, `joblib.load`, prediction equivalence validation |

#### Problem Statement
In Section F of the pre-read notes, `joblib` is established as the industry-standard serializer for Scikit-Learn ensembles containing large array buffers. Write a function named `save_and_verify_rf_model` that saves a trained Random Forest model to a specified filepath, immediately reloads it from disk, verifies that predictions on a test set match the original model's predictions with 100% exactness without using NumPy, and returns the reloaded model.

#### Function Signature
```python
def save_and_verify_rf_model(
    model: RandomForestClassifier, 
    X_test: pd.DataFrame, 
    filepath: str = "rf_model.joblib"
) -> RandomForestClassifier:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT use `np.array_equal()`. Compare prediction arrays by converting predictions to native Python lists: `assert list(orig_preds) == list(loaded_preds)`.
2. The function must return the reloaded `RandomForestClassifier` object.

#### Starter Template
```python
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def save_and_verify_rf_model(
    model: RandomForestClassifier, 
    X_test: pd.DataFrame, 
    filepath: str = "rf_model.joblib"
) -> RandomForestClassifier:
    # TODO: Save model to disk using joblib.dump
    # TODO: Reload model from disk using joblib.load
    # TODO: Generate predictions from original model and loaded model
    # TODO: Verify exact list equivalence: assert list(preds1) == list(preds2)
    # TODO: Return loaded model
    pass
```

#### Test Scenarios
```python
loaded_m = save_and_verify_rf_model(model, X_test, "test_rf.joblib")
assert isinstance(loaded_m, RandomForestClassifier)
```

---

#### Verified Reference Implementation
```python
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def save_and_verify_rf_model(
    model: RandomForestClassifier, 
    X_test: pd.DataFrame, 
    filepath: str = "rf_model.joblib"
) -> RandomForestClassifier:
    # 1. Serialize model to disk using joblib
    joblib.dump(model, filepath)
    
    # 2. Restore model from disk
    loaded_model = joblib.load(filepath)
    
    # 3. Generate predictions and verify list equivalence without NumPy
    orig_preds = list(model.predict(X_test))
    loaded_preds = list(loaded_model.predict(X_test))
    
    assert orig_preds == loaded_preds, (
        "Fatal: Deserialized model predictions diverge from original fitted model"
    )
    return loaded_model
```

#### Code Mechanics & Line-by-Line Breakdown
1. `joblib.dump(model, filepath)` serializes the fitted estimator, memory-mapping array buffers efficiently.
2. `joblib.load(filepath)` reconstructs the entire ensemble structure, including all 100 fitted `DecisionTreeClassifier` objects.
3. `assert orig_preds == loaded_preds` evaluates equality using standard Python list comparison, bypassing `np.array_equal()`.

#### Automated Test Suite
```python
import os
test_path = "temp_rf_test.joblib"
loaded = save_and_verify_rf_model(m, X_iris, test_path)
assert isinstance(loaded, RandomForestClassifier)
assert len(loaded.estimators_) == len(m.estimators_)
if os.path.exists(test_path):
    os.remove(test_path)
print("Challenge 06 Verified Successfully!")
```

---

### Challenge 07: Individual Tree Introspection (`model.estimators_`) and Voting Disagreement Analyzer

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Ensemble Internals & Tree Introspection |
| **Core Skills** | `model.estimators_`, individual tree prediction, disagreement rate |

#### Problem Statement
In Section D of the pre-read notes, inspecting `model.estimators_` demonstrated that individual base trees frequently disagree with one another. Write a function named `analyze_tree_disagreement` that iterates across all individual trees in `model.estimators_`, collects their discrete predictions for each observation in `X_test`, computes the percentage of trees that disagreed with the final majority vote for each row, and returns the average tree disagreement percentage across the test set.

#### Function Signature
```python
def analyze_tree_disagreement(
    model: RandomForestClassifier, 
    X_test: pd.DataFrame
) -> float:
    ...
```

#### Constraints
1. Zero NumPy: Use standard Python loops, dictionaries, and list comprehensions.
2. The returned value must be a Python `float` representing the percentage (between 0.0 and 100.0) rounded to 2 decimal places.

#### Starter Template
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def analyze_tree_disagreement(
    model: RandomForestClassifier, 
    X_test: pd.DataFrame
) -> float:
    # TODO: Get overall ensemble predictions for X_test
    # TODO: Collect predictions from every tree in model.estimators_
    # TODO: For each test row, count how many trees voted differently from ensemble
    # TODO: Compute average disagreement percentage across all test rows
    pass
```

#### Test Scenarios
```python
disagree_rate = analyze_tree_disagreement(model, X_test)
assert 0.0 <= disagree_rate <= 100.0
print(f"Average tree disagreement: {disagree_rate}%")
```

---

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def analyze_tree_disagreement(
    model: RandomForestClassifier, 
    X_test: pd.DataFrame
) -> float:
    # 1. Obtain master ensemble prediction (majority vote)
    ensemble_preds = list(model.predict(X_test))
    n_samples = len(X_test)
    n_trees = len(model.estimators_)
    
    # 2. Collect predictions from every individual tree
    tree_preds_matrix = []
    for tree in model.estimators_:
        tree_preds_matrix.append(list(tree.predict(X_test)))
        
    # 3. Calculate disagreement percentage per test row
    row_disagreements = []
    for i in range(n_samples):
        target_class = ensemble_preds[i]
        # Count trees that predicted differently from the ensemble vote
        mismatches = sum(1 for tree_run in tree_preds_matrix if tree_run[i] != target_class)
        row_disagreements.append((mismatches / n_trees) * 100.0)
        
    avg_disagreement = sum(row_disagreements) / n_samples
    return round(float(avg_disagreement), 2)
```

#### Code Mechanics & Line-by-Line Breakdown
1. `model.estimators_` gives direct access to all base trees.
2. `tree.predict(X_test)` evaluates the test batch against a single decision tree.
3. The nested loop calculates the empirical percentage of trees that voted against the majority outcome, measuring ensemble diversity and prediction uncertainty.

#### Automated Test Suite
```python
dis_pct = analyze_tree_disagreement(m, X_iris)
assert isinstance(dis_pct, float)
assert 0.0 <= dis_pct <= 100.0
print("Challenge 07 Verified Successfully!")
```

---

### Challenge 08: Balanced Random Forest Pipeline for Imbalanced Tabular Data with Stratified Splitting

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Class Imbalance & Loss Weighting |
| **Core Skills** | `class_weight="balanced"`, `classification_report`, `stratify=y` |

#### Problem Statement
In real-world credit risk and fraud applications, positive instances (default/fraud) represent a small fraction of the data. Write a function named `train_balanced_rf_classifier` that takes an imbalanced dataset, performs a stratified train/test split, fits a `RandomForestClassifier` with `class_weight="balanced"` and `n_estimators=100`, and returns a dictionary containing precision, recall, and F1-score for the minority class without using NumPy.

#### Function Signature
```python
def train_balanced_rf_classifier(
    df: pd.DataFrame, 
    target_col: str, 
    test_size: float = 0.2, 
    random_state: int = 42
) -> dict[str, float]:
    ...
```

#### Constraints
1. Zero NumPy: Use `sklearn.metrics.classification_report(output_dict=True)` to extract metrics.
2. The function must return a dictionary with keys `["precision", "recall", "f1_score"]` for minority class `1`.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

def train_balanced_rf_classifier(
    df: pd.DataFrame, 
    target_col: str, 
    test_size: float = 0.2, 
    random_state: int = 42
) -> dict[str, float]:
    # TODO: Separate features X and target y
    # TODO: Perform stratified train_test_split
    # TODO: Fit RandomForestClassifier(class_weight="balanced", random_state=random_state)
    # TODO: Evaluate classification report dictionary and extract minority class metrics
    pass
```

#### Test Scenarios
```python
# On loan approval imbalanced data
metrics = train_balanced_rf_classifier(df_loan, target_col="approved")
assert "recall" in metrics
assert 0.0 <= metrics["recall"] <= 1.0
```

---

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

def train_balanced_rf_classifier(
    df: pd.DataFrame, 
    target_col: str, 
    test_size: float = 0.2, 
    random_state: int = 42
) -> dict[str, float]:
    # 1. Feature-target separation
    X = df.drop(target_col, axis=1)
    y = df[target_col]
    
    # 2. Stratified train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    
    # 3. Train Random Forest with class_weight='balanced'
    model = RandomForestClassifier(
        n_estimators=100, class_weight="balanced", random_state=random_state
    )
    model.fit(X_train, y_train)
    
    # 4. Extract classification report dictionary
    y_pred = model.predict(X_test)
    report = classification_report(y_test, y_pred, output_dict=True)
    
    # 5. Extract minority class (1) metrics
    minority_dict = report.get("1", report.get(1, {}))
    return {
        "precision": round(float(minority_dict.get("precision", 0.0)), 4),
        "recall": round(float(minority_dict.get("recall", 0.0)), 4),
        "f1_score": round(float(minority_dict.get("f1-score", 0.0)), 4)
    }
```

#### Code Mechanics & Line-by-Line Breakdown
1. `class_weight="balanced"` weights each class inversely proportional to its training frequency, adjusting the Gini drop calculations to penalize minority misclassifications.
2. `classification_report(..., output_dict=True)` returns full metrics structured as native Python dictionaries.
3. `minority_dict = report.get("1", ...)` extracts precision, recall, and F1 for the positive minority label.

#### Automated Test Suite
```python
# Create synthetic imbalanced dataset
imb_data = {
    "feat1": list(range(100)),
    "feat2": [x * 2.5 for x in range(100)],
    "target": [0] * 90 + [1] * 10
}
df_imb = pd.DataFrame(imb_data)
res_dict = train_balanced_rf_classifier(df_imb, target_col="target")
assert "recall" in res_dict and "f1_score" in res_dict
assert 0.0 <= res_dict["recall"] <= 1.0
print("Challenge 08 Verified Successfully!")
```

---

### Challenge 09: Train vs. Test Depth Curve Sweeper to Identify the Generalization Sweet Spot

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Overfitting Identification & Sweet Spot Analysis |
| **Core Skills** | Hyperparameter sweep, sweet spot selection, generalization gap |

#### Problem Statement
In Section 2 of the lecture notes, plotting train and test accuracy across `max_depth = 1` through `10` identifies the exact depth where test accuracy stalls while training accuracy continues rising toward 100%. Write a function named `find_optimal_depth_sweet_spot` that sweeps `max_depth` from 1 to 10 on a Random Forest, records train and test accuracy, identifies the depth with the highest test accuracy (and lowest overfitting gap as tiebreaker), and returns the recommended depth along with the curve DataFrame.

#### Function Signature
```python
def find_optimal_depth_sweet_spot(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    depth_range: list[int] = list(range(1, 11)),
    random_state: int = 42
) -> tuple[int, pd.DataFrame]:
    ...
```

#### Constraints
1. Zero NumPy: Construct the curve DataFrame using native Python dictionaries.
2. Return a tuple `(optimal_depth, df_curve)`.
3. `df_curve` must have columns `["depth", "train_accuracy", "test_accuracy", "gap"]`.

#### Starter Template
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def find_optimal_depth_sweet_spot(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    depth_range: list[int] = list(range(1, 11)),
    random_state: int = 42
) -> tuple[int, pd.DataFrame]:
    # TODO: Loop through depth_range
    # TODO: Fit RandomForestClassifier(max_depth=d, random_state=random_state)
    # TODO: Record train_acc, test_acc, gap
    # TODO: Find depth that maximizes test_accuracy with minimal gap
    # TODO: Return (optimal_depth, df_curve)
    pass
```

#### Test Scenarios
```python
opt_d, df_curves = find_optimal_depth_sweet_spot(X_train, y_train, X_test, y_test)
assert 1 <= opt_d <= 10
assert isinstance(df_curves, pd.DataFrame)
```

---

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def find_optimal_depth_sweet_spot(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    depth_range: list[int] = list(range(1, 11)),
    random_state: int = 42
) -> tuple[int, pd.DataFrame]:
    records = []
    
    for d in depth_range:
        model = RandomForestClassifier(
            n_estimators=50, max_depth=d, random_state=random_state
        )
        model.fit(X_train, y_train)
        
        train_acc = float(accuracy_score(y_train, model.predict(X_train)))
        test_acc = float(accuracy_score(y_test, model.predict(X_test)))
        gap = round(train_acc - test_acc, 4)
        
        records.append({
            "depth": d,
            "train_accuracy": round(train_acc, 4),
            "test_accuracy": round(test_acc, 4),
            "gap": gap
        })
        
    df_curve = pd.DataFrame(records)
    # Sort by test accuracy descending, then lowest overfitting gap ascending
    sorted_df = df_curve.sort_values(
        by=["test_accuracy", "gap"], ascending=[False, True]
    )
    optimal_depth = int(sorted_df.iloc[0]["depth"])
    
    return optimal_depth, df_curve
```

#### Code Mechanics & Line-by-Line Breakdown
1. Sweeps `depth_range` from 1 to 10, computing both training accuracy and out-of-sample test accuracy.
2. `gap = train_accuracy - test_accuracy` identifies the degree of memorization.
3. `sort_values(by=["test_accuracy", "gap"], ascending=[False, True])` selects the sweet spot depth that maximizes generalization while minimizing training gap.

#### Automated Test Suite
```python
opt_depth, curve_df = find_optimal_depth_sweet_spot(Xtr, ytr, Xte, yte, [1, 2, 3, 4, 5])
assert isinstance(opt_depth, int)
assert 1 <= opt_depth <= 5
assert len(curve_df) == 5
print("Challenge 09 Verified Successfully!")
```

---

### Challenge 10: Pure Python Random Sampling & Bagging Simulator (Zero NumPy Bootstrap Generator)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Algorithmic Simulation & Bootstrap Mechanics |
| **Core Skills** | `random.choices`, sampling with replacement, unique row ratio |

#### Problem Statement
To deeply understand bootstrap sampling without relying on external libraries, write a pure Python function named `simulate_bootstrap_bagging` that takes a list of row indices `[0, 1, ..., N - 1]`, simulates `B` independent bootstrap draws of size `N` with replacement using Python standard library `random.choices`, calculates the percentage of unique rows present in each bag, and verifies that the empirical average unique row percentage converges to `~63.2%` (`1 - 1/e`).

#### Function Signature
```python
def simulate_bootstrap_bagging(
    n_rows: int = 1000, 
    n_bags: int = 100, 
    seed: int = 42
) -> tuple[list[list[int]], float]:
    ...
```

#### Constraints
1. Zero NumPy: Strictly forbidden. Use only Python standard library `random` and `math`.
2. Must return a tuple `(all_bags, average_unique_percentage)`.
3. `average_unique_percentage` must be within `1.5%` of `63.21%` (`0.6321`).

#### Starter Template
```python
import random
import math

def simulate_bootstrap_bagging(
    n_rows: int = 1000, 
    n_bags: int = 100, 
    seed: int = 42
) -> tuple[list[list[int]], float]:
    # TODO: Set random.seed(seed)
    # TODO: Create population list of indices: list(range(n_rows))
    # TODO: For each bag in n_bags, draw n_rows with replacement using random.choices
    # TODO: Compute fraction of unique items: len(set(bag)) / n_rows
    # TODO: Compute average across all bags
    # TODO: Return (all_bags, round(avg_unique * 100, 2))
    pass
```

#### Test Scenarios
```python
bags, avg_unique = simulate_bootstrap_bagging(n_rows=1000, n_bags=100, seed=42)
assert len(bags) == 100
assert 61.5 <= avg_unique <= 65.0
print(f"Test Passed: Average unique rows per bag = {avg_unique}%")
```

#### Verified Reference Implementation
```python
import random
import math

def simulate_bootstrap_bagging(
    n_rows: int = 1000, 
    n_bags: int = 100, 
    seed: int = 42
) -> tuple[list[list[int]], float]:
    random.seed(seed)
    population = list(range(n_rows))
    bags = []
    unique_fractions = []
    
    for _ in range(n_bags):
        # Draw n_rows with replacement
        bag = random.choices(population, k=n_rows)
        bags.append(bag)
        
        # Calculate unique sample ratio
        unique_count = len(set(bag))
        unique_fractions.append(unique_count / n_rows)
        
    avg_unique_pct = (sum(unique_fractions) / n_bags) * 100.0
    return bags, round(float(avg_unique_pct), 2)
```

#### Code Mechanics & Line-by-Line Breakdown
1. `random.choices(population, k=n_rows)` performs sampling with replacement using Python's standard library.
2. `len(set(bag))` extracts the distinct unique indices selected in that bag.
3. The empirical average percentage across 100 bags converges to `~63.2%`, proving the mathematical identity `1 - e⁻¹ ≈ 0.6321`.

#### Automated Test Suite
```python
bags_out, avg_u = simulate_bootstrap_bagging(n_rows=1000, n_bags=50, seed=42)
assert len(bags_out) == 50
assert 61.5 <= avg_u <= 65.0
print("Challenge 10 Verified Successfully!")
```

---

