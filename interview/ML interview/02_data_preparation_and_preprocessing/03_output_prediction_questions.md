# Topic 02: Data Preparation & Preprocessing
## File 03: Code Tracing & Output Prediction Challenges

> **Curriculum Source**: Grounded strictly in [Session 16: Data Preparation for ML](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML)  
> **Orientation**: Mental code tracing, array dimension analysis, index tracking, output shape derivations (N, D), and step-by-step transformation arithmetic without executing code.  
> **Phase**: Complete Code Tracing Snippets, Prediction Questions, Verified Outputs, and Step-by-Step Mathematical Mechanics.

---

### Challenge 01: Customer Table Shape Expansion Unpacking

#### Code Snippet
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

# Session 16 customer dataset representation (10 rows)
data = {
    "Age": [24, 31, 28, 45, None, 36, 29, 41, 33, 27],
    "Income": [35000, 52000, None, 90000, 61000, 58000, 47000, None, 68000, 42000],
    "City": ["Pune", "Delhi", "Mumbai", "Pune", None, "Delhi", "Mumbai", "Pune", "Delhi", "Mumbai"],
    "Plan_Type": ["Basic", "Premium", "Basic", "Premium", "Basic", None, "Premium", "Basic", "Premium", "Basic"],
    "Purchased": [0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
}
df = pd.DataFrame(data)

X = df.drop(columns="Purchased")
y = df["Purchased"]

num_pipe = Pipeline([("imputer", SimpleImputer(strategy="median"))])
cat_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(sparse_output=False))
])

preprocessor = ColumnTransformer(transformers=[
    ("num", num_pipe, ["Age", "Income"]),
    ("cat", cat_pipe, ["City", "Plan_Type"])
])

X_prepared = preprocessor.fit_transform(X)
print("X_prepared shape:", X_prepared.shape)
```

#### Prediction Questions
1. What is the exact output shape `(rows, cols)` printed by `print(X_prepared.shape)`?
2. How many columns are contributed by the numerical pipeline, and how many by the categorical pipeline?
3. List the exact number of unique categories learned for `City` and `Plan_Type`.

#### Verified Output
```rust
X_prepared shape: (10, 7)
```

#### Step-by-Step Mechanics
1. **Row Dimension (N)**:
   The input DataFrame `X` contains 10 rows. Standard feature transformers (`SimpleImputer`, `OneHotEncoder`) preserve row counts: `N = 10`.
2. **Numerical Column Count**:
   `["Age", "Income"]` contains 2 continuous features. `SimpleImputer` replaces `NaN`s in-place without changing dimensionality: `N_num = 2`.
3. **Categorical Column Count**:
   - `City` has observed categories `{"Pune", "Delhi", "Mumbai"}`. The single missing value is filled with the mode (`"Pune"`). Total distinct categories = 3 (`City_Delhi`, `City_Mumbai`, `City_Pune`).
   - `Plan_Type` has observed categories `{"Basic", "Premium"}`. Missing value is filled with mode (`"Basic"`). Total distinct categories = 2 (`Plan_Type_Basic`, `Plan_Type_Premium`).
   - `OneHotEncoder` produces `3 + 2 = 5` binary columns.
4. **Total Output Width (D)**:
   `D = N_num + ∑ K_c = 2 + 3 + 2 = 7 columns`.
   Resulting shape is `(10, 7)`.

---

### Challenge 02: Output Shape under `remainder='passthrough'` vs `remainder='drop'`

#### Code Snippet
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler

df = pd.DataFrame({
    "x1": [1.0, 2.0, 3.0, 4.0],
    "x2": [10.0, 20.0, 30.0, 40.0],
    "x3": [100.0, 200.0, 300.0, 400.0],
    "x4": [1000.0, 2000.0, 3000.0, 4000.0],
    "x5": [5.0, 6.0, 7.0, 8.0]
})

ct_drop = ColumnTransformer(
    transformers=[("scaler", StandardScaler(), ["x1", "x2"])],
    remainder="drop"
)

ct_pass = ColumnTransformer(
    transformers=[("scaler", StandardScaler(), ["x1", "x2"])],
    remainder="passthrough"
)

res_drop = ct_drop.fit_transform(df)
res_pass = ct_pass.fit_transform(df)

print("Drop Shape:", res_drop.shape)
print("Pass Shape:", res_pass.shape)
```

#### Prediction Questions
1. What is the output shape of `res_drop`?
2. What is the output shape of `res_pass`?
3. Which specific column names from `df` are present in `res_drop`, and which in `res_pass`?

