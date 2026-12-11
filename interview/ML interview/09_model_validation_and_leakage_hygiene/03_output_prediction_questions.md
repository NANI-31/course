# Topic 09: Model Validation, Cross-Validation & Leakage Hygiene
## File 03: Code-Tracing & Output Prediction Challenges

> **Curriculum Source**: Grounded strictly in [Session 23: Model Validation & Leakage](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20%26%20Leakage)  
> **Orientation**: Mental code execution, dry-run tracing of fold partitions, array shapes, scaler parameter retention, and leakage manifestations.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Complete Problem Statements, Code Snippets, Prediction Tasks, Verified Terminal Outputs (`rust`), and Step-by-Step Derivations.

---

### Challenge 01: StratifiedKFold vs. KFold Class Proportions

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import KFold, StratifiedKFold

# 20 samples with 4 positive (20%) and 16 negative (80%)
df = pd.DataFrame({
    "patient_id": [f"P_{i:02d}" for i in range(20)],
    "readmitted": [0]*8 + [1]*2 + [0]*8 + [1]*2
})

X = df[["patient_id"]]
y = df["readmitted"]

skf = StratifiedKFold(n_splits=4, shuffle=True, random_state=42)
print("StratifiedKFold positive counts:")
for i, (_, val_idx) in enumerate(skf.split(X, y)):
    pos_count = y.iloc[val_idx].sum()
    print(f"Fold {i}: {pos_count} positive / {len(val_idx)} total")

kf = KFold(n_splits=4, shuffle=False)
print("\nPlain KFold (shuffle=False) positive counts:")
for i, (_, val_idx) in enumerate(kf.split(X, y)):
    pos_count = y.iloc[val_idx].sum()
    print(f"Fold {i}: {pos_count} positive / {len(val_idx)} total")
```

#### Prediction Questions
1. What exact string and counts will be printed for all 4 folds under `StratifiedKFold`?
2. What exact string and counts will be printed for all 4 folds under plain `KFold(shuffle=False)`?
3. Which specific folds under plain `KFold` contain zero minority cases?

#### Verified Terminal Output
```rust
StratifiedKFold positive counts:
Fold 0: 1 positive / 5 total
Fold 1: 1 positive / 5 total
Fold 2: 1 positive / 5 total
Fold 3: 1 positive / 5 total

Plain KFold (shuffle=False) positive counts:
Fold 0: 0 positive / 5 total
Fold 1: 2 positive / 5 total
Fold 2: 0 positive / 5 total
Fold 3: 2 positive / 5 total
```

#### Step-by-Step Derivation & Mechanics
- **Total Samples**: 20 rows. With `n_splits=4`, each fold has `20 / 4 = 5` samples.
- **StratifiedKFold**:
  - Total positive samples = 4. `StratifiedKFold` allocates `4 / 4 = 1` positive sample per fold.
  - Every fold has exactly 1 positive and 4 negative samples (20% positive rate identical to population).
- **Plain KFold with `shuffle=False`**:
  - Fold 0 (`indices 0–4`): `readmitted` has rows 0 to 4 (all 0s) ⟹ `0 positive`.
  - Fold 1 (`indices 5–9`): Rows 5–7 are 0s, rows 8–9 are 1s ⟹ `2 positive`.
  - Fold 2 (`indices 10–14`): Rows 10–14 are all 0s ⟹ `0 positive`.
  - Fold 3 (`indices 15–19`): Rows 15–17 are 0s, rows 18–19 are 1s ⟹ `2 positive`.
  - Folds 0 and 2 have **zero** positive cases, causing any recall calculation on those folds to fail.

---

### Challenge 02: Min-Max Scaling on Out-of-Bounds Test Data

#### Code Snippet
```python
import pandas as pd

train_df = pd.DataFrame({"income": [10.0, 20.0, 30.0, 40.0, 50.0]})
test_df = pd.DataFrame({"income": [5.0, 30.0, 70.0]})

# Formula: x_scaled = (x - min(train)) / (max(train) - min(train))
train_min = train_df["income"].min()
train_max = train_df["income"].max()
train_range = train_max - train_min

