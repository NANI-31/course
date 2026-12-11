# Clustering Objective Test — Set 06

**Focus:** Silhouette Score Calculations, Boundaries & Cohesion vs. Separation (Questions 51–60)

---

### 51. Question

For a single data point `i`, the silhouette coefficient is defined as `s(i) = (b − a) / max(a, b)`.

What do `a` and `b` represent in this formula?

- [ ] **A.** `a` is the distance from `i` to the global mean of the dataset; `b` is the distance from `i` to its own centroid.
- [ ] **B.** `a` is the minimum distance from `i` to any other point in its own cluster; `b` is the maximum distance from `i` to any point in the farthest cluster.
- [ ] **C.** `a` is the mean distance from `i` to all other points in its own cluster (cohesion); `b` is the mean distance from `i` to all points in the **nearest neighboring cluster** (separation).
- [ ] **D.** `a` is the sum of squared distances in `i`'s cluster; `b` is the average distance across all other clusters combined.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Silhouette scores measure pairwise point-to-point distances within and between clusters, not distances to the global mean.
- **Option B (Incorrect):** Silhouette uses *mean* distances, not single-point min/max distances, and compares against the *nearest* other cluster, not the farthest cluster.
- **Option C (Correct):** `a(i)` captures intra-cluster cohesion (average distance to other members of `i`'s own cluster), while `b(i)` captures nearest-neighbor separation (the smallest average distance from `i` to all points in any other cluster).
- **Option D (Incorrect):** `a` is an average distance (not a sum of squares), and `b` uses only the *nearest* other cluster (`min` over other clusters), not an average across every other cluster.

</details>

---

### 52. Question

A data scientist checks a point `i` belonging to Cluster 1 in a four-cluster solution. The average distances from `i` to each cluster are recorded below:

| Cluster | Relationship to Point `i` | Average Distance from `i` |
| :--- | :--- | :---: |
| Cluster 1 | Own cluster | 2.0 |
| Cluster 2 | Other cluster | 6.0 |
| Cluster 3 | Other cluster | 5.0 |
| Cluster 4 | Other cluster | 8.0 |

Using `s(i) = (b − a) / max(a, b)`, **what is the silhouette score of point `i`?**

- [ ] **A.** `0.667`
- [ ] **B.** `0.600`
- [ ] **C.** `0.750`
- [ ] **D.** `0.684`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.667` comes from using Cluster 2 (`6.0`) as `b`: `(6.0 − 2.0) / 6.0 = 4/6 ≈ 0.667`. However, Cluster 3 (`5.0`) is closer than Cluster 2, so `b = 5.0`.
- **Option B (Correct):** `a = 2.0` (own cluster) and `b = min(6.0, 5.0, 8.0) = 5.0` (nearest other cluster, Cluster 3). Thus `s(i) = (5.0 − 2.0) / max(2.0, 5.0) = 3.0 / 5.0 = 0.600`.
- **Option C (Incorrect):** `0.750` comes from mistakenly using the *farthest* cluster (`8.0`): `(8.0 − 2.0) / 8.0 = 0.750`.
- **Option D (Incorrect):** `0.684` comes from averaging all three other clusters (`(6 + 5 + 8)/3 = 6.333`) instead of picking the minimum (`5.0`).

</details>

---

### 53. Question

For a particular customer record `j`, an engineer computes `a = 5.0` (average distance to other points in `j`'s assigned cluster) and `b = 4.0` (average distance to points in the nearest neighboring cluster).

What is `s(j)`, and what does it indicate about customer `j`?

- [ ] **A.** `+0.200` — customer `j` is well-placed inside its assigned cluster.
- [ ] **B.** `−0.250` — customer `j` sits strictly halfway between the two clusters.
- [ ] **C.** `+0.250` — customer `j` has strong separation from all other clusters.
- [ ] **D.** `−0.200` — customer `j` is on average closer to a neighboring cluster than to its own cluster and is likely misassigned.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** The numerator is `b − a = 4.0 − 5.0 = −1.0`, which is negative, not positive.
- **Option B (Incorrect):** `−0.250` divides `−1.0` by `b = 4.0` instead of `max(a, b) = 5.0`.
- **Option C (Incorrect):** Both the sign and the denominator are wrong (`(5 − 4) / 4 = +0.25`).
- **Option D (Correct):** `s(j) = (4.0 − 5.0) / max(5.0, 4.0) = −1.0 / 5.0 = −0.200`. Whenever `a > b`, `s(j) < 0`, signaling that the observation is closer on average to another cluster than to its own cluster.

</details>

---

### 54. Question

An analyst inspects individual sample silhouette values and notices a cluster of observations whose silhouette scores hover near `0.00` (between `−0.02` and `+0.02`).

What does a silhouette score near `0` signify geometrically?

- [ ] **A.** For those points, intra-cluster distance `a` is roughly equal to nearest-neighbor distance `b`, meaning they lie right along an overlapping boundary between two clusters.
- [ ] **B.** Those points sit exactly on top of their cluster's centroid (`a = 0`).
- [ ] **C.** Those points are infinitely far from every cluster centroid.
- [ ] **D.** Those points belong to a single-element cluster that is completely isolated from the rest of the data.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `s(i) = (b − a) / max(a, b) = 0` happens precisely when `b ≈ a`, meaning the point is equally close to its own cluster and to the nearest neighboring cluster—the hallmark of an overlapping cluster boundary.
- **Option B (Incorrect):** If `a = 0` and `b > 0`, then `s(i) = (b − 0) / b = +1.0` (the maximum possible score), not `0`.
- **Option C (Incorrect):** Extreme isolation would produce large `b` relative to `a` (score near `+1`), not `0`.
- **Option D (Incorrect):** While scikit-learn assigns `0` by convention to a singleton cluster, an entire group of boundary points hovering between `−0.02` and `+0.02` reflects overlapping clusters (`a ≈ b`).

</details>

---

### 55. Question

An engineer writes a loop to record both WCSS and Silhouette Score for `K = 1` to `K = 6`:

```python
from sklearn.metrics import silhouette_score

for k in range(1, 7):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaled)
    print(k, km.inertia_, silhouette_score(X_scaled, labels))
