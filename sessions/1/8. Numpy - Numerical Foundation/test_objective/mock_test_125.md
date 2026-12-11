### 1. Question

Which statement best defines a NumPy array (`ndarray`) in contrast to a native Python list?

- [ ] **A.** A dynamic, heterogeneous container that stores scattered pointers to Python objects of any type.
- [ ] **B.** A fixed-size, homogeneous container storing elements of a single data type in a contiguous block of memory.
- [ ] **C.** A linked-list structure optimized for inserting and deleting mixed-type elements at arbitrary positions.
- [ ] **D.** An immutable dictionary-like hash table designed exclusively for string keys and numeric values.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This describes a Python list, which stores pointers to scattered objects of mixed types in memory.
- **Option B (Correct):** A NumPy array enforces one homogeneous data type, has a fixed size at creation, and stores elements back-to-back in contiguous memory for fast C-level math.
- **Option C (Incorrect):** NumPy arrays are not linked lists and are not designed for dynamic mixed-type insertions or deletions.
- **Option D (Incorrect):** NumPy arrays are index-based N-dimensional grids (and are mutable in their element values), not dictionary hash tables.

</details>

---

### 2. Question

Which of the following statements accurately contrast NumPy arrays with native Python lists? (Select every correct statement.)

- [ ] **A.** Python lists store scattered object references in memory, whereas NumPy arrays store elements in a contiguous memory block.
- [ ] **B.** NumPy arrays require every element to share the same data type, whereas Python lists can mix integers, strings, and booleans freely.
- [ ] **C.** NumPy arrays are fixed in size at creation, whereas Python lists can grow and shrink dynamically.
- [ ] **D.** For arithmetic across millions of numbers, Python lists are faster because they avoid fixed-width slot constraints.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Contiguous memory layout vs. scattered pointers is the primary structural distinction between NumPy arrays and Python lists.
- **Option B (Correct):** NumPy enforces homogeneity (one `dtype` per array), while Python lists allow heterogeneous elements.
- **Option C (Correct):** NumPy arrays have fixed size upon creation; Python lists support dynamic resizing via `.append()` and `.pop()`.
- **Option D (Incorrect):** Fixed-width homogeneous slots actually enable NumPy to run 10–300× faster than Python lists by delegating operations to compiled C routines.

</details>

---

### 3. Question

Why does a 1-million-element `float64` NumPy array consume roughly 8 MB of memory while an equivalent Python list of floats consumes roughly 224 MB (or ~28 bytes per element plus pointer overhead)?

- [ ] **A.** NumPy compresses floating-point numbers into 1-bit flags automatically when arrays exceed 1,000 elements.
- [ ] **B.** NumPy stores raw 8-byte `float64` values back-to-back without per-element Python object headers or scattered pointer overhead.
- [ ] **C.** Python lists duplicate every element three times to support negative indexing.
- [ ] **D.** NumPy stores arrays on disk rather than in RAM until a method like `.sum()` is called.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** NumPy does not compress `float64` values into 1-bit flags; each `float64` still occupies 8 full bytes (64 bits).
- **Option B (Correct):** Each element in a Python list is a separate heap-allocated Python object (~28 bytes each) referenced by a pointer, whereas NumPy packs fixed-width 8-byte values contiguously in memory.
- **Option C (Incorrect):** Negative indexing in Python simply translates indices relative to list length; it does not duplicate elements.
- **Option D (Incorrect):** Standard `np.array` objects reside in RAM, not lazily on disk.

</details>

---

### 4. Question

What does "vectorization" mean in the context of NumPy?

- [ ] **A.** Converting every 2-D matrix into a 1-D row vector before performing any arithmetic.
- [ ] **B.** Expressing an operation over an entire array in a single instruction so NumPy executes it in pre-compiled C/Fortran code without a Python `for` loop.
- [ ] **C.** Running multiple independent Python `for` loops across separate threads in pure Python bytecode.
- [ ] **D.** Translating numeric arrays into SVG graphics for visualization.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Vectorization applies operations across entire arrays of any dimensionality (1-D, 2-D, N-D) without forcing a flatten into 1-D.
- **Option B (Correct):** Vectorization replaces element-by-element Python loops with a single array-level instruction executed in optimized compiled C code.
- **Option C (Incorrect):** Pure Python bytecode loops still incur per-element type-checking overhead; NumPy avoids Python loops altogether.
- **Option D (Incorrect):** Vectorization here refers to numerical array computation, not vector graphics.

</details>

---

### 5. Question

Which of the following are NumPy universal functions (ufuncs) or vectorized element-wise operations? (Select every correct statement.)

- [ ] **A.** `np.sqrt(a)`
- [ ] **B.** `np.sin(a)` and `np.exp(a)`
- [ ] **C.** `a > 5`
- [ ] **D.** `[x * 2 for x in a]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `np.sqrt()` is a NumPy ufunc that computes the square root of every element simultaneously.
- **Option B (Correct):** `np.sin()`, `np.log()`, and `np.exp()` are classic NumPy ufuncs operating element-wise at compiled speed.
- **Option C (Correct):** Array comparison `a > 5` is a vectorized element-wise operation returning a boolean array.
- **Option D (Incorrect):** A Python list comprehension iterates element-by-element in Python bytecode and is not vectorized NumPy execution.

</details>

---

### 6. Question

When you create an array with `a = np.array([10, 20, 30, 40])`, what does `type(a)` return?

- [ ] **A.** `<class 'list'>`
- [ ] **B.** `<class 'numpy.int64'>`
- [ ] **C.** `<class 'numpy.ndarray'>`
- [ ] **D.** `<class 'numpy.vector'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `np.array()` converts the input list into a NumPy array object, not a Python `list`.
- **Option B (Incorrect):** `numpy.int64` is the type of an individual scalar element (`type(a[0])`), not the array container itself.
- **Option C (Correct):** The core N-dimensional array container class in NumPy is `numpy.ndarray`.
- **Option D (Incorrect):** There is no `numpy.vector` class; 1-D vectors are also instances of `numpy.ndarray`.

</details>

---

### 7. Question

Which of the following are NumPy array attributes accessed WITHOUT parentheses, rather than methods? (Select every correct statement.)

- [ ] **A.** `arr.shape`
- [ ] **B.** `arr.dtype`
- [ ] **C.** `arr.ndim`
- [ ] **D.** `arr.sum`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.shape` is an attribute storing a tuple of dimension sizes.
- **Option B (Correct):** `.dtype` is an attribute storing the array's homogeneous data type object.
- **Option C (Correct):** `.ndim` is an attribute storing the integer number of axes (dimensions).
- **Option D (Incorrect):** `.sum()` is a method (behavior) and must be invoked with parentheses (`arr.sum()`).

</details>

---

### 8. Question

What happens when a developer mistakenly runs `a.shape()` with parentheses on a NumPy array `a`?

- [ ] **A.** It returns the shape tuple identically to `a.shape`.
- [ ] **B.** It returns the total number of elements in `a`.
- [ ] **C.** It raises `TypeError: 'tuple' object is not callable`.
- [ ] **D.** It reshapes `a` into a 1-D array in place.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Because `a.shape` evaluates to a `tuple`, appending `()` attempts to call that tuple as a function.
- **Option B (Incorrect):** Total element count is given by `a.size`, not `a.shape()`.
- **Option C (Correct):** Calling a tuple attribute raises `TypeError: 'tuple' object is not callable`.
- **Option D (Incorrect):** Reshaping requires calling the `.reshape()` method with a target shape.

</details>

---

### 9. Question

In machine learning workflows, how are tabular datasets internally represented as 2-D NumPy arrays?

- [ ] **A.** Rows represent features and columns represent data samples.
- [ ] **B.** Rows represent data samples (observations) and columns represent features.
- [ ] **C.** Each sample is stored as a separate 1-D array inside a heterogeneous Python list.
- [ ] **D.** Only target labels are stored in 2-D arrays; features are stored as scalars.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That transposes the standard convention; columns are features and rows are samples.
- **Option B (Correct):** Standard ML libraries (scikit-learn, Pandas, NumPy pipelines) represent tabular datasets as 2-D `(n_samples, n_features)` arrays where rows are samples and columns are features.
- **Option C (Incorrect):** Storing samples in a Python list sacrifices contiguous memory and vectorization.
- **Option D (Incorrect):** Features form the 2-D matrix `(n_samples, n_features)` while target labels are typically 1-D `(n_samples,)`.

</details>

---

### 10. Question

What happens when you execute `a = np.array([10, 20.8, 30, 40])`?

- [ ] **A.** NumPy raises a `TypeError` because integers and floats cannot be mixed.
- [ ] **B.** NumPy truncates `20.8` to `20` so all elements remain `int64`.
- [ ] **C.** NumPy silently upcasts every element to floating-point (`float64`), yielding `[10. 20.8 30. 40.]`.
- [ ] **D.** NumPy creates a mixed-type object array keeping `10` as `int` and `20.8` as `float`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** NumPy does not raise an error when mixing numeric types; it performs silent type coercion.
- **Option B (Incorrect):** NumPy upcasts to preserve precision (`int` -> `float`), rather than truncating floats down to `int`.
- **Option C (Correct):** Because an array holds one dtype, mixing ints and a float automatically upcasts all integers to `float64`.
- **Option D (Incorrect):** Standard numeric mixing promotes to `float64`, not `dtype=object`.

</details>

---

### 11. Question

What happens when you execute `a = np.array([10, "20", 30, 40])`?

- [ ] **A.** NumPy converts `"20"` to integer `20` so all elements become `int64`.
- [ ] **B.** NumPy raises a `ValueError` due to the string `"20"`.
- [ ] **C.** NumPy silently coerces every element into strings (`numpy.str_`), yielding `['10' '20' '30' '40']`.
- [ ] **D.** NumPy removes `"20"` from the array and keeps `[10, 30, 40]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** NumPy never parses string literals into integers during `np.array()` type inference; it upcasts to the most general common type, which is string.
- **Option B (Incorrect):** Mixing strings and numbers silently coerces rather than raising an error.
- **Option C (Correct):** Mixing numbers with a string forces every element in the array to become a string (`type(a[0])` is `numpy.str_`).
- **Option D (Incorrect):** `np.array()` never drops elements from the input sequence.

</details>

---

### 12. Question

Which statements accurately describe `np.zeros((2, 3), dtype=...)` behavior? (Select every correct statement.)

- [ ] **A.** Omitting `dtype` creates a `(2, 3)` array filled with floating-point `0.` values (`float64`).
- [ ] **B.** Passing `dtype=int` creates a `(2, 3)` array filled with integer `0` values.
- [ ] **C.** Passing `dtype=str` fills every cell with the character `"0"`.
- [ ] **D.** Passing `dtype=bool` fills every cell with `False`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `np.zeros()` defaults to `float64`, printing `0.` in each position.
- **Option B (Correct):** Explicitly specifying `dtype=int` produces integer `0` entries.
- **Option C (Incorrect):** Passing `dtype=str` to `np.zeros()` produces empty strings `''`, NOT `"0"`.
- **Option D (Correct):** In a boolean context, `0` maps to `False`, so `np.zeros(..., dtype=bool)` fills the array with `False`.

</details>

---

### 13. Question

How does `np.linspace(start, stop, num)` fundamentally differ from `np.arange(start, stop, step)`?

- [ ] **A.** `linspace` specifies the step size as its third argument and excludes `stop`, while `arange` specifies element count and includes `stop`.
- [ ] **B.** `linspace` specifies the exact number of evenly spaced elements (`num`) and includes `stop` by default, whereas `arange` specifies the `step` increment and excludes `stop`.
- [ ] **C.** `linspace` only generates integers, whereas `arange` only generates floats.
- [ ] **D.** `linspace` returns a 2-D matrix, whereas `arange` returns a Python list.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the behavior of the two functions.
- **Option B (Correct):** `np.arange(0, 10, 2)` steps by `2` and excludes `10` (`[0, 2, 4, 6, 8]`), while `np.linspace(0, 100, 5)` generates `5` evenly spaced floats inclusive of both `0.` and `100.` (`[0., 25., 50., 75., 100.]`).
- **Option C (Incorrect):** `linspace` outputs floats by default; `arange` produces ints when given int arguments (and floats when given float arguments).
- **Option D (Incorrect):** Both return 1-D `numpy.ndarray` objects.

</details>

---

### 14. Question

On a 2-D NumPy array `sales` with shape `(3, 4)` (3 rows, 4 columns), what do `sales.sum(axis=0)` and `sales.sum(axis=1)` compute respectively?

- [ ] **A.** `axis=0` computes one sum per row (shape `(3,)`); `axis=1` computes one sum per column (shape `(4,)`).
- [ ] **B.** `axis=0` collapses rows to compute one sum per column (shape `(4,)`); `axis=1` collapses columns to compute one sum per row (shape `(3,)`).
- [ ] **C.** `axis=0` returns the scalar grand total; `axis=1` returns a `(3, 4)` cumulative sum matrix.
- [ ] **D.** Both return identical `(3, 4)` arrays unless `keepdims=False` is passed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps `axis=0` and `axis=1`.
- **Option B (Correct):** The `axis` parameter specifies the axis to collapse: `axis=0` collapses axis 0 (rows) leaving `(4,)` column sums; `axis=1` collapses axis 1 (columns) leaving `(3,)` row sums.
- **Option C (Incorrect):** Grand total is computed with `sales.sum()` (no `axis` argument).
- **Option D (Incorrect):** `keepdims=False` is already the default, and the two axes collapse different dimensions.

</details>

---

### 15. Question

What does `temps.argmax()` return when called on a 1-D array `temps`?

- [ ] **A.** The highest numeric temperature value in `temps`.
- [ ] **B.** A boolean mask indicating which elements equal the maximum temperature.
- [ ] **C.** The integer index position of the maximum value in `temps`.
- [ ] **D.** The total count of elements strictly greater than the mean temperature.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `temps.max()` returns the maximum value itself; `argmax()` returns where it is located.
- **Option B (Incorrect):** A boolean mask of the maximum would be `temps == temps.max()`.
- **Option C (Correct):** `argmax()` returns the zero-based index position of the maximum element.
- **Option D (Incorrect):** That would be `(temps > temps.mean()).sum()`.

</details>

---

### 16. Question

Which statements accurately describe 2-D NumPy array indexing on a 3×3 matrix `m`? (Select every correct statement.)

- [ ] **A.** The first index/slice always selects rows, and the second always selects columns (`m[row, col]`).
- [ ] **B.** `m[0, :]` returns the entire first row as a 1-D array.
- [ ] **C.** `m[:, 1]` returns the entire second column as a 1-D array.
- [ ] **D.** `m[0:2, 1:]` excludes column index 1 and returns only column index 2.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** NumPy 2-D indexing follows row-then-column order (`m[row, col]`).
- **Option B (Correct):** Fixing row `0` and slicing all columns `:` extracts row 0 as a 1-D array of shape `(3,)`.
- **Option C (Correct):** Slicing all rows `:` and fixing column `1` extracts column 1 as a 1-D array of shape `(3,)`.
- **Option D (Incorrect):** Start index `1` in `1:` is inclusive, so `m[0:2, 1:]` selects rows 0–1 and columns 1–2 (a 2×2 sub-matrix).

