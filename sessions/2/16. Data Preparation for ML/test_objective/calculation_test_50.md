### 1. Question

In `data_preparation.ipynb`, the `24` rows of `X_train` contain `19` observed `income` values totaling `1,119,000.0` and `5` `NaN` values.

If you replaced `strategy="median"` with `SimpleImputer(strategy="mean")` on `X_train[["income"]]`, what value would it compute to fill the `5` missing entries (rounded to 2 decimal places)?

- [ ] **A.** `46,625.00`
- [ ] **B.** `58,894.74`
- [ ] **C.** `61,636.36`
- [ ] **D.** `67,000.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `46,625.00` comes from dividing `1,119,000` by all `24` rows (treating `NaN` as `0`), whereas `SimpleImputer` divides only by non-null rows (`19`).
- **Option B (Correct):** `1,119,000.0 / 19 = 58,894.7368... ≈ 58,894.74`.
- **Option C (Incorrect):** `61,636.36` is the full 30-row dataset mean (`1,356,000 / 22`), which leaks `X_test` rows.
- **Option D (Incorrect):** `67,000.00` is the `X_train` median, not the mean.

</details>

---

### 2. Question

From `data_preparation.ipynb`, the `19` non-null `income` values in `X_train` sorted ascending are:

```rust
[15000, 18000, 20000, 21000, 29000, 36000, 43000, 45000, 48000, 67000,
 72000, 74000, 76000, 86000, 89000, 91000, 93000, 97000, 99000]
```

What exact fill value does `SimpleImputer(strategy="median").fit(X_train[["income"]])` store in `statistics_`?

- [ ] **A.** `67,000.0`
- [ ] **B.** `69,500.0`
- [ ] **C.** `72,000.0`
- [ ] **D.** `58,894.7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `19` sorted observations, the median is at 1-based position `(19 + 1) / 2 = 10` (0-based index `9`), which is `67,000.0`.
- **Option B (Incorrect):** `69,500.0` is the median of the full 30-row dataset (`22` non-nulls), not `X_train`.
- **Option C (Incorrect):** `72,000.0` is the 11th observation (index `10`).
- **Option D (Incorrect):** `58,894.7` is the `X_train` mean, not the median.

</details>

---

### 3. Question

In the Notes' `csv_data` sample, the `8` non-null `Income` values are `[35000, 52000, 90000, 61000, 58000, 47000, 68000, 42000]` (with `2` missing values).

What value does `SimpleImputer(strategy="mean")` learn from these `8` observed incomes?

