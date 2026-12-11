# Topic 4 Calculation & Execution Trace Test (50 Questions) — Pandas: Loading, Inspection & Filtering

### 1. Question

`sales.csv` contains 15 data rows and 8 columns (`order_id, employee_id, product, category, quantity, unit_price, order_date, region`) with zero missing values.

What is the total number of data cells (`sales.size`) in the loaded DataFrame?

- [ ] **A.** `23`
- [ ] **B.** `105`
- [ ] **C.** `120`
- [ ] **D.** `128`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `15 + 8 = 23` adds rows and columns instead of multiplying them.
- **Option B (Incorrect):** `15 × 7 = 105` uses 7 columns instead of 8.
- **Option C (Correct):** `sales.shape` is `(15, 8)`, so total data cells = `15 × 8 = 120`.
- **Option D (Incorrect):** `16 × 8 = 128` mistakenly includes the CSV header row as data.

</details>

---

### 2. Question

`sales.csv` has 1 header row (line index `0`) and 15 data rows (line indices `1` through `15`). You load it using:

```python
s = pd.read_csv("sales.csv", skiprows=range(1, 5), nrows=6)
```

What is `s.shape`?

- [ ] **A.** `(6, 8)`
- [ ] **B.** `(5, 8)`
- [ ] **C.** `(11, 8)`
- [ ] **D.** `(6, 4)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `skiprows=range(1, 5)` skips the first 4 data rows while keeping line `0` as the header; `nrows=6` then reads 6 of the remaining 11 data rows across all 8 columns -> `(6, 8)`.
- **Option B (Incorrect):** `nrows=6` reads 6 rows, not 5.
- **Option C (Incorrect):** `15 - 4 = 11` rows remain in the file, but `nrows=6` stops after 6 rows.
- **Option D (Incorrect):** `skiprows` and `nrows` affect rows, not columns (`usecols` was not passed).

</details>

---

### 3. Question

On `sales.csv` (1 header row + 15 data rows, 8 columns), you run:

```python
s = pd.read_csv("sales.csv", skiprows=[1, 2, 3], usecols=[0, 1, 4, 5])
```

What is `s.shape` after skipping rows 1–3 and loading only those 4 column positions?

- [ ] **A.** `(12, 4)`
- [ ] **B.** `(15, 4)`
- [ ] **C.** `(11, 4)`
- [ ] **D.** `(12, 8)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `skiprows=[1, 2, 3]` skips 3 data rows (`15 - 3 = 12` rows), while keeping row `0` as header. `usecols=[0, 1, 4, 5]` loads 4 columns -> `(12, 4)`.
- **Option B (Incorrect):** 3 data rows were skipped, leaving 12 rows.
- **Option C (Incorrect):** Only 3 data rows (`1, 2, 3`) are skipped (`15 - 3 = 12`).
- **Option D (Incorrect):** `usecols` limits columns to `4`, not `8`.

</details>

---

### 4. Question

On `sales.csv` (15 rows, default `RangeIndex(0, 15)`), compare `a = sales.loc[3:9]` and `b = sales.iloc[3:9]`.

How many rows are in `a` and `b` respectively?

- [ ] **A.** `a` has `6` rows and `b` has `6` rows
- [ ] **B.** `a` has `7` rows and `b` has `6` rows
- [ ] **C.** `a` has `7` rows and `b` has `7` rows
- [ ] **D.** `a` has `6` rows and `b` has `7` rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.loc` is inclusive of `9`, returning 7 rows (`3, 4, 5, 6, 7, 8, 9`).
- **Option B (Correct):** `.loc[3:9]` includes both endpoints (`9 - 3 + 1 = 7` rows), whereas `.iloc[3:9]` excludes `9` (`9 - 3 = 6` rows: `3, 4, 5, 6, 7, 8`).
- **Option C (Incorrect):** `.iloc` excludes the stop position `9`.
- **Option D (Incorrect):** This swaps `loc` and `iloc` endpoint rules.

</details>

---

### 5. Question

`employee_data.csv` has 20 rows (`RangeIndex(0, 20)`) and 10 columns in order:
`['employee_id', 'name', 'age', 'gender', 'department', 'salary', 'city', 'joining_date', 'experience', 'performance_rating']`

What is the exact shape of `df.loc[4:12, "name":"city"]`?

- [ ] **A.** `(8, 5)`
- [ ] **B.** `(9, 6)`
- [ ] **C.** `(8, 6)`
- [ ] **D.** `(9, 5)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both row and column slices in `.loc` are inclusive.
- **Option B (Correct):** Rows `4` through `12` inclusive = `12 - 4 + 1 = 9` rows. Columns `"name"` (pos 1) through `"city"` (pos 6) inclusive (`name, age, gender, department, salary, city`) = `6` columns -> `(9, 6)`.
- **Option C (Incorrect):** `4:12` under `.loc` gives `9` rows, not `8`.
- **Option D (Incorrect):** `"name":"city"` inclusive spans `6` columns, not `5`.

</details>

---

### 6. Question

On `employee_data.csv` (20 rows, 10 columns), you execute:

```python
sub = df.iloc[2:15:2, 1:7]
```

How many total cell values (`rows × columns`) are in `sub`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `42`

#### Explanations:
- Row positions `2:15:2` (start=2, stop=15 exclusive, step=2) select `[2, 4, 6, 8, 10, 12, 14]` -> `7` rows.
- Column positions `1:7` (start=1, stop=7 exclusive) select `[1, 2, 3, 4, 5, 6]` -> `6` columns.
- Total cell values = `7 × 6 = 42`.

</details>

---

### 7. Question

In `employee_data.csv` (20 rows), `df["age"].isna().sum()` equals `3`.

Which expressions evaluate to `17`?

- [ ] **A.** `df["age"].count()`
- [ ] **B.** `df["age"].notna().sum()`
- [ ] **C.** `len(df) - df["age"].isnull().sum()`
- [ ] **D.** `df["age"].nunique()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.count()` counts non-null entries (`20 - 3 = 17`).
- **Option B (Correct):** `.notna().sum()` sums `True` (`1`) for all non-null rows (`17`).
- **Option C (Correct):** `20 - 3 = 17`.
- **Option D (Incorrect):** `.nunique()` counts distinct values (`13` in `employee_data.csv`), not total non-null rows.

</details>

---

### 8. Question

In `employee_data.csv` (20 rows), rows with missing values are:
- Row `2` (`Amit`): `salary` is `NaN`
- Row `3` (`Sneha`): `age` is `NaN`
- Row `5` (`Anjali`): `salary` and `performance_rating` are `NaN`
- Row `7` (`Meena`): `city` is `NaN`
- Row `10` (`John`): `age` is `NaN`
- Row `11` (`Swathi`): `salary` and `performance_rating` are `NaN`
- Row `14` (`Karthik`): `age` is `NaN`
- Row `16` (`Neha`): `performance_rating` is `NaN`
- Row `18` (`Swathi`): `salary` and `performance_rating` are `NaN`

