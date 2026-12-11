# Topic 09: Model Validation, Cross-Validation & Leakage Hygiene
## File 04: Diagnostic & Bug Fixing Challenges

> **Curriculum Source**: Grounded strictly in [Session 23: Model Validation & Leakage](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20%26%20Leakage)  
> **Orientation**: Practical diagnostic debugging, identifying silent data preparation bugs, fixing target leakage, and resolving Scikit-Learn partitioning errors.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Reported Symptoms, Full Buggy Code, Diagnostic Tasks, Root Cause Breakdowns, and Corrected Implementations.

---

### Bug 01: Preprocessing Leakage — Global StandardScaler Fit Before Train-Test Split

#### Reported Symptom
A junior engineer trains a Logistic Regression model on customer records and achieves 94.2% test accuracy. Three weeks after deploying to production, real-world accuracy plummets to 76.5%. The code executes with zero warnings or errors.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("patient_readmission.csv")
X = df.drop(columns=["patient_id", "readmitted_30d"])
y = df["readmitted_30d"]

# Preprocessing features globally before splitting
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Splitting after scaling
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
print(f"Test Accuracy: {model.score(X_test, y_test):.4f}")
```

#### Diagnostic Tasks
1. Identify the exact line where data leakage is introduced into the evaluation pipeline.
2. Explain the mathematical mechanism through which test-set distribution properties contaminate the training set.
3. Rewrite the code using Scikit-Learn's `Pipeline` to eliminate the leakage.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `X_scaled = scaler.fit_transform(X)`.
- **Root Cause**: `scaler.fit_transform(X)` computes global means and standard deviations across 100% of the dataset. When `train_test_split` partitions the pre-scaled matrix, `X_train` contains features normalized using test observations. The model learns weights adjusted to test-set center and spread, masking true generalization error.
- **Production Consequence**: In production, new patient data is normalized against unknown future statistics, causing model predictions to degrade.

#### Corrected Code
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("patient_readmission.csv")
X = df.drop(columns=["patient_id", "readmitted_30d"])
y = df["readmitted_30d"]

# Split BEFORE any transformation
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Encapsulate scaling inside Pipeline
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000, random_state=42))
])

# Scaler fits ONLY on X_train; transforms X_test using X_train parameters
pipeline.fit(X_train, y_train)
print(f"Unbiased Test Accuracy: {pipeline.score(X_test, y_test):.4f}")
```

---

### Bug 02: Temporal Target Leakage — Post-Discharge Features in Patient Readmission

#### Reported Symptom
A healthcare data science team builds a 30-day readmission risk classifier that scores an astonishing 98.7% ROC-AUC in cross-validation. Clinical stakeholders refuse to sign off, reporting that the model relies on information that nurses do not possess when discharging a patient.

#### Buggy Code
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score

df = pd.read_csv("hospital_records.csv")
# Columns: patient_id, age, admission_type, length_of_stay, 
#          post_discharge_followup_call_duration, readmission_bed_reserved, readmitted_30d

X = df[[
    "age", 
    "length_of_stay", 
    "post_discharge_followup_call_duration", 
    "readmission_bed_reserved"
]]
y = df["readmitted_30d"]

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000))
])

skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(pipe, X, y, cv=skf, scoring="roc_auc")
print(f"Mean ROC-AUC: {scores.mean():.4f}")
```

#### Diagnostic Tasks
1. Identify which specific features in `X` introduce temporal target leakage.
2. Explain why features collected after discharge invalidate the model's operational utility.
3. Write the corrected feature selection code.

#### Diagnostic Breakdown & Root Cause
- **Lines Causing Bug**: Including `"post_discharge_followup_call_duration"` and `"readmission_bed_reserved"` in the predictor matrix `X`.
- **Root Cause**: The prediction must be made at discharge time (`t_discharge`) to decide whether to assign home health care. Follow-up calls happen days *after* discharge, and reserving a readmission bed only occurs *after* a relapse. These features are direct chronological consequences of the readmission event (`y`), not predictors.
- **Production Consequence**: At discharge time, these columns are empty (null). The model cannot make predictions in real-time workflows.

#### Corrected Code
```python
# Select STRICTLY pre-discharge features available at the moment of decision
X_clean = df[[
    "age", 
    "length_of_stay"
]]
y = df["readmitted_30d"]

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000, random_state=42))
])

skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(pipe, X_clean, y, cv=skf, scoring="roc_auc")
print(f"Realistic Clinical ROC-AUC: {scores.mean():.4f}")
```

---

### Bug 03: Test-Set Peeking — Hyperparameter Tuning Directly on Final Holdout

#### Reported Symptom
An applied engineer tunes the regularization strength `C` of a Logistic Regression model by repeatedly checking accuracy on `X_test` in a for-loop. The engineer reports 89.5% accuracy to leadership, but when deployed on subsequent live cohorts, the model achieves only 73.1%.

#### Buggy Code
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

best_c = None
best_test_score = 0.0

# Tuning C by repeatedly peeking at X_test
for c in [0.001, 0.01, 0.1, 1.0, 10.0, 100.0]:
    pipe = Pipeline([
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(C=c, max_iter=1000))
    ])
    pipe.fit(X_train, y_train)
    score = pipe.score(X_test, y_test)
    if score > best_test_score:
        best_test_score = score
        best_c = c

print(f"Optimal C: {best_c}, Reported Test Score: {best_test_score:.4f}")
```

#### Diagnostic Tasks
1. Explain how evaluating candidate hyperparameters against `X_test` turns the test partition into a training signal.
2. Identify why `best_test_score` suffers from selection bias.
3. Provide a corrected implementation using `GridSearchCV` on the training partition.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `score = pipe.score(X_test, y_test)` inside the hyperparameter tuning loop.
- **Root Cause**: The test set is evaluated 6 separate times. Choosing `best_c` based on maximum test accuracy optimizes `C` specifically for the noise in that specific test partition. The test set is no longer an independent holdout; it has been used for model selection.
- **Production Consequence**: The reported 89.5% score is overfitted to the test split.

#### Corrected Code
```python
from sklearn.model_selection import GridSearchCV, StratifiedKFold

# Tune C strictly on X_train using 5-fold cross-validation
param_grid = {"model__C": [0.001, 0.01, 0.1, 1.0, 10.0, 100.0]}
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(max_iter=1000, random_state=42))
])

search = GridSearchCV(pipe, param_grid=param_grid, cv=skf, scoring="accuracy", refit=True)
search.fit(X_train, y_train)

# Touch X_test EXACTLY ONCE with the refitted best estimator
final_test_score = search.best_estimator_.score(X_test, y_test)
print(f"Unbiased Best C: {search.best_params_['model__C']}")
print(f"Cross-Validation Score: {search.best_score_:.4f}")
print(f"True Holdout Test Score: {final_test_score:.4f}")
```

---

### Bug 04: Plain KFold on Severe Class Imbalance — Empty Minority Test Folds

#### Reported Symptom
An analyst runs 5-fold cross-validation on an imbalanced customer loan dataset (5% default rate). On Fold 3, the scoring function throws a `ZeroDivisionError` or outputs 0.0 F1-score, and metric variance across folds is wildly erratic.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import KFold, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

# df contains 100 rows with only 5 defaulters (5% positive class)
X = df[["income", "credit_score", "loan_amount"]]
y = df["defaulted"]

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression())
])

# Plain KFold without stratification
kf = KFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(pipe, X, y, cv=kf, scoring="f1")
print("Fold F1 Scores:", scores)
```

#### Diagnostic Tasks
1. Explain why plain `KFold` fails when the minority class count is small.
2. Calculate the expected number of defaulters per 20-sample fold and the probability of a fold receiving zero defaulters.
3. Provide the corrected code replacing `KFold` with `StratifiedKFold`.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `kf = KFold(n_splits=5, shuffle=True, random_state=42)`.
- **Root Cause**: Plain `KFold` slices randomly without inspecting `y`. With only 5 positive rows across 100 samples, random slicing frequently places 0 positive samples into one fold and 3 into another. When a fold contains 0 true positives, F1-score (`2·TP / (2·TP + FP + FN)`) is completely degenerate.
- **Production Consequence**: The cross-validation metric is mathematically invalid and untrustworthy.

#### Corrected Code
```python
from sklearn.model_selection import StratifiedKFold