- [ ] **A.** `55,000.0`
- [ ] **B.** `56,625.0`
- [ ] **C.** `45,300.0`
- [ ] **D.** `58,000.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `55,000.0` is the median `(52,000 + 58,000) / 2`.
- **Option B (Correct):** Sum = `35,000 + 52,000 + 90,000 + 61,000 + 58,000 + 47,000 + 68,000 + 42,000 = 453,000`. Dividing by `8` gives `453,000 / 8 = 56,625.0`.
- **Option C (Incorrect):** `45,300.0` divides `453,000` by `10` rows instead of the `8` non-null values.
- **Option D (Incorrect):** `58,000.0` is the 5th sorted value, not the mean.

</details>

---

### 4. Question

In the same `csv_data` table from the Notes, the `9` observed `Age` values are `[24, 31, 28, 45, 36, 29, 41, 33, 27]` (with `1` missing value).

Which values accurately represent the median and mean of `Age` (rounded to 2 decimal places)? Select every correct statement.

- [ ] **A.** The sorted median (`SimpleImputer(strategy="median")`) is `31.0`.
- [ ] **B.** The arithmetic mean (`SimpleImputer(strategy="mean")`) is `32.67`.
- [ ] **C.** The arithmetic mean is `29.40` (dividing by all 10 rows).
- [ ] **D.** The median exceeds the mean by `1.67`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Sorted values are `[24, 27, 28, 29, 31, 33, 36, 41, 45]`; the 5th value of 9 is `31.0`.
- **Option B (Correct):** Sum = `24 + 27 + 28 + 29 + 31 + 33 + 36 + 41 + 45 = 294`. Dividing by `9` gives `294 / 9 = 32.666... ≈ 32.67`.
- **Option C (Incorrect):** `SimpleImputer(strategy="mean")` ignores `NaN`, dividing by `9`, not `10`.
- **Option D (Incorrect):** The mean (`32.67`) exceeds the median (`31.0`) by `1.67`, not the reverse.

</details>

---

### 5. Question

Suppose `x = np.array([[12.0], [np.nan], [18.0], [np.nan]])` is transformed using `SimpleImputer(strategy="constant", fill_value=-999)`.

What is the exact sum of all `4` elements in the transformed output array? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `-1968`

#### Explanations:
Replacing both `np.nan` entries with `-999` produces `[12.0, -999.0, 18.0, -999.0]`.
Sum = `12 + (-999) + 18 + (-999) = 30 - 1998 = -1968`.

</details>

---

### 6. Question

In the Notes' `csv_data` snippet (`10` rows × `5` columns: `Age`, `Income`, `City`, `Plan_Type`, `Purchased`), `Age` has `1` missing cell, `Income` has `2`, `City` has `1`, `Plan_Type` has `1`, and `Purchased` has `0`.

Wait — check the exact Notes CSV carefully:
- Row 3: `28,,Mumbai,Basic,0` (`Income` missing = 1)
- Row 5: `,61000,,Basic,0` (`Age` missing = 1, `City` missing = 1)
- Row 6: `36,58000,Delhi,,1` (`Plan_Type` missing = 1)
- Row 8: `41,,Pune,Basic,1` (`Income` missing = 1)

Wait: there are `5` missing cells (`1 + 2 + 1 + 1 + 0 = 5`) out of `50` cells (`10 × 5`), wait — or `4` out of `40` feature cells (`10 × 4`)! Look carefully: let's state the exact counts in the stem: `10` rows and `5` columns (`50` total cells), with `5` total `NaN` cells (`1` in `Age`, `2` in `Income`, `1` in `City`, `1` in `Plan_Type`, `0` in `Purchased`).

What percentage of ALL cells (`50` cells) in the Notes `csv_data` DataFrame are missing (`NaN`), and what percentage of rows in `Income` are missing?

- [ ] **A.** `10.0%` of all cells; `20.0%` of `Income` rows.
- [ ] **B.** `8.89%` of all cells; `10.0%` of `Income` rows.
- [ ] **C.** `12.5%` of all cells; `25.0%` of `Income` rows.
- [ ] **D.** `5.0%` of all cells; `20.0%` of `Income` rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `5` missing cells out of `50` total cells = `5 / 50 × 100% = 10.0%`. In `Income`, `2` out of `10` rows are missing = `2 / 10 × 100% = 20.0%`.
- **Option B (Incorrect):** `8.89%` corresponds to `4 / 45`, which miscounts both missing cells and total cells.
- **Option C (Incorrect):** `12.5%` equals `5 / 40` (feature cells only), not `5 / 50` across all 5 columns of the DataFrame.
- **Option D (Incorrect):** `5.0%` confuses the raw count `5` with the percentage `5 / 50 = 10.0%`.

</details>

---

### 7. Question

In `data_preparation.ipynb`, `X_test` contains `6` rows, of which `3` have `NaN` for `income` (`customer_id` 2002, 2014, 2024), while `X_train` contains `24` rows with `5` `NaN` entries for `income`.

What is the missing-value percentage for `income` in `X_train` versus `X_test` (rounded to 2 decimal places)?

- [ ] **A.** `20.83%` in `X_train` and `50.00%` in `X_test`
- [ ] **B.** `26.32%` in `X_train` and `50.00%` in `X_test`
- [ ] **C.** `16.67%` in `X_train` and `10.00%` in `X_test`
- [ ] **D.** `20.83%` in `X_train` and `26.67%` in `X_test`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `X_train`: `5 / 24 × 100% = 20.833...% ≈ 20.83%`. In `X_test`: `3 / 6 × 100% = 50.00%`.
- **Option B (Incorrect):** `26.32%` divides `5` by `19` non-null rows instead of `24` total rows in `X_train`.
- **Option C (Incorrect):** `16.67%` (`5 / 30`) and `10.00%` (`3 / 30`) divide by the full dataset size `30` instead of each split's row count.
- **Option D (Incorrect):** `26.67%` (`8 / 30`) is the missing rate of `income` across the entire unsplit dataset, not `X_test`.

</details>

---

### 8. Question

Consider the sorted numeric observations `[18, 20, 22, 24, 26, 28, 30, 62, 75]`, where pandas linear quartiles give `Q1 = 22.0` and `Q3 = 30.0`.

Using the standard `1.5 × IQR` rule, what is the upper outlier fence and how many values exceed it?

- [ ] **A.** Upper fence = `42.0`; `2` outliers (`62`, `75`)
- [ ] **B.** Upper fence = `38.0`; `2` outliers (`62`, `75`)
- [ ] **C.** Upper fence = `46.0`; `2` outliers (`62`, `75`)
- [ ] **D.** Upper fence = `63.0`; `1` outlier (`75`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `IQR = Q3 - Q1 = 30.0 - 22.0 = 8.0`. Upper fence = `Q3 + 1.5 × IQR = 30.0 + 1.5 × 8.0 = 30.0 + 12.0 = 42.0`. Both `62` and `75` exceed `42.0` (`2` outliers).
- **Option B (Incorrect):** `38.0` adds `1.0 × IQR` (`30 + 8`) instead of `1.5 × IQR`.
- **Option C (Incorrect):** `46.0` adds `2.0 × IQR` (`30 + 16`).
- **Option D (Incorrect):** `63.0` incorrectly uses `Q3 + 1.5 × Q1` (`30 + 33`).

</details>

---

### 9. Question

Consider the sorted values `[5, 10, 12, 14, 15, 16, 18, 20, 22, 50]`, where pandas `quantile(0.25) = 12.5` and `quantile(0.75) = 19.5`.

Which statements accurately apply the IQR outlier detection rule to this array? Select every correct statement.

- [ ] **A.** `IQR = 7.0`.
- [ ] **B.** The lower fence (`Q1 - 1.5 × IQR`) is `2.0`, so `5` is NOT a low outlier.
- [ ] **C.** The upper fence (`Q3 + 1.5 × IQR`) is `30.0`, flagging `50` as the single high outlier.
- [ ] **D.** Both `5` and `50` are flagged as outliers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `IQR = 19.5 - 12.5 = 7.0`.
- **Option B (Correct):** `12.5 - 1.5 × 7.0 = 12.5 - 10.5 = 2.0`. Since `5 ≥ 2.0`, `5` is inside the lower fence.
- **Option C (Correct):** `19.5 + 1.5 × 7.0 = 19.5 + 10.5 = 30.0`. Since `50 > 30.0`, `50` is flagged as 1 outlier.
- **Option D (Incorrect):** Only `50` lies outside `[2.0, 30.0]`.

</details>

---

### 10. Question

Using `StandardScaler()` on `values = np.array([[10], [20], [30], [40], [50]])` (where `μ = 30` and population `σ = √200 ≈ 14.1421`):

What scaled value does `StandardScaler` compute for `x = 20` (rounded to 3 decimal places)?

- [ ] **A.** `-0.632`
- [ ] **B.** `-0.707`
- [ ] **C.** `-1.000`
- [ ] **D.** `-1.414`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `-0.632` uses sample standard deviation `ddof=1` (`√250 ≈ 15.8114`) instead of population `ddof=0`.
- **Option B (Correct):** `z = (20 - 30) / √200 = -10 / 14.142135... ≈ -0.707`.
- **Option C (Incorrect):** `-1.000` assumes `σ = 10`.
- **Option D (Incorrect):** `-1.414` is the scaled value for `x = 10`, not `x = 20`.

</details>

---

### 11. Question

A fitted `StandardScaler()` has learned `mean_ = [60.0]` and `scale_ = [15.0]` from training data.

What is the scaled output for `x = 45.0`, and what original value `x` corresponds to a scaled output of `z = +2.2`?

- [ ] **A.** Scaled `45.0` is `-1.0`; `z = +2.2` corresponds to `x = 93.0`.
- [ ] **B.** Scaled `45.0` is `-0.75`; `z = +2.2` corresponds to `x = 75.0`.
- [ ] **C.** Scaled `45.0` is `+1.0`; `z = +2.2` corresponds to `x = 27.0`.
- [ ] **D.** Scaled `45.0` is `-1.0`; `z = +2.2` corresponds to `x = 132.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(45.0 - 60.0) / 15.0 = -15.0 / 15.0 = -1.0`. Inverting `z = (x - μ) / σ` gives `x = μ + z × σ = 60.0 + 2.2 × 15.0 = 60.0 + 33.0 = 93.0`.
- **Option B (Incorrect):** `-0.75` and `75.0` use incorrect arithmetic (`15` instead of `33`).
- **Option C (Incorrect):** Reverses the sign of both deviations.
- **Option D (Incorrect):** `132.0` uses `60 × 2.2` without adding `15`.

</details>

---

### 12. Question

A `MinMaxScaler()` is fitted on training values `[12, 18, 24, 36]`.

What transformed value does `MinMaxScaler.transform([[27]])` return?

- [ ] **A.** `0.417`
- [ ] **B.** `0.625`
- [ ] **C.** `0.750`
- [ ] **D.** `0.500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.417` (`15 / 36`) omits subtracting `min = 12` from the denominator.
- **Option B (Correct):** `min = 12`, `max = 36`, `range = 24`. `(27 - 12) / (36 - 12) = 15 / 24 = 5 / 8 = 0.625`.
- **Option C (Incorrect):** `0.750` corresponds to `x = 30`, not `27`.
- **Option D (Incorrect):** `0.500` corresponds to `x = 24`.

</details>

---

### 13. Question

`MinMaxScaler()` is fitted on training data whose minimum is `10.0` and maximum is `50.0`. Now you call `.transform()` on test values `[[70.0], [0.0]]` (with default `clip=False`).

Which transformed outputs are produced for `70.0` and `0.0`?

- [ ] **A.** `70.0 -> 1.50` and `0.0 -> -0.25`
- [ ] **B.** `70.0 -> 1.00` and `0.0 -> 0.00`
- [ ] **C.** `70.0 -> 1.40` and `0.0 -> 0.00`
- [ ] **D.** `70.0 -> 1.25` and `0.0 -> -0.50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Training range is `50.0 - 10.0 = 40.0`. For `70.0`: `(70 - 10) / 40 = 60 / 40 = 1.50`. For `0.0`: `(0 - 10) / 40 = -10 / 40 = -0.25`.
- **Option B (Incorrect):** Values are clipped to `[0, 1]` only if `clip=True` is set.
- **Option C (Incorrect):** `1.40` divides `70` by `50` without subtracting `min = 10`.
- **Option D (Incorrect):** Swaps/miscomputes both numerator divisions by `40`.

</details>

---

### 14. Question

A dataset contains `4` categorical features with `3`, `5`, `2`, and `6` unique categories respectively (and no `NaN`s).

How many output columns are produced by `OneHotEncoder(drop=None)` compared to `OneHotEncoder(drop="first")`?

- [ ] **A.** `16` columns with `drop=None` vs `12` columns with `drop="first"`
- [ ] **B.** `16` columns with `drop=None` vs `15` columns with `drop="first"`
- [ ] **C.** `4` columns with `drop=None` vs `3` columns with `drop="first"`
- [ ] **D.** `180` columns with `drop=None` vs `120` columns with `drop="first"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `drop=None` emits `3 + 5 + 2 + 6 = 16` columns. `drop="first"` drops one category per feature: `(3 - 1) + (5 - 1) + (2 - 1) + (6 - 1) = 2 + 4 + 1 + 5 = 12` columns.
- **Option B (Incorrect):** `drop="first"` drops one category per categorical column (`4` columns dropped), not `1` column total.
- **Option C (Incorrect):** `OneHotEncoder` expands each feature into binary columns rather than keeping `4` columns.
- **Option D (Incorrect):** Column counts add (`3 + 5 + 2 + 6`), never multiply (`3 × 5 × 2 × 6`).

</details>

---

### 15. Question

You run `OneHotEncoder(sparse_output=False)` (default `dtype=np.float64`, where each `float64` occupies `8` bytes) on `1,000` rows of categorical features expanding into `25` total one-hot columns.

How many bytes of memory does the dense transformed NumPy array data buffer occupy? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `200000`

#### Explanations:
- Matrix dimensions = `1,000 × 25 = 25,000` elements.
- Each `float64` element occupies `8` bytes.
- Total bytes = `25,000 × 8 = 200,000` bytes.

</details>

---

### 16. Question

A `500`-row dataset has `4` categorical features (no missing values) that expand via `OneHotEncoder(drop=None)` into `20` total indicator columns.

What is the exact non-zero density (`non-zero entries / total entries`) of the resulting `500 × 20` matrix?

- [ ] **A.** `0.05` (`5%`)
- [ ] **B.** `0.20` (`20%`)
- [ ] **C.** `0.25` (`25%`)
- [ ] **D.** `0.80` (`80%`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.05` (`1 / 20`) would apply if there were only `1` categorical feature of 20 categories (`1` one per row).
- **Option B (Correct):** Each row activates exactly `4` ones (one per categorical feature) across `20` columns: `4 / 20 = 0.20` (or `500 × 4 = 2,000` non-zeros out of `10,000` total entries = `0.20`).
- **Option C (Incorrect):** `0.25` corresponds to `5 / 20`.
- **Option D (Incorrect):** `0.80` (`80%`) is the sparsity (fraction of zeros), not the non-zero density.

