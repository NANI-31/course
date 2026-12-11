# Python Data Structures — Lists, Tuples, Dictionaries, and Sets

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Build and navigate nested structures, such as a list of dictionaries.
- Create, access, and modify lists, tuples, dictionaries, and sets using their core methods.
- Explain how mutability and immutability behave differently across Python's built-in types.
- Compare sets and lists for membership lookups and identify why one is faster than the other.

## 2. Detailed Explanation

### Recap: a list of dictionaries (JSON-like structure)

A **list of dictionaries** is a list whose items are themselves dictionaries — this shape is the same one behind JSON, the format commonly seen in API responses and configuration files. Consider a variable `A` holding two product records:

```python
A = [
    {"id": 1, "name": "laptop", "price": 65000, "tags": ["tech", "sale"]},
    {"id": 2, "name": "mouse", "price": 9000, "tags": ["tech", "sale"]}
]
```

Each dictionary has keys (`id`, `name`, `price`, `tags`), and each key maps to a value — values can be numbers, strings, lists, or other data types. To explore a structure like this one, check its type and index into it one level at a time:

```python
print(type(A))              # <class 'list'>
print(A[0])                 # {"id": 1, "name": "laptop", ...}
print(type(A[0]))           # <class 'dict'>
print(A[0]["tags"])         # ["tech", "sale"]
print(type(A[0]["tags"]))   # <class 'list'>
print(A[0]["tags"][0])      # "tech"
print(type(A[0]["tags"][0])) # <class 'str'>
```

Following this chain — list, then dict, then list, then string — shows that data structures can nest inside one another. Peeling back one layer at a time is how you make sense of an unfamiliar structure, and the diagram below traces that same chain visually.

```mermaid
flowchart TD
    A["A — a list"]
    B["A[0] — a dict"]
    C["A[0]['tags'] — a list"]
    D["A[0]['tags'][0] — a string 'tech'"]

    A --> B
    B --> C
    C --> D

```

### Lists: creating, accessing, and looping

A **list** is an ordered, mutable collection created with square brackets. Order is preserved, and each item has a numeric index starting at 0:

```python
fruits = ["apple", "banana", "mango", "cherry"]
print(fruits[0])       # "apple" — index 0 is the first item
print(len(fruits))     # 4 — total count of items
print(type(fruits))    # <class 'list'>
```

Because list order matters, printing `fruits` always reproduces the same sequence — `apple`, `banana`, `mango`, `cherry` — at indices 0, 1, 2, 3.

Lists are iterated with a `for` loop:

```python
scores = [88, 92, 79]
for s in scores:
    print(s)
```

This same pattern — `for item in collection: print(item)` — works identically for tuples and dictionary items later on. It also applies directly to a list of dictionaries: looping over the outer list yields each inner dictionary in turn.

```python
for record in A:
    print(record)
```

### List methods that modify: append, insert, pop, remove

Four methods cover most of the ways you'll change a list's contents:

| Method         | What it does                               | Returns           |
| -------------- | ------------------------------------------ | ----------------- |
| `append(x)`    | Adds `x` to the end of the list            | `None`            |
| `insert(i, x)` | Adds `x` at position `i`, not just the end | `None`            |
| `pop()`        | Removes and returns the last item          | The removed value |
| `remove(x)`    | Deletes the first occurrence of value `x`  | `None`            |

```python
fruits.append("date")
print(fruits)   # ["apple", "banana", "mango", "cherry", "date"]

fruits.insert(1, "apricot")
print(fruits)   # ["apple", "apricot", "banana", "mango", "cherry", "date"]

c = fruits.pop()
print(c)   # "date" — the removed value is returned
```

`append()` and `insert()` modify the list in place and hand back `None` — assigning their result to a variable produces `None`:

```python
b = fruits.append("date")
print(b)   # None
```

`remove()` deletes by value rather than by position (for example, `fruits.remove("banana")`) and, like `append()` and `insert()`, returns nothing. If the value occurs more than once, `remove()` deletes only the first occurrence, leaving the rest untouched.

Lists are also **mutable** — meaning an existing element can be replaced directly by assigning to its index, without removing and re-adding it.

**Watch out for:** only `pop()` among these four hands back a usable value. Assigning the result of `append()`, `insert()`, or `remove()` to a variable just gives you `None`.

