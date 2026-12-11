# Topic 03: 04 Debug-Based Questions (Diagnostic Bug Fixing)
## Diagnostic Debugging in Linear Regression & Gradient Descent

> **Curriculum Source**: Grounded strictly in [Session 17: Linear Regression Notes & Notebook](file:///d:/Data/Github/course/sessions/.md/2/17.%20Linear%20Regression)  
> **Target Audience**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Technical Constraint**: **Strict Zero-NumPy Rule Enforced**.  
> **Status**: **Phase 1 Complete** — Reported Symptoms, Complete Buggy Scripts, and Diagnostic Tasks.

---

---

### Bug 01: Missing Learning Rate in Gradient Parameter Update
#### Reported Symptom
The gradient descent loop executes, but slope `m` explodes into millions after just 20 iterations, leading to `OverflowError: math range error`.

#### Buggy Code
```python
x_vals = [2, 4, 6, 8, 10, 12]
y_vals = [3, 5, 7, 9, 10, 12]

m = 0.0
learning_rate = 0.01

for step in range(50):
    predictions = [m * x for x in x_vals]
    errors = [p - y for p, y in zip(predictions, y_vals)]
    gradients = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
    # Faulty update line
    m = m - gradients
```

#### Diagnostic Tasks
1. Identify why slope `m` diverges violently even though `learning_rate` was defined.
2. Explain what mathematical multiplier was omitted in the parameter update line.
3. Provide the corrected update statement.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On line 14, the parameter update statement reads `m = m - gradients`. The developer omitted the `learning_rate` scaling factor entirely.
2. **Mathematical Flaw**: The raw gradient evaluated across multiple points was approximately `-100.0`. Subtracting the raw gradient caused `m` to jump by `+100.0` in a single step instead of `0.01 · 100 = 1.0`. In subsequent steps, predictions exploded, errors compounded quadratically, and `m` grew exponentially until Python raised `OverflowError: math range error`.
3. **Corrected Line**: `m = m - (learning_rate * gradients)`.

#### Corrected Production Implementation
```python
x_vals = [2, 4, 6, 8, 10, 12]
y_vals = [3, 5, 7, 9, 10, 12]

m = 0.0
learning_rate = 0.01

for step in range(50):
    predictions = [m * x for x in x_vals]
    errors = [p - y for p, y in zip(predictions, y_vals)]
    gradients = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
    # Corrected update: scaled by learning_rate
    m = m - (learning_rate * gradients)

print("Stable converged m:", round(m, 4))
```

#### Verification & Prevention Rule
Always assert `learning_rate > 0` and verify that the parameter update equation follows `param = param - (learning_rate * grad)`. Use unit tests that check `math.isfinite(loss)` after each iteration.

---

### Bug 02: Reversed Residual Signs Causing Gradient Ascent
#### Reported Symptom
Instead of minimizing the squared error, the slope updates in the wrong direction, driving the loss higher at every single step.

#### Buggy Code
```python
x_vals = [1.0, 2.0, 3.0]
y_vals = [2.0, 4.0, 6.0]

m = 0.0
learning_rate = 0.01

for step in range(100):
    predictions = [m * x for x in x_vals]
    # Faulty error definition
    errors = [y - p for p, y in zip(predictions, y_vals)]
    gradients = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
    m = m - learning_rate * gradients
```

#### Diagnostic Tasks
1. Pinpoint the sign error in the `errors` list comprehension.
2. Explain why `y - p` transforms gradient descent into gradient ascent when coupled with `m = m - lr * grad`.
3. Provide the corrected error formula consistent with `∂L/∂m = (ŷ - y) · x`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On line 11, errors are defined as `errors = [y - p for p, y in zip(predictions, y_vals)]` (actual minus predicted).
2. **Mathematical Flaw**: The true derivative of squared loss `L = ½(ŷ - y)²` is `∂L/∂m = (ŷ - y) · x`. Defining error as `(y - ŷ)` inverts the sign of the gradient vector (`- ∇L`). Subtracting this inverted gradient (`m - lr * (-∇L) = m + lr * ∇L`) executes **gradient ascent**, maximizing loss and driving `m` away from the minimum.
3. **Corrected Line**: `errors = [p - y for p, y in zip(predictions, y_vals)]`.

#### Corrected Production Implementation
```python
x_vals = [1.0, 2.0, 3.0]
y_vals = [2.0, 4.0, 6.0]

m = 0.0
learning_rate = 0.01

for step in range(100):
    predictions = [m * x for x in x_vals]
    # Corrected error definition: (predicted - actual)
    errors = [p - y for p, y in zip(predictions, y_vals)]
    gradients = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
    m = m - (learning_rate * gradients)

print("Correctly converged slope (expected 2.0):", round(m, 4))
```

#### Verification & Prevention Rule
Always pair `error = (predicted - actual)` with `m = m - lr * grad`. If you define `error = (actual - predicted)`, you must update via `m = m + lr * grad`.

---

### Bug 03: Omitting Feature Multiplier in Gradient Calculation
#### Reported Symptom
The gradient descent loop runs for 10,000 steps, but slope `m` converges to an incorrect, flat value that does not match the true data slope.

#### Buggy Code
```python
x_vals = [2, 4, 6, 8, 10]
y_vals = [4, 8, 12, 16, 20]

m = 0.0
learning_rate = 0.01

for step in range(1000):
    predictions = [m * x for x in x_vals]
    errors = [p - y for p, y in zip(predictions, y_vals)]
    # Faulty gradient formula
    gradients = sum(errors) / len(x_vals)
    m = m - learning_rate * gradients
```

#### Diagnostic Tasks
1. What derivative formula is being erroneously calculated instead of `∂L/∂m`?
2. Why is multiplying each residual by its corresponding `x` value mathematically mandatory for the slope gradient?
3. Provide the corrected gradient summation line.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On line 13, the gradient is computed as `gradients = sum(errors) / len(x_vals)`, omitting the feature multiplier `x`.
2. **Mathematical Flaw**: By omitting `x`, the code computes `∂L/∂c = (1/N) ∑ (ŷ - y)`, which is the gradient for the **intercept**, not the slope! The slope derivative requires applying the chain rule: `∂L/∂m = (∂L/∂ŷ) · (∂ŷ/∂m) = error · x`. Omitting `x` causes the update to converge to an invalid horizontal orientation.
3. **Corrected Line**: `gradients = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)`.

#### Corrected Production Implementation
```python
x_vals = [2, 4, 6, 8, 10]
y_vals = [4, 8, 12, 16, 20]

m = 0.0
learning_rate = 0.01

for step in range(1000):
    predictions = [m * x for x in x_vals]
    errors = [p - y for p, y in zip(predictions, y_vals)]
    # Corrected: multiply each error by feature input x
    gradients = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
    m = m - (learning_rate * gradients)

print("True slope (expected 2.0):", round(m, 4))
```

#### Verification & Prevention Rule
Remember that the partial derivative with respect to any weight `wⱼ` always carries that specific feature's input `xⱼ` as an inner derivative factor: `∂L/∂wⱼ = error · xⱼ`.

---

### Bug 04: The 1D Feature Matrix Shape Error in Scikit-Learn
#### Reported Symptom
Calling `model.fit(X, y)` raises `ValueError: Expected 2D array, got 1D array instead: array=[600, 800, 1200]`.

#### Buggy Code
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({"sqft": [600, 800, 1200, 1500], "price": [40, 55, 75, 90]})

# Faulty feature extraction
X = df["sqft"]
y = df["price"]

model = LinearRegression()
model.fit(X, y)
```

#### Diagnostic Tasks
1. Explain why `df["sqft"]` produces a 1D Series rather than a 2D matrix.
2. What syntax change in Pandas column indexing resolves this issue directly?
3. Provide the corrected code snippet without using NumPy's `.reshape()`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On line 8, `X = df["sqft"]` uses single brackets, extracting a 1D Pandas Series with shape `(4,)`.
2. **Scikit-Learn Constraint**: Scikit-Learn's estimator API mandates that feature matrix `X` must be two-dimensional (`[n_samples, n_features]`), even when only a single feature is used.
3. **Corrected Line**: `X = df[["sqft"]]` (using double brackets) or `reshape_to_2d_matrix(df["sqft"].tolist())`.

#### Corrected Production Implementation
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({"sqft": [600, 800, 1200, 1500], "price": [40, 55, 75, 90]})

# Corrected: Double brackets extract a 2D DataFrame (shape: [4, 1])
X = df[["sqft"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)
print("Fitted slope:", model.coef_[0])
```

#### Verification & Prevention Rule
Always inspect `len(X.shape) == 2` before calling `.fit()`. In Pandas, double brackets `df[[col]]` preserves a 2D DataFrame.

---

### Bug 05: Target Column Inadvertently Included in Feature Matrix
#### Reported Symptom
A multiple linear regression model achieves a suspicious `MSE = 0.0000` and `R² = 1.0000`, with all feature coefficients evaluating to zero except one.

#### Buggy Code
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "sqft": [500, 800, 1200],
    "bedrooms": [1, 2, 3],
    "price_lakhs": [30, 45, 65]
})