</details>

---

### 17. Question

Consider `LabelEncoder().fit_transform(["Standard", "Basic", "Premium", "Standard", "Basic"])`.

What exact list of integers does `LabelEncoder` output?

- [ ] **A.** `[0, 1, 2, 0, 1]`
- [ ] **B.** `[2, 0, 1, 2, 0]`
- [ ] **C.** `[1, 0, 2, 1, 0]`
- [ ] **D.** `[2, 1, 0, 2, 1]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[0, 1, 2, 0, 1]` assigns integers by order of first appearance instead of alphabetical order.
- **Option B (Correct):** `LabelEncoder` sorts unique classes alphabetically: `'Basic' -> 0`, `'Premium' -> 1`, `'Standard' -> 2`. Thus `["Standard", "Basic", "Premium", "Standard", "Basic"]` maps to `[2, 0, 1, 2, 0]`.
- **Option C (Incorrect):** `[1, 0, 2, 1, 0]` swaps `'Premium'` and `'Standard'`.
- **Option D (Incorrect):** `[2, 1, 0, 2, 1]` assigns `'Premium'=0, 'Basic'=1, 'Standard'=2`, which violates alphabetical sorting.

</details>

---

### 18. Question

A `120`-row dataset has `80` negative (`0`) rows and `40` positive (`1`) rows. You execute `train_test_split(X, y, test_size=0.25, stratify=y, random_state=7)`.

Which exact counts appear in the resulting splits? Select every correct statement.

- [ ] **A.** `X_train` has `90` rows and `X_test` has `30` rows.
- [ ] **B.** `y_train` contains `60` class-0 rows and `30` class-1 rows.
- [ ] **C.** `y_test` contains `20` class-0 rows and `10` class-1 rows.
- [ ] **D.** `y_test` contains `15` class-0 rows and `15` class-1 rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.75 × 120 = 90` train rows; `0.25 × 120 = 30` test rows.
- **Option B (Correct):** Stratified `75%` split keeps `0.75 × 80 = 60` zeros and `0.75 × 40 = 30` ones in `y_train`.
- **Option C (Correct):** Stratified `25%` split keeps `0.25 × 80 = 20` zeros and `0.25 × 40 = 10` ones in `y_test`.
- **Option D (Incorrect):** `stratify=y` preserves the original 2:1 ratio (`20:10`), rather than forcing a 1:1 split (`15:15`).

</details>

---

### 19. Question

An imbalanced dataset has `250` rows: `225` class `0` and `25` class `1`. You split with `test_size=0.20, stratify=y`, and then apply `SMOTE(sampling_strategy="auto")` exclusively to `(X_train, y_train)`.

What is the total row count of `X_train_resampled` after `SMOTE`?

- [ ] **A.** `200`
- [ ] **B.** `360`
- [ ] **C.** `450`
- [ ] **D.** `180`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `200` (`0.80 × 250`) is the size of `X_train` BEFORE `SMOTE`.
- **Option B (Correct):** `X_train` receives `0.80 × 225 = 180` majority rows and `0.80 × 25 = 20` minority rows. `SMOTE` raises minority rows from `20` to `180`, yielding `180 + 180 = 360` total training rows.
- **Option C (Incorrect):** `450` (`225 × 2`) results from erroneously running `SMOTE` on the full `250`-row dataset before splitting.
- **Option D (Incorrect):** `180` is the count of a single class after `SMOTE`, not both classes combined.

</details>

---

### 20. Question

Using the Pre-Read's date feature-engineering formula `(today - join_date).dt.days`, a customer has `join_date = "2024-01-01"` and `today = "2024-04-01"`. (Remember `2024` is a leap year!)

What exact integer value is computed for `tenure_days`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `91`

#### Explanations:
- January 2024 has `31` days (from Jan 1 to Feb 1 is `31` days).
- February 2024 is a leap-year February with `29` days.
- March 2024 has `31` days (reaching Apr 1).
- Total `tenure_days = 31 + 29 + 31 = 91` days.

</details>

---

### 21. Question

Recall the Pre-Read Section F leakage experiment:

```python
data = pd.DataFrame({"value": [10, 20, 30, 40, 50, 60, 70, 80]})
train, test = train_test_split(data, test_size=0.25, random_state=42)
# train = [10, 80, 30, 50, 40, 70]; test = [20, 60]
```

Comparing `scaler_wrong` (fit on all 8 rows: `μ = 45.0, σ = 22.913`) against `scaler_right` (fit only on `train`: `μ = 46.667, σ = 23.570`), what z-score does each scaler assign to the test value `60` (rounded to 3 decimal places)?

- [ ] **A.** `scaler_wrong` outputs `0.655`; `scaler_right` outputs `0.566`.
- [ ] **B.** `scaler_wrong` outputs `0.566`; `scaler_right` outputs `0.655`.
- [ ] **C.** Both scalers output `0.655`.
- [ ] **D.** `scaler_wrong` outputs `0.615`; `scaler_right` outputs `0.529`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Using `scaler_wrong`: `(60 - 45.0) / 22.9129 = 15.0 / 22.9129 ≈ 0.655`. Using `scaler_right`: `(60 - 46.6667) / 23.5702 = 13.3333 / 23.5702 ≈ 0.566`.
- **Option B (Incorrect):** Swaps the two scalers' outputs.
- **Option C (Incorrect):** Because `test` (`[20, 60]`) lowers the full mean and std, the two scalers produce distinct z-scores.
- **Option D (Incorrect):** Uses `ddof=1` sample stds instead of scikit-learn's `ddof=0` population stds.

</details>

---

### 22. Question

Compare a leakage-free pipeline (`SimpleImputer(strategy="mean")` -> `StandardScaler()`) fitted ONLY on `X_train = [[10.0], [20.0], [30.0], [np.nan]]` vs a leaked pipeline fitted on `X_full = [[10.0], [20.0], [30.0], [np.nan], [90.0]]`, when transforming the test point `[[90.0]]`.

Which statements accurately quantify the effect of leaking `[[90.0]]` into `fit()`? Select every correct statement.

- [ ] **A.** On `X_train`, `imputer` fills `20.0`, `scaler.mean_` is `20.0`, and `scaler.scale_` is `√50 ≈ 7.071`.
- [ ] **B.** The leakage-free pipeline transforms `[[90.0]]` to `(90 - 20) / 7.0711 ≈ 9.899`.
- [ ] **C.** On `X_full`, `imputer` fills `37.5`, `scaler.mean_` is `37.5`, and `scaler.scale_` jumps to `27.839`, shrinking the transformed value of `[[90.0]]` down to `1.886`.
- [ ] **D.** Leaking `[[90.0]]` increases the transformed z-score of `[[90.0]]` from `1.886` to `9.899`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Mean of `[10, 20, 30]` is `20.0`; imputed array `[10, 20, 30, 20]` has mean `20.0` and population variance `(100 + 0 + 100 + 0) / 4 = 50`, so `σ = √50 ≈ 7.0711`.
- **Option B (Correct):** `(90 - 20) / √50 = 70 / 7.07107 ≈ 9.899`.
- **Option C (Correct):** Mean of `[10, 20, 30, 90]` is `150 / 4 = 37.5`. Imputed array `[10, 20, 30, 37.5, 90]` has mean `37.5`, variance `(27.5² + 17.5² + 7.5² + 0² + 52.5²) / 5 = 3875 / 5 = 775`, `σ = √775 ≈ 27.8388`, and `(90 - 37.5) / 27.8388 ≈ 1.886`.
- **Option D (Incorrect):** Leaking the extreme test point `90.0` inflates `σ` nearly 4× and *shrinks* its z-score (`9.899 -> 1.886`), masking how extreme `90.0` actually is relative to training data!

</details>

---

### 23. Question

Consider a training feature `[10.0, 20.0, 30.0, 100.0, np.nan]` passed sequentially into `SimpleImputer` (either `"median"` or `"mean"`) followed by `MinMaxScaler()`.

What scaled value does the `np.nan` row receive under `"median"` imputation versus `"mean"` imputation (rounded to 3 decimal places)?

- [ ] **A.** `0.167` under `"median"` vs `0.333` under `"mean"`
- [ ] **B.** `0.250` under `"median"` vs `0.400` under `"mean"`
- [ ] **C.** `0.333` under `"median"` vs `0.167` under `"mean"`
- [ ] **D.** `0.150` under `"median"` vs `0.300` under `"mean"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Observed values are `[10, 20, 30, 100]`, so `min = 10`, `max = 100`, `range = 90`. Median = `(20 + 30) / 2 = 25.0`, scaling to `(25 - 10) / 90 = 15 / 90 = 1/6 ≈ 0.167`. Mean = `(10 + 20 + 30 + 100) / 4 = 40.0`, scaling to `(40 - 10) / 90 = 30 / 90 = 1/3 ≈ 0.333`.
- **Option B (Incorrect):** `0.250` and `0.400` divide by `max = 100` without subtracting `min = 10`.
- **Option C (Incorrect):** Swaps median and mean results.
- **Option D (Incorrect):** Divides by `100` instead of `90` after subtracting `10`.

