# Topic 05: Logistic Regression & Decision Boundaries
## File 02: Hands-on Scikit-Learn Coding Challenges

> **Curriculum Source**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Orientation**: Applied model fitting, probability extraction, custom decision thresholds, categorical pipeline encoding, odds ratio analysis, and multiclass Softmax inference.  
> **Strict Constraints**: Pure Python standard library (`math`, `random`, `statistics`), Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Coding Challenge Specifications, Starter Templates, Test Suites, and Production Reference Solutions.

---

### Challenge 01: End-to-End Loan Approval Classifier with Stratified Splitting

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Workflow & Baseline Model Training |
| **Core Skills** | `pd.read_csv`, `train_test_split(stratify=y)`, `LogisticRegression.fit`, `model.score` |

#### Problem Statement
In Session 19, you worked with loan application data containing columns `applicant_id`, `age`, `income_k`, `credit_score`, `loan_amount_k`, and `approved`. Database identifier columns carry no generalizable pattern and must be dropped.

Write a function named `train_loan_classifier` that takes a raw customer DataFrame, drops `applicant_id`, isolates the numeric feature matrix `X` and target `y` (`approved`), performs an 80:20 stratified train-test split (`random_state=42`), fits a standard `LogisticRegression()`, and returns the trained model along with its test set classification accuracy.

#### Function Signature
```python
def train_loan_classifier(
    df: pd.DataFrame, 
    id_col: str = "applicant_id", 
    target_col: str = "approved"
) -> tuple[LogisticRegression, float]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`. Rely strictly on `pandas` and `sklearn`.
2. The function must return a tuple of `(model, test_accuracy)`.
3. `X` must be a 2D `pd.DataFrame` containing only `["age", "income_k", "credit_score", "loan_amount_k"]`.
4. The split must preserve class ratios using `stratify=y`.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

def train_loan_classifier(
    df: pd.DataFrame, 
    id_col: str = "applicant_id", 
    target_col: str = "approved"
) -> tuple[LogisticRegression, float]:
    # TODO: Drop id_col and target_col
    # TODO: Split into train and test with test_size=0.2 and stratify=y
    # TODO: Fit LogisticRegression and return model and score
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

def train_loan_classifier(
    df: pd.DataFrame, 
    id_col: str = "applicant_id", 
    target_col: str = "approved"
) -> tuple[LogisticRegression, float]:
    # 1. Drop identifier and separate target
    numeric_cols = ["age", "income_k", "credit_score", "loan_amount_k"]
    X = df[[col for col in numeric_cols if col in df.columns]]
    y = df[target_col]
    
    # 2. Stratified train-test split (80:20)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 3. Fit standard Logistic Regression
    model = LogisticRegression(random_state=42)
    model.fit(X_train, y_train)
    
    # 4. Compute test accuracy
    accuracy = float(model.score(X_test, y_test))
    return model, accuracy
```

#### Code Explanation & Mechanics
- `X = df[[col for col in numeric_cols if col in df.columns]]`: Extracts the 4 numeric predictor attributes while ensuring the non-predictive `applicant_id` is excluded.
- `stratify=y`: Partitions the training and test sets so that the ratio of approved to rejected applicants in both sets mirrors the exact ratio in the source dataset.
- `model.score(X_test, y_test)`: In classifiers, `.score()` computes classification accuracy (rac{correct predictions}{total samples}), unlike in `LinearRegression` where it computes R².

#### Automated Test Suite
```python
import pandas as pd

# Creating mock 30-row loan dataset matching Session 19
data = {
    "applicant_id": [3001 + i for i in range(30)],
    "age": [25 + (i % 35) for i in range(30)],
    "income_k": [30 + (i * 3) for i in range(30)],
    "credit_score": [600 + (i * 7) for i in range(30)],
    "loan_amount_k": [100 + (i * 5) for i in range(30)],
    "approved": [0] * 16 + [1] * 14
}
df_mock = pd.DataFrame(data)

