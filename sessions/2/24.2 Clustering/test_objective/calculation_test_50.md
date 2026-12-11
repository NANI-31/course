# Clustering (Part 2) — Quantitative Calculation & Tracing Test (50 Questions)

---

### 1. Question

Two customer records in 2D scaled feature space have coordinates `P₁ = (1, 2)` and `P₂ = (7, 10)`.

Calculate the Euclidean distance `√((x₂ - x₁)² + (y₂ - y₁)²)` between `P₁` and `P₂`. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
- **Step 1:** Compute coordinate deltas: `Δx = 7 - 1 = 6` and `Δy = 10 - 2 = 8`.
- **Step 2:** Square and sum: `6² + 8² = 36 + 64 = 100`.
- **Step 3:** Take the square root: `√100 = 10`.

</details>

---

### 2. Question

A customer observation in 3D space is located at `(2, 1, 5)` and a cluster centroid sits at `(5, 5, 17)`.

What is the Euclidean distance between this customer and the centroid?

- [ ] **A.** `12`
- [ ] **B.** `13`
- [ ] **C.** `19`
- [ ] **D.** `169`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `12` accounts only for the 3rd coordinate difference (`17 - 5 = 12`).
- **Option B (Correct):** `√((5-2)² + (5-1)² + (17-5)²) = √(3² + 4² + 12²) = √(9 + 16 + 144) = √169 = 13`.
- **Option C (Incorrect):** `3 + 4 + 12 = 19` is the Manhattan distance, not the Euclidean distance.
- **Option D (Incorrect):** `169` is the squared Euclidean distance before taking the square root.

</details>

---

### 3. Question

Two points sit at `(4, 9)` and `(11, 3)` in 2D space.

What is the Manhattan distance `|x₂ - x₁| + |y₂ - y₁|` between these two points?

- [ ] **A.** `1`
- [ ] **B.** `9.22`
- [ ] **C.** `13`
- [ ] **D.** `85`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `(11 - 4) + (3 - 9) = 7 - 6 = 1` forgets to take absolute values.
- **Option B (Incorrect):** `√(7² + (-6)²) = √85 ≈ 9.22` is the Euclidean distance, not Manhattan distance.
- **Option C (Correct):** `|11 - 4| + |3 - 9| = 7 + 6 = 13`.
- **Option D (Incorrect):** `85` is the squared Euclidean distance.

</details>

---

### 4. Question

Two raw customer records `(age, purchase_frequency, avg_basket_value, loyalty_years)` are `(25, 4, 1200, 2)` and `(30, 7, 1500, 5)`.

Compute the 4D Manhattan distance between these two raw customer records. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `311`

#### Explanations:
- **Step 1:** Compute absolute differences along each of the 4 dimensions:
  - `|30 - 25| = 5`
  - `|7 - 4| = 3`
  - `|1500 - 1200| = 300`
  - `|5 - 2| = 3`
- **Step 2:** Sum all 4 absolute differences: `5 + 3 + 300 + 3 = 311`.

</details>

---

### 5. Question

Four observations currently assigned to Cluster 1 have coordinates `(1, 3)`, `(3, 7)`, `(5, 5)`, and `(7, 9)`.

What is the recalculated centroid `(mean x, mean y)` for Cluster 1?

- [ ] **A.** `(4, 6)`
- [ ] **B.** `(4, 5)`
- [ ] **C.** `(5, 6)`
- [ ] **D.** `(16, 24)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `mean x = (1 + 3 + 5 + 7) / 4 = 16 / 4 = 4`; `mean y = (3 + 7 + 5 + 9) / 4 = 24 / 4 = 6`.
- **Option B (Incorrect):** `6` is the mean y, not `5`.
- **Option C (Incorrect):** `4` is the mean x, not `5`.
- **Option D (Incorrect):** `(16, 24)` is the coordinate sum before dividing by `n = 4`.

</details>

---

### 6. Question

Three 3D observations in Cluster 0 sit at `(10, 2, 100)`, `(20, 4, 200)`, and `(30, 6, 300)`.

Select every true statement about the recalculated centroid and distances in Cluster 0.

- [ ] **A.** The recalculated centroid is `(20, 4, 200)`.
- [ ] **B.** The middle point `(20, 4, 200)` has distance `0` to the recalculated centroid.
- [ ] **C.** The Euclidean distance from `(10, 2, 100)` to `(20, 4, 200)` equals `√(100 + 4 + 10000) = √10104`.
- [ ] **D.** The WCSS contributed by `(30, 6, 300)` alone is `√10104`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Means per axis: `(10+20+30)/3 = 20`, `(2+4+6)/3 = 4`, `(100+200+300)/3 = 200`.
- **Option B (Correct):** The 2nd observation coincides directly with the centroid `(20, 4, 200)`.
- **Option C (Correct):** `√((10-20)² + (2-4)² + (100-200)²) = √(100 + 4 + 10000) = √10104`.
- **Option D (Incorrect):** WCSS sums *squared* Euclidean distances, so `(30, 6, 300)` contributes `10104`, not `√10104`.

</details>

---

### 7. Question

A feature column in `X_train` has mean `μ = 30` and population standard deviation `σ = 5`.

What standardized z-score does `StandardScaler` assign to a customer with raw value `x = 42`? (Enter a decimal number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2.4`

#### Explanations:
- **Step 1:** Apply the z-score formula `z = (x - μ) / σ`.
- **Step 2:** Substitute `x = 42, μ = 30, σ = 5`: `z = (42 - 30) / 5 = 12 / 5 = 2.4`.

</details>

---

### 8. Question

A column `loyalty_years` across 5 customers contains `[2, 4, 6, 8, 10]`. Scikit-Learn's `StandardScaler` computes `z = (x - μ) / σ` using population standard deviation `σ = √(∑(xᵢ - μ)² / n)`.

Which standardized values correspond to `x = 2`, `x = 6`, and `x = 10`?

- [ ] **A.** `-1.4142`, `0.0000`, `+1.4142`
- [ ] **B.** `-1.2649`, `0.0000`, `+1.2649`
- [ ] **C.** `0.0000`, `0.5000`, `1.0000`
- [ ] **D.** `-2.0000`, `0.0000`, `+2.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `μ = (2+4+6+8+10)/5 = 6`. Variance = `((-4)² + (-2)² + 0² + 2² + 4²) / 5 = (16+4+0+4+16)/5 = 40/5 = 8`, so `σ = √8 ≈ 2.8284`. Thus `z(2) = -4/√8 = -√2 ≈ -1.4142`, `z(6) = 0`, and `z(10) = +4/√8 = +√2 ≈ +1.4142`.
- **Option B (Incorrect):** `-1.2649` results from dividing variance by `n - 1 = 4` (`σ = √10`), whereas Scikit-Learn's `StandardScaler` uses `ddof=0` (`n = 5`).
- **Option C (Incorrect):** `[0, 0.5, 1.0]` corresponds to `MinMaxScaler`, not `StandardScaler`.
- **Option D (Incorrect):** Dividing by `2` instead of `√8` gives `±2.0`.

</details>

---

### 9. Question

Point `X` belongs to Cluster 0 with average intra-cluster distance `a = 1.2`. Its average distances to Cluster 1 and Cluster 2 are `4.8` and `3.0`, respectively.

Compute the Silhouette score `s(X) = (b - a) / max(a, b)` for point `X`. (Enter a decimal number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.60`

#### Explanations:
- **Step 1:** Identify nearest neighboring cluster distance: `b = min(4.8, 3.0) = 3.0`.
- **Step 2:** Apply formula: `s(X) = (3.0 - 1.2) / max(1.2, 3.0) = 1.8 / 3.0 = 0.60`.

</details>

---

### 10. Question

A boundary point `Y` has average intra-cluster distance `a = 3.6` and nearest-cluster average distance `b = 2.7`.

What is the Silhouette score `s(Y)`, and what does its sign indicate?

