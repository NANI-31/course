# Level 1: Basic Conceptual Questions (01–10) – Verified Answers
## Topic 04: Regularization & Multicollinearity

> **Curriculum Source**: Grounded strictly in [Session 18: Regularization](file:///d:/Data/Github/course/sessions/.md/2/18.%20Regularization)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Unified Question & Complete Answer Specification (Zero NumPy Rule Applied)

---

### Question 01: What is the fundamental goal of regularization in linear regression, and how does it alter the standard Ordinary Least Squares (OLS) optimization objective?

#### Direct Answer
The fundamental goal of regularization is to prevent overfitting and stabilize parameter estimates by discouraging a model from fitting training noise too closely. It achieves this by adding an explicit penalty term proportional to coefficient magnitude to the standard Ordinary Least Squares (OLS) mean squared error loss function.

#### Technical Intuition & Mechanics
Standard OLS minimizes purely empirical training error without regard to the magnitude of the learned weights:

```rust
Loss_OLS(w) = (1 / n) · ∑ (yᵢ - ŷᵢ)²
```

When features are redundant, noisy, or collinear, OLS is free to assign massive, offsetting positive and negative coefficients to fit minor sample fluctuations. Regularization introduces an objective that balances two competing forces: goodness-of-fit versus model complexity:

```rust
Loss_Regularized(w) = Loss_OLS(w) + α · Penalty(w)
```

The hyperparameter `α` (lambda) controls the penalty's severity. When `α = 0`, the optimization reduces to plain OLS; as `α` increases, large weights become prohibitively expensive, constraining the optimization to smaller coefficient vectors that generalize better to unseen data.

#### Trade-offs & Production Considerations
- **Advantages**: Dramatically reduces model variance, prevents coefficients from exploding under multicollinearity, and improves generalization on unseen test splits.
- **Trade-offs**: Introduces slight mathematical bias on the training set (training error slightly increases) in exchange for a larger drop in test variance.
- **Failure Modes**: If `α` is set excessively high, the model is over-regularized and underfits, destroying predictive signal.

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import LinearRegression, Ridge
import pandas as pd

# Demonstrating the shift from unregularized OLS to regularized Ridge
X = pd.DataFrame({"sqft": [800, 1200, 1500, 2000, 2500], "rooms": [3, 4, 5, 6, 7]})
y = pd.Series([40, 65, 78, 105, 130])

ols = LinearRegression().fit(X, y)
ridge = Ridge(alpha=1.0).fit(X, y)

print("OLS Coefs:", {col: round(c, 4) for col, c in zip(X.columns, ols.coef_)})
print("Ridge Coefs:", {col: round(c, 4) for col, c in zip(X.columns, ridge.coef_)})
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Claiming that regularization "removes training errors completely" or "guarantees higher training accuracy." Regularization intentionally *increases* training error to reduce test error.
- **Interviewer Trap**: Believing regularization fixes data collection flaws or changes underlying feature correlations. It penalizes coefficient sizes; it does not change the data's raw correlation matrix.

---

### Question 02: What is the bias-variance tradeoff in supervised regression, and where does plain Linear Regression sit when given many correlated features?

#### Direct Answer
The bias-variance tradeoff describes the tension between two sources of error: bias (error from overly simplistic model assumptions) and variance (error from extreme sensitivity to fluctuations in the training set). When given many correlated or engineered features, plain Linear Regression shifts to high variance and low bias, readily overfitting noise.

#### Technical Intuition & Mechanics
Total expected prediction error decomposes into three components:

```rust
Total Error = Bias² + Variance + Irreducible Noise (σ²)
```

- **Bias**: The inability of a simple model to capture true patterns (underfitting). High bias causes poor performance on *both* training and test sets.
- **Variance**: The tendency of a flexible model to fit idiosyncrasies and random noise of a particular training sample (overfitting). High variance yields near-perfect training scores but significantly worse test performance.
- In Session 18's board exam analogy: A student who memorizes exact past questions has zero training error but high variance (fails on new questions), while a student who understands foundational concepts exhibits slight bias on past questions but generalizes reliably. Plain OLS with many predictors acts like the memorizing student.

#### Trade-offs & Production Considerations
- **Underfitting (High Bias)**: Solved by adding relevant features, polynomial interactions, or reducing `α`.
- **Overfitting (High Variance)**: Solved by collecting more training rows, removing redundant features, or applying regularization (increasing `α`).

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
import pandas as pd

# Demonstrating high variance signature: large train vs test gap
data = {
    "f1": [10, 20, 30, 40, 50, 60, 70, 80],
    "f2": [10.1, 19.9, 30.2, 39.8, 50.1, 59.9, 70.2, 79.8], # Collinear with f1
    "target": [25, 45, 62, 85, 105, 122, 145, 168]
}
df = pd.DataFrame(data)
X = df[["f1", "f2"]]
y = df["target"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
m = LinearRegression().fit(X_train, y_train)

print("Train R²:", round(r2_score(y_train, m.predict(X_train)), 4))
print("Test R²:", round(r2_score(y_test, m.predict(X_test)), 4))
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Assuming Linear Regression is *always* a high-bias, low-variance model. When the number of features approaches or exceeds sample count, or when features are highly collinear, OLS exhibits extreme variance.
- **Candidate Defense**: Explicitly state that model flexibility depends on the ratio of features to observations and the presence of collinearity, not just the model family.

---

### Question 03: What are the two primary symptoms that indicate a linear regression model is severely overfitting the training data?

#### Direct Answer
The first symptom is a substantial performance divergence between training and test metrics (e.g., training R² near 1.0 while test R² drops sharply). The second symptom is the presence of counter-intuitive, massive, and volatile coefficient values with offsetting signs across correlated features.

#### Technical Intuition & Mechanics
1. **Train-Test Metric Divergence**: When a model captures genuine underlying relationships, its error rate on unseen data mirrors its training error. When it fits noise, training residual error approaches zero while test residuals inflate (e.g., in Session 18 pre-read: Train MAE = 3.41 vs. Test MAE = 6.32; Train R² = 0.979 vs. Test R² = 0.917).
2. **Coefficient Pathologies (Sign Flips & Inflation)**: Without constraints, collinear predictors produce cancellation effects. For instance, in `housing_extended.csv`, `Bedrooms` received a coefficient of `-9.82` (suggesting extra bedrooms lower price) while engineered `Bedrooms_sq` absorbed a massive positive weight. Common sense and single-variable regressions prove bedrooms positively correlate with price, exposing the coefficient as an artifact of overfitting.

#### Trade-offs & Production Considerations
- Monitoring only training metrics during model development creates a false sense of security.
- In production, models with wild coefficients fail catastrophically when feature distributions experience slight real-world covariate drift.

#### Scikit-Learn Implementation
```python
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Verifying train vs test gap and examining coefficient magnitudes
def audit_overfitting(X_train, X_test, y_train, y_test):
    model = LinearRegression().fit(X_train, y_train)
    tr_r2 = r2_score(y_train, model.predict(X_train))
    te_r2 = r2_score(y_test, model.predict(X_test))
    gap = tr_r2 - te_r2
    
    print(f"Train R²: {tr_r2:.4f} | Test R²: {te_r2:.4f} | Gap: {gap:.4f}")
    for col, coef in zip(X_train.columns, model.coef_):
        print(f"  Feature '{col}' Coefficient: {coef:.4f}")
    return gap > 0.05
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Judging model health solely by a high training R² (e.g., "The model got 0.99 R², so it is ready for deployment").
- **Trap**: Assuming that negative coefficients always mean an inverse relationship in reality. In collinear OLS, a negative coefficient is frequently a mathematical balancing artifact.

---

### Question 04: How is Mean Absolute Error (MAE) calculated, and why is it considered a scale-dependent metric?

#### Direct Answer
Mean Absolute Error (MAE) is calculated as the average of the absolute differences between actual target values and predicted values: `MAE = (1 / n) · ∑ |yᵢ - ŷᵢ|`. It is scale-dependent because it is expressed in the exact same measurement units as the target variable, making its numerical magnitude uninterpretable without knowing the target's underlying scale.

#### Technical Intuition & Mechanics
The mathematical formula is:

```rust
MAE = (1 / n) · ∑ |yᵢ - ŷᵢ|
```

- **Linear Penalty**: MAE treats all errors proportionally: an error of 10 units is penalized exactly twice as much as an error of 5 units.
- **Robustness to Outliers**: Because errors are not squared, extreme residual outliers do not disproportionately dominate the loss gradient.
- **Scale Dependence**: If predicting house prices in Lakhs, an MAE of `5.75` means predictions are off by an average of 5.75 Lakhs. If the target is converted to single Rupees, the exact same model produces an MAE of `575,000`. Without knowing the target range, an isolated MAE number conveys no information about whether the fit is strong or poor.

#### Trade-offs & Production Considerations
- **Advantages**: Intuitive for business stakeholders; directly mirrors operational units (e.g., dollars off, liters off, minutes off).
- **Disadvantages**: Non-differentiable at zero (requires subgradient methods for optimization); scale dependency prevents comparing model accuracy across different datasets.

#### Scikit-Learn Implementation
```python
from sklearn.metrics import mean_absolute_error
import pandas as pd

y_true = pd.Series([40, 65, 78, 105, 130]) # Prices in Lakhs
y_pred = pd.Series([42, 63, 80, 101, 126])

mae_lakhs = mean_absolute_error(y_true, y_pred)
mae_rupees = mean_absolute_error(y_true * 100000, y_pred * 100000)

print(f"MAE in Lakhs: {mae_lakhs:.2f} Lakhs")
print(f"MAE in Rupees: {mae_rupees:.2f} Rupees (Exact same accuracy, different scale)")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Comparing MAE between two different target variables (e.g., stating "Model A with MAE 2.1 on temperature is better than Model B with MAE 45.0 on price").
- **Bar-Raiser Answer**: Emphasize that MAE requires pairing with normalized metrics like MAPE (Mean Absolute Percentage Error) or R² to evaluate relative explanatory power.

---

### Question 05: How is Mean Squared Error (MSE) calculated, and how does squaring errors affect the penalty on large residuals compared to MAE?

#### Direct Answer
Mean Squared Error (MSE) is calculated as the average of the squared differences between actual and predicted values: `MSE = (1 / n) · ∑ (yᵢ - ŷᵢ)²`. Squaring errors penalizes large residual deviations quadratically, making MSE significantly more sensitive to outliers and extreme prediction misses than MAE.

#### Technical Intuition & Mechanics
The mathematical formula is:

```rust
MSE = (1 / n) · ∑ (yᵢ - ŷᵢ)²
```

- **Quadratic Penalty Curve**:
  - An error of 1 unit contributes `1² = 1` to the sum.
  - An error of 2 units contributes `2² = 4` (4× penalty for 2× error).
  - An error of 10 units contributes `10² = 100` (100× penalty for 10× error).
- **Differentiability**: Unlike MAE's absolute value function, the squared loss function is smooth and everywhere continuously differentiable, allowing closed-form normal equation solutions and stable gradient descent updates.
- **Scale Inflation**: MSE expresses error in squared units (e.g., `Lakhs²`). In Session 18, an MSE of `1,099` is reported; evaluating whether `1,099 Lakhs²` is acceptable requires taking the square root (`RMSE ≈ 33.15 Lakhs`) or computing R².

#### Trade-offs & Production Considerations
- **Advantages**: Penalizes dangerous large errors heavily; aligns with statistical properties of Gaussian noise under maximum likelihood estimation.
- **Disadvantages**: A single bad data entry or extreme outlier can wildly inflate MSE and distort model parameters.

#### Scikit-Learn Implementation
```python
from sklearn.metrics import mean_squared_error
import pandas as pd

y_true = pd.Series([100, 100, 100, 100])
y_pred_small_errors = pd.Series([105, 95, 105, 95]) # Errors: 5, 5, 5, 5
y_pred_one_outlier = pd.Series([100, 100, 100, 120])   # Errors: 0, 0, 0, 20

# Both have the exact same sum of absolute errors (20 units), but different MSE
mse_small = mean_squared_error(y_true, y_pred_small_errors)
mse_outlier = mean_squared_error(y_true, y_pred_one_outlier)

print(f"MSE with small consistent errors: {mse_small:.2f}")
print(f"MSE with single outlier error:   {mse_outlier:.2f} (4x higher penalty)")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Forgetting that MSE's units are squared, leading to invalid statements like "The model is off by 1,099 dollars on average."
- **Trap**: Failing to recognize that OLS regression inherently minimizes MSE, which is why OLS is fragile when outliers exist.

---

### Question 06: How is R² (Coefficient of Determination) mathematically defined, and what does an R² score of 1.0 vs 0.0 indicate?

#### Direct Answer
R² is mathematically defined as the proportion of variance in the target variable explained by the regression model: `R² = 1 - (SSE / SST)`. An R² score of 1.0 indicates a perfect fit where the model explains 100% of the target's variance with zero residual error, while an R² of 0.0 indicates the model performs no better than a naive baseline that constantly predicts the target's mean.

#### Technical Intuition & Mechanics
The formula compares residual sum of squares (SSE) against total sum of squares (SST):

```rust
SSE (Sum of Squared Errors) = ∑ (yᵢ - ŷᵢ)²
SST (Total Sum of Squares)  = ∑ (yᵢ - ȳ)²

R² = 1 - (SSE / SST)
```

- **Scale Independence**: Because SSE is normalized by SST, R² is dimensionless and unitless, allowing direct comparison across different datasets and target scales.
- **R² = 1.0**: `SSE = 0`. Every predicted point `ŷᵢ` matches actual `yᵢ` exactly.
- **R² = 0.0**: `SSE = SST`. The model's predictions explain none of the spread around the mean; predicting `ȳ` for every row achieves the exact same error sum.
- **Benchmarks**: In Session 18 notes and tests, values above 0.7 indicate strong explanatory power, while scores below 0.5 are considered poor.

#### Trade-offs & Production Considerations
- **Advantages**: Normalized, easily interpretable variance metric; universally understood by business stakeholders.
- **Disadvantages**: In unregularized multiple linear regression, adding more features can *never* decrease training R², even if the added features are pure noise (motivating Adjusted R² and held-out test evaluation).

#### Scikit-Learn Implementation
```python
from sklearn.metrics import r2_score
import pandas as pd

y_true = pd.Series([10, 20, 30, 40, 50])
y_mean = pd.Series([30, 30, 30, 30, 30]) # Naive baseline predicting mean
y_perfect = pd.Series([10, 20, 30, 40, 50])

print("R² of perfect fit:    ", round(r2_score(y_true, y_perfect), 4))
print("R² of mean baseline: ", round(r2_score(y_true, y_mean), 4))
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Believing R² is simply the square of Pearson correlation `r` in all situations. `R² = r²` holds *only* for simple univariate linear regression on the training set; it does not hold for multiple regression or on held-out test data.
- **Interviewer Trap**: Stating that R² cannot be negative. R² can easily become negative on test sets.

---

### Question 07: Can R² be negative on held-out test data? Explain the mathematical condition under which R² < 0 occurs.

#### Direct Answer
Yes, R² can absolutely be negative on held-out test data. This occurs whenever the model's residual sum of squares exceeds the total sum of squares around the test mean (`SSE > SST`), meaning the model's predictions are worse than simply predicting the target variable's mean value for every test observation.

#### Technical Intuition & Mechanics
Consider the mathematical definition evaluated on a held-out test set:

```rust
R² = 1 - (SSE / SST)
```

- On the training set, OLS includes an intercept term and minimizes SSE, guaranteeing `0 ≤ SSE ≤ SST` and `0 ≤ R² ≤ 1`.
- On unseen test data, the model parameters `w` are fixed. If the model has overfit the training set, or if the test set has shifted, the predictions `ŷ` can diverge drastically from actual values `y`.
- When `SSE / SST > 1`, `1 - (SSE / SST)` becomes strictly negative.
- **The Session 18 Manual Proof**:
  - Actual values: `y = [1, 2, 3]` → Mean `ȳ = 2`
  - Model predictions: `ŷ = [2, 3, 4]`
  - `SSE = (1 - 2)² + (2 - 3)² + (3 - 4)² = (-1)² + (-1)² + (-1)² = 1 + 1 + 1 = 3`
  - `SST = (1 - 2)² + (2 - 2)² + (3 - 2)² = (-1)² + (0)² + (1)² = 1 + 0 + 1 = 2`
  - `R² = 1 - (3 / 2) = 1 - 1.5 = -0.5`

#### Trade-offs & Production Considerations
- A negative test R² is a critical production alert indicating catastrophic generalization failure.
- In automated model evaluation pipelines, any model with test `R² < 0` must be immediately rejected in favor of a trivial `DummyRegressor(strategy="mean")`.

#### Scikit-Learn Implementation
```python
from sklearn.metrics import r2_score
import pandas as pd

# Replicating Session 18's exact arithmetic proof in Scikit-Learn
y_actual = pd.Series([1, 2, 3])
y_predicted = pd.Series([2, 3, 4])

calculated_r2 = r2_score(y_actual, y_predicted)
print(f"Calculated R² score: {calculated_r2}") # Exactly -0.5
assert calculated_r2 == -0.5, "Proof failed: R² must equal -0.5"
```

#### Interviewer Trap & Red Flags
- **Disqualifying Red Flag**: Claiming that "Because R² has a square in its symbol, it can never be negative." The symbol R² is historical notation; it is a difference of ratios, not a squared quantity.
- **Trap**: Assuming negative R² indicates an error in Scikit-Learn's codebase. It is the mathematically correct evaluation of a model performing worse than the horizontal mean line.

---

### Question 08: In the Session 18 housing dataset (`housing_multicollinear.csv`), what target was being predicted, and what four predictor features were provided?

#### Direct Answer
In Session 18's `housing_multicollinear.csv`, the continuous target being predicted was `price_lakhs` (selling price of the house in lakhs). The four predictor features were `square_feet` (or `sqft`, floor area), `num_rooms` (number of rooms), `age_years` (property age in years), and `distance_center_km` (distance to the city center in kilometers).

#### Technical Intuition & Mechanics
The dataset architecture reflects a real-world tabular regression problem where multiple physical and geographical attributes describe an asset:

| Column Name | Data Type | Role | Practical Meaning |
| :--- | :--- | :--- | :--- |
| `square_feet` (`sqft`) | Continuous Numeric | Feature | Floor area of the property |
| `num_rooms` | Discrete Numeric | Feature | Total count of rooms |
| `age_years` | Continuous Numeric | Feature | Property age since construction |
| `distance_center_km` | Continuous Numeric | Feature | Distance from downtown city core |
| `price_lakhs` | Continuous Numeric | **Target (`y`)** | Property transaction value in Lakhs |

All four features are physically interlinked in urban development: larger houses tend to have more rooms, be newer, or sit farther out from dense urban cores. This inherent correlation structure serves as the benchmark foundation for studying multicollinearity throughout the session.

#### Trade-offs & Production Considerations
- Feeding raw physical dimensions without checking pairwise correlation causes linear models to fail the Gauss-Markov assumption of no perfect collinearity.
- In production housing valuation systems, feature engineering often introduces additional collinear terms (e.g., `sqft_per_room = sqft / num_rooms`), escalating the need for regularization.

#### Scikit-Learn Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split

# Session 18 Dataset Setup
df = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500],
    "num_rooms": [3, 4, 5, 6, 7],
    "age_years": [15, 10, 8, 5, 3],
    "distance_center_km": [12, 9, 7, 4, 2],
    "price_lakhs": [40, 65, 78, 105, 130]
})

