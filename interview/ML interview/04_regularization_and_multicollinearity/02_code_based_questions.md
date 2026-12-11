# Topic 04: Regularization & Multicollinearity
## File 02: Hands-on Scikit-Learn Coding Challenges

> **Curriculum Source**: Grounded strictly in [Session 18: Regularization](file:///d:/Data/Github/course/sessions/.md/2/18.%20Regularization)  
> **Orientation**: Practical applied feature selection, Ridge stabilization, Lasso soft-thresholding, leak-free pipeline search, and metric evaluation.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`import numpy` is strictly forbidden).  
> **Phase**: Unified Question & Complete Answer Specification (Complete Prompts, Starters, Verified Implementations, and Test Assertions).

---

### Challenge 01: Pairwise Correlation Filter for Multicollinearity Detection

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Exploratory Data Analysis & Collinearity Detection |
| **Core Skills** | `pandas.DataFrame.corr`, nested loops, threshold filtering |

#### Problem Statement
In [Session 18](file:///d:/Data/Github/course/sessions/.md/2/18.%20Regularization), an absolute Pearson correlation threshold of `|r| > 0.7` is defined as indicating a strong linear relationship. Write a function named `detect_collinear_pairs` that accepts a Pandas DataFrame `df` and a float `threshold=0.7`. The function must compute the correlation matrix across numeric columns and return a list of unique feature pairs whose absolute correlation meets or exceeds `threshold`, sorted descending by absolute correlation. Avoid duplicate symmetric pairs (e.g., return `(col1, col2)` but not `(col2, col1)`) and self-correlations.

#### Constraints
- Pure Python standard library and Pandas only. **Zero NumPy**.
- Return format: list of tuples `(col_a, col_b, r_value)`.

#### Starter Template
```python
import pandas as pd

def detect_collinear_pairs(df: pd.DataFrame, threshold: float = 0.7):
    # TODO: Compute correlation matrix for numeric columns
    # TODO: Iterate upper triangle only to avoid duplicates
    # TODO: Return list of (feature_1, feature_2, correlation) sorted by |r| descending
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd

def detect_collinear_pairs(df: pd.DataFrame, threshold: float = 0.7):
    corr_matrix = df.corr(numeric_only=True)
    columns = corr_matrix.columns
    collinear_pairs = []
    
    for i in range(len(columns)):
        for j in range(i + 1, len(columns)):
            col1 = columns[i]
            col2 = columns[j]
            r = corr_matrix.iloc[i, j]
            if abs(r) >= threshold:
                collinear_pairs.append((col1, col2, round(float(r), 4)))
                
    collinear_pairs.sort(key=lambda item: abs(item[2]), reverse=True)
    return collinear_pairs
```

#### Code Mechanics
1. `df.corr(numeric_only=True)` computes pairwise Pearson correlation coefficients exclusively for numeric columns.
2. The nested loop `j in range(i + 1, len(columns))` traverses strictly the upper triangle of the symmetric matrix, preventing diagonal self-pairs (`corr(x, x) = 1.0`) and reverse mirror duplicates.
3. `abs(r) >= threshold` filters for strong linear association.
4. `sort(key=lambda item: abs(item[2]), reverse=True)` orders the worst collinear pairs first.

#### Automated Test Suite
```python
test_df = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500],
    "num_rooms": [3, 4, 5, 6, 7],
    "age_years": [15, 10, 8, 5, 3],
    "distance_center_km": [12, 9, 7, 4, 2],
    "price_lakhs": [40, 65, 78, 105, 130]
})

pairs = detect_collinear_pairs(test_df, threshold=0.90)
assert len(pairs) > 0, "Failed to identify collinear features"
assert pairs[0][0] == "sqft" and pairs[0][1] == "price_lakhs", "Top correlation mismatch"
assert abs(pairs[0][2]) > 0.99, "Correlation value calculation incorrect"
print("Challenge 01: All tests passed!")
```

---

### Challenge 02: Subsample Coefficient Volatility Audit

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Model Stability & Diagnostic Auditing |
| **Core Skills** | `DataFrame.sample`, `LinearRegression.fit`, parameter variance tracking |

#### Problem Statement
In Session 18, the instructor demonstrated coefficient instability by repeatedly fitting `LinearRegression()` on 80% subsamples across seeds 1–10. Write a function named `audit_coefficient_stability` that takes `X` (DataFrame), `y` (Series), a list of integer seeds, and an optional float `sample_frac=0.8`. For each seed, it must sample `sample_frac` of the data, fit plain OLS, record the coefficients, and return a dictionary mapping each feature name to its `{'min': ..., 'max': ..., 'spread': max - min}` across all runs.

#### Constraints
- Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

def audit_coefficient_stability(X: pd.DataFrame, y: pd.Series, seeds: list, sample_frac: float = 0.8):
    # TODO: Fit OLS across each random sample
    # TODO: Track min and max weight per feature
    # TODO: Return stability dictionary
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

def audit_coefficient_stability(X: pd.DataFrame, y: pd.Series, seeds: list, sample_frac: float = 0.8):
    feature_names = list(X.columns)
    recorded_weights = {feat: [] for feat in feature_names}
    
    for s in seeds:
        sample_X = X.sample(frac=sample_frac, random_state=s)
        sample_y = y.loc[sample_X.index]
        model = LinearRegression().fit(sample_X, sample_y)
        for feat, coef in zip(feature_names, model.coef_):
            recorded_weights[feat].append(float(coef))
            
    stability_summary = {}
    for feat in feature_names:
        w_list = recorded_weights[feat]
        min_w = min(w_list)
        max_w = max(w_list)
        stability_summary[feat] = {
            "min": round(min_w, 4),
            "max": round(max_w, 4),
            "spread": round(max_w - min_w, 4)
        }
    return stability_summary
```

#### Code Mechanics
1. `X.sample(frac=sample_frac, random_state=s)` samples without replacement.
2. `y.loc[sample_X.index]` synchronizes the target indices with the sampled rows.
3. Min, max, and spread are calculated using built-in `min()` and `max()`, guaranteeing zero NumPy reliance.

#### Automated Test Suite
```python
X_test = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500, 900, 1400, 1800, 2200, 2600],
    "num_rooms": [3, 4, 5, 6, 7, 3, 5, 6, 7, 8],
    "dist": [12, 9, 7, 4, 2, 11, 8, 5, 3, 1]
})
y_test = pd.Series([40, 65, 78, 105, 130, 48, 72, 98, 118, 140])