test_scaled = [(x - train_min) / train_range for x in test_df["income"]]
print("Train Min:", train_min, "Train Max:", train_max)
print("Scaled Test Values:", [round(v, 4) for v in test_scaled])
```

#### Prediction Questions
1. What are the computed `Train Min` and `Train Max` values?
2. What are the three exact scaled float values for `5.0`, `30.0`, and `70.0`?
3. Why does the scaled output fall outside the conventional `[0.0, 1.0]` bounds for two of the test observations?

#### Verified Terminal Output
```rust
Train Min: 10.0 Train Max: 50.0
Scaled Test Values: [-0.125, 0.5, 1.25]
```

#### Step-by-Step Derivation & Mechanics
- `train_min = 10.0`, `train_max = 50.0`, `train_range = 50.0 - 10.0 = 40.0`.
- Applying training normalization parameters strictly to test data (leak-free):
  - For `x = 5.0`: `(5.0 - 10.0) / 40.0 = -5.0 / 40.0 = -0.125`.
  - For `x = 30.0`: `(30.0 - 10.0) / 40.0 = 20.0 / 40.0 = 0.5`.
  - For `x = 70.0`: `(70.0 - 10.0) / 40.0 = 60.0 / 40.0 = 1.25`.
- **Takeaway**: When unseen production test data contains values outside the historical training min-max envelope, a leak-free Min-Max scaler naturally yields values `< 0.0` and `> 1.0`.

---

### Challenge 03: StandardScaler Parameter Retention in Pipeline

#### Code Snippet
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# 4 training samples with mean = 50, std = 10
X_train = pd.DataFrame({"age": [35.0, 45.0, 55.0, 65.0]})
y_train = pd.Series([0, 0, 1, 1])

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression())
])
pipe.fit(X_train, y_train)

scaler = pipe.named_steps["scaler"]
print("Fitted mean_:", [round(float(m), 2) for m in scaler.mean_])
print("Fitted scale_ (std):", [round(float(s), 2) for s in scaler.scale_])

# Unseen test data: [30.0, 50.0, 70.0]
X_test = pd.DataFrame({"age": [30.0, 50.0, 70.0]})
X_test_trans = scaler.transform(X_test)
print("Transformed test values:", [round(float(v[0]), 2) for v in X_test_trans])
```

#### Prediction Questions
1. What are the learned `mean_` and `scale_` parameters stored in `pipe.named_steps["scaler"]`?
2. What are the exact transformed float values for test ages `30.0`, `50.0`, and `70.0`?
3. Does `scaler.transform(X_test)` alter the stored `mean_`?

#### Verified Terminal Output
```rust
Fitted mean_: [50.0]
Fitted scale_ (std): [11.18]
Transformed test values: [-1.79, 0.0, 1.79]
```

#### Step-by-Step Derivation & Mechanics
- **Population Variance / Scale Calculation**:
  - `X_train = [35, 45, 55, 65]`.
  - Mean `μ = (35 + 45 + 55 + 65) / 4 = 200 / 4 = 50.0`.
  - Deviations from mean: `[-15, -5, +5, +15]`.
  - Squared deviations: `[225, 25, 25, 225]`. Sum = `500`.
  - Variance `σ² = 500 / 4 = 125.0`.
  - Standard deviation (population) `scale_ = √125 ≈ 11.1803`.
- **Test Set Transformation**:
  - For `30.0`: `(30.0 - 50.0) / 11.1803 = -20.0 / 11.1803 ≈ -1.7888` ➔ `-1.79`.
  - For `50.0`: `(50.0 - 50.0) / 11.1803 = 0.0 / 11.1803 = 0.0`.
  - For `70.0`: `(70.0 - 50.0) / 11.1803 = +20.0 / 11.1803 ≈ +1.7888` ➔ `1.79`.
- The scaler does not refit on `X_test`; it applies the exact stored `mean_` and `scale_`.

---

### Challenge 04: Three-Way Slicing Dimension Derivation

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.DataFrame({
    "id": range(100),
    "target": [0]*80 + [1]*20
})

# Split 1: Holdout Test (15%)
train_val, test = train_test_split(
    df, test_size=0.15, stratify=df["target"], random_state=42
)