</details>

---

### 17. Question

How does boolean indexing (`temps[temps > 35]`) filter data in NumPy, and why is it emphasized as a bridge to Pandas?

- [ ] **A.** It sorts the array in ascending order and slices above 35; Pandas uses it for sorting columns.
- [ ] **B.** The condition `temps > 35` builds a same-shaped `True`/`False` mask, and indexing with it returns only elements at `True` positions; Pandas uses this exact mechanism for DataFrame row filtering.
- [ ] **C.** It modifies `temps` in place by deleting values `<= 35`; Pandas uses it to drop missing columns.
- [ ] **D.** It converts numbers to `1` and `0` binary strings; Pandas uses it for one-hot encoding.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Boolean indexing does not sort elements; it preserves original order for elements where the mask is `True`.
- **Option B (Correct):** Boolean indexing creates a boolean mask array and extracts elements aligned with `True` entries — the exact underlying engine Pandas uses when filtering DataFrames.
- **Option C (Incorrect):** `temps[temps > 35]` returns a new filtered array without mutating `temps`.
- **Option D (Incorrect):** Comparisons yield `bool` arrays (`True`/`False`), not binary strings.

</details>

---

### 18. Question

What is the key behavioral difference between `A + B` and `A * 2` on NumPy arrays versus Python lists?

- [ ] **A.** On NumPy arrays, `+` concatenates arrays and `* 2` repeats elements; on Python lists, both apply element-wise math.
- [ ] **B.** On NumPy arrays, `+` and `* 2` operate element-wise numerically; on Python lists, `+` concatenates lists and `* 2` duplicates the list sequence.
- [ ] **C.** Both Python lists and NumPy arrays perform element-wise addition with `+`, but only NumPy supports `* 2`.
- [ ] **D.** NumPy raises a `TypeError` for `A * 2` unless `np.multiply(A, 2)` is called explicitly.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses Python list and NumPy array behavior.
- **Option B (Correct):** `[1, 2, 3] + [10, 20, 30]` concatenates to `[1, 2, 3, 10, 20, 30]` and `[1, 2, 3] * 2` repeats to `[1, 2, 3, 1, 2, 3]`, whereas NumPy arrays add and multiply element-wise.
- **Option C (Incorrect):** Python lists concatenate with `+` and repeat with `* 2`; neither is element-wise arithmetic.
- **Option D (Incorrect):** Standard operators `+`, `-`, `*`, `/` are overloaded for element-wise vectorized operations on NumPy arrays.

</details>

---

### 19. Question

Which statements accurately describe NumPy's broadcasting rules when combining two arrays of different shapes? (Select every correct statement.)

- [ ] **A.** If two arrays have different numbers of dimensions (`ndim`), the smaller array's shape is padded on the **left** with size-1 dimensions.
- [ ] **B.** Dimensions of size `1` in either array are conceptually stretched to match the corresponding dimension size of the other array.
- [ ] **C.** If a dimension's sizes differ and neither is `1`, NumPy raises a shape mismatch `ValueError`.
- [ ] **D.** If two arrays have different `ndim`, NumPy pads the smaller shape on the **right** with size-1 dimensions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Alignment compares shapes from right to left, padding the lower-dimensional shape on the left with `1`s (e.g., `(4,)` becomes `(1, 4)` when paired with `(3, 4)`).
- **Option B (Correct):** Any dimension of size `1` stretches to match the paired dimension without copying data in memory.
- **Option C (Correct):** Incompatible non-1 dimensions (e.g., `(3, 4)` and `(3,)`) trigger `ValueError: operands could not be broadcast together`.
- **Option D (Incorrect):** Padding happens on the left, not the right.

</details>

---

### 20. Question

Why does `np.array([[10, 20, 30, 40], [50, 60, 70, 80, 90]])` raise a `ValueError`?

- [ ] **A.** Numbers above 80 exceed the maximum limit of `int64`.
- [ ] **B.** NumPy requires every row in a 2-D array to have the exact same length (rectangular/homogeneous shape); ragged inner lists are invalid.
- [ ] **C.** `np.array()` only accepts 1-D lists and cannot create 2-D matrices directly.
- [ ] **D.** Multiples of 10 cannot be placed in nested lists without specifying `dtype=float`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `int64` supports integers up to ~9.22 × 10¹⁸.
- **Option B (Correct):** The first row has 4 elements and the second has 5, creating an inhomogeneous (ragged) structure that violates NumPy's strict rectangular array grid requirement.
- **Option C (Incorrect):** `np.array()` creates 2-D arrays directly from uniform lists of lists.
- **Option D (Incorrect):** Integer values work without specifying `dtype=float`.

</details>

---

### 21. Question

How do `.reshape()`, `.flatten()`, and `.ravel()` differ in NumPy?

- [ ] **A.** `reshape()` always copies data, `flatten()` always returns a view, and `ravel()` modifies the array in place.
- [ ] **B.** `reshape()` rearranges dimensions (returning a view when possible) while preserving total element count; `flatten()` returns a 1-D **copy**; `ravel()` returns a 1-D **view** when possible.
- [ ] **C.** `flatten()` only works on 2-D arrays, whereas `reshape()` works only on 1-D arrays.
- [ ] **D.** `reshape()` changes the `dtype` of an array, while `flatten()` preserves `dtype` and drops half the elements.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `flatten()` returns a copy (modifying it does not mutate the original), whereas `ravel()` attempts to return a view.
- **Option B (Correct):** `reshape()` changes geometry without altering element count; `flatten()` always returns an independent 1-D copy; `ravel()` returns a 1-D view whenever memory layout permits.
- **Option C (Incorrect):** Both `reshape()` and `flatten()` work on arrays of arbitrary dimensionality.
- **Option D (Incorrect):** Neither method alters `dtype` or drops elements.

</details>

---

### 22. Question

What role does `-1` serve when passed as a dimension inside `.reshape()`, such as `arr.reshape(3, -1)`?

- [ ] **A.** It reverses the order of elements along that axis.
- [ ] **B.** It instructs NumPy to automatically calculate that unknown dimension size based on the total number of elements and the other specified dimension(s).
- [ ] **C.** It drops the last row or column to make the array fit cleanly.
- [ ] **D.** It pads missing elements with `-1` when total elements do not divide evenly.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Reversing elements uses slicing (`[::-1]`), not `-1` in `reshape()`.
- **Option B (Correct):** At most one dimension in `reshape()` may be `-1`, telling NumPy to infer `total_elements // known_dims`.
- **Option C (Incorrect):** `reshape()` never discards elements; if the total elements do not divide evenly, NumPy raises a `ValueError`.
- **Option D (Incorrect):** `reshape()` never pads elements with `-1`.

</details>

---

### 23. Question

When should you choose `np.where(condition, x, y)` instead of boolean masking `arr[condition]`?

- [ ] **A.** When you want to discard elements that fail the condition and return a shorter array.
- [ ] **B.** When you want to preserve the original array shape and assign one value (`x`) where `condition` is `True` and another value (`y`) where it is `False`.
- [ ] **C.** When you only want to count how many elements satisfy the condition.
- [ ] **D.** When you want to sort elements into ascending order before indexing.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Discarding non-matching elements is the job of boolean masking (`arr[condition]`).
- **Option B (Correct):** `np.where(condition, x, y)` performs vectorized element-wise if/else replacement and outputs an array of the same shape.
- **Option C (Incorrect):** Counting matches is cleanly done via `(condition).sum()`.
- **Option D (Incorrect):** `np.where` performs conditional selection, not sorting.

</details>

---

### 24. Question

Which statements accurately describe NumPy's `random` module and reproducibility? (Select every correct statement.)

- [ ] **A.** Calling `np.random.seed(42)` before generating random numbers makes the generated sequence reproducible across runs.
- [ ] **B.** `np.random.rand(d0, d1)` draws uniform random floats from `[0, 1)`.
- [ ] **C.** `np.random.randn(d0, d1)` draws samples from the standard normal distribution (mean 0, std 1).
- [ ] **D.** `np.random.default_rng(42)` is a deprecated legacy function removed in NumPy 2.x.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Setting a fixed seed resets the pseudo-random number generator state so subsequent draws match identically.
- **Option B (Correct):** `np.random.rand()` generates uniform values in the half-open interval `[0, 1)`.
- **Option C (Correct):** `np.random.randn()` generates standard normal (`N(0, 1)`) samples.
- **Option D (Incorrect):** `np.random.default_rng(42)` is the **modern** recommended generator pattern in NumPy 2.x, not deprecated.

</details>

---

### 25. Question

What is the recommended best practice if you need to accumulate numerical values inside a loop before performing vectorized NumPy analysis?

- [ ] **A.** Start with an empty NumPy array and call `np.append()` on every loop iteration.
- [ ] **B.** Accumulate values in a plain Python list during the loop, then convert to a NumPy array once with `np.array(...)`.
- [ ] **C.** Convert each number to a string first using `dtype=str`, then cast back to `float` at the end.
- [ ] **D.** Resize the NumPy array with `.flatten()` on each iteration.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because NumPy arrays have fixed size in contiguous memory, calling `np.append()` inside a loop allocates and copies the entire array on every iteration (`O(n²)` behavior).
- **Option B (Correct):** Python lists grow efficiently in place; collecting into a list and calling `np.array()` once avoids repeated full-array copying.
- **Option C (Incorrect):** Converting to strings wastes memory and breaks numeric type inference.
- **Option D (Incorrect):** `.flatten()` collapses dimensions into a 1-D copy; it does not append new elements.

</details>

---

### 26. Question

How are arrays classified by `ndim` in NumPy terminology?

- [ ] **A.** `ndim = 0` is a vector, `ndim = 1` is a matrix, and `ndim = 2` is a scalar.
- [ ] **B.** `ndim = 0` is a scalar, `ndim = 1` is a vector, `ndim = 2` is a matrix, and `ndim >= 3` is a 3-D or higher-dimensional array.
- [ ] **C.** `ndim = 1` is a scalar, `ndim = 2` is a vector, and `ndim = 3` is a matrix.
- [ ] **D.** `ndim` always returns `2` for every `ndarray` regardless of nesting depth.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This mismatches the dimension counts and terms.
- **Option B (Correct):** A single constant has 0 dimensions (scalar), a 1-D array is a vector, a 2-D row/column grid is a matrix, and 3+ dimensions form 3-D/N-D arrays.
- **Option C (Incorrect):** Every dimension count is shifted by one in this option.
- **Option D (Incorrect):** `ndim` dynamically reflects the actual number of axes of the array.

</details>

---

### 27. Question

Why does `d = np.array([[10, 20, 30, 40]])` have `d.shape == (1, 4)` and `d.ndim == 2`, whereas `a = np.array([10, 20, 30, 40])` has `a.shape == (4,)` and `a.ndim == 1`?

- [ ] **A.** Double square brackets create a 2-D matrix with 1 row and 4 columns, whereas single square brackets create a 1-D vector of length 4.
- [ ] **B.** `np.array` automatically duplicates single-row lists into 2-D matrices only when values are multiples of 10.
- [ ] **C.** `d` is stored as a Python tuple while `a` is stored as a NumPy array.
- [ ] **D.** `d.ndim` counts the number of elements divided by 2.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Wrapping `[10, 20, 30, 40]` inside an outer list `[[...]]` creates a list of 1 row containing 4 columns, producing a 2-D `(1, 4)` matrix.
- **Option B (Incorrect):** Element values have no effect on array dimensionality; nesting depth determines `ndim`.
- **Option C (Incorrect):** Both `a` and `d` are `numpy.ndarray` objects.
- **Option D (Incorrect):** `ndim` equals the length of the `shape` tuple, not element count divided by 2.

</details>

---

### 28. Question

Which statements explain why NumPy's speedup over Python loops grows larger (from ~65× at 1 million elements to ~150–300× at 10 million elements) as dataset size increases? (Select every correct statement.)

- [ ] **A.** Python loops incur per-element interpreter dispatch, type checking, and scattered pointer chasing for every single item.
- [ ] **B.** NumPy pushes the entire computation into compiled C/C++ loops operating over contiguous memory blocks.
- [ ] **C.** NumPy skips processing elements beyond the first million by sampling the array.
- [ ] **D.** Larger arrays amortize the small one-time Python-to-C call overhead across millions of fast contiguous operations.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Every iteration in pure Python checks object types and follows scattered memory pointers, scaling poorly at 10 million items.
- **Option B (Correct):** Compiled C routines iterate directly over contiguous fixed-width slots with zero Python type-check overhead per element.
- **Option C (Incorrect):** NumPy always computes exact results across every element in the array.
- **Option D (Correct):** The tiny fixed overhead of entering C code becomes negligible compared to processing 10 million contiguous numbers.

</details>

---

### 29. Question

In Jupyter notebooks, why does `Pre-Notes.md` recommend using `%timeit` when optimizing numerical code?

- [ ] **A.** To automatically convert Python `for` loops into NumPy ufuncs.
- [ ] **B.** To benchmark execution time and confirm empirically that a vectorized NumPy expression is actually faster than an alternative approach.
- [ ] **C.** To enforce homogeneous `float64` dtypes across all notebook cells.
- [ ] **D.** To lock random seeds across every cell in a notebook.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `%timeit` measures runtime; it does not rewrite code.
- **Option B (Correct):** Profiling with `%timeit` verifies that vectorized implementations deliver real speedups over loops or naive alternatives.
- **Option C (Incorrect):** Data types are controlled by `dtype`, not `%timeit`.
- **Option D (Incorrect):** Reproducibility uses `np.random.seed()` or `np.random.default_rng()`, not `%timeit`.

</details>

---

### 30. Question

Suppose `scores` is a `(3, 4)` matrix where the 3 rows represent students and the 4 columns represent exams. What do `scores.mean(axis=1)` and `scores.mean(axis=0)` return?

- [ ] **A.** `axis=1` returns 4 per-exam averages; `axis=0` returns 3 per-student averages.
- [ ] **B.** `axis=1` returns 3 per-student averages; `axis=0` returns 4 per-exam averages.
- [ ] **C.** Both return a single scalar overall class average.
- [ ] **D.** `axis=1` raises a `ValueError` because `mean()` only supports `axis=0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps the collapsed axes.
- **Option B (Correct):** Collapsing columns (`axis=1`) averages across all 4 exams for each student (shape `(3,)`); collapsing rows (`axis=0`) averages across all 3 students for each exam (shape `(4,)`).
- **Option C (Incorrect):** Only `scores.mean()` without an `axis` argument returns the scalar overall mean.
- **Option D (Incorrect):** `.mean()` supports any valid axis index (`0`, `1`, etc.).

</details>

---

### 31. Question

Which pairs of array shapes are compatible under NumPy's broadcasting rules? (Select every correct statement.)

- [ ] **A.** `(4,)` and a scalar `()`
- [ ] **B.** `(3, 4)` and `(4,)`
- [ ] **C.** `(3, 1)` and `(1, 4)`
- [ ] **D.** `(3, 4)` and `(3,)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A scalar broadcasts to every element of a `(4,)` array, yielding `(4,)`.
- **Option B (Correct):** `(4,)` pads left to `(1, 4)`, then axis 0 stretches `1 -> 3` to match `(3, 4)`.
- **Option C (Correct):** Axis 0 stretches `1 -> 3` and axis 1 stretches `1 -> 4`, yielding `(3, 4)`.
- **Option D (Incorrect):** `(3,)` pads left to `(1, 3)`. Comparing trailing dimensions `4` and `3` fails because neither is `1` and `4 != 3`.

