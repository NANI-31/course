# Topic 02: Data Preparation & Preprocessing
## File 07: Scenario-Based & Production Case Questions

> **Curriculum Source**: Grounded strictly in [Session 16: Data Preparation for ML](file:///d:/Data/Github/course/sessions/.md/2/16.%20Data%20Preparation%20for%20ML)  
> **Scope**: Applied business scenarios, real-world data preparation architectures, production deployment constraints, and data pipeline case studies directly derived from Session 16 principles.  
> **Format**: Business Context, Architectural Breakdown, Scikit-Learn Pipeline Code, and Executive Defense.

---

### Scenario 01: E-Commerce Customer Churn Preprocessing Architecture

#### Business Context
A telecommunications provider has 250,000 subscriber records. The data includes:
- Numerical features with missingness and heavy skew: `monthly_bill` (ranges $20 to $1,500), `data_usage_gb` (some nulls), `customer_service_calls`.
- Categorical features: `contract_type` (`["Month-to-Month", "One-Year", "Two-Year"]`), `payment_method` (`["Credit Card", "Electronic Check", "Bank Transfer"]`).
- Target: `churned` (0 = retained, 1 = churned, ~18% positive rate).

#### Architectural Breakdown & Four Building Blocks
1. **Target**: `churned` (binary classification).
2. **Feature Separation**:
   - `numeric_features`: `["monthly_bill", "data_usage_gb", "customer_service_calls"]`.
   - `categorical_features`: `["contract_type", "payment_method"]`.
3. **Preprocessing Protocol**:
   - Numerical Lane: `SimpleImputer(strategy='median')` -> `StandardScaler()`.
   - Categorical Lane: `SimpleImputer(strategy='most_frequent')` -> `OneHotEncoder(handle_unknown='ignore')`.
   - Column Routing: Combined via `ColumnTransformer(remainder='drop')`.
4. **Leakage Firewall**: Train-test split with `stratify=y` performed before fitting preprocessor.

#### Scikit-Learn Production Pipeline
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression

# 1. Split first
X = df.drop(columns=["customer_id", "churned"])
y = df["churned"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 2. Build sub-pipelines
num_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

cat_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(sparse_output=False, handle_unknown="ignore"))
])

# 3. Combine in ColumnTransformer
preprocessor = ColumnTransformer(transformers=[
    ("num", num_pipeline, ["monthly_bill", "data_usage_gb", "customer_service_calls"]),
    ("cat", cat_pipeline, ["contract_type", "payment_method"])
])

# 4. Atomic Full Pipeline
full_model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression())
])

full_model.fit(X_train, y_train)
print("Test Score:", full_model.score(X_test, y_test))
```

#### Executive Defense
Wrapping preprocessing and classification into a single `Pipeline` guarantees zero data leakage during evaluation and allows exporting the entire workflow as a single `joblib` file. Novel payment methods in production are safely handled via `handle_unknown='ignore'`.

---

### Scenario 02: Credit Risk Underwriting with Extreme Income Outliers

#### Business Context
A digital lending fintech evaluates loan applicants. The applicant table contains:
- `annual_income`: Highly right-skewed with missing entries. 95% of applicants earn between $25,000 and $90,000, but a few high-net-worth outliers earn $5,000,000+.
- `employment_type`: Qualitative categories `["Salaried", "Self-Employed", "Business", "Student"]` with 3% missing values.
- Target: `loan_default` (0 = repaid, 1 = defaulted).

#### Architectural Breakdown & Decisions
1. **Imputation Choice**: Mean imputation would artificially inflate missing applicant incomes to over $150,000 due to multi-million dollar outliers, approving high-risk loans. Median imputation is mandatory.
2. **Scaling Choice**: `StandardScaler` is selected over `MinMaxScaler` because `MinMaxScaler` would compress 95% of normal applicants into `[0.0, 0.01]`.
3. **Categorical Handling**: Most-frequent imputation fills missing employment with mode (`"Salaried"`), followed by `OneHotEncoder`.

#### Production Implementation
```python
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