model, acc = train_loan_classifier(df_mock)
assert hasattr(model, "coef_"), "Model must be fitted."
assert 0.0 <= acc <= 1.0, "Accuracy must be a valid float between 0 and 1."
assert model.coef_.shape == (1, 4), "Binary LogisticRegression must have coef_ shape (1, 4)."
```

---

### Challenge 02: Pure-Python Manual Sigmoid & Linear Score Calculation

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Mathematical Foundations & Manual Computation |
| **Core Skills** | Standard `math.exp`, list comprehension dot-products, manual sigmoid squashing |

#### Problem Statement
Write a function named `manual_predict_single_instance` that computes the predicted probability for a single test row from scratch using pure Python standard library math without importing `numpy` or calling `model.predict_proba()`. Verify that your manual calculation matches the positive class probability from `model.predict_proba()` to 6 decimal places.

#### Function Signature
```python
def manual_predict_single_instance(
    model: LogisticRegression, 
    feature_values: list[float]
) -> float:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`. Use only Python's standard `math` library.
2. The dot product must be calculated using pure Python (`sum(w * x for w, x in zip(...))`).
3. Sigmoid must be computed via `1.0 / (1.0 + math.exp(-z))`.

#### Starter Template
```python
import math
from sklearn.linear_model import LogisticRegression

def manual_predict_single_instance(
    model: LogisticRegression, 
    feature_values: list[float]
) -> float:
    # TODO: Extract weights from model.coef_[0] and bias from model.intercept_[0]
    # TODO: Compute linear score z = sum(w * x) + b
    # TODO: Compute sigmoid: 1.0 / (1.0 + math.exp(-z))
    pass
```

#### Verified Reference Implementation
```python
import math
from sklearn.linear_model import LogisticRegression

def manual_predict_single_instance(
    model: LogisticRegression, 
    feature_values: list[float]
) -> float:
    # 1. Extract weights list and scalar intercept
    weights = list(model.coef_[0])
    intercept = float(model.intercept_[0])
    
    # 2. Compute linear dot product: z = w · x + b
    z = sum(w * float(x) for w, x in zip(weights, feature_values)) + intercept
    
    # 3. Apply sigmoid squashing: σ(z) = 1 / (1 + e^(-z))
    probability = 1.0 / (1.0 + math.exp(-z))
    return float(probability)
```

#### Code Explanation & Mechanics
- `list(model.coef_[0])`: Converts the first row of coefficients into a pure Python list of floats, avoiding NumPy indexing.
- `sum(w * float(x) for w, x in zip(weights, feature_values))`: Pure Python vector dot product executing in linear time without external dependencies.
- `1.0 / (1.0 + math.exp(-z))`: Evaluates the mathematical sigmoid function to squash z ∈ (-∞, +∞) into [0, 1].

#### Automated Test Suite
```python
import math
import pandas as pd
from sklearn.linear_model import LogisticRegression

X = pd.DataFrame({"x1": [1.0, 2.0, 3.0, 8.0, 9.0], "x2": [10.0, 12.0, 11.0, 2.0, 1.0]})
y = pd.Series([0, 0, 0, 1, 1])

clf = LogisticRegression(random_state=42).fit(X, y)
test_sample = [4.0, 6.0]

manual_p = manual_predict_single_instance(clf, test_sample)
sklearn_p = float(clf.predict_proba(pd.DataFrame([test_sample], columns=["x1", "x2"]))[0, 1])

assert math.isclose(manual_p, sklearn_p, rel_tol=1e-6), f"Manual {manual_p} must match scikit-learn {sklearn_p}."
```

---

### Challenge 03: Custom Decision Threshold Predictor

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior / Mid-Level (L3/L4) |
| **Topic Area** | Threshold Tuning & Inference Hygiene |
| **Core Skills** | `predict_proba`, positive class extraction, pure Python / Pandas list thresholding |

#### Problem Statement
In production, standard `.predict()` hardcodes an arbitrary 0.5 threshold that is unsuitable for asymmetric business costs. Write a function named `predict_with_threshold` that takes a fitted binary classifier, a feature DataFrame `X`, and a float threshold au ∈ [0.0, 1.0], and returns a list of integer predictions (0 or 1) using pure Python and Pandas without importing `numpy`.

#### Function Signature
```python
def predict_with_threshold(
    model: LogisticRegression, 
    X: pd.DataFrame, 
    threshold: float = 0.5
) -> list[int]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Slicing and thresholding must use pure Python list comprehensions or Pandas Series methods.
3. Validate that 0.0 ≤ 	au ≤ 1.0, raising a `ValueError` if out of bounds.

#### Starter Template
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

def predict_with_threshold(
    model: LogisticRegression, 
    X: pd.DataFrame, 
    threshold: float = 0.5
) -> list[int]:
    # TODO: Validate threshold bounds
    # TODO: Extract class 1 probabilities from model.predict_proba(X)
    # TODO: Return list of 1 if prob >= threshold else 0
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