</details>

---

### 32. Question

When adding a `(3, 1)` column vector `a` to a `(1, 4)` row vector `b`, what does `a + b` compute conceptually?

- [ ] **A.** Only the diagonal elements `(0,0)`, `(1,1)`, `(2,2)` are added, returning shape `(3,)`.
- [ ] **B.** Every pairwise combination of an element from `a` and an element from `b` fills one cell of a `(3, 4)` output matrix without copying inputs beforehand.
- [ ] **C.** NumPy concatenates `a` and `b` into a 1-D vector of length 7.
- [ ] **D.** NumPy raises a `ValueError` unless both arrays are flattened first.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Broadcasting expands both size-1 dimensions to produce a full 2-D `(3, 4)` grid, not just diagonal entries.
- **Option B (Correct):** `a` stretches across 4 columns and `b` stretches across 3 rows, computing all `3 × 4 = 12` pairwise sums in one `(3, 4)` matrix.
- **Option C (Incorrect):** `+` performs broadcasted arithmetic, not concatenation.
- **Option D (Incorrect):** `(3, 1)` and `(1, 4)` are explicitly broadcast-compatible.

</details>

---

### 33. Question

What `dtype` does the output array have when running `np.where(scores >= 60, "Pass", "Fail")` on an integer array `scores`?

- [ ] **A.** `int64`
- [ ] **B.** `bool`
- [ ] **C.** Unicode string (`<U4`, i.e., `numpy.str_`)
- [ ] **D.** `float64`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The output values are `"Pass"` and `"Fail"`, not integers.
- **Option B (Incorrect):** The condition `scores >= 60` is `bool`, but `np.where` selects from the string choices `"Pass"` and `"Fail"`.
- **Option C (Correct):** Because `"Pass"` and `"Fail"` are 4-character strings, NumPy creates a string `ndarray` of dtype `<U4` (`numpy.str_`).
- **Option D (Incorrect):** Neither output branch contains floating-point values.

</details>

---

### 34. Question

What does the expression `a[a > 10]` return when `a = np.array([15, 3, 42, 8, 27])`?

- [ ] **A.** `[True, False, True, False, True]`
- [ ] **B.** `[15, 42, 27]`
- [ ] **C.** `[0, 2, 4]`
- [ ] **D.** `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[True, False, True, False, True]` is the intermediate boolean mask `a > 10` itself, before indexing `a[...]`.
- **Option B (Correct):** Indexing `a` with the mask `a > 10` returns only the elements at `True` positions: `[15, 42, 27]`.
- **Option C (Incorrect):** `[0, 2, 4]` are the indices where the condition holds (returned by `np.where(a > 10)`), not the element values.
- **Option D (Incorrect):** `3` is the count returned by `(a > 10).sum()`.

</details>

---

### 35. Question

Which libraries and domains rely directly on NumPy arrays as their numerical foundation? (Select every correct statement.)

- [ ] **A.** Pandas (DataFrames and Series)
- [ ] **B.** scikit-learn (machine learning models and feature matrices)
- [ ] **C.** Deep learning frameworks such as TensorFlow and PyTorch
- [ ] **D.** Computer vision (where images are represented as numeric arrays)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Pandas stores underlying column data in NumPy arrays and uses NumPy boolean masking under the hood.
- **Option B (Correct):** scikit-learn expects 2-D `(n_samples, n_features)` NumPy arrays for training and inference.
- **Option C (Correct):** TensorFlow and PyTorch interoperate directly with NumPy array concepts and memory layouts.
- **Option D (Correct):** Computer vision represents pixel grids (grayscale 2-D or RGB 3-D) as numeric arrays.

</details>

---

### 36. Question

A data engineer writes a Python loop that iterates over 500,000 sensor readings and appends `reading * 1.8` to a list, taking minutes to finish. Which one-line NumPy replacement applies vectorization correctly?

- [ ] **A.** `converted = [x * 1.8 for x in np.array(readings)]`
- [ ] **B.** `converted = np.array(readings) * 1.8`
- [ ] **C.** `converted = np.append(readings, 1.8)`
- [ ] **D.** `converted = readings.reshape(-1) + 1.8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A list comprehension still executes a slow Python-level loop over every element.
- **Option B (Correct):** Converting to an `ndarray` once and multiplying by `1.8` delegates the entire scaling operation to compiled C code in one instruction.
- **Option C (Incorrect):** `np.append(readings, 1.8)` appends the scalar `1.8` to the end of the array instead of multiplying elements.
- **Option D (Incorrect):** Reshaping and adding `1.8` adds `1.8` instead of multiplying by `1.8`, and fails if `readings` is still a Python list.

</details>

---

### 37. Question

You receive 10,000 house prices as a Python list and run: `(1) prices = np.array(raw_prices)`, `(2) luxury = prices[prices > 50]`, `(3) centered = prices - prices.mean()`, `(4) scaled = centered / prices.std()`. Which NumPy concepts power steps (2), (3), and (4) respectively?

- [ ] **A.** (2) Reshaping, (3) Type coercion, (4) Slicing
- [ ] **B.** (2) Boolean indexing, (3) Broadcasting & vectorization, (4) Broadcasting & vectorization
- [ ] **C.** (2) `np.where`, (3) `np.arange`, (4) `flatten()`
- [ ] **D.** (2) Fancy axis collapsing, (3) List concatenation, (4) `argmax()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** None of steps (2)–(4) involve reshaping, type coercion, or slice notation.
- **Option B (Correct):** `prices[prices > 50]` uses boolean masking/indexing; subtracting the scalar mean and dividing by the scalar standard deviation both use scalar-to-array broadcasting executed via vectorization.
- **Option C (Incorrect):** Neither `np.where`, `np.arange`, nor `flatten()` is used here.
- **Option D (Incorrect):** NumPy subtraction/division are element-wise vectorized math, not list concatenation or `argmax`.

</details>

---

### 38. Question

Given a `(100, 5)` array `scores` (100 students as rows, 5 exams as columns), which indexing expressions extract the requested subsets? (Select every correct statement.)

- [ ] **A.** `scores[2, :]` extracts the third student's full row of 5 exam scores.
- [ ] **B.** `scores[:, 1]` extracts the second exam's scores across all 100 students.
- [ ] **C.** `scores[scores[:, 0] > 80]` extracts the full rows of students who scored above 80 on exam 1 (column 0).
- [ ] **D.** `scores[1, 3]` extracts the first exam's scores for the first three students.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Zero-based indexing puts the third student at row index `2`; `:` selects all 5 exam columns.
- **Option B (Correct):** Selecting all rows `:` and column index `1` extracts the second exam column.
- **Option C (Correct):** `scores[:, 0] > 80` creates a length-100 boolean mask along the student axis, filtering `scores` to matching student rows.
- **Option D (Incorrect):** `scores[1, 3]` returns a single scalar: the second student's (row 1) fourth exam (col 3) score.

</details>

---

### 39. Question

A student tries to add `scores` of shape `(3, 4)` and `student_bonus` of shape `(3,)` using `scores + student_bonus` and hits a `ValueError`. Why did broadcasting fail, and how should `student_bonus` be reshaped to add one bonus per student row?

- [ ] **A.** Left-padding `(3,)` gives `(1, 3)`, whose trailing dimension `3` mismatches `4`; reshape `student_bonus` to `(3, 1)`.
- [ ] **B.** NumPy cannot broadcast 1-D arrays with 2-D arrays; reshape `student_bonus` to `(1, 3)`.
- [ ] **C.** Left-padding `(3,)` gives `(3, 1)`, which mismatches `(3, 4)`; flatten `scores` first.
- [ ] **D.** Broadcasting only supports subtraction, not addition; reshape `student_bonus` to `(4, 1)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** NumPy aligns shapes from the right: `(3,)` pads left to `(1, 3)`, and `3 != 4` causes a `ValueError`. Reshaping to `(3, 1)` aligns `3 == 3` on axis 0 and stretches `1 -> 4` across columns.
- **Option B (Incorrect):** NumPy broadcasts 1-D arrays with 2-D arrays whenever trailing dimensions match (e.g., `(3, 4)` with `(4,)`), and `(1, 3)` still fails against `(3, 4)`.
- **Option C (Incorrect):** Left-padding adds `1` on the left (`(1, 3)`), not on the right (`(3, 1)`).
- **Option D (Incorrect):** Broadcasting applies to all arithmetic operators (`+`, `-`, `*`, `/`), and `(4, 1)` has 4 elements instead of 3.

</details>

---

### 40. Question

In a computer vision preprocessing pipeline, you have a single grayscale image stored as a `(28, 28)` NumPy array `img` and need a 1-D feature vector of 784 values for a classifier. Which call produces an independent 1-D copy of shape `(784,)`?

- [ ] **A.** `img.reshape(28, 28, 1)`
- [ ] **B.** `img.flatten()`
- [ ] **C.** `img.sum(axis=0)`
- [ ] **D.** `img[0, :]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `reshape(28, 28, 1)` produces a 3-D array, not a 1-D `(784,)` vector.
- **Option B (Correct):** `.flatten()` collapses all `28 × 28 = 784` pixels into a 1-D copy of shape `(784,)`.
- **Option C (Incorrect):** `.sum(axis=0)` reduces the matrix to 28 column sums (`(28,)`), losing spatial pixel values.
- **Option D (Incorrect):** `img[0, :]` extracts only the first row of 28 pixels.

</details>

---

### 41. Question

A retail analyst stores quarterly revenue (3 stores as rows, 4 quarters as columns) in a `(3, 4)` array `sales`. Which expressions answer the business questions correctly? (Select every correct statement.)

- [ ] **A.** `sales.sum(axis=1)` computes total annual revenue for each of the 3 stores.
- [ ] **B.** `sales.sum(axis=0)` computes total revenue across all stores for each of the 4 quarters.
- [ ] **C.** `np.argmax(sales.sum(axis=0))` returns the 0-based index of the highest-grossing quarter.
- [ ] **D.** `sales.sum(axis=0)` returns the single scalar grand total across all stores and quarters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Collapsing columns (`axis=1`) sums all 4 quarters per store row, giving shape `(3,)`.
- **Option B (Correct):** Collapsing rows (`axis=0`) sums all 3 stores per quarter column, giving shape `(4,)`.
- **Option C (Correct):** `sales.sum(axis=0)` yields the 4 quarterly totals, and `np.argmax(...)` returns the index (`0` to `3`) of the maximum quarterly total.
- **Option D (Incorrect):** Grand total requires `sales.sum()` with no `axis` argument.

</details>

---

### 42. Question

A weather station records 10 daily temperatures in `temps = np.array([28, 31, 35, 29, 40, 22, 38, 33, 27, 41])`. An analyst wants to know WHICH day index reached the peak temperature rather than the peak value itself. Which method should they call?

- [ ] **A.** `temps.max()`
- [ ] **B.** `temps.argmax()`
- [ ] **C.** `temps.sum()`
- [ ] **D.** `temps.flatten()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `temps.max()` returns the temperature value `41`, not the day index.
- **Option B (Correct):** `temps.argmax()` returns `9`, the 0-based index position where the peak temperature `41` occurred.
- **Option C (Incorrect):** `temps.sum()` returns the total sum of temperatures.
- **Option D (Incorrect):** `temps.flatten()` returns a 1-D copy of the array.

</details>

---

### 43. Question

A developer initializes a placeholder table using `grid = np.zeros((2, 3), dtype=str)` expecting `"0"` in every cell. What is actually stored in `grid[0, 0]`, and what does `bool(grid[0, 0])` evaluate to?

- [ ] **A.** `"0"`, and `bool(grid[0, 0])` is `True`.
- [ ] **B.** `""` (empty string), and `bool(grid[0, 0])` is `False`.
- [ ] **C.** `"False"`, and `bool(grid[0, 0])` is `True`.
- [ ] **D.** `None`, and `bool(grid[0, 0])` raises a `TypeError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As warned in `Notes.md`, `np.zeros(..., dtype=str)` does NOT fill cells with `"0"`.
- **Option B (Correct):** `np.zeros` with `dtype=str` initializes every cell to the empty string `''`, and in Python `bool('')` is `False`.
- **Option C (Incorrect):** `"False"` is a non-empty string created only when `False` is cast to string, not by `np.zeros(..., dtype=str)`.
- **Option D (Incorrect):** NumPy string arrays hold `numpy.str_` values, not `None`.

</details>

---

### 44. Question

A colleague constructs `prices = np.array([100, 250, "300", 450])` from messy input data and later attempts `prices * 1.1` to add a 10% tax. What happens and why?

- [ ] **A.** NumPy multiplies all four numbers by `1.1` because `"300"` is auto-parsed into an integer.
- [ ] **B.** NumPy raises a `UFuncTypeError` (type error) because the single `"300"` coerced the entire array to strings (`<U21`), which cannot be multiplied by float `1.1`.
- [ ] **C.** NumPy skips `"300"` and scales only `100`, `250`, and `450`.
- [ ] **D.** NumPy appends `.1` to each string, returning `['100.1', '250.1', '300.1', '450.1']`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** NumPy never parses `"300"` back into an integer automatically.
- **Option B (Correct):** The presence of `"300"` forces homogeneous string coercion across the array, making floating-point multiplication invalid (`UFuncTypeError`).
- **Option C (Incorrect):** Vectorized ufuncs apply uniformly across the array's single `dtype` and never skip individual items.
- **Option D (Incorrect):** `* 1.1` is numeric multiplication, not string concatenation.

</details>

---

### 45. Question

Consider the nested conditional labeling `labels = np.where(ages < 18, "Child", np.where(ages < 60, "Adult", "Senior"))` evaluated on `ages = np.array([8, 18, 45, 60, 72])`. Which statements are true? (Select every correct statement.)

- [ ] **A.** Age `8` is labeled `"Child"`.
- [ ] **B.** Age `18` is labeled `"Child"` because `18` is a boundary value.
- [ ] **C.** Age `18` is labeled `"Adult"` because `18 < 18` is `False` and `18 < 60` is `True`.
- [ ] **D.** Age `60` is labeled `"Senior"` because both `60 < 18` and `60 < 60` are `False`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `8 < 18` is `True`, so the outer `np.where` assigns `"Child"`.
- **Option B (Incorrect):** Strict inequality `< 18` evaluates to `False` at `18`.
- **Option C (Correct):** `18 < 18` is `False`, falling through to the inner `np.where` where `18 < 60` is `True` -> `"Adult"`.
- **Option D (Correct):** Both `60 < 18` and `60 < 60` are `False`, falling through to `"Senior"`.

</details>

---

### 46. Question

In a synthetic sales simulation script, why is `np.random.seed(7)` called BEFORE generating `units = np.random.randint(50, 200, size=20)` and `prices = np.random.uniform(100, 500, size=20)`?