X = df[["sqft", "num_rooms", "age_years", "distance_center_km"]]
y = df["price_lakhs"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("Features shape:", X.shape, "| Target entries:", len(y))
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Including `price_lakhs` inside the feature matrix `X`, creating target leakage.
- **Trap**: Assuming `distance_center_km` has a positive correlation with price. In urban economics, properties closer to the center (`distance = 2 km`) typically command higher prices (`price = 130 Lakhs`), producing a strong negative correlation (`-0.968`).

---

### Question 09: What mathematical penalty does Ridge regression add to the residual sum of squares, and what is its loss function formulation?

#### Direct Answer
Ridge regression adds an L2 penalty proportional to the sum of the squared coefficient weights: `α · ∑ wⱼ²`. Its loss function formulation is: `Loss_Ridge(w) = (1 / n) · ∑ (yᵢ - ŷᵢ)² + α · ∑ wⱼ²`, where `α ≥ 0` governs the regularization intensity.

#### Technical Intuition & Mechanics
The objective function balances empirical fit and weight shrinkage:

```rust
Loss_Ridge(w) = (1 / n) · ∑ (yᵢ - ŷᵢ)² + α · ∑ wⱼ²
```

- **L2 Penalty Mechanism**: Because the weights `wⱼ` are squared, larger coefficients incur a quadratically increasing penalty. For example, doubling a coefficient quadruples its penalty contribution.
- **Asymptotic Shrinkage**: The gradient of `wⱼ²` with respect to `wⱼ` is `2wⱼ`. As `wⱼ` approaches zero, the gradient approaches zero. Consequently, Ridge continuously shrinks coefficients toward zero but almost never forces them to become exactly zero.
- **Intercept Exclusion**: The intercept `w₀` (bias) is explicitly excluded from the summation `∑ wⱼ²` because regularizing the intercept would unfairly penalize the baseline mean shift of the target variable.

#### Trade-offs & Production Considerations
- **Advantages**: Preserves all features; computationally efficient due to a closed-form analytical solution: `w = (XᵀX + αI)⁻¹ Xᵀy`.
- **Disadvantages**: Does not produce sparse models; cannot be used for automated feature selection when deploying models under strict memory or compute constraints.

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import Ridge
import pandas as pd

X = pd.DataFrame({"sqft": [800, 1200, 1500, 2000, 2500], "rooms": [3, 4, 5, 6, 7]})
y = pd.Series([40, 65, 78, 105, 130])

# Fitting Ridge with alpha = 1.0 (L2 regularization)
ridge_model = Ridge(alpha=1.0)
ridge_model.fit(X, y)

print("Intercept (unpenalized):", round(ridge_model.intercept_, 4))
print("Ridge L2 Coefficients:   ", {k: round(v, 4) for k, v in zip(X.columns, ridge_model.coef_)})
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Claiming that Ridge sets unimportant weights to zero. Ridge shrinks weights, but they remain non-zero floating-point values.
- **Trap**: Forgetting that `alpha` in Scikit-Learn corresponds to `λ` (lambda) in academic machine learning textbooks.

---

### Question 10: What mathematical penalty does Lasso regression add to the residual sum of squares, and what is its loss function formulation?

#### Direct Answer
Lasso regression adds an L1 penalty proportional to the sum of the absolute values of the coefficient weights: `α · ∑ |wⱼ|`. Its loss function formulation is: `Loss_Lasso(w) = (1 / n) · ∑ (yᵢ - ŷᵢ)² + α · ∑ |wⱼ|`, where `α ≥ 0` controls the shrinkage and feature elimination strength.

#### Technical Intuition & Mechanics
The mathematical loss function is:

```rust
Loss_Lasso(w) = (1 / n) · ∑ (yᵢ - ŷᵢ)² + α · ∑ |wⱼ|
```

- **L1 Penalty Mechanism**: The absolute value penalty applies a constant marginal shrinkage penalty of `+α` (for positive weights) or `-α` (for negative weights), regardless of how small the weight becomes.
- **Exact Zero Sparsity**: Unlike L2 whose derivative shrinks to zero as `w → 0`, the derivative of `|w|` remains `±1` right up to the origin. This constant inward pull forces non-essential coefficients to hit zero exactly and stay clamped at zero.
- **Feature Selection**: By setting coefficients to absolute zero, Lasso acts as both an estimator and an automated feature selector, purging redundant predictors from the inference graph.

#### Trade-offs & Production Considerations
- **Advantages**: Produces compact, sparse, highly interpretable models; reduces inference latency by eliminating the need to collect or process dropped features in production.
- **Disadvantages**: When faced with a cluster of highly correlated features, Lasso arbitrarily selects one feature from the group and zeroes out the rest, which can obscure true physical domain relationships.
- **Computational Requirement**: Non-differentiable at `wⱼ = 0`; requires coordinate descent optimization (`max_iter` parameter in Scikit-Learn).

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import Lasso
import pandas as pd

X = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500],
    "rooms": [3, 4, 5, 6, 7],               # Collinear with sqft
    "noise": [10.5, 9.2, 11.1, 8.9, 10.1]    # Irrelevant noise
})
y = pd.Series([40, 65, 78, 105, 130])

# Lasso with alpha=0.5 drives non-essential features to absolute zero
lasso = Lasso(alpha=0.5, max_iter=10000)
lasso.fit(X, y)

for col, coef in zip(X.columns, lasso.coef_):
    status = "RETAINED" if coef != 0.0 else "ELIMINATED (Exact 0.0)"
    print(f"Feature '{col}': {coef:.4f} -> {status}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Believing Lasso can be solved via the normal equation `w = (XᵀX)⁻¹ Xᵀy`. The absolute value function is non-differentiable at the origin, necessitating iterative coordinate descent.
- **Trap**: Assuming higher `alpha` in Lasso is always better. Overly large `alpha` zeroes out genuinely predictive features, leading to severe model underfitting.