Which statements about `row_nulls = df.isna().sum(axis=1)` are true?

- [ ] **A.** `row_nulls.max()` equals `2`
- [ ] **B.** `(row_nulls >= 2).sum()` equals `3`
- [ ] **C.** `(row_nulls == 0).sum()` equals `11`
- [ ] **D.** `row_nulls.sum()` equals `11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The maximum number of missing values in any single row is `2` (rows `5`, `11`, `18`).
- **Option B (Correct):** Exactly `3` rows (`Anjali`, `Swathi 112`, `Swathi 119`) have 2 missing values.
- **Option C (Correct):** `9` rows have at least 1 null, so `20 - 9 = 11` rows have `0` nulls.
- **Option D (Incorrect):** Total nulls across all rows = `1 + 1 + 2 + 1 + 1 + 2 + 1 + 1 + 2 = 12`, not `11`.

</details>

---

### 9. Question

`departments.csv` has 4 rows with `budget` values `[500000, 200000, 300000, 400000]`.

What is `dept["budget"].mean()`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `350000`

#### Explanations:
- Sum of budgets = `500000 + 200000 + 300000 + 400000 = 1400000`.
- Mean = `1400000 / 4 = 350000`.

</details>

---

### 10. Question

In `customers.csv` (8 rows), `cust["age"].describe()` reports:
`count=8, mean=31.38, std=5.50, min=25, 25%=27.5, 50%=30.0, 75%=35.0, max=40`.

What is the interquartile range (IQR) of customer ages?

- [ ] **A.** `5.0`
- [ ] **B.** `7.5`
- [ ] **C.** `10.0`
- [ ] **D.** `15.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `35.0 - 30.0 = 5.0` is `Q3 - median`, not `Q3 - Q1`.
- **Option B (Correct):** `IQR = 75% - 25% = 35.0 - 27.5 = 7.5`.
- **Option C (Incorrect):** `10.0` does not match `35.0 - 27.5`.
- **Option D (Incorrect):** `40 - 25 = 15.0` is the full range (`max - min`), not the IQR.

</details>

---

### 11. Question

In `employees.csv` (10 rows), the `age` column values are:
`[25, 28, 30, 26, 32, 27, 35, 29, 24, 31]`

What are the exact `mean` and `50%` (median) reported by `emp["age"].describe()`?

- [ ] **A.** `mean = 28.70` and `50% = 28.50`
- [ ] **B.** `mean = 28.50` and `50% = 28.70`
- [ ] **C.** `mean = 29.00` and `50% = 28.50`
- [ ] **D.** `mean = 28.70` and `50% = 29.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sum = `25+28+30+26+32+27+35+29+24+31 = 287`, so `mean = 287 / 10 = 28.70`. Sorted values: `[24, 25, 26, 27, 28, 29, 30, 31, 32, 35]`; the average of the 5th and 6th values `(28 + 29) / 2 = 28.50`.
- **Option B (Incorrect):** Reverses `mean` and `50%`.
- **Option C (Incorrect):** `287 / 10 = 28.70`, not `29.00`.
- **Option D (Incorrect):** The median of 10 numbers is the average of positions 5 and 6 (`28.50`), not `29.00`.

</details>

---

### 12. Question

In `sales.csv` (15 rows), `sales["quantity"].describe()` shows `count = 15` and `sum = 83` across all orders (`[2, 5, 10, 15, 3, 1, 4, 2, 20, 1, 5, 8, 3, 2, 2]`).

What is `sales["quantity"].mean()`? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5.53`

#### Explanations:
- Total quantity = `2 + 5 + 10 + 15 + 3 + 1 + 4 + 2 + 20 + 1 + 5 + 8 + 3 + 2 + 2 = 83`.
- Mean = `83 / 15 = 5.5333...`, which rounds to `5.53`.

</details>

---

### 13. Question

In `sales.csv` (15 rows), the `unit_price` values are:
- `55000` (4 orders)
- `18000` (3 orders)
- `12000` (2 orders)
- `7500` (2 orders)
- `1200` (2 orders)
- `500` (2 orders)

How many rows are returned by `sales[sales["unit_price"] > 10000]`?

- [ ] **A.** `7`
- [ ] **B.** `8`
- [ ] **C.** `9`
- [ ] **D.** `11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4 + 3 = 7` misses the 2 orders priced at `12000`.
- **Option B (Incorrect):** `4 + 3 + 2 = 9`, not `8`.
- **Option C (Correct):** Prices strictly above `10000` are `55000` (4), `18000` (3), and `12000` (2), totaling `4 + 3 + 2 = 9` rows.
- **Option D (Incorrect):** `7500` (2 orders) is below `10000`.

</details>

---

### 14. Question

In `employee_data.csv` (20 rows), `df["department"].value_counts()` returns:

```rust
IT         6
HR         5
Sales      5
Finance    4
```

How many rows are returned by `df[df["department"].isin(["HR", "Sales"])]` vs `df[~df["department"].isin(["HR", "Sales"])]`?

- [ ] **A.** `10` and `10`
- [ ] **B.** `9` and `11`
- [ ] **C.** `11` and `9`
- [ ] **D.** `5` and `15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `HR (5) + Sales (5) = 10` rows match `.isin(["HR", "Sales"])`, and the complement `~` selects the remaining `IT (6) + Finance (4) = 10` rows.
- **Option B (Incorrect):** `9` and `11` corresponds to `['HR', 'Finance']`, not `['HR', 'Sales']`.
- **Option C (Incorrect):** Neither group sums to 11.
- **Option D (Incorrect):** `5` counts only one of `HR` or `Sales`, not both.

</details>

---

### 15. Question

In `employee_data.csv` (20 rows), there are `6` `IT` employees (4 in `Hyderabad`, 1 in `Bangalore`, 1 in `Pune`) and `4` `Finance` employees (all in `Chennai`, `Pune`, or `Mumbai` — 0 in `Hyderabad`).

How many rows are returned by `df[(~df["department"].isin(["HR", "Sales"])) & (df["city"] == "Hyderabad")]`?

- [ ] **A.** `2`
- [ ] **B.** `4`
- [ ] **C.** `6`
- [ ] **D.** `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** All 4 `IT` employees in `Hyderabad` (`101, 103, 106, 110`) match.
- **Option B (Correct):** `~isin(["HR", "Sales"])` keeps `IT` and `Finance` (`10` rows). Intersecting with `city == 'Hyderabad'` retains the `4` IT employees in Hyderabad (`0` Finance employees are in Hyderabad).
- **Option C (Incorrect):** `6` is total IT employees (including Bangalore and Pune).
- **Option D (Incorrect):** `7` is total Hyderabad employees (including HR and Sales).

</details>

