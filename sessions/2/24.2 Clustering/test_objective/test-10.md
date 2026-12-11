# Clustering Objective Test — Set 10

**Focus:** End-to-End Applied Scenarios, Edge Cases & Mixed Capstone Review (Questions 91–100)

---

### 91. Question

A retail analytics lead is documenting the standard end-to-end K-Means customer segmentation workflow for new hires.

Which sequence represents the correct, leakage-free production workflow?

- [ ] **A.** Fit `KMeans` on raw data → Run `StandardScaler` on cluster labels → Compute test accuracy → Deploy `KMeans` alone.
- [ ] **B.** Drop ID columns & handle missing values → Fit `StandardScaler` on numeric features → Evaluate candidate `K` with Elbow (WCSS) + Silhouette + Profiling → Fit final `KMeans` on `X_scaled` → Profile clusters in original units → Save both `scaler` and `kmeans` for scoring new customers via `kmeans.predict(scaler.transform(X_new))`.
- [ ] **C.** Split data into `X_train` and `y_train` → Compute Silhouette Score at `K = 1` → Pick the `K` with minimum WCSS → Predict new rows with `scaler.fit_transform(X_new)`.
- [ ] **D.** Apply `OneHotEncoder` to numeric spend columns → Fit `KMeans(n_init=1)` without `random_state` → Sort cluster IDs assuming Cluster `2` is always VIP.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Scaling must happen *before* fitting `KMeans` (never on cluster labels), there is no supervised test accuracy, and deploying `KMeans` without the fitted `scaler` breaks live scoring.
- **Option B (Correct):** Every step is in proper order: clean/drop IDs, scale features, select `K` holistically (WCSS + silhouette + business profiles), interpret in original units, and persist both `scaler` and `kmeans` so new records are transformed into the exact same scaled space before `.predict()`.
- **Option C (Incorrect):** Multiple errors: pure clustering has no `y_train`, Silhouette fails at `K = 1`, minimum WCSS always over-fragments to max `K`, and `scaler.fit_transform(X_new)` corrupts the coordinate system.
- **Option D (Incorrect):** Never one-hot encode continuous spend, `n_init=1` without `random_state` risks poor non-reproducible local minima, and cluster IDs are arbitrary nominal numbers.

</details>

---

### 92. Question

A newly arrived scaled customer `X` has Euclidean distances to three final K-Means centroids:
- `d(X, C0) = 2.50`
- `d(X, C1) = 1.20`
- `d(X, C2) = 4.00`

Which cluster does K-Means assign `X` to, and what condition on point-to-cluster mean distances `(a, b)` guarantees that `X` has a positive silhouette score (`s(X) > 0`)?

- [ ] **A.** Assigned to `C1` (smallest centroid distance `1.20`); `s(X) > 0` whenever `a < b` (mean distance to other points in `C1` is smaller than mean distance to the nearest neighboring cluster).
- [ ] **B.** Assigned to `C2` (largest centroid distance `4.00`); `s(X) > 0` whenever `a > b`.
- [ ] **C.** Assigned to `C0` (initialized first); `s(X) > 0` whenever `a = b`.
- [ ] **D.** Assigned to `C1`; `s(X) > 0` whenever `a = 4.00` and `b = 1.20`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Nearest centroid wins (`1.20 < 2.50 < 4.00` → `C1`). In `s(X) = (b − a) / max(a, b)`, the score is strictly positive if and only if `b − a > 0`, i.e., `a < b`.
- **Option B (Incorrect):** Points join the *nearest* centroid, not the farthest, and `a > b` yields a *negative* silhouette score.
- **Option C (Incorrect):** Initialization order never overrides distance, and `a = b` produces `s(X) = 0`, not `> 0`.
- **Option D (Incorrect):** If `a = 4.00` and `b = 1.20`, then `s(X) = (1.20 − 4.00) / 4.00 = −0.70` (strongly negative).

</details>

---

### 93. Question

A fintech company has two distinct analytical objectives on its customer database:
- **Goal 1:** Discover natural spending segments from four unlabeled numeric columns (`annual_spend`, `tx_count`, `avg_ticket`, `tenure_years`).
- **Goal 2:** Predict a labeled binary column `default_90d` (`0/1`) from mixed numeric and categorical columns (`contract_type`, `used_mobile_app`, `income`, `debt_ratio`), where regulators demand clear quantified feature effects.

Which pairing of model and preprocessing fits both goals cleanly?

