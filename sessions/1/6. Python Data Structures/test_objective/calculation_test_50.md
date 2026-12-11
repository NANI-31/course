# Calculation & Tracing Test — Python Data Structures (50 Questions)

### 1. Question

```python
nums = [12, 24, 36, 48, 60, 72]
```

What is the sum of `nums[1]` and `nums[-2]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `84`

#### Explanations:

Step-by-step derivation:

1. `nums[1]` is the element at index `1`, which is `24`.
2. `nums[-2]` is the second element from the end, which is `60`.
3. `24 + 60 = 84`.

</details>

---

### 2. Question

```python
tags = ["ai", "ml", "data", "ml", "python", "ai", "ml"]
```

What is the difference between `len(tags)` and `len(set(tags))`?

- [ ] **A.** `2`
- [ ] **B.** `3`
- [ ] **C.** `4`
- [ ] **D.** `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `len(tags)` is `7`, not `6`.
- **Option B (Correct):** `len(tags) = 7`, and `set(tags) = {"ai", "ml", "data", "python"}` has length `4`. Therefore, `7 − 4 = 3` duplicate occurrences were dropped.
- **Option C (Incorrect):** `4` is `len(set(tags))`, not the difference.
- **Option D (Incorrect):** Only 3 duplicate entries exist (`"ml"` twice extra, `"ai"` once extra).

</details>

---

### 3. Question

```python
a = {10, 20, 30, 40, 50}
b = {30, 40, 50, 60, 70, 80}
```

What is `len(a | b)`?

- [ ] **A.** `3`
- [ ] **B.** `5`
- [ ] **C.** `8`
- [ ] **D.** `11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:

- **Option A (Incorrect):** `3` is the length of the intersection `a & b` (`{30, 40, 50}`).
- **Option B (Incorrect):** `5` is `len(a)` alone.
- **Option C (Correct):** `|a ∪ b| = |a| + |b| − |a ∩ b| = 5 + 6 − 3 = 8` (`{10, 20, 30, 40, 50, 60, 70, 80}`).
- **Option D (Incorrect):** `11` double-counts the 3 overlapping elements `30, 40, 50`.

</details>

---

### 4. Question

```python
seq = list(range(10, 50, 5))
```

How many elements are in `seq`, and what is `seq[-1]`?

- [ ] **A.** `8` elements, `seq[-1] == 45`
- [ ] **B.** `9` elements, `seq[-1] == 50`
- [ ] **C.** `8` elements, `seq[-1] == 50`
- [ ] **D.** `7` elements, `seq[-1] == 45`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `range(10, 50, 5)` generates `[10, 15, 20, 25, 30, 35, 40, 45]`. Count = `(45 − 10) / 5 + 1 = 8`, and the last item `seq[-1]` is `45`.
- **Option B (Incorrect):** The stop bound `50` in `range()` is exclusive.
- **Option C (Incorrect):** `50` is excluded.
- **Option D (Incorrect):** There are 8 elements, not 7.

</details>

---

### 5. Question

```python
k = (5, 5, 5, 10, 10, 15)
```

Which expressions evaluate to `3`? (Select all that apply)

- [ ] **A.** `k.count(5)`
- [ ] **B.** `len(set(k))`
- [ ] **C.** `len(k) - k.count(5)`
- [ ] **D.** `len(k)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `5` appears `3` times in `k`.
- **Option B (Correct):** `set(k)` is `{5, 10, 15}`, which has length `3`.
- **Option C (Correct):** `len(k) = 6`, and `6 − 3 = 3`.
- **Option D (Incorrect):** Tuples retain duplicates, so `len(k) == 6`.

</details>

---

### 6. Question

```python
word = "DataEngineering"
sub = word[4:11]
```

What is `len(sub)` and what is `sub[0]`?

- [ ] **A.** `len(sub) == 7`, `sub[0] == 'E'`
- [ ] **B.** `len(sub) == 8`, `sub[0] == 'E'`
- [ ] **C.** `len(sub) == 7`, `sub[0] == 'a'`
- [ ] **D.** `len(sub) == 6`, `sub[0] == 'n'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Indices `0..3` are `"Data"`, so index `4` is `'E'`. Slice `word[4:11]` has length `11 − 4 = 7`, producing `"Enginee"` where `sub[0] == 'E'`.
- **Option B (Incorrect):** Slice length is `stop − start = 11 − 4 = 7`, not `8`.
- **Option C (Incorrect):** `'a'` is at index `3`, before index `4`.
- **Option D (Incorrect):** Index `4` is `'E'`, and length is `7`.

</details>

---

### 7. Question

```python
scores = [88, 92, 79, 85, 96]
s = scores[1:4]
```

What is the sum of all elements in `s`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `256`

#### Explanations:

Step-by-step derivation:

1. `scores[1:4]` selects indices `1, 2, 3`: `[92, 79, 85]`.
2. `92 + 79 + 85 = 256`.

</details>

---

### 8. Question

```python
p1 = {1, 2, 3, 4, 5, 6}
p2 = {4, 5, 6, 7, 8}
```

What are the cardinalities of `p1 - p2` and `p2 - p1`, respectively?

- [ ] **A.** `3` and `2`
- [ ] **B.** `2` and `3`
- [ ] **C.** `3` and `3`
- [ ] **D.** `5` and `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `p1 - p2 = {1, 2, 3}` (size `3`), and `p2 - p1 = {7, 8}` (size `2`).
- **Option B (Incorrect):** The two counts are swapped.
- **Option C (Incorrect):** `p2` has only 2 elements outside `p1` (`7` and `8`).
- **Option D (Incorrect):** Overlapping elements `{4, 5, 6}` are subtracted in both expressions.