---

### 16. Question

In `employee_data.csv` (20 rows), the `salary` values are:
`[45000, 52000, NaN, 48000, 58000, NaN, 75000, 55000, 38000, 70000, 60000, NaN, 65000, 49000, 72000, 80000, 51000, 90000, NaN, 38000]`

How many rows match `df["salary"].between(50000, 70000)`?

- [ ] **A.** `5`
- [ ] **B.** `6`
- [ ] **C.** `7`
- [ ] **D.** `8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `.between(50000, 70000)` is inclusive of `70000` (`70000` and `60000` are both included).
- **Option B (Incorrect):** Count all 7 values in `[50000, 70000]`: `52000, 58000, 55000, 70000, 60000, 65000, 51000`.
- **Option C (Correct):** Exactly `7` salaries fall within `[50000, 70000]` inclusive (`52000, 58000, 55000, 70000, 60000, 65000, 51000`), while `NaN` evaluates to `False`.
- **Option D (Incorrect):** `49000` and `72000` are outside `[50000, 70000]`.

</details>

---

### 17. Question

In `sales.csv` (15 rows), `region` has `11` `'South'` orders and `4` `'West'` orders.

Which statements about `sales["region"].value_counts(normalize=True)` and `* 100` are correct?

- [ ] **A.** `'South'` has proportion `0.7333` (rounded to 4 decimal places)
- [ ] **B.** `'West'` has percentage `26.67%` (rounded to 2 decimal places)
- [ ] **C.** `'South'` percentage minus `'West'` percentage is `46.67%` (rounded to 2 decimal places)
- [ ] **D.** `'West'` has percentage `25.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `11 / 15 = 0.7333...`.
- **Option B (Correct):** `4 / 15 × 100 = 26.666...% ≈ 26.67%`.
- **Option C (Correct):** `(11 - 4) / 15 × 100 = 7 / 15 × 100 = 46.666...% ≈ 46.67%`.
- **Option D (Incorrect):** `4 / 16 = 25%`, whereas `sales.csv` has 15 rows (`4 / 15 = 26.67%`).

</details>

---

### 18. Question

In `employee_data.csv` (20 rows, 0 nulls in `department`), `IT=6, HR=5, Sales=5, Finance=4`.

What percentages does `df["department"].value_counts(normalize=True) * 100` return for `IT`, `HR`, `Sales`, and `Finance`?

- [ ] **A.** `IT: 30.0`, `HR: 25.0`, `Sales: 25.0`, `Finance: 20.0`
- [ ] **B.** `IT: 6.0`, `HR: 5.0`, `Sales: 5.0`, `Finance: 4.0`
- [ ] **C.** `IT: 33.33`, `HR: 25.0`, `Sales: 25.0`, `Finance: 16.67`
- [ ] **D.** `IT: 31.58`, `HR: 26.32`, `Sales: 26.32`, `Finance: 15.79`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dividing by 20 rows and multiplying by 100 gives `6/20=30.0%`, `5/20=25.0%`, `5/20=25.0%`, `4/20=20.0%` (summing to `100.0%`).
- **Option B (Incorrect):** Those are raw counts, not percentages.
- **Option C (Incorrect):** Does not match `[6, 5, 5, 4] / 20`.
- **Option D (Incorrect):** Dividing by `19` is wrong because `department` has 0 nulls (`20` non-null rows).

</details>

---

### 19. Question

In `employee_data.csv` (20 rows), `city` has `19` non-null entries (`Hyderabad: 7, Chennai: 4, Bangalore: 3, Mumbai: 3, Pune: 2`) and `1` `NaN`.

Compare `df["city"].value_counts(normalize=True) * 100` (default `dropna=True`) vs `df["city"].value_counts(dropna=False, normalize=True) * 100` for `Hyderabad` and `NaN`:

- [ ] **A.** With `dropna=True`, `Hyderabad` is `36.84%`; with `dropna=False`, `Hyderabad` is `35.00%` and `NaN` is `5.00%`
- [ ] **B.** Both give `Hyderabad = 35.00%`
- [ ] **C.** Both give `Hyderabad = 36.84%`
- [ ] **D.** With `dropna=False`, `Hyderabad` is `36.84%` and `NaN` is `5.26%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Default `dropna=True` divides by `19` (`7 / 19 × 100 = 36.84%`, as in `t.ipynb` Cell 7). Setting `dropna=False` includes `NaN` in the denominator (`20`), giving `Hyderabad = 7 / 20 × 100 = 35.00%` and `NaN = 1 / 20 × 100 = 5.00%`.
- **Option B (Incorrect):** Default `dropna=True` excludes `NaN` from the denominator (`19`).
- **Option C (Incorrect):** `dropna=False` changes the denominator from `19` to `20`.
- **Option D (Incorrect):** `NaN` is `1 / 20 = 5.00%`, not `1 / 19`.

</details>

---

### 20. Question

In `sales.csv` (15 rows), the `product` counts are:
`Laptop: 4, Mobile: 3, Keyboard: 2, Mouse: 2, Office Chair: 2, Monitor: 2`.

Which statements about `sales["product"]` are true?

- [ ] **A.** `sales["product"].nunique()` returns `6`
- [ ] **B.** `sales["product"].value_counts().iloc[0]` equals `4`
- [ ] **C.** `sales[sales["product"].isin(["Laptop", "Mobile"])]` returns `7` rows
- [ ] **D.** `sales["product"].value_counts(normalize=True)["Laptop"]` equals `0.25`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** There are `6` distinct products.
- **Option B (Correct):** `value_counts()` sorts descending by frequency, so `.iloc[0]` is `4` (`Laptop`).
- **Option C (Correct):** `4 + 3 = 7` rows.
- **Option D (Incorrect):** `4 / 15 = 0.2667` (`4 / 16` would be `0.25`).

</details>

---

### 21. Question

In `employee_data.csv`, the `IT` department has 6 employees with salaries `[45000, NaN, NaN, 70000, 60000, 72000]`, and `Finance` has 4 employees with salaries `[48000, 75000, 49000, 90000]`.

What is the difference (`Finance mean salary − IT mean salary`)?

- [ ] **A.** `3750.0`
- [ ] **B.** `24750.0`
- [ ] **C.** `18000.0`
- [ ] **D.** `65500.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Finance` mean = `(48000 + 75000 + 49000 + 90000) / 4 = 262000 / 4 = 65500.0`. `IT` mean (skipping 2 `NaN`s, count = 4) = `(45000 + 70000 + 60000 + 72000) / 4 = 247000 / 4 = 61750.0`. Difference = `65500.0 - 61750.0 = 3750.0`.
- **Option B (Incorrect):** `247000 / 6 = 41166.67` mistakenly divides IT sum by `6` instead of `4` non-nulls (`65500 - 41166.67 = 24333.33`).
- **Option C (Incorrect):** Does not match either mean difference.
- **Option D (Incorrect):** `65500.0` is Finance's mean alone, not the difference.

</details>

---

### 22. Question

In `employee_data.csv`, `HR` has 5 rows (3 non-null salaries: `52000, 55000, 51000`) and `Sales` has 5 rows (all non-null: `58000, 38000, 65000, 80000, 38000`).

Which statements accurately compare `HR` and `Sales` salaries?

- [ ] **A.** `Sales` mean salary (`55800.00`) is higher than `HR` mean salary (`52666.67`)
- [ ] **B.** `HR` non-null salary count is `3`, whereas `Sales` non-null salary count is `5`
- [ ] **C.** Combined `HR + Sales` total salary sum is `437000` across `8` non-null entries
- [ ] **D.** `HR` mean salary is `31600.00` because Pandas divides by all 5 rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Sales` mean = `279000 / 5 = 55800.00`; `HR` mean = `158000 / 3 = 52666.67`.
- **Option B (Correct):** Two `HR` rows (`112 Swathi`, `119 Swathi`) have `NaN` salary, leaving `3` non-nulls vs `5` in `Sales`.
- **Option C (Correct):** `158000 + 279000 = 437000` across `3 + 5 = 8` non-null rows.
- **Option D (Incorrect):** `.mean()` excludes `NaN`s by default (`skipna=True`), dividing by `3`, not `5`.