- [ ] **A.** Goal 1: `LogisticRegression` with `pre_plain`; Goal 2: `KMeans` with `StandardScaler`.
- [ ] **B.** Goal 1: `RandomForestClassifier` with `pre_plain`; Goal 2: `KMeans` with `OneHotEncoder`.
- [ ] **C.** Goal 1: `StandardScaler` + `KMeans` (unsupervised clustering); Goal 2: `ColumnTransformer(OneHotEncoder(drop="if_binary") + StandardScaler)` + `LogisticRegression` (interpretable supervised classification).
- [ ] **D.** Goal 1: `CNN` on raw numbers; Goal 2: `KMeans(n_clusters=2)` evaluated with WCSS.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Goal 1 has no target labels (so Logistic Regression cannot train), and Goal 2 is labeled supervised classification (so K-Means is not appropriate).
- **Option B (Incorrect):** Both tasks are assigned to the wrong ML paradigms.
- **Option C (Correct):** Goal 1 is unlabeled numeric segmentation → `StandardScaler` + `KMeans`. Goal 2 is labeled binary classification requiring regulatory explainability → `ColumnTransformer` (OHE + scaling) + `LogisticRegression` so scaled coefficients quantify direction and magnitude.
- **Option D (Incorrect):** CNNs are not meant for 4-column tabular clustering, and WCSS does not evaluate labeled default prediction.

</details>

---

### 94. Question

An analyst prepares a 3-feature customer dataset (`annual_spend_usd`, `loyalty_years`, `visit_freq`) for K-Means, accidentally forgets to drop a redundant column `annual_spend_cents = annual_spend_usd × 100`, and applies `StandardScaler` to all 4 columns before fitting `KMeans`.

How does keeping both `annual_spend_usd` and `annual_spend_cents` affect K-Means even after `StandardScaler`?

- [ ] **A.** `StandardScaler` automatically detects the duplicate linear relationship and drops `annual_spend_cents`.
- [ ] **B.** It has zero effect on Euclidean distances because both columns have mean `0` and standard deviation `1`.
- [ ] **C.** `KMeans` throws a singular-matrix `LinAlgError` identical to OLS multicollinearity.
- [ ] **D.** After standardization, both spend columns produce identical z-scores, causing spend differences to be summed **twice** in squared Euclidean distance—effectively giving spend `2×` the weight of `loyalty_years` and `visit_freq`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `StandardScaler` transforms every column independently and never drops collinear or duplicate columns.
- **Option B (Incorrect):** Because squared Euclidean distance sums across all columns, two identical standardized copies contribute `Δz_spend² + Δz_spend² = 2 × Δz_spend²`, silently double-weighting spend!
- **Option C (Incorrect):** Unlike closed-form OLS matrix inversion `(XᵀX)⁻¹`, K-Means does not invert any covariance matrix and will run without error—making duplicate-column weighting a silent distortion.
- **Option D (Correct):** Duplicate or nearly redundant features silently inflate their effective weight in Euclidean distance, biasing clusters toward the duplicated dimension. Dropping exact redundant columns before scaling avoids this distortion.

</details>

---

### 95. Question

A 2D scaled K-Means model has three converged centroids:
- `C1 = (0, 1)`
- `C2 = (6, 9)`
- `C3 = (3, 2)`

A new point arrives at `P = (3, 5)`.

Compute the Euclidean distances to all three centroids and identify the assigned cluster.

