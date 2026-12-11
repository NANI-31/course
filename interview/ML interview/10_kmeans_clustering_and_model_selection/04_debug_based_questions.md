# Topic 10: K-Means Clustering, Model Selection & Interpretability
## File 04: Diagnostic & Bug Fixing Challenges

> **Curriculum Source**: Grounded strictly in [Session 24.2: Clustering (Part 2)](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering) and [Session 24.1](file:///d:/Data/Github/course/sessions/.md/2/24.1%20Clustering,%20Model%20Selection%20&%20Explainability)  
> **Orientation**: Diagnostic debugging of silent preprocessing bugs, scale neglect, metric misinterpretations, and pipeline leakages.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Phase 1 (Reported Symptoms, Buggy Scripts, and Diagnostic Tasks).

---

### Challenge 01: The Unscaled Distance Swamping Bug

#### Reported Symptom
A junior engineer clusters customer data with `annual_spend` (₹10,000–₹60,000) and `loyalty_years` (1–8). When plotting the resulting 3 clusters, the clusters divide horizontally into three clean spend brackets, but the `loyalty_years` feature appears to have had zero influence on the cluster assignments.

#### Buggy Code
```python
import pandas as pd
from sklearn.cluster import KMeans

# Raw customer segmentation data
df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend", "loyalty_years"]]

# BUG: Fitting directly on unscaled features
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X)
```

#### Diagnostic Tasks
1. Identify the root cause of why `loyalty_years` had virtually zero influence on the resulting clusters.
2. What happens mathematically inside Euclidean distance when one feature is orders of magnitude larger than another?
3. Provide the corrected Scikit-Learn preprocessing code using `StandardScaler`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Features were passed into `KMeans` without prior normalization. `annual_spend` spans `10,000` to `60,000` (variance on the order of `10^8`), while `loyalty_years` spans `1` to `8` (variance on the order of `10^1`).
2. **Mathematical Mechanism**: Because Euclidean distance calculates `(spend_1 - spend_2)² + (loyalty_1 - loyalty_2)²`, the squared difference in spend is millions of times larger than loyalty. K-Means optimizes centroids solely along the spend axis, producing horizontal slices that completely ignore loyalty years.
3. **The Fix**: Apply `StandardScaler` to bring all features to zero mean and unit variance before fitting.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend", "loyalty_years"]]

# FIX: Standardize features prior to distance-based clustering
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)
```

---

### Challenge 02: The Erroneous Train-Test Split on Unsupervised Data

#### Reported Symptom
A developer automatically inserts a `train_test_split` before running K-Means, fits on `X_train`, and then attempts to compute an "accuracy score" on `X_test`, resulting in a runtime `ValueError`.

#### Buggy Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score

df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend", "avg_basket_value", "loyalty_years"]]

# BUG: Splitting unsupervised data without target labels
X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

km = KMeans(n_clusters=3, random_state=42, n_init=10)
km.fit(X_train_scaled)

# Developer tries to score accuracy without ground truth
preds = km.predict(X_test_scaled)
# score = accuracy_score(y_test, preds)  # FAILS: y_test does not exist!
```

#### Diagnostic Tasks
1. Explain the fundamental conceptual error in attempting a train-test split and accuracy evaluation in an unsupervised setting.
2. How should all available observations be used when performing exploratory customer segmentation?
3. Provide the corrected script passing the complete scaled dataset `X_scaled` to `fit_predict`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: The developer applied a supervised learning workflow (`train_test_split` and `accuracy_score`) to an unsupervised problem.
2. **Mathematical Mechanism**: Unsupervised clustering has no ground-truth target labels `y`. Splitting the data into train and test sets discards 20% of customer observations that should be used to discover true cluster density. Furthermore, calling `accuracy_score(y_test, preds)` fails with a runtime error because `y_test` does not exist.
3. **The Fix**: Pass the full scaled dataset `X_scaled` into `fit_predict`, evaluate clusters using WCSS and Silhouette score, and profile clusters using `df.groupby("cluster").mean()`.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df = pd.read_csv("customer_segments.csv")
X = df[["annual_spend", "avg_basket_value", "loyalty_years"]]

