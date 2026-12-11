# Topic 09: Model Validation, Cross-Validation & Leakage Hygiene
## File 02: Hands-on Scikit-Learn Coding Challenges

> **Curriculum Source**: Grounded strictly in [Session 23: Model Validation & Leakage](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20%26%20Leakage)  
> **Orientation**: Practical applied evaluation hygiene, pipeline encapsulation, stratification audits, feature selection, and single-sample inference.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Question Prompts, Starter Templates, Test Suites, and Verified Reference Solutions.

---

### Challenge 01: Leakage-Safe StandardScaler & Logistic Regression Pipeline

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Pipeline Encapsulation & Cross-Validation |
| **Core Skills** | `sklearn.pipeline.Pipeline`, `StandardScaler`, `LogisticRegression`, `cross_val_score`, `StratifiedKFold` |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20%26%20Leakage), you studied `patient_readmission.csv`, where features include `age`, `length_of_stay_days`, `num_prior_visits`, `num_medications`, and `has_chronic_condition` to predict `readmitted_30d`. Features live on very different numeric scales. Fitting a scaler before splitting causes fatal preprocessing leakage.

Write a function named `build_and_evaluate_pipeline` that wraps `StandardScaler` and `LogisticRegression(max_iter=1000, random_state=42)` inside a Scikit-Learn `Pipeline` and evaluates it using 5-fold `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`.

#### Function Signature
```python
def build_and_evaluate_pipeline(
    df: pd.DataFrame, 
    feature_cols: list[str], 
    target_col: str, 
    n_splits: int = 5
) -> dict[str, float]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`. Use only `pandas`, `sklearn`, and standard library `statistics` or `math`.
2. The function must return a dictionary with keys `"mean_accuracy"` and `"std_accuracy"` rounded to 4 decimal places.
3. Feature scaling must be strictly contained inside the `Pipeline` so that test folds are never fit by the scaler.

#### Starter Template
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
import statistics

def build_and_evaluate_pipeline(
    df: pd.DataFrame, 
    feature_cols: list[str], 
    target_col: str, 
    n_splits: int = 5
) -> dict[str, float]:
    # TODO: Separate features X and target y
    # TODO: Build Pipeline with StandardScaler and LogisticRegression
    # TODO: Configure StratifiedKFold with shuffle=True and random_state=42
    # TODO: Compute cross_val_score and return mean and std without numpy
    pass
```

#### Test Scenario & Verification
```python
data = {
    "age": [45, 62, 38, 71, 55, 68, 42, 59, 64, 50, 75, 48, 53, 67, 41, 58, 63, 49, 72, 46],
    "length_of_stay_days": [3, 7, 2, 10, 4, 8, 3, 6, 9, 4, 11, 3, 5, 8, 2, 6, 7, 4, 10, 3],
    "num_prior_visits": [1, 4, 0, 5, 2, 3, 1, 2, 4, 1, 6, 0, 2, 3, 1, 2, 4, 1, 5, 1],
    "num_medications": [4, 9, 2, 12, 5, 10, 3, 7, 11, 5, 14, 3, 6, 9, 2, 8, 10, 4, 13, 3],
    "has_chronic_condition": [0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0],
    "readmitted_30d": [0, 1, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0]
}
df_patient = pd.DataFrame(data)
features = ["age", "length_of_stay_days", "num_prior_visits", "num_medications", "has_chronic_condition"]
res = build_and_evaluate_pipeline(df_patient, features, "readmitted_30d")
print("Validation result:", res)
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
import statistics

def build_and_evaluate_pipeline(
    df: pd.DataFrame, 
    feature_cols: list[str], 
    target_col: str, 
    n_splits: int = 5
) -> dict[str, float]:
    X = df[feature_cols]
    y = df[target_col]
    
    pipe = Pipeline(steps=[
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000, random_state=42))
    ])
    
    skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
    scores = cross_val_score(pipe, X, y, cv=skf, scoring="accuracy")
    
    scores_list = [float(s) for s in scores]
    mean_val = statistics.mean(scores_list)
    std_val = statistics.stdev(scores_list) if len(scores_list) > 1 else 0.0
    
    return {
        "mean_accuracy": round(mean_val, 4),
        "std_accuracy": round(std_val, 4)
    }