- [ ] **A.** Calling `seed(7)` forces `randint` and `uniform` to return sorted ascending numbers.
- [ ] **B.** Calling `seed(7)` fixes the pseudo-random number generator's starting state so every subsequent run of the script produces identical `units` and `prices`.
- [ ] **C.** Without `seed(7)`, `np.random.randint` returns floats instead of integers.
- [ ] **D.** `seed(7)` restricts `size=20` arrays to hold only multiples of 7.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Random draws remain unsorted; seeding controls determinism, not ordering.
- **Option B (Correct):** Setting a seed initializes the PRNG deterministically so the entire sequence of random draws can be reproduced identically across runs.
- **Option C (Incorrect):** `randint` always returns integers regardless of whether a seed is set.
- **Option D (Incorrect):** The seed argument `7` is an arbitrary state initializer, not a divisor constraint.

</details>

---

### 47. Question

You need exactly 5 evenly spaced points covering the closed interval from `0.0` to `1.0` inclusive (so both endpoints `0.0` and `1.0` are guaranteed to be present). Which call achieves this directly?

- [ ] **A.** `np.arange(0, 1, 5)`
- [ ] **B.** `np.linspace(0, 1, 5)`
- [ ] **C.** `np.zeros(5)`
- [ ] **D.** `np.arange(0, 1, 0.25)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `np.arange(0, 1, 5)` uses step `5`, returning only `array([0])`.
- **Option B (Correct):** `np.linspace(0, 1, 5)` includes both `0.0` and `1.0` and generates 5 points: `[0., 0.25, 0.5, 0.75, 1.]`.
- **Option C (Incorrect):** `np.zeros(5)` returns five zeros `[0., 0., 0., 0., 0.]`.
- **Option D (Incorrect):** `np.arange` treats `stop=1` as exclusive, returning `[0., 0.25, 0.5, 0.75]` (only 4 elements, missing `1.0`).

</details>

---

### 48. Question

Given a `(3, 4)` matrix `M` and a 1-D vector `v` of shape `(4,)`, which statements about shapes and broadcasting are true? (Select every correct statement.)

- [ ] **A.** `M + v` is valid and returns shape `(3, 4)` by adding `v` to each row of `M`.
- [ ] **B.** `v.reshape(4, 1)` changes `v`'s shape to `(4, 1)`, which is incompatible with `M` of shape `(3, 4)`.
- [ ] **C.** `M[:, 1]` returns a 1-D array of shape `(3,)`, whereas `M[:, 1:2]` preserves 2-D shape `(3, 1)`.
- [ ] **D.** `M + M[:, 1]` succeeds because `(3, 4)` and `(3,)` always broadcast row-wise.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(3, 4)` and `(4,)` align on the trailing axis `4 == 4` and broadcast `v` across all 3 rows.
- **Option B (Correct):** `(3, 4)` and `(4, 1)` are incompatible because axis 0 compares `3` vs `4` (neither is `1` and `3 != 4`), raising a broadcasting `ValueError`.
- **Option C (Correct):** `M[:, 1]` collapses column indexing into a 1-D `(3,)` array, while slice indexing `M[:, 1:2]` retains the 2-D `(3, 1)` shape.
- **Option D (Incorrect):** `M[:, 1]` has shape `(3,)`, which pads left to `(1, 3)` and fails against `(3, 4)` because trailing dimensions `4` and `3` mismatch.

</details>

---

### 49. Question

Consider `a = np.arange(12)`, `b = a.reshape(3, 4)`, and `c = b.flatten()`. If you set `b[0, 0] = 99` and `c[1] = 88`, what happens to `a`?

- [ ] **A.** Both `99` and `88` appear in `a` because both `reshape()` and `flatten()` return views.
- [ ] **B.** Neither `99` nor `88` appears in `a` because both `reshape()` and `flatten()` create independent copies.
- [ ] **C.** `a[0]` becomes `99` (because `b` is a view of `a`), while `a[1]` remains `1` (because `c` from `flatten()` is an independent copy).
- [ ] **D.** `a[0]` remains `0`, while `a[1]` becomes `88`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `flatten()` always returns a copy, never a view.
- **Option B (Incorrect):** `reshape()` returns a view sharing underlying memory whenever contiguous layout permits, as is true for `np.arange(12).reshape(3, 4)`.
- **Option C (Correct):** Modifying `b[0, 0] = 99` mutates `a[0]` through the shared view, whereas modifying `c[1] = 88` only affects the copied buffer inside `c`.
- **Option D (Incorrect):** This reverses the view vs. copy behavior of `reshape()` and `flatten()`.

</details>

---

### 50. Question

In `numpy (1).ipynb`, the instructor demonstrates `import numpy as sainath` and calls `sainath.array([10, 20, 30, 40])`. What does this demonstrate, and why is `import numpy as np` preferred in practice?

- [ ] **A.** Any valid Python identifier works as a module alias, but `np` is the universal community convention that keeps code readable across teams.
- [ ] **B.** Custom aliases like `sainath` disable C-level vectorization and force NumPy into pure Python mode.
- [ ] **C.** `import numpy as sainath` creates a Python list instead of an `ndarray`.
- [ ] **D.** `np` is a reserved Python keyword required in production scripts.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `as <alias>` is standard Python syntax allowing any identifier, while `import numpy as np` is the universal standard across documentation, tutorials, and production codebases.
- **Option B (Incorrect):** Module aliasing only changes the local variable name bound to the module object; execution speed and C internals are identical.
- **Option C (Incorrect):** `sainath.array(...)` still returns `<class 'numpy.ndarray'>`.
- **Option D (Incorrect):** `np` is a convention, not a Python keyword.

</details>

---

### 51. Question

In computer vision and medical imaging, a 3-D volume or color image is stored as a 3-D `ndarray` (e.g., shape `(3, 3, 3)` or `(height, width, channels)`). What is `.ndim` for this array, and how many indices are needed to address a single scalar element?

- [ ] **A.** `.ndim` is `2`, requiring 2 indices `[row, col]`.
- [ ] **B.** `.ndim` is `3`, requiring 3 indices `[axis0, axis1, axis2]`.
- [ ] **C.** `.ndim` is `9`, requiring 1 flattened index.
- [ ] **D.** `.ndim` is `27`, equal to the total number of elements.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.ndim == 2` applies to 2-D matrices, not 3-D arrays.
- **Option B (Correct):** A 3-D array has `.ndim == 3` and extends row/column indexing with a third axis index (`arr[i, j, k]`) to pinpoint one scalar element.
- **Option C (Incorrect):** `9` is `3 × 3`, not the number of dimensions.
- **Option D (Incorrect):** `27` is `.size` (`3 × 3 × 3`), not `.ndim`.

</details>

---

### 52. Question

Which of the following are classic NumPy beginner pitfalls explicitly warned against in `Notes.md` and `video_summary.md`? (Select every correct statement.)

- [ ] **A.** Calling `a.shape()` with parentheses as if `.shape` were a method instead of a tuple attribute.
- [ ] **B.** Swapping row and column order in 2-D indexing (`M[col, row]` instead of `M[row, col]`).
- [ ] **C.** Passing a jagged list of rows with unequal lengths into `np.array(...)`.
- [ ] **D.** Calling `a.sum()` with parentheses instead of `a.sum`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Calling `a.shape()` raises `TypeError: 'tuple' object is not callable`.
- **Option B (Correct):** First index is always rows (horizontal) and second is always columns (vertical); reversing them is a frequent error.
- **Option C (Correct):** Ragged nested lists trigger `ValueError` because NumPy arrays require uniform row lengths.
- **Option D (Incorrect):** `.sum()` IS a method and MUST be called with parentheses (`a.sum()`).

</details>

---

### 53. Question

A fintech script needs the total portfolio value across 1 million stock holdings stored in 1-D arrays `shares` and `prices`. Which expression computes this using NumPy vectorization?

- [ ] **A.** `sum([s * p for s, p in zip(shares, prices)])`
- [ ] **B.** `(shares * prices).sum()`
- [ ] **C.** `(shares + prices).argmax()`
- [ ] **D.** `shares.reshape(1, -1) + prices`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Using `zip` and a list comprehension executes a slow Python-level loop over 1 million pairs.
- **Option B (Correct):** `shares * prices` multiplies matching elements at C speed, and `.sum()` aggregates the products into a scalar total.
- **Option C (Incorrect):** Adding shares and prices and calling `argmax()` returns an index, not portfolio value.
- **Option D (Incorrect):** Reshaping and adding performs element-wise addition rather than multiplying share counts by prices and summing.

</details>

---

### 54. Question

Given a 10-element array `temps = np.array([28, 31, 35, 29, 40, 22, 38, 33, 27, 41])`, what is the difference between `temps[-3:]` and `temps[-3:0]`?

- [ ] **A.** Both return the last 3 elements `[33, 27, 41]`.
- [ ] **B.** `temps[-3:]` returns the last 3 elements `[33, 27, 41]`, whereas `temps[-3:0]` returns an empty array `array([], dtype=int64)` because index `7` is already past stop `0` when stepping forward.
- [ ] **C.** `temps[-3:]` returns `[41, 27, 33]` in reverse, whereas `temps[-3:0]` returns `[33, 27, 41]`.
- [ ] **D.** `temps[-3:0]` raises an `IndexError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Putting `0` as the stop index resolves to index `0`, which precedes `-3` (index `7`).
- **Option B (Correct):** Omitting the stop (`-3:`) slices from index `7` to the end (`[33, 27, 41]`), whereas `-3:0` with positive default step `+1` yields an empty slice.
- **Option C (Incorrect):** Neither slice reverses order because no negative step (`::-1`) is specified.
- **Option D (Incorrect):** Python/NumPy slicing never raises `IndexError` for empty slice bounds; it returns an empty array.

</details>

---

### 55. Question

Which statements about `np.arange()` arguments and edge cases are true? (Select every correct statement.)

- [ ] **A.** `np.arange(0, 10, 2)` stops before `10`, returning `[0, 2, 4, 6, 8]`.
- [ ] **B.** Calling `np.arange(5)` with a single argument defaults `start=0` and `step=1`, returning `[0, 1, 2, 3, 4]`.
- [ ] **C.** `np.arange(10, 0, -2)` counts backward with step `-2`, returning `[10, 8, 6, 4, 2]`.
- [ ] **D.** `np.arange(0, 10, 0)` returns ten zeros `[0, 0, ..., 0]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `stop` is exclusive in `np.arange()`, so `10` is not included.
- **Option B (Correct):** Single-argument `np.arange(n)` produces integers from `0` through `n - 1`.
- **Option C (Correct):** A negative step counts downward from `start=10` toward `stop=0` (excluding `0`).
- **Option D (Incorrect):** Passing `step=0` causes `ZeroDivisionError` because NumPy computes element count by dividing `(stop - start) / step`.

</details>

---

### 56. Question

When filtering a 1-D NumPy array `temps` for comfortable readings between 20 and 30 inclusive, why does `temps[(temps >= 20) and (temps <= 30)]` fail, and what fixes it?

- [ ] **A.** Python's `and` keyword expects a single scalar boolean and raises `ValueError: The truth value of an array with more than one element is ambiguous`; use bitwise `&` instead: `temps[(temps >= 20) & (temps <= 30)]`.
- [ ] **B.** Parentheses around conditions are invalid in NumPy; remove them to write `temps[temps >= 20 and <= 30]`.
- [ ] **C.** NumPy does not support compound conditions; you must write a Python `for` loop.
- [ ] **D.** `>=` and `<=` only work on floats, not integers; cast with `dtype=float` first.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Python's logical `and`/`or` cannot evaluate element-wise across multi-element arrays; element-wise boolean combination requires `&` (and `|`) with parenthesized comparisons.
- **Option B (Incorrect):** Parentheses are required around each comparison when using `&` due to operator precedence (`&` binds tighter than `>=`).
- **Option C (Incorrect):** NumPy supports compound vectorized masks cleanly via `&`, `|`, and `~`.
- **Option D (Incorrect):** Relational operators work on both integer and float arrays.

</details>

---

### 57. Question

Why does `(scores >= 60).sum()` return the exact count of passing scores in NumPy?

- [ ] **A.** `.sum()` counts the number of characters in `"True"` strings.
- [ ] **B.** `scores >= 60` produces a boolean array where `True` is treated numerically as `1` and `False` as `0`, so summing yields the count of `True` elements.
- [ ] **C.** `.sum()` automatically filters out values below `60` before adding the raw scores together.
- [ ] **D.** `scores >= 60` replaces failing scores with `0` and leaves passing scores unchanged.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `scores >= 60` produces `bool` values, not strings.
- **Option B (Correct):** In Python and NumPy, `bool` is numerically equivalent to `1` (`True`) and `0` (`False`), so `.sum()` on a boolean mask counts `True` entries.
- **Option C (Incorrect):** To sum the raw passing scores themselves, you would write `scores[scores >= 60].sum()`.
- **Option D (Incorrect):** Replacing failing scores with `0` requires `np.where(scores >= 60, scores, 0)`.

</details>

---

### 58. Question

You have a `(50, 10)` sensor reading matrix `X` and want to clamp all negative glitch values to `0` while keeping the `(50, 10)` table structure intact. Which statements compare `np.where(X < 0, 0, X)` and `X[X >= 0]` accurately? (Select every correct statement.)

- [ ] **A.** `np.where(X < 0, 0, X)` preserves the `(50, 10)` 2-D matrix shape.
- [ ] **B.** `X[X >= 0]` discards negative entries and returns a flattened 1-D array whose length depends on how many readings were non-negative.
- [ ] **C.** `X[X >= 0]` preserves the `(50, 10)` shape by substituting `NaN` for negative values.
- [ ] **D.** `np.where(X < 0, 0, X)` leaves non-negative entries unchanged while setting negative entries to `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `np.where(condition, x, y)` outputs an array of the exact same shape as the broadcast condition/inputs `(50, 10)`.
- **Option B (Correct):** Applying a 2-D boolean mask `X[X >= 0]` extracts only matching elements into a 1-D vector.
- **Option C (Incorrect):** Boolean masking never inserts `NaN` to preserve 2-D geometry; it filters out `False` positions.
- **Option D (Correct):** Where `X < 0` is `True`, `0` is chosen; otherwise `X` is retained.

</details>

---

### 59. Question

In ML feature preprocessing on a `(100, 5)` array `X` (100 samples, 5 features), why does `X - X.mean(axis=0)` succeed while `X - X.mean(axis=1)` raises a `ValueError`?