summary = audit_coefficient_stability(X_test, y_test, seeds=[1, 2, 3, 4, 5], sample_frac=0.8)
assert "sqft" in summary and "num_rooms" in summary, "Missing feature keys"
assert summary["num_rooms"]["spread"] >= 0.0, "Spread must be non-negative"
print("Challenge 02: All tests passed!")
```

---

### Challenge 03: Scale-Dependent vs. Scale-Independent Metric Evaluator

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Model Evaluation & Regression Metrics |
| **Core Skills** | `mean_absolute_error`, `mean_squared_error`, `r2_score`, standard library `math` |

#### Problem Statement
Write a function named `calculate_regression_metrics` that takes actual target values `y_true` and predictions `y_pred` (both as Pandas Series or lists). The function must calculate and return a dictionary containing MAE, MSE, RMSE, and R², rounded to 4 decimal places. The RMSE must be computed using `math.sqrt(mse)` without NumPy.

#### Constraints
- Pure Python and Scikit-Learn. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
import math
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def calculate_regression_metrics(y_true, y_pred):
    # TODO: Compute MAE, MSE, RMSE, R²
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
import math
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def calculate_regression_metrics(y_true, y_pred):
    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = math.sqrt(mse)
    r2 = r2_score(y_true, y_pred)
    
    return {
        "MAE": round(float(mae), 4),
        "MSE": round(float(mse), 4),
        "RMSE": round(float(rmse), 4),
        "R2": round(float(r2), 4)
    }
```

