# Calculation & Tracing Test — EDA & Business Thinking (50 Questions)

### 1. Question

A newly loaded order table contains `12,500` rows. Running `df["Discount"].isnull().sum()` returns `875`.

What percentage of values in the `Discount` column are missing? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:

- **Step 1:** Missing percentage = `(missing_count / total_rows) × 100`.
- **Step 2:** `(875 / 12,500) × 100 = 0.07 × 100 = 7%`.

</details>

---

### 2. Question

Consider the 7 transaction amounts (in USD):

```python
amounts = pd.Series([100, 110, 120, 130, 140, 150, 950])
```

Which statements accurately quantify the center and skewness of `amounts`?

- [ ] **A.** The mean is `242.86` (`1700 / 7`).
- [ ] **B.** The median is `130.0`.
- [ ] **C.** Because `Mean > Median` by `112.86`, the distribution is right-skewed (`skew ≈ +2.63`).
- [ ] **D.** The median is `242.86` because `950` pulls the middle value upward.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Sum = `100 + 110 + 120 + 130 + 140 + 150 + 950 = 1700`, and `1700 / 7 = 242.857... ≈ 242.86`.
- **Option B (Correct):** The 4th element in the sorted 7-item list is `130`.
- **Option C (Correct):** `Mean (242.86) > Median (130)` indicates positive right-skewness (`pd.Series.skew() = 2.63`).
- **Option D (Incorrect):** The median depends only on rank order, not extreme magnitude, so it stays at `130.0`.

</details>

---

### 3. Question

An exam dataset has 7 student scores:

```python
scores = pd.Series([20, 82, 85, 90, 90, 92, 95])
```

What are the exact mode, median, and rounded mean (to 2 decimal places) of `scores`, and what is the skew direction?

- [ ] **A.** Mode = `90`, Median = `90`, Mean = `79.14`, Left-skewed (`Mean < Median`)
- [ ] **B.** Mode = `90`, Median = `85`, Mean = `79.14`, Right-skewed (`Mean > Median`)
- [ ] **C.** Mode = `95`, Median = `90`, Mean = `90.00`, Symmetric
- [ ] **D.** Mode = `90`, Median = `90`, Mean = `88.50`, Left-skewed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `90` appears twice (mode = `90`); the 4th sorted value is `90` (median = `90`); sum = `20 + 82 + 85 + 90 + 90 + 92 + 95 = 554`, and `554 / 7 = 79.1428... ≈ 79.14`. Since `Mean (79.14) < Median (90)` due to the low score `20`, the distribution is left-skewed (`skew = -2.50`).
- **Option B (Incorrect):** The 4th value is `90`, not `85`, and `Mean < Median` is left-skewed.
- **Option C (Incorrect):** `95` appears once, and `20` pulls the mean down to `79.14`.
- **Option D (Incorrect):** `554 / 7 = 79.14`, not `88.50`.

</details>

---

### 4. Question

Given the sorted 9-element Series:

```python
s = pd.Series([12, 15, 18, 22, 25, 30, 34, 40, 95])
```

Using Pandas' default linear quantile positions (`index = 0.25 × (9 - 1) = 2` for `Q1`, and `0.75 × (9 - 1) = 6` for `Q3`):

What is the exact IQR upper outlier bound (`Q3 + 1.5 × IQR`) for `s`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `58`

#### Explanations:

- **Step 1:** At 0-based index `2` (`25%`), `Q1 = 18`.
- **Step 2:** At 0-based index `6` (`75%`), `Q3 = 34`.
- **Step 3:** `IQR = Q3 - Q1 = 34 - 18 = 16`.
- **Step 4:** Upper bound = `Q3 + 1.5 × IQR = 34 + 1.5 × 16 = 34 + 24 = 58` (flagging `95` as an outlier).

</details>

---

### 5. Question

For a continuous retail metric, `Q1 = 40` and `Q3 = 80`.

Which values fall outside the `1.5 × IQR` outlier bounds?

