# NumPy Arrays: Indexing, Vectorization, and Numerical Operations

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Explain why NumPy arrays run dramatically faster than plain Python lists for numerical work.
- Create and inspect arrays using `np.array()`, `np.zeros()`, `np.arange()`, and `np.linspace()`.
- Apply indexing, slicing, boolean masking, element-wise operations, and broadcasting to pull out and transform data.
- Reshape arrays and identify scalars, vectors, matrices, and higher-dimensional arrays by their shape.

## 2. Detailed Explanation

### Why NumPy matters: the speed motivation

**NumPy** (Numerical Python) is a library built for fast numerical computation — matrix operations, large-scale numerical solving, and vectorized math. Machine learning work is fundamentally built on matrices and matrix products, and doing that computation efficiently needs more than plain Python data structures. NumPy's internal implementation is written in C/C++, which is why its operations run dramatically faster than equivalent pure-Python code. Libraries built on top of NumPy, such as pandas, and domains like computer vision (where an image is represented as a numeric array), inherit this speed advantage because they sit on the NumPy foundation.

To see this speed gap directly, imagine building a plain Python list of roughly a million numbers (using `range`) and squaring every element with a list comprehension, timing the loop with the `time` module. Then repeat the same squaring operation using a NumPy array instead of a list:

```python
import time
import numpy as np

# Python list approach
data_list = list(range(10**6))
start = time.time()
result_list = [x * 2 for x in data_list]
end = time.time()
print(end - start)

# NumPy array approach
data_array = np.array(data_list)
start = time.time()
result_array = data_array * 2
end = time.time()
print(end - start)
```

At around a million elements, the plain Python list loop took roughly 2 seconds, while the NumPy array version finished in roughly 0.03 seconds — about 65 times faster. Push the array size up toward ten million elements, and the Python-list version's time grows to roughly 3.17 seconds, while the NumPy version still finishes in a few hundredths of a second (around 0.01–0.02 seconds). This pushes the speedup into the range of roughly 150x to 300x. The bigger the dataset and the more numerically intensive the operation, the bigger NumPy's advantage over raw Python loops becomes.

This speed advantage comes from **vectorization**: the ability to apply an operation to every element of an array at once, at compiled-C speed, without an explicit Python-level loop. The operational takeaway: NumPy is fast because it is vectorized, which is why it's the default choice for numerical work in machine learning and linear algebra.

### NumPy arrays vs Python lists

This is the fundamental structural distinction between the two data structures:

- A **Python list** can hold any mix of data types in the same list (numbers, floats, strings together) since each element is really a separate object. Because of this, list elements are **scattered** in memory rather than stored back-to-back — each element is allocated wherever memory happens to be free, and the list itself stores pointers to those scattered locations.
- A **NumPy array** enforces a **single, homogeneous data type** for every element. Because every element is the same fixed-size type, NumPy can store all the elements in one **contiguous block of memory** — laid out back-to-back in fixed-width slots such as 32-bit or 64-bit chunks. This contiguous layout is exactly what makes vectorized, C-level operations possible and fast.

The standard import convention used throughout NumPy code is `import numpy as np` — `np` is the short alias everyone uses.

### Creating and inspecting arrays

A basic 1D array is created with `np.array()`, passed a Python list:

```python
import numpy as np

A = np.array([10, 20, 30, 40])
print(type(A))    # <class 'numpy.ndarray'>
print(A.dtype)     # int64
print(A.shape)     # (4,)
print(A.ndim)      # 1
```

- `type(A)` returns `numpy.ndarray` ("N-dimensional array"), the core NumPy data structure.
- `A.dtype` reports the single data type shared by every element (here, all elements are `int64`).
- `A.shape` reports a tuple describing the size along each dimension — number of rows and columns. A 1D array of 4 elements has shape `(4,)`.
- `A.ndim` reports the number of dimensions (axes): 1 for a simple 1D array, 2 for a table-like row/column matrix.

A 2D array is created by passing a list of lists, where each inner list becomes one row:

```python
M = np.array([
    [10, 20, 30, 40],
    [10, 20, 30, 40],
    [10, 20, 30, 40],
])
print(M.shape)   # (3, 4) -> 3 rows, 4 columns
print(M.ndim)    # 2
```

`shape` for a 2D array reads as `(rows, columns)` — a 3-row, 4-column table has shape `(3, 4)`.

**Attribute vs. method — a common bug.** `shape`, `dtype`, and `ndim` are **attributes**: plain properties accessed without parentheses (`A.shape`, not `A.shape()`). Calling an attribute like a function — `A.shape()` — raises `TypeError: 'tuple' object is not callable`, because `A.shape` is already a tuple value, not something callable. By contrast, `sum()` is a **method** and must be called with parentheses (`A.sum()`), because a method is a piece of behavior that can optionally take arguments and needs to be invoked to run.

**Watch out for:** confusing attributes and methods — calling an attribute like `A.shape()` or forgetting to call a method — is one of the most common early debugging mistakes with NumPy.

### Type coercion: NumPy enforces one dtype per array

Because a NumPy array can only hold one data type, mixing types when constructing an array triggers automatic upcasting so every element ends up the same type:

- Mixing integers and floats in the same array (e.g., `[10, 20.8, 30, 40]`) upcasts every element to `float`.
- Mixing numbers and strings in the same array (e.g., `[10, 20, "30", 40]`) casts every element to `string`.

This coercion is silent — the array will not raise an error when types are mixed, it just quietly forces everything into a single common type. That can surprise you if you weren't expecting it, so it's worth remembering as a nuance rather than a bug.

### Array creation functions: `zeros`, `arange`, `linspace`

Three dedicated helpers build arrays without typing out every value by hand.

`np.zeros(shape)` creates an array of the given shape filled entirely with zeros:

```python
A = np.zeros((2, 3))
print(A)
# [[0. 0. 0.]
#  [0. 0. 0.]]
print(A.shape)   # (2, 3)
```

By default `np.zeros` fills with `float` zeros (`0.`), not integers, because `dtype` is an optional parameter and NumPy picks a sensible default (float) when it's omitted. Passing `dtype` explicitly controls the fill type:

```python
B = np.zeros((2, 3), dtype=int)     # filled with integer 0
C = np.zeros((2, 3), dtype=str)     # filled with empty strings, NOT the string "0"
D = np.zeros((2, 3), dtype=bool)    # filled with False
```

**Watch out for:** `dtype=str` does not produce the string `"0"` in each cell — it produces **empty strings**, which is easy to misread as "nothing happened." And `dtype=bool` fills every cell with `False`, because the integer `0` is treated as `False` in a boolean context.

`np.arange(start, stop, step)` behaves like Python's built-in `range()`, but returns a NumPy array instead of a range object. The stop value is exclusive:

```python
seq = np.arange(0, 10, 2)
print(seq)   # [0 2 4 6 8]
```

`np.linspace(start, stop, num)` generates `num` evenly spaced numbers between `start` and `stop`, inclusive of both endpoints — unlike `arange`, where the stop is exclusive:

```python
lin = np.linspace(0, 100, 5)
print(lin)   # [0. 25. 50. 75. 100.]
```

Here, 5 numbers are generated between 0 and 100, with constant spacing (25 in this example) between consecutive values — hence "linear spacing."

### Aggregation and the `axis` parameter

`sum()` is a method (called with parentheses) that adds up elements of an array. Picture a "sales" array — a table of sales figures across multiple rows and columns, a 3-row, 4-column `int64` matrix with `ndim=2`:

```python
sales = np.array([
    [110, 142, 152, 158],
    [98, 110, 105, 120],
    [121, 145, 152, 160],
])

sales.sum()          # total of every element
sales.sum(axis=0)    # one value per column (rows collapsed)
sales.sum(axis=1)    # one value per row (columns collapsed)
```

Calling `sales.sum()` with no argument adds every element in the entire array into a single total. Passing the `axis` parameter controls which direction is collapsed:

- `axis=0` collapses the **rows**, producing one sum **per column** (adds values going down each column).
- `axis=1` collapses the **columns**, producing one sum **per row** (adds values going across each row).

The resulting shape after an `axis` sum drops one dimension. Summing across `axis=0` on a `(3, 4)` array yields a `(4,)` result (one number per column), and summing across `axis=1` yields a `(3,)` result (one number per row).

A related aggregation function, `np.argmax()`, returns the **index position** of the maximum value in an array — not the maximum value itself.

### Indexing and slicing

**1D indexing** follows the same rules as Python list indexing:

```python
A = np.array([10, 20, 30, 40])
A[0]     # 10  (first element)
A[-1]    # 40  (last element, negative indexing counts from the end)
A[1:4]   # [20, 30, 40]  (start index included, stop index excluded)
A[3:]    # [40]  (from index 3 to the end)
A[-3:]   # elements from the third-to-last onward
A[::2]   # every second element, starting at index 0
```

**2D indexing** is where confusion is most common. Work through a 3x3 matrix carefully:

```python
M = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
```

| Expression    | Meaning                                  | Result             |
| ------------- | ---------------------------------------- | ------------------ |
| `M[1, 2]`     | row index 1, column index 2              | `6`                |
| `M[0, :]`     | row 0, all columns                       | `[1, 2, 3]`        |
| `M[:, 0]`     | all rows, column 0                       | `[1, 4, 7]`        |
| `M[0:2, 1:3]` | rows 0–1, columns 1–2 (sub-matrix slice) | `[[2, 3], [5, 6]]` |

The recurring mental model: the first index/slice always addresses **rows**, the second always addresses **columns**. Rows are read horizontally; columns are read vertically.

**Watch out for:** swapping rows and columns is a very common mix-up in 2D indexing — fix the row-then-column order early.

### Boolean indexing (masking)

**Boolean indexing** lets you filter an array using a condition, producing a same-shaped array of `True`/`False` values (a "mask"), then uses that mask to pull out only the matching elements.

```python
temps = np.array([28, 31, 30, 20, 40, 38, 41])

mask = temps > 35        # array of True/False, one per element
hot = temps[temps > 35]  # only the elements where the condition is True
print(hot)
```

Applying the condition directly inside the square brackets (`temps[temps > 35]`) filters the array down to only the values that satisfy the condition — here, only temperatures greater than 35.

### Element-wise operations

Arithmetic and comparison operators on NumPy arrays apply **element-wise** — a fundamental difference from Python lists, where `+` concatenates lists together instead of adding corresponding elements.

```python
A = np.array([1, 2, 3, 4])
B = np.array([10, 20, 30, 40])

A + B          # [11, 22, 33, 44]  -> element-wise addition
A * 2          # [2, 4, 6, 8]      -> scalar multiplication applied to every element
A > 2          # [False, False, True, True] -> element-wise comparison
np.sqrt(A)     # element-wise square root of every element
```

### Broadcasting

**Broadcasting** is NumPy's rule set for applying operations between arrays of different (but compatible) shapes without manually looping.

- **Scalar + array**: adding a single number to an array adds that number to every element (`A + 10` adds 10 to every element of `A`).
- **Vector + matrix (row-wise broadcasting)**: adding a 1D array (a "row" of values) to a 2D matrix adds that row to every row of the matrix. This works as long as the row's length matches the matrix's number of columns.

```python
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
bonus_row = np.array([10, 20, 30])

matrix + bonus_row
# each row of `matrix` gets `bonus_row` added to it element-wise
```

- **Column vector + row vector broadcasting**: a column-shaped array (e.g., shape `(3, 1)`) added to a row-shaped array (e.g., shape `(1, 4)`) produces a full matrix result of shape `(3, 4)`. Every combination of "column vector element + row vector element" fills one cell of the output. For example, a `(3, 1)` array of `[10, 20, 30]` added to a `(1, 4)` array produces the row vector added to each of the three column values in turn. This is the mechanism NumPy uses to build a full matrix out of two 1D vectors.