num_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="median")), # Outlier-resistant
    ("scaler", StandardScaler())
])

cat_pipe = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(sparse_output=False, handle_unknown="ignore"))
])

credit_preprocessor = ColumnTransformer(transformers=[
    ("num", num_pipe, ["annual_income", "debt_amount"]),
    ("cat", cat_pipe, ["employment_type"])
])
```

---

### Scenario 03: High-Cardinality Geographic Fraud Detection

#### Business Context
A payments gateway processes card transactions across 1,500 distinct merchant cities (`merchant_city`).
- Categorical cardinality: 1,500 unique cities.
- Training volume: 2,000,000 transactions.
- Running standard `OneHotEncoder(sparse_output=False)` produces an out-of-memory crash.

#### Architectural Breakdown & Decisions
1. **The Memory Trap**: $2,000,000 	imes 1,500 	imes 8 	ext{ bytes} pprox 24 	ext{ Gigabytes}$ in dense memory.
2. **Optimization Protocol**:
   - Enable `sparse_output=True` in `OneHotEncoder`.
   - Filter low-frequency cities: Group cities with frequency $< 100$ transactions into a single `"Other"` bucket prior to encoding.
   - Or utilize target/frequency encoding if tree models are used.

#### Production Implementation
```python
# Group low-frequency categories into 'Other'
top_cities = train_df["merchant_city"].value_counts()[lambda x: x >= 100].index
train_df["merchant_city_curated"] = train_df["merchant_city"].apply(
    lambda c: c if c in top_cities else "Other"
)

# Encode with sparse matrix output to preserve RAM
from sklearn.preprocessing import OneHotEncoder
sparse_encoder = OneHotEncoder(sparse_output=True, handle_unknown="ignore")
X_sparse = sparse_encoder.fit_transform(train_df[["merchant_city_curated"]])
print("Sparse RAM usage (MB):", X_sparse.data.nbytes / (1024 * 1024))
```

---

### Scenario 04: Healthcare Diagnostics with 98:2 Severe Class Imbalance

#### Business Context
A hospital develops an early warning ML model for sepsis detection in ICU patients.
- Total samples: 50,000 patient records.
- Class balance: 49,000 negative (`0`), 1,000 positive sepsis cases (`1`) — a 98:2 imbalance.
- Predicting majority class yields 98% accuracy but 0% recall, causing patient mortality.

#### Architectural Protocol
1. **Partitioning**: Stratified train-test split (`test_size=0.20`, `stratify=y`).
   - `X_train`: 39,200 negative, 800 positive.
   - `X_test`: 9,800 negative, 200 positive.
2. **Preprocessing**: Apply `ColumnTransformer` (median imputation + scaling) to `X_train`.
3. **Resampling**: Apply `SMOTE` strictly to `(X_train_prep, y_train)` to balance training to 39,200 negatives and 39,200 positives.
4. **Evaluation**: Evaluate model on untouched `(X_test_prep, y_test)` using PR-AUC and Recall.

#### Production Implementation
```python
from imblearn.over_sampling import SMOTE
from sklearn.metrics import classification_report

# 1. Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# 2. Preprocess
X_tr_prep = preprocessor.fit_transform(X_train)
X_te_prep = preprocessor.transform(X_test)

# 3. Resample training data ONLY
smote = SMOTE(random_state=42)
X_tr_res, y_tr_res = smote.fit_resample(X_tr_prep, y_train)