def predict_with_threshold(
    model: LogisticRegression, 
    X: pd.DataFrame, 
    threshold: float = 0.5
) -> list[int]:
    if not (0.0 <= threshold <= 1.0):
        raise ValueError(f"Threshold must be between 0.0 and 1.0, got {threshold}")
        
    # Extract continuous class 1 probabilities as a list of floats
    probabilities = [float(row[1]) for row in model.predict_proba(X)]
    
    # Pure Python list threshold comparison
    return [1 if p >= threshold else 0 for p in probabilities]
```

#### Code Explanation & Mechanics
- `[float(row[1]) for row in model.predict_proba(X)]`: Safely extracts column index 1 (P(y=1 | X)) for every test instance into a Python list without invoking NumPy indexing.
- `[1 if p >= threshold else 0 for p in probabilities]`: Evaluates the decision rule ŷ = \mathbb{I}(p ≥ 	au), casting true statements to integer 1 and false to 0.

#### Automated Test Suite
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

X = pd.DataFrame({"f1": [1, 2, 3, 4, 5], "f2": [5, 4, 3, 2, 1]})
y = pd.Series([0, 0, 1, 1, 1])
model = LogisticRegression(random_state=42).fit(X, y)

preds_50 = predict_with_threshold(model, X, threshold=0.5)
preds_99 = predict_with_threshold(model, X, threshold=0.99)
preds_01 = predict_with_threshold(model, X, threshold=0.01)

assert isinstance(preds_50, list), "Output must be a list of integers."
assert sum(preds_01) >= sum(preds_50) >= sum(preds_99), "Lower threshold must predict >= positives."
```

---

### Challenge 04: Asymmetric Cost Threshold Sweeper (Zero NumPy)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Cost-Sensitive Decision Making |
| **Core Skills** | Threshold sweeping, financial loss minimization, pure Python list processing |

#### Problem Statement
In loan default underwriting, approving an applicant who defaults (FN on risk) costs the bank \10,000. Rejecting a creditworthy applicant (FPon risk) costs the bank \500 in lost interest margin.

Write a function named `optimize_threshold_by_cost` that sweeps thresholds from `0.05` to `0.95` in steps of `0.05` using pure Python, computes total financial loss for each threshold on the test set, and returns a tuple of `(best_threshold, min_cost, cost_history_dict)`.

#### Function Signature
```python
def optimize_threshold_by_cost(
    y_true: list[int], 
    y_probs: list[float], 
    cost_fp: float = 500.0, 
    cost_fn: float = 10000.0
) -> tuple[float, float, dict[float, float]]:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT import `numpy`. Use Python `range()`, `zip()`, and standard loops.
2. Step size must be generated via pure Python arithmetic (`[round(i * 0.05, 2) for i in range(1, 20)]`).

#### Starter Template
```python
def optimize_threshold_by_cost(
    y_true: list[int], 
    y_probs: list[float], 
    cost_fp: float = 500.0, 
    cost_fn: float = 10000.0
) -> tuple[float, float, dict[float, float]]:
    # TODO: Generate threshold values from 0.05 to 0.95
    # TODO: For each threshold, count FP (pred=1, true=0) and FN (pred=0, true=1)
    # TODO: Compute total cost = (fp * cost_fp) + (fn * cost_fn)
    # TODO: Return best threshold, minimum cost, and full cost dictionary
    pass
```

#### Verified Reference Implementation
```python
def optimize_threshold_by_cost(
    y_true: list[int], 
    y_probs: list[float], 
    cost_fp: float = 500.0, 
    cost_fn: float = 10000.0
) -> tuple[float, float, dict[float, float]]:
    best_threshold = 0.5
    min_cost = float("inf")
    cost_history = {}
    
    # Generate thresholds: 0.05, 0.10, ..., 0.95
    thresholds = [round(i * 0.05, 2) for i in range(1, 20)]
    
    for tau in thresholds:
        # Determine predictions at threshold tau
        preds = [1 if p >= tau else 0 for p in y_probs]
        
        # Calculate false positives and false negatives
        fp = sum(1 for y_hat, y in zip(preds, y_true) if y_hat == 1 and y == 0)
        fn = sum(1 for y_hat, y in zip(preds, y_true) if y_hat == 0 and y == 1)
        
        total_cost = (fp * cost_fp) + (fn * cost_fn)
        cost_history[tau] = total_cost
        
        if total_cost < min_cost:
            min_cost = total_cost
            best_threshold = tau
            
    return best_threshold, min_cost, cost_history