- [ ] **A.** `X.mean(axis=0)` has shape `(5,)`, which broadcasts cleanly with `(100, 5)`; `X.mean(axis=1)` has shape `(100,)`, which fails trailing-dimension alignment (`5 != 100`) unless reshaped to `(100, 1)`.
- [ ] **B.** NumPy cannot compute `.mean(axis=1)` on arrays with 100 rows.
- [ ] **C.** `X.mean(axis=0)` returns a scalar while `X.mean(axis=1)` returns a string.
- [ ] **D.** Subtraction does not support broadcasting in NumPy; only `+` supports broadcasting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(5,)` pads left to `(1, 5)` and stretches across the 100 rows; `(100,)` pads left to `(1, 100)`, causing a trailing mismatch (`5` vs `100`). Reshaping row means to `(100, 1)` resolves it.
- **Option B (Incorrect):** `X.mean(axis=1)` computes fine; it is the broadcasting step `X - row_means` that fails without `(100, 1)`.
- **Option C (Incorrect):** `X.mean(axis=0)` returns a `(5,)` float array and `X.mean(axis=1)` returns a `(100,)` float array.
- **Option D (Incorrect):** Broadcasting works uniformly across all arithmetic operators (`+`, `-`, `*`, `/`, `**`, etc.).

</details>

---

### 60. Question

According to `Pre-Notes.md`, if you have a 1-D array of 100 measurement values (shape `(100,)`) and want to plot them as a 10×10 heatmap grid, which operation prepares the array?

- [ ] **A.** `arr.reshape(10, 10)`
- [ ] **B.** `arr.flatten()`
- [ ] **C.** `arr.sum(axis=0)`
- [ ] **D.** `np.linspace(0, 100, 10)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Reshaping `(100,)` into `(10, 10)` preserves all 100 values in a 10-row by 10-column grid suitable for a heatmap.
- **Option B (Incorrect):** `flatten()` produces a 1-D array, keeping shape `(100,)`.
- **Option C (Incorrect):** `sum(axis=0)` reduces the array to a single scalar.
- **Option D (Incorrect):** `np.linspace(0, 100, 10)` generates 10 new evenly spaced numbers rather than reorganizing existing data.

</details>

---

### 61. Question

Which statements accurately describe NumPy `dtype=bool` behavior? (Select every correct statement.)

- [ ] **A.** `np.zeros((2, 3), dtype=bool)` creates a 2×3 array filled entirely with `False`.
- [ ] **B.** `np.array([0, 1, -5, 0], dtype=bool)` evaluates to `[False, True, True, False]`.
- [ ] **C.** Only `1` converts to `True`; `-5` converts to `False`.
- [ ] **D.** `np.array([True, False, True]).sum()` evaluates to `2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `0` maps to `False` in boolean representation.
- **Option B (Correct):** Any non-zero number (`1`, `-5`) converts to `True`, while `0` converts to `False`.
- **Option C (Incorrect):** Any non-zero numeric value (positive or negative) is truthy (`True`) in NumPy `dtype=bool`.
- **Option D (Correct):** Summing a boolean array adds `1 + 0 + 1 = 2`.

</details>

---

### 62. Question

A trained scikit-learn model expects a 2-D `(n_samples, n_features)` array, and you have 4 feature values for a single user (`[10, 20, 30, 40]`). Why does `np.array([[10, 20, 30, 40]])` satisfy the 2-D shape requirement whereas `np.array([10, 20, 30, 40])` does not?

- [ ] **A.** `np.array([[10, 20, 30, 40]])` has shape `(1, 4)` (`ndim == 2`: 1 sample, 4 features), whereas `np.array([10, 20, 30, 40])` is 1-D with shape `(4,)` (`ndim == 1`).
- [ ] **B.** `np.array([[10, 20, 30, 40]])` converts integers to floats automatically.
- [ ] **C.** `np.array([10, 20, 30, 40])` creates a scalar of `ndim == 0`.
- [ ] **D.** Double brackets sort the 4 features in ascending order.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Single brackets create a 1-D vector `(4,)`; nested brackets create a 2-D 1-row × 4-column matrix `(1, 4)`.
- **Option B (Incorrect):** Both remain `int64`.
- **Option C (Incorrect):** `[10, 20, 30, 40]` has `ndim == 1`, not `0`.
- **Option D (Incorrect):** Brackets control nesting/dimensionality, not sorting.

</details>

---

### 63. Question

In `Pre-Notes.md`, which `np.random` function is paired with the "Bootstrap" use case (sampling elements from an existing array)?

- [ ] **A.** `np.random.rand(d0, d1)`
- [ ] **B.** `np.random.randn(d0, d1)`
- [ ] **C.** `np.random.choice(arr, size)`
- [ ] **D.** `np.random.seed(n)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `rand` generates uniform floats in `[0, 1)` (used e.g. for random weights).
- **Option B (Incorrect):** `randn` generates standard normal samples (used e.g. for noise/simulations).
- **Option C (Correct):** `np.random.choice(arr, size)` draws random samples from an existing array, which is the core operation of bootstrap resampling.
- **Option D (Incorrect):** `seed(n)` fixes the random number generator state for reproducibility.

</details>

---

### 64. Question

Which operations ALWAYS preserve the total number of elements (`.size`) of a NumPy array? (Select every correct statement.)

- [ ] **A.** `arr.reshape(...)`
- [ ] **B.** `arr.flatten()`
- [ ] **C.** `arr.ravel()`
- [ ] **D.** `arr.sum(axis=0)` (on a 2-D array with >1 row)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `reshape()` only alters dimension layout; total element count must remain identical.
- **Option B (Correct):** `flatten()` lays out all existing elements into a 1-D copy of the same `.size`.
- **Option C (Correct):** `ravel()` lays out all existing elements into a 1-D view/copy of the same `.size`.
- **Option D (Incorrect):** `sum(axis=0)` collapses the row axis, reducing `.size` from `rows × cols` down to `cols`.

</details>

---

### 65. Question

When `a = np.array([1, 2, 3, 4])` has `a.dtype == int64`, what `dtype` does `np.sqrt(a)` return?

- [ ] **A.** `int64` (truncated integers `[1, 1, 1, 2]`)
- [ ] **B.** `float64` (e.g., `[1., 1.41421356, 1.73205081, 2.]`)
- [ ] **C.** `bool`
- [ ] **D.** `str_`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `np.sqrt` does not truncate square roots to integers.
- **Option B (Correct):** Square roots of non-square integers like `2` and `3` are irrational real numbers, so `np.sqrt` promotes the output array to `float64`.
- **Option C (Incorrect):** `np.sqrt` returns numeric floating-point roots, not booleans.
- **Option D (Incorrect):** `np.sqrt` outputs numeric floats, not strings.

</details>

---

### 66. Question

You allocate a large blank canvas with `np.zeros((1000, 1000))` versus `np.zeros((1000, 1000), dtype=np.int8)` (where `float64` uses 8 bytes per element and `int8` uses 1 byte per element). Why does specifying `dtype` matter in large numerical tasks?

- [ ] **A.** Specifying `dtype=np.int8` reduces memory footprint by 8× (from ~8 MB to ~1 MB) when small integers suffice.
- [ ] **B.** `dtype=np.int8` turns the 2-D array into a 1-D Python list automatically.
- [ ] **C.** Default `np.zeros` already uses 1 byte per element (`bool`), so `dtype` never affects memory usage.
- [ ] **D.** `dtype=np.int8` increases the number of elements from 1,000,000 to 8,000,000.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `float64` (default for `np.zeros`) takes 8 bytes per element (~8 MB for 1M elements), whereas `int8` takes 1 byte per element (~1 MB).
- **Option B (Incorrect):** `dtype` changes per-element storage width, not array shape or container type.
- **Option C (Incorrect):** Default `np.zeros` uses `float64` (8 bytes per element), not `bool`.
- **Option D (Incorrect):** Total element count remains `1000 × 1000 = 1,000,000`.

</details>

---

### 67. Question

What happens if you run `np.arange(12).reshape(3, 5)`?

- [ ] **A.** NumPy pads the remaining 3 slots with zeros to complete the 3×5 matrix.
- [ ] **B.** NumPy drops elements `10` and `11` and fills a 3×3 matrix instead.
- [ ] **C.** NumPy raises `ValueError: cannot reshape array of size 12 into shape (3,5)`.
- [ ] **D.** NumPy creates a `(3, 4)` matrix and ignores `5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `reshape()` never pads with zeros; `3 × 5 = 15 != 12`.
- **Option B (Incorrect):** `reshape()` never discards elements.
- **Option C (Correct):** Total element count must remain exact (`rows × cols == 12`), so requesting `(3, 5)` (`15` slots) raises a `ValueError`.
- **Option D (Incorrect):** NumPy strictly respects the requested dimensions or raises an error.

</details>

---

### 68. Question

Which statements accurately compare `.flatten()` and `.ravel()` in data pipelines? (Select every correct statement.)

- [ ] **A.** `.flatten()` always allocates and returns an independent 1-D copy of the data.
- [ ] **B.** `.ravel()` returns a 1-D view of the original array whenever memory layout allows, avoiding an extra copy.
- [ ] **C.** Mutating an element of `arr.ravel()` can mutate the original array `arr` if a view was returned.
- [ ] **D.** `.ravel()` converts a 2-D array into a 2-D transposed matrix rather than 1-D.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `flatten()` guarantees a brand-new copy in memory.
- **Option B (Correct):** `ravel()` is memory-efficient because it returns a view when contiguous.
- **Option C (Correct):** Because a view shares the same underlying data buffer, writes through the raveled view propagate back to the source array.
- **Option D (Incorrect):** Both `flatten()` and `ravel()` produce 1-D arrays.

</details>

---

### 69. Question

Why does calling `sales.sum(axis=2)` on a 2-D `(3, 4)` array `sales` raise an `AxisError`?

- [ ] **A.** `axis=2` is only allowed with `.mean()`, not `.sum()`.
- [ ] **B.** A 2-D array (`ndim == 2`) only has valid axes `0` (rows) and `1` (columns), so `axis=2` is out of bounds.
- [ ] **C.** `sales` has integer dtype, and `axis=2` requires `float64`.
- [ ] **D.** `sum()` requires `axis` to be a tuple `(0, 1)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Valid axis bounds depend on `ndim`, not which aggregation method is called.
- **Option B (Correct):** Zero-based axis numbering gives a 2-D array axes `0` and `1`; requesting `axis=2` triggers `AxisError: axis 2 is out of bounds for array of dimension 2`.
- **Option C (Incorrect):** `dtype` has no bearing on valid axis indices.
- **Option D (Incorrect):** Single integer axes (`0` or `1`) are standard.

</details>

---

### 70. Question

Suppose `scores = np.array([70, 95, 88, 95, 60])` contains a tie for the highest score (`95` appears at indices `1` and `3`). What does `scores.argmax()` return?

- [ ] **A.** `[1, 3]` (all indices achieving the maximum)
- [ ] **B.** `1` (the index of the **first** occurrence of the maximum value)
- [ ] **C.** `3` (the index of the **last** occurrence of the maximum value)
- [ ] **D.** `95` (the tied maximum value)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `argmax()` always returns a single index (for 1-D arrays), not a list of tied indices.
- **Option B (Correct):** Per NumPy's `argmax` specification, when the maximum value occurs multiple times, the index corresponding to the **first** occurrence (`1`) is returned.
- **Option C (Incorrect):** It returns the first index (`1`), not the last (`3`).
- **Option D (Incorrect):** `95` is returned by `scores.max()`, not `scores.argmax()`.

</details>

---

### 71. Question

```python
import numpy as np
a = np.array([10, "20", 30, 40])
print(a)
print(type(a[0]))
```

What is printed by the code block above (matching cells 10–12 of the course notebook)?

- [ ] **A.** `[10 '20' 30 40]` and `<class 'int'>`
- [ ] **B.** `['10' '20' '30' '40']` and `<class 'numpy.str_'>`
- [ ] **C.** `[10 20 30 40]` and `<class 'numpy.int64'>`
- [ ] **D.** Raises `ValueError` due to mixed types

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** NumPy arrays cannot mix `int` and `str` elements in one array; all elements are coerced to strings.
- **Option B (Correct):** As observed in notebook cells 11–12, `print(a)` prints `['10' '20' '30' '40']` and `type(a[0])` is `<class 'numpy.str_'>`.
- **Option C (Incorrect):** `"20"` is not parsed into an integer.
- **Option D (Incorrect):** Mixed scalar types silently coerce rather than raising a `ValueError`.

</details>

---

### 72. Question

```python
import numpy as np
a = np.array([10, 20.8, 30, 40])
print(a)
print(type(a[0]))
```

What is printed by the code block above (matching cells 13–15 of the course notebook)?

- [ ] **A.** `[10 20 30 40]` and `<class 'numpy.int64'>`
- [ ] **B.** `[10.  20.8 30.  40. ]` and `<class 'numpy.float64'>`
- [ ] **C.** `[10, 20.8, 30, 40]` and `<class 'float'>`
- [ ] **D.** `['10' '20.8' '30' '40']` and `<class 'numpy.str_'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** NumPy upcasts integers to floats rather than truncating `20.8`.
- **Option B (Correct):** Mixing `int` and `float` upcasts the whole array to `float64`, printing `[10.  20.8 30.  40. ]` with element type `numpy.float64`.
- **Option C (Incorrect):** NumPy array printing omits commas between elements and stores `numpy.float64` scalars, not Python `float`.
- **Option D (Incorrect):** Numeric mixing promotes to `float64`, not string.

</details>

---

### 73. Question

```python
import numpy as np
d = np.array([[10, 20, 30, 40]])
e = np.array([[10, 20, 30, 40], [50, 60, 70, 80]])
print(d.shape, d.ndim)
print(e.shape, e.ndim)
```

Which outputs are produced by the notebook snippet above?

- [ ] **A.** `(4,) 1` and `(2, 4) 2`
- [ ] **B.** `(1, 4) 2` and `(2, 4) 2`
- [ ] **C.** `(4, 1) 2` and `(4, 2) 2`
- [ ] **D.** `(1, 4) 1` and `(2, 4) 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Double brackets `[[10, 20, 30, 40]]` make `d` a 2-D array of 1 row and 4 columns, not 1-D `(4,)`.
- **Option B (Correct):** `d` has shape `(1, 4)` and `ndim == 2`; `e` has 2 rows of 4 elements, giving shape `(2, 4)` and `ndim == 2`.
- **Option C (Incorrect):** Shape order is `(rows, columns)`, not `(columns, rows)`.
- **Option D (Incorrect):** Because `d.shape` has two dimensions `(1, 4)`, `d.ndim` is `2`, not `1`.

</details>

---

### 74. Question

```python
import numpy as np
f = np.array([[10, 20, 30, 40], [50, 60, 70, 80, 90]])
```

What is the exact runtime outcome when executing cell 39 of the course notebook shown above?

- [ ] **A.** `f` is created with shape `(2, 5)`, padding row 0 with `0`.
- [ ] **B.** `f` is created with shape `(2, 4)`, truncating `90`.
- [ ] **C.** Raises `ValueError: setting an array element with a sequence. The requested array has an inhomogeneous shape after 1 dimensions.`
- [ ] **D.** Creates a 1-D array `[10, 20, 30, 40, 50, 60, 70, 80, 90]` of shape `(9,)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** NumPy never pads ragged rows with zeros automatically.
- **Option B (Incorrect):** NumPy never silently truncates elements.
- **Option C (Correct):** Because row 0 has length 4 and row 1 has length 5, NumPy raises a `ValueError` reporting an inhomogeneous shape after 1 dimension.
- **Option D (Incorrect):** `np.array()` does not flatten ragged nested lists into 1-D.

</details>

---

### 75. Question

```python
import numpy as np
b1 = np.zeros((2, 3))
b2 = np.zeros((2, 3), dtype=int)
b3 = np.zeros((2, 3), dtype=str)
b4 = np.zeros((2, 3), dtype=bool)
```

Which statements accurately match the outputs of `b1` through `b4` in cells 44–55 of the notebook? (Select every correct statement.)

- [ ] **A.** `print(b1)` outputs floats `[[0. 0. 0.] [0. 0. 0.]]`.
- [ ] **B.** `print(b2)` outputs integers `[[0 0 0] [0 0 0]]`.
- [ ] **C.** `print(b3)` outputs empty strings `[['' '' ''] ['' '' '']]`.
- [ ] **D.** `print(b4)` outputs `[[True True True] [True True True]]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Default `dtype` for `np.zeros` is `float64`, shown with trailing dots `0.`.
- **Option B (Correct):** `dtype=int` stores integer zeros `0`.
- **Option C (Correct):** `dtype=str` fills the `(2, 3)` array with empty strings `''`.
- **Option D (Incorrect):** `0` converts to `False`, so `print(b4)` outputs all `False`, not `True`.