</details>

---

### 23. Question

From `employee_data.csv` `df.describe()`:
- `salary`: `25% = 48750.0`, `75% = 70500.0`
- `age`: `25% = 26.0`, `75% = 32.0`

What is the ratio `(salary IQR) / (age IQR)`?

- [ ] **A.** `3625.0`
- [ ] **B.** `2175.0`
- [ ] **C.** `4350.0`
- [ ] **D.** `2718.75`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `salary IQR = 70500 - 48750 = 21750.0`. `age IQR = 32.0 - 26.0 = 6.0`. Ratio = `21750.0 / 6.0 = 3625.0`.
- **Option B (Incorrect):** `21750 / 10 = 2175`, wrong denominator.
- **Option C (Incorrect):** `21750 / 5 = 4350`, using `age IQR = 5` instead of `6`.
- **Option D (Incorrect):** `21750 / 8 = 2718.75`, wrong denominator.

</details>

---

### 24. Question

In `sales.csv`, the 9 `Electronics` orders have `(quantity, unit_price)` pairs:
- `Laptop (55000)`: quantities `2, 1, 1, 2` (total qty = `6`)
- `Mobile (18000)`: quantities `5, 4, 2` (total qty = `11`)
- `Monitor (12000)`: quantities `2, 3` (total qty = `5`)

What is the total Electronics revenue `((elec["quantity"] * elec["unit_price"]).sum())`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `588000`

#### Explanations:
- Laptop revenue = `6 × 55000 = 330000`
- Mobile revenue = `11 × 18000 = 198000`
- Monitor revenue = `5 × 12000 = 60000`
- Total Electronics revenue = `330000 + 198000 + 60000 = 588000`.

</details>

---

### 25. Question

In `employee_data.csv` (20 rows), `performance_rating` has `4` `NaN`s (`16` non-null ratings):
- `5.0`: `5` employees
- `4.0`: `7` employees
- `3.0`: `4` employees

What percentage of NON-NULL rated employees achieved a `5.0` rating (`(df["performance_rating"].value_counts(normalize=True) * 100)[5.0]`), and what percentage of ALL 20 employees achieved `5.0`?

- [ ] **A.** `31.25%` of non-null ratings; `25.00%` of all 20 employees
- [ ] **B.** `25.00%` of non-null ratings; `31.25%` of all 20 employees
- [ ] **C.** `31.25%` for both
- [ ] **D.** `20.00%` of non-null ratings; `25.00%` of all 20 employees

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `value_counts(normalize=True)` excludes `NaN`, giving `5 / 16 × 100 = 31.25%`. Across all 20 rows, `5 / 20 × 100 = 25.00%`.
- **Option B (Incorrect):** Reverses the two percentages.
- **Option C (Incorrect):** Denominators differ (`16` vs `20`).
- **Option D (Incorrect):** `4 / 20 = 20%`, which uses `4` instead of `5`.

</details>

---
### 26. Question

In `sales.csv`, the 6 `South` + `Electronics` orders (`1001, 1007, 1008, 1010, 1013, 1015`) have `unit_price` values `[55000, 18000, 12000, 55000, 12000, 55000]`.

What is the mean `unit_price` of `South` `Electronics` orders? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `34500`

#### Explanations:
- Sum of unit prices = `55000 + 18000 + 12000 + 55000 + 12000 + 55000 = 207000`.
- Count = `6` orders.
- Mean = `207000 / 6 = 34500`.

</details>

---

### 27. Question

In `employee_data.csv`, `Finance` has 4 non-null salaries summing to `262000`, and `HR` has 3 non-null salaries summing to `158000`.

By how much does total `Finance` salary exceed total `HR` salary? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `104000`

#### Explanations:
- `Finance` total salary = `262000`.
- `HR` total salary = `158000`.
- Difference = `262000 - 158000 = 104000`.

</details>

---

### 28. Question

On `customers.csv` (8 rows), `cust["age"].describe()` shows:
- `mean = 31.375`
- `std = 5.5016`
- `min = 25.0`, `25% = 27.5`, `50% = 30.0`, `75% = 35.0`, `max = 40.0`

Which statements accurately compare spread and centrality metrics of `cust["age"]`?

- [ ] **A.** `max - min` (`15.0`) is exactly twice the IQR (`7.5`)
- [ ] **B.** `mean` (`31.375`) is greater than `median` (`30.0`)
- [ ] **C.** `std` (`5.50`) is smaller than the IQR (`7.5`)
- [ ] **D.** The sum of all 8 customer ages is `240`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Range = 40.0 - 25.0 = 15.0`, and `IQR = 35.0 - 27.5 = 7.5`; `15.0 = 2 × 7.5`.
- **Option B (Correct):** `31.375 > 30.0`.
- **Option C (Correct):** `5.5016 < 7.5`.
- **Option D (Incorrect):** `31.375 × 8 = 251`, not `240`.

</details>

---

### 29. Question

In `employee_data.csv` (20 rows, 0 nulls in `gender`), there are `11` `'Male'` employees and `9` `'Female'` employees.

What is the percentage-point difference `(Male % − Female %)` from `df["gender"].value_counts(normalize=True) * 100`?

- [ ] **A.** `2.0%`
- [ ] **B.** `5.0%`
- [ ] **C.** `10.0%`
- [ ] **D.** `20.0%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `11 - 9 = 2` is the raw count difference, not the percentage-point difference.
- **Option B (Incorrect):** `11/20 = 55%` and `9/20 = 45%`; `55 - 45 = 10`, not `5`.
- **Option C (Correct):** `Male % = (11 / 20) × 100 = 55.0%`, `Female % = (9 / 20) × 100 = 45.0%`. Difference = `55.0 - 45.0 = 10.0%`.
- **Option D (Incorrect):** `10.0%` is the difference; `20.0%` doubles it.