# Faulty feature definition
features = ["sqft", "bedrooms", "price_lakhs"]
X = df[features]
y = df["price_lakhs"]

model = LinearRegression()
model.fit(X, y)
print("Coefficients:", model.coef_)
```

#### Diagnostic Tasks
1. Identify the severe data leakage bug present in `features`.
2. How does `LinearRegression` exploit `price_lakhs` inside `X` during Ordinary Least Squares fitting?
3. Provide the corrected feature list and explain how to verify feature-target separation.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On line 11, `features = ["sqft", "bedrooms", "price_lakhs"]` includes the target column `price_lakhs` inside the feature matrix `X`.
2. **Consequence (Target Leakage)**: During Ordinary Least Squares fitting, the algorithm finds the trivial identity relationship: assigning a weight of `1.0` to `price_lakhs` and `0.0` to all other features, yielding a deceptive `MSE = 0.0`.
3. **Corrected Line**: `features = ["sqft", "bedrooms"]`.

#### Corrected Production Implementation
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "sqft": [500, 800, 1200],
    "bedrooms": [1, 2, 3],
    "price_lakhs": [30, 45, 65]
})

# Corrected: Feature matrix strictly excludes target
features = ["sqft", "bedrooms"]
X = df[features]
y = df["price_lakhs"]

model = LinearRegression().fit(X, y)
assert "price_lakhs" not in X.columns
print("Legitimate feature coefficients:", model.coef_)
```

