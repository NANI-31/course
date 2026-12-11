### 1. Question

```python
import numpy as np
arr = np.zeros((25, 40), dtype=np.float64)
```

How many bytes (`arr.nbytes`) does the data buffer of `arr` occupy, given that each `float64` element takes 8 bytes? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8000`

#### Explanations:
- Number of elements: `arr.size = 25 × 40 = 1,000`.
- Item size for `float64`: `8` bytes.
- Total buffer size: `1,000 × 8 = 8000` bytes.

</details>

---

### 2. Question

```python
import numpy as np
a = np.zeros((3, 4), dtype=np.int64)
```

Assuming standard C-contiguous row-major layout (`itemsize = 8` bytes for `int64`), what tuple does `a.strides` return?

- [ ] **A.** `(24, 8)`
- [ ] **B.** `(32, 8)`
- [ ] **C.** `(8, 32)`
- [ ] **D.** `(12, 8)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `24` bytes (`3 × 8`) would apply if there were 3 columns, not 4.
- **Option B (Correct):** Moving 1 column along axis 1 advances `8` bytes; moving 1 row along axis 0 skips all 4 columns (`4 × 8 = 32` bytes), giving strides `(32, 8)`.
- **Option C (Incorrect):** `(8, 32)` corresponds to Fortran (column-major) order, not NumPy's default C-order.
- **Option D (Incorrect):** `12` is the total element count (`3 × 4`), not a byte stride.

</details>

---

### 3. Question

```python
import numpy as np
seq = np.arange(4, 31, 5)
```

What are the exact elements and length of `seq`?

- [ ] **A.** `[4, 9, 14, 19, 24, 29]` with length `6`
- [ ] **B.** `[4, 9, 14, 19, 24, 29, 31]` with length `7`
- [ ] **C.** `[4, 9, 14, 19, 24]` with length `5`
- [ ] **D.** `[9, 14, 19, 24, 29]` with length `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Starting at `4` and stepping by `5` while strictly `< 31` generates `4, 9, 14, 19, 24, 29` (`6` elements).
- **Option B (Incorrect):** `29 + 5 = 34 ≥ 31`, and `np.arange` never appends `stop = 31`.
- **Option C (Incorrect):** `29` is strictly less than `31`, so it is included.
- **Option D (Incorrect):** `start = 4` is inclusive, so `4` is the first element.

</details>

---

### 4. Question

```python
import numpy as np
lin = np.linspace(12, 48, 7)
```

What numeric value sits at index `4` (`lin[4]`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `36`

#### Explanations:
- `np.linspace(12, 48, 7)` divides `[12, 48]` into `7 - 1 = 6` equal intervals.
- Interval step = `(48 - 12) / 6 = 36 / 6 = 6`.
- Values: `[12., 18., 24., 30., 36., 42., 48.]`.
- Value at index `4`: `12 + 4 × 6 = 36`.

</details>

---

### 5. Question

```python
import numpy as np
A = np.array([[2, 5, 8],
              [1, 4, 7]])
b = np.array([10, 20, 30])
C = A + b
```

What is row `1` (`C[1]`) of the resulting array?

- [ ] **A.** `[21, 24, 27]`
- [ ] **B.** `[11, 24, 37]`
- [ ] **C.** `[12, 25, 38]`
- [ ] **D.** Raises `ValueError` due to shape mismatch

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding `20` to all elements of row 1 assumes row-wise scalar broadcasting rather than column-aligned broadcasting.
- **Option B (Correct):** `b` (`(3,)`) broadcasts across both rows of `A` (`(2, 3)`), adding `[10, 20, 30]` to row 1 `[1, 4, 7]` to yield `[11, 24, 37]`.
- **Option C (Incorrect):** `[12, 25, 38]` is row `0` (`C[0]`), not row `1`.
- **Option D (Incorrect):** `(2, 3)` and `(3,)` are broadcast-compatible.

</details>

---

### 6. Question

```python
import numpy as np
c = np.array([[3], [6], [9]])
r = np.array([[2, 5, 10]])
M = c * r
```

What is the value of `M[1, 2]`?

- [ ] **A.** `15`
- [ ] **B.** `30`
- [ ] **C.** `60`
- [ ] **D.** `90`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `15` is `3 × 5` (`M[0, 1]`).
- **Option B (Incorrect):** `30` is `6 × 5` (`M[1, 1]`) or `3 × 10` (`M[0, 2]`).
- **Option C (Correct):** `c` `(3, 1)` × `r` `(1, 3)` broadcasts to `(3, 3)`. Entry `M[1, 2]` multiplies `c[1, 0] = 6` by `r[0, 2] = 10`, giving `60`.
- **Option D (Incorrect):** `90` is `9 × 10` (`M[2, 2]`).

</details>

---

### 7. Question

```python
import numpy as np
M = np.array([
    [15, 25, 10],
    [30, 20, 40],
    [5, 35, 50],
])
```

What integer value does `M.sum(axis=0)[1]` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `80`

#### Explanations:
- `M.sum(axis=0)` collapses rows, returning one sum per column: `[15+30+5, 25+20+35, 10+40+50] = [50, 80, 100]`.
- Index `1` selects the middle column sum: `25 + 20 + 35 = 80`.

</details>

---

### 8. Question

```python
import numpy as np
M = np.array([
    [12, 18, 24],
    [30, 36, 42],
])
```

What array does `M.mean(axis=1)` return?

- [ ] **A.** `array([21., 27., 33.])`
- [ ] **B.** `array([18., 36.])`
- [ ] **C.** `array([54., 108.])`
- [ ] **D.** `27.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[21., 27., 33.]` is `M.mean(axis=0)` (column means).
- **Option B (Correct):** `axis=1` collapses columns to compute each row's mean: `(12+18+24)/3 = 18.` and `(30+36+42)/3 = 36.`.
- **Option C (Incorrect):** `[54., 108.]` is `M.sum(axis=1)`, not `mean`.
- **Option D (Incorrect):** `27.0` is the scalar overall `M.mean()`.

</details>

---

### 9. Question

```python
import numpy as np
S = np.array([
    [14, 29, 18],
    [33, 21, 33],
    [19, 45, 27],
])
```

What do `S.max(axis=0)` and `S.argmax(axis=0)` return respectively?

- [ ] **A.** `array([33, 45, 33])` and `array([1, 2, 1])`
- [ ] **B.** `array([29, 33, 45])` and `array([1, 0, 1])`
- [ ] **C.** `array([33, 45, 33])` and `array([1, 2, 2])`
- [ ] **D.** `45` and `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Down each column: col 0 max is `33` (row `1`), col 1 max is `45` (row `2`), col 2 max is `33` (row `1`).
- **Option B (Incorrect):** `[29, 33, 45]` is `S.max(axis=1)` (row maxima).
- **Option C (Incorrect):** In col 2 (`[18, 33, 27]`), the maximum `33` is at row index `1`, not `2`.
- **Option D (Incorrect):** `45` and `7` are `S.max()` and `S.argmax()` with no `axis`.