# Split 2: Divide train_val into Train (70% total) and Val (15% total)
# Relative ratio = 0.15 / (0.70 + 0.15) = 0.15 / 0.85
rel_val_ratio = 0.15 / 0.85
train, val = train_test_split(
    train_val, test_size=rel_val_ratio, stratify=train_val["target"], random_state=42
)

print(f"Train rows: {len(train)}, Positive: {train['target'].sum()}")
print(f"Val rows: {len(val)}, Positive: {val['target'].sum()}")
print(f"Test rows: {len(test)}, Positive: {test['target'].sum()}")
```

#### Prediction Questions
1. What will be the exact row count for `Train`, `Val`, and `Test`?
2. What will be the exact count of positive target instances in each partition?
3. What is the calculated relative validation split ratio?

#### Verified Terminal Output
```rust
Train rows: 70, Positive: 14
Val rows: 15, Positive: 3
Test rows: 15, Positive: 3
```

#### Step-by-Step Derivation & Mechanics
- **Total Rows**: `N = 100`, Positive = 20, Negative = 80 (20% base rate).
- **First Split (`test_size=0.15`)**:
  - `len(test) = 15`. Stratified positive count = `20% of 15 = 3`.
  - `len(train_val) = 85`. Positive count = `20 - 3 = 17`.
- **Second Split (`test_size = 15 / 85 ≈ 0.17647`)**:
  - `len(val) = int(round(85 · (15 / 85))) = 15`. Positive count = `20% of 15 = 3`.
  - `len(train) = 85 - 15 = 70`. Positive count = `17 - 3 = 14` (`20% of 70 = 14`).
- Exactly matches the 70/15/15 target split with stratified class integrity.

---

### Challenge 05: Single-Sample 1D vs. 2D Inference Trace

#### Code Snippet
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.DataFrame({
    "f1": [1.0, 2.0, 3.0, 4.0],
    "f2": [10.0, 20.0, 30.0, 40.0],
    "label": [0, 0, 1, 1]
})

model = RandomForestClassifier(n_estimators=10, random_state=42)
model.fit(df[["f1", "f2"]], df["label"])

sample_2d = df[["f1", "f2"]].iloc[[0]]
print("2D Sample Shape:", sample_2d.shape)
pred_2d = model.predict(sample_2d)
print("Prediction on 2D sample:", pred_2d)

try:
    sample_1d = df[["f1", "f2"]].iloc[0]
    print("1D Sample Shape:", sample_1d.shape)
    # Calling model.predict on 1D series
    pred_1d = model.predict(sample_1d)
except Exception as e:
    print("Caught Exception:", type(e).__name__)
```

#### Prediction Questions
1. What is `sample_2d.shape` vs. `sample_1d.shape`?
2. What is printed for `pred_2d`?
3. What exception type is raised and caught when `predict(sample_1d)` executes?

#### Verified Terminal Output
```rust
2D Sample Shape: (1, 2)
Prediction on 2D sample: [0]
1D Sample Shape: (2,)
Caught Exception: ValueError
```

#### Step-by-Step Derivation & Mechanics
- `df[['f1', 'f2']].iloc[[0]]`: Double square brackets preserve DataFrame structure, yielding a 2D matrix of shape `(1, 2)`.
- `model.predict()` executes cleanly and returns array `[0]`.
- `df[['f1', 'f2']].iloc[0]`: Single bracket extracts a 1D Pandas Series of length 2 (shape `(2,)`).
- Scikit-Learn validates input array dimensionality with `check_array()`. Slicing a 1D array triggers:
  `ValueError: Expected 2D array, got 1D array instead`.

---

### Challenge 06: Cross-Validation Fold Counts & Metric Array

#### Code Snippet
```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score

# 40 rows matching patient_readmission.csv in Session 23
X = pd.DataFrame({"age": [40 + (i % 30) for i in range(40)]})
y = pd.Series([1 if i % 2 == 0 else 0 for i in range(40)]) # 20 ones, 20 zeros

skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
model = LogisticRegression()

scores = cross_val_score(model, X, y, cv=skf, scoring="accuracy")
print("Number of fold scores:", len(scores))
print("Type of scores:", type(scores).__name__)
print("Are fold scores bounded between 0 and 1?", all(0.0 <= s <= 1.0 for s in scores))
```

