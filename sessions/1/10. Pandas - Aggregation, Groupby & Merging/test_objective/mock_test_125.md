### 1. Question

```python
df.groupby("department")["salary"].mean()
```

What type of object does the expression `df.groupby("department")["salary"].mean()` return in Pandas?

- [ ] **A.** A `DataFrame` with `"department"` and `"salary"` as regular columns
- [ ] **B.** A `Series` indexed by the unique values of `"department"`
- [ ] **C.** A `DataFrameGroupBy` lazy object waiting for `.compute()`
- [ ] **D.** A Python `dict` mapping each department name to its average salary

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Selecting a single column (`["salary"]`) after `groupby()` produces a 1D `Series`, not a `DataFrame`, unless you pass a list like `[["salary"]]` or use named aggregation in `.agg()`.
- **Option B (Correct):** Grouping by `"department"`, selecting the `"salary"` column, and calling `.mean()` returns a `pandas.core.series.Series` whose index contains the sorted unique `"department"` labels.
- **Option C (Incorrect):** `df.groupby("department")` itself is a `DataFrameGroupBy` object, and `df.groupby("department")["salary"]` is a `SeriesGroupBy` object; calling `.mean()` immediately evaluates the aggregation and returns a `Series`.
- **Option D (Incorrect):** Pandas aggregations return `Series` or `DataFrame` objects rather than native Python dictionaries unless `.to_dict()` is explicitly called.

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
df.groupby("department")["salary"].min().index
```

In what order do the index labels appear in `df.groupby("department")["salary"].min().index` by default?

- [ ] **A.** In order of first appearance in `df`: `['HR', 'Tech', 'Finance']`
- [ ] **B.** Sorted alphabetically: `['Finance', 'HR', 'Tech']`
- [ ] **C.** Sorted by ascending minimum salary: `['HR', 'Finance', 'Tech']`
- [ ] **D.** Sorted by descending group size: `['Tech', 'HR', 'Finance']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Order of first appearance only occurs if you pass `sort=False` to `groupby("department", sort=False)`.
- **Option B (Correct):** By default (`sort=True`), Pandas `groupby()` sorts the group keys alphabetically/ascending, yielding `Index(['Finance', 'HR', 'Tech'], dtype='object', name='department')`.
- **Option C (Incorrect):** `groupby()` sorts by the grouping key (`department`), not by the aggregated output values unless `.sort_values()` is chained afterward.
- **Option D (Incorrect):** Sorting by descending group frequency is the default behavior of `.value_counts()`, not `groupby()`.

</details>

---

### 3. Question

```python
summary = df.groupby("department").agg(
    headcount=("name", "count"),
    avg_salary=("salary", "mean")
)
```

Select every correct statement about the `summary` object created by the named aggregation above.

- [ ] **A.** `type(summary)` is `pandas.core.frame.DataFrame`
- [ ] **B.** `summary.index` is a `RangeIndex(start=0, stop=3, step=1)`
- [ ] **C.** `"department"` becomes the index of `summary` rather than a regular column
- [ ] **D.** Calling `summary.reset_index()` turns `"department"` back into a regular column

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Calling `.agg()` with named aggregations on a `DataFrameGroupBy` always returns a `DataFrame`.
- **Option B (Incorrect):** Before `reset_index()` is called, `summary.index` is `Index(['Finance', 'HR', 'Tech'], name='department')`, not a `RangeIndex`.
- **Option C (Correct):** By default (`as_index=True`), the grouping column `"department"` becomes the row index of the resulting `DataFrame`.
- **Option D (Correct):** `summary.reset_index()` moves the index (`department`) into a regular column and assigns a new `RangeIndex(start=0, stop=3, step=1)`.

</details>

---

### 4. Question

```python
summary = df.groupby("department").agg(
    headcount=("name", "count"),
    avg_salary=("salary", "mean")
)
summary_flat2 = summary.reset_index(drop=True)
```

What happens when `drop=True` is passed to `summary.reset_index(drop=True)`?

- [ ] **A.** Rows with `NaN` values in the index are dropped before resetting
- [ ] **B.** The `"department"` index is discarded completely instead of becoming a column
- [ ] **C.** The original `summary` DataFrame is mutated in place without returning anything
- [ ] **D.** Only the `"headcount"` column is retained in `summary_flat2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `reset_index(drop=True)` does not inspect or drop `NaN` values; `dropna()` handles missing values.
- **Option B (Correct):** Passing `drop=True` prevents the current index (`department`) from being inserted as a column in the DataFrame, discarding those group labels and leaving only `headcount` and `avg_salary` with a `RangeIndex`.
- **Option C (Incorrect):** `inplace=False` is the default for `reset_index()`, so it returns a new `DataFrame` (`summary_flat2`) and leaves `summary` unchanged.
- **Option D (Incorrect):** All data columns (`headcount`, `avg_salary`) remain intact; only the index labels are dropped.

</details>

---

### 5. Question

```python
idx = df.groupby("department")["salary"].idxmax()
top_earners = df.loc[idx]
```

Why is `idxmax()` paired with `df.loc[idx]` used instead of `df.groupby("department")["salary"].max()`?

- [ ] **A.** `.max()` raises a `TypeError` when the DataFrame contains string columns like `"name"`
- [ ] **B.** `.idxmax()` returns the row index labels of the maximum salary in each group, allowing `.loc[idx]` to retrieve the complete employee rows (including `"name"` and `"rating"`)
- [ ] **C.** `.max()` excludes the largest group from the calculation
- [ ] **D.** `.idxmax()` automatically drops duplicate salaries across departments

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `df.groupby("department")["salary"].max()` selects only `"salary"` and computes the maximum without error.
- **Option B (Correct):** `.max()` returns only the numeric maximum salary per department (`73000`, `52000`, `91000`), losing the employee's `"name"` and `"rating"`. `.idxmax()` returns the original row index labels (`4`, `0`, `2`), so `df.loc[idx]` fetches the full records of the top earners.
- **Option C (Incorrect):** `.max()` evaluates every group regardless of group size.
- **Option D (Incorrect):** `.idxmax()` returns the first index where the maximum occurs within each group; it does not filter duplicates across groups.

</details>

---

### 6. Question

```python
df["rating"].value_counts(normalize=True)
```

What does setting `normalize=True` in `Series.value_counts()` change in the output?

- [ ] **A.** It rescales the values using min-max normalization between 0 and 1
- [ ] **B.** It returns the relative proportions (fractions summing to 1.0) of each unique value instead of raw integer counts
- [ ] **C.** It sorts the output alphabetically by index instead of descending frequency
- [ ] **D.** It includes `NaN` entries in the returned Series by default

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `normalize=True` divides each value's count by the total count of non-null entries; it does not apply min-max scaling to the data values themselves.
- **Option B (Correct):** With `normalize=True`, `value_counts()` outputs proportions (e.g., `0.500000`, `0.333333`, `0.166667`) labeled `Name: proportion, dtype: float64` that sum to `1.0`.
- **Option C (Incorrect):** `sort=True` (descending by frequency/proportion) remains the default; `sort_index()` sorts by index.
- **Option D (Incorrect):** `dropna=True` remains the default even when `normalize=True`; you must pass `dropna=False` to include `NaN`.

</details>

---

### 7. Question

Which statements accurately compare `Series.unique()`, `Series.nunique()`, and `Series.value_counts()` in Pandas?

- [ ] **A.** `unique()` returns a NumPy array of distinct values in order of appearance
- [ ] **B.** `nunique()` returns a single integer representing the count of distinct non-null values
- [ ] **C.** `value_counts()` returns a `Series` sorted in descending order of frequency by default
- [ ] **D.** `nunique()` includes `NaN` as one of the unique values by default

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `df['department'].unique()` returns `array(['HR', 'Tech', 'Finance'], dtype=object)`, preserving the order in which each value first appeared.
- **Option B (Correct):** `df['department'].nunique()` returns `3`, counting distinct non-null values.
- **Option C (Correct):** `df['department'].value_counts()` returns a `Series` ordered from most frequent to least frequent (`Tech: 3, HR: 2, Finance: 1`).
- **Option D (Incorrect):** By default `nunique(dropna=True)` excludes `NaN`; passing `dropna=False` is required to count `NaN` as a distinct value.

</details>

---

### 8. Question

```python
data2 = {
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "smith", "klassen", "Aurora", "Franklin", np.nan],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech", np.nan, "HR", "Finance", np.nan, np.nan],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000, np.nan, np.nan, 74000, 50000, np.nan],
    "rating":     [4, 5, 5, 3, 4, 4, np.nan, 4, np.nan, 3, np.nan]
}
df2 = pd.DataFrame(data2)
```

Why do the `"salary"` and `"rating"` columns in `df2` automatically get stored as `float64` instead of `int64` when `np.nan` is present?

- [ ] **A.** Pandas converts every column with more than 10 rows to `float64`
- [ ] **B.** Standard `np.nan` is an IEEE 754 floating-point value, so NumPy-backed integer columns containing `np.nan` upcast to `float64`
- [ ] **C.** Passing a Python dictionary to `pd.DataFrame()` always forces numeric columns to `float64`
- [ ] **D.** Presence of `np.nan` in `"name"` forces all other columns in the DataFrame to become `float64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Row count has no bearing on `int64` vs `float64` dtype selection.
- **Option B (Correct):** Standard NumPy integer arrays (`int64`) cannot represent `np.nan`, which is a float sentinel. Consequently, Pandas upcasts `"salary"` (e.g., `52000.0`) and `"rating"` (`4.0`) to `float64`.
- **Option C (Incorrect):** When there are no missing values (as in `df`), integer lists in a dictionary remain `int64`.
- **Option D (Incorrect):** Column dtypes in Pandas are determined per column, not dictated by `"name"`.

</details>

---

### 9. Question

```python
df2.isnull().sum()
```

What does `df2.isnull().sum()` compute?

- [ ] **A.** The sum of all numeric values in non-null rows
- [ ] **B.** A `Series` containing the number of missing (`NaN`/`None`) values in each column
- [ ] **C.** A single integer representing the total number of cells with missing values across the entire DataFrame
- [ ] **D.** A boolean `DataFrame` of the same shape as `df2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.isnull()` converts every cell to `True` or `False` before `.sum()` is applied, so original numeric values are not summed.
- **Option B (Correct):** `.isnull()` returns a boolean DataFrame (`True` = 1 for missing, `False` = 0 for present). Calling `.sum()` sums column-wise (`axis=0`) by default, returning the missing-value count per column as a `Series`.
- **Option C (Incorrect):** Getting a single total across the entire DataFrame requires chaining a second `.sum()` (`df2.isnull().sum().sum()`).
- **Option D (Incorrect):** `df2.isnull()` alone returns the boolean DataFrame; `.sum()` reduces it to a 1D `Series`.

</details>

---

### 10. Question

```python
df2.isnull().mean() * 100
```

What does the expression `df2.isnull().mean() * 100` represent?

- [ ] **A.** The average non-null value in each column scaled by 100
- [ ] **B.** The percentage of missing values in each column
- [ ] **C.** The total count of missing values multiplied by 100
- [ ] **D.** The percentage of rows that have zero missing values

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.isnull()` produces `True`/`False` booleans, so `.mean()` averages 1s and 0s rather than the column's original values.
- **Option B (Correct):** Taking the `.mean()` of a boolean indicator (`1` for `NaN`, `0` for non-null) computes the proportion of missing values per column (`missing_count / total_rows`), and multiplying by `100` converts it to a percentage.
- **Option C (Incorrect):** `.sum() * 100` would scale the raw counts; `.mean() * 100` divides by the number of rows first.
- **Option D (Incorrect):** It measures the percentage of *missing* entries per column, not complete rows.

</details>

---

### 11. Question

Which statements about `df2.dropna()` parameters are true?

- [ ] **A.** `df2.dropna()` uses `how='any'` by default, dropping any row that has at least one `NaN`
- [ ] **B.** `df2.dropna(how='all')` only drops rows where every single column is `NaN`
- [ ] **C.** `df2.dropna(subset=['salary'])` drops a row only if `"salary"` is `NaN`, even if other columns like `"rating"` are `NaN`
- [ ] **D.** `df2.dropna(how='all')` drops rows that have missing values in at least two columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The default behavior of `dropna()` is `axis=0, how='any'`, removing any row containing one or more missing values.
- **Option B (Correct):** With `how='all'`, a row is removed only if all of its values are `NaN` (such as an entirely blank row).
- **Option C (Correct):** `subset=['salary']` restricts the `NaN` check strictly to the `"salary"` column, preserving rows with `NaN` only in `"department"` or `"rating"`.
- **Option D (Incorrect):** `how='all'` requires *every* column in the row to be `NaN`, not merely two columns. To require a minimum number of non-null values, the `thresh` parameter is used.

</details>

---

### 12. Question

```python
df2.fillna({"salary": 0, "rating": 3})
```

What does passing a dictionary to `df2.fillna()` accomplish?

- [ ] **A.** It replaces `0` with `NaN` in `"salary"` and `3` with `NaN` in `"rating"`
- [ ] **B.** It fills missing values in `"salary"` with `0` and missing values in `"rating"` with `3`, leaving missing values in other columns untouched
- [ ] **C.** It drops all columns not listed in the dictionary (`"name"` and `"department"`)
- [ ] **D.** It modifies `df2` permanently even without `inplace=True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `fillna()` replaces `NaN` with the specified values, not the reverse (`.replace()` replaces specific non-null values).
- **Option B (Correct):** Passing a column-to-value mapping allows per-column imputation: `NaN` in `"salary"` becomes `0.0`, `NaN` in `"rating"` becomes `3.0`, and `NaN` in `"name"` or `"department"` remains `NaN`.
- **Option C (Incorrect):** Unlisted columns are retained as-is with their existing values and `NaN`s.
- **Option D (Incorrect):** Like most Pandas methods, `fillna()` defaults to `inplace=False` and returns a new `DataFrame`.

</details>

---

### 13. Question

```python
df2.dropna(inplace=True)
```

What is the return value of `df2.dropna(inplace=True)`, and what happens to `df2`?

- [ ] **A.** It returns the cleaned `DataFrame` and leaves `df2` unchanged
- [ ] **B.** It returns `None` and mutates `df2` directly to remove rows with missing values
- [ ] **C.** It returns a boolean mask of dropped rows and mutates `df2`
- [ ] **D.** It raises a `ValueError` unless assigned to a new variable

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That describes `inplace=False` (the default), not `inplace=True`.
- **Option B (Correct):** When `inplace=True`, Pandas modifies `df2` directly in memory and returns `None` to prevent accidental method chaining on an in-place mutation.
- **Option C (Incorrect):** `dropna(inplace=True)` never returns a boolean mask.
- **Option D (Incorrect):** Assigning `df2 = df2.dropna(inplace=True)` is actually an anti-pattern that overwrites `df2` with `None`; calling it as a standalone statement is valid.

</details>

---

### 14. Question

```python
data4 = {
    "name":       ["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 85000, None, 73000, 91000],
    "rating":     [4, 5, 5, 3, None, 4]
}
df4 = pd.DataFrame(data4)
df4.drop_duplicates()
```

By default, which duplicate row does `df4.drop_duplicates()` keep when two rows are identical?

- [ ] **A.** Neither duplicate row is kept (`keep=False`)
- [ ] **B.** Only the first occurrence is kept (`keep='first'`), and subsequent duplicates are dropped
- [ ] **C.** Only the last occurrence is kept (`keep='last'`)
- [ ] **D.** It averages the numeric values of the duplicate rows into one row

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `keep=False` drops *all* occurrences of duplicated rows, which is not the default.
- **Option B (Correct):** `drop_duplicates()` defaults to `keep='first'`, so row index `1` (`Bob, Tech, 85000.0, 5.0`) is kept and row index `2` is dropped.
- **Option C (Incorrect):** Keeping the last occurrence requires explicitly passing `keep='last'`.
- **Option D (Incorrect):** `drop_duplicates()` performs row filtering, not numerical aggregation.

</details>

---

### 15. Question

In `df4.duplicated()`, how are `NaN` values across two otherwise identical rows treated by default?

- [ ] **A.** Two `NaN` values in the same column are treated as equal when checking for duplicate rows
- [ ] **B.** Two `NaN` values are never equal, so rows with any `NaN` are never flagged as duplicates
- [ ] **C.** `duplicated()` raises a `TypeError` if the DataFrame contains `NaN`
- [ ] **D.** Rows containing `NaN` are automatically flagged as `True` regardless of other values

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unlike standard floating-point equality (`np.nan == np.nan` is `False`), Pandas `duplicated()` and `drop_duplicates()` treat `NaN` in the same position across two rows as matching/equal.
- **Option B (Incorrect):** Pandas intentionally handles `NaN` as equal to `NaN` during duplicate detection so identical incomplete rows can be deduplicated.
- **Option C (Incorrect):** `duplicated()` handles `NaN` cleanly without raising an error.
- **Option D (Incorrect):** Unique rows with `NaN` (like `Diana` and `Eve` in `df4`) evaluate to `False` in `df4.duplicated()`.

</details>

---

### 16. Question

```python
inner: only matching keys in both
left: All rows from left + matches from right
right: All rows from right + matches from left
outer: all from both
```

Which join types preserve unmatched rows from at least one of the input DataFrames (filling missing columns from the other side with `NaN`)?

- [ ] **A.** `inner`
- [ ] **B.** `left`
- [ ] **C.** `right`
- [ ] **D.** `outer`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** An `inner` join keeps strictly keys present in *both* DataFrames and discards all unmatched rows.
- **Option B (Correct):** A `left` join keeps all rows from the left DataFrame, placing `NaN` in right-side columns when no match exists.
- **Option C (Correct):** A `right` join keeps all rows from the right DataFrame, placing `NaN` in left-side columns when no match exists.
- **Option D (Correct):** An `outer` (full outer) join keeps all rows from both DataFrames, filling `NaN` wherever a key is missing in either table.

</details>

---

### 17. Question

```python
pd.merge(orders, customers, on="cust_id")
```

If the `how` argument is omitted in `pd.merge()`, which join type does Pandas perform by default?