</details>

---

### 10. Question

```python
import numpy as np
x = np.array([12, 18, 25, 30, 35, 18, 42, 15])
```

Which boolean mask count expressions evaluate to the stated integer? (Select every correct statement.)

- [ ] **A.** `(x >= 18).sum()` equals `6`.
- [ ] **B.** `((x > 15) & (x < 35)).sum()` equals `4`.
- [ ] **C.** `(x == 18).sum()` equals `2`.
- [ ] **D.** `(x <= 15).sum()` equals `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Elements `>= 18` are `18, 25, 30, 35, 18, 42` (`6` elements).
- **Option B (Correct):** Elements strictly between `15` and `35` are `18, 25, 30, 18` (`4` elements).
- **Option C (Correct):** `18` appears twice (indices `1` and `5`).
- **Option D (Incorrect):** Elements `<= 15` are `12` and `15`, so `(x <= 15).sum()` equals `2`, not `1`.

</details>

---

### 11. Question

```python
import numpy as np
a = np.arange(10, 100, 10)
total = a[2:7:2].sum()
```

What value does `total` equal?

- [ ] **A.** `120`
- [ ] **B.** `150`
- [ ] **C.** `180`
- [ ] **D.** `220`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `120` sums only two elements (`50 + 70` or `30 + 90`).
- **Option B (Correct):** `a` is `[10, 20, 30, 40, 50, 60, 70, 80, 90]`. Slice `2:7:2` takes indices `2, 4, 6` -> `[30, 50, 70]`. Sum = `30 + 50 + 70 = 150`.
- **Option C (Incorrect):** `180` would add `80` or `30` extra.
- **Option D (Incorrect):** `220` is `30 + 50 + 70 + 70` or includes index `8` (`90` -> `240`).

</details>

---

### 12. Question

```python
import numpy as np
a = np.array([5, 10, 15, 20, 25, 30, 35])
sub = a[-4:-1]
```

What array does `sub` hold?

- [ ] **A.** `array([15, 20, 25])`
- [ ] **B.** `array([20, 25, 30])`
- [ ] **C.** `array([20, 25, 30, 35])`
- [ ] **D.** `array([35, 30, 25])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Index `-4` in a 7-element array is `7 - 4 = 3` (`20`), not `15`.
- **Option B (Correct):** Index `-4` is `3` (`20`) and stop index `-1` is `6` (`35`, excluded), yielding `[20, 25, 30]`.
- **Option C (Incorrect):** Stop index `-1` excludes the final element `35`.
- **Option D (Incorrect):** Without a negative step, slicing proceeds left-to-right.

</details>

---

### 13. Question

```python
import numpy as np
u = np.array([2, -3, 5])
v = np.array([4, 6, 1])
d = np.dot(u, v)
```

What scalar value does `np.dot(u, v)` return?

- [ ] **A.** `31`
- [ ] **B.** `-5`
- [ ] **C.** `5`
- [ ] **D.** `[-8, -18, 5]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `31` comes from `2×4 + 3×6 + 5×1` (ignoring the negative sign on `-3`).
- **Option B (Correct):** Dot product = `(2 × 4) + (-3 × 6) + (5 × 1) = 8 - 18 + 5 = -5`.
- **Option C (Incorrect):** `8 - 18 + 5` is `-5`, not `+5`.
- **Option D (Incorrect):** `np.dot` of two 1-D vectors sums the products into a scalar, not a 1-D array.

</details>

---

### 14. Question

```python
import numpy as np
P = np.array([[1, 2, 0],
              [3, -1, 4]])
Q = np.array([[2, 1, 0, -1],
              [0, 3, 2, 1],
              [5, 0, 1, 2]])
R = P @ Q
```

What are `R.shape` and the value of `R[1, 0]`?

- [ ] **A.** `(2, 4)` and `26`
- [ ] **B.** `(3, 3)` and `2`
- [ ] **C.** `(2, 4)` and `14`
- [ ] **D.** `(2, 3)` and `26`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(2, 3) @ (3, 4)` yields shape `(2, 4)`. `R[1, 0]` is the dot product of row 1 of `P` (`[3, -1, 4]`) and column 0 of `Q` (`[2, 0, 5]`): `(3 × 2) + (-1 × 0) + (4 × 5) = 6 + 0 + 20 = 26`.
- **Option B (Incorrect):** Inner dimension `3` contracts away, leaving `(2, 4)`, not `(3, 3)`.
- **Option C (Incorrect):** `14` comes from subtracting `6 + 0 - 20` or miscalculating `4 × 5`.
- **Option D (Incorrect):** Output columns equal `Q`'s column count (`4`), not `3`.

</details>

---

### 15. Question

```python
import numpy as np
d = np.array([2, 4, 6, 8, 10])
```

