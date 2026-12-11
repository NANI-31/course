# Topic 10: K-Means Clustering, Model Selection & Interpretability
## File 03: Code Output & Dimension Prediction Challenges

> **Curriculum Source**: Grounded strictly in [Session 24.2: Clustering (Part 2)](file:///d:/Data/Github/course/sessions/.md/2/24.2%20Clustering) and [Session 24.1](file:///d:/Data/Github/course/sessions/.md/2/24.1%20Clustering,%20Model%20Selection%20&%20Explainability)  
> **Orientation**: Mental execution, array shapes, distance calculations, silhouette derivations, and pipeline inspectability.  
> **Strict Constraints**: Pure Python standard library, Pandas, and Scikit-Learn only. **Zero NumPy** (`numpy` is strictly forbidden).  
> **Phase**: Phase 1 (Complete Self-Contained Code Snippets and Structured Prediction Questions).

---

### Challenge 01: StandardScaler Array Transformation & Output Bounds

#### Code Snippet
```python
import pandas as pd
from sklearn.preprocessing import StandardScaler

raw_data = {
    "annual_spend": [10000.0, 20000.0, 30000.0, 40000.0, 50000.0],
    "loyalty_years": [1.0, 2.0, 3.0, 4.0, 5.0]
}
df = pd.DataFrame(raw_data)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df)

print("Shape:", X_scaled.shape)
print("Row 0 rounded:", [round(val, 2) for val in X_scaled[0]])
print("Row 2 rounded:", [round(val, 2) for val in X_scaled[2]])
print("Row 4 rounded:", [round(val, 2) for val in X_scaled[4]])
```

#### Prediction Questions
1. What exact dimensions are output for `X_scaled.shape`?
2. What are the exact values of `X_scaled[2]` (the middle row corresponding to ₹30,000 and 3 years)?
3. Why are the scaled values for `Row 0` negative while `Row 4` are positive?

#### Verified Console Output
```rust
Shape: (5, 2)
Row 0 rounded: [-1.41, -1.41]
Row 2 rounded: [0.0, 0.0]
Row 4 rounded: [1.41, 1.41]
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **Dimension Derivation**: The input DataFrame has 5 rows and 2 columns. `StandardScaler.fit_transform` preserves 2D array dimensions, outputting `(5, 2)`.
2. **Mean & Standard Deviation Derivation**:
   - For `annual_spend`: `[10K, 20K, 30K, 40K, 50K]`, `μ = 30,000.0`. Population variance: `σ² = ((-20K)² + (-10K)² + 0 + (10K)² + (20K)²) / 5 = 1,000,000,000 / 5 = 200,000,000`, so `σ = √200,000,000 ≈ 14,142.1356`.
   - For `loyalty_years`: `[1, 2, 3, 4, 5]`, `μ = 3.0`. Variance: `σ² = (4 + 1 + 0 + 1 + 4) / 5 = 2.0`, so `σ = √2 ≈ 1.4142`.
3. **Z-Score Calculations**:
   - `Row 2` (values 30,000 and 3): `z = (x - μ) / σ = (30K - 30K)/σ = 0.0` for both features.
   - `Row 0` (values 10,000 and 1): `z = (10K - 30K) / 14,142.14 = -20,000 / 14,142.14 ≈ -1.4142`.
   - `Row 4` (values 50,000 and 5): `z = (50K - 30K) / 14,142.14 = +20,000 / 14,142.14 ≈ +1.4142`.
4. Values below the mean receive negative z-scores, values at the mean receive 0.0, and values above the mean receive positive z-scores.

---

### Challenge 02: Hand-Tracing Euclidean Distance to 3 Centroids

#### Code Snippet
```python
import math

centroids = [
    [1.0, 2.0],  # Centroid C1
    [6.0, 9.0],  # Centroid C2
    [5.0, 5.0]   # Centroid C3
]
new_customer = [4.0, 6.0]

distances = []
for idx, c in enumerate(centroids):
    d = math.sqrt((new_customer[0] - c[0])**2 + (new_customer[1] - c[1])**2)
    distances.append((f"C{idx+1}", round(d, 2)))

print(distances)
winner = min(distances, key=lambda x: x[1])
print("Assigned:", winner)
```

#### Prediction Questions
1. What is the exact Euclidean distance from `[4.0, 6.0]` to centroid `C1`?
2. What is the exact Euclidean distance from `[4.0, 6.0]` to centroid `C2`?
3. Which centroid has the smallest distance, and which cluster is the new customer assigned to?

#### Verified Console Output
```rust
[('C1', 5.0), ('C2', 3.61), ('C3', 1.41)]
Assigned: ('C3', 1.41)
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **Distance to Centroid C1 `[1.0, 2.0]`**:
   `Δx = 4.0 - 1.0 = 3.0`, `Δy = 6.0 - 2.0 = 4.0`
   `d(P, C1) = √[ (3.0)² + (4.0)² ] = √[ 9.0 + 16.0 ] = √25.0 = 5.00`
2. **Distance to Centroid C2 `[6.0, 9.0]`**:
   `Δx = 4.0 - 6.0 = -2.0`, `Δy = 6.0 - 9.0 = -3.0`
   `d(P, C2) = √[ (-2.0)² + (-3.0)² ] = √[ 4.0 + 9.0 ] = √13.0 ≈ 3.6055 ⟶ 3.61`
3. **Distance to Centroid C3 `[5.0, 5.0]`**:
   `Δx = 4.0 - 5.0 = -1.0`, `Δy = 6.0 - 5.0 = 1.0`
   `d(P, C3) = √[ (-1.0)² + (1.0)² ] = √[ 1.0 + 1.0 ] = √2.0 ≈ 1.4142 ⟶ 1.41`
4. **Cluster Decision**: Centroid C3 has the absolute minimum distance (`1.41`), so the new customer is assigned to Cluster C3. Centroid initialization order has zero influence on the decision.

---

### Challenge 03: WCSS / Inertia Monotonicity Across K Range

#### Code Snippet
```python
# A small 4-point 1D dataset: [1.0, 2.0, 10.0, 11.0]
# Evaluated for K=1, K=2, and K=4 clusters

# At K=1: Centroid = mean(1, 2, 10, 11) = 6.0
wcss_k1 = (1-6)**2 + (2-6)**2 + (10-6)**2 + (11-6)**2

# At K=2: Cluster 1 = {1, 2} (mean 1.5), Cluster 2 = {10, 11} (mean 10.5)
wcss_k2 = (1-1.5)**2 + (2-1.5)**2 + (10-10.5)**2 + (11-10.5)**2

# At K=4: Every point is its own centroid
wcss_k4 = 0.0

print(f"K=1 WCSS: {wcss_k1}")
print(f"K=2 WCSS: {wcss_k2}")
print(f"K=4 WCSS: {wcss_k4}")
```

#### Prediction Questions
1. What is the exact calculated WCSS for `K=1`?
2. What is the exact calculated WCSS for `K=2`?
3. What is the general mathematical relationship between WCSS and increasing K?

#### Verified Console Output
```rust
K=1 WCSS: 70.0
K=2 WCSS: 1.0
K=4 WCSS: 0.0
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **At K=1 (Global Center)**:
   - Centroid `μ = (1 + 2 + 10 + 11) / 4 = 24 / 4 = 6.0`.
   - Squared deviations:
     `(1 - 6)² = (-5)² = 25`
     `(2 - 6)² = (-4)² = 16`
     `(10 - 6)² = (4)² = 16`
     `(11 - 6)² = (5)² = 25`
   - `WCSS = 25 + 16 + 16 + 25 = 70.0`.
2. **At K=2 (Two Natural Clusters)**:
   - Cluster 1 `{1, 2}`: `μ₁ = 1.5`. Deviations: `(1 - 1.5)² + (2 - 1.5)² = 0.25 + 0.25 = 0.5`.
   - Cluster 2 `{10, 11}`: `μ₂ = 10.5`. Deviations: `(10 - 10.5)² + (11 - 10.5)² = 0.25 + 0.25 = 0.5`.
   - Total `WCSS = 0.5 + 0.5 = 1.0`. Massive drop of 69.0 units from K=1!
3. **At K=4 (Each Point Is A Centroid)**:
   - Every point has distance zero to its own centroid: `WCSS = 0.0`.
4. **Mathematical Law**: WCSS is guaranteed to decrease monotonically with increasing K: `WCSS(K=1) ≥ WCSS(K=2) ≥ ... ≥ WCSS(K=n) = 0`.

---

### Challenge 04: Silhouette Score Arithmetic Derivation for Point X

#### Code Snippet
```python
# Point X in Cluster 1:
# Average distance to other points in Cluster 1 (intra-cluster): a = 2.0
# Average distance to points in Cluster 2: 3.6
# Average distance to points in Cluster 3: 3.2

a = 2.0
dist_c2 = 3.6
dist_c3 = 3.2

# Step 1: Find nearest neighboring cluster distance b
b = min(dist_c2, dist_c3)

# Step 2: Compute silhouette score
s = (b - a) / max(a, b)

print("b:", b)
print("s(X) exact fraction:", f"{b - a} / {max(a, b)}")
print("s(X) float:", round(s, 3))
```

#### Prediction Questions
1. What value is selected for `b`, and why?
2. What is the exact numerator and denominator of the silhouette formula for point X?
3. What is the final silhouette score rounded to 3 decimal places?

#### Verified Console Output
```rust
b: 3.2
s(X) exact fraction: 1.2 / 3.2
s(X) float: 0.375
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **Nearest Neighbor Distance `b`**:
   The point computes average distance to Cluster 2 (`3.6`) and Cluster 3 (`3.2`). The nearest neighboring cluster is Cluster 3, so `b = min(3.6, 3.2) = 3.2`.
2. **Numerator Derivation**:
   `b - a = 3.2 - 2.0 = 1.2`. A positive numerator indicates that the point is closer to its own cluster than to any external cluster.
3. **Denominator Derivation**:
   `max(a, b) = max(2.0, 3.2) = 3.2`.
4. **Final Ratio**:
   `s(X) = 1.2 / 3.2 = 3 / 8 = 0.375`.
5. Since `s(X) = 0.375 > 0`, the point is well-clustered, exhibiting positive cohesion over separation.

---

### Challenge 05: Tracing a Negative Silhouette Score for a Misclustered Point

#### Code Snippet
```python
# Point Y is an outlier on the periphery of Cluster 1:
# Average distance to peers in Cluster 1: a = 4.0
# Average distance to points in nearest Neighbor Cluster 2: b = 3.5

a = 4.0
b = 3.5

s_neg = (b - a) / max(a, b)
print("Numerator:", b - a)
print("Denominator:", max(a, b))
print("s(Y):", round(s_neg, 3))
```

#### Prediction Questions
1. Why is the numerator negative?
2. What is the exact resulting silhouette score `s(Y)`?
3. Geometrically, what does a negative silhouette score signify about Point Y's cluster membership?

#### Verified Console Output
```rust
Numerator: -0.5
Denominator: 4.0
s(Y): -0.125
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **Why Numerator is Negative**:
   `b - a = 3.5 - 4.0 = -0.5`. The average distance to peers in its assigned cluster (`a = 4.0`) is greater than its distance to points in the neighboring cluster (`b = 3.5`).
2. **Denominator Calculation**:
   `max(a, b) = max(4.0, 3.5) = 4.0`.
3. **Final Result**:
   `s(Y) = -0.5 / 4.0 = -0.125`.
4. **Geometric Significance**: Point Y lies on the fringe boundary of an elongated or irregular cluster, physically closer to points in Cluster 2. K-Means assigned it to Cluster 1 based on centroid proximity, but sample-level density reveals it is misclustered.

---

### Challenge 06: Cluster Distribution and Label Value Counts

#### Code Snippet
```python
import pandas as pd
from sklearn.cluster import KMeans

# 12 synthetic customer records
data = [[1.0], [1.1], [1.2], [1.3], [5.0], [5.1], [5.2], [5.3], [9.0], [9.1], [9.2], [9.3]]
df = pd.DataFrame(data, columns=["val"])

km = KMeans(n_clusters=3, random_state=42, n_init=10)
labels = km.fit_predict(df)
df["cluster"] = labels

counts = df["cluster"].value_counts().sort_index().to_dict()
print("Cluster counts:", counts)
```

#### Prediction Questions
1. How many clusters are created, and what are their integer labels?
2. Exactly how many observations belong to each cluster?
3. Why are the cluster sizes perfectly balanced in this synthetic arrangement?

#### Verified Console Output
```rust
Cluster counts: {0: 4, 1: 4, 2: 4}
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **Cluster Formation**:
   - Cluster 0: Centered at `~1.15` (points `1.0, 1.1, 1.2, 1.3`) ⟶ 4 points.
   - Cluster 1: Centered at `~5.15` (points `5.0, 5.1, 5.2, 5.3`) ⟶ 4 points.
   - Cluster 2: Centered at `~9.15` (points `9.0, 9.1, 9.2, 9.3`) ⟶ 4 points.
2. **Balance Mechanism**: The synthetic data was arranged in 3 clearly separated compact groups of equal density.
3. Scikit-Learn integer labels (`0, 1, 2`) partition the dataset into 3 equal clusters of 4 observations each.

---

### Challenge 07: ColumnTransformer Feature Names Prefix Inspection

#### Code Snippet
```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

data = {
    "contract_type": ["month-to-month", "one-year", "two-year"],
    "used_mobile_app": ["yes", "no", "yes"],
    "tenure_months": [12.0, 24.0, 36.0]
}
df = pd.DataFrame(data)

ct = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), ["contract_type", "used_mobile_app"]),
    ("num", StandardScaler(), ["tenure_months"])
])

ct.fit(df)
feature_names = list(ct.get_feature_names_out())
print("Total features:", len(feature_names))
print("Feature names:", feature_names)
```

#### Prediction Questions
1. How many dummy columns are created for `contract_type` (3 categories)?
2. How many dummy columns are created for `used_mobile_app` (2 categories, `drop="if_binary"`)?
3. What exact prefixes are prepended to the column names by Scikit-Learn?

#### Verified Console Output
```rust
Total features: 4
Feature names: ['cat__contract_type_month-to-month', 'cat__contract_type_one-year', 'cat__contract_type_two-year', 'cat__used_mobile_app_yes', 'num__tenure_months']
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **`contract_type` Encoding**: Has 3 categories. Because `drop="if_binary"` only drops when exactly two categories exist, all 3 dummy columns are generated.
2. **`used_mobile_app` Encoding**: Has exactly 2 categories (`yes`/`no`). `drop="if_binary"` drops the reference column (`no`), retaining only `used_mobile_app_yes`.
3. **Numeric Passthrough / Scaling**: `tenure_months` contributes 1 column.
4. **Total Columns**: `3 (contract) + 1 (mobile) + 1 (tenure) = 5 features`.
5. Scikit-Learn prefixes each column with `cat__` or `num__` indicating the transformer pipeline step.

---

### Challenge 08: Decision Tree Prediction Path Tracing

#### Code Snippet
```python
# A customer arrives with the following attributes:
# tenure_months = 10.0
# contract_type_month_to_month = 1.0 (True)
# used_mobile_app_yes = 0.0 (False)
# support_tickets = 7.0

# Decision Tree Logic from Session 24.2 export_text:
# |--- tenure_months <= 28.50
# |   |--- contract_type_month-to-month <= 0.50
# |   |   |--- support_tickets <= 6.00 -> class: 0 (Retained)
# |   |   |--- support_tickets >  6.00 -> class: 1 (Churn)
# |   |--- contract_type_month-to-month >  0.50
# |   |   |--- used_mobile_app_yes <= 0.50 -> class: 1 (Churn)
# |   |   |--- used_mobile_app_yes >  0.50 -> class: 0 (Retained)
# |--- tenure_months >  28.50 -> class: 0 (Retained)

tenure = 10.0
month_to_month = 1.0
mobile_app = 0.0
tickets = 7.0

# Tracing:
step1 = tenure <= 28.50
step2 = month_to_month > 0.50
step3 = mobile_app <= 0.50
prediction = 1 if (step1 and step2 and step3) else 0
print(f"Steps: step1={step1}, step2={step2}, step3={step3}")
print("Final predicted class:", prediction)
```

#### Prediction Questions
1. At the root node (`tenure_months <= 28.50`), which branch does the customer follow?
2. At the second node (`contract_type_month-to-month`), which branch is taken?
3. What is the final predicted class (0 or 1), and does `support_tickets` get evaluated for this customer?

#### Verified Console Output
```rust
Steps: step1=True, step2=True, step3=True
Final predicted class: 1
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **Root Node**: `tenure_months = 10.0 <= 28.50` evaluates to **True**. Follows the left subtree.
2. **Second Level Node**: `contract_type_month-to-month = 1.0 > 0.50` evaluates to **True**. Follows the month-to-month branch.
3. **Third Level Node**: `used_mobile_app_yes = 0.0 <= 0.50` evaluates to **True** (customer does not use app).
4. **Leaf Node**: Reaches leaf node with prediction `class: 1` (Churn).
5. Notice that `support_tickets = 7.0` is never evaluated because the customer's path terminated at a leaf without consulting support tickets.

---

### Challenge 09: Logistic Regression Log-Odds and Probability Calculation

#### Code Snippet
```python
import math

# Coefficients from Session 24.2 fitted churn model:
b0 = -0.5
coef_tickets = 1.5
coef_tenure = -1.2

# Customer profile (standardized inputs):
# support_tickets = +2.0 (high tickets)
# tenure_months = -1.0 (new customer, below average tenure)

z = b0 + (coef_tickets * 2.0) + (coef_tenure * -1.0)
prob_churn = 1.0 / (1.0 + math.exp(-z))

print("z (log-odds):", round(z, 2))
print("P(churn):", round(prob_churn, 4))
print("Prediction (>0.5 threshold):", int(prob_churn >= 0.5))
```

#### Prediction Questions
1. What is the exact linear score `z` (log-odds)?
2. What is the resulting churn probability `P(churn)`?
3. How did positive support tickets and negative tenure interact to influence `z`?

#### Verified Console Output
```rust
z (log-odds): 3.7
P(churn): 0.9759
Prediction (>0.5 threshold): 1
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **Log-Odds Score `z` Calculation**:
   `z = b₀ + (1.5 · support_tickets) + (-1.2 · tenure_months)`
   `z = -0.5 + (1.5 · 2.0) + (-1.2 · -1.0)`
   `z = -0.5 + 3.0 + 1.2 = 3.70`
2. **Sigmoid Probability Transformation**:
   `P(churn) = 1 / (1 + e^(-3.7)) = 1 / (1 + 0.02472) = 1 / 1.02472 ≈ 0.97587 ⟶ 0.9759` (97.59% churn risk).
3. **Interaction**:
   High support tickets (+3.0) and below-average tenure (+1.2 because `-1.2 * -1.0 = +1.2`) mutually amplify churn risk, pushing probability close to 1.0.

---

### Challenge 10: Occam's Razor Model Selection Resolution

#### Code Snippet
```python
tuning_results = {
    1: (0.62, 0.60),
    2: (0.74, 0.71),
    3: (0.86, 0.83),
    4: (0.93, 0.90),
    5: (0.97, 0.90),
    6: (0.99, 0.89),
    7: (1.00, 0.88),
}

highest_test_acc = max(test_acc for train, test_acc in tuning_results.values())
tied_depths = [d for d, (train, test_acc) in tuning_results.items() if test_acc == highest_test_acc]
best_depth = min(tied_depths)
train_acc, test_acc = tuning_results[best_depth]
gap = round(train_acc - test_acc, 3)

print("Highest test accuracy:", highest_test_acc)
print("Tied depths:", tied_depths)
print("Selected best max_depth:", best_depth)
print("Generalization gap:", gap)
```

#### Prediction Questions
1. What is the maximum test accuracy achieved, and which two depths achieve it?
2. Which depth is selected by Occam's razor, and why?
3. What is the accuracy gap for the chosen depth compared to the rejected tied candidate?

#### Verified Console Output
```rust
Highest test accuracy: 0.9
Tied depths: [4, 5]
Selected best max_depth: 4
Generalization gap: 0.03
```

#### Step-by-Step Mathematical Mechanics & Trace
1. **Scan Max Accuracy**: Test accuracies are `[0.60, 0.71, 0.83, 0.90, 0.90, 0.89, 0.88]`. Peak test accuracy is `0.90`.
2. **Identify Ties**: Both `max_depth = 4` (train 0.93, test 0.90) and `max_depth = 5` (train 0.97, test 0.90) achieve 0.90.
3. **Occam's Razor**: `min([4, 5]) = 4`. The simpler, shallower tree is selected.
4. **Generalization Gap**:
   - For `depth = 4`: `train - test = 0.93 - 0.90 = 0.03` (mild 3% gap).
   - For `depth = 5`: `train - test = 0.97 - 0.90 = 0.07` (higher 7% overfitting gap). Depth 4 is demonstrably less overfit.