- [ ] **A.** `+0.25`; point `Y` is well inside its own cluster.
- [ ] **B.** `-0.25`; point `Y` is closer on average to the neighboring cluster than to its own assigned cluster.
- [ ] **C.** `-0.33`; point `Y` has `a = b`.
- [ ] **D.** `-0.90`; point `Y` sits directly on top of the neighboring centroid.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `b < a`, `b - a = -0.9` is negative, not positive.
- **Option B (Correct):** `s(Y) = (2.7 - 3.6) / max(3.6, 2.7) = -0.9 / 3.6 = -0.25`. Negative Silhouette means average distance to other cluster points is smaller than to own-cluster points.
- **Option C (Incorrect):** Dividing `-0.9` by `b = 2.7` instead of `max(a, b) = 3.6` gives `-0.33`.
- **Option D (Incorrect):** `-0.9` is merely the numerator `b - a` before dividing by `3.6`.

</details>

---

### 11. Question

A single cluster contains three 2D points: `(1, 1)`, `(3, 1)`, and `(2, 4)`.

What is the Within-Cluster Sum of Squares (WCSS) `∑ ||xᵢ - μ||²` for this cluster? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
- **Step 1:** Compute centroid `μ = ((1+3+2)/3, (1+1+4)/3) = (2, 2)`.
- **Step 2:** Compute squared Euclidean distance from each point to `(2, 2)`:
  - `(1, 1)`: `(1 - 2)² + (1 - 2)² = 1 + 1 = 2`
  - `(3, 1)`: `(3 - 2)² + (1 - 2)² = 1 + 1 = 2`
  - `(2, 4)`: `(2 - 2)² + (4 - 2)² = 0 + 4 = 4`
- **Step 3:** Sum squared distances: `WCSS = 2 + 2 + 4 = 8`.

</details>

---

### 12. Question

Suppose Cluster 2 currently has centroid `μ₂ = (4, 5)` and contains two assigned points `(1, 1)` and `(7, 9)`.

What is the sum of squared distances (`WCSS`) of these two points from `(4, 5)`?

- [ ] **A.** `10`
- [ ] **B.** `25`
- [ ] **C.** `50`
- [ ] **D.** `100`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `5 + 5 = 10` sums the *unsquared* Euclidean distances instead of squared distances.
- **Option B (Incorrect):** `25` is the squared distance for only one of the two points.
- **Option C (Correct):** `((1-4)² + (1-5)²) + ((7-4)² + (9-5)²) = (9 + 16) + (9 + 16) = 25 + 25 = 50`.
- **Option D (Incorrect):** `100` is `(5 + 5)²`, not the sum of squares.

</details>

---

### 13. Question

In a Logistic Regression model, a customer has log-odds `z = 1.0`. Given `e⁻¹ ≈ 0.3679`, **what is the predicted probability `p = 1 / (1 + e⁻ᶻ)` (rounded to 4 decimal places)?**

- [ ] **A.** `0.2689`
- [ ] **B.** `0.5000`
- [ ] **C.** `0.7311`
- [ ] **D.** `0.8808`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.2689` equals `1 / (1 + e⁺¹)`, which corresponds to `z = -1.0`.
- **Option B (Incorrect):** `0.5000` corresponds to `z = 0.0`.
- **Option C (Correct):** `p = 1 / (1 + 0.3679) = 1 / 1.3679 ≈ 0.7311`.
- **Option D (Incorrect):** `0.8808` corresponds to `z = 2.0`.

</details>

---

### 14. Question

A fitted `LinearRegression` model has `coef_ = [3.5, -1.2]` and `intercept_ = 4.0`.

What is the predicted value `y_pred` for an observation `x = [4, 5]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
- **Step 1:** Write the linear equation: `y_pred = 3.5·x₁ - 1.2·x₂ + 4.0`.
- **Step 2:** Substitute `x₁ = 4, x₂ = 5`: `3.5(4) - 1.2(5) + 4.0 = 14.0 - 6.0 + 4.0 = 12`.

</details>

---

### 15. Question

A churn classifier produces the following confusion matrix on `200` test customers:
- `TP = 24`, `FP = 6`, `FN = 16`, `TN = 154`.

Select every exact metric value for this test evaluation.

- [ ] **A.** `Accuracy = 0.89`
- [ ] **B.** `Precision = 0.80`
- [ ] **C.** `Recall = 0.60`
- [ ] **D.** `F1-score = 0.70`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Accuracy = (24 + 154) / 200 = 178 / 200 = 0.89`.
- **Option B (Correct):** `Precision = 24 / (24 + 6) = 24 / 30 = 0.80`.
- **Option C (Correct):** `Recall = 24 / (24 + 16) = 24 / 40 = 0.60`.
- **Option D (Incorrect):** `F1 = 2(0.80)(0.60) / (0.80 + 0.60) = 0.96 / 1.40 ≈ 0.6857`, whereas `0.70` is merely the arithmetic average `(0.80 + 0.60) / 2`.

</details>

---

### 16. Question

A classifier achieves `Precision = 0.60` and `Recall = 0.90`.

What is its F1-score?

- [ ] **A.** `0.72`
- [ ] **B.** `0.75`
- [ ] **C.** `0.54`
- [ ] **D.** `0.80`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `F1 = 2 × (0.60 × 0.90) / (0.60 + 0.90) = 1.08 / 1.50 = 0.72`.
- **Option B (Incorrect):** `0.75` is the arithmetic mean `(0.60 + 0.90) / 2`, not the harmonic mean.
- **Option C (Incorrect):** `0.54` is `Precision × Recall`.
- **Option D (Incorrect):** `0.80` does not satisfy the F1 formula.

</details>

---

### 17. Question

A churn dataset has `640` total rows, of which `25%` (`160` rows) are positive churn cases. You split it using `train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)`.

Select every exact row count resulting from this split.

- [ ] **A.** `X_train` has `480` rows and `X_test` has `160` rows.
- [ ] **B.** `y_test` contains exactly `40` churn (`1`) rows and `120` non-churn (`0`) rows.
- [ ] **C.** `y_train` contains exactly `120` churn (`1`) rows and `360` non-churn (`0`) rows.
- [ ] **D.** `y_test` contains `80` churn (`1`) rows and `80` non-churn (`0`) rows because `stratify=y` creates a 50/50 balance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.75 × 640 = 480` train rows; `0.25 × 640 = 160` test rows.
- **Option B (Correct):** Stratification preserves the `25%` churn rate in `y_test`: `0.25 × 160 = 40` positives and `120` negatives.
- **Option C (Correct):** `y_train` gets the remaining `160 - 40 = 120` positives and `480 - 120 = 360` negatives (`120 / 480 = 25%`).
- **Option D (Incorrect):** `stratify=y` preserves original class proportions (`25%`), rather than resampling to `50%`.

</details>

---

### 18. Question

In `Pre-Read.md` Section C, WCSS drops from `50.7` at `K = 2` to `33.4` at `K = 3`.

What is the percentage reduction in WCSS from `K = 2` to `K = 3`?

