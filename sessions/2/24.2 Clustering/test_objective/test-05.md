# Clustering Objective Test — Set 05

**Focus:** WCSS, Inertia & The Elbow Method for Selecting K (Questions 41–50)

---

### 41. Question

When evaluating a fitted `KMeans` model, scikit-learn exposes `kmeans.inertia_`, commonly referred to as WCSS (Within-Cluster Sum of Squares).

What does WCSS mathematically measure?

- [ ] **A.** The sum of distances between every pair of cluster centroids.
- [ ] **B.** The total sum of squared Euclidean distances from every observation to the centroid of its assigned cluster, summed across all `K` clusters.
- [ ] **C.** The average silhouette width across all observations scaled between `−1` and `+1`.
- [ ] **D.** The total number of iterations required before centroids stopped moving.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Distance between centroids measures *between-cluster* separation, whereas WCSS measures *within-cluster* compactness.
- **Option B (Correct):** `WCSS = ∑_{k=1}^{K} ∑_{xᵢ ∈ Cₖ} ‖xᵢ − μₖ‖²`. It sums the squared Euclidean distance of every sample to its own cluster centroid, quantifying how tightly packed the clusters are.
- **Option C (Incorrect):** That defines the mean Silhouette Score, a distinct metric computed via `silhouette_score(X_scaled, labels)`.
- **Option D (Incorrect):** Iteration count is stored in `kmeans.n_iter_`, not `kmeans.inertia_`.

</details>

---

### 42. Question

A single cluster in a 2D K-Means model has centroid `μ = (4, 4)` and contains three points:

| Point | x | y |
| :--- | :---: | :---: |
| P1 | 2 | 4 |
| P2 | 4 | 6 |
| P3 | 6 | 2 |

What is this cluster's contribution to WCSS (sum of squared Euclidean distances to `μ`)?

- [ ] **A.** `6.83`
- [ ] **B.** `8.00`
- [ ] **C.** `16.00`
- [ ] **D.** `24.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `6.83` (`2 + 2 + √8 ≈ 6.83`) is the sum of *unsquared* Euclidean distances. WCSS sums *squared* distances.
- **Option B (Incorrect):** `8.00` is only the squared distance of point `P3` (`(6 − 4)² + (2 − 4)² = 4 + 4 = 8`), omitting `P1` and `P2`.
- **Option C (Correct):** Compute each point's squared distance to `(4, 4)`:
  - `P1`: `(2 − 4)² + (4 − 4)² = 4 + 0 = 4`
  - `P2`: `(4 − 4)² + (6 − 4)² = 0 + 4 = 4`
  - `P3`: `(6 − 4)² + (2 − 4)² = 4 + 4 = 8`
  - Total cluster WCSS = `4 + 4 + 8 = 16.00`.
- **Option D (Incorrect):** `24.00` overcounts the squared coordinate deviations.

</details>

---

### 43. Question

Suppose a dataset contains `n = 500` unique scaled customer observations. An engineer computes WCSS for every value of `K` from `K = 1` up to `K = 500`.

How does WCSS behave across this range, and what is its exact value at `K = 500`?

- [ ] **A.** WCSS decreases monotonically as `K` increases and reaches exactly `0` at `K = 500` because every observation becomes its own centroid.
- [ ] **B.** WCSS decreases until the optimal `K` and then increases sharply back toward its `K = 1` value.
- [ ] **C.** WCSS stays constant for all `K > 10` because centroids stop moving.
- [ ] **D.** WCSS becomes negative once `K` exceeds half the sample size (`K > 250`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Adding another centroid can only bring points closer to (or keep them equally close to) their assigned center, so optimal WCSS strictly decreases as `K` grows. At `K = n = 500`, each unique point sits on its own centroid (`distance = 0`), driving WCSS to exactly `0`—a useless trivial segmentation.
- **Option B (Incorrect):** Unlike validation loss in supervised learning, WCSS never forms a U-shape; it keeps declining all the way to `0` at `K = n`.
- **Option C (Incorrect):** Adding centroids beyond `K = 10` continues splitting clusters and reducing squared distances until `K = n`.
- **Option D (Incorrect):** Because WCSS is a sum of *squared* distances, it is mathematically impossible for WCSS to be negative (`WCSS ≥ 0`).

</details>

---

### 44. Question

An analyst evaluates `K` from 1 to 6 on scaled e-commerce shopper data and records the WCSS table below:

| K | WCSS |
| :-: | :---: |
| 1 | 1,200 |
| 2 | 680 |
| 3 | 320 |
| 4 | 295 |
| 5 | 280 |
| 6 | 271 |

Based purely on the Elbow Method, which value of `K` is the strongest candidate?

- [ ] **A.** `K = 1`, because it has the highest total variance.
- [ ] **B.** `K = 6`, because it achieves the lowest WCSS (`271`).
- [ ] **C.** `K = 2`, because the first drop is always the elbow.
- [ ] **D.** `K = 3`, because WCSS drops sharply from `K = 1 → 2` (`−520`) and `K = 2 → 3` (`−360`), then flattens dramatically from `K = 3 → 4` (`−25`) onward.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `K = 1` puts all customers into a single undifferentiated group (no segmentation at all).
- **Option B (Incorrect):** WCSS always reaches its minimum at the largest `K` tested. Choosing the minimum WCSS ignores diminishing returns and over-fragments the data.
- **Option C (Incorrect):** Moving from `K = 2` to `K = 3` still delivers a massive WCSS drop of `360` (over 50% reduction from 680 to 320), so the curve has not yet bent into its flat tail at `K = 2`.
- **Option D (Correct):** Comparing successive drops: `−520` (`1→2`), `−360` (`2→3`), then suddenly `−25` (`3→4`), `−15` (`4→5`), `−9` (`5→6`). The sharp bend ("elbow") sits squarely at `K = 3`.

</details>

---

### 45. Question

A junior analyst tests `K` from 2 to 10, sees that `K = 10` has the smallest `inertia_`, and immediately deploys 10 customer segments to the marketing team.

Why is selecting `K` purely by minimizing WCSS a mistake?

- [ ] **A.** Because `inertia_` is calculated on unscaled data even when `X_scaled` is passed to `KMeans`.
- [ ] **B.** Because WCSS always falls as `K` increases, so picking the lowest WCSS simply selects the largest `K` tried—creating overly fragmented, noisy segments with negligible real cohesion gain.
- [ ] **C.** Because K-Means refuses to run properly when `K` exceeds 5.
- [ ] **D.** Because lower WCSS always indicates worse cluster cohesion.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `kmeans.inertia_` is computed directly on whatever matrix (`X_scaled`) was passed to `.fit()`.
- **Option B (Correct):** Every extra cluster splits existing points closer to a centroid, so raw WCSS has a monotonic downward bias toward larger `K`. The elbow method looks for the point of diminishing marginal returns—not the absolute lowest WCSS.
- **Option C (Incorrect):** K-Means easily runs for any `K ≤ n`; there is no cap at 5.
- **Option D (Incorrect):** For a *fixed* `K`, lower WCSS means tighter cohesion—the trap only occurs when comparing raw WCSS across *different* values of `K` without checking marginal drops.

</details>

---

### 46. Question

An engineer writes the following script to generate an elbow plot for `K = 1` to `10`:

```python
for k in range(1, 11):
    wcss = []
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    km.fit(X_scaled)
    wcss.append(km.inertia_)