# FIX: Scale full dataset and fit without train_test_split
X_scaled = StandardScaler().fit_transform(X)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)

# Validate cluster quality using unsupervised metrics
print("Inertia:", round(kmeans.inertia_, 2))
print("Silhouette Score:", round(silhouette_score(X_scaled, df["cluster"]), 3))
```

---

### Challenge 03: The Unencoded Categorical Column Runtime Error

#### Reported Symptom
A pipeline attempts to pass a customer dataset containing `contract_type` (strings: "month-to-month", "one-year", "two-year") directly into `StandardScaler`, crashing with `ValueError: could not convert string to float`.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("customer_data.csv")
# Features include string categoricals and numeric features
X = df[["contract_type", "monthly_spend", "tenure_months"]]

# BUG: StandardScaler cannot parse raw string objects
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3, random_state=42)
kmeans.fit(X_scaled)
```

#### Diagnostic Tasks
1. Pinpoint why `StandardScaler` throws a runtime `ValueError` on raw string columns.
2. Explain why categorical columns must be one-hot encoded rather than label-encoded for distance-based clustering.
3. Write the corrected code using `ColumnTransformer` with `OneHotEncoder` and `StandardScaler`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Passing raw string columns (`"contract_type"`) directly into `StandardScaler`. `StandardScaler` executes `(x - μ) / σ`, which cannot perform arithmetic operations on Python string objects.
2. **Encoding Strategy**: Categorical features must be encoded via `OneHotEncoder(drop="if_binary")` so that nominal categories are represented as orthogonal binary vectors. Label encoding must NOT be used because it imposes false ordinal distance.
3. **The Fix**: Use Scikit-Learn's `ColumnTransformer` to route categorical columns to `OneHotEncoder` and numerical columns to `StandardScaler`.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("customer_data.csv")
X = df[["contract_type", "monthly_spend", "tenure_months"]]

# FIX: Route columns to proper transformers using ColumnTransformer
preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), ["contract_type"]),
    ("num", StandardScaler(), ["monthly_spend", "tenure_months"])
])

X_processed = preprocessor.fit_transform(X)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_processed)
```

---

### Challenge 04: The Global Minimum WCSS Fallacy

#### Reported Symptom
An automated script designed to find the "best" K simply selects the K that yields the lowest `inertia_`. The script always chooses the maximum K tested (`K = 10`), creating tiny, non-generalizable clusters.

#### Buggy Code
```python
import pandas as pd
from sklearn.cluster import KMeans

X_scaled = pd.read_csv("scaled_data.csv")

inertias = {}
for k in range(2, 11):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    inertias[k] = km.inertia_

# BUG: Blindly minimizing inertia selects K=10 every time
best_k = min(inertias, key=inertias.get)
print("Optimal K chosen:", best_k)
```

#### Diagnostic Tasks
1. Explain mathematically why `inertia_` (WCSS) strictly decreases as K increases.
2. What degenerate clustering solution would occur if K were allowed to equal the sample size `n`?
3. Explain how the script should be modified to inspect the rate of change (the elbow point) rather than selecting the global minimum.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: The script treats WCSS (inertia) as a standard error loss function to be minimized (`min(inertias)`).
2. **Mathematical Mechanism**: As K increases, centroids move closer to individual data points. At `K = n`, each point is its own centroid, and `inertia = 0`. Direct minimization of inertia is mathematically guaranteed to select the largest K tested.
3. **The Fix**: Plot WCSS vs K to identify the "elbow point" (the inflection where marginal variance reduction sharply flattens), and combine with silhouette scores and cluster profiling.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X_scaled = pd.read_csv("scaled_data.csv")

metrics = []
for k in range(2, 8):
    km = KMeans(n_clusters=k, random_state=42, n_init=10).fit(X_scaled)
    sil = silhouette_score(X_scaled, km.labels_)
    metrics.append({"K": k, "WCSS": round(km.inertia_, 2), "Silhouette": round(sil, 3)})

# FIX: Print comparison table to evaluate the elbow bend rather than blind minimization
metrics_df = pd.DataFrame(metrics)
print(metrics_df)
```

