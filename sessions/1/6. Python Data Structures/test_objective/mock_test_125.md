# Mock Test — Python Data Structures (125 Questions)

### 1. Question

Which Python data structure is defined as an ordered, mutable collection enclosed in square brackets `[ ]`?

- [ ] **A.** Tuple
- [ ] **B.** Set
- [ ] **C.** List
- [ ] **D.** Dictionary

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A tuple is enclosed in parentheses `( )` and is immutable after creation.
- **Option B (Incorrect):** A set is an unordered collection of unique items created with `{ }` or `set()`.
- **Option C (Correct):** A list is an ordered, changeable (mutable) collection written in square brackets `[ ]` that supports zero-based indexing.
- **Option D (Incorrect):** A dictionary stores key-value pairs in curly braces `{ }` rather than an ordered sequence of standalone items in square brackets.

</details>

---

### 2. Question

What is the key behavioral difference between a Python list and a Python tuple?

- [ ] **A.** Lists allow duplicate elements, whereas tuples automatically remove duplicates.
- [ ] **B.** Lists are mutable after creation, whereas tuples are immutable after creation.
- [ ] **C.** Lists support zero-based indexing, whereas tuples only support key-based lookup.
- [ ] **D.** Lists can store mixed data types, whereas tuples can only store integers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both lists and tuples allow duplicate elements; sets are the structure that removes duplicates.
- **Option B (Correct):** Lists can be modified in place (`append`, item assignment, `remove`), whereas tuples cannot be altered once created (`TypeError` on item assignment).
- **Option C (Incorrect):** Both lists and tuples are sequences that support zero-based integer indexing (`seq[0]`).
- **Option D (Incorrect):** Both lists and tuples can hold mixed data types such as strings, numbers, and booleans.

</details>

---

### 3. Question

Which statements accurately describe Python dictionaries? (Select all that apply)

- [ ] **A.** They store data as key-value pairs enclosed in curly braces `{ }`.
- [ ] **B.** Dictionary keys must be unique within a single dictionary.
- [ ] **C.** Lists are valid dictionary keys because they are ordered.
- [ ] **D.** Python 3.7+ dictionaries preserve the insertion order of keys.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Dictionaries map keys to values using curly braces, such as `{"name": "Riya", "age": 21}`.
- **Option B (Correct):** Duplicate keys are not allowed; assigning to an existing key overwrites its previous value.
- **Option C (Incorrect):** Dictionary keys must be immutable/hashable (such as strings, numbers, or tuples of hashable items); mutable lists cannot be dictionary keys.
- **Option D (Correct):** Modern Python (3.7+) dictionaries remember the insertion order of keys.

</details>

---

### 4. Question

What does the expression `type({})` evaluate to in Python?

- [ ] **A.** `<class 'set'>`
- [ ] **B.** `<class 'dict'>`
- [ ] **C.** `<class 'tuple'>`
- [ ] **D.** `<class 'list'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** An empty set must be created explicitly using `set()`, not `{}`.
- **Option B (Correct):** Empty curly braces `{}` always create an empty dictionary (`<class 'dict'>`) in Python.
- **Option C (Incorrect):** An empty tuple is created using `()`.
- **Option D (Incorrect):** An empty list is created using `[]`.

</details>

---

### 5. Question

Why does checking `item in collection` run much faster on a `set` than on a `list` for large datasets?

- [ ] **A.** Sets sort their elements alphabetically before every search.
- [ ] **B.** Sets use hash-based lookup (`O(1)` average time), whereas lists scan elements sequentially (`O(n)` worst case).
- [ ] **C.** Sets store only integers in contiguous C arrays, whereas lists store strings.
- [ ] **D.** Sets automatically compress elements in memory to half the size of a list.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sets are unordered collections and do not sort their elements.
- **Option B (Correct):** Sets rely on hash tables, giving roughly constant-time `O(1)` average membership lookup regardless of size, while lists may have to inspect every element (`O(n)`).
- **Option C (Incorrect):** Sets can store any hashable type (strings, ints, tuples), not only integers.
- **Option D (Incorrect):** The speedup comes from hash-based indexing rather than memory compression.

</details>

---

### 6. Question

Which of the following Python data types are immutable? (Select all that apply)

- [ ] **A.** `tuple`
- [ ] **B.** `str`
- [ ] **C.** `set`
- [ ] **D.** `int`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Tuples cannot have elements reassigned, appended, or removed after creation.
- **Option B (Correct):** Strings are immutable sequences; attempting `word[0] = "J"` raises a `TypeError`.
- **Option C (Incorrect):** Sets are mutable; you can call `.add()` and `.remove()` on an existing set.
- **Option D (Correct):** Integers (along with floats and booleans) are immutable; `x += 1` rebinds the variable name to a new integer object rather than mutating the original integer.

</details>

---

### 7. Question

How do you properly create a single-element tuple holding the integer `42`?

- [ ] **A.** `(42)`
- [ ] **B.** `[42]`
- [ ] **C.** `(42,)`
- [ ] **D.** `{42}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `(42)` without a trailing comma is evaluated as the integer `42` inside grouping parentheses (`<class 'int'>`).
- **Option B (Incorrect):** `[42]` creates a one-element list, not a tuple.
- **Option C (Correct):** The trailing comma in `(42,)` tells Python to construct a single-item tuple (`<class 'tuple'>`).
- **Option D (Incorrect):** `{42}` creates a one-element set, not a tuple.

</details>

---

### 8. Question

Which list methods modify the list in place and return `None`? (Select all that apply)

- [ ] **A.** `append(x)`
- [ ] **B.** `insert(i, x)`
- [ ] **C.** `pop()`
- [ ] **D.** `remove(x)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `append(x)` adds `x` to the end of the list in place and returns `None`.
- **Option B (Correct):** `insert(i, x)` inserts `x` at index `i` in place and returns `None`.
- **Option C (Incorrect):** `pop()` removes the last element (or element at index `i`) and returns the removed value, not `None`.
- **Option D (Correct):** `remove(x)` deletes the first matching occurrence of `x` in place and returns `None`.

</details>

---

### 9. Question

What is the primary advantage of `student.get("phone", "N/A")` over `student["phone"]` when `"phone"` might be absent?

- [ ] **A.** `.get()` automatically adds `"phone": "N/A"` permanently into `student`.
- [ ] **B.** `.get()` returns `"N/A"` instead of raising a `KeyError` when the key is missing.
- [ ] **C.** `.get()` searches both keys and values simultaneously.
- [ ] **D.** `.get()` converts the dictionary into a tuple so it cannot crash.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.get()` only performs a read lookup and returns the fallback value without mutating the dictionary.
- **Option B (Correct):** Direct bracket lookup `student["phone"]` raises `KeyError` on a missing key, whereas `.get(key, default)` safely returns the provided default (or `None` if no default is passed).
- **Option C (Incorrect):** `.get()` only looks up by key, never by value.
- **Option D (Incorrect):** `.get()` does not change the dictionary's type.

</details>

---

### 10. Question

Which Python container best matches the shape of JSON records commonly passed to `pd.DataFrame(records)`?

- [ ] **A.** A set of tuples
- [ ] **B.** A tuple of strings
- [ ] **C.** A list of dictionaries
- [ ] **D.** A dictionary of sets

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Sets are unordered and lack named field labels for columns.
- **Option B (Incorrect):** A tuple of strings represents a fixed sequence of text values, not structured multi-field records.
- **Option C (Correct):** A list of dictionaries models a table of records where each dictionary holds named fields (keys) and values, matching standard JSON arrays and `pd.DataFrame(records)`.
- **Option D (Incorrect):** A dictionary of sets does not represent ordered tabular rows with named fields.

</details>

---

### 11. Question

In Python, what happens when you assign `b = a` where `a = [1, 2, 3]`, and then call `b.append(4)`?

- [ ] **A.** Only `b` becomes `[1, 2, 3, 4]`; `a` stays `[1, 2, 3]`.
- [ ] **B.** Both `a` and `b` become `[1, 2, 3, 4]` because both names reference the same list object.
- [ ] **C.** Python raises a `TypeError` because lists cannot be aliased.
- [ ] **D.** `a` becomes `[4]` and `b` becomes `[1, 2, 3]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Assigning `b = a` does not copy the list; `.copy()` or slicing `a[:]` is required to create an independent list.
- **Option B (Correct):** `b = a` binds `b` to the exact same mutable list object in memory, so mutating through `b` is visible through `a`.
- **Option C (Incorrect):** Variable aliasing is completely valid in Python and raises no error.
- **Option D (Incorrect):** `append(4)` adds `4` to the end of the shared list rather than replacing `a`.

</details>

---

### 12. Question

Which statements about Python sets are true? (Select all that apply)

- [ ] **A.** Sets automatically discard duplicate elements.
- [ ] **B.** Sets preserve the exact insertion order of elements when printed.
- [ ] **C.** Set elements can be accessed by integer index such as `tags[0]`.
- [ ] **D.** Passing a list to `set(my_list)` is a standard way to deduplicate elements.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, D**

#### Explanations:
- **Option A (Correct):** Sets enforce uniqueness, collapsing duplicate values automatically.
- **Option B (Incorrect):** Sets are unordered collections; printed order is not guaranteed to match insertion order.
- **Option C (Incorrect):** Because sets are unordered, they do not support indexing (`TypeError: 'set' object is not subscriptable`).
- **Option D (Correct):** Converting a list with `set(my_list)` removes duplicate values in one step.

</details>

---

### 13. Question

What does `student.items()` return when called on a dictionary `student`?

- [ ] **A.** A list containing only the dictionary's values
- [ ] **B.** A `dict_items` view yielding `(key, value)` pairs for iteration
- [ ] **C.** A set of keys sorted alphabetically
- [ ] **D.** The total integer count of key-value pairs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Values alone are accessed via `.values()`, not `.items()`.
- **Option B (Correct):** `.items()` returns a `dict_items` view object exposing `(key, value)` tuples, enabling `for key, value in student.items():`.
- **Option C (Incorrect):** `.keys()` exposes keys (in insertion order, not sorted).
- **Option D (Incorrect):** The number of pairs is obtained using `len(student)`.

</details>

---

### 14. Question

Which Python types support sequence slicing with `[start:stop:step]`? (Select all that apply)

- [ ] **A.** `list`
- [ ] **B.** `tuple`
- [ ] **C.** `str`
- [ ] **D.** `dict`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Lists are ordered sequences and support `[start:stop:step]` slicing.
- **Option B (Correct):** Tuples are ordered sequences and return a new tuple when sliced.
- **Option C (Correct):** Strings are ordered character sequences and support slicing such as `"Python"[1:4]`.
- **Option D (Incorrect):** Dictionaries use key-based lookup rather than numeric positional slicing.

</details>

---

### 15. Question

In Python, how does a shallow copy (`.copy()`) differ from a deep copy (`copy.deepcopy()`)?

- [ ] **A.** Shallow copy converts a list into a tuple, while deep copy keeps it a list.
- [ ] **B.** Shallow copy duplicates only the outer container so nested mutable objects remain shared, whereas deep copy recursively duplicates nested objects too.
- [ ] **C.** Shallow copy removes duplicate values, whereas deep copy keeps duplicates.
- [ ] **D.** Shallow copy only works on dictionaries, whereas deep copy only works on sets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.copy()` returns the same container type (a new `list` for a `list`).
- **Option B (Correct):** A shallow copy creates a new outer container holding references to the original inner objects, while `copy.deepcopy()` recursively clones nested containers so changes inside nested objects do not leak across copies.
- **Option C (Incorrect):** Copying never deduplicates elements.
- **Option D (Incorrect):** Both shallow and deep copying apply across lists, dictionaries, sets, and nested structures.

</details>

---

### 16. Question

In Python's built-in type system, how does Python's `list` compare to Java's `ArrayList` and `LinkedList`?

- [ ] **A.** Python provides separate built-in `arraylist` and `linkedlist` keywords.
- [ ] **B.** Python exposes a single general-purpose built-in `list` type rather than separate `ArrayList` and `LinkedList` built-in types.
- [ ] **C.** Python's `list` is actually an immutable tuple wrapper that cannot grow.
- [ ] **D.** Python cannot implement linked lists because it runs on a C/C++ interpreter.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python has no separate built-in `ArrayList` or `LinkedList` types.
- **Option B (Correct):** As noted in the lecture notes, Python presents a single general-purpose `list` type (implemented on top of a C/C++ interpreter), while linked lists or doubly linked lists can be built manually if needed.
- **Option C (Incorrect):** Python lists are mutable and dynamically resizeable.
- **Option D (Incorrect):** Linked lists and doubly linked lists can still be implemented manually using Python objects.

</details>

---

### 17. Question

What is the key difference between a function that `print()`s a computed value and a function that `return`s it?

- [ ] **A.** `print()` outputs the value to the screen and hands back `None`, whereas `return` passes the value back to the caller for storage or further computation.
- [ ] **B.** `print()` stores the value in a global dictionary, whereas `return` deletes it.
- [ ] **C.** `print()` only works inside lists, whereas `return` only works inside tuples.
- [ ] **D.** There is no difference; both allow assigning the result to a variable in the caller.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Printing only displays text to standard output without returning the computed value (`None` is returned implicitly), whereas `return` delivers the value to the calling expression.
- **Option B (Incorrect):** `print()` does not store values in any dictionary, and `return` preserves the value for the caller.
- **Option C (Incorrect):** Both `print()` and `return` are general Python statements/functions unrelated to specific containers.
- **Option D (Incorrect):** Assigning a function call that only `print()`s captures `None`, not the printed value.

</details>

---

### 18. Question

Which statements are true about Python tuple unpacking? (Select all that apply)