plt.plot(range(1, 11), wcss)
```

Running `plt.plot(range(1, 11), wcss)` raises:

```rust
ValueError: x and y must have same first dimension, but have shapes (10,) and (1,)
```

What caused this error, and how do you fix it?

- [ ] **A.** `range(1, 11)` generates 11 values instead of 10; change it to `range(1, 10)`.
- [ ] **B.** `km.inertia_` returns a list instead of a float; wrap it in `sum(km.inertia_)`.
- [ ] **C.** `wcss = []` was placed *inside* the `for` loop, resetting the list on every iteration so it ends up holding only the single inertia for `k = 10`; move `wcss = []` above the `for` loop.
- [ ] **D.** `KMeans` cannot be fitted with `n_clusters=1`; start the loop at `range(2, 11)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** In Python, `range(1, 11)` is half-open (`1, 2, ..., 10`), producing exactly 10 integers—matching `(10,)` in the error message.
- **Option B (Incorrect):** `km.inertia_` is a single scalar float, not a list.
- **Option C (Correct):** Because `wcss = []` executes at the start of every loop iteration, all previous values are wiped out, leaving `len(wcss) == 1` when the loop finishes. Initializing `wcss = []` once before `for k in range(1, 11):` accumulates all 10 values cleanly.
- **Option D (Incorrect):** `KMeans(n_clusters=1)` is completely valid in scikit-learn (though `silhouette_score` requires `K ≥ 2`).

</details>

---

### 47. Question

A data science lead reviews best practices for interpreting WCSS and Elbow plots.

Which three statements are correct?