---

### Challenge 05: Data Leakage via Pre-Split Feature Scaling in Supervised Benchmarking

#### Reported Symptom
In the supervised churn comparison experiment, an engineer scales the feature matrix `X` before performing `train_test_split`. Test set statistics leak into the training features, leading to over-optimistic validation metrics.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("customer_churn.csv")
X = df[["monthly_spend", "tenure_months", "support_tickets"]]
y = df["churn"]

# BUG: Fitting scaler on full dataset prior to train_test_split leaks test distribution
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.25, random_state=42, stratify=y
)

model = LogisticRegression()
model.fit(X_train, y_train)
```

#### Diagnostic Tasks
1. Explain how `scaler.fit_transform(X)` prior to `train_test_split` causes data leakage.
2. Why is this leakage particularly damaging if the test set distribution has extreme values?
3. Provide the corrected code using `train_test_split` first, followed by `scaler.fit_transform` on train and `scaler.transform` on test, or wrapping the scaler inside a Scikit-Learn `Pipeline`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Calling `scaler.fit_transform(X)` before `train_test_split` causes severe data leakage.
2. **Mathematical Mechanism**: `StandardScaler.fit` calculates the global mean `μ` and standard deviation `σ` across all rows. Computing these on the entire dataset incorporates test set distributions and outlier bounds into the training feature scaling, invalidating independent test set evaluation.
3. **The Fix**: Split the data into train and test sets *first*, then fit the scaler *only* on `X_train`, and use `transform` on `X_test` (or wrap inside a `Pipeline`).

#### Corrected Production Code
```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("customer_churn.csv")
X = df[["monthly_spend", "tenure_months", "support_tickets"]]
y = df["churn"]

# FIX: Split data FIRST before applying any transformations
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Encapsulate in Pipeline to guarantee zero leakage during cross-validation & test
pipe = Pipeline([
    ("scaler", StandardScaler()),
    ("model", LogisticRegression(random_state=42))
])

pipe.fit(X_train, y_train)
print("Leakage-free Test Score:", round(pipe.score(X_test, y_test), 3))
```

---

### Challenge 06: Unscaled Features in Logistic Regression Pipeline Causing Distorted Coefficients

#### Reported Symptom
A data science team trains Logistic Regression and Random Forest on churn data. To save code, they pass unscaled numeric features (`tenure_months` from 1–72, `support_tickets` from 0–10) into both models. The Logistic Regression model converges poorly and its coefficients cannot be compared to determine feature importance.

#### Buggy Code
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("customer_churn.csv")
X = df[["contract_type", "tenure_months", "support_tickets"]]
y = df["churn"]

# BUG: Remainder passthrough leaves numeric features unscaled for Logistic Regression
pre_unscaled = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), ["contract_type"])
], remainder="passthrough")

pipe = Pipeline([
    ("pre", pre_unscaled),
    ("model", LogisticRegression(max_iter=100))
])
pipe.fit(X, y)
```

#### Diagnostic Tasks
1. Why does Logistic Regression fail to yield actionable feature importance rankings when numeric predictors have vastly different scales?
2. Why can Tree-based models safely use `pre_unscaled` while Logistic Regression cannot?
3. Provide the corrected `ColumnTransformer` that adds `StandardScaler()` for numeric features in the Logistic Regression pipeline.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Omitting `StandardScaler` for Logistic Regression in the preprocessor. Logistic Regression optimizes weights using gradient-based solvers whose parameter updates depend on feature scale. Furthermore, unscaled features prevent comparing coefficient magnitudes to rank feature importance.
2. **Model Family Distinction**: Decision Trees split on rank-invariant thresholds (`tenure <= 28.5`) and do not require scaling. Logistic Regression coefficients require a common scale so that a 1-unit shift represents 1 standard deviation across all predictors.
3. **The Fix**: Build two separate preprocessors: `pre_scaled` for Logistic Regression and `pre_plain` for tree models.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("customer_churn.csv")
X = df[["contract_type", "tenure_months", "support_tickets"]]
y = df["churn"]