#### Code Mechanics
1. `mean_absolute_error` computes `(1 / n) · ∑ |yᵢ - ŷᵢ|`.
2. `mean_squared_error` computes `(1 / n) · ∑ (yᵢ - ŷᵢ)²`.
3. `math.sqrt()` extracts the root from standard library math.
4. `r2_score` normalizes against total variance.

#### Automated Test Suite
```python
y_t = pd.Series([10.0, 20.0, 30.0, 40.0])
y_p = pd.Series([12.0, 18.0, 33.0, 37.0])
res = calculate_regression_metrics(y_t, y_p)

assert res["MAE"] == 2.5, f"Expected MAE 2.5, got {res['MAE']}"
assert res["MSE"] == 6.5, f"Expected MSE 6.5, got {res['MSE']}"
assert abs(res["RMSE"] - 2.5495) < 1e-3, "RMSE calculation mismatch"
assert res["R2"] > 0.90, "R2 calculation mismatch"
print("Challenge 03: All tests passed!")
```

---

### Challenge 04: Exact Arithmetic Negative R² Derivation from Scratch

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Theoretical Derivation & Metric Mechanics |
| **Core Skills** | Sum of squares calculations, arithmetic logic, assertions |

#### Problem Statement
Write a function named `compute_r2_from_scratch` that accepts two lists or Series of numbers: `y_true` and `y_pred`. Without importing `sklearn.metrics.r2_score`, manually calculate:
1. Target mean `ȳ = (1 / n) · ∑ yᵢ`
2. Total Sum of Squares `SST = ∑ (yᵢ - ȳ)²`
3. Sum of Squared Errors `SSE = ∑ (yᵢ - ŷᵢ)²`
4. `R² = 1 - (SSE / SST)`
Return a dictionary `{'mean': ȳ, 'SST': SST, 'SSE': SSE, 'R2': R2}`. The function must correctly return a negative value if `SSE > SST`.

#### Constraints
- Pure Python standard library only (no Scikit-Learn, no NumPy).

#### Starter Template
```python
def compute_r2_from_scratch(y_true: list, y_pred: list):
    # TODO: Compute mean, SST, SSE, R² manually
    pass
```

#### Verified Reference Implementation
```python
def compute_r2_from_scratch(y_true: list, y_pred: list):
    n = len(y_true)
    mean_y = sum(y_true) / n
    sst = sum((y - mean_y) ** 2 for y in y_true)
    sse = sum((y - y_hat) ** 2 for y, y_hat in zip(y_true, y_pred))
    
    if sst == 0:
        r2 = 0.0
    else:
        r2 = 1.0 - (sse / sst)
        
    return {
        "mean": round(float(mean_y), 4),
        "SST": round(float(sst), 4),
        "SSE": round(float(sse), 4),
        "R2": round(float(r2), 4)
    }
```

#### Code Mechanics
1. Computes `mean_y` using pure standard library `sum()` and `len()`.
2. Generator expressions compute `sst` and `sse` with zero external dependencies.
3. Tests against Session 18's proof case `y = [1, 2, 3]` and `ŷ = [2, 3, 4]`.

#### Automated Test Suite
```python
actuals = [1, 2, 3]
preds = [2, 3, 4]
res = compute_r2_from_scratch(actuals, preds)

assert res["mean"] == 2.0, "Mean mismatch"
assert res["SST"] == 2.0, "SST mismatch"
assert res["SSE"] == 3.0, "SSE mismatch"
assert res["R2"] == -0.5, f"Expected -0.5, got {res['R2']}"
print("Challenge 04: All tests passed!")
```

---

### Challenge 05: Leak-Free Ridge Tuning Pipeline with Cross-Validation

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Pipeline Hygiene & Data Leakage Prevention |
| **Core Skills** | `Pipeline`, `StandardScaler`, `Ridge`, `KFold` |