#### Verified Output
```rust
Drop Shape: (4, 2)
Pass Shape: (4, 5)
```

#### Step-by-Step Mechanics
1. **`res_drop` Analysis**:
   `transformers` specifies `["x1", "x2"]` (2 columns). Under default `remainder="drop"`, features `x3`, `x4`, and `x5` are discarded. Shape is `(4, 2)`.
2. **`res_pass` Analysis**:
   `["x1", "x2"]` are scaled (2 columns). Unmentioned features `["x3", "x4", "x5"]` (3 columns) are appended without modification to the right of the array. Total columns = `2 + 3 = 5`. Shape is `(4, 5)`.

---

### Challenge 03: Feature Name String Tracking with `get_feature_names_out()`

#### Code Snippet
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

df = pd.DataFrame({
    "Age": [22, 35, 45],
    "City": ["Delhi", "Mumbai", "Pune"]
})

preprocessor = ColumnTransformer(transformers=[
    ("num", SimpleImputer(strategy="mean"), ["Age"]),
    ("cat", OneHotEncoder(sparse_output=False), ["City"])
])
preprocessor.fit(df)

names = preprocessor.get_feature_names_out().tolist()
for n in names:
    print(n)
```

#### Prediction Questions
1. What exact string prefix is prepended to the numerical feature?
2. In what alphabetical order are the one-hot encoded city names output?
3. Predict the exact 4 lines printed to the console.

#### Verified Output
```rust
num__Age
cat__City_Delhi
cat__City_Mumbai
cat__City_Pune
```

#### Step-by-Step Mechanics
1. Scikit-Learn prefixes each output feature with `<transformer_name>__<original_column>`.
2. The numerical transformer is named `"num"`, so `"Age"` maps to `"num__Age"`.
3. The categorical transformer is named `"cat"`. `OneHotEncoder` sorts observed categories alphabetically by default: `Delhi`, `Mumbai`, `Pune`.
4. Output columns are `"cat__City_Delhi"`, `"cat__City_Mumbai"`, `"cat__City_Pune"`.

---

### Challenge 04: Manual Median Imputation on Odd vs. Even Sample Slices

#### Code Snippet
```python
import pandas as pd
import numpy as np
from sklearn.impute import SimpleImputer

# Even sample slice (4 values)
even_series = pd.DataFrame({"val": [10.0, 50.0, 20.0, 40.0, np.nan]})
# Odd sample slice (5 values)
odd_series = pd.DataFrame({"val": [10.0, 50.0, 20.0, 40.0, 30.0, np.nan]})

imp = SimpleImputer(strategy="median")

imp.fit(even_series)
print("Even Learned Median:", imp.statistics_[0])

imp.fit(odd_series)
print("Odd Learned Median:", imp.statistics_[0])
```

#### Prediction Questions
1. What median value is learned for the even series?
2. What median value is learned for the odd series?

#### Verified Output
```rust
Even Learned Median: 30.0
Odd Learned Median: 30.0
```

#### Step-by-Step Mechanics
1. **Even Series**: Observed non-null values are `[10.0, 50.0, 20.0, 40.0]`.
   - Sorted: `[10.0, 20.0, 40.0, 50.0]`.
   - $n = 4$ (even). Middle two values: index 2 (`20.0`) and index 3 (`40.0`).
   - $	ext{Median} = (20.0 + 40.0) / 2 = 30.0$.
2. **Odd Series**: Observed non-null values are `[10.0, 50.0, 20.0, 40.0, 30.0]`.
   - Sorted: `[10.0, 20.0, 30.0, 40.0, 50.0]`.
   - $n = 5$ (odd). Middle value at index 3: `30.0`.
   - $	ext{Median} = 30.0$.

---

### Challenge 05: Output Shape of `OneHotEncoder` with `drop='first'`

#### Code Snippet
```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

df = pd.DataFrame({
    "City": ["Delhi", "Mumbai", "Pune", "Delhi"],
    "Tier": ["Basic", "Standard", "Premium", "Basic"]
})

ohe_all = OneHotEncoder(sparse_output=False)
ohe_drop = OneHotEncoder(drop="first", sparse_output=False)

res_all = ohe_all.fit_transform(df)
res_drop = ohe_drop.fit_transform(df)