</details>

---

### 9. Question

```python
items = [10, 20, 30, 40, 50, 60, 70]
sliced = items[::3]
```

Which statements about `sliced` are true? (Select all that apply)

- [ ] **A.** `len(sliced) == 3`
- [ ] **B.** `sliced == [10, 40, 70]`
- [ ] **C.** `sum(sliced) == 120`
- [ ] **D.** `sliced[-1] == 60`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Indices picked with step `3` are `0, 3, 6` → `3` elements.
- **Option B (Correct):** `items[0] = 10`, `items[3] = 40`, `items[6] = 70`.
- **Option C (Correct):** `10 + 40 + 70 = 120`.
- **Option D (Incorrect):** `sliced[-1]` is `70` (index `6`), not `60`.

</details>

---

### 10. Question

A list `L` contains `1,000,000` distinct integers (`0` through `999,999`). In the worst case, how many comparisons does `999999 in L` perform, and how does `1000000 in L` compare?

- [ ] **A.** `999,999` comparisons and `1,000,000` comparisons
- [ ] **B.** `1,000,000` comparisons for both
- [ ] **C.** `1` comparison for `999999 in L`, and `1,000,000` for `1000000 in L`
- [ ] **D.** `500,000` comparisons for both

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `999999` is at index `999,999`, which is the `1,000,000`-th element checked (`0` through `999,999`).
- **Option B (Correct):** Sequential linear search checks indices `0` up to `999,999` (`1,000,000` checks) to match `999999`, and also checks all `1,000,000` elements before concluding `1000000` is absent.
- **Option C (Incorrect):** Lists do not jump straight to the end or use hashing.
- **Option D (Incorrect):** `500,000` is the average case for a random *present* element, not the worst-case count for the last element or an absent element.

</details>

---

### 11. Question

```python
student = {"name": "Riya", "age": 21, "courses": ["Python", "SQL"]}
student["age"] = 22
student["city"] = "Pune"
```

What is the sum of `len(student)` and `len(student["courses"])` after these statements execute?

- [ ] **A.** `4`
- [ ] **B.** `5`
- [ ] **C.** `6`
- [ ] **D.** `7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:

- **Option A (Incorrect):** `len(student)` alone is `4`.
- **Option B (Incorrect):** Adding `"city"` increases `len(student)` from `3` to `4`, and `courses` has `2` items.
- **Option C (Correct):** `student` has `4` keys (`"name"`, `"age"`, `"courses"`, `"city"`), and `student["courses"]` has `2` strings (`"Python"`, `"SQL"`). `4 + 2 = 6`.
- **Option D (Incorrect):** Updating `"age"` overwrites in place rather than adding a new key.

</details>

---

### 12. Question

```python
nums = [1, 2, 3, 4, 5, 6]
res = [x * 3 for x in nums if x % 2 == 1]
```

What is the sum of `res`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `27`

#### Explanations:

Step-by-step derivation:

1. Odd numbers in `nums` (`x % 2 == 1`): `1, 3, 5`.
2. Multiplying each by `3`: `res = [3, 9, 15]`.
3. Sum: `3 + 9 + 15 = 27`.

</details>

---

### 13. Question

```python
a = [10, 20, 30, 40]
x = a.pop(1)
y = a.pop()
```

What is `x + y + len(a)`?

- [ ] **A.** `60`
- [ ] **B.** `62`
- [ ] **C.** `52`
- [ ] **D.** `72`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** Forgets to add `len(a) == 2` (`20 + 40 = 60`).
- **Option B (Correct):** `a.pop(1)` removes and returns `20` (`x = 20`), leaving `[10, 30, 40]`. Then `a.pop()` removes and returns `40` (`y = 40`), leaving `[10, 30]` (`len(a) = 2`). Sum: `20 + 40 + 2 = 62`.
- **Option C (Incorrect):** Index `1` is `20`, not `10`.
- **Option D (Incorrect):** `y` is `40`, not `50`.

</details>

---

### 14. Question

```python
t = (2, 4, 6, 8, 10)
```

Which expressions evaluate to `12`? (Select all that apply)

- [ ] **A.** `t[1] + t[3]`
- [ ] **B.** `t[0] + t[-1]`
- [ ] **C.** `sum(t[0:3])`
- [ ] **D.** `t[-2] + t[2]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `t[1] + t[3] = 4 + 8 = 12`.
- **Option B (Correct):** `t[0] + t[-1] = 2 + 10 = 12`.
- **Option C (Correct):** `t[0:3]` is `(2, 4, 6)`, and `2 + 4 + 6 = 12`.
- **Option D (Incorrect):** `t[-2] + t[2] = 8 + 6 = 14`.

</details>

---

### 15. Question

```python
matrix = [
    [2, 4, 6],
    [8, 10, 12],
    [14, 16, 18]
]
```

What is the value of `matrix[2][1] - matrix[0][2]`?