```

#### Line-by-Line Mechanics
- `X = df[feature_cols]`, `y = df[target_col]`: Slices feature DataFrame and label Series.
- `Pipeline([('scaler', StandardScaler()), ('model', LogisticRegression(...))])`: Defines sequential chain ensuring scaling fits only on training folds.
- `StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)`: Guarantees balanced target classes per fold and shuffles to prevent order bias.
- `scores_list = [float(s) for s in scores]`: Converts outputs to pure Python floats.
- `statistics.mean()` and `statistics.stdev()`: Computes summary metrics without NumPy.

#### Automated Test Suite
```python
res = build_and_evaluate_pipeline(df_patient, features, "readmitted_30d")
assert isinstance(res, dict)
assert "mean_accuracy" in res and "std_accuracy" in res
assert 0.0 <= res["mean_accuracy"] <= 1.0
assert res["std_accuracy"] >= 0.0
```

---

### Challenge 02: Pure-Python Min-Max Scaler with Zero NumPy

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Feature Transformation Mechanics |
| **Core Skills** | Pure Python arithmetic, Min-Max formula, `pandas.DataFrame` |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20%26%20Leakage), you learned that Min-Max scaling transforms a numeric variable into the bounded range `[0, 1]` using the formula:
`x_scaled = (x - min(x)) / (max(x) - min(x))`
Implement a function named `pure_python_min_max_scale` that takes a DataFrame, fits min and max parameters exclusively on the training partition, and returns transformed training and test DataFrames without using Scikit-Learn or NumPy.

#### Function Signature
```python
def pure_python_min_max_scale(
    train_df: pd.DataFrame, 
    test_df: pd.DataFrame, 
    cols_to_scale: list[str]
) -> tuple[pd.DataFrame, pd.DataFrame]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`.
2. Do NOT use `sklearn.preprocessing.MinMaxScaler`. Calculate directly using Python standard library `min()` and `max()`.
3. If `max == min` for any column, scaled values should be set to `0.0`.
4. The test set must be transformed strictly using the training set's min and max values (leak-free).

#### Starter Template
```python
import pandas as pd

def pure_python_min_max_scale(
    train_df: pd.DataFrame, 
    test_df: pd.DataFrame, 
    cols_to_scale: list[str]
) -> tuple[pd.DataFrame, pd.DataFrame]:
    # TODO: Copy DataFrames to prevent modifying originals
    # TODO: For each column, extract min and max from train_df
    # TODO: Apply formula to both train and test DataFrames
    # TODO: Return (train_scaled, test_scaled)
    pass
```

#### Test Scenario & Verification
```python
train_data = pd.DataFrame({"income": [10, 20, 30, 40, 50], "age": [20, 30, 40, 50, 60]})
test_data = pd.DataFrame({"income": [20, 35, 60], "age": [30, 40, 50]})
tr_s, te_s = pure_python_min_max_scale(train_data, test_data, ["income", "age"])
print("Scaled train income:", tr_s["income"].tolist())
print("Scaled test income:", te_s["income"].tolist())
```

#### Verified Reference Solution
```python
import pandas as pd

def pure_python_min_max_scale(
    train_df: pd.DataFrame, 
    test_df: pd.DataFrame, 
    cols_to_scale: list[str]
) -> tuple[pd.DataFrame, pd.DataFrame]:
    tr = train_df.copy()
    te = test_df.copy()
    
    for col in cols_to_scale:
        col_values = [float(v) for v in tr[col].tolist()]
        c_min = min(col_values)
        c_max = max(col_values)
        rng = c_max - c_min
        
        if rng == 0.0:
            tr[col] = [0.0 for _ in tr[col]]
            te[col] = [0.0 for _ in te[col]]
        else:
            tr[col] = [(float(x) - c_min) / rng for x in tr[col]]
            te[col] = [(float(x) - c_min) / rng for x in te[col]]
            
    return tr, te
```

#### Line-by-Line Mechanics
- `tr = train_df.copy()`, `te = test_df.copy()`: Prevents mutating caller DataFrames.
- `c_min = min(col_values)`, `c_max = max(col_values)`: Learns min and max strictly from the training slice.
- `te[col] = [(float(x) - c_min) / rng for x in te[col]]`: Transforms test rows using training parameters, demonstrating leak-free transformation. Values outside `[min, max]` can naturally fall below 0 or above 1.

#### Automated Test Suite
```python
tr_s, te_s = pure_python_min_max_scale(train_data, test_data, ["income", "age"])
assert tr_s["income"].tolist() == [0.0, 0.25, 0.5, 0.75, 1.0]
assert te_s["income"].iloc[0] == 0.25
assert te_s["income"].iloc[1] == (35.0 - 10.0) / 40.0 == 0.625
assert te_s["income"].iloc[2] == (60.0 - 10.0) / 40.0 == 1.25
```

---

### Challenge 03: Pure-Python Cross-Validation Variance & Spread Auditor

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Evaluation Metrics & Spread Auditing |
| **Core Skills** | `statistics`, fold score auditing, variance checks |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage), Objective Test Question 2 highlights that a high mean accuracy alone is insufficient: the spread between the lowest and highest fold accuracy reveals model instability.

Write a function named `audit_cv_spread` that takes a list of fold scores, computes the mean, sample standard deviation, minimum, maximum, and spread (`max - min`), and determines whether the model passes a stability threshold (`spread <= max_spread_threshold`).

#### Function Signature
```python
def audit_cv_spread(
    fold_scores: list[float], 
    max_spread_threshold: float = 0.15
) -> dict[str, object]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`. Rely strictly on Python standard library `math` or `statistics`.
2. The function must return a dictionary with keys: `"mean"`, `"stdev"`, `"min"`, `"max"`, `"spread"`, and `"is_stable"`.
3. Round all floating point values to 4 decimal places.

#### Starter Template
```python
import statistics