Trying to build an array out of rows of different lengths (a "ragged" or "jagged" list of lists) raises an error, because NumPy arrays require every row to have the same shape:

```python
np.array([[1, 2, 3], [4, 5]])
# ValueError: setting an array element with a sequence.
# The requested array has an inhomogeneous shape after 1 dimensions.
```

This reinforces that a NumPy array is a strict rectangular (or higher-dimensional cuboid) structure — every row must have the same number of columns.

Here's how broadcasting scales from a scalar all the way up to a full matrix combination:

```mermaid

flowchart TD
    A["Scalar + array<br/>A + 10"]
    B["Vector + matrix<br/>row added to every row"]
    C["Column vector (3,1) + row vector (1,4)<br/>every pairwise combination fills one cell"]
    D["Full (3,4) matrix result"]

    A --> B
    B --> C
    C --> D

    style A fill:#242424,stroke:#b58aff,color:#ffffff
    style B fill:#242424,stroke:#b58aff,color:#ffffff
    style C fill:#242424,stroke:#b58aff,color:#ffffff
    style D fill:#242424,stroke:#b58aff,color:#ffffff
    linkStyle default stroke:#ffffff,stroke-width:2px

```

### Reshaping and flattening

`reshape()` changes the shape of an array without changing its data or its total element count:

```python
A = np.arange(12)          # [0, 1, 2, ..., 11]
B = A.reshape(3, 4)        # reorganizes the 12 values into a 3-row, 4-column matrix
```

`flatten()` does the reverse — it collapses a multi-dimensional array back down into a single 1D array:

```python
flat = B.flatten()
```

### Key terminology: scalar, vector, matrix, and beyond

A handful of terms describe arrays by their number of dimensions:

- **Scalar**: a single number (no dimensions) — e.g., the constant `3`.
- **Vector**: a one-dimensional (1D) array — e.g., `[10, 20, 30, 40]`, shape `(4,)`.
- **Matrix**: a two-dimensional (2D) array arranged in rows and columns, like a table — e.g., a `(3, 4)` shaped array with 3 rows and 4 columns.
- **`ndarray`**: the core NumPy data structure ("N-dimensional array") returned by `np.array()` and every other NumPy array-creation function.
- **3D arrays**: arrays with a third dimension beyond rows and columns (e.g., a `3x3x3` array), conceptually analogous to adding a z-axis to the x-axis/y-axis of a 2D matrix. 3D and higher-dimensional arrays follow the same indexing and shape principles as 1D and 2D arrays.

Tying it all together, **vectorization** is NumPy's built-in mechanism for running an operation across an entire array at once, at compiled-C speed, instead of looping element-by-element in Python. This is the underlying reason NumPy arrays outperform Python lists on numerical work.

## 3. Key Takeaways

- NumPy is fast because arrays are stored in one contiguous block of memory with a single homogeneous dtype. This layout enables vectorization — applying an operation to every element at compiled-C speed instead of looping in Python.
- `np.array()` creates arrays, and `dtype`, `shape`, and `ndim` are attributes (no parentheses), while `sum()` is a method (parentheses required) — mixing these up is a very common early bug.
- Mixing types inside `np.array()` silently upcasts everything to a single common type (int to float, or anything to string) rather than raising an error.
- Indexing follows a rows-then-columns order in 2D (`M[row, column]`), boolean masks filter by condition (`array[array > value]`), and arithmetic operators apply element-wise rather than concatenating like Python lists do.
- Broadcasting lets you combine arrays of different but compatible shapes — scalar-to-array, vector-to-matrix, or column-vector-to-row-vector — without writing an explicit loop. Every row in an array must still have the same length, or NumPy raises a shape error.

**Mental model:** picture a NumPy array as a neatly packed row of identical-sized boxes sitting right next to each other in memory. A Python list, by contrast, is a scattering of separate boxes connected only by a chain of pointers. That tight packing is exactly what lets NumPy process every box at once instead of visiting them one by one.
