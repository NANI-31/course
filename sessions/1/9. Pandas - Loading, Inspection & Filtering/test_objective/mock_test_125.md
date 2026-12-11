# Topic 4 Mock Test (125 Questions) — Pandas: Loading, Inspection & Filtering

### 1. Question

A DataFrame is built on top of NumPy arrays and adds row index labels and column names.

Which of the following best describes the relationship between a Pandas DataFrame and a Pandas Series?

- [ ] **A.** A DataFrame is a 1-D labelled array, while a Series is a 2-D grid of unnamed numbers
- [ ] **B.** Every column in a DataFrame is a 1-D labelled Series sharing the same row index
- [ ] **C.** A Series cannot have an index, whereas a DataFrame always has both a row index and column names
- [ ] **D.** A DataFrame can only store columns of the exact same dtype, just like a single Series

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the dimensions: a DataFrame is a 2-D table, whereas a Series is a 1-D labelled array.
- **Option B (Correct):** As covered in the pre-read and lesson notes, a DataFrame is a 2-D labelled table composed of multiple 1-D Series columns that share a common row index.
- **Option C (Incorrect):** Every Series has an `.index` attribute storing its row labels (for example `RangeIndex` or custom string labels).
- **Option D (Incorrect):** Different columns (Series) in a DataFrame can hold different data types (e.g., `int64`, `float64`, `object`, `datetime64`), unlike a homogeneous NumPy array.

</details>

---

### 2. Question

You import Pandas using the standard alias `import pandas as pd` and load a CSV file into a variable `df`.

Which statements about `df` and its inspection attributes are correct?