def audit_cv_spread(
    fold_scores: list[float], 
    max_spread_threshold: float = 0.15
) -> dict[str, object]:
    # TODO: Compute mean, stdev, min, max, spread
    # TODO: Evaluate is_stable flag against threshold
    pass
```

#### Test Scenario & Verification
```python
scores_unstable = [0.61, 0.83, 0.59, 0.88, 0.64]
res_unstable = audit_cv_spread(scores_unstable, max_spread_threshold=0.15)
print("Unstable CV audit:", res_unstable)

scores_stable = [0.72, 0.75, 0.71, 0.74, 0.73]
res_stable = audit_cv_spread(scores_stable, max_spread_threshold=0.15)
print("Stable CV audit:", res_stable)
```

#### Verified Reference Solution
```python
import statistics

def audit_cv_spread(
    fold_scores: list[float], 
    max_spread_threshold: float = 0.15
) -> dict[str, object]:
    scores = [float(s) for s in fold_scores]
    mean_val = statistics.mean(scores)
    std_val = statistics.stdev(scores) if len(scores) > 1 else 0.0
    min_val = min(scores)
    max_val = max(scores)
    spread_val = max_val - min_val
    is_stable = spread_val <= max_spread_threshold
    
    return {
        "mean": round(mean_val, 4),
        "stdev": round(std_val, 4),
        "min": round(min_val, 4),
        "max": round(max_val, 4),
        "spread": round(spread_val, 4),
        "is_stable": is_stable
    }
```

#### Line-by-Line Mechanics
- `mean_val = statistics.mean(scores)`: Computes arithmetic mean across all folds.
- `std_val = statistics.stdev(scores)`: Computes sample standard deviation.
- `spread_val = max_val - min_val`: Measures peak-to-trough swing across validation folds.
- `is_stable = spread_val <= max_spread_threshold`: Emits boolean pass/fail status.

#### Automated Test Suite
```python
res1 = audit_cv_spread(scores_unstable, 0.15)
assert res1["mean"] == 0.71
assert res1["spread"] == 0.29
assert res1["is_stable"] is False