- [ ] **A.** `left`
- [ ] **B.** `inner`
- [ ] **C.** `outer`
- [ ] **D.** `right`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `how='left'` is the default for `DataFrame.join()`, not for `pd.merge()`.
- **Option B (Correct):** `pd.merge()` and `DataFrame.merge()` default to `how='inner'`, returning only rows whose key exists in both tables.
- **Option C (Incorrect):** `how='outer'` must be explicitly specified in `pd.merge()`.
- **Option D (Incorrect):** `how='right'` is never the default in `pd.merge()`.

</details>

---

### 18. Question

```python
customers.set_index("cust_id").join(orders.set_index("cust_id"), how="inner")
```

What is the key behavioral difference between `df1.join(df2)` and `pd.merge(df1, df2)` when using their default arguments?

- [ ] **A.** `df1.join(df2)` joins on the DataFrames' row indices and defaults to `how='left'`, whereas `pd.merge()` joins on common columns and defaults to `how='inner'`
- [ ] **B.** `df1.join(df2)` always performs an `outer` join while `pd.merge()` performs a `left` join
- [ ] **C.** `df1.join(df2)` cannot handle duplicate index values such as `'C01'` appearing twice
- [ ] **D.** `pd.merge()` modifies `df1` in place, whereas `df1.join(df2)` returns a copy

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.join()` is index-based by default (`on=None` uses the caller's index and joins against the other's index) with `how='left'`, while `pd.merge()` matches overlapping column names by default with `how='inner'`.
- **Option B (Incorrect):** Neither uses `outer` as its default.
- **Option C (Incorrect):** As demonstrated in the notebook (`cust_id` `'C01'` appears twice in the joined output), `.join()` handles one-to-many duplicate indices cleanly.
- **Option D (Incorrect):** Neither `pd.merge()` nor `.join()` mutates the original DataFrame in place.

</details>

---

### 19. Question

```python
df_q1 = pd.DataFrame({"product": ["A", "B"], "sales": [100, 200]})
df_q2 = pd.DataFrame({"product": ["A", "C"], "sales": [300, 400]})
pd.concat([df_q1, df_q2])
```

What happens to the row index when `pd.concat([df_q1, df_q2])` is called without `ignore_index=True`?

- [ ] **A.** Pandas automatically renumbers the index to `0, 1, 2, 3`
- [ ] **B.** The original row indices from each DataFrame are preserved, resulting in duplicate index labels `0, 1, 0, 1`
- [ ] **C.** Pandas raises a `ValueError` due to overlapping index labels
- [ ] **D.** Duplicate index labels are automatically dropped so only 2 rows remain

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sequential renumbering `0, 1, 2, 3` only happens when `ignore_index=True` is passed.
- **Option B (Correct):** By default (`ignore_index=False`), `pd.concat()` preserves the original indices of each piece, producing index `[0, 1, 0, 1]`.
- **Option C (Incorrect):** Overlapping indices are allowed unless `verify_integrity=True` is explicitly set.
- **Option D (Incorrect):** `pd.concat()` stacks all rows and never drops rows with matching index labels.

</details>

---

### 20. Question

Select every true statement about `pd.concat([df1, df2], axis=...)` in Pandas.

- [ ] **A.** By default, `axis=0` stacks DataFrames vertically (row-wise), aligning columns by name
- [ ] **B.** Setting `axis=1` concatenates DataFrames horizontally (column-wise), aligning rows by index
- [ ] **C.** If `df1` and `df2` have partially non-overlapping column names under `axis=0`, Pandas raises a `KeyError`
- [ ] **D.** Setting `ignore_index=True` resets the axis along which concatenation occurs to `0, 1, ..., n-1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `axis=0` is the default, appending rows vertically and matching columns by their labels.
- **Option B (Correct):** `axis=1` places DataFrames side by side, aligning rows by their index labels.
- **Option C (Incorrect):** With default `join='outer'`, non-overlapping columns are kept and missing entries are filled with `NaN` rather than raising an error.
- **Option D (Correct):** `ignore_index=True` discards the original labels along the concatenation axis (`0` for rows, `1` for columns) and replaces them with `RangeIndex(0, n)`.

</details>

---

### 21. Question

```python
df = pd.DataFrame({
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000]
})
```

In Pandas `groupby()`, what are the three conceptual phases of the split-apply-combine pattern executed by `df.groupby("department")["salary"].sum()`?

- [ ] **A.** Split rows into groups by `"department"`, apply `.sum()` independently to each group's `"salary"`, and combine the per-group results into a `Series`
- [ ] **B.** Sort the DataFrame in place, filter out duplicate salaries, and merge back with the original table
- [ ] **C.** Concatenate columns horizontally, drop missing values, and pivot the table
- [ ] **D.** Apply `.sum()` to the entire DataFrame first, then divide equally among departments

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pandas `groupby()` follows split-apply-combine: partition the data into groups by key (`split`), compute a function per group (`apply`), and assemble the results into a new `Series` or `DataFrame` (`combine`).
- **Option B (Incorrect):** `groupby()` does not mutate the original DataFrame or filter out duplicate values.
- **Option C (Incorrect):** Concatenation, `dropna`, and pivoting are separate operations not performed by `groupby().sum()`.
- **Option D (Incorrect):** Summing first and dividing equally ignores actual per-department values.

</details>

---

### 22. Question

```python
df2["salary"].isna()
```

How does `df2["salary"].isna()` differ from `df2["salary"].isnull()` in Pandas?

- [ ] **A.** `.isna()` detects only `None`, whereas `.isnull()` detects only `np.nan`
- [ ] **B.** `.isna()` returns indices of missing values, whereas `.isnull()` returns a boolean Series
- [ ] **C.** They are exact aliases in Pandas and behave identically on all inputs
- [ ] **D.** `.isnull()` is deprecated and raises a `FutureWarning` in Pandas

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Both `.isna()` and `.isnull()` detect `np.nan`, `None`, `pd.NA`, and `pd.NaT`.
- **Option B (Incorrect):** Both return a boolean `Series` (or `DataFrame` when called on a DataFrame).
- **Option C (Correct):** In Pandas, `isnull()` is literally an alias for `isna()` with identical behavior and performance.
- **Option D (Incorrect):** Neither `.isnull()` nor `.isna()` is deprecated.

</details>

---

### 23. Question

```python
df.groupby("department")["salary"].count()
```

Suppose the `"HR"` department has 3 employees, and 1 of them has `salary = NaN`. What does `.groupby("department")["salary"].count()` report for `"HR"` compared to `.groupby("department").size()`?