- [ ] **A.** `17.30%`
- [ ] **B.** `34.12%`
- [ ] **C.** `51.80%`
- [ ] **D.** `65.88%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `17.3` is the absolute drop `50.7 - 33.4`, not the percentage drop.
- **Option B (Correct):** `((50.7 - 33.4) / 50.7) × 100 = (17.3 / 50.7) × 100 ≈ 34.12%`.
- **Option C (Incorrect):** Dividing `17.3` by `33.4` gives `51.80%`, using the wrong denominator (`K=3` instead of starting `K=2`).
- **Option D (Incorrect):** `33.4 / 50.7 = 65.88%` is the remaining fraction of WCSS, not the reduction.

</details>

---

### 19. Question

A cluster profile reports an average `annual_spend` of `₹24,000` and an average `purchase_frequency_per_month` of `4.0` visits/month.

Assuming 12 months in a year, what is the implied annual total visits and implied average spend per visit for this segment?

- [ ] **A.** `48` annual visits and `₹500` per visit
- [ ] **B.** `4` annual visits and `₹6,000` per visit
- [ ] **C.** `48` annual visits and `₹2,000` per visit
- [ ] **D.** `16` annual visits and `₹1,500` per visit

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `4.0 visits/month × 12 months = 48 annual visits`, and `₹24,000 / 48 = ₹500` per visit.
- **Option B (Incorrect):** `4` is monthly frequency, not annual visits.
- **Option C (Incorrect):** `₹24,000 / 12 = ₹2,000` is monthly spend, not per-visit spend.
- **Option D (Incorrect):** `4 × 12 = 48`, not `16`.

</details>

---

### 20. Question

A fitted `StandardScaler` stored `mean_ = 50` and `scale_ = 12` for a column. A row's standardized value is `z = -1.5`.

Recover the original unscaled value `x` (`x = μ + z·σ`). (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `32`

#### Explanations:
- **Step 1:** Invert `z = (x - μ) / σ` to get `x = μ + z·σ`.
- **Step 2:** Substitute `μ = 50, z = -1.5, σ = 12`: `x = 50 + (-1.5)(12) = 50 - 18 = 32`.

</details>

---

### 21. Question

Five 1D-aligned points sit at `P₀=(0, 0)`, `P₁=(2, 0)`, `P₂=(5, 0)`, `P₃=(11, 0)`, and `P₄=(13, 0)`. Initial centroids for `K = 2` are `C₀=(1, 0)` and `C₁=(7, 0)`.

Trace two iterations of K-Means (assign → recalculate → reassign → recalculate) and select every accurate statement.

- [ ] **A.** In Iteration 1, `P₂=(5, 0)` is closer to `C₁=(7, 0)` (`d = 2`) than to `C₀=(1, 0)` (`d = 4`), so `{P₀, P₁}` form Cluster 0 and `{P₂, P₃, P₄}` form Cluster 1.
- [ ] **B.** After Iteration 1 recalculation, `C₀` remains at `(1, 0)` and `C₁` moves right to `(9.67, 0)` (`29/3`).
- [ ] **C.** In Iteration 2, `P₂=(5, 0)` is now closer to `C₀=(1, 0)` (`d = 4`) than to `C₁=(9.67, 0)` (`d = 4.67`), so `P₂` switches from Cluster 1 to Cluster 0!
- [ ] **D.** After `P₂` switches to Cluster 0, the final converged centroids are `(2.33, 0)` and `(12, 0)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** For `P₂=(5, 0)`: `|5-1|=4`, `|5-7|=2` → assigned to `C₁`.
- **Option B (Correct):** `mean(0, 2) = 1`; `mean(5, 11, 13) = 29/3 ≈ 9.67`.
- **Option C (Correct):** Against `(1, 0)` and `(9.67, 0)`: `|5 - 1| = 4.00 < |5 - 9.67| = 4.67`, triggering a cluster switch!
- **Option D (Correct):** With `{0, 2, 5}` in Cluster 0 (`mean = 7/3 ≈ 2.33`) and `{11, 13}` in Cluster 1 (`mean = 12`), re-checking `P₂=(5, 0)` gives `|5 - 2.33| = 2.67 < |5 - 12| = 7`, so assignments stabilize and K-Means converges!

</details>

---

### 22. Question

Five 2D points are `A=(1, 1)`, `B=(3, 1)`, `C=(8, 5)`, `D=(10, 5)`, and `E=(4, 3)`. Initial centroids are `C₀=(2, 1)` and `C₁=(9, 5)`.

After one assignment step and one centroid recalculation step, what are the updated centroids and total WCSS?

- [ ] **A.** `E=(4, 3)` joins `C₀` (`d(E, C₀) = √8 ≈ 2.83 < d(E, C₁) = √29 ≈ 5.39`); updated centroids are `C₀=(2.67, 1.67)` and `C₁=(9, 5)`; total WCSS is `9.33` (`28/3`).
- [ ] **B.** `E=(4, 3)` joins `C₁`; updated centroids are `C₀=(2, 1)` and `C₁=(7.33, 4.33)`; total WCSS is `20.00`.
- [ ] **C.** `E=(4, 3)` joins `C₀`; updated centroids are `C₀=(2.67, 1.67)` and `C₁=(9, 5)`; total WCSS is `4.00`.
- [ ] **D.** No point moves and updated centroids stay `(2, 1)` and `(9, 5)` with WCSS `12.00`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `d(E, C₀) = √((4-2)² + (3-1)²) = √8 ≈ 2.828`, while `d(E, C₁) = √((4-9)² + (3-5)²) = √29 ≈ 5.385`, so Cluster 0 = `{A, B, E}` and Cluster 1 = `{C, D}`.
  - New `C₀ = ((1+3+4)/3, (1+1+3)/3) = (8/3, 5/3) ≈ (2.67, 1.67)`.
  - WCSS₀ = `(1 - 8/3)² + (1 - 5/3)² + (3 - 8/3)² + (1 - 5/3)² + (4 - 8/3)² + (3 - 5/3)² = (25+4 + 1+4 + 16+16)/9 = 66/9 = 22/3 ≈ 7.3333`.
  - New `C₁ = (9, 5)`, WCSS₁ = `1 + 1 = 2`.
  - Total WCSS = `22/3 + 2 = 28/3 ≈ 9.3333`.
- **Option B (Incorrect):** `E` is much closer to `C₀` (`√8`) than to `C₁` (`√29`).
- **Option C (Incorrect):** `4.00` omits Cluster 0's expanded spread from `E=(4, 3)` (`7.33` + `2.00` = `9.33`).
- **Option D (Incorrect):** Adding `E=(4, 3)` to `{A, B}` shifts `C₀` from `(2, 1)` to `(2.67, 1.67)`.

</details>

---

### 23. Question

Four customers have two unscaled features `(annual_spend, purchase_frequency)`:
- `P₁ = (1000, 1)`
- `P₂ = (1000, 5)`
- `P₃ = (4000, 1)`
- `P₄ = (4000, 5)`

Select every true comparison between Euclidean distances BEFORE and AFTER applying `StandardScaler`.

- [ ] **A.** Before scaling, `d(P₁, P₂) = 4` and `d(P₁, P₃) = 3000`, making `d(P₁, P₃)` `750×` larger than `d(P₁, P₂)`.
- [ ] **B.** After `StandardScaler` (`μ = [2500, 3]`, `σ = [1500, 2]`), the four points map cleanly to `(-1, -1)`, `(-1, +1)`, `(+1, -1)`, and `(+1, +1)`.
- [ ] **C.** After scaling, `d_scaled(P₁, P₂) = 2.0` and `d_scaled(P₁, P₃) = 2.0`, placing both features on equal footing.
- [ ] **D.** After scaling, `d_scaled(P₁, P₃)` remains `3000` because `annual_spend` has a larger range.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Unscaled `|5 - 1| = 4` vs `|4000 - 1000| = 3000` (`3000 / 4 = 750`).
- **Option B (Correct):** For column 1: `mean = 2500`, `deviations = ±1500` → `σ = 1500` → z-scores `±1`. For column 2: `mean = 3`, `deviations = ±2` → `σ = 2` → z-scores `±1`.
- **Option C (Correct):** `d((-1, -1), (-1, +1)) = 2.0` and `d((-1, -1), (+1, -1)) = 2.0`.
- **Option D (Incorrect):** Scaling eliminates the unit scale imbalance completely.

</details>

---

### 24. Question

Consider a 4-point clustering with two clusters:
- Cluster 0: `A = (0, 0)`, `B = (0, 3)`
- Cluster 1: `C = (4, 0)`, `D = (4, 3)`

What is the exact Silhouette score `s(A)` (and the overall `silhouette_score` across all 4 symmetric points)?