- [ ] **A.** Lower bound = `-20` and Upper bound = `140`.
- [ ] **B.** A value of `145` is flagged as an upper outlier.
- [ ] **C.** A value of `-10` is flagged as a lower outlier.
- [ ] **D.** A value of `140` lies right on the upper boundary (`not > 140`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:

- **Option A (Correct):** `IQR = 80 - 40 = 40`; `1.5 × IQR = 60`. Lower bound = `40 - 60 = -20`; Upper bound = `80 + 60 = 140`.
- **Option B (Correct):** `145 > 140`, so it is flagged as an outlier.
- **Option C (Incorrect):** `-10` is greater than `-20`, so it is inside `[-20, 140]`.
- **Option D (Correct):** Strict inequality `x > upper_bound` does not flag `140`.

</details>

---

### 6. Question

Consider the 5-element Series:

```python
x = pd.Series([4, 8, 12, 16, 20])
```

Which statements accurately compare sample (`ddof=1`, Pandas default) and population (`ddof=0`) variance and standard deviation?

- [ ] **A.** The mean is `12.0` and sum of squared deviations from the mean is `160`.
- [ ] **B.** Sample variance (`ddof=1`) is `40.0`, and sample standard deviation is `6.32` (`√40`).
- [ ] **C.** Population variance (`ddof=0`) is `32.0`, and population standard deviation is `5.66` (`√32`).
- [ ] **D.** Sample standard deviation is always smaller than population standard deviation for `n > 1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Mean = `60 / 5 = 12.0`. Deviations `[-8, -4, 0, 4, 8]` squared give `64 + 16 + 0 + 16 + 64 = 160`.
- **Option B (Correct):** Sample variance = `160 / (5 - 1) = 40.0`; `√40 ≈ 6.3246 ≈ 6.32`.
- **Option C (Correct):** Population variance = `160 / 5 = 32.0`; `√32 ≈ 5.6569 ≈ 5.66`.
- **Option D (Incorrect):** Dividing by `n - 1` instead of `n` makes sample std *larger* than population std.

</details>

---

### 7. Question

Two product lines report the following daily sales statistics:

- **Product A**: `mean = $50`, `std = $15`
- **Product B**: `mean = $200`, `std = $40`

Comparing relative variability via Coefficient of Variation (`CV = std / mean × 100%`), which statement is accurate?

- [ ] **A.** Product A has higher relative variability (`CV = 30%`) than Product B (`CV = 20%`).
- [ ] **B.** Product B has higher relative variability because `$40 > $15`.
- [ ] **C.** Both products have the same CV (`25%`).
- [ ] **D.** Product A has `CV = 3.33%` (`50 / 15`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `CV_A = 15 / 50 × 100 = 30.0%`; `CV_B = 40 / 200 × 100 = 20.0%`. Relative to its mean, Product A fluctuates more.
- **Option B (Incorrect):** `$40 > $15` compares absolute dollar spread, not relative CV.
- **Option C (Incorrect):** `30% != 20%`.
- **Option D (Incorrect):** `50 / 15` inverts `std / mean`.

</details>

---

### 8. Question

A column of daily order totals has `mean = 75` and `std = 12`. An order has `amount = 45`.

What is the exact Z-score of this order?

- [ ] **A.** `-2.5`
- [ ] **B.** `+2.5`
- [ ] **C.** `-0.6`
- [ ] **D.** `-30.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `Z = (x - mean) / std = (45 - 75) / 12 = -30 / 12 = -2.5`.
- **Option B (Incorrect):** Since `45 < 75`, the Z-score must be negative.
- **Option C (Incorrect):** `-0.6` incorrectly computes `(45 - 75) / 50` or `-12 / 20`.
- **Option D (Incorrect):** `-30.0` is the raw deviation `(x - mean)` before dividing by `std`.

</details>

---

### 9. Question

Given two paired variables with `n = 5`:

- `x = [1, 2, 3, 4, 5]` (`mean_x = 3`, `std_x ≈ 1.5811`)
- `y = [2, 5, 4, 7, 12]` (`mean_y = 6`, `std_y ≈ 3.8079`)

What is the exact sample covariance (`ddof=1`) between `x` and `y`?

- [ ] **A.** `5.5`
- [ ] **B.** `4.4`
- [ ] **C.** `22.0`
- [ ] **D.** `0.9135`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Deviations `(x - 3) = [-2, -1, 0, 1, 2]` and `(y - 6) = [-4, -1, -2, 1, 6]`. Products = `[8, 1, 0, 1, 12]`, summing to `22`. Sample covariance (`ddof=1`) = `22 / (5 - 1) = 22 / 4 = 5.5`.
- **Option B (Incorrect):** `22 / 5 = 4.4` uses `ddof=0` (population covariance), not sample covariance (`ddof=1`).
- **Option C (Incorrect):** `22.0` is the sum of cross-products before dividing by `n - 1`.
- **Option D (Incorrect):** `5.5 / (1.5811 × 3.8079) ≈ 0.9135` is the Pearson correlation `r`, not the covariance.

</details>

---

### 10. Question

Two numeric columns `X` and `Y` have sample covariance `cov(X, Y) = -36`, sample standard deviation `s_x = 5`, and sample standard deviation `s_y = 12`.

What is the exact Pearson correlation coefficient `r` between `X` and `Y`?

- [ ] **A.** `-0.60`
- [ ] **B.** `+0.60`
- [ ] **C.** `-0.72`
- [ ] **D.** `-3.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `r = cov(X, Y) / (s_x × s_y) = -36 / (5 × 12) = -36 / 60 = -0.60`.
- **Option B (Incorrect):** Negative covariance always produces negative correlation.
- **Option C (Incorrect):** `-36 / 50 = -0.72` omits `s_y = 12` properly.
- **Option D (Incorrect):** Correlation `r` must lie within `[-1, +1]`.

</details>

---

### 11. Question

In an online checkout funnel, `4,500` users reach `Started checkout`, and `1,350` users advance to `Completed purchase`.

What is the step-to-step conversion rate (%) from `Started checkout` to `Completed purchase`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `30`

#### Explanations:

- **Step 1:** Step conversion = `(1,350 / 4,500) × 100`.
- **Step 2:** `1,350 / 4,500 = 0.30`, so `0.30 × 100 = 30%`.

</details>

---

### 12. Question

A retail dataset has total `Sales` of `$458,610` across `2,000` line-item rows belonging to `1,000` unique `Order ID`s.

Which statements accurately distinguish Average Order Value (AOV) from average line-item sales?

- [ ] **A.** True Average Order Value (AOV) is `$458.61` (`$458,610 / 1,000` orders).
- [ ] **B.** Average line-item sale is `$229.31` (`$458,610 / 2,000` rows).
- [ ] **C.** Each order contains an average of `2.0` line items (`2,000 / 1,000`).
- [ ] **D.** `df["Sales"].mean()` equals `$458.61` directly without grouping by `Order ID`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Order-level AOV divides total revenue by unique `Order ID` count: `458,610 / 1,000 = $458.61`.
- **Option B (Correct):** Row-level mean divides by `2,000` line items: `458,610 / 2,000 = $229.305 ≈ $229.31`.
- **Option C (Correct):** `2,000 rows / 1,000 orders = 2.0` line items per order.
- **Option D (Incorrect):** `df["Sales"].mean()` averages across the `2,000` rows (`$229.31`), not across `1,000` orders.

</details>

---

### 13. Question

A March cohort starts with `2,500` active users at Month 0. At Month 1, `1,625` users remain active.

What are the exact Month-1 retention rate and Month-1 churn rate?

- [ ] **A.** Retention = `65.0%`, Churn = `35.0%`
- [ ] **B.** Retention = `35.0%`, Churn = `65.0%`
- [ ] **C.** Retention = `60.0%`, Churn = `40.0%`
- [ ] **D.** Retention = `87.5%`, Churn = `12.5%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Retention = `1,625 / 2,500 × 100 = 65.0%`; Churned users = `2,500 - 1,625 = 875`, so Churn = `875 / 2,500 × 100 = 35.0%`.
- **Option B (Incorrect):** Retention and churn percentages are swapped.
- **Option C (Incorrect):** `1,500 / 2,500` would be `60%`, not `1,625 / 2,500`.
- **Option D (Incorrect):** `87.5%` mistakes `875` churned users for `87.5%`.

</details>

---

### 14. Question

An order generates `$1,800` in `Sales` and `$450` in `Profit`.

What is the exact profit margin percentage (`Profit / Sales × 100`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `25`

#### Explanations:

- **Step 1:** Margin = `($450 / $1,800) × 100`.
- **Step 2:** `450 / 1800 = 0.25`, so `0.25 × 100 = 25%`.

</details>

---

### 15. Question

Total regional sales in a retail dataset break down as:

- `West`: `$725,458`
- `East`: `$678,781`
- `Central`: `$501,240`
- `South`: `$391,722`

Which statements accurately describe the regional revenue shares?

- [ ] **A.** Total sales across all four regions sum to `$2,297,201`.
- [ ] **B.** `West` holds the largest share at `31.58%`.
- [ ] **C.** `South` holds the smallest share at `17.05%`.
- [ ] **D.** `West` and `East` combined generate less than `50%` of total sales.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `725,458 + 678,781 + 501,240 + 391,722 = 2,297,201`.
- **Option B (Correct):** `725,458 / 2,297,201 × 100 = 31.58008...% ≈ 31.58%`.
- **Option C (Correct):** `391,722 / 2,297,201 × 100 = 17.05214...% ≈ 17.05%`.
- **Option D (Incorrect):** `West + East = 1,404,239`, which is `61.13%` (`> 50%`) of total sales.

</details>

---

### 16. Question

A retail brand computes Customer Lifetime Value (LTV) using:
`LTV = Average Order Value × Annual Purchase Frequency × Profit Margin × Average Customer Lifespan (years)`

Given `AOV = $150`, `Frequency = 4 orders/year`, `Profit Margin = 30%`, and `Lifespan = 2.5 years`:

What is the Customer Lifetime Value (LTV) in dollars? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `450`

#### Explanations:

- **Step 1:** Annual revenue per customer = `$150 × 4 = $600/year`.
- **Step 2:** Annual profit per customer = `$600 × 0.30 = $180/year`.
- **Step 3:** Over `2.5` years, `LTV = $180 × 2.5 = $450`.

</details>

---

### 17. Question

Using the LTV of `$450` from an e-commerce cohort where Customer Acquisition Cost (`CAC`) is `$90`:

What is the `LTV : CAC` ratio?

- [ ] **A.** `5.0 : 1`
- [ ] **B.** `0.2 : 1`
- [ ] **C.** `3.6 : 1`
- [ ] **D.** `360 : 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `LTV / CAC = 450 / 90 = 5.0` (`5.0 : 1`).
- **Option B (Incorrect):** `90 / 450 = 0.2` inverts the ratio (`CAC : LTV`).
- **Option C (Incorrect):** `(450 - 90) / 100 = 3.6` is not the `LTV : CAC` formula.
- **Option D (Incorrect):** `450 - 90 = 360` is net profit after CAC, not the ratio.

</details>

---

### 18. Question

A store has two customer segments:

- Segment A: `60` orders with mean order value `$100`
- Segment B: `40` orders with mean order value `$150`

What is the overall weighted mean order value across all `100` orders?

- [ ] **A.** `$120`
- [ ] **B.** `$125`
- [ ] **C.** `$130`
- [ ] **D.** `$115`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Total revenue = `(60 × $100) + (40 × $150) = $6,000 + $6,000 = $12,000`. Divided by `100` total orders = `$120`.
- **Option B (Incorrect):** `($100 + $150) / 2 = $125` is the unweighted average of the two segment means, ignoring the 60/40 sample sizes.
- **Option C (Incorrect):** Swapping weights (`40×100 + 60×150`) gives `$130`.
- **Option D (Incorrect):** Arithmetic error.

</details>

---

### 19. Question

An analyst runs `plt.hist(x, bins=25)` on a numeric Series `x` whose minimum value is `10` and maximum value is `510`.

What is the uniform bin width created by Matplotlib?

- [ ] **A.** `20`
- [ ] **B.** `20.4`
- [ ] **C.** `25`
- [ ] **D.** `500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `bin_width = (max - min) / bins = (510 - 10) / 25 = 500 / 25 = 20`.
- **Option B (Incorrect):** `510 / 25 = 20.4` forgets to subtract `min = 10`.
- **Option C (Incorrect):** `25` is the number of bins, not the width of each bin.
- **Option D (Incorrect):** `500` is the total range `(max - min)`.

</details>

---

### 20. Question

An order line item in `Sample Superstore` records discounted `Sales = $360` after a `40%` discount (`Discount = 0.40`).

What was the original pre-discount list price (`Sales / (1 - Discount)`)?

- [ ] **A.** `$600`
- [ ] **B.** `$504`
- [ ] **C.** `$900`
- [ ] **D.** `$144`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Since `360 = List_Price × (1 - 0.40) = 0.60 × List_Price`, `List_Price = 360 / 0.60 = $600`.
- **Option B (Incorrect):** `$360 × 1.40 = $504` adds `40%` of the *discounted* price rather than reversing `1 - 0.40`.
- **Option C (Incorrect):** `$360 / 0.40 = $900` divides by `Discount` instead of `(1 - Discount)`.
- **Option D (Incorrect):** `$360 × 0.40 = $144` is `40%` of `$360`, smaller than the discounted price itself.

</details>

---

### 21. Question

A column of `1,000` rows has `900` non-null entries with a mean of `50`, and `100` missing (`NaN`) entries. An analyst fills all `100` missing values with the column's median of `40`.

What is the new mean of all `1,000` rows after median imputation?

- [ ] **A.** `49.0`
- [ ] **B.** `45.0`
- [ ] **C.** `50.0`
- [ ] **D.** `48.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Existing sum = `900 × 50 = 45,000`. Added sum from 100 imputed `40`s = `100 × 40 = 4,000`. New total = `49,000` across `1,000` rows → new mean = `49,000 / 1,000 = 49.0`.
- **Option B (Incorrect):** `(50 + 40) / 2 = 45.0` ignores the 900-to-100 weighting.
- **Option C (Incorrect):** Imputing `40` (`< 50`) lowers the mean below `50.0` (only imputing the mean preserves `50.0`).
- **Option D (Incorrect):** `48.0` would require `200` imputed values of `40`.

</details>

---

### 22. Question

Consider the sorted 13-element Series:

```python
d = pd.Series([10, 12, 14, 15, 16, 18, 20, 22, 24, 26, 28, 80, 95])
```

With Pandas linear quantiles (`Q1` at index `0.25 × 12 = 3` and `Q3` at index `0.75 × 12 = 9`):

Which statements accurately apply the `1.5 × IQR` rule to `d`?

- [ ] **A.** `Q1 = 15`, `Q3 = 26`, and `IQR = 11`.
- [ ] **B.** The lower bound is `-1.5` and the upper bound is `42.5`.
- [ ] **C.** Exactly `2` values (`80` and `95`) are flagged as outliers.
- [ ] **D.** `10` is flagged as a lower outlier because it is the minimum value.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** 0-based index `3` is `15`; index `9` is `26`; `IQR = 26 - 15 = 11`.
- **Option B (Correct):** `1.5 × 11 = 16.5`. Lower = `15 - 16.5 = -1.5`; Upper = `26 + 16.5 = 42.5`.
- **Option C (Correct):** Only `80` and `95` exceed `42.5`, and none are `< -1.5`.
- **Option D (Incorrect):** `10 > -1.5`, so `10` is well within normal IQR bounds.

</details>

---

### 23. Question

An e-commerce funnel receives `50,000` visits per month with these baseline step conversion rates and Average Order Value (`AOV = $80`):

- `Visit → Add to Cart`: `30%`
- `Add to Cart → Checkout`: `50%`
- `Checkout → Purchase`: `60%`

Suppose a payment UX improvement raises `Checkout → Purchase` from `60%` to `72%`, while earlier rates and `AOV` remain unchanged.

How much additional monthly revenue (in dollars) does this checkout improvement generate?

- [ ] **A.** `$72,000`
- [ ] **B.** `$360,000`
- [ ] **C.** `$432,000`
- [ ] **D.** `$90,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Users reaching Checkout = `50,000 × 0.30 × 0.50 = 7,500`. Baseline purchases = `7,500 × 0.60 = 4,500` (`$360,000`). New purchases = `7,500 × 0.72 = 5,400` (`$432,000`). Additional revenue = `$432,000 - $360,000 = $72,000` (`900` extra orders × `$80`).
- **Option B (Incorrect):** `$360,000` is the baseline monthly revenue before the improvement.
- **Option C (Incorrect):** `$432,000` is the new total monthly revenue, not the incremental gain.
- **Option D (Incorrect):** `900 × $100` overstates AOV (`$80`).

</details>

---

### 24. Question

Two acquisition cohorts report Month-1 activity:

- **Jan cohort**: `400` Month-0 users → `200` active in Month 1 (`50.0%`)
- **Feb cohort**: `1,600` Month-0 users → `1,200` active in Month 1 (`75.0%`)

Which statements accurately quantify the unweighted cohort average versus the weighted overall Month-1 retention?

- [ ] **A.** Unweighted mean of the two cohort percentages is `62.5%` (`(50 + 75) / 2`).
- [ ] **B.** True user-weighted overall Month-1 retention is `70.0%` (`1,400 / 2,000`).
- [ ] **C.** The unweighted mean understates overall retention by `7.5` percentage points because Feb is `4×` larger than Jan.
- [ ] **D.** Weighted and unweighted retention are identical whenever cohort Month-0 sizes differ.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `(50.0 + 75.0) / 2 = 62.5%`.
- **Option B (Correct):** Total active in Month 1 = `200 + 1,200 = 1,400`; total Month 0 = `400 + 1,600 = 2,000`; `1,400 / 2,000 × 100 = 70.0%`.
- **Option C (Correct):** `70.0% - 62.5% = 7.5` percentage points difference due to Feb's 4× larger cohort weight.
- **Option D (Incorrect):** They only match when all cohorts have equal starting counts (or identical retention rates).

</details>

---

### 25. Question

Using the `Sample Superstore` summary statistics from Cell 22 (`Sales`: `mean = 229.86`, `std = 623.25`; `Profit`: `mean = 28.66`, `std = 234.26`):
A transaction has `Sales = $1,476.36` and `Profit = $731.44`.

Which statements compare the Z-scores of `Sales` and `Profit` for this transaction?

- [ ] **A.** `Z_Sales = +2.00` (`(1476.36 - 229.86) / 623.25`).
- [ ] **B.** `Z_Profit = +3.00` (`(731.44 - 28.66) / 234.26`).
- [ ] **C.** Relative to its own column distribution, `Profit` (`+3.00` std) is further above average than `Sales` (`+2.00` std).
- [ ] **D.** `Sales` has a higher Z-score than `Profit` because `$1,476.36 > $731.44`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `(1476.36 - 229.86) / 623.25 = 1246.50 / 623.25 = 2.00`.
- **Option B (Correct):** `(731.44 - 28.66) / 234.26 = 702.78 / 234.26 = 3.00`.
- **Option C (Correct):** Z-scores put disparate scales onto standard deviation units (`+3.00 > +2.00`).
- **Option D (Incorrect):** Raw dollar magnitude cannot be compared directly across variables with different means and spreads.

</details>

---

### 26. Question

Compute the Pearson correlation coefficient `r` for the paired arrays:

- `x = [10, 20, 30, 40]`
- `y = [25, 20, 15, 10]`

What is the exact value of `r`?

- [ ] **A.** `-1.0`
- [ ] **B.** `+1.0`
- [ ] **C.** `-0.5`
- [ ] **D.** `0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Every point satisfies `y = -0.5x + 30` (`-0.5(10)+30=25`, `-0.5(20)+30=20`, etc.). A strict straight line with negative slope yields exact Pearson `r = -1.0`.
- **Option B (Incorrect):** `y` decreases as `x` increases, so correlation is negative, not `+1.0`.
- **Option C (Incorrect):** `-0.5` is the linear *slope*, whereas Pearson `r` normalizes by standard deviations to `-1.0`.
- **Option D (Incorrect):** There is zero deviation from the downward line.

</details>

---

### 27. Question

Compute the Pearson correlation coefficient `r` for:

- `x = [2, 4, 6, 8]` (`mean_x = 5`)
- `y = [3, 5, 4, 8]` (`mean_y = 5`)

What is `r` rounded to 3 decimal places?

- [ ] **A.** `0.837`
- [ ] **B.** `0.700`
- [ ] **C.** `0.912`
- [ ] **D.** `0.500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Deviations `dx = [-3, -1, 1, 3]` and `dy = [-2, 0, -1, 3]`. Cross-product sum `∑(dx·dy) = 6 + 0 - 1 + 9 = 14`. Sums of squares: `∑dx² = 9 + 1 + 1 + 9 = 20`, `∑dy² = 4 + 0 + 1 + 9 = 14`. Then `r = 14 / √(20 × 14) = 14 / √280 ≈ 14 / 16.7332 = 0.83666 ≈ 0.837`.
- **Option B (Incorrect):** `14 / 20 = 0.700` divides by `∑dx²` instead of `√(∑dx² · ∑dy²)`.
- **Option C (Incorrect):** Overestimates correlation.
- **Option D (Incorrect):** Underestimates correlation.

</details>

---

### 28. Question

Ten transactions have a mean value of `$400`. An analyst inspects the highest transaction (`$2,000`), discovers a misplaced extra zero (`$200` was intended), and corrects `$2,000` to `$200`.

What is the corrected mean across all 10 transactions? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `220`

#### Explanations:

- **Step 1:** Original total = `10 × $400 = $4,000`.
- **Step 2:** Net change = `$200 - $2,000 = -$1,800`.
- **Step 3:** Corrected total = `$4,000 - $1,800 = $2,200`.
- **Step 4:** Corrected mean = `$2,200 / 10 = $220`.

</details>

---

### 29. Question

A retail store reports category totals:

- **Technology**: `Sales = $836,154`, `Profit = $145,455`
- **Office Supplies**: `Sales = $719,047`, `Profit = $122,491`
- **Furniture**: `Sales = $742,000`, `Profit = $18,451`

Which statements accurately compare profit margins (`Profit / Sales × 100`) across categories?

- [ ] **A.** Technology has the highest profit margin at `17.40%`.
- [ ] **B.** Office Supplies has a `17.04%` profit margin, nearly matching Technology despite lower total revenue.
- [ ] **C.** Furniture generates more revenue than Office Supplies (`$742,000 > $719,047`), yet yields only a `2.49%` profit margin.
- [ ] **D.** The overall store-wide profit margin across all three categories is `25.00%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `145,455 / 836,154 × 100 = 17.3957% ≈ 17.40%`.
- **Option B (Correct):** `122,491 / 719,047 × 100 = 17.0352% ≈ 17.04%`.
- **Option C (Correct):** `18,451 / 742,000 × 100 = 2.4867% ≈ 2.49%`.
- **Option D (Incorrect):** Overall margin = `(145,455 + 122,491 + 18,451) / (836,154 + 719,047 + 742,000) × 100 = 286,397 / 2,297,201 × 100 = 12.47%`.

</details>

---

### 30. Question

A subscription cohort starts with `4,000` users at Month 0.

- Between Month 0 → Month 1, `80%` of Month-0 users remain active.
- Between Month 1 → Month 2, `75%` of Month-1 active users remain active.
- Between Month 2 → Month 3, `75%` of Month-2 active users remain active.

How many users remain active at Month 3, and what is the cumulative retention rate relative to Month 0?

- [ ] **A.** `1,800` active users; `45.0%` cumulative Month-3 retention
- [ ] **B.** `2,400` active users; `60.0%` cumulative Month-3 retention
- [ ] **C.** `1,200` active users; `30.0%` cumulative Month-3 retention
- [ ] **D.** `2,000` active users; `50.0%` cumulative Month-3 retention

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Month 1 = `4,000 × 0.80 = 3,200`; Month 2 = `3,200 × 0.75 = 2,400`; Month 3 = `2,400 × 0.75 = 1,800`. Cumulative Month-3 retention = `1,800 / 4,000 × 100 = 45.0%` (`0.80 × 0.75 × 0.75 = 0.45`).
- **Option B (Incorrect):** `2,400` (`60.0%`) is the Month-2 count, stopping one step early.
- **Option C (Incorrect):** `1,200` miscalculates sequential multiplication (`0.80 + 0.75 + 0.75` confusion).
- **Option D (Incorrect):** Arithmetic error.

</details>

---

### 31. Question

Using Pearson's second skewness coefficient `Sk₂ = 3 × (Mean - Median) / Std` on `Sample Superstore` summary statistics from Cell 22:

- `Sales`: `mean = 229.86`, `median = 54.49`, `std = 623.25`
- `Discount`: `mean = 0.16`, `median = 0.20`, `std = 0.21`

Which statement accurately computes and compares `Sk₂` for `Sales` and `Discount`?

- [ ] **A.** `Sk₂(Sales) = +0.84` (right-skewed); `Sk₂(Discount) = -0.57` (left-skewed relative to median `0.20`)
- [ ] **B.** `Sk₂(Sales) = -0.84`; `Sk₂(Discount) = +0.57`
- [ ] **C.** `Sk₂(Sales) = +0.28`; `Sk₂(Discount) = -0.19`
- [ ] **D.** Both columns have positive `Sk₂` because neither column has negative numbers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `Sk₂(Sales) = 3 × (229.86 - 54.49) / 623.25 = 526.11 / 623.25 = +0.844 ≈ +0.84`; `Sk₂(Discount) = 3 × (0.16 - 0.20) / 0.21 = -0.12 / 0.21 = -0.571 ≈ -0.57`.
- **Option B (Incorrect):** Signs are reversed.
- **Option C (Incorrect):** Omits the factor of `3` in Pearson's second skewness formula.
- **Option D (Incorrect):** Skewness sign depends on `(Mean - Median)` / tail asymmetry, not whether raw values are negative.

</details>

---

### 32. Question

A product has a pre-discount list price of `$1,000` and a unit cost of `$700`.

At what discount percentage does the transaction hit break-even (`Profit = $0`), and what is the `Profit` if sold at a `40%` discount?

- [ ] **A.** Break-even discount = `30%`; Profit at `40%` discount = `-$100`
- [ ] **B.** Break-even discount = `70%`; Profit at `40%` discount = `+$100`
- [ ] **C.** Break-even discount = `30%`; Profit at `40%` discount = `-$300`
- [ ] **D.** Break-even discount = `40%`; Profit at `40%` discount = `$0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Break-even occurs when `Sales = Cost = $700`, requiring a `$300` discount on `$1,000` (`300 / 1000 = 30%`). At `40%` discount, `Sales = $1,000 × (1 - 0.40) = $600`, so `Profit = $600 - $700 = -$100`.
- **Option B (Incorrect):** `70%` is `Cost / List_Price`, whereas break-even discount is `1 - Cost / List_Price = 30%`.
- **Option C (Incorrect):** At `40%` discount, `Sales` drops `$400` from list price, only `$100` below `$700` cost.
- **Option D (Incorrect):** `40%` discount produces a `$100` loss, not break-even.

</details>

---

### 33. Question

Compare the **IQR rule** (`Q3 + 1.5 × IQR`) against the **2-standard-deviation rule** (`mean + 2 × std`) on the dataset:

```python
s = pd.Series([10, 12, 13, 14, 15, 16, 17, 18, 50])
```

Given `Q1 = 13.0`, `Q3 = 17.0`, `mean = 18.33`, and `sample std = 12.13`:

Which statements accurately compare the two upper thresholds on `s`?

- [ ] **A.** The IQR upper threshold is `23.0` (`17.0 + 1.5 × 4.0`).
- [ ] **B.** The `mean + 2 × std` threshold is `42.59` (`18.33 + 2 × 12.13`), inflated upward because `50` distorted both `mean` and `std`.
- [ ] **C.** Both methods flag `50` as an outlier, though IQR (`23.0`) is far more robust to extreme values distorting the threshold itself.
- [ ] **D.** `mean + 2 × std` is lower than `Q3 + 1.5 × IQR` here.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `IQR = 17.0 - 13.0 = 4.0`; `17.0 + 1.5 × 4.0 = 23.0`.
- **Option B (Correct):** `18.33 + 2 × 12.13 = 42.59` (exact `42.60` unrounded); the outlier `50` pulls both `mean` and `std` upward (masking effect).
- **Option C (Correct):** `50 > 42.60 > 23.0`, and quartiles (`Q1`, `Q3`) stay unaffected by `50`'s magnitude.
- **Option D (Incorrect):** `42.60 > 23.0`.

</details>

---

### 34. Question

A DataFrame has `15,000` rows and `12` columns: `4` `float64` columns, `3` `int64` columns, and `5` `object` columns.

How many bytes are occupied strictly by the numeric columns (`float64` and `int64`, `8` bytes per cell)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `840000`

#### Explanations:

- **Step 1:** Total numeric columns = `4 + 3 = 7` columns.
- **Step 2:** Each `float64` or `int64` element occupies `64 bits = 8 bytes`.
- **Step 3:** Total numeric bytes = `7 columns × 15,000 rows × 8 bytes = 840,000` bytes.

</details>

---

### 35. Question

In `Sample Superstore` (`5,009` unique `Order ID`s), total revenue across all rows is `$2,297,200.86` and total profit is `$286,397.02`.

What are the exact Average Order Value (AOV) and Average Profit per Order (rounded to 2 decimal places)?

- [ ] **A.** AOV = `$458.61`, Average Profit per Order = `$57.18`
- [ ] **B.** AOV = `$229.86`, Average Profit per Order = `$28.66`
- [ ] **C.** AOV = `$500.90`, Average Profit per Order = `$62.45`
- [ ] **D.** AOV = `$458.61`, Average Profit per Order = `$28.66`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `AOV = 2,297,200.86 / 5,009 = 458.6146... ≈ $458.61`; `Profit/Order = 286,397.02 / 5,009 = 57.1764... ≈ $57.18`.
- **Option B (Incorrect):** `$229.86` and `$28.66` are per-*line-item* averages (`divided by 9,994 rows`), not per-*order* averages.
- **Option C (Incorrect):** Misplaces decimal on `5,009`.
- **Option D (Incorrect):** Mixes order-level AOV with line-item profit mean.

</details>

---

### 36. Question

Trace the exact output of the following Pandas funnel code from `Pre-Notes.md`:

```python
funnel = pd.DataFrame({
    "stage": ["Visited site", "Added to cart", "Started checkout", "Completed purchase"],
    "users": [10000, 3500, 2000, 1200]
})

funnel["conversion_from_prev"] = (funnel["users"] / funnel["users"].shift(1) * 100).round(1)
funnel["conversion_from_top"] = (funnel["users"] / funnel["users"].iloc[0] * 100).round(1)
```

What exact pair of values appears at row index `2` (`"Started checkout"`) for `conversion_from_prev` and `conversion_from_top`?

- [ ] **A.** `conversion_from_prev = 57.1`, `conversion_from_top = 20.0`
- [ ] **B.** `conversion_from_prev = 35.0`, `conversion_from_top = 57.1`
- [ ] **C.** `conversion_from_prev = 60.0`, `conversion_from_top = 12.0`
- [ ] **D.** `conversion_from_prev = 20.0`, `conversion_from_top = 57.1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** At index `2` (`users = 2000`, `prev = 3500`, `top = 10000`): `conversion_from_prev = (2000 / 3500 × 100).round(1) = 57.1`; `conversion_from_top = (2000 / 10000 × 100).round(1) = 20.0`.
- **Option B (Incorrect):** `35.0` belongs to index `1` (`"Added to cart"`).
- **Option C (Incorrect):** `60.0` and `12.0` belong to index `3` (`"Completed purchase"`).
- **Option D (Incorrect):** The two columns are swapped.

</details>

---

### 37. Question

Trace the exact `pivot` DataFrame produced by this cohort code from `Pre-Notes.md`:

```python
cohort = pd.DataFrame({
    "cohort_month": ["Jan", "Jan", "Jan", "Feb", "Feb", "Feb"],
    "month_number": [0, 1, 2, 0, 1, 2],
    "active_users": [1000, 600, 450, 1200, 780, 600]
})

cohort["retention_pct"] = cohort.groupby("cohort_month")["active_users"] \
    .transform(lambda x: (x / x.iloc[0] * 100).round(1))

pivot = cohort.pivot(index="cohort_month", columns="month_number", values="retention_pct")
```

What exact values do `pivot.iloc[0, 1]` and `pivot.loc["Jan", 2]` return?

- [ ] **A.** `pivot.iloc[0, 1] = 65.0` and `pivot.loc["Jan", 2] = 45.0`
- [ ] **B.** `pivot.iloc[0, 1] = 60.0` and `pivot.loc["Jan", 2] = 50.0`
- [ ] **C.** `pivot.iloc[0, 1] = 100.0` and `pivot.loc["Jan", 2] = 45.0`
- [ ] **D.** `pivot.iloc[0, 1] = 65.0` and `pivot.loc["Jan", 2] = 50.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Because `pivot()` sorts index labels alphabetically, row `0` is `"Feb"` (`[100.0, 65.0, 50.0]`) and row `1` is `"Jan"` (`[100.0, 60.0, 45.0]`). Thus `pivot.iloc[0, 1]` (row `0` = `"Feb"`, col pos `1` = `month_number 1`) is `780 / 1200 × 100 = 65.0`, and `pivot.loc["Jan", 2]` is `450 / 1000 × 100 = 45.0`.
- **Option B (Incorrect):** Assumes `"Jan"` stayed at row position `0` instead of `"Feb"`.
- **Option C (Incorrect):** Column position `1` is `month_number = 1`, not `0`.
- **Option D (Incorrect):** `50.0` is `"Feb"` at month `2`, not `"Jan"`.

</details>

---

### 38. Question

Trace this NumPy slice based on Cell 24 of `EDA (1).ipynb`:

```python
arr = np.arange(0, 6000, 1000)
result = arr[1:-1].sum()
```

What exact integer value does `result` hold?

- [ ] **A.** `10000`
- [ ] **B.** `15000`
- [ ] **C.** `9000`
- [ ] **D.** `14000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `arr` is `array([0, 1000, 2000, 3000, 4000, 5000])`. Slicing `arr[1:-1]` drops the first (`0`) and last (`5000`) elements, leaving `array([1000, 2000, 3000, 4000])`, whose sum is `10000`.
- **Option B (Incorrect):** `15000` is the sum of the full array `arr` without slicing.
- **Option C (Incorrect):** `9000` drops `1000` as well (`2000 + 3000 + 4000`).
- **Option D (Incorrect):** `14000` includes `5000` (`arr[1:]`).

</details>

---

### 39. Question

Use the following 6-row retail DataFrame `df` for tracing:

```python
df = pd.DataFrame({
    "Order ID": ["O1", "O1", "O2", "O3", "O3", "O4"],
    "Category": ["Furniture", "Technology", "Office Supplies", "Furniture", "Technology", "Technology"],
    "Discount": [0.0, 0.2, 0.5, 0.7, 0.1, 0.0],
    "Profit": [50.0, 120.0, -30.0, -200.0, 80.0, 300.0]
})
```

Which statements accurately trace the outputs on `df`?

- [ ] **A.** `df["Order ID"].nunique()` returns `4`.
- [ ] **B.** `df[df["Discount"] >= 0.2]["Profit"].mean().round(2)` returns `-36.67`.
- [ ] **C.** `df[(df["Category"] == "Technology") & (df["Profit"] < 0)].shape[0]` returns `0`.
- [ ] **D.** `df["Category"].nunique()` returns `4`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Distinct `Order ID`s are `O1, O2, O3, O4` → `4`.
- **Option B (Correct):** Rows with `Discount >= 0.2` are indices `1, 2, 3` with `Profit` values `[120.0, -30.0, -200.0]`. Sum = `-110.0`, mean = `-110.0 / 3 = -36.666... ≈ -36.67`.
- **Option C (Correct):** All `Technology` rows (`120.0, 80.0, 300.0`) have positive profit, so `0` rows match.
- **Option D (Incorrect):** Distinct categories are `Furniture`, `Technology`, `Office Supplies` → `3`, not `4`.

</details>

---

### 40. Question

Using the same 6-row DataFrame `df` from Question 39:

```python
res = df[df["Profit"] < 0]
```

What are `res.index.tolist()` and `res.shape`?

- [ ] **A.** `res.index.tolist() == [2, 3]` and `res.shape == (2, 4)`
- [ ] **B.** `res.index.tolist() == [0, 1]` and `res.shape == (2, 4)`
- [ ] **C.** `res.index.tolist() == [2, 3]` and `res.shape == (2, 1)`
- [ ] **D.** `res.index.tolist() == [3, 4]` and `res.shape == (2, 4)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Negative `Profit` rows are index `2` (`-30.0`) and index `3` (`-200.0`). Boolean filtering preserves original index labels (`[2, 3]`) and all `4` columns (`(2, 4)`).
- **Option B (Incorrect):** Boolean filtering does not reset indices to `[0, 1]`.
- **Option C (Incorrect):** All 4 columns remain in `res`, not 1 column.
- **Option D (Incorrect):** Row index `4` has positive profit (`80.0`).

</details>

---

### 41. Question

Using the same 6-row DataFrame `df` from Question 39, trace:

```python
desc = df[["Discount", "Profit"]].describe().round(2)
```

What is `desc.shape`, and what exact value appears at `desc.loc["50%", "Profit"]`?

- [ ] **A.** `desc.shape == (8, 2)` and `desc.loc["50%", "Profit"] == 65.0`
- [ ] **B.** `desc.shape == (8, 2)` and `desc.loc["50%", "Profit"] == 53.33`
- [ ] **C.** `desc.shape == (6, 2)` and `desc.loc["50%", "Profit"] == 65.0`
- [ ] **D.** `desc.shape == (8, 4)` and `desc.loc["50%", "Profit"] == 80.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `.describe()` on `2` numeric columns always returns `8` rows (`count, mean, std, min, 25%, 50%, 75%, max`) × `2` columns → `(8, 2)`. Sorted `Profit` values are `[-200.0, -30.0, 50.0, 80.0, 120.0, 300.0]`; the median (`"50%"`) is the average of the 3rd and 4th values: `(50.0 + 80.0) / 2 = 65.0`.
- **Option B (Incorrect):** `53.33` is the `mean` (`320 / 6`), not the median (`"50%"`).
- **Option C (Incorrect):** `.describe()` outputs 8 summary rows, not 6.
- **Option D (Incorrect):** Only 2 columns (`["Discount", "Profit"]`) were selected.

</details>

---

### 42. Question

Using the same 6-row DataFrame `df` from Question 39, trace:

```python
g = df.groupby("Category")["Profit"].agg(["count", "sum", "mean"])
```

Which statements accurately describe `g`?

- [ ] **A.** `g.shape` is `(3, 3)`.
- [ ] **B.** `g.loc["Furniture", "sum"]` is `-150.0` and `g.loc["Furniture", "mean"]` is `-75.0`.
- [ ] **C.** `g.loc["Technology", "count"]` is `3` and `g.loc["Technology", "sum"]` is `500.0`.
- [ ] **D.** `g.index.tolist()` starts with `"Technology"` because `Technology` has the highest sum.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `3` unique categories × `3` aggregation columns (`count`, `sum`, `mean`) = `(3, 3)`.
- **Option B (Correct):** `Furniture` profits are `50.0` and `-200.0`: `sum = -150.0`, `mean = -150.0 / 2 = -75.0`.
- **Option C (Correct):** `Technology` profits are `120.0, 80.0, 300.0`: `count = 3`, `sum = 500.0`.
- **Option D (Incorrect):** `.groupby()` sorts group keys alphabetically by default (`['Furniture', 'Office Supplies', 'Technology']`), not by `sum`.

</details>

---

### 43. Question

Using the same 6-row DataFrame `df` from Question 39, trace the box-plot preparation code modeled on Cell 28 of `EDA (1).ipynb`:

```python
cats = df["Category"].unique()
pdata = [df[df["Category"] == c]["Profit"].values for c in cats]
```

What exact list of array lengths `[len(a) for a in pdata]` and exact first element `pdata[0].tolist()` are produced?

- [ ] **A.** Lengths `[2, 3, 1]` and `pdata[0].tolist() == [50.0, -200.0]`
- [ ] **B.** Lengths `[2, 1, 3]` and `pdata[0].tolist() == [50.0, -200.0]`
- [ ] **C.** Lengths `[3, 2, 1]` and `pdata[0].tolist() == [120.0, 80.0, 300.0]`
- [ ] **D.** Lengths `[2, 3, 1]` and `pdata[0].tolist() == [-30.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `.unique()` returns values in order of first appearance: `['Furniture', 'Technology', 'Office Supplies']`. Row counts in that exact order are: `Furniture` = `2` (`[50.0, -200.0]`), `Technology` = `3` (`[120.0, 80.0, 300.0]`), `Office Supplies` = `1` (`[-30.0]`), so lengths are `[2, 3, 1]` and `pdata[0].tolist()` is `[50.0, -200.0]`.
- **Option B (Incorrect):** `[2, 1, 3]` assumes alphabetical order (`Office Supplies` second), whereas `.unique()` preserves first-appearance order (`Technology` second).
- **Option C (Incorrect):** Row 0 is `Furniture`, not `Technology`.
- **Option D (Incorrect):** `[-30.0]` belongs to `pdata[2]` (`Office Supplies`).

</details>

---

### 44. Question

Using the same 6-row DataFrame `df` from Question 39, trace:

```python
vc = df["Category"].value_counts(normalize=True).round(2)
```

What exact output does `vc` produce (in exact index order)?

- [ ] **A.** `Technology: 0.50`, `Furniture: 0.33`, `Office Supplies: 0.17`
- [ ] **B.** `Furniture: 0.33`, `Technology: 0.50`, `Office Supplies: 0.17`
- [ ] **C.** `Technology: 3.00`, `Furniture: 2.00`, `Office Supplies: 1.00`
- [ ] **D.** `Technology: 50.0`, `Furniture: 33.3`, `Office Supplies: 16.7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `value_counts(normalize=True)` divides counts by `6` (`3/6=0.50`, `2/6=0.333...->0.33`, `1/6=0.166...->0.17`) and sorts descending by frequency (`Technology`, `Furniture`, `Office Supplies`).
- **Option B (Incorrect):** `value_counts()` sorts descending by frequency, so `Technology (0.50)` comes first.
- **Option C (Incorrect):** `normalize=True` yields fractions summing to `1.0`, not raw counts.
- **Option D (Incorrect):** `normalize=True` returns proportions (`0.50`), not percentages (`50.0`).

</details>

---

### 45. Question

Using the same 6-row DataFrame `df` from Question 39, trace:

```python
c = df[["Discount", "Profit"]].corr().round(3)
```

Which statements about `c` are correct?

- [ ] **A.** `c.shape` is `(2, 2)`.
- [ ] **B.** `c.loc["Discount", "Discount"]` and `c.loc["Profit", "Profit"]` are both `1.0`.
- [ ] **C.** `c.loc["Discount", "Profit"]` equals `c.loc["Profit", "Discount"]` (`-0.851`).
- [ ] **D.** `c` raises a `ValueError` because `Order ID` is a string column in `df`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Selecting 2 numeric columns yields a `2 × 2` correlation DataFrame.
- **Option B (Correct):** Diagonal self-correlations are `1.0`.
- **Option C (Correct):** Pearson correlation is symmetric; for `[0.0, 0.2, 0.5, 0.7, 0.1, 0.0]` vs `[50, 120, -30, -200, 80, 300]`, `r = -0.851`.
- **Option D (Incorrect):** `df[["Discount", "Profit"]]` excludes `Order ID` and `Category` before calling `.corr()`.

</details>

---

### 46. Question

Trace this funnel drop-off calculation:

```python
s = pd.Series([10000, 3500, 2000, 1200])
drop = s.shift(1) - s
```

What is the exact value of `drop.max()`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6500`

#### Explanations:

- **Step 1:** `s.shift(1)` produces `[NaN, 10000.0, 3500.0, 2000.0]`.
- **Step 2:** `s.shift(1) - s` produces `[NaN, 6500.0, 1500.0, 800.0]`.
- **Step 3:** `.max()` ignores `NaN` by default (`skipna=True`) and returns `6500.0` (`6500`), representing the largest absolute user drop-off between stage 0 and stage 1.

</details>

---

### 47. Question

Using the same 6-row DataFrame `df` from Question 39:

```python
df_sorted = df.sort_values("Profit", ascending=False)
a = df_sorted.iloc[0]["Profit"]
b = df_sorted.loc[0, "Profit"]
```

What are the exact values of `a` and `b`?

- [ ] **A.** `a = 300.0` and `b = 50.0`
- [ ] **B.** `a = 300.0` and `b = 300.0`
- [ ] **C.** `a = 50.0` and `b = 300.0`
- [ ] **D.** `a = -200.0` and `b = 50.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `sort_values("Profit", ascending=False)` puts index `5` (`Profit = 300.0`) at integer row position `0`, so `.iloc[0]` returns `300.0`. However, `.sort_values()` keeps original index labels (`[5, 1, 4, 0, 2, 3]`), so `.loc[0, "Profit"]` still fetches the row labeled `0`, whose `Profit` is `50.0`!
- **Option B (Incorrect):** `.loc[0]` looks up index label `0`, not positional row `0`.
- **Option C (Incorrect):** Swaps `.iloc` and `.loc`.
- **Option D (Incorrect):** `-200.0` is at the bottom (`iloc[-1]`), not the top.

</details>

---

### 48. Question

Trace the IQR outlier filter from `Pre-Notes.md` on this 9-element Series:

```python
s = pd.Series([10, 20, 22, 24, 25, 26, 28, 30, 100])
Q1 = s.quantile(0.25)
Q3 = s.quantile(0.75)
IQR = Q3 - Q1
outliers = s[(s < Q1 - 1.5 * IQR) | (s > Q3 + 1.5 * IQR)]
```

What exact list of values is returned by `outliers.tolist()`?

- [ ] **A.** `[10, 100]`
- [ ] **B.** `[100]`
- [ ] **C.** `[10, 20, 100]`
- [ ] **D.** `[]` (empty list)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** At 0-based index `2`, `Q1 = 22.0`; at index `6`, `Q3 = 28.0`. Thus `IQR = 28.0 - 22.0 = 6.0` and `1.5 × IQR = 9.0`. Lower bound = `22.0 - 9.0 = 13.0`; Upper bound = `28.0 + 9.0 = 37.0`. Both `10 < 13.0` and `100 > 37.0` are flagged → `[10, 100]`.
- **Option B (Incorrect):** Misses `10`, which falls below `lower_bound = 13.0`.
- **Option C (Incorrect):** `20 >= 13.0`, so `20` is inside `[13.0, 37.0]`.
- **Option D (Incorrect):** Both `10` and `100` violate the fences.

</details>

---

### 49. Question

Trace this Matplotlib subplot initialization:

```python
fig, axes = plt.subplots(3, 2, figsize=(10, 6), dpi=100)
```

Which statements accurately trace the resulting figure and `axes` array?

- [ ] **A.** `axes.shape` is `(3, 2)`, holding `6` individual `Axes` objects.
- [ ] **B.** The bottom-right subplot is accessed via `axes[2, 1]`.
- [ ] **C.** The rendered canvas size is `1000 × 600` pixels.
- [ ] **D.** `axes[3, 2]` accesses the bottom-right subplot.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `plt.subplots(3, 2)` returns a 2D NumPy object array of `Axes` with shape `(3, 2)` (`6` panels).
- **Option B (Correct):** 0-based indexing makes row `2` (3rd row), col `1` (2nd col) the bottom-right panel.
- **Option C (Correct):** `10 × 100 = 1000 px` wide by `6 × 100 = 600 px` tall.
- **Option D (Incorrect):** `axes[3, 2]` raises `IndexError` because valid indices are `0..2` and `0..1`.

</details>

---

### 50. Question

Using the 6-row DataFrame `df` from Question 39 (`Order ID` values: `O1, O1, O2, O3, O3, O4`; `Profit` values: `50.0, 120.0, -30.0, -200.0, 80.0, 300.0`), trace:

```python
order_profit_mean = df.groupby("Order ID")["Profit"].sum().mean()
```

What exact numerical value does `order_profit_mean` evaluate to? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `80`

#### Explanations:

- **Step 1:** Group by `"Order ID"` and sum `"Profit"`:
  - `O1`: `50.0 + 120.0 = 170.0`
  - `O2`: `-30.0`
  - `O3`: `-200.0 + 80.0 = -120.0`
  - `O4`: `300.0`
- **Step 2:** Take the mean across the `4` unique orders: `(170.0 - 30.0 - 120.0 + 300.0) / 4 = 320.0 / 4 = 80.0` (`80`), compared to the per-row mean of `320.0 / 6 = 53.33`.

</details>
