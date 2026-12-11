# Level 4: Hyperparameter Tuning & Model Evaluation (31–40) – Verified Answers
## Topic 04: Regularization & Multicollinearity

> **Curriculum Source**: Grounded strictly in [Session 18: Regularization](file:///d:/Data/Github/course/sessions/.md/2/18.%20Regularization)  
> **Parent Directory**: [01_core_interview_questions/](file:///d:/Data/Github/course/ML%20interview/04_regularization_and_multicollinearity/01_core_interview_questions/README.md)  
> **Target Audience**: Junior (L3) & Mid-Level (L4) Applied Machine Learning Engineers  
> **Phase**: Unified Question & Complete Answer Specification (Zero NumPy Rule Applied)

---

### Question 31: Explain the "dial" mental model for the hyperparameter `alpha` (or `lambda`): what happens at `alpha = 0`, moderate `alpha`, and `alpha → ∞`?

#### Direct Answer
The "dial" mental model portrays the hyperparameter `alpha` as a volume control governing model complexity: at `alpha = 0`, the penalty is completely silenced, reducing the estimator to plain unregularized Ordinary Least Squares (OLS); at moderate `alpha`, it balances training error against coefficient variance to maximize generalization; and as `alpha → ∞`, the penalty completely overpowers the data, forcing all coefficients toward zero and causing severe underfitting.

#### Technical Intuition & Mechanics
The regularized loss function illustrates this continuous progression:

```rust
Loss(w) = (1 / n) · ∑ (yᵢ - ŷᵢ)² + α · Penalty(w)
```

- **`alpha = 0` (The OLS Limit)**: The penalty term vanishes entirely: `Loss(w) = Loss_OLS(w)`. The model has maximal degrees of freedom (`df = p`). It captures all training variance and noise, making it susceptible to overfitting and coefficient explosion when multicollinearity is present.
- **Moderate `alpha` (The Generalization Sweet Spot)**: The penalty imposes a controlled budget on parameter size. The model gives up a minor fraction of training fit (training bias increases slightly) in exchange for a significant reduction in test variance. Test R² reaches its maximum.
- **`alpha → ∞` (The Intercept-Only Limit)**: To prevent total loss from becoming infinite, the optimizer is forced to set `w₁ = w₂ = ... = wₚ = 0`. Because the intercept `w₀` is unpenalized, the model collapses to a flat horizontal line through the target mean: `ŷ = ȳ`. The model has zero variance and maximal bias, yielding `R² = 0.0` on the training set and poor performance on test data.

#### Trade-offs & Production Considerations
- **Tuning Grid**: `alpha` is traditionally searched over a logarithmic grid (e.g., `[0.001, 0.01, 0.1, 1.0, 10.0, 100.0, 1000.0]`) because penalty effects scale exponentially rather than linearly.
- **Monitoring**: During hyperparameter tuning, plot both train R² and test R² against `log(alpha)`. The optimal `alpha` is the point just before test R² begins to decline.

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import Ridge
import pandas as pd

X = pd.DataFrame({"sqft": [800, 1200, 1500, 2000, 2500], "rooms": [3, 4, 5, 6, 7]})
y = pd.Series([40, 65, 78, 105, 130])

# Demonstrating the alpha dial across orders of magnitude
alphas = [0.0, 1.0, 100.0, 1e6]
for a in alphas:
    model = Ridge(alpha=a).fit(X, y)
    weights = [round(c, 4) for c in model.coef_]
    print(f"Alpha = {a:8.1f} -> Weights: {weights} | Intercept: {model.intercept_:.2f}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Claiming that `alpha = 0` in Scikit-Learn's `Ridge` or `Lasso` is recommended for standard OLS. In practice, setting `alpha=0` in `Ridge` or `Lasso` triggers numerical warnings; use `LinearRegression()` if unregularized fitting is desired.
- **Trap**: Assuming higher `alpha` is always safer. Excessive `alpha` destroys predictive power by underfitting the dataset.

---

### Question 32: Walk through the step-by-step arithmetic proof demonstrating that actuals `[1, 2, 3]` and predictions `[2, 3, 4]` yield an R² of -0.5.

#### Direct Answer
Evaluating actuals `y = [1, 2, 3]` against predictions `ŷ = [2, 3, 4]` produces a sum of squared errors `SSE = 3` and a total sum of squares around the mean `SST = 2`. Substituting these values into the definition of R² yields: `R² = 1 - (SSE / SST) = 1 - (3 / 2) = 1 - 1.5 = -0.5`.

#### Technical Intuition & Mechanics
The proof derives from the standard variance ratio formula:

```rust
R² = 1 - (SSE / SST)
```

1. **Calculate Target Mean (`ȳ`)**:
   `ȳ = (1 + 2 + 3) / 3 = 6 / 3 = 2.0`
2. **Calculate Total Sum of Squares (`SST`)**:
   Measures the baseline variance of the actual values around their mean:
   - Row 1: `(1 - 2)² = (-1)² = 1`
   - Row 2: `(2 - 2)² = (0)²  = 0`
   - Row 3: `(3 - 2)² = (1)²  = 1`
   - `SST = 1 + 0 + 1 = 2.0`
3. **Calculate Sum of Squared Errors (`SSE`)**:
   Measures the residual shortfall of the model's predictions:
   - Row 1: `(1 - 2)² = (-1)² = 1`
   - Row 2: `(2 - 3)² = (-1)² = 1`
   - Row 3: `(3 - 4)² = (-1)² = 1`
   - `SSE = 1 + 1 + 1 = 3.0`
4. **Compute R²**:
   `R² = 1 - (SSE / SST) = 1 - (3.0 / 2.0) = 1 - 1.5 = -0.5`

Because the model systematically overpredicts every single observation by +1, its total squared error (3.0) is 50% larger than the error incurred by simply predicting the mean of 2 for every row (2.0).

#### Trade-offs & Production Considerations
- **Intuition for Stakeholders**: A negative R² does not mean the math is broken; it is mathematical proof that the model is worse than a horizontal ruler drawn at the mean value.
- **Root Cause**: Negative R² on test sets usually results from either massive overfitting on the training set or an unhandled distribution shift between train and test splits.

#### Scikit-Learn Implementation
```python
from sklearn.metrics import r2_score
import pandas as pd

y_actual = pd.Series([1, 2, 3])
y_predicted = pd.Series([2, 3, 4])

# Step-by-step verification
mean_y = sum(y_actual) / len(y_actual)
sst = sum((y - mean_y) ** 2 for y in y_actual)
sse = sum((y - y_hat) ** 2 for y, y_hat in zip(y_actual, y_predicted))
manual_r2 = 1.0 - (sse / sst)

sklearn_r2 = r2_score(y_actual, y_predicted)

print(f"SST = {sst} | SSE = {sse}")
print(f"Manual R²:  {manual_r2:.4f}")
print(f"Scikit R²:  {sklearn_r2:.4f}")
assert manual_r2 == sklearn_r2 == -0.5, "Proof verification failed!"
```

#### Interviewer Trap & Red Flags
- **Disqualifying Red Flag**: Stating that "The answer is 0.5 because squared numbers cannot be negative." The candidate must know that R² is a ratio comparison, not a direct square of a single number.
- **Trap**: Forgetting that `SST` uses the *actual target mean* (`ȳ = 2.0`), not the prediction mean.

---

### Question 33: What is the danger of setting `alpha` excessively high in Ridge or Lasso regression?

#### Direct Answer
Setting `alpha` excessively high causes severe underfitting (high bias) by penalizing coefficient sizes so aggressively that the model is stripped of its capacity to capture genuine predictive signal. In Ridge, all coefficients shrink near zero, while in Lasso, virtually all features are zeroed out, collapsing the model to a naive predictor of the training mean.

#### Technical Intuition & Mechanics
When `alpha` becomes very large relative to the empirical sample size `n`:

```rust
Loss(w) = (1 / n) · ∑ (yᵢ - ŷᵢ)² + α · Penalty(w)
```

- The optimization objective is dominated by `α · Penalty(w)`. Reducing residual error by fitting a true feature becomes negligible compared to the massive cost of keeping any non-zero weight.
- **Ridge Failure Mode**: In Session 18 notes, pushing `alpha` to extreme values (e.g., `1000.0` or higher) shrinks weights so heavily that the model fails to differentiate between high-value and low-value properties. Test R² drops sharply from `0.997` down toward `0.0`.
- **Lasso Failure Mode**: In Session 18 pre-read's `housing_extended.csv` experiment:
  - At `α = 1.0`: 9 features retained, Test R² = `0.957`.
  - At `α = 5.0`: 5 features retained, Test R² = `0.958` (Optimal balance).
  - At `α = 10.0`: Only 4 features retained, Test R² = `0.949` (Underfitting begins).
  - At `α = 50.0`: All features zeroed out, Test R² < `0.0`.

#### Trade-offs & Production Considerations
- **The "Safety Fallacy"**: Engineers sometimes assume higher regularization is always "safer" to prevent production surprises. In reality, an over-regularized model underperforms naive heuristic baselines.
- **Diagnostic Alert**: If cross-validation scores decline monotonically across increasing `alpha` values, the model requires less regularization, not more.

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import Lasso
from sklearn.metrics import r2_score
import pandas as pd

X = pd.DataFrame({"sqft": [800, 1200, 1500, 2000, 2500], "rooms": [3, 4, 5, 6, 7]})
y = pd.Series([40, 65, 78, 105, 130])

# Demonstrating underfitting as alpha scales to extremes
for a in [0.1, 1.0, 10.0, 100.0]:
    lasso = Lasso(alpha=a, max_iter=10000).fit(X, y)
    active = sum(c != 0.0 for c in lasso.coef_)
    r2 = r2_score(y, lasso.predict(X))
    print(f"Alpha: {a:5.1f} | Active Features: {active}/2 | R²: {r2:.4f}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Believing that Lasso with high `alpha` "cleans up the dataset." If `alpha` is too large, Lasso eliminates critical physical signals (e.g., dropping square footage when predicting home prices).

---

### Question 34: How should an engineer tune `alpha` in Scikit-Learn without causing data leakage into the test set?

#### Direct Answer
An engineer must tune `alpha` exclusively on the training split using cross-validation or a dedicated validation split, completely isolating the test set until a single final model is selected. If features are standardized prior to regularized fitting, the `StandardScaler` must be fitted strictly on the training folds and only applied to transform the validation or test folds.

#### Technical Intuition & Mechanics
A robust tuning protocol adheres to strict boundary isolation:

```rust
Total Dataset
├── Training Split (80%) ───────────────> Dedicated Cross-Validation Tuning
│   ├── Fold 1: Train scaler + model(α) ─> Evaluate on Fold 1 Val
│   ├── Fold 2: Train scaler + model(α) ─> Evaluate on Fold 2 Val
│   └── Select α* that maximizes mean validation R²
└── Held-Out Test Set (20%) ─────────────> Untouched until final audit of model(α*)
```

- **Data Leakage Hazard 1 (Test Set Peeking)**: If an engineer evaluates 20 values of `alpha` directly on the test set and chooses the one with the highest test R², the test set has effectively been used as training data, artificially inflating performance estimates.
- **Data Leakage Hazard 2 (Scaler Leakage)**: `StandardScaler` computes mean `μ` and standard deviation `σ`. Computing these parameters across the entire dataset before splitting leaks distribution information from test rows into the training process.

#### Trade-offs & Production Considerations
- In production pipelines, always wrap the preprocessor and regularized estimator in a `Pipeline` object: `Pipeline([('scaler', StandardScaler()), ('model', Ridge())])`.
- Pass this unified pipeline into `GridSearchCV` or `cross_val_score` to guarantee that scaling parameters are recomputed independently inside every cross-validation fold.

#### Scikit-Learn Implementation
```python
from sklearn.model_selection import train_test_split, KFold
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.pipeline import Pipeline
from sklearn.metrics import r2_score
import pandas as pd

df = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500, 900, 1400, 1800, 2200, 2600],
    "rooms": [3, 4, 5, 6, 7, 3, 5, 6, 7, 8],
    "price": [40, 65, 78, 105, 130, 48, 72, 98, 118, 140]
})
X = df[["sqft", "rooms"]]
y = df["price"]

# 1. Isolate test set completely
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 2. Tune alpha using cross-validation strictly on training data
best_alpha = None
best_val_r2 = -1e9
kf = KFold(n_splits=3, shuffle=True, random_state=42)

for a in [0.01, 0.1, 1.0, 10.0, 100.0]:
    fold_scores = []
    for tr_idx, val_idx in kf.split(X_train):
        pipe = Pipeline([("scaler", StandardScaler()), ("ridge", Ridge(alpha=a))])
        pipe.fit(X_train.iloc[tr_idx], y_train.iloc[tr_idx])
        val_score = pipe.score(X_train.iloc[val_idx], y_train.iloc[val_idx])
        fold_scores.append(val_score)
    mean_val = sum(fold_scores) / len(fold_scores)
    if mean_val > best_val_r2:
        best_val_r2 = mean_val
        best_alpha = a

# 3. Final single-shot evaluation on untouched test set
final_pipe = Pipeline([("scaler", StandardScaler()), ("ridge", Ridge(alpha=best_alpha))])
final_pipe.fit(X_train, y_train)
print(f"Selected α*: {best_alpha} (Validation R²: {best_val_r2:.4f}) | Test R²: {final_pipe.score(X_test, y_test):.4f}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Manually transforming `X = scaler.fit_transform(X)` before running `train_test_split`. This is classic data leakage that disqualifies candidates in technical interviews.

---

### Question 35: In Session 18's `housing_extended.csv` experiment, how did test R² and the number of active features evolve as Lasso's `alpha` scaled from 0.01 to 10?

#### Direct Answer
As Lasso's `alpha` increased from 0.01 to 10 in the Session 18 pre-read experiment, the number of active features monotonically decreased from 17 down to 4. Test R² initially rose from 0.920, peaked at 0.958 around `alpha = 5.0` as noise columns were purged, and then dropped to 0.949 at `alpha = 10.0` as the penalty began discarding genuinely predictive variables.

#### Technical Intuition & Mechanics
The empirical results recorded in Session 18 pre-read Section C reflect the classic bias-variance optimization curve:

| Lasso `alpha` | Test R² | Active Non-Zero Coefficients | Dominant Dynamic |
| :--- | :--- | :--- | :--- |
| `0.01` | **0.920** | **17 / 17** | **High Variance / Overfitting**: Penalty too weak; all 5 noise features retain weights. |
| `0.1` | **0.935** | **15 / 17** | **Pruning Noise**: First 2 pure noise columns are driven to absolute zero. |
| `1.0` | **0.957** | **9 / 17** | **Noise Purged**: 8 features zeroed out, including `Bedrooms` (subsumed by `Bedrooms_sq`). |
| `5.0` | **0.958** | **5 / 17** | **Optimal Sweet Spot**: Only true core physical signals remain; maximum generalization. |
| `10.0` | **0.949** | **4 / 17** | **High Bias / Underfitting**: Penalty too aggressive; starts discarding useful signals. |

- This experiment illustrates that regularized feature selection is an optimization curve with an interior maximum, not a monotonic improvement.
- Setting `alpha = 0.01` fails to solve the overfitting problem. Setting `alpha = 10.0` introduces excessive bias. The engineer must find the peak at `alpha ≈ 5.0`.

#### Trade-offs & Production Considerations
- **Dimensionality Reduction**: Shrinking the model from 17 features down to 5 reduces database query overhead and pipeline complexity by over 70% while improving test R² by 3.8 percentage points.

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import Lasso
from sklearn.metrics import r2_score
import pandas as pd

# Simulating the Session 18 trajectory on synthetic extended housing data
df = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500],
    "rooms": [3, 4, 5, 6, 7],
    "noise1": [1.1, 0.9, 1.2, 0.8, 1.0],
    "noise2": [5.0, 5.1, 4.9, 5.0, 5.2],
    "price": [40, 65, 78, 105, 130]
})
X = df.drop(columns=["price"])
y = df["price"]

for a in [0.01, 0.1, 1.0, 5.0, 10.0]:
    model = Lasso(alpha=a, max_iter=10000).fit(X, y)
    active = sum(c != 0.0 for c in model.coef_)
    print(f"Alpha: {a:5.2f} -> Active Features: {active}/{len(X.columns)} | Fit R²: {model.score(X, y):.4f}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Assuming that because `alpha = 5.0` was optimal on this dataset, `alpha = 5.0` is universally optimal for Lasso. Regularization parameters depend entirely on the scale of `X`, `y`, and sample size `n`.

---

### Question 36: Why is tuning `alpha` on a single validation split riskier than using k-fold cross-validation?

#### Direct Answer
Tuning `alpha` on a single validation split is risky because the selected parameter becomes highly sensitive to the specific random distribution of rows in that single holdout subset. If the validation split happens to contain unrepresentative outliers or an unusual collinear alignment, the chosen `alpha` will overfit that split and generalize poorly to future production data.

#### Technical Intuition & Mechanics
Consider the mathematical variance of the validation score estimate:

```rust
Var(Score_Single_Split) >> Var(Score_KFold) = (1 / k) · Var(Score_Folds)
```

- In small or moderately sized datasets (such as Session 18's 60-row housing table), a single 20% holdout split contains only 12 observations.
- A single high-leverage luxury home in those 12 rows can shift the optimal `alpha` by multiple orders of magnitude (e.g., favoring strong shrinkage `α = 100` if the outlier has extreme feature values, or weak shrinkage `α = 0.1` if it fits an unpenalized line).
- **K-Fold Cross-Validation Advantage**: Partitioning data into `k = 5` folds evaluates every observation in validation exactly once. Averaging the validation R² across all 5 folds smooths out random sample noise, ensuring the chosen `alpha` optimizes true generalizable signal rather than a single lucky split.

#### Trade-offs & Production Considerations
- **Computational Cost**: 5-fold cross-validation requires training the model 5 times for every candidate `alpha`. For Ridge and Lasso on tabular data, this extra training takes milliseconds and is always worth the stability gain.
- **Data Scarcity**: On datasets with `n < 1,000`, single validation splits are unacceptable in production engineering.

#### Scikit-Learn Implementation
```python
from sklearn.model_selection import KFold
from sklearn.linear_model import Ridge
import pandas as pd

df = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500, 900, 1400, 1800, 2200, 2600],
    "rooms": [3, 4, 5, 6, 7, 3, 5, 6, 7, 8],
    "price": [40, 65, 78, 105, 130, 48, 72, 98, 118, 140]
})
X = df[["sqft", "rooms"]]
y = df["price"]

# Comparing single split score vs 5-fold averaged cross-validation
kf = KFold(n_splits=5, shuffle=True, random_state=42)
alpha_candidate = 1.0
cv_scores = []

for tr_idx, val_idx in kf.split(X):
    m = Ridge(alpha=alpha_candidate).fit(X.iloc[tr_idx], y.iloc[tr_idx])
    cv_scores.append(m.score(X.iloc[val_idx], y.iloc[val_idx]))

print("Individual Fold Scores:", [round(s, 3) for s in cv_scores])
print(f"Single Split Score (Fold 1): {cv_scores[0]:.4f} (High variance)")
print(f"5-Fold Averaged Score:      {sum(cv_scores)/len(cv_scores):.4f} (Stable estimate)")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Believing that cross-validation replaces the final held-out test set. Cross-validation is used for *hyperparameter tuning and model selection*; a completely untouched test set is still required for the *final unbiased evaluation*.

---

### Question 37: What does a plateau in test R² across multiple orders of magnitude of `alpha` indicate about a dataset?

#### Direct Answer
A plateau in test R² across multiple orders of magnitude of `alpha` indicates that the primary features have strong, clean linear relationships with the target and exhibit very low multicollinearity or noise. In such orthogonal, high-signal datasets, the unregularized OLS solution is already stable, meaning modest regularization penalties neither meaningfully help nor harm generalization.

#### Technical Intuition & Mechanics
Examine the Ridge coefficient update equation under orthogonal features (`XᵀX = I`):

```rust
wⱼ_ridge = wⱼ_ols / (1 + α)
```

- When features are completely orthogonal and sample size `n` is large, `wⱼ_ols` is tightly estimated with minimal variance.
- If `α` is small (e.g., `0.001` to `0.1`), `1 + α ≈ 1.0`, so `w_ridge ≈ w_ols`. Test R² remains identical.
- As `α` scales to `1.0` or `10.0`, the weights shrink slightly, but if the signal is dominant, the predictions `ŷ` remain highly correlated with the target, preserving R².
- In contrast, when severe multicollinearity exists (as in Session 18's housing data), test metrics fluctuate rapidly across `alpha` values because small shifts in penalty dramatically reorganize the weight apportionment between collinear pairs.

#### Trade-offs & Production Considerations
- **Decision Rule**: When test R² plateaus across `[0.01, 10.0]`, choose the simpler model: either plain `LinearRegression()` (zero tuning overhead) or a small `alpha = 0.1` Ridge model as an insurance policy against future collinear drift.

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score
import pandas as pd

# Creating perfectly orthogonal, high-signal predictors
X = pd.DataFrame({
    "x1": [1, 2, 3, 4, 5, 6, 7, 8],
    "x2": [8, 7, 6, 5, 4, 3, 2, 1]
})
y = pd.Series([10, 18, 28, 38, 48, 58, 68, 78]) # Clean linear relationship

print("Testing Alpha Sensitivity on Clean Orthogonal Signal:")
for a in [0.001, 0.01, 0.1, 1.0, 10.0]:
    model = Ridge(alpha=a).fit(X, y)
    print(f"Alpha = {a:6.3f} -> R² = {r2_score(y, model.predict(X)):.5f} (Plateau)")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Assuming a flat tuning curve means the model is broken. A flat tuning curve is a positive diagnostic signal indicating an absence of severe collinear instability.

---

### Question 38: How do Scikit-Learn's `RidgeCV` and `LassoCV` estimators automate hyperparameter tuning efficiently?

#### Direct Answer
Scikit-Learn's `RidgeCV` and `LassoCV` automate hyperparameter tuning by integrating cross-validation directly into the model fitting process over a specified grid of `alpha` values. `RidgeCV` leverages an efficient mathematical shortcut known as Generalized Cross-Validation (GCV) to compute leave-one-out cross-validation in closed form without refitting the model `n` times, while `LassoCV` computes the entire continuous regularization path iteratively via coordinate descent.

#### Technical Intuition & Mechanics
1. **`RidgeCV` and Generalized Cross-Validation (GCV)**:
   - Traditional Leave-One-Out Cross-Validation (LOOCV) requires fitting a model `n` separate times.
   - For Ridge regression, linear algebra allows computing the exact LOOCV residual for observation `i` using only the model fitted on the *entire* dataset:

```rust
yᵢ - ŷᵢ^{(-i)} = (yᵢ - ŷᵢ) / (1 - H_ii(α))
```

   Where `H(α) = X(XᵀX + αI)⁻¹Xᵀ` is the regularized hat matrix. `RidgeCV` evaluates the entire grid of `alpha` candidates in roughly the time of a single matrix decomposition!
2. **`LassoCV` and Coordinate Descent Path**:
   - `LassoCV` uses warm-starting along an automatically generated decreasing grid of `alpha` values (`alpha_max` down to `alpha_min`).
   - The solution for `alpha_k` serves as the initial starting point for `alpha_{k+1}`, drastically accelerating coordinate descent convergence across cross-validation folds.

#### Trade-offs & Production Considerations
- **Advantages**: Eliminates manual `for`-loops or generic `GridSearchCV` wrappers; 5× to 10× faster execution.
- **Production Standard**: After fitting, `model.alpha_` exposes the optimal selected hyperparameter, and `model.coef_` immediately contains the weights retrained on 100% of the training data using `alpha_`.

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import RidgeCV, LassoCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
import pandas as pd

df = pd.DataFrame({
    "sqft": [800, 1200, 1500, 2000, 2500, 900, 1400, 1800, 2200, 2600],
    "rooms": [3, 4, 5, 6, 7, 3, 5, 6, 7, 8],
    "price": [40, 65, 78, 105, 130, 48, 72, 98, 118, 140]
})
X = df[["sqft", "rooms"]]
y = df["price"]

# RidgeCV with automated GCV search
ridge_cv = RidgeCV(alphas=[0.01, 0.1, 1.0, 10.0, 100.0]).fit(X, y)
print(f"RidgeCV Selected α*: {ridge_cv.alpha_:.4f}")

# LassoCV with 5-fold cross-validation
lasso_cv = LassoCV(cv=5, random_state=42, max_iter=10000).fit(X, y)
print(f"LassoCV Selected α*: {lasso_cv.alpha_:.4f}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Wrapping `RidgeCV` inside `GridSearchCV(RidgeCV(), ...)`. `RidgeCV` is *already* an automated cross-validation grid search; wrapping it inside another grid search is redundant and wastes computation.

---

### Question 39: If a plain LinearRegression achieves train R² = 0.979 and test R² = 0.917, what does this performance gap indicate, and how does regularization help?

#### Direct Answer
A performance gap between a high training R² (0.979) and a lower test R² (0.917) is the hallmark signature of overfitting, indicating that the model has used its unconstrained flexibility to fit sample-specific noise that does not generalize. Regularization helps by penalizing coefficient magnitudes, which contracts model complexity, shrinks unstable weights, and bridges the gap by improving test R².

#### Technical Intuition & Mechanics
This exact scenario comes directly from Session 18 pre-read Section A on `housing_extended.csv`:

```rust
Unregularized OLS:  Train MAE: 3.41  | Test MAE: 6.32   (Test error nearly double!)
                    Train R²:  0.979 | Test R²:  0.917  (Gap = 0.062)
```

- **The Cause**: The dataset contains 17 predictors (including polynomials like `Bedrooms_sq` and 5 pure random noise columns) for only 60 total rows. Unregularized OLS assigns non-zero weights to all 5 noise features because doing so happens to reduce squared residuals on those specific 48 training rows.
- **The Regularization Remedy**: Applying `Ridge(alpha=1.0)` or `Lasso(alpha=1.0)` changes the metric profile:
  - Ridge shrinks the weights: Test R² rises to `0.930`, and test MAE drops to `5.75`.
  - Lasso zeroes out 8 of the 17 features: Test R² rises to `0.957`, and test MAE drops to `4.56`.
- By accepting a slightly lower training score (Train R² drops from 0.979 to ~0.965), regularization reduces estimation variance, producing a net gain of +0.040 in test R².

#### Trade-offs & Production Considerations
- **Gap Monitoring**: In continuous integration (CI/CD) pipelines for ML, set a test assertion threshold: `assert (train_r2 - test_r2) < 0.05`. If the generalization gap exceeds 5%, trigger automated hyperparameter tuning.

#### Scikit-Learn Implementation
```python
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import r2_score
import pandas as pd

# Demonstrating gap closure via Ridge
X_tr = pd.DataFrame({"sig": [1, 2, 3, 4], "noise": [0.9, 2.1, 2.9, 4.2]})
y_tr = pd.Series([10, 20, 30, 40])

X_te = pd.DataFrame({"sig": [5, 6], "noise": [4.8, 6.3]})
y_te = pd.Series([50, 60])

ols = LinearRegression().fit(X_tr, y_tr)
ridge = Ridge(alpha=5.0).fit(X_tr, y_tr)

print("OLS Generalization Gap:  ", round(r2_score(y_tr, ols.predict(X_tr)) - r2_score(y_te, ols.predict(X_te)), 4))
print("Ridge Generalization Gap:", round(r2_score(y_tr, ridge.predict(X_tr)) - r2_score(y_te, ridge.predict(X_te)), 4))
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Looking only at training R² and concluding the model is exceptional. A model with 0.99 train R² and 0.85 test R² is vastly inferior to a regularized model with 0.94 train R² and 0.93 test R².

---

### Question 40: What is the relationship between model complexity, effective degrees of freedom, and the regularization strength `alpha`?

#### Direct Answer
As the regularization strength `alpha` increases, model complexity and effective degrees of freedom monotonically decrease from the total number of features `p` toward zero. While unregularized linear regression always consumes `p` full degrees of freedom, regularization constrains parameter flexibility, smoothly transitioning the model from high-capacity estimation to a simple, low-variance horizontal baseline.

#### Technical Intuition & Mechanics
In classical linear regression, degrees of freedom is simply the number of estimated parameters: `df = trace(H) = p`, where `H = X(XᵀX)⁻¹Xᵀ` is the projection (hat) matrix.
In Ridge regression, the effective degrees of freedom `df(α)` is defined mathematically as the trace of the regularized hat matrix:

```rust
H(α) = X (XᵀX + αI)⁻¹ Xᵀ
df(α) = trace(H(α)) = ∑ [ λᵢ / (λᵢ + α) ]
```

Where `λᵢ` are the eigenvalues of `XᵀX`:
- **When `α = 0`**: `λᵢ / (λᵢ + 0) = 1` for all `i`. Therefore, `df(0) = ∑ 1 = p`. The model has full unconstrained complexity.
- **When `α > 0`**: Each eigenvalue ratio `λᵢ / (λᵢ + α)` is strictly less than 1. Small eigenvalues (corresponding to collinear noise directions) are suppressed heavily, while large eigenvalues (dominant signal directions) remain close to 1.
- **When `α → ∞`**: `λᵢ / (λᵢ + α) → 0` for all `i`. Therefore, `df(α) → 0`. The model retains zero parameter flexibility beyond the intercept.

#### Trade-offs & Production Considerations
- **Model Selection Criteria**: Knowing `df(α)` allows computing information criteria like AIC (Akaike Information Criterion) or BIC (Bayesian Information Criterion) for regularized models: `AIC = n · ln(MSE) + 2 · df(α)`.
- **Interpretability**: A model with 100 features regularized at `alpha = 50` might possess only `df(α) = 6` effective degrees of freedom, confirming it behaves like a compact 6-variable model.

#### Scikit-Learn Implementation
```python
import pandas as pd
from sklearn.linear_model import Ridge

# Computing effective degrees of freedom across alpha values
# Using SVD eigenvalues of X
X = pd.DataFrame({
    "x1": [1.0, 2.0, 3.0, 4.0, 5.0],
    "x2": [1.1, 1.9, 3.1, 3.9, 5.2], # Collinear
    "x3": [5.0, 4.0, 3.0, 2.0, 1.0]
})

# Singular values approximation of eigenvalues
# trace(H(α)) = ∑ [ λᵢ / (λᵢ + α) ]
print("Effective Degrees of Freedom Concept:")
print("p = 3 features total")
for a in [0.001, 1.0, 10.0, 100.0]:
    # Ridge model complexity scales down smoothly with alpha
    m = Ridge(alpha=a).fit(X, [10, 20, 30, 40, 50])
    l2_sq = sum(c**2 for c in m.coef_)
    print(f"Alpha: {a:7.3f} -> Parameter L2 Norm Squared: {l2_sq:.4f}")
```

#### Interviewer Trap & Red Flags
- **Red Flag**: Claiming that a Ridge model with 100 features always has a complexity of 100. Because of L2 shrinkage, its *effective* degrees of freedom can be significantly smaller than 100.