- [ ] **A.** `a = 3.0`, `b = 4.5`, and `s(A) = 0.3333` (`1/3`)
- [ ] **B.** `a = 3.0`, `b = 4.0`, and `s(A) = 0.2500`
- [ ] **C.** `a = 1.5`, `b = 4.5`, and `s(A) = 0.6667`
- [ ] **D.** `a = 3.0`, `b = 5.0`, and `s(A) = 0.4000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Intra-cluster distance for `A`: `a = d(A, B) = |3 - 0| = 3.0`.
  - Distances to Cluster 1: `d(A, C) = 4.0` and `d(A, D) = √(4² + 3²) = 5.0`.
  - Inter-cluster average `b = (4.0 + 5.0) / 2 = 4.5`.
  - Silhouette `s(A) = (4.5 - 3.0) / 4.5 = 1.5 / 4.5 = 1/3 ≈ 0.3333` (and by symmetry, every point scores `1/3`, so overall mean is `0.3333`).
- **Option B (Incorrect):** `b` must average `d(A, C) = 4` and `d(A, D) = 5`, giving `4.5`, not `4.0`.
- **Option C (Incorrect):** `a` averages distances only to *other* points in Cluster 0 (`B` alone), not dividing by 2.
- **Option D (Incorrect):** `5.0` is `d(A, D)` alone, ignoring `d(A, C) = 4.0`.

</details>

---

### 25. Question

Consider 5 points on the x-axis partitioned into two clusters of unequal size:
- Cluster 0: `P₁ = (0, 0)`, `P₂ = (2, 0)`
- Cluster 1: `P₃ = (6, 0)`, `P₄ = (8, 0)`, `P₅ = (10, 0)`

Compute `a`, `b`, and the Silhouette score `s(P₃)` for the boundary point `P₃ = (6, 0)` inside Cluster 1. (Enter a decimal number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.40`

#### Explanations:
- **Step 1 (`a` for `P₃` in Cluster 1):** Average distance from `P₃=(6, 0)` to the other two points in Cluster 1 (`P₄=(8, 0)` and `P₅=(10, 0)`): `a = (|8 - 6| + |10 - 6|) / 2 = (2 + 4) / 2 = 3.0`.
- **Step 2 (`b` for `P₃` to Cluster 0):** Average distance from `P₃=(6, 0)` to both points in Cluster 0 (`P₁=(0, 0)` and `P₂=(2, 0)`): `b = (|6 - 0| + |6 - 2|) / 2 = (6 + 4) / 2 = 5.0`.
- **Step 3:** Silhouette score: `s(P₃) = (5.0 - 3.0) / max(3.0, 5.0) = 2.0 / 5.0 = 0.40`.

</details>

---
### 26. Question

In `24.2 - Clustering (Part 2).ipynb`, the 36 customers in `customer_segments.csv` are partitioned into 3 clusters of sizes `n₀ = 13`, `n₁ = 11`, and `n₂ = 12`, with cluster averages for `annual_spend_k` equal to `26.40`, `49.94`, and `15.18`, respectively.

Compute the overall dataset mean of `annual_spend_k` across all 36 customers.

- [ ] **A.** `29.85`
- [ ] **B.** `30.51`
- [ ] **C.** `31.12`
- [ ] **D.** `27.90`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Weighted average = `(13 × 26.40 + 11 × 49.94 + 12 × 15.18) / 36 = (343.20 + 549.34 + 182.16) / 36 = 1074.70 / 36 ≈ 29.85`.
- **Option B (Incorrect):** `(26.40 + 49.94 + 15.18) / 3 = 30.51` takes an unweighted average across the 3 cluster means, ignoring unequal cluster sizes (`13`, `11`, `12`).
- **Option C (Incorrect):** Does not match the weighted sum `1074.70 / 36`.
- **Option D (Incorrect):** Underestimates the weighted sum.

</details>

---

### 27. Question

From `Pre-Read.md` Section C (`K = 3` cluster profile):
- Cluster 0: `annual_spend = 38,404.6`, `purchase_frequency_per_month = 3.2`
- Cluster 1: `annual_spend = 15,779.4`, `purchase_frequency_per_month = 8.9`

Assuming 12 months per year, compare the implied spend per purchase (`annual_spend / (12 × freq)`) between Cluster 0 and Cluster 1.

- [ ] **A.** Cluster 0 averages `₹1,000.12` per purchase, while Cluster 1 averages `₹147.75` per purchase (`≈ 6.77×` lower per trip).
- [ ] **B.** Cluster 0 averages `₹12,001.44` per purchase, while Cluster 1 averages `₹1,772.97` per purchase.
- [ ] **C.** Cluster 1 spends more per purchase because `8.9 > 3.2`.
- [ ] **D.** Both clusters spend `₹1,000` per purchase because higher frequency offsets lower annual spend.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cluster 0 makes `3.2 × 12 = 38.4` purchases/year → `38404.6 / 38.4 ≈ ₹1,000.12`. Cluster 1 makes `8.9 × 12 = 106.8` purchases/year → `15779.4 / 106.8 ≈ ₹147.75`.
- **Option B (Incorrect):** Dividing by `3.2` and `8.9` without multiplying by `12` computes monthly spend per visit-rate rather than per-purchase spend.
- **Option C (Incorrect):** Higher purchase count divides annual spend across far more trips, yielding a much smaller per-purchase amount.
- **Option D (Incorrect):** `₹1,000.12` vs `₹147.75` differs by nearly `7×`.

</details>

---

### 28. Question

Look at the notebook's Elbow Method inertia values from Cell 14:

```rust
K=2: 40.94
K=3: 20.81
K=4: 17.49
```

Select every accurate quantitative comparison of these WCSS drops.