</details>

---

### 76. Question

```python
import numpy as np
s = np.arange(0, 10, 2)
l = np.linspace(0, 100, 5)
print(s)
print(l)
```

What are the exact printed arrays for `s` and `l`?

- [ ] **A.** `[0 2 4 6 8 10]` and `[  0.  20.  40.  60.  80. 100.]`
- [ ] **B.** `[0 2 4 6 8]` and `[  0.  25.  50.  75. 100.]`
- [ ] **C.** `[2 4 6 8 10]` and `[  0.  25.  50.  75.]`
- [ ] **D.** `[0 2 4 6 8]` and `[0 25 50 75 100]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `np.arange` excludes `10`, and `np.linspace(..., 5)` produces 5 numbers, not 6.
- **Option B (Correct):** `np.arange(0, 10, 2)` yields 5 integers `[0 2 4 6 8]`, and `np.linspace(0, 100, 5)` yields 5 evenly spaced floats `[  0.  25.  50.  75. 100.]`.
- **Option C (Incorrect):** `arange` starts at `0`, and `linspace` includes `100.`.
- **Option D (Incorrect):** `np.linspace` defaults to `float64` (`0.`), not integers.

</details>

---

### 77. Question

```python
import numpy as np
sales = np.array([
    [120, 135, 142, 158],
    [98, 110, 105, 121],
    [145, 152, 160, 171],
])
sales.sum()
```

What value does `sales.sum()` return in cell 65 of the course notebook? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1617`

#### Explanations:
- Row 0 sum: `120 + 135 + 142 + 158 = 555`
- Row 1 sum: `98 + 110 + 105 + 121 = 434`
- Row 2 sum: `145 + 152 + 160 + 171 = 628`
- Grand total: `555 + 434 + 628 = 1617` (returned as `np.int64(1617)`).

</details>

---

### 78. Question

```python
import numpy as np
a = np.array([10, 20, 30, 40, 50])
```

Which of the following slice expressions on `a` match their exact output arrays? (Select every correct statement.)

- [ ] **A.** `a[1:4]` returns `array([20, 30, 40])`.
- [ ] **B.** `a[:3]` returns `array([10, 20, 30])`.
- [ ] **C.** `a[-3:]` returns `array([30, 40, 50])`.
- [ ] **D.** `a[::2]` returns `array([20, 40])`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Indices `1, 2, 3` correspond to `20, 30, 40` (`stop=4` excluded).
- **Option B (Correct):** Indices `0, 1, 2` correspond to `10, 20, 30`.
- **Option C (Correct):** Index `-3` is `30`, so `-3:` slices `[30, 40, 50]`.
- **Option D (Incorrect):** `a[::2]` starts at index `0` with step `2`, returning `array([10, 30, 50])`, not `[20, 40]`.

</details>

---

### 79. Question

```python
import numpy as np
m = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
res = m[0:2, 1:]
```

What is the exact value and shape of `res`?

- [ ] **A.** `[[2, 3], [5, 6]]` with shape `(2, 2)`
- [ ] **B.** `[[1, 2], [4, 5]]` with shape `(2, 2)`
- [ ] **C.** `[[2, 3], [5, 6], [8, 9]]` with shape `(3, 2)`
- [ ] **D.** `[2, 3, 5, 6]` with shape `(4,)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0:2` selects rows `0` and `1`; `1:` selects columns `1` and `2`, yielding the top-right 2×2 block `[[2, 3], [5, 6]]`.
- **Option B (Incorrect):** Columns `0:2` would give `[[1, 2], [4, 5]]`, whereas `1:` starts at column index `1`.
- **Option C (Incorrect):** `0:2` excludes row index `2` (`[7, 8, 9]`).
- **Option D (Incorrect):** Rectangular 2-D slices preserve 2-D shape `(2, 2)` rather than flattening to `(4,)`.

</details>

---

### 80. Question

```python
import numpy as np
m = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
```

Which statements accurately describe the outputs of indexing `m` in cells 77–79 of the notebook? (Select every correct statement.)

- [ ] **A.** `m[1, 2]` evaluates to `6`.
- [ ] **B.** `m[0, :]` evaluates to `array([1, 2, 3])` with shape `(3,)`.
- [ ] **C.** `m[:, 1]` evaluates to `array([2, 5, 8])` with shape `(3,)`.
- [ ] **D.** `m[:, 1]` preserves 2-D shape `(3, 1)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Row `1` (`[4, 5, 6]`), column `2` is `6`.
- **Option B (Correct):** Integer row index `0` with full column slice `:` returns a 1-D `(3,)` array `[1, 2, 3]`.
- **Option C (Correct):** Full row slice `:` with integer column index `1` returns a 1-D `(3,)` array `[2, 5, 8]`.
- **Option D (Incorrect):** Using an integer `1` collapses that axis, returning 1-D `(3,)`; keeping `(3, 1)` would require a slice like `m[:, 1:2]`.

</details>

---

### 81. Question

```python
import numpy as np
temps = np.array([28, 31, 35, 29, 40, 22, 38, 33, 27, 41])
hot = temps[temps > 35]
print(hot)
print(temps.max(), temps.argmax())
```

What does the code above print?

- [ ] **A.** `[35 40 38 41]` and `41 10`
- [ ] **B.** `[40 38 41]` and `41 9`
- [ ] **C.** `[40 38 41]` and `9 41`
- [ ] **D.** `[40 38]` and `40 4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Strict `> 35` excludes `35`, and `argmax()` uses 0-based indexing (`9`, not `10`).
- **Option B (Correct):** Values strictly greater than `35` are `[40, 38, 41]`; the maximum is `41` located at 0-based index `9`.
- **Option C (Incorrect):** `temps.max()` returns `41` first, then `temps.argmax()` returns `9`.
- **Option D (Incorrect):** `41` is both `> 35` and the true maximum at index `9`.

</details>

---

### 82. Question

```python
import numpy as np
temps = np.array([28, 31, 35, 29, 40, 22, 38, 33, 27, 41])
```

In the notebook snippet above, why is `35` excluded from `temps[temps > 35]`, and how many elements would `temps[temps >= 35]` contain?

- [ ] **A.** `>` is a strict inequality (`35 > 35` is `False`); `temps[temps >= 35]` would contain `4` elements.
- [ ] **B.** `35` is excluded because it appears at an even index; `temps[temps >= 35]` would contain `3` elements.
- [ ] **C.** NumPy treats `>` identically to `>=`; `35` was skipped due to `int64` rounding.
- [ ] **D.** `temps[temps >= 35]` would contain `5` elements.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `35 > 35` evaluates to `False`, whereas `35 >= 35` is `True`, adding `35` to `[40, 38, 41]` for `4` total elements.
- **Option B (Incorrect):** Index parity has no effect on boolean comparisons.
- **Option C (Incorrect):** `>` and `>=` are distinct operators, and exact integers have no rounding error.
- **Option D (Incorrect):** Only four elements (`35, 40, 38, 41`) are `>= 35`.

</details>

---

### 83. Question

```python
import numpy as np
a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])
```

Which expressions match their exact outputs in cells 93–98 of the notebook? (Select every correct statement.)

- [ ] **A.** `a + b` produces `array([11, 22, 33, 44])`.
- [ ] **B.** `a > 2` produces `array([False, False, True, True])`.
- [ ] **C.** `[1, 2, 3] + [10, 20, 30]` produces `[1, 2, 3, 10, 20, 30]`.
- [ ] **D.** `[1, 2, 3] * 2` produces `[2, 4, 6]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** NumPy `+` performs element-wise addition `[1+10, 2+20, 3+30, 4+40]`.
- **Option B (Correct):** Element-wise comparison returns `False` for `1, 2` and `True` for `3, 4`.
- **Option C (Correct):** Python list `+` concatenates the two lists into one 6-element list.
- **Option D (Incorrect):** Python list `* 2` duplicates the list sequence to `[1, 2, 3, 1, 2, 3]`, NOT `[2, 4, 6]`.

</details>

---

### 84. Question

```python
import numpy as np
sa = np.array([
    [1, 2, 3, 4],
    [1, 2, 3, 4],
    [1, 2, 3, 4],
])
print(sa.sum(axis=0))
print(sa.sum(axis=1))
```

What does the code print?

- [ ] **A.** `[10 10 10]` and `[ 3  6  9 12]`
- [ ] **B.** `[ 3  6  9 12]` and `[10 10 10]`
- [ ] **C.** `30` and `[ 3  6  9 12]`
- [ ] **D.** `[1 2 3 4]` and `[3 3 3]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses `axis=0` and `axis=1`.
- **Option B (Correct):** `axis=0` sums down each of the 4 columns (`[3, 6, 9, 12]`, shape `(4,)`); `axis=1` sums across each of the 3 rows (`[10, 10, 10]`, shape `(3,)`).
- **Option C (Incorrect):** `30` is `sa.sum()` with no `axis`.
- **Option D (Incorrect):** Those are neither column sums nor row sums.

</details>

---

### 85. Question

```python
import numpy as np
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
row_bonus = np.array([10, 20, 30])
result = matrix + row_bonus
```

What is the second row (`result[1]`) of `result`?

- [ ] **A.** `[24, 25, 26]`
- [ ] **B.** `[14, 25, 36]`
- [ ] **C.** `[14, 15, 16]`
- [ ] **D.** Raises `ValueError` because shapes `(3, 3)` and `(3,)` cannot be broadcast

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding `20` to every element of row 1 assumes column-wise broadcasting, whereas `row_bonus` `(3,)` aligns on axis 1 (columns) and broadcasts across rows.
- **Option B (Correct):** `row_bonus` `[10, 20, 30]` is added to row 1 `[4, 5, 6]`, giving `[14, 25, 36]`.
- **Option C (Incorrect):** Only column 0 receives `10`; columns 1 and 2 receive `20` and `30`.
- **Option D (Incorrect):** `(3, 3)` and `(3,)` are broadcast-compatible (`(3,)` pads to `(1, 3)`).

</details>

---

### 86. Question

```python
import numpy as np
a = np.array([[10], [20], [30]])
b = np.array([[10, 20, 30, 40]])
c = a + b
```

What are `c.shape` and the last row `c[-1]`?

- [ ] **A.** `(3, 4)` and `[40, 50, 60, 70]`
- [ ] **B.** `(4, 3)` and `[40, 50, 60]`
- [ ] **C.** `(3, 1)` and `[40]`
- [ ] **D.** Raises `ValueError` because `(3, 1)` and `(1, 4)` do not match

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(3, 1)` and `(1, 4)` broadcast to `(3, 4)`. Row `-1` adds `30` to `[10, 20, 30, 40]`, yielding `[40, 50, 60, 70]`.
- **Option B (Incorrect):** Output shape takes the maximum along each axis: `(max(3,1), max(1,4)) = (3, 4)`.
- **Option C (Incorrect):** Size-1 dimensions stretch rather than staying `1`.
- **Option D (Incorrect):** Both dimensions have a `1` in one operand, so broadcasting succeeds cleanly.

</details>

---

### 87. Question

```python
import numpy as np
a = np.arange(12)
b = a.reshape(3, 4)
c = b.flatten()
```

Which statements about `a`, `b`, and `c` are true? (Select every correct statement.)

- [ ] **A.** `b[2, 1]` equals `9`.
- [ ] **B.** `b.shape` is `(3, 4)` and `c.shape` is `(12,)`.
- [ ] **C.** `c` equals `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]`.
- [ ] **D.** `b.ndim` is `1` and `c.ndim` is `2`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Row 0 is `[0,1,2,3]`, row 1 is `[4,5,6,7]`, row 2 is `[8,9,10,11]`, so `b[2, 1] == 9`.
- **Option B (Correct):** `b` is 3×4 (`(3, 4)`) and `c` is flattened back to 1-D (`(12,)`).
- **Option C (Correct):** Row-major flattening restores `[0, 1, ..., 11]`.
- **Option D (Incorrect):** `b` is 2-D (`ndim == 2`) and `c` is 1-D (`ndim == 1`).

</details>

---

### 88. Question

```python
import numpy as np
a = np.array([10, 20, 30, 40])
print(a.ndim)
print(a.shape())
```

What happens when this code runs?

- [ ] **A.** Prints `1` and `(4,)`.
- [ ] **B.** Prints `1`, then raises `TypeError: 'tuple' object is not callable`.
- [ ] **C.** Raises `AttributeError: 'numpy.ndarray' object has no attribute 'ndim'`.
- [ ] **D.** Prints `1` and `4`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `a.shape()` incorrectly invokes the tuple `a.shape` as a callable function.
- **Option B (Correct):** `print(a.ndim)` prints `1`, then `a.shape()` tries to call the tuple `(4,)`, raising `TypeError: 'tuple' object is not callable`.
- **Option C (Incorrect):** `ndim` is a valid attribute on all `ndarray` objects.
- **Option D (Incorrect):** `a.shape()` crashes with `TypeError`.

</details>

---

### 89. Question

```python
import time
import numpy as np

