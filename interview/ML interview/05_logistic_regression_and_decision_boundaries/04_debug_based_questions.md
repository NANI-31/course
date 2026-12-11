# Topic 05: Logistic Regression & Decision Boundaries
## File 04: Diagnostic & Bug Fixing Challenges

> **Curriculum Source**: Grounded strictly in [Session 19: Logistic Regression](file:///d:/Data/Github/course/sessions/.md/2/19.%20Logistic%20Regression)  
> **Orientation**: Practical diagnostic debugging, identifying runtime exceptions, fixing silent numerical optimization traps, and correcting scikit-learn API errors.  
> **Strict Constraints**: Reported Symptoms, Full Buggy Code, Diagnostic Tasks, Root Cause Analyses, and Production Corrected Code.  
> **Phase**: Complete Bug Descriptions, Diagnostic Tasks, Root Cause Breakdowns, and Verified Implementations.

---

### Bug 01: The 2D Array TypeError Trap (`model.coef_` Indexing)

#### Reported Symptom
A junior data scientist trains a `LogisticRegression` model on the loan dataset and attempts to display feature weights with 4 decimal places. The script crashes immediately with:
```rust
TypeError: unsupported format string passed to numpy.ndarray.__format__
```

#### Buggy Code
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("loan_applications.csv")
X = df[["age", "income_k", "credit_score", "loan_amount_k"]]
y = df["approved"]

model = LogisticRegression(random_state=42)
model.fit(X, y)

# Printing feature weights
for feature, coef in zip(X.columns, model.coef_):
    print(f"{feature}: {coef:.4f}")
```

#### Diagnostic Tasks
1. Identify why `model.coef_` causes a `TypeError` when formatted with `:.4f`.
2. Explain the architectural difference between `LinearRegression.coef_` and `LogisticRegression.coef_`.
3. Provide the corrected loop.

#### Root Cause Analysis
In `scikit-learn`, `LogisticRegression.coef_` is always a 2D NumPy array of shape `(n_classes, n_features)` to remain consistent with multiclass configurations. For binary classification, its shape is `(1, 4)`. When iterating with `zip(X.columns, model.coef_)`, Python pairs `X.columns[0]` (`'age'`) with `model.coef_[0]` (which is the entire array of 4 coefficients: `array([0.0102, 0.2028, -0.0892, 0.2091])`). Passing an array to float string formatter `:.4f` triggers `TypeError`.

#### Corrected Code & Best Practice
```python
# FIX: Index row 0 to extract the 1D slice of scalar weights
for feature, coef in zip(X.columns, model.coef_[0]):
    print(f"{feature}: {coef:.4f}")
print(f"Intercept: {model.intercept_[0]:.4f}")
```

---

### Bug 02: The String-to-Float Crash (`ValueError: could not convert string to float`)

#### Reported Symptom
An engineer adds `employment_type` (`Salaried`, `Self-Employed`, `Business`, `Student`) into the feature matrix and fits `LogisticRegression`. The training script throws:
```rust
ValueError: could not convert string to float: 'Salaried'
```

#### Buggy Code
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("loan_applications.csv")
# Including unencoded categorical column
X = df[["age", "income_k", "credit_score", "loan_amount_k", "employment_type"]]
y = df["approved"]

model = LogisticRegression()
model.fit(X, y)
```

#### Diagnostic Tasks
1. Explain why linear models fail when passed string data.
2. Identify why `employment_type` cannot simply be label-encoded with arbitrary integers.
3. Provide the correct preprocessing pipeline using `OneHotEncoder`.

#### Root Cause Analysis
Scikit-learn algorithms execute matrix dot-products (X w). String objects cannot be multiplied by floating-point weights. Furthermore, `employment_type` is nominal (unranked); using ordinal integer mapping (0, 1, 2, 3) falsely imposes that `Business` ($3) is three times `Salaried` (1). One-Hot Encoding is strictly required.

#### Corrected Code & Best Practice
```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(drop="first", sparse_output=False), ["employment_type"])
], remainder="passthrough")

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(max_iter=1000))
])
pipeline.fit(X, y)
```

---

### Bug 03: Unscaled Feature Solver Stalling (`ConvergenceWarning: lbfgs failed to converge`)

#### Reported Symptom
When fitting `LogisticRegression` on unscaled customer data with large dollar amounts, the console outputs:
```rust
ConvergenceWarning: lbfgs failed to converge (status=1):
STOP: TOTAL NO. of ITERATIONS REACHED LIMIT.
Increase the number of iterations (max_iter) or scale the data.
```

#### Buggy Code
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

# income is in raw dollars (50,000 to 250,000), age is in years (20 to 70)
X = df[["age", "annual_income_dollars", "credit_score"]]
y = df["approved"]

# Relying on default max_iter=100 with unscaled data
model = LogisticRegression()
model.fit(X, y)
```

#### Diagnostic Tasks
1. Explain the geometric reason why unscaled features prevent L-BFGS from converging within 100 iterations.
2. Demonstrate the proper solution combining `StandardScaler` and iteration budget.

#### Root Cause Analysis
Features with vastly disparate scales create highly elongated, elliptical loss contours. The L-BFGS quasi-Newton solver takes small, zig-zagging steps along steep valley walls. Within the default budget of 100 iterations, the gradient norm does not drop below tolerance (`tol=1e-4`), causing the solver to terminate prematurely at a sub-optimal parameter state.

#### Corrected Code & Best Practice
```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=1000, random_state=42))
])
pipeline.fit(X, y)
```

---

### Bug 04: Preprocessing Data Leakage in Feature Scaling

#### Reported Symptom
An ML engineer builds a loan default model and obtains 94% test accuracy. However, in production on newly arriving customers, the model's accuracy drops to 78%. An audit reveals data leakage during scaling.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("loan_applications.csv")
X = df[["age", "income_k", "credit_score", "loan_amount_k"]]
y = df["approved"]

# LEAKAGE: Fitting scaler on entire dataset before split
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression()
model.fit(X_train, y_train)
```

