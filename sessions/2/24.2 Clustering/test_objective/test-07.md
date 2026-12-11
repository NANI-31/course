# Clustering Objective Test — Set 07

**Focus:** Cluster Profiling, Metric Conflicts & Business Segmentation Decisions (Questions 61–70)

---

### 61. Question

A subscription-box company evaluates K-Means on scaled customer behavior for `K = 2` through `K = 5`:

| K | WCSS | Silhouette Score |
| :-: | :---: | :---: |
| 2 | 520 | 0.56 |
| 3 | 260 | 0.49 |
| 4 | 240 | 0.31 |
| 5 | 228 | 0.25 |

How should the data science team interpret the apparent conflict between WCSS and Silhouette Score?

- [ ] **A.** Discard the entire dataset because a valid clustering must always have WCSS and Silhouette agree on the exact same `K`.
- [ ] **B.** Note that WCSS bends sharply at `K = 3` (drop of 260 from `2 → 3`, then only 20 from `3 → 4`), while Silhouette peaks at `K = 2` (`0.56` vs `0.49` at `K = 3`); resolve the conflict by inspecting the cluster profiles at `K = 2` and `K = 3` and applying business judgement.
- [ ] **C.** Automatically pick `K = 5` because it resolves the conflict by giving the minimum WCSS (`228`).
- [ ] **D.** Average the two optimal `K` values (`(2 + 3) / 2`) and pass `n_clusters=2.5` to `KMeans`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Elbow and Silhouette frequently disagree by ±1 cluster on real datasets because WCSS rewards compactness while Silhouette heavily favors coarse, widely separated splits (often `K = 2`). Disagreement is normal, not a sign of broken data.
- **Option B (Correct):** When the elbow (`K = 3`) and peak silhouette (`K = 2`) disagree, the proper practice is to profile both candidate solutions in original business units and let domain actionability decide whether the 3rd segment adds meaningful operational value.
- **Option C (Incorrect):** `K = 5` has the worst silhouette (`0.25`) and minimal WCSS gain past `K = 3`.
- **Option D (Incorrect):** `n_clusters` must be a positive integer; `2.5` raises a validation error.

</details>

---

### 62. Question

A grocery chain profiles its `K = 3` customer clusters by computing the mean of each feature in original units:

| Variable | Cluster 0 | Cluster 1 | Cluster 2 |
| :--- | :---: | :---: | :---: |
| Annual spend (USD) | 48,500 | 26,200 | 9,800 |
| Visits per month | 3.1 | 6.4 | 11.2 |
| Avg basket size (USD) | 1,305 | 341 | 73 |
| Account age (years) | 3.2 | 3.4 | 3.3 |

Which conclusion is directly supported by this cluster profile table?

- [ ] **A.** `Account age (years)` is the primary variable driving separation among the three clusters.
- [ ] **B.** The three clusters are indistinguishable and should be collapsed into `K = 1`.
- [ ] **C.** `Annual spend`, `Visits per month`, and `Avg basket size` separate the three clusters sharply, while `Account age` varies very little across clusters (`3.2` to `3.4` years).
- [ ] **D.** Cluster 2 generates the highest total annual revenue per customer because it has the highest visit frequency.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `Account age` is virtually flat across all three clusters (`3.2`, `3.4`, `3.3` years), contributing almost no differentiation.
- **Option B (Incorrect):** Spend (`48.5k` vs `26.2k` vs `9.8k`), monthly visits (`3.1` vs `6.4` vs `11.2`), and basket size (`1,305` vs `341` vs `73`) show crisp, well-separated behavioral groups.
- **Option C (Correct):** Three behavioral purchase metrics strongly separate the clusters into distinct shopping styles, whereas `Account age` is nearly uniform across segments.
- **Option D (Incorrect):** Cluster 2 visits most often (`11.2/month`), but with tiny baskets (`$73`), yielding the *lowest* annual spend (`$9,800`), whereas Cluster 0 spends `$48,500`.

</details>

---

### 63. Question

Using the same `K = 3` grocery profile table from Question 62:
- **Cluster 0:** Annual spend `$48,500`, `3.1` visits/month, `$1,305` avg basket
- **Cluster 1:** Annual spend `$26,200`, `6.4` visits/month, `$341` avg basket
- **Cluster 2:** Annual spend `$9,800`, `11.2` visits/month, `$73` avg basket