res2 = audit_cv_spread(scores_stable, 0.15)
assert res2["is_stable"] is True
assert res2["spread"] == 0.04
```

---

### Challenge 04: Three-Way Stratified Partitioning Engine

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Data Partitioning & Leakage Prevention |
| **Core Skills** | `train_test_split`, `stratify=y`, dynamic split ratios |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage), Section 2 emphasizes the three-way split (Train, Validation, Test) to keep hyperparameter tuning completely isolated from the final holdout audit.

Write a function named `three_way_stratified_split` that partitions a DataFrame into Train, Validation, and Test subsets according to target proportions (e.g., 70% train, 15% validation, 15% test) while preserving class balance across all three partitions using `stratify=y`.

#### Function Signature
```python
def three_way_stratified_split(
    df: pd.DataFrame, 
    target_col: str, 
    train_size: float = 0.70, 
    val_size: float = 0.15, 
    test_size: float = 0.15, 
    random_state: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`.
2. `train_size + val_size + test_size` must sum to 1.0 (allow `1e-5` float tolerance).
3. Both splits must maintain stratified class ratios.
4. Return exactly `(train_df, val_df, test_df)`.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def three_way_stratified_split(
    df: pd.DataFrame, 
    target_col: str, 
    train_size: float = 0.70, 
    val_size: float = 0.15, 
    test_size: float = 0.15, 
    random_state: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    # TODO: Verify sum of sizes
    # TODO: First split: carve out test_df
    # TODO: Second split: divide remainder into train_df and val_df
    # TODO: Return (train_df, val_df, test_df)
    pass
```

#### Test Scenario & Verification
```python
df_mock = pd.DataFrame({
    "feat": list(range(100)),
    "target": [0] * 80 + [1] * 20  # 20% positive class
})
tr, va, te = three_way_stratified_split(df_mock, "target", 0.70, 0.15, 0.15, 42)
print("Lengths:", len(tr), len(va), len(te))
print("Train positive count:", tr["target"].sum())
print("Val positive count:", va["target"].sum())
print("Test positive count:", te["target"].sum())
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.model_selection import train_test_split

def three_way_stratified_split(
    df: pd.DataFrame, 
    target_col: str, 
    train_size: float = 0.70, 
    val_size: float = 0.15, 
    test_size: float = 0.15, 
    random_state: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    total_size = train_size + val_size + test_size
    if abs(total_size - 1.0) > 1e-5:
        raise ValueError("train_size, val_size, and test_size must sum to 1.0")
        
    y = df[target_col]
    
    # Step 1: Carve out the final test set
    train_val_df, test_df = train_test_split(
        df,
        test_size=test_size,
        stratify=y,
        random_state=random_state
    )
    
    # Step 2: Carve validation set out of the remaining train_val partition
    # Relative validation ratio = val_size / (train_size + val_size)
    relative_val_size = val_size / (train_size + val_size)
    y_train_val = train_val_df[target_col]
    
    train_df, val_df = train_test_split(
        train_val_df,
        test_size=relative_val_size,
        stratify=y_train_val,
        random_state=random_state
    )
    
    return train_df, val_df, test_df
```

#### Line-by-Line Mechanics
- `relative_val_size = val_size / (train_size + val_size)`: Accurately adjusts the secondary split ratio (e.g., `0.15 / 0.85 ≈ 0.1765`) so that the resulting validation set comprises exactly 15% of the original population.
- `stratify=y` and `stratify=y_train_val`: Preserves the 80/20 class ratio across all three subsets.

#### Automated Test Suite
```python
assert len(tr) == 70
assert len(va) == 15
assert len(te) == 15
assert tr["target"].sum() == 14  # 20% of 70
assert va["target"].sum() == 3   # 20% of 15
assert te["target"].sum() == 3   # 20% of 15
```

---

### Challenge 05: Safe Hyperparameter Tuning with GridSearchCV and Pipeline

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Hyperparameter Search Hygiene |
| **Core Skills** | `GridSearchCV`, `Pipeline`, `StandardScaler`, `LogisticRegression` |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage), Step 4 outlines that hyperparameter tuning must be executed strictly on the training partition using cross-validation, keeping the final holdout test set completely separate.

Write a function named `tune_pipeline_safely` that accepts `X_train`, `y_train`, `X_test`, `y_test`, wraps scaling and logistic regression inside a `Pipeline`, searches regularization parameter `C` across `[0.01, 0.1, 1.0, 10.0]` using 5-fold `StratifiedKFold`, and returns the best parameter, best validation score, and true test score.

#### Function Signature
```python
def tune_pipeline_safely(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    c_values: list[float] = [0.01, 0.1, 1.0, 10.0]
) -> dict[str, object]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`.
2. Preprocessing scaling must occur inside the pipeline step named `"scaler"`.
3. In `GridSearchCV`, tune parameter `'model__C'`.
4. Return a dictionary containing `"best_C"`, `"best_cv_score"`, and `"test_score"`.

#### Starter Template
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, GridSearchCV

def tune_pipeline_safely(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    c_values: list[float] = [0.01, 0.1, 1.0, 10.0]
) -> dict[str, object]:
    # TODO: Build Pipeline
    # TODO: Set up StratifiedKFold
    # TODO: Run GridSearchCV on X_train and y_train
    # TODO: Evaluate search.best_estimator_ on X_test and y_test
    pass
```

#### Test Scenario & Verification
```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

raw_data = load_breast_cancer()
df_x = pd.DataFrame(raw_data.data, columns=raw_data.feature_names)
s_y = pd.Series(raw_data.target)
X_tr, X_te, y_tr, y_te = train_test_split(df_x, s_y, test_size=0.2, random_state=42, stratify=s_y)

res = tune_pipeline_safely(X_tr, y_tr, X_te, y_te)
print("GridSearchCV results:", res)
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, GridSearchCV