- [ ] **A.** Moving from `K = 2` to `K = 3` drops inertia by `20.13` units (`49.17%` reduction).
- [ ] **B.** Moving from `K = 3` to `K = 4` drops inertia by `3.32` units (`15.95%` reduction).
- [ ] **C.** The `K = 2 → 3` absolute drop (`20.13`) is `6.06×` larger than the `K = 3 → 4` drop (`3.32`).
- [ ] **D.** Moving from `K = 2` to `K = 4` cuts inertia by exactly `50.00%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `40.94 - 20.81 = 20.13`; `20.13 / 40.94 = 49.17%`.
- **Option B (Correct):** `20.81 - 17.49 = 3.32`; `3.32 / 20.81 = 15.95%`.
- **Option C (Correct):** `20.13 / 3.32 ≈ 6.06`.
- **Option D (Incorrect):** `(40.94 - 17.49) / 40.94 = 23.45 / 40.94 ≈ 57.28%`, not `50.00%`.

</details>

---

### 29. Question

From Cells 0 and 4 of `24.2 - Clustering (Part 2).ipynb`:
- Row 0 raw `annual_spend_k = 56.8`, standardized `X_scaler[0, 0] = 1.83164871`
- Row 1 raw `annual_spend_k = 10.1`, standardized `X_scaler[1, 0] = -1.34263003`

Using `z = (x - μ) / σ`, deduce the dataset mean `μ` and population standard deviation `σ` of `annual_spend_k` (rounded to 2 decimal places).

- [ ] **A.** `μ ≈ 29.85`, `σ ≈ 14.71`
- [ ] **B.** `μ ≈ 33.45`, `σ ≈ 16.00`
- [ ] **C.** `μ ≈ 25.00`, `σ ≈ 12.50`
- [ ] **D.** `μ ≈ 29.85`, `σ ≈ 23.35`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Subtracting the two z-score equations eliminates `μ`: `(56.8 - 10.1) / σ = 1.83164871 - (-1.34263003) = 3.17427874`, giving `σ = 46.7 / 3.17427874 ≈ 14.71`. Then `μ = 56.8 - 1.83164871 × 14.712 ≈ 29.85` (matching Question 26's weighted cluster mean!).
- **Option B (Incorrect):** `(56.8 + 10.1) / 2 = 33.45` is merely the midpoint of two rows, not the 36-row mean.
- **Option C (Incorrect):** Does not satisfy either z-score equation.
- **Option D (Incorrect):** `23.35` is half the difference between `56.8` and `10.1`.

</details>

---

### 30. Question

In `Pre-Read.md` Section E, the scaled Logistic Regression churn model gives `num__tenure_months = -1.194`. Suppose Customer A has log-odds `z = 0.0` (churn probability `0.5000`). Customer B is identical in every attribute except `tenure_months` is `1` standard deviation higher (`Δz = -1.194`).

Given `e¹·¹⁹⁴ ≈ 3.3003`, what is Customer B's predicted churn probability?

- [ ] **A.** `0.2325`
- [ ] **B.** `0.7675`
- [ ] **C.** `0.1940`
- [ ] **D.** `0.3030`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `z_B = 0.0 - 1.194 = -1.194`. Thus `p_B = 1 / (1 + e⁻⁽⁻¹·¹⁹⁴⁾) = 1 / (1 + e¹·¹⁹⁴) = 1 / (1 + 3.3003) = 1 / 4.3003 ≈ 0.2325`.
- **Option B (Incorrect):** `0.7675` corresponds to `z = +1.194` (`1 - 0.2325`).
- **Option C (Incorrect):** `0.1940` confuses the magnitude beyond `1` with probability.
- **Option D (Incorrect):** `1 / 3.3003 = 0.3030` omits the `+ 1` in the sigmoid denominator `1 / (1 + e⁻ᶻ)`.

</details>

---

### 31. Question

Using the `Pre-Read.md` Section D churn benchmark on a test set of `150` customers with `24` actual churners (`16%` churn rate):
- **Logistic Regression** (`Accuracy = 0.847`, `Precision = 0.529`, `Recall = 0.375`): `TP = 9, FN = 15, FP = 8, TN = 118`
- **Random Forest** (`Accuracy = 0.853`, `Precision = 0.625`, `Recall = 0.208`): `TP = 5, FN = 19, FP = 3, TN = 123`

Suppose each missed churner (`FN`) costs `₹10,000` and each false alarm (`FP`) costs `₹200`.

Select every true quantitative statement comparing total business cost.

- [ ] **A.** Logistic Regression's total cost is `₹151,600` (`15 × 10,000 + 8 × 200`).
- [ ] **B.** Random Forest's total cost is `₹190,600` (`19 × 10,000 + 3 × 200`).
- [ ] **C.** Deploying Logistic Regression saves `₹39,000` in expected business loss on this test cohort despite having slightly lower accuracy (`0.847` vs `0.853`).
- [ ] **D.** Random Forest is `₹39,000` cheaper because it has `5` fewer false positives.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `15 × 10,000 + 8 × 200 = 150,000 + 1,600 = ₹151,600`.
- **Option B (Correct):** `19 × 10,000 + 3 × 200 = 190,000 + 600 = ₹190,600`.
- **Option C (Correct):** `190,600 - 151,600 = ₹39,000` savings for Logistic Regression.
- **Option D (Incorrect):** Saving `5 × ₹200 = ₹1,000` in false alarms is overwhelmed by `4 × ₹10,000 = ₹40,000` in extra missed churners (`40,000 - 1,000 = ₹39,000` net penalty).

</details>

---

### 32. Question

A heart disease Logistic Regression model (`z = -2.0 + 2.0·BMI + 0.5·Age - 0.5·HDL`) evaluates two patients with `Age = 0` and `HDL = 0`:
- Patient A has `BMI = 1.0`
- Patient B has `BMI = 2.0`

Given `e⁻² ≈ 0.1353`, by how much does predicted probability `1 / (1 + e⁻ᶻ)` increase from Patient A to Patient B?

- [ ] **A.** `0.3808` (from `0.5000` to `0.8808`)
- [ ] **B.** `0.5000` (from `0.5000` to `1.0000`)
- [ ] **C.** `0.2311` (from `0.5000` to `0.7311`)
- [ ] **D.** `2.0000` (because the coefficient on `BMI` is `2.0`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Patient A: `z_A = -2 + 2(1) = 0 → p_A = 0.5000`. Patient B: `z_B = -2 + 2(2) = 2 → p_B = 1 / (1 + 0.1353) = 1 / 1.1353 ≈ 0.8808`. Increase = `0.8808 - 0.5000 = 0.3808`.
- **Option B (Incorrect):** Sigmoid asymptotically approaches `1.0` without ever reaching `1.0000` at finite `z`.
- **Option C (Incorrect):** `0.7311` corresponds to `z = 1`, not `z = 2`.
- **Option D (Incorrect):** `2.0` is the change in *log-odds* `z`, not the change in probability `p`.

</details>

---

### 33. Question

A cluster currently holds two points `(2, 2)` and `(4, 4)`.

Compare the cluster's WCSS before and after adding a third point `(6, 6)` vs. adding `(3, 3)` instead.

- [ ] **A.** Initially, centroid = `(3, 3)` and WCSS = `4`. Adding `(6, 6)` shifts centroid to `(4, 4)` and raises WCSS to `16` (`+12`), whereas adding `(3, 3)` keeps centroid at `(3, 3)` and WCSS at `4` (`+0`).
- [ ] **B.** Initially WCSS = `8`; adding `(6, 6)` doubles WCSS to `16`, and adding `(3, 3)` halves it to `4`.
- [ ] **C.** Adding any point to a cluster always increases WCSS by at least `4`.
- [ ] **D.** Adding `(6, 6)` leaves the centroid unchanged at `(3, 3)` because `(2, 2)` and `(4, 4)` outnumber it.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Initially `μ = (3, 3)`, `WCSS = ((2-3)²+(2-3)²) + ((4-3)²+(4-3)²) = 2 + 2 = 4`. With `(6, 6)`, `μ = ((2+4+6)/3, (2+4+6)/3) = (4, 4)` and `WCSS = ((2-4)²+(2-4)²) + 0 + ((6-4)²+(6-4)²) = 8 + 0 + 8 = 16`. With `(3, 3)`, `μ = (3, 3)` and `(3, 3)` adds `0` squared distance.
- **Option B (Incorrect):** Initial WCSS is `4`, not `8`, and adding a point cannot decrease WCSS.
- **Option C (Incorrect):** Adding a point directly at the centroid (`(3, 3)`) adds `0` to WCSS.
- **Option D (Incorrect):** All cluster members are weighted equally in the arithmetic mean `(2+4+6)/3 = 4`.

</details>

---

### 34. Question

Point `P` in Cluster 0 has average distance `a = 2.0` to other points in Cluster 0. Its average distances to Cluster 1 and Cluster 2 are `5.0` and `3.5`, respectively. Next, Cluster 1 and Cluster 2 are merged into one combined cluster containing equal numbers of points from both, making `P`'s average distance to the merged cluster `(5.0 + 3.5) / 2 = 4.25`.

How does `P`'s Silhouette score change before vs. after merging Cluster 1 and Cluster 2?

- [ ] **A.** Before merge: `s(P) = 0.4286` (`1.5 / 3.5`); after merge: `s(P) = 0.5294` (`2.25 / 4.25`), because `b` increased from `3.5` to `4.25`.
- [ ] **B.** Before merge: `s(P) = 0.6000`; after merge: `s(P) = 0.4286`.
- [ ] **C.** Both before and after merge, `s(P) = 0.4286`, because merging other clusters never changes `a` or `b`.
- [ ] **D.** After merge, `s(P)` becomes negative because `b` increased.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Before merge, `b = min(5.0, 3.5) = 3.5`, so `s = (3.5 - 2.0) / 3.5 = 1.5 / 3.5 ≈ 0.4286`. After merge, the only other cluster has average distance `4.25`, so `b = 4.25` and `s = (4.25 - 2.0) / 4.25 = 2.25 / 4.25 ≈ 0.5294`.
- **Option B (Incorrect):** `0.6000` incorrectly uses `b = 5.0` instead of `min(5.0, 3.5) = 3.5`.
- **Option C (Incorrect):** Merging the nearest cluster with a farther cluster raises `b` (explaining why `K = 2` often gets higher Silhouette scores than `K = 3`!).
- **Option D (Incorrect):** Larger `b` makes `(b - a) / max(a, b)` larger and more positive, not negative.

</details>

---

### 35. Question

In a supervised regression comparison loop (`Notes1.md`), `y_test = [10, 20, 30, 40]` and a `Ridge` model outputs `y_pred = [12, 18, 32, 38]`.

What exact R² value do both `model.score(X_test, y_test)` and `r2_score(y_test, y_pred)` return?

- [ ] **A.** `0.968` (`1 - 16 / 500`)
- [ ] **B.** `0.032` (`16 / 500`)
- [ ] **C.** `0.984` (`1 - 8 / 500`)
- [ ] **D.** `0.936` (`1 - 32 / 500`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Residuals `y_test - y_pred = [-2, +2, -2, +2]`, so `SSE = (-2)² + 2² + (-2)² + 2² = 16`. Mean `ȳ = 25`, so `SST = (10-25)² + (20-25)² + (30-25)² + (40-25)² = 225 + 25 + 25 + 225 = 500`. Thus `R² = 1 - SSE/SST = 1 - 16/500 = 1 - 0.032 = 0.968`.
- **Option B (Incorrect):** `0.032` is `SSE / SST`, forgetting `1 - ...`.
- **Option C (Incorrect):** Sums only half the squared residuals (`8` instead of `16`).
- **Option D (Incorrect):** Doubles `SSE` to `32`.

</details>

---

### 36. Question

Trace the following Scikit-Learn execution:

```python
import numpy as np
from sklearn.cluster import KMeans