print("All Categories Shape:", res_all.shape)
print("Drop First Shape:", res_drop.shape)
print("Dropped Categories:", [cats[0] for cats in ohe_drop.categories_])
```

#### Prediction Questions
1. How many total columns are generated by `ohe_all`?
2. How many total columns are generated by `ohe_drop`?
3. Which specific category is dropped for `City` and for `Tier`?

#### Verified Output
```rust
All Categories Shape: (4, 6)
Drop First Shape: (4, 4)
Dropped Categories: ['Delhi', 'Basic']
```

#### Step-by-Step Mechanics
1. `City` has 3 unique categories (`Delhi`, `Mumbai`, `Pune`).
2. `Tier` has 3 unique categories (`Basic`, `Premium`, `Standard` - sorted alphabetically).
3. `res_all` keeps all categories: $3 + 3 = 6$ columns. Shape `(4, 6)`.
4. `res_drop` drops the first alphabetical category for each feature ($K - 1$):
   - `City` drops `'Delhi'`, retaining `'Mumbai'` and `'Pune'` (2 columns).
   - `Tier` drops `'Basic'`, retaining `'Premium'` and `'Standard'` (2 columns).
   - Total columns = $2 + 2 = 4$. Shape `(4, 4)`.

---

### Challenge 06: `StandardScaler` Transformed Array Mean and Variance Tracing

#### Code Snippet
```python
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

df = pd.DataFrame({"x": [10.0, 20.0, 30.0, 40.0, 50.0]})

scaler = StandardScaler()
res = scaler.fit_transform(df)

print("Learned Mean:", scaler.mean_[0])
print("Learned Variance:", scaler.var_[0])
print("Transformed Output:", res.flatten().round(3))
```

#### Prediction Questions
1. What is the exact learned mean?
2. What is the exact learned population variance?
3. What is the scaled value corresponding to the center value `30.0`?

#### Verified Output
```rust
Learned Mean: 30.0
Learned Variance: 200.0
Transformed Output: [-1.414 -0.707  0.     0.707  1.414]
```

#### Step-by-Step Mechanics
1. $	ext{Mean } \mu = (10 + 20 + 30 + 40 + 50) / 5 = 150 / 5 = 30.0$.
2. Deviations from mean: $[-20, -10, 0, 10, 20]$.
   Squared deviations: $[400, 100, 0, 100, 400]$.
   $	ext{Population Variance } \sigma^2 = (400 + 100 + 0 + 100 + 400) / 5 = 1000 / 5 = 200.0$.
   $	ext{Standard Deviation } \sigma = \sqrt{200} pprox 14.142$.
3. For $x = 30.0$: $z = (30.0 - 30.0) / 14.142 = 0.0$.
   For $x = 10.0$: $z = (10.0 - 30.0) / 14.142 = -20 / 14.142 pprox -1.414$.
   For $x = 50.0$: $z = (50.0 - 30.0) / 14.142 = +20 / 14.142 pprox +1.414$.

---

### Challenge 07: Unseen Category Encoding with `handle_unknown='ignore'` Array Output Tracing

#### Code Snippet
```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

train_df = pd.DataFrame({"City": ["Delhi", "Mumbai", "Pune"]})
test_df = pd.DataFrame({"City": ["Mumbai", "Chennai", "Pune"]})

ohe = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
ohe.fit(train_df)