</details>

---

### 24. Question

Consider a feature containing 4 typical values and 1 extreme outlier: `X = np.array([[20.0], [30.0], [40.0], [50.0], [960.0]])`.

After fitting `MinMaxScaler()` on `X`, how wide is the interval spanned by the 4 typical points `[20, 30, 40, 50]` (`scaled(50) - scaled(20)`), rounded to 4 decimal places?

- [ ] **A.** `0.0319`
- [ ] **B.** `0.0313`
- [ ] **C.** `0.0811`
- [ ] **D.** `1.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `min = 20.0`, `max = 960.0`, so `max - min = 940.0`. `scaled(50) - scaled(20) = (50 - 20) / 940 = 30 / 940 ≈ 0.0319` (all 4 points are squashed into `[0.0000, 0.0319]`).
- **Option B (Incorrect):** `0.0313` (`30 / 960`) forgets to subtract `min = 20` in the denominator.
- **Option C (Incorrect):** `0.0811` is the span under `StandardScaler` (`30 / 370.0`), not `MinMaxScaler`.
- **Option D (Incorrect):** `1.0000` is the full span including the outlier `960.0`.

</details>

---

### 25. Question

Suppose a dataset has `age` ranging from `20` to `60` and `income` ranging from `20,000` to `100,000`. Consider three customers:
- Customer A: `(age=20, income=20,000)`
- Customer B: `(age=60, income=20,000)`
- Customer C: `(age=20, income=60,000)`

Compare the Euclidean distance `d(A, B)` vs `d(A, C)` BEFORE scaling and AFTER `MinMaxScaler()` (fitted on `[20..60]` and `[20,000..100,000]`):

- [ ] **A.** Before scaling: `d(A, B) = 40` and `d(A, C) = 40,000` (`income` dominates 1,000×); After `MinMaxScaler`: `d(A, B) = 1.0` and `d(A, C) = 0.5`.
- [ ] **B.** Before scaling: `d(A, B) = 40` and `d(A, C) = 40,000`; After `MinMaxScaler`: `d(A, B) = 0.5` and `d(A, C) = 1.0`.
- [ ] **C.** Before scaling: `d(A, B) = 1.0` and `d(A, C) = 0.5`; After `MinMaxScaler`: `d(A, B) = 40` and `d(A, C) = 40,000`.
- [ ] **D.** Both before and after `MinMaxScaler`, `d(A, B) = d(A, C)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Raw distances: `d(A, B) = |60 - 20| = 40`, while `d(A, C) = |60,000 - 20,000| = 40,000` (1,000× larger purely due to units). Under `MinMaxScaler`: `A -> (0.0, 0.0)`, `B -> (1.0, 0.0)`, `C -> (0.0, 0.5)`, so `d(A, B) = 1.0` and `d(A, C) = 0.5`—properly reflecting that B differs across 100% of the age range while C differs across only 50% of the income range.
- **Option B (Incorrect):** Swaps the scaled distances `1.0` and `0.5`.
- **Option C (Incorrect):** Swaps raw and scaled states.
- **Option D (Incorrect):** Raw and scaled distances differ drastically in both magnitude and ratio.

</details>

---
### 26. Question

In `raw_customers.csv`, using the `80/20` stratified split from `data_preparation.ipynb`, `X_train["age"]` has `min = 22.0`, `max = 58.0`, `mean = 37.917`, and population `std = 10.492`. Meanwhile, `X_test` contains a customer (`customer_id=2008`) with `age = 60.0`.

If both `StandardScaler()` and `MinMaxScaler()` are fitted ONLY on `X_train[["age"]]`, what values do they output for `age = 60.0` (rounded to 3 decimal places)?

- [ ] **A.** `StandardScaler`: `2.105`; `MinMaxScaler`: `1.056`
- [ ] **B.** `StandardScaler`: `2.105`; `MinMaxScaler`: `1.000`
- [ ] **C.** `StandardScaler`: `1.936`; `MinMaxScaler`: `1.053`
- [ ] **D.** `StandardScaler`: `1.056`; `MinMaxScaler`: `2.105`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `StandardScaler`: `(60.0 - 37.9167) / 10.4917 ≈ 2.105`. `MinMaxScaler`: `(60.0 - 22.0) / (58.0 - 22.0) = 38.0 / 36.0 = 1.0555... ≈ 1.056` (exceeding `1.0` because `60 > max(X_train) = 58`).
- **Option B (Incorrect):** `MinMaxScaler` only caps at `1.000` if `clip=True` or if leaked `60` was included in `fit()`.
- **Option C (Incorrect):** `1.936` and `1.053` come from fitting on the full dataset (`mean=38.367`, `max=60` -> wait `1.000`, or `min=22, max=60`), not `X_train`.
- **Option D (Incorrect):** Swaps the two scalers' outputs.

</details>

---

### 27. Question

In `data_preparation.ipynb`, `X_train["income"]` (after `SimpleImputer(strategy="median")` fills `NaN` with `67,000.0`) has `min = 15,000.0` and `max = 99,000.0`. Suppose you append `MinMaxScaler()` after the median imputer inside `numeric_pipeline` and fit on `X_train`.

Which outputs are produced when transforming `X_test` rows where `income` is `NaN` vs `110,000.0` (rounded to 3 decimal places)? Select every correct statement.

- [ ] **A.** An `X_test` row with `income = NaN` is first imputed to `67,000.0`, then scaled to `(67,000 - 15,000) / 84,000 = 0.619`.
- [ ] **B.** An `X_test` row with `income = 110,000.0` is scaled to `(110,000 - 15,000) / 84,000 = 1.131`.
- [ ] **C.** An `X_test` row with `income = 32,000.0` is scaled to `(32,000 - 15,000) / 84,000 = 0.202`.
- [ ] **D.** `X_test`'s `income = 110,000.0` updates `MinMaxScaler.data_max_` to `110,000.0` during `.transform(X_test)` so the output equals `1.000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `67,000 - 15,000 = 52,000`; `52,000 / (99,000 - 15,000) = 52,000 / 84,000 ≈ 0.619`.
- **Option B (Correct):** `(110,000 - 15,000) / 84,000 = 95,000 / 84,000 ≈ 1.131`.
- **Option C (Correct):** `(32,000 - 15,000) / 84,000 = 17,000 / 84,000 ≈ 0.202`.
- **Option D (Incorrect):** `.transform(X_test)` never updates `data_max_`, which remains `99,000.0` from `X_train`.

</details>

---

### 28. Question

A `ColumnTransformer` processes `400` rows with `2` dense numeric columns (non-zero in every row) and `3` categorical columns having `5`, `10`, and `15` categories respectively via `OneHotEncoder(sparse_output=True, drop=None)` (no `NaN`s).

What is the exact non-zero density of the combined `400 × 32` output matrix, and does `ColumnTransformer` (default `sparse_threshold=0.3`) return a sparse matrix or dense NumPy array?

- [ ] **A.** Density = `0.15625` (`5 / 32`); since `0.15625 ≤ 0.3`, `ColumnTransformer` returns a SciPy sparse matrix.
- [ ] **B.** Density = `0.31250` (`10 / 32`); since `0.31250 > 0.3`, `ColumnTransformer` returns a dense NumPy array.
- [ ] **C.** Density = `0.09375` (`3 / 32`); `ColumnTransformer` returns a dense NumPy array.
- [ ] **D.** Density = `0.84375` (`27 / 32`); `ColumnTransformer` returns a SciPy sparse matrix.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total columns = `2 + 5 + 10 + 15 = 32`. Each row has `2` non-zero numeric values + `3` active (`1.0`) categorical indicators = `5` non-zero entries. Density = `5 / 32 = 0.15625` (`2,000 / 12,800`). Because `0.15625 ≤ 0.3` (`sparse_threshold`), `ColumnTransformer` preserves a sparse CSR matrix.
- **Option B (Incorrect):** There are `5` non-zeros per row, not `10`.
- **Option C (Incorrect):** `3 / 32` omits the `2` non-zero numeric columns.
- **Option D (Incorrect):** `0.84375` (`27 / 32`) is the fraction of zeros, not the non-zero density.