- [ ] **A.** `8`
- [ ] **B.** `10`
- [ ] **C.** `12`
- [ ] **D.** `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `matrix[2][1]` is `16`, not `14`.
- **Option B (Correct):** `matrix[2][1]` is row `2`, col `1` (`16`), and `matrix[0][2]` is row `0`, col `2` (`6`). `16 − 6 = 10`.
- **Option C (Incorrect):** `matrix[0][2]` is `6`, not `4`.
- **Option D (Incorrect):** `16 − 6 = 10`, not `6`.

</details>

---

### 16. Question

```python
prices = {"apple": 100, "banana": 40, "cherry": 150}
total = prices.get("apple", 0) + prices.get("mango", 25) + prices.get("banana", 10)
```

What integer value is stored in `total`?

- [ ] **A.** `135`
- [ ] **B.** `165`
- [ ] **C.** `140`
- [ ] **D.** `110`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `"banana"` exists in `prices` with value `40`, so the fallback `10` is ignored.
- **Option B (Correct):** `prices.get("apple", 0) = 100`, `prices.get("mango", 25) = 25` (missing key uses default), and `prices.get("banana", 10) = 40`. Total: `100 + 25 + 40 = 165`.
- **Option C (Incorrect):** Missing `"mango"` uses its default `25`, not `0`.
- **Option D (Incorrect):** Only `"mango"` falls back to default.

</details>

---

### 17. Question

```python
a = [1, 2, 3, 4]
b = a
b.append(5)
b.extend([6, 7])
```

What is `len(a) + len(b)` after all four lines execute?

- [ ] **A.** `10`
- [ ] **B.** `11`
- [ ] **C.** `14`
- [ ] **D.** `12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:

- **Option A (Incorrect):** Both `a` and `b` are mutated because `b = a` is an alias, and `extend([6, 7])` adds 2 items.
- **Option B (Incorrect):** `a` also grows to length `7`, not `4`.
- **Option C (Correct):** `b` references the same list as `a`. Starting at 4 items, `append(5)` makes 5 items, and `extend([6, 7])` makes 7 items. Thus `len(a) = 7` and `len(b) = 7`, giving `7 + 7 = 14`.
- **Option D (Incorrect):** `extend([6, 7])` adds 2 items, not 1 (`append([6, 7])` would add 1).

</details>

---

### 18. Question

```python
data = [10, 20, 30, 40, 50]
rev = data[::-1]
```

For which indices `i` in `range(5)` does `data[i] == rev[i]` hold true?

- [ ] **A.** Only `i = 2`
- [ ] **B.** Only `i = 0` and `i = 4`
- [ ] **C.** All indices `0, 1, 2, 3, 4`
- [ ] **D.** No index `i`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `data = [10, 20, 30, 40, 50]` and `rev = [50, 40, 30, 20, 10]`. They match exclusively at the middle index `i = 2` (`30 == 30`).
- **Option B (Incorrect):** At `i = 0`, `10 != 50`; at `i = 4`, `50 != 10`.
- **Option C (Incorrect):** Only the center element remains at the same index when reversing an odd-length list of distinct items.
- **Option D (Incorrect):** Index `2` matches (`30 == 30`).

</details>

---

### 19. Question

```python
n_list = 0.012016
n_set = 0.001855
```

In the notebook's timing run, how many milliseconds (`ms`) faster was the set lookup than the list lookup (`(n_list - n_set) * 1000`)? (Enter the value rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10.16`

#### Explanations:

Step-by-step derivation:

1. Time saved in seconds: `0.012016 − 0.001855 = 0.010161` s.
2. Convert to milliseconds: `0.010161 × 1000 = 10.161` ms.
3. Rounded to 2 decimal places: `10.16`.

</details>

---

### 20. Question

```python
d = {"a": 10, "b": 20, "c": 30}
d["b"] = 25
d["d"] = 40
d["a"] = 5
```

What is the sum of all values in `d` (`sum(d.values())`) after these updates?

- [ ] **A.** `100`
- [ ] **B.** `135`
- [ ] **C.** `125`
- [ ] **D.** `90`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Final dictionary is `{"a": 5, "b": 25, "c": 30, "d": 40}`. Sum: `5 + 25 + 30 + 40 = 100`.
- **Option B (Incorrect):** `135` mistakenly adds both old and new values instead of overwriting `"a"` and `"b"`.
- **Option C (Incorrect):** Updating `"a"` to `5` decreases `"a"` from `10` to `5`.
- **Option D (Incorrect):** `5 + 25 + 30 + 40 = 100`, not `90`.

</details>

---

### 21. Question

```python
nums = [2, 4, 6, 8]
nums.append(10)
nums.insert(1, 3)
nums.remove(6)
a = nums.pop(2)
```

What is the final value of `sum(nums)` and `a`?