</details>

---

### 30. Question

Consider the `South` region orders in `sales.csv` (11 rows) with `(order_id, quantity)`:
- `1001 (2)`, `1003 (10)`, `1004 (15)`, `1005 (3)`, `1007 (4)`, `1008 (2)`, `1009 (20)`, `1010 (1)`, `1012 (8)`, `1013 (3)`, `1015 (2)`
And `West` region orders (4 rows): `1002 (5)`, `1006 (1)`, `1011 (5)`, `1014 (2)`.

What are the first 5 `order_id` values returned by `sales.sort_values(["region", "quantity"], ascending=[True, False])["order_id"].head(5).tolist()`?

- [ ] **A.** `[1009, 1004, 1003, 1012, 1007]`
- [ ] **B.** `[1002, 1011, 1014, 1006, 1009]`
- [ ] **C.** `[1009, 1004, 1003, 1012, 1002]`
- [ ] **D.** `[1010, 1001, 1008, 1015, 1005]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `region` is sorted `ascending=True`, so all 11 `"South"` orders come before `"West"`. Within `"South"`, `quantity` is sorted `descending`: `1009 (20)`, `1004 (15)`, `1003 (10)`, `1012 (8)`, `1007 (4)`.
- **Option B (Incorrect):** `"West"` sorts after `"South"` alphabetically (`S` < `W`).
- **Option C (Incorrect):** Order `1002` (`West`, qty 5) cannot precede `South` orders (`1007`, qty 4) when `region` is the primary ascending sort key.
- **Option D (Incorrect):** That sorts `quantity` ascending instead of descending.

</details>

---

### 31. Question

In `employee_data.csv`, the `IT` (6 rows) and `Finance` (4 rows) records have `(age, salary)` completeness:
- `IT`: `101 (25, 45000)`, `103 (30, NaN)`, `106 (27, NaN)`, `110 (31, 70000)`, `111 (NaN, 60000)`, `115 (NaN, 72000)`
- `Finance`: `104 (NaN, 48000)`, `107 (35, 75000)`, `114 (28, 49000)`, `118 (40, 90000)`

How many rows satisfy `(df["department"].isin(["IT", "Finance"])) & df["age"].notna() & df["salary"].notna()`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- In `IT`, only `101` (`25, 45000`) and `110` (`31, 70000`) have both `age` and `salary` non-null (`2` rows).
- In `Finance`, `107` (`35, 75000`), `114` (`28, 49000`), and `118` (`40, 90000`) have both non-null (`3` rows; `104` has `age=NaN`).
- Total matching rows = `2 + 3 = 5`.

</details>

---

### 32. Question

In `sales.csv` (total `quantity` across all 15 orders = `83`), `Furniture` has 2 orders (`qty: 3, 5`), `Electronics` has 9 orders (`qty: 2, 5, 1, 4, 2, 1, 3, 2, 2`), and `Accessories` has 4 orders (`qty: 10, 15, 20, 8`).

What percentage of total units sold (`83`) belong to `Accessories`?

- [ ] **A.** `26.67%`
- [ ] **B.** `53.00%`
- [ ] **C.** `63.86%`
- [ ] **D.** `26.51%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4 / 15 = 26.67%` is the share of *order rows*, not the share of *units sold* (`quantity`).
- **Option B (Incorrect):** `53` is the raw sum of `Accessories` quantities (`10 + 15 + 20 + 8 = 53`), not a percentage.
- **Option C (Correct):** `Accessories` units = `10 + 15 + 20 + 8 = 53`. Percentage of total units = `(53 / 83) × 100 = 63.8554...% ≈ 63.86%`.
- **Option D (Incorrect):** `22 / 83 = 26.51%` corresponds to `Electronics` (`22` units), not `Accessories`.

</details>

---

### 33. Question

Look at the `employee_data.csv` rows where `experience` is between `3` and `7` (inclusive):
- `101 Rahul`: `exp=3, rating=4.0`
- `102 Priya`: `exp=5, rating=5.0`
- `103 Amit`: `exp=6, rating=4.0`
- `105 Kiran`: `exp=7, rating=5.0`
- `106 Anjali`: `exp=3, rating=NaN`
- `108 Meena`: `exp=5, rating=4.0`
- `110 Divya`: `exp=7, rating=5.0`
- `111 John`: `exp=5, rating=4.0`
- `113 Ravi`: `exp=6, rating=4.0`
- `114 Anu`: `exp=3, rating=3.0`
- `115 Karthik`: `exp=7, rating=5.0`
- `117 Neha`: `exp=4, rating=NaN`

How many rows are returned by `df[(df["experience"].between(3, 7)) & (df["performance_rating"] >= 4)]`?

- [ ] **A.** `7`
- [ ] **B.** `9`
- [ ] **C.** `10`
- [ ] **D.** `12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.between(3, 7)` includes `3` and `7`, and `>= 4` includes `4.0` and `5.0`.
- **Option B (Correct):** Out of the 12 rows with `experience` in `[3, 7]`, `Anjali` (`NaN`), `Neha` (`NaN`), and `Anu` (`3.0`) fail `performance_rating >= 4`, leaving `12 - 3 = 9` matching rows (`101, 102, 103, 105, 108, 110, 111, 113, 115`).
- **Option C (Incorrect):** `Anu` has rating `3.0 < 4`, so only 9 match.
- **Option D (Incorrect):** `12` counts all rows with `experience` in `[3, 7]` without applying the rating filter.

</details>

---

### 34. Question

In `Pandas.ipynb` Cell 48, `ages = pd.Series([27, 24, 22, 32])` produces `ages.describe()`:

```rust
count     4.000000
mean     26.250000
std       4.349329
min      22.000000
25%      23.500000
50%      25.500000
75%      28.250000
max      32.000000
```

Which statements about `ages.describe()` are verified by these exact numbers?

- [ ] **A.** `mean - 50%` (mean minus median) equals `0.75`
- [ ] **B.** The interquartile range (`75% - 25%`) is `4.75`
- [ ] **C.** The sum of all 4 ages is `105`
- [ ] **D.** `25%` equals `(22 + 24) / 2 = 23.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `26.25 - 25.50 = 0.75`.
- **Option B (Correct):** `28.25 - 23.50 = 4.75`.
- **Option C (Correct):** `4 × 26.25 = 105` (`27 + 24 + 22 + 32 = 105`).
- **Option D (Incorrect):** Pandas uses linear interpolation (`min + 0.25 × (max_idx)`) giving `23.50`, not `23.0`.

</details>

---