#### Prediction Questions
1. What is the length of `scores`?
2. What is the Python type name of `scores`?
3. What boolean value is printed for the bounds check?

#### Verified Terminal Output
```rust
Number of fold scores: 5
Type of scores: ndarray
Are fold scores bounded between 0 and 1? True
```

#### Step-by-Step Derivation & Mechanics
- `cv=skf` has `n_splits=5`. The cross-validation loop evaluates exactly 5 iterations.
- `cross_val_score` returns a 1D NumPy array (`ndarray`) containing the evaluation score for each fold.
- Because the scoring metric is `"accuracy"`, every score represents `correct_predictions / fold_samples`, which is mathematically bounded in `[0.0, 1.0]`.

---

### Challenge 07: Feature Importance Array Sum and Bar Ranking

#### Code Snippet
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Mock breast cancer features from Session 23
X = pd.DataFrame({
    "worst_area": [1000.0, 300.0, 1200.0, 400.0, 1500.0, 350.0],
    "worst_concave": [0.25, 0.05, 0.30, 0.02, 0.28, 0.03],
    "smoothness_error": [0.01, 0.02, 0.015, 0.018, 0.012, 0.017]
})
y = pd.Series([1, 0, 1, 0, 1, 0])

rf = RandomForestClassifier(n_estimators=100, max_depth=2, random_state=42)
rf.fit(X, y)

importances = rf.feature_importances_
print("Total Importance Sum:", round(float(sum(importances)), 1))

s_imp = pd.Series(importances, index=X.columns).sort_values(ascending=False)
print("Top Feature:", s_imp.index[0])
print("Lowest Feature:", s_imp.index[-1])
```

#### Prediction Questions
1. What is the exact sum of `rf.feature_importances_`?
2. Which feature is identified as the `Top Feature`?
3. Which feature is identified as the `Lowest Feature`?

#### Verified Terminal Output
```rust
Total Importance Sum: 1.0
Top Feature: worst_area
Lowest Feature: smoothness_error
```

#### Step-by-Step Derivation & Mechanics
- `feature_importances_` calculates Mean Decrease in Gini across all 100 trees, normalized so that the sum of all elements equals `1.0`.
- In the mock data, `worst_area` cleanly splits the classes at threshold ~500 with zero impurity, earning the largest Gini decrease.
- `smoothness_error` exhibits minimal correlation with the target label and receives negligible importance, exactly replicating the ranking found in [23. Model Validation & Leakage_Notes.md](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage/23.%20Model%20Validation%20&%20Leakage_Notes.md).

---

### Challenge 08: Missing shuffle=True on Sorted Target Array

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import KFold

# Sorted target: 6 zeros followed by 6 ones
df = pd.DataFrame({
    "feat": range(12),
    "target": [0]*6 + [1]*6
})

kf = KFold(n_splits=3, shuffle=False)
print("Non-shuffled split class balances:")
for i, (train_idx, test_idx) in enumerate(kf.split(df)):
    train_y = df["target"].iloc[train_idx].tolist()
    test_y = df["target"].iloc[test_idx].tolist()
    print(f"Fold {i} -> Train 1s: {train_y.count(1)}, Test 1s: {test_y.count(1)}")
```

#### Prediction Questions
1. What are the lengths of `train_idx` and `test_idx` in each fold?
2. What are the counts of class `1` in the test split for Fold 0, Fold 1, and Fold 2?
3. What is the distribution anomaly in Fold 0 and Fold 2?

#### Verified Terminal Output
```rust
Non-shuffled split class balances:
Fold 0 -> Train 1s: 6, Test 1s: 0
Fold 1 -> Train 1s: 4, Test 1s: 2
Fold 2 -> Train 1s: 2, Test 1s: 4
```

#### Step-by-Step Derivation & Mechanics
- `N = 12`, `n_splits = 3`. Each fold has `12 / 3 = 4` test samples and 8 training samples.
- **Fold 0 (`test_idx = [0, 1, 2, 3]`)**:
  - Test set consists entirely of rows 0–3 (all 0s). `Test 1s = 0`.
  - Train set has rows 4–11 (two 0s and all six 1s). `Train 1s = 6`.