- [ ] **A.** `df.shape` returns a tuple `(number_of_rows, number_of_columns)`
- [ ] **B.** `df.dtypes` shows the data type of every column in the DataFrame
- [ ] **C.** `df.columns` returns a plain Python `list` by default without calling `.tolist()`
- [ ] **D.** `df.index` displays the row labels (such as `RangeIndex(start=0, stop=7, step=1)`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `df.shape` is an attribute returning a 2-element tuple `(rows, columns)`.
- **Option B (Correct):** `df.dtypes` returns a Series mapping each column name to its data type (e.g., `int64`, `object`).
- **Option C (Incorrect):** `df.columns` returns a `pandas.core.indexes.base.Index` object; you must call `df.columns.tolist()` to convert it into a plain Python `list`.
- **Option D (Correct):** `df.index` holds the row labels of the DataFrame, defaulting to a `RangeIndex(start=0, stop=N, step=1)`.

</details>

---

### 3. Question

```python
import pandas as pd
df = pd.read_csv("employees.csv")
```

What does `df.tail(3)` return?

- [ ] **A.** The last 3 rows of `df` in reversed order (bottom row first)
- [ ] **B.** The last 3 rows of `df` in their original row order
- [ ] **C.** The last 3 columns of `df` across all rows
- [ ] **D.** A tuple of `(3, number_of_columns)` describing the bottom slice

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `tail()` preserves the original order of rows; it does not reverse them.
- **Option B (Correct):** `df.tail(n)` returns the last `n` rows (default 5) in their original top-to-bottom order.
- **Option C (Incorrect):** `tail()` operates on rows, not columns.
- **Option D (Incorrect):** `tail(3)` returns a DataFrame, not a shape tuple.

</details>

---

### 4. Question

When inspecting a newly loaded DataFrame `df`, analysts run a quick-look sequence including `df.info()` and `df.describe()`.

Which of the following items are displayed by `df.info()`?

- [ ] **A.** Column names and their order
- [ ] **B.** Non-null count per column
- [ ] **C.** Data type (`Dtype`) of each column and approximate memory usage
- [ ] **D.** Mean, standard deviation, and 25%/50%/75% quartiles for numeric columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `df.info()` lists every column index and name in order.
- **Option B (Correct):** `df.info()` reports the exact non-null count for each column, helping spot missing values immediately.
- **Option C (Correct):** `df.info()` outputs each column's `Dtype` along with a summary of dtype counts and memory usage.
- **Option D (Incorrect):** Summary statistics such as mean, `std`, `min`, quartiles, and `max` are returned by `df.describe()`, not `df.info()`.

</details>

---

### 5. Question

```python
s1 = df["salary"]
s2 = df[["salary"]]
```

What are the types of `s1` and `s2` respectively?

- [ ] **A.** `s1` is a DataFrame and `s2` is a Series
- [ ] **B.** Both `s1` and `s2` are Series
- [ ] **C.** `s1` is a Series and `s2` is a DataFrame
- [ ] **D.** Both `s1` and `s2` are DataFrames

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Single brackets with a string column name return a Series, while a list of column names returns a DataFrame.
- **Option B (Incorrect):** Passing a list `["salary"]` inside `df[...]` preserves the 2-D DataFrame container.
- **Option C (Correct):** `df["salary"]` returns a 1-D `pandas.core.series.Series`, whereas `df[["salary"]]` (passing a list of one column name) returns a 2-D `pandas.core.frame.DataFrame`.
- **Option D (Incorrect):** Single-bracket string indexing `df["salary"]` reduces to a 1-D Series.

</details>

---

### 6. Question

In `pd.read_csv()`, several parameters customize how raw file text is parsed into a DataFrame.

Which statements accurately describe `pd.read_csv()` parameters?

- [ ] **A.** `sep="\t"` is used to read tab-separated files instead of comma-separated files
- [ ] **B.** `usecols=["name", "salary"]` loads only the specified columns from the CSV
- [ ] **C.** `dtype={"emp_id": str}` forces `emp_id` to be read as text rather than an integer
- [ ] **D.** `parse_dates=["join_date"]` filters out rows where `join_date` is missing

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `sep` specifies the field delimiter; `\t` parses tab-separated files.
- **Option B (Correct):** `usecols` restricts loading to the listed column names, saving memory and time.
- **Option C (Correct):** `dtype` overrides type inference at load time, preventing IDs like `emp_id` from being parsed as `int64`.
- **Option D (Incorrect):** `parse_dates` converts date strings into `datetime64` values (turning missing dates into `NaT`); it does not drop or filter rows.

</details>

---

### 7. Question

```python
df.T
```

What does the `.T` attribute do on a Pandas DataFrame?

- [ ] **A.** Converts all columns to `datetime64` timestamps
- [ ] **B.** Returns the transpose of the DataFrame, swapping rows and columns
- [ ] **C.** Trims leading and trailing whitespace from every string column
- [ ] **D.** Returns `True` if the DataFrame has no missing values

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Date parsing is done via `parse_dates` or datetime conversion, not `.T`.
- **Option B (Correct):** As listed in the inspection tools table in `Notes.md`, `df.T` transposes the DataFrame so row indices become columns and column names become row indices.
- **Option C (Incorrect):** Whitespace trimming requires `.str.strip()`, not `.T`.
- **Option D (Incorrect):** Missing-value checks use `isna()` / `isnull()`, not `.T`.

</details>

---

### 8. Question

When creating a DataFrame directly from a Python dictionary with `pd.DataFrame(data)`:

```python
data = {
    "Name": ["Jai", "Princi", "Gaurav", "Anuj"],
    "Age": [27, 24, 22, 32],
    "Address": ["Delhi", "Kanpur", "Allahabad", "Kannauj"]
}
df2 = pd.DataFrame(data)
```

Which statements about `df2` are true?

- [ ] **A.** Each dictionary key becomes a column name in `df2`
- [ ] **B.** Each list value in `data` supplies the values for one column
- [ ] **C.** `df2.index` defaults to `RangeIndex(start=0, stop=4, step=1)`
- [ ] **D.** `df2.shape` is `(3, 4)` because there are 3 keys and 4 items per list

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dictionary keys map directly to DataFrame column headers (`Name`, `Age`, `Address`).
- **Option B (Correct):** Each key's list provides the vertical column entries across the rows.
- **Option C (Correct):** Without a custom `index=` argument, Pandas assigns `RangeIndex(start=0, stop=4, step=1)`.
- **Option D (Incorrect):** `df.shape` is `(rows, columns)`, so with 4 records and 3 columns, `df2.shape` is `(4, 3)`.

</details>

---

### 9. Question

You extract a single column from a DataFrame into a Series `s = df["salary"]`.

Which attribute returns the underlying 1-D NumPy array stored inside `s`?

- [ ] **A.** `s.dtype`
- [ ] **B.** `s.values`
- [ ] **C.** `s.index`
- [ ] **D.** `s.name`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `s.dtype` returns the data type of the elements, not the array itself.
- **Option B (Correct):** `s.values` (and `s.to_numpy()`) exposes the underlying `numpy.ndarray` backing the Series.
- **Option C (Incorrect):** `s.index` returns the row index labels, not the data values array.
- **Option D (Incorrect):** `s.name` returns the column/Series name (`'salary'`).

</details>

---

### 10. Question

Consider selecting rows and columns with `df.loc[]` versus `df.iloc[]`.

Which of the following statements accurately contrast `loc` and `iloc`?

- [ ] **A.** `loc` uses index labels and column names, whereas `iloc` uses 0-based integer positions
- [ ] **B.** `df.loc[0:3]` includes the row labeled `3`, whereas `df.iloc[0:3]` excludes position `3`
- [ ] **C.** `df.iloc[-1]` returns the last row, whereas `df.loc[-1]` raises a `KeyError` on a default `RangeIndex(0, N)`
- [ ] **D.** `df.iloc[0:3, ["name", "department"]]` selects columns by name at positions 0, 1, and 2

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `loc` is label-based; `iloc` is integer-position-based.
- **Option B (Correct):** `loc` slices are endpoint-inclusive (`0, 1, 2, 3`), while `iloc` slices follow Python half-open slicing (`0, 1, 2`).
- **Option C (Correct):** `iloc[-1]` supports negative positional indexing from the end, while `loc[-1]` looks for a label `-1` and raises `KeyError` if `-1` is not in the index.
- **Option D (Incorrect):** `iloc` only accepts integer position indexers; passing column name strings raises an `IndexError`.

</details>

---

### 11. Question

You want to filter rows in `df` where `department` is `"HR"` AND `city` is `"Mumbai"`.

Which expression is syntactically valid and avoids Python operator precedence errors?

- [ ] **A.** `df[df["department"] == "HR" and df["city"] == "Mumbai"]`
- [ ] **B.** `df[df["department"] == "HR" & df["city"] == "Mumbai"]`
- [ ] **C.** `df[(df["department"] == "HR") & (df["city"] == "Mumbai")]`
- [ ] **D.** `df[(df["department"] == "HR") && (df["city"] == "Mumbai")]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Python's `and` keyword cannot evaluate element-wise boolean Series and raises a `ValueError` about ambiguous truth value.
- **Option B (Incorrect):** Without parentheses, `&` binds tighter than `==`, causing `"HR" & df["city"]` to be evaluated first and raising a `TypeError`.
- **Option C (Correct):** Pandas requires bitwise `&` with each boolean comparison wrapped in its own parentheses.
- **Option D (Incorrect):** `&&` is not a valid Python operator and causes a `SyntaxError`.

</details>

---

### 12. Question

You want to select all employees whose `department` is NOT `"HR"` and NOT `"Finance"`.

Which Pandas expressions correctly perform this exclusion filter?

- [ ] **A.** `df[~df["department"].isin(["HR", "Finance"])]`
- [ ] **B.** `df[(df["department"] != "HR") & (df["department"] != "Finance")]`
- [ ] **C.** `df[!df["department"].isin(["HR", "Finance"])]`
- [ ] **D.** `df[(df["department"] != "HR") | (df["department"] != "Finance")]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `~` is the bitwise negation operator on boolean Series in Pandas, flipping `True` to `False` and vice versa on `.isin(...)`.
- **Option B (Correct):** Requiring both `!= "HR"` AND `!= "Finance"` keeps only rows outside both departments.
- **Option C (Incorrect):** `!` is not a valid logical negation operator in Python (`SyntaxError`).
- **Option D (Incorrect):** Using `|` (OR) with `!=` makes every row `True` (an `"HR"` row is `!= "Finance"`, and a `"Finance"` row is `!= "HR"`).

</details>

---

### 13. Question

What happens when you execute `df.isnull()` followed by `df.isnull().sum()` on a DataFrame?

Choose the correct statement describing the outputs of these two expressions.

- [ ] **A.** `df.isnull()` returns a Series of null counts per column, and `df.isnull().sum()` returns the single grand total of nulls
- [ ] **B.** `df.isnull()` returns a boolean DataFrame of the same shape (`True` where missing), and `df.isnull().sum()` returns a Series of missing-value counts per column
- [ ] **C.** `df.isnull()` drops all rows containing `NaN`, and `df.isnull().sum()` counts remaining rows
- [ ] **D.** `df.isnull()` only checks numeric columns and ignores `object` or `datetime64` columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** To get the grand total across the whole DataFrame, you must call `.sum().sum()` (twice).
- **Option B (Correct):** `df.isnull()` (or `df.isna()`) yields a boolean mask of identical shape where `True` marks missing cells; calling `.sum()` once sums `True` (1) down each column into a Series of per-column missing counts.
- **Option C (Incorrect):** `isnull()` is purely diagnostic and never drops rows.
- **Option D (Incorrect):** `isnull()` checks every column regardless of dtype, detecting `NaN`, `None`, and `NaT`.

</details>

---

### 14. Question

```python
df.sort_values("salary", ascending=False)
```

Which statements about `df.sort_values(...)` are true?

- [ ] **A.** By default, `sort_values()` sorts in ascending order (`ascending=True`)
- [ ] **B.** Calling `df.sort_values("salary", ascending=False)` without `inplace=True` or reassignment does not modify `df`
- [ ] **C.** Passing `["region", "sales"]` with `ascending=[True, False]` sorts `region` A→Z and `sales` high→low within each region
- [ ] **D.** `sort_values()` automatically resets row index labels to `0, 1, 2, ...`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ascending=True` is the default behavior of `sort_values()`.
- **Option B (Correct):** `sort_values()` returns a new sorted DataFrame unless `inplace=True` is passed or the result is assigned back (`df = df.sort_values(...)`).
- **Option C (Correct):** Multi-column sorting accepts a list of column names and a matching list of booleans for `ascending`.
- **Option D (Incorrect):** Row index labels stay attached to their original rows after sorting unless you chain `.reset_index(drop=True)`.

</details>

---

### 15. Question

Suppose you want to load a very large CSV file from an HTTP URL just to inspect its structure without downloading all rows.

Which `pd.read_csv()` usage is recommended in the Pre-Notes?

- [ ] **A.** `pd.read_csv(url, head=500)`
- [ ] **B.** `pd.read_csv(url, nrows=500)`
- [ ] **C.** `pd.read_csv(url, limit=500)`
- [ ] **D.** `pd.read_csv(url, shape=(500, None))`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `head` is a DataFrame method, not a `pd.read_csv()` parameter.
- **Option B (Correct):** `pd.read_csv()` supports HTTP URLs directly and accepts `nrows=500` to read only the first 500 data rows for a quick preview.
- **Option C (Incorrect):** `limit` is not a valid parameter of `pd.read_csv()`.
- **Option D (Incorrect):** `shape` is a read-only DataFrame attribute, not a `read_csv()` parameter.

</details>

---

### 16. Question

In `Pandas.ipynb`, the `df.head()` and `df.tail()` methods are inspected with and without arguments.

What happens when you call `df.head(10)` on a DataFrame that only has 7 rows?

- [ ] **A.** Pandas raises an `IndexError` because 10 exceeds the row count
- [ ] **B.** Pandas pads the output with 3 rows of `NaN` values
- [ ] **C.** Pandas simply returns all 7 available rows without error
- [ ] **D.** Pandas returns only the first 5 rows (falling back to the default)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `head(n)` safely caps at the DataFrame's total length and does not raise an error.
- **Option B (Incorrect):** Pandas never fabricates extra `NaN` rows for `head()`.
- **Option C (Correct):** As demonstrated in Cell 6 of `Pandas.ipynb` (`df.head(10)` on the 7-row DataFrame), Pandas returns all 7 rows cleanly.
- **Option D (Incorrect):** Passing `10` overrides the default of 5, returning up to 10 rows (all 7 in this case).

</details>

---

### 17. Question

You call `df.describe()` on a DataFrame that has both numeric (`age`, `salary`) and text (`name`, `city`) columns.

Which statements accurately describe `df.describe()` behavior?

- [ ] **A.** By default, `df.describe()` computes summary statistics only for numeric columns (and parsed datetime columns if present)
- [ ] **B.** `df.describe(include="all")` includes non-numeric columns, showing `unique`, `top`, and `freq` for them
- [ ] **C.** The `50%` row in `df.describe()` represents the mean of the column
- [ ] **D.** The `count` row in `df.describe()` counts only non-null values in each column

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Default `df.describe()` summarizes numeric columns (plus datetime columns when numeric columns are absent or alongside them as seen in `Pandas.ipynb`).
- **Option B (Correct):** Passing `include="all"` (as in `t.ipynb` Cell 5) outputs `unique`, `top` (most frequent value), and `freq` for string/object columns alongside numeric stats.
- **Option C (Incorrect):** The `50%` row is the median (50th percentile), not the mean (`mean` has its own row).
- **Option D (Correct):** `count` excludes `NaN` values, which is why `age` shows `17` and `salary` shows `16` in the 20-row `employee_data.csv` `describe()` output.

</details>

---

### 18. Question

Which of the following operations in Pandas returns a boolean Series rather than a filtered DataFrame?

Select the expression that evaluates to a boolean mask (`dtype: bool`).

- [ ] **A.** `df[df["age"] > 30]`
- [ ] **B.** `df["department"].isin(["HR", "Finance"])`
- [ ] **C.** `df.loc[df["city"] == "Mumbai", ["name", "salary"]]`
- [ ] **D.** `df.query("age > 30")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Passing the boolean Series inside `df[...]` applies the filter and returns a DataFrame.
- **Option B (Correct):** Calling `.isin(...)` directly on a Series produces a 1-D boolean Series (`True`/`False` per row) without filtering the DataFrame yet.
- **Option C (Incorrect):** `df.loc[mask, cols]` returns the filtered DataFrame subset.
- **Option D (Incorrect):** `df.query(...)` returns a filtered DataFrame.

</details>

---

### 19. Question

Consider the difference between `.reset_index()` and `.reset_index(drop=True)` after sorting or filtering a DataFrame.

What happens if you call `df.reset_index()` WITHOUT `drop=True`?

- [ ] **A.** The old index is discarded permanently and replaced with `0, 1, 2, ...`
- [ ] **B.** The old index is moved into a new column named `"index"` inside the DataFrame, and a fresh `0, 1, 2, ...` RangeIndex is created
- [ ] **C.** Pandas raises a `ValueError` unless `drop=True` is explicitly provided
- [ ] **D.** The DataFrame rows are automatically re-sorted back into their original CSV order

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Discarding the old index happens only when `drop=True` is passed.
- **Option B (Correct):** By default (`drop=False`), `reset_index()` preserves the previous index labels as a regular column called `index` while creating a sequential `RangeIndex`.
- **Option C (Incorrect):** `drop` defaults to `False`, so omitting it is completely valid.
- **Option D (Incorrect):** `reset_index()` only changes the index labels; it never reorders rows.

</details>

---

### 20. Question

In `Pre-Notes.md`, the five-step extended inspection ritual is shown after `pd.read_csv()`.

Which issues are specifically caught by `df.head()` and `df.describe()` in that ritual?

- [ ] **A.** `df.head()` helps catch encoding issues or a header row duplicated as data
- [ ] **B.** `df.describe()` helps catch outliers and impossible minimum or maximum values
- [ ] **C.** `df.head()` automatically fixes wrong delimiters like semicolons
- [ ] **D.** `df.describe()` reports exact non-null counts for every string column by default

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Visually inspecting the first few rows via `head()` reveals garbled characters (encoding errors), shifted columns, or repeated header lines.
- **Option B (Correct):** `describe()` shows `min`, `max`, `mean`, and quartiles, immediately exposing impossible numbers (like negative ages or extreme outliers).
- **Option C (Incorrect):** `head()` only displays rows; delimiter issues must be fixed by passing `sep=` to `pd.read_csv()`.
- **Option D (Incorrect):** By default, `describe()` skips string/object columns; `info()` or `include="all"` is needed for non-numeric columns.

</details>

---

### 21. Question

You have a DataFrame `df` with columns `["emp_id", "name", "department", "salary", "join_date", "city"]`.

Which statements are valid ways to select the `"salary"` column as a Series?

- [ ] **A.** `df["salary"]`
- [ ] **B.** `df.salary`
- [ ] **C.** `df[["salary"]]`
- [ ] **D.** `df.loc[:, "salary"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Standard single-bracket indexing with a column name returns a Series.
- **Option B (Correct):** Attribute dot-notation `df.salary` returns a Series (for column names without spaces or conflicts with DataFrame methods).
- **Option C (Incorrect):** Double brackets `df[["salary"]]` pass a list and therefore return a 1-column DataFrame, not a Series.
- **Option D (Correct):** Selecting all rows `:` and a scalar column label `"salary"` via `.loc[:, "salary"]` returns a Series.

</details>

---

### 22. Question

You are comparing `df["emp_id"].nunique()` and `df["city"].value_counts()` as demonstrated in `t.ipynb`.

What is the difference between `.nunique()` and `.value_counts()` on a Series?

- [ ] **A.** `.nunique()` returns a single integer count of distinct non-null values, while `.value_counts()` returns a Series mapping each distinct value to its frequency
- [ ] **B.** `.nunique()` includes `NaN` as a distinct category by default, while `.value_counts()` excludes `NaN` by default
- [ ] **C.** Both `.nunique()` and `.value_counts()` can only be run on `int64` or `float64` columns
- [ ] **D.** Passing `normalize=True` to `.value_counts()` converts raw counts into proportions summing to `1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** `df["city"].nunique()` returns `5` (an integer), whereas `df["city"].value_counts()` returns a Series of frequencies (`Hyderabad: 7, Chennai: 4, ...`).
- **Option B (Incorrect):** By default (`dropna=True`), BOTH `.nunique()` and `.value_counts()` exclude `NaN` values.
- **Option C (Incorrect):** Both work on string/categorical columns as well as numeric columns (in `t.ipynb`, both are called on `df["city"]`).
- **Option D (Correct):** `value_counts(normalize=True)` divides each frequency by the total non-null count so the proportions sum to `1.0` (and multiplying by `100` gives percentages).

</details>

---

### 23. Question

Which of the following statements about `df.query()` (covered in `Pre-Notes.md`) is correct?

Choose the valid `.query()` usage to select rows where `department` is `'Tech'` and `salary` exceeds `80000`.

- [ ] **A.** `df.query("department == 'Tech' and salary > 80000")`
- [ ] **B.** `df.query(department == "Tech" & salary > 80000)`
- [ ] **C.** `df.query("df['department'] == 'Tech' and df['salary'] > 80000")`
- [ ] **D.** `df.query(["department == 'Tech'", "salary > 80000"])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.query()` takes a single string expression referencing bare column names and allows Python-style `and`/`or` keywords.
- **Option B (Incorrect):** Omitting outer quotes causes Python to try evaluating `department == "Tech"` as undefined local variables (`NameError`).
- **Option C (Incorrect):** Inside `.query()`, column names are written directly (`department`), not `df['department']`.
- **Option D (Incorrect):** `.query()` expects a string expression, not a list of strings.

</details>

---

### 24. Question

In `Pre-Notes.md`, useful filter patterns are tabulated for text, non-nulls, lists, and ranges.

Which filter patterns match the stated goals?

- [ ] **A.** Non-null rows for `email`: `df[df["email"].notna()]`
- [ ] **B.** Text containing `"Kumar"` in `name`: `df[df["name"].str.contains("Kumar")]`
- [ ] **C.** Value in a list of cities: `df[df["city"].isin(["Mumbai", "Pune"])]`
- [ ] **D.** Single-column list as Series: `df[["city"]]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.notna()` returns `True` for all non-missing cells, keeping rows with valid emails.
- **Option B (Correct):** `.str.contains("Kumar")` checks substring membership across a text Series.
- **Option C (Correct):** `.isin([...])` tests whether each row's value belongs to the provided list.
- **Option D (Incorrect):** `df[["city"]]` returns a DataFrame, not a Series, and is not a row-filter pattern.

</details>

---

### 25. Question

Suppose a DataFrame `df` has a custom string index `["E1", "E2", "E3", "E4"]`.

Which statement is true regarding `df.loc` and `df.iloc` on this DataFrame?

- [ ] **A.** `df.loc[0:2]` returns the first 3 rows because `0` and `2` always map to positions
- [ ] **B.** `df.iloc[0:2]` returns the first 2 rows (`E1` and `E2`)
- [ ] **C.** `df.loc["E1":"E3"]` returns 3 rows (`E1`, `E2`, and `E3`)
- [ ] **D.** `df.iloc["E1"]` returns the first row because `"E1"` is at position 0

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** When the index consists of strings `["E1", "E2", "E3", "E4"]`, integer labels `0` and `2` do not exist in the index, so `df.loc[0:2]` fails with a `TypeError`/`KeyError`.
- **Option B (Correct):** `iloc` ignores index labels and uses 0-based integer positions, returning positions 0 and 1 (`E1` and `E2`).
- **Option C (Correct):** `loc` slices by label inclusively, returning `E1`, `E2`, and `E3`.
- **Option D (Incorrect):** `iloc` strictly requires integer positions; passing a string label raises a `TypeError`.

</details>

---
### 26. Question

In `Notes.md`, you want to overwrite a specific cell value in-place at index label `2` and column `'salary'`.

Which statement correctly updates that single cell to `999`?

- [ ] **A.** `df.loc[2, "salary"] = 999`
- [ ] **B.** `df.iloc[2, "salary"] = 999`
- [ ] **C.** `df["salary"][2] = 999`
- [ ] **D.** `df.loc["salary", 2] = 999`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As shown in `Pandas.ipynb` Cell 115 and `Notes.md`, `df.loc[row_label, column_name] = new_value` updates the target cell cleanly in place.
- **Option B (Incorrect):** `iloc` does not accept column name strings like `"salary"` and raises an error.
- **Option C (Incorrect):** Chained indexing `df["salary"][2] = 999` triggers chained-assignment warnings/Copy-on-Write issues and is discouraged in Pandas.
- **Option D (Incorrect):** `loc` expects `[row_label, column_label]`, not `[column_label, row_label]`.

</details>

---

### 27. Question

You pass `df[1:3]` directly on a DataFrame `df` (as seen in `Pandas.ipynb` Cell 114).

What does `df[1:3]` select?

- [ ] **A.** Columns at positions 1 and 2 across all rows
- [ ] **B.** Rows at integer positions 1 and 2 across all columns
- [ ] **C.** Rows with index labels 1, 2, and 3 (inclusive)
- [ ] **D.** It raises a `KeyError` because slices are only allowed inside `.loc` or `.iloc`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Plain bracket slicing `df[start:stop]` slices rows, never columns.
- **Option B (Correct):** As shown in `Pandas.ipynb` Cell 114 and `Notes.md`, `df[1:3]` slices rows positionally (positions `1` and `2`, excluding `3`).
- **Option C (Incorrect):** Plain `df[1:3]` uses positional half-open slicing (2 rows), unlike `df.loc[1:3]` which is label-inclusive (3 rows).
- **Option D (Incorrect):** Row slicing directly on `df[1:3]` is valid Pandas syntax, even though `.iloc[1:3]` is clearer.

</details>

---

### 28. Question

When loading a CSV file in Google Colab (as covered in `Notes.md` and `video_summary.md`), a file named `employees.csv` is uploaded via the sidebar into session storage.

Which statements about loading files in Colab and `pd.read_csv()` are true?

- [ ] **A.** Files uploaded to Colab session storage typically reside at `/content/employees.csv`
- [ ] **B.** The variable storing the loaded DataFrame must be named `df` or Pandas will fail
- [ ] **C.** `pd.read_csv()` can read both local file paths and HTTP/HTTPS URLs
- [ ] **D.** Calling `type(df)` after `pd.read_csv()` returns `pandas.core.frame.DataFrame`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Both `Notes.md` and `Pandas.ipynb` load from `/content/employees.csv` in Google Colab's session storage.
- **Option B (Incorrect):** `df` is only a naming convention; any valid Python identifier (`emp`, `data`, `df1`) works identically.
- **Option C (Correct):** `Pre-Notes.md` Section G shows `pd.read_csv(TITANIC_URL)` reading directly from a GitHub raw URL.
- **Option D (Correct):** Confirmed in `Pandas.ipynb` Cell 9 (`type(df)` -> `pandas.core.frame.DataFrame`).

</details>

---

### 29. Question

You extract a column into `ages = df2["Age"]` and inspect its attributes.

Which of the following are valid attributes or methods of a Pandas Series `ages`?

- [ ] **A.** `ages.shape` returning a 1-element tuple like `(4,)`
- [ ] **B.** `ages.mean()` returning the arithmetic average of non-null values
- [ ] **C.** `ages.describe()` returning count, mean, std, min, 25%, 50%, 75%, and max
- [ ] **D.** `ages.columns` returning `['Age']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Confirmed in `Pandas.ipynb` Cell 45: a 1-D Series has a 1-element shape tuple `(4,)`.
- **Option B (Correct):** Confirmed in `Pandas.ipynb` Cell 47: `ages.mean()` returns `26.25`.
- **Option C (Correct):** Confirmed in `Pandas.ipynb` Cell 48: `Series.describe()` outputs all 8 summary statistics.
- **Option D (Incorrect):** A 1-D Series does not have a `.columns` attribute (it has `.name` instead); accessing `.columns` on a Series raises an `AttributeError`.

</details>

---

### 30. Question

In `Pre-Notes.md`, what does `df["salary"] * 1.1` do under the hood?

Choose the best explanation of how Pandas evaluates `df["salary"] * 1.1`.

- [ ] **A.** It mutates `df["salary"]` in place without returning anything
- [ ] **B.** It uses vectorized NumPy operations underneath to multiply every element by `1.1`, returning a new Series
- [ ] **C.** It raises a `TypeError` because a Series cannot be multiplied by a float
- [ ] **D.** It multiplies only the first element and repeats it across the Series

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Arithmetic expressions like `df["salary"] * 1.1` return a new Series and leave the original DataFrame unchanged unless assigned.
- **Option B (Correct):** As explained in `Pre-Notes.md` Section F, Pandas performs vectorized math using the underlying NumPy array in one line.
- **Option C (Incorrect):** Element-wise scalar multiplication is a core vectorized feature of numeric Series.
- **Option D (Incorrect):** Every element in the Series is scaled individually by `1.1`.

</details>

---

### 31. Question

Which of the following `pd.read_csv()` parameters is used to specify which row of the file contains column names?

Select the correct parameter name.

- [ ] **A.** `columns=`
- [ ] **B.** `header=`
- [ ] **C.** `index_col=`
- [ ] **D.** `names_row=`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `columns=` is not a `pd.read_csv()` parameter.
- **Option B (Correct):** As shown in `Pre-Notes.md` Section B, `header=` (default `header=0`) specifies which 0-based row acts as the column header.
- **Option C (Incorrect):** `index_col=` sets which column becomes the row index, not which row is the column header.
- **Option D (Incorrect):** `names_row=` does not exist in `pd.read_csv()`.

</details>

---

### 32. Question

You run `df.loc[df["department"] == "Tech", ["name", "salary", "city"]].sort_values("salary", ascending=False).head(3)`.

Which concepts are combined in this single expression?

- [ ] **A.** Row filtering using a boolean mask inside `.loc`
- [ ] **B.** Column projection selecting 3 specific columns
- [ ] **C.** Method chaining where each call returns a DataFrame passed to the next step
- [ ] **D.** In-place mutation of the original `df`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `df["department"] == "Tech"` is the boolean row selector passed as the first argument to `.loc[...]`.
- **Option B (Correct):** `["name", "salary", "city"]` selects only those 3 columns.
- **Option C (Correct):** `Pre-Notes.md` Section H explicitly calls this pattern **method chaining** (`filter -> select -> sort -> head`).
- **Option D (Incorrect):** Neither `.loc[...]`, `.sort_values(...)`, nor `.head(3)` modifies the original `df` in place.

</details>

---

### 33. Question

What does the `df["department"].isin(["HR", "Finance"])` pattern replace?

Choose the exact logical equivalent of `df["department"].isin(["HR", "Finance"])`.

- [ ] **A.** `(df["department"] == "HR") & (df["department"] == "Finance")`
- [ ] **B.** `(df["department"] == "HR") | (df["department"] == "Finance")`
- [ ] **C.** `(df["department"] != "HR") & (df["department"] != "Finance")`
- [ ] **D.** `(df["department"] == "HR") ^ (df["department"] == "Finance")` when missing values exist

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A single cell cannot simultaneously equal both `"HR"` and `"Finance"`, so `&` returns all `False`.
- **Option B (Correct):** As stated in `Notes.md` and `Pandas.ipynb`, `.isin(["HR", "Finance"])` is a concise equivalent to chaining equality checks with `|` (OR).
- **Option C (Incorrect):** That is the equivalent of `~df["department"].isin(["HR", "Finance"])` (negation).
- **Option D (Incorrect):** While `^` (XOR) happens to match when values are mutually exclusive strings, `.isin()` semantically models logical `|` (membership OR).

</details>

---

### 34. Question

In `video_summary.md`, why does the instructor emphasize running `df.columns.tolist()` or `df.dtypes` right after `pd.read_csv()`?

Which statements accurately reflect the diagnostic purpose of `df.columns` and `df.dtypes`?

- [ ] **A.** `df.columns` reveals exact column names (catching hidden spaces, wrong delimiters, or unexpected capitalization)
- [ ] **B.** `df.dtypes` exposes numeric-looking columns that were silently read as `object` due to corrupt string entries
- [ ] **C.** `df.dtypes` reveals date columns that were loaded as plain text (`object`) instead of `datetime64`
- [ ] **D.** `df.columns.tolist()` converts all column values from `object` to `int64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Checking `df.columns` verifies that the header parsed into the expected individual column names.
- **Option B (Correct):** In `Pandas.ipynb`, `salary` showed up as `object` in `df.dtypes` because row 6 had `'not_a_number'`.
- **Option C (Correct):** `join_date` showed up as `object` until `parse_dates=["join_date"]` was passed, converting it to `datetime64[ns]`.
- **Option D (Incorrect):** `df.columns.tolist()` only converts the column Index object into a Python `list` of column names; it never alters column data types.

</details>

---

### 35. Question

When comparing `df.isna()` and `df.isnull()` in Pandas (used in `t.ipynb` and `Pandas.ipynb` respectively):

Which statement is true about `df.isna()` and `df.isnull()`?

- [ ] **A.** `df.isna()` detects `NaN` only in numeric columns, whereas `df.isnull()` detects `None` only in text columns
- [ ] **B.** `df.isna()` and `df.isnull()` are aliases in Pandas that perform the exact same missing-value check
- [ ] **C.** `df.isna().sum()` returns counts per row, whereas `df.isnull().sum()` returns counts per column
- [ ] **D.** `df.isnull()` returns `False` for `NaT` in datetime columns, whereas `df.isna()` returns `True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both detect `NaN`, `None`, and `NaT` identically across all dtypes.
- **Option B (Correct):** In Pandas, `isnull()` is an alias for `isna()`; both `df.isnull().sum()` (`Pandas.ipynb`) and `df.isna().sum()` (`t.ipynb`) produce identical per-column missing counts.
- **Option C (Incorrect):** Both default to `axis=0` (summing down rows to produce per-column counts).
- **Option D (Incorrect):** Both treat `NaT` (Not a Time) as missing (`True`).

</details>

---

### 36. Question

An analyst loads a comma-separated file `employees.csv` but accidentally specifies `sep="\t"`:

```python
df4 = pd.read_csv("/content/employees.csv", sep="\t")
```

What symptom appears immediately when inspecting `df4` (as seen in `Pandas.ipynb` Cell 53)?

- [ ] **A.** Pandas raises a `DelimiterError` and refuses to create `df4`
- [ ] **B.** All 6 comma-separated headers collapse into a single column named `'emp_id,name,department,salary,join_date,city'`, giving `df4.shape == (7, 1)`
- [ ] **C.** Every comma is replaced by `NaN`, producing 6 empty columns
- [ ] **D.** Pandas automatically falls back to `sep=","` and loads 6 columns normally

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `read_csv()` does not raise an error when no tab characters are found; it simply treats each entire line as one field.
- **Option B (Correct):** In `Pandas.ipynb` Cells 51–54, passing `sep='\t'` or `sep=';'` on a comma-separated file merges all fields into a single column with commas inside the header and cell strings.
- **Option C (Incorrect):** Commas remain literal characters inside the single column's strings.
- **Option D (Incorrect):** Pandas honors the explicit `sep` parameter and does not auto-switch back to comma.

</details>

---

### 37. Question

You load a dataset with `df = pd.read_csv("orders.csv")` and run `df.info()`. It reports that `order_date` has dtype `object` and `customer_id` has dtype `float64` (even though IDs are whole numbers like `101`, `102`).

What is the most likely cause of each dtype, and which `read_csv` parameters fix them at load time (as covered in `Pre-Notes.md` Practice Exercise 1)?

- [ ] **A.** `order_date` was read as plain text strings (fix with `parse_dates=["order_date"]`); `customer_id` likely contains at least one `NaN` causing integer-to-float upcasting (or needs string preservation via `dtype={"customer_id": str}` / `Int64`)
- [ ] **B.** Both columns had wrong `sep=","` values (fix with `sep=";"`)
- [ ] **C.** `order_date` contained integers (fix with `dtype={"order_date": int}`); `customer_id` had dates (fix with `parse_dates=["customer_id"]`)
- [ ] **D.** `usecols=["order_date", "customer_id"]` automatically converts dates to `datetime64` and floats to `int64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By default `read_csv()` reads date strings as `object` unless `parse_dates=` is provided, and standard NumPy-backed `int64` cannot hold `NaN`, so any missing ID promotes the column to `float64`; passing `dtype={"customer_id": str}` (or nullable `Int64`) avoids float formatting like `101.0`.
- **Option B (Incorrect):** Changing `sep` on a CSV would merge columns, not parse dates or fix IDs.
- **Option C (Incorrect):** Converting date strings to `int` fails, and `customer_id` is not a date.
- **Option D (Incorrect):** `usecols` only selects which columns to load; it performs no type conversion.

</details>

---

### 38. Question

In `Pandas.ipynb`, the 7-row `employees.csv` has a `salary` column containing `[52000, 85000, NaN, 48000, 73000, 85000, 'not_a_number']`.

What happens when you load the full 7 rows versus `nrows=3`, and inspect `salary` dtype?

- [ ] **A.** With all 7 rows, `salary` has dtype `object` because `'not_a_number'` prevents numeric parsing; with `nrows=3`, `salary` has dtype `float64` because only `52000`, `85000`, and `NaN` are seen
- [ ] **B.** In both cases, `salary` has dtype `int64` because `52000` is an integer
- [ ] **C.** With `nrows=3`, `salary` has dtype `int64` because Pandas ignores `NaN`
- [ ] **D.** With all 7 rows, Pandas automatically drops row 6 so `salary` stays `float64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Verified directly in `Pandas.ipynb`: Cell 15 shows `salary: object` for all 7 rows (due to `'not_a_number'` in row 6), whereas Cell 67 (`nrows=3`) shows `salary: float64` because the first 3 rows contain only `52000`, `85000`, and `NaN`!
- **Option B (Incorrect):** Neither case is `int64`: row 6 forces `object`, and `NaN` in row 2 forces `float64` for `nrows=3`.
- **Option C (Incorrect):** `NaN` cannot be stored in standard `int64`, so Pandas uses `float64`.
- **Option D (Incorrect):** `read_csv()` never silently drops rows with non-numeric strings; it falls back to `object`.

</details>

---

### 39. Question

A teammate writes `df.loc[0:5]` expecting exactly 5 rows, but gets 6 rows (indices 0, 1, 2, 3, 4, 5).

Which statements explain this behavior and how to get exactly the first 5 positional rows?

- [ ] **A.** `df.loc[0:5]` is label-based and inclusive of both endpoints `0` and `5`, returning 6 rows when index labels `0..5` exist
- [ ] **B.** `df.iloc[0:5]` uses 0-based positional slicing (exclusive of `5`), returning exactly 5 rows (positions `0, 1, 2, 3, 4`)
- [ ] **C.** `df.head(5)` or `df.head()` also returns the first 5 rows cleanly
- [ ] **D.** `df.loc[0:4]` always returns the first 5 rows regardless of whether the index has gaps or string labels

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `loc` slices are endpoint-inclusive, so `0` through `5` gives 6 labels.
- **Option B (Correct):** `iloc[0:5]` stops before position `5`, returning exactly 5 rows.
- **Option C (Correct):** `df.head(5)` (and default `df.head()`) returns the first 5 rows.
- **Option D (Incorrect):** If the index has gaps (e.g., after filtering out row `2`) or string labels, `df.loc[0:4]` will return fewer than 5 rows or fail.

</details>

---

### 40. Question

You run `df.sort_values("sales", ascending=False)` and then immediately print `df.head(1)` on the next line, expecting the highest-sales row at the top—but the original order appears instead!

Why did `df.head(1)` still show the unsorted order, and how do you fix it?

- [ ] **A.** `sort_values()` returns a new DataFrame by default and does not mutate `df`; assign `df = df.sort_values("sales", ascending=False)` or pass `inplace=True`
- [ ] **B.** `ascending=False` actually sorts from lowest to highest
- [ ] **C.** `head(1)` resets the sorting before displaying rows
- [ ] **D.** You must call `df.reset_index()` before `sort_values()` for sorting to take effect

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `Pre-Notes.md` and `video_summary.md` highlight that `sort_values()` does not modify `df` in place unless `inplace=True` is passed or the result is reassigned.
- **Option B (Incorrect):** `ascending=False` sorts descending (highest values first).
- **Option C (Incorrect):** `head(1)` just takes the first row of whatever DataFrame it is called on.
- **Option D (Incorrect):** `reset_index()` is for tidying index labels after sorting, not a prerequisite for sorting.

</details>

---

### 41. Question

A student writes the following filter in Pandas and encounters a `TypeError` (or wrong results):

```python
df[df["age"] > 18 & df["city"] == "Pune"]
```

What is the exact bug, and how should it be corrected?

- [ ] **A.** `&` has higher operator precedence than `>` and `==`, so Python tries to evaluate `18 & df["city"]`; wrap each condition in parentheses: `df[(df["age"] > 18) & (df["city"] == "Pune")]`
- [ ] **B.** `&` cannot be used with string columns; replace `&` with `and`
- [ ] **C.** `"Pune"` must be passed inside a list `["Pune"]` when using `&`
- [ ] **D.** The outer `df[...]` brackets should be replaced with `df(...)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As highlighted in `Pre-Notes.md` Practice Exercise 4 and `Notes.md`, bitwise `&` binds tighter than comparison operators (`>`, `==`), so each sub-condition must be wrapped in parentheses.
- **Option B (Incorrect):** Using `and` on Pandas Series raises `ValueError: The truth value of a Series is ambiguous`.
- **Option C (Incorrect):** `== "Pune"` works directly on scalar strings; lists are only for `.isin(["Pune"])`.
- **Option D (Incorrect):** DataFrames are indexed with square brackets `df[...]`, not parentheses `df(...)`.

</details>

---

### 42. Question

Suppose you filter a 20-row DataFrame `df` down to 4 rows: `tech_hyd = df[(df["department"] == "IT") & (df["city"] == "Hyderabad")]`, whose retained index labels are `[0, 2, 5, 9]`.

What happens if you subsequently run `tech_hyd.loc[1]` versus `tech_hyd.iloc[1]`?

- [ ] **A.** `tech_hyd.loc[1]` raises a `KeyError` because label `1` was filtered out, while `tech_hyd.iloc[1]` returns the second row (labeled `2`)
- [ ] **B.** Both return the second row (labeled `2`) because Pandas auto-resets indices after filtering
- [ ] **C.** `tech_hyd.loc[1]` returns row `2`, while `tech_hyd.iloc[1]` raises an `IndexError`
- [ ] **D.** Both raise `KeyError` until `reset_index(drop=True)` is called

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Filtering preserves original row labels `[0, 2, 5, 9]`. Because label `1` is absent, `.loc[1]` raises `KeyError: 1`, whereas positional `.iloc[1]` accesses the 2nd row (index label `2`).
- **Option B (Incorrect):** Pandas does NOT automatically reset indices after filtering.
- **Option C (Incorrect):** `.loc` never translates label `1` into positional index 1.
- **Option D (Incorrect):** `.iloc[1]` works cleanly because there are 4 rows (positions 0, 1, 2, 3).

</details>

---

### 43. Question

You are working with a DataFrame `df` where `df["city"]` contains one `NaN` value (e.g., row 7 in `employee_data.csv`).

Which statements describe how `df["city"].str.contains("Hyd")` or `df[df["city"] == "Hyderabad"]` handles that `NaN` row?

- [ ] **A.** `df[df["city"] == "Hyderabad"]` evaluates `NaN == "Hyderabad"` as `False`, so the `NaN` row is excluded without error
- [ ] **B.** `df[df["city"] != "Hyderabad"]` evaluates `NaN != "Hyderabad"` as `True`, so the `NaN` row IS included unless you also check `.notna()`
- [ ] **C.** `df["city"].str.contains("Hyd")` produces `NaN` (not `False`) at the missing row, which raises a `ValueError` inside `df[...]` unless `na=False` is passed
- [ ] **D.** `df[df["city"] == "Hyderabad"]` raises a `TypeError` whenever `city` has any `NaN`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Equality `==` against `NaN` returns `False`, safely excluding missing values.
- **Option B (Correct):** Inequality `!=` against `NaN` returns `True` in Pandas/NumPy! Analysts must add `& df["city"].notna()` if they want to exclude missing cities too.
- **Option C (Correct):** `.str.contains("Hyd")` propagates `NaN` for missing cells, and boolean indexing `df[mask]` rejects non-boolean `NaN` values unless `na=False` is specified.
- **Option D (Incorrect):** Standard `==` comparison handles `NaN` gracefully without raising `TypeError`.

</details>

---

### 44. Question

In `Pre-Notes.md` Section H, you run:

```python
top_emps = (
    df.loc[df["department"] == "Tech", ["name", "salary", "city"]]
      .sort_values("salary", ascending=False)
      .head(3)
)
```

Why might a teammate still want to chain `.reset_index(drop=True)` at the end of `top_emps` before exporting to CSV?

- [ ] **A.** Without `reset_index(drop=True)`, the original scattered row index labels (like `1, 5, 2`) stay attached to the top 3 rows
- [ ] **B.** Without `reset_index(drop=True)`, `.head(3)` returns 4 rows instead of 3
- [ ] **C.** `reset_index(drop=True)` gives clean sequential row numbers `0, 1, 2` without adding an extra `"index"` column
- [ ] **D.** `reset_index(drop=True)` automatically fills `NaN` values in `"salary"` with `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Sorting and filtering preserve original DataFrame row indices, which appear jumbled when printed or exported.
- **Option B (Incorrect):** `.head(3)` always returns at most 3 rows regardless of index labels.
- **Option C (Correct):** `drop=True` discards the old scattered index instead of inserting it as a column, leaving clean `0, 1, 2` numbering.
- **Option D (Incorrect):** `reset_index` never modifies cell values or fills `NaN`.

</details>

---

### 45. Question

Suppose a DataFrame `df` has a column named `"Joining Date"` (containing a space), unlike `"join_date"`.

How does the space in `"Joining Date"` affect column selection syntax?

- [ ] **A.** `df["Joining Date"]` works normally and returns a Series
- [ ] **B.** `df.Joining Date` fails with a `SyntaxError` because Python identifiers cannot contain spaces
- [ ] **C.** `df[["Joining Date", "Salary"]]` works normally and returns a DataFrame
- [ ] **D.** `pd.read_csv()` automatically replaces spaces in column names with underscores

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Bracket notation accepts any string column name, including spaces.
- **Option B (Correct):** Dot notation `df.Joining Date` is invalid Python syntax (`SyntaxError`), which is why `df["col"]` is safer in production code.
- **Option C (Correct):** Double-bracket list notation works identically with column names containing spaces.
- **Option D (Incorrect):** `pd.read_csv()` preserves column names verbatim from the CSV header row.

</details>

---

### 46. Question

In `Pandas.ipynb`, Cell 61 loads `employees.csv` with `parse_dates=["join_date"]`. Row 3 (`Diana`) had an empty field `,,` in the `join_date` column.

What value appears in Diana's `join_date` cell after `parse_dates=["join_date"]`, and what is the column's dtype?

- [ ] **A.** The cell displays `NaT` (Not a Time) and the column dtype becomes `datetime64[ns]`
- [ ] **B.** The cell displays `NaN` and the column dtype stays `object`
- [ ] **C.** Pandas raises a `ParserError` on the empty date string
- [ ] **D.** The cell defaults to `1970-01-01` and the column dtype becomes `int64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Verified directly in `Pandas.ipynb` Cells 62–63: row 3 shows `NaT` in `join_date`, and `df3.dtypes` reports `join_date datetime64[ns]`.
- **Option B (Incorrect):** Datetime columns represent missing timestamps as `NaT`, not `NaN` under `object`.
- **Option C (Incorrect):** Empty fields are cleanly converted to `NaT` by `parse_dates`.
- **Option D (Incorrect):** Pandas represents missing dates as `NaT`, never substituting epoch `1970-01-01`.

</details>

---

### 47. Question

You run `df.describe()` on a DataFrame after passing `parse_dates=["join_date"]` and `nrows=3` (as in `Pandas.ipynb` Cell 66).

What happens to the parsed datetime column `join_date` inside `df.describe()`?

- [ ] **A.** It is completely omitted because `describe()` only handles integers and floats
- [ ] **B.** It appears alongside numeric columns with `count`, `mean`, `min`, `25%`, `50%`, `75%`, and `max` timestamps (and `NaN` for `std`)
- [ ] **C.** It causes `describe()` to crash with a `TypeError`
- [ ] **D.** It shows `unique`, `top`, and `freq` just like an `object` column

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Notes.md` explicitly notes that `.describe()` works on numeric and parsed datetime columns.
- **Option B (Correct):** Confirmed in `Pandas.ipynb` Cell 66: `join_date` displays `count=3`, `mean=2021-07-12 08:00:00`, `min`, `25%`, `50%`, `75%`, `max`, and `std=NaN`.
- **Option C (Incorrect):** `describe()` handles `datetime64[ns]` columns natively.
- **Option D (Incorrect):** `unique`/`top`/`freq` are shown for `object`/`str` columns under `include="all"`, not `datetime64` in default `describe()`.

</details>

---

### 48. Question

In `Pre-Notes.md`, you want to filter a DataFrame `orders` for orders placed in Q1 2024 (from `"2024-01-01"` through `"2024-03-31"` inclusive).

Which filter expression correctly selects Q1 2024 rows?

- [ ] **A.** `orders[(orders["date"] >= "2024-01-01") & (orders["date"] <= "2024-03-31")]`
- [ ] **B.** `orders[orders["date"].isin(["2024-01-01", "2024-03-31"])]`
- [ ] **C.** `orders[(orders["date"] >= "2024-01-01") | (orders["date"] <= "2024-03-31")]`
- [ ] **D.** `orders["2024-01-01" <= orders["date"] <= "2024-03-31"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Confirmed in `Pre-Notes.md` Section D: combining `>=` and `<=` with `&` and parentheses selects the full inclusive range (or `.between("2024-01-01", "2024-03-31")`).
- **Option B (Incorrect):** `.isin([...])` matches only those exact two boundary dates, missing all dates in between.
- **Option C (Incorrect):** Using `|` (OR) matches virtually every date ever (either after Jan 1 or before Mar 31).
- **Option D (Incorrect):** Chained Python comparisons (`a <= Series <= b`) raise a `ValueError` about ambiguous truth value in Pandas.

</details>

---

### 49. Question

You have an `employees.csv` file on disk where `emp_id` values are `101, 102, 103...`, and you load it with `dtype={"emp_id": str}`.

Why is forcing ID columns like `emp_id` or `customer_id` to `str` considered good practice during `pd.read_csv()`?

- [ ] **A.** IDs are identifiers, not numbers for arithmetic—keeping them as strings prevents accidental inclusion in `.describe()` numeric averages and preserves leading zeros if any exist
- [ ] **B.** String columns take less RAM than `int64` in every case
- [ ] **C.** `dtype={"emp_id": str}` automatically sorts the DataFrame by `emp_id`
- [ ] **D.** `dtype={"emp_id": str}` converts `emp_id` into the DataFrame's row index

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in `Notes.md`, IDs are categorical identifiers rather than arithmetic quantities; loading them as `str` avoids meaningless mean/std stats and protects leading zeros (e.g., `"00101"`).
- **Option B (Incorrect):** Python string/`object` storage generally uses more memory than fixed 64-bit integers.
- **Option C (Incorrect):** `dtype=` does not sort rows.
- **Option D (Incorrect):** Setting the row index requires `index_col="emp_id"`, not `dtype=`.

</details>

---

### 50. Question

You inspect `employee_data.csv` (20 rows) using `df["name"].nunique()` and find `18`, even though `df["employee_id"].nunique()` is `20` and `len(df) == 20`.

What does this discrepancy immediately tell an analyst during EDA?

- [ ] **A.** Two rows have missing (`NaN`) names
- [ ] **B.** Every employee ID is unique (20 distinct IDs), but two employee names appear more than once (duplicate names or duplicate records)
- [ ] **C.** `df["name"]` is an `int64` column
- [ ] **D.** `nunique()` failed to count rows after row 18

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In `t.ipynb` Cell 10, `df.isna().sum()` shows `name` has `0` missing values (20 non-null).
- **Option B (Correct):** Comparing `20` non-null entries against `18` unique names reveals repeated names (indeed, in `employee_data.csv`, `Arjun` and `Swathi` each appear twice, as confirmed by `top: Arjun, freq: 2` in `describe(include="all")`).
- **Option C (Incorrect):** `name` is a string column (`object`/`str`).
- **Option D (Incorrect):** `nunique()` scans the entire Series of 20 rows.

</details>

---
### 51. Question

You load `employees.csv` in `Pandas.ipynb` and want to sort by `department` alphabetically (`A`→`Z`) and within each department by `salary` descending (highest first).

Which `.sort_values()` call expresses this tiebreaker sort, and what must be true about `salary` for numeric sorting to work properly?

- [ ] **A.** `df.sort_values(["department", "salary"], ascending=[True, False])`, provided `salary` is numeric (`float64`/`int64`) rather than `object` strings
- [ ] **B.** `df.sort_values(["department", "salary"], ascending=False)` sorts `department` ascending and `salary` descending
- [ ] **C.** If `salary` is `object` (strings like `"85000"` and `"not_a_number"`), Pandas sorts it lexicographically (alphabetically) rather than numerically
- [ ] **D.** `sort_values()` automatically converts `'not_a_number'` into `0` before sorting

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Multi-column sorting takes a list of columns and a matching list of booleans (`[True, False]`), and numeric ordering requires numeric dtype.
- **Option B (Incorrect):** Passing a single scalar `ascending=False` applies descending order to BOTH columns (`department` Z→A and `salary` high→low).
- **Option C (Correct):** When a column has `object`/string dtype, `"not_a_number"` or `"9000"` vs `"100000"` is compared as text rather than numeric value (`"9000" > "100000"`).
- **Option D (Incorrect):** `sort_values()` never coerces invalid strings into `0`.

</details>

---

### 52. Question

You are reviewing `employee_data.csv` (20 rows) in `t.ipynb`. When you run `df["city"].value_counts()` vs `df["city"].value_counts(dropna=False)`:

How do the outputs differ?

- [ ] **A.** `value_counts()` skips the 1 missing city (`NaN`), returning counts summing to `19`
- [ ] **B.** `value_counts(dropna=False)` includes `NaN` with count `1`, returning counts summing to `20`
- [ ] **C.** `value_counts()` returns `20` by counting `NaN` under `"Other"`
- [ ] **D.** `value_counts(normalize=True)` divides by `19` (non-null count) by default, giving Hyderabad `7 / 19 ≈ 36.84%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** In `t.ipynb` Cell 6, `df["city"].value_counts()` outputs `7 + 4 + 3 + 3 + 2 = 19` rows (omitting the 1 `NaN` city).
- **Option B (Correct):** Setting `dropna=False` includes the `NaN` bucket (`1`), bringing the total to `20`.
- **Option C (Incorrect):** Pandas never creates an `"Other"` label automatically.
- **Option D (Correct):** Confirmed in `t.ipynb` Cell 7: `Hyderabad` shows `36.842105%`, which is `(7 / 19) * 100`.

</details>

---

### 53. Question

You need to inspect a 50,000-row e-commerce CSV (`orders.csv`) with columns `order_id, product, category, price, quantity, city, order_date, status`.

Which combination of `pd.read_csv()` options is best suited for an initial quick exploration (as discussed in `Pre-Notes.md` Practice Exercise 5)?

- [ ] **A.** `pd.read_csv("orders.csv", dtype={"order_id": str}, parse_dates=["order_date"], nrows=500)`
- [ ] **B.** `pd.read_csv("orders.csv", sep="\t", usecols=["order_id"])` when the file is comma-separated and you need all columns
- [ ] **C.** Running `df.shape`, `df.head()`, `df.info()`, `df.describe()`, and `df.isnull().sum()` right after loading
- [ ] **D.** Calling `df.sort_values("price")` before `pd.read_csv()` finishes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Preserving `order_id` as `str`, parsing `order_date` with `parse_dates=`, and optionally previewing with `nrows=500` prevents common load mistakes.
- **Option B (Incorrect):** Passing `sep="\t"` on a CSV breaks column parsing, and `usecols=["order_id"]` discards all other columns needed for exploration.
- **Option C (Correct):** The five-step inspection ritual catches row/col counts, malformed headers, wrong dtypes, outliers, and null gaps.
- **Option D (Incorrect):** You cannot call DataFrame methods before `pd.read_csv()` returns the DataFrame.

</details>

---

### 54. Question

In `Pandas.ipynb`, Cell 7 shows row 5 (`emp_id=106, name='bob'`) and row 1 (`emp_id=102, name='Bob'`). Suppose you run `df[df["name"] == "Bob"]`.

Why does `df[df["name"] == "Bob"]` NOT return row 5 (`'bob'`)?

- [ ] **A.** String equality `==` in Pandas is case-sensitive, so `"Bob"` does not match `"bob"`
- [ ] **B.** Row 5 is beyond `head(5)`, so Pandas filters ignore rows after index 4
- [ ] **C.** `df["name"]` is compared by integer length instead of characters
- [ ] **D.** `==` only matches the first occurrence in a Series

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Exact string comparisons (`==`, `.isin()`) are strictly case-sensitive (`"Bob" != "bob"`).
- **Option B (Incorrect):** Filtering evaluates every row in the DataFrame, not just the first 5 rows.
- **Option C (Incorrect):** String equality compares exact characters and casing, not string length.
- **Option D (Incorrect):** `==` compares every element in the Series and returns all matching rows.

</details>

---

### 55. Question

Suppose you want to select all rows in `sales.csv` where `category` is `'Electronics'` AND `quantity` is between `2` and `5` inclusive.

Which expression correctly performs this filter?

- [ ] **A.** `sales[(sales["category"] == "Electronics") & (sales["quantity"].between(2, 5))]`
- [ ] **B.** `sales[sales["category"] == "Electronics" & sales["quantity"].between(2, 5)]`
- [ ] **C.** `sales[(sales["category"] == "Electronics") | (sales["quantity"].between(2, 5))]`
- [ ] **D.** `sales[sales["category"].isin(["Electronics"]) & sales["quantity"] == [2, 5]]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both conditions are wrapped in parentheses and joined with `&`; `.between(2, 5)` is inclusive of both `2` and `5` by default.
- **Option B (Incorrect):** Missing parentheses around the conditions causes operator precedence failure on `&`.
- **Option C (Incorrect):** Using `|` (OR) would include non-Electronics items with quantity 2–5 and Electronics items with quantity 1.
- **Option D (Incorrect):** Comparing a Series directly to a list `[2, 5]` with `==` raises a `ValueError` and omits parentheses.

</details>

---

### 56. Question

You run `df.loc[0:2, ["name", "salary"]]` on the 7-row `df` in `Pandas.ipynb`, and then run `df.iloc[0:2, [1, 3]]`.

How do the two resulting DataFrames compare?

- [ ] **A.** `df.loc[0:2, ["name", "salary"]]` has shape `(3, 2)` (rows 0, 1, 2), whereas `df.iloc[0:2, [1, 3]]` has shape `(2, 2)` (rows 0, 1)
- [ ] **B.** Both return identical `(3, 2)` DataFrames
- [ ] **C.** `df.iloc[0:2, [1, 3]]` raises an `IndexError` because `iloc` cannot accept a list of column integers
- [ ] **D.** `df.loc[0:2, ["name", "salary"]]` returns a Series instead of a DataFrame

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `loc[0:2, ...]` includes row labels `0, 1, 2` (3 rows), whereas `iloc[0:2, ...]` excludes position `2`, returning only positions `0, 1` (2 rows); both select columns `"name"` (pos 1) and `"salary"` (pos 3).
- **Option B (Incorrect):** The inclusive vs. exclusive slice endpoint creates a 1-row difference.
- **Option C (Incorrect):** `iloc` accepts lists of integer column positions like `[1, 3]`; it only rejects column name strings.
- **Option D (Incorrect):** Passing a slice of rows and a list of 2 columns returns a 2-D DataFrame.

</details>

---

### 57. Question

What happens if you pass a single-element list of row labels `df.loc[[0]]` versus a scalar label `df.loc[0]`?

Choose the correct comparison of return types.

- [ ] **A.** `df.loc[0]` returns a 1-D Series, whereas `df.loc[[0]]` returns a 2-D DataFrame with 1 row
- [ ] **B.** Both return a 1-D Series
- [ ] **C.** Both return a 2-D DataFrame
- [ ] **D.** `df.loc[[0]]` raises a `KeyError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just like `df["col"]` vs `df[["col"]]`, passing a scalar label `[0]` reduces dimensions to a Series, while passing a list `[[0]]` preserves the 2-D DataFrame structure.
- **Option B (Incorrect):** `[[0]]` keeps the result as a DataFrame.
- **Option C (Incorrect):** Scalar `df.loc[0]` returns a Series (verified in `Pandas.ipynb` Cell 95).
- **Option D (Incorrect):** Passing a list of valid labels `[[0]]` is standard Pandas indexing.

</details>

---

### 58. Question

An analyst tries to load a file using `pd.read_csv(url)` in Google Colab without internet access or with a broken URL.

According to `Pre-Notes.md` Section G, what is the recommended fallback?

- [ ] **A.** Download the CSV file locally once and pass the local file path to `pd.read_csv()`
- [ ] **B.** Replace `pd.read_csv(url)` with `pd.DataFrame(url)`
- [ ] **C.** Pass `offline=True` inside `pd.read_csv(url, offline=True)`
- [ ] **D.** Use `df.info()` to fetch the URL automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Pre-Notes.md` Section G explicitly notes: "Requires internet in Colab. If offline, download once and use local path."
- **Option B (Incorrect):** `pd.DataFrame(url)` raises a `ValueError` because a raw URL string is not tabular data.
- **Option C (Incorrect):** `offline=` is not a parameter of `pd.read_csv()`.
- **Option D (Incorrect):** `df.info()` only inspects an already-loaded DataFrame.

</details>

---

### 59. Question

You load `departments.csv` (`department_id, department_name, manager, budget`) and inspect its `dtypes` and `describe()`.

Which statements hold true for `departments.csv` (4 rows)?

- [ ] **A.** `df.describe()` summarizes only the `budget` column because it is the sole numeric column
- [ ] **B.** `df.isnull().sum().sum()` equals `0` because all 16 cells are non-null
- [ ] **C.** `df.tail()` returns all 4 rows in original order
- [ ] **D.** `df["budget"].mean()` equals `df["budget"].median()` (`350000.0`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `department_id`, `department_name`, and `manager` are string columns, so default `describe()` summarizes only `budget`.
- **Option B (Correct):** All 4 departments (`D01`–`D04`) have complete values across all 4 columns (`0` nulls).
- **Option C (Correct):** `tail()` defaults to 5 rows, so on a 4-row table it displays all 4 rows in original order.
- **Option D (Correct):** The budgets `[500000, 200000, 300000, 400000]` are symmetrically spaced, giving mean = `(200k+300k+400k+500k)/4 = 350000.0` and median = `(300k+400k)/2 = 350000.0`.

</details>

---

### 60. Question

You load `employees.csv` (10 rows, 8 columns) and run `df["salary"].isna().sum()` and `df["salary"].count()`.

Why does `df["salary"].count()` return `9` while `len(df)` returns `10`?

- [ ] **A.** Row `106` (`Anjali`) has an empty `salary` (`NaN`), and Series `.count()` counts only non-null entries whereas `len(df)` counts all rows
- [ ] **B.** `.count()` skips the header row while `len(df)` includes the header row
- [ ] **C.** `.count()` excludes duplicate salary values
- [ ] **D.** `len(df)` counts columns instead of rows when a column has `NaN`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `employees.csv`, employee `106` (`Anjali`) has a blank salary (`NaN`). `.count()` counts only non-NA cells (`9`), while `len(df)` counts total rows (`10`).
- **Option B (Incorrect):** Neither `len(df)` nor `.count()` counts the header row as a data row.
- **Option C (Incorrect):** Counting unique values requires `.nunique()`, not `.count()`.
- **Option D (Incorrect):** `len(df)` always returns the total number of rows (`df.shape[0]`).

</details>

---

### 61. Question

A teammate writes `df.loc[df["salary"] > 60000, "name"]` vs `df.loc[df["salary"] > 60000, ["name"]]`.

What is the structural difference between the two return values?

- [ ] **A.** The first returns a 1-D `Series` of matching names; the second returns a 2-D `DataFrame` with one column `'name'`
- [ ] **B.** Both return a 2-D `DataFrame`
- [ ] **C.** The first raises a `KeyError` because `.loc` requires a list for columns
- [ ] **D.** The second drops rows with `NaN` in other columns while the first keeps them

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing a scalar column label `"name"` in `.loc[rows, col]` reduces the result to a Series; passing a list `["name"]` keeps it as a DataFrame.
- **Option B (Incorrect):** Scalar column selection produces a Series.
- **Option C (Incorrect):** `.loc` accepts both scalar labels and lists of labels.
- **Option D (Incorrect):** Both select the exact same rows matching `df["salary"] > 60000`.

</details>

---

### 62. Question

You run `df.loc[0:3]` on `employees.csv` (10 rows with default `RangeIndex(0, 10)`), then run `df.iloc[0:3]`.

Why should you avoid writing `df.loc[0:3]` when your true intent is "get the first 3 rows by position"?

- [ ] **A.** `df.loc[0:3]` returns 4 rows (`0, 1, 2, 3`) instead of 3 rows on a default index, and breaks or returns a different count if the index is non-numeric or has gaps
- [ ] **B.** `df.loc[0:3]` is slower because it sorts the DataFrame first
- [ ] **C.** `df.loc[0:3]` returns columns `0` through `3` instead of rows
- [ ] **D.** `df.loc[0:3]` modifies `df` in place by dropping rows `4..9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As warned in `Pre-Notes.md` Section C and `Notes.md`, `loc` is label-inclusive (so `0:3` includes label `3` -> 4 rows) and depends on label existence, whereas `iloc[0:3]` always gets the first 3 positional rows.
- **Option B (Incorrect):** Neither `loc` nor `iloc` sorts rows.
- **Option C (Incorrect):** The first indexer in `loc` always selects rows.
- **Option D (Incorrect):** Indexing never mutates `df` in place.

</details>

---

### 63. Question

Which of the following causes `df.dtypes` to show `float64` for a column that looks like integers in a CSV file (such as `age` or `performance_rating` in `employee_data.csv`)?

Select the accurate reason.

- [ ] **A.** Presence of one or more missing values (`NaN`) in that column forces NumPy-backed integers to upcast to `float64`
- [ ] **B.** `pd.read_csv()` always converts all integers greater than 10 to `float64`
- [ ] **C.** Passing `nrows=20` converts integers to floats
- [ ] **D.** Any column adjacent to a string column becomes `float64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `employee_data.csv`, `employee_id` and `experience` have 0 missing values so they are `int64`, whereas `age`, `salary`, and `performance_rating` contain `NaN`s so Pandas stores them as `float64` (verified in `t.ipynb` Cell 3).
- **Option B (Incorrect):** Complete integer columns remain `int64`.
- **Option C (Incorrect):** `nrows=` only limits rows read; it does not force floats unless a missing value occurs in those rows.
- **Option D (Incorrect):** Column dtypes are independent of adjacent columns.

</details>

---

### 64. Question

In `Pandas.ipynb`, Cell 115 executes `df.loc[2, 'salary'] = 999` on the 7-row `employees.csv` DataFrame.

After executing `df.loc[2, 'salary'] = 999`, what happens to `df.isnull().sum()['salary']`?

- [ ] **A.** It drops from `1` to `0` because row 2's `NaN` was overwritten with `999`
- [ ] **B.** It stays `1` because `df.loc` returns a copy
- [ ] **C.** It increases to `2` because `999` is treated as null
- [ ] **D.** It raises a `ValueError` because `salary` was `object`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Row 2 (`Charlie`) was the only `NaN` in `salary` (Cell 71 showed `salary: 1`). Overwriting `df.loc[2, 'salary'] = 999` replaces that `NaN` in place, leaving `0` nulls in `salary`.
- **Option B (Incorrect):** `df.loc[row, col] = val` mutates `df` in place (confirmed in Cell 116).
- **Option C (Incorrect):** `999` is a valid non-null value.
- **Option D (Incorrect):** An `object` column can hold integers alongside strings without raising `ValueError`.

</details>

---

### 65. Question

You want to filter `employee_data.csv` for employees who are EITHER in `'IT'` OR have `salary >= 75000`, AND whose `city` is `'Pune'`.

Which boolean expression correctly enforces the grouping (`(IT OR salary >= 75000) AND city == 'Pune'`)?

- [ ] **A.** `df[((df["department"] == "IT") | (df["salary"] >= 75000)) & (df["city"] == "Pune")]`
- [ ] **B.** `df[(df["department"] == "IT") | (df["salary"] >= 75000) & (df["city"] == "Pune")]`
- [ ] **C.** `df[(df["department"] == "IT") & (df["salary"] >= 75000) | (df["city"] == "Pune")]`
- [ ] **D.** `df[(df["department"].isin(["IT", 75000])) & (df["city"] == "Pune")]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Wrapping the `|` clause inside outer parentheses ensures `(IT OR salary >= 75000)` is evaluated first, then combined with `& (city == 'Pune')`.
- **Option B (Incorrect):** Without outer parentheses around the `|` pair, `&` binds tighter than `|`, turning it into `IT OR (salary >= 75000 AND Pune)`, which would include IT employees in Hyderabad!
- **Option C (Incorrect):** This swaps `&` and `|`, returning all Pune employees regardless of department/salary.
- **Option D (Incorrect):** `75000` is a salary threshold, not a department name.

</details>

---

### 66. Question

You run `df.query("department == 'HR' and salary > 50000")` on `employees.csv`.

Which statement is true about `.query()` when column names contain spaces (e.g., `"Joining Date"`) or string literals?

- [ ] **A.** Inside `.query()`, string values must be quoted (e.g., `'HR'`) while column names without spaces are written unquoted, and column names with spaces must be wrapped in backticks (`` `Joining Date` ``)
- [ ] **B.** Inside `.query()`, column names must be wrapped in `df['...']`
- [ ] **C.** `.query()` only works on integer columns and fails on text columns
- [ ] **D.** `.query()` modifies `df` in place by default

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.query()` parses a Python-like expression string where unquoted identifiers are column names, quoted strings are literal values, and spaced column names require backticks.
- **Option B (Incorrect):** Writing `df['...']` inside `.query()` is invalid query syntax.
- **Option C (Incorrect):** `Pre-Notes.md` Section H explicitly uses `.query("department == 'Tech' and salary > 80000")` on string and numeric columns together.
- **Option D (Incorrect):** `.query()` returns a new filtered DataFrame by default.

</details>

---

### 67. Question

You inspect `customers.csv` (`customer_id, customer_name, city, age, registration_date`) and want to load only `customer_name`, `city`, and `age`, with `registration_date` ignored.

Which `pd.read_csv()` call accomplishes this directly at load time?

- [ ] **A.** `pd.read_csv("customers.csv", usecols=["customer_name", "city", "age"])`
- [ ] **B.** `pd.read_csv("customers.csv", nrows=3)`
- [ ] **C.** `pd.read_csv("customers.csv", dtype=["customer_name", "city", "age"])`
- [ ] **D.** `pd.read_csv("customers.csv", sep=["customer_name", "city", "age"])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `usecols` takes the list of desired column names and skips reading all other columns from the CSV.
- **Option B (Incorrect):** `nrows=3` loads only the first 3 rows across all 5 columns.
- **Option C (Incorrect):** `dtype` expects a dict mapping column names to types, not a list of columns to keep.
- **Option D (Incorrect):** `sep` specifies the delimiter string, not column selection.

</details>

---

### 68. Question

When analyzing `employee_data.csv`, you notice `df.describe()` shows `count = 17.0` for `age`, `16.0` for `salary`, and `20.0` for `experience`.

Which conclusions follow directly from this `df.describe()` output?

- [ ] **A.** `age` has `3` missing values, `salary` has `4` missing values, and `experience` has `0` missing values (out of 20 rows)
- [ ] **B.** `df` only has 16 rows total
- [ ] **C.** `experience` is guaranteed to have no `NaN` values, whereas `salary` has 4 `NaN` values
- [ ] **D.** Mean salary (`59125.0`) is computed by dividing the sum of salaries by `20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** `20 - 17 = 3` missing ages, `20 - 16 = 4` missing salaries, and `20 - 20 = 0` missing experience values (matching `df.isna().sum()` in `t.ipynb` Cell 10!).
- **Option B (Incorrect):** `experience` (and `employee_id`) shows `count = 20.0`, confirming 20 rows total.
- **Option C (Correct):** `count = 20` out of 20 rows means zero nulls in `experience`; `count = 16` means 4 nulls in `salary`.
- **Option D (Incorrect):** Pandas computes `mean` over the `16` non-null salary values (`946000 / 16 = 59125.0`), ignoring `NaN`.

</details>

---

### 69. Question

Suppose you load a semicolon-delimited file `data.csv` (`id;name;score`) without specifying `sep`.

What happens when you try to access `df["name"]` afterward?

- [ ] **A.** Pandas raises a `KeyError: 'name'` because the entire header collapsed into a single column named `'id;name;score'`
- [ ] **B.** Pandas automatically detects `;` and returns the `name` column
- [ ] **C.** `df["name"]` returns a Series of `NaN`s
- [ ] **D.** `pd.read_csv()` raises a `SyntaxError` on semicolons

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `pd.read_csv()` defaults to `sep=','`, semicolons are not split, creating a 1-column DataFrame whose single column name is `'id;name;score'`. Looking up `'name'` then raises `KeyError`.
- **Option B (Incorrect):** Default `read_csv()` does not auto-switch to `;`.
- **Option C (Incorrect):** Missing column names raise `KeyError`, not a Series of `NaN`.
- **Option D (Incorrect):** `read_csv()` reads the file as a 1-column DataFrame without raising `SyntaxError`.

</details>

---

### 70. Question

You sort `df2` (`Name`, `Age`, `Address`) by `"Age"` descending, and then immediately run `df2_sorted.iloc[0]` vs `df2_sorted.loc[0]`:

```python
df2_sorted = df2.sort_values("Age", ascending=False)
```

Given `df2` rows (`0: Jai/27`, `1: Princi/24`, `2: Gaurav/22`, `3: Anuj/32`), what does each expression return?

- [ ] **A.** `df2_sorted.iloc[0]` returns `Anuj` (age 32), whereas `df2_sorted.loc[0]` still returns `Jai` (age 27)
- [ ] **B.** Both return `Anuj` (age 32)
- [ ] **C.** Both return `Jai` (age 27)
- [ ] **D.** `df2_sorted.loc[0]` raises a `KeyError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sorting does not reset the index! Row `3` (`Anuj`, age 32) moves to position `0` (`iloc[0]`), while row `0` (`Jai`, age 27) moves to position `1` but keeps its original label `0` (`loc[0]`).
- **Option B (Incorrect):** Only `iloc[0]` returns the top sorted row (`Anuj`) before `reset_index(drop=True)`.
- **Option C (Incorrect):** `iloc[0]` reflects the new sorted row order (`Anuj`).
- **Option D (Incorrect):** Label `0` still exists in `df2_sorted.index`, so `loc[0]` succeeds and returns `Jai`.

</details>

---

### 71. Question

Look at Cell 23 and Cell 24 from `Pandas.ipynb`:

```python
# Cell 23
df['name', 'salary']

# Cell 24
df[['name', 'salary']]
```

What happens when Cell 23 is executed vs Cell 24?

- [ ] **A.** Cell 23 raises `KeyError: ('name', 'salary')` because Python interprets `'name', 'salary'` as a single tuple column key; Cell 24 returns a 2-column DataFrame
- [ ] **B.** Cell 23 returns a Series and Cell 24 returns a DataFrame
- [ ] **C.** Both Cell 23 and Cell 24 return the exact same 2-column DataFrame
- [ ] **D.** Cell 24 raises a `SyntaxError` for nested square brackets

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Confirmed directly in `Pandas.ipynb` Cells 23–24: `df['name', 'salary']` passes the tuple `('name', 'salary')` as a single column lookup and raises `KeyError`, whereas passing a list `df[['name', 'salary']]` selects both columns as a DataFrame.
- **Option B (Incorrect):** Cell 23 fails with `KeyError`.
- **Option C (Incorrect):** Missing inner brackets changes a list of column names into a tuple key.
- **Option D (Incorrect):** `df[['name', 'salary']]` is standard Pandas column-list syntax.

</details>

---

### 72. Question

Examine the exact code and output from `Pandas.ipynb` Cells 105–107:

```python
# Cell 106
df.iloc[0:3, 1:3]

# Cell 107
df.iloc[0:3, ['name', 'department']]
```

What are the exact results of Cell 106 and Cell 107?

- [ ] **A.** Cell 106 returns a `(3, 2)` DataFrame (`rows 0, 1, 2` and columns `name, department`); Cell 107 raises `IndexError` because `.iloc` requires numeric indexers
- [ ] **B.** Cell 106 returns a `(4, 3)` DataFrame; Cell 107 returns a `(3, 2)` DataFrame
- [ ] **C.** Both return identical `(3, 2)` DataFrames
- [ ] **D.** Cell 106 raises `KeyError` and Cell 107 succeeds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Verified in `Pandas.ipynb` Cells 106–107: `iloc[0:3, 1:3]` slices row positions `0, 1, 2` and column positions `1, 2` (`name`, `department`), while `iloc[0:3, ['name', 'department']]` raises `IndexError: .iloc requires numeric indexers, got ['name' 'department']`.
- **Option B (Incorrect):** `iloc` endpoints are exclusive (`0:3` -> 3 rows, `1:3` -> 2 cols), and Cell 107 errors out.
- **Option C (Incorrect):** Cell 107 fails with `IndexError`.
- **Option D (Incorrect):** This reverses which cell succeeds and which fails.

</details>

---

### 73. Question

Examine `Pandas.ipynb` Cell 113 executed on the 7-row `employees.csv` DataFrame:

```python
df[df['department'].isin(['HR', 'Finance'])].sort_values("emp_id", ascending=False)
```

In what order do the employee names appear from top to bottom in the output?

- [ ] **A.** `Alice`, `Diana`, `Eve`
- [ ] **B.** `Eve`, `Diana`, `Alice`
- [ ] **C.** `Diana`, `Alice`, `Eve`
- [ ] **D.** `Eve`, `Alice`, `Diana`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is ascending order of `emp_id` (`101, 104, 105`), not `ascending=False`.
- **Option B (Correct):** Confirmed in `Pandas.ipynb` Cell 113: HR/Finance employees are `101 Alice`, `104 Diana`, and `105 Eve`. Sorting by `emp_id` with `ascending=False` orders them `105 Eve`, `104 Diana`, `101 Alice`.
- **Option C (Incorrect):** Neither ascending nor descending `emp_id` gives `104, 101, 105`.
- **Option D (Incorrect):** `104 Diana` comes before `101 Alice` in descending `emp_id` order.

</details>

---

### 74. Question

Look at `t.ipynb` Cells 14–16:

```python
marks = pd.Series(
    [85, 92, 76, 88, 95],
    index=["Ravi", "Priya", "Arun", "Sita", "Kiran"],
    name="Marks"
)
print(type(marks.values))
```

What does `marks["Priya"]` evaluate to, and what does `print(type(marks.values))` display?

- [ ] **A.** `92` and `<class 'numpy.ndarray'>`
- [ ] **B.** `85` and `<class 'list'>`
- [ ] **C.** `92` and `<class 'pandas.core.series.Series'>`
- [ ] **D.** `KeyError` and `<class 'numpy.ndarray'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"Priya"` is at position 1 with value `92`, and `t.ipynb` Cell 15 prints `<class 'numpy.ndarray'>` for `type(marks.values)`.
- **Option B (Incorrect):** `85` is `"Ravi"`, and `.values` returns a NumPy array, not a Python `list`.
- **Option C (Incorrect):** `marks.values` strips the Pandas Series wrapper and returns the underlying NumPy `ndarray`.
- **Option D (Incorrect):** `"Priya"` is an explicit index label of `marks`, so `marks["Priya"]` succeeds cleanly.

</details>

---

### 75. Question

In `Pandas.ipynb` Cells 95–101, look at the following `.loc` calls on the 7-row DataFrame (`index = RangeIndex(0, 7)`):

```python
df.loc[6]
df.loc[-1]
```

What is the exact outcome of each call?

- [ ] **A.** `df.loc[6]` returns a Series for row `6` (`Frank`), while `df.loc[-1]` raises `KeyError: -1`
- [ ] **B.** Both return row `6` (`Frank`)
- [ ] **C.** `df.loc[6]` raises `KeyError: 6`, while `df.loc[-1]` returns `Frank`
- [ ] **D.** `df.loc[-1]` returns row `0` (`Alice`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Confirmed in `Pandas.ipynb` Cells 96 and 101: label `6` exists so `df.loc[6]` returns `Frank` as a Series, whereas `-1` is not an index label so `df.loc[-1]` raises `KeyError: -1` (unlike `df.iloc[-1]` in Cell 104).
- **Option B (Incorrect):** Negative index wrap-around only works in `.iloc[-1]`, not `.loc[-1]`.
- **Option C (Incorrect):** Label `6` is in `RangeIndex(0, 7)` (`0, 1, 2, 3, 4, 5, 6`).
- **Option D (Incorrect):** `-1` does not map to `0`.

</details>

---
### 76. Question

Consider `sales.csv` with columns `['order_id', 'employee_id', 'product', 'category', 'quantity', 'unit_price', 'order_date', 'region']` and 15 rows (indices `0` through `14`), where the last 3 rows are:

```rust
1013,108,Monitor,Electronics,3,12000,2026-02-02,South
1014,105,Mobile,Electronics,2,18000,2026-02-05,West
1015,110,Laptop,Electronics,2,55000,2026-02-10,South
```

What does `sales.iloc[-3:, [2, 4]]` return?

- [ ] **A.** A `(3, 2)` DataFrame showing `product` and `quantity` for orders `1013` (`Monitor`, `3`), `1014` (`Mobile`, `2`), and `1015` (`Laptop`, `2`)
- [ ] **B.** A `(2, 2)` DataFrame with only orders `1013` and `1014`
- [ ] **C.** A `(3, 2)` DataFrame showing `employee_id` and `category`
- [ ] **D.** An `IndexError` because negative slice bounds are unsupported in `.iloc`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `-3:` slices the last 3 row positions (`12, 13, 14`), and column positions `2` and `4` correspond to `product` and `quantity` (0-based: `0=order_id, 1=employee_id, 2=product, 3=category, 4=quantity`).
- **Option B (Incorrect):** `-3:` has an open stop so it runs through the last row (`14`), giving 3 rows.
- **Option C (Incorrect):** `employee_id` is position `1` and `category` is position `3`.
- **Option D (Incorrect):** `.iloc` supports standard Python negative slicing.

</details>

---

### 77. Question

You load `employee_data.csv` (20 rows) and run:

```python
res = df.query("department == 'IT' and experience >= 6")[["employee_id", "name", "salary"]]
```

Given the IT records in `employee_data.csv`:
- `101 Rahul (exp=3, salary=45000)`
- `103 Amit (exp=6, salary=NaN)`
- `106 Anjali (exp=3, salary=NaN)`
- `110 Divya (exp=7, salary=70000)`
- `111 John (exp=5, salary=60000)`
- `115 Karthik (exp=7, salary=72000)`

Which employee names appear in `res`?

- [ ] **A.** `Divya`, `Karthik` only (`Amit` is excluded because `salary` is `NaN`)
- [ ] **B.** `Amit`, `Divya`, `Karthik`
- [ ] **C.** `Amit`, `Divya`, `John`, `Karthik`
- [ ] **D.** `Rahul`, `Anjali`, `John`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Selecting `salary` in `[["employee_id", "name", "salary"]]` does not filter out `NaN` salaries, and the `query` only tests `department` and `experience`.
- **Option B (Correct):** The IT employees with `experience >= 6` are `Amit` (`6`), `Divya` (`7`), and `Karthik` (`7`).
- **Option C (Incorrect):** `John` has `experience == 5`, which fails `>= 6`.
- **Option D (Incorrect):** `Rahul` (`3`), `Anjali` (`3`), and `John` (`5`) all have `experience < 6`.

</details>

---

### 78. Question

Look at `employees.csv` (10 rows, `employee_id` 101–110):

```python
emp = pd.read_csv("employees.csv")
top2 = emp.sort_values("salary", ascending=False).head(2)[["employee_id", "name", "salary"]]
```

Given that `Anjali (106)` has missing `salary` (`NaN`), `Vikram (107)` has `75000`, and `Divya (110)` has `70000` (all others are `<= 65000`):

Which rows are in `top2`?

- [ ] **A.** `106 Anjali (NaN)` and `107 Vikram (75000)`
- [ ] **B.** `107 Vikram (75000.0)` and `110 Divya (70000.0)`
- [ ] **C.** `110 Divya (70000.0)` and `107 Vikram (75000.0)`
- [ ] **D.** `107 Vikram (75000.0)` and `103 Amit (65000.0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** By default (`na_position='last'`), `sort_values()` places `NaN` values at the very bottom even when `ascending=False`.
- **Option B (Correct):** With `ascending=False`, the highest numeric salaries appear first: `Vikram` (`75000.0`) followed by `Divya` (`70000.0`).
- **Option C (Incorrect):** `75000` is higher than `70000`, so `Vikram` comes first.
- **Option D (Incorrect):** `Divya` (`70000.0`) beats `Amit` (`65000.0`).

</details>

---

### 79. Question

On `customers.csv` (8 rows, default index `0` to `7`):

```rust
0: C101, Ravi, Hyderabad, 29
1: C102, John, Bangalore, 34
2: C103, Anu, Chennai, 25
3: C104, David, Mumbai, 40
4: C105, Priya, Hyderabad, 31
```

What does `cust.loc[1:3, ["customer_name", "city"]]` return?

- [ ] **A.** Rows `1, 2` (`John`, `Anu`) with 2 columns
- [ ] **B.** Rows `1, 2, 3` (`John`, `Anu`, `David`) with 2 columns
- [ ] **C.** Rows `0, 1, 2` (`Ravi`, `John`, `Anu`) with 2 columns
- [ ] **D.** A Series containing `['John', 'Anu', 'David']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `loc` slices are endpoint-inclusive (`1, 2, 3`), unlike `iloc[1:3]`.
- **Option B (Correct):** `loc[1:3, ["customer_name", "city"]]` includes label `3`, returning 3 rows (`John`, `Anu`, `David`) and 2 columns.
- **Option C (Incorrect):** Slice starts at label `1`, not `0`.
- **Option D (Incorrect):** Two columns are passed in a list, returning a `(3, 2)` DataFrame.

</details>

---

### 80. Question

In `employee_data.csv`, you run:

```python
missing_sal = df.loc[df["salary"].isna(), ["employee_id", "name"]]
```

Which statements accurately describe `missing_sal`?

- [ ] **A.** It has shape `(4, 2)` corresponding to employees `103 Amit`, `106 Anjali`, `112 Swathi`, and `119 Swathi`
- [ ] **B.** Its index labels remain `[2, 5, 11, 18]` rather than resetting to `[0, 1, 2, 3]`
- [ ] **C.** `missing_sal["name"].nunique()` returns `3` even though `len(missing_sal)` is `4`
- [ ] **D.** `df.loc[df["salary"].isna(), ["employee_id", "name"]]` raises a `ValueError` because `.loc` cannot take a boolean Series

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Exactly 4 rows in `employee_data.csv` have `NaN` in `salary`: `103 Amit`, `106 Anjali`, `112 Swathi`, and `119 Swathi`.
- **Option B (Correct):** Boolean selection via `.loc` preserves original row indices `[2, 5, 11, 18]`.
- **Option C (Correct):** `Swathi` appears twice (`112` and `119`), so unique names = `3` (`Amit`, `Anjali`, `Swathi`) out of `4` rows.
- **Option D (Incorrect):** `.loc[boolean_mask, cols]` is the standard Pandas idiom shown in `Pre-Notes.md` Section H.

</details>

---

### 81. Question

Examine `t.ipynb` Cell 5 output on `employee_data.csv` (20 rows):

```python
df.describe(include="all")
```

For columns `gender`, `department`, and `city` (`city` has 1 `NaN`), what values appear in the `count`, `unique`, `top`, and `freq` rows?

Which statements match the exact `employee_data.csv` categorical summary?

- [ ] **A.** `gender` shows `count=20`, `unique=2`, `top='Male'`, `freq=11`
- [ ] **B.** `department` shows `count=20`, `unique=4`, `top='IT'`, `freq=6`
- [ ] **C.** `city` shows `count=19`, `unique=5`, `top='Hyderabad'`, `freq=7`
- [ ] **D.** `city` shows `count=20`, `unique=6` because `NaN` is counted as a unique category

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Verified in `t.ipynb` Cell 5: `Male` appears 11 times and `Female` appears 9 times (`count=20, unique=2, top='Male', freq=11`).
- **Option B (Correct):** Verified in `t.ipynb` Cell 5: 4 departments (`IT: 6, HR: 5, Sales: 5, Finance: 4`).
- **Option C (Correct):** `city` has 1 missing value, so `count=19`, `unique=5`, and `Hyderabad` is top with `freq=7`.
- **Option D (Incorrect):** `describe(include="all")` excludes `NaN` from `count` and `unique`.

</details>

---

### 82. Question

You run the following code on `employee_data.csv` (where `Sneha`, `John`, and `Karthik` have `age = NaN`):

```python
df.sort_values("age", ascending=True)[["name", "age"]].tail(4)
```

Which employee names appear in the output?

- [ ] **A.** `David (40.0)`, `Sneha (NaN)`, `John (NaN)`, `Karthik (NaN)`
- [ ] **B.** `Arjun (24.0)`, `Arjun (24.0)`, `Rahul (25.0)`, `Swathi (26.0)`
- [ ] **C.** `Vikram (35.0)`, `Manoj (36.0)`, `David (40.0)`, `Karthik (NaN)`
- [ ] **D.** `Sneha (NaN)`, `John (NaN)`, `Karthik (NaN)` are dropped before sorting, leaving 4 finite ages

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `sort_values()` keeps `NaN` values at the end by default (`na_position='last'`). So the 4th-from-last row is the oldest finite age (`David`, `40.0`), followed by the 3 `NaN` rows (`Sneha`, `John`, `Karthik`).
- **Option B (Incorrect):** Those are the youngest rows at `.head(4)`.
- **Option C (Incorrect):** All 3 `NaN` rows sit at the very bottom, pushing `Vikram` and `Manoj` out of `.tail(4)`.
- **Option D (Incorrect):** `sort_values()` never drops `NaN` rows.

</details>

---

### 83. Question

In `Pandas.ipynb` Cells 38 and 16, look at the `.index` outputs:

```python
# Cell 16 (employees DataFrame, 7 rows)
df.index
# RangeIndex(start=0, stop=7, step=1)

# Cell 38 (dictionary DataFrame df2, 4 rows)
df2.index
# RangeIndex(start=0, stop=4, step=1)
```

Why does `RangeIndex` report `stop=7` when the last row label of `df` is `6`?

- [ ] **A.** Like Python's `range(0, 7, 1)`, `RangeIndex` uses an exclusive `stop` bound, representing labels `0, 1, 2, 3, 4, 5, 6`
- [ ] **B.** `df` actually has 8 rows, with row 7 hidden
- [ ] **C.** `RangeIndex` is 1-based (`1` to `7`)
- [ ] **D.** `stop=7` means `df.loc[7]` is valid and returns the last row

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `RangeIndex(start=0, stop=7, step=1)` generates integers `[0, 1, 2, 3, 4, 5, 6]`, matching Python's `range(0, 7)`.
- **Option B (Incorrect):** `df.shape` is `(7, 6)`, so there are 7 rows labeled `0..6`.
- **Option C (Incorrect):** `start=0` confirms 0-based default indexing.
- **Option D (Incorrect):** `df.loc[7]` raises `KeyError: 7` because `7` is excluded from `RangeIndex(0, 7, 1)`.

</details>

---

### 84. Question

Look at `Pandas.ipynb` Cells 57–59:

```python
df3 = pd.read_csv(
    '/content/employees.csv',
    sep=',',
    usecols=["emp_id", "salary", "name"],
    dtype={"emp_id": str}
)
df3.columns.tolist()
```

What is the column order of `df3` (as observed in `Pandas.ipynb` Cell 58)?

- [ ] **A.** `['emp_id', 'salary', 'name']` (always reordered to match `usecols` list order)
- [ ] **B.** `['emp_id', 'name', 'salary']` (preserving the original CSV header column order)
- [ ] **C.** `['name', 'salary', 'emp_id']` (sorted alphabetically)
- [ ] **D.** `['emp_id', 'name', 'department', 'salary']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A common misconception! `pd.read_csv(..., usecols=[...])` filters columns while keeping their original order from the CSV file.
- **Option B (Correct):** Confirmed directly in `Pandas.ipynb` Cell 58 and Cell 59: even though `usecols=["emp_id", "salary", "name"]` listed `salary` before `name`, `df3` printed columns in CSV order: `emp_id`, `name`, `salary`!
- **Option C (Incorrect):** `read_csv()` does not alphabetize columns.
- **Option D (Incorrect):** `department` was not in `usecols`, so it is not loaded.

</details>

---

### 85. Question

In `Pandas.ipynb` Cell 100 and Cell 105:

```python
a = df.loc[0:2, ["name", "salary"]]
b = df.iloc[0:3]
```

Which statements accurately compare `a` and `b` on the 7-row `df`?

- [ ] **A.** Both `a` and `b` contain 3 rows (indices `0, 1, 2`)
- [ ] **B.** `a` has 2 columns (`name`, `salary`), whereas `b` has all 6 columns
- [ ] **C.** `a.shape` is `(3, 2)` and `b.shape` is `(3, 6)`
- [ ] **D.** `a` has 2 rows (`0, 1`) and `b` has 3 rows (`0, 1, 2`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `loc[0:2]` is inclusive (`0, 1, 2`), and `iloc[0:3]` is exclusive (`0, 1, 2`), so both select the first 3 rows.
- **Option B (Correct):** `a` restricts columns to `["name", "salary"]`; `b` omits a column selector so all 6 columns are returned.
- **Option C (Correct):** Confirmed in `Pandas.ipynb` Cells 100 and 105 (`a` is 3x2, `b` is 3x6).
- **Option D (Incorrect):** `loc[0:2]` includes label `2`, yielding 3 rows, not 2.

</details>

---

### 86. Question

Look at `t.ipynb` Cell 13:

```python
print(df.values)
```

What does `df.values` return for the 20-row, 10-column `employee_data.csv` DataFrame?

- [ ] **A.** A 2-D NumPy `ndarray` of shape `(20, 10)` containing raw row arrays (with `dtype=object` due to mixed types)
- [ ] **B.** A Python dictionary mapping column names to lists
- [ ] **C.** A DataFrame without index labels
- [ ] **D.** A 1-D list of column names

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Confirmed in `t.ipynb` Cell 13: `df.values` prints a 2-D NumPy array of shape `(20, 10)` holding the row values without index/column labels.
- **Option B (Incorrect):** Converting to a dict uses `df.to_dict()`, not `df.values`.
- **Option C (Incorrect):** `df.values` returns a `numpy.ndarray`, not a DataFrame.
- **Option D (Incorrect):** Column names come from `df.columns`.

</details>

---

### 87. Question

Suppose you load `sales.csv` (15 rows) and run:

```python
west_elec = sales.loc[
    (sales["category"] == "Electronics") & (sales["region"] == "West"),
    ["order_id", "product", "quantity"]
]
```

Which `order_id` values appear in `west_elec`?

```rust
1001,101,Laptop,Electronics,2,55000,2026-01-05,South
1002,105,Mobile,Electronics,5,18000,2026-01-06,West
1006,105,Laptop,Electronics,1,55000,2026-01-12,West
1011,107,Office Chair,Furniture,5,7500,2026-01-25,West
1014,105,Mobile,Electronics,2,18000,2026-02-05,West
```

- [ ] **A.** `1002`, `1006`, `1011`, `1014`
- [ ] **B.** `1002`, `1006`, `1014`
- [ ] **C.** `1001`, `1002`, `1006`, `1014`
- [ ] **D.** `1002`, `1014`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Order `1011` is in `West` but its category is `Furniture`, not `Electronics`.
- **Option B (Correct):** Only orders `1002` (`Mobile`), `1006` (`Laptop`), and `1014` (`Mobile`) satisfy both `category == 'Electronics'` and `region == 'West'`.
- **Option C (Incorrect):** Order `1001` is in `South`, not `West`.
- **Option D (Incorrect):** Order `1006` (`Laptop`) also matches both conditions.

</details>

---

### 88. Question

Look at the following multi-column sort on `sales.csv`:

```python
sales.sort_values(["category", "unit_price"], ascending=[True, False])[
    ["order_id", "category", "product", "unit_price"]
].head(4)
```

Given the `Accessories` orders in `sales.csv`:
- `1003`: `Keyboard`, `unit_price=1200`
- `1004`: `Mouse`, `unit_price=500`
- `1009`: `Mouse`, `unit_price=500`
- `1012`: `Keyboard`, `unit_price=1200`

Which `order_id` appears FIRST in the sorted result?

- [ ] **A.** `1001` (`Electronics`, `55000`)
- [ ] **B.** `1003` (`Accessories`, `1200`)
- [ ] **C.** `1004` (`Accessories`, `500`)
- [ ] **D.** `1005` (`Furniture`, `7500`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `category` is sorted `ascending=True`, so `"Accessories"` comes alphabetically before `"Electronics"`.
- **Option B (Correct):** `"Accessories"` is first alphabetically (`A` < `E` < `F`), and within `"Accessories"`, `unit_price` is sorted descending (`1200` before `500`), placing `1003` (`Keyboard`, `1200`) at the top (preserving relative order before `1012`).
- **Option C (Incorrect):** `500` sorts after `1200` when `unit_price` is descending.
- **Option D (Incorrect):** `"Furniture"` comes last alphabetically among the three categories.

</details>

---

### 89. Question

You run the following code in `Pandas.ipynb`:

```python
df4 = pd.read_csv('/content/employees.csv', sep='\t')
print(df4.shape)
print(df4.columns.tolist())
```

What does this print when `employees.csv` is actually comma-separated with 7 data rows and 6 comma-separated fields?

- [ ] **A.** `(7, 1)` and `['emp_id,name,department,salary,join_date,city']`
- [ ] **B.** `(7, 6)` and `['emp_id', 'name', 'department', 'salary', 'join_date', 'city']`
- [ ] **C.** `(1, 7)` and `['emp_id']`
- [ ] **D.** `(0, 6)` and `[]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Confirmed in `Pandas.ipynb` Cell 53: with no `\t` in the file, every row remains a single string, producing `7` rows by `1` column whose name is the unsplit header line.
- **Option B (Incorrect):** Splitting into 6 columns requires `sep=','`.
- **Option C (Incorrect):** There are still 7 rows and 1 column, not 1 row and 7 columns.
- **Option D (Incorrect):** All 7 rows are still read.

</details>

---

### 90. Question

You inspect `employees.csv` (the 7-row Colab version in `Pandas.ipynb`) with:

```python
df.info()
```

Which columns have a Non-Null Count of `6` instead of `7`?

- [ ] **A.** `salary`, `join_date`, and `city`
- [ ] **B.** `emp_id`, `name`, and `department`
- [ ] **C.** `salary` only (because `'not_a_number'` is counted as null)
- [ ] **D.** `name` and `city`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `Pandas.ipynb` Cell 71 (`df.isnull().sum()`), `salary`, `join_date`, and `city` each have `1` missing value (`7 - 1 = 6` non-null), while `emp_id`, `name`, and `department` have `0` missing values (`7` non-null).
- **Option B (Incorrect):** Those three columns are completely non-null (`7 non-null`).
- **Option C (Incorrect):** `'not_a_number'` is a non-null string in row 6 (`Frank`), so `salary` only has `1` `NaN` (`Charlie`).
- **Option D (Incorrect):** `name` has 0 nulls, while `salary` and `join_date` each have 1 null.

</details>

---

### 91. Question

A student tries to debug why `df["Age"] > 30` fails on a messy CSV column. After running `df.dtypes`, they see `Age: object`.

Why does `df[df["Age"] > 30]` raise a `TypeError` (`'>' not supported between instances of 'str' and 'int'`)?

- [ ] **A.** One or more non-numeric strings (like `'not_a_number'` or `'N/A'`) forced the column dtype to `object` (strings), which cannot be compared numerically against integer `30`
- [ ] **B.** `>` only works inside `.loc` and never inside `df[...]`
- [ ] **C.** `30` must be written as `30.0`
- [ ] **D.** The column name `"Age"` is capitalized

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just like `salary` in `Pandas.ipynb` (which contained `'not_a_number'`), any non-numeric text turns the column into `object` strings, and Python cannot compare `str > int`.
- **Option B (Incorrect):** Numeric `>` comparisons work directly in `df[df["Age"] > 30]` (as shown in `Pandas.ipynb` Cell 75!).
- **Option C (Incorrect):** Comparing `str > float` raises the same `TypeError`.
- **Option D (Incorrect):** Capitalization only matters if the column name doesn't match (`KeyError`), not for `TypeError`.

</details>

---

### 92. Question

Look at `t.ipynb` Cell 16:

```python
names = pd.Series(["Ravi", "Priya", "Arun"])
print(names.dtype)
```

What happens if you instead pass `pd.Series(["Ravi", "Priya", 100])`?

- [ ] **A.** The dtype becomes `object` because the Series mixes strings and an integer
- [ ] **B.** Pandas converts `"Ravi"` to `0` so the dtype stays `int64`
- [ ] **C.** Pandas raises a `TypeError` because a Series cannot hold mixed types
- [ ] **D.** The dtype becomes `float64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When a Series mixes strings and numbers, Pandas falls back to the general `object` dtype.
- **Option B (Incorrect):** Pandas never replaces strings with `0` silently on Series creation.
- **Option C (Incorrect):** Series support `object` dtype specifically to hold mixed Python objects.
- **Option D (Incorrect):** `float64` cannot store string values like `"Ravi"`.

</details>

---

### 93. Question

In `Pandas.ipynb`, Cell 42 assigns `ages = df2["Age"]` (`[27, 24, 22, 32]`). Suppose a student then runs:

```python
ages.iloc[1:3]
```

What exact Series output does `ages.iloc[1:3]` produce?

- [ ] **A.** `1: 24`, `2: 22` (2 elements)
- [ ] **B.** `1: 24`, `2: 22`, `3: 32` (3 elements)
- [ ] **C.** `0: 27`, `1: 24`, `2: 22` (3 elements)
- [ ] **D.** `AttributeError` because `.iloc` only exists on DataFrames, not Series

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `iloc[1:3]` uses exclusive stop slicing on a Series just as on a DataFrame, returning positions `1` (`24`) and `2` (`22`).
- **Option B (Incorrect):** Position `3` (`32`) is excluded by `iloc[1:3]` (it would be included by `loc[1:3]`).
- **Option C (Incorrect):** Slice starts at position `1`, skipping position `0`.
- **Option D (Incorrect):** Both Series and DataFrame support `.loc` and `.iloc`.

</details>

---

### 94. Question

Examine this snippet intended to load `employees.csv` (10 rows) and display rows from `"IT"` with `salary > 60000`:

```python
df = pd.read_csv("employees.csv")
filtered = df[df["department"] == "IT" & df["salary"] > 60000]
```

Which statements accurately diagnose this code?

- [ ] **A.** Missing parentheses around `(df["department"] == "IT")` and `(df["salary"] > 60000)` causes an operator-precedence error on `&`
- [ ] **B.** Even after adding parentheses, row `106 Anjali` (`IT`, `salary=NaN`) is excluded because `NaN > 60000` evaluates to `False`
- [ ] **C.** Replacing `&` with `|` is the correct way to require both conditions
- [ ] **D.** Changing the line to `filtered = df[(df["department"] == "IT") & (df["salary"] > 60000)]` fixes the syntax and returns `Amit (65000)` and `Divya (70000)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `&` binds tighter than `==` and `>`, so parentheses are mandatory around each comparison.
- **Option B (Correct):** Comparisons involving `NaN` always yield `False`, so `Anjali` is safely excluded.
- **Option C (Incorrect):** `|` means logical OR, not AND.
- **Option D (Correct):** In `employees.csv`, the `IT` employees with `salary > 60000` are `103 Amit (65000)` and `110 Divya (70000)` (`Rahul` is `45000` and `Anjali` is `NaN`).

</details>

---

### 95. Question

You have a DataFrame `df` with 10 rows (`RangeIndex(0, 10)`) and 8 columns, and you run:

```python
sub = df.loc[[0, 4, 9], ["name", "city"]]
```

What is `sub.shape` and what is `sub.index.tolist()`?

- [ ] **A.** `sub.shape` is `(3, 2)` and `sub.index.tolist()` is `[0, 4, 9]`
- [ ] **B.** `sub.shape` is `(3, 2)` and `sub.index.tolist()` is `[0, 1, 2]`
- [ ] **C.** `sub.shape` is `(10, 2)` and `sub.index.tolist()` is `[0, 4, 9]`
- [ ] **D.** It raises a `KeyError` because `.loc` only accepts slice ranges like `0:9`, not lists of row labels

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing a list `[0, 4, 9]` of 3 row labels and `["name", "city"]` of 2 column labels yields shape `(3, 2)` and preserves the selected row index labels `[0, 4, 9]`.
- **Option B (Incorrect):** `.loc` does not reset the index to `[0, 1, 2]`.
- **Option C (Incorrect):** Only 3 rows are selected, not 10.
- **Option D (Incorrect):** `.loc` accepts single labels, lists of labels, slices, and boolean arrays.

</details>

---

### 96. Question

In `Pandas.ipynb` Cell 55, you load only two columns from `/content/employees.csv`:

```python
df3 = pd.read_csv('/content/employees.csv', sep=',', usecols=["name", "salary"])
```

Suppose you then call `df3.info()`.

How many columns will `df3.info()` report, and what happens to `emp_id` and `city`?

- [ ] **A.** `df3.info()` reports `2` columns (`name`, `salary`); `emp_id` and `city` were never loaded into memory
- [ ] **B.** `df3.info()` reports `6` columns, with `emp_id` and `city` filled with `NaN`
- [ ] **C.** `df3.info()` reports `2` columns, but `df3.shape` is still `(7, 6)`
- [ ] **D.** `usecols` causes `pd.read_csv()` to skip the header row

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `usecols=["name", "salary"]` instructs `read_csv()` to parse and store only those 2 columns, reducing memory usage (`df3.shape` is `(7, 2)`).
- **Option B (Incorrect):** Unselected columns are omitted completely, not filled with `NaN`.
- **Option C (Incorrect):** `df3.shape` matches the 2 loaded columns: `(7, 2)`.
- **Option D (Incorrect):** The header row is still used to match column names in `usecols`.

</details>

---

### 97. Question

Look at `customers.csv` (8 rows) and suppose you run:

```python
cust = pd.read_csv("customers.csv", parse_dates=["registration_date"])
```

Which statements about `cust` are true?

- [ ] **A.** `cust["registration_date"].dtype` becomes `datetime64[ns]` (or `datetime64`)
- [ ] **B.** `cust[cust["registration_date"] >= "2024-01-01"]` filters customers who registered in 2024 or later
- [ ] **C.** `cust["registration_date"].describe()` returns count, mean, min, 25%, 50%, 75%, and max dates
- [ ] **D.** `cust["age"].dtype` changes from `int64` to `datetime64` because `parse_dates` converts all numeric columns too

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `parse_dates=["registration_date"]` parses that column into datetime dtype.
- **Option B (Correct):** Parsed datetime columns support chronological comparisons against ISO date strings like `"2024-01-01"`.
- **Option C (Correct):** As seen in `Pandas.ipynb` Cell 66 and `Notes.md`, `.describe()` summarizes datetime columns with count, mean, min, quartiles, and max.
- **Option D (Incorrect):** `parse_dates` affects only the explicitly listed columns; `age` stays `int64`.

</details>

---

### 98. Question

Suppose a DataFrame `df` has columns `['emp_id', 'name', 'department', 'salary', 'join_date', 'city']`. You write:

```python
df.iloc[:, 0:2]
```

What columns are selected by `df.iloc[:, 0:2]`?

- [ ] **A.** `emp_id`, `name`, and `department`
- [ ] **B.** `emp_id` and `name`
- [ ] **C.** `name` and `department`
- [ ] **D.** Only `emp_id`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `iloc` column slice `0:2` excludes position `2` (`department`).
- **Option B (Correct):** `:` selects all rows, and `0:2` selects column positions `0` (`emp_id`) and `1` (`name`), excluding `2`.
- **Option C (Incorrect):** Position `0` is `emp_id`, not `name`.
- **Option D (Incorrect):** `0:2` spans positions `0` and `1` (2 columns).

</details>

---

### 99. Question

You load `employee_data.csv` with `nrows=5`:

```python
preview = pd.read_csv("employee_data.csv", nrows=5)
```

Rows 0–4 in `employee_data.csv` are:
- `101 Rahul (Hyd)`, `102 Priya (Blr)`, `103 Amit (Hyd)`, `104 Sneha (Che)`, `105 Kiran (Mum)`

What does `preview["city"].nunique()` return compared to the full 20-row `df["city"].nunique()`?

- [ ] **A.** `preview["city"].nunique()` returns `4` (`Hyderabad, Bangalore, Chennai, Mumbai`), whereas full `df["city"].nunique()` returns `5` (including `Pune`)
- [ ] **B.** Both return `5` because `nunique()` inspects the CSV file on disk
- [ ] **C.** `preview["city"].nunique()` returns `5` because `Hyderabad` appears twice
- [ ] **D.** Both return `6` because `NaN` is counted as a city

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the first 5 rows (`nrows=5`), the distinct cities are `Hyderabad, Bangalore, Chennai, Mumbai` (`4`), since `Pune` first appears at row 6 (`107 Vikram`). In the full 20-row file (`t.ipynb` Cell 9), `nunique()` returns `5`.
- **Option B (Incorrect):** `preview` only holds the first 5 rows in memory.
- **Option C (Incorrect):** `nunique()` counts distinct values (`4`), not total rows (`5`).
- **Option D (Incorrect):** `nunique()` excludes `NaN` by default.

</details>

---

### 100. Question

You run `df.columns.tolist()` on `sales.csv` and get `['order_id', 'employee_id', 'product', 'category', 'quantity', 'unit_price', 'order_date', 'region']`.

Which expressions correctly return the single column `'unit_price'` as a `Series` AND leave `sales` unmodified?

- [ ] **A.** `sales["unit_price"]`
- [ ] **B.** `sales.unit_price`
- [ ] **C.** `sales.iloc[:, 5]`
- [ ] **D.** `sales[["unit_price"]]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Single-bracket string indexing returns a `Series`.
- **Option B (Correct):** Dot notation `sales.unit_price` returns a `Series` (valid since `unit_price` has no spaces or method-name conflicts).
- **Option C (Correct):** `unit_price` is at 0-based column position `5` (`0=order_id, 1=employee_id, 2=product, 3=category, 4=quantity, 5=unit_price`); scalar `5` with `:` returns a `Series`.
- **Option D (Incorrect):** Double brackets `[["unit_price"]]` return a 1-column `DataFrame`, not a `Series`.

</details>

---
### 101. Question

`employee_data.csv` has shape `(20, 10)`. Calling `df.isna().sum()` produces:

```rust
employee_id           0
name                  0
age                   3
gender                0
department            0
salary                4
city                  1
joining_date          0
experience            0
performance_rating    4
```

How many total non-null cells exist across the entire DataFrame `df`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `188`

#### Explanations:
- Total cells in a `(20, 10)` DataFrame = `20 × 10 = 200`.
- Total missing (`NaN`) cells = `0 + 0 + 3 + 0 + 0 + 4 + 1 + 0 + 0 + 4 = 12`.
- Total non-null cells = `200 - 12 = 188`.

</details>

---

### 102. Question

From `df["salary"].describe()` on `employee_data.csv`, the quartiles are:
- `25%`: `48750.0`
- `50%`: `56500.0`
- `75%`: `70500.0`

What is the interquartile range (IQR = Q3 − Q1) of `salary`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21750`

#### Explanations:
- `Q1 (25%) = 48750.0` and `Q3 (75%) = 70500.0`.
- `IQR = Q3 - Q1 = 70500 - 48750 = 21750`.

</details>

---

### 103. Question

In `t.ipynb`, `df["city"].value_counts()` on `employee_data.csv` (which has 1 `NaN` out of 20 rows) returns:

```rust
city
Hyderabad    7
Chennai      4
Bangalore    3
Mumbai       3
Pune         2
```

What percentage is returned for `Hyderabad` when running `df["city"].value_counts(normalize=True) * 100`? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `36.84`

#### Explanations:
- `value_counts(normalize=True)` excludes `NaN` by default (`dropna=True`), so the denominator is the non-null total `7 + 4 + 3 + 3 + 2 = 19`.
- `(7 / 19) × 100 = 36.8421...`, which rounds to `36.84`.

</details>

---

### 104. Question

Consider `sales.csv` (15 rows). Its `category` and `region` distributions are:
- 9 `Electronics` orders total: 3 are in `West` (`1002`, `1006`, `1014`) and the rest are in `South`
- 4 `Accessories` orders total: all 4 are in `South`
- 2 `Furniture` orders total: 1 in `South`, 1 in `West`

How many rows are returned by `sales[(sales["category"] == "Electronics") & (sales["region"] == "South")]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
- Out of 9 `Electronics` orders, 3 are in `West` (`1002, 1006, 1014`).
- Therefore, `9 - 3 = 6` orders satisfy both `category == 'Electronics'` and `region == 'South'`.

</details>

---

### 105. Question

In `employee_data.csv` (20 rows):
- There are `6` employees in `department == 'IT'`
- There are `7` employees with `city == 'Hyderabad'`
- Exactly `4` employees belong to BOTH `IT` and `Hyderabad` (`101 Rahul`, `103 Amit`, `106 Anjali`, `110 Divya`)

How many rows are returned by `df[(df["department"] == "IT") | (df["city"] == "Hyderabad")]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9`

#### Explanations:
- Using inclusion-exclusion for logical OR (`|`): `|IT ∪ Hyderabad| = |IT| + |Hyderabad| - |IT ∩ Hyderabad|`.
- `6 + 7 - 4 = 9` rows.

</details>

---

### 106. Question

In `sales.csv` (15 rows), the `quantity` values across all 15 orders are:
`[2, 5, 10, 15, 3, 1, 4, 2, 20, 1, 5, 8, 3, 2, 2]`

How many rows are returned by `sales[sales["quantity"].between(2, 10)]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `11`

#### Explanations:
- `.between(2, 10)` is inclusive of both `2` and `10`.
- Values outside `[2, 10]` are `15`, `1`, `20`, and `1` (4 orders).
- Remaining matching orders = `15 - 4 = 11` (`[2, 5, 10, 3, 4, 2, 5, 8, 3, 2, 2]`).

</details>

---

### 107. Question

`customers.csv` contains 8 customers with `age` values:
`[29, 34, 25, 40, 31, 28, 26, 38]`

What does `cust["age"].mean()` return? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `31.38`

#### Explanations:
- Sum of ages = `29 + 34 + 25 + 40 + 31 + 28 + 26 + 38 = 251`.
- Mean = `251 / 8 = 31.375`, which rounds to `31.38` (to 2 decimal places).

</details>

---

### 108. Question

In `employees.csv` (10 rows), `salary` has 9 non-null entries and 1 `NaN` (`Anjali`):
`[45000, 52000, 65000, 48000, 58000, NaN, 75000, 55000, 38000, 70000]`

What does `emp["salary"].mean()` return? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `56222.22`

#### Explanations:
- Pandas `.mean()` skips `NaN`, so `count = 9`.
- Sum = `45000 + 52000 + 65000 + 48000 + 58000 + 75000 + 55000 + 38000 + 70000 = 506000`.
- Mean = `506000 / 9 = 56222.2222...`, which rounds to `56222.22`.

</details>

---

### 109. Question

On the 7-row `df` in `Pandas.ipynb` (`RangeIndex(0, 7)` and 6 columns), you slice:

```python
sub = df.loc[1:4, ["name", "salary", "city"]]
```

How many total cell elements (`rows × columns`) are inside `sub`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
- `.loc[1:4, ...]` is endpoint-inclusive, selecting rows `1, 2, 3, 4` (`4` rows).
- `["name", "salary", "city"]` selects `3` columns.
- Total cell elements = `4 × 3 = 12`.

</details>

---

### 110. Question

In `employee_data.csv`, the `salary` column has `count = 16` non-null entries and `mean = 59125.0`.

What is the exact sum `df["salary"].sum()` across all non-null salaries? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `946000`

#### Explanations:
- `sum = mean × count = 59125.0 × 16`.
- `59125 × 16 = 946000`.

</details>

---

### 111. Question

In `employee_data.csv` (20 rows), there are 6 `IT` employees and 5 `Sales` employees (total 11 outside `['HR', 'Finance']`). Their salaries are:
- `IT`: `45000, NaN, NaN, 70000, 60000, 72000`
- `Sales`: `58000, 38000, 65000, 80000, 38000`

How many rows are returned by `df[(~df["department"].isin(["HR", "Finance"])) & (df["salary"] >= 60000)]`?

- [ ] **A.** `4`
- [ ] **B.** `5`
- [ ] **C.** `6`
- [ ] **D.** `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Missing one of the boundary `60000` or `Sales` entries (`65000`, `80000`).
- **Option B (Correct):** Salaries `>= 60000` among `IT` and `Sales` are `70000`, `60000`, `72000` (from IT) and `65000`, `80000` (from Sales) — `5` rows total (`NaN` rows evaluate to `False`).
- **Option C (Incorrect):** Only 5 satisfy `>= 60000`; `58000` is below `60000`.
- **Option D (Incorrect):** The two `NaN` rows in IT are excluded by `>= 60000`.

</details>

---

### 112. Question

You run `df.describe(include="all")` on `employee_data.csv` (which has 10 columns: 5 numeric and 5 string/object columns).

What is the `.shape` of the resulting summary DataFrame?

- [ ] **A.** `(8, 5)`
- [ ] **B.** `(11, 10)`
- [ ] **C.** `(11, 5)`
- [ ] **D.** `(20, 10)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(8, 5)` is the shape of default `df.describe()` (8 stats × 5 numeric columns).
- **Option B (Correct):** `include="all"` includes all `10` columns and adds `unique`, `top`, and `freq` to the 8 numeric stats (`count, unique, top, freq, mean, std, min, 25%, 50%, 75%, max` -> `11` rows × `10` columns).
- **Option C (Incorrect):** `include="all"` outputs all 10 columns, not just 5.
- **Option D (Incorrect):** `(20, 10)` is the shape of the raw DataFrame `df`, not `df.describe(include="all")`.

</details>

---

### 113. Question

In `sales.csv` (15 rows), `sales["unit_price"].describe()` reports:
- `min`: `500.0`
- `25%`: `4350.0`
- `50%`: `12000.0`
- `75%`: `36500.0`
- `max`: `55000.0`

Which statements about `sales["unit_price"]` are correct?

- [ ] **A.** The interquartile range (IQR) is `32150.0`
- [ ] **B.** The range (`max - min`) is `54500.0`
- [ ] **C.** The median (`12000.0`) is lower than the mean (`21093.33`), indicating right-skewness from high-priced laptops (`55000`)
- [ ] **D.** Exactly `50%` of the orders have `unit_price` above `21093.33`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `IQR = 36500.0 - 4350.0 = 32150.0`.
- **Option B (Correct):** `Range = 55000.0 - 500.0 = 54500.0`.
- **Option C (Correct):** When `mean > median`, high upper values (`Laptop` at `55000`) pull the average above the 50th percentile.
- **Option D (Incorrect):** `50%` applies to the median (`12000.0`), not the mean (`21093.33`).

</details>

---

### 114. Question

Compare the following two slices on `employees.csv` (10 rows, 8 columns: `['employee_id', 'name', 'department', 'age', 'gender', 'salary', 'joining_date', 'city']`):

```python
a = emp.loc[2:6, "name":"salary"]
b = emp.iloc[2:6, 1:5]
```

What are `a.shape` and `b.shape` for these `.loc` and `.iloc` slices?

- [ ] **A.** `a.shape == (5, 5)` and `b.shape == (4, 4)`
- [ ] **B.** `a.shape == (4, 4)` and `b.shape == (4, 4)`
- [ ] **C.** `a.shape == (5, 4)` and `b.shape == (4, 4)`
- [ ] **D.** `a.shape == (5, 5)` and `b.shape == (5, 5)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `loc[2:6, "name":"salary"]` is inclusive on BOTH axes: rows `2, 3, 4, 5, 6` (`5` rows) and columns `name, department, age, gender, salary` (`5` cols) -> `(5, 5)`. `iloc[2:6, 1:5]` is exclusive on BOTH axes: rows `2, 3, 4, 5` (`4` rows) and columns `1, 2, 3, 4` (`4` cols) -> `(4, 4)`.
- **Option B (Incorrect):** `loc` includes both `6` and `"salary"`.
- **Option C (Incorrect):** From `"name"` (pos 1) to `"salary"` (pos 5) inclusive is `5` columns, not `4`.
- **Option D (Incorrect):** `iloc` excludes stop indices `6` and `5`.

</details>

---

### 115. Question

In `sales.csv` (15 rows), the category counts are:
- `Electronics`: `9`
- `Accessories`: `4`
- `Furniture`: `2`

Which statements about `sales["category"].value_counts(normalize=True) * 100` are accurate?

- [ ] **A.** `Electronics` accounts for `60.0%` of orders
- [ ] **B.** `Accessories` accounts for `26.67%` (rounded to 2 decimal places)
- [ ] **C.** `Furniture` accounts for `13.33%` (rounded to 2 decimal places)
- [ ] **D.** The sum of the returned Series is `1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `9 / 15 × 100 = 60.0%`.
- **Option B (Correct):** `4 / 15 × 100 = 26.666...% ≈ 26.67%`.
- **Option C (Correct):** `2 / 15 × 100 = 13.333...% ≈ 13.33%`.
- **Option D (Incorrect):** Because it is multiplied by `100`, the percentages sum to `100.0`, not `1.0`.

</details>

---

### 116. Question

You filter `employee_data.csv` (10 columns) for `IT` employees (6 rows) and then call `.reset_index()` (with default arguments) vs `.reset_index(drop=True)`:

```python
a = df[df["department"] == "IT"].reset_index()
b = df[df["department"] == "IT"].reset_index(drop=True)
```

What are the resulting shapes of `a` (with default `drop=False`) and `b` (with `drop=True`)?

- [ ] **A.** `a.shape == (6, 11)` and `b.shape == (6, 10)`
- [ ] **B.** `a.shape == (6, 10)` and `b.shape == (6, 10)`
- [ ] **C.** `a.shape == (6, 10)` and `b.shape == (6, 9)`
- [ ] **D.** `a.shape == (7, 10)` and `b.shape == (6, 10)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `reset_index()` with default `drop=False` moves the old index into a new `"index"` column, increasing columns from `10` to `11` (`(6, 11)`). `drop=True` discards the old index, keeping `(6, 10)`.
- **Option B (Incorrect):** Default `reset_index()` adds a column.
- **Option C (Incorrect):** `drop=True` drops only the old index, never a data column.
- **Option D (Incorrect):** Row count stays `6` in both cases.

</details>

---

### 117. Question

You load `sales.csv` (15 rows, 8 columns) using:

```python
s = pd.read_csv("sales.csv", usecols=["order_id", "product", "quantity"], nrows=6)
```

Which properties hold for `s`?

- [ ] **A.** `s.shape` is `(6, 3)`
- [ ] **B.** `s.index` is `RangeIndex(start=0, stop=6, step=1)`
- [ ] **C.** `s.columns.tolist()` is `['order_id', 'product', 'quantity']`
- [ ] **D.** `s.isnull().sum().sum()` is `9` because 9 rows were skipped

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `nrows=6` loads 6 rows and `usecols` loads 3 columns -> `(6, 3)`.
- **Option B (Correct):** Newly loaded rows get default `RangeIndex(0, 6, 1)`.
- **Option C (Correct):** `order_id, product, quantity` already match their left-to-right CSV order.
- **Option D (Incorrect):** Unread rows (`nrows=6`) are not represented as `NaN` rows; `sales.csv` has `0` nulls.

</details>

---

### 118. Question

In `employee_data.csv`, `df["experience"].describe()` outputs:

```rust
count    20.000000
mean      4.850000
std       2.777257
min       1.000000
25%       2.750000
50%       5.000000
75%       7.000000
max      11.000000
```

Which statements can be concluded from this output?

- [ ] **A.** There are `0` missing values in `experience` (`count == 20`)
- [ ] **B.** The interquartile range (IQR) of `experience` is `4.25` years
- [ ] **C.** The total sum of `experience` across all 20 employees is `97` years
- [ ] **D.** At least 75% of employees have `experience >= 7.0` years

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All 20 rows are non-null (`count = 20.0`).
- **Option B (Correct):** `75% - 25% = 7.00 - 2.75 = 4.25`.
- **Option C (Correct):** `sum = count × mean = 20 × 4.85 = 97`.
- **Option D (Incorrect):** `75% = 7.0` means 75% of employees have experience `≤ 7.0` (only ~25% have `≥ 7.0`).

</details>

---

### 119. Question

On `customers.csv` (8 rows):

```rust
customer_id,customer_name,city,age,registration_date
C101,Ravi,Hyderabad,29,2024-01-10
C102,John,Bangalore,34,2023-05-15
C103,Anu,Chennai,25,2024-03-20
C104,David,Mumbai,40,2022-11-12
C105,Priya,Hyderabad,31,2023-08-25
C106,Karthik,Pune,28,2024-06-18
C107,Swathi,Bangalore,26,2024-09-05
C108,Manoj,Chennai,38,2022-04-10
```

What does `cust.sort_values("age", ascending=False).iloc[1]["customer_name"]` return?

- [ ] **A.** `'David'`
- [ ] **B.** `'Manoj'`
- [ ] **C.** `'John'`
- [ ] **D.** `'Priya'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `'David'` (age `40`) is at `.iloc[0]` (the oldest).
- **Option B (Correct):** Sorting descending by `age` gives `David (40)` at `iloc[0]` and `Manoj (38)` at `iloc[1]`.
- **Option C (Incorrect):** `'John'` (age `34`) is at `.iloc[2]`.
- **Option D (Incorrect):** `'Priya'` (age `31`) is at `.iloc[3]`.

</details>

---

### 120. Question

In `employee_data.csv`, the top 3 highest salaries are `90000` (`David`), `80000` (`Manoj`), and `75000` (`Vikram`).

What is the mean salary of the top 3 earners returned by `df.sort_values("salary", ascending=False).head(3)["salary"].mean()`?

- [ ] **A.** `80000.00`
- [ ] **B.** `81666.67`
- [ ] **C.** `82500.00`
- [ ] **D.** `NaN` because `salary` contains `NaN` values elsewhere in `df`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `80000` is the median of `[90000, 80000, 75000]`, not the mean.
- **Option B (Correct):** `(90000 + 80000 + 75000) / 3 = 245000 / 3 = 81666.666... ≈ 81666.67`.
- **Option C (Incorrect):** `(90000 + 75000) / 2 = 82500`, which omits `80000`.
- **Option D (Incorrect):** `sort_values(..., ascending=False)` puts `NaN` at the bottom, so `.head(3)` has zero `NaN`s (and `.mean()` skips `NaN` anyway).

</details>

---

### 121. Question

On `customers.csv` (8 rows):
`Ravi (Hyd, 29)`, `John (Blr, 34)`, `Anu (Che, 25)`, `David (Mum, 40)`, `Priya (Hyd, 31)`, `Karthik (Pune, 28)`, `Swathi (Blr, 26)`, `Manoj (Che, 38)`.

How many rows match `cust[(cust["age"] > 28) & (cust["city"].isin(["Hyderabad", "Chennai"]))]`?

- [ ] **A.** `2`
- [ ] **B.** `3`
- [ ] **C.** `4`
- [ ] **D.** `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Check both `Hyderabad` rows (`Ravi` 29, `Priya` 31) and `Chennai` rows (`Manoj` 38).
- **Option B (Correct):** Matching rows are `C101 Ravi (Hyd, 29)`, `C105 Priya (Hyd, 31)`, and `C108 Manoj (Che, 38)` -> `3` rows (`Anu` is `25`, failing `> 28`).
- **Option C (Incorrect):** `Anu (Che, 25)` is excluded because `25 > 28` is `False`.
- **Option D (Incorrect):** `John (Blr, 34)` and `David (Mum, 40)` are not in Hyderabad or Chennai.

</details>

---

### 122. Question

Look at `employee_data.csv` where `gender` has `11` `Male` and `9` `Female` rows (0 nulls).

Which statements about `df["gender"].value_counts(normalize=True)` are true?

- [ ] **A.** `Male` has proportion `0.55` (`55.0%`)
- [ ] **B.** `Female` has proportion `0.45` (`45.0%`)
- [ ] **C.** `df["gender"].nunique()` returns `2`
- [ ] **D.** `df["gender"].value_counts(normalize=True)` returns `55.0` and `45.0` directly without multiplying by `100`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `11 / 20 = 0.55`.
- **Option B (Correct):** `9 / 20 = 0.45`.
- **Option C (Correct):** There are `2` distinct genders (`Male`, `Female`).
- **Option D (Incorrect):** `normalize=True` returns fractional proportions (`0.55`, `0.45`); you must multiply by `100` for percentages.

</details>

---

### 123. Question

Suppose you run the following pipeline on `customers.csv` (8 rows):

```python
out = (
    cust.loc[cust["age"] >= 30, ["customer_id", "customer_name", "age"]]
        .sort_values("age", ascending=False)
        .reset_index(drop=True)
)
```

Customers with `age >= 30` are: `John (34)`, `David (40)`, `Priya (31)`, `Manoj (38)`.

What are `out.shape` and `out.loc[2, "customer_name"]`?

- [ ] **A.** `(4, 3)` and `'John'`
- [ ] **B.** `(4, 3)` and `'Priya'`
- [ ] **C.** `(4, 5)` and `'John'`
- [ ] **D.** `(3, 3)` and `'John'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** 4 customers have `age >= 30` and 3 columns are selected -> `(4, 3)`. Sorted descending: `0: David (40)`, `1: Manoj (38)`, `2: John (34)`, `3: Priya (31)`. After `reset_index(drop=True)`, `out.loc[2, "customer_name"]` is `'John'`.
- **Option B (Incorrect):** `'Priya'` is at index `3`, not `2`.
- **Option C (Incorrect):** Only 3 columns are selected (`["customer_id", "customer_name", "age"]`), not all 5.
- **Option D (Incorrect):** `>= 30` includes `31, 34, 38, 40` (4 rows).

</details>

---

### 124. Question

In `employees.csv` (10 rows, 8 columns), `salary` has 1 `NaN` (`Anjali`) and `age` has 0 `NaN`s. Suppose you run:

```python
df1 = pd.read_csv("employees.csv", usecols=["name", "age", "salary"])
```

Which statements about `df1` are true?

- [ ] **A.** `df1.shape` is `(10, 3)`
- [ ] **B.** `df1.isna().sum().sum()` equals `1`
- [ ] **C.** `df1["age"].dtype` is `int64` and `df1["salary"].dtype` is `float64`
- [ ] **D.** `df1.describe()` has shape `(8, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** 10 rows × 3 selected columns = `(10, 3)`.
- **Option B (Correct):** Only `salary` has 1 `NaN`, so total nulls across `df1` = `1`.
- **Option C (Correct):** `age` has no nulls so it is `int64`; `salary` has 1 `NaN` so it upcasts to `float64`.
- **Option D (Incorrect):** `name` is non-numeric, so default `df1.describe()` summarizes only the 2 numeric columns (`age`, `salary`), giving shape `(8, 2)`.

</details>

---

### 125. Question

You load `employee_data.csv` (20 rows) and inspect rows where `age.between(26, 32)` AND `gender == 'Female'`. Looking at the female records:
- `102 Priya (28, Female)`
- `104 Sneha (NaN, Female)`
- `106 Anjali (27, Female)`
- `108 Meena (29, Female)`
- `110 Divya (31, Female)`
- `112 Swathi (26, Female)`
- `114 Anu (28, Female)`
- `117 Neha (27, Female)`
- `119 Swathi (26, Female)`

How many rows are returned by `df[(df["age"].between(26, 32)) & (df["gender"] == "Female")]`?

- [ ] **A.** `6`
- [ ] **B.** `7`
- [ ] **C.** `8`
- [ ] **D.** `9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `.between(26, 32)` is inclusive of `26`, so both `Swathi` records (`26`) match.
- **Option B (Incorrect):** Remember there are two `Swathi` rows (`112` and `119`), both age `26`.
- **Option C (Correct):** Out of the 9 female rows, 8 have ages in `[26, 32]` (`28, 27, 29, 31, 26, 28, 27, 26`); only `104 Sneha` (`age=NaN`) evaluates to `False`.
- **Option D (Incorrect):** `Sneha` has `age=NaN`, which is excluded by `.between(26, 32)`.

</details>

---