- [ ] **A.** `sum(nums) == 23` and `a == 4`
- [ ] **B.** `sum(nums) == 24` and `a == 3`
- [ ] **C.** `sum(nums) == 19` and `a == 8`
- [ ] **D.** `sum(nums) == 23` and `a == 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):**
  1. Start: `[2, 4, 6, 8]`
  2. `append(10)` → `[2, 4, 6, 8, 10]`
  3. `insert(1, 3)` → `[2, 3, 4, 6, 8, 10]`
  4. `remove(6)` → `[2, 3, 4, 8, 10]`
  5. `a = nums.pop(2)` removes index `2` (`4`) → `a = 4`, `nums = [2, 3, 8, 10]`.
  6. `sum(nums) = 2 + 3 + 8 + 10 = 23`.
- **Option B (Incorrect):** Index `2` holds `4`, not `3` (`3` is at index `1`).
- **Option C (Incorrect):** `8` is at index `3` before `pop(2)`.
- **Option D (Incorrect):** `a` is `4`, not `3`.

</details>

---

### 22. Question

```python
A = {1, 2, 3, 4, 5, 6}
B = {2, 4, 6, 8, 10}
C = {1, 3, 5, 8}
res = (A & B) | (B & C)
```

What is `len(res)` and what is `sum(res)`?

- [ ] **A.** `len(res) == 4`, `sum(res) == 20`
- [ ] **B.** `len(res) == 3`, `sum(res) == 12`
- [ ] **C.** `len(res) == 5`, `sum(res) == 25`
- [ ] **D.** `len(res) == 4`, `sum(res) == 16`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `A & B = {2, 4, 6}`, and `B & C = {8}`. Their union is `{2, 4, 6, 8}`, which has `len = 4` and `sum = 2 + 4 + 6 + 8 = 20`.
- **Option B (Incorrect):** `{2, 4, 6}` ignores `B & C = {8}`.
- **Option C (Incorrect):** `10` is not in `A` or `C`, so it is absent from `res`.
- **Option D (Incorrect):** `2 + 4 + 6 + 8 = 20`, not `16`.

</details>

---

### 23. Question

```python
products = [
    {"id": 1, "price": 500, "tags": ["a", "b"]},
    {"id": 2, "price": 1200, "tags": ["b", "c", "d"]},
    {"id": 3, "price": 800, "tags": ["a", "d"]},
]
```

Which quantitative statements about `products` are true? (Select all that apply)

- [ ] **A.** Total number of tag strings across all products (counting duplicates) is `7`.
- [ ] **B.** Number of unique tags across all products is `4`.
- [ ] **C.** Average product price is `833.33` (rounded to 2 decimals).
- [ ] **D.** `products[1]["price"] + products[2]["price"]` equals `1300`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Tag list lengths are `2 + 3 + 2 = 7`.
- **Option B (Correct):** Unique tags are `{"a", "b", "c", "d"}` → `4`.
- **Option C (Correct):** `(500 + 1200 + 800) / 3 = 2500 / 3 = 833.33...`.
- **Option D (Incorrect):** `1200 + 800 = 2000`, not `1300`.

</details>

---

### 24. Question

```python
base = [[1, 2], [3, 4]]
s_copy = base.copy()
s_copy[0].append(5)
s_copy.append([6, 7])
```

What is the total count of integers stored inside `base` vs inside `s_copy` afterward?

- [ ] **A.** `4` integers in `base`, `7` integers in `s_copy`
- [ ] **B.** `5` integers in `base`, `7` integers in `s_copy`
- [ ] **C.** `7` integers in `base`, `7` integers in `s_copy`
- [ ] **D.** `5` integers in `base`, `5` integers in `s_copy`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** Because `s_copy` is a shallow copy, `s_copy[0].append(5)` mutates `base[0]` too, raising `base`'s integer count from 4 to 5.
- **Option B (Correct):** `base` becomes `[[1, 2, 5], [3, 4]]` (`3 + 2 = 5` ints); `s_copy` becomes `[[1, 2, 5], [3, 4], [6, 7]]` (`3 + 2 + 2 = 7` ints).
- **Option C (Incorrect):** `s_copy.append([6, 7])` only modifies the outer `s_copy` list, not `base`.
- **Option D (Incorrect):** `s_copy` also gained `[6, 7]` (`2` extra ints).

</details>

---

### 25. Question

```python
vals = list(range(1, 13))
part1 = vals[2:10:2]
part2 = [x for x in part1 if x % 3 == 0]
```

What is the product of `len(part1)` and `sum(part2)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `48`

#### Explanations:

Step-by-step derivation:

1. `vals` is `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]`.
2. `part1 = vals[2:10:2]` picks indices `2, 4, 6, 8` → `[3, 5, 7, 9]`, so `len(part1) = 4`.
3. `part2` filters `part1` for multiples of `3` (`x % 3 == 0`) → `[3, 9]`, so `sum(part2) = 3 + 9 = 12`.
4. Product: `4 × 12 = 48`.

</details>

---

### 26. Question

```python
s1 = {10, 20, 30, 40}
s2 = {30, 40, 50, 60}
s3 = {50, 60, 70}
res = (s1 | s2) - s3
```

What is `len(res)` and `sum(res)`?

- [ ] **A.** `len(res) == 4` and `sum(res) == 100`
- [ ] **B.** `len(res) == 6` and `sum(res) == 210`
- [ ] **C.** `len(res) == 4` and `sum(res) == 140`
- [ ] **D.** `len(res) == 2` and `sum(res) == 30`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `s1 | s2 = {10, 20, 30, 40, 50, 60}`. Subtracting `s3 = {50, 60, 70}` removes `50` and `60`, leaving `res = {10, 20, 30, 40}` (`len = 4`, `sum = 10 + 20 + 30 + 40 = 100`).
- **Option B (Incorrect):** `6` and `210` represent `s1 | s2` before subtracting `s3`.
- **Option C (Incorrect):** `sum({10, 20, 30, 40})` is `100`, not `140`.
- **Option D (Incorrect):** `30` and `40` remain in `res` because they are not in `s3`.

</details>

---

### 27. Question

```python
d = {"x": [1, 2, 3], "y": [4, 5], "z": [6, 7, 8, 9]}
total = 0
for k, v in d.items():
    total += len(v) * v[0]
```

What integer value does `total` hold after the loop finishes? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `35`

#### Explanations:

Step-by-step derivation:

1. For `"x"`: `len([1, 2, 3]) × 1 = 3 × 1 = 3`.
2. For `"y"`: `len([4, 5]) × 4 = 2 × 4 = 8`.
3. For `"z"`: `len([6, 7, 8, 9]) × 6 = 4 × 6 = 24`.
4. Total: `3 + 8 + 24 = 35`.

</details>

---

### 28. Question