</details>

---

### 29. Question

After a stratified `train_test_split`, `X_train` has `400` majority-class (`0`) rows and `50` minority-class (`1`) rows. You apply `SMOTE(sampling_strategy=0.5, random_state=42)` to `(X_train, y_train)` (meaning the minority count is raised to `50%` of the majority count).

How many TOTAL rows are in `X_train_resampled` after `SMOTE`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `600`

#### Explanations:
- With `sampling_strategy=0.5`, the target minority count equals `0.5 × 400 = 200` rows (generating `200 - 50 = 150` synthetic rows).
- Majority count remains `400`.
- Total resampled training rows = `400 + 200 = 600`.

</details>

---

### 30. Question

Consider a feature matrix `X_train` with `2` numeric columns (both containing missing values in `X_train`) and `3` categorical columns having `3`, `4`, and `5` unique categories (no `NaN`s). Compare two `ColumnTransformer` configurations:
- **Config A:** Numeric `SimpleImputer(strategy="median", add_indicator=False)` + Categorical `OneHotEncoder(drop=None)`
- **Config B:** Numeric `SimpleImputer(strategy="median", add_indicator=True)` + Categorical `OneHotEncoder(drop="first")`

How do the output column counts of Config A and Config B compare?

- [ ] **A.** Config A produces `14` columns; Config B produces `13` columns (`1` fewer).
- [ ] **B.** Config A produces `14` columns; Config B produces `11` columns (`3` fewer).
- [ ] **C.** Config A produces `12` columns; Config B produces `13` columns (`1` more).
- [ ] **D.** Both Config A and Config B produce `14` columns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Config A: `2` numeric + `(3 + 4 + 5) = 12` one-hot = `14` columns. Config B: `2` numeric + `2` missingness indicators (since both numeric columns had `NaN` in `X_train`) + `(2 + 3 + 4) = 9` one-hot (`drop="first"`) = `4 + 9 = 13` columns.
- **Option B (Incorrect):** `11` omits the `2` missingness indicator columns added by `add_indicator=True`.
- **Option C (Incorrect):** Config A has `2 + 12 = 14`, not `12`.
- **Option D (Incorrect):** Adding 2 indicators (`+2`) and dropping 3 reference categories (`-3`) yields a net `-1` (`14 -> 13`).

</details>

---

### 31. Question

Combine the Pre-Read's Section A data (`[25.0, np.nan, 30.0, 35.0, np.nan]`) sequentially into `Pipeline([("imputer", SimpleImputer(strategy="mean")), ("scaler", StandardScaler())])`.

What transformed array does `fit_transform()` produce (rounded to 3 decimal places)?

- [ ] **A.** `[-1.581, 0.0, 0.0, 1.581, 0.0]`
- [ ] **B.** `[-1.414, 0.0, 0.0, 1.414, 0.0]`
- [ ] **C.** `[-1.225, 0.0, 0.0, 1.225, 0.0]`
- [ ] **D.** `[0.0, 0.5, 0.5, 1.0, 0.5]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `SimpleImputer(strategy="mean")` replaces both `NaN`s with `(25 + 30 + 35) / 3 = 30.0`, producing `[25, 30, 30, 35, 30]`. `StandardScaler` computes `μ = 30.0` and population variance `((-5)² + 0 + 0 + 5² + 0) / 5 = 50 / 5 = 10`, so `σ = √10 ≈ 3.16228`. Scaled values are `-5 / √10 ≈ -1.581`, `0.0`, `0.0`, `+5 / √10 ≈ +1.581`, `0.0`.
- **Option B (Incorrect):** `±1.414` (`√2`) would correspond to `4` elements `[25, 30, 30, 35]`, omitting the second imputed `30`.
- **Option C (Incorrect):** `±1.225` (`√1.5`) corresponds to `3` elements `[25, 30, 35]`.
- **Option D (Incorrect):** `[0.0, 0.5, 0.5, 1.0, 0.5]` is `MinMaxScaler`, not `StandardScaler`.

</details>

---

### 32. Question

In `data_preparation.ipynb`, `ColumnTransformer` outputs `7` columns (`1` imputed `income` + `3` city + `3` plan_type) where every row has `3` non-zero entries (`income > 0`, `1` active city, `1` active plan_type).

What is the non-zero density of `X_train_transformed`, and what type does `preprocessor.transform(X_train)` return if `sparse_threshold` is changed from default `0.3` to `0.5`?

- [ ] **A.** Density = `3 / 7 ≈ 0.429`; with `sparse_threshold=0.5`, `0.429 ≤ 0.5`, so it returns a `scipy.sparse.csr_matrix` instead of a dense `numpy.ndarray`.
- [ ] **B.** Density = `3 / 7 ≈ 0.429`; it still returns a dense `numpy.ndarray` because `0.429 > 0.3`.
- [ ] **C.** Density = `1 / 7 ≈ 0.143`; it returns a dense `numpy.ndarray`.
- [ ] **D.** Density = `2 / 7 ≈ 0.286`; it raises a `ValueError` when `sparse_threshold=0.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Across `24 × 7 = 168` entries, `24 × 3 = 72` are non-zero (`72 / 168 = 3 / 7 ≈ 0.4286`). Under default `sparse_threshold=0.3`, `0.4286 > 0.3` forces a dense NumPy array; raising `sparse_threshold=0.5` makes `0.4286 ≤ 0.5`, so `ColumnTransformer` returns a SciPy sparse CSR matrix!
- **Option B (Incorrect):** Raising `sparse_threshold` to `0.5` overrides `0.3`, triggering sparse output since `0.429 ≤ 0.5`.
- **Option C (Incorrect):** `1 / 7` counts only `income` and ignores the 2 active `1.0` one-hot flags per row.
- **Option D (Incorrect):** `sparse_threshold=0.5` is valid and never raises a `ValueError`.

</details>

---

### 33. Question

In the Notes' `csv_data` (`10` rows total), `Purchased` has `5` zeros (`0`) and `5` ones (`1`). You execute:

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, stratify=y, random_state=1)
```

Suppose `numeric_features = ["Age", "Income"]` and `categorical_features = ["City", "Plan_Type"]` (`City` has 3 values: `Delhi, Mumbai, Pune`; `Plan_Type` has 2 values: `Basic, Premium`).

How many total matrix elements (`rows × columns`) are inside `X_train_prepared`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `56`

#### Explanations:
- `80%` of `10` rows = `8` rows in `X_train` (`4` zeros, `4` ones).
- Columns = `2` numeric (`Age`, `Income`) + `3` `City` indicators + `2` `Plan_Type` indicators = `7` columns.
- Total matrix elements = `8 × 7 = 56`.

</details>

---

### 34. Question

Consider chaining `MinMaxScaler()` followed by `StandardScaler()` (and the reverse order `StandardScaler()` followed by `MinMaxScaler()`) on `values = np.array([[10.0], [20.0], [30.0], [40.0], [50.0]])`.

Which statements accurately compare the two chained outputs? Select every correct statement.

- [ ] **A.** `StandardScaler().fit_transform(MinMaxScaler().fit_transform(values))` produces `[-1.414, -0.707, 0.0, 0.707, 1.414]` (identical to `StandardScaler` alone).
- [ ] **B.** `MinMaxScaler().fit_transform(StandardScaler().fit_transform(values))` produces `[0.0, 0.25, 0.5, 0.75, 1.0]` (identical to `MinMaxScaler` alone).
- [ ] **C.** Whenever two positive linear scalers are chained on a single feature, only the **final** scaler determines the resulting scale and range.
- [ ] **D.** Chaining `MinMaxScaler` into `StandardScaler` halves every output value compared to `StandardScaler` alone.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `MinMaxScaler` maps `[10..50]` linearly to `[0, 0.25, 0.5, 0.75, 1]`; applying `StandardScaler` afterward re-centers to `μ=0` and divides by `σ`, giving the exact same z-scores `[-1.414, -0.707, 0, 0.707, 1.414]`.
- **Option B (Correct):** `MinMaxScaler` maps any linearly rescaled spacing back onto `[0, 0.25, 0.5, 0.75, 1.0]`.
- **Option C (Correct):** Any composition of positive affine transforms `a(b·x + c) + d` is invariant under standardizing or min-max normalizing at the end—meaning the second scaler completely overrides the first!
- **Option D (Incorrect):** Standardizing after min-max scaling leaves z-scores completely unchanged.

</details>

---

### 35. Question

In the Pre-Read's Feature Engineering example, the 3 computed `tenure_days` values are `[503, 722, 92]`.

What do `MinMaxScaler()` and `StandardScaler()` output for the customer with `tenure_days = 503` (rounded to 3 decimal places)?

- [ ] **A.** `MinMaxScaler`: `0.652`; `StandardScaler`: `0.245`
- [ ] **B.** `MinMaxScaler`: `0.697`; `StandardScaler`: `0.245`
- [ ] **C.** `MinMaxScaler`: `0.652`; `StandardScaler`: `0.200`
- [ ] **D.** `MinMaxScaler`: `0.503`; `StandardScaler`: `0.000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `min = 92`, `max = 722`, `range = 630`. `MinMaxScaler`: `(503 - 92) / 630 = 411 / 630 ≈ 0.652`. For `StandardScaler`: `μ = (503 + 722 + 92) / 3 = 1317 / 3 = 439.0`; squared deviations `(64² + 283² + (-347)²) / 3 = (4096 + 80089 + 120409) / 3 = 204594 / 3 = 68198`; `σ = √68198 ≈ 261.147`. Z-score = `(503 - 439) / 261.147 = 64 / 261.147 ≈ 0.245`.
- **Option B (Incorrect):** `0.697` (`503 / 722`) forgets to subtract `min = 92`.
- **Option C (Incorrect):** `0.200` uses `ddof=1` sample std (`319.839`) instead of `ddof=0` (`261.147`).
- **Option D (Incorrect):** `503` is not the mean (`439.0`).