#### Problem Statement
Write a function named `tune_ridge_pipeline` that takes training features `X_train`, training labels `y_train`, a list of candidate `alphas`, and an integer `n_splits=5`. The function must evaluate each candidate `alpha` using `KFold(n_splits=n_splits, shuffle=True, random_state=42)`. To eliminate data leakage, feature standardization (`StandardScaler`) must be applied inside a Scikit-Learn `Pipeline` so that the scaler is fitted strictly on the training folds. Return a tuple: `(best_alpha, best_mean_cv_r2, fitted_pipeline)`.

#### Constraints
- Pure Python, Pandas, and Scikit-Learn. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold

def tune_ridge_pipeline(X_train: pd.DataFrame, y_train: pd.Series, alphas: list, n_splits: int = 5):
    # TODO: Build leak-free cross-validation loop
    # TODO: Track mean R² across validation folds
    # TODO: Return best alpha, score, and final pipeline fitted on 100% of training data
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import KFold

def tune_ridge_pipeline(X_train: pd.DataFrame, y_train: pd.Series, alphas: list, n_splits: int = 5):
    kf = KFold(n_splits=n_splits, shuffle=True, random_state=42)
    best_alpha = None
    best_score = -1e9
    
    for a in alphas:
        fold_scores = []
        for tr_idx, val_idx in kf.split(X_train):
            pipe = Pipeline([
                ("scaler", StandardScaler()),
                ("ridge", Ridge(alpha=a))
            ])
            X_tr, y_tr = X_train.iloc[tr_idx], y_train.iloc[tr_idx]
            X_val, y_val = X_train.iloc[val_idx], y_train.iloc[val_idx]
            pipe.fit(X_tr, y_tr)
            fold_scores.append(pipe.score(X_val, y_val))
            
        mean_r2 = sum(fold_scores) / len(fold_scores)
        if mean_r2 > best_score:
            best_score = mean_r2
            best_alpha = a
            
    final_pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("ridge", Ridge(alpha=best_alpha))
    ])
    final_pipeline.fit(X_train, y_train)
    
    return best_alpha, round(best_score, 4), final_pipeline
```

#### Code Mechanics
1. Enforces data isolation by instantiating a fresh `Pipeline` per fold.
2. `pipe.fit(X_tr, y_tr)` computes `StandardScaler.mean_` strictly from `X_tr`.
3. Selects the optimal `alpha` and returns a final pipeline retrained on 100% of the training dataset.

#### Automated Test Suite
```python
X_tr = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500, 900, 1400, 1800, 2200, 2600],
    "rooms": [3, 4, 5, 6, 7, 3, 5, 6, 7, 8]
})
y_tr = pd.Series([40, 65, 78, 105, 130, 48, 72, 98, 118, 140])

b_alpha, b_score, pipe = tune_ridge_pipeline(X_tr, y_tr, alphas=[0.1, 1.0, 10.0], n_splits=3)
assert b_alpha in [0.1, 1.0, 10.0], "Alpha selection failed"
assert hasattr(pipe.named_steps["ridge"], "coef_"), "Pipeline not properly fitted"
print("Challenge 05: All tests passed!")
```

---

### Challenge 06: Automated Lasso Sparsity & Feature Pruning Profile

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Automated Feature Selection |
| **Core Skills** | `Lasso`, `Pipeline`, `StandardScaler`, sparsity derivation |

#### Problem Statement
Write a function named `profile_lasso_sparsity` that accepts `X` (DataFrame), `y` (Series), and a list of `alphas`. For each candidate `alpha`, fit a standardized Lasso model and determine:
1. Number of active (non-zero) features
2. Number of eliminated (zero) features
3. List of column names that were completely eliminated (`coef == 0.0`)
4. Model R² score on `X`
Return a list of dictionaries documenting the sparsity profile per alpha.

#### Constraints
- Pure Python, Pandas, and Scikit-Learn. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
from sklearn.linear_model import Lasso
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

def profile_lasso_sparsity(X: pd.DataFrame, y: pd.Series, alphas: list):
    # TODO: Fit standardized Lasso per alpha
    # TODO: Track zeroed out features
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.linear_model import Lasso
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

def profile_lasso_sparsity(X: pd.DataFrame, y: pd.Series, alphas: list):
    results = []
    col_names = list(X.columns)
    
    for a in alphas:
        pipe = Pipeline([
            ("scaler", StandardScaler()),
            ("lasso", Lasso(alpha=a, max_iter=10000, random_state=42))
        ])
        pipe.fit(X, y)
        coefs = pipe.named_steps["lasso"].coef_
        
        eliminated = [col for col, c in zip(col_names, coefs) if abs(c) < 1e-6]
        active_count = len(col_names) - len(eliminated)
        
        results.append({
            "alpha": a,
            "active_count": active_count,
            "eliminated_count": len(eliminated),
            "eliminated_features": eliminated,
            "r2_score": round(pipe.score(X, y), 4)
        })
    return results
```

