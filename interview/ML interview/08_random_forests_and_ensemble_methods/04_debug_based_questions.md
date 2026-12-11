# Topic 08: Random Forests & Ensemble Methods
## File 04: Diagnostic & Bug Fixing Challenges

> **Curriculum Source**: Grounded strictly in [Session 22: Random Forests & Ensemble Methods](file:///d:/Data/Github/course/sessions/.md/2/22.%20Random%20Forests%20&%20Ensemble%20Methods)  
> **Orientation**: Diagnostic debugging of silent Random Forest pipeline bugs, data leakage, shape errors, reproducibility failures, and serialization pitfalls.  
> **Strict Technical Policy**: **Zero NumPy** (`numpy` is strictly forbidden in all code snippets). Pure Python standard library, Pandas, Scikit-Learn, and Joblib.  
> **Phase**: Phase 2 (Reported Symptoms, Buggy Scripts, Diagnostic Tasks, Root Cause Analyses, and Corrected Implementations Unified).

---

### Bug 01: The 1D Inference Shape Crash (`ValueError: Expected 2D array`)

#### Reported Symptom
A junior engineer deploys an Iris species classification model. When testing single-flower prediction with four measurements `[5.1, 3.5, 1.4, 0.2]`, the script crashes with `ValueError: Expected 2D array, got 1D array instead`.

#### Buggy Code
```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X, y)

# Production inference call
new_flower = [5.1, 3.5, 1.4, 0.2]
prediction = model.predict(new_flower)
print("Species:", iris.target_names[prediction[0]])
```

#### Diagnostic Tasks
1. Identify the exact line of code causing the `ValueError`.
2. Explain why Scikit-Learn's estimator API rejects 1D input lists and what dimensionality it requires.
3. Provide the corrected code using double brackets `[[...]]` or a 1-row Pandas DataFrame without using NumPy.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Faulty Line**: `prediction = model.predict(new_flower)` where `new_flower = [5.1, 3.5, 1.4, 0.2]`.
2. **Root Cause**: Scikit-Learn estimators require 2D matrix inputs `(n_samples, n_features)`. A standard 1D Python list has shape `(4,)`, causing Scikit-Learn's internal `check_array()` validation utility to raise a `ValueError`.
3. **Corrected Production Implementation**:
```python
# Wrap input in double brackets to create shape (1, 4)
new_flower = [[5.1, 3.5, 1.4, 0.2]]
prediction = model.predict(new_flower)
print("Species:", iris.target_names[prediction[0]])

# Or use a 1-row Pandas DataFrame for schema safety:
df_flower = pd.DataFrame([[5.1, 3.5, 1.4, 0.2]], columns=iris.feature_names)
prediction = model.predict(df_flower)
print("Species (DataFrame):", iris.target_names[prediction[0]])
```

---

### Bug 02: Full-Dataset Leakage & Inflated Evaluation Illusion

#### Reported Symptom
An engineer reports 99.8% test accuracy for a customer default prediction model. During an engineering audit, the lead notices that the model performs poorly in production. The code reveals that `fit()` was called on the entire dataset prior to splitting.

#### Buggy Code
```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

# Fitting the model
model = RandomForestClassifier(n_estimators=100, max_depth=None, random_state=42)
model.fit(X, y)

# Evaluating on split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

test_preds = model.predict(X_test)
print(f"Reported Accuracy: {accuracy_score(y_test, test_preds) * 100:.2f}%")
```

#### Diagnostic Tasks
1. Identify the architectural flaw in the script ordering.
2. Explain how training on `X` before `train_test_split` causes data leakage in Random Forest trees through bootstrap bags.
3. Write the corrected, leak-free pipeline where `model.fit()` is strictly executed on `X_train`.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Faulty Line**: Calling `model.fit(X, y)` before `train_test_split(X, y, ...)`.
2. **Root Cause**: Fitting on the full dataset `(X, y)` before splitting exposes `X_test` observations to the trees during training. In a Random Forest, each test row appears in ~63.2% of the trees' training bags, allowing the trees to memorize their labels. The resulting 99.8% test score is an illusion caused by severe data leakage.
3. **Corrected Production Implementation**:
```python
# 1. Perform stratified train-test split FIRST
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 2. Fit model EXCLUSIVELY on training partition
model = RandomForestClassifier(n_estimators=100, max_depth=4, random_state=42)
model.fit(X_train, y_train)

# 3. Evaluate on untouched test partition
test_preds = model.predict(X_test)
print(f"Genuine Generalization Accuracy: {accuracy_score(y_test, test_preds) * 100:.2f}%")
```

---

### Bug 03: Non-Reproducible Experiment Fluctuation (Missing `random_state`)

#### Reported Symptom
A data scientist benchmarks hyperparameter changes on a Random Forest. Every time they rerun their Jupyter notebook with identical code, the reported test accuracy shifts between 93.8% and 96.5%, making it impossible to determine whether their hyperparameter changes improved the model.

#### Buggy Code
```python
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y
)

# Training without random seeds
model = RandomForestClassifier(n_estimators=50, max_depth=4)
model.fit(X_train, y_train)

print(f"Test Accuracy: {model.score(X_test, y_test):.4f}")
```

#### Diagnostic Tasks
1. Identify the two locations where missing seeds cause non-deterministic behavior.
2. Explain the two internal stochastic mechanisms inside `RandomForestClassifier` that require seeding.
3. Provide the corrected script with fixed seeds ensuring deterministic reproducibility.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Faulty Locations**:
   - `train_test_split(..., stratify=y)` (missing `random_state`).
   - `RandomForestClassifier(n_estimators=50, max_depth=4)` (missing `random_state`).
2. **Root Cause**:
   - Omitting `random_state` in `train_test_split` causes different rows to be partitioned into train and test sets every run.
   - Omitting `random_state` in `RandomForestClassifier` causes different bootstrap bags and different random feature subsets at every split, introducing 1–3% evaluation noise across identical runs.
3. **Corrected Production Implementation**:
```python
# Fix seed in both data splitting and model initialization
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = RandomForestClassifier(n_estimators=50, max_depth=4, random_state=42)
model.fit(X_train, y_train)

print(f"Deterministic Test Accuracy: {model.score(X_test, y_test):.4f}")
```

---

### Bug 04: The Memory-Explosion Trap (`max_depth=None` on High-Cardinality Data)

#### Reported Symptom
A training script on a large tabular dataset exhausts all 32GB of server RAM and crashes with `MemoryError` during `model.fit()`. The developer assumed that because Random Forests reduce variance, tree depth does not need to be limited.

#### Buggy Code
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Large dataset with 500,000 rows and 50 continuous features
df = pd.read_csv("large_transactions.csv")
X = df.drop("is_fraud", axis=1)
y = df["is_fraud"]

# Unconstrained forest
rf = RandomForestClassifier(
    n_estimators=300,
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=1,
    n_jobs=-1
)
rf.fit(X, y)
```

#### Diagnostic Tasks
1. Explain how `max_depth=None`, `min_samples_split=2`, and `min_samples_leaf=1` combine to create exponential node expansion on large continuous datasets.
2. Calculate the theoretical maximum leaf count if a binary tree grows unconstrained to depth 20.
3. Rewrite the `RandomForestClassifier` configuration with safe pre-pruning parameters to cap memory consumption.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On continuous datasets with 500,000 rows, setting `max_depth=None`, `min_samples_split=2`, and `min_samples_leaf=1` forces each of the 300 trees to split until every single leaf contains a single row. A single tree can grow to hundreds of thousands of nodes. Multiplying this by 300 trees creates tens of millions of Cython node structs, exhausting RAM.
2. **Theoretical Capacity**: An unpruned binary tree of depth 20 can produce `2²⁰ ≈ 1,048,576` leaf nodes and over 2 million total nodes.
3. **Corrected Production Implementation**:
```python
# Apply pre-pruning constraints to cap depth and leaf size
rf = RandomForestClassifier(
    n_estimators=100,          # 100 trees provide 95%+ of variance reduction
    max_depth=12,              # Bounds maximum depth
    min_samples_split=20,      # Prevents splitting small local clusters
    min_samples_leaf=10,       # Guarantees each leaf has at least 10 samples
    max_samples=0.5,           # Subsamples 50% of rows per tree to save RAM
    n_jobs=-1,
    random_state=42
)
rf.fit(X, y)
```

---

### Bug 05: The Serializer Trap: Using `pickle` Instead of `joblib` on Large Ensembles

#### Reported Symptom
An engineering team uses Python's standard `pickle` module to serialize a 200-tree Random Forest. In production, reloading the pickle file takes over 15 seconds, spikes CPU usage, and occasionally throws recursion limit errors.

#### Buggy Code
```python
import pickle
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.ensemble import RandomForestClassifier

data = load_breast_cancer()
X = pd.DataFrame(data.data, columns=data.feature_names)
y = pd.Series(data.target)

rf = RandomForestClassifier(n_estimators=200, random_state=42)
rf.fit(X, y)

# Serializing with pickle
with open("rf_model.pkl", "wb") as f:
    pickle.dump(rf, f)

# Deserializing in production
with open("rf_model.pkl", "rb") as f:
    loaded_rf = pickle.load(f)
```

#### Diagnostic Tasks
1. Explain why standard Python `pickle` is inefficient for Scikit-Learn tree ensembles containing internal Cython array buffers.
2. What specific memory-mapping advantages does `joblib` offer over `pickle`?
3. Rewrite the save and load steps using `joblib.dump` and `joblib.load`.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Standard Python `pickle` is a general-purpose object serializer that traverses Python object graphs recursively. A Random Forest contains large internal Cython NumPy array buffers (`tree_.threshold`, `tree_.feature`, `tree_.value`). Pickling these arrays requires expensive object boxing and massive temporary memory allocations, causing high CPU overhead and timeout crashes in production microservices.
2. **The `joblib` Advantage**: `joblib.dump()` is specifically engineered for Scikit-Learn models. It detects large internal arrays, writes them as memory-mapped binary buffers (`mmap`), and deserializes them orders of magnitude faster with zero memory overhead.
3. **Corrected Production Implementation**:
```python
import joblib

# Fast, memory-mapped serialization
joblib.dump(rf, "rf_model.joblib", compress=3)

# Instant, zero-overhead deserialization in production
loaded_rf = joblib.load("rf_model.joblib")
assert list(rf.predict(X)) == list(loaded_rf.predict(X))
```

---

### Bug 06: Missing Stratification on Severe Class Imbalance

#### Reported Symptom
An ML engineer trains a Random Forest on a credit fraud dataset where fraud represents only 1.2% of transactions. Across different notebook runs, the test accuracy remains 98.8%, but the test recall fluctuates wildly between 0.0% and 40.0% because the train-test split was performed without stratification.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import recall_score

df = pd.read_csv("credit_card_transactions.csv")
X = df.drop("fraud", axis=1)
y = df["fraud"]

# Split without stratification
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

test_preds = model.predict(X_test)
print("Recall:", recall_score(y_test, test_preds))
```

#### Diagnostic Tasks
1. What happens to the minority class distribution in `X_test` when `stratify=y` is omitted on severely imbalanced datasets?
2. Why is raw accuracy completely misleading in this setup?
3. Correct the script by adding `stratify=y` and adding `class_weight="balanced"` to the `RandomForestClassifier`.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On an imbalanced dataset with 1.2% positive samples, a standard random split without `stratify=y` can arbitrarily allocate 0.4% positive samples to test and 1.8% to train, causing severe evaluation instability. Furthermore, standard unweighted Gini impurity treats all rows equally, allowing trees to maximize accuracy by predicting the 98.8% majority class everywhere, driving minority Recall to near-zero.
2. **Accuracy Fallacy**: 98.8% accuracy is achieved trivially by predicting "legitimate" for every transaction.
3. **Corrected Production Implementation**:
```python
# 1. Stratified split guarantees identical class ratio in test partition
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 2. Balanced class weights penalize minority misclassification during splits
model = RandomForestClassifier(
    n_estimators=100, 
    class_weight="balanced", 
    random_state=42
)
model.fit(X_train, y_train)

test_preds = model.predict(X_test)
print("Balanced Recall:", recall_score(y_test, test_preds))
```

---

### Bug 07: Feature Importance Misalignment with Transformed Columns

#### Reported Symptom
A data pipeline drops non-predictive columns during preprocessing, but maps feature importances back to the original untransformed column list, resulting in mismatched importance scores (e.g., attributing 45% importance to an ID column).

#### Buggy Code
```python
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("loan_data.csv")
# Columns: ["loan_id", "age", "income", "credit_score", "loan_amount", "approved"]

original_columns = df.columns.tolist()

# Dropping ID column and separating target
X = df.drop(["loan_id", "approved"], axis=1)
y = df["approved"]

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X, y)

# Misaligned feature importance pairing
for col, imp in zip(original_columns, rf.feature_importances_):
    print(f"{col}: {imp:.4f}")
```

#### Diagnostic Tasks
1. Explain why `zip(original_columns, rf.feature_importances_)` silently creates corrupt, misaligned feature rankings.
2. How many columns are in `original_columns` versus `X.columns`?
3. Provide the corrected code pairing `rf.feature_importances_` strictly with `X.columns`.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Faulty Line**: `for col, imp in zip(original_columns, rf.feature_importances_):`
2. **Root Cause**: `original_columns` contains 6 columns (`["loan_id", "age", "income", "credit_score", "loan_amount", "approved"]`), whereas `X` has only 4 features after dropping `loan_id` and `approved`. `zip()` truncates to the shorter length (4 items), causing `rf.feature_importances_[0]` (which belongs to `age`) to be falsely mapped to `loan_id`!
3. **Corrected Production Implementation**:
```python
# Pair importances strictly with X.columns
for col, imp in zip(X.columns, rf.feature_importances_):
    print(f"{col}: {imp:.4f}")

# Or create a verified Pandas Series:
importance_series = pd.Series(rf.feature_importances_, index=X.columns)
print(importance_series.sort_values(ascending=False))
```

---

### Bug 08: The OOB Score Evaluation Bug (`bootstrap=False`)

#### Reported Symptom
A data scientist attempts to speed up Random Forest training by disabling bootstrap sampling, while simultaneously enabling `oob_score=True`. The code crashes immediately with `ValueError: Out of bag estimation only available if bootstrap=True`.

#### Buggy Code
```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

# Attempting OOB evaluation without bootstrap sampling
rf = RandomForestClassifier(
    n_estimators=100,
    bootstrap=False,
    oob_score=True,
    random_state=42
)
rf.fit(X, y)
```

#### Diagnostic Tasks
1. Explain why Out-Of-Bag (OOB) evaluation is mathematically impossible when `bootstrap=False`.
2. What percentage of unique samples does each tree see when `bootstrap=False` versus `bootstrap=True`?
3. Provide the corrected configuration that allows valid OOB scoring.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Out-Of-Bag (OOB) estimation relies on the fact that when drawing `N` samples with replacement (bootstrap sampling), roughly 36.8% of rows are left out-of-bag for each tree. When `bootstrap=False`, every single tree receives 100% of the training rows, leaving exactly 0 out-of-bag rows. Requesting `oob_score=True` when `bootstrap=False` is a mathematical contradiction that Scikit-Learn rejects.
2. **Sample Coverage**: With `bootstrap=False`, each tree sees 100% unique rows; with `bootstrap=True`, each tree sees ~63.2% unique rows.
3. **Corrected Production Implementation**:
```python
# Enable bootstrap to compute valid Out-Of-Bag validation score
rf = RandomForestClassifier(
    n_estimators=100,
    bootstrap=True,
    oob_score=True,
    random_state=42
)
rf.fit(X, y)
print(f"OOB Accuracy Score: {rf.oob_score_ * 100:.2f}%")
```

---

### Bug 09: Accidental Single-Tree Degradation via Extreme Feature Subsetting

#### Reported Symptom
A candidate sets `max_features=1` on a dataset with 4 total features (the Iris dataset), expecting the model to train faster and achieve high accuracy. Instead, the test accuracy plummets from 95.6% to 68.0%.

#### Buggy Code
```python
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

iris = load_iris()
X = pd.DataFrame(iris.data, columns=iris.feature_names)
y = pd.Series(iris.target)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Over-restricting feature sampling
model = RandomForestClassifier(
    n_estimators=10, 
    max_features=1, 
    random_state=42
)
model.fit(X_train, y_train)

print(f"Test Accuracy: {model.score(X_test, y_test):.2%}")
```

#### Diagnostic Tasks
1. What happens to the predictive power of each base tree when `max_features=1` on a dataset where only 2 features (`petal length`, `petal width`) are informative?
2. Why is `n_estimators=10` insufficient to compensate for the high bias introduced by `max_features=1`?
3. Correct the `max_features` parameter to the Scikit-Learn default for classification.

---

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: On the Iris dataset, petal length and width carry 86.2% of the predictive signal, while sepal width carries almost none (3%). When `max_features=1`, every split is forced to pick the single offered feature. In 50% of splits, the tree is forced onto sepal features. With only `n_estimators=10`, the forest does not have enough trees to average out the high bias of these crippled base trees.
2. **Ensemble Imbalance**: `max_features=1` requires hundreds of trees to recover accuracy; with only 10 trees, the ensemble underfits severely.
3. **Corrected Production Implementation**:
```python
# Restore default feature subsetting: max_features="sqrt" (m = √4 = 2)
model = RandomForestClassifier(
    n_estimators=100, 
    max_features="sqrt", 
    random_state=42
)
model.fit(X_train, y_train)

print(f"Restored Test Accuracy: {model.score(X_test, y_test):.2%}")
```

---

### Bug 10: In-Place DataFrame Mutation Affecting Test Set Distributions

#### Reported Symptom
A developer creates a custom imputation step that accidentally mutates `X_train` and `X_test` in place, causing test set distributions to leak into training computations during cross-validation.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("patient_records.csv")
X = df.drop("diagnosis", axis=1)
y = df["diagnosis"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

def impute_missing_with_mean(train_df, test_df, col_name):
    # Bug: computing mean on combined data or modifying original inplace
    combined_mean = (train_df[col_name].sum() + test_df[col_name].sum()) / (len(train_df) + len(test_df))
    train_df[col_name].fillna(combined_mean, inplace=True)
    test_df[col_name].fillna(combined_mean, inplace=True)
    return train_df, test_df

X_train_clean, X_test_clean = impute_missing_with_mean(X_train, X_test, "glucose")
```

#### Diagnostic Tasks
1. Identify the data leakage in `impute_missing_with_mean`.
2. Why must feature statistics (like mean or median) be computed strictly from `X_train` and applied forward to `X_test`?
3. Rewrite the imputation function without modifying inputs in place and computing statistics strictly from `train_df`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Faulty Logic**: Computing the mean over `train_df` and `test_df` combined:
   `combined_mean = (train_df[col_name].sum() + test_df[col_name].sum()) / (len(train_df) + len(test_df))`
   and mutating DataFrames in place using `fillna(..., inplace=True)`.
2. **Leakage Mechanism**: Computing summary statistics using test rows leaks test distribution information into the training data before model fitting, inflating validation scores and violating out-of-sample integrity.
3. **Corrected Production Implementation**:
```python
def impute_missing_with_mean(train_df, test_df, col_name):
    # 1. Create independent copies to prevent inplace side-effects
    train_clean = train_df.copy()
    test_clean = test_df.copy()
    
    # 2. Compute mean STRICTLY from training data
    train_mean = train_clean[col_name].mean()
    
    # 3. Apply training mean to both train and test partitions
    train_clean[col_name] = train_clean[col_name].fillna(train_mean)
    test_clean[col_name] = test_clean[col_name].fillna(train_mean)
    
    return train_clean, test_clean
```

---