#### Diagnostic Tasks
1. Identify the exact line where data leakage occurs.
2. Explain how information from `X_test` leaked into `X_train`.
3. Provide the leak-free implementation.

#### Root Cause Analysis
Calling `scaler.fit_transform(X)` computes the global mean μ and standard deviation σ across all rows. Test set information is used to compute the scaling parameters that transform the training set. When evaluating in cross-validation or testing, the model benefits from an unrealistic preview of future data distributions.

#### Corrected Code & Best Practice
```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
# Fit strictly on X_train only!
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train_scaled, y_train)
```

---

### Bug 05: Calling `predict_proba()` on `LinearRegression`

#### Reported Symptom
A developer attempts to extract approval probabilities from a baseline linear model and receives:
```rust
AttributeError: 'LinearRegression' object has no attribute 'predict_proba'
```

#### Buggy Code
```python
from sklearn.linear_model import LinearRegression

lr = LinearRegression()
lr.fit(X_train, y_train)

# Attempting to get probability output from LinearRegression
probabilities = lr.predict_proba(X_test)
```

#### Diagnostic Tasks
1. Explain why `LinearRegression` does not have a `predict_proba` method.
2. Provide the correct classifier initialization.

#### Root Cause Analysis
`LinearRegression` is a regressor, not a classifier. Its outputs are unbounded continuous values y ∈ (-∞, +∞). It does not possess a sigmoid link function or probabilistic framework, and thus exposes no `predict_proba` method.

#### Corrected Code & Best Practice
```python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()
model.fit(X_train, y_train)
probabilities = model.predict_proba(X_test)
```

---

### Bug 06: Python Case-Sensitivity Crash (`lr` vs `LR`)

#### Reported Symptom
During live classroom coding in Session 19, an engineer initializes `LR = LogisticRegression()`, but later calls `lr.predict(X_test)`, triggering:
```rust
NameError: name 'lr' is not defined
```

#### Buggy Code
```python
from sklearn.linear_model import LogisticRegression

LR = LogisticRegression()
LR.fit(X_train, y_train)

# Calling lowercase variable name
predictions = lr.predict(X_test)
```

#### Diagnostic Tasks
1. Identify the casing bug cited explicitly in Session 19 Notes.
2. Provide standard naming convention best practices.

#### Root Cause Analysis
Python identifiers are strictly case-sensitive. `LR` and `lr` are distinct symbols in the namespace. The variable `lr` was never initialized.

#### Corrected Code & Best Practice
```python
# Follow PEP 8: lowercase_with_underscores for variable names
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)
predictions = model.predict(X_test)
```

---

### Bug 07: Applying Custom Thresholding to Discrete `.predict()` Labels

#### Reported Symptom
An underwriting team wants to lower their threshold to 0.3 to catch more high-risk applicants. However, changing their threshold variable between 0.1 and0.9 produces zero change in predictions.

#### Buggy Code
```python
# Getting predictions
preds = model.predict(X_test)

# Attempting to apply threshold to discrete labels
custom_threshold = 0.3
final_decision = (preds >= custom_threshold).astype(int)
```