test_transformed = ohe.transform(test_df)
print("Test Transformed Matrix:
", test_transformed)
```

#### Prediction Questions
1. What are the column names represented in `test_transformed`?
2. What is the exact binary row vector output for `"Chennai"` (an unseen category)?

#### Verified Output
```rust
Test Transformed Matrix:
 [[0. 1. 0.]
 [0. 0. 0.]
 [0. 0. 1.]]
```

#### Step-by-Step Mechanics
1. Training categories are `["Delhi", "Mumbai", "Pune"]` mapped to columns 0, 1, 2.
2. Row 0 is `"Mumbai"`. It matches column index 1 -> `[0., 1., 0.]`.
3. Row 1 is `"Chennai"`. Since `"Chennai"` was never seen during training, `handle_unknown='ignore'` sets all indicator columns to zero -> `[0., 0., 0.]`.
4. Row 2 is `"Pune"`. It matches column index 2 -> `[0., 0., 1.]`.

---

### Challenge 08: `MinMaxScaler` Range and Bound Tracing

#### Code Snippet
```python
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

df = pd.DataFrame({"val": [10.0, 20.0, 30.0, 40.0, 50.0]})

scaler = MinMaxScaler()
res = scaler.fit_transform(df)

print("Data Min:", scaler.data_min_[0])
print("Data Max:", scaler.data_max_[0])
print("Transformed Array:", res.flatten().round(2))
```

#### Prediction Questions
1. What are the learned `data_min_` and `data_max_` values?
2. What is the exact scaled value for `20.0` and `40.0`?

#### Verified Output
```rust
Data Min: 10.0
Data Max: 50.0
Transformed Array: [0.   0.25 0.5  0.75 1.  ]
```

#### Step-by-Step Mechanics
1. $x_{	ext{min}} = 10.0$, $x_{	ext{max}} = 50.0$, $	ext{Range} = 50.0 - 10.0 = 40.0$.
2. Formula: $x_{	ext{norm}} = (x - 10.0) / 40.0$.
   - For $x = 10.0$: $(10 - 10) / 40 = 0.0$.
   - For $x = 20.0$: $(20 - 10) / 40 = 10 / 40 = 0.25$.
   - For $x = 30.0$: $(30 - 10) / 40 = 20 / 40 = 0.50$.
   - For $x = 40.0$: $(40 - 10) / 40 = 30 / 40 = 0.75$.
   - For $x = 50.0$: $(50 - 10) / 40 = 40 / 40 = 1.00$.

---

### Challenge 09: Train-Test Split Array Dimension Tracing

#### Code Snippet
```python
import pandas as pd
from sklearn.model_selection import train_test_split

# 20 customer rows
df = pd.DataFrame({
    "id": range(1, 21),
    "age": range(21, 41),
    "income": [30000 + i*1000 for i in range(20)],
    "churn": [0]*16 + [1]*4  # 80:20 imbalanced ratio
})

X = df.drop(columns=["id", "churn"])
y = df["churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

print("X_train shape:", X_train.shape)
print("X_test shape:", X_test.shape)
print("y_train positive count:", (y_train == 1).sum())
print("y_test positive count:", (y_test == 1).sum())
```

#### Prediction Questions
1. How many rows are in `X_train` and `X_test` under `test_size=0.25`?
2. How many positive churn cases (`1`) are in `y_train` and in `y_test` under `stratify=y`?

#### Verified Output
```rust
X_train shape: (15, 2)
X_test shape: (5, 2)
y_train positive count: 3
y_test positive count: 1
```

#### Step-by-Step Mechanics
1. Total samples $N = 20$. With `test_size=0.25`:
   - Test rows: $20 	imes 0.25 = 5$ rows.
   - Training rows: $20 - 5 = 15$ rows.
   - Features in $X$: `["age", "income"]` (2 columns). `id` and `churn` were dropped.
2. Target distribution: 16 negatives (`0`), 4 positives (`1`). Positive ratio = $4 / 20 = 20\%$.
3. With `stratify=y`:
   - `y_test` ($5$ rows) gets $5 	imes 0.20 = 1$ positive case and 4 negative cases.
   - `y_train` ($15$ rows) gets $15 	imes 0.20 = 3$ positive cases and 12 negative cases.

---

### Challenge 10: `SMOTE` Resampled Array Shape and Class Balance Tracing

#### Code Snippet
```python
import numpy as np
from collections import Counter
from imblearn.over_sampling import SMOTE

# Initial dataset: 90 majority (class 0) and 10 minority (class 1)
X = np.ones((100, 4))
y = np.array([0]*90 + [1]*10)

print("Original Counts:", Counter(y))

smote = SMOTE(random_state=42)
X_res, y_res = smote.fit_resample(X, y)

print("Resampled Shape:", X_res.shape)
print("Resampled Counts:", Counter(y_res))
```

#### Prediction Questions
1. What are the original counts of classes 0 and 1?
2. What is the total row count of `X_res` after SMOTE?
3. What are the resampled counts of classes 0 and 1?

#### Verified Output
```rust
Original Counts: Counter({0: 90, 1: 10})
Resampled Shape: (180, 4)
Resampled Counts: Counter({0: 90, 1: 90})
```

#### Step-by-Step Mechanics
1. Original dataset has 90 majority samples and 10 minority samples across 4 features.
2. By default, `SMOTE` oversamples the minority class to match the majority class count:
   - Class 0 remains at 90 samples.
   - Class 1 is synthesized up from 10 to 90 samples (generating 80 synthetic feature vectors).
3. Total rows = $90 + 90 = 180$.
4. Column width remains unchanged: $D = 4$. Output shape is `(180, 4)`.
