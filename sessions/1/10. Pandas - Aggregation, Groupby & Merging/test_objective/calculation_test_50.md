### 1. Question

```python
df = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000],
    "rating":     [4, 5, 5, 3, 4, 4]
})
totals = df.groupby("department")["salary"].sum()
```

What is the difference between the total `"Tech"` salary and the total `"HR"` salary (`totals["Tech"] - totals["HR"]`)?

- [ ] **A.** `138000`
- [ ] **B.** `164000`
- [ ] **C.** `191000`
- [ ] **D.** `38000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `138000` forgets one of the `"Tech"` salaries or mis-sums `"HR"`.
- **Option B (Correct):** `"Tech"` total = `85000 + 91000 + 88000 = 264000`. `"HR"` total = `52000 + 48000 = 100000`. Difference = `264000 - 100000 = 164000`.
- **Option C (Incorrect):** `191000` is `264000 - 73000` (`Tech - Finance`).
- **Option D (Incorrect):** `38000` is the difference in *mean* salaries (`88000 - 50000`), not *summed* salaries.

</details>

---

### 2. Question

```python
df = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000],
    "rating":     [4, 5, 5, 3, 4, 4]
})
avg_rating = df.groupby("department")["rating"].mean()
```

Rounded to 2 decimal places, what are the values of `avg_rating["Finance"]`, `avg_rating["HR"]`, and `avg_rating["Tech"]`?

- [ ] **A.** `Finance: 4.00`, `HR: 3.50`, `Tech: 4.67`
- [ ] **B.** `Finance: 4.00`, `HR: 3.50`, `Tech: 4.50`
- [ ] **C.** `Finance: 4.00`, `HR: 4.00`, `Tech: 4.67`
- [ ] **D.** `Finance: 4.50`, `HR: 3.50`, `Tech: 4.33`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Finance` = `4 ÷ 1 = 4.00`; `HR` = `(4 + 3) ÷ 2 = 3.50`; `Tech` = `(5 + 5 + 4) ÷ 3 = 14 ÷ 3 = 4.6666... ≈ 4.67`.
- **Option B (Incorrect):** `Tech` rating sum is `14`, not `13.5`.
- **Option C (Incorrect):** `HR` ratings are `4` and `3`, averaging `3.50`, not `4.00`.
- **Option D (Incorrect):** `Finance` has only rating `4`, and `Tech` mean is `14 ÷ 3 = 4.67`, not `13 ÷ 3 = 4.33`.

</details>

---

### 3. Question

```python
df2 = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "smith", "klassen", "Aurora", "Franklin", np.nan],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech", np.nan, "HR", "Finance", np.nan, np.nan],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000, np.nan, np.nan, 74000, 50000, np.nan],
    "rating":     [4, 5, 5, 3, 4, 4, np.nan, 4, np.nan, 3, np.nan]
})
sal_counts = df2.groupby("department")["salary"].count()
```

What does `sal_counts.to_dict()` evaluate to?

- [ ] **A.** `{'Finance': 2, 'HR': 3, 'Tech': 3}`
- [ ] **B.** `{'Finance': 2, 'HR': 2, 'Tech': 3}`
- [ ] **C.** `{'Finance': 1, 'HR': 2, 'Tech': 3}`
- [ ] **D.** `{'Finance': 2, 'HR': 2, 'Tech': 4}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is `.groupby("department")["name"].count()` or `.size()`, because `"klassen"` in `"HR"` has `salary = NaN`.
- **Option B (Correct):** `.count()` counts only non-null `"salary"` entries per department: `Finance` has 2 (`Eve: 73000`, `Aurora: 74000`), `HR` has 2 (`Alice: 52000`, `Diana: 48000`; `klassen` is `NaN`), and `Tech` has 3 (`Bob`, `Charlie`, `Frank`).
- **Option C (Incorrect):** `Aurora` (`74000`) is also in `Finance`, making `Finance` count `2`.
- **Option D (Incorrect):** `Tech` has 3 rows, not 4.

</details>

---

### 4. Question

```python
name_counts = df2.groupby("department")["name"].count()
```

Using `df2` from Question 3, what is `name_counts["HR"]` compared to `name_counts.sum()`?

- [ ] **A.** `name_counts["HR"] = 2`, `name_counts.sum() = 7`
- [ ] **B.** `name_counts["HR"] = 3`, `name_counts.sum() = 8`
- [ ] **C.** `name_counts["HR"] = 3`, `name_counts.sum() = 10`
- [ ] **D.** `name_counts["HR"] = 3`, `name_counts.sum() = 11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"klassen"` (`HR`, row 7) has a valid `"name"` (`"klassen"`), so `"HR"` has `3` non-null names.
- **Option B (Correct):** `groupby("department")` excludes the 3 rows where `department` is `NaN` (`smith`, `Franklin`, and row 10). Among the remaining 8 rows, `Finance` = `2`, `HR` = `3`, `Tech` = `3`, summing to `8`.
- **Option C (Incorrect):** `smith` (`name` present, `department = NaN`) and `Franklin` (`name` present, `department = NaN`) are excluded by `groupby("department")`.
- **Option D (Incorrect):** `11` is `len(df2)`, which includes the 3 `NaN`-department rows.

</details>

---

### 5. Question

```python
rating_nunique = df2.groupby("department")["rating"].nunique()
```

Using `df2` from Question 3, what are the distinct non-null rating counts (`nunique`) for `Finance`, `HR`, and `Tech` respectively?

- [ ] **A.** `Finance: 1`, `HR: 2`, `Tech: 2`
- [ ] **B.** `Finance: 2`, `HR: 2`, `Tech: 2`
- [ ] **C.** `Finance: 1`, `HR: 3`, `Tech: 3`
- [ ] **D.** `Finance: 2`, `HR: 3`, `Tech: 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Finance` ratings are `[4.0, NaN]` → `1` unique non-null rating (`4.0`). `HR` ratings are `[4.0, 3.0, 4.0]` → `2` unique (`3.0, 4.0`). `Tech` ratings are `[5.0, 5.0, 4.0]` → `2` unique (`4.0, 5.0`).
- **Option B (Incorrect):** `nunique()` ignores `NaN` by default (`dropna=True`), so `Finance` is `1`, not `2`.
- **Option C (Incorrect):** `HR` has only `{3.0, 4.0}` (`2` unique) and `Tech` has only `{4.0, 5.0}` (`2` unique).
- **Option D (Incorrect):** Both `Finance` (`1`) and `HR` (`2`) are miscounted.

</details>

---

### 6. Question

```python
med_df = df["salary"].median()    # [52000, 85000, 91000, 48000, 73000, 88000]
med_df2 = df2["salary"].median()  # [52000, 85000, 91000, 48000, 73000, 88000, NaN, NaN, 74000, 50000, NaN]
```

Compute `med_df - med_df2`. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5500`

#### Explanations:
1. Sorted non-null salaries in `df` (6 values): `[48000, 52000, 73000, 85000, 88000, 91000]`.
   `med_df = (73000 + 85000) ÷ 2 = 79000.0`.
2. Sorted non-null salaries in `df2` (8 values; `NaN`s are skipped): `[48000, 50000, 52000, 73000, 74000, 85000, 88000, 91000]`.
   `med_df2 = (73000 + 74000) ÷ 2 = 73500.0`.
3. Difference: `79000 - 73500 = 5500`.

</details>

---

### 7. Question

```python
pct_ratings = df2["rating"].value_counts(normalize=True) * 100
```

In `df2`, `rating` values are `[4, 5, 5, 3, 4, 4, NaN, 4, NaN, 3, NaN]`. What percentages does `pct_ratings` return for ratings `4.0`, `5.0`, and `3.0`?

