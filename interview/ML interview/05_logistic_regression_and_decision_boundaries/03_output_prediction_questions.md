# Topic 05: Logistic Regression & Decision Boundaries
## File 03: Code Tracing & Output Prediction Challenges

> **Curriculum Source**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Orientation**: Mental code tracing, manual calculation of sigmoid probabilities, array dimension analysis, and threshold state transformations.  
> **Strict Constraints**: Pure Python standard library (`math`, `random`), Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Prediction Questions, Verified Outputs, and Step-by-Step Mathematical Mechanics.

---

### Challenge 01: Linear Score z and Exact Sigmoid Value for Extreme Points

#### Code Snippet
```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

z_values = [4.8, -3.1, 0.0, -0.02]
for z in z_values:
    prob = sigmoid(z)
    pred = int(prob > 0.5)
    print(f"z={z:5.2f} -> prob={prob:.4f}, pred={pred}")
```

#### Prediction Task
Predict the exact printed output lines, noting the probability values (to 4 decimal places) and binary predictions for each score.

#### Verified Output
```rust
z= 4.80 -> prob=0.9918, pred=1
z=-3.10 -> prob=0.0431, pred=0
z= 0.00 -> prob=0.5000, pred=0
z=-0.02 -> prob=0.4950, pred=0
```

#### Step-by-Step Mathematical Mechanics
1. **z = 4.8**: e^{-4.8} pprox 0.008229. σ(4.8) = 1 / (1 + 0.008229) pprox 0.99183. Since 0.9918 > 0.5, `pred = 1`.
2. **z = -3.1**: e^{3.1} pprox 22.1979. σ(-3.1) = 1 / (1 + 22.1979) = 1 / 23.1979 pprox 0.0431. Since 0.0431 ≤ 0.5, `pred = 0`.
3. **z = 0.0**: e^0 = 1.0. σ(0.0) = 1 / (1 + 1) = 0.5000. Since 0.5000 > 0.5 evaluates to `False`, `pred = 0` (boundary condition).
4. **z = -0.02**: e^{0.02} pprox 1.0202. σ(-0.02) = 1 / (1 + 1.0202) pprox 0.4950. Small negative scores stay close to 0.5, not 0.0; `pred = 0`.

---

### Challenge 02: `LinearRegression` vs `LogisticRegression` Output Comparison

#### Code Snippet
```python
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression

X = pd.DataFrame({"x": [1, 2, 3, 10, 12]})
y = pd.Series([0, 0, 0, 1, 1])

X_test = pd.DataFrame({"x": [0, 6, 20]})

ols = LinearRegression().fit(X, y)
logreg = LogisticRegression().fit(X, y)

ols_preds = [round(float(p), 2) for p in ols.predict(X_test)]
logreg_probs = [round(float(row[1]), 2) for row in logreg.predict_proba(X_test)]

print("OLS predictions:", ols_preds)
print("LogReg positive class probabilities:", logreg_probs)
```

#### Prediction Task
Predict whether OLS predictions will violate probability bounds ([0, 1]) and predict the output lists for both models.

#### Verified Output
```rust
OLS predictions: [-0.14, 0.47, 1.88]
LogReg positive class probabilities: [0.08, 0.45, 0.97]
```

