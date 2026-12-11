# Topic 01: Machine Learning Workflow & Problem Framing
## File 04: Diagnostic & Bug Fixing Challenges

> **Curriculum Source**: Grounded strictly in [Session 15: ML Workflow & Problem Framing](file:///d:/Data/Github/course/sessions/.md/2/15.%20ML%20Workflow%20%26%20Problem%20Framing)  
> **Orientation**: Practical diagnostic debugging, identifying silent data preparation bugs, fixing target leakage, and resolving Scikit-Learn partitioning errors.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Reported Symptoms, Full Buggy Code, Diagnostic Tasks, Root Cause Breakdowns, and Corrected Implementations.

---

---

### Bug 01: The Memorization Illusion — Evaluating on Training Data

#### Reported Symptom
A junior engineer trains a Decision Tree classifier on `customers.csv` and reports 100% accuracy to the team lead. However, when the model is tested on unseen customers, its accuracy collapses to 52%.

#### Buggy Code
```python
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

df = pd.read_csv("customers.csv")
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)

model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Evaluating model performance
train_accuracy = model.score(X_train, y_train)
print(f"Model Accuracy: {train_accuracy * 100:.2f}%")
```

#### Diagnostic Tasks
1. Identify the exact line of code causing the misleading evaluation.
2. Explain using the lecture's study exam analogy why evaluating on `X_train` demonstrates memorization rather than generalization.
3. Write the corrected evaluation code.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `model.score(X_train, y_train)`.
- **Root Cause**: The model is being evaluated on the exact same dataset it trained on. High-capacity models (like Decision Trees) trivially memorize the training labels, scoring 100% without learning generalizable patterns.
- **The Study Exam Analogy**: This is equivalent to giving a student an exam composed of the exact questions they memorized on their study sheet. It tests memorization, not mastery.

#### Corrected Code
```python
# Correct: Evaluate strictly on the holdout test set
test_accuracy = model.score(X_test, y_test)
print(f"Model Test Accuracy: {test_accuracy * 100:.2f}%")
```

---

### Bug 02: Identifier Leakage — Retaining `customer_id` in Predictors

#### Reported Symptom
An analyst builds a churn model that achieves 99.4% accuracy during training, but feature importance plots show that a single feature dominates all decisions. When deployed on new customers with new IDs, performance drops to random chance.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("customers.csv")

# Engineer separates features and target
X = df.drop("churned", axis=1)
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)

print("Features used for training:", list(X_train.columns))
```

#### Diagnostic Tasks
1. Which non-predictive column was erroneously retained in `X`?
2. Why is keeping unique identifiers like `customer_id` a critical methodological flaw?
3. Provide the corrected `df.drop()` statement that removes both `customer_id` and `churned`.

#### Diagnostic Breakdown & Root Cause
- **Column Retained**: `customer_id`.
- **Root Cause**: `customer_id` is an administrative primary key unique to each customer. Trees split on arbitrary integer thresholds (`customer_id <= 14`), achieving near 100% training accuracy. In production, new customers arrive with novel IDs (e.g., `CUST_9999`), causing the model to fail completely.

#### Corrected Code
```python
# Correct: Explicitly drop both identifier and target
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]
```

---

### Bug 03: The Silent Missing Stratification Trap on Imbalanced Data

#### Reported Symptom
An engineer trains a fraud detection model on a dataset with 95 normal transactions and 5 fraud transactions. When evaluating the model on the test set, the confusion matrix shows zero actual fraud cases in the test set (`y_test`), making recall evaluation completely impossible.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("transactions.csv")  # 95 normal (0), 5 fraud (1)
X = df.drop(["transaction_id", "is_fraud"], axis=1)
y = df["is_fraud"]

# Splitting data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Fraud count in test set:", (y_test == 1).sum())
```

#### Diagnostic Tasks
1. What critical parameter was omitted from `train_test_split()`?
2. Explain how random chance caused all 5 fraud cases to end up in `y_train`, leaving `y_test` with zero fraud instances.
3. Fix the `train_test_split()` call to guarantee that `y_test` contains the exact same 5% fraud proportion.