Which set of marketing persona names best matches Clusters 0, 1, and 2?

- [ ] **A.** Cluster 0: *High-Value Bulk Stock-Up Shoppers*; Cluster 1: *Mid-Tier Regular Shoppers*; Cluster 2: *Frequent Convenience / Small-Basket Shoppers*.
- [ ] **B.** Cluster 0: *Churn-Risk Budget Shoppers*; Cluster 1: *VIP Whale Buyers*; Cluster 2: *Infrequent Luxury Buyers*.
- [ ] **C.** Cluster 0: *Long-Tenure Loyalists*; Cluster 1: *Brand-New Signups*; Cluster 2: *Dormant Inactive Accounts*.
- [ ] **D.** Cluster 0: *Frequent Convenience Shoppers*; Cluster 1: *Inactive Accounts*; Cluster 2: *High-Value Bulk Buyers*.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cluster 0 visits infrequently (`3.1/mo`) with huge baskets (`$1,305`) and top annual spend (`$48.5k`)—classic bulk stock-up VIPs. Cluster 1 sits in the middle across all three purchase dimensions. Cluster 2 drops in very frequently (`11.2/mo`) for small quick trips (`$73` basket)—classic convenience shoppers.
- **Option B (Incorrect):** Calling `$48,500` spenders "Budget Shoppers" and `$73`-basket frequent shoppers "Infrequent Luxury Buyers" completely contradicts the numbers.
- **Option C (Incorrect):** Account age was nearly identical (`3.2–3.4` years) across all clusters, and `11.2` visits/month is the exact opposite of dormant/inactive.
- **Option D (Incorrect):** This swaps Cluster 0 and Cluster 2 entirely.

</details>

---

### 64. Question

An analyst compares `K = 3` and `K = 4` on 5,000 retail accounts and inspects `df["cluster"].value_counts()` for `K = 4`:

```rust
cluster
0    2180
1    1740
2    1077
3       3
```

Inspecting Cluster 3 shows 3 corporate accounts with extreme data-entry spikes (`annual_spend > 5,000,000`).

What does this cluster size distribution indicate?

- [ ] **A.** `K = 4` is ideal for the marketing campaign because Cluster 3 is a clean, high-volume mass-market segment.
- [ ] **B.** `KMeans` malfunctioned because every cluster is required to hold exactly `5,000 / 4 = 1,250` customers.
- [ ] **C.** Cluster 3 has only 3 points because `n_init` was set too high.
- [ ] **D.** Cluster 3 is just an outlier-isolation bucket of 3 anomalous accounts; the analyst should investigate/clean those 3 extreme records (or treat them separately) rather than dedicating a mass-market K-Means cluster to them.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** A cluster of 3 accounts out of 5,000 (`0.06%`) is not a mass-market behavioral segment—it is a tiny outlier pocket.
- **Option B (Incorrect):** K-Means does not enforce equal cluster sizes; naturally imbalanced segments are normal, though a 3-row cluster signals extreme outliers.
- **Option C (Incorrect):** High `n_init` actually *found* the lowest-inertia solution by placing one centroid squarely on the 3 massive outliers to drastically cut squared error!
- **Option D (Correct):** Because K-Means minimizes squared error, extreme outliers pull a whole centroid to themselves. Inspecting cluster counts catches this immediately so anomalies can be audited, capped, or segmented separately.

</details>

---

### 65. Question

After fitting `KMeans` on `X_scaled`, an analyst appends `df["cluster"] = labels` to the **original unscaled DataFrame `df`** and runs:

```python
profile = df.groupby("cluster")[["annual_spend", "visit_freq", "avg_basket"]].mean()
```

A teammate asks why the analyst grouped the *unscaled* `df` instead of grouping `X_scaled`.

What is the best explanation?