</details>

---

### 36. Question

Trace `data_preparation.ipynb` execution on `X_test` (`test_size=0.2, random_state=48, stratify=y`):

```python
# Row index 13 (3rd row of X_test): age=27, income=NaN, city='Delhi', plan_type='Basic'
# Row index 1  (5th row of X_test): age=45, income=NaN, city='Delhi', plan_type='Premium'
X_test_transformed = preprocessor.transform(X_test)
```

What exact row vectors appear in `X_test_transformed[2]` (index `13`) and `X_test_transformed[4]` (index `1`)?

- [ ] **A.** `X_test_transformed[2]` = `[67000., 1., 0., 0., 1., 0., 0.]` and `X_test_transformed[4]` = `[67000., 1., 0., 0., 0., 1., 0.]`
- [ ] **B.** `X_test_transformed[2]` = `[69500., 1., 0., 0., 1., 0., 0.]` and `X_test_transformed[4]` = `[69500., 1., 0., 0., 0., 1., 0.]`
- [ ] **C.** `X_test_transformed[2]` = `[95000., 1., 0., 0., 1., 0., 0.]` and `X_test_transformed[4]` = `[95000., 1., 0., 0., 0., 1., 0.]`
- [ ] **D.** `X_test_transformed[2]` = `[27., 67000., 1., 0., 0., 1., 0., 0.]` and `X_test_transformed[4]` = `[45., 67000., 1., 0., 0., 0., 1., 0.]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `preprocessor` was fitted on `X_train` (`income` median = `67,000.0`), and omits `age`. Columns are `[num__income, Cat__city_Delhi, Cat__city_Mumbai, Cat__city_Pune, Cat__plan_type_Basic, Cat__plan_type_Premium, Cat__plan_type_Standard]`. Both rows have `NaN -> 67,000.0` and `Delhi -> [1, 0, 0]`; row `2` has `Basic -> [1, 0, 0]`, while row `4` has `Premium -> [0, 1, 0]`.
- **Option B (Incorrect):** `69,500.0` is the full-dataset median, not the `X_train` median.
- **Option C (Incorrect):** `95,000.0` is the median of `X_test`'s own non-null incomes (which would only happen if erroneously fitted on `X_test`).
- **Option D (Incorrect):** `age` is omitted from `numeric_features` in `data_preparation.ipynb`, so each row has length `7`, not `8`.

</details>

---

### 37. Question

Inspect Cell 14 of `data_preparation.ipynb`:

```python
result = preprocessor.fit_transform(df)
columns = preprocessor.get_feature_names_out()
result_df = pd.DataFrame(result, columns=columns)
```

In `raw_customers.csv`, row `1` (`df.iloc[1]`) is `customer_id=2002, age=45, income=NaN, city='Delhi', plan_type='Premium', churned=0`.

What exact 7 values appear in `result_df.iloc[1].tolist()`?

- [ ] **A.** `[69500.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0]`
- [ ] **B.** `[67000.0, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0]`
- [ ] **C.** `[61636.36, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0]`
- [ ] **D.** `[69500.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 14 calls `fit_transform(df)` on all 30 rows, where `df["income"].median()` is `69,500.0`. `Delhi` is `[1.0, 0.0, 0.0]` and `Premium` is `[0.0, 1.0, 0.0]`.
- **Option B (Incorrect):** `67,000.0` was the `X_train` median before Cell 14 re-fitted on `df`.
- **Option C (Incorrect):** `61,636.36` is the full-dataset mean, whereas `SimpleImputer` uses `strategy="median"`.
- **Option D (Incorrect):** `[0.0, 1.0, 0.0]` for city is `'Mumbai'`, and `[1.0, 0.0, 0.0]` for plan is `'Basic'`.

</details>

---

### 38. Question

Trace `test.ipynb` execution on row `3` (`age=35, salary=60000, city="Delhi"`) of:

```python
df = pd.DataFrame({
    "age":    [25, np.nan, 30, 35, 40],
    "salary": [40000, 50000, np.nan, 60000, 70000],
    "city":   ["Pune", "Mumbai", "Pune", "Delhi", "Mumbai"]
})
```

What exact row appears in `result_df.iloc[3]`?

- [ ] **A.** `num__age=0.5, num__salary=0.5, cat__city_Delhi=1.0, cat__city_Mumbai=0.0, cat__city_Pune=0.0`
- [ ] **B.** `num__age=0.5, num__salary=0.5, cat__city_Delhi=0.0, cat__city_Mumbai=0.0, cat__city_Pune=1.0`
- [ ] **C.** `num__age=0.0, num__salary=0.5, cat__city_Delhi=1.0, cat__city_Mumbai=0.0, cat__city_Pune=0.0`
- [ ] **D.** `num__age=1.5, num__salary=1.5, cat__city_Delhi=1.0, cat__city_Mumbai=0.0, cat__city_Pune=0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean-imputed `age` has `μ = 32.5, σ = 5.0`, so `(35 - 32.5) / 5.0 = 0.5`. Mean-imputed `salary` has `μ = 55000.0, σ = 10000.0`, so `(60000 - 55000) / 10000.0 = 0.5`. `"Delhi"` is the first alphabetical city (`[1.0, 0.0, 0.0]`).
- **Option B (Incorrect):** `[0.0, 0.0, 1.0]` encodes `"Pune"`, not `"Delhi"`.
- **Option C (Incorrect):** `num__age = 0.0` corresponds to `age = 32.5` (the `NaN` row at index `1`).
- **Option D (Incorrect):** `[1.5, 1.5]` corresponds to `age = 40, salary = 70000` (index `4`).

</details>

---

### 39. Question

Modify `data_preparation.ipynb` Cell 7 ONLY by adding `remainder="passthrough"`:

```python
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_pipeline, ["income"]),
        ("Cat", categorical_pipeline, ["city", "plan_type"])
    ],
    remainder="passthrough"
)
preprocessor.fit(X_train)
```

Which statements accurately trace `preprocessor.get_feature_names_out()` and `preprocessor.transform(X_test)[0]` (where `X_test` row 0 is `age=25, income=32000.0, city='Pune', plan_type='Basic'`)? Select every correct statement.

- [ ] **A.** `get_feature_names_out()` ends with `'remainder__age'` at index `7`.
- [ ] **B.** `X_test_transformed.shape` becomes `(6, 8)` instead of `(6, 7)`.
- [ ] **C.** `preprocessor.transform(X_test)[0]` equals `[32000., 0., 0., 1., 1., 0., 0., 25.]`.
- [ ] **D.** `'remainder__age'` is placed at index `0` before `'num__income'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `remainder="passthrough"` names unlisted columns with the `'remainder__'` prefix and places them after all explicit transformers.
- **Option B (Correct):** Retaining `age` adds 1 column, changing shape from `(6, 7)` to `(6, 8)`.
- **Option C (Correct):** `32000.0` (`num__income`), `[0, 0, 1]` (`Pune`), `[1, 0, 0]` (`Basic`), followed by `25.0` (`remainder__age`).
- **Option D (Incorrect):** Passed-through `remainder` columns are always appended at the end, never prepended at index `0`.

</details>

---

### 40. Question

