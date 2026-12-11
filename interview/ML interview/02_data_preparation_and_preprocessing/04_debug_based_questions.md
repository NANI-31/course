# Topic 02: Data Preparation & Preprocessing
## File 04: Diagnostic & Bug Fixing Challenges

> **Curriculum Source**: Grounded strictly in [Session 16: Data Preparation for ML](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML)  
> **Orientation**: Practical diagnostic debugging, identifying silent data preparation bugs, catching data leakage, fixing missing column drops, and correcting pipeline execution order.  
> **Phase**: Complete Reported Symptoms, Buggy Code, Diagnostic Tasks, Root Cause Breakdowns, and Corrected Implementations.

---

### Bug 01: Global Scaler Leakage — Calling `fit_transform()` on Full Dataset Before Split

#### Reported Symptom
A machine learning engineer standardizes numerical features before splitting the dataset into training and test sets. The model achieves 94% test accuracy offline, but when deployed to production, its prediction accuracy drops to 68%.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("customers.csv")
X = df[["Age", "Income"]]
y = df["Purchased"]

# BUG: Fitting scaler on the entire dataset
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression()
model.fit(X_train, y_train)
print("Test Score:", model.score(X_test, y_test))
```

#### Diagnostic Tasks
1. Identify the exact line of code causing silent data leakage.
2. Explain using the Session 16 numerical example why fitting before splitting contaminates the training set.
3. Provide the corrected, leak-free implementation.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `X_scaled = scaler.fit_transform(X)`.
- **Root Cause**: The scaler computes `mean_` and `scale_` across all observations in `X`, incorporating the 20% holdout test rows into the scaling statistics. In Session 16, the full dataset mean was `45.0`, whereas the true training mean was `46.667`. The model trained on features centered using future test observations, resulting in an overly optimistic evaluation that fails in production.

#### Corrected Code
```python
# Correct: Split first, fit scaler strictly on training rows
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
# Apply frozen training parameters to test set
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train_scaled, y_train)
print("Test Score:", model.score(X_test_scaled, y_test))
```

---

### Bug 02: Silent Feature Loss — Omitting Columns in `ColumnTransformer` with Default `remainder='drop'`

#### Reported Symptom
An applied data scientist prepares a customer dataset with features `['age', 'income', 'city', 'plan_type']`. The output matrix was expected to have 8 columns, but `X_prepared.shape[1]` returns `7`. The model trains without any error, but feature importance analysis shows that `age` is completely absent.

#### Buggy Code
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

df = pd.read_csv("raw_customers.csv")
X = df[['age', 'income', 'city', 'plan_type']]

# BUG: "age" is omitted from numeric_features
numeric_features = ["income"]
categorical_features = ["city", "plan_type"]

num_pipe = Pipeline([("imputer", SimpleImputer(strategy="median"))])
cat_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(sparse_output=False))
])

preprocessor = ColumnTransformer(transformers=[
    ("numerical", num_pipe, numeric_features),
    ("categorical", cat_pipe, categorical_features)
])

X_prepared = preprocessor.fit_transform(X)
print("Transformed Shape:", X_prepared.shape) # (n, 7) instead of (n, 8)
```

#### Diagnostic Tasks
1. Explain why `age` was omitted from the transformed matrix without raising an error.
2. Identify the default parameter in `ColumnTransformer` responsible for this behavior.
3. Write the corrected code to ensure `age` is properly transformed.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `numeric_features = ["income"]` combined with default `ColumnTransformer(..., remainder='drop')`.
- **Root Cause**: In Scikit-Learn, `ColumnTransformer` defaults to `remainder='drop'`. Any column present in `X` that is not explicitly named in the `transformers` list is silently discarded. In `data_preparation.ipynb`, `age` was left out of `numeric_features`, causing the transformer to drop it silently.

#### Corrected Code
```python
# Fix: Include "age" in numeric_features (or configure remainder='passthrough')
numeric_features = ["age", "income"]

preprocessor = ColumnTransformer(transformers=[
    ("numerical", num_pipe, numeric_features),
    ("categorical", cat_pipe, categorical_features)
])

X_prepared = preprocessor.fit_transform(X)
print("Corrected Shape:", X_prepared.shape) # Successfully outputs (n, 8)
```

---

### Bug 03: Categorical Pipeline Step Inversion — Calling `OneHotEncoder` Before `SimpleImputer`

#### Reported Symptom
A machine learning engineer builds a categorical preprocessing pipeline for customer data containing missing city names. Running `pipeline.fit_transform(X_cat)` throws a fatal runtime exception: `ValueError: Input contains NaN`.