### 35. Question

In `employee_data.csv`, the top 4 salaries are `90000` (`David`), `80000` (`Manoj`), `75000` (`Vikram`), and `72000` (`Karthik`), and total non-null salary across all 16 paid employees is `946000`.

What percentage of total company salary (`946000`) is earned by the top 4 earners (`df.sort_values("salary", ascending=False).head(4)["salary"].sum()`)? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `33.51`

#### Explanations:
- Top 4 salaries sum = `90000 + 80000 + 75000 + 72000 = 317000`.
- Percentage of total salary = `(317000 / 946000) × 100 = 33.5095...%`, which rounds to `33.51`.

</details>

---

### 36. Question

Trace the following snippet on `employees.csv` (10 rows, 8 columns):

```rust
0: 101, Rahul,  IT,      25, Male,   45000, 2022-01-15, Hyderabad
1: 102, Priya,  HR,      28, Female, 52000, 2021-06-10, Bangalore
2: 103, Amit,   IT,      30, Male,   65000, 2020-03-20, Hyderabad
3: 104, Sneha,  Finance, 26, Female, 48000, 2023-02-01, Chennai
4: 105, Kiran,  Sales,   32, Male,   58000, 2019-11-15, Mumbai
5: 106, Anjali, IT,      27, Female, NaN,   2022-08-12, Hyderabad
6: 107, Vikram, Finance, 35, Male,   75000, 2018-04-25, Pune
7: 108, Meena,  HR,      29, Female, 55000, 2021-09-18, Bangalore
8: 109, Arjun,  Sales,   24, Male,   38000, 2024-01-10, Chennai
9: 110, Divya,  IT,      31, Female, 70000, 2019-07-05, Hyderabad
```

```python
res = emp.iloc[1:8:2, [0, 1, 5]]
```

What are `res.shape` and `res["name"].tolist()`?

- [ ] **A.** `(4, 3)` and `['Priya', 'Sneha', 'Anjali', 'Meena']`
- [ ] **B.** `(4, 3)` and `['Priya', 'Sneha', 'Anjali', 'Arjun']`
- [ ] **C.** `(5, 3)` and `['Priya', 'Sneha', 'Anjali', 'Meena', 'Divya']`
- [ ] **D.** `(4, 4)` and `['Priya', 'Sneha', 'Anjali', 'Meena']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `1:8:2` selects positions `1, 3, 5, 7` (stop `8` is excluded) -> `4` rows (`Priya`, `Sneha`, `Anjali`, `Meena`). `[0, 1, 5]` selects 3 columns (`employee_id, name, salary`) -> `(4, 3)`.
- **Option B (Incorrect):** `Arjun` is at position `8`, which is excluded by `1:8:2`.
- **Option C (Incorrect):** `Divya` is at position `9`, outside `1:8:2`.
- **Option D (Incorrect):** `[0, 1, 5]` has 3 columns, not 4.

</details>

---

### 37. Question

Trace `sales.csv` (15 rows) for `sales.loc[sales["quantity"] >= 10, ["order_id", "product"]]`:

```rust
1003,103,Keyboard,Accessories,10,1200,2026-01-07,South
1004,109,Mouse,Accessories,15,500,2026-01-08,South
1009,103,Mouse,Accessories,20,500,2026-01-20,South
```
(All other 12 orders in `sales.csv` have `quantity <= 8`.)

What is the exact `.shape` and `["order_id"].tolist()` of the result?

- [ ] **A.** `(3, 2)` and `[1003, 1004, 1009]`
- [ ] **B.** `(2, 2)` and `[1004, 1009]`
- [ ] **C.** `(3, 8)` and `[1003, 1004, 1009]`
- [ ] **D.** `(3, 2)` and `[1009, 1004, 1003]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `>= 10` includes `10` (`1003`), `15` (`1004`), and `20` (`1009`), with 2 columns -> `(3, 2)`, preserving original row order `[1003, 1004, 1009]`.
- **Option B (Incorrect):** `>= 10` is inclusive of `10`, so `1003` is included.
- **Option C (Incorrect):** Only 2 columns (`order_id`, `product`) are selected, not all 8.
- **Option D (Incorrect):** `.loc` does not sort rows; order remains `[1003, 1004, 1009]`.

</details>

---

### 38. Question

Trace this query on `employee_data.csv` where the 4 rows with `salary == NaN` are:
- `103, Amit, IT, NaN, Hyderabad`
- `106, Anjali, IT, NaN, Hyderabad`
- `112, Swathi, HR, NaN, Hyderabad`
- `119, Swathi, HR, NaN, Hyderabad`

```python
ids = df.loc[(df["city"] == "Hyderabad") & (df["salary"].isna()), "employee_id"].tolist()
```

What exact list is stored in `ids`?

- [ ] **A.** `[103, 106, 112, 119]`
- [ ] **B.** `[103, 106, 112]`
- [ ] **C.** `[103, 106]`
- [ ] **D.** `[]` because `NaN` cannot match `== "Hyderabad"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** All 4 rows with missing `salary` (`103, 106, 112, 119`) happen to be located in `Hyderabad`, so `.tolist()` returns `[103, 106, 112, 119]`.
- **Option B (Incorrect):** `119 Swathi` is a separate row in `employee_data.csv` and is not deduplicated automatically.
- **Option C (Incorrect):** `112` and `119` are also in `Hyderabad`.
- **Option D (Incorrect):** `city` is `"Hyderabad"` (non-null) for those 4 rows while `salary` is `NaN` (caught by `.isna()`).

</details>

---

### 39. Question

Trace the following execution on `customers.csv`:

```rust
C101,Ravi,Hyderabad,29,2024-01-10
C102,John,Bangalore,34,2023-05-15
C103,Anu,Chennai,25,2024-03-20
C104,David,Mumbai,40,2022-11-12
C105,Priya,Hyderabad,31,2023-08-25
C106,Karthik,Pune,28,2024-06-18
C107,Swathi,Bangalore,26,2024-09-05
C108,Manoj,Chennai,38,2022-04-10
```

```python
first_row = cust.sort_values(["city", "age"], ascending=[True, False]).iloc[0]
```

Which customer does `first_row` contain?

- [ ] **A.** `C107 Swathi (Bangalore, 26)`
- [ ] **B.** `C102 John (Bangalore, 34)`
- [ ] **C.** `C104 David (Mumbai, 40)`
- [ ] **D.** `C108 Manoj (Chennai, 38)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Within `"Bangalore"`, `age` is sorted `False` (descending), so `34` comes before `26`.
- **Option B (Correct):** `"Bangalore"` comes first alphabetically (`B < C < H < M < P`), and within `"Bangalore"`, `John` (`34`) beats `Swathi` (`26`) under descending `age`.
- **Option C (Incorrect):** `"Mumbai"` sorts after `"Bangalore"`, `"Chennai"`, and `"Hyderabad"`.
- **Option D (Incorrect):** `"Chennai"` sorts after `"Bangalore"`.

