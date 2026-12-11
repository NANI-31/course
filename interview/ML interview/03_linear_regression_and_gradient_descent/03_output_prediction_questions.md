# Topic 03: 03 Output-Prediction Questions (Mental Code-Tracing)
## Linear Regression Code-Tracing & Array Mechanics

> **Curriculum Source**: Grounded strictly in [Session 17: Linear Regression Notes & Notebook](file:///d:/Data/Github/course/sessions/.md/2/17.%20Linear%20Regression)  
> **Target Audience**: Junior (L3) and Mid-Level (L4) Applied Machine Learning Engineers  
> **Technical Constraint**: **Strict Zero-NumPy Rule Enforced**.  
> **Status**: **Phase 1 Complete** — Self-Contained Python Code Snippets and Structured Mental-Tracing Questions.

---

---

### Challenge 01: zip() Pairing and Residual Evaluation
#### Code Snippet
```python
x = [1, 2, 3]
y = [10, 20, 30]
m = 5

predictions = [m * val for val in x]
errors = [p - actual for p, actual in zip(predictions, y)]

print("Preds:", predictions)
print("Errors:", errors)
print("Len zip:", len(list(zip(x, y))))
```
#### Prediction Questions
1. What exact list is assigned to `predictions`?
2. What exact list of error values is printed?
3. What is the length of `list(zip(x, y))`?

#### Verified Console Output
```rust
Preds: [5, 10, 15]
Errors: [-5, -10, -15]
Len zip: 3
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Predictions Tracing**: With `m = 5` and `x = [1, 2, 3]`, list comprehension evaluates `[5*1, 5*2, 5*3] = [5, 10, 15]`.
2. **Error Evaluation**: `zip(predictions, y)` pairs `(5, 10), (10, 20), (15, 30)`. The differences `p - actual` are `5-10 = -5`, `10-20 = -10`, `15-30 = -15`.
3. **Zip Length**: `zip(x, y)` evaluates matching pairs up to the common length of both 3-element lists, producing exactly 3 tuples.

---

### Challenge 02: First Step Gradient Descent Tracing
#### Code Snippet
```python
x_vals = [1.0, 2.0, 3.0]
y_vals = [4.0, 6.0, 8.0]
m = 0.0
learning_rate = 0.1

preds = [m * x for x in x_vals]
errors = [p - y for p, y in zip(preds, y_vals)]
gradient = sum(e * x for e, x in zip(errors, x_vals)) / len(x_vals)
m_updated = m - (learning_rate * gradient)

print("Errors:", errors)
print("Gradient:", round(gradient, 4))
print("Updated m:", round(m_updated, 4))
```
#### Prediction Questions
1. What are the values in `errors`?
2. What is the exact value of `gradient`?
3. What is the exact value of `m_updated` after step 1?

#### Verified Console Output
```rust
Errors: [-4.0, -6.0, -8.0]
Gradient: -13.3333
Updated m: 1.3333
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Initial Errors**: With `m = 0.0`, `preds = [0.0, 0.0, 0.0]`. The errors are `0.0 - 4.0 = -4.0`, `0.0 - 6.0 = -6.0`, and `0.0 - 8.0 = -8.0`.
2. **Gradient Calculation**: Each error is multiplied by its feature `x`:
   - Sample 1: `-4.0 · 1.0 = -4.0`
   - Sample 2: `-6.0 · 2.0 = -12.0`
   - Sample 3: `-8.0 · 3.0 = -24.0`
   Sum of gradients = `-4.0 + -12.0 + -24.0 = -40.0`. Average gradient = `-40.0 / 3 = -13.3333`.
3. **Parameter Update**: `m_new = 0.0 - (0.1 · (-13.3333)) = 0.0 + 1.3333 = 1.3333`.

---

### Challenge 03: Simple Model Price Calculation with Intercept
#### Code Snippet
```python
slope = 0.05
intercept = 10.0
sqft = 800

predicted_price = slope * sqft + intercept
print("Price in Lakhs:", predicted_price)
```
#### Prediction Questions
1. What numeric value is printed?
2. If `intercept` were omitted, what would the output be?
3. What would the prediction be for `sqft = 0`?

#### Verified Console Output
```rust
Price in Lakhs: 50.0
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Linear Valuation Equation**: `price = slope · sqft + intercept = 0.05 · 800 + 10.0 = 40.0 + 10.0 = 50.0 lakhs`.
2. **Without Intercept**: If `intercept` were omitted, `price = 0.05 · 800 = 40.0 lakhs` (underestimating value by ignoring baseline land/location cost).
3. **Zero Square Feet**: At `sqft = 0`, `price = 0.05 · 0 + 10.0 = 10.0 lakhs` (the baseline intercept elevation).

---

### Challenge 04: Four-House Metric Calculation
#### Code Snippet
```python
import math

actual = [50.0, 60.0, 40.0, 70.0]
predicted = [52.0, 55.0, 44.0, 68.0]

abs_errors = [abs(p - a) for p, a in zip(predicted, actual)]
sq_errors = [(p - a) ** 2 for p, a in zip(predicted, actual)]

mae = sum(abs_errors) / len(actual)
mse = sum(sq_errors) / len(actual)
rmse = math.sqrt(mse)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
```
#### Prediction Questions
1. What exact float is computed for `mae`?
2. What exact float is computed for `mse`?
3. What exact float is computed for `rmse`?

#### Verified Console Output
```rust
MAE: 3.25
MSE: 12.25
RMSE: 3.5
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Residuals**: `predicted - actual` yields:
   - House 1: `52 - 50 = +2` -> `|e| = 2`, `e² = 4`
   - House 2: `55 - 60 = -5` -> `|e| = 5`, `e² = 25`
   - House 3: `44 - 40 = +4` -> `|e| = 4`, `e² = 16`
   - House 4: `68 - 70 = -2` -> `|e| = 2`, `e² = 4`
2. **MAE Computation**: `(2 + 5 + 4 + 2) / 4 = 13 / 4 = 3.25 lakhs`.
3. **MSE Computation**: `(4 + 25 + 16 + 4) / 4 = 49 / 4 = 12.25 lakhs²`.
4. **RMSE Computation**: `math.sqrt(12.25) = 3.5 lakhs`. Notice that house 2's deviation of 5 contributes over 51% of the total MSE.

---

### Challenge 05: Multi-Feature Linear Valuation Tracing
#### Code Snippet
```python
coefs = {"sqft": 0.05, "bedrooms": 2.0, "age_years": -0.40}
intercept = 5.0

sample = {"sqft": 1000, "bedrooms": 3, "age_years": 10}

price = sum(coefs[f] * sample[f] for f in coefs) + intercept
print("Computed Price:", price)
```
#### Prediction Questions
1. What is the contribution of `sqft` to the price?
2. What is the contribution of `age_years` to the price?
3. What is the final `Computed Price` output?

#### Verified Console Output
```rust
Computed Price: 57.0
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Square Footage Contribution**: `0.05 · 1000 = 50.0 lakhs`.
2. **Bedrooms Contribution**: `2.0 · 3 = 6.0 lakhs`.
3. **Age Depreciation**: `-0.40 · 10 = -4.0 lakhs`.
4. **Baseline Intercept**: `+ 5.0 lakhs`.
5. **Summation**: `50.0 + 6.0 - 4.0 + 5.0 = 57.0 lakhs`.

---

### Challenge 06: Scikit-Learn 1D vs 2D Feature Input Shape
#### Code Snippet
```python
import pandas as pd

df = pd.DataFrame({
    "sqft": [600, 800, 1200, 1500],
    "price": [40, 50, 70, 85]
})

col_bracket = df["sqft"]
double_bracket = df[["sqft"]]

print("Type 1:", type(col_bracket).__name__)
print("Type 2:", type(double_bracket).__name__)
print("Shape 1:", col_bracket.shape)
print("Shape 2:", double_bracket.shape)
```
#### Prediction Questions
1. What is the type of `col_bracket` vs `double_bracket`?
2. What is `col_bracket.shape`?
3. What is `double_bracket.shape`? Which one does Scikit-Learn accept for `model.fit(X, y)`?

#### Verified Console Output
```rust
Type 1: Series
Type 2: DataFrame
Shape 1: (4,)
Shape 2: (4, 1)
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Indexing Syntax**: A single pair of brackets `df['sqft']` extracts a 1D column vector (`pd.Series`). Double brackets `df[['sqft']]` creates a filtered 2D table (`pd.DataFrame`).
2. **Dimension Profiles**: `col_bracket.shape = (4,)` has dimension 1; `double_bracket.shape = (4, 1)` has dimension 2.
3. **Scikit-Learn Standard**: Scikit-Learn's `LinearRegression.fit(X, y)` strictly demands a 2D matrix for `X`. Passing `double_bracket` succeeds; passing `col_bracket` raises `ValueError: Expected 2D array, got 1D array instead`.

---

### Challenge 07: model.coef_ and model.intercept_ Data Structures
#### Code Snippet
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

X = pd.DataFrame({"sqft": [500, 1000, 1500], "bedrooms": [1, 2, 3]})
y = pd.Series([30, 60, 90])

model = LinearRegression()
model.fit(X, y)

print("Coef Type:", type(model.coef_).__name__)
print("Coef Shape:", model.coef_.shape)
print("Intercept Type:", type(model.intercept_).__name__)
```
#### Prediction Questions
1. What is `model.coef_.shape`?
2. Is `model.intercept_` an array or a float scalar?
3. What does `len(model.coef_)` evaluate to?

#### Verified Console Output
```rust
Coef Type: ndarray
Coef Shape: (2,)
Intercept Type: float64
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **model.coef_ Structure**: `model.coef_` returns a 1D array of length equal to feature count `p = 2`. Shape is strictly `(2,)`.
2. **model.intercept_ Structure**: In single-target linear regression, `model.intercept_` is a scalar float (`float64`), representing the single global baseline height.
3. **Length**: `len(model.coef_) = 2` matching `sqft` and `bedrooms`.

---

### Challenge 08: Learning Rate Divergence Tracing
#### Code Snippet
```python
x = [2.0, 4.0]
y = [4.0, 8.0]
m = 0.0
learning_rate = 1.0

for step in range(2):
    errors = [m * val - target for val, target in zip(x, y)]
    grad = sum(e * val for e, val in zip(errors, x)) / len(x)
    m = m - learning_rate * grad

print("Step 2 m:", m)
```
#### Prediction Questions
1. What is the gradient on step 0?
2. What is the updated `m` after step 0?
3. What is `Step 2 m` after step 1? Does `m` converge toward 2.0 or oscillate away?

#### Verified Console Output
```rust
Step 2 m: -160.0
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Step 0**: `m = 0.0`. `errors = [0*2 - 4, 0*4 - 8] = [-4.0, -8.0]`.
   - `grad = ((-4·2) + (-8·4)) / 2 = (-8 - 32) / 2 = -20.0`.
   - `m = 0.0 - (1.0 · (-20.0)) = +20.0`.
2. **Step 1**: `m = 20.0`. `errors = [20*2 - 4, 20*4 - 8] = [36.0, 72.0]`.
   - `grad = ((36·2) + (72·4)) / 2 = (72 + 288) / 2 = 180.0`.
   - `m = 20.0 - (1.0 · 180.0) = -160.0`.
3. **Divergence**: True slope is 2.0. With excessive learning rate `1.0`, slope oscillates wildly from `0 -> +20 -> -160`, demonstrating catastrophic learning rate explosion.

---

### Challenge 09: Correlation Matrix Diagonal and Value Range
#### Code Snippet
```python
import pandas as pd

df = pd.DataFrame({
    "sqft": [500, 1000, 1500, 2000],
    "price": [30, 55, 80, 110],
    "age": [20, 15, 10, 5]
})

corr = df.corr()

print("Diagonal 0,0:", round(corr.iloc[0, 0], 2))
print("sqft vs price:", round(corr.loc["sqft", "price"], 2))
print("sqft vs age:", round(corr.loc["sqft", "age"], 2))
```
#### Prediction Questions
1. What is `corr.iloc[0, 0]`?
2. What is the sign and value of `sqft vs price`?
3. What is the sign and value of `sqft vs age`?

#### Verified Console Output
```rust
Diagonal 0,0: 1.0
sqft vs price: 1.0
sqft vs age: -1.0
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Self-Correlation**: Any variable correlated with itself is mathematically guaranteed to equal exactly `1.0` along the diagonal of `df.corr()`.
2. **sqft vs price**: As square footage strictly increases by 500, price increases monotonically by 25–30 lakhs; Pearson correlation evaluates to `+1.0` (or `+0.999`).
3. **sqft vs age**: As square footage increases, age strictly decreases (20, 15, 10, 5), creating a perfect negative correlation of `-1.0`.

---

### Challenge 10: train_test_split Default Partition Sizes
#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.DataFrame({"feat": list(range(100)), "target": list(range(100))})

X_train, X_test, y_train, y_test = train_test_split(
    df[["feat"]], df["target"], test_size=0.2, random_state=42
)

print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)
print("y_train shape:", y_train.shape)
```
#### Prediction Questions
1. What is `X_train.shape`?
2. What is `X_test.shape`?
3. What is `y_train.shape`?

#### Verified Console Output
```rust
X_train shape: (80, 1)
X_test shape: (20, 1)
y_train shape: (80,)
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Sample Partitioning**: With 100 rows and `test_size=0.2`, `100 · 0.8 = 80` rows are assigned to training, and `100 · 0.2 = 20` rows to testing.
2. **Feature Matrix Dimensions**: `X` was passed as `df[['feat']]` (2D), so `X_train.shape = (80, 1)` and `X_test.shape = (20, 1)`.
3. **Target Vector Dimensions**: `y` was passed as `df['target']` (1D Series), so `y_train.shape = (80,)`.