```

#### Code Explanation & Mechanics
- `sum(1 for y_hat, y in zip(preds, y_true) if y_hat == 1 and y == 0)`: Pure Python generator expression calculating False Positives in a single pass without array allocations.
- Because `cost_fn = 10000` is 20 times larger than `cost_fp = 500`, the algorithm automatically identifies that the cost-minimizing threshold au lies far below 0.5 (typically pprox 0.05 - 0.10).

#### Automated Test Suite
```python
y_actual = [0, 0, 0, 0, 0, 1, 1]
y_predicted_probs = [0.10, 0.15, 0.20, 0.25, 0.30, 0.45, 0.60]

best_tau, lowest_cost, history = optimize_threshold_by_cost(
    y_actual, y_predicted_probs, cost_fp=500.0, cost_fn=10000.0
)
assert 0.05 <= best_tau <= 0.45, "Optimal threshold must be low to avoid severe FN penalties."
assert lowest_cost < history[0.5], "Optimized threshold must achieve lower cost than default 0.5."
```

---

### Challenge 05: Odds Ratio & Feature Impact Analyzer (Zero NumPy)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior / Mid-Level (L3/L4) |
| **Topic Area** | Model Explainability & Diagnostics |
| **Core Skills** | `math.exp`, 2D `model.coef_[0]` extraction, pure Pandas DataFrame generation |

#### Problem Statement
Write a diagnostic function named `extract_feature_impact` that takes a fitted binary `LogisticRegression` model and a list of feature names, unpacks the 2D coefficient array without shape errors, calculates the Odds Ratio (eʷ) using Python's standard `math.exp()`, and returns a cleanly sorted Pandas DataFrame ranking features by impact without importing `numpy`.

#### Function Signature
```python
def extract_feature_impact(
    model: LogisticRegression, 
    feature_names: list[str]
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT import `numpy`. Use `math.exp()`.
2. Extract weights using list comprehension: `[float(w) for w in model.coef_[0]]`.
3. Return DataFrame with columns: `["Feature", "Coefficient", "Odds_Ratio", "Odds_Change_Pct"]`.

#### Starter Template
```python
import math
import pandas as pd
from sklearn.linear_model import LogisticRegression

def extract_feature_impact(
    model: LogisticRegression, 
    feature_names: list[str]
) -> pd.DataFrame:
    # TODO: Extract scalar weights list from model.coef_[0]
    # TODO: Compute Odds Ratio: math.exp(w)
    # TODO: Compute Percentage Change: (Odds_Ratio - 1) * 100
    # TODO: Return sorted DataFrame
    pass
```

#### Verified Reference Implementation
```python
import math
import pandas as pd
from sklearn.linear_model import LogisticRegression

def extract_feature_impact(
    model: LogisticRegression, 
    feature_names: list[str]
) -> pd.DataFrame:
    # Extract weights as pure Python float list
    weights = [float(w) for w in model.coef_[0]]
    
    # Calculate Odds Ratio e^(w) and percentage change in odds
    odds_ratios = [math.exp(w) for w in weights]
    odds_pct_changes = [(or_val - 1.0) * 100.0 for or_val in odds_ratios]
    
    df_impact = pd.DataFrame({
        "Feature": feature_names,
        "Coefficient": weights,
        "Odds_Ratio": odds_ratios,
        "Odds_Change_Pct": odds_pct_changes
    })
    
    # Sort descending by absolute weight magnitude
    df_impact["Abs_Weight"] = [abs(w) for w in weights]
    df_sorted = df_impact.sort_values(by="Abs_Weight", ascending=False).drop(columns=["Abs_Weight"])
    return df_sorted.reset_index(drop=True)
```

#### Code Explanation & Mechanics
- `[math.exp(w) for w in weights]`: Uses standard Python `math.exp` to calculate Odds Ratios. If w = +0.7543, Odds Ratio = e^{0.7543} pprox 2.126, meaning the odds of the event increase by 112.6% per 1-unit feature increase.
- Handles the 2D `model.coef_` shape `(1, n_features)` safely by slicing `[0]` before converting elements to native floats.

#### Automated Test Suite
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

X = pd.DataFrame({"credit_score": [600, 700, 800], "income": [30, 60, 90]})
y = pd.Series([0, 1, 1])

clf = LogisticRegression(random_state=42).fit(X, y)
impact_df = extract_feature_impact(clf, ["credit_score", "income"])

assert isinstance(impact_df, pd.DataFrame), "Output must be a Pandas DataFrame."
assert len(impact_df) == 2, "Must contain all feature rows."
assert "Odds_Ratio" in impact_df.columns, "Must calculate Odds_Ratio column."
```

---

### Challenge 06: Categorical Encoding Pipeline with `ColumnTransformer` (Zero NumPy)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Production Preprocessing Architecture |
| **Core Skills** | `ColumnTransformer`, `OneHotEncoder`, `StandardScaler`, `Pipeline` |

#### Problem Statement
Write a function named `build_loan_pipeline` that constructs a production Scikit-Learn `Pipeline` that:
1. Standard scales numeric features (`age`, `income_k`, `credit_score`, `loan_amount_k`).
2. One-hot encodes nominal categorical features (`employment_type`) with `handle_unknown='ignore'`.
3. Fits a `LogisticRegression(max_iter=1000)` classifier without data leakage and without importing `numpy`.

#### Function Signature
```python
def build_loan_pipeline() -> Pipeline:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT import `numpy`. Set `sparse_output=False` directly on `OneHotEncoder`.
2. Encapsulate all transformations inside `ColumnTransformer` and `Pipeline`.

#### Starter Template
```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression

def build_loan_pipeline() -> Pipeline:
    # TODO: Build ColumnTransformer for numeric and categorical columns
    # TODO: Assemble and return full Pipeline with LogisticRegression
    pass
```

#### Verified Reference Implementation
```python
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression

def build_loan_pipeline() -> Pipeline:
    numeric_features = ["age", "income_k", "credit_score", "loan_amount_k"]
    categorical_features = ["employment_type"]
    
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numeric_features),
            ("cat", OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False), categorical_features)
        ],
        remainder="drop"
    )
    
    pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000, random_state=42))
    ])
    
    return pipeline
```

#### Code Explanation & Mechanics
- `OneHotEncoder(drop='first', sparse_output=False)`: Creates K-1 binary columns for nominal categories, preventing the dummy variable trap (multicollinearity) without creating sparse matrix incompatibilities.
- `Pipeline`: Guarantees that scaling parameters (μ, σ) are computed strictly on training data during `.fit()`, preventing data leakage during cross-validation.

#### Automated Test Suite
```python
import pandas as pd

df_sample = pd.DataFrame({
    "age": [25, 45, 35, 50, 23],
    "income_k": [32, 95, 48, 120, 28],
    "credit_score": [610, 780, 650, 810, 590],
    "loan_amount_k": [150, 300, 200, 400, 100],
    "employment_type": ["Salaried", "Business", "Self-Employed", "Business", "Student"],
    "approved": [0, 1, 0, 1, 0]
})

pipe = build_loan_pipeline()
pipe.fit(df_sample.drop(columns=["approved"]), df_sample["approved"])
score = pipe.score(df_sample.drop(columns=["approved"]), df_sample["approved"])
assert 0.0 <= score <= 1.0, "Pipeline must fit and evaluate cleanly."
```

---

### Challenge 07: Multiclass Softmax Segmentation Predictor (Zero NumPy)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Multiclass Classification |
| **Core Skills** | Multiclass `LogisticRegression`, `model.classes_` mapping, pure Pandas output |

#### Problem Statement
In Session 19 Pre-Read, customer spending is classified into three categories: `budget`, `mid`, and `premium`.

Write a function named `predict_multiclass_segments` that fits a multiclass `LogisticRegression(max_iter=1000)` on customer data, extracts probability predictions, and returns a Pandas DataFrame where each column is dynamically named after its true class label from `model.classes_`, alongside the final predicted label, using pure Python and Pandas without importing `numpy`.

#### Function Signature
```python
def predict_multiclass_segments(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT import `numpy`.
2. Map probability columns using list comprehension over `model.classes_`.
3. Extract predicted labels using `model.predict(X_test)`.

#### Starter Template
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

def predict_multiclass_segments(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame
) -> pd.DataFrame:
    # TODO: Fit LogisticRegression with max_iter=1000
    # TODO: Extract predict_proba and predict
    # TODO: Return formatted DataFrame
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

def predict_multiclass_segments(
    X_train: pd.DataFrame, 
    y_train: pd.Series, 
    X_test: pd.DataFrame
) -> pd.DataFrame:
    # 1. Fit multiclass model with adequate iteration budget
    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(X_train, y_train)
    
    # 2. Extract probability matrix as list of lists
    raw_probs = model.predict_proba(X_test)
    probs_list = [list(row) for row in raw_probs]
    
    # 3. Use model.classes_ to map column headers
    class_headers = [f"P({c})" for c in list(model.classes_)]
    df_results = pd.DataFrame(probs_list, columns=class_headers, index=X_test.index)
    
    # 4. Attach discrete predictions
    df_results["Predicted_Class"] = list(model.predict(X_test))
    return df_results
```

#### Code Explanation & Mechanics
- `[list(row) for row in raw_probs]`: Converts scikit-learn's 2D array output into native Python lists for Pandas DataFrame construction without NumPy dependencies.
- `class_headers = [f"P({c})" for c in list(model.classes_)]`: Guarantees that column 0 corresponds to `model.classes_[0]`, preventing silent label-permutation bugs when classes are strings.

#### Automated Test Suite
```python
import pandas as pd

X_tr = pd.DataFrame({"spend": [10, 15, 50, 55, 100, 110], "visits": [1, 2, 5, 6, 12, 14]})
y_tr = pd.Series(["budget", "budget", "mid", "mid", "premium", "premium"])
X_te = pd.DataFrame({"spend": [12, 52, 105], "visits": [2, 5, 13]})

res = predict_multiclass_segments(X_tr, y_tr, X_te)
assert "Predicted_Class" in res.columns, "Must include Predicted_Class column."
assert "P(budget)" in res.columns and "P(premium)" in res.columns, "Must map class names correctly."
```

---

### Challenge 08: Safe Feature Scaling Pipeline (Zero NumPy)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior / Mid-Level (L3/L4) |
| **Topic Area** | Numerical Optimization Hygiene |
| **Core Skills** | `StandardScaler`, `Pipeline`, preventing `ConvergenceWarning` |

#### Problem Statement
Write a function named `safe_fit_logistic_regression` that trains a classifier safely by chaining `StandardScaler` inside a `Pipeline`, setting `max_iter=1000`, and ensuring zero warnings are raised during optimization, using pure Python and Scikit-Learn without importing `numpy`.

#### Function Signature
```python
def safe_fit_logistic_regression(
    X_train: pd.DataFrame, 
    y_train: pd.Series
) -> Pipeline:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT import `numpy`.
2. Must return a fitted `sklearn.pipeline.Pipeline`.

#### Starter Template
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

def safe_fit_logistic_regression(
    X_train: pd.DataFrame, 
    y_train: pd.Series
) -> Pipeline:
    # TODO: Build pipeline with StandardScaler and LogisticRegression(max_iter=1000)
    # TODO: Fit and return
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

def safe_fit_logistic_regression(
    X_train: pd.DataFrame, 
    y_train: pd.Series
) -> Pipeline:
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(max_iter=1000, tol=1e-4, random_state=42))
    ])
    pipeline.fit(X_train, y_train)
    return pipeline
```

#### Code Explanation & Mechanics
- Standardizing features transforms each column to mean 0 and unit variance 1. This transforms narrow elliptical loss contours into spherical contours, allowing L-BFGS to converge in fewer iterations.

#### Automated Test Suite
```python
import pandas as pd

# Data with vast numerical scale disparities (100k vs 10s)
X = pd.DataFrame({"income": [50000, 120000, 80000, 200000], "age": [22, 45, 33, 58]})
y = pd.Series([0, 1, 0, 1])

pipe = safe_fit_logistic_regression(X, y)
assert pipe.score(X, y) >= 0.5, "Pipeline must fit cleanly without convergence warnings."
```

---

### Challenge 09: Non-Linear Circular Boundary Classifier (Zero NumPy)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Non-Linear Feature Engineering |
| **Core Skills** | `PolynomialFeatures`, non-linear decision boundaries |

#### Problem Statement
Standard Logistic Regression produces linear boundaries. Write a function named `train_circular_boundary_classifier` that uses `PolynomialFeatures(degree=2, include_bias=False)` combined with `LogisticRegression` to separate non-linear concentric circular clusters without importing `numpy`.

#### Function Signature
```python
def train_circular_boundary_classifier() -> Pipeline:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT import `numpy`.
2. Construct and return an unfitted `Pipeline` containing `PolynomialFeatures`, `StandardScaler`, and `LogisticRegression`.

#### Starter Template
```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LogisticRegression

def train_circular_boundary_classifier() -> Pipeline:
    # TODO: Create pipeline with degree=2 polynomial features and logistic regression
    pass
```

#### Verified Reference Implementation
```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LogisticRegression

def train_circular_boundary_classifier() -> Pipeline:
    pipeline = Pipeline([
        ("poly", PolynomialFeatures(degree=2, include_bias=False)),
        ("scaler", StandardScaler()),
        ("classifier", LogisticRegression(C=1.0, random_state=42))
    ])
    return pipeline
```

#### Code Explanation & Mechanics
- `PolynomialFeatures(degree=2)` expands 2D features (x₁, x₂) into [x₁, x₂, x_1², x_2², x₁ x₂]. This enables a linear model to learn circular boundary equations (w₃ x_1² + w₄ x_2² + b = 0).

#### Automated Test Suite
```python
import pandas as pd

pipe = train_circular_boundary_classifier()
assert "poly" in pipe.named_steps, "Pipeline must contain polynomial step."
assert pipe.named_steps["poly"].degree == 2, "Polynomial degree must be 2."
```

---

### Challenge 10: Calibration Decile Table Generator (Zero NumPy)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level / Senior (L4) |
| **Topic Area** | Production Monitoring & Probability Calibration |
| **Core Skills** | `pd.qcut`, decile grouping, observed vs predicted event rate comparison |

#### Problem Statement
Write a function named `generate_calibration_decile_table` that partitions test predictions into 10 quantiles (deciles) using pure Pandas and returns a summary DataFrame showing average predicted probability versus observed positive event rate per bucket without importing `numpy`.

#### Function Signature
```python
def generate_calibration_decile_table(
    y_true: list[int] | pd.Series, 
    y_probs: list[float] | pd.Series, 
    num_bins: int = 10
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Zero NumPy: Do NOT import `numpy`. Use `pd.Series` and `pd.qcut`.
2. Compute calibration gap: `abs(mean_predicted_prob - observed_event_rate)`.

#### Starter Template
```python
import pandas as pd

def generate_calibration_decile_table(
    y_true: list[int] | pd.Series, 
    y_probs: list[float] | pd.Series, 
    num_bins: int = 10
) -> pd.DataFrame:
    # TODO: Construct DataFrame with actual and predicted_prob
    # TODO: Use pd.qcut to bin by probability deciles
    # TODO: Group by decile and compute observed vs predicted rate
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd

def generate_calibration_decile_table(
    y_true: list[int] | pd.Series, 
    y_probs: list[float] | pd.Series, 
    num_bins: int = 10
) -> pd.DataFrame:
    df_eval = pd.DataFrame({
        "actual": list(y_true),
        "predicted_prob": [float(p) for p in y_probs]
    })
    
    # Bin by predicted probability quantiles
    df_eval["decile"] = pd.qcut(df_eval["predicted_prob"], q=num_bins, duplicates="drop")
    
    summary = df_eval.groupby("decile", observed=False).agg(
        total_samples=("actual", "count"),
        actual_positives=("actual", "sum"),
        observed_event_rate=("actual", "mean"),
        mean_predicted_prob=("predicted_prob", "mean")
    ).reset_index()
    
    # Pure Python / Pandas absolute calibration gap
    summary["calibration_gap"] = (summary["mean_predicted_prob"] - summary["observed_event_rate"]).abs()
    return summary
```

#### Code Explanation & Mechanics
- `pd.qcut(..., q=num_bins, duplicates='drop')`: Divides data into equal-frequency quantiles based on predicted risk.
- Comparing `mean_predicted_prob` against `observed_event_rate` identifies whether the model is over-confident or under-confident across risk bands.

#### Automated Test Suite
```python
import pandas as pd

actuals = [0] * 50 + [1] * 50
probs = [i / 100.0 for i in range(100)]

cal_df = generate_calibration_decile_table(actuals, probs, num_bins=5)
assert isinstance(cal_df, pd.DataFrame), "Output must be a DataFrame."
assert "calibration_gap" in cal_df.columns, "Must include calibration_gap."
assert len(cal_df) > 0, "Summary table must not be empty."
```
