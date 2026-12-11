# Clustering Objective Test — Set 02

**Focus:** Feature Scaling, Euclidean Distance & Centroid Assignment Math (Questions 11–20)

---

### 11. Question

A retail banking analyst runs K-Means on two raw customer columns: `monthly_income` (ranging from 30,000 to 120,000) and `num_dependents` (ranging from 0 to 5).

```python
X = df[["monthly_income", "num_dependents"]]
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["cluster"] = kmeans.fit_predict(X)
```

When inspecting the resulting segments, all three clusters separate cleanly by `monthly_income`, while `num_dependents` has nearly identical averages across all three clusters.

What caused this outcome, and how should it be corrected?

- [ ] **A.** `n_clusters=3` is too small for two features; increasing `n_clusters` to 6 forces K-Means to use `num_dependents`.
- [ ] **B.** `monthly_income` spans tens of thousands while `num_dependents` spans single digits, so income dominates Euclidean distance; apply `StandardScaler` to `X` before fitting K-Means.
- [ ] **C.** `num_dependents` is an integer column, and K-Means ignores integer columns unless cast to float64.
- [ ] **D.** `n_init=10` is too small for raw currency features; increasing `n_init=100` removes the scale imbalance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding more clusters only slices the `monthly_income` axis into finer bands; it does not stop the large-scale variable from dominating distance calculations.
- **Option B (Correct):** K-Means relies on squared Euclidean distance. A 10,000-unit difference in income contributes `10,000² = 100,000,000` to squared distance, dwarfing a 4-dependent difference (`4² = 16`). Standardizing both columns with `StandardScaler` puts them on a common unitless scale (mean 0, standard deviation 1).
- **Option C (Incorrect):** Scikit-learn automatically handles integer numeric columns alongside floats. The issue is magnitude scale, not data type.
- **Option D (Incorrect):** `n_init` only changes how many random centroid initializations are attempted; every single run still computes unscaled Euclidean distances dominated by `monthly_income`.

</details>

---

### 12. Question

A fitted K-Means model on two standardized variables has three final centroids:

| Centroid | x-coordinate | y-coordinate |
| :--- | :---: | :---: |
| C1 | 0 | 3 |
| C2 | 5 | 3 |
| C3 | 3 | 9 |

A new observation arrives at scaled coordinates `P = (2, 7)`. Using Euclidean distance `d = √((x₂ − x₁)² + (y₂ − y₁)²)`, **which cluster will `P` be assigned to?**

- [ ] **A.** C1, with a distance of approximately 4.47.
- [ ] **B.** C2, with a distance of exactly 5.00.
- [ ] **C.** C3, with a distance of approximately 2.24.
- [ ] **D.** C1 and C3 tie because both are within 4 units of `P` on the y-axis.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `d(P, C1) = √((2 − 0)² + (7 − 3)²) = √(4 + 16) = √20 ≈ 4.47`. This is larger than the distance to C3, so C1 does not win.
- **Option B (Incorrect):** `d(P, C2) = √((2 − 5)² + (7 − 3)²) = √(9 + 16) = √25 = 5.00`. This is the farthest centroid, not the nearest.
- **Option C (Correct):** `d(P, C3) = √((2 − 3)² + (7 − 9)²) = √(1 + 4) = √5 ≈ 2.24`. Because 2.24 is the smallest of the three distances (2.24 < 4.47 < 5.00), `P` is assigned to C3.
- **Option D (Incorrect):** Euclidean distance combines squared differences across all coordinates simultaneously; there is no tie here (`2.24 ≠ 4.47`).

</details>

---

### 13. Question

A logistics team clusters warehouse packages using `weight_kg` and `length_m` without feature scaling. A software update changes the export unit of length from meters (`length_m`) to millimeters (`length_mm`, multiplying every length value by 1,000), while `weight_kg` stays unchanged.

What happens when K-Means is refitted on the unscaled data after this unit change?