- [ ] **A.** `.count()` returns `2` (non-null salaries only), whereas `.size()` returns `3` (total rows in `"HR"`)
- [ ] **B.** Both `.count()` and `.size()` return `3`
- [ ] **C.** Both `.count()` and `.size()` return `2`
- [ ] **D.** `.count()` returns `1` (the `NaN` count), whereas `.size()` returns `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** GroupBy `.count()` counts only non-null (`non-NaN`) entries in the selected column (`2`), whereas `.size()` returns the total number of rows per group including `NaN` (`3`).
- **Option B (Incorrect):** `.count()` always excludes `NaN` values.
- **Option C (Incorrect):** `.size()` includes rows containing `NaN` in the group count.
- **Option D (Incorrect):** `.count()` counts non-null values, not `NaN` values.

</details>

---

### 24. Question

```python
df.groupby("department").agg(
    headcount=("name", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
    avg_rating=("rating", "mean")
)
```

Which statements are true regarding Pandas named aggregation syntax `new_col=("source_col", "agg_func")` inside `.agg()`?

- [ ] **A.** It prevents a MultiIndex in the column headers, creating clean single-level column names like `"headcount"` and `"avg_salary"`
- [ ] **B.** Each tuple specifies `(column_name, aggregation_function)` in that exact order
- [ ] **C.** Multiple aggregations can be applied to the same source column (such as `"mean"` and `"max"` on `"salary"`) under distinct output names
- [ ] **D.** Named aggregation only works when grouping by a single column and fails on multi-column `groupby(["dept", "city"])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Unlike passing a dict of lists (`{"salary": ["mean", "max"]}`), which produces MultiIndex columns, named aggregation creates flat, single-level column labels.
- **Option B (Correct):** The tuple syntax is strictly `(source_column, agg_func)`, e.g., `avg_salary=("salary", "mean")`.
- **Option C (Correct):** Here `"salary"` is aggregated twice (`avg_salary` and `max_salary`) without conflict because each output has its own keyword name.
- **Option D (Incorrect):** Named aggregation works identically whether grouping by one column or multiple columns.

</details>

---

### 25. Question

```python
orders.merge(customers, on="cust_id", how="left")
```

If `orders` has a key `"C99"` that does not exist in `customers`, and `customers` has a key `"C04"` that does not exist in `orders`, which keys appear in the `left` join above?

- [ ] **A.** Only `"C01"`, `"C02"`, `"C03"` (matching keys)
- [ ] **B.** All keys from `orders` (including `"C99"` with `NaN` for customer columns), while `"C04"` from `customers` is excluded
- [ ] **C.** All keys from `customers` (including `"C04"`), while `"C99"` is excluded
- [ ] **D.** Both `"C99"` and `"C04"` appear with `NaN` on their unmatched sides

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Keeping only matching keys describes `how="inner"`.
- **Option B (Correct):** Because `orders` is the left table, `how="left"` keeps every row in `orders` (including `"C99"`, filling `name` and `city` with `NaN`) and omits unmatched rows from the right table (`"C04"`).
- **Option C (Incorrect):** Keeping all rows from `customers` and dropping `"C99"` describes `how="right"` (with `orders` on the left).
- **Option D (Incorrect):** Keeping both `"C99"` and `"C04"` describes `how="outer"`.

</details>

---
### 26. Question

```python
df2.loc[6, "salary"] = 1
```

In `df2`, why is `.loc[6, "salary"] = 1` preferred over chained indexing like `df2[df2["name"] == "smith"]["salary"] = 1`?

- [ ] **A.** `.loc` directly mutates the underlying DataFrame cell cleanly, whereas chained indexing can operate on a copy and trigger a `SettingWithCopyWarning` or fail to update `df2`
- [ ] **B.** Chained indexing is invalid syntax in Python and always raises a `SyntaxError`
- [ ] **C.** `.loc` automatically converts `"salary"` back to `int64`
- [ ] **D.** Chained indexing deletes row 6 instead of updating it

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `df2.loc[row_label, col_label] = val` performs single-step label-based assignment directly on `df2`. Chained indexing (`df[cond][col] = val`) may modify a temporary copy rather than `df2` and triggers `SettingWithCopyWarning` (or `ChainedAssignmentError` in newer Pandas).
- **Option B (Incorrect):** Chained indexing is syntactically valid Python, even though it is an anti-pattern for assignment.
- **Option C (Incorrect):** Assigning `1` to a `float64` column stores `1.0` and keeps the `float64` dtype because other rows still contain `NaN`.
- **Option D (Incorrect):** Chained indexing never deletes rows.

</details>

---

### 27. Question

```python
df3 = df2.dropna()
```

Why does `df2` still contain all 11 rows (including `NaN` rows) immediately after executing `df3 = df2.dropna()`?

- [ ] **A.** `dropna()` only drops rows when `axis=1` is specified
- [ ] **B.** `dropna()` defaults to `inplace=False`, so it returns a new cleaned DataFrame (`df3`) while leaving `df2` untouched
- [ ] **C.** Assigning the output to `df3` cancels the deletion on `df2`
- [ ] **D.** `dropna()` skips rows if `"name"` is non-null

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `axis=0` (row-wise dropping) is already the default for `dropna()`; `axis=1` would drop columns.
- **Option B (Correct):** With the default `inplace=False`, `df2.dropna()` creates and returns a new DataFrame containing only complete rows (`df3`), keeping the original `df2` intact with 11 rows.
- **Option C (Incorrect):** Variable assignment does not alter how `dropna()` behaves; `inplace=False` is the reason `df2` stays unchanged.
- **Option D (Incorrect):** By default `how='any'`, any row with at least one `NaN` in *any* column is dropped in `df3`, even if `"name"` is present.

</details>

---

### 28. Question

```python
df.groupby("department")["salary"].agg(["mean", "median", "std"])
```

Which statements describe what happens when passing a list of aggregation functions (`["mean", "median", "std"]`) to a `SeriesGroupBy` object?

- [ ] **A.** It returns a `DataFrame` rather than a `Series`
- [ ] **B.** The column names of the returned `DataFrame` are `"mean"`, `"median"`, and `"std"`
- [ ] **C.** The index of the returned `DataFrame` contains the unique `"department"` values
- [ ] **D.** Passing a list of functions raises a `ValueError` unless named tuples are used

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Aggregating a single selected column (`SeriesGroupBy`) with multiple functions in a list promotes the result from a `Series` to a `DataFrame`.
- **Option B (Correct):** Each function name in the list becomes a column in the output `DataFrame`.
- **Option C (Correct):** The group key (`department`) remains the row index by default.
- **Option D (Incorrect):** Passing a list of aggregation names or callables to `.agg()` is standard supported syntax.

</details>

---

### 29. Question

```python
pd.merge(orders, customers, on="cust_id", how="left")
# vs
orders.merge(customers, on="cust_id", how="left")
```

How do the top-level function `pd.merge(orders, customers, ...)` and the method `orders.merge(customers, ...)` compare?

- [ ] **A.** `pd.merge()` requires `how="inner"`, whereas `orders.merge()` requires `how="left"`
- [ ] **B.** They are functionally equivalent, with `orders` serving as the left DataFrame and `customers` as the right DataFrame in both
- [ ] **C.** `orders.merge()` mutates `orders` in place while `pd.merge()` returns a copy
- [ ] **D.** `pd.merge()` drops duplicate keys automatically while `orders.merge()` keeps them

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both support identical `how` values (`inner`, `left`, `right`, `outer`, `cross`) and both default to `how="inner"`.
- **Option B (Correct):** As shown in Cells 81 and 84 of the notebook, `orders.merge(customers, on="cust_id", how="left")` is simply the DataFrame method wrapper around `pd.merge(orders, customers, on="cust_id", how="left")` and produces the exact same output.
- **Option C (Incorrect):** Neither modifies `orders` in place.
- **Option D (Incorrect):** Both preserve duplicate keys identically.

</details>

---

### 30. Question

```python
df1 = pd.DataFrame({"id": [1, 2], "val": [10, 20]})
df2 = pd.DataFrame({"id": [1, 2], "val": [100, 200]})
pd.merge(df1, df2, on="id")
```

When two DataFrames share a non-key column with the same name (`"val"`), what does `pd.merge(df1, df2, on="id")` do by default?

- [ ] **A.** It raises a `MergeError` because column names collide
- [ ] **B.** It overwrites `df1["val"]` with `df2["val"]`
- [ ] **C.** It keeps both columns and appends default suffixes `_x` and `_y` (`"val_x"` and `"val_y"`)
- [ ] **D.** It sums the two `"val"` columns into one column

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Pandas resolves overlapping non-key column names automatically using the `suffixes=("_x", "_y")` parameter.
- **Option B (Incorrect):** Neither column is overwritten or dropped.
- **Option C (Correct):** By default, `suffixes=("_x", "_y")` renames the left table's `"val"` to `"val_x"` and the right table's `"val"` to `"val_y"`.
- **Option D (Incorrect):** Merging never aggregates or sums column values automatically.

</details>

---

### 31. Question

```python
customers_renamed = customers.rename(columns={"cust_id": "customer_code"})
```

If `customers_renamed` uses `"customer_code"` while `orders` uses `"cust_id"`, which arguments must be passed to `pd.merge(orders, customers_renamed, ...)` instead of `on="cust_id"`?

- [ ] **A.** `left_on="cust_id", right_on="customer_code"`
- [ ] **B.** `on=["cust_id", "customer_code"]`
- [ ] **C.** `left_index=True, right_index=True`
- [ ] **D.** `key_left="cust_id", key_right="customer_code"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When join keys have different column names in the two tables, `left_on` specifies the key column in the left DataFrame (`orders`) and `right_on` specifies the key column in the right DataFrame (`customers_renamed`).
- **Option B (Incorrect):** Passing a list to `on=` requires *both* columns in the list to exist in *both* DataFrames as a composite key.
- **Option C (Incorrect):** `left_index=True, right_index=True` joins on the DataFrames' row indices, not named columns.
- **Option D (Incorrect):** `key_left` and `key_right` are not valid `pd.merge()` parameters.

</details>

---

### 32. Question

```python
df2.groupby("department")["salary"].mean()
```

How does `df2.groupby("department")` handle rows where `"department"` is `NaN` by default?

- [ ] **A.** It creates a separate group labeled `NaN` and includes it in the output
- [ ] **B.** It excludes rows where `"department"` is `NaN` (`dropna=True` by default)
- [ ] **C.** It raises a `ValueError` whenever the grouping column contains `NaN`
- [ ] **D.** It replaces `NaN` in `"department"` with `"Unknown"` automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Including `NaN` as its own group key only happens when `dropna=False` is passed to `groupby()`.
- **Option B (Correct):** By default, `groupby()` sets `dropna=True`, silently excluding rows whose grouping key is `NaN`.
- **Option C (Incorrect):** Pandas handles `NaN` in grouping keys gracefully without raising an error.
- **Option D (Incorrect):** Pandas never invents placeholder strings like `"Unknown"` unless you explicitly call `.fillna("Unknown")`.

</details>

---

### 33. Question

```python
df.groupby("department")["salary"].transform("mean")
```

How does `.transform("mean")` differ from `.agg("mean")` when called on `df.groupby("department")["salary"]`?

- [ ] **A.** `.transform("mean")` returns a `Series` of the same length and index as `df` (broadcasting each department's mean back to every employee row), whereas `.agg("mean")` returns one row per department
- [ ] **B.** `.transform("mean")` drops duplicate rows before computing the mean
- [ ] **C.** `.agg("mean")` preserves the original 6-row index of `df`, whereas `.transform("mean")` reduces it to 3 rows
- [ ] **D.** They return identical objects in all cases

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.transform()` preserves the input shape/index (`len(df) = 6`), repeating each group's mean across its member rows—ideal for adding a `"dept_avg_salary"` column back to `df`. `.agg()` reduces each group to a single summary value (3 rows).
- **Option B (Incorrect):** `.transform()` never drops rows.
- **Option C (Incorrect):** This reverses their behaviors: `.agg()` reduces to 3 groups, while `.transform()` keeps 6 rows.
- **Option D (Incorrect):** Their output shapes and indices are fundamentally different.

</details>

---

### 34. Question

```python
df.pivot_table(index="department", columns="rating", values="salary", aggfunc="mean")
```

Which statements accurately describe `DataFrame.pivot_table()` compared to `groupby()`?

- [ ] **A.** `pivot_table()` reshapes two grouping dimensions into row indices (`index`) and column headers (`columns`) in a 2D cross-tabulated `DataFrame`
- [ ] **B.** Its default `aggfunc` is `"mean"`
- [ ] **C.** Setting `margins=True` adds `"All"` row and column totals/summaries
- [ ] **D.** `pivot_table()` fails with a `ValueError` if duplicate `(index, columns)` pairs exist in the data

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `pivot_table()` places one grouping variable on the rows (`index`) and another on the columns (`columns`), summarizing `values`.
- **Option B (Correct):** By default, `aggfunc="mean"` aggregates multiple observations falling into the same `(index, columns)` cell.
- **Option C (Correct):** `margins=True` appends a summary row and column (`All`) computed across the entire table.
- **Option D (Incorrect):** Unlike `.pivot()`, which raises a `ValueError` on duplicate index/column combinations, `pivot_table()` handles duplicates by aggregating them with `aggfunc`.

</details>

---

### 35. Question

Which of the following operations mutate the original DataFrame `df` in place?

- [ ] **A.** `df.dropna()`
- [ ] **B.** `df.dropna(inplace=True)`
- [ ] **C.** `df.loc[6, "salary"] = 1`
- [ ] **D.** `df.drop_duplicates()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** `dropna()` defaults to `inplace=False` and returns a new `DataFrame`.
- **Option B (Correct):** Setting `inplace=True` mutates `df` directly and returns `None`.
- **Option C (Correct):** Direct assignment via `.loc[row, col] = value` modifies `df` in place.
- **Option D (Incorrect):** `drop_duplicates()` defaults to `inplace=False` and returns a new `DataFrame`.

</details>

---

### 36. Question

An HR analyst has `df2` (11 rows, where row 6 has `name="smith"` and `NaN` for `department`, `salary`, `rating`, and row 10 is completely `NaN` across all 4 columns). The analyst wants to drop *only* completely blank rows while keeping partially filled rows like `"smith"`, `"klassen"`, `"Aurora"`, and `"Franklin"`.

Which method call accomplishes this requirement?

- [ ] **A.** `df2.dropna()`
- [ ] **B.** `df2.dropna(how="any")`
- [ ] **C.** `df2.dropna(how="all")`
- [ ] **D.** `df2.dropna(subset=["salary"])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `df2.dropna()` defaults to `how="any"`, which removes rows 6, 7, 8, 9, and 10, leaving only 6 rows.
- **Option B (Incorrect):** `how="any"` is the default and drops every row with at least one `NaN`.
- **Option C (Correct):** `how="all"` removes a row only when *every* column in that row is `NaN`, dropping solely row 10 and preserving rows 6–9.
- **Option D (Incorrect):** `subset=["salary"]` drops rows 6, 7, and 10 because their `"salary"` is `NaN`, losing `"smith"` and `"klassen"`.

</details>

---

### 37. Question

A data engineer writes the following cleaning step in an ETL script:

```python
df2 = df2.dropna(inplace=True)
df2.groupby("department")["salary"].mean()
```

What happens when this script runs, and why?

- [ ] **A.** It succeeds and prints the mean salary per department
- [ ] **B.** It raises an `AttributeError: 'NoneType' object has no attribute 'groupby'` because `dropna(inplace=True)` returns `None` and overwrites `df2`
- [ ] **C.** It raises a `KeyError: 'department'` because `inplace=True` resets column names
- [ ] **D.** It runs `groupby()` on the uncleaned `df2` because `inplace=True` is ignored during assignment

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Combining `df2 = ...` with `inplace=True` breaks the pipeline.
- **Option B (Correct):** `df2.dropna(inplace=True)` mutates `df2` and returns `None`. Reassigning `df2 = None` destroys the DataFrame reference, causing `df2.groupby(...)` to fail with `AttributeError`.
- **Option C (Incorrect):** `dropna()` does not rename or remove columns.
- **Option D (Incorrect):** `inplace=True` is executed, returning `None`, which is then assigned to `df2`.

</details>

---

### 38. Question

An e-commerce team has `customers` (`cust_id`s `C01`–`C04`) and `orders` (`order_id`s `O1001`–`O1005`, including an invalid/guest `cust_id` `"C99"` in `O1004`, while `"C04"` Diana has placed zero orders).

If the finance team wants a report of EVERY order along with customer city if known (keeping orphan order `O1004` for revenue auditing), which merge should they write?

- [ ] **A.** `pd.merge(orders, customers, on="cust_id", how="inner")`
- [ ] **B.** `pd.merge(orders, customers, on="cust_id", how="left")`
- [ ] **C.** `pd.merge(orders, customers, on="cust_id", how="right")`
- [ ] **D.** `pd.merge(customers, orders, on="cust_id", how="left")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** An `inner` join drops order `O1004` (`C99`) because `"C99"` is absent from `customers`, causing underreported revenue.
- **Option B (Correct):** With `orders` on the left and `how="left"`, all 5 orders (including `O1004` with `name=NaN, city=NaN`) are retained while matching orders receive `name` and `city`.
- **Option C (Incorrect):** A `right` join with `customers` on the right drops `O1004` (`C99`) and adds a row for `C04` with `NaN` order details.
- **Option D (Incorrect):** Putting `customers` on the left with `how="left"` preserves `C04` (no orders) and drops `O1004` (`C99`).

</details>

---

### 39. Question

Using the same `customers` (`C01`–`C04`) and `orders` (`O1001`–`O1005` with `C01` twice, `C03`, `C99`, `C02`) tables, a marketing analyst wants to identify registered customers who have **never** placed an order (`C04` Diana).

Which merge strategies allow the analyst to detect `"C04"` as having no orders?

- [ ] **A.** `pd.merge(customers, orders, on="cust_id", how="left")` and filter where `order_id.isna()`
- [ ] **B.** `pd.merge(orders, customers, on="cust_id", how="right")` and filter where `order_id.isna()`
- [ ] **C.** `pd.merge(customers, orders, on="cust_id", how="inner")` and filter where `order_id.isna()`
- [ ] **D.** `pd.merge(customers, orders, on="cust_id", how="outer")` and filter where `order_id.isna()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Keeping all `customers` via a `left` join produces a row for `C04` with `order_id = NaN`, which `.isna()` immediately isolates.
- **Option B (Correct):** Keeping all `customers` via a `right` join (when `customers` is on the right) also retains `C04` with `order_id = NaN`.
- **Option C (Incorrect):** An `inner` join excludes `C04` completely because `C04` has no matching key in `orders`.
- **Option D (Correct):** An `outer` join keeps `C04` with `order_id = NaN` (and `C99` with `name = NaN`), so filtering `order_id.isna()` cleanly finds `C04`.

</details>

---

### 40. Question

In `orders`, customer `"C01"` (Alice) appears twice (`O1001` for `5000` and `O1003` for `1800`). In `customers`, `"C01"` appears once (`Alice, Mumbai`).

What happens in `pd.merge(customers, orders, on="cust_id", how="inner")` regarding row count and Alice's customer attributes?

- [ ] **A.** `"C01"` appears only once because `customers` has 1 row for `"C01"`, dropping `O1003`
- [ ] **B.** `"C01"` appears twice—once for `O1001` and once for `O1003`—with `Alice` and `Mumbai` duplicated across both rows
- [ ] **C.** Pandas raises a `MergeError` on one-to-many keys unless `allow_duplicates=True` is set
- [ ] **D.** `"C01"`'s order amounts are automatically summed into `6800` in a single row

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Merging matches every row in `customers` against every matching row in `orders`; no matching order is dropped.
- **Option B (Correct):** In a one-to-many join (`1` customer row × `2` order rows), Pandas produces 2 output rows for `"C01"`, repeating `name="Alice"` and `city="Mumbai"` on each order.
- **Option C (Incorrect):** One-to-many joins are valid by default without any special flag (only `validate="one_to_one"` would reject it).
- **Option D (Incorrect):** `merge()` does not aggregate values; summing per customer requires a subsequent `.groupby("cust_id")["amount"].sum()`.

</details>

---

### 41. Question

A pipeline concatenates quarterly sales tables `df_q1` and `df_q2` using `combined = pd.concat([df_q1, df_q2])` (forgetting `ignore_index=True`). Later, the pipeline executes `combined.loc[0]`.

What is the consequence of calling `combined.loc[0]` on that concatenated DataFrame?

- [ ] **A.** It returns only the first row of `df_q1` (`product="A", sales=100`)
- [ ] **B.** It returns a 2-row DataFrame containing row `0` from `df_q1` AND row `0` from `df_q2` because index label `0` is duplicated
- [ ] **C.** It raises a `KeyError: 0`
- [ ] **D.** It returns a `Series` of column sums

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.iloc[0]` would return only the first positional row; `.loc[0]` looks up *all* rows whose index label equals `0`.
- **Option B (Correct):** Without `ignore_index=True`, `combined` has index `[0, 1, 0, 1]`. Consequently, `combined.loc[0]` matches both index-`0` rows and returns a 2-row `DataFrame`.
- **Option C (Incorrect):** Index label `0` exists (twice), so no `KeyError` occurs.
- **Option D (Incorrect):** `.loc[0]` performs label indexing, not summation.

</details>

---

### 42. Question

A clean reference dataset `df` (6 rows) has `salary = [52000, 85000, 91000, 48000, 73000, 88000]`. A newer dataset `df2` has missing salaries (including an entry for `"smith"` where `department` and `rating` are also `NaN`). An analyst fills missing salaries in `df2` using `df["salary"].median()` (`79000.0`) rather than `df["salary"].mean()`.

Why is `median()` often preferred over `mean()` when imputing skewed compensation/salary data?

- [ ] **A.** `median()` always returns an `int64`, whereas `mean()` converts the column to `object`
- [ ] **B.** `median()` is robust to extreme high or low salary outliers, whereas `mean()` is pulled toward extreme values
- [ ] **C.** `median()` ignores `NaN` values, whereas `mean()` crashes with `NaN` if any missing values exist
- [ ] **D.** `median()` computes different values for each department automatically without `groupby()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `df["salary"].median()` returns a float (`79000.0`), and `mean()` never converts numeric columns to `object`.
- **Option B (Correct):** Salary distributions are typically right-skewed with high outliers; the median (50th percentile) is resistant to extreme outliers, unlike the arithmetic mean.
- **Option C (Incorrect):** Both `median()` and `mean()` skip `NaN` values (`skipna=True`) by default.
- **Option D (Incorrect):** Calling `.median()` on a Series returns a single global median unless preceded by `groupby()`.

</details>

---

### 43. Question

Suppose a DataFrame `df` has non-sequential row index labels `[10, 20, 30, 40, 50, 60]` after earlier filtering. An engineer writes:

```python
idx = df.groupby("department")["salary"].idxmax()
top_earners = df.iloc[idx]
```

Why does `df.iloc[idx]` succeed when `df` has default index `0..5` (as in Cell 38 of the notebook) but fail with an `IndexError` when `df` has filtered index `[10, 20, 30, 40, 50, 60]`?

- [ ] **A.** `idxmax()` returns index *labels* (e.g., `50`, `10`, `30`), which `.iloc` treats as out-of-bounds integer *positions*, whereas `.loc[idx]` looks up labels properly
- [ ] **B.** `.iloc` cannot accept a Pandas `Series` as an indexer under any circumstances
- [ ] **C.** `idxmax()` returns negative integers whenever the index does not start at `0`
- [ ] **D.** `.iloc` only supports string labels, not integers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `idxmax()` always returns row *index labels*. When labels happen to equal positions `0..5`, `df.iloc[idx]` works by coincidence. Once rows are filtered/reindexed (labels `10..60`), `.iloc[50]` tries to access the 51st positional row in a 6-row DataFrame and raises `IndexError`; `df.loc[idx]` is always safe.
- **Option B (Incorrect):** `.iloc` accepts an integer-valued `Series` or array of positions (as demonstrated in Cell 38 when labels were `0..5`).
- **Option C (Incorrect):** `idxmax()` returns the actual index labels, never fabricated negative integers.
- **Option D (Incorrect):** `.iloc` is strictly positional (integer positions), whereas `.loc` uses labels.

</details>

---

### 44. Question

Consider `df4` from the notebook:

```python
data4 = {
    "name":       ["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 85000, None, 73000, 91000],
    "rating":     [4, 5, 5, 3, None, 4]
}
df4 = pd.DataFrame(data4)
```

Suppose another employee named `"Bob"` in `"Tech"` had `salary=99000, rating=4` (same `name` and `department`, different `salary` and `rating`).

Which statement accurately describes `df4.drop_duplicates()` vs `df4.drop_duplicates(subset=["name", "department"])`?

- [ ] **A.** `df4.drop_duplicates()` checks all 4 columns and keeps both `"Bob"` records, whereas `subset=["name", "department"]` treats the second `"Bob"` as a duplicate and drops one
- [ ] **B.** Both calls drop the second `"Bob"` because `"name"` matches
- [ ] **C.** `subset=["name", "department"]` drops all columns except `"name"` and `"department"`
- [ ] **D.** `df4.drop_duplicates()` raises a `ValueError` when `"salary"` differs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without `subset`, `drop_duplicates()` requires *every* column to match before marking a row as duplicate. With `subset=["name", "department"]`, Pandas checks only those two columns and drops the second `"Bob"` row (keeping all 4 columns of the retained row).
- **Option B (Incorrect):** Full-row deduplication preserves rows that differ in any column (`salary` or `rating`).
- **Option C (Incorrect):** `subset` controls which columns are compared for equality, not which columns are kept in the output.
- **Option D (Incorrect):** Differing values simply mean the rows are not duplicates.

</details>

---

### 45. Question

In a Pandas pipeline, `df2` has missing values in `"department"` (`3` out of `11` rows are `NaN`). An analyst wants the proportion of each department *including* missing values as an explicit category.

Which call displays `"NaN"` as a category in the frequency distribution?

- [ ] **A.** `df2["department"].value_counts()`
- [ ] **B.** `df2["department"].value_counts(normalize=True)`
- [ ] **C.** `df2["department"].value_counts(dropna=False)`
- [ ] **D.** `df2["department"].nunique()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** By default `dropna=True`, so `NaN` rows are omitted from `value_counts()`.
- **Option B (Incorrect):** `normalize=True` alone still excludes `NaN` unless `dropna=False` is also passed.
- **Option C (Correct):** Setting `dropna=False` includes `NaN` with its count (`3`) in the resulting `Series`.
- **Option D (Incorrect):** `nunique()` returns only a single integer (`3`) and excludes `NaN` by default.

</details>

---

### 46. Question

An analyst aggregates `df2` (which has `11` rows, including `3` missing `"salary"` values and `3` missing `"department"` values):

```python
df2.groupby("department").agg(
    row_count=("name", "count"),
    salary_count=("salary", "count")
)
```

Look closely at row 7 of `df2`: `name="klassen", department="HR", salary=NaN, rating=4.0`.

Why do `row_count` and `salary_count` differ for the `"HR"` group in this aggregation?

- [ ] **A.** `"klassen"` has a non-null `"name"` (`"HR"` has 3 employees: Alice, Diana, klassen), so `row_count` is `3`, while `"klassen"` has `salary=NaN`, so `salary_count` is `2`
- [ ] **B.** `count` always subtracts 1 from numeric columns
- [ ] **C.** `"klassen"` is excluded from `"HR"` completely because `salary` is `NaN`
- [ ] **D.** Both `row_count` and `salary_count` equal `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.count()` counts non-null values in the *specified column* for each group. For `"HR"`, `Alice`, `Diana`, and `klassen` all have non-null `"name"` (`row_count=3`), whereas `"klassen"` has `salary=NaN` (`salary_count=2`).
- **Option B (Incorrect):** `.count()` never arbitrarily subtracts 1; it counts non-null cells.
- **Option C (Incorrect):** Only a `NaN` in the grouping key (`department`) excludes a row from `groupby("department")`; `NaN` in `"salary"` does not remove `"klassen"` from the `"HR"` group.
- **Option D (Incorrect):** Because `"name"` is non-null for `"klassen"`, `row_count` is `3`.

</details>

---

### 47. Question

A developer inspects the result of `pd.merge(orders, customers, on="cust_id", how="outer")` and wants to audit which rows came exclusively from `orders`, exclusively from `customers`, or from both.

Which parameter in `pd.merge()` adds a `"_merge"` column labeling each row as `"left_only"`, `"right_only"`, or `"both"`?

- [ ] **A.** `source=True`
- [ ] **B.** `indicator=True`
- [ ] **C.** `validate="outer"`
- [ ] **D.** `track_origin=True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `source` is not a valid parameter of `pd.merge()`.
- **Option B (Correct):** Setting `indicator=True` adds a categorical column named `"_merge"` with values `"left_only"`, `"right_only"`, or `"both"` (or a custom column name if a string is passed).
- **Option C (Incorrect):** `validate` checks cardinality (`"one_to_one"`, `"one_to_many"`, `"many_to_one"`, `"many_to_many"`) and raises a `MergeError` on violation; `"outer"` is not a `validate` option.
- **Option D (Incorrect):** `track_origin` does not exist in Pandas `merge()`.

</details>

---

### 48. Question

Suppose a DataFrame `orders` has 1 row per `order_id`, and a lookup table `customers` is supposed to have 1 row per `cust_id` (unique primary key). However, due to an upstream bug, `customers` accidentally contains two rows for `"C01"`.

How can an engineer make `pd.merge(orders, customers, on="cust_id", how="left")` immediately fail with a `MergeError` instead of silently duplicating order rows?

- [ ] **A.** Pass `validate="many_to_one"`
- [ ] **B.** Pass `ignore_index=True`
- [ ] **C.** Pass `suffixes=("_l", "_r")`
- [ ] **D.** Pass `sort=True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `validate="many_to_one"` asserts that merge keys are unique in the *right* dataset (`customers`). Because `"C01"` is duplicated in `customers`, Pandas raises a `MergeError` rather than producing an unintended Cartesian expansion of `"C01"` orders.
- **Option B (Incorrect):** `pd.merge()` does not even have an `ignore_index` parameter (that belongs to `pd.concat` / `sort_values`), and it wouldn't check key uniqueness.
- **Option C (Incorrect):** `suffixes` only renames colliding non-key columns.
- **Option D (Incorrect):** `sort=True` sorts the join keys lexicographically without validating uniqueness.

</details>

---

### 49. Question

An analyst has two DataFrames:
- `df_jan`: columns `["product", "sales"]`
- `df_feb`: columns `["product", "sales", "discount"]`

What happens when executing `pd.concat([df_jan, df_feb], ignore_index=True)`?

- [ ] **A.** Pandas raises a `ValueError` because the column lists do not match
- [ ] **B.** The `"discount"` column is silently dropped from the result
- [ ] **C.** The result contains columns `["product", "sales", "discount"]`, with `NaN` placed in `"discount"` for all rows originating from `df_jan`
- [ ] **D.** Rows from `df_jan` and `df_feb` are merged horizontally into 5 columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `pd.concat()` defaults to `join="outer"`, which takes the union of columns across inputs without raising an error.
- **Option B (Incorrect):** Dropping `"discount"` only occurs if `join="inner"` is explicitly passed to `pd.concat()`.
- **Option C (Correct):** Under `axis=0` and default `join="outer"`, Pandas aligns matching columns (`"product"`, `"sales"`), retains `"discount"`, and fills `"discount"` with `NaN` for `df_jan` rows.
- **Option D (Incorrect):** Horizontal placement requires `axis=1`.

</details>

---

### 50. Question

Consider `df2` after calling `df2.fillna({"salary": 0, "rating": 3})`. Notice that `df2` still has `NaN` in `"name"` (row 10) and `"department"` (rows 6, 9, 10).

Select every valid follow-up behavior after `df_filled = df2.fillna({"salary": 0, "rating": 3})`.

- [ ] **A.** `df_filled["salary"].isna().sum()` becomes `0`
- [ ] **B.** `df_filled["department"].isna().sum()` remains `3`
- [ ] **C.** `df_filled.dropna()` still drops rows 6, 9, and 10 because they have `NaN` in `"department"` or `"name"`
- [ ] **D.** `df2["salary"].isna().sum()` also becomes `0` because `fillna()` mutates `df2` in place

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All 3 `NaN` values in `"salary"` were replaced with `0.0`, so zero missing values remain in `"salary"`.
- **Option B (Correct):** `"department"` was not in the dictionary passed to `fillna()`, so its 3 `NaN` values remain untouched.
- **Option C (Correct):** Because rows 6, 9, and 10 still contain `NaN` in `"department"` (and row 10 in `"name"`), `df_filled.dropna()` (which checks `how="any"`) removes those 3 rows.
- **Option D (Incorrect):** `fillna()` defaults to `inplace=False`, so the original `df2` still has 3 missing values in `"salary"`.

</details>

---
### 51. Question

A retail analyst combines two quarterly DataFrames `df_q1` and `df_q2` (both containing `"product"` and `"sales"`) and wants to preserve which quarter each row came from without adding a manual column beforehand.

Which `pd.concat()` argument adds an outer MultiIndex level (e.g., `"Q1"`, `"Q2"`) identifying the source DataFrame?

- [ ] **A.** `keys=["Q1", "Q2"]`
- [ ] **B.** `names=["Q1", "Q2"]`
- [ ] **C.** `on="quarter"`
- [ ] **D.** `indicator="quarter"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `pd.concat([df_q1, df_q2], keys=["Q1", "Q2"])` constructs a hierarchical MultiIndex where the outer level labels each piece `"Q1"` or `"Q2"` (unless `ignore_index=True` overrides it).
- **Option B (Incorrect):** `names=` sets the *names* of the MultiIndex levels (e.g., `names=["quarter", "row_id"]`), not the key values themselves.
- **Option C (Incorrect):** `on=` is a `pd.merge()` parameter, not `pd.concat()`.
- **Option D (Incorrect):** `indicator=` belongs to `pd.merge()`, not `pd.concat()`.

</details>

---

### 52. Question

When analyzing `orders` and `customers` from the notebook, an analyst runs:

```python
merged = customers.set_index("cust_id").join(orders.set_index("cust_id"), how="inner")
```

Suppose `customers` and `orders` *both* had an additional column named `"status"` (e.g., customer account `"status"` vs order `"status"`).

What happens when calling `.join()` without specifying suffix parameters if both DataFrames have a non-index column named `"status"`?

- [ ] **A.** Pandas automatically appends `_x` and `_y` just like `pd.merge()`
- [ ] **B.** Pandas raises a `ValueError: columns overlap but no suffix specified`
- [ ] **C.** Pandas silently keeps only the left DataFrame's `"status"` column
- [ ] **D.** Pandas merges `"status"` into a tuple `(left_status, right_status)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `pd.merge()` defaults to `suffixes=("_x", "_y")`, whereas `DataFrame.join()` defaults to `lsuffix=""` and `rsuffix=""`.
- **Option B (Correct):** Because `lsuffix` and `rsuffix` default to empty strings in `.join()`, overlapping column names cause a `ValueError` unless you provide at least one of `lsuffix` or `rsuffix`.
- **Option C (Incorrect):** Pandas never silently discards overlapping columns during `.join()`.
- **Option D (Incorrect):** Pandas never packs colliding columns into tuples.

</details>

---

### 53. Question

An analyst groups `orders` by `"cust_id"` and wants `"cust_id"` to remain a regular column in the output `DataFrame` immediately—without chaining `.reset_index()` afterward.

Which parameter achieves this directly inside `groupby()`?

- [ ] **A.** `orders.groupby("cust_id", as_index=False)["amount"].sum()`
- [ ] **B.** `orders.groupby("cust_id", ignore_index=True)["amount"].sum()`
- [ ] **C.** `orders.groupby("cust_id", dropna=False)["amount"].sum()`
- [ ] **D.** `orders.groupby("cust_id", sort=False)["amount"].sum()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `as_index=False` instructs `groupby()` to keep `"cust_id"` as a normal column and return a `DataFrame` with a `RangeIndex`.
- **Option B (Incorrect):** `groupby()` does not accept an `ignore_index` parameter.
- **Option C (Incorrect):** `dropna=False` includes `NaN` keys as a group, while still putting `"cust_id"` in the index.
- **Option D (Incorrect):** `sort=False` disables sorting of group keys, while still making `"cust_id"` the index.

</details>

---

### 54. Question

Consider a dataset with both `"department"` and `"rating"` as grouping keys:

```python
df.groupby(["department", "rating"])["salary"].mean()
```

Which statements accurately describe the result of grouping by a list of two columns?

- [ ] **A.** The result is a `Series` with a two-level `MultiIndex` (`"department"`, `"rating"`)
- [ ] **B.** Only combinations of `("department", "rating")` that actually occur in `df` appear in the index by default
- [ ] **C.** Calling `.unstack()` on the resulting `Series` pivots the inner index level (`"rating"`) into columns
- [ ] **D.** Grouping by multiple columns automatically forces `as_index=False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Selecting `"salary"` after `groupby(["department", "rating"])` yields a `Series` whose index is a `MultiIndex` with levels `["department", "rating"]`.
- **Option B (Correct):** Non-categorical string/integer columns produce groups only for observed `(department, rating)` pairs present in the data.
- **Option C (Correct):** `.unstack()` moves the innermost index level (`"rating"`) into column headers, producing a 2D table similar to `pivot_table()`.
- **Option D (Incorrect):** `as_index=True` remains the default regardless of how many columns are passed to `groupby()`.

</details>

---

### 55. Question

An analyst builds a summary table using `pivot_table`:

```python
df.pivot_table(index="department", columns="rating", values="salary", aggfunc="count")
```

Notice that `"Finance"` has only rating `4` (no employees with rating `3` or `5`), and `"HR"` has ratings `3` and `4` (no `5`).

What appears in the `(Finance, 5)` and `(HR, 5)` cells of the pivot table if `fill_value` is NOT specified?

- [ ] **A.** `0`
- [ ] **B.** `NaN`
- [ ] **C.** `False`
- [ ] **D.** `None` as a Python string `"None"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0` only appears if you explicitly pass `fill_value=0`.
- **Option B (Correct):** By default (`fill_value=None`), `pivot_table()` places `NaN` in any `(index, columns)` cell with no matching observations, even when `aggfunc="count"`.
- **Option C (Incorrect):** `pivot_table()` never inserts booleans for missing combinations.
- **Option D (Incorrect):** Missing combinations become numeric `NaN`, not string `"None"`.

</details>

---

### 56. Question

A data scientist wants to subtract each employee's department average salary from their own salary (`salary - dept_avg_salary`) to measure how far above or below their peers they earn.

Which single expression computes this column cleanly on `df`?

- [ ] **A.** `df["salary"] - df.groupby("department")["salary"].mean()`
- [ ] **B.** `df["salary"] - df.groupby("department")["salary"].transform("mean")`
- [ ] **C.** `df["salary"] - df.groupby("department")["salary"].agg("mean")`
- [ ] **D.** `df.groupby("department")["salary"].transform("mean") / df["salary"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `df["salary"]` has integer index `0..5`, whereas `.mean()` has index `['Finance', 'HR', 'Tech']`. Subtracting misaligned indices yields all `NaN`s!
- **Option B (Correct):** `.transform("mean")` broadcasts each department's mean back onto the original index `0..5`, aligning element-for-element with `df["salary"]`.
- **Option C (Incorrect):** `.agg("mean")` produces the same 3-element department-indexed Series as `.mean()`, causing index misalignment.
- **Option D (Incorrect):** Dividing the mean by salary computes a ratio, not the salary difference.

</details>

---

### 57. Question

Suppose a DataFrame `df` has multiple rows per department, and a manager wants to keep *only* employees who belong to departments whose average salary is above `60000` (keeping the original unaggregated employee rows).

Which GroupBy method filters entire groups based on a group-level condition while returning the matching rows of `df`?

- [ ] **A.** `df.groupby("department").filter(lambda g: g["salary"].mean() > 60000)`
- [ ] **B.** `df.groupby("department").agg(lambda g: g["salary"].mean() > 60000)`
- [ ] **C.** `df[df.groupby("department")["salary"].mean() > 60000]`
- [ ] **D.** `df.groupby("department").dropna(subset=["salary"])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `DataFrameGroupBy.filter(func)` evaluates a boolean predicate on each group `DataFrame` `g` and returns all original rows belonging to groups where `func(g)` is `True` (here `"Tech"` and `"Finance"`).
- **Option B (Incorrect):** `.agg()` reduces each group to summary values (`True`/`False` scalars) rather than returning original rows.
- **Option C (Incorrect):** The boolean Series from `.mean() > 60000` is indexed by `department`, not `df`'s row index `0..5`, raising an `IndexingError`.
- **Option D (Incorrect):** `dropna()` is not a `DataFrameGroupBy` method.

</details>

---

### 58. Question

An engineering team has duplicate log rows in `df4` (`Bob, Tech, 85000.0, 5.0` at index `1` and `2`), and wants to identify **every** row involved in a duplicate (both index `1` and index `2` marked `True`, so they can inspect all conflicting entries).

Which call flags ALL occurrences of duplicated rows as `True`?

- [ ] **A.** `df4.duplicated()`
- [ ] **B.** `df4.duplicated(keep="last")`
- [ ] **C.** `df4.duplicated(keep=False)`
- [ ] **D.** `df4.drop_duplicates(keep=False)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Default `keep="first"` marks index `1` as `False` and only index `2` as `True`.
- **Option B (Incorrect):** `keep="last"` marks index `1` as `True` and index `2` as `False`.
- **Option C (Correct):** `keep=False` marks *every* row that has at least one duplicate (`1` and `2`) as `True`, allowing `df4[df4.duplicated(keep=False)]` to display all colliding records.
- **Option D (Incorrect):** `drop_duplicates(keep=False)` *removes* all duplicate rows rather than returning a boolean mask to inspect them.

</details>

---

### 59. Question

A QA script checks `df2` using `df2.dropna(thresh=2)`.

What does `thresh=2` specify inside `dropna()`?

- [ ] **A.** Drop rows that have at least `2` `NaN` values
- [ ] **B.** Keep only rows that have at least `2` **non-null** values
- [ ] **C.** Drop the first `2` rows containing `NaN`
- [ ] **D.** Require at least `2` columns in the DataFrame to be numeric

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `thresh` counts *non-missing* values required to keep a row, not missing values to drop it.
- **Option B (Correct):** `thresh=2` retains every row with `≥ 2` non-null entries (so in `df2`, row 6 `smith` with only 1 non-null and row 10 with 0 non-nulls are dropped, while rows 7, 8, 9 with 3 non-nulls are kept).
- **Option C (Incorrect):** `thresh` is a per-row non-null threshold, not a row count limit.
- **Option D (Incorrect):** `thresh` checks non-null counts across all columns regardless of dtype.

</details>

---

### 60. Question

In `df2`, suppose an analyst runs:

```python
df2["salary"].fillna(method="ffill")  # older style / df2["salary"].ffill()
```

Note that row `5` (`Frank`) has `salary = 88000.0`, rows `6` and `7` (`smith`, `klassen`) have `NaN`, row `8` (`Aurora`) has `74000.0`, row `9` (`Franklin`) has `50000.0`, and row `10` has `NaN`.

Which statements accurately describe `.ffill()` (forward fill) on `df2["salary"]`?

- [ ] **A.** Rows `6` and `7` are both filled with `88000.0` (propagated forward from row `5`)
- [ ] **B.** Row `10` is filled with `50000.0` (propagated forward from row `9`)
- [ ] **C.** `.ffill()` fills missing values with the column median
- [ ] **D.** If row `0` itself were `NaN`, `.ffill()` would leave row `0` as `NaN` because there is no preceding value

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Forward fill carries the last valid observation (`88000.0` at index `5`) forward across consecutive `NaN`s at indices `6` and `7`.
- **Option B (Correct):** Index `10` receives the immediately preceding valid salary (`50000.0` at index `9`).
- **Option C (Incorrect):** `.ffill()` propagates prior values sequentially rather than computing a median.
- **Option D (Correct):** Leading `NaN`s at index `0` have no prior observation to carry forward, so they remain `NaN` under `.ffill()`.

</details>

---

### 61. Question

A data engineer merges two tables where `"cust_id"` in `orders` has trailing whitespace on one entry (`"C01 "`) while `customers` has `"C01"`.

What happens during `pd.merge(orders, customers, on="cust_id", how="inner")` before cleaning whitespace?

- [ ] **A.** Pandas automatically strips whitespace on string join keys and matches `"C01 "` to `"C01"`
- [ ] **B.** `"C01 "` does not match `"C01"`, so that order is silently dropped in an inner join
- [ ] **C.** Pandas raises a `ValueError` notifying the user of trailing spaces
- [ ] **D.** Pandas converts both columns to lowercase and strips whitespace automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pandas performs exact string equality; it never strips whitespace automatically during `merge()`.
- **Option B (Correct):** `"C01 "` ≠ `"C01"`, so the join key fails to match and is excluded by `how="inner"` (or gets `NaN` customer fields in `how="left"`). Calling `.str.strip()` beforehand prevents this silent data loss.
- **Option C (Incorrect):** Unmatched string keys do not raise an error.
- **Option D (Incorrect):** Case normalization and whitespace stripping must be done explicitly by the user.

</details>

---

### 62. Question

Look at the two join idioms from `pandas_2.ipynb`:

```python
# Idiom 1
pd.merge(orders, customers, on="cust_id", how="inner")

# Idiom 2
customers.set_index("cust_id").join(orders.set_index("cust_id"), how="inner")
```

Which structural differences exist between the DataFrame returned by Idiom 1 and Idiom 2?

- [ ] **A.** Idiom 1 keeps `"cust_id"` as a regular column with a `RangeIndex(0, 4)`, whereas Idiom 2 makes `"cust_id"` the row index
- [ ] **B.** Idiom 1 places `orders` columns first and `customers` columns second, whereas Idiom 2 places `customers` columns (`name`, `city`) first and `orders` columns second
- [ ] **C.** Idiom 1 returns 4 rows, whereas Idiom 2 returns 5 rows
- [ ] **D.** Idiom 2 drops `"order_id"` because it was not set as an index

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Merging on a column keeps `"cust_id"` as a regular column; `.set_index("cust_id").join(...)` retains `"cust_id"` as the index (`Index(['C01', 'C01', 'C02', 'C03'], name='cust_id')`).
- **Option B (Correct):** Column order follows the left-then-right DataFrame order: `orders` is left in Idiom 1, while `customers` is left in Idiom 2.
- **Option C (Incorrect):** Both are `inner` joins on `cust_id` and return exactly 4 rows (`C01`, `C01`, `C02`, `C03`).
- **Option D (Incorrect):** All non-index columns from both tables (`name`, `city`, `order_id`, `amount`, `status`) are kept in Idiom 2.

</details>

---

### 63. Question

An analyst has two DataFrames `df_left` and `df_right` with identical row indices `[0, 1, 2]` and completely disjoint columns (`["name", "dept"]` and `["bonus", "level"]`).

Which operation places the columns of `df_left` and `df_right` side by side without needing a shared key column?

- [ ] **A.** `pd.concat([df_left, df_right], axis=1)`
- [ ] **B.** `pd.concat([df_left, df_right], axis=0)`
- [ ] **C.** `pd.merge(df_left, df_right)`
- [ ] **D.** `df_left.join(df_right)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** `pd.concat(..., axis=1)` aligns rows by index and concatenates columns horizontally into a 3×4 DataFrame.
- **Option B (Incorrect):** `axis=0` stacks rows vertically, yielding a 6×4 DataFrame filled with `NaN`s in non-overlapping columns.
- **Option C (Incorrect):** `pd.merge(df_left, df_right)` without `on=` or `left_index/right_index` raises `MergeError: No common columns to perform merge on`.
- **Option D (Correct):** `df_left.join(df_right)` joins on the row index `[0, 1, 2]` by default, placing the columns side by side cleanly.

</details>

---

### 64. Question

Suppose `df` has a column `"department"` and an analyst runs `df.groupby("department")["salary"].agg(["min", "max"])`. Next, they want to sort departments by highest maximum salary first.

Which chained call sorts the grouped result by `"max"` salary descending?

- [ ] **A.** `df.groupby("department")["salary"].agg(["min", "max"]).sort_values(by="max", ascending=False)`
- [ ] **B.** `df.groupby("department", sort=False)["salary"].agg(["min", "max"])`
- [ ] **C.** `df.groupby("department")["salary"].agg(["min", "max"]).sort_index(ascending=False)`
- [ ] **D.** `df.groupby("department")["salary"].agg(["min", "max"]).reset_index(drop=True)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.agg(["min", "max"])` returns a DataFrame with columns `"min"` and `"max"`; `.sort_values(by="max", ascending=False)` sorts rows by `"max"` from highest to lowest.
- **Option B (Incorrect):** `sort=False` preserves first-appearance order of `"department"`, not descending `"max"` salary.
- **Option C (Incorrect):** `.sort_index(ascending=False)` sorts alphabetically in reverse (`Tech`, `HR`, `Finance`), which only happens to match here by coincidence on this tiny data, not by `"max"` salary in general.
- **Option D (Incorrect):** `reset_index(drop=True)` deletes the `"department"` index and performs no sorting.

</details>

---

### 65. Question

In `pandas_2.ipynb`, `orders` contains `amount` values `[5000, 3200, 1800, 9000, 4500]` and `status` values `["completed", "completed", "cancelled", "completed", "completed"]`.

If a finance analyst wants total revenue per `city` for **completed** orders only (excluding `"cancelled"` and excluding orphan order `C99` with unknown city), which pipeline is correct?

- [ ] **A.** `orders[orders["status"] == "completed"].merge(customers, on="cust_id", how="inner").groupby("city")["amount"].sum()`
- [ ] **B.** `orders.merge(customers, on="cust_id", how="left").groupby("city")["amount"].sum()`
- [ ] **C.** `customers.merge(orders, on="cust_id", how="outer").groupby("city")["amount"].sum()`
- [ ] **D.** `orders[orders["status"] == "completed"].groupby("cust_id")["amount"].sum()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Filtering `status == "completed"` removes `O1003` (`cancelled`), `how="inner"` drops `O1004` (`C99`, no matching customer/city) and `C04` (no orders), and `.groupby("city")["amount"].sum()` totals revenue per city (`Mumbai: 8200, Pune: 4500`).
- **Option B (Incorrect):** Fails to filter out `"cancelled"` orders (`O1003`), inflating Mumbai's revenue by `1800`.
- **Option C (Incorrect):** Fails to filter out `"cancelled"` orders and includes `C04` (`Delhi`, with `amount=NaN`, summed to `0.0`).
- **Option D (Incorrect):** Groups by `"cust_id"` instead of `"city"`, and never joins `customers`.

</details>

---

### 66. Question

An analyst uses `df["rating"].map({5: "Excellent", 4: "Good", 3: "Average"})` to convert numeric ratings into labels. Suppose a DataFrame `df2` also has a rating `2` that is NOT listed in the mapping dictionary.

What does `Series.map(dict)` produce for a value (`2`) that is absent from the dictionary?

- [ ] **A.** It keeps the original value `2` unchanged
- [ ] **B.** It replaces `2` with `NaN`
- [ ] **C.** It raises a `KeyError: 2`
- [ ] **D.** It replaces `2` with `"Unknown"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Keeping unmapped values unchanged is the behavior of `.replace(dict)`, not `.map(dict)`.
- **Option B (Correct):** `Series.map(dict)` maps any key not found in the dictionary to `NaN`.
- **Option C (Incorrect):** `Series.map()` does not raise a `KeyError` on missing dictionary keys.
- **Option D (Incorrect):** It inserts `NaN`, not `"Unknown"`.

</details>

---

### 67. Question

A data cleaner runs `df2.fillna(0)` on `df2`, which contains string columns (`"name"`, `"department"`) and float columns (`"salary"`, `"rating"`).

What happens when a scalar `0` is passed to `df2.fillna(0)` across mixed-type columns?

- [ ] **A.** Pandas raises a `TypeError` because `0` is an integer and `"name"` is a string column
- [ ] **B.** Missing values in `"salary"` and `"rating"` become `0.0`, while missing values in `"name"` and `"department"` become integer `0` (creating mixed types in those object columns)
- [ ] **C.** Pandas fills only numeric columns and leaves `"name"` and `"department"` as `NaN`
- [ ] **D.** Pandas converts `"salary"` and `"rating"` to strings `"0"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Passing scalar `0` to `fillna()` on an `object` string column does not raise a `TypeError` (unless using newer Arrow/StringDtype strict string columns).
- **Option B (Correct):** On standard `object` columns (`"name"`, `"department"`), `fillna(0)` replaces `NaN` with integer `0`, while float columns receive `0.0`—which is why passing a column-specific dictionary like `df2.fillna({"salary": 0, "rating": 3})` (Cell 63) is much cleaner!
- **Option C (Incorrect):** `df2.fillna(0)` applies to all columns, not just numeric ones.
- **Option D (Incorrect):** Numeric columns remain `float64` (`0.0`).

</details>

---

### 68. Question

An analyst checks `df4.duplicated(subset=["name"])` on `df4` (`["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"]`) vs `df4.duplicated(subset=["department"])` (`["HR", "Tech", "Tech", "HR", "Finance", "Tech"]`).

Which statement accurately compares the boolean outputs of those two calls?

- [ ] **A.** `subset=["name"]` yields `1` `True` value (the second `"Bob"`), whereas `subset=["department"]` yields `3` `True` values (repeated `"Tech"` twice and repeated `"HR"` once)
- [ ] **B.** Both return `1` `True` value because only row 2 is an exact duplicate
- [ ] **C.** `subset=["department"]` returns `0` `True` values because `"salary"` differs across rows
- [ ] **D.** `subset=["name"]` returns `2` `True` values (both `"Bob"` rows)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"]`, only index `2` (`"Bob"`) repeats a previous name (`sum = 1`). In `["HR", "Tech", "Tech", "HR", "Finance", "Tech"]`, index `2` (`"Tech"`), index `3` (`"HR"`), and index `5` (`"Tech"`) repeat earlier departments (`sum = 3`).
- **Option B (Incorrect):** Passing `subset=` ignores all other columns, so `"HR"` and `"Tech"` repeats are counted even when `"name"` and `"salary"` differ.
- **Option C (Incorrect):** `"salary"` is not examined when `subset=["department"]`.
- **Option D (Incorrect):** Default `keep="first"` marks only the second `"Bob"` as `True`, not both.

</details>

---

### 69. Question

Suppose a DataFrame `sales` has 100 rows and 4 columns, and you run `pd.merge(sales, regions, on="region_id", how="left")`. After the merge, you inspect the output and notice it has **120 rows** instead of 100.

What is the most likely cause of the row count increasing from 100 to 120 in a `left` join?

- [ ] **A.** `regions` contains duplicate `"region_id"` values for some regions, causing matching `sales` rows to multiply
- [ ] **B.** `sales` has 20 `region_id` values that are missing from `regions`
- [ ] **C.** `how="left"` always appends unmatched right-table rows at the bottom
- [ ] **D.** `regions` has 20 extra columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In a `left` join, unmatched left rows stay 1-for-1 (with `NaN`), so row count can only exceed the left table's row count (100 → 120) when the right table (`regions`) has duplicate join keys.
- **Option B (Incorrect):** Unmatched left keys retain 1 row each (not extra rows).
- **Option C (Incorrect):** Unmatched right-table rows are discarded in a `left` join.
- **Option D (Incorrect):** Extra columns increase column count (`axis=1`), not row count.

</details>

---

### 70. Question

In `df2` (`11` rows), an analyst compares `df2["department"].value_counts()` vs `df2.groupby("department")["name"].count()`.

For `df2`, what is the difference between the two outputs?

- [ ] **A.** `value_counts()` sorts descending by count (`HR: 3, Tech: 3, Finance: 2` or `Tech: 3, HR: 3, Finance: 2`), whereas `groupby("department")["name"].count()` sorts alphabetically by department index (`Finance: 2, HR: 3, Tech: 3`)
- [ ] **B.** `value_counts()` includes `NaN` (`3`) while `groupby()` drops `NaN`
- [ ] **C.** `groupby("department")["name"].count()` returns `HR: 2` because `"klassen"` has `salary=NaN`
- [ ] **D.** `value_counts()` returns proportions summing to `1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both exclude `NaN` departments by default and count the exact same non-null entries (`Finance: 2, HR: 3, Tech: 3`), differing primarily in index ordering: `value_counts()` orders by count descending, while `groupby()` orders by group key alphabetically (`Finance`, `HR`, `Tech`).
- **Option B (Incorrect):** Both `value_counts()` and `groupby()` use `dropna=True` by default.
- **Option C (Incorrect):** `"klassen"` has a non-null `"name"`, so `"name".count()` for `"HR"` is `3` (Alice, Diana, klassen).
- **Option D (Incorrect):** Proportions only appear when `normalize=True` is passed.

</details>

---

### 71. Question

```python
data = {
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000],
    "rating":     [4, 5, 5, 3, 4, 4]
}
df = pd.DataFrame(data)
df.groupby("department")["salary"].mean()
```

What is the exact output produced by `df.groupby("department")["salary"].mean()`?

- [ ] **A.** `Finance: 73000.0`, `HR: 50000.0`, `Tech: 88000.0`
- [ ] **B.** `HR: 50000.0`, `Tech: 88000.0`, `Finance: 73000.0`
- [ ] **C.** `Finance: 73000.0`, `HR: 52000.0`, `Tech: 88000.0`
- [ ] **D.** `Finance: 73000.0`, `HR: 50000.0`, `Tech: 87000.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `groupby()` sorts keys alphabetically (`Finance`, `HR`, `Tech`). `Finance` = `73000 / 1 = 73000.0`; `HR` = `(52000 + 48000) / 2 = 50000.0`; `Tech` = `(85000 + 91000 + 88000) / 3 = 88000.0`.
- **Option B (Incorrect):** The index is sorted alphabetically (`Finance, HR, Tech`), not by appearance order (`HR, Tech, Finance`).
- **Option C (Incorrect):** `HR` mean is `(52000 + 48000) / 2 = 50000.0`, not `52000.0`.
- **Option D (Incorrect):** `Tech` mean is `264000 / 3 = 88000.0`, not `87000.0`.

</details>

---

### 72. Question

```python
summary = df.groupby("department").agg(
    headcount=("name", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
    avg_rating=("rating", "mean")
)
summary_flat2 = summary.reset_index(drop=True)
print(list(summary_flat2.columns))
```

What does `print(list(summary_flat2.columns))` output?

- [ ] **A.** `['department', 'headcount', 'avg_salary', 'max_salary', 'avg_rating']`
- [ ] **B.** `['headcount', 'avg_salary', 'max_salary', 'avg_rating']`
- [ ] **C.** `['index', 'headcount', 'avg_salary', 'max_salary', 'avg_rating']`
- [ ] **D.** `['name', 'salary', 'rating']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is the column list of `summary.reset_index()` (without `drop=True`).
- **Option B (Correct):** As seen in Cell 32 of the notebook, `summary.reset_index(drop=True)` discards the `"department"` index and leaves only the 4 aggregated columns `['headcount', 'avg_salary', 'max_salary', 'avg_rating']`.
- **Option C (Incorrect):** `drop=True` prevents inserting the index as a column.
- **Option D (Incorrect):** Named aggregations rename the output columns to `headcount`, `avg_salary`, `max_salary`, and `avg_rating`.

</details>

---

### 73. Question

```python
idx = df.groupby("department")["salary"].idxmax()
print(idx.to_dict())
```

Using `df` (indices `0`: Alice/HR/52000, `1`: Bob/Tech/85000, `2`: Charlie/Tech/91000, `3`: Diana/HR/48000, `4`: Eve/Finance/73000, `5`: Frank/Tech/88000), what does `idx.to_dict()` print?

- [ ] **A.** `{'Finance': 73000, 'HR': 52000, 'Tech': 91000}`
- [ ] **B.** `{'Finance': 4, 'HR': 0, 'Tech': 2}`
- [ ] **C.** `{'HR': 0, 'Tech': 2, 'Finance': 4}`
- [ ] **D.** `{'Finance': 4, 'HR': 3, 'Tech': 1}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Those are the maximum salaries (`.max()`), not the row indices (`.idxmax()`).
- **Option B (Correct):** `groupby()` orders keys alphabetically (`Finance`, `HR`, `Tech`), and `idxmax()` returns the row index of the highest salary per group: Eve (`4`), Alice (`0`), and Charlie (`2`).
- **Option C (Incorrect):** Although dictionaries preserve insertion order, `groupby()` produces keys in sorted order (`Finance`, `HR`, `Tech`), not appearance order.
- **Option D (Incorrect):** Index `3` (Diana, `48000`) is the minimum HR salary, and index `1` (Bob, `85000`) is the minimum Tech salary.

</details>

---

### 74. Question

```python
df2.loc[6, "salary"] = 1
df2.fillna({"salary": 0, "rating": 3})
```

Look closely at row 6 (`name="smith"`, `department=NaN`, `rating=NaN`) after running both lines above in sequence. What is row 6's `"salary"` in the returned DataFrame?

- [ ] **A.** `0.0`
- [ ] **B.** `1.0`
- [ ] **C.** `NaN`
- [ ] **D.** `79000.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `fillna({"salary": 0})` only fills `NaN` cells; because line 1 already set `df2.loc[6, "salary"] = 1`, row 6's salary is no longer `NaN`.
- **Option B (Correct):** Line 1 mutates row 6's `"salary"` from `NaN` to `1.0`. Line 2 fills only remaining `NaN` values in `"salary"` (rows 7 and 10) with `0.0`, so row 6 stays `1.0` (while its `"rating"` becomes `3.0`).
- **Option C (Incorrect):** Neither line leaves row 6's salary as `NaN`.
- **Option D (Incorrect):** `79000.0` was from an earlier non-inplace `.fillna(df["salary"].median())` call, not stored in `df2`.

</details>

---

### 75. Question

```python
df_q1 = pd.DataFrame({"product": ["A", "B"], "sales": [100, 200]})
df_q2 = pd.DataFrame({"product": ["A", "C"], "sales": [300, 400]})
out = pd.concat([df_q1, df_q2])
print(list(out.index))
```

What does `print(list(out.index))` display?

- [ ] **A.** `[0, 1, 2, 3]`
- [ ] **B.** `[0, 1, 0, 1]`
- [ ] **C.** `['A', 'B', 'A', 'C']`
- [ ] **D.** `[0, 0, 1, 1]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[0, 1, 2, 3]` is produced only when `ignore_index=True` is passed.
- **Option B (Correct):** As shown in Cell 92 of the notebook, `pd.concat([df_q1, df_q2])` retains each DataFrame's original `0, 1` index, yielding `[0, 1, 0, 1]`.
- **Option C (Incorrect):** `"product"` is a data column, not the index.
- **Option D (Incorrect):** Concatenation preserves the order of rows (`df_q1` rows `0, 1` followed by `df_q2` rows `0, 1`), not interleaved indices.

</details>

---
### 76. Question

```python
df4 = pd.DataFrame({
    "name":       ["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 85000, None, 73000, 91000],
    "rating":     [4, 5, 5, 3, None, 4]
})
clean_df4 = df4.drop_duplicates()
print(list(clean_df4.index))
```

What does `print(list(clean_df4.index))` output?

- [ ] **A.** `[0, 1, 2, 3, 4]`
- [ ] **B.** `[0, 1, 3, 4, 5]`
- [ ] **C.** `[0, 2, 3, 4, 5]`
- [ ] **D.** `[0, 3, 4, 5]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `drop_duplicates()` does not automatically reset the index unless `.reset_index(drop=True)` is chained.
- **Option B (Correct):** As shown in Cell 75 of `pandas_2.ipynb`, `drop_duplicates()` keeps the first `"Bob"` (index `1`) and removes the duplicate at index `2`, leaving original index labels `[0, 1, 3, 4, 5]`.
- **Option C (Incorrect):** Index `2` is kept only when `keep="last"` is specified.
- **Option D (Incorrect):** `[0, 3, 4, 5]` occurs only when `keep=False` is passed.

</details>

---

### 77. Question

```python
df2 = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "smith", "klassen", "Aurora", "Franklin", np.nan],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech", np.nan, "HR", "Finance", np.nan, np.nan],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000, np.nan, np.nan, 74000, 50000, np.nan],
    "rating":     [4, 5, 5, 3, 4, 4, np.nan, 4, np.nan, 3, np.nan]
})
result = df2.dropna(subset=["salary"])
print(list(result["name"]))
```

Which names appear in `list(result["name"])`?

- [ ] **A.** `['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank']`
- [ ] **B.** `['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank', 'Aurora', 'Franklin']`
- [ ] **C.** `['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank', 'klassen', 'Aurora', 'Franklin']`
- [ ] **D.** `['Alice', 'Bob', 'Charlie', 'Diana', 'Eve', 'Frank', 'smith', 'Aurora', 'Franklin']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is the output of `df2.dropna()` without `subset`, which also drops `Aurora` (missing `rating`) and `Franklin` (missing `department`).
- **Option B (Correct):** `subset=["salary"]` drops only rows where `"salary"` is `NaN` (indices `6`, `7`, and `10`: `smith`, `klassen`, and the all-`NaN` row), preserving `Aurora` (`74000.0`) and `Franklin` (`50000.0`).
- **Option C (Incorrect):** `"klassen"` (row `7`) has `salary = NaN`, so `"klassen"` is dropped.
- **Option D (Incorrect):** `"smith"` (row `6`) has `salary = NaN`, so `"smith"` is dropped.

</details>

---

### 78. Question

```python
df2[df2["salary"].isna()]
```

How many rows and which exact index labels are returned by `df2[df2["salary"].isna()]` on the original `df2`?

- [ ] **A.** 3 rows with indices `[6, 7, 10]`
- [ ] **B.** 4 rows with indices `[6, 7, 8, 10]`
- [ ] **C.** 2 rows with indices `[6, 7]`
- [ ] **D.** 5 rows with indices `[6, 7, 8, 9, 10]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Looking at Cell 50 of the notebook, `"salary"` is `NaN` only at row `6` (`smith`), row `7` (`klassen`), and row `10` (`NaN`), returning 3 rows with indices `[6, 7, 10]`.
- **Option B (Incorrect):** Row `8` (`Aurora`) has `salary = 74000.0`, which is non-null.
- **Option C (Incorrect):** Row `10` is all `NaN`, so its `"salary"` is also `NaN` and is included.
- **Option D (Incorrect):** Rows `8` and `9` both have valid salaries (`74000.0` and `50000.0`).

</details>

---

### 79. Question

```python
customers = pd.DataFrame({
    "cust_id": ["C01", "C02", "C03", "C04"],
    "name":    ["Alice", "Bob", "Charlie", "Diana"],
    "city":    ["Mumbai", "Pune", "Mumbai", "Delhi"]
})
orders = pd.DataFrame({
    "order_id": ["O1001", "O1002", "O1003", "O1004", "O1005"],
    "cust_id":  ["C01", "C03", "C01", "C99", "C02"],
    "amount":   [5000, 3200, 1800, 9000, 4500],
    "status":   ["completed", "completed", "cancelled", "completed", "completed"]
})
res = customers.set_index("cust_id").join(orders.set_index("cust_id"), how="inner")
```

Select every true statement about `res` generated in the code above.

- [ ] **A.** `res.shape` is `(4, 5)`
- [ ] **B.** `list(res.columns)` is `['name', 'city', 'order_id', 'amount', 'status']`
- [ ] **C.** `res.index.name` is `'cust_id'`
- [ ] **D.** `"C99"` and `"C04"` are both present in `res.index`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** There are 4 matching rows (`C01`, `C01`, `C02`, `C03`) and 5 non-index columns (`name`, `city`, `order_id`, `amount`, `status`), giving shape `(4, 5)`.
- **Option B (Correct):** `customers` provides `['name', 'city']` and `orders` provides `['order_id', 'amount', 'status']`, while `cust_id` is the index.
- **Option C (Correct):** As verified in Cell 83 of the notebook, `res.index` is `Index(['C01', 'C01', 'C02', 'C03'], dtype='object', name='cust_id')`.
- **Option D (Incorrect):** Because `how="inner"`, unmatched keys `"C04"` (only in `customers`) and `"C99"` (only in `orders`) are excluded.

</details>

---

### 80. Question

```python
merged = pd.merge(orders, customers, on="cust_id", how="left")
print(merged.loc[merged["cust_id"] == "C99", ["order_id", "name", "city"]].to_dict("records"))
```

What does the `print(...)` statement output?

- [ ] **A.** `[]` (empty list because `"C99"` is dropped)
- [ ] **B.** `[{'order_id': 'O1004', 'name': nan, 'city': nan}]`
- [ ] **C.** `[{'order_id': 'O1004', 'name': 'Diana', 'city': 'Delhi'}]`
- [ ] **D.** It raises a `KeyError: 'C99'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"C99"` would only be dropped in an `inner` or `right` join (with `orders` on the left).
- **Option B (Correct):** In Cell 81, `orders.merge(customers, on='cust_id', how='left')` retains row 3 (`order_id='O1004'`, `cust_id='C99'`) and fills `name` and `city` with `NaN`.
- **Option C (Incorrect):** `Diana / Delhi` belongs to `"C04"`, which does not match `"C99"` and is omitted from this left join.
- **Option D (Incorrect):** Boolean filtering `merged["cust_id"] == "C99"` does not raise a `KeyError`.

</details>

---

### 81. Question

```python
df_q1 = pd.DataFrame({"product": ["A", "B"], "sales": [100, 200]})
df_q2 = pd.DataFrame({"product": ["A", "C"], "sales": [300, 400]})
res = pd.concat([df_q1, df_q2], ignore_index=True)
print(res.groupby("product")["sales"].sum().to_dict())
```

What dictionary does `print(...)` output?

- [ ] **A.** `{'A': 300, 'B': 200, 'C': 400}`
- [ ] **B.** `{'A': 400, 'B': 200, 'C': 400}`
- [ ] **C.** `{'A': 100, 'B': 200, 'C': 400}`
- [ ] **D.** `{'A': 400, 'B': 200, 'C': 300}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Product `"A"` appears in both `df_q1` (`100`) and `df_q2` (`300`), summing to `400`, not `300`.
- **Option B (Correct):** Concatenating stacks all 4 rows (`A: 100`, `B: 200`, `A: 300`, `C: 400`). Grouping by `"product"` and summing `"sales"` produces `A: 400`, `B: 200`, `C: 400`.
- **Option C (Incorrect):** Neither `"A"` row is dropped by `pd.concat()`.
- **Option D (Incorrect):** Product `"C"` has sales `400`, not `300`.

</details>

---

### 82. Question

```python
df2["salary"].fillna(df["salary"].median())
```

Using `df["salary"] = [52000, 85000, 91000, 48000, 73000, 88000]`, what exact numeric value replaces the `NaN` entries in `df2["salary"]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `79000`

#### Explanations:
To find `df["salary"].median()`:
1. Sort the 6 salary values in ascending order: `[48000, 52000, 73000, 85000, 88000, 91000]`.
2. Since `n = 6` (even), the median is the average of the 3rd and 4th values: `(73000 + 85000) ÷ 2 = 158000 ÷ 2 = 79000`.
3. As confirmed in Cells 57–58 of `pandas_2.ipynb`, `df["salary"].median()` evaluates to `79000.0`, which fills indices 6, 7, and 10.

</details>

---

### 83. Question

```python
top_earners = df.loc[df.groupby("department")["salary"].idxmax()]
print(list(top_earners["name"]))
```

What is printed for `list(top_earners["name"])`?

- [ ] **A.** `['Alice', 'Charlie', 'Eve']`
- [ ] **B.** `['Eve', 'Alice', 'Charlie']`
- [ ] **C.** `['Diana', 'Bob', 'Eve']`
- [ ] **D.** `['Eve', 'Diana', 'Charlie']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `idx` is sorted alphabetically by `department` (`Finance`, `HR`, `Tech`), so `Finance` (`Eve`) comes first, not `HR` (`Alice`).
- **Option B (Correct):** As shown in Cell 37 of the notebook, `idx` has values `[4, 0, 2]` corresponding to `Finance -> Eve`, `HR -> Alice`, `Tech -> Charlie`, so `df.loc[idx]["name"]` produces `['Eve', 'Alice', 'Charlie']`.
- **Option C (Incorrect):** `Diana` (`48000`) and `Bob` (`85000`) are the *lowest* earners in `HR` and `Tech`, not the highest.
- **Option D (Incorrect):** `Diana` is the lowest earner in `HR`, not the top earner.

</details>

---

### 84. Question

```python
df = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000],
    "rating":     [4, 5, 5, 3, 4, 4]
})
df["rating"].value_counts(normalize=True)
```

What are the exact values (rounded to 2 decimal places) returned for ratings `4`, `5`, and `3` respectively?

- [ ] **A.** `4: 0.50`, `5: 0.33`, `3: 0.17`
- [ ] **B.** `4: 3.00`, `5: 2.00`, `3: 1.00`
- [ ] **C.** `4: 0.33`, `5: 0.50`, `3: 0.17`
- [ ] **D.** `4: 0.67`, `5: 0.33`, `3: 0.17`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Out of 6 total rows, rating `4` appears `3` times (`3 ÷ 6 = 0.50`), rating `5` appears `2` times (`2 ÷ 6 = 0.333333 ≈ 0.33`), and rating `3` appears `1` time (`1 ÷ 6 = 0.166667 ≈ 0.17`), matching Cell 16 of the notebook.
- **Option B (Incorrect):** Those are raw unnormalized counts (`value_counts()` without `normalize=True`).
- **Option C (Incorrect):** Rating `4` has count `3` (`0.50`), not `2`.
- **Option D (Incorrect):** Proportions must sum to `1.00`; `0.67 + 0.33 + 0.17 = 1.17 > 1.00`.

</details>

---

### 85. Question

```python
df2.dropna(inplace=True)
print(len(df2))
```

After running `df2.dropna(inplace=True)` on the 11-row `df2` from the notebook, what does `print(len(df2))` output? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
1. `df2` originally has `11` rows (`0` through `10`).
2. Rows `6` (`smith`), `7` (`klassen`), `8` (`Aurora`), `9` (`Franklin`), and `10` (all `NaN`) each contain at least one `NaN` value.
3. `df2.dropna(inplace=True)` defaults to `how="any"`, removing those 5 incomplete rows directly from `df2`, leaving the `6` complete rows (`Alice`, `Bob`, `Charlie`, `Diana`, `Eve`, `Frank`).

</details>

---

### 86. Question

```python
summary = df.groupby("department").agg(
    headcount=("name", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
    avg_rating=("rating", "mean")
)
```

Which statements accurately match the values inside `summary` from Cell 22 of the notebook?

- [ ] **A.** For `Tech`: `headcount = 3`, `avg_salary = 88000.0`, `max_salary = 91000`
- [ ] **B.** For `HR`: `headcount = 2`, `avg_salary = 50000.0`, `avg_rating = 3.5`
- [ ] **C.** For `Finance`: `headcount = 1`, `avg_salary = 73000.0`, `max_salary = 73000`
- [ ] **D.** For `Tech`: `avg_rating = 4.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Tech` has Bob (`85000, 5`), Charlie (`91000, 5`), Frank (`88000, 4`): headcount `3`, mean salary `(85000+91000+88000)÷3 = 88000.0`, max salary `91000`.
- **Option B (Correct):** `HR` has Alice (`52000, 4`) and Diana (`48000, 3`): headcount `2`, mean salary `(52000+48000)÷2 = 50000.0`, mean rating `(4+3)÷2 = 3.5`.
- **Option C (Correct):** `Finance` has only Eve (`73000, 4`): headcount `1`, mean and max salary both `73000`.
- **Option D (Incorrect):** `Tech` average rating is `(5 + 5 + 4) ÷ 3 = 14 ÷ 3 = 4.666667`, not `4.5`.

</details>

---

### 87. Question

```python
a = pd.DataFrame({"id": [1, 2, 3], "val": [10, 20, 30]})
b = pd.DataFrame({"id": [2, 3, 4], "score": [80, 90, 100]})
res = pd.merge(a, b, on="id", how="right")
print(res.isna().sum().to_dict())
```

What dictionary does `print(res.isna().sum().to_dict())` output?

- [ ] **A.** `{'id': 0, 'val': 1, 'score': 0}`
- [ ] **B.** `{'id': 0, 'val': 0, 'score': 1}`
- [ ] **C.** `{'id': 0, 'val': 1, 'score': 1}`
- [ ] **D.** `{'id': 1, 'val': 1, 'score': 0}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A `right` join keeps all `id` values from `b` (`2, 3, 4`). Keys `2` and `3` match `a`; key `4` has no match in `a`, so `val` is `NaN` once (`'val': 1`) while `'id'` and `'score'` have `0` missing values.
- **Option B (Incorrect):** That would happen in a `left` join where key `1` from `a` has no `score` in `b`.
- **Option C (Incorrect):** That would happen in an `outer` join (`val` missing for `id=4`, `score` missing for `id=1`).
- **Option D (Incorrect):** The join key `'id'` comes from `b` (`2, 3, 4`) and has no `NaN`s.

</details>

---

### 88. Question

```python
d1 = pd.DataFrame({"k": [1, 2]}, index=[0, 1])
d2 = pd.DataFrame({"m": [10, 20]}, index=[1, 2])
out = pd.concat([d1, d2], axis=1)
print(out.shape)
```

What does `print(out.shape)` output?

- [ ] **A.** `(2, 2)`
- [ ] **B.** `(4, 2)`
- [ ] **C.** `(3, 2)`
- [ ] **D.** `(2, 4)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Indices `[0, 1]` and `[1, 2]` do not match identically; their union has 3 indices (`0, 1, 2`), not 2.
- **Option B (Incorrect):** `4` rows would result from `axis=0` (stacking vertically), not `axis=1`.
- **Option C (Correct):** Under `axis=1` with default `join="outer"`, `pd.concat` aligns on the union of row indices (`[0, 1, 2]` → 3 rows) and places `"k"` and `"m"` side by side (2 columns), giving shape `(3, 2)`.
- **Option D (Incorrect):** There are only 2 distinct columns (`k` and `m`), not 4.

</details>

---

### 89. Question

```python
df_bug = pd.DataFrame({
    "dept": ["HR", "Tech", "HR"],
    "sal":  [50, 90, 60]
})
out = df_bug.groupby("dept")["sal"].sum().reset_index(drop=True)
print(out)
```

A developer expected `out` to be a DataFrame with columns `['dept', 'sal']`, but got a Series without `'dept'`. Why?

- [ ] **A.** `df_bug.groupby("dept")["sal"].sum()` is a `Series` indexed by `"dept"`, and calling `.reset_index(drop=True)` discards `"dept"` and keeps a `Series` of values `[110, 90]`
- [ ] **B.** `.sum()` drops the `"dept"` index automatically before `reset_index()` runs
- [ ] **C.** `reset_index(drop=True)` cannot be called on a `Series` and returns `None`
- [ ] **D.** `"dept"` is dropped because `"HR"` appeared twice

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `.reset_index(drop=True)` on a `Series` drops the index (`"dept"`) and returns a `Series` with a `RangeIndex(0, 2)` (`0: 110, 1: 90`). Removing `drop=True` (`reset_index()`) converts it into the expected 2-column `DataFrame`.
- **Option B (Incorrect):** `.sum()` preserves `"dept"` as the `Series` index.
- **Option C (Incorrect):** `Series.reset_index(drop=True)` is valid and returns a `Series` (never `None`).
- **Option D (Incorrect):** Duplicate keys are simply grouped together and have nothing to do with dropping `"dept"`.

</details>

---

### 90. Question

```python
df = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000],
    "rating":     [4, 5, 5, 3, 4, 4]
})
print(df["department"].unique())
```

What is the exact order of elements in `df["department"].unique()`?

- [ ] **A.** `['Finance' 'HR' 'Tech']`
- [ ] **B.** `['HR' 'Tech' 'Finance']`
- [ ] **C.** `['Tech' 'HR' 'Finance']`
- [ ] **D.** `['HR' 'Finance' 'Tech']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Alphabetical sorting happens in `groupby()`, not `.unique()`.
- **Option B (Correct):** As shown in Cell 18 of the notebook, `Series.unique()` returns values in order of first appearance: `'HR'` (row 0), `'Tech'` (row 1), and `'Finance'` (row 4).
- **Option C (Incorrect):** Descending frequency order is produced by `.value_counts().index`, not `.unique()`.
- **Option D (Incorrect):** `'Tech'` appears at row 1 before `'Finance'` at row 4.