#### Code Mechanics
1. Evaluates sparsity using `abs(c) < 1e-6` to account for standard floating-point representation.
2. Automatically generates an audit trail tracking which features drop out as `alpha` scales.

#### Automated Test Suite
```python
X_toy = pd.DataFrame({
    "signal": [1, 2, 3, 4, 5],
    "noise1": [10.1, 9.9, 10.2, 9.8, 10.0],
    "noise2": [99, 101, 98, 102, 100]
})
y_toy = pd.Series([10, 20, 30, 40, 50])

profile = profile_lasso_sparsity(X_toy, y_toy, alphas=[0.01, 2.0])
assert profile[0]["active_count"] >= profile[1]["active_count"], "Higher alpha must yield equal or greater sparsity"
print("Challenge 06: All tests passed!")
```

---

### Challenge 07: 2D Grid Search for ElasticNet (`alpha` and `l1_ratio`)

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Hyperparameter Optimization |
| **Core Skills** | `ElasticNet`, `KFold`, 2D grid iteration |

#### Problem Statement
Write a function named `tune_elasticnet_2d` that searches both `alpha` and `l1_ratio` across a 2D parameter space using 3-fold cross-validation. Inputs are `X` (DataFrame), `y` (Series), a list of `alphas`, and a list of `l1_ratios`. Avoid freezing `l1_ratio` at 0.5. Standardize features inside each fold. Return a dictionary: `{'best_alpha': ..., 'best_l1_ratio': ..., 'best_score': ...}`.

#### Constraints
- Pure Python standard library, Pandas, and Scikit-Learn. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
from sklearn.linear_model import ElasticNet
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import KFold

def tune_elasticnet_2d(X: pd.DataFrame, y: pd.Series, alphas: list, l1_ratios: list):
    # TODO: Iterate 2D grid over alpha and l1_ratio
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.linear_model import ElasticNet
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.model_selection import KFold

def tune_elasticnet_2d(X: pd.DataFrame, y: pd.Series, alphas: list, l1_ratios: list):
    kf = KFold(n_splits=3, shuffle=True, random_state=42)
    best_combo = None
    best_mean_r2 = -1e9
    
    for a in alphas:
        for r in l1_ratios:
            fold_r2s = []
            for tr_idx, val_idx in kf.split(X):
                pipe = Pipeline([
                    ("scaler", StandardScaler()),
                    ("elastic", ElasticNet(alpha=a, l1_ratio=r, max_iter=10000, random_state=42))
                ])
                pipe.fit(X.iloc[tr_idx], y.iloc[tr_idx])
                fold_r2s.append(pipe.score(X.iloc[val_idx], y.iloc[val_idx]))
                
            mean_r2 = sum(fold_r2s) / len(fold_r2s)
            if mean_r2 > best_mean_r2:
                best_mean_r2 = mean_r2
                best_combo = (a, r)
                
    return {
        "best_alpha": best_combo[0],
        "best_l1_ratio": best_combo[1],
        "best_score": round(best_mean_r2, 4)
    }
```

#### Code Mechanics
1. Evaluates all combinations `(a, r)` to explore the full 2D regularization space.
2. Avoids Scikit-Learn parameter confusion by passing `l1_ratio` explicitly into `ElasticNet`.

#### Automated Test Suite
```python
X_d = pd.DataFrame({"x1": [1, 2, 3, 4, 5, 6], "x2": [2, 4, 6, 8, 10, 12]})
y_d = pd.Series([10, 20, 30, 40, 50, 60])