In a dataset of `1,000,000` records, a list membership check takes `0.012` seconds while a set membership check takes `0.0012` seconds. If you perform `5,000` membership checks in a batch job, how many total seconds does the set save compared to the list?

- [ ] **A.** `5.4` seconds
- [ ] **B.** `54.0` seconds
- [ ] **C.** `60.0` seconds
- [ ] **D.** `10.8` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `5.4` s corresponds to `500` checks, not `5,000`.
- **Option B (Correct):** Per-check savings = `0.012 − 0.0012 = 0.0108` seconds. Over `5,000` checks: `5,000 × 0.0108 = 54.0` seconds saved.
- **Option C (Incorrect):** `60.0` s is the total list time (`5,000 × 0.012`), ignoring the `6.0` s taken by the set.
- **Option D (Incorrect):** `10.8` s corresponds to `1,000` checks.

</details>

---

### 29. Question

```python
a = [1, 2, 3, 4, 5]
b = a[1:4]
b[0] = 99
c = a[:]
c[-1] = 88
```

Which statements about `a`, `b`, and `c` are true? (Select all that apply)

- [ ] **A.** `sum(a) == 15`
- [ ] **B.** `sum(b) == 106`
- [ ] **C.** `sum(c) == 98`
- [ ] **D.** `a[1] == 99`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Slicing creates new shallow list copies, so modifying `b` and `c` does not change `a = [1, 2, 3, 4, 5]` (`sum = 15`).
- **Option B (Correct):** `b` starts as `[2, 3, 4]` and becomes `[99, 3, 4]`; `99 + 3 + 4 = 106`.
- **Option C (Correct):** `c` starts as `[1, 2, 3, 4, 5]` and becomes `[1, 2, 3, 4, 88]`; `1 + 2 + 3 + 4 + 88 = 98`.
- **Option D (Incorrect):** `b` is a slice copy, not an alias, so `a[1]` stays `2`.

</details>

---

### 30. Question

```python
rows = [
    {"id": 1, "scores": (10, 20, 30)},
    {"id": 2, "scores": (40, 50)},
    {"id": 3, "scores": (60, 70, 80, 90)},
]
```

What is the overall average of all `9` individual scores across the three records?

- [ ] **A.** `45.0`
- [ ] **B.** `50.0`
- [ ] **C.** `55.0`
- [ ] **D.** `48.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `45.0` underestimates the sum `450`.
- **Option B (Correct):** Sum of scores = `(10 + 20 + 30) + (40 + 50) + (60 + 70 + 80 + 90) = 60 + 90 + 300 = 450`. Count = `3 + 2 + 4 = 9`. Average = `450 / 9 = 50.0`.
- **Option C (Incorrect):** `55.0` corresponds to `495 / 9`.
- **Option D (Incorrect):** The exact arithmetic mean of `10..90` step `10` is `50.0`.

</details>

---

### 31. Question

```python
nums = [1, 2, 3, 4, 5, 6, 7, 8]
a = [n for n in nums if n % 2 == 0]
b = [n * n for n in a if n > 4]
```

What is `sum(a) + sum(b)`?

- [ ] **A.** `100`
- [ ] **B.** `120`
- [ ] **C.** `116`
- [ ] **D.** `136`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `6² + 8² = 36 + 64 = 100` is `sum(b)` alone, without adding `sum(a)`.
- **Option B (Correct):** `a = [2, 4, 6, 8]` → `sum(a) = 20`. `b` squares elements of `a` greater than `4` (`6, 8`) → `b = [36, 64]` → `sum(b) = 100`. Total: `20 + 100 = 120`.
- **Option C (Incorrect):** `4` is not `> 4`, so `4² = 16` is excluded from `b`.
- **Option D (Incorrect):** Both `4²` and `2²` are excluded from `b`.

</details>

---

### 32. Question

```python
x = [10, 20, 30]
y = (10, 20, 30)
z = {10, 20, 30, 20, 10}
```

Which quantitative comparisons hold true? (Select all that apply)

- [ ] **A.** `len(x) == len(y) == len(z)`
- [ ] **B.** `sum(x) == sum(y) == sum(z)`
- [ ] **C.** `x[0] + y[-1] == 40`
- [ ] **D.** `z[0] == 10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `z` deduplicates to `{10, 20, 30}`, so all three have length `3`.
- **Option B (Correct):** All three contain the numbers `10, 20, 30`, summing to `60`.
- **Option C (Correct):** `x[0] = 10` and `y[-1] = 30`, so `10 + 30 = 40`.
- **Option D (Incorrect):** Sets do not support indexing (`TypeError: 'set' object is not subscriptable`).

</details>

---

### 33. Question

```python
import copy
orig = [[1, 2], [3, 4]]
s = orig.copy()
d = copy.deepcopy(orig)
orig[0][1] = 20
orig[1].append(5)
```

What is `sum(s[0]) + sum(d[1])` after all lines execute? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `28`

#### Explanations:

Step-by-step derivation:

1. `s` is a shallow copy of `orig`, so `s[0]` shares the same list as `orig[0]`. Changing `orig[0][1] = 20` makes `s[0] = [1, 20]` → `sum(s[0]) = 1 + 20 = 21`.
2. `d` is a deep copy of `orig`, so `d[1]` remains isolated at `[3, 4]` even after `orig[1].append(5)` → `sum(d[1]) = 3 + 4 = 7`.
3. `21 + 7 = 28`.

</details>

---

### 34. Question

```python
text = "Mississippi"
counts = {}
for ch in text:
    counts[ch] = counts.get(ch, 0) + 1
```

Which statements accurately reflect the resulting dictionary `counts`? (Select all that apply)