X = np.array([[0, 0], [0, 2], [6, 0], [6, 2]], dtype=float)
km = KMeans(n_clusters=2, init=np.array([[0, 0], [6, 0]], dtype=float), n_init=1, random_state=42)
km.fit(X)
print(km.cluster_centers_.tolist())
print(km.inertia_)
```

What exact output is printed?

- [ ] **A.** `[[0.0, 1.0], [6.0, 1.0]]` and `4.0`
- [ ] **B.** `[[0.0, 0.0], [6.0, 0.0]]` and `8.0`
- [ ] **C.** `[[3.0, 0.0], [3.0, 2.0]]` and `36.0`
- [ ] **D.** `[[0.0, 1.0], [6.0, 1.0]]` and `2.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `[0, 0]` and `[0, 2]` are closest to `[0, 0]`, giving center `[0.0, 1.0]` with squared distances `1 + 1 = 2`. `[6, 0]` and `[6, 2]` are closest to `[6, 0]`, giving center `[6.0, 1.0]` with squared distances `1 + 1 = 2`. Total `inertia_ = 2 + 2 = 4.0`.
- **Option B (Incorrect):** `[0, 0]` and `[6, 0]` are the initial centroids before the update step; `8.0` was the initial inertia before updating centers.
- **Option C (Incorrect):** Points split vertically (`x=0` vs `x=6`), not horizontally (`y=0` vs `y=2`), because `6 > 2`.
- **Option D (Incorrect):** `2.0` is the inertia of one cluster alone, not both clusters combined.

</details>

---

### 37. Question

Continuing from the fitted `km` object in Question 36 (`cluster_centers_ = [[0.0, 1.0], [6.0, 1.0]]`), trace:

```python
print(km.predict([[2, 1], [4, 1]]).tolist())
```

What exact list is printed?

- [ ] **A.** `[0, 1]`
- [ ] **B.** `[1, 0]`
- [ ] **C.** `[0, 0]`
- [ ] **D.** `[1, 1]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `[2, 1]`: distance to `[0, 1]` is `2` vs distance to `[6, 1]` is `4` → label `0`. For `[4, 1]`: distance to `[0, 1]` is `4` vs distance to `[6, 1]` is `2` → label `1`. Output: `[0, 1]`.
- **Option B (Incorrect):** Reverses the two cluster assignments.
- **Option C (Incorrect):** `[4, 1]` is closer to `[6, 1]` (`2 < 4`).
- **Option D (Incorrect):** `[2, 1]` is closer to `[0, 1]` (`2 < 4`).

</details>

---

### 38. Question

Trace the following scaling and clustering pipeline:

```python
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

X = np.array([[10, 100], [10, 300], [30, 100], [30, 300]], dtype=float)
X_sc = StandardScaler().fit_transform(X)
km = KMeans(n_clusters=2, random_state=42, n_init=10).fit(X_sc)
print(X_sc[0].tolist(), km.inertia_)
```

Select every true statement about the printed output.

- [ ] **A.** `X_sc[0]` equals `[-1.0, -1.0]`.
- [ ] **B.** All four scaled points lie at the corners of a square: `(-1, -1)`, `(-1, 1)`, `(1, -1)`, `(1, 1)`.
- [ ] **C.** Regardless of whether `K = 2` splits horizontally or vertically across the square, the two clusters have centroids distance `1.0` from each of their 2 points, giving `km.inertia_ == 4.0`.
- [ ] **D.** `km.inertia_` equals `40000.0` because the second column ranges from `100` to `300`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Col 0 has `μ = 20, σ = 10` (`(10-20)/10 = -1.0`); Col 1 has `μ = 200, σ = 100` (`(100-200)/100 = -1.0`).
- **Option B (Correct):** Each coordinate maps to `-1.0` or `+1.0`.
- **Option C (Correct):** Any 2-pair partition of `{(-1,-1), (-1,1), (1,-1), (1,1)}` along a side places each point distance `1` from its cluster midpoint, yielding `1² + 1² + 1² + 1² = 4.0`.
- **Option D (Incorrect):** `StandardScaler` eliminates the `100–300` scale before `KMeans` computes `inertia_`.

</details>

---

### 39. Question

Trace both `ColumnTransformer` objects on this 2-row DataFrame:

```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.DataFrame({
    "age": [20, 40],
    "spend": [100, 300],
    "plan": ["Monthly", "Annual"],
    "app": ["Yes", "No"]
})
pre_s = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), ["plan", "app"]),
    ("num", StandardScaler(), ["age", "spend"])
])
pre_p = ColumnTransformer([
    ("cat", OneHotEncoder(drop="if_binary"), ["plan", "app"]),
], remainder="passthrough")

print(pre_s.fit_transform(df).tolist())
print(list(pre_p.fit_transform(df)[0]))
print(list(pre_p.get_feature_names_out()))
```

Which statements accurately match the exact printed output?

- [ ] **A.** `pre_s.fit_transform(df)` prints `[[1.0, 1.0, -1.0, -1.0], [0.0, 0.0, 1.0, 1.0]]` because both `plan` and `app` are binary (`2` categories each) and `"Monthly"` / `"Yes"` come second alphabetically (`1.0`).
- [ ] **B.** `pre_p.fit_transform(df)[0]` prints `[1.0, 1.0, 20.0, 100.0]`, keeping `age` and `spend` unscaled.
- [ ] **C.** `pre_p.get_feature_names_out()` prints `['cat__plan_Monthly', 'cat__app_Yes', 'remainder__age', 'remainder__spend']`.
- [ ] **D.** `pre_s` outputs `6` columns because `OneHotEncoder` ignores `drop="if_binary"` inside `ColumnTransformer`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Alphabetical categories are `["Annual", "Monthly"]` (keeps `"Monthly"`) and `["No", "Yes"]` (keeps `"Yes"`), so row 0 (`"Monthly"`, `"Yes"`, `20`, `100`) maps to `[1.0, 1.0, -1.0, -1.0]`.
- **Option B (Correct):** `pre_p` passes `age=20` and `spend=100` through unscaled (`float64` in the combined NumPy array).
- **Option C (Correct):** `cat__` prefixes the encoded columns and `remainder__` prefixes the passed-through columns.
- **Option D (Incorrect):** `drop="if_binary"` reduces each 2-category column from 2 dummies to 1, giving `1 + 1 + 2 = 4` columns.

</details>

---

### 40. Question

Suppose a DataFrame has 3 categorical columns (`gender` with 2 categories, `region` with 4 categories, `plan` with 3 categories) and 2 numeric columns (`age`, `tenure`). You compare:
- `ct1 = ColumnTransformer([("cat", OneHotEncoder(drop="if_binary"), cat_cols)], remainder="passthrough")`
- `ct2 = ColumnTransformer([("cat", OneHotEncoder(drop=None), cat_cols)], remainder="passthrough")`

What are the exact column counts `(ct1_cols, ct2_cols)` produced by `ct1.fit_transform(df).shape[1]` and `ct2.fit_transform(df).shape[1]`?

- [ ] **A.** `(10, 11)`
- [ ] **B.** `(8, 11)`
- [ ] **C.** `(10, 9)`
- [ ] **D.** `(9, 11)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `ct1` (`drop="if_binary"`): `gender` (binary → `1`) + `region` (`4`) + `plan` (`3`) + numeric (`2`) = `1 + 4 + 3 + 2 = 10`. For `ct2` (`drop=None`): `2 + 4 + 3 + 2 = 11`.
- **Option B (Incorrect):** `8` mistakenly drops one column from all 3 categorical columns (`drop="first"` would give `1 + 3 + 2 + 2 = 8`).
- **Option C (Incorrect):** `drop=None` keeps *more* columns (`11`), not fewer (`9`).
- **Option D (Incorrect):** `1 + 4 + 3 + 2 = 10`, not `9`.

