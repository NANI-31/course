# Clustering Objective Test — Set 04

**Focus:** Scikit-Learn `KMeans` API, Hyperparameters (`n_clusters`, `n_init`, `max_iter`, `random_state`) & Debugging (Questions 31–40)

---

### 31. Question

A data scientist writes the following scikit-learn setup on a standardized customer matrix `X_scaled`:

```python
from sklearn.cluster import KMeans

kmeans = KMeans(n_clusters=4, random_state=42, n_init=10, max_iter=300)
labels = kmeans.fit_predict(X_scaled)
```

Which two statements accurately describe the parameters in this snippet?

- [ ] **A.** `n_clusters=4` is a user-chosen hyperparameter rather than a value learned automatically from the data.
- [ ] **B.** `max_iter=300` controls how many separate random initializations K-Means runs before choosing the best one.
- [ ] **C.** `random_state=42` guarantees that the model always discovers the exact global optimum on any dataset.
- [ ] **D.** `n_init=10` runs K-Means with 10 different starting centroid configurations and retains the single best solution based on lowest inertia.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** `K` (`n_clusters`) is a hyperparameter chosen by the practitioner (using tools like the elbow curve, silhouette score, and business context); K-Means does not infer `K` during training.
- **Option B (Incorrect):** `max_iter` caps the maximum number of Lloyd iterations *within each individual run*. The number of separate centroid starts is controlled by `n_init`.
- **Option C (Incorrect):** `random_state=42` guarantees *reproducibility* (identical results across reruns), not mathematical optimality.
- **Option D (Correct):** Because initial centroid placement can lead to different local minima, `n_init=10` executes 10 full starts and keeps the one achieving the lowest WCSS (`inertia_`).

</details>

---

### 32. Question

An ML engineer is comparing three methods on a scikit-learn `KMeans` estimator: `.fit()`, `.predict()`, and `.fit_predict()`.

Which statement accurately distinguishes these three methods?

- [ ] **A.** `.fit(X_scaled)` returns the array of cluster labels directly, while `.fit_predict(X_scaled)` returns `None`.
- [ ] **B.** `.predict(X_new)` recalculates and permanently updates the model's centroids using the new observations.
- [ ] **C.** `.fit_predict(X_scaled)` learns the centroids from `X_scaled` and immediately returns each row's cluster label, whereas `.predict(X_new_scaled)` assigns new points to the existing frozen centroids without refitting.
- [ ] **D.** `.fit_predict()` can only be called after `.fit()` has already been called once on the same estimator.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `.fit()` returns the fitted estimator object (`self`), not the cluster label array (the labels are stored in `kmeans.labels_`). `.fit_predict()` returns the 1D NumPy array of cluster labels.
- **Option B (Incorrect):** `.predict()` never modifies `cluster_centers_`; it only computes distances to the already-learned centroids and returns nearest-centroid indices.
- **Option C (Correct):** `.fit_predict(X_scaled)` is a convenient shorthand equivalent to calling `.fit(X_scaled)` followed by retrieving `kmeans.labels_`. Later, `.predict(X_new_scaled)` assigns unseen scaled data to the fixed centroids.
- **Option D (Incorrect):** `.fit_predict()` performs fitting from scratch on its own; calling `.fit()` beforehand is unnecessary.

</details>

---

### 33. Question

After running `kmeans.fit(X_scaled)` on a dataset with 1,000 rows and 4 features (`n_clusters=3`), an engineer inspects four fitted attributes:

| Attribute | Description |
| :--- | :--- |
| `kmeans.cluster_centers_` | ? |
| `kmeans.labels_` | ? |
| `kmeans.inertia_` | ? |
| `kmeans.n_iter_` | ? |

Which row correctly matches all four attributes to their outputs?