- [ ] **A.** `len(counts) == 4`
- [ ] **B.** `counts["s"] == 4` and `counts["i"] == 4`
- [ ] **C.** `counts["p"] == 2` and `counts["M"] == 1`
- [ ] **D.** `sum(counts.values()) == 10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Distinct characters in `"Mississippi"` are `'M'`, `'i'`, `'s'`, `'p'` → `4` keys.
- **Option B (Correct):** `'s'` appears 4 times and `'i'` appears 4 times.
- **Option C (Correct):** `'p'` appears 2 times and `'M'` appears 1 time.
- **Option D (Incorrect):** `"Mississippi"` has `11` characters (`1 + 4 + 4 + 2 = 11`), not `10`.

</details>

---

### 35. Question

```python
a = [1, 2, 3, 4, 5, 6]
left = a[:3]
right = a[3:]
merged = right[::-1] + left[::2]
```

What is `len(merged)` and `merged[2]`?

- [ ] **A.** `len(merged) == 5`, `merged[2] == 4`
- [ ] **B.** `len(merged) == 5`, `merged[2] == 1`
- [ ] **C.** `len(merged) == 6`, `merged[2] == 4`
- [ ] **D.** `len(merged) == 4`, `merged[2] == 4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** `left = [1, 2, 3]` and `right = [4, 5, 6]`. `right[::-1] = [6, 5, 4]`, and `left[::2] = [1, 3]`. Concatenation yields `merged = [6, 5, 4, 1, 3]`, which has `len == 5` and `merged[2] == 4`.
- **Option B (Incorrect):** `1` is at `merged[3]`, not `merged[2]`.
- **Option C (Incorrect):** `left[::2]` drops `2`, so total length is `3 + 2 = 5`, not `6`.
- **Option D (Incorrect):** `right[::-1]` has 3 items and `left[::2]` has 2 items (`3 + 2 = 5`).

</details>

---

### 36. Question

```python
a = [
    {'id': 1, "name": "Laptop", "price": 65000, "tags": ["tech", "sale"]},
    {'id': 2, "name": "Mouse", "price": 9000, "tags": ["tech"]}
]
print(a[0]['tags'][1][0])
print(len(a[1]['tags'][0]))
```

Trace the exact two lines printed by this code.

- [ ] **A.** `t` then `4`
- [ ] **B.** `s` then `4`
- [ ] **C.** `sale` then `1`
- [ ] **D.** `s` then `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `a[0]['tags'][1]` is `'sale'`, whose index `0` is `'s'`, not `'t'`.
- **Option B (Correct):** `a[0]['tags'][1]` is `'sale'`, so `[0]` is `'s'`. Meanwhile `a[1]['tags'][0]` is `'tech'`, whose length is `4`.
- **Option C (Incorrect):** Indexing `'sale'` with `[0]` extracts `'s'`, and `len('tech')` is `4`.
- **Option D (Incorrect):** `a[1]['tags']` has length `1`, but `a[1]['tags'][0]` is the string `'tech'` of length `4`.

</details>

---

### 37. Question

```python
fruits = ["apple", "banana", "mango", "cherry"]
r1 = fruits.append("date")
r2 = fruits.insert(1, "apricot")
r3 = fruits.pop()
fruits.remove("banana")
print(r1, r2, r3)
print(fruits)
```

What exact output does this trace produce?

- [ ] **A.** `date apricot date` and `['apple', 'apricot', 'mango', 'cherry']`
- [ ] **B.** `None None date` and `['apple', 'apricot', 'mango', 'cherry']`
- [ ] **C.** `None None cherry` and `['apple', 'apricot', 'mango', 'date']`
- [ ] **D.** `None None None` and `['apple', 'apricot', 'mango', 'cherry']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `.append()` and `.insert()` return `None`, not the added strings.
- **Option B (Correct):** `r1 = None`, `r2 = None`. Before `pop()`, `fruits` is `['apple', 'apricot', 'banana', 'mango', 'cherry', 'date']`; `pop()` removes and returns `'date'` (`r3 = 'date'`), and `remove('banana')` leaves `['apple', 'apricot', 'mango', 'cherry']`.
- **Option C (Incorrect):** `'date'` was appended to the end, so `pop()` removes `'date'`, not `'cherry'`.
- **Option D (Incorrect):** `pop()` returns the popped value `'date'`, not `None`.

</details>

---

### 38. Question

```python
t = (10, 20, 30)
a, b, c = t
x = (42)
y = (42,)
print(type(x).__name__, type(y).__name__, a + c)
```

What exact line is printed?

- [ ] **A.** `tuple tuple 40`
- [ ] **B.** `int tuple 40`
- [ ] **C.** `int int 40`
- [ ] **D.** `int tuple 30`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `(42)` without a trailing comma is an `int`, not a `tuple`.
- **Option B (Correct):** `x = (42)` has type `int`, `y = (42,)` has type `tuple`, and unpacking `t` sets `a = 10, b = 20, c = 30`, so `a + c = 40`.
- **Option C (Incorrect):** `y = (42,)` has a trailing comma, making it a `tuple`.
- **Option D (Incorrect):** `a + c = 10 + 30 = 40`, not `30`.

</details>

---

### 39. Question

```python
student = {"name": "Riya", "age": 21}
print(student.get("phone", "N/A"))
print(student.get("age", 99))
print(len(student))
```

Trace the exact three lines printed.