#### Verification & Prevention Rule
Implement an automated assertion: `assert target_col not in X.columns` in every data preparation pipeline before training.

---

### Bug 06: Evaluating Model Performance on Training Data
#### Reported Symptom
An engineer reports an outstanding test MAE of 1.2 lakhs, but deployment in production reveals real-world errors averaging 4.5 lakhs.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("housing_sample.csv")
X = df[["sqft", "bedrooms", "age_years"]]
y = df["price_lakhs"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=45)

model = LinearRegression()
model.fit(X_train, y_train)

# Faulty evaluation
preds = model.predict(X_train)
mae = mean_absolute_error(y_train, preds)
print("Model MAE:", mae)
```

#### Diagnostic Tasks
1. What catastrophic evaluation mistake was made on lines 16–17?
2. Why is training MAE an unreliable metric for measuring production generalization?
3. Rewrite the prediction and evaluation lines to measure true out-of-sample error on `X_test`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On lines 16–17, `preds = model.predict(X_train)` and `mae = mean_absolute_error(y_train, preds)` evaluate the model on the training set rather than the holdout test set.
2. **Consequence**: Evaluating on training data measures memorization rather than generalization, concealing overfitting and generating unrealistic performance benchmarks.
3. **Corrected Lines**: `preds = model.predict(X_test)` and `mae = mean_absolute_error(y_test, preds)`.

#### Corrected Production Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

df = pd.DataFrame({
    "sqft": [500, 800, 1000, 1200, 1500],
    "bedrooms": [1, 2, 2, 3, 3],
    "age_years": [20, 15, 10, 8, 2],
    "price_lakhs": [30, 45, 58, 70, 92]
})

X = df[["sqft", "bedrooms", "age_years"]]
y = df["price_lakhs"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=45)

model = LinearRegression().fit(X_train, y_train)

# Corrected: Evaluate strictly on holdout test set
test_preds = model.predict(X_test)
test_mae = mean_absolute_error(y_test, test_preds)
print("Unbiased Generalization Test MAE:", round(test_mae, 4))
```