</details>

---

### 40. Question

`sales.csv` has 15 rows indexed `0` through `14` (`RangeIndex(0, 15)`). You run:

```python
idx_list = sales.iloc[-5:-1].index.tolist()
```

What exact list is returned in `idx_list`?

- [ ] **A.** `[10, 11, 12, 13]`
- [ ] **B.** `[10, 11, 12, 13, 14]`
- [ ] **C.** `[11, 12, 13, 14]`
- [ ] **D.** `[9, 10, 11, 12]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On a 15-row DataFrame (`0..14`), `-5` maps to `15 - 5 = 10` and `-1` maps to `15 - 1 = 14`. Because `.iloc` excludes the stop position `14`, it returns `[10, 11, 12, 13]`.
- **Option B (Incorrect):** Position `14` (`-1`) is excluded by `iloc[-5:-1]`.
- **Option C (Incorrect):** `-5` starts at `10`, not `11`.
- **Option D (Incorrect):** `15 - 5 = 10`, not `9`.

</details>

---

### 41. Question

Trace this code on `employees.csv` (10 rows):

```rust
101, Rahul,  IT,      25, Male,   45000
102, Priya,  HR,      28, Female, 52000
103, Amit,   IT,      30, Male,   65000
104, Sneha,  Finance, 26, Female, 48000
105, Kiran,  Sales,   32, Male,   58000
106, Anjali, IT,      27, Female, NaN
107, Vikram, Finance, 35, Male,   75000
108, Meena,  HR,      29, Female, 55000
109, Arjun,  Sales,   24, Male,   38000
110, Divya,  IT,      31, Female, 70000
```

```python
names = emp.loc[emp["salary"].notna() & (emp["age"] < 28), "name"].tolist()
```

What exact list is stored in `names`?

- [ ] **A.** `['Rahul', 'Sneha', 'Anjali', 'Arjun']`
- [ ] **B.** `['Rahul', 'Sneha', 'Arjun']`
- [ ] **C.** `['Rahul', 'Priya', 'Sneha', 'Arjun']`
- [ ] **D.** `['Rahul', 'Arjun']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Anjali` (`27`) has `salary = NaN`, which fails `emp["salary"].notna()`.
- **Option B (Correct):** Employees with `age < 28` are `Rahul (25)`, `Sneha (26)`, `Anjali (27)`, and `Arjun (24)`. Filtering with `salary.notna()` drops `Anjali`, leaving `['Rahul', 'Sneha', 'Arjun']`.
- **Option C (Incorrect):** `Priya` is `28`, which fails `< 28`.
- **Option D (Incorrect):** `Sneha` (`26`, `48000`) satisfies both conditions.

</details>

---

### 42. Question

Examine `sales.csv` (15 rows, 8 columns) when transposed via `.T`:

```python
t_df = sales.T
```

Which statements about `t_df` are true?

- [ ] **A.** `t_df.shape` is `(8, 15)`
- [ ] **B.** `t_df.index.tolist()` equals the original `sales.columns.tolist()` (`8` items)
- [ ] **C.** `t_df.columns.tolist()` equals `list(range(15))`
- [ ] **D.** `t_df.loc["product", 0]` returns `'Laptop'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Transposing swaps `(15, 8)` into `(8, 15)`.
- **Option B (Correct):** Original column names become row index labels of `t_df`.
- **Option C (Correct):** Original row index labels `0..14` become column headers of `t_df`.
- **Option D (Correct):** Row label `"product"` and column label `0` (first order `1001`) holds `'Laptop'`.

</details>

---

### 43. Question

On `employees.csv` (10 rows, 8 columns), there are `4` `IT` rows and `2` `Finance` rows. You run:

```python
sub = emp[emp["department"].isin(["IT", "Finance"])].reset_index()
```

What is `sub.shape`?

- [ ] **A.** `(6, 8)`
- [ ] **B.** `(6, 9)`
- [ ] **C.** `(4, 9)`
- [ ] **D.** `(6, 10)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Without `drop=True`, `.reset_index()` inserts the old index as an extra column `"index"`, changing `8` columns to `9`.
- **Option B (Correct):** `4 + 2 = 6` rows, and `8 + 1 = 9` columns -> `(6, 9)`.
- **Option C (Incorrect):** Both `IT` (`4`) and `Finance` (`2`) are selected (`6` rows).
- **Option D (Incorrect):** Only one `"index"` column is added (`8 + 1 = 9`).

</details>

---

### 44. Question

In `t.ipynb` Cell 6 on `employee_data.csv`:

```python
vc = df["city"].value_counts()
# city
# Hyderabad    7
# Chennai      4
# Bangalore    3
# Mumbai       3
# Pune         2
```

What does `vc.iloc[1:4].to_dict()` evaluate to?

- [ ] **A.** `{'Hyderabad': 7, 'Chennai': 4, 'Bangalore': 3}`
- [ ] **B.** `{'Chennai': 4, 'Bangalore': 3, 'Mumbai': 3}`
- [ ] **C.** `{'Chennai': 4, 'Bangalore': 3, 'Mumbai': 3, 'Pune': 2}`
- [ ] **D.** `{'Hyderabad': 7, 'Chennai': 4, 'Bangalore': 3, 'Mumbai': 3}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is `vc.iloc[0:3]`.
- **Option B (Correct):** `vc` is a Series indexed by city names; `.iloc[1:4]` selects positional entries `1, 2, 3` (`Chennai: 4, Bangalore: 3, Mumbai: 3`), excluding position `4` (`Pune`).
- **Option C (Incorrect):** Position `4` (`Pune`) is excluded by `1:4`.
- **Option D (Incorrect):** Position `0` (`Hyderabad`) is excluded by `1:4`.

</details>

---

### 45. Question

Trace this date-string filter on `customers.csv` (8 rows):

```rust
C101,Ravi,Hyderabad,29,2024-01-10
C102,John,Bangalore,34,2023-05-15
C103,Anu,Chennai,25,2024-03-20
C104,David,Mumbai,40,2022-11-12
C105,Priya,Hyderabad,31,2023-08-25
C106,Karthik,Pune,28,2024-06-18
C107,Swathi,Bangalore,26,2024-09-05
C108,Manoj,Chennai,38,2022-04-10
```

```python
ids_2024 = cust.loc[cust["registration_date"] >= "2024-01-01", "customer_id"].tolist()
```

What is `len(ids_2024)` and what are its elements?