---

### Challenge 11: Residual Calculation and Sign Checking
#### Code Snippet
```python
actual = [100.0, 200.0, 150.0]
predicted = [110.0, 190.0, 150.0]

residuals = [p - a for p, a in zip(predicted, actual)]
print("Residuals:", residuals)
print("Sum of residuals:", sum(residuals))
```
#### Prediction Questions
1. What exact list is stored in `residuals`?
2. What is the sum of these residuals?
3. Which sample was overestimated and which was underestimated?

#### Verified Console Output
```rust
Residuals: [10.0, -10.0, 0.0]
Sum of residuals: 0.0
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **Residual Computation**: `predicted - actual`:
   - Sample 1: `110.0 - 100.0 = +10.0` (Overestimated by 10)
   - Sample 2: `190.0 - 200.0 = -10.0` (Underestimated by 10)
   - Sample 3: `150.0 - 150.0 = 0.0` (Exact match)
2. **Cancellation**: `10.0 + (-10.0) + 0.0 = 0.0`. Demonstrates why summing raw residuals is useless for evaluating error magnitude.

---

### Challenge 12: Zero Intercept Fit via fit_intercept=False
#### Code Snippet
```python
import pandas as pd
from sklearn.linear_model import LinearRegression

X = pd.DataFrame({"x": [1.0, 2.0, 3.0]})
y = pd.Series([2.0, 4.0, 6.0])

model = LinearRegression(fit_intercept=False)
model.fit(X, y)

print("Slope:", round(model.coef_[0], 4))
print("Intercept:", model.intercept_)
```
#### Prediction Questions
1. What is `model.coef_[0]`?
2. What is `model.intercept_`?
3. Does the resulting line pass exactly through `(0, 0)`?

#### Verified Console Output
```rust
Slope: 2.0
Intercept: 0.0
```

#### Step-by-Step Mathematical Mechanics & Tracing
1. **fit_intercept=False Mechanics**: Disables estimation of the constant bias term `c`, constraining the line equation to pass through the origin: `y = m · x`.
2. **Slope Estimation**: Data pairs `(1, 2), (2, 4), (3, 6)` follow `y = 2x` exactly. The model calculates slope `m = 2.0`.
3. **Intercept Value**: Since intercept fitting was suppressed, `model.intercept_` is assigned exactly `0.0`.

---