def tune_pipeline_safely(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    c_values: list[float] = [0.01, 0.1, 1.0, 10.0]
) -> dict[str, object]:
    pipe = Pipeline(steps=[
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000, random_state=42))
    ])
    
    param_grid = {"model__C": c_values}
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    
    search = GridSearchCV(
        estimator=pipe,
        param_grid=param_grid,
        cv=skf,
        scoring="accuracy",
        refit=True
    )
    
    search.fit(X_train, y_train)
    best_pipe = search.best_estimator_
    test_score = float(best_pipe.score(X_test, y_test))
    
    return {
        "best_C": float(search.best_params_["model__C"]),
        "best_cv_score": round(float(search.best_score_), 4),
        "test_score": round(test_score, 4)
    }
```

#### Line-by-Line Mechanics
- `param_grid = {'model__C': c_values}`: Scikit-Learn's double-underscore convention routes parameter `C` into the `'model'` pipeline step.
- `search.fit(X_train, y_train)`: Fits strictly on training folds; test data is never observed.
- `refit=True`: Automatically retrains the optimal hyperparameter on the entire training set.
- `test_score = float(best_pipe.score(X_test, y_test))`: Evaluates holdout test data exactly once.

#### Automated Test Suite
```python
assert isinstance(res, dict)
assert res["best_C"] in [0.01, 0.1, 1.0, 10.0]
assert 0.90 <= res["best_cv_score"] <= 1.0
assert 0.90 <= res["test_score"] <= 1.0
```

---

### Challenge 06: Model Persistence & Single-Sample 2D Prediction Service

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Serialization & Production Serving |
| **Core Skills** | `joblib`, 2D matrix shape enforcement, inference packaging |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage), Section 2 notes that Scikit-Learn models expect 2D matrices of shape `(n_samples, n_features)`. Passing a 1D vector or dictionary raises a dimensional `ValueError`.

Write a prediction service class named `PatientPredictorService` with methods:
1. `save_service(self, filepath: str)`: Saves the fitted pipeline via `joblib.dump`.
2. `load_service(filepath: str)`: Class method to reload the fitted pipeline via `joblib.load`.
3. `predict_patient(self, patient_dict: dict[str, float])`: Accepts a single patient's feature dictionary, converts it to a 2D single-row DataFrame matching training feature columns, and returns the predicted integer class.

#### Function Signature
```python
class PatientPredictorService:
    def __init__(self, fitted_pipeline, feature_names: list[str]):
        ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`.
2. Use `joblib` for serialization.
3. `predict_patient` must accept a standard Python dictionary and return an integer (`0` or `1`).

#### Starter Template
```python
import joblib
import pandas as pd

class PatientPredictorService:
    def __init__(self, fitted_pipeline, feature_names: list[str]):
        self.pipeline = fitted_pipeline
        self.feature_names = feature_names
        
    def save_service(self, filepath: str) -> None:
        # TODO: Save self via joblib.dump
        pass
        
    @classmethod
    def load_service(cls, filepath: str):
        # TODO: Load and return service via joblib.load
        pass
        
    def predict_patient(self, patient_dict: dict[str, float]) -> int:
        # TODO: Convert patient_dict to 2D DataFrame with self.feature_names
        # TODO: Call self.pipeline.predict() and return integer
        pass
```

#### Test Scenario & Verification
```python
import tempfile
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

features = ["age", "los", "prior_visits"]
X_mock = pd.DataFrame({"age": [20, 60], "los": [1, 10], "prior_visits": [0, 4]})
y_mock = pd.Series([0, 1])
pipe = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression())])
pipe.fit(X_mock, y_mock)

service = PatientPredictorService(pipe, features)
with tempfile.NamedTemporaryFile(suffix=".pkl", delete=False) as tmp:
    service.save_service(tmp.name)
    loaded = PatientPredictorService.load_service(tmp.name)
    pred = loaded.predict_patient({"age": 65, "los": 12, "prior_visits": 5})
    print("Predicted class:", pred)
```

#### Verified Reference Solution
```python
import joblib
import pandas as pd

class PatientPredictorService:
    def __init__(self, fitted_pipeline, feature_names: list[str]):
        self.pipeline = fitted_pipeline
        self.feature_names = feature_names
        
    def save_service(self, filepath: str) -> None:
        joblib.dump(self, filepath)
        
    @classmethod
    def load_service(cls, filepath: str):
        obj = joblib.load(filepath)
        if not isinstance(obj, cls):
            raise TypeError("Loaded artifact is not an instance of PatientPredictorService")
        return obj
        
    def predict_patient(self, patient_dict: dict[str, float]) -> int:
        # Enforce exact column order and 2D DataFrame shape (1, n_features)
        row_data = {col: [patient_dict[col]] for col in self.feature_names}
        sample_df = pd.DataFrame(row_data)
        
        preds = self.pipeline.predict(sample_df)
        return int(preds[0])