- [ ] **A.** Cluster assignments can change completely because `length_mm` now contributes `1,000,000×` more to squared Euclidean distances than `length_m` did.
- [ ] **B.** Cluster assignments stay strictly identical because converting meters to millimeters is a linear unit conversion that K-Means ignores.
- [ ] **C.** Only the centroid labels (`0, 1, 2`) swap names; the underlying package groupings remain mathematically unchanged.
- [ ] **D.** K-Means automatically detects metric unit prefixes and rescales millimeters back to meters internally.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** K-Means is **not** scale-invariant. Multiplying one coordinate by 1,000 multiplies its squared distance contribution by `1,000² = 1,000,000`, overwhelming `weight_kg` and producing completely different partitions unless features are scaled first.
- **Option B (Incorrect):** Unlike decision tree threshold splits (which are invariant to monotonic rescaling), Euclidean distance changes dramatically whenever one axis is stretched relative to another.
- **Option C (Incorrect):** The physical partitions themselves change—not just the label IDs—because distance ratios between package pairs are altered.
- **Option D (Incorrect):** K-Means operates purely on raw numerical arrays and has no awareness of physical units like meters or kilograms.

</details>

---

### 14. Question

An ML engineer trains a customer segmentation pipeline on 20,000 historical customers (`X_hist`) and later scores a batch of 5 new sign-ups (`X_new`) using the code below:

```python
scaler = StandardScaler()
X_hist_scaled = scaler.fit_transform(X_hist)

kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
kmeans.fit(X_hist_scaled)

# Scoring 5 newly arrived customers
X_new_scaled = scaler.fit_transform(X_new)
new_clusters = kmeans.predict(X_new_scaled)
```

What critical bug exists in the scoring step, and how do you fix it?