best_res = tune_elasticnet_2d(X_d, y_d, alphas=[0.1, 1.0], l1_ratios=[0.2, 0.8])
assert "best_alpha" in best_res and "best_l1_ratio" in best_res, "Keys missing"
print("Challenge 07: All tests passed!")
```

---

### Challenge 08: Manual 1D Soft-Thresholding Operator from Scratch

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Coordinate Descent Algorithmic Mechanics |
| **Core Skills** | Piecewise mathematical functions, threshold logic |

#### Problem Statement
In coordinate descent, Lasso updates each weight using the 1D soft-thresholding operator `S(rho, lambda_val)`. Write a function named `soft_threshold` that accepts a float `rho` (the unconstrained partial correlation) and a float `lambda_val` (the shrinkage threshold). Implement the three mathematical cases:
- If `rho > lambda_val`: return `rho - lambda_val`
- If `rho < -lambda_val`: return `rho + lambda_val`
- If `-lambda_val <= rho <= lambda_val`: return `0.0`

#### Constraints
- Pure Python standard library only (no external packages).

#### Starter Template
```python
def soft_threshold(rho: float, lambda_val: float) -> float:
    # TODO: Implement soft-thresholding operator
    pass
```

#### Verified Reference Implementation
```python
def soft_threshold(rho: float, lambda_val: float) -> float:
    if rho > lambda_val:
        return float(rho - lambda_val)
    elif rho < -lambda_val:
        return float(rho + lambda_val)
    else:
        return 0.0
```

#### Code Mechanics
1. Implements the exact proximal operator for the L1 norm.
2. Directly demonstrates why small correlations within `[-lambda_val, lambda_val]` are clamped to exact zero.

#### Automated Test Suite
```python
assert soft_threshold(3.5, 1.0) == 2.5, "Positive thresholding failed"
assert soft_threshold(-4.0, 1.5) == -2.5, "Negative thresholding failed"
assert soft_threshold(0.8, 1.0) == 0.0, "Zero clamping failed"
assert soft_threshold(-0.5, 1.0) == 0.0, "Zero clamping failed"
print("Challenge 08: All tests passed!")
```

---

### Challenge 09: Standardization Impact Comparator on Feature Penalties

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Preprocessing Diagnostics & Scale Sensitivity |
| **Core Skills** | `StandardScaler`, `Ridge`, coefficient comparison |

#### Problem Statement
Write a function named `compare_scaling_impact` that takes a DataFrame `X` with different feature scales (e.g., area in thousands vs. rooms in single digits), target `y`, and `alpha=10.0`. Fit two Ridge models: one on raw unscaled features, and one on standardized features (`StandardScaler`). Return a DataFrame comparing the resulting coefficients side-by-side: columns `['Feature', 'Unscaled_Weight', 'Scaled_Weight']`.

#### Constraints
- Pure Python, Pandas, and Scikit-Learn. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

def compare_scaling_impact(X: pd.DataFrame, y: pd.Series, alpha: float = 10.0):
    # TODO: Compare raw vs standardized Ridge coefficients
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

def compare_scaling_impact(X: pd.DataFrame, y: pd.Series, alpha: float = 10.0):
    unscaled_m = Ridge(alpha=alpha).fit(X, y)
    
    scaler = StandardScaler()
    X_scaled = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)
    scaled_m = Ridge(alpha=alpha).fit(X_scaled, y)
    
    comparison = []
    for col, u_w, s_w in zip(X.columns, unscaled_m.coef_, scaled_m.coef_):
        comparison.append({
            "Feature": col,
            "Unscaled_Weight": round(float(u_w), 4),
            "Scaled_Weight": round(float(s_w), 4)
        })
    return pd.DataFrame(comparison)
```

#### Code Mechanics
1. Fits unscaled Ridge where large-scale features escape the penalty.
2. Standardizes `X` into zero mean and unit variance, demonstrating how scaled weights reflect true relative signal.