data_arr = np.arange(10_000_000)
start = time.time()
result_arr = data_arr * 2
end = time.time()
print(end - start)
```

Why does `data_arr * 2` finish in hundredths of a second while `[x * 2 for x in list(range(10_000_000))]` takes substantially longer?

- [ ] **A.** `np.arange` only creates lazy generators and delays multiplication until `print(result_arr)` is called.
- [ ] **B.** `data_arr` stores 10 million homogeneous integers contiguously, allowing `* 2` to run as a single vectorized C loop without per-element Python type checks.
- [ ] **C.** `data_arr * 2` modifies `data_arr` without reading its elements.
- [ ] **D.** `time.time()` pauses the clock during NumPy operations.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `np.arange` and `data_arr * 2` execute eagerly and materialize all 10 million elements in memory immediately.
- **Option B (Correct):** Contiguous fixed-width memory plus C-level vectorization eliminates Python's per-element bytecode loop and object pointer dereferencing.
- **Option C (Incorrect):** `data_arr * 2` reads every element and writes a new `result_arr` of 10 million doubled values.
- **Option D (Incorrect):** `time.time()` measures real wall-clock time accurately.

</details>

---

### 90. Question

```python
import numpy as np
scores = np.array([45, 72, 88, 55, 91, 63])
result = np.where(scores >= 60, "Pass", "Fail")
```

Which statements about `result` are true? (Select every correct statement.)

- [ ] **A.** `result.shape` is `(6,)`.
- [ ] **B.** `result[0]` is `'Fail'` and `result[1]` is `'Pass'`.
- [ ] **C.** `(result == "Pass").sum()` equals `4`.
- [ ] **D.** `result.dtype` is `int64`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `np.where` preserves the input shape `(6,)`.
- **Option B (Correct):** `45 >= 60` is `False` (`'Fail'`), and `72 >= 60` is `True` (`'Pass'`).
- **Option C (Correct):** The four passing scores are `72, 88, 91, 63`, so `4` elements equal `"Pass"`.
- **Option D (Incorrect):** Because `"Pass"` and `"Fail"` are strings, `result.dtype` is `<U4` (`numpy.str_`), not `int64`.

</details>

---

### 91. Question

```python
import numpy as np
m = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
buggy = m[0:2][1:]
```

A student meant to write `m[0:2, 1:]` (top-right 2×2 block), but accidentally wrote chained brackets `m[0:2][1:]`. What does `buggy` actually evaluate to?

- [ ] **A.** `array([[2, 3], [5, 6]])` with shape `(2, 2)`
- [ ] **B.** `array([[4, 5, 6]])` with shape `(1, 3)`
- [ ] **C.** `array([4, 5, 6])` with shape `(3,)`
- [ ] **D.** Raises `IndexError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is the output of `m[0:2, 1:]`, not chained slicing `m[0:2][1:]`.
- **Option B (Correct):** First `m[0:2]` slices rows `0` and `1` (`[[1, 2, 3], [4, 5, 6]]`, shape `(2, 3)`); then `[1:]` slices along axis 0 again (from row 1 onward), returning `[[4, 5, 6]]` with shape `(1, 3)`.
- **Option C (Incorrect):** Slicing with `1:` preserves the 2-D `(1, 3)` shape rather than collapsing to 1-D `(3,)`.
- **Option D (Incorrect):** Both slices are within bounds, so no `IndexError` occurs.

</details>

---

### 92. Question

```python
import numpy as np
sa = np.array([
    [1, 2, 3, 4],
    [1, 2, 3, 4],
    [1, 2, 3, 4],
])
print(sa.sum(axis=0).shape)
print(sa.sum(axis=1).shape)
```

What shapes are printed by the two `print` statements (matching cells 105–106 of the notebook)?

- [ ] **A.** `(3,)` and `(4,)`
- [ ] **B.** `(4,)` and `(3,)`
- [ ] **C.** `(1, 4)` and `(3, 1)`
- [ ] **D.** `()` and `()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps the collapsed dimensions.
- **Option B (Correct):** Summing along `axis=0` collapses the 3 rows, leaving shape `(4,)`; summing along `axis=1` collapses the 4 columns, leaving shape `(3,)`.
- **Option C (Incorrect):** `keepdims=False` is the default, so the summed axis is dropped rather than kept as size `1`.
- **Option D (Incorrect):** Scalar shape `()` only occurs when summing all axes (`sa.sum()`).

</details>

---

### 93. Question

```python
import numpy as np

np.random.seed(42)
x1 = np.random.randint(1, 100, size=5)
x2 = np.random.randint(1, 100, size=5)

np.random.seed(42)
x3 = np.random.randint(1, 100, size=5)
```

Which statements about `x1`, `x2`, and `x3` are guaranteed to be true? (Select every correct statement.)

- [ ] **A.** `np.array_equal(x1, x3)` is `True` because the seed was reset to `42` before generating `x3`.
- [ ] **B.** `x1` and `x2` are guaranteed to be identical because both followed `seed(42)`.
- [ ] **C.** `x2` advances from the generator state left after `x1`, so `x2` will generally differ from `x1`.
- [ ] **D.** Every element in `x1`, `x2`, and `x3` is strictly less than `100` and greater than or equal to `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Resetting `np.random.seed(42)` restores the exact same PRNG state, making `x3` identical to `x1`.
- **Option B (Incorrect):** Only the first draw after `seed(42)` repeats; subsequent draws advance the PRNG state.
- **Option C (Correct):** `x2` consumes the next 5 numbers from the stream, differing from `x1`.
- **Option D (Correct):** `np.random.randint(1, 100, ...)` draws from `[1, 100)` (`1` inclusive, `100` exclusive).

</details>

---

### 94. Question

```python
import numpy as np
a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30])
c = a + b
```

What is the exact exception raised when executing `a + b`?

- [ ] **A.** `TypeError: unsupported operand type(s) for +`
- [ ] **B.** `ValueError: operands could not be broadcast together with shapes (4,) (3,)`
- [ ] **C.** `IndexError: shape mismatch`
- [ ] **D.** No error; `c` becomes `[11, 22, 33, 4]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both operands are `int64` arrays supporting `+`; the issue is shape incompatibility, not type.
- **Option B (Correct):** NumPy compares `(4,)` and `(3,)`, sees `4 != 3` with neither equal to `1`, and raises `ValueError: operands could not be broadcast together with shapes (4,) (3,)`.
- **Option C (Incorrect):** Broadcasting failures raise `ValueError`, not `IndexError`.
- **Option D (Incorrect):** NumPy never implicitly pads the shorter array with `0` during addition.

</details>

---

### 95. Question

```python
import numpy as np
grid = np.arange(12).reshape(3, 4)
row_vector = grid.reshape(1, 12)
flat = grid.flatten()
```

How do `row_vector` and `flat` differ?

- [ ] **A.** `row_vector` is 2-D with shape `(1, 12)` and `ndim == 2`, whereas `flat` is 1-D with shape `(12,)` and `ndim == 1`.
- [ ] **B.** `row_vector` has 12 columns and 12 rows, whereas `flat` has 1 row.
- [ ] **C.** `row_vector` is a copy while `flat` is a view.
- [ ] **D.** `row_vector` and `flat` have identical `.shape` and `.ndim`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `reshape(1, 12)` creates a 2-D matrix with 1 row and 12 columns (`ndim == 2`), while `flatten()` collapses to a 1-D vector of shape `(12,)` (`ndim == 1`).
- **Option B (Incorrect):** `(1, 12)` has 1 row and 12 columns, not 12 rows.
- **Option C (Incorrect):** `reshape` typically returns a view, whereas `flatten` always returns a copy.
- **Option D (Incorrect):** `(1, 12)` (`ndim == 2`) differs from `(12,)` (`ndim == 1`).

</details>

---

### 96. Question

```python
import numpy as np
m = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
c1 = m[:, 1]
c2 = m[:, 1:2]
```

Compare `c1.shape` and `c2.shape`.

- [ ] **A.** Both `c1.shape` and `c2.shape` are `(3,)`.
- [ ] **B.** `c1.shape` is `(3,)` (`ndim == 1`), whereas `c2.shape` is `(3, 1)` (`ndim == 2`).
- [ ] **C.** `c1.shape` is `(3, 1)`, whereas `c2.shape` is `(3,)`.
- [ ] **D.** `c1.shape` is `(3,)` and `c2.shape` is `(3, 2)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Slice indexing `1:2` preserves the column axis with length `1`.
- **Option B (Correct):** Integer indexing (`1`) reduces dimensionality by 1, giving `(3,)`; slice indexing (`1:2`) preserves 2-D dimensionality, giving `(3, 1)`.
- **Option C (Incorrect):** This swaps `c1` and `c2`.
- **Option D (Incorrect):** `1:2` has stop `2` exclusive, so it selects only 1 column (`1`), not 2 columns.

</details>

---

### 97. Question

```python
import numpy as np
a = np.array([10, 20, 30, 40])
```

Which statements accurately match the Python `type(...)` checks on `a` and `a[0]`? (Select every correct statement.)

- [ ] **A.** `type(a)` is `numpy.ndarray`.
- [ ] **B.** `type(a[0])` is `numpy.int64` (on standard 64-bit integer arrays).
- [ ] **C.** `a[0]` evaluates to `10` (printed as `np.int64(10)` in NumPy 2.x repr).
- [ ] **D.** `type(a[0])` is `numpy.ndarray` of shape `(1,)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `a` itself is an instance of `numpy.ndarray`.
- **Option B (Correct):** Indexing a single element returns a NumPy scalar (`numpy.int64`), matching `a.dtype`.
- **Option C (Correct):** `a[0]` has numeric value `10` (`np.int64(10)`).
- **Option D (Incorrect):** Integer indexing `a[0]` returns a 0-D NumPy scalar, not a `(1,)` array (which would require `a[0:1]`).

</details>

---

### 98. Question

```python
import numpy as np
x = np.array([1, 2, 3, 4])
y = x + 1
z = x > 2
print(y)
print(z)
```

What two arrays are printed when executing `y = x + 1` and `z = x > 2`?

- [ ] **A.** `[2 3 4 5]` and `[False False  True  True]`
- [ ] **B.** `[1 2 3 4 1]` and `[3 4]`
- [ ] **C.** `[2 3 4 5]` and `[False  True  True  True]`
- [ ] **D.** `[1 2 3 4]` and `[False False False  True]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Scalar broadcasting `x + 1` adds `1` to each element (`[2, 3, 4, 5]`), and `x > 2` evaluates strictly greater than `2` (`[False, False, True, True]`).
- **Option B (Incorrect):** `+ 1` does not append `1`, and `x > 2` returns booleans rather than filtered values.
- **Option C (Incorrect):** `2 > 2` is `False`, not `True`.
- **Option D (Incorrect):** `x + 1` increments every element by `1`, and `3 > 2` is `True`.

</details>

---

### 99. Question

```python
import numpy as np
arr = np.zeros(2, 3)
```

A beginner forgets the inner parentheses when trying to create a 2×3 matrix of zeros and runs `np.zeros(2, 3)`. What happens?

- [ ] **A.** NumPy automatically treats `(2, 3)` as the shape and creates a 2×3 float matrix.
- [ ] **B.** NumPy raises `TypeError: Cannot interpret '3' as a data type`, because the second positional parameter of `np.zeros(shape, dtype=float)` is `dtype`, not the number of columns.
- [ ] **C.** NumPy creates a 1-D array `[0., 0., 3.]`.
- [ ] **D.** NumPy creates a 2×3 array filled with `3`s.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Multi-dimensional shape must be passed as a single tuple or list argument: `np.zeros((2, 3))`.
- **Option B (Correct):** `np.zeros`'s signature is `np.zeros(shape, dtype=float, ...)`, so passing `3` as the second positional argument passes `3` as `dtype`, triggering `TypeError: Cannot interpret '3' as a data type`.
- **Option C (Incorrect):** `3` is interpreted as an invalid `dtype`, not an element value.
- **Option D (Incorrect):** Filling with `3`s would require `np.full((2, 3), 3)`.

</details>

---

### 100. Question

```python
import numpy as np
np.random.seed(7)
units = np.random.randint(50, 200, size=20)
prices = np.random.uniform(100, 500, size=20).round(2)
revenue = units * prices
```

Which option accurately describes `units`, `prices`, and `revenue`?

- [ ] **A.** `units` is an integer array of shape `(20,)`; `prices` is a `float64` array of shape `(20,)`; `revenue` is a `float64` array of shape `(20,)`.
- [ ] **B.** `revenue` has shape `(20, 20)` because multiplying two 1-D arrays triggers an outer product.
- [ ] **C.** `prices` has integer `dtype` because `.round(2)` converts floats to integers.
- [ ] **D.** `revenue.sum().round(2)` returns a 20-element array.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `randint` produces a `(20,)` integer array, `uniform(...).round(2)` produces a `(20,)` `float64` array, and element-wise multiplication `int × float64` promotes `revenue` to `(20,)` `float64`.
- **Option B (Incorrect):** `*` on matching `(20,)` arrays is element-wise, yielding `(20,)`.
- **Option C (Incorrect):** `.round(2)` rounds floating-point values to 2 decimal places while preserving `float64` dtype.
- **Option D (Incorrect):** `revenue.sum()` collapses to a scalar total, so `.round(2)` returns a single rounded scalar.

</details>

---

### 101. Question

How many total elements (`.size`) are contained in a 3-D NumPy array of shape `(4, 5, 3)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `60`

#### Explanations:
- The total number of elements is the product of all dimension sizes in `.shape`:
- `4 × 5 × 3 = 60` elements.

</details>

---

### 102. Question

```python
import numpy as np
arr = np.linspace(10, 50, 9)
```

What is the constant numerical spacing between any two consecutive elements of `arr`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- `np.linspace(start, stop, num)` places `num` points evenly across `[start, stop]`, creating `num - 1` equal intervals.
- Step spacing = `(50 - 10) / (9 - 1) = 40 / 8 = 5` (producing `[10., 15., 20., 25., 30., 35., 40., 45., 50.]`).

</details>

---

### 103. Question

```python
import numpy as np
arr = np.zeros((100, 200))
```

Which statements accurately describe `arr` (assuming default `float64`, where each `float64` occupies 8 bytes)? (Select every correct statement.)

- [ ] **A.** `arr.size` equals `20,000`.
- [ ] **B.** `arr.nbytes` (total memory for data buffer) equals `160,000` bytes.
- [ ] **C.** `arr.ndim` equals `2`.
- [ ] **D.** `arr.dtype` is `int64`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `100 × 200 = 20,000` elements.
- **Option B (Correct):** `20,000 elements × 8 bytes/element = 160,000` bytes.
- **Option C (Correct):** The shape `(100, 200)` has `2` dimensions.
- **Option D (Incorrect):** `np.zeros` defaults to `float64`, not `int64`.

</details>

---

### 104. Question

```python
import numpy as np
sales = np.array([
    [110, 142, 152, 158],
    [98, 110, 105, 120],
    [121, 145, 152, 160],
])
```

What is the value of `sales.sum(axis=0)[2]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `409`

#### Explanations:
- `sales.sum(axis=0)` collapses rows to produce one sum per column (`[329, 397, 409, 438]`).
- Index `2` corresponds to the third column: `152 + 105 + 152 = 409`.

</details>

---

### 105. Question

```python
import numpy as np
scores = np.array([78, 85, 92, 88, 76, 90, 81, 95, 87, 83, 79, 91])
matrix = scores.reshape(3, 4)
row_means = matrix.mean(axis=1)
```

What is the value of `row_means[0]`?

- [ ] **A.** `80.50`
- [ ] **B.** `85.75`
- [ ] **C.** `85.50`
- [ ] **D.** `89.25`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(78 + 85 + 92 + 88) / 4` is higher than `80.50` (`343 / 4 = 85.75`).
- **Option B (Correct):** Row `0` is `[78, 85, 92, 88]`; its sum is `343`, and `343 / 4 = 85.75`.
- **Option C (Incorrect):** `85.50` is `row_means[1]` (`(76 + 90 + 81 + 95) / 4 = 342 / 4`).
- **Option D (Incorrect):** `89.25` is not the mean of any row in `matrix`.

</details>

---

### 106. Question

How many elements are in the array returned by `np.arange(5, 50, 4)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
- Starting at `5` and incrementing by `4` while strictly less than `50` produces:
- `[5, 9, 13, 17, 21, 25, 29, 33, 37, 41, 45, 49]`.
- Count = `⌈(50 - 5) / 4⌉ = ⌈45 / 4⌉ = 12` elements.

</details>

---

### 107. Question

Which of the following NumPy broadcasting combinations succeed and produce the stated output shape? (Select every correct statement.)