#### Buggy Code
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer

df = pd.DataFrame({"City": ["Delhi", "Mumbai", None, "Pune", "Delhi"]})

# BUG: Step order is inverted!
categorical_pipeline = Pipeline(steps=[
    ("onehot", OneHotEncoder(sparse_output=False)),
    ("imputer", SimpleImputer(strategy="most_frequent"))
])

X_cat_prepared = categorical_pipeline.fit_transform(df)
```

#### Diagnostic Tasks
1. Explain why calling `OneHotEncoder` before `SimpleImputer` causes a runtime exception.
2. Explain why imputing *after* one-hot encoding is mathematically impossible in a categorical context.
3. Provide the corrected pipeline configuration.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: `OneHotEncoder` expects clean, non-null categorical symbols. When it encounters `None` or `NaN` without explicit missing value handling, it raises `ValueError`. Furthermore, once data is one-hot encoded into binary columns (`City_Delhi`, `City_Mumbai`, `City_Pune`), the original qualitative categories no longer exist, so finding the "most frequent city" cannot be executed on the resulting binary array.

#### Corrected Code
```python
# Correct: Impute missing categories FIRST, then One-Hot Encode
categorical_pipeline = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(sparse_output=False, handle_unknown="ignore"))
])

X_cat_prepared = categorical_pipeline.fit_transform(df)
print("Success! Shape:", X_cat_prepared.shape)
```

---

### Bug 04: False Ordinal Hierarchy — Applying `LabelEncoder` to Nominal Feature Columns

#### Reported Symptom
A developer uses `LabelEncoder` to convert the `City` feature (`"Delhi"`, `"Mumbai"`, `"Pune"`) into numbers before training a Logistic Regression model. The model consistently assigns positive coefficients to `"Pune"` and negative coefficients to `"Delhi"`, despite both cities having identical customer churn rates.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression

df = pd.DataFrame({
    "City": ["Delhi", "Mumbai", "Pune", "Delhi", "Mumbai", "Pune"],
    "Churn": [0, 1, 0, 0, 1, 1]
})

# BUG: Applying LabelEncoder to a predictor feature column
le = LabelEncoder()
df["City_Encoded"] = le.fit_transform(df["City"])

X = df[["City_Encoded"]]
y = df["Churn"]

model = LogisticRegression()
model.fit(X, y)
print("Model Coefficient for City:", model.coef_)
```

#### Diagnostic Tasks
1. Explain why using `LabelEncoder` on `City` creates a misleading mathematical assumption.
2. What integers did `LabelEncoder` assign to the cities?
3. Provide the corrected encoding strategy using `OneHotEncoder`.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: `LabelEncoder` assigns alphabetical integers: `Delhi = 0`, `Mumbai = 1`, `Pune = 2`. When fed into `LogisticRegression`, the model evaluates `z = w · City_Encoded`. It is forced to assume that `Pune (2)` is twice as influential as `Mumbai (1)`, and that `Delhi (0)` has zero baseline effect. This imposes a false ordinal hierarchy on nominal geographic data.

#### Corrected Code
```python
from sklearn.preprocessing import OneHotEncoder

# Correct: Use OneHotEncoder to create orthogonal binary indicators
ohe = OneHotEncoder(sparse_output=False)
X_ohe = ohe.fit_transform(df[["City"]])
feature_names = ohe.get_feature_names_out(["City"])

X_encoded_df = pd.DataFrame(X_ohe, columns=feature_names)
model = LogisticRegression()
model.fit(X_encoded_df, y)
for name, coef in zip(feature_names, model.coef_[0]):
    print(f"{name}: {coef:.4f}")
```

---

### Bug 05: Test Set Overwriting — Calling `fit_transform(X_test)` Instead of `transform(X_test)`

#### Reported Symptom
An engineer writes an automated evaluation script. During testing, they notice that the test set's mean values do not match the training set's scaling parameters, and test accuracy varies wildly depending on test batch size.

#### Buggy Code
```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)

# BUG: Calling fit_transform on the test set!
X_test_scaled = scaler.fit_transform(X_test)

model = LogisticRegression()
model.fit(X_train_scaled, y_train)
print("Score:", model.score(X_test_scaled, y_test))
```

#### Diagnostic Tasks
1. Identify the line causing test set distortion.
2. Explain what happens to the scaler's internal `mean_` and `scale_` when `fit_transform(X_test)` is called.
3. Write the corrected code.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `X_test_scaled = scaler.fit_transform(X_test)`.
- **Root Cause**: Calling `fit_transform(X_test)` completely overwrites the scaler's learned training parameters with the test set's empirical statistics (`scaler.mean_ = X_test.mean()`). The model, which was trained on `X_train`'s coordinate scale, is now evaluated on a differently scaled test matrix. If `X_test` contains only 2 samples, its standard deviation may be tiny, massively distorting the inputs.