- [ ] **A.** `cluster_centers_`: shape `(1000, 3)`; `labels_`: total WCSS; `inertia_`: iteration count; `n_iter_`: shape `(3, 4)`.
- [ ] **B.** `cluster_centers_`: shape `(3, 4)` centroid coordinates; `labels_`: length-1000 cluster assignments; `inertia_`: total WCSS scalar; `n_iter_`: number of iterations run until convergence.
- [ ] **C.** `cluster_centers_`: length-3 cluster counts; `labels_`: shape `(3, 4)` centroids; `inertia_`: average silhouette score; `n_iter_`: value of `n_init`.
- [ ] **D.** `cluster_centers_`: shape `(4, 3)` transposed matrix; `labels_`: probabilities `(1000, 3)`; `inertia_`: mean Euclidean distance; `n_iter_`: maximum allowed iterations (`max_iter`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Every attribute description is scrambled; `cluster_centers_` has shape `(n_clusters, n_features) = (3, 4)`, not `(1000, 3)`.
- **Option B (Correct):** `cluster_centers_` holds the `(3, 4)` coordinates of the 3 centroids across 4 features; `labels_` holds the cluster ID (`0, 1, 2`) for each of the 1,000 rows; `inertia_` stores the final Within-Cluster Sum of Squares (WCSS); `n_iter_` records how many iterations the winning run took to converge.
- **Option C (Incorrect):** `inertia_` is WCSS, never the silhouette score, and `n_iter_` is the actual iteration count, not `n_init`.
- **Option D (Incorrect):** K-Means produces hard integer assignments in `labels_`, not `(1000, 3)` probabilities, and `cluster_centers_` is `(n_clusters, n_features)`.

</details>

---

### 34. Question

A data analyst tries to cluster a retail customer table containing `annual_spend`, `loyalty_years`, and `region` (`"North"`, `"South"`, `"West"`) directly with `KMeans`:

```python
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
kmeans.fit(df[["annual_spend", "loyalty_years", "region"]])
```

Python immediately raises:

```rust
ValueError: could not convert string to float: 'North'
```

What caused this error, and what is the proper remedy?

- [ ] **A.** K-Means requires strictly numeric inputs to calculate Euclidean distances; either drop non-numeric text columns or encode categorical columns numerically (e.g., via `OneHotEncoder`) and scale features appropriately before fitting.
- [ ] **B.** `n_clusters=3` conflicts with the 3 string values in `region`; set `n_clusters=4` to resolve the error.
- [ ] **C.** Scikit-learn's `KMeans` only supports uppercase strings; convert `"North"` to `"NORTH"`.
- [ ] **D.** Replace `fit()` with `fit_predict()` because `fit_predict()` automatically handles string columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Euclidean distance is defined only on numeric vectors. Passing raw string categories like `"North"` triggers a `ValueError` during float conversion. Categorical variables must be encoded (or excluded if clustering purely on numeric behavioral metrics) before fitting K-Means.
- **Option B (Incorrect):** The number of clusters has nothing to do with string-to-float conversion errors.
- **Option C (Incorrect):** Uppercase strings are still strings and cannot be converted to floating-point numbers.
- **Option D (Incorrect):** `fit_predict()` calls `fit()` internally and raises the exact same `ValueError`.

</details>

---

### 35. Question

When fitting K-Means on a scaled banking dataset, an engineer encounters:

```rust
ValueError: Input X contains NaN.
KMeans does not accept missing values encoded as NaN natively.
```

Why does `KMeans` reject `NaN` values, and how should the pipeline handle them?

- [ ] **A.** Pass `skip_na=True` directly into `KMeans(n_clusters=3, skip_na=True)`.
- [ ] **B.** Convert all `NaN` values to the string `"missing"` so `KMeans` treats them as a separate cluster.
- [ ] **C.** Increase `n_init=50` so that random starts skip rows containing `NaN`.
- [ ] **D.** Euclidean distance and centroid means are undefined when coordinates are `NaN`; impute missing numeric values (e.g., with `SimpleImputer(strategy="median")`) or drop incomplete rows before scaling and fitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Scikit-learn's `KMeans` has no `skip_na` parameter.
- **Option B (Incorrect):** Replacing `NaN` with a string causes a `ValueError: could not convert string to float`.
- **Option C (Incorrect):** `n_init` only repeats initialization; every initialization still fails immediately on input validation when `NaN` is present.
- **Option D (Correct):** Distance computations `(x_j − c_j)²` propagate `NaN` across the entire sum. Missing values must be imputed (e.g., `SimpleImputer` inside a `Pipeline`) or removed prior to fitting `StandardScaler` and `KMeans`.

</details>

---

### 36. Question

A junior teammate asks how `KMeans(n_clusters=3, n_init=10, random_state=42)` combines the results of its 10 separate runs.

What does scikit-learn actually do with the 10 runs?

- [ ] **A.** It averages the 10 sets of final centroids element-by-element to produce a blended ensemble centroid.
- [ ] **B.** It takes a majority vote of cluster labels across the 10 runs for every single data point.
- [ ] **C.** It compares the final inertia (WCSS) of all 10 runs and keeps only the single run with the lowest inertia.
- [ ] **D.** It keeps all 10 models in memory and randomly picks one each time `.predict()` is called.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Averaging centroids across different runs would be invalid because cluster labels (`0, 1, 2`) are arbitrarily permuted from run to run, and averaging two distinct local minima can land in a poor region.
- **Option B (Incorrect):** Because label indices permute across starts, raw majority voting on IDs `0, 1, 2` is meaningless without label alignment.
- **Option C (Correct):** `n_init=10` runs K-Means 10 independent times from 10 different initial centroid seeds and retains strictly the winning single run with the lowest `inertia_` (WCSS).
- **Option D (Incorrect):** After fitting finishes, only the single best run's centroids and labels are stored.

</details>

---

### 37. Question

An analyst trains K-Means with `max_iter=300` and inspects `kmeans.n_iter_`, which prints `14`. The analyst then suggests raising `max_iter=2000` hoping to get tighter clusters and lower WCSS.

What will happen when the analyst reruns the exact same code with `max_iter=2000`?

- [ ] **A.** WCSS will drop significantly because K-Means gets 1,700 additional updates to refine centroids.
- [ ] **B.** Nothing will change — the model already converged at iteration 14, far below 300, so raising the upper cap has zero effect.
- [ ] **C.** The model will overfit the dataset by running all 2,000 iterations regardless of convergence.
- [ ] **D.** `kmeans.cluster_centers_` will double in size because more iterations split existing clusters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because centroids already stopped moving at iteration 14, iterations 15 through 2,000 never execute.
- **Option B (Correct):** `max_iter` is only a safety ceiling. Once convergence is reached (`n_iter_ = 14 < 300`), the loop terminates immediately. Increasing `max_iter` only matters when `n_iter_ == max_iter` (indicating early termination before convergence).
- **Option C (Incorrect):** K-Means stops automatically upon convergence; it does not keep iterating unnecessarily up to `max_iter`.
- **Option D (Incorrect):** `cluster_centers_` always has shape `(n_clusters, n_features)` regardless of `max_iter`.

</details>

---

### 38. Question

An engineer fits `StandardScaler` and `KMeans(n_clusters=3)` on `annual_spend` and `loyalty_years`. When printing `kmeans.cluster_centers_`, the centroids appear as z-scores such as `[1.28, -0.45]`, which business stakeholders struggle to interpret.

Which line of code converts `kmeans.cluster_centers_` back into the original dollar and year units?

- [ ] **A.** `scaler.inverse_transform(kmeans.cluster_centers_)`
- [ ] **B.** `kmeans.inverse_predict(kmeans.cluster_centers_)`
- [ ] **C.** `scaler.fit_transform(kmeans.cluster_centers_)`
- [ ] **D.** `kmeans.cluster_centers_ * 100`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `scaler.inverse_transform()` reverses `z = (x − μ) / σ` back to `x = z × σ + μ` using the exact column means and standard deviations learned during `scaler.fit_transform(X)`, turning z-score centroids into readable original units.
- **Option B (Incorrect):** `KMeans` has no `inverse_predict()` method, and it does not store the scaling statistics.
- **Option C (Incorrect):** Calling `scaler.fit_transform()` on the 3 centroids would overwrite the scaler with the mean/std of those 3 points instead of reversing the original scaling.
- **Option D (Incorrect):** Multiplying by 100 ignores both the column-specific means and the column-specific standard deviations.

</details>

---

### 39. Question

Inspect the following clustering script written by a beginner:

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df[["annual_spend", "loyalty_years"]])