- [ ] **A.** `kmeans.predict()` should be replaced with `kmeans.fit_predict(X_new_scaled)` so centroids adapt to the 5 new customers.
- [ ] **B.** `StandardScaler` cannot transform a batch smaller than 10 rows; pad `X_new` with zeros first.
- [ ] **C.** `kmeans.fit(X_hist_scaled)` must be called a second time on `X_new_scaled` before predicting.
- [ ] **D.** `scaler.fit_transform(X_new)` recomputes a brand-new mean and standard deviation from just 5 rows instead of using the historical scaling parameters; replace it with `scaler.transform(X_new)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Calling `fit_predict(X_new_scaled)` would discard the historical centroids and refit a 4-cluster model on just 5 customers, destroying consistency with historical segments.
- **Option B (Incorrect):** `scaler.transform()` works cleanly on any batch size, even a single customer row (`shape (1, m)`).
- **Option C (Incorrect):** Refitting `kmeans` overwrites the learned historical centroids.
- **Option D (Correct):** The centroids learned by `kmeans` live in the coordinate space defined by `X_hist`'s mean and standard deviation. Calling `fit_transform(X_new)` overwrites the scaler with the 5 new rows' mean and std, placing them in an incompatible coordinate space. Using `scaler.transform(X_new)` maps them into the exact historical feature space.

</details>

---

### 15. Question

A telecom analyst runs K-Means on three scaled features (`x`, `y`, `z`) and obtains two centroids:
- `C1 = (1, 1, 6)`
- `C2 = (3, 4, 0)`

A new subscriber has scaled feature vector `Q = (1, 4, 2)`.

Which centroid is closer to `Q` in 3D Euclidean space, and what is the distance?

- [ ] **A.** `C1`, at a distance of 5.00
- [ ] **B.** `C2`, at a distance of approximately 2.83
- [ ] **C.** `C1`, at a distance of approximately 2.83
- [ ] **D.** `C2`, at a distance of exactly 4.00

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `d(Q, C1) = √((1 − 1)² + (4 − 1)² + (2 − 6)²) = √(0 + 9 + 16) = √25 = 5.00`. Although 5.00 is the correct distance to `C1`, it is larger than the distance to `C2`.
- **Option B (Correct):** `d(Q, C2) = √((1 − 3)² + (4 − 4)² + (2 − 0)²) = √(4 + 0 + 4) = √8 ≈ 2.83`. Since `2.83 < 5.00`, `Q` is assigned to `C2`.
- **Option C (Incorrect):** This swaps the computed distances of `C1` (5.00) and `C2` (2.83).
- **Option D (Incorrect):** `4.00` is the Manhattan (L1) distance `|1 − 3| + |4 − 4| + |2 − 0| = 2 + 0 + 2 = 4`, not the Euclidean (L2) distance used by K-Means.

</details>

---

### 16. Question

An analyst applies `StandardScaler().fit_transform(X)` to a numeric feature matrix `X` before running K-Means.

Which two statements accurately describe the transformed columns?

- [ ] **A.** Each column is centered to have a mean of 0 and scaled to have a standard deviation of 1.
- [ ] **B.** Every value in every column is guaranteed to fall strictly inside the interval `[0, 1]`.
- [ ] **C.** Features originally measured in vastly different units (such as dollars vs. years) now contribute comparably to Euclidean distances.
- [ ] **D.** Any heavily right-skewed variable is automatically converted into a symmetric normal (bell-curve) distribution.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** `StandardScaler` computes `z = (x − μ) / σ` for each column, giving every scaled feature a mean of 0 and a standard deviation of 1.
- **Option B (Incorrect):** Bounding values to `[0, 1]` is the behavior of `MinMaxScaler`, not `StandardScaler`. Standardized z-scores can be negative and can exceed `+1` or `−1` (e.g., `−2.5` or `+3.2`).
- **Option C (Correct):** By removing raw unit magnitudes and setting each column's spread to `σ = 1`, `StandardScaler` prevents high-magnitude variables from overpowering small-magnitude variables in distance calculations.
- **Option D (Incorrect):** Standardization is a linear shift-and-scale transformation; it preserves the exact shape and skewness of a distribution rather than making it Gaussian.

</details>

---

### 17. Question

Consider two customers represented by unscaled `annual_spend` (in dollars) and `loyalty_years`:

| Customer | `annual_spend` | `loyalty_years` |
| :--- | :---: | :---: |
| Customer A | 50,000 | 2 |
| Customer B | 50,100 | 8 |

In the full dataset, `annual_spend` ranges from 10,000 to 60,000 (std ≈ 15,000), while `loyalty_years` ranges from 1 to 8 (std ≈ 2).

Why is the raw squared Euclidean distance between Customer A and Customer B misleading?

- [ ] **A.** Because `loyalty_years` contributes `36`, which is too large compared to `annual_spend`.
- [ ] **B.** Because Euclidean distance cannot be computed when both columns are positive numbers.
- [ ] **C.** Because the two customers have identical annual spend, making the raw distance equal to zero.
- [ ] **D.** Because the tiny 100-dollar spend gap contributes `100² = 10,000` (99.6% of squared distance), while the huge 6-year loyalty gap contributes only `6² = 36` (0.4%).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** The opposite is true—`36` is tiny compared to `10,000`, so `loyalty_years` is virtually ignored.
- **Option B (Incorrect):** Euclidean distance works on any real numbers (positive, negative, or zero).
- **Option C (Incorrect):** Their annual spends differ by 100 (`50,100 − 50,000`), not zero.
- **Option D (Correct):** On raw units, `Δspend² = 100² = 10,000` dominates `Δloyalty² = 6² = 36` (`10,000 / 10,036 = 99.64%`), even though 100 dollars is only `0.0067` standard deviations while 6 loyalty years is `3.0` standard deviations! Scaling fixes this distortion completely.

</details>

---

### 18. Question

A teammate claims: *"In K-Means prediction, if a new point is reasonably close to Centroid 1, it gets assigned to Centroid 1 because Centroid 1 was initialized first and checked before Centroids 2 and 3."*

Which statement correctly evaluates this claim?

- [ ] **A.** False — initialization order plays no role in assignment; K-Means computes distances to all centroids and assigns the point strictly to the closest centroid.
- [ ] **B.** True — K-Means uses a greedy threshold check in centroid index order (`C1 → C2 → C3`) and stops as soon as any distance is below 5.0.
- [ ] **C.** True — Centroid 1 always has priority during `.predict()`, whereas `.fit()` checks all centroids.
- [ ] **D.** False — K-Means assigns new points to the centroid that currently contains the largest number of training samples.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** During both fitting and prediction, K-Means calculates the Euclidean distance from the observation to **every** centroid and selects `argmin_k distance(x, C_k)`. Initialization order has no effect on which centroid is closer.
- **Option B (Incorrect):** K-Means has no greedy distance cutoff like "below 5.0"; it always evaluates all K centroids.
- **Option C (Incorrect):** `.predict()` applies the exact same nearest-centroid rule used in the assignment step of `.fit()`.
- **Option D (Incorrect):** Cluster population size does not factor into K-Means nearest-centroid assignment—only distance to the centroid coordinates matters.

</details>

---

### 19. Question

A data scientist is evaluating scaling choices before running K-Means on a numeric customer table containing `annual_spend`, `visit_frequency`, and `tenure_months`.

Which three statements about scaling for K-Means are correct?

- [ ] **A.** Leaving features unscaled allows whichever variable has the largest numeric range to dominate cluster formation.
- [ ] **B.** If a column contains a few extreme outliers, `MinMaxScaler` can squash the vast majority of normal points into a tiny fraction of `[0, 1]`.
- [ ] **C.** Applying `StandardScaler` automatically determines the optimal number of clusters `K`.
- [ ] **D.** Any new customer record passed to `kmeans.predict()` must be transformed using the exact same fitted scaler object used during training.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Because Euclidean distance sums squared coordinate differences, variables with large numerical ranges overpower smaller-range features unless scaled.
- **Option B (Correct):** `MinMaxScaler` scales using `(x − min) / (max − min)`. One extreme outlier stretches `max − min`, compressing normal observations tightly together.
- **Option C (Incorrect):** Scaling prepares the feature geometry, but `K` remains a hyperparameter that must still be chosen using methods such as the elbow plot, silhouette score, and business profiling.
- **Option D (Correct):** New observations must be projected into the exact same standardized space via `scaler.transform(X_new)` so distances to the learned centroids remain valid.

</details>

---

### 20. Question

A marketing engineer fits K-Means on `X_scaled` (standardized `annual_spend` and `loyalty_years`) and gets centroids near `(−1.1, 0.4)`, `(0.1, −0.8)`, and `(1.3, 0.6)`. The engineer then runs:

```python
new_customer = [[45000, 4]]
pred = kmeans.predict(new_customer)
```

Why will `pred` almost certainly be unreliable?

- [ ] **A.** `kmeans.predict()` only accepts a pandas DataFrame, never a Python nested list.
- [ ] **B.** `n_clusters=3` cannot score a single row; at least 3 new customers must be passed at once.
- [ ] **C.** `new_customer` is in raw unscaled units (`45000, 4`), whereas the centroids live in standardized z-score coordinates around `−1` to `+1`, so the point sits thousands of units away from every centroid.
- [ ] **D.** `kmeans.predict()` automatically deletes the learned centroids after the first call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn accepts 2D array-like inputs including nested lists, NumPy arrays, and DataFrames.
- **Option B (Incorrect):** A fitted `KMeans` model can predict the cluster for a single observation (`shape (1, 2)`) without issue.
- **Option C (Correct):** Because `kmeans` was trained on scaled features (`mean = 0, std = 1`), passing raw `[45000, 4]` compares `45000` directly against z-score centroids like `1.3`. The point will always land nearest whichever centroid happens to have the largest positive x-coordinate, regardless of its true profile. It must be passed as `kmeans.predict(scaler.transform(new_customer))`.
- **Option D (Incorrect):** Calling `.predict()` is read-only and never modifies or deletes the fitted centroids.

</details>

---
