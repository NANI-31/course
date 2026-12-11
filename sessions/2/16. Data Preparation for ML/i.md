## 4. What is the purpose of `df.head()`, `df.dtypes`, and `df.describe()` in Pandas?

Answer:

These are Pandas functions used to understand and explore a dataset.

1. `df.head()`

- Displays the first 5 rows of a dataset by default.
- Helps us understand how the data looks.
- We can specify the number of rows.

Example:

```python
df.head()
```

To display the first 10 rows:

```python
df.head(10)
```

2. `df.dtypes`

- Displays the data type of each column.
- Helps identify numerical and categorical columns.
- Helps detect incorrect data types.

Example:

```python
df.dtypes
```

Output:

text

```text
Name       object
Age         int64
Salary    float64
Gender     object
```

3. `df.describe()`

- Provides statistical information about numerical columns.
- Helps understand the distribution of numerical data.

Example:

```python
df.describe()
```

It displays:

- Count: Number of non-missing values.
- Mean: Average value.
- Std: Standard deviation.
- Min: Minimum value.
- 25%: First quartile.
- 50%: Median.
- 75%: Third quartile.
- Max: Maximum value.

In short:

- `df.head()` → Displays sample rows.
- `df.dtypes` → Displays column data types.
- `df.describe()` → Displays statistical summary.