# FIX: Apply StandardScaler to numeric features for Logistic Regression
pre_scaled = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), ["contract_type"]),
    ("num", StandardScaler(), ["tenure_months", "support_tickets"])
])

logreg_pipe = Pipeline([
    ("pre", pre_scaled),
    ("model", LogisticRegression(max_iter=1000, random_state=42))
])
logreg_pipe.fit(X, y)
```

---

### Challenge 07: Redundant Dummy Variable Collinearity in Binary Features

#### Reported Symptom
An analyst one-hot encodes a binary flag `used_mobile_app` ("yes"/"no") without dropping the reference category. When inspecting Logistic Regression coefficients, `used_mobile_app_yes` and `used_mobile_app_no` produce opposite mirrored coefficients, introducing redundant multicollinearity into the model.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

df = pd.DataFrame({"used_mobile_app": ["yes", "no", "yes", "yes", "no"]})

# BUG: Default OneHotEncoder keeps both columns for a binary feature
ohe = OneHotEncoder()
encoded_arr = ohe.fit_transform(df[["used_mobile_app"]]).toarray()
print("Encoded column count:", encoded_arr.shape[1])
# Outputs 2 columns: ['used_mobile_app_no', 'used_mobile_app_yes']
```

#### Diagnostic Tasks
1. Why is retaining two dummy columns for a binary feature mathematically redundant and potentially problematic for linear models?
2. What specific parameter setting in Scikit-Learn's `OneHotEncoder` resolves this issue?
3. Show how `OneHotEncoder(drop="if_binary")` correctly handles binary columns while retaining all levels for 3-class nominal features.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Using default `OneHotEncoder()` without `drop="if_binary"` on a two-class variable.
2. **Mathematical Mechanism**: `used_mobile_app` has two levels: `yes` and `no`. Keeping both generates two columns where `no = 1 - yes`. In linear models with an intercept, these columns are perfectly collinear (`correlation = -1.0`), creating rank deficiency in the design matrix and unstable coefficients.
3. **The Fix**: Initialize `OneHotEncoder(drop="if_binary")`. It drops one column for binary features while preserving all dummy columns for multi-class features.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

df = pd.DataFrame({"used_mobile_app": ["yes", "no", "yes", "yes", "no"]})

# FIX: drop="if_binary" keeps exactly 1 column for binary features
ohe = OneHotEncoder(drop="if_binary", sparse_output=False)
encoded_arr = ohe.fit_transform(df[["used_mobile_app"]])

print("Encoded column count:", encoded_arr.shape[1])
# Correctly outputs 1 column: ['used_mobile_app_yes']
```

---

### Challenge 08: Non-Reproducible Clustering Results Due to Missing Random State

#### Reported Symptom
During automated CI/CD pipeline tests, an unsupervised clustering validation script fails intermittently. In 8 out of 10 runs, Cluster 0 contains the high-spending group, but in 2 runs, Cluster 2 contains the high-spending group, breaking downstream automated report generation.

#### Buggy Code
```python
import pandas as pd
from sklearn.cluster import KMeans

X_scaled = pd.read_csv("scaled_customer_features.csv")

# BUG: Missing random_state causes nondeterministic centroid initialization
kmeans = KMeans(n_clusters=3, n_init=10)
labels = kmeans.fit_predict(X_scaled)
```

#### Diagnostic Tasks
1. Why does K-Means produce different cluster index mappings (label switching) when `random_state` is omitted?
2. Does `n_init=10` guarantee deterministic cluster indexing across different Python processes?
3. Provide the corrected initialization fixing `random_state=42`.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Omitting `random_state` in `KMeans`. The random number generator seeds initial centroids using system clock entropy, leading to nondeterministic centroid starting locations.
2. **Label Switching**: While `n_init=10` finds a low-inertia solution, the integer cluster labels (0, 1, 2) can arbitrarily permute between runs (e.g., Run 1 calls the high-spenders Cluster 0; Run 2 calls them Cluster 2).
3. **The Fix**: Set `random_state=42` to ensure 100% deterministic initial seed selection and label assignments across all environments.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.cluster import KMeans

X_scaled = pd.read_csv("scaled_customer_features.csv")

# FIX: Set fixed random_state to guarantee reproducible cluster assignments
kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)
labels = kmeans.fit_predict(X_scaled)
```