km = KMeans(n_clusters=3, random_state=42, n_init=10)
km.fit(df[["annual_spend", "loyalty_years"]])

df["cluster"] = km.labels
print("Accuracy:", accuracy_score(df["annual_spend"], df["cluster"]))
```

Which three bugs are present in this script?

- [ ] **A.** `km.fit(...)` was called on the raw unscaled DataFrame instead of `X_scaled`.
- [ ] **B.** `km.labels` is missing the trailing underscore—scikit-learn stores fitted cluster assignments in `km.labels_`.
- [ ] **C.** `n_init=10` cannot be used together with `random_state=42`.
- [ ] **D.** Calling `accuracy_score(df["annual_spend"], df["cluster"])` is invalid because clustering has no ground-truth target labels and `annual_spend` is a continuous input feature.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** The script created `X_scaled` but then mistakenly fitted `km` on the unscaled columns, defeating the entire purpose of `StandardScaler`.
- **Option B (Correct):** Scikit-learn convention appends a trailing underscore to attributes learned during `.fit()`. Accessing `km.labels` raises an `AttributeError`; it must be `km.labels_`.
- **Option C (Incorrect):** `n_init=10` and `random_state=42` work seamlessly together (`random_state` seeds all 10 starts deterministically).
- **Option D (Correct):** `accuracy_score` compares discrete predicted classes against true discrete class labels (`y_true`). Comparing arbitrary cluster IDs `0, 1, 2` against continuous `annual_spend` is nonsensical and raises a `ValueError`.

</details>

---

### 40. Question

A teammate writes `kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)` without specifying the `init` argument and warns you: *"Because you omitted `init`, scikit-learn will pick 5 purely random points from the dataset, which can ruin your clusters."*

How should you respond?

- [ ] **A.** Agree and immediately add `init="random"` to avoid random starts.
- [ ] **B.** Agree and add `init="zeros"` so all centroids start cleanly at the origin `(0, 0)`.
- [ ] **C.** Clarify that leaving `init` unset defaults to `init="k-means++"`, which automatically selects well-separated initial centroids rather than purely uniform random points.
- [ ] **D.** Clarify that `init` is ignored whenever `random_state=42` is provided.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Setting `init="random"` explicitly switches *to* purely uniform random centroid selection, which is the exact behavior the teammate wanted to avoid.
- **Option B (Incorrect):** Starting all 5 centroids at `(0, 0)` would make them identical and collapse the clustering; moreover `"zeros"` is not a valid `init` option in scikit-learn.
- **Option C (Correct):** In scikit-learn's `KMeans`, the default value is `init="k-means++"`. Omitting `init` already uses smart spread-out centroid initialization automatically.
- **Option D (Incorrect):** `random_state` seeds the random number generator used *inside* whichever `init` strategy is active (`"k-means++"` or `"random"`); it never disables `init`.

</details>

---