```

#### Line-by-Line Mechanics
- `joblib.dump(self, filepath)`: Persists the complete service object, embedding feature column names and pipeline transformers atomically.
- `row_data = {col: [patient_dict[col]] for col in self.feature_names}`: Formats single record as a dictionary of lists, guaranteeing 2D DataFrame construction without NumPy `.reshape(1, -1)`.
- `return int(preds[0])`: Casts Scikit-Learn scalar output to native Python integer.

#### Automated Test Suite
```python
assert pred in [0, 1]
pred_young = loaded.predict_patient({"age": 22, "los": 1, "prior_visits": 0})
assert pred_young in [0, 1]
```

---

### Challenge 07: Random Forest Greedy Feature Selector for Logistic Regression

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Hybrid Feature Selection |
| **Core Skills** | `RandomForestClassifier.feature_importances_`, feature selection, `LogisticRegression` |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage), Section 2 details a practical shortcut: train a Random Forest on all features, extract the top `K` variables by Mean Decrease in Gini, and build an explainable Logistic Regression using only those `K` features.

Write a function named `rf_feature_selection_for_logistic` that fits a Random Forest, identifies the top `K` most important features, and trains a Logistic Regression exclusively on those features.

#### Function Signature
```python
def rf_feature_selection_for_logistic(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    top_k: int = 4
) -> tuple[list[str], float]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`.
2. Use Python's built-in `sorted()` or Pandas sorting to rank importances.
3. Return `(selected_features, test_accuracy)`.

#### Starter Template
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

def rf_feature_selection_for_logistic(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    top_k: int = 4
) -> tuple[list[str], float]:
    # TODO: Fit Random Forest on X_train
    # TODO: Rank features by feature_importances_
    # TODO: Fit Pipeline(StandardScaler, LogisticRegression) on top_k features
    # TODO: Return top_k feature names and test accuracy
    pass
```

#### Test Scenario & Verification
```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

cancer = load_breast_cancer()
X_df = pd.DataFrame(cancer.data, columns=cancer.feature_names)
y_s = pd.Series(cancer.target)
X_tr, X_te, y_tr, y_te = train_test_split(X_df, y_s, test_size=0.2, random_state=42, stratify=y_s)

top_feats, acc = rf_feature_selection_for_logistic(X_tr, y_tr, X_te, y_te, top_k=4)
print("Top 4 features:", top_feats)
print("Logistic Regression test accuracy:", acc)
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

def rf_feature_selection_for_logistic(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame, 
    y_test: pd.Series, 
    top_k: int = 4
) -> tuple[list[str], float]:
    rf = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
    rf.fit(X_train, y_train)
    
    feature_names = list(X_train.columns)
    importances = [float(imp) for imp in rf.feature_importances_]
    
    # Pair and sort descending
    feat_imp_pairs = list(zip(feature_names, importances))
    feat_imp_pairs.sort(key=lambda pair: pair[1], reverse=True)
    
    selected_features = [pair[0] for pair in feat_imp_pairs[:top_k]]
    
    # Fit explainable Logistic Regression on selected subset
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(random_state=42))
    ])
    pipe.fit(X_train[selected_features], y_train)
    test_acc = float(pipe.score(X_test[selected_features], y_test))
    
    return selected_features, round(test_acc, 4)
```

#### Line-by-Line Mechanics
- `rf.fit(X_train, y_train)`: Computes Mean Decrease in Gini strictly within the training set.
- `feat_imp_pairs.sort(key=lambda pair: pair[1], reverse=True)`: Pure-Python sorting of feature importances.
- `pipe.fit(X_train[selected_features], y_train)`: Evaluates a transparent linear model using only the top `K` predictors.

#### Automated Test Suite
```python
assert len(top_feats) == 4
assert isinstance(top_feats[0], str)
assert acc >= 0.90
```

---

### Challenge 08: Fold Class Distribution Auditor

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Cross-Validation Distribution Diagnostics |
| **Core Skills** | `KFold`, `StratifiedKFold`, class balance auditing |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage), Cell 4 of `Cross_validation.ipynb` demonstrates that plain `KFold` creates test folds with varying class balances.

Write a function named `audit_fold_stratification` that inspects fold distributions for both `KFold` and `StratifiedKFold` and reports the maximum absolute deviation from the true population positive rate across all folds.

#### Function Signature
```python
def audit_fold_stratification(
    df: pd.DataFrame, 
    target_col: str, 
    n_splits: int = 5, 
    random_state: int = 42
) -> dict[str, float]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`.
2. Return a dictionary containing `"population_rate"`, `"kfold_max_deviation"`, and `"skf_max_deviation"`.
3. Round all values to 4 decimal places.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import KFold, StratifiedKFold

