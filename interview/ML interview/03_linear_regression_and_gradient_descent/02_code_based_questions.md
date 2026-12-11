# Topic 03: 02 Code-Based Questions (Hands-on Coding Challenges)
## Linear Regression & Gradient Descent Implementation Suite

> **Curriculum Source**: Grounded strictly in [Session 17: Linear Regression Notes & Notebook](file:///d:/Data/Github/course/sessions/.md/2/17.%20Linear%20Regression)  
> **Target Audience**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Technical Constraint**: **Strict Zero-NumPy Rule Enforced**. Use pure Python standard library (`math`, `random`), Pandas, and Scikit-Learn exclusively.  
> **Status**: **Phase 1 Complete** — Problem Statements, Function Signatures, Constraints, Starter Templates, and Test Scenarios.

---

---

### Challenge 01: From-Scratch Simple Gradient Descent Loop
| Property | Value |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | From-Scratch Algorithmic Mechanics |
| **Input** | `x_vals: list[float]`, `y_vals: list[float]`, `learning_rate: float`, `steps: int` |
| **Output** | `float` (Converged slope parameter `m`) |

#### Problem Statement
Implement a pure-Python iterative gradient descent function `fit_simple_slope(x_vals, y_vals, learning_rate=0.01, steps=1000)` that fits the no-intercept model `ŷ = m · x`. At each iteration:
1. Generate predictions: `predictions = [m * x for x in x_vals]`
2. Calculate errors: `errors = [p - y for p, y in zip(predictions, y_vals)]`
3. Compute the average gradient: `gradient = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)`
4. Update slope: `m = m - learning_rate * gradient`
Return the final fitted float `m` rounded to 4 decimal places.

#### Constraints
- Zero NumPy: do not import or use `numpy`.
- Must raise `ValueError` if `len(x_vals) != len(y_vals)` or if lists are empty.

#### Starter Template
```python
def fit_simple_slope(x_vals: list[float], y_vals: list[float], learning_rate: float = 0.01, steps: int = 1000) -> float:
    # TODO: Validate input lengths
    # TODO: Initialize m = 0.0
    # TODO: Run iterative gradient descent loop
    # TODO: Return final rounded m
    pass
```

#### Test Scenarios
```python
# Test 1: Linear sequence 1, 3, 5, 7, 9 (slope ≈ 2.0)
x1 = [1.0, 2.0, 3.0, 4.0, 5.0]
y1 = [2.0, 4.0, 6.0, 8.0, 10.0]
assert fit_simple_slope(x1, y1, 0.01, 1500) == 2.0

# Test 2: Lecture notebook toy sequence
x2 = [2, 4, 6, 8, 10, 12, 13, 14, 15, 16, 17, 18]
y2 = [3, 5, 7, 9, 10, 12, 13, 15, 17, 19, 20, 21]
assert isinstance(fit_simple_slope(x2, y2, 0.001, 1000), float)
```

#### Verified Implementation
```python
def fit_simple_slope(x_vals: list[float], y_vals: list[float], learning_rate: float = 0.01, steps: int = 1000) -> float:
    """
    Fits a simple no-intercept linear regression model (y_cap = m * x)
    using pure-Python batch gradient descent. Zero-NumPy compliant.
    """
    if len(x_vals) != len(y_vals):
        raise ValueError(f"Length mismatch: x_vals has {len(x_vals)}, y_vals has {len(y_vals)}")
    if len(x_vals) == 0:
        raise ValueError("Input lists cannot be empty.")

    m = 0.0
    n = len(x_vals)

    for _ in range(steps):
        # 1. Predictions
        predictions = [m * x for x in x_vals]
        # 2. Residual errors (predicted - actual)
        errors = [p - y for p, y in zip(predictions, y_vals)]
        # 3. Average gradient across all samples
        gradient = sum(e * x for e, x in zip(errors, x_vals)) / n
        # 4. Parameter update in opposite direction of gradient
        m = m - (learning_rate * gradient)

    return round(m, 4)
```

#### Code Mechanics & Line-by-Line Explanation
1. **Defensive Validation**: Verifies that feature and label vectors are non-empty and of matching dimension, preventing silent zip truncation.
2. **Convex Zero Initialization**: Starts slope `m = 0.0`. Since univariate squared loss is strictly convex, global convergence is guaranteed from `m = 0`.
3. **Residual Tracking**: `p - y` establishes the directional error. If predictions underestimate positive actuals, errors are negative.
4. **Calculus Gradient Evaluation**: Differentiating `L = ½(mx - y)²` yields `error · x`. Averaging over `n` normalizes step sizes against sample count.
5. **Update Step**: Subtracting `learning_rate * gradient` moves parameters toward the negative gradient, descending the parabolic loss surface.

#### Automated Test Suite
```python
# Test Case 1: Simple linear sequence y = 2x
x1 = [1.0, 2.0, 3.0, 4.0, 5.0]
y1 = [2.0, 4.0, 6.0, 8.0, 10.0]
res1 = fit_simple_slope(x1, y1, learning_rate=0.01, steps=2000)
assert abs(res1 - 2.0) < 1e-3, f"Expected slope 2.0, got {res1}"

# Test Case 2: Session 17 toy dataset
x2 = [2, 4, 6, 8, 10, 12, 13, 14, 15, 16, 17, 18]
y2 = [3, 5, 7, 9, 10, 12, 13, 15, 17, 19, 20, 21]
res2 = fit_simple_slope(x2, y2, learning_rate=0.001, steps=1000)
assert 1.0 < res2 < 1.3, f"Expected slope around ~1.15, got {res2}"
print("Challenge 01 Verified Successfully!")
```

---

### Challenge 02: Pure-Python Regression Evaluation Metrics Suite
| Property | Value |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | Evaluation Metric Computation & Pure Math |
| **Input** | `y_true: list[float]`, `y_pred: list[float]` |
| **Output** | `dict[str, float]` containing keys `'mae'`, `'mse'`, `'rmse'` |

#### Problem Statement
Write a function `evaluate_regression_metrics(y_true, y_pred)` that computes Mean Absolute Error (MAE), Mean Squared Error (MSE), and Root Mean Squared Error (RMSE) using pure standard library Python (`math`).
- `MAE = (1/n) · ∑ |y_true - y_pred|`
- `MSE = (1/n) · ∑ (y_true - y_pred)²`
- `RMSE = √MSE` using `math.sqrt()`

#### Constraints
- Zero NumPy.
- Round all dictionary values to 4 decimal places.

#### Starter Template
```python
import math

def evaluate_regression_metrics(y_true: list[float], y_pred: list[float]) -> dict[str, float]:
    # TODO: Validate non-empty and matching lengths
    # TODO: Compute MAE, MSE, RMSE
    # TODO: Return formatted dictionary
    pass
```

#### Test Scenarios
```python
# Test 1: 4-house test set from Session 17
yt = [50.0, 60.0, 40.0, 70.0]
yp = [52.0, 55.0, 44.0, 68.0]
res = evaluate_regression_metrics(yt, yp)
assert res['mae'] == 3.25
assert res['mse'] == 12.25
assert res['rmse'] == 3.5
```

#### Verified Implementation
```python
import math

def evaluate_regression_metrics(y_true: list[float], y_pred: list[float]) -> dict[str, float]:
    """
    Computes MAE, MSE, and RMSE using pure standard library Python.
    Strictly Zero-NumPy compliant.
    """
    if len(y_true) != len(y_pred):
        raise ValueError(f"Length mismatch: y_true ({len(y_true)}) != y_pred ({len(y_pred)})")
    if len(y_true) == 0:
        raise ValueError("Input lists cannot be empty.")

    n = len(y_true)
    abs_errors = [abs(act - pr) for act, pr in zip(y_true, y_pred)]
    sq_errors = [(act - pr) ** 2 for act, pr in zip(y_true, y_pred)]

    mae = sum(abs_errors) / n
    mse = sum(sq_errors) / n
    rmse = math.sqrt(mse)

    return {
        "mae": round(mae, 4),
        "mse": round(mse, 4),
        "rmse": round(rmse, 4)
    }
```

#### Code Mechanics & Line-by-Line Explanation
1. **L1 Norm (MAE)**: Sums absolute deviations `|y - ŷ|` and divides by `n`. Measures linear scale without quadratic outlier penalty.
2. **L2 Norm (MSE)**: Sums squared deviations `(y - ŷ)²` and divides by `n`. Magnifies larger errors quadratically; units are squared (`lakhs²`).
3. **Square Root Transformation (RMSE)**: Uses standard library `math.sqrt()` to bring error units back to original target currency (`lakhs`).
4. **Dictionary Packaging**: Returns clean dictionary format for easy JSON serialization and stakeholder logging.

#### Automated Test Suite
```python
# Session 17 4-house test set
yt = [50.0, 60.0, 40.0, 70.0]
yp = [52.0, 55.0, 44.0, 68.0]
metrics = evaluate_regression_metrics(yt, yp)

assert metrics["mae"] == 3.25, f"Expected MAE 3.25, got {metrics['mae']}"
assert metrics["mse"] == 12.25, f"Expected MSE 12.25, got {metrics['mse']}"
assert metrics["rmse"] == 3.5, f"Expected RMSE 3.5, got {metrics['rmse']}"
print("Challenge 02 Verified Successfully!")
```

---

### Challenge 03: Scikit-Learn Housing Price Model Pipeline
| Property | Value |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | Applied Scikit-Learn Training & Holdout Split |
| **Input** | `df: pd.DataFrame`, `feature_cols: list[str]`, `target_col: str`, `test_size: float`, `random_state: int` |
| **Output** | `tuple[LinearRegression, dict[str, float]]` |

#### Problem Statement
Write a function `train_housing_model(df, feature_cols, target_col, test_size=0.2, random_state=45)` that:
1. Validates that all `feature_cols` and `target_col` exist in `df` without null values.
2. Partitions data using `train_test_split(X, y, test_size=test_size, random_state=random_state)`.
3. Fits a `LinearRegression()` model on the training partition.
4. Predicts on `X_test` and computes test MAE and test MSE using Scikit-Learn metrics.
5. Returns the fitted model and a dictionary with keys `'test_mae'` and `'test_mse'`.

#### Constraints
- Zero NumPy: use `math.sqrt()` if computing RMSE.
- Feature matrix `X` must be two-dimensional (`DataFrame`).

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

def train_housing_model(df: pd.DataFrame, feature_cols: list[str], target_col: str, test_size: float = 0.2, random_state: int = 45):
    # TODO: Validate column presence and null counts
    # TODO: Train test split
    # TODO: Fit LinearRegression model
    # TODO: Evaluate on test set
    pass
```

#### Verified Implementation
```python
import math
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

def train_housing_model(
    df: pd.DataFrame, 
    feature_cols: list[str], 
    target_col: str, 
    test_size: float = 0.2, 
    random_state: int = 45
) -> tuple[LinearRegression, dict[str, float]]:
    """
    Validates, partitions, fits, and evaluates a Scikit-Learn LinearRegression pipeline.
    Zero-NumPy compliant.
    """
    for col in feature_cols + [target_col]:
        if col not in df.columns:
            raise KeyError(f"Missing required column: '{col}'")
            
    null_counts = df[feature_cols + [target_col]].isnull().sum().sum()
    if null_counts > 0:
        raise ValueError(f"Input features contain {null_counts} null values.")

    X = df[feature_cols]
    y = df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    test_mae = mean_absolute_error(y_test, predictions)
    test_mse = mean_squared_error(y_test, predictions)
    test_rmse = math.sqrt(test_mse)

    eval_summary = {
        "test_mae": round(test_mae, 4),
        "test_mse": round(test_mse, 4),
        "test_rmse": round(test_rmse, 4)
    }

    return model, eval_summary
```

#### Code Mechanics & Line-by-Line Explanation
1. **Defensive Schema Audit**: Asserts all feature and target columns exist and verifies zero null values before modeling.
2. **2D Matrix Preservation**: `X = df[feature_cols]` retains a 2D `pd.DataFrame` structure, satisfying Scikit-Learn input constraints.
3. **Deterministic Partitioning**: `train_test_split` with `random_state=45` freezes reproducible train and test subsets.
4. **OLS Model Fitting**: `model.fit()` executes SVD parameter estimation in C-level LAPACK routines.
5. **Generalization Scoring**: Evaluates predictions on unseen `X_test` against `y_test`.

#### Automated Test Suite
```python
df_mock = pd.DataFrame({
    "sqft": [500, 800, 1000, 1200, 1500, 1800, 2000, 2400, 2500, 3000],
    "bedrooms": [1, 2, 2, 3, 3, 3, 4, 4, 4, 5],
    "age_years": [20, 15, 12, 10, 8, 5, 4, 3, 2, 1],
    "price_lakhs": [30, 45, 55, 68, 80, 95, 110, 125, 135, 160]
})

model, metrics = train_housing_model(df_mock, ["sqft", "bedrooms", "age_years"], "price_lakhs")
assert len(model.coef_) == 3
assert "test_mae" in metrics and "test_mse" in metrics
assert metrics["test_rmse"] >= metrics["test_mae"]
print("Challenge 03 Verified Successfully!")
```

---

### Challenge 04: Linear Regression Equation Extractor
| Property | Value |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | Model Interpretability & String Formatting |
| **Input** | `model: LinearRegression`, `feature_names: list[str]` |
| **Output** | `str` (Human-readable mathematical equation) |

#### Problem Statement
Write a function `format_linear_equation(model, feature_names)` that takes a fitted `LinearRegression` model and a list of feature names, recovering the coefficients and intercept to produce an interpretable equation string:
`ŷ = m₁ · (feature₁) + m₂ · (feature₂) + ... + c`
Where coefficients and intercept are formatted to 4 decimal places. Negative terms must be formatted cleanly (e.g. `- 0.3601 · (age_years)`).

#### Starter Template
```python
def format_linear_equation(model, feature_names: list[str]) -> str:
    # TODO: Extract model.coef_ and model.intercept_
    # TODO: Format terms cleanly handling positive and negative signs
    pass
```

#### Verified Implementation
```python
from sklearn.linear_model import LinearRegression

def format_linear_equation(model: LinearRegression, feature_names: list[str]) -> str:
    """
    Recovers learned coefficients and intercept, formatting them into an interpretable
    mathematical equation string.
    """
    if len(model.coef_) != len(feature_names):
        raise ValueError("Number of coefficients must match number of feature names.")

    terms = []
    for i, (feat, coef) in enumerate(zip(feature_names, model.coef_)):
        sign = "+" if coef >= 0 else "-"
        val = abs(coef)
        if i == 0:
            term = f"{coef:.4f} · ({feat})" if coef >= 0 else f"- {val:.4f} · ({feat})"
        else:
            term = f"{sign} {val:.4f} · ({feat})"
        terms.append(term)

    c = model.intercept_
    c_sign = "+" if c >= 0 else "-"
    c_str = f"{c_sign} {abs(c):.4f}"

    return f"ŷ = {' '.join(terms)} {c_str}"
```

#### Code Mechanics & Line-by-Line Explanation
1. **Length Consistency**: Asserts `len(model.coef_) == len(feature_names)` to prevent missing or misaligned terms.
2. **Explicit Sign Formatting**: Separates magnitude from sign to format cleanly (`- 0.3601 · (age_years)`) rather than ugly output like `+ -0.3601`.
3. **Unicode Math Tagging**: Uses standard multiplication dot `·` and hat symbol `ŷ` for clean readability.
4. **Intercept Append**: Appends the single scalar baseline constant `c`.

#### Automated Test Suite
```python
import pandas as pd
X = pd.DataFrame({"sqft": [1000, 2000], "age": [10, 2]})
y = pd.Series([50, 95])
m = LinearRegression().fit(X, y)
eq = format_linear_equation(m, ["sqft", "age"])
assert "sqft" in eq and "age" in eq and "ŷ" in eq
print("Formatted equation:", eq)
print("Challenge 04 Verified Successfully!")
```

---

### Challenge 05: Exploratory Correlation Screen for Regression Candidates
| Property | Value |
| :--- | :--- |
| **Difficulty** | Junior / Mid (L3/L4) |
| **Focus** | Exploratory Data Analysis & Feature Selection |
| **Input** | `df: pd.DataFrame`, `target_col: str`, `min_abs_corr: float` |
| **Output** | `list[tuple[str, float]]` (Filtered features sorted by descending absolute correlation) |

#### Problem Statement
Implement `screen_correlated_features(df, target_col, min_abs_corr=0.30)` that computes the Pearson correlation between each numeric candidate predictor and the target column. Return a list of tuples `(feature_name, correlation_value)` containing only features whose absolute correlation meets or exceeds `min_abs_corr`, sorted from strongest correlation to weakest.

#### Starter Template
```python
import pandas as pd

def screen_correlated_features(df: pd.DataFrame, target_col: str, min_abs_corr: float = 0.30) -> list[tuple[str, float]]:
    # TODO: Filter numeric columns
    # TODO: Compute correlation against target_col
    # TODO: Filter by min_abs_corr and sort by abs(correlation) descending
    pass
```

#### Verified Implementation
```python
import pandas as pd

def screen_correlated_features(df: pd.DataFrame, target_col: str, min_abs_corr: float = 0.30) -> list[tuple[str, float]]:
    """
    Calculates Pearson correlation between numeric predictors and target,
    returning features meeting minimum absolute correlation threshold sorted descending.
    """
    if target_col not in df.columns:
        raise KeyError(f"Target column '{target_col}' not found in DataFrame.")

    # Isolate numeric columns
    numeric_df = df.select_dtypes(include=["number"])
    if target_col not in numeric_df.columns:
        raise ValueError(f"Target column '{target_col}' must be numeric.")

    corr_series = numeric_df.corr()[target_col].drop(target_col)

    filtered = []
    for feat, r_val in corr_series.items():
        if abs(r_val) >= min_abs_corr:
            filtered.append((str(feat), round(float(r_val), 4)))

    # Sort descending by absolute correlation magnitude
    filtered.sort(key=lambda item: abs(item[1]), reverse=True)
    return filtered
```

#### Code Mechanics & Line-by-Line Explanation
1. **Numeric Filtering**: `select_dtypes(include=['number'])` prevents string columns from crashing the correlation calculation.
2. **Target Isolation**: Computes pairwise Pearson `r` against `target_col` and drops the self-correlation of `target_col` against itself (`1.0`).
3. **Threshold Gate**: Evaluates `abs(r_val) >= min_abs_corr` to capture both strong positive drivers (`r = +0.82`) and strong negative drivers (`r = -0.61`).
4. **Descending Magnitude Sort**: Sorts candidates so the primary predictive driver is placed first in the returned list.

#### Automated Test Suite
```python
df_test = pd.DataFrame({
    "sqft": [500, 1000, 1500, 2000],
    "age": [20, 15, 10, 2],
    "random_noise": [4, 1, 9, 3],
    "price": [30, 55, 80, 110]
})
candidates = screen_correlated_features(df_test, "price", min_abs_corr=0.50)
assert candidates[0][0] == "sqft"
assert candidates[1][0] == "age"
assert len(candidates) == 2 # random_noise filtered out
print("Challenge 05 Verified Successfully!")
```

---

### Challenge 06: Pure-Python Standard Deviation & Feature Normalizer
| Property | Value |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Data Preprocessing for Gradient Descent |
| **Input** | `values: list[float]` |
| **Output** | `list[float]` (Z-score standardized values) |

#### Problem Statement
Feature scaling is critical for stable gradient descent. Write a pure-Python function `standardize_feature(values)` that transforms a list of floats into standard z-scores:
`z = (x - μ) / σ`
Where `μ = (1/n) · ∑ x` and `σ = √((1/n) · ∑ (x - μ)²)`.

#### Constraints
- Zero NumPy: compute mean and population standard deviation using standard library `math.sqrt()`.
- Raise `ValueError` if all values are identical (`σ == 0`).

#### Starter Template
```python
import math

def standardize_feature(values: list[float]) -> list[float]:
    # TODO: Compute mean
    # TODO: Compute standard deviation
    # TODO: Return standardized z-scores
    pass
```

#### Verified Implementation
```python
import math

def standardize_feature(values: list[float]) -> list[float]:
    """
    Transforms a list of floats into standard z-scores using pure standard library.
    Zero-NumPy compliant.
    """
    if len(values) < 2:
        raise ValueError("Must provide at least 2 observations to standardize.")

    n = len(values)
    mean = sum(values) / n
    variance = sum((x - mean) ** 2 for x in values) / n

    if variance == 0.0:
        raise ValueError("Standard deviation is zero; cannot standardize constant feature.")

    std_dev = math.sqrt(variance)
    return [round((x - mean) / std_dev, 4) for x in values]
```

#### Code Mechanics & Line-by-Line Explanation
1. **Sample Verification**: Asserts `len(values) >= 2` to compute meaningful dispersion.
2. **Mean Derivation**: `μ = (1/n) ∑ x`.
3. **Population Variance & Std Dev**: Uses `(x - μ)² / n` and `math.sqrt()`.
4. **Zero Variance Defense**: Prevents division-by-zero crashes on constant zero-information features.
5. **Z-Score Transformation**: `(x - μ) / σ` rescales values to mean 0.0 and variance 1.0, restoring spherical loss contours for gradient descent.

#### Automated Test Suite
```python
vals = [10.0, 20.0, 30.0, 40.0, 50.0]
z_scores = standardize_feature(vals)
assert abs(sum(z_scores)) < 1e-3, "Sum of z-scores must be zero"
assert z_scores[2] == 0.0, "Median value must evaluate to 0.0 z-score"
print("Challenge 06 Verified Successfully!")
```

---

### Challenge 07: Gradient Descent Early Stopping and Cost History Tracker
| Property | Value |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Optimization Diagnostics & Early Stopping |
| **Input** | `x_vals: list[float]`, `y_vals: list[float]`, `learning_rate: float`, `max_steps: int`, `tol: float` |
| **Output** | `tuple[float, list[float], int]` (Final slope, loss history, iterations executed) |

#### Problem Statement
Write a function `fit_slope_with_early_stopping(x_vals, y_vals, learning_rate=0.01, max_steps=2000, tol=1e-5)` that tracks the Mean Squared Error loss at each iteration. If the absolute decrease in loss between two consecutive steps is less than `tol`, terminate the optimization loop early. Return a tuple containing `(final_slope, loss_history, stopped_step)`.

#### Starter Template
```python
def fit_slope_with_early_stopping(x_vals: list[float], y_vals: list[float], learning_rate: float = 0.01, max_steps: int = 2000, tol: float = 1e-5):
    # TODO: Track MSE at each step
    # TODO: Check early stopping condition: abs(loss_prev - loss_curr) < tol
    # TODO: Return final_m, loss_history, step_count
    pass
```

#### Verified Implementation
```python
def fit_slope_with_early_stopping(
    x_vals: list[float], 
    y_vals: list[float], 
    learning_rate: float = 0.01, 
    max_steps: int = 2000, 
    tol: float = 1e-5
) -> tuple[float, list[float], int]:
    """
    Tracks Mean Squared Error cost history and executes early stopping when
    cost improvement falls below tolerance. Zero-NumPy compliant.
    """
    m = 0.0
    n = len(x_vals)
    loss_history = []
    prev_loss = float("inf")

    for step in range(max_steps):
        preds = [m * x for x in x_vals]
        errors = [p - y for p, y in zip(preds, y_vals)]
        curr_loss = sum(e ** 2 for e in errors) / n
        loss_history.append(round(curr_loss, 6))

        if abs(prev_loss - curr_loss) < tol:
            return round(m, 4), loss_history, step + 1

        grad = sum(e * x for e, x in zip(errors, x_vals)) / n
        m = m - (learning_rate * grad)
        prev_loss = curr_loss

    return round(m, 4), loss_history, max_steps
```

#### Code Mechanics & Line-by-Line Explanation
1. **Cost Tracking**: Evaluates `curr_loss = (1/n) ∑ eᵢ²` at each iteration to record the optimization trajectory.
2. **Convergence Halting**: `abs(prev_loss - curr_loss) < tol` stops execution when additional iterations yield negligible error reduction, saving compute.
3. **Execution Diagnostics**: Returns `(final_m, loss_history, steps_taken)` to allow plotting the learning curve.

#### Automated Test Suite
```python
x = [1.0, 2.0, 3.0, 4.0]
y = [2.0, 4.0, 6.0, 8.0]
m_final, hist, steps_run = fit_slope_with_early_stopping(x, y, learning_rate=0.05, max_steps=1000, tol=1e-4)
assert abs(m_final - 2.0) < 0.05
assert steps_run < 1000, "Early stopping should trigger well before 1000 steps"
print(f"Challenge 07 Converged in {steps_run} steps! Verified Successfully.")
```

---

### Challenge 08: Manual Valuation Inference Function
| Property | Value |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | Production Inference & Linear Combination |
| **Input** | `sqft: float`, `bedrooms: int`, `age_years: float`, `weights: dict[str, float]`, `intercept: float` |
| **Output** | `float` (Predicted price in lakhs) |

#### Problem Statement
In lightweight edge microservices, importing full Scikit-Learn binaries for single-sample inference is inefficient. Write a lightweight prediction function `predict_house_price(sqft, bedrooms, age_years, weights, intercept)` that computes the property price by computing the dot product between inputs and feature weights plus the intercept.

#### Starter Template
```python
def predict_house_price(sqft: float, bedrooms: int, age_years: float, weights: dict[str, float], intercept: float) -> float:
    # TODO: Compute linear combination of weights and inputs + intercept
    pass
```

#### Verified Implementation
```python
def predict_house_price(
    sqft: float, 
    bedrooms: int, 
    age_years: float, 
    weights: dict[str, float], 
    intercept: float
) -> float:
    """
    Computes property price via lightweight linear combination.
    Suitable for zero-dependency edge microservices.
    """
    required_keys = {"sqft", "bedrooms", "age_years"}
    if not required_keys.issubset(weights.keys()):
        raise KeyError(f"Weights dictionary missing keys. Required: {required_keys}")

    price = (
        (weights["sqft"] * sqft) +
        (weights["bedrooms"] * bedrooms) +
        (weights["age_years"] * age_years) +
        intercept
    )
    return round(price, 4)
```

#### Code Mechanics & Line-by-Line Explanation
1. **Schema Guard**: Validates that all expected feature keys exist in the weight dictionary.
2. **Direct Linear Combination**: Implements `ŷ = wᵀx + c` directly using scalar arithmetic, avoiding Scikit-Learn overhead.
3. **Unit Preservation**: Outputs the price in lakhs formatted cleanly.

#### Automated Test Suite
```python
w = {"sqft": 0.04818, "bedrooms": 1.77657, "age_years": -0.36013}
c = 3.09793
pred = predict_house_price(1000, 3, 5, w, c)
# Expected: 48.18 + 5.32971 - 1.80065 + 3.09793 = 54.807
assert abs(pred - 54.807) < 0.01
print("Challenge 08 Verified Successfully!")
```

---

### Challenge 09: Regression Outlier and Large Residual Identifier
| Property | Value |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Residual Diagnostics & Anomaly Detection |
| **Input** | `y_true: list[float]`, `y_pred: list[float]`, `threshold_std: float` |
| **Output** | `list[int]` (Indices of samples exceeding residual threshold) |

#### Problem Statement
Write `identify_regression_outliers(y_true, y_pred, threshold_std=2.0)` that calculates the residual error `eᵢ = |y_trueᵢ - y_predᵢ|` for every sample, computes the standard deviation of residuals, and returns the indices of all observations whose residual exceeds `threshold_std · σ_residual`.

#### Starter Template
```python
import math

def identify_regression_outliers(y_true: list[float], y_pred: list[float], threshold_std: float = 2.0) -> list[int]:
    # TODO: Compute absolute residuals
    # TODO: Compute mean and standard deviation of residuals
    # TODO: Return indices where residual > threshold_std * std_residual
    pass
```

#### Verified Implementation
```python
import math

def identify_regression_outliers(
    y_true: list[float], 
    y_pred: list[float], 
    threshold_std: float = 2.0
) -> list[int]:
    """
    Identifies observations whose absolute prediction residuals exceed
    threshold_std standard deviations from the mean residual.
    """
    if len(y_true) != len(y_pred) or len(y_true) < 3:
        raise ValueError("Must provide at least 3 matching observations to detect outliers.")

    residuals = [abs(act - pr) for act, pr in zip(y_true, y_pred)]
    n = len(residuals)
    mean_res = sum(residuals) / n
    variance_res = sum((r - mean_res) ** 2 for r in residuals) / n
    std_res = math.sqrt(variance_res)

    cutoff = mean_res + (threshold_std * std_res)
    outlier_indices = [i for i, r in enumerate(residuals) if r > cutoff]
    return outlier_indices
```

#### Code Mechanics & Line-by-Line Explanation
1. **Residual Deviation Array**: Isolates `|y - ŷ|` for every sample.
2. **Dispersion Statistics**: Computes residual mean and standard deviation.
3. **Z-Score Threshold Cutoff**: Identifies samples where residual deviation exceeds `μ + 2σ`.
4. **Index Extraction**: Returns sample indices for manual inspection or robust trimming.

#### Automated Test Suite
```python
yt = [50, 60, 55, 62, 58, 200] # Index 5 is a massive outlier
yp = [52, 58, 56, 60, 59, 65]
outliers = identify_regression_outliers(yt, yp, threshold_std=1.5)
assert outliers == [5], f"Expected outlier index [5], got {outliers}"
print("Challenge 09 Verified Successfully!")
```

---

### Challenge 10: 2D Feature Matrix Reshaper for Single Predictor
| Property | Value |
| :--- | :--- |
| **Difficulty** | Junior (L3) |
| **Focus** | Scikit-Learn Data Hygiene & Reshaping |
| **Input** | `series_data: list[float]` |
| **Output** | `list[list[float]]` (2D nested list suitable for Scikit-Learn fit) |

#### Problem Statement
When training Scikit-Learn on a single predictor, passing a 1D list causes `ValueError: Expected 2D array, got 1D array instead`. Write a pure-Python reshaping function `reshape_to_2d_matrix(series_data)` that transforms a flat list of `N` numbers into an `[N, 1]` nested list without using NumPy's `.reshape(-1, 1)`.

#### Starter Template
```python
def reshape_to_2d_matrix(series_data: list[float]) -> list[list[float]]:
    # TODO: Transform 1D list into 2D nested list [[x1], [x2], ...]
    pass
```

#### Verified Implementation
```python
def reshape_to_2d_matrix(series_data: list[float]) -> list[list[float]]:
    """
    Converts a 1D sequence of numbers into a 2D [N, 1] nested list
    suitable for Scikit-Learn LinearRegression.fit(). Zero-NumPy compliant.
    """
    if not isinstance(series_data, (list, tuple)):
        raise TypeError("Input must be a list or tuple.")
    return [[float(x)] for x in series_data]
```

#### Code Mechanics & Line-by-Line Explanation
1. **Type Assertion**: Validates iterable structure.
2. **2D Conversion**: Wraps each individual float inside a 1-element sublist `[x]`.
3. **Scikit-Learn Compatibility**: Scikit-Learn interprets a list of lists `[[x1], [x2], ...]` as shape `(N, 1)`, cleanly satisfying the 2D requirement without importing NumPy.

#### Automated Test Suite
```python
from sklearn.linear_model import LinearRegression
raw_x = [600, 800, 1000]
raw_y = [40, 50, 60]

X_2d = reshape_to_2d_matrix(raw_x)
assert len(X_2d) == 3 and len(X_2d[0]) == 1
m = LinearRegression().fit(X_2d, raw_y)
assert m.coef_[0] == 0.05
print("Challenge 10 Verified Successfully!")
```

---

### Challenge 11: Multi-Variable Gradient Step Calculator
| Property | Value |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Multivariate Gradient Computation |
| **Input** | `X: list[list[float]]`, `y: list[float]`, `weights: list[float]`, `intercept: float` |
| **Output** | `tuple[list[float], float]` (Gradients for each weight, gradient for intercept) |

#### Problem Statement
Write a function `compute_multivariate_gradients(X, y, weights, intercept)` that computes the partial derivatives for a model with `D` features and an intercept:
- `errorᵢ = (∑_j w_j · X_ij + intercept) - yᵢ`
- `∂L/∂w_j = (1/N) · ∑_i (errorᵢ · X_ij)`
- `∂L/∂c = (1/N) · ∑_i errorᵢ`
Return a tuple `(weight_gradients, intercept_gradient)`.

#### Starter Template
```python
def compute_multivariate_gradients(X: list[list[float]], y: list[float], weights: list[float], intercept: float) -> tuple[list[float], float]:
    # TODO: Compute errors for all N samples
    # TODO: Compute gradient for each weight w_j
    # TODO: Compute gradient for intercept c
    pass
```

#### Verified Implementation
```python
def compute_multivariate_gradients(
    X: list[list[float]], 
    y: list[float], 
    weights: list[float], 
    intercept: float
) -> tuple[list[float], float]:
    """
    Computes exact partial derivatives for multiple feature slopes and constant intercept.
    Zero-NumPy compliant.
    """
    n = len(X)
    p = len(weights)
    if n != len(y) or n == 0:
        raise ValueError("Sample count mismatch between X and y.")

    # 1. Compute predictions and residual errors
    errors = []
    for i in range(n):
        pred_i = sum(w * X[i][j] for j, w in enumerate(weights)) + intercept
        errors.append(pred_i - y[i])

    # 2. Compute gradient for each weight w_j: (1/N) * sum(error_i * X_ij)
    weight_gradients = []
    for j in range(p):
        grad_j = sum(errors[i] * X[i][j] for i in range(n)) / n
        weight_gradients.append(round(grad_j, 4))

    # 3. Compute gradient for intercept c: (1/N) * sum(error_i)
    intercept_gradient = round(sum(errors) / n, 4)

    return weight_gradients, intercept_gradient
```

#### Code Mechanics & Line-by-Line Explanation
1. **Matrix-Vector Row Traversal**: For each sample `i`, evaluates `ŷᵢ = ∑ wⱼ · xᵢⱼ + c`.
2. **Multivariate Chain Rule**: Evaluates `∂L/∂wⱼ = (1/N) ∑ (ŷᵢ - yᵢ) · xᵢⱼ` for each feature column `j`.
3. **Intercept Partial Derivative**: For the intercept, `∂ŷᵢ/∂c = 1`, so `∂L/∂c = (1/N) ∑ (ŷᵢ - yᵢ)`.
4. **Separated Return**: Returns tuple `(weight_grads, intercept_grad)` ready for parallel parameter updates.

#### Automated Test Suite
```python
X_toy = [[1.0, 2.0], [2.0, 1.0]]
y_toy = [5.0, 5.0]
w_toy = [1.0, 1.0] # Preds: 1*1 + 1*2 + 0 = 3, 1*2 + 1*1 + 0 = 3. Errors: -2, -2
c_toy = 0.0

w_grads, c_grad = compute_multivariate_gradients(X_toy, y_toy, w_toy, c_toy)
# grad w0: ((-2*1) + (-2*2)) / 2 = -6/2 = -3.0
# grad w1: ((-2*2) + (-2*1)) / 2 = -6/2 = -3.0
# grad c:  (-2 + -2) / 2 = -2.0
assert w_grads == [-3.0, -3.0]
assert c_grad == -2.0
print("Challenge 11 Verified Successfully!")
```

---

### Challenge 12: Holdout Split and Coefficient Stability Benchmarker
| Property | Value |
| :--- | :--- |
| **Difficulty** | Mid-Level (L4) |
| **Focus** | Seed Sensitivity & Coefficient Variance |
| **Input** | `df: pd.DataFrame`, `feature_cols: list[str]`, `target_col: str`, `seeds: list[int]` |
| **Output** | `pd.DataFrame` (Summary of feature coefficients across seeds) |

#### Problem Statement
Write a function `benchmark_coefficient_stability(df, feature_cols, target_col, seeds=[1, 42, 45, 100])` that fits `LinearRegression` across multiple train-test split seeds (`test_size=0.2`). Return a DataFrame where each row corresponds to a feature, and columns report the minimum, maximum, and mean coefficient observed across seeds.

#### Starter Template
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

def benchmark_coefficient_stability(df: pd.DataFrame, feature_cols: list[str], target_col: str, seeds: list[int] = [1, 42, 45, 100]) -> pd.DataFrame:
    # TODO: Loop over seeds
    # TODO: Train-test split and fit model
    # TODO: Record coefficients
    # TODO: Return aggregated DataFrame (min, max, mean per feature)
    pass
```

#### Verified Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

def benchmark_coefficient_stability(
    df: pd.DataFrame, 
    feature_cols: list[str], 
    target_col: str, 
    seeds: list[int] = [1, 42, 45, 100]
) -> pd.DataFrame:
    """
    Measures coefficient sensitivity and variance across multiple train-test split seeds.
    """
    coef_records = {feat: [] for feat in feature_cols}
    intercepts = []

    X = df[feature_cols]
    y = df[target_col]

    for seed in seeds:
        X_tr, _, y_tr, _ = train_test_split(X, y, test_size=0.2, random_state=seed)
        model = LinearRegression().fit(X_tr, y_tr)
        for feat, coef in zip(feature_cols, model.coef_):
            coef_records[feat].append(coef)
        intercepts.append(model.intercept_)

    summary = []
    for feat in feature_cols:
        vals = coef_records[feat]
        summary.append({
            "Feature": feat,
            "Min_Coef": round(min(vals), 4),
            "Max_Coef": round(max(vals), 4),
            "Mean_Coef": round(sum(vals) / len(vals), 4),
            "Range": round(max(vals) - min(vals), 4)
        })

    return pd.DataFrame(summary)
```

#### Code Mechanics & Line-by-Line Explanation
1. **Iterative Partitioning**: Fits models across varying random split partitions to examine parameter sensitivity.
2. **Coefficient Collection**: Records feature slopes and intercepts across seeds.
3. **Spread Analysis**: Computes Min, Max, Mean, and Range per feature, exposing unstable features that fluctuate under different training samples.

#### Automated Test Suite
```python
df_sim = pd.DataFrame({
    "sqft": [500, 800, 1000, 1200, 1500, 1800, 2000, 2400],
    "age": [20, 15, 12, 10, 8, 5, 4, 2],
    "price": [30, 48, 58, 70, 82, 98, 110, 130]
})
stab_df = benchmark_coefficient_stability(df_sim, ["sqft", "age"], "price", seeds=[1, 42])
assert stab_df.shape == (2, 5)
print("Stability Benchmark:")
print(stab_df)
print("Challenge 12 Verified Successfully!")
```

---