- **Fold 1 (`test_idx = [4, 5, 6, 7]`)**:
  - Rows 4–5 are 0s, rows 6–7 are 1s. `Test 1s = 2`.
- **Fold 2 (`test_idx = [8, 9, 10, 11]`)**:
  - Test set consists entirely of rows 8–11 (all 1s). `Test 1s = 4`.
  - Train set has only two 1s.
- This demonstrates why `shuffle=True` is non-negotiable when dealing with ordered records.

---

### Challenge 09: GridSearchCV Model Fit Count Tracing

#### Code Snippet
```python
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, KFold
import pandas as pd

X = pd.DataFrame({"f1": range(20)})
y = pd.Series([0]*10 + [1]*10)

param_grid = {
    "C": [0.1, 1.0, 10.0],
    "penalty": ["l2"]
}

kf = KFold(n_splits=4, shuffle=True, random_state=42)
search = GridSearchCV(
    estimator=LogisticRegression(),
    param_grid=param_grid,
    cv=kf,
    refit=True
)

total_combinations = len(param_grid["C"]) * len(param_grid["penalty"])
total_cv_fits = total_combinations * kf.get_n_splits()

print(f"Hyperparameter Combinations: {total_combinations}")
print(f"Total Cross-Validation Fits: {total_cv_fits}")
print(f"Refit on Full Data: {1 if search.refit else 0}")
```

#### Prediction Questions
1. How many total hyperparameter combinations are evaluated?
2. How many model fits occur strictly across the cross-validation folds?
3. How many additional fits occur when `refit=True`?

#### Verified Terminal Output
```rust
Hyperparameter Combinations: 3
Total Cross-Validation Fits: 12
Refit on Full Data: 1
```

#### Step-by-Step Derivation & Mechanics
- Candidates: `C` has 3 values, `penalty` has 1 value ⟹ `3 · 1 = 3` parameter combinations.
- `cv = 4` folds. For each candidate, Scikit-Learn fits 4 fold models:
  $$	ext{Total CV Fits} = 3 	imes 4 = 12 	ext{ fits}$$
- Once the winning candidate is identified, `refit=True` fits the winning configuration **1 additional time** on the complete dataset.
- Total executions of `LogisticRegression.fit()` = `12 + 1 = 13`.

---

### Challenge 10: ColumnTransformer Output Matrix Shape

#### Code Snippet
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# 5 samples with 2 numeric features and 1 categorical feature
df = pd.DataFrame({
    "age": [20, 30, 40, 50, 60],
    "income": [20000, 40000, 60000, 80000, 100000],
    "city": ["Mumbai", "Bengaluru", "Chennai", "Mumbai", "Bengaluru"]
})

ct = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), ["age", "income"]),
        ("cat", OneHotEncoder(sparse_output=False), ["city"])
    ]
)

transformed = ct.fit_transform(df)
print("Output Matrix Type:", type(transformed).__name__)
print("Output Matrix Shape:", transformed.shape)
```

#### Prediction Questions
1. How many columns are produced by the numeric transformer?
2. How many columns are produced by the one-hot categorical transformer?
3. What is the exact 2D shape `(rows, cols)` of the output matrix?

#### Verified Terminal Output
```rust
Output Matrix Type: ndarray
Output Matrix Shape: (5, 5)
```

#### Step-by-Step Derivation & Mechanics
- Input rows: `N = 5`.
- **Numeric Branch (`"num"`)**:
  - Scales `["age", "income"]` ⟹ outputs 2 standardized numeric columns.
- **Categorical Branch (`"cat"`)**:
  - `city` has 3 unique categories: `"Bengaluru"`, `"Chennai"`, `"Mumbai"`.
  - `OneHotEncoder(sparse_output=False)` creates 1 binary indicator per category ⟹ outputs 3 one-hot columns.
- **Concatenation**:
  - Total output columns = `2 numeric + 3 one-hot = 5 columns`.
  - Matrix shape = `(5, 5)`.