#### Corrected Code
```python
# Correct: Call strictly transform() on the test set
X_test_scaled = scaler.transform(X_test)
```

---

### Bug 06: Outlier Distortion — Using `strategy='mean'` on Highly Skewed Financial Income Data

#### Reported Symptom
A credit scoring model uses mean imputation for missing applicant incomes. Several low-income applicants who left the income field blank are approved for high-limit credit cards, resulting in immediate loan defaults.

#### Buggy Code
```python
import pandas as pd
from sklearn.impute import SimpleImputer

df = pd.DataFrame({
    "Applicant_ID": [101, 102, 103, 104, 105, 106],
    "Income": [30000, 35000, 40000, 32000, None, 2500000] # Row 106 is a multi-millionaire outlier!
})

# BUG: Using mean strategy on highly skewed data with an extreme outlier
imputer = SimpleImputer(strategy="mean")
df["Income_Imputed"] = imputer.fit_transform(df[["Income"]])
print("Imputed Value for Row 105:", df.loc[4, "Income_Imputed"])
```

#### Diagnostic Tasks
1. Calculate the mean value imputed for Row 105.
2. Explain why the mean is inappropriate for this income distribution.
3. Provide the corrected imputer configuration.

#### Diagnostic Breakdown & Root Cause
- **Imputed Mean**: The 5 observed incomes sum to `30k + 35k + 40k + 32k + 2.5M = 2,637,000`. The mean is `2,637,000 / 5 = 527,400`. Row 105 (an everyday applicant) is assigned an income of `$527,400`, vastly inflating their creditworthiness.
- **Root Cause**: The extreme outlier (`2,500,000`) pulls the arithmetic mean far into the right tail. Median imputation must be used to resist outlier distortion.

#### Corrected Code
```python
# Correct: Use median strategy to insulate against outliers
imputer = SimpleImputer(strategy="median")
df["Income_Imputed"] = imputer.fit_transform(df[["Income"]])
# The median of [30k, 32k, 35k, 40k, 2.5M] is 35,000 -- realistic and robust!
print("Corrected Imputed Value:", df.loc[4, "Income_Imputed"]) # 35000.0
```

---

### Bug 07: Unseen Category Runtime Crash — Forgetting `handle_unknown='ignore'` in `OneHotEncoder`

#### Reported Symptom
A deployed customer churn prediction API processes 10,000 requests smoothly. Suddenly, a customer registers from `"Jaipur"`, and the API crashes with an HTTP 500 error: `ValueError: Found unknown categories ['Jaipur'] in column 0 during transform`.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

# Training data seen by model
train_cities = pd.DataFrame({"City": ["Delhi", "Mumbai", "Pune"]})
encoder = OneHotEncoder(sparse_output=False) # BUG: Default handle_unknown='error'
encoder.fit(train_cities)

# Production inference request
prod_request = pd.DataFrame({"City": ["Jaipur"]})
# CRASHES HERE!
prod_encoded = encoder.transform(prod_request)
```

#### Diagnostic Tasks
1. Explain why `OneHotEncoder` throws an exception by default.
2. What parameter setting prevents this crash, and how does it encode the unseen category?
3. Provide the corrected production-safe code.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: By default, `OneHotEncoder(handle_unknown='error')` enforces strict category matching. When `"Jaipur"` arrives, it does not exist in `encoder.categories_`, raising a fatal `ValueError`.
- **The Fix**: Setting `handle_unknown='ignore'` tells the encoder to safely represent unknown categories as an all-zero vector `[0, 0, 0]` without raising an exception.

#### Corrected Code
```python
# Correct: Configure handle_unknown='ignore' for production resilience
encoder = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
encoder.fit(train_cities)

prod_request = pd.DataFrame({"City": ["Jaipur"]})
prod_encoded = encoder.transform(prod_request)
print("Safe Encoded Output:", prod_encoded) # array([[0., 0., 0.]])
```

---

### Bug 08: Premature SMOTE Synthesis — Applying SMOTE Before Train-Test Split

#### Reported Symptom
A fraud detection engineer applies SMOTE to balance a rare fraud dataset (980 normal transactions vs 20 fraud cases). Offline cross-validation scores 99.8% ROC-AUC, but online A/B testing reveals the model catches only 12% of actual frauds.

#### Buggy Code
```python
import numpy as np
from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

