### Introduction to Pandas and Data Frame Operations

## Overview

This lecture provides a comprehensive introduction to Pandas, a Python library for data manipulation and analysis. The session covers essential concepts including importing data from CSV files, exploring data frame structures, filtering and sorting data, and understanding different data selection methods.

## Key Topics Covered

### **1. Introduction to Pandas**

- **Purpose**: Pandas is used for handling files and performing data preprocessing before applying machine learning models
- **Data Format**: Works primarily with CSV (Comma Separated Values) files containing structured data
- **Installation**: Import as `import pandas as pd` for convenient access

### **2. Reading CSV Files**

- **Basic Syntax**: `df = pd.read_csv('file_path')`
- **File Path**: For Collab notebooks, use `/content/filename.csv`
- **Output**: Creates a data frame object that stores data in tabular format (rows and columns)

### **3. Understanding Data Frames**

A data frame is a two-dimensional data structure with:

- **Columns**: Horizontal labels representing different features/attributes
- **Rows**: Horizontal entries with index numbers starting from 0
- **Structure**: Similar to spreadsheets with organized rows and columns

### **4. Exploring Data Frame Properties**

- **`df.head()`**: Displays first 5 rows; accepts parameter for custom number of rows
- **`df.tail()`**: Displays last 5 rows from bottom in original order
- **`df.shape`**: Returns tuple showing (number of rows, number of columns)
- **`df.columns`**: Lists all column names as an index object; can convert to list using `df.columns.tolist()`
- **`df.dtypes`**: Shows data type of each column (int64, object, datetime64, etc.)
- **`df.index`**: Displays row indices starting from 0 with specified step values

### **5. Data Types**

- **int64**: Integer values
- **object**: Mixed data types (strings, mixed content)
- **datetime64**: Date and time values
- Conversion possible using `pd.read_csv(..., parse_dates=['column_name'])`

### **6. Creating Data Frames from Dictionaries**

```
data = {'name': ['value1', 'value2'], 'age': [value1, value2]}
df = pd.DataFrame(data)
```

- Dictionary keys become column names
- Dictionary values become data rows
- Automatically converts to appropriate data frame structure

### **7. Column and Row Access**

**Single Column Access**:

- `df.column_name` or `df['column_name']` returns a Pandas Series
- Series is a one-dimensional data structure

**Multiple Columns Access**:

- Use list notation: `df[['column1', 'column2']]` returns data frame with selected columns

### **8. Data Exploration Methods**

- **`df.info()`**: Provides comprehensive information about data frame including column names, non-null counts, data types, and memory usage
- **`df.describe()`**: Generates descriptive statistics including count, mean, standard deviation, minimum, quartiles (25%, 50%, 75%), and maximum values
- **`Series.describe()`**: Works on individual columns to show statistical summary

### **9. Identifying Null Values**

- **`df.isnull()`**: Returns boolean mask indicating null/NaN (Not a Number) positions
- **`df.isnull().sum()`**: Counts total null values in each column
- **True** indicates null value; **False** indicates non-null value

### **10. Filtering Data**

**Single Condition Filtering**:

- `df[df['column'] > value]`: Creates boolean mask and returns matching rows
- `df[df['column'] == 'value']`: Filters for exact matches

**Multiple Conditions**:

- **AND operator** (`&`): `df[(df['column1'] == value1) & (df['column2'] == value2)]`
- **OR operator** (`|`): `df[(df['column1'] == value1) | (df['column2'] == value2)]`
- **NOT operator** (`~`): `~df['column'].isin([values])` to exclude values

**Using `isin()` Method**:

- `df[df['column'].isin([value1, value2])]`: Filters rows where column matches any value in the list

### **11. Data Selection Methods: loc vs iloc**

**`loc` (Label-Based Selection)**:

- Uses index labels and column names
- Inclusive of both start and end indices
- Syntax: `df.loc[row_index, 'column_name']`
- Example: `df.loc[0:3, 'salary']` includes rows 0, 1, 2, 3

**`iloc` (Position-Based Selection)**:

- Uses integer positions (0-based indexing)
- Exclusive of end index
- Syntax: `df.iloc[0:3, 1:3]` returns rows 0, 1, 2 and columns at positions 1, 2
- Cannot use column names; must use numerical positions

**Key Differences**:

- `loc`: Works with index labels and column names
- `iloc`: Works with integer positions only

### **12. Sorting Data**

- **`df.sort_values(by='column_name')`**: Sorts data frame by specified column in ascending order
- **`df.sort_values(by='column_name', ascending=False)`**: Sorts in descending order
- Returns sorted data frame; does not modify original unless `inplace=True` is specified

### **13. CSV Parameters in read_csv()**

- **`sep='separator'`**: Specifies column separator (default is comma)
  - `' '` for tab-separated values
  - `';'` for semicolon-separated values
  - `'|'` for pipe-separated values

- **`usecols=['col1', 'col2']`**: Reads only specified columns, improving efficiency
- **`dtype={'column': 'type'}`**: Specifies data types for columns during reading
- **`parse_dates=['column_name']`**: Converts specified columns to datetime format automatically

### **14. Additional Operations**

- **Modifying Values**: `df.loc[index, 'column'] = new_value` to update specific cell values
- **Converting Index to List**: `df.columns.tolist()` converts column index to proper Python list
- **Reset Index**: `df.reset_index()` recreates index as 0, 1, 2, 3...

---

## Summary

Pandas is an essential library for data handling and preprocessing. Understanding data frame structure, column/row access methods, filtering, and sorting techniques forms the foundation for effective data analysis before applying machine learning models. The distinction between label-based (`loc`) and position-based (`iloc`) selection is crucial for accurate data manipulation.

Show less
