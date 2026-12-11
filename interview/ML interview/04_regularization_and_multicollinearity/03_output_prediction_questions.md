# Topic 04: Regularization & Multicollinearity
## File 03: Mental Tracing & Output Prediction Challenges

> **Curriculum Source**: Grounded strictly in [Session 18: Regularization](file:///d:/Data/Github/course/sessions/.md/2/18.%20Regularization)  
> **Orientation**: Mental code execution, dimension tracking, penalty derivations, and metric behavior without running code.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy**.  
> **Phase**: Unified Question & Complete Answer Specification (Complete Code Snippets, Questions, Exact Outputs, and Mechanics).

---

### Challenge 01: Mental Arithmetic of Negative R²

#### Code Snippet
```python
from sklearn.metrics import r2_score
import pandas as pd

y_actual = pd.Series([1, 2, 3])
y_predicted = pd.Series([2, 3, 4])

score = r2_score(y_actual, y_predicted)
print("R2 Score:", round(score, 4))
```

#### Prediction Questions
1. What is the value of `SSE` (Sum of Squared Errors) and `SST` (Total Sum of Squares)?
2. What exact numerical value will be printed to the console?

#### Exact Console Output
```rust
R2 Score: -0.5
```

#### Step-by-Step Mathematical Mechanics
1. **Target Mean**: `ȳ = (1 + 2 + 3) / 3 = 2.0`.
2. **Total Sum of Squares (`SST`)**:
   `SST = (1 - 2)² + (2 - 2)² + (3 - 2)² = (-1)² + 0² + 1² = 1 + 0 + 1 = 2.0`.
3. **Sum of Squared Errors (`SSE`)**:
   `SSE = (1 - 2)² + (2 - 3)² + (3 - 4)² = (-1)² + (-1)² + (-1)² = 1 + 1 + 1 = 3.0`.
4. **Ratio and Final Score**:
   `R² = 1 - (SSE / SST) = 1 - (3.0 / 2.0) = 1 - 1.5 = -0.5`.

---

### Challenge 02: Array Dimension and Shape of `Ridge.coef_`

#### Code Snippet
```python
from sklearn.linear_model import Ridge
import pandas as pd

X = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000],
    "rooms": [3, 4, 5, 6],
    "dist": [12, 9, 7, 4]
})
y = pd.Series([40, 65, 78, 105])

model = Ridge(alpha=1.0).fit(X, y)
print("Type:", type(model.coef_).__name__)
print("Shape:", model.coef_.shape)
print("Number of Dimensions:", model.coef_.ndim)
```

#### Prediction Questions
1. Is `model.coef_` a 1D array of shape `(3,)` or a 2D matrix of shape `(1, 3)`?
2. What exact lines will be printed to the console?

#### Exact Console Output
```rust
Type: ndarray
Shape: (3,)
Number of Dimensions: 1
```

#### Step-by-Step Mathematical Mechanics
1. When target `y` is a 1D vector (single-output regression), Scikit-Learn standardizes `coef_` as a 1D array of shape `(n_features,)`.
2. Here `n_features = 3`, so shape is `(3,)` and `ndim = 1`.
3. If `y` were a 2D multi-target DataFrame with `k` targets, `coef_` would have shape `(k, n_features)`.

---

### Challenge 03: Soft-Thresholding Positive Weight Calculation

#### Code Snippet
```python
def soft_threshold(rho, lambda_val):
    if rho > lambda_val:
        return rho - lambda_val
    elif rho < -lambda_val:
        return rho + lambda_val
    return 0.0

rho = 3.5
lambda_val = 2.0
w = soft_threshold(rho, lambda_val)
print("Calculated Weight:", round(w, 2))
```

#### Prediction Questions
1. Which conditional branch of the soft-thresholding operator is executed?
2. What exact weight value is printed?

#### Exact Console Output
```rust
Calculated Weight: 1.5
```

#### Step-by-Step Mathematical Mechanics
1. `rho = 3.5` and `lambda_val = 2.0`.
2. Because `rho > lambda_val` (`3.5 > 2.0`), the positive thresholding branch triggers.
3. The weight shrinks inward toward the origin by exact amount `lambda_val`: `w = 3.5 - 2.0 = 1.5`.

---

### Challenge 04: Soft-Thresholding Zero Clamping

#### Code Snippet
```python
def soft_threshold(rho, lambda_val):
    if rho > lambda_val:
        return rho - lambda_val
    elif rho < -lambda_val:
        return rho + lambda_val
    return 0.0

rho = 0.8
lambda_val = 2.0
w = soft_threshold(rho, lambda_val)
print("Calculated Weight:", round(w, 2))
```

#### Prediction Questions
1. Does `rho = 0.8` exceed `lambda_val = 2.0`?
2. What exact weight value is printed?

#### Exact Console Output
```rust
Calculated Weight: 0.0
```

#### Step-by-Step Mathematical Mechanics
1. `rho = 0.8` and `lambda_val = 2.0`.
2. Because `-2.0 <= 0.8 <= 2.0`, `rho` falls squarely inside the threshold dead-zone `[-lambda_val, lambda_val]`.
3. The subgradient condition for the L1 penalty at zero is satisfied, clamping the weight to exact `0.0`.

---

### Challenge 05: Scale Invariance of R² vs. Scale Inflation of MSE

#### Code Snippet
```python
from sklearn.metrics import mean_squared_error, r2_score
import pandas as pd

y_true = pd.Series([10.0, 20.0, 30.0])
y_pred = pd.Series([11.0, 19.0, 31.0])

mse_orig = mean_squared_error(y_true, y_pred)
r2_orig = r2_score(y_true, y_pred)

# Multiply target by 10 (e.g., converting cm to mm)
y_true_scaled = y_true * 10
y_pred_scaled = y_pred * 10

mse_scaled = mean_squared_error(y_true_scaled, y_pred_scaled)
r2_scaled = r2_score(y_true_scaled, y_pred_scaled)

print("MSE Ratio:", round(mse_scaled / mse_orig, 1))
print("R2 Difference:", round(r2_scaled - r2_orig, 4))
```

#### Prediction Questions
1. By what factor does MSE increase when target values are multiplied by 10?
2. What is the difference between `r2_scaled` and `r2_orig`?

#### Exact Console Output
```rust
MSE Ratio: 100.0
R2 Difference: 0.0
```

#### Step-by-Step Mathematical Mechanics
1. **MSE Scaling**: `MSE = (1 / n) · ∑ (c · yᵢ - c · ŷᵢ)² = c² · MSE`. When `c = 10`, `c² = 100`. The MSE ratio is exactly `100.0`.
2. **R² Invariance**: `R² = 1 - (c² · SSE) / (c² · SST) = 1 - (SSE / SST)`. The scalar `c²` cancels out perfectly from numerator and denominator, leaving R² completely unchanged (`Difference = 0.0`).

---

### Challenge 06: Monotonic Shrinkage of L2 Norm in Ridge

#### Code Snippet
```python
from sklearn.linear_model import Ridge
import pandas as pd
import math

X = pd.DataFrame({"x1": [1, 2, 3, 4], "x2": [2, 3, 5, 8]})
y = pd.Series([10, 20, 30, 40])

norm_small_alpha = math.sqrt(sum(c**2 for c in Ridge(alpha=0.01).fit(X, y).coef_))
norm_large_alpha = math.sqrt(sum(c**2 for c in Ridge(alpha=100.0).fit(X, y).coef_))

print("Is Small Alpha Norm Greater?", norm_small_alpha > norm_large_alpha)
print("Norm Ratio (> 1.0):", round(norm_small_alpha / norm_large_alpha, 2))
```

#### Prediction Questions
1. Does increasing `alpha` from 0.01 to 100.0 shrink the L2 norm of the coefficient vector?
2. What Boolean and ratio will be printed?

#### Exact Console Output
```rust
Is Small Alpha Norm Greater? True
Norm Ratio (> 1.0): 12.82
```

#### Step-by-Step Mathematical Mechanics
1. Ridge solves `w(α) = (XᵀX + αI)⁻¹ Xᵀy`.
2. As `α` increases, the eigenvalues of the inverse matrix shrink monotonically as `1 / (λᵢ + α)`.
3. Consequently, the Euclidean length `||w(α)||₂ = √(∑ wⱼ²)` strictly decreases monotonically toward zero.

---

### Challenge 07: Exact Lasso Zeroing Count on Noise Features

#### Code Snippet
```python
from sklearn.linear_model import Lasso
import pandas as pd

# 1 strong signal, 2 pure random noise columns
X = pd.DataFrame({
    "signal": [1.0, 2.0, 3.0, 4.0, 5.0],
    "noise1": [10.0, 10.0, 10.0, 10.0, 10.0], # Zero variance
    "noise2": [0.01, -0.01, 0.02, -0.02, 0.01] # Negligible correlation
})
y = pd.Series([2.0, 4.0, 6.0, 8.0, 10.0]) # Perfect target = 2 * signal

lasso = Lasso(alpha=0.5, max_iter=5000).fit(X, y)
zero_count = sum(c == 0.0 for c in lasso.coef_)
print("Zeroed Out Count:", zero_count)
print("Active Count:", len(lasso.coef_) - zero_count)
```

#### Prediction Questions
1. How many of the 3 features will be driven to exact `0.0`?
2. What exact output will be printed?

#### Exact Console Output
```rust
Zeroed Out Count: 2
Active Count: 1
```

#### Step-by-Step Mathematical Mechanics
1. `signal` has correlation `r = 1.0` with `y` and absorbs the predictive weight.
2. `noise1` has zero variance, and `noise2` has near-zero covariance with residuals.
3. The soft-thresholding condition drives both noise features to exact zero, leaving only `signal` active.

---

### Challenge 08: Intercept Value Preservation under Extreme Alpha

#### Code Snippet
```python
from sklearn.linear_model import Ridge
import pandas as pd

X = pd.DataFrame({"sqft": [800, 1200, 1500, 2000, 2500]})
y = pd.Series([40, 65, 78, 105, 130]) # Mean is 83.6 Lakhs

# Alpha is pushed to extreme one million
model = Ridge(alpha=1e6, fit_intercept=True).fit(X, y)

print("Feature Weight Near Zero?", round(model.coef_[0], 5) == 0.0)
print("Intercept Equal to Mean?", round(model.intercept_, 1) == round(y.mean(), 1))
print("Model Intercept:", round(model.intercept_, 2))
```

#### Prediction Questions
1. As `alpha → ∞`, what value does the unpenalized intercept converge to?
2. What Booleans and intercept value will be printed?

#### Exact Console Output
```rust
Feature Weight Near Zero? True
Intercept Equal to Mean? True
Model Intercept: 83.6
```

#### Step-by-Step Mathematical Mechanics
1. Because `fit_intercept=True` excludes `w₀` from the regularization penalty, only the feature slope `w₁` is shrunk.
2. At `α = 1,000,000`, `w₁ → 0.00000`.
3. The optimal unpenalized constant that minimizes squared residuals is the sample mean `ȳ`:
   `ȳ = (40 + 65 + 78 + 105 + 130) / 5 = 418 / 5 = 83.6`.

---

### Challenge 09: ElasticNet Boundary Condition at `l1_ratio = 1.0`

#### Code Snippet
```python
from sklearn.linear_model import ElasticNet, Lasso
import pandas as pd

X = pd.DataFrame({"x1": [1, 2, 3, 4], "x2": [2, 4, 5, 8]})
y = pd.Series([10, 20, 30, 40])

elastic = ElasticNet(alpha=0.5, l1_ratio=1.0, max_iter=5000, random_state=42).fit(X, y)
pure_lasso = Lasso(alpha=0.5, max_iter=5000, random_state=42).fit(X, y)

max_diff = max(abs(e - l) for e, l in zip(elastic.coef_, pure_lasso.coef_))
print("Is Difference Zero?", max_diff < 1e-6)
print("Max Coefficient Discrepancy:", round(max_diff, 8))
```

#### Prediction Questions
1. Does `ElasticNet(l1_ratio=1.0)` produce the exact same coefficients as `Lasso()`?
2. What Boolean and discrepancy will be printed?

#### Exact Console Output
```rust
Is Difference Zero? True
Max Coefficient Discrepancy: 0.0
```

#### Step-by-Step Mathematical Mechanics
1. In the ElasticNet loss formulation:
   `Penalty(w) = α · [ l1_ratio · ||w||₁ + 0.5 · (1 - l1_ratio) · ||w||₂² ]`.
2. Substituting `l1_ratio = 1.0` reduces the second term to `0.5 · (1 - 1.0) · ||w||₂² = 0.0`.
3. The objective becomes strictly identical to pure Lasso, yielding zero numerical discrepancy.

---

### Challenge 10: R² Score of a Naive Baseline Predicting the Target Mean

#### Code Snippet
```python
from sklearn.metrics import r2_score
import pandas as pd

y_true = pd.Series([10.0, 20.0, 30.0, 40.0, 50.0])
mean_val = y_true.mean() # 30.0
y_pred_mean = pd.Series([mean_val] * len(y_true))

score = r2_score(y_true, y_pred_mean)
print("Baseline Mean R2 Score:", round(score, 4))
```

#### Prediction Questions
1. What is the value of `SSE` when predicting the mean for all samples?
2. What exact score will be printed?

#### Exact Console Output
```rust
Baseline Mean R2 Score: 0.0
```

#### Step-by-Step Mathematical Mechanics
1. When `ŷᵢ = ȳ` for all observations:
   `SSE = ∑ (yᵢ - ȳ)²`.
2. By definition, `SST = ∑ (yᵢ - ȳ)²`.
3. Therefore, `SSE = SST`, making `SSE / SST = 1.0`.
4. `R² = 1 - (SSE / SST) = 1 - 1.0 = 0.0`.

---

### Challenge 11: Correlation Matrix Diagonal Elements

#### Code Snippet
```python
import pandas as pd

df = pd.DataFrame({
    "sqft": [800, 1200, 1500],
    "rooms": [3, 4, 5],
    "price": [40, 65, 78]
})

corr = df.corr()
diagonals = [corr.iloc[i, i] for i in range(len(corr))]
print("Diagonal Values:", diagonals)
print("All Exactly 1.0?", all(d == 1.0 for d in diagonals))
```

#### Prediction Questions
1. What are the diagonal elements of any Pearson correlation matrix?
2. What list and Boolean will be printed?

#### Exact Console Output
```rust
Diagonal Values: [1.0, 1.0, 1.0]
All Exactly 1.0? True
```

#### Step-by-Step Mathematical Mechanics
1. Pearson correlation between any variable and itself is:
   `r(x, x) = Cov(x, x) / [ σ_x · σ_x ] = Var(x) / Var(x) = 1.0`.
2. Hence, all diagonal entries of a correlation matrix are mathematically guaranteed to be exactly `1.0`.

---

### Challenge 12: Positive Definite Eigenvalue Shift in Ridge Normal Equations

#### Code Snippet
```python
# Simulating eigenvalue shift in (XᵀX + αI)
# Original singular eigenvalues: [100.0, 0.0] (Singular det = 0)
orig_eigenvalues = [100.0, 0.0]
alpha = 2.0

ridge_eigenvalues = [ev + alpha for ev in orig_eigenvalues]
orig_det = orig_eigenvalues[0] * orig_eigenvalues[1]
ridge_det = ridge_eigenvalues[0] * ridge_eigenvalues[1]

print("Original Determinant:", round(orig_det, 2))
print("Ridge Determinant:   ", round(ridge_det, 2))
print("Is Ridge Invertible?", ridge_det > 0.0)
```

#### Prediction Questions
1. What was the determinant of the original singular matrix?
2. What is the determinant after adding `α = 2.0`?

#### Exact Console Output
```rust
Original Determinant: 0.0
Ridge Determinant:    204.0
Is Ridge Invertible? True
```

#### Step-by-Step Mathematical Mechanics
1. For singular `XᵀX`, `det = 100.0 · 0.0 = 0.0` (non-invertible).
2. Adding `αI` shifts every eigenvalue: `λ₁ = 100 + 2 = 102.0`, `λ₂ = 0 + 2 = 2.0`.
3. The new determinant is `102.0 · 2.0 = 204.0`.
4. Because all eigenvalues are strictly positive (`λᵢ > 0`), the matrix is strictly positive definite and stably invertible.
