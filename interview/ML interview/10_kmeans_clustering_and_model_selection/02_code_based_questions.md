# Topic 10: K-Means Clustering, Model Selection & Interpretability
## File 02: Hands-on Scikit-Learn Coding Challenges

> **Curriculum Source**: Grounded strictly in [Session 24.2: Clustering (Part 2)](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering) and [Session 24.1](file:///d:/Data/Github/course/sessions/.md/2/24.1%20Clustering,%20Model%20Selection%20&%20Explainability)  
> **Orientation**: Applied unsupervised data preparation, scaling hygiene, cluster profiling, pipeline comparisons, and model explainability.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Phase 1 (Complete Question Specifications, Function Signatures, Constraints, Starter Templates, and Test Scenarios).

---

### Challenge 01: Preprocessing and Standard Scaling for Unsupervised Clustering

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Feature Scaling & Identifier Dropping |
| **Core Skills** | `pandas.DataFrame.drop`, `sklearn.preprocessing.StandardScaler` |

#### Problem Statement
In [Session 24.2](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering), customer segmentation is performed on `customer_segments.csv` with features `customer_id`, `annual_spend`, `purchase_frequency_per_month`, `avg_basket_value`, and `loyalty_years`. Because clustering algorithms rely directly on Euclidean distance, non-predictive identifiers must be dropped and all feature columns brought to a zero-mean, unit-variance common scale.

Write a function named `prepare_and_scale_clustering_data` that takes a raw customer DataFrame, drops the specified identifier column, and applies `StandardScaler` to return the standardized features along with the fitted scaler.

#### Function Signature
```python
def prepare_and_scale_clustering_data(
    df: pd.DataFrame, 
    id_col: str = "customer_id"
) -> tuple[pd.DataFrame, StandardScaler]:
    ...
```

#### Constraints
1. Do NOT import or use `numpy`.
2. Return a tuple containing:
   - `X_scaled_df`: A `pd.DataFrame` containing the scaled features with original column names and index preserved.
   - `scaler`: The fitted `StandardScaler` instance.
3. The identifier column must not appear in the scaled DataFrame.

#### Starter Template
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler

def prepare_and_scale_clustering_data(
    df: pd.DataFrame, 
    id_col: str = "customer_id"
) -> tuple[pd.DataFrame, StandardScaler]:
    # TODO: Drop identifier column
    # TODO: Initialize and fit_transform StandardScaler
    # TODO: Reconstruct DataFrame preserving column names and index
    # TODO: Return tuple (X_scaled_df, scaler)
    pass
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler

def prepare_and_scale_clustering_data(
    df: pd.DataFrame, 
    id_col: str = "customer_id"
) -> tuple[pd.DataFrame, StandardScaler]:
    # Step 1: Drop non-predictive identifier column if present
    X = df.drop(columns=[id_col]) if id_col in df.columns else df.copy()
    
    # Step 2: Initialize and fit StandardScaler
    scaler = StandardScaler()
    scaled_array = scaler.fit_transform(X)
    
    # Step 3: Reconstruct DataFrame preserving original column names and index
    X_scaled_df = pd.DataFrame(scaled_array, columns=X.columns, index=X.index)
    
    return X_scaled_df, scaler
```

#### Line-by-Line Code Explanation & Mechanics
1. `X = df.drop(columns=[id_col]) if id_col in df.columns else df.copy()`: Safely drops the customer identifier column so arbitrary sequential primary keys do not contaminate distance metrics.
2. `scaler = StandardScaler()`: Instantiates the z-score standardizer.
3. `scaled_array = scaler.fit_transform(X)`: Computes feature means `μ` and standard deviations `σ`, standardizing all features to mean 0 and unit variance 1.
4. `X_scaled_df = pd.DataFrame(scaled_array, columns=X.columns, index=X.index)`: Reconstructs a clean Pandas DataFrame so downstream plotting, cluster profiling, and indexing remain seamless.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    test_df = pd.DataFrame({
        "customer_id": ["C101", "C102", "C103", "C104"],
        "annual_spend": [10000.0, 20000.0, 30000.0, 40000.0],
        "loyalty_years": [1.0, 2.0, 3.0, 4.0]
    })
    
    X_scaled, fitted_scaler = prepare_and_scale_clustering_data(test_df, id_col="customer_id")
    
    assert "customer_id" not in X_scaled.columns, "Identifier column was not dropped!"
    assert list(X_scaled.columns) == ["annual_spend", "loyalty_years"], "Columns mismatched!"
    assert len(X_scaled) == 4, "Row count changed!"
    # Check that scaled mean is approximately 0.0
    for col in X_scaled.columns:
        assert abs(sum(X_scaled[col]) / len(X_scaled)) < 1e-6, f"{col} mean is not centered at 0!"
    print("Challenge 01: All assertions passed successfully.")
```

---

### Challenge 02: Sweeping Within-Cluster Sum of Squares (Inertia) for the Elbow Method

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Elbow Method & WCSS Metric |
| **Core Skills** | `sklearn.cluster.KMeans`, `inertia_`, loop evaluation |

#### Problem Statement
To determine the optimal number of clusters using the Elbow Method, an engineer must fit K-Means across a range of cluster counts (e.g., K = 2 to K = 7) and record the Within-Cluster Sum of Squares (WCSS / `inertia_`) at each step.

Write a function named `compute_wcss_sweep` that iterates through a range of K values, fits a reproducible `KMeans` model (`random_state=42`, `n_init=10`) on the scaled data, and returns a dictionary mapping each `k` to its rounded inertia value.

#### Function Signature
```python
def compute_wcss_sweep(
    X_scaled: pd.DataFrame, 
    k_min: int = 2, 
    k_max: int = 7, 
    random_state: int = 42
) -> dict[int, float]:
    ...
```

#### Constraints
1. Zero NumPy rule.
2. Must use `KMeans(n_clusters=k, random_state=random_state, n_init=10)`.
3. Round all inertia values to 2 decimal places.

#### Starter Template
```python
import pandas as pd
from sklearn.cluster import KMeans

def compute_wcss_sweep(
    X_scaled: pd.DataFrame, 
    k_min: int = 2, 
    k_max: int = 7, 
    random_state: int = 42
) -> dict[int, float]:
    # TODO: Iterate from k_min to k_max (inclusive)
    # TODO: Fit KMeans on X_scaled
    # TODO: Record km.inertia_ rounded to 2 decimal places
    # TODO: Return dictionary {k: inertia}
    pass
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.cluster import KMeans

def compute_wcss_sweep(
    X_scaled: pd.DataFrame, 
    k_min: int = 2, 
    k_max: int = 7, 
    random_state: int = 42
) -> dict[int, float]:
    inertias = {}
    for k in range(k_min, k_max + 1):
        km = KMeans(n_clusters=k, random_state=random_state, n_init=10)
        km.fit(X_scaled)
        inertias[k] = round(float(km.inertia_), 2)
    return inertias
```

#### Line-by-Line Code Explanation & Mechanics
1. `inertias = {}`: Initializes a dictionary to map each cluster count `k` to its within-cluster sum of squares.
2. `for k in range(k_min, k_max + 1)`: Sweeps through candidate K values inclusive of `k_max`.
3. `km = KMeans(n_clusters=k, random_state=random_state, n_init=10)`: Configures the estimator with 10 random restarts to avoid local minima and a fixed seed for exact reproducibility.
4. `km.fit(X_scaled)`: Fits the centroids on the standardized data.
5. `km.inertia_`: Extracts the sum of squared distances to closest centroids, rounded to 2 decimal places.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    X_sample = pd.DataFrame({
        "x1": [1.0, 1.2, 5.0, 5.2, 9.0, 9.2],
        "x2": [1.0, 1.1, 5.0, 5.1, 9.0, 9.1]
    })
    
    wcss_dict = compute_wcss_sweep(X_sample, k_min=2, k_max=4, random_state=42)
    
    assert list(wcss_dict.keys()) == [2, 3, 4], "Keys must match tested k range!"
    # Inertia must decrease monotonically as K increases
    assert wcss_dict[2] >= wcss_dict[3] >= wcss_dict[4], "WCSS must decrease monotonically!"
    assert all(isinstance(val, float) for val in wcss_dict.values()), "Values must be floats!"
    print("Challenge 02: All assertions passed successfully.")
```

---

### Challenge 03: Computing Silhouette Score Sweep for Cluster Separation

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Silhouette Analysis & Validation |
| **Core Skills** | `sklearn.cluster.KMeans`, `sklearn.metrics.silhouette_score` |

#### Problem Statement
Unlike WCSS, which measures internal cluster compactness, the Silhouette Score measures how well-separated clusters are on a scale of -1 to +1.

Write a function named `compute_silhouette_sweep` that fits K-Means across a range of K values, predicts cluster labels, computes the dataset-wide mean `silhouette_score`, and returns a dictionary mapping each `k` to its silhouette score rounded to 3 decimal places.

#### Function Signature
```python
def compute_silhouette_sweep(
    X_scaled: pd.DataFrame, 
    k_min: int = 2, 
    k_max: int = 6, 
    random_state: int = 42
) -> dict[int, float]:
    ...
```

#### Constraints
1. Zero NumPy rule.
2. The minimum `k` must be at least 2 (`k >= 2`), as silhouette score is undefined for K=1.
3. Return `{k: float}` with scores rounded to 3 decimal places.

#### Starter Template
```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def compute_silhouette_sweep(
    X_scaled: pd.DataFrame, 
    k_min: int = 2, 
    k_max: int = 6, 
    random_state: int = 42
) -> dict[int, float]:
    # TODO: Validate k_min >= 2
    # TODO: Iterate through k range
    # TODO: Fit KMeans and compute silhouette_score
    # TODO: Return dictionary {k: round(score, 3)}
    pass
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def compute_silhouette_sweep(
    X_scaled: pd.DataFrame, 
    k_min: int = 2, 
    k_max: int = 6, 
    random_state: int = 42
) -> dict[int, float]:
    if k_min < 2:
        raise ValueError("k_min must be at least 2; silhouette score is undefined for K=1.")
    
    silhouette_dict = {}
    for k in range(k_min, k_max + 1):
        km = KMeans(n_clusters=k, random_state=random_state, n_init=10)
        labels = km.fit_predict(X_scaled)
        score = silhouette_score(X_scaled, labels)
        silhouette_dict[k] = round(float(score), 3)
    
    return silhouette_dict
```

#### Line-by-Line Code Explanation & Mechanics
1. `if k_min < 2: raise ValueError(...)`: Validates that K is at least 2, since calculating inter-cluster neighbor distance `b` requires at least two clusters.
2. `labels = km.fit_predict(X_scaled)`: Computes cluster assignments for all observations in a single pass.
3. `score = silhouette_score(X_scaled, labels)`: Computes the mean `(b - a) / max(a, b)` across all points.
4. `silhouette_dict[k] = round(float(score), 3)`: Records the score bounded within `[-1.0, +1.0]`.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    X_sample = pd.DataFrame({
        "x1": [1.0, 1.1, 10.0, 10.1, 20.0, 20.1],
        "x2": [1.0, 1.2, 10.0, 10.2, 20.0, 20.2]
    })
    
    sil_scores = compute_silhouette_sweep(X_sample, k_min=2, k_max=3, random_state=42)
    
    assert list(sil_scores.keys()) == [2, 3], "Invalid K range in silhouette dict!"
    for score in sil_scores.values():
        assert -1.0 <= score <= 1.0, f"Silhouette score {score} out of bounds [-1, 1]!"
    print("Challenge 03: All assertions passed successfully.")
```

---

### Challenge 04: Business Cluster Profiling via Feature Aggregation

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Junior (L3) |
| **Topic Area** | Post-Clustering Profiling & Business Persona Extraction |
| **Core Skills** | `pandas.DataFrame.groupby`, `mean`, `fit_predict` |

#### Problem Statement
To translate mathematical cluster labels (0, 1, 2) into business personas (e.g., High-Value vs. Budget Shoppers), an applied engineer must append the fitted cluster labels back to the unscaled raw DataFrame and compute the arithmetic mean of every feature per cluster.

Write a function named `profile_clusters` that fits K-Means on `X_scaled`, assigns cluster labels as a new column in `df_raw`, and returns the profile table showing the mean of each feature per cluster.

#### Function Signature
```python
def profile_clusters(
    df_raw: pd.DataFrame, 
    X_scaled: pd.DataFrame, 
    feature_cols: list[str], 
    k: int = 3, 
    random_state: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame]:
    ...
```

#### Constraints
1. Zero NumPy rule.
2. Returns a tuple:
   - `df_labeled`: Copy of `df_raw` with a new `'cluster'` column containing cluster labels.
   - `profile_df`: DataFrame grouped by `'cluster'` showing the mean of `feature_cols`, rounded to 2 decimal places.

#### Starter Template
```python
import pandas as pd
from sklearn.cluster import KMeans

def profile_clusters(
    df_raw: pd.DataFrame, 
    X_scaled: pd.DataFrame, 
    feature_cols: list[str], 
    k: int = 3, 
    random_state: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame]:
    # TODO: Fit KMeans on X_scaled
    # TODO: Add 'cluster' column to a copy of df_raw
    # TODO: Group by 'cluster' and compute mean() for feature_cols
    # TODO: Return (df_labeled, profile_df.round(2))
    pass
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.cluster import KMeans

def profile_clusters(
    df_raw: pd.DataFrame, 
    X_scaled: pd.DataFrame, 
    feature_cols: list[str], 
    k: int = 3, 
    random_state: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame]:
    # Step 1: Fit KMeans on scaled data
    kmeans = KMeans(n_clusters=k, random_state=random_state, n_init=10)
    labels = kmeans.fit_predict(X_scaled)
    
    # Step 2: Attach cluster labels back to raw unscaled DataFrame
    df_labeled = df_raw.copy()
    df_labeled["cluster"] = labels
    
    # Step 3: Compute mean feature profile per cluster in native units
    profile_df = df_labeled.groupby("cluster")[feature_cols].mean().round(2)
    
    return df_labeled, profile_df
```

#### Line-by-Line Code Explanation & Mechanics
1. `kmeans = KMeans(...)`: Fits centroids in standardized space to ensure proper geometric weighting.
2. `df_labeled = df_raw.copy()`: Prevents mutating the caller's original DataFrame.
3. `df_labeled["cluster"] = labels`: Appends the cluster assignments alongside raw unscaled attributes.
4. `df_labeled.groupby("cluster")[feature_cols].mean()`: Aggregates features in their native business units (rupees, visits, years), producing an executive-readable persona table.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    df_raw = pd.DataFrame({
        "spend": [10000.0, 12000.0, 50000.0, 52000.0],
        "years": [1.0, 1.5, 4.0, 4.5]
    })
    from sklearn.preprocessing import StandardScaler
    X_scaled = pd.DataFrame(StandardScaler().fit_transform(df_raw), columns=df_raw.columns)
    
    labeled_df, profile = profile_clusters(df_raw, X_scaled, feature_cols=["spend", "years"], k=2)
    
    assert "cluster" in labeled_df.columns, "cluster column missing from labeled DataFrame!"
    assert len(profile) == 2, "Profile must have exactly K rows!"
    assert list(profile.columns) == ["spend", "years"], "Profile columns must match feature_cols!"
    print("Challenge 04: All assertions passed successfully.")
```

---

### Challenge 05: Distance-Based Inference for New Out-of-Sample Observations

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Centroid Distance Derivation & Cluster Prediction |
| **Core Skills** | Euclidean distance, `math.sqrt`, `kmeans.cluster_centers_` |

#### Problem Statement
When a new customer arrives at inference time, their cluster assignment is determined by identifying the cluster centroid with the minimum Euclidean distance to the new scaled feature vector.

Write a function named `assign_new_observation_manual` that calculates the Euclidean distance between a new observation's scaled features and each fitted centroid manually using pure Python standard library `math.sqrt`, returning the nearest cluster index and the calculated distance.

#### Function Signature
```python
def assign_new_observation_manual(
    new_point: list[float], 
    centroids: list[list[float]]
) -> tuple[int, float]:
    ...
```

#### Constraints
1. Zero NumPy rule. Use only Python's standard `math.sqrt`.
2. Return a tuple: `(best_cluster_index, min_distance_rounded_to_4_decimals)`.

#### Starter Template
```python
import math

def assign_new_observation_manual(
    new_point: list[float], 
    centroids: list[list[float]]
) -> tuple[int, float]:
    # TODO: Loop over centroids
    # TODO: Compute Euclidean distance: sqrt( sum( (p_j - c_j)^2 ) )
    # TODO: Find minimum distance and corresponding cluster index
    # TODO: Return (best_cluster, round(min_distance, 4))
    pass
```

#### Verified Reference Solution
```python
import math

def assign_new_observation_manual(
    new_point: list[float], 
    centroids: list[list[float]]
) -> tuple[int, float]:
    min_dist = float("inf")
    best_cluster = -1
    
    for cluster_idx, centroid in enumerate(centroids):
        # Compute Euclidean distance across all dimensions
        dist_sq = sum((p - c)**2 for p, c in zip(new_point, centroid))
        dist = math.sqrt(dist_sq)
        
        if dist < min_dist:
            min_dist = dist
            best_cluster = cluster_idx
            
    return best_cluster, round(min_dist, 4)
```

#### Line-by-Line Code Explanation & Mechanics
1. `min_dist = float("inf")`: Sets up a sentinel value for minimum distance tracking.
2. `for cluster_idx, centroid in enumerate(centroids)`: Iterates through each fitted cluster centroid vector.
3. `sum((p - c)**2 for p, c in zip(new_point, centroid))`: Computes squared difference across all m feature dimensions.
4. `math.sqrt(dist_sq)`: Computes final Euclidean distance using Python's standard library.
5. Returns `(best_cluster, round(min_dist, 4))` matching Scikit-Learn's `kmeans.predict()` behavior.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    centroids = [
        [1.0, 2.0],  # C0: distance to [4, 6] = sqrt(9 + 16) = 5.0
        [6.0, 9.0],  # C1: distance to [4, 6] = sqrt(4 + 9) = sqrt(13) ≈ 3.6056
        [5.0, 5.0]   # C2: distance to [4, 6] = sqrt(1 + 1) = sqrt(2) ≈ 1.4142
    ]
    new_pt = [4.0, 6.0]
    
    best_idx, min_d = assign_new_observation_manual(new_pt, centroids)
    
    assert best_idx == 2, f"Expected cluster 2 (C3), got {best_idx}"
    assert math.isclose(min_d, 1.4142, abs_tol=1e-3), f"Distance {min_d} is incorrect!"
    print("Challenge 05: All assertions passed successfully.")
```

---

### Challenge 06: Building Multi-Model Preprocessors with ColumnTransformer

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Pipeline Architecture & Scaling Hygiene |
| **Core Skills** | `sklearn.compose.ColumnTransformer`, `OneHotEncoder`, `StandardScaler` |

#### Problem Statement
In [Session 24.2](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering), comparing Logistic Regression against Decision Trees and Random Forests requires two distinct preprocessors:
1. `pre_scaled`: One-hot encodes categoricals (dropping binary redundancy) AND standardizes numerics (for Logistic Regression).
2. `pre_plain`: One-hot encodes categoricals but passes numerics through unscaled (for Tree models).

Write a function named `build_churn_preprocessors` that constructs and returns these two `ColumnTransformer` instances.

#### Function Signature
```python
def build_churn_preprocessors(
    cat_cols: list[str], 
    num_cols: list[str]
) -> tuple[ColumnTransformer, ColumnTransformer]:
    ...
```

#### Constraints
1. Zero NumPy rule.
2. Must use `OneHotEncoder(drop="if_binary")` for categorical columns.
3. `pre_plain` must specify `remainder="passthrough"`.

#### Starter Template
```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def build_churn_preprocessors(
    cat_cols: list[str], 
    num_cols: list[str]
) -> tuple[ColumnTransformer, ColumnTransformer]:
    # TODO: Construct pre_scaled (OneHotEncoder for cat_cols, StandardScaler for num_cols)
    # TODO: Construct pre_plain (OneHotEncoder for cat_cols, remainder="passthrough")
    # TODO: Return (pre_scaled, pre_plain)
    pass
```

#### Verified Reference Solution
```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def build_churn_preprocessors(
    cat_cols: list[str], 
    num_cols: list[str]
) -> tuple[ColumnTransformer, ColumnTransformer]:
    # Preprocessor 1: Scaled pipeline for Logistic Regression
    pre_scaled = ColumnTransformer([
        ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
        ("num", StandardScaler(), num_cols)
    ])
    
    # Preprocessor 2: Plain unscaled pipeline for Decision Trees & Random Forests
    pre_plain = ColumnTransformer([
        ("cat", OneHotEncoder(drop="if_binary"), cat_cols)
    ], remainder="passthrough")
    
    return pre_scaled, pre_plain
```

#### Line-by-Line Code Explanation & Mechanics
1. `OneHotEncoder(drop="if_binary")`: Drops one dummy column for binary variables (`used_mobile_app`) to prevent collinearity, but keeps all columns for multi-class variables (`contract_type`).
2. `pre_scaled`: Standardizes numeric features (`StandardScaler()`) for gradient descent solvers like Logistic Regression.
3. `pre_plain`: Leaves numeric features unscaled (`remainder="passthrough"`) because tree-based models split on rank-invariant thresholds.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    cat = ["contract_type", "mobile_app"]
    num = ["tenure", "monthly_spend"]
    
    scaled, plain = build_churn_preprocessors(cat, num)
    
    assert isinstance(scaled, ColumnTransformer), "pre_scaled must be a ColumnTransformer!"
    assert isinstance(plain, ColumnTransformer), "pre_plain must be a ColumnTransformer!"
    assert plain.remainder == "passthrough", "pre_plain must pass numerics through unscaled!"
    print("Challenge 06: All assertions passed successfully.")
```

---

### Challenge 07: Automated Classifier Benchmark Pipeline Suite

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Pipeline Benchmarking & Multi-Metric Evaluation |
| **Core Skills** | `sklearn.pipeline.Pipeline`, `accuracy_score`, `precision_score`, `recall_score`, `f1_score` |

#### Problem Statement
Write a function named `benchmark_classifiers` that takes training and testing sets, wraps Logistic Regression, Decision Tree, and Random Forest in Scikit-Learn `Pipeline` objects with their corresponding preprocessors, fits all models, and returns a benchmark comparison DataFrame reporting Accuracy, Precision, Recall, and F1-Score.

#### Function Signature
```python
def benchmark_classifiers(
    X_train: pd.DataFrame, 
    X_test: pd.DataFrame, 
    y_train: pd.Series, 
    y_test: pd.Series, 
    cat_cols: list[str], 
    num_cols: list[str], 
    random_state: int = 42
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Zero NumPy rule.
2. Round all metrics to 3 decimal places.
3. Return DataFrame with columns: `["model", "accuracy", "precision", "recall", "f1"]`.

#### Starter Template
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def benchmark_classifiers(
    X_train: pd.DataFrame, 
    X_test: pd.DataFrame, 
    y_train: pd.Series, 
    y_test: pd.Series, 
    cat_cols: list[str], 
    num_cols: list[str], 
    random_state: int = 42
) -> pd.DataFrame:
    # TODO: Build pre_scaled and pre_plain using build_churn_preprocessors
    # TODO: Construct dictionary of 3 Pipelines
    # TODO: Loop through models, fit, predict on X_test, compute metrics
    # TODO: Return results as pd.DataFrame
    pass
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def benchmark_classifiers(
    X_train: pd.DataFrame, 
    X_test: pd.DataFrame, 
    y_train: pd.Series, 
    y_test: pd.Series, 
    cat_cols: list[str], 
    num_cols: list[str], 
    random_state: int = 42
) -> pd.DataFrame:
    # Build preprocessors
    pre_scaled = ColumnTransformer([
        ("cat", OneHotEncoder(drop="if_binary"), cat_cols),
        ("num", StandardScaler(), num_cols)
    ])
    pre_plain = ColumnTransformer([
        ("cat", OneHotEncoder(drop="if_binary"), cat_cols)
    ], remainder="passthrough")
    
    # Dictionary of pipelines
    models = {
        "Logistic Regression": Pipeline([
            ("pre", pre_scaled), 
            ("model", LogisticRegression(max_iter=1000, random_state=random_state))
        ]),
        "Decision Tree": Pipeline([
            ("pre", pre_plain), 
            ("model", DecisionTreeClassifier(random_state=random_state))
        ]),
        "Random Forest": Pipeline([
            ("pre", pre_plain), 
            ("model", RandomForestClassifier(random_state=random_state))
        ])
    }
    
    results = []
    for name, pipe in models.items():
        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)
        results.append({
            "model": name,
            "accuracy": round(float(accuracy_score(y_test, y_pred)), 3),
            "precision": round(float(precision_score(y_test, y_pred, zero_division=0)), 3),
            "recall": round(float(recall_score(y_test, y_pred, zero_division=0)), 3),
            "f1": round(float(f1_score(y_test, y_pred, zero_division=0)), 3)
        })
        
    return pd.DataFrame(results)
```

#### Line-by-Line Code Explanation & Mechanics
1. Enforces proper scaling hygiene: `pre_scaled` is paired with Logistic Regression, `pre_plain` is paired with tree models.
2. `pipe.fit(X_train, y_train)`: Fits both the preprocessing transformer and the classifier in one call, completely eliminating data leakage.
3. Computes four complementary classification metrics to properly evaluate performance on imbalanced churn data.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    X_tr = pd.DataFrame({
        "contract": ["month", "year", "two-year", "month"] * 10,
        "spend": [50.0, 20.0, 15.0, 60.0] * 10
    })
    y_tr = pd.Series([1, 0, 0, 1] * 10)
    X_te = X_tr.copy()
    y_te = y_tr.copy()
    
    res_df = benchmark_classifiers(X_tr, X_te, y_tr, y_te, cat_cols=["contract"], num_cols=["spend"])
    
    assert len(res_df) == 3, "Results DataFrame must contain 3 models!"
    assert list(res_df.columns) == ["model", "accuracy", "precision", "recall", "f1"], "Columns mismatched!"
    assert set(res_df["model"]) == {"Logistic Regression", "Decision Tree", "Random Forest"}
    print("Challenge 07: All assertions passed successfully.")
```

---

### Challenge 08: Extracting and Ranking Actionable Logistic Regression Coefficients

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Model Explainability & Directional Impact |
| **Core Skills** | `get_feature_names_out`, `named_steps`, coefficient sorting |

#### Problem Statement
To make a fitted Logistic Regression model explainable to business stakeholders, an applied engineer must extract the transformed feature names from the preprocessor, retrieve the model coefficients, and rank features by absolute magnitude while retaining their directional signs.

Write a function named `extract_ranked_coefficients` that extracts and sorts features from a fitted Logistic Regression pipeline.

#### Function Signature
```python
def extract_ranked_coefficients(
    fitted_pipeline: Pipeline, 
    preprocessor_step: str = "pre", 
    model_step: str = "model"
) -> pd.DataFrame:
    ...
```

#### Constraints
1. Zero NumPy rule.
2. Return a `pd.DataFrame` with columns `["feature", "coefficient", "abs_magnitude"]`, sorted by `abs_magnitude` descending.

#### Starter Template
```python
import pandas as pd
from sklearn.pipeline import Pipeline

def extract_ranked_coefficients(
    fitted_pipeline: Pipeline, 
    preprocessor_step: str = "pre", 
    model_step: str = "model"
) -> pd.DataFrame:
    # TODO: Extract feature names using named_steps[preprocessor_step].get_feature_names_out()
    # TODO: Extract coefficients from named_steps[model_step].coef_[0]
    # TODO: Build DataFrame and compute abs_magnitude
    # TODO: Sort descending by abs_magnitude and return
    pass
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.pipeline import Pipeline

def extract_ranked_coefficients(
    fitted_pipeline: Pipeline, 
    preprocessor_step: str = "pre", 
    model_step: str = "model"
) -> pd.DataFrame:
    # Step 1: Extract transformed feature names
    preprocessor = fitted_pipeline.named_steps[preprocessor_step]
    feature_names = list(preprocessor.get_feature_names_out())
    
    # Step 2: Extract model coefficients
    model = fitted_pipeline.named_steps[model_step]
    coefficients = [float(c) for c in model.coef_[0]]
    
    # Step 3: Build DataFrame and sort descending by absolute magnitude
    df_coef = pd.DataFrame({
        "feature": feature_names,
        "coefficient": [round(c, 3) for c in coefficients],
        "abs_magnitude": [round(abs(c), 3) for c in coefficients]
    })
    
    return df_coef.sort_values(by="abs_magnitude", ascending=False).reset_index(drop=True)
```

#### Line-by-Line Code Explanation & Mechanics
1. `fitted_pipeline.named_steps[preprocessor_step].get_feature_names_out()`: Retrieves column names with transformer prefixes (`cat__`, `num__`).
2. `model.coef_[0]`: Extracts the 1D weight vector from the fitted binary logistic regressor.
3. `df_coef["abs_magnitude"] = ...`: Calculates absolute values for ranking without destroying the original directional sign (`+` or `-`).
4. `.sort_values(by="abs_magnitude", ascending=False)`: Surfaces the most influential variables at the top of the table.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LogisticRegression
    
    X = pd.DataFrame({"x1": [1.0, 2.0, 3.0, 4.0], "x2": [10.0, 20.0, 10.0, 20.0]})
    y = pd.Series([0, 0, 1, 1])
    pipe = Pipeline([("pre", StandardScaler()), ("model", LogisticRegression())]).fit(X, y)
    
    coef_df = extract_ranked_coefficients(pipe)
    
    assert list(coef_df.columns) == ["feature", "coefficient", "abs_magnitude"]
    assert coef_df["abs_magnitude"].iloc[0] >= coef_df["abs_magnitude"].iloc[1], "Features must be sorted descending!"
    print("Challenge 08: All assertions passed successfully.")
```

---

### Challenge 09: Random Forest Feature Importance and Business Narrative Formatter

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Feature Importance & Stakeholder Translation |
| **Core Skills** | `feature_importances_`, string formatting template |

#### Problem Statement
In [Session 24.2](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering), Random Forest feature importances are translated into executive communication using the template:
`"[Model type] predicts [target] mainly based on [top feature]. In practice, this means [consequence] -- so [action]."`

Write a function named `format_rf_importance_narrative` that extracts feature importances, identifies the top feature, and formats this standardized business statement.

#### Function Signature
```python
def format_rf_importance_narrative(
    fitted_rf_pipe: Pipeline, 
    target_name: str, 
    business_consequence: str, 
    recommended_action: str
) -> tuple[pd.DataFrame, str]:
    ...
```

#### Constraints
1. Zero NumPy rule.
2. Return a tuple: `(ranked_importance_df, narrative_string)`.

#### Starter Template
```python
import pandas as pd
from sklearn.pipeline import Pipeline

def format_rf_importance_narrative(
    fitted_rf_pipe: Pipeline, 
    target_name: str, 
    business_consequence: str, 
    recommended_action: str
) -> tuple[pd.DataFrame, str]:
    # TODO: Extract feature names and feature_importances_
    # TODO: Sort features descending by importance
    # TODO: Format standardized narrative string with top feature
    # TODO: Return (ranked_df, narrative)
    pass
```

#### Verified Reference Solution
```python
import pandas as pd
from sklearn.pipeline import Pipeline

def format_rf_importance_narrative(
    fitted_rf_pipe: Pipeline, 
    target_name: str, 
    business_consequence: str, 
    recommended_action: str
) -> tuple[pd.DataFrame, str]:
    # Step 1: Extract feature names and feature importances
    preprocessor = fitted_rf_pipe.named_steps["pre"]
    feature_names = list(preprocessor.get_feature_names_out())
    
    rf_model = fitted_rf_pipe.named_steps["model"]
    importances = [float(imp) for imp in rf_model.feature_importances_]
    
    # Step 2: Build ranked DataFrame
    df_imp = pd.DataFrame({
        "feature": feature_names,
        "importance": [round(imp, 4) for imp in importances]
    }).sort_values(by="importance", ascending=False).reset_index(drop=True)
    
    # Step 3: Format standardized business narrative
    top_feature = df_imp["feature"].iloc[0]
    narrative = (
        f"Random Forest predicts {target_name} mainly based on {top_feature}. "
        f"In practice, this means {business_consequence} -- so {recommended_action}."
    )
    
    return df_imp, narrative
```

#### Line-by-Line Code Explanation & Mechanics
1. Extracts `feature_importances_` from the ensemble step of the pipeline.
2. Ranks features from highest impurity reduction to lowest.
3. Formats the executive communication template established in Session 24.2, bridging technical Gini metrics with practical commercial actions.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.compose import ColumnTransformer
    from sklearn.preprocessing import StandardScaler
    
    X = pd.DataFrame({"tenure": [1.0, 50.0, 2.0, 60.0], "spend": [10.0, 20.0, 10.0, 20.0]})
    y = pd.Series([1, 0, 1, 0])
    pipe = Pipeline([("pre", StandardScaler()), ("model", RandomForestClassifier(random_state=42))]).fit(X, y)
    
    imp_df, text = format_rf_importance_narrative(pipe, "churn", "newer customers leave faster", "intervene in month 1")
    
    assert len(imp_df) == 2, "Must contain 2 features!"
    assert "Random Forest predicts churn mainly based on" in text, "Template prefix missing!"
    assert "-- so intervene in month 1." in text, "Action string missing!"
    print("Challenge 09: All assertions passed successfully.")
```

---

### Challenge 10: Automatic Hyperparameter Selection via Smallest Depth and Gap Analysis

| Attribute | Specification |
|---|---|
| **Difficulty Level** | Mid-Level (L4) |
| **Topic Area** | Model Selection & Overfitting Control |
| **Core Skills** | Accuracy gap calculation, dictionary parsing, Occam's razor |

#### Problem Statement
In [Cell 29 of Session 24.2 Notebook](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering/24.2%20-%20Clustering%20(Part%202).ipynb), a model selection function `best_max_depth` evaluates a dictionary of tuning results `{depth: (train_acc, test_acc)}`. When multiple depths tie for the highest test accuracy, the algorithm applies Occam's razor to choose the smallest depth, and calculates the generalization gap (`train_acc - test_acc`).

Write a function named `select_best_max_depth` that implements this exact model selection logic.

#### Function Signature
```python
def select_best_max_depth(
    tuning_results: dict[int, tuple[float, float]]
) -> tuple[int, float]:
    ...
```

#### Constraints
1. Zero NumPy rule. Use pure Python built-ins (`max`, `min`, list comprehensions).
2. Return a tuple: `(best_depth, generalization_gap_rounded_to_3_decimals)`.

#### Starter Template
```python
def select_best_max_depth(
    tuning_results: dict[int, tuple[float, float]]
) -> tuple[int, float]:
    # TODO: Find maximum test accuracy across all entries
    # TODO: Identify all depths that achieved this highest test accuracy
    # TODO: Select the minimum depth among candidates (Occam's razor)
    # TODO: Compute train_acc - test_acc rounded to 3 decimals
    # TODO: Return (best_depth, gap)
    pass
```

#### Verified Reference Solution
```python
def select_best_max_depth(
    tuning_results: dict[int, tuple[float, float]]
) -> tuple[int, float]:
    # Step 1: Find the highest test accuracy
    highest_accuracy = max(test_acc for train_acc, test_acc in tuning_results.values())
    
    # Step 2: Find all depths achieving this highest accuracy
    best_depths = [
        depth for depth, (train_acc, test_acc) in tuning_results.items()
        if test_acc == highest_accuracy
    ]
    
    # Step 3: Apply Occam's razor - choose smallest depth
    best_depth = min(best_depths)
    
    # Step 4: Calculate training-test generalization gap
    train_acc, test_acc = tuning_results[best_depth]
    gap = round(train_acc - test_acc, 3)
    
    return best_depth, gap
```

#### Line-by-Line Code Explanation & Mechanics
1. `max(test_acc ...)`: Scans all candidate hyperparameter runs for peak validation performance.
2. `[depth for depth ... if test_acc == highest_accuracy]`: Isolates all depths that tie for top score.
3. `min(best_depths)`: Enforces Occam's razor—when model capacity yields identical test accuracy, the simpler, shallower tree is selected to minimize variance and memory footprint.
4. `gap = round(train_acc - test_acc, 3)`: Measures the in-sample memorization gap to evaluate overfitting risk.

#### Automated Test Assertion Suite
```python
if __name__ == "__main__":
    sample_results = {
        1: (0.62, 0.60),
        2: (0.74, 0.71),
        3: (0.86, 0.83),
        4: (0.93, 0.90),
        5: (0.97, 0.90),  # Ties depth 4 on test accuracy (0.90)
        6: (0.99, 0.89)
    }
    
    depth, gap = select_best_max_depth(sample_results)
    
    assert depth == 4, f"Expected depth 4 via Occam's razor, got {depth}"
    assert gap == 0.03, f"Expected gap 0.03 (0.93 - 0.90), got {gap}"
    print("Challenge 10: All assertions passed successfully.")
```