#### Diagnostic Breakdown & Root Cause
- **Omitted Parameter**: `stratify=y`.
- **Root Cause**: With only 5 fraud samples in 100 rows (5%), random drawing can easily allocate all 5 fraud cases to `X_train`, leaving `X_test` with 0 fraud instances. When `y_test` has 0 positive samples, computing minority class Recall or F1-score crashes or is mathematically meaningless.

#### Corrected Code
```python
# Correct: Add stratify=y to preserve class balance across both sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

---

### Bug 04: The Non-Reproducible Split — Missing `random_state`

#### Reported Symptom
Two machine learning engineers working on the same git repository get completely different accuracy scores (74.2% vs. 83.1%) when running the exact same data preparation notebook.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("customers.csv")
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]

# Splitting data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y
)
```

#### Diagnostic Tasks
1. Why does this code produce a different train-test partition every single time it is executed?
2. What parameter must be added to freeze the pseudorandom number generator seed?
3. Rewrite the line to guarantee identical reproducibility across team machines.

#### Diagnostic Breakdown & Root Cause
- **Omitted Parameter**: `random_state`.
- **Root Cause**: `train_test_split` initializes from system entropy by default. Every time the code is executed or shared across team members, a different random row partition is created, causing accuracy to fluctuate between 74% and 83% purely due to sampling noise.

#### Corrected Code
```python
# Correct: Set an explicit integer seed (e.g., random_state=1 or 42)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)
```

---

### Bug 05: Target Variable Leakage in Features

#### Reported Symptom
A classification pipeline achieves a perfect 1.0 (100%) test accuracy across all models tested (Logistic Regression, Decision Trees, Random Forests).

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("customers.csv")

# Engineer drops only customer_id
X = df.drop("customer_id", axis=1)
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)
```

#### Diagnostic Tasks
1. Look closely at `X = df.drop("customer_id", axis=1)`. What column is still present in `X`?
2. Explain why the model was able to achieve 100% accuracy trivially.
3. Provide the corrected code to separate features and target cleanly.

#### Diagnostic Breakdown & Root Cause
- **Column Leaked**: `churned` remains inside the feature DataFrame `X`.
- **Root Cause**: The model receives the ground-truth target as one of its input features. During training, the algorithm assigns 100% weight to `churned` and achieves a perfect 1.0 accuracy trivially. In production, where `churned` is unknown, the model crashes or cannot function.

#### Corrected Code
```python
# Correct: Ensure the target column is removed from X
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]
```

---

### Bug 06: Reversed Return Unpacking Bug

#### Reported Symptom
When calling `model.fit(X_train, y_train)`, Scikit-Learn raises an error: `ValueError: Found input variables with inconsistent numbers of samples: [6, 24]` or `ValueError: Number of labels=6 does not match number of samples=24`.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier

df = pd.read_csv("customers.csv")  # 30 rows
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]

# Notice the variable unpacking order!
X_train, y_train, X_test, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)

model = DummyClassifier(strategy="most_frequent")
model.fit(X_train, y_train)
```

#### Diagnostic Tasks
1. Identify the subtle bug in the variable unpacking on the left-hand side of `train_test_split`.
2. What are the four elements returned by `train_test_split()` in exact positional order?
3. Write the corrected assignment statement.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: `train_test_split` returns four items in exact positional order: `X_train`, `X_test`, `y_train`, `y_test`. The buggy code unpacked them as `X_train, y_train, X_test, y_test`. As a result, `y_train` received the test feature matrix (6 rows), while `X_test` received the training label Series (24 rows).
- **Symptom**: Calling `model.fit(X_train, y_train)` raises `ValueError: Found input variables with inconsistent numbers of samples: [24, 6]`.

#### Corrected Code
```python
# Correct: Follow the standard Scikit-Learn unpacking order
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)
```

---

### Bug 07: Slicing Without Index Alignment

#### Reported Symptom
After splitting data, an engineer attempts to reset the index on `X_train` using `.reset_index(drop=True)` but forgets to reset the index on `y_train`. Later, attempting to concatenate or align predictions with `y_train` produces thousands of `NaN` values.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("customers.csv")
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1
)