- [ ] **A.** `d(P, C1) = 3.0`, `d(P, C2) = 5.0`, `d(P, C3) = 5.0` → Assigned to `C1`.
- [ ] **B.** `d(P, C1) = 7.0`, `d(P, C2) = 7.0`, `d(P, C3) = 3.0` → Assigned to `C3`.
- [ ] **C.** `d(P, C1) = 5.0`, `d(P, C2) = 5.0`, `d(P, C3) = 3.0` → Assigned to `C3`.
- [ ] **D.** `d(P, C1) = 5.0`, `d(P, C2) = 3.0`, `d(P, C3) = 5.0` → Assigned to `C2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** This swaps the distances of `C1` (`5.0`) and `C3` (`3.0`).
- **Option B (Incorrect):** `7.0` is the Manhattan (L1) distance `|3 − 0| + |5 − 1| = 3 + 4 = 7`, not the Euclidean distance.
- **Option C (Correct):**
  - `d(P, C1) = √((3 − 0)² + (5 − 1)²) = √(9 + 16) = √25 = 5.0`
  - `d(P, C2) = √((3 − 6)² + (5 − 9)²) = √(9 + 16) = √25 = 5.0`
  - `d(P, C3) = √((3 − 3)² + (5 − 2)²) = √(0 + 9) = √9 = 3.0`
  Since `3.0` is the smallest distance, `P` joins `C3`.
- **Option D (Incorrect):** `d(P, C2)` is `5.0`, not `3.0`.

</details>

---

### 96. Question

An analytics team reviews a complete K-Means evaluation summary for a regional pharmacy chain:

| K | WCSS | Silhouette Score |
| :-: | :---: | :---: |
| 2 | 740 | 0.54 |
| 3 | 360 | 0.50 |
| 4 | 335 | 0.32 |
| 5 | 318 | 0.27 |

Cluster averages at `K = 3`:

| Metric | Cluster 0 | Cluster 1 | Cluster 2 |
| :--- | :---: | :---: | :---: |
| Annual Rx Spend (USD) | 4,200 | 1,650 | 420 |
| Refills / Year | 28 | 11 | 3 |
| Store Tenure (Years) | 4.1 | 4.3 | 3.9 |

Which three conclusions are solidly supported by both tables?

- [ ] **A.** The elbow clearly sits at `K = 3` (`WCSS` plunges by `380` from `K = 2 → 3`, then by only `25` from `K = 3 → 4`).
- [ ] **B.** Silhouette slightly favors `K = 2` (`0.54` vs `0.50`), creating a minor metric conflict that is well-resolved in favor of `K = 3` because `Annual Rx Spend` and `Refills / Year` cleanly separate three distinct customer tiers.
- [ ] **C.** `Store Tenure` is the single most discriminating feature across the three pharmacy clusters.
- [ ] **D.** Choosing `K = 5` solely because its WCSS (`318`) is lowest would hurt cluster quality, as shown by the sharp drop in Silhouette Score to `0.27`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `740 → 360` (`−380`) followed by `360 → 335` (`−25`) and `335 → 318` (`−17`) forms a textbook elbow at `K = 3`.
- **Option B (Correct):** `0.50` at `K = 3` is very close to `0.54` at `K = 2`, while the `K = 3` profile reveals three cleanly separated usage tiers (high, medium, and low Rx engagement).
- **Option C (Incorrect):** `Store Tenure` barely moves across clusters (`4.1`, `4.3`, `3.9` years), making it the *least* discriminating variable.
- **Option D (Correct):** Moving from `K = 3` to `K = 5` cuts WCSS trivially (`360 → 318`) while collapsing Silhouette from `0.50` down to `0.27`, confirming over-segmentation.

</details>

---

### 97. Question

A data scientist wants to use K-Means cluster IDs as an **extra engineered feature** inside a supervised churn prediction model (`LogisticRegression`). They write:

```python
# Fit scaling & K-Means on the FULL dataset before splitting
X_all_scaled = StandardScaler().fit_transform(X)
X["cluster_id"] = KMeans(n_clusters=3, random_state=42, n_init=10).fit_predict(X_all_scaled)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

Why is this setup problematic when clustering is used as feature engineering for a supervised task?

- [ ] **A.** Because K-Means cluster IDs can never be used as input features to a supervised model.
- [ ] **B.** Because fitting `StandardScaler` and `KMeans` on the full dataset *before* `train_test_split` leaks test-set distribution information into the scaler statistics and centroid locations; both must be fit on `X_train` only, then `.transform()` and `.predict()` applied to `X_test`.
- [ ] **C.** Because `train_test_split` fails whenever a column is named `"cluster_id"`.
- [ ] **D.** Because supervised models cannot accept integer feature columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Using cluster IDs (one-hot encoded) or distances to centroids as engineered features in a supervised pipeline is a valid and popular technique—as long as it is fit leakage-free on training data only.
- **Option B (Correct):** While standalone exploratory clustering has no train/test split, the moment clustering becomes a feature-engineering step inside a **supervised** evaluation pipeline, fitting `StandardScaler` and `KMeans` across `X_test` leaks test information into training. Fit both strictly on `X_train`, then call `kmeans.predict(scaler.transform(X_test))` for `X_test`.
- **Option C (Incorrect):** `train_test_split` imposes no column-name restrictions.
- **Option D (Incorrect):** Supervised models accept integer (and one-hot encoded nominal) columns normally.

</details>

---

### 98. Question

