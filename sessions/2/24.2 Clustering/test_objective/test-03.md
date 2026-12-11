# Clustering Objective Test — Set 03

**Focus:** K-Means Algorithm Mechanics, Initialization (`k-means++`) & Convergence (Questions 21–30)

---

### 21. Question

A data scientist outlines the core loop of Lloyd's K-Means algorithm using four unlabeled phases:

- **Step W:** Update each centroid to the mean coordinates of all points currently assigned to it.
- **Step X:** Initialize `K` starting centroids in the feature space.
- **Step Y:** Assign every observation to the cluster of its closest centroid.
- **Step Z:** Compute the Euclidean distance from every observation to each of the `K` centroids.

Which ordering represents the correct execution sequence for the first pass of K-Means?

- [ ] **A.** `X → Y → Z → W`
- [ ] **B.** `X → Z → Y → W`
- [ ] **C.** `Z → X → Y → W`
- [ ] **D.** `X → W → Z → Y`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Points cannot be assigned to their nearest centroid (`Y`) until distances to every centroid (`Z`) have been computed.
- **Option B (Correct):** K-Means first initializes `K` centroids (`X`), then measures point-to-centroid distances (`Z`), assigns each point to its closest centroid (`Y`), and recalculates each centroid as the mean of its assigned points (`W`). Steps `Z → Y → W` then repeat until convergence or `max_iter`.
- **Option C (Incorrect):** Distances cannot be computed (`Z`) before starting centroids exist (`X`).
- **Option D (Incorrect):** Recalculating centroids (`W`) immediately after initialization is impossible because no observations have been assigned to clusters yet.

</details>

---

### 22. Question

During the assignment step of a K-Means iteration, four 2D points are assigned to Cluster 1:

| Point | x | y |
| :--- | :---: | :---: |
| P1 | 2 | 4 |
| P2 | 4 | 8 |
| P3 | 6 | 2 |
| P4 | 8 | 6 |

What will the updated coordinates of Centroid 1 be after the centroid recalculation step?