def audit_fold_stratification(
    df: pd.DataFrame, 
    target_col: str, 
    n_splits: int = 5, 
    random_state: int = 42
) -> dict[str, float]:
    # TODO: Calculate population positive rate
    # TODO: Loop over KFold splits and calculate max deviation
    # TODO: Loop over StratifiedKFold splits and calculate max deviation
    # TODO: Return summary dictionary
    pass
```

#### Test Scenario & Verification
```python
# 100 rows with 10% positive class (imbalanced)
df_imb = pd.DataFrame({"feat": range(100), "target": [1] * 10 + [0] * 90})
audit_res = audit_fold_stratification(df_imb, "target", n_splits=5, random_state=42)
print("Stratification Audit:", audit_res)
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.model_selection import KFold, StratifiedKFold

def audit_fold_stratification(
    df: pd.DataFrame, 
    target_col: str, 
    n_splits: int = 5, 
    random_state: int = 42
) -> dict[str, float]:
    y = df[target_col]
    pop_rate = float(y.mean())
    
    # Audit KFold
    kf = KFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    kf_devs = []
    for _, test_idx in kf.split(df, y):
        fold_y = y.iloc[test_idx]
        fold_rate = float(fold_y.mean())
        kf_devs.append(abs(fold_rate - pop_rate))
    kfold_max_dev = max(kf_devs)
    
    # Audit StratifiedKFold
    skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=random_state)
    skf_devs = []
    for _, test_idx in skf.split(df, y):
        fold_y = y.iloc[test_idx]
        fold_rate = float(fold_y.mean())
        skf_devs.append(abs(fold_rate - pop_rate))
    skf_max_dev = max(skf_devs)
    
    return {
        "population_rate": round(pop_rate, 4),
        "kfold_max_deviation": round(kfold_max_dev, 4),
        "skf_max_deviation": round(skf_max_dev, 4)
    }
```

#### Line-by-Line Mechanics
- `pop_rate = float(y.mean())`: Computes true dataset base rate.
- `kf_devs.append(abs(fold_rate - pop_rate))`: Tracks deviation in plain K-Fold.
- `skf_devs.append(...)`: Shows that StratifiedKFold enforces near-zero deviation.

#### Automated Test Suite
```python
assert audit_res["population_rate"] == 0.10
assert audit_res["skf_max_deviation"] <= audit_res["kfold_max_deviation"]
```

---

### Challenge 09: Chronological Train-Validation Splitter (Zero Random Shuffling)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Temporal Leakage Prevention |
| **Core Skills** | Chronological ordering, time-series partitioning |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage), Section 3 emphasizes that temporal problems (such as churn next month or financial defaults) must never use random shuffling.

Write a function named `chronological_train_test_split` that sorts data by a specified date column and splits it sequentially so that all training observations strictly precede all test observations in time.

#### Function Signature
```python
def chronological_train_test_split(
    df: pd.DataFrame, 
    date_col: str, 
    train_ratio: float = 0.8
) -> tuple[pd.DataFrame, pd.DataFrame]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`.
2. Do NOT use `train_test_split(shuffle=True)`.
3. Verify that `max(train_df[date_col]) <= min(test_df[date_col])`.

#### Starter Template
```python
import pandas as pd

def chronological_train_test_split(
    df: pd.DataFrame, 
    date_col: str, 
    train_ratio: float = 0.8
) -> tuple[pd.DataFrame, pd.DataFrame]:
    # TODO: Sort DataFrame by date_col
    # TODO: Compute integer cutoff index
    # TODO: Slice train and test partitions
    # TODO: Return (train_df, test_df)
    pass
```

#### Test Scenario & Verification
```python
df_temporal = pd.DataFrame({
    "date": pd.date_range("2026-01-01", periods=10, freq="D"),
    "sales": [100 + i * 5 for i in range(10)]
}).sample(frac=1.0, random_state=42) # Shuffle input order

tr_t, te_t = chronological_train_test_split(df_temporal, "date", 0.8)
print("Train date range:", tr_t["date"].min(), "to", tr_t["date"].max())
print("Test date range:", te_t["date"].min(), "to", te_t["date"].max())
```

#### Verified Reference Solution
```python
import pandas as pd