# Resetting index on features only
X_train = X_train.reset_index(drop=True)

# Engineer checks index match
print("Indices match:", list(X_train.index) == list(y_train.index))
```

#### Diagnostic Tasks
1. What will `Indices match` print, and why?
2. Why is index alignment between features and targets critical in Pandas?
3. How should index resetting be handled if needed, or why is it best to leave original indices intact?

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: `X_train` had its index reset to `0, 1, 2...`, while `y_train` retained its original row labels (e.g., `row_b`, `row_d`).
- **Symptom**: When performing Pandas operations (like filtering, joining predictions, or calculating metrics by row), Pandas aligns by index labels, resulting in complete mismatch and filling columns with `NaN`.

#### Corrected Code
```python
# Correct: Reset both indices simultaneously or leave original indices intact
X_train = X_train.reset_index(drop=True)
y_train = y_train.reset_index(drop=True)
assert list(X_train.index) == list(y_train.index)
```

---

### Bug 08: The 2D Target Column-Vector Warning

#### Reported Symptom
When fitting an estimator, Scikit-Learn executes successfully but prints an annoying red warning across terminal logs: `DataConversionWarning: A column-vector y was passed when a 1d array was expected. Please change the shape of y to (n_samples, ), for example using ravel().`

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier

df = pd.read_csv("customers.csv")

# Notice the double brackets!
X = df.drop(["customer_id", "churned"], axis=1)
y = df[["churned"]]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1
)

model = DummyClassifier(strategy="most_frequent")
model.fit(X_train, y_train)
```

#### Diagnostic Tasks
1. Why did `df[["churned"]]` produce a 2D DataFrame instead of a 1D Series?
2. What is the difference between `y.shape` under single brackets versus double brackets?
3. Rewrite the target extraction line to eliminate the warning cleanly without calling `.ravel()`.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: Single brackets `df["churned"]` returns a 1D `pd.Series` of shape `(N,)`. Double brackets `df[["churned"]]` returns a 2D `pd.DataFrame` of shape `(N, 1)`.
- **Symptom**: Scikit-Learn estimators expect a flat 1D array/series for `y`, printing `DataConversionWarning: A column-vector y was passed when a 1d array was expected`.

#### Corrected Code
```python
# Correct: Use single brackets to extract a 1D Series
y = df["churned"]
```

---

### Bug 09: Cross-Validation on Pre-Split Training Set Instead of Full Data

#### Reported Symptom
An engineer is asked to perform 5-fold cross-validation to get an unbiased performance estimate of a baseline model on `customers.csv` (30 rows). Instead of evaluating on all 30 rows, each fold only trains on 19 rows and validates on 5 rows.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.dummy import DummyClassifier

df = pd.read_csv("customers.csv")
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]

# Pre-splitting 80:20
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)

# Running cross-validation on X_train only!
model = DummyClassifier(strategy="most_frequent")
scores = cross_val_score(model, X_train, y_train, cv=5)
print("Mean CV Score:", sum(scores) / len(scores))
```

#### Diagnostic Tasks
1. Explain why performing `train_test_split` prior to `cross_val_score` unnecessarily reduces the training data when cross-validation is meant to evaluate the entire dataset.
2. How does 5-fold cross-validation on all 30 rows ensure that every single row is used for testing exactly once?
3. Rewrite the code to run 5-fold cross-validation directly on `(X, y)`.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: Cross-validation is already designed to partition data internally. Running `train_test_split` first and then running `cross_val_score` on `X_train` unnecessarily discards 20% of the dataset, reducing the data available to each cross-validation fold.
- **Correction**: Run `cross_val_score` directly on the full dataset `(X, y)` to ensure all samples are evaluated across the folds.

#### Corrected Code
```python
# Correct: Pass full dataset (X, y) into cross_val_score
scores = cross_val_score(model, X, y, cv=5, scoring="accuracy")
print("Mean CV Score:", sum(scores) / len(scores))
```

---

### Bug 10: Inverted Split Ratio — Swapping Train and Test Proportions

#### Reported Symptom
A model trained on `customers.csv` (30 rows) achieves terrible performance and fails to converge. Upon inspecting dataset shapes, the team discovers that `X_train` has only 6 rows while `X_test` has 24 rows.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("customers.csv")
X = df.drop(["customer_id", "churned"], axis=1)
y = df["churned"]

# Splitting data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.8, random_state=1, stratify=y
)

print(f"Training rows: {len(X_train)}, Testing rows: {len(X_test)}")
```