# 4. Train & Evaluate
classifier.fit(X_tr_res, y_tr_res)
y_pred = classifier.predict(X_te_prep)
print(classification_report(y_test, y_pred))
```

---

### Scenario 05: SaaS Subscription Renewal with Timestamp Feature Engineering

#### Business Context
A B2B SaaS platform predicts account contract renewals. Raw data contains:
- `signup_date`: String timestamp `"2022-03-15"`.
- `last_login_date`: String timestamp `"2024-05-20"`.
- Raw timestamps cannot be multiplied by model weights.

#### Architectural Protocol
1. Feature Engineering:
   - `tenure_days = (reference_date - signup_date).dt.days`
   - `inactivity_days = (reference_date - last_login_date).dt.days`
2. Drop raw timestamp strings to prevent pipeline errors.
3. Pass continuous derived integer features to `numeric_pipeline`.

---

### Scenario 06: Multi-Branch Column Routing for Mixed-Type IoT Telemetry

#### Business Context
An industrial manufacturing plant collects IoT telemetry from 10,000 machine sensors:
- Temperature and vibration: Continuous floats with sensor dropout (missing entries).
- Firmware version: Nominal string `"v2.4.1"`.
- Machine status: Ordinal ranking `["Normal", "Warning", "Critical"]`.

#### Architectural Protocol
Construct a 3-branch `ColumnTransformer`:
1. Branch 1 (Continuous): Median imputer + `StandardScaler`.
2. Branch 2 (Nominal): Mode imputer + `OneHotEncoder(handle_unknown='ignore')`.
3. Branch 3 (Ordinal): `OrdinalEncoder(categories=[["Normal", "Warning", "Critical"]])`.

---

### Scenario 07: Online Real-Time Inference with Serialized `joblib` Pipeline

#### Business Context
A fintech payments team serves real-time fraud predictions at 2,000 queries per second (QPS). The model requires sub-15ms p99 latency.

#### Architectural Protocol
1. Serialize the unified `Pipeline(preprocessor, model)` into a single binary artifact using `joblib.dump(pipeline, "fraud_pipeline.joblib", compress=3)`.
2. Load once into container memory at server startup via `joblib.load()`.
3. Incoming single-row JSON payloads are converted to a 1-row DataFrame and passed to `pipeline.predict_proba(df_row)` without separate manual preprocessing steps.

---

### Scenario 08: Zero-Leakage K-Fold Cross-Validation for Medical Trial Data

#### Business Context
A clinical research organization validates an oncology drug response model across 500 patient records. To achieve FDA compliance, zero data leakage between validation folds is permissible.

#### Architectural Protocol
Never scale data globally before cross-validation. Wrap `ColumnTransformer` and the classifier inside a Scikit-Learn `Pipeline` and pass the pipeline into `cross_val_score(pipeline, X, y, cv=5)`. Scikit-Learn guarantees that in every fold iteration, the median and scaler parameters are recomputed strictly on the 4 sub-training folds.

---

### Scenario 09: Handling Drifting Categories in Dynamic Retail Marketing

#### Business Context
A retail fashion marketplace adds new seasonal categories (e.g. `"Summer_Gala_2026"`) every month. Deployed models must not crash when encountering newly introduced campaign tags.

#### Architectural Protocol
Configure `OneHotEncoder(handle_unknown='ignore', sparse_output=False)`. When novel seasonal categories appear during online inference, the encoder automatically assigns an all-zero vector, ensuring continuous uptime while scheduling scheduled model retraining.

---

### Scenario 10: End-to-End Enterprise Preprocessing Pipeline Architecture

#### Business Context
A multinational bank designs its enterprise tabular ML template for 100+ applied machine learning projects.

#### Architectural Blueprint
1. **Module 1**: Data Ingestion & Sanitization (drop primary keys, separate `X` and `y`).
2. **Module 2**: Holdout Partitioning (`test_size=0.20`, `stratify=y`, fixed seed).
3. **Module 3**: Feature Engineering (domain ratios, date differences).
4. **Module 4**: Dual-Lane `ColumnTransformer` with `remainder='passthrough'`.
5. **Module 5**: Post-split Training SMOTE (if class imbalance $> 90:10$).
6. **Module 6**: Atomic Pipeline Serialization with `joblib`.