</details>

---

### 91. Question

```python
df2_clean = df2.dropna(how="all")
print(len(df2_clean))
```

Starting from the 11-row `df2` (`0`..`10`), what does `print(len(df2_clean))` output? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
1. In `df2`, rows `0`–`5` are complete, rows `6`–`9` have at least one non-null value (`smith` has `name`, `klassen` has `name/dept/rating`, `Aurora` has `name/dept/salary`, `Franklin` has `name/salary/rating`), and only row `10` is `NaN` in all 4 columns.
2. `dropna(how="all")` drops only row `10`, leaving `11 - 1 = 10` rows (matching Cell 55 of `pandas_2.ipynb`).

</details>

---

### 92. Question

```python
s = pd.Series([10, 20, np.nan, 40])
print(s.count(), len(s), s.isna().sum())
```

What three integers are printed by the statement above?

- [ ] **A.** `4 4 1`
- [ ] **B.** `3 4 1`
- [ ] **C.** `3 3 1`
- [ ] **D.** `4 3 0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `s.count()` skips `NaN`, so it returns `3`, not `4`.
- **Option B (Correct):** `s.count()` counts non-null values (`3`), `len(s)` counts total elements including `NaN` (`4`), and `s.isna().sum()` counts `NaN` values (`1`).
- **Option C (Incorrect):** `len(s)` counts all 4 elements regardless of `NaN`.
- **Option D (Incorrect):** `s.isna().sum()` is `1`, not `0`.

</details>

---

### 93. Question

```python
left = pd.DataFrame({"k": ["A", "A", "B"], "v1": [1, 2, 3]})
right = pd.DataFrame({"k": ["A", "A", "C"], "v2": [10, 20, 30]})
m = pd.merge(left, right, on="k", how="inner")
print(m)
```

How many rows are in `m`, and what are the values of `m["v2"].sum()`?

- [ ] **A.** 2 rows; `m["v2"].sum()` = `30`
- [ ] **B.** 4 rows; `m["v2"].sum()` = `60`
- [ ] **C.** 3 rows; `m["v2"].sum()` = `40`
- [ ] **D.** 5 rows; `m["v2"].sum()` = `60`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `"A"` appears twice in `left` and twice in `right`, an inner join forms their Cartesian product (`2 × 2 = 4` rows), not 2 rows.
- **Option B (Correct):** Only key `"A"` matches in both tables (`"B"` and `"C"` do not match). The 2 `"A"` rows in `left` pair with the 2 `"A"` rows in `right` to create `2 × 2 = 4` rows, where `v2` is `[10, 20, 10, 20]`, summing to `60`.
- **Option C (Incorrect):** Key `"B"` is excluded by `how="inner"`.
- **Option D (Incorrect):** Keys `"B"` and `"C"` are excluded by `how="inner"`.

</details>

---

### 94. Question

```python
df = pd.DataFrame({
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000]
})
df["dept_max"] = df.groupby("department")["salary"].transform("max")
print(list(df["dept_max"]))
```

What does `print(list(df["dept_max"]))` output?

- [ ] **A.** `[73000, 52000, 91000]`
- [ ] **B.** `[52000, 91000, 91000, 52000, 73000, 91000]`
- [ ] **C.** `[52000, 85000, 91000, 48000, 73000, 88000]`
- [ ] **D.** `[91000, 91000, 91000, 91000, 91000, 91000]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That 3-element output is from `.max()` or `.agg("max")`, which cannot even be assigned directly to a 6-row column without mismatching the index.
- **Option B (Correct):** `.transform("max")` maps each department's maximum (`HR: 52000`, `Tech: 91000`, `Finance: 73000`) back to every row in its original order (`HR, Tech, Tech, HR, Finance, Tech`).
- **Option C (Incorrect):** Those are the raw unaggregated salaries.
- **Option D (Incorrect):** `91000` is the global maximum, not each department's maximum.