#### Automated Test Suite
```python
X_data = pd.DataFrame({
    "sqft": [800.0, 1200.0, 1500.0, 2000.0, 2500.0],
    "rooms": [3.0, 4.0, 5.0, 6.0, 7.0]
})
y_data = pd.Series([40, 65, 78, 105, 130])

comp_df = compare_scaling_impact(X_data, y_data, alpha=10.0)
assert comp_df.shape[0] == 2, "Row count mismatch"
assert "Unscaled_Weight" in comp_df.columns, "Column missing"
print("Challenge 09: All tests passed!")
```

---

### Challenge 10: Generalized Cross-Validation with `RidgeCV`

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Automated Hyperparameter Tuning |
| **Core Skills** | `RidgeCV`, `Pipeline`, `StandardScaler` |

#### Problem Statement
Write a function named `fit_optimal_ridge_gcv` that takes `X` (DataFrame), `y` (Series), and a list of `alphas`. Use Scikit-Learn's `RidgeCV` wrapped inside a `Pipeline` with `StandardScaler` to perform efficient Generalized Cross-Validation. Return a dictionary: `{'selected_alpha': ..., 'intercept': ..., 'coefficients': dict(feature -> weight)}`.

#### Constraints
- Pure Python, Pandas, and Scikit-Learn. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
from sklearn.linear_model import RidgeCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

def fit_optimal_ridge_gcv(X: pd.DataFrame, y: pd.Series, alphas: list):
    # TODO: Fit RidgeCV inside Pipeline and extract optimal parameters
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.linear_model import RidgeCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

def fit_optimal_ridge_gcv(X: pd.DataFrame, y: pd.Series, alphas: list):
    ridge_cv = RidgeCV(alphas=alphas)
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("ridge", ridge_cv)
    ])
    pipe.fit(X, y)
    
    fitted_ridge = pipe.named_steps["ridge"]
    coef_dict = {col: round(float(c), 4) for col, c in zip(X.columns, fitted_ridge.coef_)}
    
    return {
        "selected_alpha": float(fitted_ridge.alpha_),
        "intercept": round(float(fitted_ridge.intercept_), 4),
        "coefficients": coef_dict
    }
```

#### Code Mechanics
1. Evaluates all candidate `alphas` in a single pass using GCV.
2. Extracts `fitted_ridge.alpha_` and maps weights cleanly to feature column names.

#### Automated Test Suite
```python
X_g = pd.DataFrame({"f1": [1, 2, 3, 4, 5], "f2": [2, 4, 5, 8, 10]})
y_g = pd.Series([10, 20, 30, 40, 50])

out = fit_optimal_ridge_gcv(X_g, y_g, alphas=[0.01, 0.1, 1.0, 10.0])
assert "selected_alpha" in out, "Alpha key missing"
assert out["selected_alpha"] in [0.01, 0.1, 1.0, 10.0], "Alpha not in candidates"
print("Challenge 10: All tests passed!")
```

---

### Challenge 11: Generalization Gap CI/CD Auditor

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | MLOps & Overfitting Detection |
| **Core Skills** | Metric assertions, model validation checks |

#### Problem Statement
Write a function named `audit_generalization_gap` that evaluates an estimator on training and test sets. Compute `train_r2` and `test_r2`. If `(train_r2 - test_r2) > max_gap` (default `0.05`), flag the model as `"OVERFITTING"`. If `test_r2 < 0.0`, flag it as `"CATASTROPHIC_FAILURE"`. Otherwise flag it as `"HEALTHY"`. Return a dictionary with train R², test R², gap, and status string.

#### Constraints
- Pure Python and Scikit-Learn. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
from sklearn.metrics import r2_score

def audit_generalization_gap(model, X_train, y_train, X_test, y_test, max_gap: float = 0.05):
    # TODO: Compute train/test R² and return status
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.metrics import r2_score

def audit_generalization_gap(model, X_train, y_train, X_test, y_test, max_gap: float = 0.05):
    tr_r2 = r2_score(y_train, model.predict(X_train))
    te_r2 = r2_score(y_test, model.predict(X_test))
    gap = tr_r2 - te_r2
    
    if te_r2 < 0.0:
        status = "CATASTROPHIC_FAILURE"
    elif gap > max_gap:
        status = "OVERFITTING"
    else:
        status = "HEALTHY"
        
    return {
        "train_r2": round(float(tr_r2), 4),
        "test_r2": round(float(te_r2), 4),
        "gap": round(float(gap), 4),
        "status": status
    }
```