### Tuples: immutability and unpacking

A **tuple** is defined with round brackets instead of square brackets. Indexing works the same as with lists, but a tuple cannot be changed after creation:

```python
point = (10, 20)
print(type(point))   # <class 'tuple'>
print(point[0])       # 10 — indexing works the same as with lists

point[0] = 5
# TypeError: 'tuple' object does not support item assignment
```

This is the core distinction to remember between the two types: square brackets and mutable (list) versus round brackets and immutable (tuple). Another concrete tuple example uses latitude/longitude coordinates: `lat_long = (19.076, 72.877)`.

A tuple's values can be unpacked directly into separate variables:

```python
name, age, city = ("Learner", 21, "Pune")
print(f"{name} lives in {city}")   # "Learner lives in Pune"
```

The number of variables on the left must match the number of values in the tuple. A mismatch raises an error:

```python
a, b = (1, 2, 3)
# ValueError: too many values to unpack
```

### Single-element tuples and duplicate values

Writing a value inside parentheses alone does **not** create a tuple — a trailing comma is required to mark it as one:

```python
print(type(42))      # <class 'int'>  — just a number in parentheses
print(type((42,)))   # <class 'tuple'> — the trailing comma makes it a tuple
```

Unlike sets, tuples allow duplicate values without collapsing them:

```python
k = (1, 1, 1, 1)
print(type(k))   # <class 'tuple'>
```

### Dictionaries: key-value access and updates

A **dictionary** stores data as key-value pairs, defined with curly braces:

```python
student = {"name": "Learner", "age": 21, "courses": ["Python", "SQL"]}
```

Keys here are strings (`name`, `age`, `courses`); values can be strings, numbers, or lists. Dictionaries are conceptually the same idea as a hash map in Java or C++, or a `Map` in JavaScript — a structure optimized for looking values up by key rather than by position.

Values are read with square-bracket key lookup, and the same square-bracket syntax updates an existing key or adds a new one:

```python
print(student["name"])       # "Learner"
student["age"] = 22          # update an existing key
student["city"] = "Pune"     # add a new key
print(student)
```

Dictionary keys must be unique — a dictionary cannot contain duplicate keys.

### Handling missing keys: KeyError and .get()

Accessing a key that does not exist raises an error:

```python
print(student["phone"])
# KeyError: 'phone'
```

The `.get()` method is a safer alternative — it looks up a key the same way square brackets do, but returns `None` instead of raising an error when the key is missing:

```python
print(student.get("phone"))           # None — no crash
print(student.get("phone", "NA"))     # "NA" — the provided default is used
```

`.get()` also accepts a second argument: a default value to return if the key is missing, instead of `None`. The general guidance: use square-bracket access when a key is guaranteed to exist, and use `.get()` when a key might be missing and a crash needs to be avoided.

### Iterating dictionaries with .items()

The `.items()` method exposes a dictionary's key-value pairs together, which is what makes it possible to loop over both the key and the value at once:

```python
for key, value in student.items():
    print(f"{key}: {value}")
```

`type(student.items())` reports a `dict_items` object — a view that separates the dictionary's entries into key-value pairs for iteration.

### Sets: uniqueness and de-duplication

A **set** stores only unique values — duplicates are automatically dropped — and, unlike lists and tuples, a set does not preserve insertion order:

```python
tags = {"python", "ml", "ml", "data"}
print(tags)          # duplicates collapse; only one "ml" remains
print(len(tags))     # 3 — python, ml, data
```

A common use of sets is de-duplicating a list:

```python
words = ["ai", "ml", "ai", "data", "ml"]
unique = set(words)
print(unique)
print(len(unique))
```

The printed order of a set's elements is not guaranteed to match insertion order, since sets are an unordered collection.

**Watch out for:** empty curly braces `{}` create an empty dictionary, not an empty set. To create an empty set, use the `set()` constructor explicitly instead of `{}`.

### Sets vs lists: performance for membership checks

Sets use hash-based lookup, which makes checking membership (whether a value exists in the collection) much faster than doing the same check on a list. A list must scan through elements one at a time in the worst case.

This can be demonstrated by building a large list, converting it into a set of the same values, and timing a membership check against each using the `time` module:

```python
import time

start = time.time()
# membership check against the list
end = time.time()
print(end - start)

start = time.time()
# membership check against the set
end = time.time()
print(end - start)
```