- [ ] **A.** `lat, lon = (19.076, 72.877)` assigns `19.076` to `lat` and `72.877` to `lon`.
- [ ] **B.** Unpacking requires the number of target variables on the left to match the number of values on the right.
- [ ] **C.** Unpacking `a, b = (1, 2, 3)` silently ignores `3` and assigns `a=1, b=2`.
- [ ] **D.** Functions returning `return min(nums), max(nums)` return a tuple that can be unpacked directly by the caller.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Positional unpacking binds each variable on the left to the corresponding element in the tuple.
- **Option B (Correct):** Standard unpacking requires an exact match in element count.
- **Option C (Incorrect):** Mismatched counts raise `ValueError: too many values to unpack (expected 2)`.
- **Option D (Correct):** Returning comma-separated expressions packs them into a tuple, which can be unpacked via `low, high = min_max(nums)`.

</details>

---

### 19. Question

Which scenario is best suited for a `tuple` rather than a `list`, `dict`, or `set`?

- [ ] **A.** Tracking a growing log of daily website visitors where duplicates must be removed automatically.
- [ ] **B.** Storing fixed RGB color coordinates `(255, 128, 0)` that must not be modified accidentally.
- [ ] **C.** Mapping product names to their current inventory counts.
- [ ] **D.** Maintaining a shopping cart where items are frequently added and removed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Removing duplicates and tracking unique members calls for a `set`.
- **Option B (Correct):** Fixed-shape immutable records like RGB values or `(lat, lon)` coordinates are the ideal use case for a `tuple`.
- **Option C (Incorrect):** Mapping product names (keys) to inventory counts (values) calls for a `dict`.
- **Option D (Incorrect):** An ordered collection that grows and shrinks calls for a `list`.

</details>

---

### 20. Question

Given a list `nums = [10, 20, 30, 40, 50]`, how does Python handle an out-of-range index `nums[100]` versus an out-of-range slice `nums[100:200]`?

- [ ] **A.** Both raise `IndexError`.
- [ ] **B.** Both return `[]`.
- [ ] **C.** `nums[100]` raises `IndexError`, whereas `nums[100:200]` returns `[]`.
- [ ] **D.** `nums[100]` returns `None`, whereas `nums[100:200]` raises `KeyError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Slicing in Python is forgiving and does not raise `IndexError` on out-of-bounds boundaries.
- **Option B (Incorrect):** Direct single-item indexing does not return `[]`; it raises an error when the index does not exist.
- **Option C (Correct):** Single-element indexing raises `IndexError` for nonexistent positions, while slicing clamps out-of-range bounds and returns an empty list `[]`.
- **Option D (Incorrect):** Lists raise `IndexError` (not `None`) on invalid index access, and `KeyError` belongs to dictionaries.

</details>

---

### 21. Question

What is the general syntax for a filtered list comprehension in Python?

- [ ] **A.** `[expr for item in sequence if condition]`
- [ ] **B.** `{expr for item in sequence : condition}`
- [ ] **C.** `(if condition : expr for item in sequence)`
- [ ] **D.** `[if condition for item in sequence -> expr]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A filtered list comprehension encloses `expr for item in sequence if condition` inside square brackets `[ ]`.
- **Option B (Incorrect):** Curly braces with a colon do not form a list comprehension.
- **Option C (Incorrect):** Parentheses do not produce a list, and the `if` filter appears after the `for` clause.
- **Option D (Incorrect):** This is invalid Python syntax.

</details>

---

### 22. Question

Which set operators and methods match their correct meanings in Python? (Select all that apply)

- [ ] **A.** `a | b` or `a.union(b)` returns all items present in either `a` or `b`.
- [ ] **B.** `a & b` or `a.intersection(b)` returns only items present in both `a` and `b`.
- [ ] **C.** `a - b` returns items present in `a` that are not in `b`.
- [ ] **D.** `a + b` merges two sets into a single list containing duplicates.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The `|` operator / `.union()` computes the set union.
- **Option B (Correct):** The `&` operator / `.intersection()` computes the set intersection.
- **Option C (Correct):** The `-` operator computes the set difference (elements in `a` excluding those in `b`).
- **Option D (Incorrect):** The `+` operator is unsupported on sets (`TypeError: unsupported operand type(s) for +: 'set' and 'set'`).

</details>

---

### 23. Question

```python
config = {
    "database": {"host": "localhost", "port": 5432},
    "api": {"timeout": 30, "retries": 3}
}
```