#### Diagnostic Tasks
1. Identify the typo in `test_size=0.8`.
2. What are the research-backed standard conventions for train vs. test proportions according to Session 15?
3. Correct the split parameter to allocate 80% to training and 20% to testing.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: `test_size=0.8` allocates 80% of rows to testing and only 20% to training.
- **Symptom**: On 30 rows, the model only gets 6 samples to learn from, causing severe underfitting and failure to converge.
- **Standard Convention**: 80% train, 20% test (`test_size=0.2`).

#### Corrected Code
```python
# Correct: Allocate 20% to test, leaving 80% for train
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1, stratify=y
)
```

---

### Bug 11: Categorical Target Passed to Dummy Regressor

#### Reported Symptom
An engineer writing a baseline script for churn prediction receives a runtime crash: `ValueError: could not convert string to float: 'yes'`.

#### Buggy Code
```python
import pandas as pd
from sklearn.dummy import DummyRegressor

df = pd.DataFrame({
    "tenure": [1, 2, 3, 4],
    "spend": [50, 60, 70, 80],
    "churned": ["no", "yes", "no", "yes"]  # String categorical target
})

X = df[["tenure", "spend"]]
y = df["churned"]

reg = DummyRegressor(strategy="mean")
reg.fit(X, y)
```

#### Diagnostic Tasks
1. Why did `DummyRegressor(strategy='mean')` crash on `y = ["no", "yes", "no", "yes"]`?
2. According to Question 3 of the Problem Framing Checklist, is churn prediction a regression or classification problem?
3. Which Scikit-Learn baseline estimator should be used instead?

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: `DummyRegressor(strategy='mean')` attempts to calculate the mathematical mean `(1/n) · ∑ yᵢ`. Strings cannot be converted to floats, raising `ValueError: could not convert string to float: 'yes'`.
- **Problem Type**: Churn prediction is a discrete classification problem.

#### Corrected Code
```python
# Correct: Use DummyClassifier for categorical targets
from sklearn.dummy import DummyClassifier

clf = DummyClassifier(strategy="most_frequent")
clf.fit(X, y)
```

---

### Bug 12: Stratification on Continuous Target

#### Reported Symptom
An engineer predicting house prices executes `train_test_split` with `stratify=y` and encounters a crash: `ValueError: The least populated class in y has only 1 member, which is too few. The minimum number of groups for any class cannot be less than 2.`

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split

# Regression dataset: predicting house sale price in dollars
df = pd.DataFrame({
    "sqft": [1200, 1500, 1800, 2200, 2600, 3100],
    "bedrooms": [2, 3, 3, 4, 4, 5],
    "price": [250000.0, 310500.0, 385000.0, 440000.0, 520000.0, 615000.0]
})

X = df[["sqft", "bedrooms"]]
y = df["price"]

# Attempting to stratify on a continuous regression target!
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
```

#### Diagnostic Tasks
1. Why does `stratify=y` fail on continuous floating-point numerical values?
2. When is `stratify=y` valid, and why must it be omitted (`stratify=None`) in regression problems?
3. Rewrite the `train_test_split()` call correctly for this regression dataset.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: `stratify=y` requires discrete classes with at least 2 members per class. In continuous regression (such as exact house prices `\$310,500.00`, `$440,000.00`), almost every price is unique, containing only 1 member.
- **Symptom**: Scikit-Learn raises `ValueError: The least populated class in y has only 1 member, which is too few`.
- **Rule**: Stratification is only applicable to classification; regression must set `stratify=None`.

#### Corrected Code
```python
# Correct: Omit stratify parameter for continuous regression
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=None
)
```

---