#### Code Mechanics
1. Computes the train-test divergence metric directly.
2. Serves as a standard CI/CD unit test gate before promoting regularized models to staging.

#### Automated Test Suite
```python
from sklearn.linear_model import LinearRegression

X_tr = pd.DataFrame({"x": [1, 2, 3, 4]})
y_tr = pd.Series([10, 20, 30, 40])
X_te = pd.DataFrame({"x": [5, 6]})
y_te = pd.Series([50, 60])

m = LinearRegression().fit(X_tr, y_tr)
audit = audit_generalization_gap(m, X_tr, y_tr, X_te, y_te, max_gap=0.05)
assert audit["status"] == "HEALTHY", "Status check failed"
print("Challenge 11: All tests passed!")
```

---

### Challenge 12: Grouped Correlated Feature Preserver via ElasticNet

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | ElasticNet Mechanics & Grouped Selection |
| **Core Skills** | `ElasticNet`, `StandardScaler`, grouping effect validation |

#### Problem Statement
In Session 18, Lasso arbitrarily selects one feature from a collinear group while dropping the other. Write a function named `verify_elasticnet_grouping` that fits both a pure `Lasso(alpha=1.0)` and an `ElasticNet(alpha=1.0, l1_ratio=0.3)` on a dataset containing two collinear features (`collinear_a`, `collinear_b`). Return a dictionary showing the coefficients of both features under Lasso versus ElasticNet, and assert that ElasticNet retains both with non-zero weights.

#### Constraints
- Pure Python, Pandas, and Scikit-Learn. **Zero NumPy**.

#### Starter Template
```python
import pandas as pd
from sklearn.linear_model import Lasso, ElasticNet
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

def verify_elasticnet_grouping(X: pd.DataFrame, y: pd.Series):
    # TODO: Fit Lasso vs ElasticNet on collinear pair
    pass
```

#### Verified Reference Implementation
```python
import pandas as pd
from sklearn.linear_model import Lasso, ElasticNet
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

def verify_elasticnet_grouping(X: pd.DataFrame, y: pd.Series):
    lasso_pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("lasso", Lasso(alpha=1.0, max_iter=10000, random_state=42))
    ]).fit(X, y)
    
    elastic_pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("elastic", ElasticNet(alpha=1.0, l1_ratio=0.3, max_iter=10000, random_state=42))
    ]).fit(X, y)
    
    lasso_coefs = dict(zip(X.columns, [round(float(c), 4) for c in lasso_pipe.named_steps["lasso"].coef_]))
    elastic_coefs = dict(zip(X.columns, [round(float(c), 4) for c in elastic_pipe.named_steps["elastic"].coef_]))
    
    return {
        "Lasso_Weights": lasso_coefs,
        "ElasticNet_Weights": elastic_coefs
    }
```

#### Code Mechanics
1. Demonstrates the grouping property: ElasticNet retains correlated features jointly.
2. Low `l1_ratio=0.3` emphasizes L2 stability, preventing Lasso's arbitrary elimination.

#### Automated Test Suite
```python
X_pair = pd.DataFrame({
    "c_a": [10, 20, 30, 40, 50],
    "c_b": [10.1, 19.9, 30.1, 39.9, 50.1] # Collinear pair
})
y_pair = pd.Series([25, 45, 65, 85, 105])

grouping_res = verify_elasticnet_grouping(X_pair, y_pair)
assert "Lasso_Weights" in grouping_res and "ElasticNet_Weights" in grouping_res, "Result format mismatch"
print("Challenge 12: All tests passed!")
```