What are `d.mean()` and `d.var()` (NumPy's default population variance with `ddof=0`)?

- [ ] **A.** `6.0` and `8.0`
- [ ] **B.** `6.0` and `10.0`
- [ ] **C.** `5.0` and `8.0`
- [ ] **D.** `6.0` and `40.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mean = `(2+4+6+8+10)/5 = 6.0`. Squared deviations from `6` are `[16, 4, 0, 4, 16]`, summing to `40`. Population variance = `40 / 5 = 8.0`.
- **Option B (Incorrect):** `10.0` is sample variance (`ddof=1`: `40 / 4`), whereas NumPy's `.var()` defaults to `ddof=0`.
- **Option C (Incorrect):** Mean of `[2, 4, 6, 8, 10]` is `6.0`, not `5.0`.
- **Option D (Incorrect):** `40.0` is the sum of squared deviations before dividing by `N = 5`.

</details>

---

### 16. Question

```python
import numpy as np
d = np.array([2, 4, 4, 4, 5, 5, 7, 9])
```

What are `d.mean()` and `d.std()` (`ddof=0`)?

- [ ] **A.** `5.0` and `4.0`
- [ ] **B.** `5.0` and `2.0`
- [ ] **C.** `4.5` and `2.0`
- [ ] **D.** `5.0` and `2.14`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `4.0` is the variance `d.var()`, not the standard deviation `√4 = 2.0`.
- **Option B (Correct):** Sum = `2+4+4+4+5+5+7+9 = 40`; `mean = 40 / 8 = 5.0`. Squared deviations: `9+1+1+1+0+0+4+16 = 32`; `var = 32 / 8 = 4.0`; `std = √4.0 = 2.0`.
- **Option C (Incorrect):** `4.5` is `np.median(d)`, not `d.mean()`.
- **Option D (Incorrect):** `2.14` corresponds to sample std (`√(32/7)`), whereas NumPy `.std()` defaults to `ddof=0`.

</details>

---

### 17. Question

```python
import numpy as np
d = np.array([45, 12, 88, 23, 61, 34])
med = np.median(d)
```

What value does `med` equal?

- [ ] **A.** `34.0`
- [ ] **B.** `39.5`
- [ ] **C.** `43.83`
- [ ] **D.** `45.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `34` is only the lower middle value in the sorted array.
- **Option B (Correct):** Sorting `d` yields `[12, 23, 34, 45, 61, 88]`. With 6 (even) elements, median averages the two middle values: `(34 + 45) / 2 = 39.5`.
- **Option C (Incorrect):** `43.83` is the arithmetic mean `263 / 6`, not the median.
- **Option D (Incorrect):** `45` is only the upper middle value in the sorted array.

</details>

---

### 18. Question

```python
import numpy as np
d = np.array([10, 20, 30, 40, 50])
q25 = np.percentile(d, 25)
q75 = np.percentile(d, 75)
```

What values do `q25` and `q75` return?

- [ ] **A.** `15.0` and `45.0`
- [ ] **B.** `20.0` and `40.0`
- [ ] **C.** `12.5` and `37.5`
- [ ] **D.** `25.0` and `75.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Linear interpolation over `N - 1 = 4` intervals places the 25th percentile exactly at index `0.25 × 4 = 1` (`20.0`).
- **Option B (Correct):** With 5 sorted elements (indices `0..4`), `0.25 × 4 = 1.0` -> `20.0`, and `0.75 × 4 = 3.0` -> `40.0`.
- **Option C (Incorrect):** These are not valid quantiles of `[10, 20, 30, 40, 50]`.
- **Option D (Incorrect):** `25` and `75` are the percentile arguments, not the data values.

</details>

---

### 19. Question

```python
import numpy as np
X = np.zeros((2, 3, 5), dtype=np.float32)
```

Which properties of `X` are exact (given `float32` uses 4 bytes per element and C-contiguous order)? (Select every correct statement.)

- [ ] **A.** `X.size` equals `30`.
- [ ] **B.** `X.nbytes` equals `120`.
- [ ] **C.** `X.strides` equals `(60, 20, 4)`.
- [ ] **D.** `X.ndim` equals `4`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `2 × 3 × 5 = 30` elements.
- **Option B (Correct):** `30 elements × 4 bytes/element = 120` bytes.
- **Option C (Correct):** Axis 2 stride = `4` bytes; axis 1 stride = `5 × 4 = 20` bytes; axis 0 stride = `3 × 20 = 60` bytes -> `(60, 20, 4)`.
- **Option D (Incorrect):** Shape `(2, 3, 5)` has `ndim == 3`, not `4`.

</details>

---

### 20. Question

```python
import numpy as np
a = np.array([4, 9, 16, 25])
res = np.where(a > 10, a // 2, a * 3)
```

What is `res.sum()`?

- [ ] **A.** `41`
- [ ] **B.** `59`
- [ ] **C.** `75`
- [ ] **D.** `54`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `41` comes from misapplying one of the branches.
- **Option B (Correct):** For `4, 9` (`<= 10`), branch `a * 3` yields `12, 27`. For `16, 25` (`> 10`), branch `a // 2` yields `8, 12`. Thus `res = [12, 27, 8, 12]`, and `12 + 27 + 8 + 12 = 59`.
- **Option C (Incorrect):** `75` adds an extra `16` instead of `8`.
- **Option D (Incorrect):** `54` equals `a.sum()`.

</details>

---

### 21. Question

```python
import numpy as np
d = np.array([2, 4, 4, 4, 5, 5, 7, 9])
z = (d - d.mean()) / d.std()
```

What is the integer value of `z[7] * 10`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `20`

#### Explanations:
- From `d`: `d.mean() = 40 / 8 = 5.0` and `d.std() = √(32 / 8) = 2.0`.
- At index `7`, `d[7] = 9`, so `z[7] = (9 - 5.0) / 2.0 = 2.0`.
- Multiplying by `10`: `2.0 × 10 = 20`.

</details>

---

### 22. Question

```python
import numpy as np
sales = np.array([
    [100, 120, 140],
    [80, 100, 120],
])
```

Which multi-step calculations on `sales` are exact? (Select every correct statement.)

- [ ] **A.** `sales.mean(axis=1)` equals `array([120., 100.])`.
- [ ] **B.** `sales.mean(axis=0)` equals `array([90., 110., 130.])`.
- [ ] **C.** `(sales * 1.1).sum()` equals `726.0`.
- [ ] **D.** `sales.argmax(axis=1)` equals `array([0, 0])`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Row 0 mean = `(100+120+140)/3 = 120.`; Row 1 mean = `(80+100+120)/3 = 100.`.
- **Option B (Correct):** Column means are `(100+80)/2 = 90.`, `(120+100)/2 = 110.`, `(140+120)/2 = 130.`.
- **Option C (Correct):** `sales.sum() = 360 + 300 = 660`, and `660 × 1.1 = 726.0`.
- **Option D (Incorrect):** Each row increases left-to-right, so the maximum in both rows is at column index `2`, giving `array([2, 2])`, not `[0, 0]`.

</details>

---

### 23. Question

```python
import numpy as np
A = np.arange(1, 13).reshape(3, 4)
B = A[:, 1:3]
ans = (B * 2 - 1).sum()
```

What value does `ans` equal?

- [ ] **A.** `39`
- [ ] **B.** `72`
- [ ] **C.** `78`
- [ ] **D.** `66`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `39` is `B.sum()` before applying `* 2 - 1`.
- **Option B (Correct):** `B` extracts columns `1` and `2`: `[[2, 3], [6, 7], [10, 11]]` (6 elements summing to `39`). Applying `B * 2 - 1` gives `[[3, 5], [11, 13], [19, 21]]`, whose sum is `2 × 39 - 6 = 72`.
- **Option C (Incorrect):** `78` is `(B * 2).sum()` without subtracting `1` from each of the 6 elements.
- **Option D (Incorrect):** `66` subtracts `12` instead of `6`.

</details>

---

### 24. Question

```python
import numpy as np
weights = np.array([0.2, 0.5, 0.3])
scores = np.array([
    [80, 90, 70],
    [60, 80, 90],
])
final = scores @ weights
```

What is `final[0] - final[1]`?

- [ ] **A.** `1.0`
- [ ] **B.** `3.0`
- [ ] **C.** `5.0`
- [ ] **D.** `10.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Weighted differences do not cancel down to `1.0`.
- **Option B (Correct):** `final[0] = 80(0.2) + 90(0.5) + 70(0.3) = 16 + 45 + 21 = 82.0`. `final[1] = 60(0.2) + 80(0.5) + 90(0.3) = 12 + 40 + 27 = 79.0`. Difference = `82.0 - 79.0 = 3.0`.
- **Option C (Incorrect):** `5.0` is the unweighted mean difference (`80 - 76.67` rounded or miscalculated).
- **Option D (Incorrect):** `10.0` ignores the `0.2, 0.5, 0.3` weighting.

</details>

---

### 25. Question

```python
import numpy as np
arr1 = np.zeros((200, 50), dtype=np.float64)
arr2 = np.zeros((200, 50), dtype=np.int16)
diff = arr1.nbytes - arr2.nbytes
```

How many bytes smaller is `arr2.nbytes` than `arr1.nbytes` (where `float64` = 8 bytes and `int16` = 2 bytes)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `60000`

#### Explanations:
- Both arrays have `200 × 50 = 10,000` elements.
- `arr1.nbytes = 10,000 × 8 = 80,000` bytes.
- `arr2.nbytes = 10,000 × 2 = 20,000` bytes.
- Difference: `80,000 - 20,000 = 60000` bytes.

</details>

---

### 26. Question

```python
import numpy as np
d = np.array([5, 10, 15, 20, 25, 30, 35, 40, 45])
iqr = np.percentile(d, 75) - np.percentile(d, 25)
```

What is the Interquartile Range (`iqr`) of `d`?

- [ ] **A.** `15.0`
- [ ] **B.** `20.0`
- [ ] **C.** `25.0`
- [ ] **D.** `40.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `15.0` is `Q25` (`15.0`) itself, not `Q75 - Q25`.
- **Option B (Correct):** With 9 sorted points (`N - 1 = 8` intervals): `Q25` sits at index `0.25 × 8 = 2` (`15.0`), and `Q75` sits at index `0.75 × 8 = 6` (`35.0`). Thus `IQR = 35.0 - 15.0 = 20.0`.
- **Option C (Incorrect):** `25.0` is the median (`Q50`), not the IQR.
- **Option D (Incorrect):** `40.0` is the full range (`45 - 5`), not the IQR.

</details>

---

### 27. Question

```python
import numpy as np
a = np.array([[2], [4], [6]])
b = np.array([[1, 3, 5, 7]])
M = a + b
```

What are `M.sum(axis=0)` and `M.sum(axis=1)`?

- [ ] **A.** `array([15, 21, 27, 33])` and `array([24, 32, 40])`
- [ ] **B.** `array([24, 32, 40])` and `array([15, 21, 27, 33])`
- [ ] **C.** `array([12, 12, 12, 12])` and `array([16, 16, 16])`
- [ ] **D.** `array([15, 21, 27, 33])` and `array([20, 28, 36])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `M` is `[[3, 5, 7, 9], [5, 7, 9, 11], [7, 9, 11, 13]]`. Column sums (`axis=0`): `[15, 21, 27, 33]`. Row sums (`axis=1`): `[24, 32, 40]`.
- **Option B (Incorrect):** This swaps `axis=0` and `axis=1`.
- **Option C (Incorrect):** Neither column sums nor row sums are constant.
- **Option D (Incorrect):** Row sums are `24, 32, 40`, not `20, 28, 36`.

</details>

---

### 28. Question

```python
import numpy as np
x = np.linspace(0, 20, 5)
y = np.arange(0, 25, 5)
dot_val = int((x * y).sum())
```

What whole number does `dot_val` equal? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `750`

#### Explanations:
- `x = np.linspace(0, 20, 5) = [0., 5., 10., 15., 20.]`.
- `y = np.arange(0, 25, 5) = [0, 5, 10, 15, 20]`.
- Element-wise squares: `[0, 25, 100, 225, 400]`.
- Sum: `0 + 25 + 100 + 225 + 400 = 750`.

</details>

---

### 29. Question

```python
import numpy as np
p = np.array([12, 45, 18, 60, 25, 90, 30])
```

Which multi-step calculations on `p` are exact? (Select every correct statement.)

- [ ] **A.** `p[p > 25].mean()` equals `56.25`.
- [ ] **B.** `(p % 15 == 0).sum()` equals `4`.
- [ ] **C.** `np.where(p >= 30, 1, 0).sum()` equals `4`.
- [ ] **D.** `p[p < 20].sum()` equals `55`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Values `> 25` are `[45, 60, 90, 30]`; sum is `225`, mean = `225 / 4 = 56.25`.
- **Option B (Correct):** Multiples of 15 in `p` are `45, 60, 90, 30` (`4` elements).
- **Option C (Correct):** Elements `>= 30` are `45, 60, 90, 30` (`4` ones summed to `4`).
- **Option D (Incorrect):** Elements `< 20` are `12` and `18`; their sum is `12 + 18 = 30`, not `55`.

</details>

---

### 30. Question

```python
import numpy as np
u = np.array([1, 4, 2])
v = np.array([4, 0, 2])
dist = np.sqrt(((u - v) ** 2).sum())
```

What Euclidean distance `dist` is computed between `u` and `v`?

- [ ] **A.** `3.0`
- [ ] **B.** `5.0`
- [ ] **C.** `7.0`
- [ ] **D.** `25.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3.0` considers only the first coordinate difference.
- **Option B (Correct):** `u - v = [-3, 4, 0]`; squared differences = `[9, 16, 0]`; sum = `25`; `√25 = 5.0`.
- **Option C (Incorrect):** `7.0` is the Manhattan distance `|-3| + |4| + |0|`, not Euclidean distance.
- **Option D (Incorrect):** `25.0` is the squared distance before taking `np.sqrt()`.

</details>

---

### 31. Question

```python
import numpy as np
M = np.arange(1, 17).reshape(4, 4)
center_sum = M[1:3, 1:3].sum()
```

What integer value does `center_sum` equal? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `34`

#### Explanations:
- `M` is a 4×4 matrix holding `1..16` row-wise:
  - Row 1: `[5, 6, 7, 8]`
  - Row 2: `[9, 10, 11, 12]`
- Slice `M[1:3, 1:3]` selects rows `1..2` and columns `1..2`: `[[6, 7], [10, 11]]`.
- Sum: `6 + 7 + 10 + 11 = 34`.

</details>

---

### 32. Question

```python
import numpy as np
a = np.array([3, 4])
b = np.array([0, 5])
cos_sim = np.dot(a, b) / (np.sqrt((a ** 2).sum()) * np.sqrt((b ** 2).sum()))
```

What value does `cos_sim` evaluate to?

- [ ] **A.** `0.6`
- [ ] **B.** `0.8`
- [ ] **C.** `1.0`
- [ ] **D.** `0.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.6` would occur if `np.dot(a, b)` were `15` (`3 × 5`), whereas `a[0] * b[0] = 0` and `a[1] * b[1] = 20`.
- **Option B (Correct):** `np.dot(a, b) = 3(0) + 4(5) = 20`. Norms: `√(3² + 4²) = 5` and `√(0² + 5²) = 5`. Thus `cos_sim = 20 / (5 × 5) = 20 / 25 = 0.8`.
- **Option C (Incorrect):** `1.0` requires `a` and `b` to be parallel.
- **Option D (Incorrect):** `0.5` corresponds to a 60° angle, not `20 / 25`.

</details>

---

### 33. Question

```python
import numpy as np
A = np.arange(24, dtype=np.int64).reshape(4, 6)
B = A.T
```

Which statements accurately describe the transposed array `B` (given `int64` uses 8 bytes per element)? (Select every correct statement.)

- [ ] **A.** `B.shape` equals `(6, 4)`.
- [ ] **B.** `B.nbytes` equals `192`.
- [ ] **C.** `B.strides` equals `(8, 48)`.
- [ ] **D.** `B.strides` equals `(32, 8)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Transposing `(4, 6)` swaps axes to `(6, 4)`.
- **Option B (Correct):** `24 elements × 8 bytes/element = 192` bytes.
- **Option C (Correct):** `A` has C-order strides `(48, 8)`. Transposing swaps the strides without copying memory, giving `B.strides = (8, 48)`.
- **Option D (Incorrect):** `(32, 8)` would be a C-contiguous `(6, 4)` copy, whereas `.T` returns a transposed view with strides `(8, 48)`.

</details>

---

### 34. Question

```python
import numpy as np
X = np.array([
    [10, 20],
    [30, 40],
    [50, 60],
])
v1 = (X - X.mean(axis=0)).sum()
v2 = X.mean(axis=1).sum()
```

What are the exact values of `v1` and `v2`?

- [ ] **A.** `v1 = 0.0` and `v2 = 105.0`
- [ ] **B.** `v1 = 210.0` and `v2 = 105.0`
- [ ] **C.** `v1 = 0.0` and `v2 = 70.0`
- [ ] **D.** `v1 = 105.0` and `v2 = 210.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Centering each column around its mean (`[30., 40.]`) produces `[-20, -20], [0, 0], [20, 20]`, whose deviations always sum to `0.0`. `X.mean(axis=1)` gives row means `[15., 35., 55.]`, summing to `15 + 35 + 55 = 105.0`.
- **Option B (Incorrect):** `210.0` is `X.sum()`, not `(X - X.mean(axis=0)).sum()`.
- **Option C (Incorrect):** `70.0` is `X.mean(axis=0).sum()` (`30 + 40`), not `X.mean(axis=1).sum()`.
- **Option D (Incorrect):** Neither `v1` nor `v2` equals `210.0`.

</details>

---

### 35. Question

```python
import numpy as np
vals = np.array([-5, 10, 25, 40])
clipped = np.where(vals < 0, 0, np.where(vals > 30, 30, vals))
weights = np.array([0.1, 0.2, 0.3, 0.4])
score = np.dot(clipped, weights)
```

What value does `score` equal?

- [ ] **A.** `25.0`
- [ ] **B.** `21.5`
- [ ] **C.** `19.5`
- [ ] **D.** `27.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `25.0` uses raw `vals` without clipping (`-0.5 + 2.0 + 7.5 + 16.0 = 25.0`).
- **Option B (Correct):** Clipping to `[0, 30]` produces `clipped = [0, 10, 25, 30]`. Dot product = `0(0.1) + 10(0.2) + 25(0.3) + 30(0.4) = 0 + 2.0 + 7.5 + 12.0 = 21.5`.
- **Option C (Incorrect):** `19.5` omits `10 × 0.2 = 2.0`.
- **Option D (Incorrect):** `27.5` fails to clip `40` down to `30` (`25.5` with `-5` clipped to `0`).

</details>

---

### 36. Question

```python
import numpy as np
sales = np.array([
    [120, 135, 142, 158],
    [98, 110, 105, 121],
    [145, 152, 160, 171],
])
best_q_per_store = sales.argmax(axis=1)
best_store = sales.sum(axis=1).argmax()
```

Tracing the notebook `sales` array above, what do `best_q_per_store` and `best_store` evaluate to?

- [ ] **A.** `array([3, 3, 3])` and `2`
- [ ] **B.** `array([2, 2, 2])` and `2`
- [ ] **C.** `array([3, 3, 3])` and `3`
- [ ] **D.** `array([158, 121, 171])` and `628`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In every row, the largest value is in column index `3` (`158`, `121`, `171`), so `best_q_per_store = [3, 3, 3]`. Row sums are `[555, 434, 628]`, whose maximum `628` is at row index `2`.
- **Option B (Incorrect):** Column `2` across the rows (`142, 105, 160`) is smaller than column `3`.
- **Option C (Incorrect):** `sales.sum(axis=1)` has 3 elements (indices `0, 1, 2`), so index `3` is invalid.
- **Option D (Incorrect):** Those are `.max(axis=1)` and `.sum(axis=1).max()` values, not `argmax()` indices.

</details>

---

### 37. Question

```python
import numpy as np
temps = np.array([28, 31, 35, 29, 40, 22, 38, 33, 27, 41])
hot = temps[temps > 35]
```

What are the exact values of `hot[1]`, `len(hot)`, and `temps.argmax()`?

- [ ] **A.** `38`, `3`, and `9`
- [ ] **B.** `40`, `4`, and `9`
- [ ] **C.** `38`, `3`, and `10`
- [ ] **D.** `41`, `3`, and `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `hot = [40, 38, 41]`, so `hot[1] = 38`, `len(hot) = 3`, and `41` is at index `9` (`temps.argmax() = 9`).
- **Option B (Incorrect):** `35 > 35` is `False`, so `len(hot)` is `3` (not `4`), and `hot[1]` is `38`.
- **Option C (Incorrect):** `argmax()` is 0-based (`9`, not `10`).
- **Option D (Incorrect):** `41` is `hot[2]`, and index `4` holds `40`.

</details>

---

### 38. Question

```python
import numpy as np
a = np.arange(10)
b = a[2:8]
c = b.reshape(2, 3)
c[1, 1] = 999
```

Because slicing and reshaping return views here, which statements hold after the assignment? (Select every correct statement.)

- [ ] **A.** `a[6]` equals `999`.
- [ ] **B.** `b[4]` equals `999`.
- [ ] **C.** `a.sum()` equals `1038`.
- [ ] **D.** `a` remains `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `b` maps to `a[2..7] = [2, 3, 4, 5, 6, 7]`. `c` is `[[2, 3, 4], [5, 6, 7]]`, so `c[1, 1]` aliases `b[4]` and `a[6]`, replacing `6` with `999`.
- **Option B (Correct):** `c[1, 1]` corresponds to flat index `1 × 3 + 1 = 4` in `b`, so `b[4] == 999`.
- **Option C (Correct):** Original `np.arange(10).sum() = 45`. Replacing `6` with `999` adds `999 - 6 = 993`, giving `45 + 993 = 1038`.
- **Option D (Incorrect):** Both slicing and contiguous `reshape` produce views sharing memory with `a`, so `a` is mutated.

</details>

---

### 39. Question

```python
import numpy as np
grid = np.arange(6).reshape(2, 3)
r = grid.ravel()
f = grid.flatten()
r[2] = 50
f[0] = -1
```

What are `grid[0, 2]` and `grid[0, 0]` after running the code?

- [ ] **A.** `50` and `-1`
- [ ] **B.** `50` and `0`
- [ ] **C.** `2` and `0`
- [ ] **D.** `2` and `-1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `flatten()` returns a copy, so `f[0] = -1` does NOT change `grid[0, 0]`.
- **Option B (Correct):** `ravel()` returns a view of the contiguous `grid`, so `r[2] = 50` mutates `grid[0, 2]` from `2` to `50`. Meanwhile `f` is a copy, so `grid[0, 0]` stays `0`.
- **Option C (Incorrect):** `r` shares memory with `grid`, so `grid[0, 2]` changes to `50`.
- **Option D (Incorrect):** This swaps the view/copy behavior of `ravel()` and `flatten()`.

</details>

---

### 40. Question

```python
import numpy as np
a = np.arange(1, 13).reshape(3, 4)
b = a[::2, 1::2]
c = b + np.array([10, 100])
ans = int(c.sum())
```

What whole number does `ans` equal? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `248`

#### Explanations:
- `a` has rows `[1,2,3,4]`, `[5,6,7,8]`, `[9,10,11,12]`.
- `a[::2, 1::2]` takes rows `0, 2` and columns `1, 3`: `b = [[2, 4], [10, 12]]`.
- Adding `[10, 100]` to each row gives `c = [[12, 104], [20, 112]]`.
- Sum: `12 + 104 + 20 + 112 = 248`.

</details>

---

### 41. Question

```python
import numpy as np
arr = np.array([1, 2.5, 3, 4.5, 5])
mask = arr > 2.5
arr[mask] = 0
print(arr.sum())
```

What value is printed?

- [ ] **A.** `1.0`
- [ ] **B.** `3.5`
- [ ] **C.** `6.0`
- [ ] **D.** `16.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2.5 > 2.5` is `False`, so `2.5` is NOT replaced with `0`.
- **Option B (Correct):** `mask` is `[False, False, True, True, True]`. Zeroing out `3, 4.5, 5` leaves `[1., 2.5, 0., 0., 0.]`, whose sum is `1.0 + 2.5 = 3.5`.
- **Option C (Incorrect):** `6.0` comes from failing to zero `2.5`? Wait: `1 + 5 = 6`, not matching `mask`.
- **Option D (Incorrect):** `16.0` is `arr.sum()` before applying `arr[mask] = 0`.

</details>

---

### 42. Question

```python
import numpy as np
T = np.arange(24).reshape(2, 3, 4)
```

Which execution traces on the 3-D array `T` are accurate? (Select every correct statement.)

- [ ] **A.** `T[1, 2, 3]` equals `23`.
- [ ] **B.** `T[:, 1, :].shape` equals `(2, 4)`.
- [ ] **C.** `T[0].sum(axis=0)` equals `array([12, 15, 18, 21])`.
- [ ] **D.** `T.sum(axis=(0, 2)).shape` equals `(2,)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `T[1, 2, 3]` is the very last element (`0..23`), which is `23`.
- **Option B (Correct):** Fixing axis 1 at `1` drops axis 1, leaving `(2, 4)`.
- **Option C (Correct):** `T[0]` is `[[0,1,2,3], [4,5,6,7], [8,9,10,11]]`; summing down rows (`axis=0`) gives `[0+4+8, 1+5+9, 2+6+10, 3+7+11] = [12, 15, 18, 21]`.
- **Option D (Incorrect):** Summing axes `0` and `2` collapses dimensions `2` and `4`, leaving axis `1` of shape `(3,)`, not `(2,)`.

</details>

---

### 43. Question

```python
import numpy as np
sa = np.array([
    [1, 2, 3, 4],
    [1, 2, 3, 4],
    [1, 2, 3, 4],
])
row = np.array([[10], [20], [30]])
out = (sa * row).sum(axis=0)
```

What array does `out` equal?

- [ ] **A.** `array([100, 200, 300])`
- [ ] **B.** `array([ 60, 120, 180, 240])`
- [ ] **C.** `array([10, 20, 30, 40])`
- [ ] **D.** `array([60, 60, 60, 60])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[100, 200, 300]` is `(sa * row).sum(axis=1)`.
- **Option B (Correct):** `sa * row` scales row 0 by `10`, row 1 by `20`, and row 2 by `30`: `[[10,20,30,40], [20,40,60,80], [30,60,90,120]]`. Summing down columns (`axis=0`) yields `[60, 120, 180, 240]`.
- **Option C (Incorrect):** `[10, 20, 30, 40]` is only row `0`.
- **Option D (Incorrect):** Only column `0` sums to `60`.

</details>

---

### 44. Question

```python
import numpy as np
x = np.arange(10, 80, 10)
s1 = x[::-2]
s2 = x[-2:1:-2]
```

What are `s1` and `s2`?

- [ ] **A.** `array([70, 50, 30, 10])` and `array([60, 40])`
- [ ] **B.** `array([70, 50, 30])` and `array([60, 40, 20])`
- [ ] **C.** `array([10, 30, 50, 70])` and `array([60, 40])`
- [ ] **D.** `array([70, 50, 30, 10])` and `array([70, 50, 30])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `x = [10, 20, 30, 40, 50, 60, 70]` (length 7). `x[::-2]` starts at the end (`70`) stepping by `-2`: `[70, 50, 30, 10]`. `x[-2:1:-2]` starts at index `-2` (`5` -> `60`) and stops before index `1` (`20`, excluded): `[60, 40]`.
- **Option B (Incorrect):** `s1` includes `10` (index `0`), and `s2` excludes `20` (stop index `1`).
- **Option C (Incorrect):** Negative step `-2` traverses right-to-left, not left-to-right.
- **Option D (Incorrect):** `s2` starts at index `-2` (`60`), not `-1` (`70`).

</details>

---

### 45. Question

```python
import numpy as np
u = np.array([48, 38, 24, 17, 30, 48])
```

Which statements accurately trace the metrics computed on `u`? (Select every correct statement.)

- [ ] **A.** `u.max()` equals `48` and `u.argmax()` equals `0`.
- [ ] **B.** `(u > 25).sum()` equals `4`.
- [ ] **C.** `u.sum()` equals `205`.
- [ ] **D.** `u.argmax()` equals `5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The maximum value is `48`, and `argmax()` returns the index of its **first** occurrence (`0`).
- **Option B (Correct):** Four elements (`48, 38, 30, 48`) are strictly greater than `25`.
- **Option C (Correct):** `48 + 38 + 24 + 17 + 30 + 48 = 205`.
- **Option D (Incorrect):** Index `5` is the second occurrence of `48`; `argmax()` always returns the first (`0`).

</details>

---

### 46. Question

```python
import numpy as np
X = np.array([[1, 2],
              [3, 4],
              [5, 6]])
W = np.array([[2, 0],
              [1, 3]])
b = np.array([1, -1])
Y = (X @ W) + b
```

What is the final row `Y[2]`?

- [ ] **A.** `[16, 18]`
- [ ] **B.** `[17, 17]`
- [ ] **C.** `[15, 19]`
- [ ] **D.** `[11, 11]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[16, 18]` is `(X @ W)[2]` (`[5(2)+6(1), 5(0)+6(3)] = [16, 18]`) BEFORE adding bias `b = [1, -1]`.
- **Option B (Correct):** `(X @ W)[2] = [16, 18]`. Broadcasting `b = [1, -1]` gives `[16 + 1, 18 - 1] = [17, 17]`.
- **Option C (Incorrect):** `[15, 19]` subtracts `1` from col 0 and adds `1` to col 1 instead of `[+1, -1]`.
- **Option D (Incorrect):** `[11, 11]` is `Y[1]` (`[3(2)+4(1)+1, 3(0)+4(3)-1]`).

</details>

---

### 47. Question

```python
import numpy as np
a = np.arange(20, dtype=np.int64).reshape(4, 5)
sub = a[::2, ::2]
```

What is `sub.strides` (in bytes, given C-contiguous `int64` with `itemsize = 8`)?

- [ ] **A.** `(40, 8)`
- [ ] **B.** `(80, 16)`
- [ ] **C.** `(24, 8)`
- [ ] **D.** `(40, 16)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(40, 8)` is `a.strides` before step-2 slicing.
- **Option B (Correct):** `a` has 5 columns of 8-byte `int64`, so `a.strides == (40, 8)`. Slicing with step `2` along both axes doubles each stride (`40 × 2 = 80`, `8 × 2 = 16`), giving `sub.strides == (80, 16)`.
- **Option C (Incorrect):** `24` bytes (`3 × 8`) is not the row skip across a 5-column source buffer.
- **Option D (Incorrect):** Stepping by `2` along rows also doubles the row stride from `40` to `80`.

</details>

---

### 48. Question

```python
import numpy as np
scores = np.array([
    [70, 85, 90],
    [95, 60, 80],
    [88, 92, 75],
])
passed = scores >= 85
counts = passed.sum(axis=1)
top_idx = np.argmax(counts)
```

What are `counts` and `top_idx`?

- [ ] **A.** `array([2, 1, 2])` and `0`
- [ ] **B.** `array([2, 1, 2])` and `2`
- [ ] **C.** `array([2, 2, 1])` and `0`
- [ ] **D.** `array([2, 2, 1])` and `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Row 0 has `85, 90` (`2`); Row 1 has `95` (`1`); Row 2 has `88, 92` (`2`). So `counts = [2, 1, 2]`. Since `2` is tied at indices `0` and `2`, `np.argmax(counts)` returns the first index `0`.
- **Option B (Incorrect):** `argmax` returns the first occurrence (`0`), not the last (`2`).
- **Option C (Incorrect):** `[2, 2, 1]` is `passed.sum(axis=0)` (per column), not `axis=1` (per row).
- **Option D (Incorrect):** Both `counts` and `top_idx` are wrong here.

</details>

---

### 49. Question

```python
import numpy as np
v = np.array([1.0, 3.0, 5.0, 3.0])
c = v - v.mean()
norm = np.sqrt((c ** 2).sum())
```

Which statements accurately trace `v`, `c`, and `norm`? (Select every correct statement.)

- [ ] **A.** `v.mean()` equals `3.0`.
- [ ] **B.** `c.sum()` equals `0.0`.
- [ ] **C.** `c[2]` equals `2.0`.
- [ ] **D.** `norm` equals `4.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(1.0 + 3.0 + 5.0 + 3.0) / 4 = 12.0 / 4 = 3.0`.
- **Option B (Correct):** `c = [-2.0, 0.0, 2.0, 0.0]`, and `-2.0 + 0.0 + 2.0 + 0.0 = 0.0`.
- **Option C (Correct):** `c[2] = 5.0 - 3.0 = 2.0`.
- **Option D (Incorrect):** `(c ** 2).sum() = 4.0 + 0.0 + 4.0 + 0.0 = 8.0`, so `norm = √8 ≈ 2.8284`, not `4.0`.

</details>

---

### 50. Question

```python
import numpy as np
X = np.arange(1, 25).reshape(6, 4)
idx_mask = X[:, 0] > 10
X_sub = X[idx_mask]
out = (X_sub - X_sub.min(axis=0)) @ np.array([1, 1, 1, 1])
```

Tracing this end-to-end NumPy pipeline, what are `X_sub.shape` and `out`?

- [ ] **A.** `(3, 4)` and `array([0, 16, 32])`
- [ ] **B.** `(4, 4)` and `array([0, 16, 32, 48])`
- [ ] **C.** `(3, 4)` and `array([54, 70, 86])`
- [ ] **D.** `(3, 4)` and `array([12, 12, 12, 12])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Column 0 of `X` is `[1, 5, 9, 13, 17, 21]`. Values `> 10` are rows 3, 4, 5 (`[13..16]`, `[17..20]`, `[21..24]`), so `X_sub.shape == (3, 4)`. Subtracting `X_sub.min(axis=0) = [13, 14, 15, 16]` yields `[[0,0,0,0], [4,4,4,4], [8,8,8,8]]`. Multiplying by `[1, 1, 1, 1]` sums each row -> `[0, 16, 32]`.
- **Option B (Incorrect):** `9 > 10` is `False`, so only 3 rows match, not 4.
- **Option C (Incorrect):** `[54, 70, 86]` is `X_sub @ [1, 1, 1, 1]` without subtracting `X_sub.min(axis=0)`.
- **Option D (Incorrect):** `[12, 12, 12, 12]` is the column-wise sum `(X_sub - X_sub.min(axis=0)).sum(axis=0)`, whereas `@ [1, 1, 1, 1]` sums across columns (per row).

</details>