- [ ] **A.** `N/A`, `99`, `3`
- [ ] **B.** `N/A`, `21`, `2`
- [ ] **C.** `None`, `21`, `2`
- [ ] **D.** `N/A`, `21`, `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `"age"` exists (`21`), and `.get()` does not insert `"phone"` into `student`.
- **Option B (Correct):** `"phone"` is missing so `.get("phone", "N/A")` prints `N/A`; `"age"` exists so `.get("age", 99)` prints `21`; `student` still has only `2` keys.
- **Option C (Incorrect):** Explicit default `"N/A"` overrides `None`.
- **Option D (Incorrect):** `.get()` is read-only and leaves `len(student) == 2`.

</details>

---

### 40. Question

```python
a = [1, 2, 3]
b = a
c = a.copy()
b.append(4)
a.insert(0, 0)
c.pop()
print(a, b, c)
```

Which statements accurately describe the traced values? (Select all that apply)

- [ ] **A.** `a == [0, 1, 2, 3, 4]`
- [ ] **B.** `b == [0, 1, 2, 3, 4]`
- [ ] **C.** `c == [1, 2]`
- [ ] **D.** `c == [0, 1, 2, 3]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** Both `b.append(4)` and `a.insert(0, 0)` mutate the shared list referenced by `a` and `b`, yielding `[0, 1, 2, 3, 4]`.
- **Option B (Correct):** `b` is an alias for `a`, so `b == [0, 1, 2, 3, 4]`.
- **Option C (Correct):** `c` was copied when `a` was `[1, 2, 3]`, and `c.pop()` removed `3`, leaving `[1, 2]`.
- **Option D (Incorrect):** `c` is independent of `a` and `b`.

</details>

---

### 41. Question

```python
items = ["a", "b", "c", "b", "a", "b"]
items.remove("b")
items.remove("b")
print(items)
```

What is printed by `print(items)`?

- [ ] **A.** `['a', 'c', 'a', 'b']`
- [ ] **B.** `['a', 'c', 'b', 'a']`
- [ ] **C.** `['a', 'c', 'a']`
- [ ] **D.** `ValueError: list.remove(x): x not in list`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:

- **Option A (Correct):** Each `remove("b")` deletes the leftmost `"b"`. First `remove` deletes index `1` → `['a', 'c', 'b', 'a', 'b']`; second `remove` deletes index `2` → `['a', 'c', 'a', 'b']`.
- **Option B (Incorrect):** The third `"b"` at the end remains, while the middle `"b"` was removed second.
- **Option C (Incorrect):** Only two calls to `remove("b")` ran, leaving the third `"b"`.
- **Option D (Incorrect):** `"b"` appears three times initially, so removing twice succeeds cleanly.

</details>

---

### 42. Question

```python
config = {
    "db": {"host": "localhost", "port": 5432},
    "api": {"timeout": 30, "retries": 3}
}
keys_list = []
for section, settings in config.items():
    for k in settings.keys():
        keys_list.append(f"{section}.{k}")
print(len(keys_list), keys_list[2])
```

What exact output does this nested dictionary trace print?

- [ ] **A.** `2 api.timeout`
- [ ] **B.** `4 api.timeout`
- [ ] **C.** `4 db.port`
- [ ] **D.** `6 api.retries`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** There are 2 inner keys per section (`2 + 2 = 4` total).
- **Option B (Correct):** Iteration preserves insertion order: `keys_list` receives `"db.host"` (0), `"db.port"` (1), `"api.timeout"` (2), and `"api.retries"` (3). Thus `len(keys_list) == 4` and `keys_list[2] == "api.timeout"`.
- **Option C (Incorrect):** `"db.port"` is at index `1`, not `2`.
- **Option D (Incorrect):** Only 4 leaf keys exist across the inner dictionaries.

</details>

---

### 43. Question

```python
nums = [10, 20, 30, 40, 50]
print(nums[10:20])
print(nums[-3:-1])
```

What exact two lists are printed?

- [ ] **A.** `IndexError` on the first line
- [ ] **B.** `[]` then `[30, 40]`
- [ ] **C.** `[]` then `[30, 40, 50]`
- [ ] **D.** `[50]` then `[20, 30]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** Out-of-bounds slicing never raises `IndexError`; it returns `[]`.
- **Option B (Correct):** `nums[10:20]` clamps to `[]`. For `nums[-3:-1]`, index `-3` is `30` (index `2`) and `-1` is `50` (index `4`, excluded), returning `[30, 40]`.
- **Option C (Incorrect):** Stop index `-1` excludes `50`.
- **Option D (Incorrect):** `nums[10:20]` is completely past the end, so it is `[]`.

</details>

---

### 44. Question

```python
def compute(a, b):
    s = a + b
    print(s)