- [ ] **A.** Grouping `X_scaled` is mathematically impossible in pandas.
- [ ] **B.** Grouping `df` automatically refits K-Means on the original scale.
- [ ] **C.** Clustering must be *fitted* on `X_scaled` for fair Euclidean distances, but *profiling* cluster averages on the original unscaled `df` translates segments back into interpretable business units (dollars, monthly visits, basket size).
- [ ] **D.** The cluster labels in `df["cluster"]` are different from the labels produced on `X_scaled`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** You can easily convert `X_scaled` to a DataFrame and group it too (which is useful for standardized z-score heatmaps).
- **Option B (Incorrect):** `groupby().mean()` is purely descriptive aggregation and never refits any model.
- **Option C (Correct):** Modeling requires standardized inputs (`X_scaled`), whereas business interpretation and campaign thresholds require original real-world units (`$48,500/year`, `6 visits/month`). Attaching labels learned on `X_scaled` back to the raw `df` gives the best of both worlds.
- **Option D (Incorrect):** `df["cluster"] = labels` stores the exact row-for-row cluster IDs generated from `X_scaled`.

</details>

---

### 66. Question

A regional bank has operational capacity to launch **at most 3 distinct credit-card marketing campaigns**. Their K-Means diagnostics on scaled data show:

| K | WCSS | Silhouette Score |
| :-: | :---: | :---: |
| 2 | 480 | 0.51 |
| 3 | 245 | 0.48 |
| 4 | 210 | 0.47 |
| 5 | 195 | 0.34 |

Which three statements represent sound decision-making for this business scenario?

- [ ] **A.** `K = 3` sits cleanly at the WCSS elbow (`480 → 245` is a sharp `−235` drop, whereas `245 → 210` is only `−35`).
- [ ] **B.** Although `K = 2` edges out `K = 3` slightly on silhouette (`0.51` vs `0.48`), `K = 3` remains very strong on silhouette while aligning with the bank's 3-campaign strategy.
- [ ] **C.** `K = 4` must be deployed even though the bank can only operationalize 3 campaigns, because its WCSS (`210`) is lower than `245`.
- [ ] **D.** Before finalizing `K = 3`, the analyst should confirm via a cluster profile table that all 3 segments exhibit distinct, actionable financial behaviors.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** The largest marginal reduction in WCSS ends at `K = 3` (`−235` vs `−35` after), identifying `K = 3` as the elbow.
- **Option B (Correct):** A tiny `0.03` silhouette difference (`0.51` vs `0.48`) does not override a clear WCSS elbow and direct alignment with a 3-tier business execution plan.
- **Option C (Incorrect):** Deploying 4 clusters when the business can only act on 3 creates unused complexity for minimal geometric gain (`−35` WCSS, `−0.01` silhouette).
- **Option D (Correct):** Quantitative metrics narrow down candidate `K` values, while profile tables verify that the final clusters actually translate into distinct marketing actions.

</details>

---

### 67. Question

A telecom analyst inspects the cluster profile at `K = 4` and sees the following means:

| Cluster | Monthly Spend (USD) | Data Usage (GB) | Support Calls |
| :--- | :---: | :---: | :---: |
| Cluster 0 | 95 | 42 | 1.1 |
| Cluster 1 | 52 | 18 | 2.4 |
| Cluster 2 | 50 | 17 | 2.5 |
| Cluster 3 | 24 | 5 | 0.8 |

What does the similarity between Cluster 1 and Cluster 2 strongly suggest?

- [ ] **A.** The analyst should increase `K` to `6` to separate Cluster 1 and Cluster 2 further.
- [ ] **B.** `K = 4` is likely over-segmenting a single mid-tier customer group into two redundant sub-clusters (`Cluster 1` and `Cluster 2`), supporting testing `K = 3` instead.
- [ ] **C.** `StandardScaler` was not applied properly because Cluster 0 has higher spend than Cluster 3.
- [ ] **D.** Cluster 1 and Cluster 2 must be deleted from the dataset before deployment.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Increasing `K` further will fragment existing groups even more rather than fixing redundant mid-tier splits.
- **Option B (Correct):** Cluster 1 (`$52`, `18 GB`, `2.4 calls`) and Cluster 2 (`$50`, `17 GB`, `2.5 calls`) are practically identical from a business standpoint. Dropping to `K = 3` merges those redundant halves into one clean Mid-Tier segment.
- **Option C (Incorrect):** Natural clusters are *supposed* to differ in spend (`$95` vs `$24`) when spend is a real behavioral differentiator.
- **Option D (Incorrect):** Those are valid mid-tier customers—you reduce `K`, you never delete valid customers!

