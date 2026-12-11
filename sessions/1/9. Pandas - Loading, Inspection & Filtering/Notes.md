# Pandas: Loading, Inspection & Filtering

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Load real-world data from a CSV file into a pandas DataFrame.
- Inspect a DataFrame's shape, columns, data types, and missing values.
- Distinguish a pandas Series from a DataFrame and pull out the columns you need.
- Filter rows using single conditions, combined conditions, `isin()`, and label- or position-based selection with `loc`/`iloc`.

## 2. Detailed Explanation

### Why pandas, and getting it set up

Real-world data rarely arrives as a list or dictionary typed directly into Python — it usually lives in a file that needs to be read, inspected, cleaned, and processed. A common example is a **CSV** file (comma-separated values), where each value in a row is separated by a comma. **Pandas** is a library built to read and process files like this.

This kind of file handling sits at the center of real-world data work: before training a machine learning model, data typically needs preprocessing (loading, inspecting, cleaning, filtering), and after training, results often need postprocessing. Three skills form the core of working with any new dataset in pandas: loading it in, inspecting its structure and contents, and filtering it down to the rows that matter.

Pandas is imported using the conventional short alias `pd`, the same way NumPy is conventionally imported as `np`:

```python
# standard import convention for pandas
import pandas as pd
```

Once imported, every pandas function or class is accessed through the `pd` alias — for example, `pd.read_csv(...)`.

### Loading data from a CSV file

A CSV file is loaded into a pandas **DataFrame** — a table-like structure with rows and columns — using `read_csv()`. In Google Colab, the file first needs to be uploaded into the notebook's session storage: the folder icon in the sidebar → upload → select the file. Its path can then be copied, typically in the form `/content/<filename>.csv`.

```python
import pandas as pd

# load a CSV file into a DataFrame using its path in Colab's session storage
df = pd.read_csv('/content/employees.csv')
```

The variable name holding the result (`df`) is arbitrary — `df1`, `data`, or `emp` would work just as well. `df` is simply a common short form for "DataFrame." Checking the type of the loaded object confirms it is a pandas DataFrame:

```python
type(df)
# pandas.core.frame.DataFrame
```

The example dataset used throughout, `employees.csv`, has 6 columns — Employee ID, Name, Department, Salary, Joining Date, and City — and 7 rows of employee records (Employee ID 101 through 107).

### Inspecting a DataFrame

A DataFrame is organized in memory with a name for every column and an **index** (a row label) for every row. The following methods and attributes are the basic tools for exploring a newly loaded DataFrame — together they form basic exploratory data analysis (EDA), letting you understand what's in a dataset before working with it further.

| Tool         | What it returns                                                                                    |
| ------------ | -------------------------------------------------------------------------------------------------- |
| `df.head()`  | First 5 rows by default; `df.head(2)` returns 2 rows instead.                                      |
| `df.tail()`  | Last 5 rows by default, in original order (not reversed); `df.tail(3)` changes the count.          |
| `df.shape`   | A tuple `(number_of_rows, number_of_columns)` — `(7, 6)` for the employees dataset.                |
| `df.columns` | Column names as an Index object; `.tolist()` converts it to a plain Python list.                   |
| `df.dtypes`  | The data type of every column. `object` generally means strings or mixed types.                    |
| `df.index`   | The row index range, described by start, stop, and step (e.g. 0, 7, 1).                            |
| `df.T`       | The transpose — flips the DataFrame so rows become columns and vice versa.                         |
| `df.info()`  | An overview of the whole DataFrame: columns, non-null counts per column, dtypes, and memory usage. |

In the employees dataset, Employee ID is read as `int64`, while Name, Department, Salary, Joining Date, and City are initially read as `object`.

```python
df.head()            # first 5 rows
df.shape              # (7, 6)
df.columns.tolist()   # column names as a plain list
df.dtypes             # data type per column
df.info()             # columns, non-null counts, dtypes, memory usage
```

### Series vs DataFrame: accessing columns

A DataFrame holds multiple columns. Selecting a single column out of it — for example `df['Salary']` — returns a different, one-dimensional object called a pandas **Series**, not a DataFrame. Attribute-style dot access, `df.Salary`, behaves the same way.

Selecting more than one column at once requires passing a _list_ of column names inside the square brackets (double brackets), and the result stays a DataFrame:

```python
df['Salary']            # a single column -> pandas Series
df.Salary                # equivalent dot-notation access -> pandas Series
type(df['Salary'])       # pandas.core.series.Series

df[['Name', 'Salary']]   # multiple columns (list of names) -> still a DataFrame
```

**Watch out for:** a single set of brackets with one column name gives a Series; a list inside the brackets — even a list of one name — gives back a DataFrame.

### Descriptive statistics