- [ ] **A.** `4`: `['C101', 'C103', 'C106', 'C107']`
- [ ] **B.** `3`: `['C103', 'C106', 'C107']`
- [ ] **C.** `5`: `['C101', 'C103', 'C105', 'C106', 'C107']`
- [ ] **D.** `0`: ISO strings cannot be compared with `>=` without `parse_dates`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `YYYY-MM-DD` strings sort chronologically lexicographically, so `>= "2024-01-01"` matches `C101 (2024-01-10)`, `C103 (2024-03-20)`, `C106 (2024-06-18)`, and `C107 (2024-09-05)` (`4` rows).
- **Option B (Incorrect):** `2024-01-10` (`C101`) is `>= 2024-01-01`.
- **Option C (Incorrect):** `C105` registered in `2023-08-25`.
- **Option D (Incorrect):** ISO-formatted `YYYY-MM-DD` strings compare cleanly in Python/Pandas (as shown in `Pre-Notes.md` Section D).

</details>

---

### 46. Question

On `employees.csv` with columns `['employee_id', 'name', 'department', 'age', 'gender', 'salary', 'joining_date', 'city']` and 10 rows (`RangeIndex(0, 10)`), trace:

```python
block = emp.loc[2:5, "age":"city"]
```

How many rows and columns are in `block` (`block.shape`)?

- [ ] **A.** `(4, 5)`
- [ ] **B.** `(3, 4)`
- [ ] **C.** `(4, 4)`
- [ ] **D.** `(3, 5)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.loc` is inclusive on both axes: rows `2, 3, 4, 5` (`4` rows) and columns `"age", "gender", "salary", "joining_date", "city"` (`5` columns) -> `(4, 5)`.
- **Option B (Incorrect):** `.loc` never excludes endpoints (`2:5` is 4 rows, `"age":"city"` is 5 cols).
- **Option C (Incorrect):** `"age"` through `"city"` inclusive spans 5 columns, not 4.
- **Option D (Incorrect):** Row slice `2:5` under `.loc` gives 4 rows, not 3.

</details>

---

### 47. Question

Trace this sorting + filtering pipeline on `employee_data.csv` where the `Finance` rows are:
- `104 Sneha`: `salary = 48000`
- `107 Vikram`: `salary = 75000`
- `114 Anu`: `salary = 49000`
- `118 David`: `salary = 90000`

```python
ordered = df.sort_values(["department", "salary"], ascending=[True, False])
fin_names = ordered.loc[ordered["department"] == "Finance", "name"].tolist()
```

What exact list is stored in `fin_names`?

- [ ] **A.** `['David', 'Vikram', 'Anu', 'Sneha']`
- [ ] **B.** `['Sneha', 'Anu', 'Vikram', 'David']`
- [ ] **C.** `['Sneha', 'Vikram', 'Anu', 'David']`
- [ ] **D.** `['David', 'Vikram', 'Sneha', 'Anu']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Within `department == "Finance"`, `salary` is sorted descending (`ascending=False`): `David (90000)`, `Vikram (75000)`, `Anu (49000)`, `Sneha (48000)`.
- **Option B (Incorrect):** That is ascending salary order.
- **Option C (Incorrect):** That is original file row order without sorting.
- **Option D (Incorrect):** `Anu` (`49000`) earns more than `Sneha` (`48000`).

</details>

---

### 48. Question

In `sales.csv` (15 rows, `order_id` `1001` through `1015`), the `unit_price` per order is:
- `1001: 55000`, `1002: 18000`, `1003: 1200`, `1004: 500`, `1005: 7500`
- `1006: 55000`, `1007: 18000`, `1008: 12000`, `1009: 500`, `1010: 55000`
- `1011: 7500`, `1012: 1200`, `1013: 12000`, `1014: 18000`, `1015: 55000`

How many rows are returned by `sales[sales["unit_price"].between(1000, 20000)]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9`

#### Explanations:
- Orders outside `[1000, 20000]` are:
  - `55000`: `1001, 1006, 1010, 1015` (4 orders)
  - `500`: `1004, 1009` (2 orders)
- Total excluded = `4 + 2 = 6` orders.
- Matching orders (`1002, 1003, 1005, 1007, 1008, 1011, 1012, 1013, 1014`) = `15 - 6 = 9`.

</details>

---

### 49. Question

Trace this three-condition filter on `sales.csv` where the 6 `South` + `Electronics` orders are:
- `1001: Laptop, qty=2`
- `1007: Mobile, qty=4`
- `1008: Monitor, qty=2`
- `1010: Laptop, qty=1`
- `1013: Monitor, qty=3`
- `1015: Laptop, qty=2`

```python
res = sales[
    (sales["category"] == "Electronics")
    & (sales["region"] == "South")
    & (sales["quantity"] >= 2)
]
```

Which statements about `res` are true?

- [ ] **A.** `len(res)` equals `5`
- [ ] **B.** `res["quantity"].sum()` equals `13`
- [ ] **C.** Only order `1010` is dropped from the 6 `South` `Electronics` orders
- [ ] **D.** `res.shape` is `(5, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1001, 1007, 1008, 1013, 1015` match `quantity >= 2` -> `5` rows.
- **Option B (Correct):** `2 + 4 + 2 + 3 + 2 = 13`.
- **Option C (Correct):** Only `1010` has `quantity = 1 < 2`.
- **Option D (Incorrect):** `sales[mask]` preserves all `8` columns of `sales.csv`, so `res.shape` is `(5, 8)`, not `(5, 3)`.

</details>

---

### 50. Question

In `Pandas.ipynb` (the 7-row `employees.csv` DataFrame `df` with `RangeIndex(0, 7)` and 6 columns), trace:

```python
out = (
    df.loc[df["department"].isin(["HR", "Finance"]), ["emp_id", "name", "department"]]
      .sort_values("emp_id", ascending=False)
      .reset_index(drop=True)
)
```

Given that the matching rows in `df` are `0: (101, Alice, HR)`, `3: (104, Diana, HR)`, and `4: (105, Eve, Finance)`:

What are `out.shape`, `out.index.tolist()`, and `out.loc[0, "name"]`?

- [ ] **A.** `(3, 3)`, `[0, 1, 2]`, and `'Eve'`
- [ ] **B.** `(3, 3)`, `[4, 3, 0]`, and `'Eve'`
- [ ] **C.** `(3, 4)`, `[0, 1, 2]`, and `'Eve'`
- [ ] **D.** `(3, 3)`, `[0, 1, 2]`, and `'Alice'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** 3 matching rows × 3 selected columns gives `(3, 3)`. Sorting `emp_id` descending puts `105 Eve` first, and `.reset_index(drop=True)` resets the index to `[0, 1, 2]` without adding a column, so `out.loc[0, "name"]` is `'Eve'`.
- **Option B (Incorrect):** `reset_index(drop=True)` resets `[4, 3, 0]` to `[0, 1, 2]`.
- **Option C (Incorrect):** Because `drop=True`, no extra `"index"` column is created, so column count stays `3`.
- **Option D (Incorrect):** `ascending=False` puts `105 Eve` at row `0` and `101 Alice` at row `2`.

</details>

---