# StratifiedKFold forces exactly 1 defaulter into every 20-sample fold
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(pipe, X, y, cv=skf, scoring="f1")
print("Stable Stratified Fold F1 Scores:", scores)
```

---

### Bug 05: Sorted Dataset Split Failure — Missing `shuffle=True` in StratifiedKFold

#### Reported Symptom
A machine learning engineer evaluates a medical diagnosis classifier using `StratifiedKFold`. Individual fold scores return `0.0` or completely crash, and the mean accuracy is lower than a random coin toss, despite using a high-capacity model.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.ensemble import RandomForestClassifier

# Dataset is sorted: all Benign patients first, all Malignant patients second
df = pd.read_csv("sorted_patients.csv")
X = df.drop(columns=["diagnosis"])
y = df["diagnosis"]

# Missing shuffle=True! Scikit-Learn defaults to shuffle=False
skf = StratifiedKFold(n_splits=5)
scores = cross_val_score(RandomForestClassifier(random_state=42), X, y, cv=skf)
print("Fold Scores:", scores)
```

#### Diagnostic Tasks
1. Identify the default value of `shuffle` in Scikit-Learn's `StratifiedKFold`.
2. Explain what happens to contiguous fold partitions when `shuffle=False` is applied to sorted data.
3. Correct the instantiation to ensure proper randomized fold allocation.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `skf = StratifiedKFold(n_splits=5)`.
- **Root Cause**: Scikit-Learn defaults to `shuffle=False`. While `StratifiedKFold` attempts to maintain class ratios, omitting `shuffle=True` on sorted or structured data takes contiguous index blocks within each class. If patients are ordered by severity, clinic, or date, non-shuffled folds create severe sub-distribution shifts between training and validation partitions.
- **Session 23 Verification**: Question 4 of [test_objective/test.md](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage/test_objective/test.md) explicitly warns that `shuffle=True` must be explicitly declared.

#### Corrected Code
```python
# Explicitly set shuffle=True and freeze seed with random_state=42
skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(RandomForestClassifier(random_state=42), X, y, cv=skf)
print("Corrected Fold Scores:", scores)
```

---

### Bug 06: Synthetic Twin Contamination — Global SMOTE Oversampling Before Splitting

#### Reported Symptom
A fraud analytics team reports 99.8% test accuracy and 0.99 F1-score in their Jupyter notebook using `SMOTE`. When deployed into production payment gateways, the model catches less than 20% of fraudulent transactions and triggers massive false alarms.

#### Buggy Code
```python
import pandas as pd
from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("credit_card_fraud.csv")
X = df.drop(columns=["is_fraud"])
y = df["is_fraud"]

# Running SMOTE globally on all data before splitting!
smote = SMOTE(random_state=42)
X_resampled, y_resampled = smote.fit_resample(X, y)

# Splitting the already-oversampled data
X_train, X_test, y_train, y_test = train_test_split(
    X_resampled, y_resampled, test_size=0.2, random_state=42
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
print(f"Deceptive Test Score: {model.score(X_test, y_test):.4f}")
```

#### Diagnostic Tasks
1. Explain how global `SMOTE` creates synthetic twin leakage across the train-test boundary.
2. Explain why evaluating on an oversampled `y_test` distorts real-world performance metrics.
3. Write the corrected implementation using `imblearn.pipeline.Pipeline`.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `X_resampled, y_resampled = smote.fit_resample(X, y)`.
- **Root Cause**: `SMOTE` generates synthetic points by interpolating between nearest neighbors. When run globally, synthetic training samples are generated directly from test samples. The model memorizes these interpolated coordinates. Furthermore, `y_test` is artificially balanced to 50% fraud, hiding how the model performs on real 99:1 production data.
- **Production Consequence**: Production data contains zero synthetic points and has an extreme 1% base rate, causing precision to collapse.