#### Verification & Prevention Rule
In CI pipelines, assert that evaluation functions only receive `y_test` and `model.predict(X_test)`.

---

### Bug 07: Categorical String Contamination in Housing Columns
#### Reported Symptom
Fitting `LinearRegression` crashes with `ValueError: could not convert string to float: '3 BHK'`.

#### Buggy Code
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "sqft": [800, 1200, 1500],
    "bedrooms": ["2 BHK", "3 BHK", "3 BHK"],
    "price": [45, 65, 80]
})

X = df[["sqft", "bedrooms"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)
```

#### Diagnostic Tasks
1. Explain why Ordinary Least Squares cannot perform matrix operations on string columns.
2. What data cleaning step must be performed to extract the numeric bedroom count?
3. Provide the clean transformation script using Pandas `.str.extract()` or string stripping.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Column `bedrooms` contains formatted string text (e.g. `'2 BHK'`, `'3 BHK'`), causing NumPy/Scikit-Learn matrix conversion to crash with `ValueError: could not convert string to float`.
2. **Data Cleansing Need**: Linear regression requires pure numeric matrices. The numeric bedroom count must be extracted before fitting.
3. **Corrected Line**: `df["bedrooms"] = df["bedrooms"].str.extract(r'(\d+)').astype(int)`.

#### Corrected Production Implementation
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.DataFrame({
    "sqft": [800, 1200, 1500],
    "bedrooms": ["2 BHK", "3 BHK", "3 BHK"],
    "price": [45, 65, 80]
})

# Corrected: Extract numeric digit from string
df["bedrooms"] = df["bedrooms"].str.extract(r"(\d+)").astype(int)

X = df[["sqft", "bedrooms"]]
y = df["price"]

model = LinearRegression().fit(X, y)
print("Model fit successfully. Coefficients:", model.coef_)
```

#### Verification & Prevention Rule
Audit feature dtypes with `assert all(pd.api.types.is_numeric_dtype(df[c]) for c in feature_cols)` before model fitting.

---

### Bug 08: Premature Variable Deletion Based on Raw Correlation Sign
#### Reported Symptom
A junior analyst inspects `df.corr()` and drops `age_years` because its correlation with price is negative (`r = -0.61`), claiming "negative correlation means no relationship".

#### Buggy Code
```python
import pandas as pd

df = pd.DataFrame({
    "sqft": [800, 1200, 1500],
    "age_years": [15, 8, 2],
    "price": [40, 60, 85]
})

corr = df.corr()["price"]
# Faulty logic: dropping negative correlation
selected_features = [col for col in ["sqft", "age_years"] if corr[col] > 0]
print("Selected:", selected_features)
```

#### Diagnostic Tasks
1. What conceptual misunderstanding of Pearson correlation is embedded in this code?
2. Why is an `r = -0.61` predictor highly valuable in Multiple Linear Regression?
3. Provide the corrected filtering logic based on absolute correlation magnitude `abs(corr[col])`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: The filter `corr[col] > 0` discards `age_years` because its correlation is negative (`r = -0.61`).
2. **Conceptual Flaw**: Negative correlation represents an inverse relationship (older houses cost less), which is an extremely powerful predictive signal. Filtering by `> 0` discards valuable features.
3. **Corrected Line**: Filter by absolute magnitude: `abs(corr[col]) >= min_threshold`.

#### Corrected Production Implementation
```python
import pandas as pd

df = pd.DataFrame({
    "sqft": [800, 1200, 1500],
    "age_years": [15, 8, 2],
    "price": [40, 60, 85]
})

corr = df.corr()["price"]

# Corrected: Retain features based on absolute correlation strength
selected_features = [col for col in ["sqft", "age_years"] if abs(corr[col]) >= 0.30]
print("Properly Selected Features:", selected_features) # Retains both sqft and age_years
```

#### Verification & Prevention Rule
Always use `abs(corr)` when screening predictors to capture both positive and negative linear signals.

---

### Bug 09: Zero Division Error in Empty Partition Gradient Descent
#### Reported Symptom
A gradient descent function crashes with `ZeroDivisionError: division by zero` when called on edge-case partitions.

#### Buggy Code
```python
def batch_gradient_step(x_vals, y_vals, m, lr):
    predictions = [m * x for x in x_vals]
    errors = [p - y for p, y in zip(predictions, y_vals)]
    # Bug occurs here when list is empty
    grad = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
    return m - lr * grad
```

#### Diagnostic Tasks
1. Under what input condition does this function crash with `ZeroDivisionError`?
2. What defensive validation checks must be added at the top of the function?
3. Provide the robust function implementation.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: If `x_vals` is empty (`len(x_vals) == 0`), dividing the error summation by `len(x_vals)` raises a fatal `ZeroDivisionError`.
2. **Defensive Fix**: Add guard clauses at the beginning of the function to validate that inputs contain at least one observation.
3. **Corrected Implementation**: Check `if not x_vals or not y_vals: raise ValueError("Input data cannot be empty.")`.

#### Corrected Production Implementation
```python
def batch_gradient_step(x_vals: list[float], y_vals: list[float], m: float, lr: float) -> float:
    # Corrected: Defensive validation
    if not x_vals or not y_vals:
        raise ValueError("Inputs x_vals and y_vals must be non-empty.")
    if len(x_vals) != len(y_vals):
        raise ValueError("Length mismatch between x_vals and y_vals.")

    predictions = [m * x for x in x_vals]
    errors = [p - y for p, y in zip(predictions, y_vals)]
    grad = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
    return m - (lr * grad)
```

#### Verification & Prevention Rule
Always validate `len(X) > 0` and `len(X) == len(y)` in pure-Python optimization functions.

---

### Bug 10: Model Re-instantiation Overwriting Trained Weights
#### Reported Symptom
Calling `predict()` after training returns uncalibrated garbage predictions because the model instance was accidentally re-initialized.

#### Buggy Code
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

X_train = pd.DataFrame({"sqft": [500, 1000, 1500]})
y_train = pd.Series([30, 55, 85])
X_test = pd.DataFrame({"sqft": [800, 1200]})

model = LinearRegression()
model.fit(X_train, y_train)

# Faulty reassignment in pipeline
model = LinearRegression()
predictions = model.predict(X_test)
```

#### Diagnostic Tasks
1. What specific Scikit-Learn exception (`NotFittedError`) will line 13 throw in modern versions?
2. Explain the root cause of the variable shadowing / reassignment.
3. Provide the corrected script.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On line 12, `model = LinearRegression()` re-instantiates an unfitted model, erasing the trained weights stored in memory from line 10.
2. **Exception**: Calling `model.predict(X_test)` on line 13 raises `NotFittedError: This LinearRegression instance is not fitted yet`.
3. **Corrected Code**: Remove the redundant re-initialization on line 12.

#### Corrected Production Implementation
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

X_train = pd.DataFrame({"sqft": [500, 1000, 1500]})
y_train = pd.Series([30, 55, 85])
X_test = pd.DataFrame({"sqft": [800, 1200]})

model = LinearRegression()
model.fit(X_train, y_train)

# Corrected: Directly call predict on the fitted model
predictions = model.predict(X_test)
print("Valid predictions:", predictions)
```

#### Verification & Prevention Rule
Use static linting (Flake8/Pylance) to flag variable shadowing or re-assignments of estimator instances.

---

### Bug 11: Non-Reproducible Train-Test Split Causing Metric Fluctuation
#### Reported Symptom
Every time the automated CI test pipeline runs, the regression test MSE changes randomly between 3.8 and 5.2, causing test assertions to intermittently fail.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

df = pd.read_csv("housing_sample.csv")
X = df[["sqft", "bedrooms", "age_years"]]
y = df["price_lakhs"]

# Faulty non-seeded split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LinearRegression().fit(X_train, y_train)
mse = mean_squared_error(y_test, model.predict(X_test))

assert mse == 4.15, f"Expected 4.15, got {mse}"
```

#### Diagnostic Tasks
1. Why does omitting `random_state` produce unstable, fluctuating test metrics across runs?
2. What exact parameter fixes the pseudo-random sampling seed for deterministic reproducibility?
3. Provide the corrected `train_test_split` statement.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: `train_test_split(X, y, test_size=0.2)` omits the `random_state` parameter, causing non-deterministic splits on each execution.
2. **Consequence**: Test rows change randomly between CI runs, causing metrics to fluctuate and failing regression test assertions.
3. **Corrected Line**: Pass an explicit integer seed: `train_test_split(X, y, test_size=0.2, random_state=45)`.

#### Corrected Production Implementation
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

df = pd.DataFrame({
    "sqft": [500, 800, 1000, 1200, 1500],
    "price": [30, 48, 58, 70, 92]
})

# Corrected: Fixed random_state ensures deterministic reproducibility
X_train, X_test, y_train, y_test = train_test_split(
    df[["sqft"]], df["price"], test_size=0.2, random_state=45
)

model = LinearRegression().fit(X_train, y_train)
mse = mean_squared_error(y_test, model.predict(X_test))
print("Reproducible test MSE:", round(mse, 4))
```

#### Verification & Prevention Rule
Enforce code review checks requiring explicit `random_state` arguments on all stochastic Scikit-Learn functions.

---

### Bug 12: Incorrect RMSE Calculation via Un-rooted MSE
#### Reported Symptom
A dashboard displays an RMSE of "12.25 lakhs" for a property dataset where average home prices are 50 lakhs, alarming executives with an apparent 25% error margin.

#### Buggy Code
```python
from sklearn.metrics import mean_squared_error

y_true = [50.0, 60.0, 40.0, 70.0]
y_pred = [52.0, 55.0, 44.0, 68.0]

# Faulty calculation intended for RMSE
rmse = mean_squared_error(y_true, y_pred)
print(f"Reported RMSE: {rmse} lakhs")
```

#### Diagnostic Tasks
1. What metric was actually computed on line 7 instead of RMSE?
2. In what units is 12.25 actually expressed (lakhs vs lakhs²)?
3. Provide the corrected RMSE calculation using `math.sqrt()` (Zero NumPy).

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: `rmse = mean_squared_error(y_true, y_pred)` computes the raw MSE, forgetting to apply the square root function.
2. **Consequence**: The reported value `12.25` is in squared units (`lakhs²`), exaggerating the error magnitude by squaring it.
3. **Corrected Line**: `rmse = math.sqrt(mean_squared_error(y_true, y_pred))`.

#### Corrected Production Implementation
```python
import math
from sklearn.metrics import mean_squared_error

y_true = [50.0, 60.0, 40.0, 70.0]
y_pred = [52.0, 55.0, 44.0, 68.0]

# Corrected: Apply math.sqrt to compute true RMSE (Zero-NumPy compliant)
mse = mean_squared_error(y_true, y_pred)
rmse = math.sqrt(mse)

print(f"Correct RMSE: {rmse:.2f} lakhs (Target units restored!)")
```

#### Verification & Prevention Rule
Always verify dimensional units: if target is in lakhs, RMSE must be in lakhs (`math.sqrt(mse)`), while MSE remains in lakhs².

---