- [ ] **A.** Shape `(5, 1, 4)` added to `(1, 3, 4)` produces shape `(5, 3, 4)`.
- [ ] **B.** Shape `(2, 3, 4)` added to `(4,)` produces shape `(2, 3, 4)`.
- [ ] **C.** Shape `(2, 3, 4)` added to `(3, 1)` produces shape `(2, 3, 4)`.
- [ ] **D.** Shape `(2, 3, 4)` added to `(2, 3)` produces shape `(2, 3, 4)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(5, 1, 4)` and `(1, 3, 4)` align axis-by-axis (`5 vs 1`, `1 vs 3`, `4 vs 4`) -> `(5, 3, 4)`.
- **Option B (Correct):** `(4,)` left-pads to `(1, 1, 4)` and stretches across axes 0 and 1 -> `(2, 3, 4)`.
- **Option C (Correct):** `(3, 1)` left-pads to `(1, 3, 1)` and stretches to match `(2, 3, 4)`.
- **Option D (Incorrect):** `(2, 3)` left-pads to `(1, 2, 3)`, failing on trailing axes (`4` vs `3` and `3` vs `2`).

</details>

---

### 108. Question

```python
import numpy as np
a = np.array([
    [10, 25, 30],
    [15, 20, 45],
])
count = (a > 20).sum()
```

What integer value does `count` hold? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
- Evaluating `a > 20` element-wise gives `[[False, True, True], [False, False, True]]`.
- Note that `20 > 20` is `False` (strict inequality).
- Summing the `True` entries (`25`, `30`, `45`) yields `3`.

</details>

---

### 109. Question

```python
import numpy as np
a = np.arange(1, 13).reshape(3, 4)
total = a[1:, ::2].sum()
```

What value does `total` equal?

- [ ] **A.** `28`
- [ ] **B.** `32`
- [ ] **C.** `36`
- [ ] **D.** `20`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `28` omits or mis-slices one element.
- **Option B (Correct):** `a` is `[[1,2,3,4], [5,6,7,8], [9,10,11,12]]`. `a[1:, ::2]` selects rows `1` and `2` and columns `0` and `2`, giving `[[5, 7], [9, 11]]`. Their sum is `5 + 7 + 9 + 11 = 32`.
- **Option C (Incorrect):** `36` is the sum of `[6, 8, 10, 12]` (`a[1:, 1::2]`).
- **Option D (Incorrect):** `20` is `9 + 11` (row 2 only).

</details>

---

### 110. Question

```python
import numpy as np
col = np.array([[5], [10], [15]])
row = np.array([[2, 4, 6, 8]])
res = col * row
```

What is the value of `res[2, 3]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `120`

#### Explanations:
- `col` has shape `(3, 1)` and `row` has shape `(1, 4)`, so `col * row` broadcasts to shape `(3, 4)`.
- Element `res[2, 3]` multiplies row index `2` of `col` (`15`) by column index `3` of `row` (`8`):
- `15 × 8 = 120`.

</details>

---

### 111. Question

```python
import numpy as np
x = np.arange(10, 70, 10).reshape(2, 3)
```

Which statements about `x` are true? (Select every correct statement.)

- [ ] **A.** `x.mean(axis=0)` equals `array([25., 35., 45.])`.
- [ ] **B.** `x.argmax()` equals `5`.
- [ ] **C.** `x.sum(axis=1)` equals `array([60, 150])`.
- [ ] **D.** `x.flatten()[4]` equals `40`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `x` is `[[10, 20, 30], [40, 50, 60]]`; column means are `(10+40)/2=25.`, `(20+50)/2=35.`, `(30+60)/2=45.`.
- **Option B (Correct):** Without an `axis` argument, `argmax()` flattens in row-major order and returns index `5` (for `60`).
- **Option C (Correct):** Row sums are `10+20+30 = 60` and `40+50+60 = 150`.
- **Option D (Incorrect):** `x.flatten()` is `[10, 20, 30, 40, 50, 60]`, so index `4` is `50`, not `40`.

</details>

---

### 112. Question

A `float64` NumPy array occupies 8 bytes per element. How many megabytes (where 1 MB = 1,000,000 bytes) does a 1-D `float64` NumPy array of `500,000` elements occupy? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- Total bytes = `500,000 elements × 8 bytes/element = 4,000,000 bytes`.
- Converting to megabytes (1 MB = 1,000,000 bytes): `4,000,000 / 1,000,000 = 4` MB.

</details>

---

### 113. Question

```python
import numpy as np
a = np.array([10, 20, 30, 40, 50])
b = a[1:4]
b[0] = 99
print(a[1])
```

What does `print(a[1])` output?

- [ ] **A.** `20`
- [ ] **B.** `99`
- [ ] **C.** `30`
- [ ] **D.** Raises `ValueError: assignment destination is read-only`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Basic slicing (`a[1:4]`) in NumPy returns a **view** sharing the same memory buffer, not an independent copy.
- **Option B (Correct):** `b[0]` aliases `a[1]`, so setting `b[0] = 99` updates `a[1]` to `99`.
- **Option C (Incorrect):** `30` is `a[2]` (`b[1]`).
- **Option D (Incorrect):** Slices of writable NumPy arrays are writable by default.

</details>

---

### 114. Question

```python
import numpy as np
m = np.arange(1, 10).reshape(3, 3)
```

Which expressions evaluate to `15`? (Select every correct statement.)

- [ ] **A.** `m[1, :].sum()`
- [ ] **B.** `m[:, 1].sum()`
- [ ] **C.** `m.diagonal().sum()`
- [ ] **D.** `m[0, :].sum()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Row 1 is `[4, 5, 6]`; `4 + 5 + 6 = 15`.
- **Option B (Correct):** Column 1 is `[2, 5, 8]`; `2 + 5 + 8 = 15`.
- **Option C (Correct):** The main diagonal is `[1, 5, 9]`; `1 + 5 + 9 = 15`.
- **Option D (Incorrect):** Row 0 is `[1, 2, 3]`; `1 + 2 + 3 = 6`.

</details>

---

### 115. Question

```python
import numpy as np
arr = np.arange(24).reshape(2, 3, -1)
```

What is the inferred size of the last dimension (`arr.shape[2]`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- `np.arange(24)` has `24` total elements.
- Reshaping to `(2, 3, -1)` fixes `2 × 3 = 6` along the first two axes.
- The `-1` axis is inferred as `24 / 6 = 4`, giving shape `(2, 3, 4)`.

</details>

---

### 116. Question

```python
import numpy as np
vals = np.array([10, 25, 40, 15, 30])
out = np.where(vals >= 25, vals * 2, 0)
```

Which statements accurately describe `out`? (Select every correct statement.)

- [ ] **A.** `out.sum()` equals `190`.
- [ ] **B.** `(out > 0).sum()` equals `3`.
- [ ] **C.** `out.max()` equals `80` and `out.argmax()` equals `2`.
- [ ] **D.** `out[1]` equals `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `vals >= 25` holds at `25, 40, 30`, giving `out = [0, 50, 80, 0, 60]`; sum is `50 + 80 + 60 = 190`.
- **Option B (Correct):** Three elements (`50, 80, 60`) are `> 0`.
- **Option C (Correct):** The maximum value is `80` at index `2`.
- **Option D (Incorrect):** `vals[1] = 25` satisfies `>= 25`, so `out[1]` is `25 × 2 = 50`, not `0`.

</details>

---

### 117. Question

```python
import numpy as np
x = np.array([10, 20, 30, 40, 50])
scaled = (x - x.mean()) / x.std()
```

Using NumPy's population standard deviation (`σ = √200 ≈ 14.1421`), what is `round(scaled[4], 2)`?

- [ ] **A.** `1.00`
- [ ] **B.** `1.41`
- [ ] **C.** `2.00`
- [ ] **D.** `0.71`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1.00` would occur if `std` were `20`, whereas population `std` of `[10, 20, 30, 40, 50]` is `√((400+100+0+100+400)/5) = √200 ≈ 14.1421`.
- **Option B (Correct):** `x.mean()` is `30`. For `x[4] = 50`, `(50 - 30) / √200 = 20 / 14.1421... = √2 ≈ 1.41`.
- **Option C (Incorrect):** `2.00` would require `std = 10`.
- **Option D (Incorrect):** `0.71` (`1/√2`) corresponds to `scaled[3]` (`(40 - 30) / √200`).

</details>

---

### 118. Question

```python
import numpy as np
A = np.array([[2, 4], [6, 8]])
B = np.array([10, 20])
total = (A + B).sum()
```

What integer value does `total` equal? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `80`

#### Explanations:
- Broadcasting `B` (`[10, 20]`) across both rows of `A` produces `[[12, 24], [16, 28]]`.
- Summing all four entries: `12 + 24 + 16 + 28 = 80` (equivalently `A.sum() + 2 * B.sum() = 20 + 60 = 80`).

</details>

---

### 119. Question

```python
import numpy as np
vol = np.zeros((4, 5, 6))
```

Which expressions produce the stated output shapes when indexing or slicing `vol`? (Select every correct statement.)

- [ ] **A.** `vol[0].shape` is `(5, 6)`.
- [ ] **B.** `vol[:, 1, :].shape` is `(4, 6)`.
- [ ] **C.** `vol[0:1, :, :].shape` is `(1, 5, 6)`.
- [ ] **D.** `vol[:, :, 2:4].shape` is `(4, 5, 3)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Integer indexing axis 0 drops that axis, leaving `(5, 6)`.
- **Option B (Correct):** Integer indexing axis 1 drops axis 1, leaving `(4, 6)`.
- **Option C (Correct):** Slice `0:1` keeps axis 0 with length `1`, leaving `(1, 5, 6)`.
- **Option D (Incorrect):** Slice `2:4` selects indices `2` and `3` (length `2`), giving `(4, 5, 2)`, not `(4, 5, 3)`.

</details>

---

### 120. Question

```python
import numpy as np
temps = np.array([28, 31, 35, 29, 40, 22, 38, 33, 27, 41])
above_avg_sum = temps[temps > temps.mean()].sum()
```

What is `above_avg_sum`?

- [ ] **A.** `154`
- [ ] **B.** `187`
- [ ] **C.** `119`
- [ ] **D.** `324`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `154` omits `33` (`35 + 40 + 38 + 41 = 154`), forgetting that `33 > 32.4` is `True`.
- **Option B (Correct):** `temps.sum() = 324`, so `temps.mean() = 32.4`. Elements strictly greater than `32.4` are `[35, 40, 38, 33, 41]`, and their sum is `35 + 40 + 38 + 33 + 41 = 187`.
- **Option C (Incorrect):** `119` omits both `35` and `33`.
- **Option D (Incorrect):** `324` is the sum of all 10 elements before filtering.

</details>

---

### 121. Question

Which code snippets create a 2-D `ndarray` of shape `(3, 4)`? (Select every correct statement.)

- [ ] **A.** `np.zeros((3, 4))`
- [ ] **B.** `np.arange(12).reshape(3, -1)`
- [ ] **C.** `np.array([[1], [2], [3]]) + np.array([10, 20, 30, 40])`
- [ ] **D.** `np.linspace(0, 11, 12).reshape(4, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Directly constructs a `(3, 4)` array of zeros.
- **Option B (Correct):** `12` elements reshaped with `3` rows infers `4` columns -> `(3, 4)`.
- **Option C (Correct):** `(3, 1)` added to `(4,)` (left-padded to `(1, 4)`) broadcasts to `(3, 4)`.
- **Option D (Incorrect):** `.reshape(4, 3)` creates shape `(4, 3)` (4 rows, 3 columns), not `(3, 4)`.

</details>

---

### 122. Question

What is the exact sum of all elements in `np.arange(0, 20, 3)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `63`

#### Explanations:
- `np.arange(0, 20, 3)` generates `[0, 3, 6, 9, 12, 15, 18]`.
- Adding them: `0 + 3 + 6 + 9 + 12 + 15 + 18 = 63`.

</details>

---

### 123. Question

```python
import numpy as np
a = np.array([2, 4, 6, 8])
b = np.array([1, 2, 3, 4])
q = a / b
```

What are `q.dtype` and `q.sum()`?

- [ ] **A.** `int64` and `8`
- [ ] **B.** `float64` and `8.0`
- [ ] **C.** `float64` and `4.0`
- [ ] **D.** `int64` and `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** True division `/` in Python/NumPy always returns floating-point (`float64`) for integer inputs, not `int64`.
- **Option B (Correct):** Element-wise division gives `array([2., 2., 2., 2.])` with `dtype == float64`, and its sum is `8.0`.
- **Option C (Incorrect):** `2.0 × 4 = 8.0`, not `4.0`.
- **Option D (Incorrect):** `2` is a single element of `q`, not the sum.

</details>

---

### 124. Question

```python
import numpy as np
M = np.arange(1, 13).reshape(3, 4)
```

Which statements accurately match axis-based aggregations on `M`? (Select every correct statement.)

- [ ] **A.** `M.sum(axis=0)` returns `array([15, 18, 21, 24])`.
- [ ] **B.** `M.sum(axis=1)` returns `array([10, 26, 42])`.
- [ ] **C.** `M.max(axis=1)` returns `array([4, 8, 12])`.
- [ ] **D.** `M.argmax(axis=0)` returns `array([0, 0, 0, 0])`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `M` is `[[1,2,3,4], [5,6,7,8], [9,10,11,12]]`. Column sums are `1+5+9=15`, `2+6+10=18`, `3+7+11=21`, `4+8+12=24`.
- **Option B (Correct):** Row sums are `1+2+3+4=10`, `5+6+7+8=26`, `9+10+11+12=42`.
- **Option C (Correct):** Each row's maximum is its last element: `[4, 8, 12]`.
- **Option D (Incorrect):** The maximum in every column occurs in the last row (row index `2`), so `M.argmax(axis=0)` returns `array([2, 2, 2, 2])`, not `[0, 0, 0, 0]`.

</details>

---

### 125. Question

```python
import numpy as np
X = np.random.randn(1000, 12)
X_std = (X - X.mean(axis=0)) / X.std(axis=0)
```

In this feature standardization pipeline (where `float64` takes 8 bytes per element and 1 KB = 1,000 bytes), what are `X.mean(axis=0).shape`, `X_std.shape`, and `X_std.nbytes / 1000`?

- [ ] **A.** `(1000,)`, `(1000, 12)`, and `12.0` KB
- [ ] **B.** `(12,)`, `(1000, 12)`, and `96.0` KB
- [ ] **C.** `(12,)`, `(12, 1000)`, and `96.0` KB
- [ ] **D.** `(1000, 12)`, `(1000, 12)`, and `48.0` KB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `axis=0` collapses rows to give 12 feature means `(12,)`, not `(1000,)`, and `1000 × 12 × 8 = 96,000` bytes = `96.0` KB.
- **Option B (Correct):** `X.mean(axis=0)` has shape `(12,)`; subtracting and dividing via broadcasting preserves `(1000, 12)`; and `1000 × 12 = 12,000` `float64` elements × `8` bytes = `96,000` bytes = `96.0` KB.
- **Option C (Incorrect):** Broadcasting preserves `X`'s shape `(1000, 12)`, not `(12, 1000)`.
- **Option D (Incorrect):** `X.mean(axis=0)` reduces dimensionality to `(12,)`, and `float64` uses 8 bytes (96 KB), not 4 bytes (48 KB).

</details>