---

### Challenge 09: The Blind Silhouette Metric Trap at K=2

#### Reported Symptom
An automated model selection script picks K=2 because its silhouette score (0.564) is higher than K=3 (0.447). However, when the marketing director inspects the two clusters, the top 10% premium VIP spenders are grouped together with middle-class regular shoppers, making targeted marketing impossible.

#### Buggy Code
```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X_scaled = pd.read_csv("scaled_customer_features.csv")

scores = {}
for k in [2, 3, 4]:
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaled)
    scores[k] = silhouette_score(X_scaled, labels)

# BUG: Blindly selecting the highest mathematical silhouette score
best_k = max(scores, key=scores.get)
print("Auto-selected K:", best_k)  # Picks K=2
```

#### Diagnostic Tasks
1. Explain why relying strictly on the highest silhouette score can lead to commercially useless customer segments.
2. How does cluster profiling (`df.groupby("cluster").mean()`) serve as the crucial tiebreaker between K=2 and K=3?
3. Modify the code to print the cluster profiles for both candidate solutions so that business actionability can be audited.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Automated model selection relying solely on the mathematical maximum of the silhouette score.
2. **Commercial Failure**: Silhouette score penalizes cluster overlap and often peaks at K=2 because merging clusters increases inter-cluster distance `b`. However, K=2 merges high-spend luxury customers with mid-tier shoppers, destroying the segmentation granularity needed by the business.
3. **The Fix**: Perform cluster profiling with `df.groupby("cluster").mean()`. Validate whether candidate solutions separate meaningful business metrics, using business actionability as the tiebreaker.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

df_raw = pd.read_csv("customer_segments.csv")
X_scaled = pd.read_csv("scaled_customer_features.csv")
feature_cols = ["annual_spend", "purchase_frequency_per_month", "avg_basket_value", "loyalty_years"]

# FIX: Profile both candidate solutions to evaluate business utility
km2 = KMeans(n_clusters=2, random_state=42, n_init=10).fit(X_scaled)
km3 = KMeans(n_clusters=3, random_state=42, n_init=10).fit(X_scaled)

print("K=2 Profile (Silhouette = 0.564):")
print(df_raw.groupby(km2.labels_)[feature_cols].mean().round(1))

print("\nK=3 Profile (Silhouette = 0.447 - Clear 3-Tier Business Segments):")
print(df_raw.groupby(km3.labels_)[feature_cols].mean().round(1))
```

---

### Challenge 10: Inappropriate Identifier Column Contamination

#### Reported Symptom
An engineer reads `customer_segments.csv` and fits K-Means on all columns, including `customer_id` (numeric IDs: 1001, 1002, ... 1038). The resulting clusters group customers primarily by the date their account was created rather than their purchasing behavior.

#### Buggy Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("customer_segments.csv")

# BUG: customer_id is left in the feature matrix
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)
```

#### Diagnostic Tasks
1. Explain how leaving an arbitrary sequential ID column in the dataset distorts Euclidean distance calculations.
2. Why is identifier dropping a non-negotiable step in both supervised and unsupervised workflows?
3. Provide the corrected code dropping `customer_id` prior to scaling.

#### Diagnostic Breakdown & Root Cause Analysis
1. **Root Cause**: Failing to drop the unique primary key column `customer_id` before scaling and fitting.
2. **Mathematical Mechanism**: `customer_id` is an arbitrary sequential integer (`1001, 1002, ...`). `StandardScaler` standardizes these IDs and K-Means computes squared distances on them, clustering customers based on their account creation date rather than their purchasing behavior.
3. **The Fix**: Detach `customer_id` prior to scaling, fit the model on purely behavioral features, and re-attach cluster labels to the customer records afterward.

#### Corrected Production Code
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("customer_segments.csv")

# FIX: Separate customer_id before preprocessing
customer_ids = df["customer_id"]
X = df.drop(columns=["customer_id"])

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X_scaled)

# Customer ID remains intact for downstream CRM targeting
```