```

On the very first iteration (`k = 1`), scikit-learn raises a `ValueError`.

Why does `silhouette_score` fail at `k = 1`, and how should the loop be adjusted?

- [ ] **A.** `KMeans` cannot run with `n_clusters=1`; start `KMeans` at `k = 3`.
- [ ] **B.** `silhouette_score` requires at least 1,000 rows in `X_scaled`.
- [ ] **C.** Silhouette score requires at least two clusters (`2 ≤ K ≤ n − 1`) so that the nearest neighboring cluster distance `b` exists; start the silhouette loop at `k = 2`.
- [ ] **D.** `silhouette_score` takes `km.cluster_centers_` as its second argument rather than `labels`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `KMeans(n_clusters=1)` works fine and computes `inertia_` (TSS). The error comes specifically from `silhouette_score`, and `k = 2` is already valid for silhouette.
- **Option B (Incorrect):** `silhouette_score` works on tiny datasets (even `n = 3` with `K = 2`).
- **Option C (Correct):** Computing `b` (distance to the nearest *other* cluster) is impossible when only 1 cluster exists. Scikit-learn requires `2 ≤ n_labels ≤ n_samples − 1`, so silhouette evaluation always starts at `K = 2`.
- **Option D (Incorrect):** `silhouette_score(X_scaled, labels)` correctly expects the feature matrix and the 1D cluster labels array.

</details>

---

### 56. Question

A data science team is standardizing how they interpret average Silhouette Scores across clustering experiments.

Which three statements about the Silhouette Score are mathematically accurate?

- [ ] **A.** Every silhouette score is bounded strictly within the interval `[−1, +1]`.
- [ ] **B.** Higher silhouette scores (closer to `+1`) indicate tighter intra-cluster cohesion (`a` small) combined with stronger between-cluster separation (`b` large).
- [ ] **C.** Just like WCSS, the silhouette score always increases monotonically as `K` grows from `2` to `n − 1`.
- [ ] **D.** Unlike raw WCSS, the silhouette score is a dimensionless ratio (`(b − a) / max(a, b)`), making it much easier to interpret on an absolute scale.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Since `a ≥ 0` and `b ≥ 0`, dividing `b − a` by `max(a, b)` always yields a number between `−1` and `+1`.
- **Option B (Correct):** When `a ≪ b`, `(b − a) / b = 1 − a/b → +1`, reflecting compact and well-separated clusters.
- **Option C (Incorrect):** Silhouette score is *not* monotonic in `K`. Adding unnecessary clusters shrinks separation `b` between split halves, causing the silhouette score to drop after the natural `K`.
- **Option D (Correct):** Because both numerator and denominator have the same distance units, units cancel out cleanly, yielding a standardized `[−1, +1]` index.

</details>

---

### 57. Question

A tiny toy clustering solution has four observations with individual silhouette scores shown below:

| Point | Assigned Cluster | Individual Silhouette `s(i)` |
| :--- | :---: | :---: |
| P1 | Cluster 0 | `0.62` |
| P2 | Cluster 0 | `0.48` |
| P3 | Cluster 1 | `0.02` |
| P4 | Cluster 1 | `−0.18` |

What is the overall dataset Silhouette Score, and which point is most likely misassigned?

- [ ] **A.** Overall score `= 0.325`; `P3` is misassigned.
- [ ] **B.** Overall score `= 0.235`; `P4` is likely misassigned.
- [ ] **C.** Overall score `= 0.235`; `P1` is likely misassigned.
- [ ] **D.** Overall score `= 0.940`; `P4` is likely misassigned.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(0.62 + 0.48 + 0.02 − 0.18) / 4 = 0.94 / 4 = 0.235`, not `0.325` (`0.325` mistakenly adds `+0.18` instead of subtracting `0.18`).
- **Option B (Correct):** The overall silhouette score is the arithmetic mean across all samples: `(0.62 + 0.48 + 0.02 + (−0.18)) / 4 = 0.94 / 4 = 0.235`. Point `P4` has a negative score (`−0.18`), meaning `a > b` and it sits closer on average to Cluster 0 than to Cluster 1.
- **Option C (Incorrect):** `P1` has the highest silhouette score (`0.62`), making it the *best*-assigned point in the table.
- **Option D (Incorrect):** `0.940` is the sum of scores before dividing by `n = 4`.