</details>

---

### 95. Question

```python
df2 = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "smith", "klassen", "Aurora", "Franklin", np.nan],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech", np.nan, "HR", "Finance", np.nan, np.nan],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000, np.nan, np.nan, 74000, 50000, np.nan],
    "rating":     [4, 5, 5, 3, 4, 4, np.nan, 4, np.nan, 3, np.nan]
})
print(df2.isnull().sum().to_dict())
```

What dictionary is printed by `df2.isnull().sum().to_dict()`?

- [ ] **A.** `{'name': 1, 'department': 3, 'salary': 3, 'rating': 3}`
- [ ] **B.** `{'name': 0, 'department': 2, 'salary': 2, 'rating': 2}`
- [ ] **C.** `{'name': 1, 'department': 2, 'salary': 3, 'rating': 3}`
- [ ] **D.** `{'name': 1, 'department': 3, 'salary': 2, 'rating': 3}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As shown in Cell 45 of the notebook, `name` has `1` `NaN` (row 10), `department` has `3` `NaN`s (rows 6, 9, 10), `salary` has `3` `NaN`s (rows 6, 7, 10), and `rating` has `3` `NaN`s (rows 6, 8, 10).
- **Option B (Incorrect):** Fails to count row `10`, which is `NaN` across all 4 columns.
- **Option C (Incorrect):** `department` is missing in rows `6`, `9`, and `10` (3 rows, not 2).
- **Option D (Incorrect):** `salary` is missing in rows `6`, `7`, and `10` (3 rows, not 2).

</details>

---

### 96. Question

```python
df4 = pd.DataFrame({
    "name":       ["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 85000, None, 73000, 91000],
    "rating":     [4, 5, 5, 3, None, 4]
})
print(df4.groupby("department")["salary"].sum().to_dict())
```

What does `df4.groupby("department")["salary"].sum().to_dict()` print?

- [ ] **A.** `{'Finance': 73000.0, 'HR': 52000.0, 'Tech': 261000.0}`
- [ ] **B.** `{'Finance': 73000.0, 'HR': nan, 'Tech': 261000.0}`
- [ ] **C.** `{'Finance': 73000.0, 'HR': 52000.0, 'Tech': 176000.0}`
- [ ] **D.** `{'Finance': 73000.0, 'HR': 100000.0, 'Tech': 261000.0}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `groupby().sum()` skips `NaN` (`skipna=True` by default) and includes duplicate rows unless `drop_duplicates()` was called first. So `Finance = 73000.0`, `HR = 52000.0 + NaN = 52000.0`, and `Tech = 85000 + 85000 + 91000 = 261000.0`.
- **Option B (Incorrect):** `.sum()` ignores `NaN` in `HR` (Diana) rather than propagating `NaN`.
- **Option C (Incorrect):** `176000.0` would only result if the duplicate `Bob` row had been dropped first (`85000 + 91000`).
- **Option D (Incorrect):** Diana's salary in `df4` is `None`/`NaN`, not `48000`.

</details>

---

### 97. Question

```python
df_a = pd.DataFrame({"id": [1, 2], "x": [10, 20]})
df_b = pd.DataFrame({"id": [2, 3], "x": [200, 300]})
merged = pd.merge(df_a, df_b, on="id", how="inner", suffixes=("_a", "_b"))
print(list(merged.columns))
```

What does `print(list(merged.columns))` output?

- [ ] **A.** `['id', 'x', 'x']`
- [ ] **B.** `['id', 'x_a', 'x_b']`
- [ ] **C.** `['id', 'x_x', 'x_y']`
- [ ] **D.** `['id_a', 'x_a', 'id_b', 'x_b']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pandas never leaves colliding non-key column names un-suffixed in `merge()`.
- **Option B (Correct):** Because `on="id"`, `"id"` is merged into a single key column, while the overlapping non-key column `"x"` receives the custom `suffixes=("_a", "_b")`, producing `['id', 'x_a', 'x_b']`.
- **Option C (Incorrect):** `("_x", "_y")` are the defaults only when `suffixes` is not provided.
- **Option D (Incorrect):** The join key `"id"` is not duplicated or suffixed when passed via `on="id"`.

</details>

---

### 98. Question

```python
df = pd.DataFrame({
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "rating":     [4, 5, 5, 3, 4, 4],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000]
})
pt = df.pivot_table(index="department", columns="rating", values="salary", aggfunc="count")
print(pt.shape)
```

What is the shape `(rows, columns)` of `pt`?

- [ ] **A.** `(3, 3)`
- [ ] **B.** `(3, 6)`
- [ ] **C.** `(6, 3)`
- [ ] **D.** `(4, 4)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are `3` unique departments (`Finance`, `HR`, `Tech`) forming the rows, and `3` unique ratings (`3`, `4`, `5`) forming the columns, so `pt.shape` is `(3, 3)`.
- **Option B (Incorrect):** Columns correspond to unique `rating` values (`3, 4, 5`), not total rows (`6`).
- **Option C (Incorrect):** Rows correspond to unique `department` values (`3`), not total rows (`6`).
- **Option D (Incorrect):** `(4, 4)` would only occur if `margins=True` were added (appending the `'All'` row and `'All'` column).