Trace this subtle pipeline interaction using `test.ipynb`'s DataFrame (`age=[25, np.nan, 30, 35, 40]`, `salary=[40000, 50000, np.nan, 60000, 70000]`, `city=["Pune", "Mumbai", "Pune", "Delhi", "Mumbai"]`):

```python
prep = ColumnTransformer([
    ("num", Pipeline([
        ("imp", SimpleImputer(strategy="mean", add_indicator=True)),
        ("sc", StandardScaler())
    ]), ["age", "salary"]),
    ("cat", OneHotEncoder(sparse_output=False), ["city"])
])
out = prep.fit_transform(df)
```

Why does `out[1]` (the row where `age` was `np.nan` and `salary` was `50000`) equal `[0.0, -0.5, 2.0, -0.5, 0.0, 1.0, 0.0]` instead of having `1.0` and `0.0` in the missing-indicator columns?

- [ ] **A.** Because `StandardScaler()` is placed AFTER `SimpleImputer(add_indicator=True)` in the same `"num"` pipeline, so `StandardScaler` standardizes the `[0, 1, 0, 0, 0]` indicator column (`μ = 0.2, σ = 0.4`, turning `1` into `(1 - 0.2) / 0.4 = 2.0` and `0` into `-0.5`)!
- [ ] **B.** Because `add_indicator=True` encodes missingness as `2.0` for `age` and `-0.5` for `salary` by default.
- [ ] **C.** Because `OneHotEncoder` multiplies missingness indicators by `2`.
- [ ] **D.** Because `SimpleImputer` counts the total number of missing values (`2`) inside the indicator column.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `SimpleImputer(add_indicator=True)` emits 4 columns (`age`, `salary`, `missingindicator_age`, `missingindicator_salary`). Since `StandardScaler()` runs next on all 4 columns, the indicator `[0, 1, 0, 0, 0]` (`μ = 0.2`, `σ = √((0.04×4 + 0.64)/5) = √0.16 = 0.4`) scales `1 -> (1 - 0.2)/0.4 = 2.0` and `0 -> (0 - 0.2)/0.4 = -0.5`!
- **Option B (Incorrect):** `SimpleImputer` always emits binary `0.0`/`1.0` indicators; `StandardScaler` shifted them afterward.
- **Option C (Incorrect):** `OneHotEncoder` runs in a separate `"cat"` branch on `"city"` only.
- **Option D (Incorrect):** Indicators are per-row binary flags, not total counts.

</details>

---

### 41. Question

Trace the following `OneHotEncoder` code:

```python
from sklearn.preprocessing import OneHotEncoder
import numpy as np

ohe = OneHotEncoder(sparse_output=False, handle_unknown="ignore")
ohe.fit(np.array([["Basic"], ["Premium"], ["Standard"]]))
out = ohe.transform(np.array([["Enterprise"], ["Premium"], ["Basic"]]))
```

What exact 3×3 matrix is stored in `out`?

- [ ] **A.** `[[0.0, 0.0, 0.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]]`
- [ ] **B.** `[[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]`
- [ ] **C.** `[[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0]]`
- [ ] **D.** `[[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Fitted alphabetical order is `['Basic', 'Premium', 'Standard']`. Unseen `'Enterprise'` encodes as `[0.0, 0.0, 0.0]`, `'Premium'` as `[0.0, 1.0, 0.0]`, and `'Basic'` as `[1.0, 0.0, 0.0]`.
- **Option B (Incorrect):** `'Enterprise'` cannot encode as `[1.0, 0.0, 0.0]` (`'Basic'`).
- **Option C (Incorrect):** Swaps `'Premium'` and `'Basic'` indices.
- **Option D (Incorrect):** `[0.0, 0.0, 1.0]` encodes `'Standard'`, not unknown `'Enterprise'`.

</details>

---

### 42. Question

Trace this `LabelEncoder` round-trip snippet:

```python
from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()
enc = le.fit_transform(["Pune", "Delhi", "Mumbai", "Pune"])
dec = le.inverse_transform([2, 0, 1])
```

What do `enc.tolist()` and `dec.tolist()` return?

- [ ] **A.** `enc` = `[2, 0, 1, 2]`, `dec` = `['Pune', 'Delhi', 'Mumbai']`
- [ ] **B.** `enc` = `[0, 1, 2, 0]`, `dec` = `['Mumbai', 'Pune', 'Delhi']`
- [ ] **C.** `enc` = `[2, 0, 1, 2]`, `dec` = `['Delhi', 'Mumbai', 'Pune']`
- [ ] **D.** `enc` = `[1, 0, 2, 1]`, `dec` = `['Pune', 'Delhi', 'Mumbai']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `le.classes_` is `['Delhi', 'Mumbai', 'Pune']` (`0, 1, 2`). So `["Pune", "Delhi", "Mumbai", "Pune"]` encodes to `[2, 0, 1, 2]`, and `[2, 0, 1]` decodes back to `['Pune', 'Delhi', 'Mumbai']`.
- **Option B (Incorrect):** Uses first-appearance order instead of alphabetical order.
- **Option C (Incorrect):** `dec` reverses `[2, 0, 1]` into `[0, 1, 2]`.
- **Option D (Incorrect):** Misassigns `'Pune'` and `'Mumbai'`.

</details>

---

### 43. Question

Trace this categorical pipeline fitted on `X_train` from `data_preparation.ipynb`:

```python
ct = ColumnTransformer([
    ("cat", Pipeline([
        ("imp", SimpleImputer(strategy="most_frequent")),
        ("ohe", OneHotEncoder(drop="first", sparse_output=False))
    ]), ["city", "plan_type"])
])
ct.fit(X_train)
out = ct.transform(X_test)
```

Recall `X_test` row `0` is `(city='Pune', plan_type='Basic')` and `X_test` row `1` is `(city='Delhi', plan_type='Premium')`.

Which statements accurately trace `ct.get_feature_names_out()` and `out`? Select every correct statement.

- [ ] **A.** `ct.get_feature_names_out().tolist()` returns `['cat__city_Mumbai', 'cat__city_Pune', 'cat__plan_type_Premium', 'cat__plan_type_Standard']`.
- [ ] **B.** `out[0]` (`Pune`, `Basic`) equals `[0.0, 1.0, 0.0, 0.0]`.
- [ ] **C.** `out[1]` (`Delhi`, `Premium`) equals `[0.0, 0.0, 1.0, 0.0]`.
- [ ] **D.** `out.shape` equals `(6, 6)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `drop="first"` drops `'Delhi'` (first city) and `'Basic'` (first plan_type), leaving the 4 columns `city_Mumbai`, `city_Pune`, `plan_type_Premium`, `plan_type_Standard`.
- **Option B (Correct):** `'Pune'` sets `city_Pune=1.0`, and dropped `'Basic'` sets both plan columns to `0.0`: `[0.0, 1.0, 0.0, 0.0]`.
- **Option C (Correct):** Dropped `'Delhi'` sets both city columns to `0.0`, and `'Premium'` sets `plan_type_Premium=1.0`: `[0.0, 0.0, 1.0, 0.0]`.
- **Option D (Incorrect):** `6` rows × `4` remaining columns = `(6, 4)`, not `(6, 6)`.

</details>

---

### 44. Question

Trace the Pre-Read Section F code cleanly through to transforming `test`:

```python
data = pd.DataFrame({"value": [10, 20, 30, 40, 50, 60, 70, 80]})
train, test = train_test_split(data, test_size=0.25, random_state=42)
# train = [10, 80, 30, 50, 40, 70], test = [20, 60]
scaler_right = StandardScaler().fit(train)
test_scaled = scaler_right.transform(test)
```

Recall `scaler_right.mean_[0] = 46.667` and `scaler_right.scale_[0] = 23.570`.

What rounded values does `test_scaled.flatten().round(3)` contain?

- [ ] **A.** `[-1.131,  0.566]`
- [ ] **B.** `[-1.091,  0.655]`
- [ ] **C.** `[-1.000,  1.000]`
- [ ] **D.** `[-0.849,  0.849]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(20 - 46.6667) / 23.5702 = -26.6667 / 23.5702 ≈ -1.131`; `(60 - 46.6667) / 23.5702 = 13.3333 / 23.5702 ≈ 0.566`.
- **Option B (Incorrect):** `[-1.091, 0.655]` uses the leaked full-dataset `scaler_wrong` (`μ=45, σ=22.913`).
- **Option C (Incorrect):** `[-1.000, 1.000]` results from erroneously calling `fit_transform(test)` on `[20, 60]`.
- **Option D (Incorrect):** `±0.849` divides by `23.5702` using `μ=40` (mean of `test`).

</details>

---

### 45. Question

Trace this `MinMaxScaler` call with a custom `feature_range=(-1, 1)`:

```python
mm = MinMaxScaler(feature_range=(-1, 1))
mm.fit(np.array([[10.0], [30.0], [50.0]]))
out = mm.transform(np.array([[60.0]]))
```

What exact numerical value is stored in `out[0, 0]`? (Enter a decimal number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.5`