X = np.random.randn(1000, 5)
y = np.array([0]*980 + [1]*20)

# BUG: Resampling globally before splitting!
smote = SMOTE(random_state=42)
X_resampled, y_resampled = smote.fit_resample(X, y)

X_train, X_test, y_train, y_test = train_test_split(
    X_resampled, y_resampled, test_size=0.2, random_state=42
)

model = RandomForestClassifier()
model.fit(X_train, y_train)
print("Deceptive Test Score:", model.score(X_test, y_test))
```

#### Diagnostic Tasks
1. Identify the architectural flaw in applying SMOTE before `train_test_split`.
2. Explain the mechanism of data leakage that occurs between `X_train` and `X_test`.
3. Provide the corrected, leak-free training workflow.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: Applying SMOTE globally creates synthetic fraud points along vectors between test cases and training cases. When `train_test_split` executes, near-identical clones of test rows are assigned to `X_train`. The model memorizes synthetic duplicates of the test set, creating artificial 99.8% accuracy. Furthermore, `X_test` is artificially balanced with synthetic points, giving a false impression of real-world performance.

#### Corrected Code
```python
# Correct: Split first on raw data; apply SMOTE ONLY to training data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

smote = SMOTE(random_state=42)
X_train_res, y_train_res = smote.fit_resample(X_train, y_train)

model = RandomForestClassifier()
model.fit(X_train_res, y_train_res)

# Evaluate strictly on the untouched, naturally imbalanced test set!
print("Honest Test Score:", model.score(X_test, y_test))
```

---

### Bug 09: Target Leakage in Feature Pipelines — Forgetting to Drop the Target Column Before Fitting Preprocessor

#### Reported Symptom
An engineer creates an automated pipeline for customer churn. During evaluation, all model coefficients are zero except for one column that has a weight of `+1.0`, resulting in 100% training and testing accuracy.

#### Buggy Code
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("customers.csv")
# Features include "churned" by accident!
X = df[["age", "income", "city", "churned"]]
y = df["churned"]

preprocessor = ColumnTransformer(
    transformers=[("cat", OneHotEncoder(), ["city", "churned"])],
    remainder="passthrough"
)

X_prep = preprocessor.fit_transform(X)
model = LogisticRegression()
model.fit(X_prep, y)
print("Suspiciously Perfect Accuracy:", model.score(X_prep, y)) # 1.000
```

#### Diagnostic Tasks
1. Identify the catastrophic target leakage bug.
2. Explain why the model achieved 100% accuracy.
3. Write the corrected code separating predictors and target.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: The target column `churned` was included inside the feature matrix `X` and passed into `ColumnTransformer`. The model simply learns `y_hat = 1.0 · churned`, achieving 100% trivial memorization. At inference time on new customers, `churned` is the exact unknown variable to be predicted, making the model completely useless.

#### Corrected Code
```python
# Correct: Strictly separate X and y, ensuring target is excluded from predictors
X = df[["age", "income", "city"]]
y = df["churned"]

preprocessor = ColumnTransformer(
    transformers=[("cat", OneHotEncoder(sparse_output=False), ["city"])],
    remainder="passthrough"
)
```

---

### Bug 10: Dimension Mismatch — Passing 1D Series Instead of 2D DataFrame into `OneHotEncoder`

#### Reported Symptom
A junior data scientist attempts to encode the `city` column using `OneHotEncoder`, but the execution crashes with `ValueError: Expected 2D array, got 1D array instead`.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

df = pd.DataFrame({"city": ["Delhi", "Mumbai", "Pune"]})

# BUG: Single bracket produces a 1D Series of shape (3,)
city_series = df["city"]

encoder = OneHotEncoder()
encoded_city = encoder.fit_transform(city_series)
```

#### Diagnostic Tasks
1. Explain why `df["city"]` triggers a dimensionality exception in Scikit-Learn.
2. What bracket notation in pandas preserves 2D matrix structure?
3. Provide the single-character fix.

#### Diagnostic Breakdown & Root Cause
- **Root Cause**: In pandas, `df["city"]` (single brackets) returns a 1D `pd.Series` with shape `(3,)`. Scikit-Learn feature transformers strictly expect a 2D matrix of shape `(n_samples, n_features)`. Passing a 1D Series has ambiguous orientation and violates the estimator interface.

#### Corrected Code
```python
# Correct: Use double brackets df[["city"]] to pass a 2D DataFrame of shape (3, 1)
encoded_city = encoder.fit_transform(df[["city"]])
print("Success! Output shape:", encoded_city.shape) # (3, 3)
```