`time.time()` returns the current time in seconds (a floating point number) since a fixed reference point, and `time.sleep(n)` pauses execution for `n` seconds — bracketing a `time.sleep(5)` call with two `time.time()` calls shows a difference of roughly five seconds.

In a list-versus-set timing comparison, the set lookup came out measurably faster than the list lookup — on the order of about ten times faster. This mirrors a broader performance principle: hash-based or lower-level operations can be substantially faster than structures that scan or carry more overhead. A similar gap shows up between NumPy and Pandas, where NumPy is generally much faster than Pandas for certain operations, on the order of about a hundred times.

In terms of time complexity, a set's average lookup time does not grow with the size of the collection the way a list's does. A list's worst-case lookup time scales with the total length of the list, while a set's lookup stays close to constant regardless of size. This is why sets are the better choice for large, real-time data (such as parsed JSON) when membership testing is the main operation needed.

### Mutability vs immutability across types

Every type covered so far falls into one of two camps:

| Type       | Mutable?       |
| ---------- | -------------- |
| List       | Yes            |
| Dictionary | Yes            |
| Set        | Yes            |
| Tuple      | No (immutable) |
| String     | No (immutable) |
| Integer    | No (immutable) |
| Float      | No (immutable) |
| Boolean    | No (immutable) |

Strings support indexing like lists, but a string's individual characters cannot be reassigned:

```python
word = "Python"
word[0] = "J"
# TypeError: 'str' object does not support item assignment
```

### Shared references and the copy() method

Mutability matters especially when two variables end up referring to the same underlying object. Assigning one list variable to another does not create a second, independent list — both variable names point to the same object in memory:

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)   # [1, 2, 3, 4] — changed, even though only b was modified
print(b)   # [1, 2, 3, 4]
```

Because `b = a` makes `b` a reference to the same list `a` points to, modifying `b` also changes what `a` sees — they are the same object, not two separate copies.

To make an independent copy that can be modified without affecting the original, use the `.copy()` method:

```python
original = [1, 2, 3]
copy = original.copy()
copy.append(4)
print(original)   # [1, 2, 3] — unaffected
print(copy)        # [1, 2, 3, 4]
```

This is called a **shallow copy**: `original` and `copy` become separate list objects, so changes to one do not affect the other. A related, more advanced idea — **deep copy** — matters for nested or complex objects (such as a list of lists) and is worth exploring further once shallow copies feel comfortable.

### Under the hood: list implementation and print vs return

Python's built-in list does not have sub-types the way Java distinguishes `ArrayList` and `LinkedList` — it is a single, general-purpose type, and the same is true for sets. The underlying concepts from other languages — arrays, linked lists, doubly linked lists — can still be implemented using Python's building blocks; they're simply not exposed as distinct built-in types the way they are in Java. Python itself sits on top of (as a wrapper around) a lower-level interpreter written in languages like C and C++. That is why these lower-level data-structure concepts remain implementable even though Python presents list and set as single types.

A related idea worth keeping straight: a function that only **prints** a value versus one that **returns** a value behave very differently. A function that computes a result (for example, adding two numbers) and only prints it does not make that result usable outside the function. A `return` statement is required to pass the computed value back to the calling code so it can be stored in a variable or used further.

## 3. Key Takeaways

- Nested structures like a list of dictionaries are explored one layer at a time using `type()` and indexing — this shape underlies JSON.
- Lists are ordered and mutable, with `append`, `insert`, `pop`, and `remove` as the core modifying methods; only `pop()` returns a usable value.
- Tuples (round brackets) are immutable, support unpacking, and need a trailing comma to form a single-element tuple; unlike sets, they allow duplicates.
- Dictionaries store key-value pairs with unique keys; `.get()` avoids the `KeyError` that plain square-bracket access raises on a missing key.
- Sets hold only unique, unordered values and use hash-based lookup, making membership checks far faster than on a list.
- `b = a` creates a shared reference, not a copy, so `.copy()` is needed to get an independent list.

  **Mental model:** lists preserve insertion order and allow changes. Tuples preserve order but are immutable. Dictionaries map keys to values, like a hash map, for fast lookups. Sets hold unique, unordered values using hash-based lookup, automatically discarding duplicates.