</details>

---

### 41. Question

Examine Cells 14 and 16 of `24.2 - Clustering (Part 2).ipynb`:

```python
inertias = []
sil_scores = []
for k in range(2, 8):
    km = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = km.fit_predict(X_scaler)
    inertias.append(round(km.inertia_, 2))
    sil_scores.append(round(silhouette_score(X_scaler, labels), 3))

print(len(inertias), inertias[1], sil_scores[1])
```

Using the notebook's actual recorded outputs (`K=2: 40.94 / 0.608`, `K=3: 20.81 / 0.539`, `K=4: 17.49 / 0.456`, ...), **what exact line is printed?**

- [ ] **A.** `6 20.81 0.539`
- [ ] **B.** `7 40.94 0.608`
- [ ] **C.** `6 40.94 0.608`
- [ ] **D.** `5 17.49 0.456`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `range(2, 8)` runs for `k = 2, 3, 4, 5, 6, 7` → length `6`. Index `0` holds `K = 2`, so index `1` (`inertias[1]`, `sil_scores[1]`) holds `K = 3`'s values: `20.81` and `0.539`.
- **Option B (Incorrect):** `range(2, 8)` stops at `7`, yielding 6 items, and index `1` is the 2nd item (`K = 3`), not index `0` (`K = 2`).
- **Option C (Incorrect):** `40.94` and `0.608` are at index `0`, not index `1`.
- **Option D (Incorrect):** `17.49` and `0.456` are at index `2` (`K = 4`), and length is `6`.

</details>

---

### 42. Question

Look at Cell 26 of `24.2 - Clustering (Part 2).ipynb`:

```python
ranked = sorted(zip(feature_names, importances), key=lambda t: -t[1])
for name, score in ranked:
    print(f"{name}: {score:.4f}")
```

```rust
remainder__support_tickets: 0.2260
remainder__tenure_months: 0.1882
cat__contract_type_Monthly: 0.1836
remainder__monthly_spend: 0.1467
cat__used_mobile_app_Yes: 0.1329
remainder__age: 0.1226
```

Select every true numerical property of `ranked` and `importances`.

- [ ] **A.** `sum(s for _, s in ranked)` equals `1.0000` (100% of total feature importance).
- [ ] **B.** `ranked[0][0]` is `"remainder__support_tickets"` and `ranked[-1][1]` (rounded to 4 decimals) is `0.1226`.
- [ ] **C.** The three categorical + top numeric drivers (`support_tickets`, `tenure_months`, `contract_type_Monthly`) contribute `0.5978` (`59.78%`), while the remaining three features contribute `0.4022` (`40.22%`).
- [ ] **D.** The two `cat__` features combined contribute more than `0.50` (`50%`) of total importance.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.2260 + 0.1882 + 0.1836 + 0.1467 + 0.1329 + 0.1226 = 1.0000`.
- **Option B (Correct):** Tuple `(name, score)` at index `0` is top driver `support_tickets`; index `-1` is lowest driver `age` (`0.1226`).
- **Option C (Correct):** `0.2260 + 0.1882 + 0.1836 = 0.5978`, leaving `1 - 0.5978 = 0.4022`.
- **Option D (Incorrect):** The two `cat__` features sum to `0.1836 + 0.1329 = 0.3165` (`31.65%`), well below `50%`.

</details>

---

### 43. Question

Using the `Pre-Read.md` Section E `export_text` tree printout:

```rust
|--- remainder__tenure_months <= 28.50
|   |--- cat__contract_type_month-to-month <= 0.50
|   |   |--- remainder__support_tickets <= 6.00
|   |   |   |--- class: 0
|   |   |--- remainder__support_tickets >  6.00
|   |   |   |--- class: 1
|   |--- cat__contract_type_month-to-month >  0.50
|   |   |--- cat__used_mobile_app_yes <= 0.50
|   |   |   |--- class: 1
|   |   |--- cat__used_mobile_app_yes >  0.50
|   |   |   |--- class: 0
|--- remainder__tenure_months >  28.50
|   |--- remainder__support_tickets <= 3.50
|   |   |--- remainder__tenure_months <= 52.50
|   |   |   |--- class: 0
|   |   |--- remainder__tenure_months >  52.50
|   |   |   |--- class: 0
|   |--- remainder__support_tickets >  3.50
|   |   |--- remainder__age <= 21.50
|   |   |   |--- class: 1
|   |   |--- remainder__age >  21.50
|   |   |   |--- class: 0
```

What class does `tree_pipe.predict(row)` return for a customer with `tenure_months=29`, `support_tickets=4`, `age=25`, `contract_type="month-to-month"`, `used_mobile_app="no"`?

- [ ] **A.** `0` (following `tenure_months > 28.50` → `support_tickets > 3.50` → `age > 21.50`)
- [ ] **B.** `1` (because `contract_type="month-to-month"` and `used_mobile_app="no"`)
- [ ] **C.** `1` (following `tenure_months > 28.50` → `support_tickets > 3.50` → `age <= 21.50`)
- [ ] **D.** `0` (following `tenure_months > 28.50` → `support_tickets <= 3.50` → `tenure_months <= 52.50`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Root test: `tenure_months = 29 > 28.50` (goes right). Next: `support_tickets = 4 > 3.50` (goes right). Next: `age = 25 > 21.50` (goes right) → `class: 0`.
- **Option B (Incorrect):** `month-to-month` and `used_mobile_app` are only tested in the left subtree (`tenure_months <= 28.50`).
- **Option C (Incorrect):** `age = 25` is `> 21.50`, not `<= 21.50`.
- **Option D (Incorrect):** `support_tickets = 4` is `> 3.50`, not `<= 3.50`.

</details>

---

### 44. Question

Using the same `export_text` Decision Tree from Question 43, **which customer profile among the options is predicted as `class: 1` (churn)?**

- [ ] **A.** `tenure_months=20, contract_type="month-to-month", used_mobile_app="no", support_tickets=1, age=45`
- [ ] **B.** `tenure_months=20, contract_type="month-to-month", used_mobile_app="yes", support_tickets=1, age=19`
- [ ] **C.** `tenure_months=20, contract_type="two-year", used_mobile_app="no", support_tickets=6, age=19`
- [ ] **D.** `tenure_months=60, contract_type="month-to-month", used_mobile_app="no", support_tickets=3, age=20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `20 <= 28.50` → `month-to-month (1.0) > 0.50` → `used_mobile_app_yes (0.0) <= 0.50` → `class: 1`.
- **Option B (Incorrect):** `used_mobile_app="yes"` (`1.0 > 0.50`) goes to `class: 0`.
- **Option C (Incorrect):** `two-year` gives `month-to-month = 0 <= 0.50`, and `support_tickets = 6 <= 6.00` (inclusive!) → `class: 0`.
- **Option D (Incorrect):** `60 > 28.50` → `support_tickets = 3 <= 3.50` → `60 > 52.50` → `class: 0`.

</details>

---

### 45. Question

Trace `best_max_depth` from Cell 29 of `24.2 - Clustering (Part 2).ipynb` on a new tuning dictionary `res`:

```python
res = {
    1: (0.65, 0.61),
    2: (0.78, 0.75),
    3: (0.89, 0.86),
    4: (0.94, 0.86),
    5: (0.98, 0.84),
}

def best_max_depth(tuning_results):
    highest_accuracy = max(test_acc for train_acc, test_acc in tuning_results.values())
    best_depths = [
        depth for depth, (train_acc, test_acc) in tuning_results.items()
        if test_acc == highest_accuracy
    ]
    best_depth = min(best_depths)
    train_acc, test_acc = tuning_results[best_depth]
    gap = round(train_acc - test_acc, 3)
    return best_depth, gap

print(best_max_depth(res))
```