How many total top-level keys exist in `config`, and how many total leaf integer values exist across the entire nested structure? (Enter the sum of both counts as a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Step-by-step derivation:
1. Top-level keys in `config`: `"database"` and `"api"` → `2` top-level keys.
2. Leaf integer values across nested dictionaries: `5432` (in `"database"`), `30` and `3` (in `"api"`) → `3` integer values (`"localhost"` is a string).
3. Total sum: `2 + 3 = 5`.

</details>

---

### 24. Question

```python
nums = [10, 20, 30, 40, 50]
```

What is the index of the element `40` when accessed via negative indexing? (Enter a whole number, including the minus sign)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `-2`

#### Explanations:
Step-by-step derivation:
1. Negative indexing counts backward from the end of the sequence.
2. `nums[-1]` is `50` (last item).
3. `nums[-2]` is `40` (second item from the end).

</details>

---

### 25. Question

Which methods are valid ways to create an independent shallow copy of a flat list `original = [1, 2, 3]`? (Select all that apply)

- [ ] **A.** `copy = original.copy()`
- [ ] **B.** `copy = list(original)`
- [ ] **C.** `copy = original[:]`
- [ ] **D.** `copy = original`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.copy()` creates a new list object containing the same element references.
- **Option B (Correct):** Passing `original` to the `list()` constructor creates a new independent list.
- **Option C (Correct):** Full-slice syntax `original[:]` returns a shallow copy of the list.
- **Option D (Incorrect):** `copy = original` only creates a second reference (alias) to the exact same list object.

</details>

---
### 26. Question

What does `type(k)` evaluate to when `k = (1, 1, 1, 1)`, and how many elements does `k` hold?

- [ ] **A.** `<class 'set'>` with `1` element
- [ ] **B.** `<class 'tuple'>` with `4` elements
- [ ] **C.** `<class 'tuple'>` with `1` element
- [ ] **D.** `<class 'list'>` with `4` elements

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sets use curly braces `{ }` and drop duplicates, whereas `k` uses parentheses `( )`.
- **Option B (Correct):** Unlike sets, tuples allow duplicate elements without collapsing them, so `(1, 1, 1, 1)` is a `<class 'tuple'>` of length `4`.
- **Option C (Incorrect):** Tuples retain all duplicate entries.
- **Option D (Incorrect):** Parentheses denote a tuple, not a list.

</details>

---

### 27. Question

Which statement accurately describes mutability for Python strings, integers, floats, and booleans?

- [ ] **A.** Strings are mutable because characters can be accessed via `word[0]`, while ints are immutable.
- [ ] **B.** All four (`str`, `int`, `float`, `bool`) are immutable; operations like `x += 1` rebind the variable name to a new object.
- [ ] **C.** Booleans and integers are mutable, while floats and strings are immutable.
- [ ] **D.** Strings and floats are mutable only when stored inside a list.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Strings support indexing for reading, not item assignment; `word[0] = "J"` raises `TypeError`.
- **Option B (Correct):** `str`, `int`, `float`, and `bool` are all immutable types in Python; `x = 5; x += 1` creates/rebinds `x` to `6` without mutating `5`.
- **Option C (Incorrect):** None of `bool`, `int`, `float`, or `str` are mutable.
- **Option D (Incorrect):** Storing an immutable object inside a mutable list does not make the inner object mutable.

</details>

---

### 28. Question

In a dictionary `d`, what happens if you define or assign the same key twice, such as `d = {"a": 1, "b": 2, "a": 99}`?

- [ ] **A.** Python raises a `KeyError` during dictionary creation.
- [ ] **B.** Python stores both values in a list `[1, 99]` under `"a"`.
- [ ] **C.** The second assignment overwrites the first, leaving `d["a"] == 99`.
- [ ] **D.** Python ignores the second assignment and keeps `d["a"] == 1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Duplicate keys in a dictionary literal do not raise an error.
- **Option B (Incorrect):** Python does not automatically wrap colliding values into a list.
- **Option C (Correct):** Dictionary keys are unique; any later key-value entry with the same key overwrites the earlier value.
- **Option D (Incorrect):** The later entry wins, not the earlier one.

</details>

---

### 29. Question

Which statements accurately describe the `dict` methods `.keys()`, `.values()`, `.items()`, and `.pop(key)`? (Select all that apply)

- [ ] **A.** `.keys()` provides all keys in the dictionary.
- [ ] **B.** `.values()` provides all values in the dictionary.
- [ ] **C.** `.pop(key)` removes the specified key and returns its associated value.
- [ ] **D.** `.items()` returns only the keys sorted in ascending order.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.keys()` returns a view of all keys in the dictionary.
- **Option B (Correct):** `.values()` returns a view of all values in the dictionary.
- **Option C (Correct):** `.pop(key)` deletes the entry for `key` and returns the removed value.
- **Option D (Incorrect):** `.items()` returns a `dict_items` view of `(key, value)` pairs, not sorted keys.

</details>

---

### 30. Question

Which rule of thumb correctly summarizes when to use each of Python's four core containers?

- [ ] **A.** Use a `tuple` for many changing records, a `set` for key-value pairs, a `list` for immutable triples, and a `dict` for deduplication.
- [ ] **B.** Use a `dict` for one named record, a `list` for many ordered items that may change, a `set` for uniqueness, and a `tuple` when data must not change.
- [ ] **C.** Use a `list` for O(1) uniqueness checks, a `tuple` for mutable configs, a `dict` for positional indexing, and a `set` for ordered rows.
- [ ] **D.** Use a `set` when order must be strictly preserved with duplicates, and a `tuple` when items need frequent `.append()` calls.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Every container's role is mismatched here.
- **Option B (Correct):** As summarized in the Pre-Notes decision guide: `dict` maps named fields for a record, `list` holds ordered mutable sequences, `set` guarantees uniqueness/fast membership, and `tuple` locks fixed records.
- **Option C (Incorrect):** Lists perform O(n) scans, tuples are immutable, dicts are key-indexed, and sets are unordered.
- **Option D (Incorrect):** Sets drop duplicates and are unordered; tuples do not have `.append()`.

</details>

---

### 31. Question

Which Python list operations mutate the list in place? (Select all that apply)

- [ ] **A.** `items.sort()`
- [ ] **B.** `items.reverse()`
- [ ] **C.** `items.extend(["a", "b"])`
- [ ] **D.** `items.count("x")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.sort()` reorders the list in place.
- **Option B (Correct):** `.reverse()` reverses the element order in place.
- **Option C (Correct):** `.extend(["a", "b"])` appends each element of the iterable to the list in place.
- **Option D (Incorrect):** `.count("x")` simply inspects the list and returns an integer count without modifying the list.

</details>

---

### 32. Question

Why are `list` objects prohibited from being used as keys in a Python dictionary?

- [ ] **A.** Lists can only store numbers, while dictionary keys must be strings.
- [ ] **B.** Lists are mutable (unhashable), whereas dictionary keys must be immutable/hashable so their hash does not change.
- [ ] **C.** Lists have a maximum length of 2 items when placed inside curly braces.
- [ ] **D.** Lists automatically convert into sets inside dictionaries.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Dictionary keys can also be integers, floats, booleans, or tuples of hashable items, not just strings.
- **Option B (Correct):** Dictionaries rely on hash-based lookup; mutable objects like lists are unhashable because modifying them would invalidate their hash bucket (`TypeError: unhashable type: 'list'`).
- **Option C (Incorrect):** There is no 2-item limit; lists of any length are rejected as keys.
- **Option D (Incorrect):** Lists are never implicitly converted into sets.

</details>

---

### 33. Question

What does the slice expression `nums[::-1]` produce for `nums = [10, 20, 30, 40, 50]`?

- [ ] **A.** `[10, 30, 50]`
- [ ] **B.** `[50, 40, 30, 20, 10]`
- [ ] **C.** `[20, 30, 40]`
- [ ] **D.** `[50]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[10, 30, 50]` is produced by `nums[::2]` (step `+2`).
- **Option B (Correct):** A step of `-1` with omitted `start` and `stop` traverses the sequence from end to start, returning a reversed copy `[50, 40, 30, 20, 10]`.
- **Option C (Incorrect):** `[20, 30, 40]` is produced by `nums[1:4]`.
- **Option D (Incorrect):** `[50]` is produced by `nums[-1:]`.

</details>

---

### 34. Question

In the lecture notes, how do `time.time()` and `time.sleep(n)` behave when benchmarking operations?

- [ ] **A.** `time.time()` returns current time in seconds as a float, and `time.sleep(n)` pauses execution for `n` seconds.
- [ ] **B.** `time.time()` returns the count of CPU cores, and `time.sleep(n)` clears RAM.
- [ ] **C.** `time.time()` returns a list of timestamps, and `time.sleep(n)` repeats a loop `n` times.
- [ ] **D.** `time.time()` only works inside dictionaries, and `time.sleep(n)` takes milliseconds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `time.time()` returns a floating-point number of seconds since the epoch, and `time.sleep(n)` suspends execution for `n` seconds so `end - start` measures elapsed wall-clock time.
- **Option B (Incorrect):** Neither function measures CPU cores or clears RAM.
- **Option C (Incorrect):** `time.time()` returns a single float, and `time.sleep(n)` delays execution rather than looping.
- **Option D (Incorrect):** `time.sleep(n)` accepts seconds (not milliseconds) and `time.time()` works anywhere.

</details>

---

### 35. Question

In the lecture notes' performance comparison, roughly how much faster was set membership lookup compared to list membership lookup, and how did NumPy compare to Pandas for certain operations?

- [ ] **A.** Sets were ~10× slower than lists; NumPy was ~100× slower than Pandas.
- [ ] **B.** Sets were ~10× faster than lists; NumPy was ~100× faster than Pandas.
- [ ] **C.** Sets and lists had identical speed; Pandas was ~10× faster than NumPy.
- [ ] **D.** Sets were ~2× faster than lists; NumPy was ~2× faster than Pandas.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both directions are reversed; hash-based and lower-level implementations are faster, not slower.
- **Option B (Correct):** The lecture notes highlight that hash-based set lookup measured roughly 10× faster than list linear scanning, illustrating the same lower-level speedup principle where NumPy can be around 100× faster than Pandas on certain operations.
- **Option C (Incorrect):** Lookup speeds differ substantially due to `O(1)` hashing vs `O(n)` scanning.
- **Option D (Incorrect):** The observed order-of-magnitude differences cited in Notes are ~10× and ~100×.

</details>

---

### 36. Question

A teammate stores 10,000 user IDs in a list `user_ids` and checks `"U-4821" in user_ids` thousands of times per second. Which change best fixes the performance bottleneck?

- [ ] **A.** Convert `user_ids` into a tuple: `user_ids = tuple(user_ids)`
- [ ] **B.** Convert `user_ids` into a set: `user_ids = set(user_ids)`
- [ ] **C.** Reverse the list first: `user_ids.reverse()`
- [ ] **D.** Store each ID inside a nested 1-element list: `[[uid] for uid in user_ids]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Tuples also perform sequential `O(n)` membership scanning just like lists.
- **Option B (Correct):** Converting to a `set` enables `O(1)` hash-based membership checks instead of scanning up to 10,000 elements per query.
- **Option C (Incorrect):** Reversing only changes which elements are near the front, leaving worst-case and average lookup `O(n)`.
- **Option D (Incorrect):** Wrapping elements in nested lists adds overhead and breaks direct string membership testing.

</details>

---

### 37. Question

```python
config = ("localhost", 5432, "mydb")
config[0] = "127.0.0.1"
```

What happens when this code runs, and which options represent valid ways to fix the intent of changing the host? (Select all that apply)

- [ ] **A.** It raises `TypeError: 'tuple' object does not support item assignment`.
- [ ] **B.** Change `config` to a mutable list `["localhost", 5432, "mydb"]` or a dictionary `{"host": "localhost", "port": 5432, "db": "mydb"}`.
- [ ] **C.** Create a new tuple `config = ("127.0.0.1",) + config[1:]`.
- [ ] **D.** Call `config.insert(0, "127.0.0.1")` directly on the tuple.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Tuples are immutable, so item assignment at index `0` raises a `TypeError`.
- **Option B (Correct):** Using a mutable `list` or `dict` allows in-place host updates.
- **Option C (Correct):** Constructing a new tuple via slicing and concatenation replaces `config` cleanly while keeping it immutable.
- **Option D (Incorrect):** Tuples have no `.insert()` method (`AttributeError`).

</details>

---

### 38. Question

An API returns a list of product dictionaries where some products are missing the `"discount"` key. What is the safest way to read the discount without crashing?

- [ ] **A.** `product["discount"]`
- [ ] **B.** `product.get("discount", 0)`
- [ ] **C.** `product.pop("discount")`
- [ ] **D.** `product[0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `product["discount"]` raises `KeyError: 'discount'` if the key is absent.
- **Option B (Correct):** `.get("discount", 0)` safely returns `0` when `"discount"` is missing instead of crashing.
- **Option C (Incorrect):** `.pop("discount")` without a default also raises `KeyError` when missing, and mutates the dictionary when present.
- **Option D (Incorrect):** `product[0]` looks up integer key `0`, not `"discount"`, raising `KeyError: 0`.

</details>

---

### 39. Question

```python
def add_score(scores):
    scores.append(100)

my_scores = [80, 90]
add_score(my_scores)
```

Why does `my_scores` become `[80, 90, 100]` after calling `add_score(my_scores)`?

- [ ] **A.** Because `scores` inside the function references the same mutable list object passed in by the caller.
- [ ] **B.** Because Python automatically declares all list parameters as `return` values.
- [ ] **C.** Because `.append()` mutates every list in the entire program with the same elements.
- [ ] **D.** Because lists are immutable and Python auto-rebinds `my_scores`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing a mutable list passes a reference to the original list object; mutating `scores` in place inside the function is visible in `my_scores` outside the function.
- **Option B (Incorrect):** `add_score` returns `None`, not `scores`.
- **Option C (Incorrect):** `.append()` only mutates the specific list object it is called on.
- **Option D (Incorrect):** Lists are mutable, not immutable.

</details>

---

### 40. Question

You receive a list of 500 blog tags with many repeats (`["ml", "ai", "ml", "data", ...]`) and want to know how many distinct tags exist without caring about their order. Which expression solves this in one step?

- [ ] **A.** `len(tuple(tags))`
- [ ] **B.** `len(set(tags))`
- [ ] **C.** `tags.count()`
- [ ] **D.** `len(tags[:])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `tuple(tags)` keeps all duplicates, so its length remains 500.
- **Option B (Correct):** `set(tags)` deduplicates the tags, and `len(...)` counts the unique items.
- **Option C (Incorrect):** `list.count(x)` requires an argument and counts occurrences of one specific value `x`.
- **Option D (Incorrect):** `tags[:]` makes a shallow copy preserving all duplicates.

</details>

---

### 41. Question

```python
products = [
    {"id": 1, "name": "Laptop", "price": 65000, "tags": ["tech", "sale"]},
    {"id": 2, "name": "Mouse",  "price": 899,   "tags": ["tech"]},
    {"id": 3, "name": "Desk",   "price": 12000, "tags": ["furniture"]},
]
```

Which expression correctly accesses the `"tech"` tag of the Mouse record?

- [ ] **A.** `products[2]["tags"][0]`
- [ ] **B.** `products["Mouse"]["tags"][0]`
- [ ] **C.** `products[1]["tags"][0]`
- [ ] **D.** `products[1][0]["tags"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `products[2]` is the third record (`Desk`), whose tag is `"furniture"`.
- **Option B (Incorrect):** `products` is a list, so indexing by string `"Mouse"` raises `TypeError: list indices must be integers or slices, not str`.
- **Option C (Correct):** `products[1]` selects the second dict (`Mouse`), `["tags"]` gets `["tech"]`, and `[0]` retrieves `"tech"`.
- **Option D (Incorrect):** `products[1]` is a dict with no key `0`.

</details>

---

### 42. Question

A data pipeline copies a nested configuration `cfg = {"db": ["host1"]}` using `cfg_copy = cfg.copy()`, then runs `cfg_copy["db"].append("host2")`. What is the state of `cfg["db"]` afterward?

- [ ] **A.** `["host1"]` because `.copy()` isolates all nested lists.
- [ ] **B.** `["host1", "host2"]` because `.copy()` creates a shallow copy that shares the inner list.
- [ ] **C.** `KeyError` because `.copy()` removes nested list keys.
- [ ] **D.** `["host2"]` because `"host1"` is overwritten.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Only `copy.deepcopy()` isolates nested mutable objects; `.copy()` is shallow.
- **Option B (Correct):** `.copy()` duplicates the outer dictionary, but both `cfg["db"]` and `cfg_copy["db"]` still point to the same inner list object, so appending `"host2"` mutates both views.
- **Option C (Incorrect):** `.copy()` preserves all keys and values.
- **Option D (Incorrect):** `.append()` adds `"host2"` to the end without deleting `"host1"`.

</details>

---

### 43. Question

```python
a = [10, 20, 30]
b = [20, 30, 40]
```

Which scenarios describe valid applications of set operations on `set(a)` and `set(b)`? (Select all that apply)

- [ ] **A.** Finding items present in both `a` and `b` using `set(a) & set(b)`
- [ ] **B.** Finding items in `a` that are missing from `b` using `set(a) - set(b)`
- [ ] **C.** Finding all distinct items across either `a` or `b` using `set(a) | set(b)`
- [ ] **D.** Preserving the exact original ordering and duplicates of `a` and `b` using `set(a) | set(b)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Set intersection `&` yields common elements `{20, 30}`.
- **Option B (Correct):** Set difference `-` yields elements in `a` not in `b` `{10}`.
- **Option C (Correct):** Set union `|` yields all unique elements `{10, 20, 30, 40}`.
- **Option D (Incorrect):** Sets neither preserve duplicates nor guarantee insertion order.

</details>

---

### 44. Question

You need to store daily hourly temperature readings in exact chronological order and append a new reading every hour. Which container should you pick?

- [ ] **A.** `set`
- [ ] **B.** `tuple`
- [ ] **C.** `list`
- [ ] **D.** `str`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Sets are unordered and discard repeated temperature readings.
- **Option B (Incorrect):** Tuples are immutable and cannot append new hourly readings in place.
- **Option C (Correct):** Lists preserve chronological insertion order, allow duplicate measurements, and support `.append()` for new readings.
- **Option D (Incorrect):** Strings store text characters, not numeric time-series measurements.

</details>

---

### 45. Question

In Python, why does `student = {"name": "Riya"}; x = student.get("score")` followed by `x + 10` fail?

- [ ] **A.** Because `.get("score")` returns `None` when `"score"` is missing, and `None + 10` raises a `TypeError`.
- [ ] **B.** Because `.get("score")` raises a `KeyError` before `x` is assigned.
- [ ] **C.** Because `.get("score")` returns `"N/A"` by default, causing string concatenation failure.
- [ ] **D.** Because dictionary values cannot be integers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `.get("score")` without a second argument defaults to returning `None`; attempting `None + 10` raises `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`.
- **Option B (Incorrect):** `.get()` never raises `KeyError` for a missing key.
- **Option C (Incorrect):** `.get()` returns `None` (not `"N/A"`) unless a default second argument is explicitly provided.
- **Option D (Incorrect):** Dictionary values can freely be integers.

</details>

---

### 46. Question

```python
items = ["a", "b", "c", "b"]
items.remove("b")
```

What happens when `items.remove("b")` executes, and what if `items.remove("z")` is called next?

- [ ] **A.** Both `"b"` entries are removed, and `"z"` is ignored silently.
- [ ] **B.** Only the first `"b"` (index 1) is removed leaving `["a", "c", "b"]`, and calling `items.remove("z")` raises `ValueError`.
- [ ] **C.** Only the last `"b"` (index 3) is removed, and calling `items.remove("z")` returns `None`.
- [ ] **D.** `items.remove("b")` returns `"b"`, and `items.remove("z")` returns `False`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.remove()` deletes only the first matching occurrence and raises an error when the value is absent.
- **Option B (Correct):** `.remove("b")` removes the first `"b"` at index `1` (leaving index `3`'s `"b"` untouched), and attempting to remove a nonexistent `"z"` raises `ValueError: list.remove(x): x not in list`.
- **Option C (Incorrect):** It removes the first match from the left, not the last, and fails on missing values.
- **Option D (Incorrect):** `.remove()` always returns `None` on success and raises `ValueError` on failure.

</details>

---

### 47. Question

```python
def calculate_total(a, b):
    print(a + b)

result = calculate_total(10, 20)
```

After this code runs, what is the value of `result` and why?

- [ ] **A.** `30`, because `print()` automatically returns its argument.
- [ ] **B.** `None`, because `calculate_total` only prints `a + b` and lacks a `return` statement.
- [ ] **C.** `(10, 20)`, because Python packs function arguments into a tuple on exit.
- [ ] **D.** `NameError`, because `result` cannot capture a `print()` function.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `print()` displays output to stdout and returns `None`.
- **Option B (Correct):** Without an explicit `return` statement, a Python function returns `None`, so `result` holds `None` even though `30` was printed.
- **Option C (Incorrect):** Arguments are not automatically returned as a tuple.
- **Option D (Incorrect):** Assigning a function call without `return` is valid Python and assigns `None`.

</details>

---

### 48. Question

A learner writes `single = ("admin")` expecting a 1-element tuple of user roles, then tries `len(single)`. What unexpected value does `len(single)` return?

- [ ] **A.** `1`, because `("admin")` is a 1-element tuple.
- [ ] **B.** `5`, because `("admin")` evaluates to the string `"admin"` of 5 characters.
- [ ] **C.** `TypeError`, because strings have no `len()`.
- [ ] **D.** `0`, because parentheses without a comma evaluate to empty.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Missing the trailing comma means Python treats `("admin")` as a plain `str`, not a `tuple`.
- **Option B (Correct):** Without a trailing comma (`("admin",)`), `single` is just the string `"admin"`, whose length is `5` characters.
- **Option C (Incorrect):** Strings support `len()`, returning their character count.
- **Option D (Incorrect):** Grouping parentheses preserve the inner value `"admin"`.

</details>

---

### 49. Question

```python
records = [
    {"user": "Asha", "roles": ["viewer", "editor"]},
    {"user": "Vikram", "roles": ["admin"]},
]
```

How many total role strings exist across all users in `records`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
Step-by-step derivation:
1. User `"Asha"` has `roles = ["viewer", "editor"]` → `2` role strings.
2. User `"Vikram"` has `roles = ["admin"]` → `1` role string.
3. Total role strings across all records: `2 + 1 = 3`.

</details>

---

### 50. Question

```python
nums = [1, 2, 3, 4, 5, 6]
evens_squared = [n * n for n in nums if n % 2 == 0]
```

What is the sum of all elements in `evens_squared`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `56`

#### Explanations:
Step-by-step derivation:
1. The filter `n % 2 == 0` selects even numbers from `nums`: `[2, 4, 6]`.
2. Squaring each gives `evens_squared = [4, 16, 36]`.
3. Sum: `4 + 16 + 36 = 56`.

</details>

---
### 51. Question

You want to use a GPS coordinate pair as a key in a Python dictionary mapping locations to city names. Which representation works without raising a `TypeError`?

- [ ] **A.** `{[19.076, 72.877]: "Mumbai"}`
- [ ] **B.** `{(19.076, 72.877): "Mumbai"}`
- [ ] **C.** `{{19.076, 72.877}: "Mumbai"}`
- [ ] **D.** `{{"lat": 19.076, "lon": 72.877}: "Mumbai"}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Lists are mutable and unhashable, so using a list as a dict key raises `TypeError: unhashable type: 'list'`.
- **Option B (Correct):** Tuples whose elements are all hashable (such as floats) are immutable and valid dictionary keys.
- **Option C (Incorrect):** Sets are mutable and unhashable (`TypeError: unhashable type: 'set'`).
- **Option D (Incorrect):** Dictionaries are mutable and unhashable (`TypeError: unhashable type: 'dict'`).

</details>

---

### 52. Question

```python
stock = {"apple": 12, "banana": 5}
stock["banana"] = 8
stock["mango"] = 15
```

Which statements accurately describe `stock` after running all three lines? (Select all that apply)

- [ ] **A.** `"banana"` is updated in place to `8` without creating a duplicate `"banana"` key.
- [ ] **B.** `"mango": 15` is added as a new key-value pair.
- [ ] **C.** `len(stock)` becomes `3`.
- [ ] **D.** Calling `stock["orange"]` returns `0` automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Assigning to an existing key updates its value in place because keys are unique.
- **Option B (Correct):** Assigning to a new key `"mango"` inserts the new pair into the dictionary.
- **Option C (Correct):** The dictionary now holds three keys (`"apple"`, `"banana"`, `"mango"`), so `len(stock) == 3`.
- **Option D (Incorrect):** Bracket access on a missing key raises `KeyError: 'orange'`.

</details>

---

### 53. Question

A learner writes `scores = [85, 92, 78]; new_scores = scores.sort()` and is surprised when `print(new_scores)` outputs `None`. Why did this happen?

- [ ] **A.** Because `.sort()` only works on strings, not integers.
- [ ] **B.** Because `.sort()` modifies `scores` in place and returns `None`.
- [ ] **C.** Because `.sort()` empties the original list and returns `None` on success.
- [ ] **D.** Because Python prohibits assigning list method results to variables.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.sort()` works directly on numeric lists.
- **Option B (Correct):** Just like `.append()`, `.insert()`, and `.remove()`, `.sort()` mutates the list in place and returns `None` so callers know it mutated rather than created a new list.
- **Option C (Incorrect):** `scores` is sorted to `[78, 85, 92]`, not emptied.
- **Option D (Incorrect):** You can assign any method's return value (`pop()` returns the popped value, for instance), and here that return value happens to be `None`.

</details>

---

### 54. Question

```python
word = "Python"
```

Which operations succeed on `word`, and which fail? (Select all that apply)

- [ ] **A.** `word[0]` evaluates to `"P"`.
- [ ] **B.** `word[1:4]` evaluates to `"yth"`.
- [ ] **C.** `word[0] = "J"` raises `TypeError: 'str' object does not support item assignment`.
- [ ] **D.** `word.append("!")` appends `"!"` to `"Python"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Strings support zero-based indexing for reading characters.
- **Option B (Correct):** Strings support `[start:stop]` slicing, returning `"yth"` (indices 1, 2, 3).
- **Option C (Correct):** Strings are immutable, so item assignment raises `TypeError`.
- **Option D (Incorrect):** Strings have no `.append()` method (`AttributeError: 'str' object has no attribute 'append'`).

</details>

---

### 55. Question

In a team project, you want to clone a nested list of lists `matrix = [[1, 2], [3, 4]]` so that mutating `clone[0][0] = 99` leaves `matrix` completely untouched. What should you use?

- [ ] **A.** `clone = matrix`
- [ ] **B.** `clone = matrix.copy()`
- [ ] **C.** `clone = matrix[:]`
- [ ] **D.** `import copy; clone = copy.deepcopy(matrix)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Direct assignment creates an alias to the same outer list.
- **Option B (Incorrect):** `.copy()` makes a shallow copy; the inner sublists `[1, 2]` and `[3, 4]` remain shared between `matrix` and `clone`.
- **Option C (Incorrect):** `matrix[:]` is also a shallow copy and shares inner sublists.
- **Option D (Correct):** `copy.deepcopy(matrix)` recursively duplicates both the outer list and all inner sublists, isolating `matrix` from nested mutations.

</details>

---

### 56. Question

```python
data = (10, 20, [30, 40])
```

What happens if you execute `data[2].append(50)` versus `data[0] = 99`?

- [ ] **A.** Both raise `TypeError` because `data` is an immutable tuple.
- [ ] **B.** `data[2].append(50)` mutates the inner list to `[30, 40, 50]` without error, while `data[0] = 99` raises `TypeError`.
- [ ] **C.** `data[0] = 99` succeeds, while `data[2].append(50)` raises `AttributeError`.
- [ ] **D.** Creating `data` itself raises `SyntaxError` because tuples cannot contain lists.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** While the tuple's references cannot be reassigned, a mutable list stored inside a tuple can still be mutated in place via its own methods.
- **Option B (Correct):** The tuple keeps pointing to the same list object at index `2` (so `.append(50)` mutates that list in place), whereas reassigning slot `0` (`data[0] = 99`) violates tuple immutability and raises `TypeError`.
- **Option C (Incorrect):** Tuple item assignment fails with `TypeError`, and lists always support `.append()`.
- **Option D (Incorrect):** Tuples can hold any object type, including mutable lists.

</details>

---

### 57. Question

You have an empty variable `visited = {}` and call `visited.add("user_1")` expecting to track unique visitors. What error occurs and why?

- [ ] **A.** `KeyError`, because `"user_1"` is not in `visited`.
- [ ] **B.** `AttributeError: 'dict' object has no attribute 'add'`, because `{}` creates a dictionary rather than a set.
- [ ] **C.** `TypeError`, because sets only accept integers.
- [ ] **D.** No error; `visited` automatically converts from a dict to a set on `.add()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `KeyError` occurs on missing dictionary key lookups/pops, not `.add()`.
- **Option B (Correct):** `{}` creates an empty `dict`, which has no `.add()` method; an empty set must be initialized with `visited = set()`.
- **Option C (Incorrect):** Sets accept strings and any other hashable values.
- **Option D (Incorrect):** Python never silently converts a `dict` into a `set`.

</details>

---

### 58. Question

Which real-world scenarios match the best Python data structure choice? (Select all that apply)

- [ ] **A.** Counting how many times each product name was sold → `dict` (product name → count)
- [ ] **B.** Collecting unique IP addresses from server logs → `set`
- [ ] **C.** Storing a user's fixed `(latitude, longitude)` home pin → `tuple`
- [ ] **D.** Storing a single user's profile with named attributes (`name`, `age`, `email`) → `set`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A `dict` maps product names (keys) to integer counts (values).
- **Option B (Correct):** A `set` automatically deduplicates repeated IP addresses and allows fast membership tests.
- **Option C (Correct):** A `tuple` models fixed-shape coordinate pairs cleanly.
- **Option D (Incorrect):** A single record with named fields belongs in a `dict`, not an unordered `set`.

</details>

---

### 59. Question

```python
a = [10, 20, 30, 40, 50]
```

Which slicing expressions produce `[10, 30, 50]` or `[20, 30, 40]`? (Select all that apply)

- [ ] **A.** `a[::2]` produces `[10, 30, 50]`.
- [ ] **B.** `a[1:4]` produces `[20, 30, 40]`.
- [ ] **C.** `a[1:3]` produces `[20, 30, 40]`.
- [ ] **D.** `a[:3]` produces `[20, 30, 40]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `a[::2]` steps by `2` from index `0` to the end, picking indices `0, 2, 4` → `[10, 30, 50]`.
- **Option B (Correct):** `a[1:4]` starts at index `1` (`20`) and stops before index `4` (`50`), giving `[20, 30, 40]`.
- **Option C (Incorrect):** `a[1:3]` stops before index `3`, giving only `[20, 30]`.
- **Option D (Incorrect):** `a[:3]` starts at index `0` and gives `[10, 20, 30]`.

</details>

---

### 60. Question

A function `def min_max(nums): return min(nums), max(nums)` is called as `low, high = min_max([3, 9, 1, 7])`. What happens if someone writes `result = min_max([3, 9, 1, 7])` instead?

- [ ] **A.** `result` receives `(1, 9)` as a `tuple`.
- [ ] **B.** `result` receives only `1` and discards `9`.
- [ ] **C.** Python raises `ValueError: too many values to unpack`.
- [ ] **D.** `result` receives `[1, 9]` as a `list`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Comma-separated values in a `return` statement form a tuple `(1, 9)`; assigning to a single variable binds `result` to that tuple directly.
- **Option B (Incorrect):** Python never silently drops returned tuple elements.
- **Option C (Incorrect):** `ValueError` only occurs when attempting to unpack into the wrong number of variables (e.g., `a, b, c = min_max(...)`), not when assigning to a single variable.
- **Option D (Incorrect):** Comma-separated return expressions create a `tuple`, not a `list`.

</details>

---

### 61. Question

What happens when you try to unpack a list into variables using `lat2, lon2 = [19.076, 72.877]`?

- [ ] **A.** `SyntaxError`, because unpacking only works on tuples, never lists.
- [ ] **B.** `lat2` becomes `19.076` and `lon2` becomes `72.877` because sequence unpacking works on lists too.
- [ ] **C.** `lat2` becomes `[19.076, 72.877]` and `lon2` becomes `None`.
- [ ] **D.** `TypeError: cannot unpack list object`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As shown in the lecture notebook (`lat2, lon2 = [19.076, 72.877]`), Python supports unpacking any iterable/sequence with matching length.
- **Option B (Correct):** `lat2` is assigned `19.076` and `lon2` is assigned `72.877`.
- **Option C (Incorrect):** Positional unpacking assigns one element per target variable.
- **Option D (Incorrect):** Lists are iterable and unpack cleanly when the count matches.

</details>

---

### 62. Question

```python
student = {"name": "Riya", "age": 21, "courses": ["Python", "SQL"]}
```

How do you add `"ML"` to Riya's `courses` list inside the dictionary in place?

- [ ] **A.** `student["courses"] = "ML"`
- [ ] **B.** `student["courses"].append("ML")`
- [ ] **C.** `student.append("ML")`
- [ ] **D.** `student["courses"] + "ML"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This overwrites the entire `["Python", "SQL"]` list with the single string `"ML"`.
- **Option B (Correct):** `student["courses"]` retrieves the inner list, and `.append("ML")` appends `"ML"` to it in place.
- **Option C (Incorrect):** Dictionaries do not have an `.append()` method (`AttributeError`).
- **Option D (Incorrect):** You cannot concatenate a `list` and a `str` with `+` (`TypeError`).

</details>

---

### 63. Question

Which statements explain why choosing a `set` over a `list` matters in real-time JSON / API deduplication pipelines? (Select all that apply)

- [ ] **A.** Sets eliminate duplicate IDs automatically upon construction or `.add()`.
- [ ] **B.** Membership checks (`id in seen`) stay close to constant time `O(1)` even as `seen` grows to millions of records.
- [ ] **C.** A list's worst-case membership check scales linearly (`O(n)`) with list length.
- [ ] **D.** Sets preserve the exact arrival timestamps of duplicate entries.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sets enforce uniqueness automatically.
- **Option B (Correct):** Hash-based lookup keeps average membership time independent of collection size.
- **Option C (Correct):** Lists must scan element-by-element in the worst case (`O(n)`).
- **Option D (Incorrect):** Sets discard duplicates and do not store timestamps or insertion order.

</details>

---

### 64. Question

```python
x = 10
y = x
y = 20
```

Why does `x` stay `10` here, unlike `a = [1, 2, 3]; b = a; b.append(4)` where `a` changes?

- [ ] **A.** Because `y = 20` rebinds the variable name `y` to a new immutable integer object `20`, leaving `x` bound to `10`.
- [ ] **B.** Because integers are stored on disk while lists are stored in RAM.
- [ ] **C.** Because Python automatically deep-copies integers on every assignment.
- [ ] **D.** Because `y = x` is invalid for integers and creates `0` by default.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Integers are immutable and `y = 20` is variable rebinding (not an in-place mutation like `b.append(4)`), so `x` continues referencing `10`.
- **Option B (Incorrect):** Both integers and lists live in memory.
- **Option C (Incorrect):** Assignment binds references for both ints and lists; the difference is in-place mutation vs rebinding.
- **Option D (Incorrect):** `y = x` binds `y` to `10` validly.

</details>

---

### 65. Question

When building a list from a loop, when should you prefer a regular `for` loop over a list comprehension?

- [ ] **A.** Whenever the transform is a short one-liner like `[n * n for n in nums]`.
- [ ] **B.** When the logic inside the loop becomes long, multi-step, or hard to read as a single expression.
- [ ] **C.** Whenever you need to filter elements using a simple `if` condition.
- [ ] **D.** Never; list comprehensions must always replace every `for` loop in Python.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Short transforms like squaring numbers are ideal for list comprehensions.
- **Option B (Correct):** As stated in Pre-Notes, list comprehensions excel at short, readable transforms; when logic gets long or complex, a standard `for` loop is clearer and more maintainable.
- **Option C (Incorrect):** Simple filtering (`[n for n in nums if n % 2 == 0]`) is concise and idiomatic in a comprehension.
- **Option D (Incorrect):** Clarity is preferred over cleverness.

</details>

---

### 66. Question

```python
team_scores = {
    "alpha": [88, 92, 79],
    "beta":  [75, 80, 82],
}
```

What happens when you evaluate `team_scores["alpha"][-1]` versus `team_scores[0]`?

- [ ] **A.** `team_scores["alpha"][-1]` returns `79`, and `team_scores[0]` raises `KeyError: 0`.
- [ ] **B.** `team_scores["alpha"][-1]` raises `IndexError`, and `team_scores[0]` returns `[88, 92, 79]`.
- [ ] **C.** Both return `88`.
- [ ] **D.** `team_scores["alpha"][-1]` returns `92`, and `team_scores[0]` returns `"alpha"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `team_scores["alpha"]` is `[88, 92, 79]` and index `-1` selects the last element `79`. Meanwhile, `team_scores` is a `dict` whose keys are `"alpha"` and `"beta"`, so `team_scores[0]` looks up key `0` and raises `KeyError: 0`.
- **Option B (Incorrect):** Negative indexing `-1` is valid on lists, and dicts cannot be positionally indexed by `0`.
- **Option C (Incorrect):** Neither expression returns `88` (`team_scores["alpha"][0]` would be `88`).
- **Option D (Incorrect):** `-1` is the last element (`79`), not `92`.

</details>

---

### 67. Question

```python
d = {"x": 10, "y": 20, "z": 30}
removed = d.pop("y")
```

What are the values of `removed` and `len(d)` after executing this code?

- [ ] **A.** `removed == "y"` and `len(d) == 3`
- [ ] **B.** `removed == 20` and `len(d) == 2`
- [ ] **C.** `removed == ("y", 20)` and `len(d) == 2`
- [ ] **D.** `removed == None` and `len(d) == 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `dict.pop(key)` removes the entry and returns its value, not the key, and reduces the length by 1.
- **Option B (Correct):** `d.pop("y")` removes `"y": 20` from `d` and returns `20`, leaving 2 keys (`"x"` and `"z"`).
- **Option C (Incorrect):** `.popitem()` returns a `(key, value)` tuple; `.pop(key)` returns only the value `20`.
- **Option D (Incorrect):** Unlike list `.append()`, `dict.pop(key)` returns the removed value, not `None`.

</details>

---

### 68. Question

In a dataset cleanup script, you see `cleaned = list(set(raw_emails))`. What potential side effect should the developer be aware of?

- [ ] **A.** All email strings are converted to uppercase.
- [ ] **B.** Duplicates are removed, AND the original ordering of emails may be lost because sets are unordered.
- [ ] **C.** Every email is duplicated twice in the resulting list.
- [ ] **D.** A `TypeError` is always raised when converting a `set` back to a `list`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Converting between `list` and `set` never modifies string casing.
- **Option B (Correct):** Passing `raw_emails` through `set()` removes duplicates cleanly, but because sets do not maintain insertion order, converting back with `list(...)` can scramble the original order.
- **Option C (Incorrect):** Sets collapse duplicates rather than duplicating items.
- **Option D (Incorrect):** `list(some_set)` is completely valid Python.

</details>

---

### 69. Question

```python
a = [10, 20, 30, 40, 50, 60]
b = a[1:5]
c = b[1::2]
```

What is the sum of all elements in `c`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `80`

#### Explanations:
Step-by-step derivation:
1. `b = a[1:5]` takes indices `1, 2, 3, 4` from `a`: `[20, 30, 40, 50]`.
2. `c = b[1::2]` starts at index `1` of `b` (`30`) and steps by `2`: index `1` (`30`) and index `3` (`50`), yielding `[30, 50]`.
3. Sum of `c`: `30 + 50 = 80`.

</details>

---

### 70. Question

```python
logs = ["ERR_404", "OK_200", "ERR_500", "OK_200", "ERR_404", "OK_200"]
```

How many unique log codes exist in `logs`, and what does `logs.count("OK_200")` return? (Enter their product as a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9`

#### Explanations:
Step-by-step derivation:
1. Unique log codes in `logs`: `{"ERR_404", "OK_200", "ERR_500"}` → `3` unique codes.
2. `logs.count("OK_200")` counts occurrences of `"OK_200"` in `logs` → `3`.
3. Product: `3 × 3 = 9`.

</details>

---

### 71. Question

```python
a = [
    {'id': 1, "name": "Laptop", "price": 65000, "tags": ["tech", "sale"]},
    {'id': 2, "name": "Mouse", "price": 9000, "tags": ["tech"]}
]
print(a[0]['tags'][0][0])
print(type(a[0]['tags'][0][0]))
```

What exact output does this notebook snippet print?

- [ ] **A.** `tech` followed by `<class 'list'>`
- [ ] **B.** `t` followed by `<class 'str'>`
- [ ] **C.** `sale` followed by `<class 'str'>`
- [ ] **D.** `IndexError` because strings cannot be indexed after lists

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `a[0]['tags'][0]` is `'tech'`, and adding `[0]` indexes the first character `'t'`.
- **Option B (Correct):** Tracing layer by layer as shown in cells 1–11 of the notebook: `a[0]` is the Laptop `dict`, `['tags']` is `['tech', 'sale']`, `[0]` is `'tech'`, and `[0]` is `'t'`, whose type is `<class 'str'>`.
- **Option C (Incorrect):** `'sale'` is at `a[0]['tags'][1]`.
- **Option D (Incorrect):** Strings are sequences and support character indexing `[0]`.

</details>

---

### 72. Question

```python
fruits = ["apple", "banana", "mango", "cherry"]
fruits.append("date")
fruits.insert(1, "apricot")
b = fruits.append("date")
c = fruits.insert(1, "apricot")
```

Following cells 14–24 of the lecture notebook, what are the values of `b`, `c`, and `len(fruits)` after all five lines run?

- [ ] **A.** `b = "date"`, `c = "apricot"`, `len(fruits) = 6`
- [ ] **B.** `b = None`, `c = None`, `len(fruits) = 8`
- [ ] **C.** `b = None`, `c = None`, `len(fruits) = 6`
- [ ] **D.** `b = ["date"]`, `c = ["apricot"]`, `len(fruits) = 8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither `.append()` nor `.insert()` returns the inserted value; both return `None`.
- **Option B (Correct):** Starting with 4 items, two `.append("date")` calls and two `.insert(1, "apricot")` calls add 4 items in place (yielding `['apple', 'apricot', 'apricot', 'banana', 'mango', 'cherry', 'date', 'date']`, length `8`), while `b` and `c` both capture `None`.
- **Option C (Incorrect):** Even though `b` and `c` are `None`, the methods still mutated `fruits`, increasing its length to `8`.
- **Option D (Incorrect):** Both methods return `None`, not single-element lists.

</details>

---

### 73. Question

```python
fruits = ['apple', 'apricot', 'apricot', 'banana', 'mango', 'cherry', 'date', 'date']
x = fruits.pop()
y = fruits.pop()
fruits.remove("banana")
fruits.remove("apricot")
z = fruits.pop(1)
```

Following cells 25–35 of the notebook, what is the final state of `fruits` and the values of `x`, `y`, `z`? (Select all that apply)

- [ ] **A.** `x == 'date'` and `y == 'date'`
- [ ] **B.** `z == 'apricot'`
- [ ] **C.** Final `fruits == ['apple', 'mango', 'cherry']`
- [ ] **D.** Final `fruits == ['apple', 'apricot', 'mango', 'cherry']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The first `pop()` removes and returns the last `'date'`, and the second `pop()` removes and returns the remaining `'date'`.
- **Option B (Correct):** After `remove("banana")` and `remove("apricot")` (which deletes the first `'apricot'`), `fruits` is `['apple', 'apricot', 'mango', 'cherry']`; `pop(1)` removes and returns index `1` (`'apricot'`).
- **Option C (Correct):** Removing index `1` leaves `['apple', 'mango', 'cherry']`.
- **Option D (Incorrect):** `'apricot'` was popped at index `1` in the final step.

</details>

---

### 74. Question

```python
a, b = (1, 2, 3)
```

In cell 46 of the notebook, what exact exception is raised by this line?

- [ ] **A.** `TypeError: 'tuple' object does not support item assignment`
- [ ] **B.** `ValueError: too many values to unpack (expected 2)`
- [ ] **C.** `IndexError: tuple index out of range`
- [ ] **D.** `KeyError: 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Item assignment `TypeError` happens on `t[0] = ...`, not unpacking.
- **Option B (Correct):** Trying to unpack a 3-element tuple into 2 variables raises `ValueError: too many values to unpack (expected 2)`.
- **Option C (Incorrect):** No integer index access is being performed.
- **Option D (Incorrect):** `KeyError` applies to dictionary lookups, not tuple unpacking.

</details>

---

### 75. Question

```python
student = {"name": "Riya", "age": 21}
print(student.get("phone", "Sainath"))
print(student.get("name", "Sainath"))
```

In cell 74 of the notebook, what exact two lines are printed?

- [ ] **A.** `None` then `Riya`
- [ ] **B.** `Sainath` then `Riya`
- [ ] **C.** `Sainath` then `Sainath`
- [ ] **D.** `KeyError` on the first line

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A fallback `"Sainath"` was provided, so `None` is not returned.
- **Option B (Correct):** `"phone"` is missing from `student`, so `.get("phone", "Sainath")` returns `"Sainath"`; `"name"` exists in `student`, so `.get("name", "Sainath")` ignores the default and returns `"Riya"`.
- **Option C (Incorrect):** The default is only returned when the key is absent.
- **Option D (Incorrect):** `.get()` never raises `KeyError`.

</details>

---
### 76. Question

```python
student = {"name": "Riya", "age": 21}
print(type(student.items()))
print(student.items())
```

Based on cells 70–71 of the notebook, what does `student.items()` return and what is its type?

- [ ] **A.** `<class 'list'>` containing `['name', 'age']`
- [ ] **B.** `<class 'dict_items'>` representing `dict_items([('name', 'Riya'), ('age', 21)])`
- [ ] **C.** `<class 'tuple'>` representing `(('name', 'Riya'), ('age', 21))`
- [ ] **D.** `<class 'dict'>` containing a copy of `student`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.items()` returns a view object, not a `list`, and includes both keys and values.
- **Option B (Correct):** As observed in cells 70–71, `type(student.items())` is `dict_items`, which displays `dict_items([('name', 'Riya'), ('age', 21)])`.
- **Option C (Incorrect):** Each pair inside `dict_items` is a tuple, but the outer object is `dict_items`, not `tuple`.
- **Option D (Incorrect):** `.items()` does not return a `dict`.

</details>

---

### 77. Question

```python
a = []
for i in range(1000000):
    a.append(i)
b = set(a)
```

In cells 82–86 of the notebook, the lookup `999997 in a` took `0.012016` seconds while `999997 in b` took `0.001855` seconds. Which statements accurately explain why? (Select all that apply)

- [ ] **A.** Checking `999997 in a` has to scan linearly through almost the entire 1,000,000-element list.
- [ ] **B.** Checking `999997 in b` hashes `999997` for near-constant `O(1)` lookup without scanning earlier items.
- [ ] **C.** Both `999997 in a` and `999997 in b` evaluate to `True`.
- [ ] **D.** Converting `a` to `b = set(a)` drops half the integers because sets remove odd numbers.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Since `999997` is at index `999997` near the end of `a`, linear search inspects 999,998 items before finding it.
- **Option B (Correct):** Sets use hash-table lookup, keeping access close to constant time regardless of element position.
- **Option C (Correct):** Both `999997 in a` and `999997 in b` print `True`.
- **Option D (Incorrect):** Sets only remove duplicates, and all `1,000,000` integers from `range(1000000)` are already unique.

</details>

---

### 78. Question

```python
word = 'python'
print(word[0])
word[0] = 'L'
```

Following cells 90–92 of the notebook, what output and error occur?

- [ ] **A.** Prints `'p'`, then modifies `word` to `'Lython'`.
- [ ] **B.** Prints `'p'`, then raises `TypeError: 'str' object does not support item assignment`.
- [ ] **C.** Prints `'y'`, then raises `IndexError`.
- [ ] **D.** Raises `SyntaxError` on `word[0] = 'L'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Strings are immutable, so item assignment cannot alter `word` in place.
- **Option B (Correct):** `word[0]` reads `'p'` cleanly, and `word[0] = 'L'` raises `TypeError: 'str' object does not support item assignment`.
- **Option C (Incorrect):** Zero-based indexing puts `'p'` at index `0`, and index `0` is in bounds.
- **Option D (Incorrect):** The syntax is parsed validly; the failure is a runtime `TypeError`.

</details>

---

### 79. Question

```python
print(type((42)))
print(type((42, 36)))
print(type((42,)))
```

Based on cells 47–50 of the notebook, which types are printed in exact order?

- [ ] **A.** `tuple`, `tuple`, `tuple`
- [ ] **B.** `int`, `tuple`, `tuple`
- [ ] **C.** `int`, `tuple`, `SyntaxError`
- [ ] **D.** `int`, `list`, `tuple`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(42)` lacks a trailing comma, so Python evaluates it as `42` (`int`).
- **Option B (Correct):** `(42)` is `int`, `(42, 36)` is `tuple`, and `(42,)` is a single-element `tuple`.
- **Option C (Incorrect):** Trailing commas inside tuples are valid Python syntax, required for 1-element tuples.
- **Option D (Incorrect):** `(42, 36)` uses parentheses, so it is a `tuple`, not a `list`.

</details>

---

### 80. Question

```python
original = [1, 2, 3]
copy_list = original.copy()
copy_list.append(99)
print(original)
print(copy_list)
```

Based on cell 89 of the notebook, what are the two printed lists?

- [ ] **A.** `[1, 2, 3, 99]` and `[1, 2, 3, 99]`
- [ ] **B.** `[1, 2, 3]` and `[1, 2, 3, 99]`
- [ ] **C.** `[1, 2, 3, 99]` and `[1, 2, 3]`
- [ ] **D.** `[99]` and `[1, 2, 3]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That happens only with aliasing (`copy_list = original`), not `.copy()`.
- **Option B (Correct):** `.copy()` creates a separate list object, so appending `99` to `copy_list` leaves `original` at `[1, 2, 3]` while `copy_list` becomes `[1, 2, 3, 99]`.
- **Option C (Incorrect):** `99` was appended to `copy_list`, not `original`.
- **Option D (Incorrect):** `.append(99)` keeps existing elements `[1, 2, 3]` before `99`.

</details>

---

### 81. Question

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)
print(b)
```

What does cell 88 of the notebook print?

- [ ] **A.** `[1, 2, 3]` then `[1, 2, 3, 4]`
- [ ] **B.** `[1, 2, 3, 4]` then `[1, 2, 3, 4]`
- [ ] **C.** `[1, 2, 3, 4]` then `[4]`
- [ ] **D.** `None` then `[1, 2, 3, 4]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `b = a` did not copy the list, `a` also reflects `.append(4)`.
- **Option B (Correct):** Both `a` and `b` point to the exact same list object in memory, so both print `[1, 2, 3, 4]`.
- **Option C (Incorrect):** `b` contains all elements of the shared list, not only `4`.
- **Option D (Incorrect):** `b.append(4)` returns `None`, but `print(a)` prints the list `a` itself.

</details>

---

### 82. Question

```python
words = ["data", "ml", "data", "ai", "ml", "ai"]
unique = set(words)
print(len(unique))
```

Which statements about `unique` and its output are true? (Select all that apply)

- [ ] **A.** `len(unique)` prints `3`.
- [ ] **B.** `unique` contains `"data"`, `"ml"`, and `"ai"`.
- [ ] **C.** `unique[0]` returns `"data"`.
- [ ] **D.** `type(unique)` is `<class 'set'>`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** There are 3 distinct strings in `words`, so `len(unique) == 3`.
- **Option B (Correct):** All three distinct words are retained once each in the set.
- **Option C (Incorrect):** Sets are unordered and cannot be indexed with `[0]` (`TypeError: 'set' object is not subscriptable`).
- **Option D (Correct):** `set(words)` returns a `<class 'set'>` object.

</details>

---

### 83. Question

```python
student = {"name": "Riya", "age": 21, "courses": ["Python", "SQL"]}
student["age"] = 22
student["city"] = "Pune"
```

What is the value of `len(student)` after all three lines execute?

- [ ] **A.** `2`
- [ ] **B.** `3`
- [ ] **C.** `4`
- [ ] **D.** `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `student` starts with 3 keys and gains 1 more.
- **Option B (Incorrect):** Updating `"age"` keeps the count at 3, then adding `"city"` increases it to 4.
- **Option C (Correct):** `student` has keys `"name"`, `"age"`, `"courses"`, and `"city"` → `4` keys (`len(student) == 4`).
- **Option D (Incorrect):** `"Python"` and `"SQL"` are elements inside a list value, not top-level dictionary keys.

</details>

---

### 84. Question

```python
k = (1, 1, 1, 1)
total = 0
for i in k:
    total += i
```

Following cell 57 of the notebook, what is `total` after the loop finishes, and why?

- [ ] **A.** `1`, because tuples deduplicate `1` like sets do.
- [ ] **B.** `4`, because tuples keep all 4 duplicate `1`s and the loop iterates 4 times.
- [ ] **C.** `TypeError`, because tuples cannot be iterated with a `for` loop.
- [ ] **D.** `0`, because `k` is empty.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Tuples allow duplicate values; only sets deduplicate.
- **Option B (Correct):** `for i in k:` runs 4 iterations, adding `1` each time so `total == 4`.
- **Option C (Incorrect):** Tuples are sequences and fully support `for` loop iteration.
- **Option D (Incorrect):** `k` contains four `1` elements.

</details>

---

### 85. Question

```python
fruits = ["apple", "mango", "cherry"]
fruits[0] = "grapes"
print(fruits)
```

Following cells 41–42 of the notebook, what is printed?

- [ ] **A.** `TypeError: 'list' object does not support item assignment`
- [ ] **B.** `['grapes', 'mango', 'cherry']`
- [ ] **C.** `['grapes', 'apple', 'mango', 'cherry']`
- [ ] **D.** `['apple', 'mango', 'cherry', 'grapes']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Lists are mutable and support direct index assignment (unlike tuples and strings).
- **Option B (Correct):** Replacing index `0` overwrites `'apple'` with `'grapes'`, producing `['grapes', 'mango', 'cherry']`.
- **Option C (Incorrect):** Direct assignment replaces index `0` rather than shifting `'apple'` right like `.insert(0, "grapes")` would.
- **Option D (Incorrect):** Index `0` is the first position, not the end.

</details>

---

### 86. Question

```python
a = [
    {'id': 1, "name": "Laptop", "price": 65000, "tags": ["tech", "sale"]},
    {'id': 2, "name": "Mouse", "price": 9000, "tags": ["tech"]}
]
```

Which expressions evaluate cleanly without raising an exception? (Select all that apply)

- [ ] **A.** `a[1]['price']`
- [ ] **B.** `a[0]['tags'][1]`
- [ ] **C.** `a[1]['tags'][1]`
- [ ] **D.** `a[0]['name'][0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `a[1]['price']` returns `9000`.
- **Option B (Correct):** `a[0]['tags'][1]` returns `'sale'`.
- **Option C (Incorrect):** `a[1]['tags']` is `['tech']` (length 1), so index `1` raises `IndexError: list index out of range`.
- **Option D (Correct):** `a[0]['name']` is `'Laptop'`, so `[0]` returns `'L'`.

</details>

---

### 87. Question

```python
nums = list(range(5))
print(nums[1:4])
print(nums[-2:])
```

What two lists are printed by this snippet?

- [ ] **A.** `[1, 2, 3, 4]` and `[3, 4]`
- [ ] **B.** `[1, 2, 3]` and `[3, 4]`
- [ ] **C.** `[0, 1, 2, 3]` and `[4]`
- [ ] **D.** `[1, 2, 3]` and `[4, 3]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `nums[1:4]` excludes index `4`, so `4` is not included.
- **Option B (Correct):** `list(range(5))` is `[0, 1, 2, 3, 4]`. `nums[1:4]` picks indices `1, 2, 3` (`[1, 2, 3]`), and `nums[-2:]` picks from the second-to-last element to the end (`[3, 4]`).
- **Option C (Incorrect):** `nums[1:4]` starts at index `1` (`1`), not `0`.
- **Option D (Incorrect):** `nums[-2:]` uses default step `+1`, keeping left-to-right order `[3, 4]`.

</details>

---

### 88. Question

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(sorted(a & b))
print(sorted(a - b))
```

What exact output is printed?

- [ ] **A.** `[3, 4]` then `[1, 2]`
- [ ] **B.** `[1, 2, 3, 4, 5, 6]` then `[5, 6]`
- [ ] **C.** `[3, 4]` then `[1, 2, 5, 6]`
- [ ] **D.** `[1, 2]` then `[3, 4]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `a & b` is the intersection `{3, 4}` → `[3, 4]`; `a - b` is elements in `a` not in `b` `{1, 2}` → `[1, 2]`.
- **Option B (Incorrect):** `[1, 2, 3, 4, 5, 6]` is the union `a | b`, and `[5, 6]` is `b - a`.
- **Option C (Incorrect):** `[1, 2, 5, 6]` would be symmetric difference `a ^ b`, not `a - b`.
- **Option D (Incorrect):** The results of intersection and difference are swapped.

</details>

---

### 89. Question

```python
student = {"name": "Riya", "age": 21, "courses": ["Python", "SQL"]}
output = []
for key, value in student.items():
    output.append(key)
print(output)
```

What does `print(output)` display?

- [ ] **A.** `['Riya', 21, ['Python', 'SQL']]`
- [ ] **B.** `['name', 'age', 'courses']`
- [ ] **C.** `[('name', 'Riya'), ('age', 21), ('courses', ['Python', 'SQL'])]`
- [ ] **D.** `TypeError: cannot unpack non-iterable str object`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `value` holds the values, while `output.append(key)` collects `key`.
- **Option B (Correct):** `.items()` yields `(key, value)` pairs in insertion order, and `output.append(key)` appends each key, resulting in `['name', 'age', 'courses']`.
- **Option C (Incorrect):** Only `key` is appended, not the `(key, value)` tuple.
- **Option D (Incorrect):** Unpacking `.items()` yields two-element tuples cleanly without error.

</details>

---

### 90. Question

```python
a = {}
b = set()
c = {1, 2, 3}
d = {"x": 1}
```

Which variables have `type(...) == set`? (Select all that apply)

- [ ] **A.** `a`
- [ ] **B.** `b`
- [ ] **C.** `c`
- [ ] **D.** `d`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C**

#### Explanations:
- **Option A (Incorrect):** Empty `{}` creates a `dict`, not a `set`.
- **Option B (Correct):** `set()` creates an empty `set`.
- **Option C (Correct):** Non-empty `{1, 2, 3}` without colons creates a `set`.
- **Option D (Incorrect):** Key-value syntax `{"x": 1}` creates a `dict`.

</details>

---

### 91. Question

```python
items = [3, 1, 4, 1, 5]
count_ones = items.count(1)
items.reverse()
```

What is the value of `count_ones` and the final value of `items[0]`?

- [ ] **A.** `count_ones == 2`, `items[0] == 5`
- [ ] **B.** `count_ones == 1`, `items[0] == 1`
- [ ] **C.** `count_ones == 2`, `items[0] == 1`
- [ ] **D.** `count_ones == None`, `items[0] == 5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `items.count(1)` counts how many `1`s appear (`2`). Then `items.reverse()` flips `[3, 1, 4, 1, 5]` in place to `[5, 1, 4, 1, 3]`, making `items[0] == 5`.
- **Option B (Incorrect):** There are two `1`s, and `reverse()` moves `5` to index `0` (it reverses order rather than sorting ascending).
- **Option C (Incorrect):** `items[0]` after reversing `[3, 1, 4, 1, 5]` is `5`.
- **Option D (Incorrect):** `.count()` returns an integer count, not `None`.

</details>

---

### 92. Question

```python
nums = [1, 2]
nums.extend([3, 4])
nums.append([5, 6])
```

What is `len(nums)` after these three lines execute? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Step-by-step derivation:
1. `nums` starts as `[1, 2]` (length `2`).
2. `nums.extend([3, 4])` adds `3` and `4` as individual elements → `[1, 2, 3, 4]` (length `4`).
3. `nums.append([5, 6])` adds the entire list `[5, 6]` as a single nested element at the end → `[1, 2, 3, 4, [5, 6]]` (length `5`).

</details>

---

### 93. Question

```python
matrix = [[10, 20], [30, 40]]
shallow = matrix.copy()
shallow[1][0] = 999
shallow.append([50, 60])
```

What are the values of `matrix` and `shallow` after executing all four lines?

- [ ] **A.** `matrix` is `[[10, 20], [30, 40]]` and `shallow` is `[[10, 20], [999, 40], [50, 60]]`.
- [ ] **B.** `matrix` is `[[10, 20], [999, 40]]` and `shallow` is `[[10, 20], [999, 40], [50, 60]]`.
- [ ] **C.** `matrix` is `[[10, 20], [999, 40], [50, 60]]` and `shallow` is `[[10, 20], [999, 40], [50, 60]]`.
- [ ] **D.** `matrix` is `[[10, 20], [30, 40], [50, 60]]` and `shallow` is `[[10, 20], [999, 40]]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `.copy()` is shallow, mutating the inner list `shallow[1][0] = 999` also mutates `matrix[1][0]`.
- **Option B (Correct):** `shallow` is a separate outer list (so `shallow.append([50, 60])` affects only `shallow`), while its inner sublists are shared references with `matrix` (so `shallow[1][0] = 999` changes `matrix[1][0]` to `999` as well).
- **Option C (Incorrect):** Appending to the outer list `shallow` does not append to `matrix`.
- **Option D (Incorrect):** Outer `.append()` stays in `shallow` only, while inner mutation propagates to `matrix`.

</details>

---

### 94. Question

```python
tags = {"python", "ml", "data", "ml"}
tags.add("ai")
tags.remove("data")
```

Which statements accurately describe `tags` after running this code? (Select all that apply)

- [ ] **A.** `len(tags)` is `3`.
- [ ] **B.** `"ml" in tags` evaluates to `True`.
- [ ] **C.** Calling `tags.remove("sql")` afterward would raise `KeyError`.
- [ ] **D.** `"data"` remains in `tags` because sets are immutable.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Initially `{"python", "ml", "data"}` (size 3); adding `"ai"` makes size 4, and removing `"data"` leaves 3 elements (`"python"`, `"ml"`, `"ai"`).
- **Option B (Correct):** `"ml"` was never removed, so `"ml" in tags` is `True`.
- **Option C (Correct):** `set.remove(x)` raises `KeyError` when `x` is not present in the set.
- **Option D (Incorrect):** Sets are mutable, and `tags.remove("data")` removes `"data"`.

</details>

---

### 95. Question

```python
words = ["apple", "bat", "car", "dog", "elephant"]
short_upper = [w.upper() for w in words if len(w) <= 3]
```

What does `short_upper` evaluate to?

- [ ] **A.** `['APPLE', 'ELEPHANT']`
- [ ] **B.** `['BAT', 'CAR', 'DOG']`
- [ ] **C.** `['bat', 'car', 'dog']`
- [ ] **D.** `['APPLE', 'BAT', 'CAR', 'DOG', 'ELEPHANT']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"apple"` (length 5) and `"elephant"` (length 8) fail `len(w) <= 3`.
- **Option B (Correct):** `"bat"`, `"car"`, and `"dog"` each have length `3` (`<= 3`), and `w.upper()` converts each to uppercase → `['BAT', 'CAR', 'DOG']`.
- **Option C (Incorrect):** `w.upper()` transforms them to uppercase.
- **Option D (Incorrect):** The `if len(w) <= 3` filter excludes `"apple"` and `"elephant"`.

</details>

---

### 96. Question

```python
d = {"a": 1, "b": 2}
val1 = d.get("c")
val2 = d.get("a", 99)
```

What are the values of `val1` and `val2`?

- [ ] **A.** `val1 == 0`, `val2 == 99`
- [ ] **B.** `val1 == None`, `val2 == 1`
- [ ] **C.** `val1 == None`, `val2 == 99`
- [ ] **D.** `KeyError` on `d.get("c")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.get()` returns `None` (not `0`) when no default is specified, and ignores the default when the key exists.
- **Option B (Correct):** `"c"` is missing so `d.get("c")` returns `None`; `"a"` exists with value `1`, so `d.get("a", 99)` returns `1`.
- **Option C (Incorrect):** `99` is only returned if `"a"` is missing.
- **Option D (Incorrect):** `.get()` never raises `KeyError`.

</details>

---

### 97. Question

```python
scores = [88, 92, 79]
for s in scores:
    print(s)
```

What exact output does cell 36 of the notebook produce?

- [ ] **A.** `[88, 92, 79]` on a single line
- [ ] **B.** `88`, `92`, and `79` on three separate lines
- [ ] **C.** `0`, `1`, and `2` on three separate lines
- [ ] **D.** `88 92 79` separated by spaces on one line

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Looping directly prints each item inside the loop rather than printing the list object.
- **Option B (Correct):** `for s in scores:` binds `s` to each element in order (`88`, `92`, `79`), and `print(s)` outputs one line per iteration.
- **Option C (Incorrect):** `for s in scores:` iterates over elements, not indices.
- **Option D (Incorrect):** Default `print()` ends with a newline `\n`, not a space.

</details>

---

### 98. Question

```python
t = (10, 20, 30, 40)
print(t[1:3])
print(type(t[1:3]))
```

What does slicing the tuple `t` return and print?

- [ ] **A.** `[20, 30]` and `<class 'list'>`
- [ ] **B.** `(20, 30)` and `<class 'tuple'>`
- [ ] **C.** `(20, 30, 40)` and `<class 'tuple'>`
- [ ] **D.** `TypeError: 'tuple' object is not sliceable`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Slicing a tuple returns a new `tuple`, not a `list`.
- **Option B (Correct):** `t[1:3]` slices indices `1` and `2`, returning `(20, 30)` of type `<class 'tuple'>`.
- **Option C (Incorrect):** Stop index `3` is exclusive, so `40` (at index `3`) is excluded.
- **Option D (Incorrect):** Tuples are ordered sequences and support slicing.

</details>

---

### 99. Question

```python
data = [10, 20, 30, 40, 50]
```

Which expressions correctly return `[50, 40, 30]`? (Select all that apply)

- [ ] **A.** `data[::-1][:3]`
- [ ] **B.** `data[4:1:-1]`
- [ ] **C.** `data[-1:-4:-1]`
- [ ] **D.** `data[2:5]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `data[::-1]` reverses to `[50, 40, 30, 20, 10]`, and `[:3]` takes the first 3 → `[50, 40, 30]`.
- **Option B (Correct):** Starting at index `4` (`50`), stepping by `-1`, stopping before index `1` (`20`), yields indices `4, 3, 2` → `[50, 40, 30]`.
- **Option C (Correct):** Index `-1` is `4` (`50`), index `-4` is `1` (`20`), stepping by `-1` yields `[50, 40, 30]`.
- **Option D (Incorrect):** `data[2:5]` gives `[30, 40, 50]` in forward order, not reversed.

</details>

---

### 100. Question

```python
record = ("Riya", 21, "Pune", "Python")
name, age, city = record
```

What happens when this code runs?

- [ ] **A.** `name="Riya"`, `age=21`, `city="Pune"`, and `"Python"` is ignored.
- [ ] **B.** `ValueError: too many values to unpack (expected 3)` is raised.
- [ ] **C.** `city` becomes `("Pune", "Python")`.
- [ ] **D.** `TypeError: tuple indices must be integers`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python never silently drops extra elements during standard unpacking.
- **Option B (Correct):** `record` has `4` elements while only `3` variables appear on the left, raising `ValueError: too many values to unpack (expected 3)`.
- **Option C (Incorrect):** Grouping remaining values requires starred unpacking (`*city`), which is not used here.
- **Option D (Incorrect):** Unpacking uses iteration, not manual integer indexing.

</details>

---
### 101. Question

```python
a = [1, 2, 3, 2, 4, 3, 5]
b = [3, 4, 5, 6, 7]
union_len = len(set(a) | set(b))
inter_len = len(set(a) & set(b))
```

What is the value of `union_len + inter_len`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
Step-by-step derivation:
1. `set(a)` is `{1, 2, 3, 4, 5}` (5 unique items); `set(b)` is `{3, 4, 5, 6, 7}` (5 unique items).
2. `set(a) | set(b)` = `{1, 2, 3, 4, 5, 6, 7}` → `union_len = 7`.
3. `set(a) & set(b)` = `{3, 4, 5}` → `inter_len = 3`.
4. `union_len + inter_len = 7 + 3 = 10`.

</details>

---

### 102. Question

```python
orders = [
    {"id": 101, "items": ["book", "pen"], "paid": True},
    {"id": 102, "items": ["bag"], "paid": False},
    {"id": 103, "items": ["laptop", "mouse", "pad"], "paid": True},
]
total_paid_items = sum(len(o["items"]) for o in orders if o["paid"])
```

What integer value does `total_paid_items` hold? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Step-by-step derivation:
1. Paid orders (`o["paid"] == True`) are order `101` and order `103`.
2. Order `101` has `len(["book", "pen"]) = 2` items.
3. Order `103` has `len(["laptop", "mouse", "pad"]) = 3` items.
4. `total_paid_items = 2 + 3 = 5`.

</details>

---

### 103. Question

```python
nums = list(range(1, 11))
sub = nums[1:9:2]
```

Which statements about `sub` are accurate? (Select all that apply)

- [ ] **A.** `len(sub)` is `4`.
- [ ] **B.** `sub` contains `[2, 4, 6, 8]`.
- [ ] **C.** `sub[-1]` equals `8`.
- [ ] **D.** `sum(sub)` equals `25`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `nums` is `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`. Indices `1, 3, 5, 7` give 4 elements.
- **Option B (Correct):** At indices `1, 3, 5, 7` sit values `2, 4, 6, 8`.
- **Option C (Correct):** The last element of `[2, 4, 6, 8]` is `8`.
- **Option D (Incorrect):** `2 + 4 + 6 + 8 = 20`, not `25`.

</details>

---

### 104. Question

```python
list_time = 0.012016
set_time = 0.001855
```

Based on the notebook's 1,000,000-item membership benchmark (`999997 in a` vs `999997 in b`), approximately how many times faster was the set lookup than the list lookup (`list_time / set_time`)? (Enter the value rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6.48`

#### Explanations:
Step-by-step derivation:
1. Speedup ratio = `list_time / set_time = 0.012016 / 0.001855`.
2. `0.012016 / 0.001855 ≈ 6.477628...`.
3. Rounded to 2 decimal places: `6.48`.

</details>

---

### 105. Question

```python
a = [10, 20, 30]
b = a
c = a.copy()
b.append(40)
c.pop(0)
```

Which statements accurately reflect the lengths and contents of `a`, `b`, and `c` afterward? (Select all that apply)

- [ ] **A.** `len(a) == 4` and `len(b) == 4`
- [ ] **B.** `len(c) == 2`
- [ ] **C.** `a == [10, 20, 30, 40]`
- [ ] **D.** `c == [20, 30, 40]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `b = a` creates an alias, so `b.append(40)` updates both `a` and `b` to length `4`.
- **Option B (Correct):** `c` was copied while `a` had 3 items (`[10, 20, 30]`), and `c.pop(0)` removed `10`, leaving `[20, 30]` (length `2`).
- **Option C (Correct):** `a` and `b` both hold `[10, 20, 30, 40]`.
- **Option D (Incorrect):** `c` was copied before `40` was appended, so `c` is `[20, 30]`.

</details>

---

### 106. Question

```python
word = "DataStructures"
slice_val = word[4:10]
```

What is `slice_val` and what is `len(slice_val)`?

- [ ] **A.** `"Struct"` with length `6`
- [ ] **B.** `"Structu"` with length `7`
- [ ] **C.** `"aStruc"` with length `6`
- [ ] **D.** `"Structures"` with length `10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Indexing `"DataStructures"`: `0:D, 1:a, 2:t, 3:a, 4:S, 5:t, 6:r, 7:u, 8:c, 9:t, 10:u...`. `word[4:10]` takes indices `4` through `9`, yielding `"Struct"` (length `10 - 4 = 6`).
- **Option B (Incorrect):** Stop index `10` (`'u'`) is excluded.
- **Option C (Incorrect):** Index `4` is `'S'`, not `'a'`.
- **Option D (Incorrect):** `"Structures"` would be `word[4:]`.

</details>

---

### 107. Question

```python
items = [5, 10, 15, 10, 20]
items.insert(2, 99)
items.remove(10)
val = items.pop(2)
```

What is the value of `val` and the final state of `items`?

- [ ] **A.** `val == 15` and `items == [5, 99, 10, 20]`
- [ ] **B.** `val == 99` and `items == [5, 15, 10, 20]`
- [ ] **C.** `val == 10` and `items == [5, 99, 15, 20]`
- [ ] **D.** `val == 15` and `items == [5, 10, 99, 20]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  1. Start: `[5, 10, 15, 10, 20]`.
  2. `insert(2, 99)` → `[5, 10, 99, 15, 10, 20]`.
  3. `remove(10)` removes the first `10` (index `1`) → `[5, 99, 15, 10, 20]`.
  4. `pop(2)` removes and returns index `2` (`15`) → `val == 15`, `items == [5, 99, 10, 20]`.
- **Option B (Incorrect):** After `remove(10)` deletes index `1`, `99` shifts to index `1` and `15` shifts to index `2`.
- **Option C (Incorrect):** `remove(10)` deleted the first `10`, not the second.
- **Option D (Incorrect):** `10` at index `1` was removed, not the one at index `3`.

</details>

---

### 108. Question

```python
d1 = {"a": 1, "b": 2}
d2 = d1
d3 = d1.copy()
d2["c"] = 3
d3["a"] = 99
```

Which statements about `d1`, `d2`, and `d3` are true? (Select all that apply)

- [ ] **A.** `d1["c"] == 3`
- [ ] **B.** `d1["a"] == 1`
- [ ] **C.** `len(d3) == 2`
- [ ] **D.** `"c" in d3` is `True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `d2 = d1` aliases the same dict, so `d2["c"] = 3` adds `"c": 3` to `d1` as well.
- **Option B (Correct):** `d3` is an independent shallow copy created before `d2["c"] = 3`, so `d3["a"] = 99` does not alter `d1["a"]` (`1`).
- **Option C (Correct):** `d3` was copied from `{"a": 1, "b": 2}` (2 keys) and only updated existing key `"a"`, so `len(d3) == 2`.
- **Option D (Incorrect):** `"c"` was added to `d1`/`d2` after `d3` was copied, so `"c"` is not in `d3`.

</details>

---

### 109. Question

```python
nested = [[1, 2], [3, 4]]
s_copy = nested.copy()
d_copy = [row.copy() for row in nested]
nested[0].append(9)
```

Which statements accurately describe `s_copy` and `d_copy` after `nested[0].append(9)`? (Select all that apply)

- [ ] **A.** `s_copy[0]` becomes `[1, 2, 9]`.
- [ ] **B.** `d_copy[0]` stays `[1, 2]`.
- [ ] **C.** `len(s_copy[0]) + len(d_copy[0])` equals `5`.
- [ ] **D.** `s_copy[1]` also receives `9` at the end.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `s_copy` is a shallow copy, so `s_copy[0]` references the same inner list as `nested[0]`.
- **Option B (Correct):** `d_copy` copied each inner row via `row.copy()`, isolating `d_copy[0]` as `[1, 2]`.
- **Option C (Correct):** `len(s_copy[0]) == 3` and `len(d_copy[0]) == 2`, summing to `5`.
- **Option D (Incorrect):** Only `nested[0]` was mutated, not `nested[1]`.

</details>

---

### 110. Question

```python
records = [
    ("A", 10),
    ("B", 20),
    ("A", 30),
    ("C", 40),
]
summary = {}
for k, v in records:
    summary[k] = summary.get(k, 0) + v
```

What are the values of `len(summary)` and `summary["A"]` after the loop?

- [ ] **A.** `len(summary) == 4` and `summary["A"] == 30`
- [ ] **B.** `len(summary) == 3` and `summary["A"] == 40`
- [ ] **C.** `len(summary) == 3` and `summary["A"] == 30`
- [ ] **D.** `KeyError: 'A'` on the first iteration

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Duplicate key `"A"` aggregates into the same dictionary entry rather than creating 4 keys.
- **Option B (Correct):** Distinct keys are `"A"`, `"B"`, `"C"` (`len == 3`). On the first `"A"`, `summary.get("A", 0) + 10 = 10`; on the second `"A"`, `summary.get("A", 0) + 30 = 40`.
- **Option C (Incorrect):** `.get(k, 0) + v` accumulates `10 + 30 = 40` instead of overwriting with `30`.
- **Option D (Incorrect):** `.get(k, 0)` safely defaults to `0` on the first sighting of each key.

</details>

---

### 111. Question

In Python, which of the following statements about combining data structures are true? (Select all that apply)

- [ ] **A.** A `tuple` can be used as a key in a `dict` if all of its elements are immutable/hashable (e.g., `(10, 20)`).
- [ ] **B.** A `tuple` containing a `list`, such as `(10, [20, 30])`, can be used as a `dict` key without error.
- [ ] **C.** A `set` cannot contain a `list` as an element because lists are unhashable.
- [ ] **D.** A `dict` can store a `list`, a `tuple`, a `set`, or another `dict` as a value.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Tuples of hashable objects are hashable and valid dict keys.
- **Option B (Incorrect):** A tuple containing an unhashable `list` is itself unhashable and raises `TypeError: unhashable type: 'list'` when used as a dict key or set element.
- **Option C (Correct):** Set elements must be hashable, so lists cannot be elements of a set.
- **Option D (Correct):** Dictionary values have no hashability constraint and can be any Python object.

</details>

---

### 112. Question

```python
vals = [2, 5, 8, 11, 14]
res = [v * 2 for v in vals if v > 5]
```

What is the sum of all elements in `res`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `66`

#### Explanations:
Step-by-step derivation:
1. Elements in `vals` satisfying `v > 5`: `8, 11, 14`.
2. Doubling each gives `res = [16, 22, 28]`.
3. Sum: `16 + 22 + 28 = 66`.

</details>

---

### 113. Question

```python
a = [1, 2, 3, 4]
b = (1, 2, 3, 4)
c = {1, 2, 3, 4, 4, 3}
d = {"k1": 1, "k2": 2}
```

Which expressions evaluate to `4`? (Select all that apply)

- [ ] **A.** `len(a)`
- [ ] **B.** `len(b)`
- [ ] **C.** `len(c)`
- [ ] **D.** `len(d)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** List `a` has 4 elements.
- **Option B (Correct):** Tuple `b` has 4 elements.
- **Option C (Correct):** Set `c` deduplicates `{1, 2, 3, 4, 4, 3}` to `{1, 2, 3, 4}`, which has 4 unique elements.
- **Option D (Incorrect):** Dict `d` has 2 keys, so `len(d) == 2`.

</details>

---

### 114. Question

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
diag = [matrix[i][i] for i in range(len(matrix))]
```

What is `diag` and what is `sum(diag)`?

- [ ] **A.** `[1, 5, 9]` and `15`
- [ ] **B.** `[3, 5, 7]` and `15`
- [ ] **C.** `[1, 4, 7]` and `12`
- [ ] **D.** `[1, 2, 3]` and `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `i = 0` → `matrix[0][0] = 1`; `i = 1` → `matrix[1][1] = 5`; `i = 2` → `matrix[2][2] = 9`. Thus `diag == [1, 5, 9]` and `sum(diag) == 15`.
- **Option B (Incorrect):** `[3, 5, 7]` is the anti-diagonal (`matrix[i][2-i]`).
- **Option C (Incorrect):** `[1, 4, 7]` is the first column (`matrix[i][0]`).
- **Option D (Incorrect):** `[1, 2, 3]` is the first row (`matrix[0]`).

</details>

---

### 115. Question

```python
pairs = [("x", 1), ("y", 2), ("z", 3)]
d = {}
for k, v in pairs:
    d[k] = v * 10
```

Which statements about `d` are true? (Select all that apply)

- [ ] **A.** `list(d.keys()) == ["x", "y", "z"]`
- [ ] **B.** `list(d.values()) == [10, 20, 30]`
- [ ] **C.** `len(d.items()) == 3`
- [ ] **D.** `d["y"] == 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Python 3.7+ dicts preserve insertion order, so keys are `["x", "y", "z"]`.
- **Option B (Correct):** Each value is multiplied by `10`, giving `[10, 20, 30]`.
- **Option C (Correct):** `d.items()` is a view of the 3 `(key, value)` pairs.
- **Option D (Incorrect):** `d["y"]` is `2 * 10 = 20`, not `2`.

</details>

---

### 116. Question

In a worst-case linear search on a Python `list` of `500,000` unique integers versus a `set` of the same `500,000` integers, how many element comparisons does `999999 in my_list` (not present) perform, and how does the set compare?

- [ ] **A.** `my_list` checks `1` element; `my_set` checks `500,000` elements.
- [ ] **B.** `my_list` checks all `500,000` elements (`O(n)`), whereas `my_set` checks in `O(1)` average time via hashing.
- [ ] **C.** Both `my_list` and `my_set` check `250,000` elements on average.
- [ ] **D.** Both raise `ValueError` when `999999` is absent.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Linear scanning belongs to lists, not sets.
- **Option B (Correct):** When an element is absent from a list, Python must scan every element (`500,000` checks) before returning `False`, whereas a set hashes `999999` for constant-time `O(1)` average lookup.
- **Option C (Incorrect):** Lists average `n/2` only for items that *are* present; absent items require all `n` checks, and sets require `O(1)`.
- **Option D (Incorrect):** The `in` operator returns `False` for absent items rather than raising an error.

</details>

---

### 117. Question

```python
s1 = {1, 2, 3, 4, 5}
s2 = {4, 5, 6, 7}
diff1 = s1 - s2
diff2 = s2 - s1
```

Which statements about `diff1` and `diff2` are correct? (Select all that apply)

- [ ] **A.** `diff1 == {1, 2, 3}`
- [ ] **B.** `diff2 == {6, 7}`
- [ ] **C.** `len(diff1) + len(diff2) == 5`
- [ ] **D.** `diff1 == diff2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Elements in `s1` not in `s2` are `{1, 2, 3}`.
- **Option B (Correct):** Elements in `s2` not in `s1` are `{6, 7}`.
- **Option C (Correct):** `3 + 2 = 5`.
- **Option D (Incorrect):** Set difference is not symmetric (`s1 - s2 != s2 - s1`).

</details>

---

### 118. Question

```python
raw = ["a", "b", "c", "d", "e", "f"]
step1 = raw[::2]
step2 = step1[::-1]
```

What is the final value of `step2`?

- [ ] **A.** `['f', 'd', 'b']`
- [ ] **B.** `['e', 'c', 'a']`
- [ ] **C.** `['a', 'c', 'e']`
- [ ] **D.** `['f', 'e', 'd', 'c', 'b', 'a']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `raw[::2]` starts at index `0` (`'a'`), not index `1` (`'b'`).
- **Option B (Correct):** `step1 = raw[::2]` takes indices `0, 2, 4` → `['a', 'c', 'e']`. Then `step2 = step1[::-1]` reverses it to `['e', 'c', 'a']`.
- **Option C (Incorrect):** `['a', 'c', 'e']` is `step1` before reversing.
- **Option D (Incorrect):** `step1` already dropped half the elements before reversing.

</details>

---

### 119. Question

```python
catalog = [
    {"sku": "A1", "stock": 4, "tags": ["new", "sale"]},
    {"sku": "B2", "stock": 0, "tags": ["clearance"]},
    {"sku": "C3", "stock": 7, "tags": ["new", "featured", "sale"]},
]
```

Which expressions evaluate correctly to the stated values? (Select all that apply)

- [ ] **A.** `len(catalog)` evaluates to `3`.
- [ ] **B.** `catalog[2]["tags"][1]` evaluates to `"featured"`.
- [ ] **C.** `len(set(catalog[0]["tags"]) & set(catalog[2]["tags"]))` evaluates to `2`.
- [ ] **D.** `catalog[1].get("price", 0)` raises `KeyError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `catalog` contains 3 product dictionaries.
- **Option B (Correct):** `catalog[2]` is `C3`, its `"tags"` is `["new", "featured", "sale"]`, and index `1` is `"featured"`.
- **Option C (Correct):** `{"new", "sale"} & {"new", "featured", "sale"}` is `{"new", "sale"}`, whose length is `2`.
- **Option D (Incorrect):** `.get("price", 0)` safely returns `0` without raising `KeyError`.

</details>

---

### 120. Question

```python
def stats(nums):
    return min(nums), max(nums), len(nums)

lo, hi, cnt = stats([12, 4, 19, 8])
```

What is the value of `lo + hi + cnt`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `27`

#### Explanations:
Step-by-step derivation:
1. `min([12, 4, 19, 8]) = 4` → `lo = 4`.
2. `max([12, 4, 19, 8]) = 19` → `hi = 19`.
3. `len([12, 4, 19, 8]) = 4` → `cnt = 4`.
4. `lo + hi + cnt = 4 + 19 + 4 = 27`.

</details>

---

### 121. Question

```python
x = (10,)
y = (10)
z = [10]
```

Which statements accurately describe `x`, `y`, and `z`? (Select all that apply)

- [ ] **A.** `type(x)` is `<class 'tuple'>` and `len(x) == 1`.
- [ ] **B.** `type(y)` is `<class 'int'>` and calling `len(y)` raises `TypeError`.
- [ ] **C.** `x + (20,)` evaluates to `(10, 20)`.
- [ ] **D.** `y + 20` raises `TypeError` because `y` is a tuple.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The trailing comma makes `x` a 1-element tuple.
- **Option B (Correct):** Without a trailing comma, `y` is just the integer `10`, which has no `len()`.
- **Option C (Correct):** Tuple concatenation `(10,) + (20,)` creates `(10, 20)`.
- **Option D (Incorrect):** Because `y` is an `int`, `y + 20` evaluates cleanly to `30`.

</details>

---

### 122. Question

```python
nums = [1, 2, 3]
nums = nums.append(4)
```

If a developer mistakenly writes this code, what happens on the next line if they run `nums.append(5)`?

- [ ] **A.** `nums` becomes `[1, 2, 3, 4, 5]`.
- [ ] **B.** `AttributeError: 'NoneType' object has no attribute 'append'` is raised because `nums.append(4)` returned `None` and overwrote `nums`.
- [ ] **C.** `nums` becomes `[4, 5]`.
- [ ] **D.** `ValueError: cannot append twice`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Overwriting `nums` with the return value of `.append(4)` destroys the list reference and binds `nums` to `None`.
- **Option B (Correct):** `.append()` mutates in place and returns `None`, so `nums = nums.append(4)` sets `nums` to `None`, causing `nums.append(5)` to fail with `AttributeError`.
- **Option C (Incorrect):** `nums` is `None`, not `[4]`.
- **Option D (Incorrect):** No such `ValueError` exists; the error is `AttributeError` on `NoneType`.

</details>

---

### 123. Question

```python
user = {"name": "Aarav", "skills": ["Python", "SQL"]}
alias = user
shallow = user.copy()
shallow["name"] = "Meera"
shallow["skills"].append("ML")
```

Which statements accurately reflect the final state of `user` and `alias`? (Select all that apply)

- [ ] **A.** `user["name"] == "Aarav"`
- [ ] **B.** `user["skills"] == ["Python", "SQL", "ML"]`
- [ ] **C.** `alias["skills"] == ["Python", "SQL", "ML"]`
- [ ] **D.** `alias["name"] == "Meera"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `shallow` is a separate dict object, so reassigning `shallow["name"] = "Meera"` affects only `shallow`, keeping `user["name"] == "Aarav"`.
- **Option B (Correct):** `shallow` is a shallow copy, so `shallow["skills"]` shares the same inner list as `user["skills"]`; appending `"ML"` mutates `user["skills"]` too.
- **Option C (Correct):** `alias` references the same dict as `user`, so `alias["skills"]` also reflects `["Python", "SQL", "ML"]`.
- **Option D (Incorrect):** `alias["name"]` remains `"Aarav"`, just like `user["name"]`.

</details>

---

### 124. Question

```python
items = ["a", "b", "c", "d", "e"]
```

Which slicing expressions return an empty list `[]` rather than raising an error? (Select all that apply)

- [ ] **A.** `items[10:20]`
- [ ] **B.** `items[3:1]`
- [ ] **C.** `items[2:2]`
- [ ] **D.** `items[10]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Out-of-range slices clamp cleanly and return `[]`.
- **Option B (Correct):** With positive default step `+1`, `start >= stop` (`3 >= 1`) returns `[]`.
- **Option C (Correct):** `items[2:2]` has `start == stop`, returning `[]`.
- **Option D (Incorrect):** Single-item indexing `items[10]` raises `IndexError: list index out of range`.

</details>

---

### 125. Question

```python
data = {
    "meta": ("v1", "prod"),
    "ids": {101, 102, 103, 102},
    "rows": [{"x": 1}, {"x": 2}, {"x": 3}]
}
```

Which statements about `data` and its nested structures are true? (Select all that apply)

- [ ] **A.** `type(data["meta"])` is `<class 'tuple'>` and `data["meta"][1]` is `"prod"`.
- [ ] **B.** `len(data["ids"])` is `3` because duplicate `102` is dropped by the set.
- [ ] **C.** `data["rows"][-1]["x"]` evaluates to `3`.
- [ ] **D.** `data["meta"][0] = "v2"` updates the version string in place.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `"meta"` maps to a 2-element tuple `("v1", "prod")`, where index `1` is `"prod"`.
- **Option B (Correct):** Sets drop duplicates, so `{101, 102, 103, 102}` has length `3`.
- **Option C (Correct):** `data["rows"][-1]` is the last dictionary `{"x": 3}`, and `["x"]` returns `3`.
- **Option D (Incorrect):** `data["meta"]` is an immutable tuple, so item assignment raises `TypeError`.

</details>

---