#### Diagnostic Tasks
1. Explain why `final_decision` is completely unaffected by `custom_threshold`.
2. Provide the correct implementation extracting probabilities from `predict_proba()`.

#### Root Cause Analysis
`model.predict()` has already collapsed probabilities into binary integers `0` and `1` using the default 0.5 threshold. For any threshold ≤ 1.0, `1 >= threshold` is `True` (1) and `0 >= threshold` (for τ > 0) is `False` (0). The continuous probability information was destroyed before thresholding was attempted.

#### Corrected Code & Best Practice
```python
# Correct: Apply threshold directly to continuous class 1 probabilities
probs = model.predict_proba(X_test)[:, 1]
final_decision = (probs >= 0.3).astype(int)
```

---

### Bug 08: Target Column Leakage in Feature Matrix

#### Reported Symptom
A loan approval model achieves 100% accuracy, 1.0 precision, and 1.0 recall across all validation folds. However, feature importance inspection reveals that one feature has an astronomical weight of +48.2.

#### Buggy Code
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("loan_applications.csv")

# Accidentally keeping target in X
X = df[["age", "income_k", "credit_score", "loan_amount_k", "approved"]]
y = df["approved"]

model = LogisticRegression()
model.fit(X, y)
```

#### Diagnostic Tasks
1. Identify the leakage column in `X`.
2. Explain how this ruins model utility in production.

#### Root Cause Analysis
The target column `approved` was left inside feature matrix `X`. The model simply learns that z ≈ 48.2 · approved, ignoring all genuine features. In production, unseen applicants will not have an `approved` value available at inference time, rendering the model useless.

#### Corrected Code & Best Practice
```python
# Strictly drop the target column from X
X = df.drop(columns=["applicant_id", "approved"])
y = df["approved"]
```

---

### Bug 09: Reversing the Regularization Parameter `C` to Fix Overfitting

#### Reported Symptom
A model exhibits severe overfitting: 99% training accuracy and 65% validation accuracy. The engineer attempts to strengthen regularization by increasing `C = 1000.0`. Overfitting worsens and validation accuracy drops to 61%.

#### Buggy Code
```python
# Engineer attempts to apply "heavy" regularization
model = LogisticRegression(C=1000.0)
model.fit(X_train, y_train)
```

#### Diagnostic Tasks
1. Explain the mathematical definition of parameter `C` in `LogisticRegression`.
2. Contrast `C` with `alpha` in Ridge/Lasso.
3. Provide the corrected regularization parameter.

#### Root Cause Analysis
In scikit-learn, `C` is the **inverse** of regularization strength (C = 1 / λ). Increasing C from 1.0 to $1000.0 removes regularization, allowing weights to grow unchecked and exacerbating overfitting. To strengthen regularization, C must be **decreased**.

#### Corrected Code & Best Practice
```python
# To increase regularization, DECREASE C (e.g., C=0.1 or C=0.01)
model = LogisticRegression(C=0.1, random_state=42)
model.fit(X_train, y_train)
```

---

### Bug 10: Passing a 1D Series to `predict_proba()`

#### Reported Symptom
An engineer attempts to score a single new loan applicant from a Pandas DataFrame row:
```rust
ValueError: Expected 2D array, got 1D array instead:
array=[35.  48. 650. 200.].
Reshape your data either using array.reshape(-1, 1) if your data has a single feature 
or array.reshape(1, -1) if it contains a single sample.
```

#### Buggy Code
```python
# Slicing a single customer as a 1D Series
single_applicant = X_test.iloc[0]

# Throws ValueError: Expected 2D array, got 1D array instead
prob = model.predict_proba(single_applicant)
```

#### Diagnostic Tasks
1. Explain why scikit-learn estimators reject 1D arrays for prediction.
2. Provide the two standard ways to pass a single sample as a 2D matrix.

#### Root Cause Analysis
Scikit-learn expects input matrices to have shape `(n_samples, n_features)`. A Pandas Series (`X_test.iloc[0]`) is 1D with shape `(n_features,)`. The estimator cannot distinguish whether the 1D array represents 1 sample with 4 features or 4 samples with 1 feature.

#### Corrected Code & Best Practice
```python
# Solution A: Use double brackets to preserve 2D DataFrame slice (shape 1, 4)
prob = model.predict_proba(X_test.iloc[[0]])

# Solution B: Convert to a 1-row DataFrame or 2D list
sample_2d = pd.DataFrame([single_applicant])
prob = model.predict_proba(sample_2d)
```