</details>

---

### 58. Question

An analyst scales customer features (`annual_spend` in thousands and `loyalty_years` in single digits) with `StandardScaler` to obtain `X_scaled`, fits `KMeans` on `X_scaled`, and then evaluates the silhouette score using:

```python
labels = kmeans.fit_predict(X_scaled)
score = silhouette_score(X, labels)  # X is the raw unscaled DataFrame
```

Why is `score` misleading here?

- [ ] **A.** `silhouette_score` only accepts NumPy arrays and crashes if given a pandas DataFrame `X`.
- [ ] **B.** `silhouette_score` modifies `labels` in place when given unscaled data.
- [ ] **C.** `X` and `X_scaled` produce the exact same silhouette score because silhouette is a dimensionless ratio.
- [ ] **D.** Passing raw unscaled `X` computes pairwise distances dominated almost entirely by `annual_spend`, which does not match the standardized feature space in which `kmeans` formed the clusters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `silhouette_score` accepts both pandas DataFrames and NumPy arrays seamlessly.
- **Option B (Incorrect):** `silhouette_score` is purely a read-only metric function.
- **Option C (Incorrect):** While uniform scaling of *all* columns by the same constant `c` leaves silhouette unchanged, *column-wise* standardization changes the relative weighting between `annual_spend` and `loyalty_years`, completely altering pairwise distances and silhouette values.
- **Option D (Correct):** Always evaluate `silhouette_score(X_scaled, labels)` in the **exact same feature space** used to fit K-Means so distances reflect the actual geometry optimized by the model.

</details>

---

### 59. Question

An analyst computes average silhouette scores across `K = 2` through `K = 5` on a standardized retail dataset:

| K | Silhouette Score |
| :-: | :---: |
| 2 | 0.58 |
| 3 | 0.51 |
| 4 | 0.33 |
| 5 | 0.26 |

If the analyst relies strictly on maximizing the Silhouette Score, which `K` is favored, and what does the steep drop from `K = 3` to `K = 4` suggest?

- [ ] **A.** `K = 2` is favored (`0.58`); the steep drop from `0.51` to `0.33` at `K = 4` suggests that splitting into 4 clusters cuts through a natural group and introduces significant overlap.
- [ ] **B.** `K = 5` is favored (`0.26`), because lower silhouette scores indicate tighter clusters.
- [ ] **C.** `K = 4` is favored because `0.33` sits at the middle of the table.
- [ ] **D.** `K = 3` is always favored over `K = 2` whenever both scores exceed `0.50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Higher silhouette is better, so strictly by silhouette `K = 2` (`0.58`) wins, with `K = 3` (`0.51`) close behind. Dropping sharply to `0.33` at `K = 4` signals that a fourth cluster breaks apart an already cohesive group, shrinking nearest-neighbor separation `b`.
- **Option B (Incorrect):** That confuses silhouette score (higher is better) with WCSS (lower is tighter).
- **Option C (Incorrect):** There is no rule favoring the median score in a silhouette table.
- **Option D (Incorrect):** Strictly maximizing silhouette selects the highest score (`0.58` at `K = 2`), though `K = 3` could still be chosen if the elbow and business profiling strongly support 3 segments.

</details>

---

### 60. Question

Consider a single point `i` that currently has `a = 3.0` and `b = 6.0` (so `s(i) = 0.50`).

Which three hypothetical changes to `a` and `b` correctly match their resulting effect on `s(i)`?

- [ ] **A.** If point `i`'s cluster becomes tighter so `a` drops from `3.0` to `1.5` (with `b = 6.0` unchanged), `s(i)` rises to `0.75`.
- [ ] **B.** If `a` and `b` both double to `a = 6.0` and `b = 12.0`, `s(i)` doubles to `1.00`.
- [ ] **C.** If `a` shrinks all the way to `0.0` while `b = 6.0` stays positive, `s(i)` reaches its theoretical upper bound of `+1.00`.
- [ ] **D.** If the nearest neighboring cluster moves closer so `b` drops from `6.0` to `2.0` (with `a = 3.0` unchanged), `s(i)` becomes negative (`−0.333`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `(6.0 − 1.5) / max(1.5, 6.0) = 4.5 / 6.0 = 0.75`. Better cohesion raises the silhouette score.
- **Option B (Incorrect):** Doubling both `a` and `b` gives `(12.0 − 6.0) / 12.0 = 6.0 / 12.0 = 0.50`—the uniform factor of 2 cancels out completely.
- **Option C (Correct):** `(6.0 − 0.0) / max(0.0, 6.0) = 6.0 / 6.0 = +1.00`.
- **Option D (Correct):** `(2.0 − 3.0) / max(3.0, 2.0) = −1.0 / 3.0 ≈ −0.333`. Because `b < a`, the point is now closer to the neighboring cluster than its own.

</details>

---