out = compute(7, 8)
```

Which statements accurately trace what happens when this snippet runs? (Select all that apply)

- [ ] **A.** `15` is printed to the console.
- [ ] **B.** `out` is assigned the value `None`.
- [ ] **C.** Trying `out + 5` afterward raises `TypeError`.
- [ ] **D.** `out` is assigned the integer `15`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** `print(s)` outputs `15` to stdout.
- **Option B (Correct):** `compute` has no `return` statement, so it implicitly returns `None`.
- **Option C (Correct):** Attempting `None + 5` raises `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`.
- **Option D (Incorrect):** `print()` does not return a value to the caller.

</details>

---

### 45. Question

```python
data = (1, 2, [3, 4])
data[2].append(5)
data[2][0] = 99
print(data)
```

Trace the execution of this snippet.

- [ ] **A.** Raises `TypeError` on `data[2].append(5)` because `data` is a tuple.
- [ ] **B.** Raises `TypeError` on `data[2][0] = 99`.
- [ ] **C.** Prints `(1, 2, [99, 4, 5])` without raising any error.
- [ ] **D.** Prints `(1, 2, [3, 4])` because tuple mutations are ignored.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:

- **Option A (Incorrect):** The tuple reference at index `2` is not being reassigned; the inner mutable list is being mutated via `.append()`.
- **Option B (Incorrect):** `data[2][0] = 99` assigns index `0` of the inner `list`, which is mutable.
- **Option C (Correct):** Both `append(5)` and `[0] = 99` modify the inner list object stored inside the tuple, printing `(1, 2, [99, 4, 5])`.
- **Option D (Incorrect):** Python never silently ignores mutations.

</details>

---

### 46. Question

```python
words = ["ml", "ai", "data", "ml", "python"]
s = set(words)
s.add("nlp")
s.remove("ai")
s.add("data")
print(len(s))
```

What exact integer is printed? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:

Step-by-step derivation:

1. `s = set(words)` starts with 4 unique strings: `{"ml", "ai", "data", "python"}`.
2. `s.add("nlp")` adds a new element → 5 elements.
3. `s.remove("ai")` removes `"ai"` → 4 elements (`{"ml", "data", "python", "nlp"}`).
4. `s.add("data")` adds an already-present element, leaving size unchanged at `4`.

</details>

---

### 47. Question

```python
a = {}
b = set()
c = (10)
d = (10,)
types = [type(a).__name__, type(b).__name__, type(c).__name__, type(d).__name__]
print(types)
```

What exact list is printed?

- [ ] **A.** `['set', 'set', 'tuple', 'tuple']`
- [ ] **B.** `['dict', 'set', 'int', 'tuple']`
- [ ] **C.** `['dict', 'set', 'tuple', 'tuple']`
- [ ] **D.** `['dict', 'dict', 'int', 'tuple']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `{}` is a `dict`, and `(10)` is an `int`.
- **Option B (Correct):** `{}` → `'dict'`, `set()` → `'set'`, `(10)` → `'int'`, `(10,)` → `'tuple'`, producing `['dict', 'set', 'int', 'tuple']`.
- **Option C (Incorrect):** `(10)` lacks a trailing comma, so it is `'int'`, not `'tuple'`.
- **Option D (Incorrect):** `set()` is `'set'`, not `'dict'`.

</details>

---

### 48. Question

```python
grid = [[i * 2 + j for j in range(3)] for i in range(2)]
flat_even = [x for row in grid for x in row if x % 2 == 0]
```

Which statements accurately trace `grid` and `flat_even`? (Select all that apply)

- [ ] **A.** `grid == [[0, 1, 2], [2, 3, 4]]`
- [ ] **B.** `flat_even == [0, 2, 2, 4]`
- [ ] **C.** `len(set(flat_even)) == 3`
- [ ] **D.** `sum(flat_even) == 10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:

- **Option A (Correct):** For `i=0`: `[0, 1, 2]`; for `i=1`: `[2, 3, 4]`.
- **Option B (Correct):** Even elements across `grid` in row-major order are `0, 2` (from row 0) and `2, 4` (from row 1) → `[0, 2, 2, 4]`.
- **Option C (Correct):** `set([0, 2, 2, 4]) = {0, 2, 4}`, which has length `3`.
- **Option D (Incorrect):** `0 + 2 + 2 + 4 = 8`, not `10`.

</details>

---

### 49. Question

```python
records = [("A", 10), ("B", 20), ("C", 30)]
d = {}
for idx, (k, v) in enumerate(records):
    d[k] = v + idx
print(list(d.items()))
```

What exact output is printed?

- [ ] **A.** `[('A', 10), ('B', 20), ('C', 30)]`
- [ ] **B.** `[('A', 10), ('B', 21), ('C', 32)]`
- [ ] **C.** `[('A', 11), ('B', 22), ('C', 33)]`
- [ ] **D.** `ValueError: not enough values to unpack`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** Each value has `idx` (`0, 1, 2`) added to it.
- **Option B (Correct):** At `idx=0`, `d['A'] = 10 + 0 = 10`; at `idx=1`, `d['B'] = 20 + 1 = 21`; at `idx=2`, `d['C'] = 30 + 2 = 32`. Preserving insertion order gives `[('A', 10), ('B', 21), ('C', 32)]`.
- **Option C (Incorrect):** `enumerate` starts at `idx = 0`, not `1`.
- **Option D (Incorrect):** `idx, (k, v)` unpacks `(idx, (k, v))` cleanly.

</details>

---

### 50. Question

```python
word = "Python"
try:
    word[0] = "J"
    status = "ok"
except TypeError:
    status = "immutable"
print(status, word[1:4], word[::-1])
```

What exact output does this snippet print?

- [ ] **A.** `ok yth nohtyJ`
- [ ] **B.** `immutable yth nohtyP`
- [ ] **C.** `immutable ytho nohtyP`
- [ ] **D.** `ok yth nohtyP`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:

- **Option A (Incorrect):** `word[0] = "J"` raises `TypeError` because strings are immutable, so `status` is set in the `except` block.
- **Option B (Correct):** `word[0] = "J"` triggers `TypeError` → `status = "immutable"`. `word[1:4]` is `"yth"`, and `word[::-1]` is `"nohtyP"`.
- **Option C (Incorrect):** `word[1:4]` stops before index `4` (`'o'`), giving `"yth"`, not `"ytho"`.
- **Option D (Incorrect):** `status` becomes `"immutable"`, not `"ok"`.

</details>

---