#### Corrected Code
```python
from imblearn.pipeline import Pipeline as ImbPipeline
from imblearn.over_sampling import SMOTE
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Split RAW data first; test set must remain 100% natural and un-resampled
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Place SMOTE strictly inside the pipeline; it will fit ONLY on training folds
pipeline = ImbPipeline([
    ("scaler", StandardScaler()),
    ("smote", SMOTE(random_state=42)),
    ("model", LogisticRegression(max_iter=1000, random_state=42))
])

pipeline.fit(X_train, y_train)
print(f"Honest Test Score on Natural Data: {pipeline.score(X_test, y_test):.4f}")
```

---

### Bug 07: Temporal Shuffling — Autoregressive Future-Peeking in Time-Series Predictions

#### Reported Symptom
A telecommunications engineer builds a model to predict customer churn for the upcoming month. An 80:20 random train-test split yields 95.1% accuracy. In production, the model fails to predict churn accurately ahead of time.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("telecom_monthly_churn.csv") # Indexed by month: Jan 2024 to Dec 2025
X = df.drop(columns=["customer_id", "churn_next_month"])
y = df["churn_next_month"]

# Random shuffling across time!
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=True, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print(f"Shuffled Test Accuracy: {model.score(X_test, y_test):.4f}")
```

#### Diagnostic Tasks
1. Explain why `shuffle=True` introduces temporal data leakage in customer behavioral sequences.
2. Describe the difference between interpolation and extrapolation in time-dependent problems.
3. Write a corrected chronological splitting routine.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `train_test_split(X, y, test_size=0.2, shuffle=True, random_state=42)`.
- **Root Cause**: Random shuffling takes records from future dates (e.g., November 2025) and places them in the training set to predict past records (e.g., March 2025). The model interpolates between known future macroeconomic and seasonal trends.
- **Production Consequence**: Real-time deployment requires predicting into the unknown future. The model cannot interpolate backwards in production.

#### Corrected Code
```python
# Sort by timestamp column and partition chronologically without shuffling
df_sorted = df.sort_values(by="record_date").reset_index(drop=True)
split_idx = int(len(df_sorted) * 0.8)

train_df = df_sorted.iloc[:split_idx]
test_df = df_sorted.iloc[split_idx:]

X_train = train_df.drop(columns=["customer_id", "record_date", "churn_next_month"])
y_train = train_df["churn_next_month"]
X_test = test_df.drop(columns=["customer_id", "record_date", "churn_next_month"])
y_test = test_df["churn_next_month"]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print(f"Chronological Out-of-Time Accuracy: {model.score(X_test, y_test):.4f}")
```

---

### Bug 08: Refitting Transformers on Test Data — Inconsistent Normalization Coordinates

#### Reported Symptom
An ML engineer writes custom evaluation code. The training accuracy is 91% and the reported test accuracy is 89%. However, when a single test sample is predicted individually in the production API, the predicted class flips completely.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# Slicing raw splits
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
# Correctly fitting on train
X_train_scaled = scaler.fit_transform(X_train)

# BUG: Refitting a scaler on the test data!
X_test_scaled = scaler.fit_transform(X_test)

model = LogisticRegression()
model.fit(X_train_scaled, y_train)
print("Accuracy:", model.score(X_test_scaled, y_test))
```

#### Diagnostic Tasks
1. Identify why calling `scaler.fit_transform(X_test)` is a critical methodological error.
2. Explain how calculating new normalization constants on test data alters feature coordinate meanings.
3. Write the corrected code calling `.transform()`.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `X_test_scaled = scaler.fit_transform(X_test)`.
- **Root Cause**: Calling `.fit_transform()` recalculates `mean_` and `var_` using the test partition. If the test mean of income is $65,000 but the training mean was $45,000, a value of $55,000 will have a negative scaled value in testing, but would have had a positive scaled value in training. The model's weights multiply coordinate values with conflicting physical interpretations.
- **Session 23 Verification**: Test Objective #3 explicitly states: *"refitting the scaler on the validation set alone would compute a new mean and standard deviation that the trained model never saw during fitting."*

#### Corrected Code
```python
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)

# Call transform() strictly; apply saved training statistics (mean_, var_)
X_test_scaled = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train_scaled, y_train)
print("Honest Accuracy:", model.score(X_test_scaled, y_test))
```