What exact tuple is printed?

- [ ] **A.** `(3, 0.03)`
- [ ] **B.** `(4, 0.08)`
- [ ] **C.** `(5, 0.14)`
- [ ] **D.** `(3, 0.86)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `highest_accuracy = 0.86`, achieved at `best_depths = [3, 4]`. `best_depth = min([3, 4]) = 3`. `gap = round(0.89 - 0.86, 3) = 0.03`.
- **Option B (Incorrect):** `min([3, 4])` selects `3`, not `4`.
- **Option C (Incorrect):** Depth `5` has the highest *train* accuracy (`0.98`), not test accuracy (`0.84`).
- **Option D (Incorrect):** `0.86` is `test_acc`, not `train_acc - test_acc`.

</details>

---

### 46. Question

Trace the shapes and extracted names in `Pre-Read.md` Section E when `X_train` has `112` rows and `6` raw columns (`contract_type` with 3 categories, `used_mobile_app` with 2 categories, plus 4 numeric columns):

```python
logreg_pipe = Pipeline([("pre", pre_scaled), ("model", LogisticRegression(max_iter=1000))])
logreg_pipe.fit(X_train, y_train)
feature_names = logreg_pipe.named_steps["pre"].get_feature_names_out()
coefs = logreg_pipe.named_steps["model"].coef_
```

Select every exact shape and length produced after fitting.

- [ ] **A.** `len(feature_names) == 8`
- [ ] **B.** `coefs.shape == (1, 8)` and `coefs[0].shape == (8,)`
- [ ] **C.** `logreg_pipe.named_steps["pre"].transform(X_train).shape == (112, 8)`
- [ ] **D.** `coefs.shape == (112, 6)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `3` (`contract_type`) + `1` (`used_mobile_app` binary) + `4` (`StandardScaler` numeric) = `8` transformed features.
- **Option B (Correct):** Binary `LogisticRegression` stores `coef_` as shape `(1, n_features) = (1, 8)`, so `coef_[0]` has shape `(8,)`.
- **Option C (Correct):** `112` training samples × `8` transformed columns = `(112, 8)`.
- **Option D (Incorrect):** Coefficients have one weight per feature (`8`), not per sample (`112`).

</details>

---

### 47. Question

Trace `silhouette_score` on the exact 4-point clustering from Question 36:

```python
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X = np.array([[0, 0], [0, 2], [6, 0], [6, 2]], dtype=float)
km = KMeans(n_clusters=2, init=np.array([[0, 0], [6, 0]], dtype=float), n_init=1, random_state=42)
labels = km.fit_predict(X)
print(round(silhouette_score(X, labels), 4))
```

Given `√40 ≈ 6.3246`, what exact rounded Silhouette score is printed?

- [ ] **A.** `0.6754`
- [ ] **B.** `0.6667`
- [ ] **C.** `0.5279`
- [ ] **D.** `0.3333`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For `[0, 0]`: `a = d([0,0], [0,2]) = 2.0`. Distances to Cluster 1 (`[6, 0]` and `[6, 2]`): `6.0` and `√(6² + 2²) = √40 ≈ 6.3246`, so `b = (6.0 + 6.3246) / 2 ≈ 6.1623`. Thus `s = (6.1623 - 2.0) / 6.1623 = 4.1623 / 6.1623 ≈ 0.6754` (same for all 4 symmetric points).
- **Option B (Incorrect):** `0.6667` uses `b = 6.0` alone instead of averaging `6.0` and `√40`.
- **Option C (Incorrect):** `0.5279` corresponds to horizontal separation `4` instead of `6`.
- **Option D (Incorrect):** `0.3333` corresponds to `a = 3, b = 4.5`.

</details>

---

### 48. Question

Trace `train_test_split` on a `120`-row churn DataFrame with `20` positive (`1`) and `100` negative (`0`) labels:

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.15, random_state=42, stratify=y
)
print(len(X_train), len(X_test), int(y_test.sum()), int(y_train.sum()))
```

What exact 4 integers are printed?

- [ ] **A.** `102 18 3 17`
- [ ] **B.** `105 15 3 17`
- [ ] **C.** `102 18 10 10`
- [ ] **D.** `18 102 17 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `test_size = 0.15` of `120` = `18` test rows and `102` train rows. With `stratify=y` (`20/120 = 1/6` positive), `y_test.sum() = 18 × (1/6) = 3` and `y_train.sum() = 20 - 3 = 17`.
- **Option B (Incorrect):** `0.15 × 120 = 18`, not `15`.
- **Option C (Incorrect):** `stratify=y` maintains the `1/6` ratio (`3` vs `15`), not `10` vs `10`.
- **Option D (Incorrect):** `X_train` (102) comes before `X_test` (18).

</details>

---

### 49. Question

In Scikit-Learn, what does calling `km.score(X)` return for the fitted `KMeans` model from Question 36 (`km.inertia_ == 4.0`)?

```python
print(km.score(X))
```

- [ ] **A.** `-4.0` (the opposite/negation of `inertia_` / WCSS, because Scikit-Learn `.score()` follows the convention that higher is better)
- [ ] **B.** `4.0` (identical to `km.inertia_`)
- [ ] **C.** `0.6754` (the Silhouette score)
- [ ] **D.** `1.0` (R² because `X` matches the training array)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scikit-Learn's `KMeans.score(X)` returns `-inertia_` (`-4.0`) so that higher scores correspond to tighter clusters (consistent with maximization scorers).
- **Option B (Incorrect):** `inertia_` is positive (`4.0`), whereas `.score()` negates it (`-4.0`).
- **Option C (Incorrect):** `KMeans.score()` computes negative WCSS, not Silhouette score.
- **Option D (Incorrect):** `KMeans` is unsupervised and does not compute R².

</details>

---

### 50. Question

Trace this complete end-to-end `Pipeline` combining `StandardScaler` and `KMeans`:

```python
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.pipeline import Pipeline

X_train_seg = np.array([[10, 100], [10, 300], [30, 100], [30, 300]], dtype=float)
pipe = Pipeline([
    ("sc", StandardScaler()),
    ("km", KMeans(n_clusters=2, init=np.array([[-1.0, 0.0], [1.0, 0.0]]), n_init=1))
])
pipe.fit(X_train_seg)

print(pipe.named_steps["km"].cluster_centers_.tolist())
print(pipe.predict([[12, 120], [28, 250]]).tolist())
print(pipe.score(X_train_seg))
```

Select every exact output produced by those three `print` statements.

- [ ] **A.** `cluster_centers_` prints `[[-1.0, 0.0], [1.0, 0.0]]`.
- [ ] **B.** `pipe.predict([[12, 120], [28, 250]])` scales `[12, 120]` to `[-0.8, -0.8]` (nearest `[-1, 0]`) and `[28, 250]` to `[0.8, 0.5]` (nearest `[1, 0]`), printing `[0, 1]`.
- [ ] **C.** `pipe.score(X_train_seg)` prints `-4.0`.
- [ ] **D.** `pipe.predict([[12, 120], [28, 250]])` raises a `ValueError` because `StandardScaler` was never manually called on the new rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `X_train_seg` scales to `{(-1,-1), (-1,1), (1,-1), (1,1)}`, so Cluster 0 (`x = -1`) has mean `[-1.0, 0.0]` and Cluster 1 (`x = +1`) has mean `[1.0, 0.0]`.
- **Option B (Correct):** `Pipeline.predict` automatically runs `sc.transform(...)` before `km.predict(...)`: `(12-20)/10 = -0.8` → Cluster `0`; `(28-20)/10 = +0.8` → Cluster `1`.
- **Option C (Correct):** `Pipeline.score` scales `X_train_seg` and evaluates `km.score(...) = -inertia_ = -4.0`.
- **Option D (Incorrect):** The `Pipeline` automatically applies the fitted `StandardScaler.transform` inside `.predict()`.

</details>

---