def chronological_train_test_split(
    df: pd.DataFrame, 
    date_col: str, 
    train_ratio: float = 0.8
) -> tuple[pd.DataFrame, pd.DataFrame]:
    # Sort strictly ascending
    sorted_df = df.sort_values(by=date_col).reset_index(drop=True)
    
    n_total = len(sorted_df)
    split_idx = int(n_total * train_ratio)
    
    train_df = sorted_df.iloc[:split_idx].copy()
    test_df = sorted_df.iloc[split_idx:].copy()
    
    return train_df, test_df
```

#### Line-by-Line Mechanics
- `sorted_df = df.sort_values(by=date_col)`: Enforces temporal ordering.
- `split_idx = int(n_total * train_ratio)`: Calculates chronological split cutoff.
- `train_df = sorted_df.iloc[:split_idx]`: Guarantees past records train the model to predict future records.

#### Automated Test Suite
```python
assert len(tr_t) == 8
assert len(te_t) == 2
assert tr_t["date"].max() < te_t["date"].min()
```

---

### Challenge 10: Leakage-Safe Mixed-Type ColumnTransformer Pipeline

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Heterogeneous Pipeline Engineering |
| **Core Skills** | `ColumnTransformer`, `StandardScaler`, `OneHotEncoder`, `cross_val_score` |

#### Problem Statement
In [Session 23](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage), Section 2 notes that realistic tabular data contains both continuous numeric variables and text categorical variables.

Write a function named `build_mixed_type_pipeline` that creates a `ColumnTransformer` (applying `StandardScaler` to numeric features and `OneHotEncoder(handle_unknown='ignore', sparse_output=False)` to categorical features), chains it with `LogisticRegression()`, and evaluates 5-fold cross-validation.

#### Function Signature
```python
def build_mixed_type_pipeline(
    df: pd.DataFrame, 
    num_cols: list[str], 
    cat_cols: list[str], 
    target_col: str
) -> dict[str, float]:
    ...
```

#### Constraints
1. **Zero NumPy**: Do NOT import or use `numpy`.
2. Use `sklearn.compose.ColumnTransformer`.
3. Return dictionary with `"mean_accuracy"` and `"std_accuracy"` rounded to 4 decimals.

#### Starter Template
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import StratifiedKFold, cross_val_score
import statistics

def build_mixed_type_pipeline(
    df: pd.DataFrame, 
    num_cols: list[str], 
    cat_cols: list[str], 
    target_col: str
) -> dict[str, float]:
    # TODO: Build ColumnTransformer
    # TODO: Build Pipeline
    # TODO: Run cross_val_score with StratifiedKFold
    # TODO: Return mean and std
    pass
```

#### Test Scenario & Verification
```python
df_mixed = pd.DataFrame({
    "age": [25, 45, 60, 35, 50, 23, 52, 40, 31, 62],
    "income": [30000, 75000, 110000, 60000, 95000, 28000, 98000, 70000, 52000, 120000],
    "dept": ["IT", "HR", "Exec", "IT", "Sales", "HR", "Sales", "IT", "HR", "Exec"],
    "target": [0, 1, 1, 0, 1, 0, 1, 0, 0, 1]
})
mixed_res = build_mixed_type_pipeline(df_mixed, ["age", "income"], ["dept"], "target")
print("Mixed Pipeline Result:", mixed_res)
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import StratifiedKFold, cross_val_score
import statistics

def build_mixed_type_pipeline(
    df: pd.DataFrame, 
    num_cols: list[str], 
    cat_cols: list[str], 
    target_col: str
) -> dict[str, float]:
    X = df[num_cols + cat_cols]
    y = df[target_col]
    
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_cols)
        ]
    )
    
    full_pipe = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("model", LogisticRegression(random_state=42))
    ])
    
    skf = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)
    scores = cross_val_score(full_pipe, X, y, cv=skf, scoring="accuracy")
    
    scores_list = [float(s) for s in scores]
    mean_val = statistics.mean(scores_list)
    std_val = statistics.stdev(scores_list) if len(scores_list) > 1 else 0.0
    
    return {
        "mean_accuracy": round(mean_val, 4),
        "std_accuracy": round(std_val, 4)
    }
```

#### Line-by-Line Mechanics
- `ColumnTransformer(transformers=[...])`: Applies branch-specific transformations to respective columns.
- `handle_unknown="ignore"`: Prevents runtime crashes when test folds encounter categorical levels unseen in training.
- `full_pipe = Pipeline(...)`: Unifies feature preprocessing and model fitting, eliminating mixed-data leakage.

#### Automated Test Suite
```python
assert isinstance(mixed_res, dict)
assert "mean_accuracy" in mixed_res and "std_accuracy" in mixed_res
assert 0.0 <= mixed_res["mean_accuracy"] <= 1.0
```