</details>

---

### 99. Question

```python
customers = pd.DataFrame({
    "cust_id": ["C01", "C02", "C03", "C04"],
    "name":    ["Alice", "Bob", "Charlie", "Diana"],
    "city":    ["Mumbai", "Pune", "Mumbai", "Delhi"]
})
orders = pd.DataFrame({
    "order_id": ["O1001", "O1002", "O1003", "O1004", "O1005"],
    "cust_id":  ["C01", "C03", "C01", "C99", "C02"],
    "amount":   [5000, 3200, 1800, 9000, 4500],
    "status":   ["completed", "completed", "cancelled", "completed", "completed"]
})
out = pd.merge(orders, customers, on="cust_id", how="outer")
```

Select every true statement about `out`.

- [ ] **A.** `out.shape` is `(6, 6)`
- [ ] **B.** `out` contains 1 row for `"C99"` (with `name=NaN`, `city=NaN`) and 1 row for `"C04"` (with `order_id=NaN`, `amount=NaN`, `status=NaN`)
- [ ] **C.** `out.isna().sum().sum()` equals `5`
- [ ] **D.** `"C01"` appears only once in `out`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `orders` has 5 rows (all retained, including `C99`) plus 1 unmatched row from `customers` (`C04`), totaling `6` rows and `6` columns (`order_id, cust_id, amount, status, name, city`).
- **Option B (Correct):** An `outer` join keeps unmatched keys from both sides, placing `NaN` in the missing table's columns.
- **Option C (Correct):** `"C99"` has `2` `NaN`s (`name`, `city`) and `"C04"` has `3` `NaN`s (`order_id`, `amount`, `status`), totaling `2 + 3 = 5` `NaN` cells.
- **Option D (Incorrect):** `"C01"` has 2 orders (`O1001`, `O1003`), so `"C01"` appears twice in `out`.