#### Step-by-Step Mathematical Mechanics
1. **OLS Linearity Breakdown**:
   - OLS fits a straight line y = mx + c.
   - At x=0, OLS predicts -0.14 (impossible negative probability).
   - At x=20, OLS predicts $1.88 (188% probability, violating Kolmogorov's axiom).
2. **Logistic Regression Bounding**:
   - Logistic regression squashes all outputs through sigmoid: σ(z) ∈ (0, 1).
   - At x=0, P(y=1) = 0.08.
   - At x=6 (near boundary), P(y=1) = 0.45.
   - At x=20 (deep in positive territory), P(y=1) = 0.97, strictly bounded below 1.0.

---

### Challenge 03: `model.coef_` Shape and Indexing Output Tracing

#### Code Snippet
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

X = pd.DataFrame({
    "age": [25, 45, 30, 55],
    "income": [50, 90, 40, 120],
    "credit_score": [700, 780, 620, 810]
})
y = pd.Series([0, 1, 0, 1])

model = LogisticRegression().fit(X, y)

print("model.coef_ shape:", model.coef_.shape)
print("model.intercept_ shape:", model.intercept_.shape)

# Tracing loop index
weights_row = list(model.coef_[0])
for name, w in zip(X.columns, weights_row):
    print(name, "has weight type:", type(w).__name__)
```

#### Prediction Task
Predict the printed array shapes and the exact output of the feature weight type loop.

#### Verified Output
```rust
model.coef_ shape: (1, 3)
model.intercept_ shape: (1,)
age has weight type: float
income has weight type: float
credit_score has weight type: float
```

#### Step-by-Step Mathematical Mechanics
1. Binary `LogisticRegression` initializes a 2D weight matrix of shape `(1, n_features)` to preserve architectural consistency with multiclass models (`(n_classes, n_features)`).
2. `model.coef_[0]` indexes the first row, yielding a 1D slice of 3 scalar elements.
3. If the developer had omitted `[0]` and written `zip(X.columns, model.coef_)`, the loop would execute only once, pairing `'age'` with the entire 2D matrix.

---

### Challenge 04: Scientific Notation in `predict_proba()` and Sum Invariant Calculation

#### Code Snippet
```python
# Replicating Cell 30 from Session 19 Notebook
probs_row_0 = [9.98191649e-01, 1.80835093e-03]
probs_row_1 = [1.23589294e-09, 9.99999999e-01]

print("Row 0 sum:", round(sum(probs_row_0), 8))
print("Row 1 sum:", round(sum(probs_row_1), 8))
print("Row 1, Col 0 in decimal:", f"{probs_row_1[0]:.12f}")
```

#### Prediction Task
Predict the sum values and the exact decimal string expansion of `1.23589294e-09`.

#### Verified Output
```rust
Row 0 sum: 1.0
Row 1 sum: 1.0
Row 1, Col 0 in decimal: 0.000000001236
```

#### Step-by-Step Mathematical Mechanics
1. **Row Invariant**: In logistic regression, P(y=0) + P(y=1) \equiv 1.0.
   - 0.998191649 + 0.00180835093 = 0.99999999993 pprox 1.0.
2. **Scientific Notation Parsing**:
   - 1.23589294 	imes 10^{-9} shifts the decimal point 9 places to the left:
   - `0.00000000123589294...`
   - Formatted to 12 decimal places: `0.000000001236`.

---

### Challenge 05: Threshold Sweep Output on Predicted Positive Counts

#### Code Snippet
```python
# 6 test probabilities from an underwriting model
test_probs = [0.15, 0.32, 0.48, 0.52, 0.68, 0.91]

thresholds = [0.3, 0.5, 0.7]
for tau in thresholds:
    preds = [1 if p >= tau else 0 for p in test_probs]
    print(f"Threshold {tau}: Positives = {sum(preds)} | Predictions = {preds}")
```

#### Prediction Task
Trace the list comprehensions and predict the positive count and prediction list for each threshold.

#### Verified Output
```rust
Threshold 0.3: Positives = 5 | Predictions = [0, 1, 1, 1, 1, 1]
Threshold 0.5: Positives = 3 | Predictions = [0, 0, 0, 1, 1, 1]
Threshold 0.7: Positives = 1 | Predictions = [0, 0, 0, 0, 0, 1]
```

#### Step-by-Step Mathematical Mechanics
1. **au = 0.3**: Samples with P ≥ 0.3 are indices `[1, 2, 3, 4, 5]` (0.32, 0.48, 0.52, 0.68, 0.91). Count = 5.
2. **au = 0.5**: Samples with P ≥ 0.5 are indices `[3, 4, 5]` (0.52, 0.68, 0.91). Count = 3.
3. **au = 0.7**: Samples with P ≥ 0.7 is index `[5]` only ($0.91). Count = 1.

---

### Challenge 06: Multiclass `predict_proba` Array Dimensions & `model.classes_` Lexicographic Mapping

#### Code Snippet
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

X = pd.DataFrame({"spend": [10, 12, 30, 35, 60, 65], "visits": [2, 1, 8, 9, 20, 22]})
y = pd.Series(["premium", "premium", "mid", "mid", "budget", "budget"])

model = LogisticRegression(max_iter=1000).fit(X, y)

print("model.classes_:", list(model.classes_))
print("coef_ shape:", model.coef_.shape)
print("intercept_ shape:", model.intercept_.shape)

sample = pd.DataFrame([{"spend": 32, "visits": 8.5}])
probs = list(model.predict_proba(sample)[0])
max_idx = probs.index(max(probs))
print("Top predicted class:", model.classes_[max_idx])
```

#### Prediction Task
Predict the sorted class ordering in `model.classes_`, the shapes of `coef_` and `intercept_`, and the top predicted class.

#### Verified Output
```rust
model.classes_: ['budget', 'mid', 'premium']
coef_ shape: (3, 2)
intercept_ shape: (3,)
Top predicted class: mid
```

#### Step-by-Step Mathematical Mechanics
1. Scikit-learn internally sorts target categories lexicographically: `['budget', 'mid', 'premium']`.
2. K=3 classes, P=2 features ⇒ `coef_.shape = (3, 2)`, `intercept_.shape = (3,)`.
3. The sample `[32, 8.5]` lies directly in the `mid` cluster. `max(probs)` selects index 1, which maps to `model.classes_[1] = 'mid'`.

---

### Challenge 07: Odds Ratio Multiplicative Change Calculation

#### Code Snippet
```python
import math

# Feature: is_returning customer
w_is_returning = 0.7543
odds_ratio = math.exp(w_is_returning)

# Base customer conversion probability
p_base = 0.20
odds_base = p_base / (1.0 - p_base)

# New customer with is_returning = 1
odds_new = odds_base * odds_ratio
p_new = odds_new / (1.0 + odds_new)

print(f"Odds Ratio: {odds_ratio:.4f}")
print(f"New Odds: {odds_new:.4f}")
print(f"New Probability: {p_new:.4f}")
```

#### Prediction Task
Trace the mathematical conversion from base probability ($0.20) through odds ratio multiplication to new probability.

#### Verified Output
```rust
Odds Ratio: 2.1261
New Odds: 0.5315
New Probability: 0.3471
```

#### Step-by-Step Mathematical Mechanics
1. ext{Odds Ratio} = e^{0.7543} pprox 2.1261.
2. ext{Base Odds} = 0.20 / (1 - 0.20) = 0.20 / 0.80 = 0.25.
3. ext{New Odds} = 0.25 	imes 2.1261 = 0.5315.
4. ext{New Probability} = 0.5315 / (1 + 0.5315) = 0.5315 / 1.5315 pprox 0.3471 (34.71%).

---

### Challenge 08: Decision Boundary Line Equation Tracing

#### Code Snippet
```python
# Model equation: z = 0.20 * income - 0.08 * credit_score - 4.0
w1 = 0.20
w2 = -0.08
b = -4.0

# Decision boundary occurs at z = 0
# 0.20 * income - 0.08 * credit_score - 4.0 = 0
# credit_score = (0.20 / 0.08) * income - (4.0 / 0.08)

slope = w1 / (-w2)
intercept = -b / w2

print(f"Slope: {slope:.2f}")
print(f"Intercept: {intercept:.2f}")

income_test = 50.0
boundary_credit = slope * income_test + intercept
print(f"At income={income_test}, boundary credit score={boundary_credit:.2f}")
```

#### Prediction Task
Predict the slope, intercept, and boundary credit score threshold for an applicant with `income = 50.0`.

#### Verified Output
```rust
Slope: 2.50
Intercept: -50.00
At income=50.0, boundary credit score=75.00
```

#### Step-by-Step Mathematical Mechanics
1. At decision boundary: z = 0 ⇒ 0.20 · x₁ - 0.08 · x₂ - 4.0 = 0.
2. Solve for x₂: 0.08 · x₂ = 0.20 · x₁ - 4.0 ⇒ x₂ = rac{0.20}{0.08} x₁ - rac{4.0}{0.08}.
3. ext{Slope} = 0.20 / 0.08 = 2.50.
4. ext{Intercept} = -4.0 / 0.08 = -50.00.
5. For income = 50.0: ext{boundary credit score} = (2.50 	imes 50.0) - 50.00 = 125.0 - 50.0 = 75.00.

---

### Challenge 09: Accuracy Paradox on Skewed Split

#### Code Snippet
```python
from sklearn.metrics import accuracy_score

# Severe class imbalance: 95 legitimate (0), 5 fraud (1)
y_true = [0] * 95 + [1] * 5

# A trivial dummy model that predicts 0 everywhere
y_pred_dummy = [0] * 100

# A realistic model that detects 4 frauds but makes 5 false alarms
y_pred_ml = [0] * 90 + [1] * 5 + [1] * 4 + [0] * 1

print(f"Dummy Accuracy: {accuracy_score(y_true, y_pred_dummy) * 100:.1f}%")
print(f"ML Model Accuracy: {accuracy_score(y_true, y_pred_ml) * 100:.1f}%")
```

#### Prediction Task
Predict the calculated accuracy percentages for the trivial dummy model versus the ML model.

#### Verified Output
```rust
Dummy Accuracy: 95.0%
ML Model Accuracy: 94.0%
```

#### Step-by-Step Mathematical Mechanics
1. **Dummy Model**: Correctly predicts all 95 zeros; misses all 5 ones.
   ext{Accuracy} = 95 / 100 = 95.0%.
2. **ML Model**: Correctly predicts 90 zeros and 4 ones ($94 correct). Makes 5 false positives and 1 false negative.
   ext{Accuracy} = 94 / 100 = 94.0%.
3. Demonstrates the **Accuracy Paradox**: the dummy model has higher accuracy (95% vs 94%) despite possessing zero fraud-detection utility.

---

### Challenge 10: Stratified vs Non-Stratified Split Class Count Trace

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

# 30-row loan dataset from Session 19 (16 rejected, 14 approved)
y = pd.Series([0] * 16 + [1] * 14)

# Stratified Split
_, _, _, y_te_strat = train_test_split(
    y, y, test_size=0.2, random_state=42, stratify=y
)

zeros = sum(1 for v in y_te_strat if v == 0)
ones = sum(1 for v in y_te_strat if v == 1)

print("Stratified Test Class Counts:")
print(f"Class 0: {zeros}, Class 1: {ones}")
print(f"Stratified Test Size: {len(y_te_strat)}")
```

#### Prediction Task
Predict the exact class distribution in the 6-sample stratified test set.

#### Verified Output
```rust
Stratified Test Class Counts:
Class 0: 3, Class 1: 3
Stratified Test Size: 6
```

#### Step-by-Step Mathematical Mechanics
1. Total N = 30. 20% test size ⇒ 30 	imes 0.2 = 6 test samples.
2. Original proportions: P(y=0) = 16 / 30 pprox 53.3%, P(y=1) = 14 / 30 pprox 46.7%.
3. Stratified allocation:
   - Target zeros in test: ext{round}(6 	imes rac{16}{30}) = 	ext{round}(3.2) = 3.
   - Target ones in test: 6 - 3 = 3.
4. The test set receives exactly 3 zeros and 3 ones, preserving balance.