Numeric Series support statistical methods directly. `.mean()` returns the average of the values, and `.describe()` returns a fuller summary: count, mean, standard deviation (`std`), minimum, the 25th percentile, the 50th percentile (median), the 75th percentile, and the maximum. These same methods also work on whole numeric or datetime columns of a DataFrame, not just on isolated Series.

### Building a DataFrame from a dictionary

A DataFrame can also be built directly from a Python dictionary, without reading any file. Each dictionary key becomes a column name, and each corresponding value (a list) becomes the data in that column:

```python
data = {
    'name': ['Prince', 'Gaurav', 'Anuj', ...],
    'age': [27, 24, 22, 32],
    'address': ['Delhi', 'Kanpur', ..., 'Kanpur']
}

df2 = pd.DataFrame(data)
type(df2)      # pandas.core.frame.DataFrame
df2.shape      # (4, 3)
df2.columns    # name, age, address
```

The same exploration tools apply here: `df2.head()`, `df2.tail()`, `df2.dtypes` (name: object, age: int64, address: object), and `df2.index`.

Assigning a column to a variable stores the resulting Series for reuse, so repeated operations don't need to re-select the column each time:

```python
ages = df2['age']       # or df2.age
type(ages)               # pandas Series
ages.shape                # (4,)
ages.mean()                # 26.25
ages.describe()
# count 4, mean 26.25, std 4.35, min 22, 50% (median) 25.5, 75% 28.25, max 32
```

Whether to assign a result to a variable is a matter of convenience: if a value or Series will be reused multiple times, assigning it saves repeating the same selection expression. If it's used only once, assignment is optional.

### Advanced options in `read_csv()`

`read_csv()` accepts several parameters beyond just the file path, letting you control exactly how a file gets loaded:

- **`sep`** — the separator/delimiter character. The default is a comma (`,`); files may instead use a tab (`sep=' '`), a pipe, a semicolon, or another character.
- **`usecols`** — a list of column names to load when only a subset is needed, e.g. `usecols=['Name', 'Salary']` loads just those two columns.
- **`dtype`** — a dictionary mapping a column name to the data type it should be read as. By default `read_csv()` infers Employee ID as `int64`, but since an ID is an identifier rather than a value for arithmetic, it can be forced to text with `dtype={'Employee ID': str}`. After this, `df.dtypes` shows Employee ID as `object` instead of `int64`.
- **`parse_dates`** — a list of column names to parse as dates instead of plain text. `parse_dates=['Joining Date']` converts that column from `object` to `datetime64` — this is effectively typecasting a string column into a date type. Once parsed, `.describe()` on the date column produces distribution statistics (count, min, max, and quartile dates) just like it would for a numeric column.

```python
# tab-separated file
df4 = pd.read_csv('/content/employees.csv', sep='	')

# load only specific columns
df3 = pd.read_csv('/content/employees.csv', usecols=['Employee ID', 'Salary'])

# force a column's data type on read
df3 = pd.read_csv('/content/employees.csv', dtype={'Employee ID': str})

# parse a column as a date
df3 = pd.read_csv('/content/employees.csv', parse_dates=['Joining Date'])
df3.dtypes   # Joining Date -> datetime64
```

String operations on text columns use a separate `.str` accessor — a distinct topic from loading and filtering. Other file formats, such as a JSON file that maps naturally onto a list of dictionaries, are read differently from CSV files and need their own handling.

### Detecting missing values

Missing values in pandas are represented as `NaN` ("Not a Number"). They can be identified with `df.isnull()`, which returns a same-shaped DataFrame of `True`/`False` values where `True` marks a missing cell, and `df.isnull().sum()`, which sums those booleans column by column (`True` counts as 1) to produce a count of missing values per column.

```python
df.isnull()           # True/False grid, True = missing value
df.isnull().sum()      # count of missing values, per column
```

In the employees dataset, the Salary column contains one missing (`NaN`) value for one of the records — a real gap that these checks are designed to catch.

### Filtering rows with conditions

Filtering, also called **boolean indexing**, works in two steps. First, build a condition that evaluates to `True` or `False` for every row. Then pass that condition back into the DataFrame's square brackets to keep only the rows where it is `True`.

```python
# rows where age is greater than 30
df2[df2['age'] > 30]

# rows where address equals 'Kanpur'
df2[df2['address'] == 'Kanpur']

# rows where name is NOT equal to 'Gaurav'
df2[df2['name'] != 'Gaurav']
```

`df2['age'] > 30` produces a Series of `True`/`False` values, one per row. Passing that Series back into `df2[...]` returns only the rows where the condition is `True` — in the dictionary-based dataset, this isolates the one record with age 32, whose address is Kanpur.

Multiple conditions can be combined in a single filtering expression, with each individual condition wrapped in parentheses. `&` is logical AND (both conditions must be true); `|` is logical OR (at least one must be true).