- [ ] **A.** `(4.0, 5.0)`
- [ ] **B.** `(5.0, 4.0)`
- [ ] **C.** `(5.0, 5.0)`
- [ ] **D.** `(20.0, 20.0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The average of the x-values is `(2 + 4 + 6 + 8) / 4 = 20 / 4 = 5.0`, not `4.0`.
- **Option B (Incorrect):** The average of the y-values is `(4 + 8 + 2 + 6) / 4 = 20 / 4 = 5.0`, not `4.0`.
- **Option C (Correct):** K-Means recalculates each centroid as the coordinate-wise arithmetic mean of its member points: `x_mean = (2 + 4 + 6 + 8) / 4 = 5.0` and `y_mean = (4 + 8 + 2 + 6) / 4 = 5.0`, giving `(5.0, 5.0)`.
- **Option D (Incorrect):** `(20.0, 20.0)` is the sum of coordinates rather than the mean; forgetting to divide by the number of points (`n = 4`) places the centroid far outside the cluster.

</details>

---

### 23. Question

Why does scikit-learn's `KMeans` default to `init="k-means++"` instead of `init="random"`?

- [ ] **A.** `k-means++` selects initial centroids probabilistically farther apart from one another, reducing the risk of poor local minima and speeding up convergence.
- [ ] **B.** `k-means++` automatically discovers the optimal number of clusters `K` without requiring `n_clusters`.
- [ ] **C.** `k-means++` replaces Euclidean distance with cosine similarity during training.
- [ ] **D.** `k-means++` guarantees finding the global optimum in a single iteration on every possible dataset.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Purely random initialization can accidentally place multiple starting centroids inside the same dense clump, causing K-Means to stall in a poor local minimum. `k-means++` picks the first centroid at random and chooses subsequent centroids with probability proportional to their squared distance (`D(x)²`) from the nearest existing centroid, yielding better-spread starts and faster convergence.
- **Option B (Incorrect):** Even with `init="k-means++"`, the user must still specify `n_clusters` (`K`).
- **Option C (Incorrect):** `k-means++` only governs centroid initialization; standard K-Means still minimizes squared Euclidean distance.
- **Option D (Incorrect):** `k-means++` greatly improves expected solution quality, but it is still probabilistic and does not guarantee the exact global optimum in one iteration (which is why `n_init` runs multiple starts).

</details>

---

### 24. Question

A machine learning engineer inspects the iterative loop inside K-Means to understand when training terminates.

Which two conditions cause a single K-Means run to stop iterating?

- [ ] **A.** Within-Cluster Sum of Squares (WCSS) reaches exactly `0.0` (for any dataset where `K < n`).
- [ ] **B.** Cluster assignments stop changing (or centroid movement falls below the convergence tolerance `tol`).
- [ ] **C.** The dataset's average silhouette score exceeds `0.90`.
- [ ] **D.** The loop reaches the maximum allowed iterations specified by `max_iter`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, D**

#### Explanations:
- **Option A (Incorrect):** WCSS only reaches `0.0` when every distinct data point has its own centroid (`K = n`). For realistic `K < n`, WCSS settles at a positive local minimum.
- **Option B (Correct):** When centroids no longer move meaningfully (movement `< tol`) and observations no longer switch clusters, K-Means has converged and stops.
- **Option C (Incorrect):** K-Means optimizes WCSS (inertia), not silhouette score; silhouette score is never checked as an internal stopping rule.
- **Option D (Correct):** `max_iter` (default 300 in scikit-learn) acts as a hard upper bound on iterations per initialization run so training always terminates cleanly.

</details>

---

### 25. Question

After fitting K-Means on a scaled customer table, a business analyst searches `df` for the exact row matching `kmeans.cluster_centers_[0]` so they can display that "representative customer" in a slide deck, but finds zero matching rows.

Why does no customer row exactly match the centroid coordinates?

- [ ] **A.** Because `kmeans.cluster_centers_` stores the distances to the origin rather than feature coordinates.
- [ ] **B.** Because K-Means deliberately deletes centroid rows from the training DataFrame during fitting.
- [ ] **C.** Because `random_state` adds random Gaussian noise to `cluster_centers_` after convergence.
- [ ] **D.** Because each centroid is computed as the arithmetic mean of all points in its cluster, which is a synthetic center coordinate rather than an actual observed row.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `cluster_centers_` stores actual feature-space coordinates of shape `(n_clusters, n_features)`, not distances to the origin.
- **Option B (Incorrect):** K-Means never drops or modifies rows from the input DataFrame.
- **Option C (Incorrect):** `random_state` seeds initial centroid selection; it does not inject noise after convergence.
- **Option D (Correct):** Unlike K-Medoids (which constrains centers to real data points), K-Means defines each centroid as the mean vector of its cluster members. Just as the average family having `2.3` children matches no real family, a mean centroid rarely matches an exact existing observation.

</details>

---

### 26. Question

A cluster initially contains four normal customers tightly grouped near `(2, 2)` in scaled space. A single data-entry outlier at `(42, 42)` is assigned to this cluster before the centroid update step.

How does this single outlier affect the updated centroid of the cluster?

- [ ] **A.** The centroid shifts sharply from `(2, 2)` to `(10, 10)` because K-Means updates centroids using the arithmetic mean, which is highly sensitive to extreme values.
- [ ] **B.** The centroid remains unchanged at `(2, 2)` because K-Means uses the coordinate-wise median.
- [ ] **C.** K-Means automatically labels `(42, 42)` as `-1` (noise) and excludes it from the centroid calculation.
- [ ] **D.** The outlier forces K-Means to increase `K` by 1 to isolate `(42, 42)` into its own cluster.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Updating via the mean gives `(2 + 2 + 2 + 2 + 42) / 5 = 50 / 5 = 10` on both axes, pulling the centroid all the way to `(10, 10)`—far away from the four real cluster members. This illustrates K-Means' sensitivity to outliers.
- **Option B (Incorrect):** Standard K-Means uses the mean (minimizing squared L2 distance), not the median (which would be K-Medians).
- **Option C (Incorrect):** Marking outliers as `-1` is a feature of density-based algorithms like DBSCAN, not K-Means.
- **Option D (Incorrect):** K-Means keeps `K` strictly fixed at `n_clusters`; it never dynamically creates extra clusters.

</details>

---

### 27. Question

Trace one full pass of 1D K-Means (`K = 2`) on four sorted points: `[2, 4, 10, 12]`, starting from initial centroids `C1 = 3` and `C2 = 11`.

What happens at the end of Iteration 1?

- [ ] **A.** `C1` moves to `4`, `C2` moves to `10`, and a second iteration is required.
- [ ] **B.** All four points are assigned to `C1`, leaving `C2` empty.
- [ ] **C.** Points `{2, 4}` join `C1` and `{10, 12}` join `C2`; the recalculated centroids remain `C1 = 3` and `C2 = 11`, so the algorithm converges immediately.
- [ ] **D.** Points `{2, 4, 10}` join `C1` and `{12}` joins `C2`, moving `C1` to `5.33`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The mean of `{2, 4}` is `(2 + 4) / 2 = 3`, not `4`, and the mean of `{10, 12}` is `(10 + 12) / 2 = 11`, not `10`.
- **Option B (Incorrect):** Points `10` and `12` are each only `1` unit away from `C2 = 11`, compared to `7` and `9` units away from `C1 = 3`.
- **Option C (Correct):** Distances to `C1 = 3` vs `C2 = 11` assign `2` and `4` to `C1`, and `10` and `12` to `C2`. Recomputing means yields `C1 = (2 + 4) / 2 = 3` and `C2 = (10 + 12) / 2 = 11`. Since neither centroid moved, K-Means has converged.
- **Option D (Incorrect):** `10` is much closer to `11` (distance 1) than to `3` (distance 7), so it joins `C2`, not `C1`.

</details>

---

### 28. Question

A data science team is assessing whether K-Means is well-suited for several different geometric data distributions.

Which three statements accurately describe the structural assumptions and limitations of K-Means?

- [ ] **A.** K-Means works best when natural clusters are roughly convex, spherical, and similar in size/density.
- [ ] **B.** K-Means effortlessly separates two concentric ring-shaped clusters (a small ring inside a larger ring) in raw 2D coordinates.
- [ ] **C.** K-Means assigns every single observation to one of the `K` clusters and has no built-in mechanism to label points as noise.
- [ ] **D.** Because decision boundaries between K-Means centroids are linear perpendicular bisectors (Voronoi cells), K-Means struggles with intertwined crescent or moon-shaped clusters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Minimizing squared Euclidean distance to a single center implicitly assumes compact, isotropic (spherical) clusters of roughly comparable spread.
- **Option B (Incorrect):** Two concentric rings share the exact same center point! K-Means will slice both rings across the middle rather than separating the inner ring from the outer ring (whereas DBSCAN or spectral clustering handles concentric rings well).
- **Option C (Correct):** K-Means partitions 100% of observations into `0 .. K−1`, forcing even extreme anomalies into the nearest cluster.
- **Option D (Correct):** Nearest-centroid assignment partitions space into convex linear Voronoi regions, which cannot cleanly wrap around non-convex shapes like interlocking half-moons.

</details>

---

### 29. Question

During a single initialization run of K-Means (with fixed `K`), an engineer logs the Within-Cluster Sum of Squares (WCSS) at the end of every iteration from Iteration 1 to convergence.

Which pattern must the WCSS trajectory follow across iterations?

- [ ] **A.** WCSS fluctuates randomly up and down until `max_iter` stops the loop.
- [ ] **B.** WCSS decreases monotonically (or remains unchanged upon convergence) at every iteration.
- [ ] **C.** WCSS increases steadily as centroids spread outward to cover more variance.
- [ ] **D.** WCSS drops on odd iterations and rises on even iterations due to centroid updates.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Each Lloyd iteration strictly reduces (or maintains) the objective function; WCSS never increases from one step to the next within a run.
- **Option B (Correct):** Both phases of K-Means reduce the exact same WCSS objective: assigning each point to its nearest centroid can only reduce or keep its squared distance, and moving each centroid to the arithmetic mean of its cluster mathematically minimizes the sum of squared distances within that cluster. Therefore, WCSS is guaranteed to decrease monotonically until convergence.
- **Option C (Incorrect):** K-Means minimizes WCSS; it never maximizes or increases it.
- **Option D (Incorrect):** Both the assignment step and the centroid-mean update step reduce (or hold constant) WCSS—neither step increases it.

</details>

---

### 30. Question

Two teammates run the exact same K-Means code on the exact same scaled dataset, but neither sets `random_state`:

```python
kmeans = KMeans(n_clusters=3, n_init=1)
labels = kmeans.fit_predict(X_scaled)
```

Teammate 1 sees a slightly different inertia and different cluster IDs than Teammate 2.

Which explanation best accounts for why their runs differed?

- [ ] **A.** `KMeans` randomly drops 10% of rows on each run when `random_state` is omitted.
- [ ] **B.** `fit_predict()` uses gradient descent with a random learning rate each time it is called.
- [ ] **C.** Scikit-learn automatically changes `n_clusters` between runs unless `random_state` is fixed.
- [ ] **D.** Without `random_state`, each run starts from different random initial centroids, which can both permute cluster label numbers (`0, 1, 2`) and converge to different local minima (especially with `n_init=1`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Standard `KMeans` uses 100% of the provided rows in every iteration; it never subsamples or drops rows (unlike `MiniBatchKMeans`, which samples mini-batches).
- **Option B (Incorrect):** K-Means uses alternating nearest-centroid assignment and mean updates (Lloyd's algorithm), not learning-rate gradient descent.
- **Option C (Incorrect):** `n_clusters=3` is fixed at 3 regardless of `random_state`.
- **Option D (Correct):** Centroid initialization involves randomness. With `n_init=1` and no `random_state`, different starting points can converge to different local optima (causing different inertia values) and assign arbitrary label indices (`0, 1, 2`) to the clusters.

</details>

---