- [ ] **A.** `4.0: 50.0%`, `5.0: 25.0%`, `3.0: 25.0%`
- [ ] **B.** `4.0: 36.36%`, `5.0: 18.18%`, `3.0: 18.18%`
- [ ] **C.** `4.0: 50.0%`, `5.0: 33.33%`, `3.0: 16.67%`
- [ ] **D.** `4.0: 40.0%`, `5.0: 30.0%`, `3.0: 30.0%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `value_counts()` skips `NaN` by default, leaving `8` non-null ratings: four `4.0`s (`4 ÷ 8 = 50.0%`), two `5.0`s (`2 ÷ 8 = 25.0%`), and two `3.0`s (`2 ÷ 8 = 25.0%`).
- **Option B (Incorrect):** Dividing by `11` instead of `8` occurs only if `dropna=False` is passed.
- **Option C (Incorrect):** Those are the proportions for `df["rating"]` (6 rows), not `df2["rating"]`.
- **Option D (Incorrect):** Frequencies are `4, 2, 2` out of `8`, not `40%, 30%, 30%`.

</details>

---

### 8. Question

```python
# df2 has 11 rows and 4 columns (44 total cells)
# Missing counts per column: name=1, department=3, salary=3, rating=3
```

Select every correct numerical metric for missingness across `df2`.

- [ ] **A.** Total missing cells (`df2.isnull().sum().sum()`) equals `10`
- [ ] **B.** Total non-null cells equals `34`
- [ ] **C.** Overall percentage of missing cells across the entire DataFrame is `22.73%` (rounded to 2 decimal places)
- [ ] **D.** Number of rows with zero missing values equals `8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 + 3 + 3 + 3 = 10` missing cells.
- **Option B (Correct):** `44 - 10 = 34` non-null cells.
- **Option C (Correct):** `10 ÷ 44 × 100 = 22.7272...% ≈ 22.73%`.
- **Option D (Incorrect):** Rows `6, 7, 8, 9, 10` all contain at least one `NaN`, so only `6` rows (`0`–`5`) have zero missing values.

</details>

---

### 9. Question

```python
df4 = pd.DataFrame({
    "name":       ["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 85000, None, 73000, 91000],
    "rating":     [4, 5, 5, 3, None, 4]
})
c1 = df4.duplicated().sum()
c2 = df4.duplicated(subset=["department"]).sum()
```

What are the exact integer values of `c1` and `c2`?

- [ ] **A.** `c1 = 1`, `c2 = 3`
- [ ] **B.** `c1 = 2`, `c2 = 3`
- [ ] **C.** `c1 = 1`, `c2 = 2`
- [ ] **D.** `c1 = 0`, `c2 = 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `df4.duplicated().sum()` counts exact full-row duplicates after the first occurrence: only index `2` (`Bob, Tech, 85000.0, 5.0`), so `c1 = 1`. With `subset=["department"]`, there are `6` rows and `3` unique departments (`HR, Tech, Finance`), so `6 - 3 = 3` rows are duplicates (`c2 = 3`).
- **Option B (Incorrect):** `keep="first"` marks only the second `Bob` as `True`, so `c1 = 1`, not `2`.
- **Option C (Incorrect):** `Tech` repeats twice (indices `2` and `5`) and `HR` repeats once (index `3`), totaling `3` duplicates in `department`.
- **Option D (Incorrect):** Row `1` and row `2` are identical, so `c1` is `1`, not `0`.

</details>

---

### 10. Question

```python
customers = pd.DataFrame({"cust_id": ["C01", "C02", "C03", "C04"], "name": ["Alice", "Bob", "Charlie", "Diana"]})
orders = pd.DataFrame({"order_id": ["O1001", "O1002", "O1003", "O1004", "O1005"], "cust_id": ["C01", "C03", "C01", "C99", "C02"]})
```

What are the resulting row counts of `pd.merge(orders, customers, on="cust_id", how=...)` for `inner`, `left`, `right`, and `outer` respectively?

- [ ] **A.** `4, 5, 5, 6`
- [ ] **B.** `4, 4, 5, 6`
- [ ] **C.** `3, 5, 4, 6`
- [ ] **D.** `4, 5, 4, 5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - `inner`: matches `C01` (2 orders), `C02` (1), `C03` (1) → `4` rows.
  - `left` (all `orders`): `4` matched + `O1004` (`C99`) → `5` rows.
  - `right` (all `customers`): `4` matched + `C04` (`Diana`) → `5` rows.
  - `outer`: `4` matched + `C99` + `C04` → `6` rows.
- **Option B (Incorrect):** `left` keeps `C99`, giving `5` rows, not `4`.
- **Option C (Incorrect):** `C01` has 2 orders, so `inner` yields `4` rows, not `3`, and `right` yields `5` rows, not `4`.
- **Option D (Incorrect):** `right` has `5` rows and `outer` has `6` rows.

</details>

---

### 11. Question

```python
a = pd.DataFrame({"k": ["X", "X", "Y", "Z"], "v": [1, 2, 3, 4]})
b = pd.DataFrame({"k": ["X", "X", "X", "W"], "w": [10, 20, 30, 40]})
```

How many rows are produced by `pd.merge(a, b, on="k", how="outer")`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9`

#### Explanations:
1. Key `"X"` appears `2` times in `a` and `3` times in `b`, producing `2 × 3 = 6` matched rows.
2. Unmatched keys in `a`: `"Y"` (`1` row) and `"Z"` (`1` row).
3. Unmatched key in `b`: `"W"` (`1` row).
4. Total `outer` join rows = `6 + 1 + 1 + 1 = 9` (and note: `inner = 6`, `left = 8`, `right = 7`).

</details>

---

### 12. Question

```python
c1 = pd.DataFrame({"p": [1, 2, 3], "q": [4, 5, 6]})
c2 = pd.DataFrame({"p": [7, 8], "r": [9, 10]})
out = pd.concat([c1, c2], axis=0, ignore_index=True)
```

What are `out.shape` and `out.isna().sum().sum()`?

- [ ] **A.** Shape `(5, 3)` with `5` `NaN` values
- [ ] **B.** Shape `(5, 3)` with `4` `NaN` values
- [ ] **C.** Shape `(5, 4)` with `10` `NaN` values
- [ ] **D.** Shape `(3, 3)` with `2` `NaN` values

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `3 + 2 = 5` rows and union of columns `['p', 'q', 'r']` (`3` columns) → shape `(5, 3)`. The `2` rows from `c2` lack `'q'` (`2` `NaN`s) and the `3` rows from `c1` lack `'r'` (`3` `NaN`s), totaling `2 + 3 = 5` `NaN` values.
- **Option B (Incorrect):** `c1` has `3` rows missing `'r'`, not `2`, so `2 + 3 = 5` `NaN`s.
- **Option C (Incorrect):** Column `'p'` is shared by both DataFrames, so there are `3` columns, not `4`.
- **Option D (Incorrect):** `axis=0` stacks all `5` rows vertically.

</details>

---

### 13. Question

```python
d1 = pd.DataFrame({"a": [1, 2, 3]}, index=[0, 2, 4])
d2 = pd.DataFrame({"b": [10, 20, 30]}, index=[2, 4, 6])
out = pd.concat([d1, d2], axis=1)
```

Select every true statement about `out`.

- [ ] **A.** `out.shape` is `(4, 2)`
- [ ] **B.** `out.isna().sum().sum()` equals `2`
- [ ] **C.** `out.loc[0, "b"]` is `NaN` and `out.loc[6, "a"]` is `NaN`
- [ ] **D.** `out.sum().sum()` equals `66`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Union of indices `{0, 2, 4, 6}` gives `4` rows across columns `['a', 'b']`, so shape is `(4, 2)`.
- **Option B (Correct):** Index `0` is absent from `d2` (`1` `NaN` in `'b'`), and index `6` is absent from `d1` (`1` `NaN` in `'a'`), totaling `2` `NaN`s.
- **Option C (Correct):** Index `0` has `a=1.0, b=NaN` and index `6` has `a=NaN, b=30.0`.
- **Option D (Correct):** Column sums skip `NaN`: `sum(a) = 1 + 2 + 3 = 6`, `sum(b) = 10 + 20 + 30 = 60`, and `6 + 60 = 66.0`.

</details>

---

### 14. Question

```python
pt = df.pivot_table(index="department", columns="rating", values="salary", aggfunc="mean")
```

Using `df` (3 departments: `Finance, HR, Tech`; 3 ratings: `3, 4, 5`; where observed pairs are `(Finance, 4)`, `(HR, 3)`, `(HR, 4)`, `(Tech, 4)`, `(Tech, 5)`), what are `pt.shape` and `pt.isna().sum().sum()`?

- [ ] **A.** Shape `(3, 3)` with `4` `NaN` cells
- [ ] **B.** Shape `(3, 3)` with `3` `NaN` cells
- [ ] **C.** Shape `(6, 3)` with `4` `NaN` cells
- [ ] **D.** Shape `(3, 3)` with `0` `NaN` cells

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `3` departments × `3` ratings = `9` total cells (`shape = (3, 3)`). Since only `5` unique `(department, rating)` pairs exist in `df`, `9 - 5 = 4` cells are `NaN`: `(Finance, 3)`, `(Finance, 5)`, `(HR, 5)`, and `(Tech, 3)`.
- **Option B (Incorrect):** Out of 9 cells, 5 are populated, leaving `9 - 5 = 4` `NaN` cells, not `3`.
- **Option C (Incorrect):** `pivot_table` aggregates into unique `department` rows (`3`), not `6`.
- **Option D (Incorrect):** Missing combinations default to `NaN`, not `0` (unless `fill_value=0` is passed).

</details>

---

### 15. Question

```python
spread_sum = (df.groupby("department")["salary"].max() - df.groupby("department")["salary"].min()).sum()
```

Using `df` (`HR: [52000, 48000]`, `Tech: [85000, 91000, 88000]`, `Finance: [73000]`), what is `spread_sum`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10000`

#### Explanations:
1. `Finance` range: `73000 - 73000 = 0`.
2. `HR` range: `52000 - 48000 = 4000`.
3. `Tech` range: `91000 - 85000 = 6000`.
4. Total sum of spreads: `0 + 4000 + 6000 = 10000`.

</details>

---

### 16. Question

```python
orders = pd.DataFrame({
    "order_id": ["O1001", "O1002", "O1003", "O1004", "O1005"],
    "cust_id":  ["C01", "C03", "C01", "C99", "C02"],
    "amount":   [5000, 3200, 1800, 9000, 4500],
    "status":   ["completed", "completed", "cancelled", "completed", "completed"]
})
res = orders.groupby("status")["amount"].agg(["count", "sum", "mean"])
```

What is the `"mean"` value for `"completed"` orders minus the `"mean"` value for `"cancelled"` orders (`res.loc["completed", "mean"] - res.loc["cancelled", "mean"]`)?

- [ ] **A.** `3625.0`
- [ ] **B.** `5425.0`
- [ ] **C.** `2900.0`
- [ ] **D.** `3150.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"completed"` orders (`O1001, O1002, O1004, O1005`) sum to `5000 + 3200 + 9000 + 4500 = 21700` across `4` orders, so `mean = 21700 ÷ 4 = 5425.0`. `"cancelled"` (`O1003`) has `1` order with `mean = 1800.0`. Difference = `5425.0 - 1800.0 = 3625.0`.
- **Option B (Incorrect):** `5425.0` is the `"completed"` mean alone without subtracting `1800.0`.
- **Option C (Incorrect):** Dividing `21700` by `5` gives `4340`, not `5425`.
- **Option D (Incorrect):** Miscomputing `(5000 + 3200 + 4500) ÷ 3` forgets `O1004` (`9000`).

</details>

---

### 17. Question

```python
# df2 rows 0-5: 4 non-nulls each
# row 6 (smith): 1 non-null (name)
# row 7 (klassen): 3 non-nulls (name, dept, rating)
# row 8 (Aurora): 3 non-nulls (name, dept, salary)
# row 9 (Franklin): 3 non-nulls (name, salary, rating)
# row 10: 0 non-nulls
r1 = len(df2.dropna(thresh=3))
r2 = len(df2.dropna(thresh=4))
```

What are the values of `r1` and `r2`?

- [ ] **A.** `r1 = 9`, `r2 = 6`
- [ ] **B.** `r1 = 10`, `r2 = 6`
- [ ] **C.** `r1 = 6`, `r2 = 5`
- [ ] **D.** `r1 = 2`, `r2 = 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `thresh=3` keeps every row with `≥ 3` non-null values (rows `0`–`5` and `7`–`9` = `9` rows; only rows `6` and `10` are dropped). `thresh=4` requires all `4` columns to be non-null (equivalent to `how="any"` on a 4-column DataFrame), keeping `6` rows (`0`–`5`).
- **Option B (Incorrect):** Row `6` (`smith`) has only `1` non-null cell, so it is dropped under `thresh=3`.
- **Option C (Incorrect):** Rows `7, 8, 9` each have `3` non-nulls, so they pass `thresh=3`.
- **Option D (Incorrect):** `thresh` counts required *non-null* values to keep, not *null* values.

</details>

---

### 18. Question

```python
f_med = df2.fillna(df2.median(numeric_only=True))
total_sal = f_med["salary"].sum()
```

Recall that `df2["salary"]` has 8 non-null values summing to `561000` with median `73500.0`, plus `3` `NaN`s. What is `total_sal`?

- [ ] **A.** `781500.0`
- [ ] **B.** `798000.0`
- [ ] **C.** `561000.0`
- [ ] **D.** `708000.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each of the `3` `NaN` values in `df2["salary"]` is filled with `df2["salary"].median() = 73500.0`. Thus `total_sal = 561000 + 3 × 73500 = 561000 + 220500 = 781500.0`.
- **Option B (Incorrect):** `798000.0` (`561000 + 3 × 79000`) uses `df["salary"].median()`, not `df2["salary"].median()`.
- **Option C (Incorrect):** `561000.0` is the sum before filling `NaN`s.
- **Option D (Incorrect):** `708000.0` fills with `49000` instead of `73500`.

</details>

---

### 19. Question

```python
# df["rating"] = [4, 5, 5, 3, 4, 4]
bonus = df["rating"].map({5: 5000, 4: 2000, 3: 500})
print(bonus.sum())
```

What does `print(bonus.sum())` output?

- [ ] **A.** `16500`
- [ ] **B.** `15000`
- [ ] **C.** `18500`
- [ ] **D.** `14500`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Ratings `[4, 5, 5, 3, 4, 4]` map to bonuses `[2000, 5000, 5000, 500, 2000, 2000]`. Summing: `(2 × 5000) + (3 × 2000) + (1 × 500) = 10000 + 6000 + 500 = 16500`.
- **Option B (Incorrect):** Misses `500` or miscounts a rating `4` as `3`.
- **Option C (Incorrect):** Overcounts by `2000`.
- **Option D (Incorrect):** Uses `2` rating-`4` employees instead of `3`.

</details>

---

### 20. Question

```python
df4 = pd.DataFrame({
    "name":       ["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 85000, None, 73000, 91000],
    "rating":     [4, 5, 5, 3, None, 4]
})
ans = df4.drop_duplicates(keep=False)["salary"].sum()
```

What is the exact value of `ans`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `216000`

#### Explanations:
1. `keep=False` removes *both* duplicate `"Bob"` rows (indices `1` and `2`), keeping indices `0` (`Alice: 52000`), `3` (`Diana: NaN`), `4` (`Eve: 73000`), and `5` (`Frank: 91000`).
2. Summing non-null salaries: `52000 + 73000 + 91000 = 216000`.

</details>

---

### 21. Question

```python
mg = df.groupby(["department", "rating"]).agg(
    cnt=("name", "count"),
    tot=("salary", "sum")
)
```

Select every true numerical fact about the multi-level grouped DataFrame `mg`.

- [ ] **A.** `len(mg)` equals `5`
- [ ] **B.** `mg["tot"].max()` equals `176000` (for `('Tech', 5)`)
- [ ] **C.** `mg["cnt"].sum()` equals `6`
- [ ] **D.** `mg.loc[("HR", 4), "tot"]` equals `100000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** There are `5` observed `(department, rating)` pairs: `('Finance', 4)`, `('HR', 3)`, `('HR', 4)`, `('Tech', 4)`, `('Tech', 5)`.
- **Option B (Correct):** `('Tech', 5)` combines Bob (`85000`) and Charlie (`91000`), giving `176000`, the largest group sum.
- **Option C (Correct):** All `6` employees are counted across the `5` groups (`1 + 1 + 1 + 1 + 2 = 6`).
- **Option D (Incorrect):** `('HR', 4)` contains only Alice (`52000`); Diana (`48000`) has rating `3`, so `mg.loc[("HR", 4), "tot"] = 52000`, not `100000`.

</details>

---

### 22. Question

```python
pt = df.pivot_table(
    index="department", columns="rating", values="salary",
    aggfunc="mean", fill_value=0, margins=True
)
```

What are `pt.shape`, `pt.loc["Tech", "All"]`, and `round(pt.loc["All", "All"], 2)`?

- [ ] **A.** Shape `(4, 4)`, `pt.loc["Tech", "All"] = 88000.0`, `pt.loc["All", "All"] = 72833.33`
- [ ] **B.** Shape `(4, 4)`, `pt.loc["Tech", "All"] = 88000.0`, `pt.loc["All", "All"] = 70333.33`
- [ ] **C.** Shape `(3, 3)`, `pt.loc["Tech", "All"] = 88000.0`, `pt.loc["All", "All"] = 72833.33`
- [ ] **D.** Shape `(4, 4)`, `pt.loc["Tech", "All"] = 89500.0`, `pt.loc["All", "All"] = 72833.33`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `margins=True` adds an `'All'` row and `'All'` column, making `shape = (4, 4)`. `Tech` overall mean is `(85000 + 91000 + 88000) ÷ 3 = 88000.0`. `pt.loc["All", "All"]` computes the grand mean across all 6 observations: `437000 ÷ 6 = 72833.3333... ≈ 72833.33`.
- **Option B (Incorrect):** `70333.33` is the unweighted mean of the 3 department means, whereas `margins=True` computes the true grand mean across all 6 rows.
- **Option C (Incorrect):** `margins=True` expands the shape from `(3, 3)` to `(4, 4)`.
- **Option D (Incorrect):** `89500.0` is the mean of `88000` (rating 4) and `91000` (rating 5); the true `Tech` mean includes Bob (`85000`) and equals `88000.0`.

</details>

---

### 23. Question

```python
g_mean = df.groupby("department")["salary"].transform("mean")
above_mask = df["salary"] > g_mean
print(above_mask.sum(), df.loc[above_mask, "salary"].sum())
```

Using `df`, what two integers are printed by `print(above_mask.sum(), df.loc[above_mask, "salary"].sum())`?

- [ ] **A.** `2 143000`
- [ ] **B.** `3 216000`
- [ ] **C.** `3 231000`
- [ ] **D.** `2 179000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Department means are `HR: 50000`, `Tech: 88000`, `Finance: 73000`. Checking `salary > g_mean` for each row:
  - Alice (`52000 > 50000`): `True`
  - Bob (`85000 > 88000`): `False`
  - Charlie (`91000 > 88000`): `True`
  - Diana (`48000 > 50000`): `False`
  - Eve (`73000 > 73000`): `False` (strict `>`)
  - Frank (`88000 > 88000`): `False` (strict `>`)
  Count = `2`; sum = `52000 + 91000 = 143000`.
- **Option B (Incorrect):** Uses `>=` for Eve or Frank incorrectly (with `>=`, 4 employees would match).
- **Option C (Incorrect):** `88000 > 88000` is `False`, so Frank is not included.
- **Option D (Incorrect):** `179000` adds `88000 + 91000` instead of `52000 + 91000`.

</details>

---

### 24. Question

```python
spread = df.groupby("department")["salary"].apply(lambda s: s.max() - s.min())
print(round(spread.mean(), 2))
```

What does `print(round(spread.mean(), 2))` output?

- [ ] **A.** `3333.33`
- [ ] **B.** `5000.00`
- [ ] **C.** `10000.00`
- [ ] **D.** `1666.67`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The spreads per department are `Finance: 0`, `HR: 4000`, `Tech: 6000`. Their mean across the 3 departments is `(0 + 4000 + 6000) ÷ 3 = 10000 ÷ 3 = 3333.3333... ≈ 3333.33`.
- **Option B (Incorrect):** `5000.00` divides `10000` by `2` instead of `3` (ignoring `Finance`).
- **Option C (Incorrect):** `10000.00` is `spread.sum()`, not `spread.mean()`.
- **Option D (Incorrect):** `1666.67` divides `10000` by `6` (number of employees) instead of `3` (number of groups).

</details>

---

### 25. Question

```python
d = df2.copy()
d["salary"] = d["salary"].fillna(d.groupby("department")["salary"].transform("mean"))
```

Trace `d` carefully (`df2` has 11 rows; row 7 `klassen` is in `HR` with `salary=NaN`; rows 6, 9, 10 have `department=NaN`). Select every true statement after this group-mean imputation.

- [ ] **A.** `d.loc[7, "salary"]` (`klassen`) becomes `50000.0` (the `HR` mean of Alice `52000` and Diana `48000`)
- [ ] **B.** `d["salary"].isna().sum()` drops from `3` to `2` (rows `6` and `10` stay `NaN` because their `department` is `NaN`)
- [ ] **C.** `d["salary"].sum()` becomes `611000.0` (`561000 + 50000`)
- [ ] **D.** `d["salary"].isna().sum()` becomes `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `groupby("department")["salary"].transform("mean")` returns `50000.0` for all `HR` rows, filling `klassen`'s missing salary with `50000.0`.
- **Option B (Correct):** Because `groupby("department")` uses `dropna=True` by default, `transform("mean")` outputs `NaN` wherever `department` is `NaN` (rows `6`, `9`, `10`). Row `9` already had `50000.0`, while rows `6` and `10` remain `NaN`, leaving `2` `NaN`s in `"salary"`.
- **Option C (Correct):** Original sum `561000.0` + `klassen`'s imputed `50000.0` = `611000.0`.
- **Option D (Incorrect):** Rows `6` and `10` still have `NaN` in `"salary"`.

</details>

---
### 26. Question

```python
raw_tech = df4.groupby("department")["salary"].sum()["Tech"]
dedup_tech = df4.drop_duplicates().groupby("department")["salary"].sum()["Tech"]
diff = raw_tech - dedup_tech
```

Using `df4` (where `"Bob"` in `"Tech"` with `salary=85000` appears twice, and `"Frank"` in `"Tech"` has `salary=91000`), what is `diff`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `85000`

#### Explanations:
1. Before deduplication (`raw_tech`): `85000 + 85000 + 91000 = 261000.0`.
2. After `drop_duplicates()` (`dedup_tech`): `85000 + 91000 = 176000.0`.
3. `diff = 261000 - 176000 = 85000` (the duplicate `"Bob"` salary).

</details>

---

### 27. Question

```python
# df4["rating"] = [4, 5, 5, 3, None, 4]
r_raw = df4["rating"].mean()
r_zero = df4["rating"].fillna(0).mean()
```

How much higher is `r_raw` than `r_zero` (`r_raw - r_zero`, rounded to 2 decimal places)?

- [ ] **A.** `0.70`
- [ ] **B.** `0.50`
- [ ] **C.** `0.84`
- [ ] **D.** `0.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `r_raw` skips `None` (Eve), averaging `5` values: `(4 + 5 + 5 + 3 + 4) ÷ 5 = 21 ÷ 5 = 4.20`. `r_zero` replaces `None` with `0`, averaging `6` values: `21 ÷ 6 = 3.50`. Difference: `4.20 - 3.50 = 0.70`.
- **Option B (Incorrect):** `21 ÷ 6 = 3.50`, and `4.20 - 3.50 = 0.70`, not `0.50`.
- **Option C (Incorrect):** `0.84` uses an incorrect denominator or sum.
- **Option D (Incorrect):** Filling `NaN` with `0` increases the denominator from `5` to `6`, lowering the mean.

</details>

---

### 28. Question

```python
m_in = orders.merge(customers, on="cust_id", how="inner")
m_out = orders.merge(customers, on="cust_id", how="outer")
```

Select every true quantitative comparison between `m_in` and `m_out`.

- [ ] **A.** `m_out` has `2` more rows than `m_in` (`6` vs `4`)
- [ ] **B.** `m_in.isna().sum().sum()` is `0`, whereas `m_out.isna().sum().sum()` is `5`
- [ ] **C.** `m_out["amount"].sum() - m_in["amount"].sum()` equals `9000`
- [ ] **D.** `m_out` has `1` more column than `m_in`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `m_in` has `4` matched rows (`C01, C01, C02, C03`), while `m_out` adds `C99` and `C04` for `6` rows (`6 - 4 = 2`).
- **Option B (Correct):** `m_in` has `0` `NaN`s; `m_out` has `2` `NaN`s on `C99` (`name`, `city`) + `3` `NaN`s on `C04` (`order_id`, `amount`, `status`) = `5` `NaN`s.
- **Option C (Correct):** `m_out` includes `O1004` (`C99`, `amount=9000`), while `C04` has `amount=NaN` (skipped in `.sum()`), so `23500 - 14500 = 9000`.
- **Option D (Incorrect):** Both DataFrames have the exact same `6` columns (`order_id, cust_id, amount, status, name, city`).

</details>

---

### 29. Question

```python
c_left = customers.merge(orders, on="cust_id", how="left").groupby("city").agg(
    n_cust=("cust_id", "nunique"),
    n_orders=("order_id", "count"),
    rev=("amount", "sum")
)
```

Which values appear in `c_left` for `"Delhi"`, `"Mumbai"`, and `"Pune"`?

- [ ] **A.** `"Delhi": n_cust=1, n_orders=0, rev=0.0`; `"Mumbai": n_cust=2, n_orders=3, rev=10000.0`; `"Pune": n_cust=1, n_orders=1, rev=4500.0`
- [ ] **B.** `"Delhi": n_cust=1, n_orders=1, rev=0.0`; `"Mumbai": n_cust=2, n_orders=3, rev=10000.0`; `"Pune": n_cust=1, n_orders=1, rev=4500.0`
- [ ] **C.** `"Mumbai": n_cust=2, n_orders=2, rev=8200.0`; `"Pune": n_cust=1, n_orders=1, rev=4500.0` (`"Delhi"` omitted)
- [ ] **D.** `"Delhi": n_cust=0, n_orders=0, rev=0.0`; `"Mumbai": n_cust=3, n_orders=3, rev=10000.0`; `"Pune": n_cust=1, n_orders=1, rev=4500.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Delhi` has `1` customer (`C04`) with `order_id=NaN`, so `nunique("cust_id")=1`, `count("order_id")=0`, `sum("amount")=0.0`. `Mumbai` has `2` customers (`C01, C03`) with `3` orders (`O1001, O1002, O1003`) totaling `5000+3200+1800 = 10000.0`. `Pune` has `1` customer (`C02`) with `1` order (`4500.0`).
- **Option B (Incorrect):** `count("order_id")` skips `NaN`, so `Delhi` has `n_orders=0`, not `1`.
- **Option C (Incorrect):** `customers` is on the left, so `Delhi` (`C04`) is preserved; also `cancelled` order `O1003` was not filtered out (`5000+3200+1800=10000`).
- **Option D (Incorrect):** `Mumbai` has `2` unique customers (`C01, C03`), not `3`.

</details>

---

### 30. Question

```python
pt = orders.merge(customers, on="cust_id", how="left").pivot_table(
    index="city", columns="status", values="amount",
    aggfunc="sum", fill_value=0, margins=True
)
```

Why does `pt.loc["All", "All"]` equal `14500` instead of `23500` (the total of `orders["amount"]`)?

- [ ] **A.** Because `pivot_table` drops rows where the index (`city`) is `NaN` (`O1004` with `cust_id="C99"`, `amount=9000`), leaving `23500 - 9000 = 14500`
- [ ] **B.** Because `pivot_table` automatically drops `"cancelled"` orders (`1800`)
- [ ] **C.** Because `fill_value=0` subtracts `9000` from the margin total
- [ ] **D.** Because `how="left"` drops `O1004` before `pivot_table` runs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `pivot_table` defaults to `dropna=True`, excluding rows where the grouping key (`city`) is `NaN`. Since `O1004` (`C99`, `9000`) has `city=NaN`, it is excluded, leaving `Mumbai (10000) + Pune (4500) = 14500`.
- **Option B (Incorrect):** `"cancelled"` is a valid column (`1800`) included in `pt.loc["All", "All"]`.
- **Option C (Incorrect):** `fill_value=0` only replaces empty `(city, status)` cells like `(Pune, cancelled)`.
- **Option D (Incorrect):** `how="left"` keeps `O1004`; it is `pivot_table`'s grouping on `city` that drops `city=NaN`.

</details>

---

### 31. Question

```python
q1 = pd.DataFrame({"prod": ["A", "B"], "rev": [100, 200]})
q2 = pd.DataFrame({"prod": ["A", "C"], "rev": [150, 250]})
q3 = pd.DataFrame({"prod": ["B", "C"], "rev": [300, 100]})
cat = pd.concat([q1, q2, q3], keys=["Q1", "Q2", "Q3"])
```

Select every true statement about `cat`.

- [ ] **A.** `cat.shape` is `(6, 2)`
- [ ] **B.** `cat.loc["Q2", "rev"].sum()` equals `400`
- [ ] **C.** `cat.groupby("prod")["rev"].sum().to_dict()` equals `{'A': 250, 'B': 500, 'C': 350}`
- [ ] **D.** `cat.index.nlevels` equals `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Three 2-row DataFrames stacked vertically give `6` rows and `2` columns (`prod`, `rev`).
- **Option B (Correct):** `Q2` rows have `rev = [150, 250]`, summing to `400`.
- **Option C (Correct):** `A = 100 + 150 = 250`, `B = 200 + 300 = 500`, `C = 250 + 100 = 350`.
- **Option D (Incorrect):** Passing `keys=["Q1", "Q2", "Q3"]` creates a 2-level `MultiIndex` (`nlevels = 2`).

</details>

---

### 32. Question

```python
p1 = pd.DataFrame({"id": [1, 2, 3], "price": [100, 200, 300]})
p2 = pd.DataFrame({"id": [2, 3, 4], "price": [120, 250, 400]})
pm = pd.merge(p1, p2, on="id", how="outer").fillna(0)
pm["diff"] = pm["price_y"] - pm["price_x"]
```

What is `pm["diff"].sum()`?

- [ ] **A.** `170.0`
- [ ] **B.** `-170.0`
- [ ] **C.** `270.0`
- [ ] **D.** `70.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Across `id = 1, 2, 3, 4`, `(price_x, price_y)` pairs after `.fillna(0)` are:
  - `id=1`: `0 - 100 = -100`
  - `id=2`: `120 - 200 = -80`
  - `id=3`: `250 - 300 = -50`
  - `id=4`: `400 - 0 = +400`
  Total: `-100 - 80 - 50 + 400 = 170.0`.
- **Option B (Incorrect):** Reverses the sign (`price_x - price_y = -170.0`).
- **Option C (Incorrect):** Omits `id=1` (`-100`).
- **Option D (Incorrect):** Miscomputes arithmetic.

</details>

---

### 33. Question

```python
gf = df.groupby("department").filter(lambda g: len(g) >= 2)
ans = gf["salary"].sum()
```

Using `df` (`HR`: 2 rows summing to `100000`, `Tech`: 3 rows summing to `264000`, `Finance`: 1 row of `73000`), what is `ans`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `364000`

#### Explanations:
1. Only groups with `len(g) >= 2` are kept: `"HR"` (`2` rows) and `"Tech"` (`3` rows). `"Finance"` (`1` row) is filtered out.
2. `gf` contains `5` rows (`HR` + `Tech`), and `gf["salary"].sum() = 100000 + 264000 = 364000`.

</details>

---

### 34. Question

```python
d = df2.copy()
d.loc[6, "salary"] = 1
d_f = d.fillna({"salary": 0, "rating": 3})
```

Compare `d_f["salary"].sum()` and `d_f["rating"].sum()` against the original `df2` (`8` non-null salaries summing to `561000`, `8` non-null ratings summing to `32`, `3` `NaN`s in each).

- [ ] **A.** `d_f["salary"].sum() = 561001.0`, `d_f["rating"].sum() = 41.0`
- [ ] **B.** `d_f["salary"].sum() = 561000.0`, `d_f["rating"].sum() = 41.0`
- [ ] **C.** `d_f["salary"].sum() = 561001.0`, `d_f["rating"].sum() = 32.0`
- [ ] **D.** `d_f["salary"].sum() = 561003.0`, `d_f["rating"].sum() = 41.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `d.loc[6, "salary"] = 1` replaces row 6's `NaN` with `1.0`. Then `fillna({"salary": 0, "rating": 3})` sets rows 7 and 10's `salary` to `0.0` (total salary = `561000 + 1 + 0 + 0 = 561001.0`) and fills the 3 `NaN`s in `rating` with `3` (`32 + 3 × 3 = 41.0`).
- **Option B (Incorrect):** Misses the `1` assigned at row 6.
- **Option C (Incorrect):** Fails to add the `9` from filling the 3 missing `rating` cells with `3`.
- **Option D (Incorrect):** Row 7 and row 10 get `0`, not `1`, so total salary is `561001.0`, not `561003.0`.

</details>

---

### 35. Question

```python
x1 = pd.DataFrame({"a": [10, 20, 30]}, index=["r1", "r2", "r3"])
x2 = pd.DataFrame({"b": [1, 2, 3]}, index=["r2", "r3", "r4"])
n_nan_outer = pd.concat([x1, x2], axis=1).isna().sum().sum()
sum_inner = pd.concat([x1, x2], axis=1, join="inner").sum().sum()
```

What are `n_nan_outer` and `sum_inner`?

- [ ] **A.** `n_nan_outer = 2`, `sum_inner = 53`
- [ ] **B.** `n_nan_outer = 2`, `sum_inner = 66`
- [ ] **C.** `n_nan_outer = 4`, `sum_inner = 53`
- [ ] **D.** `n_nan_outer = 0`, `sum_inner = 50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Under `axis=1, join="outer"`, indices are `['r1', 'r2', 'r3', 'r4']`; `'r1'` lacks `'b'` (`1` `NaN`) and `'r4'` lacks `'a'` (`1` `NaN`), so `n_nan_outer = 2`. Under `join="inner"`, only shared indices `['r2', 'r3']` remain (`a=[20, 30]`, `b=[1, 2]`), summing to `20 + 30 + 1 + 2 = 53`.
- **Option B (Incorrect):** `66` is the sum of the `outer` join (`10+20+30+1+2+3`), not `inner`.
- **Option C (Incorrect):** Only 2 cells (`('r1', 'b')` and `('r4', 'a')`) are `NaN` in `outer`.
- **Option D (Incorrect):** `sum_inner` includes `b`'s values `1 + 2 = 3`, giving `53`, not `50`.

</details>

---

### 36. Question

```python
p = (
    df2.dropna(subset=["name", "department"])
       .fillna({"salary": 50000, "rating": 4})
       .groupby("department")["salary"].mean()
)
```

Trace the pipeline on `df2` (`11` rows). What dictionary does `p.to_dict()` produce?

- [ ] **A.** `{'Finance': 73500.0, 'HR': 50000.0, 'Tech': 88000.0}`
- [ ] **B.** `{'Finance': 73500.0, 'HR': 49333.33, 'Tech': 88000.0}`
- [ ] **C.** `{'Finance': 73000.0, 'HR': 50000.0, 'Tech': 88000.0}`
- [ ] **D.** `{'Finance': 73500.0, 'HR': 52000.0, 'Tech': 88000.0}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `dropna(subset=["name", "department"])` removes rows `6, 9, 10`, leaving `8` rows:
  - `Finance`: Eve (`73000`) and Aurora (`74000`) → mean = `73500.0`.
  - `HR`: Alice (`52000`), Diana (`48000`), and klassen (filled with `50000`) → mean = `(52000 + 48000 + 50000) ÷ 3 = 150000 ÷ 3 = 50000.0`.
  - `Tech`: Bob (`85000`), Charlie (`91000`), Frank (`88000`) → mean = `88000.0`.
- **Option B (Incorrect):** `150000 ÷ 3 = 50000.0`, not `49333.33`.
- **Option C (Incorrect):** Aurora (`74000`) has valid `name` and `department`, so she stays in `Finance`.
- **Option D (Incorrect):** `HR` includes Diana (`48000`) and klassen (`50000`).

</details>

---

### 37. Question

```python
valid = df2.dropna(subset=["department", "salary"])
idx = valid.groupby("department")["salary"].idxmax()
print(list(df2.loc[idx, "name"]), df2.loc[idx, "salary"].sum())
```

Trace the code above on `df2`. What are the exact printed `name` list and salary sum?

- [ ] **A.** `['Aurora', 'Alice', 'Charlie']` and `217000.0`
- [ ] **B.** `['Eve', 'Alice', 'Charlie']` and `216000.0`
- [ ] **C.** `['Aurora', 'klassen', 'Charlie']` and `217000.0`
- [ ] **D.** `['Alice', 'Aurora', 'Charlie']` and `217000.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `valid`, `Finance` max is Aurora (`74000`, index `8`, beating Eve's `73000`), `HR` max is Alice (`52000`, index `0`, beating Diana's `48000`), and `Tech` max is Charlie (`91000`, index `2`). `groupby()` sorts keys alphabetically (`Finance, HR, Tech`), yielding `['Aurora', 'Alice', 'Charlie']` and `74000 + 52000 + 91000 = 217000.0`.
- **Option B (Incorrect):** Eve (`73000`) has a lower salary than Aurora (`74000`).
- **Option C (Incorrect):** `klassen` has `salary = NaN` and was dropped in `valid`.
- **Option D (Incorrect):** Alphabetical group order puts `Finance` (`Aurora`) before `HR` (`Alice`).

</details>

---

### 38. Question

```python
p = (
    orders.merge(customers, on="cust_id", how="left")
          .fillna({"city": "Unknown"})
          .groupby("city")["amount"].sum()
          .reset_index()
)
```

Select every true statement about `p`.

- [ ] **A.** `p.shape` is `(3, 2)`
- [ ] **B.** `p.set_index("city")["amount"].to_dict()` equals `{'Mumbai': 10000, 'Pune': 4500, 'Unknown': 9000}`
- [ ] **C.** `p["amount"].sum()` equals `23500`
- [ ] **D.** `"Delhi"` is present in `p["city"]` with `amount = 0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Three cities appear after `fillna`: `'Mumbai'`, `'Pune'`, and `'Unknown'` (`O1004`), with 2 columns (`'city'`, `'amount'`).
- **Option B (Correct):** `Mumbai` = `5000 + 3200 + 1800 = 10000`; `Pune` = `4500`; `Unknown` = `9000`.
- **Option C (Correct):** All 5 orders from `orders` are preserved (`10000 + 4500 + 9000 = 23500`).
- **Option D (Incorrect):** `C04` (`Delhi`) has no rows in `orders` and is excluded by `orders.merge(customers, how="left")`.

</details>

---

### 39. Question

```python
p = (
    df4.drop_duplicates()
       .fillna({"salary": 60000, "rating": 3})
       .groupby("department")
       .agg(n=("name", "count"), tot_sal=("salary", "sum"))
)
```

Trace `df4` through this 3-step pipeline. What is `p["tot_sal"].sum()` and what is `p.loc["HR", "tot_sal"]`?

- [ ] **A.** `p["tot_sal"].sum() = 361000.0`, `p.loc["HR", "tot_sal"] = 112000.0`
- [ ] **B.** `p["tot_sal"].sum() = 446000.0`, `p.loc["HR", "tot_sal"] = 112000.0`
- [ ] **C.** `p["tot_sal"].sum() = 361000.0`, `p.loc["HR", "tot_sal"] = 52000.0`
- [ ] **D.** `p["tot_sal"].sum() = 301000.0`, `p.loc["HR", "tot_sal"] = 52000.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `drop_duplicates()` keeps `5` rows (`Alice: HR/52000`, `Bob: Tech/85000`, `Diana: HR/NaN`, `Eve: Finance/73000`, `Frank: Tech/91000`). `fillna` sets Diana's salary to `60000.0`. Thus `Finance = 73000`, `HR = 52000 + 60000 = 112000.0`, `Tech = 85000 + 91000 = 176000.0`, and `73000 + 112000 + 176000 = 361000.0`.
- **Option B (Incorrect):** `446000.0` fails to drop the duplicate `Bob` (`85000`).
- **Option C (Incorrect):** `52000.0` forgets Diana's imputed `60000.0`.
- **Option D (Incorrect):** `301000.0` is the sum before `fillna({"salary": 60000})`.

</details>

---

### 40. Question

```python
p = customers.set_index("cust_id").join(orders.set_index("cust_id"), how="right")
print(p.shape, list(p.index), p.isna().sum().sum())
```

Trace the right `.join()` above. Which option matches the exact printed output?

- [ ] **A.** `(5, 5) ['C01', 'C03', 'C01', 'C99', 'C02'] 2`
- [ ] **B.** `(5, 6) ['C01', 'C03', 'C01', 'C99', 'C02'] 2`
- [ ] **C.** `(5, 5) ['C01', 'C01', 'C02', 'C03', 'C04'] 3`
- [ ] **D.** `(4, 5) ['C01', 'C01', 'C02', 'C03'] 0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** With `how="right"`, `orders.set_index("cust_id")` dictates the rows and index order `['C01', 'C03', 'C01', 'C99', 'C02']` (`5` rows). Because `cust_id` is the index, there are `5` data columns (`name, city, order_id, amount, status`) → shape `(5, 5)`. Only `'C99'` lacks `name` and `city`, giving `2` `NaN`s.
- **Option B (Incorrect):** `cust_id` is in the index, not a column, so there are `5` columns, not `6`.
- **Option C (Incorrect):** `C04` is in `customers` (left), so it is dropped by `how="right"`.
- **Option D (Incorrect):** `(4, 5)` with `0` `NaN`s is the `inner` join, not `right`.

</details>

---

### 41. Question

```python
p = pd.concat([df, df4.drop_duplicates()], ignore_index=True)
print(p.shape, p.duplicated().sum())
```

Look closely at `df` (Alice/52k/4, Bob/85k/5, Charlie/91k/5, Diana/48k/3, Eve/73k/4, Frank/88k/4) and `df4.drop_duplicates()` (Alice/52k/4, Bob/85k/5, Diana/NaN/3, Eve/73k/NaN, Frank/91k/4). What does `print(p.shape, p.duplicated().sum())` output?

- [ ] **A.** `(11, 4) 2`
- [ ] **B.** `(11, 4) 5`
- [ ] **C.** `(11, 4) 1`
- [ ] **D.** `(12, 4) 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `df` has `6` rows and `df4.drop_duplicates()` has `5` rows → `6 + 5 = 11` rows, `4` columns. Comparing `df` and `df4.drop_duplicates()`: only `Alice` (`HR, 52000.0, 4.0`) and `Bob` (`Tech, 85000.0, 5.0`) are identical across all 4 columns (`Diana` has `NaN` salary, `Eve` has `NaN` rating, `Frank` has `91000` vs `88000`). So `duplicated().sum()` equals `2`.
- **Option B (Incorrect):** `Diana`, `Eve`, and `Frank` differ between `df` and `df4`, so they are not duplicates.
- **Option C (Incorrect):** Both `Alice` and `Bob` match identically across all 4 columns (`2` duplicates, not `1`).
- **Option D (Incorrect):** `df4.drop_duplicates()` has `5` rows, so total rows = `6 + 5 = 11`, not `12`.

</details>

---

### 42. Question

```python
weighted_sum = df.groupby("department").apply(lambda g: (g["salary"] * g["rating"]).sum())
print(weighted_sum.sum())
```

Using `df` (`Alice: 52000×4`, `Bob: 85000×5`, `Charlie: 91000×5`, `Diana: 48000×3`, `Eve: 73000×4`, `Frank: 88000×4`), what is `weighted_sum.sum()`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1876000`

#### Explanations:
Compute `salary × rating` per employee and group:
- `Finance`: `73000 × 4 = 292000`
- `HR`: `(52000 × 4) + (48000 × 3) = 208000 + 144000 = 352000`
- `Tech`: `(85000 × 5) + (91000 × 5) + (88000 × 4) = 425000 + 455000 + 352000 = 1232000`
Grand total: `292000 + 352000 + 1232000 = 1876000`.

</details>

---

### 43. Question

```python
df_q1 = pd.DataFrame({"product": ["A", "B"], "sales": [100, 200]})
df_q2 = pd.DataFrame({"product": ["A", "C"], "sales": [300, 400]})
df_q3 = pd.DataFrame({"product": ["A", "B", "D"], "sales": [50, 150, 500]})
p = pd.concat([df_q1, df_q2, df_q3])
print(p.loc[0].shape, p.loc[0, "sales"].sum())
```

Trace `p.loc[0]` when `ignore_index=True` was omitted. What is printed?

- [ ] **A.** `(3, 2) 450`
- [ ] **B.** `(1, 2) 100`
- [ ] **C.** `(3, 2) 100`
- [ ] **D.** `(2, 2) 400`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without `ignore_index=True`, `p` has index `[0, 1, 0, 1, 0, 1, 2]`. Label `0` occurs `3` times (once in each quarter: `100`, `300`, `50`), so `p.loc[0]` is a `(3, 2)` DataFrame whose `"sales"` sum to `100 + 300 + 50 = 450`.
- **Option B (Incorrect):** `(1, 2) 100` would occur only if `ignore_index=True` were set (or using `.iloc[[0]]`).
- **Option C (Incorrect):** `p.loc[0, "sales"]` selects all 3 rows with label `0`, summing to `450`, not `100`.
- **Option D (Incorrect):** `df_q3` also starts at index `0` (`sales=50`), making 3 rows, not 2.

</details>

---

### 44. Question

```python
tiers = pd.DataFrame({"city": ["Mumbai", "Pune"], "tier": [1, 2]})
p = orders.merge(customers, on="cust_id", how="inner").merge(tiers, on="city", how="left")
```

Select every true statement about the chained 3-table merge `p`.

- [ ] **A.** `p.shape` is `(4, 7)`
- [ ] **B.** `p["tier"].isna().sum()` equals `0`
- [ ] **C.** `p.loc[p["tier"] == 1, "amount"].sum()` equals `10000`
- [ ] **D.** `C04` (`Delhi`) appears in `p` with `tier = NaN`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The first `inner` merge (`orders` × `customers`) yields `4` rows (`O1001, O1002, O1003, O1005`) and `6` columns; merging `tiers` on `city` adds the 7th column `"tier"`, giving shape `(4, 7)`.
- **Option B (Correct):** The 4 matched rows belong only to `"Mumbai"` (`tier=1`) and `"Pune"` (`tier=2`), both of which exist in `tiers`, so `0` `NaN`s occur.
- **Option C (Correct):** `"tier" == 1` corresponds to `"Mumbai"` (`O1001: 5000`, `O1002: 3200`, `O1003: 1800`), summing to `10000`.
- **Option D (Incorrect):** `C04` (`Delhi`) had no orders and was already removed in the initial `inner` merge.

</details>

---

### 45. Question

```python
p = df2.dropna(how="all")
print(p.shape, p.isna().sum().sum())
```

Starting from the 11-row `df2` (`10` total `NaN` cells, where row `10` is `NaN` across all `4` columns), what does `print(p.shape, p.isna().sum().sum())` output?

- [ ] **A.** `(10, 4) 6`
- [ ] **B.** `(10, 4) 10`
- [ ] **C.** `(6, 4) 0`
- [ ] **D.** `(10, 4) 7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `dropna(how="all")` drops only row `10` (which contained `4` `NaN`s), leaving `10` rows (`shape = (10, 4)`) and `10 - 4 = 6` remaining `NaN` cells (3 in row `6`, 1 in row `7`, 1 in row `8`, 1 in row `9`).
- **Option B (Incorrect):** Removing row `10` removes its `4` `NaN`s, reducing total `NaN`s from `10` to `6`.
- **Option C (Incorrect):** `(6, 4) 0` is the result of `dropna(how="any")`.
- **Option D (Incorrect):** `10 - 4 = 6`, not `7`.

</details>

---

### 46. Question

```python
p = df.groupby(["department", "rating"])["salary"].sum().unstack(fill_value=0)
```

Trace `p` on `df`. What are `p.shape` and the count of `0` entries `(p == 0).sum().sum()`?

- [ ] **A.** Shape `(3, 3)` with `4` zeros
- [ ] **B.** Shape `(3, 3)` with `3` zeros
- [ ] **C.** Shape `(5, 3)` with `4` zeros
- [ ] **D.** Shape `(3, 3)` with `0` zeros

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unstacking `"rating"` pivots the 3 unique ratings (`3, 4, 5`) into columns against the 3 departments (`Finance, HR, Tech`), giving shape `(3, 3)` (`9` cells). Since `5` `(department, rating)` combinations are observed in `df`, `9 - 5 = 4` cells were missing and filled with `0`.
- **Option B (Incorrect):** Only `5` pairs exist out of `9`, leaving `4` zero cells.
- **Option C (Incorrect):** `.unstack()` collapses the `5` MultiIndex rows into `3` `"department"` rows.
- **Option D (Incorrect):** `fill_value=0` explicitly fills the `4` empty cells with `0`.

</details>

---

### 47. Question

```python
d = df2.copy()
d["salary"] = d["salary"].ffill()
print(d["salary"].sum(), round(d.groupby("department")["salary"].mean()["HR"], 2))
```

Recall `df2` salaries: `[52000, 85000, 91000, 48000, 73000, 88000, NaN(smith), NaN(klassen, HR), 74000, 50000, NaN]`. What is printed?

- [ ] **A.** `787000.0 62666.67`
- [ ] **B.** `787000.0 50000.00`
- [ ] **C.** `737000.0 62666.67`
- [ ] **D.** `749000.0 62666.67`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Forward fill propagates `88000.0` (row `5`, Frank) into rows `6` (`smith`) and `7` (`klassen`, `HR`), and propagates `50000.0` (row `9`) into row `10`.
  - New total sum: `561000 + 88000 + 88000 + 50000 = 787000.0`.
  - `"HR"` salaries are now Alice (`52000`), Diana (`48000`), and klassen (`88000`) → mean = `(52000 + 48000 + 88000) ÷ 3 = 188000 ÷ 3 = 62666.67`.
- **Option B (Incorrect):** `50000.00` ignores `klassen`'s forward-filled `88000.0`.
- **Option C (Incorrect):** Row `10` receives `50000.0` via `.ffill()`, bringing `737000 + 50000 = 787000.0`.
- **Option D (Incorrect):** Mis-adds the 3 filled salaries.

</details>

---

### 48. Question

```python
c_ren = customers.rename(columns={"cust_id": "cid"})
p = pd.merge(orders, c_ren, left_on="cust_id", right_on="cid", how="outer")
print(p.shape, p.isna().sum().sum())
```

Notice why `left_on` and `right_on` behave subtly differently from `on=` in an `outer` merge! What does `print(p.shape, p.isna().sum().sum())` output?

- [ ] **A.** `(6, 7) 7`
- [ ] **B.** `(6, 6) 5`
- [ ] **C.** `(6, 7) 5`
- [ ] **D.** `(5, 7) 4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unlike `on="cust_id"` (which coalesces the key into 1 column), `left_on="cust_id", right_on="cid"` retains **both** `"cust_id"` and `"cid"`, producing `4 + 3 = 7` columns (`shape = (6, 7)`). Additionally, `"C99"` lacks `cid, name, city` (`3` `NaN`s) and `"C04"` lacks `order_id, cust_id, amount, status` (`4` `NaN`s), totaling `3 + 4 = 7` `NaN`s!
- **Option B (Incorrect):** `(6, 6) 5` occurs when using `on="cust_id"`.
- **Option C (Incorrect):** Keeping both key columns adds 1 `NaN` to `"C99"` (`cid = NaN`) and 1 `NaN` to `"C04"` (`cust_id = NaN`), raising total `NaN`s from `5` to `7`.
- **Option D (Incorrect):** An `outer` join keeps all `6` rows (`C01, C01, C02, C03, C04, C99`).

</details>

---

### 49. Question

```python
d = df.copy()
d["pct_of_dept"] = d["salary"] / d.groupby("department")["salary"].transform("sum")
```

Select every true statement about `d["pct_of_dept"]`.

- [ ] **A.** `round(d["pct_of_dept"].sum(), 2)` equals `3.00` (because each of the `3` departments sums to `1.00`)
- [ ] **B.** Alice's share of `"HR"` (`d.loc[0, "pct_of_dept"]`) equals `0.52` (`52%`)
- [ ] **C.** Eve's share of `"Finance"` (`d.loc[4, "pct_of_dept"]`) equals `1.00` (`100%`)
- [ ] **D.** `d["pct_of_dept"].sum()` equals `1.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Within each department, the employee shares sum to `1.0` (`HR = 1.0`, `Tech = 1.0`, `Finance = 1.0`), so across all `3` departments `d["pct_of_dept"].sum() = 3.00`.
- **Option B (Correct):** Alice's salary is `52000` out of `"HR"` total `100000`: `52000 ÷ 100000 = 0.52`.
- **Option C (Correct):** Eve is the sole employee in `"Finance"`, so `73000 ÷ 73000 = 1.00`.
- **Option D (Incorrect):** Summing within-group shares across `3` groups gives `3.00`, not `1.00`.

</details>

---

### 50. Question

```python
emp = pd.DataFrame({
    "emp_id": [1, 2, 2, 3, 4],
    "dept":   ["Tech", "HR", "Tech", "HR", np.nan],
    "pay":    [100, 60, 100, 80, 50]
})
dept_meta = pd.DataFrame({"dept": ["Tech", "HR", "Sales"], "bonus_pct": [0.1, 0.05, 0.2]})

res = (
    emp.drop_duplicates(subset=["emp_id"])
       .dropna(subset=["dept"])
       .merge(dept_meta, on="dept", how="left")
)
res["total"] = res["pay"] * (1 + res["bonus_pct"])
```

Trace `res` from top to bottom. Which option gives the exact `res.shape`, `res["total"].sum()`, and `"HR"` subtotal (`res.groupby("dept")["total"].sum()["HR"]`)?

- [ ] **A.** `shape = (3, 4)`, `total.sum() = 257.0`, `"HR" = 147.0`
- [ ] **B.** `shape = (4, 4)`, `total.sum() = 367.0`, `"HR" = 147.0`
- [ ] **C.** `shape = (3, 4)`, `total.sum() = 254.0`, `"HR" = 144.0`
- [ ] **D.** `shape = (3, 5)`, `total.sum() = 257.0`, `"HR" = 147.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** After merging `"bonus_pct"` (4th column) and assigning `res["total"]` (5th column), `res` has `5` columns, not `4`.
- **Option B (Incorrect):** Failing to deduplicate `emp_id=2` leaves 4 rows and adds `110.0` (`257 + 110 = 367.0`).
- **Option C (Incorrect):** `140 × 1.05 = 147.0` (not `144.0`), and `res` has `5` columns.
- **Option D (Correct):**
  1. `drop_duplicates(subset=["emp_id"])` keeps `emp_id = 1 (Tech, 100)`, `2 (HR, 60)`, `3 (HR, 80)`, and `4 (NaN, 50)` — dropping the second `emp_id=2` row (`Tech, 100`).
  2. `dropna(subset=["dept"])` removes `emp_id = 4`, leaving `3` rows.
  3. `merge(dept_meta, on="dept", how="left")` adds `"bonus_pct"` (`4` columns), and `res["total"] = ...` adds the 5th column → `shape = (3, 5)`.
  4. Row totals: `emp_id 1` = `100 × 1.1 = 110.0`; `emp_id 2` = `60 × 1.05 = 63.0`; `emp_id 3` = `80 × 1.05 = 84.0`. Thus `"HR"` = `63.0 + 84.0 = 147.0`, and `total.sum()` = `110.0 + 147.0 = 257.0`.

</details>

---