</details>

---

### 100. Question

```python
df_q1 = pd.DataFrame({"product": ["A", "B"], "sales": [100, 200]})
df_q2 = pd.DataFrame({"product": ["A", "C"], "sales": [300, 400]})
res = pd.concat([df_q1, df_q2], axis=1)
print(res.shape, res.isna().sum().sum())
```

What does `print(res.shape, res.isna().sum().sum())` output?

- [ ] **A.** `(4, 2) 0`
- [ ] **B.** `(2, 4) 0`
- [ ] **C.** `(2, 4) 2`
- [ ] **D.** `(4, 4) 4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(4, 2)` is the shape for `axis=0` (vertical stacking), whereas `axis=1` places the two 2×2 DataFrames side by side.
- **Option B (Correct):** Both `df_q1` and `df_q2` share the exact same row index `[0, 1]` and each have 2 columns, so `pd.concat(..., axis=1)` aligns rows `[0, 1]` cleanly into a `(2, 4)` DataFrame (`['product', 'sales', 'product', 'sales']`) with `0` `NaN` values.
- **Option C (Incorrect):** Because both DataFrames have indices `[0, 1]`, no `NaN`s are introduced.
- **Option D (Incorrect):** Rows are aligned by index (`2` rows), not stacked (`4` rows).

</details>

---
### 101. Question

```python
# df2 has 11 rows: name has 1 NaN; department, salary, rating each have 3 NaNs
pct = df2.isnull().mean() * 100
```

What are the exact missing-value percentages (rounded to 2 decimal places) returned by `df2.isnull().mean() * 100`?

- [ ] **A.** `name: 9.09%` and `department, salary, rating: 27.27%`
- [ ] **B.** `name: 10.00%` and `department, salary, rating: 30.00%`
- [ ] **C.** `name: 9.09%` and `department, salary, rating: 18.18%`
- [ ] **D.** `name: 1.00%` and `department, salary, rating: 3.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `df2` has `11` rows. `1 ÷ 11 × 100 = 9.0909... ≈ 9.09%` for `name`, and `3 ÷ 11 × 100 = 27.2727... ≈ 27.27%` for `department`, `salary`, and `rating` (matching Cell 46 of `pandas_2.ipynb`).
- **Option B (Incorrect):** Dividing by `10` instead of `11` produces `10.00%` and `30.00%`.
- **Option C (Incorrect):** `18.18%` corresponds to `2 ÷ 11`, forgetting row `10` which is all `NaN`.
- **Option D (Incorrect):** `1.00` and `3.00` are raw counts (`.isnull().sum()`), not percentages.

</details>

---

### 102. Question

```python
total_missing = df2.isna().sum().sum()
```

Across all 11 rows and 4 columns of `df2` (`1` missing in `name`, `3` in `department`, `3` in `salary`, `3` in `rating`), what is `df2.isna().sum().sum()`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
1. `df2.isna().sum()` returns column-wise missing counts: `name = 1`, `department = 3`, `salary = 3`, `rating = 3`.
2. Calling `.sum()` a second time totals across all columns: `1 + 3 + 3 + 3 = 10` missing cells out of `11 × 4 = 44` total cells.

</details>

---

### 103. Question

```python
df2_imputed = df2.fillna({"salary": 0, "rating": 3})
print(df2_imputed["salary"].sum(), df2_imputed["rating"].sum())
```

In `df2`, non-null salaries are `[52000, 85000, 91000, 48000, 73000, 88000, 74000, 50000]` (3 `NaN`s) and non-null ratings are `[4, 5, 5, 3, 4, 4, 4, 3]` (3 `NaN`s). Which statements about `df2_imputed` are correct?

- [ ] **A.** `df2_imputed["salary"].sum()` equals `561000.0`
- [ ] **B.** `df2_imputed["rating"].sum()` equals `41.0`
- [ ] **C.** `df2_imputed["salary"].mean()` is lower than `df2["salary"].mean()`
- [ ] **D.** `df2_imputed.dropna()` keeps all `11` rows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sum of the 8 existing salaries (`52000 + 85000 + 91000 + 48000 + 73000 + 88000 + 74000 + 50000 = 561000`) plus three `0`s equals `561000.0`.
- **Option B (Correct):** Sum of the 8 existing ratings (`4 + 5 + 5 + 3 + 4 + 4 + 4 + 3 = 32`) plus three `3`s (`3 × 3 = 9`) equals `32 + 9 = 41.0`.
- **Option C (Correct):** `df2["salary"].mean()` divides `561000` by `8` (`70125.0`), whereas `df2_imputed["salary"].mean()` divides `561000` by `11` (`51000.0`).
- **Option D (Incorrect):** `name` (row 10) and `department` (rows 6, 9, 10) still contain `NaN`, so `df2_imputed.dropna()` keeps only `8` rows, not `11`.

</details>

---

### 104. Question

```python
df2.groupby("department")["salary"].mean()
```

In `df2`, `Finance` has Eve (`73000`) and Aurora (`74000`); `HR` has Alice (`52000`), Diana (`48000`), and klassen (`NaN`); `Tech` has Bob (`85000`), Charlie (`91000`), and Frank (`88000`). What is the average salary of `Finance` minus the average salary of `HR`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `23500`

#### Explanations:
1. `Finance` mean salary: `(73000 + 74000) ÷ 2 = 73500.0`.
2. `HR` mean salary (`groupby().mean()` skips `klassen`'s `NaN`): `(52000 + 48000) ÷ 2 = 50000.0`.
3. Difference: `73500 - 50000 = 23500`.

</details>

---

### 105. Question

```python
# df2 has 11 rows: Finance=2, HR=3, Tech=3, NaN department=3
s1 = df2.groupby("department").size()
s2 = df2.groupby("department", dropna=False).size()
```

Select every true statement comparing `s1` and `s2`.

- [ ] **A.** `len(s1)` is `3` and `s1.sum()` is `8`
- [ ] **B.** `len(s2)` is `4` and `s2.sum()` is `11`
- [ ] **C.** `s2` contains an explicit `NaN` index key with group size `3`
- [ ] **D.** `s1["HR"]` equals `2` because `klassen` has `salary = NaN`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** By default `dropna=True` excludes the 3 rows with missing `department`, leaving `3` groups (`Finance: 2, HR: 3, Tech: 3`) summing to `8`.
- **Option B (Correct):** Setting `dropna=False` retains the `NaN` group (`3` rows), giving `4` groups summing to all `11` rows.
- **Option C (Correct):** Rows `6` (`smith`), `9` (`Franklin`), and `10` (all `NaN`) form the `NaN` group of size `3`.
- **Option D (Incorrect):** `.size()` counts all rows in the `"HR"` group regardless of `NaN` in `"salary"`, so `s1["HR"] = 3`.

</details>

---

### 106. Question

```python
# orders: O1001(C01, 5000, completed), O1002(C03, 3200, completed),
#         O1003(C01, 1800, cancelled), O1004(C99, 9000, completed), O1005(C02, 4500, completed)
# customers: C01(Alice, Mumbai), C02(Bob, Pune), C03(Charlie, Mumbai), C04(Diana, Delhi)
m = orders.merge(customers, on="cust_id", how="left")
```

In the merged DataFrame `m`, what is the total `amount` of `"completed"` orders placed by customers living in `"Mumbai"`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8200`

#### Explanations:
1. Matching `"Mumbai"` customers are `C01` (Alice) and `C03` (Charlie).
2. Their orders in `orders` are: `O1001` (`C01`, `5000`, `completed`), `O1002` (`C03`, `3200`, `completed`), and `O1003` (`C01`, `1800`, `cancelled`).
3. Filtering for `status == "completed"` and `city == "Mumbai"` keeps `O1001` and `O1002`: `5000 + 3200 = 8200`. (`O1004` has `city=NaN`, `O1005` is `"Pune"`).

</details>

---

### 107. Question

```python
left_total = orders.merge(customers, on="cust_id", how="left")["amount"].sum()
inner_total = orders.merge(customers, on="cust_id", how="inner")["amount"].sum()
diff = left_total - inner_total
```

What is the value of `diff` (`left_total - inner_total`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9000`

#### Explanations:
1. `how="left"` keeps all 5 orders: `5000 + 3200 + 1800 + 9000 + 4500 = 23500`.
2. `how="inner"` drops the unmatched `"C99"` order (`O1004`, `9000`), keeping `5000 + 3200 + 1800 + 4500 = 14500`.
3. `diff = 23500 - 14500 = 9000` (exactly the orphan `"C99"` order amount).

</details>

---

### 108. Question

```python
res = orders.merge(customers, on="cust_id", how="outer").groupby("city")["amount"].sum()
```

Which statements accurately reflect the values in `res`?

- [ ] **A.** `res["Mumbai"]` equals `10000.0` (`5000 + 3200 + 1800`)
- [ ] **B.** `res["Pune"]` equals `4500.0`
- [ ] **C.** `res["Delhi"]` equals `0.0` because Diana (`C04`) has `amount = NaN` and `groupby().sum()` sums an all-`NaN` group to `0.0`
- [ ] **D.** Order `O1004` (`9000`, `C99`) is included under `"Delhi"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All orders for `C01` and `C03` (`5000`, `3200`, `1800`) map to `"Mumbai"` and sum to `10000.0`.
- **Option B (Correct):** `C02` (`Bob`, `"Pune"`) has order `O1005` for `4500`, giving `4500.0`.
- **Option C (Correct):** `C04` (`Diana`, `"Delhi"`) is retained by `how="outer"` with `amount = NaN`. In Pandas, `sum()` over an all-`NaN` group returns `0.0` (`min_count=0` by default).
- **Option D (Incorrect):** `O1004` (`C99`) has `city = NaN`, so it is excluded by `groupby("city")` (`dropna=True` by default) and is not placed in `"Delhi"`.

</details>

---

### 109. Question

```python
filled_sal = df2["salary"].fillna(df["salary"].median())
```

Recall `df["salary"].median()` is `79000.0`, and `df2["salary"]` has 8 non-null values summing to `561000.0` plus 3 `NaN`s. What is `round(filled_sal.mean(), 2)`?

- [ ] **A.** `70125.00`
- [ ] **B.** `72545.45`
- [ ] **C.** `79000.00`
- [ ] **D.** `51000.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `561000 ÷ 8 = 70125.00` is the mean *before* filling the 3 `NaN`s.
- **Option B (Correct):** After filling the 3 `NaN`s with `79000.0`, the sum across all 11 rows is `561000 + 3 × 79000 = 561000 + 237000 = 798000`. Dividing by `11` gives `798000 ÷ 11 = 72545.4545... ≈ 72545.45`.
- **Option C (Incorrect):** `79000.00` is the median of `df["salary"]`, not the mean of `filled_sal`.
- **Option D (Incorrect):** `51000.00` is the mean when filling with `0` (`561000 ÷ 11`).

</details>

---

### 110. Question

```python
df = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000],
    "rating":     [4, 5, 5, 3, 4, 4]
})
g = df.groupby(["department", "rating"])["salary"].count()
```

How many non-empty `(department, rating)` groups exist in `g`, and which group has count `2`?

- [ ] **A.** `5` groups; `('Tech', 5)` has count `2`
- [ ] **B.** `6` groups; `('Tech', 4)` has count `2`
- [ ] **C.** `9` groups; `('HR', 4)` has count `2`
- [ ] **D.** `5` groups; `('HR', 3)` has count `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The observed pairs are `('Finance', 4): 1`, `('HR', 3): 1`, `('HR', 4): 1`, `('Tech', 4): 1`, and `('Tech', 5): 2` (Bob and Charlie), giving `5` groups total.
- **Option B (Incorrect):** Only observed combinations appear, so there are `5` groups, not `6`, and `('Tech', 4)` has count `1` (Frank).
- **Option C (Incorrect):** `3 × 3 = 9` would be the full Cartesian grid of a `pivot_table`, not observed `groupby` pairs.
- **Option D (Incorrect):** `('HR', 3)` has count `1` (Diana).