For a point `Z` in Cluster 1 of a three-cluster model:
- Mean distance to other points in Cluster 1 (`own cluster`): `4.0`
- Mean distance to points in Cluster 2: `4.0`
- Mean distance to points in Cluster 3: `7.0`

Using `s(Z) = (b − a) / max(a, b)`, **what is `s(Z)` and what does it mean?**

- [ ] **A.** `0.000` — point `Z` lies directly on the boundary between Cluster 1 and Cluster 2.
- [ ] **B.** `0.429` — point `Z` is cleanly separated because Cluster 3 is at distance `7.0`.
- [ ] **C.** `−0.429` — point `Z` is strongly misassigned.
- [ ] **D.** `1.000` — because `a` and `b` are equal (`4.0 / 4.0 = 1.0`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `a = 4.0` and `b = min(4.0, 7.0) = 4.0` (nearest other cluster is Cluster 2). Thus `s(Z) = (4.0 − 4.0) / max(4.0, 4.0) = 0 / 4.0 = 0.000`, indicating `Z` sits right on the overlapping boundary between Cluster 1 and Cluster 2.
- **Option B (Incorrect):** `0.429` (`(7 − 4) / 7`) mistakenly uses Cluster 3 (`7.0`) instead of the *nearest* neighboring cluster (`4.0`).
- **Option C (Incorrect):** `s(Z)` is only negative when `b < a`; here `b == a`.
- **Option D (Incorrect):** The formula subtracts `a` from `b` (`(b − a) / max(a, b)`), not `b / a`.

</details>

---

### 99. Question

Review the four summary statements below spanning Clustering, Preprocessing, and Model Explainability.

Which three statements are TRUE?

- [ ] **A.** Pure unsupervised clustering does not use a train/test split because there are no ground-truth target labels to test against.
- [ ] **B.** `OneHotEncoder(drop="if_binary")` keeps a single dummy column for a 2-category feature because the second dummy column is completely redundant.
- [ ] **C.** Raising `max_iter` from `300` to `1000` fixes unscaled features in K-Means so small-range variables contribute equally to Euclidean distance.
- [ ] **D.** Lasso (L1) regularization can drive weak feature coefficients to exact zero, whereas Ridge (L2) shrinks them to small non-zero values while retaining every feature.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Without ground-truth labels `y`, there is no held-out label target to score test accuracy against; the full scaled matrix is clustered and evaluated via internal metrics and profiling.
- **Option B (Correct):** For a binary feature (`yes`/`no`), `col_no = 1 − col_yes`, so one column captures 100% of the information.
- **Option C (Incorrect):** `max_iter` only caps Lloyd iterations per run; no number of iterations can fix unscaled Euclidean distances—only feature scaling (`StandardScaler`) fixes that.
- **Option D (Correct):** L1 induces sparsity (feature elimination), while L2 shrinks weights smoothly toward zero without eliminating features.

</details>

---

### 100. Question

Your team has finalized a `K = 3` K-Means customer segmentation model built on four numeric features scaled with `StandardScaler`. Engineering asks which trained Python objects must be serialized (e.g., via `joblib.dump`) and loaded into the live scoring microservice so new customer sign-ups are routed into the exact same three segments.

What must be saved and deployed to production?

- [ ] **A.** Only the fitted `KMeans` object, because `KMeans` automatically stores the original column means and standard deviations internally.
- [ ] **B.** Only the fitted `StandardScaler` object, because centroids can be recomputed from one new customer row.
- [ ] **C.** Only the final `df["cluster"]` labels column from training, because live scoring looks up new customers by `customer_id`.
- [ ] **D.** Both the fitted `StandardScaler` and the fitted `KMeans` estimator (ideally bundled together inside a single scikit-learn `Pipeline`), so every incoming customer is scaled with the exact training `μ` and `σ` before calling `.predict()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `KMeans` only knows about the scaled matrix it was trained on; it has zero knowledge of the original `StandardScaler` parameters (`mean_` and `scale_`).
- **Option B (Incorrect):** Without the fitted `KMeans` centroids (`cluster_centers_`), the microservice cannot compute nearest-centroid distances.
- **Option C (Incorrect):** Brand-new sign-ups do not exist in the historical training DataFrame; they must be scored dynamically from their features.
- **Option D (Correct):** Bundling `Pipeline([("scaler", StandardScaler()), ("kmeans", KMeans(...))])` and serializing that single pipeline guarantees that `pipe.predict(X_new)` automatically applies `scaler.transform(X_new)` followed by `kmeans.predict(...)` with zero train/serve skew.

</details>

---