</details>

---

### 68. Question

While profiling Cluster 0 (`n = 400` accounts), an analyst notices that `mean(annual_spend) = $64,000` while `median(annual_spend) = $29,000`.

Why is it valuable to inspect both the mean and the median during cluster profiling?

- [ ] **A.** A huge gap between mean (`$64k`) and median (`$29k`) reveals strong right-skew or extreme high-spend outliers inside Cluster 0, warning the business not to assume a "typical" Cluster 0 customer spends `$64,000`.
- [ ] **B.** Because K-Means always forces the cluster median to be exactly half of the cluster mean.
- [ ] **C.** Because pandas `.groupby().mean()` rounds numbers randomly while `.median()` does not.
- [ ] **D.** Because a mean higher than the median proves the cluster has a negative silhouette score.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just a handful of massive spenders inside a cluster can pull the arithmetic mean far above what the typical (median) customer actually spends. Comparing mean and median guards against designing offers around distorted averages.
- **Option B (Incorrect):** K-Means has no property relating median to half of the mean.
- **Option C (Incorrect):** Both `.mean()` and `.median()` are deterministic computations.
- **Option D (Incorrect):** Within-cluster skewness does not automatically imply a negative silhouette score.

</details>

---

### 69. Question

A data science team is preparing an executive review deck to validate and defend their final `K = 3` K-Means customer segmentation.

Which three validation artifacts are genuinely useful and appropriate for unsupervised clustering?

- [ ] **A.** A cluster profile table showing feature means/medians in original business units alongside each cluster's customer count and percentage share.
- [ ] **B.** Side-by-side WCSS elbow curve and Silhouette Score plot across `K = 2..8`.
- [ ] **C.** A stability check confirming that refitting with different `random_state` seeds recovers consistent segment profiles.
- [ ] **D.** A confusion matrix and test-set F1 score comparing K-Means cluster IDs against ground-truth segment labels that do not exist.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Original-unit profiles plus segment sizes translate mathematical clusters into concrete, actionable business personas.
- **Option B (Correct):** Pairing elbow (compactness) and silhouette (cohesion vs. separation) documents the quantitative rationale behind selecting `K = 3`.
- **Option C (Correct):** Checking reproducibility/stability across seeds verifies that segments reflect genuine data structure rather than lucky random initialization.
- **Option D (Incorrect):** Without ground-truth labels, a supervised confusion matrix and F1 score cannot be computed.

</details>

---

### 70. Question

A retailer runs K-Means on scaled customer metrics and compares `K = 2` (`Silhouette = 0.55`) against `K = 3` (`Silhouette = 0.52`).
- At `K = 2`, the clusters simply divide customers into "High Spend" vs "Low Spend".
- At `K = 3`, the clusters cleanly isolate "High-Value Infrequent Bulk Buyers", "Mid-Tier Regulars", and "Frequent Small-Basket Shoppers", enabling a targeted loyalty-pass campaign for frequent small-basket shoppers.

Why is selecting `K = 3` justified here despite `K = 2` having a slightly higher silhouette score (`0.55` vs `0.52`)?

- [ ] **A.** Because `0.52` is mathematically greater than `0.55` when `K` is odd.
- [ ] **B.** Because silhouette score is only valid when `K ≥ 3`.
- [ ] **C.** Because business teams must always pick `K = 3` regardless of any metrics.
- [ ] **D.** Because both scores indicate solid cluster structure (`> 0.50`), and `K = 3` unlocks an operationally distinct, revenue-actionable persona that `K = 2` hides.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `0.55 > 0.52` regardless of whether `K` is odd or even.
- **Option B (Incorrect):** Silhouette score is completely valid at `K = 2`.
- **Option C (Incorrect):** `K` should be guided by data structure and business utility, not a blind rule that `K` is always 3.
- **Option D (Correct):** Clustering exists to solve a business problem. When two values of `K` have comparable quantitative quality (`0.55` vs `0.52`), choosing the one that reveals actionable, distinct customer personas (`K = 3`) is the right engineering and business judgment.

</details>

---