</details>

---

### 111. Question

```python
df_q1 = pd.DataFrame({"product": ["A", "B"], "sales": [100, 200]})
df_q2 = pd.DataFrame({"product": ["A", "C"], "sales": [300, 400], "tax": [30, 40]})
c = pd.concat([df_q1, df_q2], ignore_index=True)
```

Select every true statement about `c`.

- [ ] **A.** `c.shape` is `(4, 3)`
- [ ] **B.** `c["tax"].isna().sum()` is `2`
- [ ] **C.** `c["tax"].fillna(0).sum()` is `70.0`
- [ ] **D.** `c.dropna().shape` is `(4, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Vertical concatenation produces `2 + 2 = 4` rows and the union of columns `['product', 'sales', 'tax']` (`3` columns).
- **Option B (Correct):** The `2` rows from `df_q1` lack a `"tax"` column, so they receive `NaN` in `"tax"`.
- **Option C (Correct):** Filling the 2 `NaN`s with `0` and summing `[0, 0, 30, 40]` gives `70.0`.
- **Option D (Incorrect):** `c.dropna()` removes the 2 `df_q1` rows with `tax = NaN`, resulting in shape `(2, 3)`.

</details>

---

### 112. Question

```python
df4 = pd.DataFrame({
    "name":       ["Alice", "Bob", "Bob", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 85000, None, 73000, 91000],
    "rating":     [4, 5, 5, 3, None, 4]
})
dedup_mean = df4.drop_duplicates()["salary"].mean()
```

What is the exact value of `dedup_mean`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `75250`

#### Explanations:
1. `df4.drop_duplicates()` removes the duplicate `"Bob"` row (index `2`), leaving 5 rows: Alice (`52000`), Bob (`85000`), Diana (`NaN`), Eve (`73000`), and Frank (`91000`).
2. `.mean()` skips `NaN` (`Diana`), averaging the 4 non-null salaries: `(52000 + 85000 + 73000 + 91000) ÷ 4 = 301000 ÷ 4 = 75250.0`.

</details>

---

### 113. Question

```python
dept_means = df4.drop_duplicates().groupby("department")["salary"].mean()
```

Which statements accurately match the department means in `dept_means` after deduplicating `df4`?

- [ ] **A.** `dept_means["Finance"]` is `73000.0`
- [ ] **B.** `dept_means["HR"]` is `52000.0`
- [ ] **C.** `dept_means["Tech"]` is `88000.0`
- [ ] **D.** `dept_means["Tech"]` is `87000.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Finance` has only Eve (`73000.0`).
- **Option B (Correct):** `HR` has Alice (`52000.0`) and Diana (`NaN`); skipping `NaN` leaves `52000.0 ÷ 1 = 52000.0`.
- **Option C (Correct):** After dropping the duplicate Bob (`85000`), `Tech` has Bob (`85000`) and Frank (`91000`), averaging `(85000 + 91000) ÷ 2 = 88000.0`.
- **Option D (Incorrect):** `(85000 + 85000 + 91000) ÷ 3 = 87000.0` is the mean *before* `drop_duplicates()`.

</details>

---

### 114. Question

```python
dev = (df["salary"] - df.groupby("department")["salary"].transform("mean")).abs().sum()
```

Using `df` (where department means are `HR: 50000`, `Tech: 88000`, `Finance: 73000`, and salaries are `[52000, 85000, 91000, 48000, 73000, 88000]`), what is `dev`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10000`

#### Explanations:
Compute `|salary - dept_mean|` for each of the 6 employees:
- Alice (`HR`): `|52000 - 50000| = 2000`
- Bob (`Tech`): `|85000 - 88000| = 3000`
- Charlie (`Tech`): `|91000 - 88000| = 3000`
- Diana (`HR`): `|48000 - 50000| = 2000`
- Eve (`Finance`): `|73000 - 73000| = 0`
- Frank (`Tech`): `|88000 - 88000| = 0`
Total absolute deviation: `2000 + 3000 + 3000 + 2000 + 0 + 0 = 10000`.

</details>

---

### 115. Question

```python
pt = df.pivot_table(index="department", columns="rating", values="salary", aggfunc="sum", margins=True)
```

Select every true statement about the grand total and marginal values in `pt`.

- [ ] **A.** `pt.shape` is `(4, 4)`
- [ ] **B.** `pt.loc["All", "All"]` equals `437000`
- [ ] **C.** `pt.loc["All", 4]` (sum of all rating-4 salaries) equals `213000.0`
- [ ] **D.** `pt.loc["Tech", "All"]` equals `264000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `3` departments + `1` `'All'` row = `4` rows; `3` ratings (`3, 4, 5`) + `1` `'All'` column = `4` columns.
- **Option B (Correct):** Total salary across all 6 employees is `52000 + 85000 + 91000 + 48000 + 73000 + 88000 = 437000`.
- **Option C (Correct):** Employees with rating `4` are Alice (`52000`), Eve (`73000`), and Frank (`88000`), summing to `52000 + 73000 + 88000 = 213000.0`.
- **Option D (Correct):** Total `Tech` salary is `85000 + 91000 + 88000 = 264000`.

</details>

---

### 116. Question

```python
res = customers.merge(orders, on="cust_id", how="left")
```

Look closely at the table order (`customers` on the left, `orders` on the right) with `how="left"`. Which statements are true?

- [ ] **A.** `res.shape` is `(5, 6)`
- [ ] **B.** `res.isna().sum().sum()` equals `3`
- [ ] **C.** `"C04"` (`Diana`) appears once with `NaN` in `"order_id"`, `"amount"`, and `"status"`
- [ ] **D.** `"C99"` (`O1004`) is included with `name = NaN`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `C01` matches 2 orders (`O1001`, `O1003`), `C02` matches 1 (`O1005`), `C03` matches 1 (`O1002`), and `C04` is kept unmatched (`1` row), giving `2 + 1 + 1 + 1 = 5` rows and `6` columns.
- **Option B (Correct):** Only `C04` has missing values (`order_id`, `amount`, `status`), yielding `3` `NaN` cells in total.
- **Option C (Correct):** `customers` is on the left, so `C04` is preserved with `NaN` for the 3 order columns.
- **Option D (Incorrect):** `"C99"` exists only in `orders` (the right table) and is discarded in a `left` join with `customers` on the left.

</details>

---

### 117. Question

```python
ranges = df.groupby("department")["salary"].max() - df.groupby("department")["salary"].min()
```

What is the salary range (`max - min`) for `"Finance"`, `"HR"`, and `"Tech"` respectively?

- [ ] **A.** `Finance: 0`, `HR: 4000`, `Tech: 6000`
- [ ] **B.** `Finance: 73000`, `HR: 4000`, `Tech: 6000`
- [ ] **C.** `Finance: 0`, `HR: 5000`, `Tech: 3000`
- [ ] **D.** `Finance: 0`, `HR: 4000`, `Tech: 3000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Finance` (`73000 - 73000 = 0`), `HR` (`52000 - 48000 = 4000`), and `Tech` (`91000 - 85000 = 6000`).
- **Option B (Incorrect):** `73000 - 73000 = 0`, not `73000`.
- **Option C (Incorrect):** `HR` range is `4000` and `Tech` range is `91000 - 85000 = 6000`.
- **Option D (Incorrect):** `Tech` min is `85000` (Bob), not `88000` (Frank), so `91000 - 85000 = 6000`.

</details>

---

### 118. Question

```python
res = df2.dropna(subset=["department"])["salary"].sum()
```

In `df2`, rows 0–5 have valid departments (`52000, 85000, 91000, 48000, 73000, 88000`), row 7 (`HR`) has `salary=NaN`, row 8 (`Finance`) has `salary=74000`, and rows 6, 9, 10 have `department=NaN` (`Franklin` at row 9 has `salary=50000`). What is `res`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `511000`

#### Explanations:
1. `dropna(subset=["department"])` drops rows `6`, `9`, and `10` (so `Franklin`'s `50000` is removed!).
2. Remaining rows with non-null `salary` are rows `0`–`5` (`437000`) plus row `8` (`Aurora`, `74000`).
3. `437000 + 74000 = 511000`.

</details>

---

### 119. Question

```python
idx_min = df.groupby("department")["salary"].idxmin()
low_earners_total = df.loc[idx_min, "salary"].sum()
```

What is `low_earners_total` across the three departments in `df`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `206000`

#### Explanations:
1. Minimum salary per department: `Finance` = `73000` (Eve, index 4), `HR` = `48000` (Diana, index 3), `Tech` = `85000` (Bob, index 1).
2. Summing those three lowest-earner salaries: `73000 + 48000 + 85000 = 206000`.

</details>

---

### 120. Question

```python
t1 = pd.DataFrame({"k": [1, 2, 2, 3], "x": [10, 20, 30, 40]})
t2 = pd.DataFrame({"k": [2, 2, 4], "y": [100, 200, 400]})
```

Compare the resulting row counts of merging `t1` and `t2` on `"k"` under all four join types.

- [ ] **A.** `how="inner"` produces `4` rows (from the `2 × 2` match on `k=2`)
- [ ] **B.** `how="left"` produces `6` rows (`k=1`, four `k=2` rows, and `k=3`)
- [ ] **C.** `how="right"` produces `5` rows (four `k=2` rows and `k=4`)
- [ ] **D.** `how="outer"` produces `7` rows (`k=1`, four `k=2` rows, `k=3`, and `k=4`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Only `k=2` matches (`2` rows in `t1` × `2` rows in `t2` = `4` rows).
- **Option B (Correct):** `left` keeps the `4` matched rows plus `k=1` and `k=3` (`4 + 2 = 6` rows).
- **Option C (Correct):** `right` keeps the `4` matched rows plus `k=4` (`4 + 1 = 5` rows).
- **Option D (Correct):** `outer` keeps the `4` matched rows plus `k=1`, `k=3`, and `k=4` (`4 + 3 = 7` rows).

</details>

---

### 121. Question

```python
df_a = pd.DataFrame({"a": [1, 2, 3]}, index=[0, 1, 2])
df_b = pd.DataFrame({"b": [10, 20, 30]}, index=[1, 2, 3])
c_outer = pd.concat([df_a, df_b], axis=1)
c_inner = pd.concat([df_a, df_b], axis=1, join="inner")
```

Which statements about `c_outer` and `c_inner` are true?

- [ ] **A.** `c_outer.shape` is `(4, 2)` and contains `2` `NaN` values (at index `0` col `b` and index `3` col `a`)
- [ ] **B.** `c_inner.shape` is `(2, 2)` with index `[1, 2]` and `0` `NaN` values
- [ ] **C.** `c_outer["a"].sum()` equals `6.0` and `c_inner["a"].sum()` equals `5`
- [ ] **D.** `c_inner` keeps index `0` and index `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Union of indices `{0, 1, 2, 3}` gives `4` rows; index `0` lacks `b` (`NaN`) and index `3` lacks `a` (`NaN`).
- **Option B (Correct):** Intersection of indices `{1, 2}` gives `2` complete rows and `0` `NaN`s.
- **Option C (Correct):** In `c_outer`, `a` has `[1.0, 2.0, 3.0, NaN]` (sum `6.0`); in `c_inner`, `a` has `[2, 3]` (sum `5`).
- **Option D (Incorrect):** `join="inner"` retains only indices present in *both* DataFrames (`1` and `2`).

</details>

---

### 122. Question

```python
df = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000],
    "rating":     [4, 5, 5, 3, 4, 4]
})
top_dept_avg = df.groupby("department")["salary"].mean().max()
bot_dept_avg = df.groupby("department")["salary"].mean().min()
```

What is `top_dept_avg - bot_dept_avg`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `38000`

#### Explanations:
1. Department average salaries in `df`: `Finance = 73000.0`, `HR = 50000.0`, `Tech = 88000.0`.
2. Highest department average (`top_dept_avg`): `88000.0` (`Tech`).
3. Lowest department average (`bot_dept_avg`): `50000.0` (`HR`).
4. Difference: `88000 - 50000 = 38000`.

</details>

---

### 123. Question

```python
orders = pd.DataFrame({
    "order_id": ["O1001", "O1002", "O1003", "O1004", "O1005"],
    "cust_id":  ["C01", "C03", "C01", "C99", "C02"],
    "amount":   [5000, 3200, 1800, 9000, 4500],
    "status":   ["completed", "completed", "cancelled", "completed", "completed"]
})
cust_stats = orders.groupby("cust_id").agg(
    order_count=("order_id", "count"),
    total_spend=("amount", "sum")
)
```

Select every true statement about `cust_stats`.

- [ ] **A.** `len(cust_stats)` is `4` (keys `'C01'`, `'C02'`, `'C03'`, `'C99'`)
- [ ] **B.** `cust_stats.loc["C01", "order_count"]` is `2` and `cust_stats.loc["C01", "total_spend"]` is `6800`
- [ ] **C.** `cust_stats["total_spend"].idxmax()` returns `'C99'`
- [ ] **D.** `'C04'` appears in `cust_stats` with `order_count = 0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `orders["cust_id"]` has 4 unique values: `'C01'`, `'C02'`, `'C03'`, `'C99'`.
- **Option B (Correct):** `'C01'` placed `O1001` (`5000`) and `O1003` (`1800`), giving `order_count = 2` and `total_spend = 6800`.
- **Option C (Correct):** `'C99'` has `total_spend = 9000`, which exceeds `'C01'` (`6800`), `'C02'` (`4500`), and `'C03'` (`3200`).
- **Option D (Incorrect):** `'C04'` is in `customers`, not `orders`, so it does not appear when grouping `orders` alone.

</details>

---

### 124. Question

```python
df2_step1 = df2.dropna(subset=["salary"])        # keeps 8 rows
df2_step2 = df2_step1.fillna({"department": "Unknown", "rating": 0})
print(df2_step2.isna().sum().sum())
```

Trace `df2_step1` and `df2_step2` starting from the original 11-row `df2`. What does `print(df2_step2.isna().sum().sum())` output?

- [ ] **A.** `0`
- [ ] **B.** `1`
- [ ] **C.** `2`
- [ ] **D.** `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `df2`, the only missing `"name"` is at row `10` (which also has `salary = NaN`), so `dropna(subset=["salary"])` drops rows `6`, `7`, and `10`. Among the 8 remaining rows (`0`–`5`, `8`, `9`), only row `8` (`rating = NaN`) and row `9` (`department = NaN`) had missing values—and both are filled in `df2_step2`, leaving `0` `NaN` cells.
- **Option B (Incorrect):** Row `10` (the only missing `name`) was already removed in step 1.
- **Option C (Incorrect):** Both `department` and `rating` `NaN`s are filled in step 2.
- **Option D (Incorrect):** No `NaN` cells remain anywhere in `df2_step2`.

</details>

---

### 125. Question

```python
df = pd.DataFrame({
    "name":       ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"],
    "department": ["HR", "Tech", "Tech", "HR", "Finance", "Tech"],
    "salary":     [52000, 85000, 91000, 48000, 73000, 88000],
    "rating":     [4, 5, 5, 3, 4, 4]
})
summary = df.groupby("department").agg(
    headcount=("name", "count"),
    avg_salary=("salary", "mean"),
    avg_rating=("rating", "mean")
).reset_index()
```

Which statements accurately summarize the final `summary` DataFrame?

- [ ] **A.** `summary.shape` is `(3, 4)` with columns `['department', 'headcount', 'avg_salary', 'avg_rating']`
- [ ] **B.** `summary["headcount"].sum()` equals `6`
- [ ] **C.** `summary["avg_salary"].mean()` equals `70333.33` (rounded to 2 decimal places), which differs from `df["salary"].mean()` (`72833.33`) because department sizes are unequal
- [ ] **D.** `summary.index` is `Index(['Finance', 'HR', 'Tech'], name='department')`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.reset_index()` moves `"department"` into a column, yielding `3` rows × `4` columns.
- **Option B (Correct):** `1 + 2 + 3 = 6` total employees.
- **Option C (Correct):** Mean of group means `(73000 + 50000 + 88000) ÷ 3 = 211000 ÷ 3 = 70333.33`, which differs from the overall employee mean (`437000 ÷ 6 = 72833.33`)—a classic unweighted vs weighted average effect.
- **Option D (Incorrect):** Because `.reset_index()` was chained at the end, `summary.index` is `RangeIndex(0, 3)`, not the department names.

</details>

---