- [ ] **A.** WCSS is always non-negative (`≥ 0`) because it sums squared Euclidean distances.
- [ ] **B.** Every real-world dataset is guaranteed to exhibit one crisp, unambiguous elbow bend.
- [ ] **C.** When an elbow curve bends smoothly without a single sharp corner, practitioners combine it with the silhouette score and cluster profiling to choose `K`.
- [ ] **D.** Raw WCSS values depend on feature scaling; unscaled features with large units produce vastly larger WCSS numbers than standardized features.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Sums of squares cannot be negative; the minimum possible WCSS is `0`.
- **Option B (Incorrect):** Real noisy datasets frequently show a smooth, gradual decay with no obvious sharp corner ("ambiguous elbow"), which is why relying on the elbow chart alone is risky.
- **Option C (Correct):** When the elbow is ambiguous, checking silhouette scores across candidate `K` values and inspecting whether cluster averages are meaningfully distinct to the business resolves the choice.
- **Option D (Correct):** Because WCSS sums squared coordinate differences, multiplying feature units scales WCSS quadratically.

</details>

---

### 48. Question

An operations analyst runs K-Means on scaled warehouse metrics and records both WCSS and the drop from the previous `K` (`ΔWCSS`):

| K | WCSS | ΔWCSS (drop from K − 1) |
| :-: | :---: | :---: |
| 1 | 950 | — |
| 2 | 640 | −310 |
| 3 | 430 | −210 |
| 4 | 235 | −195 |
| 5 | 215 | −20 |
| 6 | 201 | −14 |

Where does the elbow sit in this table?

- [ ] **A.** `K = 2`
- [ ] **B.** `K = 3`
- [ ] **C.** `K = 6`
- [ ] **D.** `K = 4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Going from `K = 2` to `K = 3` (`−210`) and `K = 3` to `K = 4` (`−195`) still removes massive amounts of within-cluster variance.
- **Option B (Incorrect):** Stopping at `K = 3` leaves another steep `−195` drop on the table between `K = 3` and `K = 4`.
- **Option C (Incorrect):** Moving from `K = 4 → 5` (`−20`) and `K = 5 → 6` (`−14`) gives tiny marginal gains; `K = 6` is well past the elbow.
- **Option D (Correct):** Substantial variance reductions continue through `K = 4` (`−310`, `−210`, `−195`), after which the marginal gain collapses by nearly 10× (`−20`, `−14`). Therefore, the elbow is clearly at `K = 4`.

</details>

---

### 49. Question

What does the WCSS value at `K = 1` represent geometrically for a dataset `X_scaled`?

- [ ] **A.** The Total Sum of Squares (TSS) of all points around the single overall mean of the dataset—the maximum WCSS possible for any `K ≥ 1`.
- [ ] **B.** Zero, because with only one cluster there are no between-cluster distances.
- [ ] **C.** The minimum possible WCSS because all points belong together.
- [ ] **D.** An undefined value (`NaN`), because `KMeans(n_clusters=1)` cannot compute a centroid.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `K = 1`, the single centroid is simply the global mean vector of the entire dataset. WCSS therefore equals the sum of squared distances of every point from the global mean (Total Sum of Squares), which is the upper bound of WCSS across all `K`.
- **Option B (Incorrect):** WCSS measures *within-cluster* spread, which is at its *largest*—not zero—when all points are forced into a single cluster.
- **Option C (Incorrect):** `K = 1` gives the *maximum* WCSS; `K = n` gives the minimum (`0`).
- **Option D (Incorrect):** The global mean of a numeric dataset is completely well-defined, so `KMeans(n_clusters=1)` computes a valid finite `inertia_` (unlike `silhouette_score`, which requires at least 2 clusters).

</details>

---

### 50. Question

Team A clusters a 500-customer dataset with 3 scaled features and obtains `WCSS = 420` at `K = 3`. Team B clusters a 50,000-customer dataset with 12 scaled features and obtains `WCSS = 185,000` at `K = 3`. Team A claims their clustering is vastly better because `420 << 185,000`.

Why is Team A's comparison invalid?

- [ ] **A.** Because `K = 3` is too small for 50,000 customers.
- [ ] **B.** Because WCSS is an unnormalized sum over all `n` observations and `m` dimensions, so a dataset with 100× more rows and 4× more features naturally produces a much larger raw WCSS even if its clusters are equally tight or tighter.
- [ ] **C.** Because WCSS only applies to datasets with fewer than 1,000 rows.
- [ ] **D.** Because `StandardScaler` makes WCSS identical across all datasets regardless of size, so Team B must have a bug.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Large datasets can legitimately have 3 clean clusters; sample size alone does not dictate `K`.
- **Option B (Correct):** Inertia sums squared distances over every row (`n`) and every feature (`m`). On standardized features (`variance = 1` per column), total initial variance scales roughly like `n × m` (`500 × 3 = 1,500` vs `50,000 × 12 = 600,000`). Raw WCSS should only be compared across different `K` values on the **exact same dataset and feature scaling**.
- **Option C (Incorrect):** WCSS applies to datasets of any size.
- **Option D (Incorrect):** Standardizing sets each column's *variance* to 1, meaning the sum of squared deviations scales linearly with `n × m`, not identically across datasets.

</details>

---