#### Explanations:
- First scale to `[0, 1]`: `(60.0 - 10.0) / (50.0 - 10.0) = 50.0 / 40.0 = 1.25`.
- Next map to `feature_range=(-1, 1)` via `x_std × (max_range - min_range) + min_range`:
  `1.25 × (1 - (-1)) + (-1) = 1.25 × 2 - 1 = 2.5 - 1 = 1.5`.

</details>

---

### 46. Question

In `data_preparation.ipynb`, `categorical_pipeline` uses `OneHotEncoder()` (default `sparse_output=True`). Suppose a student appends `.set_output(transform="pandas")` to `preprocessor` and calls `preprocessor.fit_transform(X_train)`:

```python
preprocessor.set_output(transform="pandas")
preprocessor.fit_transform(X_train)
```

What happens when this code runs?

- [ ] **A.** It raises a `ValueError` stating that Pandas output does not support sparse data (`sparse_output=False` must be set on `OneHotEncoder`).
- [ ] **B.** It returns a `pd.DataFrame` with 7 float columns automatically.
- [ ] **C.** It drops `"Cat"` silently and returns only `"num__income"`.
- [ ] **D.** It returns a `scipy.sparse.csr_matrix` anyway without error.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pandas DataFrames cannot wrap sparse matrices produced by default `OneHotEncoder(sparse_output=True)`, so scikit-learn raises `ValueError: Pandas output does not support sparse data. Set sparse_output=False to output pandas dataframes...`.
- **Option B (Incorrect):** Returning a DataFrame succeeds only after changing `OneHotEncoder()` to `OneHotEncoder(sparse_output=False)`.
- **Option C (Incorrect):** `ColumnTransformer` fails fast with `ValueError` rather than dropping transformers.
- **Option D (Incorrect):** `.set_output(transform="pandas")` forbids returning a sparse matrix.

</details>

---

### 47. Question

Trace `verbose_feature_names_out=False` on this `ColumnTransformer`:

```python
prep = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), ["age", "income"]),
    ("cat", OneHotEncoder(sparse_output=False), ["city"])
], verbose_feature_names_out=False).fit(X_train)

names = prep.get_feature_names_out().tolist()
```

What exact list is stored in `names`?

- [ ] **A.** `['age', 'income', 'city_Delhi', 'city_Mumbai', 'city_Pune']`
- [ ] **B.** `['num__age', 'num__income', 'cat__city_Delhi', 'cat__city_Mumbai', 'cat__city_Pune']`
- [ ] **C.** `['x0', 'x1', 'x2_Delhi', 'x2_Mumbai', 'x2_Pune']`
- [ ] **D.** `['age', 'income', 'Delhi', 'Mumbai', 'Pune']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `verbose_feature_names_out=False` strips the transformer prefixes (`num__`, `cat__`), leaving `['age', 'income', 'city_Delhi', 'city_Mumbai', 'city_Pune']`.
- **Option B (Incorrect):** Transformer prefixes appear only when `verbose_feature_names_out=True` (the default).
- **Option C (Incorrect):** `x0, x1` generic names appear only when fitted on an unlabelled NumPy array, not a pandas DataFrame.
- **Option D (Incorrect):** `OneHotEncoder` still prefixes each category with its input column name (`city_`).

</details>

---

### 48. Question

Trace a complete pipeline on `raw_customers.csv` (`X_train`/`X_test` split from `data_preparation.ipynb`, `test_size=0.2, random_state=48, stratify=y`):

```python
prep = ColumnTransformer([
    ("num", Pipeline([
        ("imp", SimpleImputer(strategy="median")),
        ("sc", StandardScaler())
    ]), ["age", "income"]),
    ("cat", Pipeline([
        ("imp", SimpleImputer(strategy="most_frequent")),
        ("ohe", OneHotEncoder(sparse_output=False))
    ]), ["city", "plan_type"])
]).fit(X_train)

out_test = prep.transform(X_test)
```

Recall `X_test.iloc[0]` is `age=25, income=32000.0, city='Pune', plan_type='Basic'`, and on `X_train`: `age` (`μ=37.917, σ=10.492`) and imputed `income` (`μ=60583.333, σ=26175.556`).

What is `out_test.shape`, and what is `out_test[0]` (rounded to 3 decimal places)?

- [ ] **A.** Shape `(6, 8)`; `out_test[0]` = `[-1.231, -1.092, 0.0, 0.0, 1.0, 1.0, 0.0, 0.0]`
- [ ] **B.** Shape `(6, 7)`; `out_test[0]` = `[-1.092, 0.0, 0.0, 1.0, 1.0, 0.0, 0.0]`
- [ ] **C.** Shape `(6, 8)`; `out_test[0]` = `[-1.231, -1.092, 1.0, 0.0, 0.0, 0.0, 1.0, 0.0]`
- [ ] **D.** Shape `(24, 8)`; `out_test[0]` = `[-1.231, -1.092, 0.0, 0.0, 1.0, 1.0, 0.0, 0.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `2` numeric + `3` city + `3` plan_type = `8` columns across `6` test rows. Scaled `age`: `(25 - 37.9167) / 10.4917 ≈ -1.231`; scaled `income`: `(32000 - 60583.333) / 26175.556 ≈ -1.092`; `'Pune'` is `[0.0, 0.0, 1.0]`; `'Basic'` is `[1.0, 0.0, 0.0]`.
- **Option B (Incorrect):** `(6, 7)` omits `age`, whereas `age` is explicitly included in `["age", "income"]` here.
- **Option C (Incorrect):** `[1.0, 0.0, 0.0]` for city is `'Delhi'`, and `[0.0, 1.0, 0.0]` for plan is `'Premium'`.
- **Option D (Incorrect):** `X_test` has `6` rows, not `24`.

</details>

---

### 49. Question

Trace this imbalanced classification pipeline step by step:

```python
# Dataset: 300 rows (270 class 0, 30 class 1), 3 numeric + 2 categorical (4 and 3 categories)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.20, stratify=y, random_state=42)
X_tr_prep = preprocessor.fit_transform(X_tr)      # OneHotEncoder(drop="first")
X_te_prep = preprocessor.transform(X_te)
X_tr_bal, y_tr_bal = SMOTE(random_state=42).fit_resample(X_tr_prep, y_tr)
```

Which statements accurately trace the shapes of every array in this pipeline? Select every correct statement.

- [ ] **A.** `X_tr_prep.shape == (240, 8)` (`3 + (4 - 1) + (3 - 1) = 8` columns).
- [ ] **B.** `X_te_prep.shape == (60, 8)`, with `54` class-0 and `6` class-1 samples in `y_te`.
- [ ] **C.** `X_tr_bal.shape == (432, 8)` (`216` class-0 and `216` class-1 rows).
- [ ] **D.** `X_tr_bal.shape == (480, 10)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.80 × 300 = 240` training rows; `3 + 3 + 2 = 8` columns with `drop="first"`.
- **Option B (Correct):** `0.20 × 300 = 60` test rows (`0.20 × 270 = 54` majority, `0.20 × 30 = 6` minority) × `8` columns.
- **Option C (Correct):** `y_tr` has `0.80 × 270 = 216` class-0 and `0.80 × 30 = 24` class-1; `SMOTE` balances class-1 up to `216`, producing `216 + 216 = 432` rows × `8` columns.
- **Option D (Incorrect):** `480` doubles `240` instead of doubling `216`, and `10` ignores `drop="first"`.

</details>

---

### 50. Question

In `data_preparation.ipynb`, `X_test` has `6` rows and `preprocessor.transform(X_test)` outputs `X_test_transformed` with shape `(6, 7)` (`1` positive non-zero `income` + `3` binary `city` indicators + `3` binary `plan_type` indicators per row).

How many exact `0.0` entries exist inside `X_test_transformed`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `24`

#### Explanations:
- Total elements in `X_test_transformed` = `6 × 7 = 42`.
- In every row: `income` is non-zero (either an observed positive income or imputed `67,000.0`), `1` of the `3` `city` indicators is `1.0` (`2` are `0.0`), and `1` of the `3` `plan_type` indicators is `1.0` (`2` are `0.0`).
- So each row has `2 + 2 = 4` zeros (`3` non-zeros).
- Across `6` rows: `6 × 4 = 24` exact `0.0` entries (and `6 × 3 = 18` non-zero entries).

</details>

---