---

### Bug 09: Broken Pipeline Serialization — Pickling the Raw Estimator Without the Scaler

#### Reported Symptom
A backend developer deploys a trained model to production using `joblib`. When live users submit requests (e.g., annual income = 85000, age = 34), the model outputs nonsensical probabilities and flags almost every applicant as fraudulent.

#### Buggy Code
```python
import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression())
])
pipe.fit(X_train, y_train)

# BUG: Extracting and dumping ONLY the model step!
joblib.dump(pipe.named_steps["classifier"], "production_model.pkl")

# In production server:
loaded_model = joblib.load("production_model.pkl")
# Raw unscaled applicant data is passed directly into the model!
pred = loaded_model.predict(raw_applicant_features)
```

#### Diagnostic Tasks
1. Identify why dumping only `pipe.named_steps['classifier']` breaks production inference.
2. Explain what happens when raw income values in the tens of thousands are passed to an estimator trained on standardized values centered at zero.
3. Write the corrected serialization and inference code saving the unified pipeline.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `joblib.dump(pipe.named_steps["classifier"], "production_model.pkl")`.
- **Root Cause**: The developer discarded the fitted `StandardScaler`. The model coefficients were optimized for features in the range `[-3, +3]`. Passing raw values of $85,000 multiplies the coefficient by 85,000, producing extreme linear scores `z` that saturate the sigmoid at `1.0` or `0.0`.
- **Production Consequence**: Every user receives identical extreme predictions.

#### Corrected Code
```python
# Serialize the ENTIRE pipeline atomically
joblib.dump(pipe, "production_pipeline.pkl")

# In production server:
loaded_pipeline = joblib.load("production_pipeline.pkl")

# Pipeline automatically scales raw inputs with training statistics before prediction!
pred = loaded_pipeline.predict(raw_applicant_features)
```

---

### Bug 10: 1D Dimensionality Crash on Single-Sample Real-Time Inference

#### Reported Symptom
An ML engineer deploys a model behind a REST API endpoint. When testing batch predictions, everything passes. But when a live front-end sends a single user's prediction payload, the API crashes with `ValueError: Expected 2D array, got 1D array instead`.

#### Buggy Code
```python
import joblib
import pandas as pd

pipeline = joblib.load("model_forest.pkl")

# Incoming JSON payload from web front-end
payload = {"age": 45, "income": 65000, "credit_score": 710, "loan_amount": 20000}

# Extracting values as a 1D flat list
sample = list(payload.values())

# CRASHES with ValueError!
prediction = pipeline.predict(sample)
```

#### Diagnostic Tasks
1. Explain why Scikit-Learn estimators reject 1D vectors for prediction.
2. Identify two ways to format a single sample into a valid 2D matrix (one using pure Python/Pandas, one using `.reshape(1, -1)`).
3. Provide the corrected inference code.

#### Diagnostic Breakdown & Root Cause
- **Line Causing Bug**: `prediction = pipeline.predict(sample)`.
- **Root Cause**: Scikit-Learn matrix operations require shape `(n_samples, n_features)`. Slicing a 1D list or Series provides shape `(n_features,)`. The number of rows is ambiguous.
- **Session 23 Verification**: Section 2 of [23. Model Validation & Leakage_Notes.md](file:///d:/Data/Github/course/sessions/.md/2/23.%20Model%20Validation%20&%20Leakage/23.%20Model%20Validation%20&%20Leakage_Notes.md) explicitly warns: *"when predicting on a single new observation rather than a full test set, the observation must be reshaped into a two-dimensional array, because the model expects a fixed number of feature columns even when only one row is being predicted."*

#### Corrected Code
```python
# Pure Python / Pandas solution: convert dict to a 1-row DataFrame preserving column names
sample_df = pd.DataFrame([payload])
prediction = pipeline.predict(sample_df)
print(f"Predicted Class: {int(prediction[0])}")

# Alternative array solution (without NumPy):
sample_2d = [list(payload.values())] # Nested list creates shape (1, n_features)
prediction_alt = pipeline.predict(sample_2d)
```