```python
# AND: department is HR AND city is Mumbai
df[(df['Department'] == 'HR') & (df['City'] == 'Mumbai')]

# OR: department is HR OR department is Finance
df[(df['Department'] == 'HR') | (df['Department'] == 'Finance')]
```

`isin()` checks whether a column's value is a member of a given list — a shorter way to express what would otherwise require chaining several OR conditions. The tilde (`~`) negates a condition, flipping every `True` to `False` and vice versa; applied to `isin()`, it selects the rows that do _not_ match:

```python
# equivalent to chaining department == 'HR' OR department == 'Finance'
df[df['Department'].isin(['HR', 'Finance'])]

# rows whose department is NOT in the HR/Finance list
df[~df['Department'].isin(['HR', 'Finance'])]
```

**Watch out for:** forgetting the parentheses around each condition when combining with `&` or `|` — every individual condition must be wrapped in its own parentheses.

### Selecting data with `loc` and `iloc`

Pandas provides two related but distinct ways to select rows and columns:

- **`df.loc[]`** — **label-based** selection, using row **index labels** and **column names**. Slices with `loc` are **inclusive** of the end label — `df.loc[0:3]` includes the row labeled `3`.
- **`df.iloc[]`** — **integer-position-based** selection, using **0-based numeric positions** regardless of the actual labels. Slices with `iloc` are **exclusive** of the end position, following standard Python slicing — `df.iloc[0:3]` returns positions 0, 1, and 2, and excludes position 3.

```python
df.loc[0]              # row with index label 0, returned as a Series
df.loc[2, 'Salary']     # cell at index label 2, column 'Salary'
df.loc[0:3]              # rows labeled 0 through 3, inclusive

df.iloc[0]               # row at position 0
df.iloc[0:3]              # positions 0, 1, 2 (position 3 excluded)
df.iloc[0:3, 1:3]         # rows at positions 0-2 AND columns at positions 1-2 together
```

Columns cannot be sliced directly with plain bracket slicing the way rows can — `df[1:3]` slices rows, not columns. Selecting specific columns needs `loc` (by column name) or `iloc` (by column position).

Because `loc` can target a specific cell by label, it can also update a value in place:

```python
df.loc[2, 'Salary'] = 999   # overwrite the salary value at index label 2
```

After rows are modified or filtered, the row index labels may no longer run in a clean sequential order; the index can be reset back to sequential numbering with the DataFrame's `reset_index()` method.

**Watch out for:** mixing up `loc` and `iloc` slice endpoints — `loc` includes the end label, `iloc` excludes it, so the same-looking slice can return a different row count.

### Sorting data

`sort_values()` sorts a DataFrame by the values in a given column:

```python
df2.sort_values('age', ascending=False)
```

`ascending=False` sorts in descending order (largest values first); the default is ascending order. Sorting `df2` by age in descending order places the age-32 record at the top, followed by 27, 24, then 22.

    The diagram below ties the three core skills together — the same overall progression applies to any new dataset:

```mermaid
flowchart TD
    A["1. Load Data<br/>pd.read_csv() / pd.DataFrame()"] --> B["2. Inspect Data<br/>head(), tail(), shape, dtypes, info(), isnull().sum()"]
    B --> C["3. Filter & Select"]

    C --> C1["Boolean Conditions<br/>==, !=, & (AND), | (OR), isin(), ~"]
    C --> C2["Label Selection: df.loc[]<br/>(Inclusive of end label, updates in place)"]
    C --> C3["Position Selection: df.iloc[]<br/>(Exclusive of end position)"]

    C1 & C2 & C3 --> D["4. Clean & Sort<br/>reset_index(), sort_values(ascending=False)"]
    D --> E["Sorted, Filtered DataFrame Ready for Use"]

```

## 3. Key Takeaways

- **Loading** brings raw data from a file (`pd.read_csv()`) or a dictionary (`pd.DataFrame(data)`) into a DataFrame; `read_csv()` options like `sep`, `usecols`, `dtype`, and `parse_dates` control exactly how that data comes in.
- **Inspecting** with `head()`, `tail()`, `shape`, `columns`, `dtypes`, `index`, `describe()`, and `info()` shows what a dataset contains and where values are missing (`isnull().sum()`).
- Selecting one column returns a Series; selecting a list of columns keeps the result a DataFrame — knowing which one you have determines what methods are available.
- **Filtering** narrows a DataFrame to the rows a task actually needs, using single conditions, `&`/`|` combinations, `isin()` with negation (`~`), or `loc`/`iloc` selection by label or position.
- `loc` is label-based and inclusive of its end point; `iloc` is position-based and exclusive of its end point — the same slice syntax means something different in each.

**Mental model:** think of a pandas DataFrame as a spreadsheet loaded into Python — load the sheet in, look it over to see what's there and what's missing, then narrow it down to just the rows you need for the task at hand.
