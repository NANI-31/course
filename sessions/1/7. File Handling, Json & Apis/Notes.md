# File handling, JSON, and APIs in Python

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Retrieve and extract elements from lists and strings using indexing and slicing.
- Explain why slicing and `.copy()` produce independent copies while direct assignment does not.
- Apply safe file handling with the `with` statement and `pathlib` to read from and write to files.
- Convert data between Python objects and JSON, and fetch JSON data from a live API using `requests`.

## 2. Detailed Explanation

### Indexing and slicing: the basics

**Indexing** means retrieving a single element from a sequence using its position. Positive indices count from the start (0, 1, 2, …) and negative indices count from the end (-1 is the last element, -2 is second-from-last, and so on). Given `nums = [10, 20, 30, 40, 50]`:

- `nums[0]` → `10` (the first element; indexing starts at 0)
- `nums[-1]` → `50` (the last element)
- `nums[-2]` → `40` (the second-from-last element)

**Slicing** extracts a sub-sequence using `start:stop:step` notation. The `stop` index is never included in the result. Using the same list:

- `nums[1:4]` → `[20, 30, 40]` (starts at index 1, stops before index 4)
- `nums[-2:]` → `[40, 50]` (last two elements, from index -2 to the end)
- `nums[::2]` → `[10, 30, 50]` (a step of 2 skips every other element)
- `nums[::-1]` → `[50, 40, 30, 20, 10]` (a step of -1 reverses the entire list)

A practical scenario: imagine a college has a combined list of all students across Section A, Section B, and Section C, and Section B's students have roll numbers 61 to 120. Instead of looping through every student manually, that sub-range can be pulled out directly with a slice on the full list.

### Which types support indexing and slicing

Indexing and slicing work on any **sequence** type — a category that includes lists, tuples, and strings. All three support the same square-bracket syntax and the same indexing rules described above.

Sets do **not** support indexing. Sets are unordered and are backed by hashing rather than position, so there is no "first" or "second" element to retrieve.

**Watch out for:** trying `some_set[0]` raises an error, because sets are not subscriptable — if you need positional access, use a list or tuple instead of a set.

### Copying lists: three methods, two behaviors

Three ways of "copying" a list look similar but behave very differently:

```python
nums = [10, 20, 30, 40, 50]

backup1 = nums[:]        # full-slice copy
backup2 = nums.copy()    # .copy() method
backup3 = nums           # direct assignment
```

After running `nums.append(60)`:

- `backup1` (from `nums[:]`) stays unchanged — slicing produces an independent copy.
- `backup2` (from `nums.copy()`) also stays unchanged — `.copy()` behaves the same way as a full slice.
- `backup3` (from `backup3 = nums`) **does** show the appended `60`, because direct assignment never creates a new list. It only creates another variable name pointing to the exact same list object in memory, so a change made through `nums` or `backup3` affects both.

**Watch out for:** assuming `backup = original_list` gives you a safe copy. It doesn't — slicing (`nums[:]`) and `.copy()` create a genuinely separate copy; plain assignment (`=`) creates a second reference to the same object.

### String slicing

Strings are sequences too, so string slicing follows the identical rules as list slicing. Using `word = "PYTHON"`:

- `word[0]` → `"P"`
- `word[1:4]` → `"YTH"` (index 1 up to, but not including, index 4)
- `word[-2:]` → `"ON"` (last two characters, from index -2 to the end)

### Nesting data: lists of dictionaries and dictionaries of lists

Real-world data is often more structured than a flat list, so lists and dictionaries commonly nest inside one another in two directions.

A **list of dictionaries** groups structured records together — each dictionary is one record:

```python
products = [
    {"id": 1, "name": "laptop", "price": 65000, "tags": ["tech", "sale"]},
    {"id": 2, "name": "mouse", "price": 900, "tags": ["tech"]},
]
```

To reach a value, first index into the list to get a dictionary, then use the key to get the value: `products[0]["name"]` → `"laptop"`. The same pattern chains further when a value is itself a list: `products[1]["tags"][0]` → `"tech"`, which indexes into the list stored under the `"tags"` key of the second dictionary.

A **dictionary of lists** flips the pattern — a single key maps to a list of values, which is useful for grouping repeated values (like a series of scores) under one key:

```python
team_scores = {
    "alpha": [98, 92, 72],
    # additional teams follow the same pattern
}
```

`team_scores["alpha"][1]` → `92` (index 0 of the `"alpha"` list is `98`, index 1 is `92`). Once the list is retrieved from the dictionary, it is indexed normally.

### Opening files safely: modes and the with statement

File handling starts with `open()`, which accepts a mode as its second argument:

| Mode  | Meaning                                                                            |
| ----- | ---------------------------------------------------------------------------------- |
| `'r'` | read mode (the default) — open an existing file for reading                        |
| `'w'` | write mode — creates the file if it doesn't exist, or **overwrites** it if it does |
| `'a'` | append mode — adds new content to the end without erasing what's already there     |

The most basic way to open a file works but is considered bad practice:

```python
f = open("data.txt")
content = f.read()
print(content)
f.close()
```

If an error occurs anywhere between `open()` and `close()`, the `f.close()` line is never reached, and the file stays open ("locked") — it can't be reliably read or edited elsewhere until it's properly closed.

The professional standard is the `with` statement instead:

```python
with open("data.txt", "r") as f:
    content = f.read()
    print(content)
```

The file closes automatically once the indented block finishes — even if an error occurs inside it. `type(f)` on an open file object returns `TextIOWrapper`: the file handle is a wrapper around the underlying file stream, not plain text or a raw object.

### Reading files three ways

Good file handling also means picking the right way to read a file:

| Method           | Returns                                                                               | Best for                                                                   |
| ---------------- | ------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `f.read()`       | the entire file as one string (`type(content)` is `str`), including embedded newlines | loading a whole small file at once                                         |
| `f.readlines()`  | a list of strings, one per line (each line keeps its trailing newline)                | needing index-based access to specific lines                               |
| `for line in f:` | lazy, one line at a time                                                              | very large files, since the whole file is never loaded into memory at once |

`line.strip()` is commonly used inside the loop to remove leading and trailing whitespace, including the newline character:

```python
with open("data.txt", "r") as f:
    for line in f:
        print(line.strip())
```

**Watch out for:** a `FileNotFoundError` when opening a file (say, `data.txt`) almost always means the file wasn't actually uploaded to the working directory, or the path passed to `open()` doesn't exactly match its real location. Double-check that the file exists at the given path before assuming the code itself is wrong.

### Working with file paths using pathlib

Hard-coding paths like `/users/.../data.txt` is discouraged because it isn't portable across operating systems. The `pathlib` module builds paths in an OS-independent way instead:

```python
from pathlib import Path

data_directory = Path("data")
data_directory.mkdir(exist_ok=True)

file_path = data_directory / "scores.txt"
print(file_path)
print(file_path.exists())
```

- `Path("data")` creates a `Path` object (`type(data_directory)` is `pathlib.PosixPath`) that is portable across Windows, macOS, and Linux, instead of being tied to one platform's slash conventions.
- `data_directory.mkdir(exist_ok=True)` creates the folder if it doesn't already exist; `exist_ok=True` prevents an error if the folder is already present.
- The `/` operator on a `Path` object joins path components together — for example, a directory and a filename — into a full path.
- `file_path.exists()` returns `True` or `False` depending on whether that exact file currently exists on disk.

### Writing to files

```python
sample_lines = [
    "product,price,category
",
    "laptop,65000,tech
",
    "mouse,900,tech
",
    "desk,furniture
",
]

data_directory = Path("data")
data_directory.mkdir(exist_ok=True)

with open("data/products.csv", "w") as file:
    file.writelines(sample_lines)
```

Opening in `'w'` mode creates the file if it doesn't exist, or overwrites it if it does. `file.writelines(sample_lines)` writes every string in the list one after another **without** inserting any extra newline characters. Each string must already include its own if a line break is wanted, which is why every entry above ends in . The result reads as one comma-separated row per line, like a CSV file.

Reading the file back afterward confirms the write:

```python
with open("data/products.csv", "r") as file:
    content = file.read()
    print(content)
    print(len(content))
```

Printing the content shows the header row (`product,price,category`) followed by the data rows (`laptop,65000,tech`, `mouse,900,tech`, `desk,furniture`); `len(content)` on this example file returned `71` — the total character count, including newline characters.

### JSON: representing structured data

**JSON** (a text-based key-value data format) is structurally very similar to a Python dictionary — both store data as key-value pairs. This similarity is why JSON converts to and from Python objects so easily. One key difference: JSON booleans are written in lowercase (`true` / `false`), unlike Python's capitalized `True` / `False`. APIs commonly exchange data as JSON because it represents key-value pairs cleanly and is easy for both humans and machines to read.

Three functions move data between JSON and Python:

- **`json.loads()`** parses a JSON-formatted **string** into a Python dictionary:

  ```python
  import json

  json_string = '{"name": "Ria", "score": 91, "passed": true}'
  data = json.loads(json_string)

  print(type(data))   # <class 'dict'>
  print(data["name"])
  ```

  After parsing, values are accessed with normal dictionary syntax, like `data["name"]`.

- **`json.dumps()`** converts a Python object into a JSON-formatted string:

  ```python
  student = {"name": "Bob", "score": 88.5, "courses": ["Python", "SQL"]}

  json_output = json.dumps(student, indent=2)
  print(json_output)
  print(type(json_output))   # <class 'str'>
  ```

  The `indent` parameter (for example, `indent=2`) controls how many spaces are used for readable, nested indentation. The result is still a plain Python string even though it displays like a formatted JSON object.

- **`json.dump()`** writes JSON output directly to an already-open file object, instead of returning a string that would then need to be written separately:

  ```python
  import json
  from pathlib import Path

  config = {
      "project": "weather pipeline",
      "version": "1.0",
      "cities": ["Mumbai", "Delhi"],
      "settings": {
          "forecast_days": 7,
          "units": "Celsius",
      },
  }

  Path("data").mkdir(exist_ok=True)
  file_path = Path("data") / "forecast_results.json"

  with open(file_path, "w") as f:
      json.dump(config, f, indent=2)
  ```

**Watch out for:** passing a Python dictionary (with capitalized `True`/`False`) directly to `json.loads()` instead of a proper JSON string — `json.loads()` expects a JSON-formatted string, not an already-built Python object. Also remember `import json` before calling any `json` function, or Python reports that `json` is not defined.

### Reading data from a live API

The `requests` library makes HTTP calls to an API. A **GET** request reads or fetches data from a server, with any parameters travelling as part of the URL:

```python
import requests

response = requests.get("https://api.github.com", timeout=10)

print(response.status_code)
print(response.text)
print(type(response))
```

`requests.get(url, timeout=10)` sends the GET request; `timeout` sets the maximum number of seconds to wait for a response before raising an error — 10 seconds here. Calling GitHub's public API endpoint this way returns information such as the authenticated-user URL and repository URLs.

Once a response comes back:

- `response.status_code` is an integer HTTP status code; `200` means the request succeeded.
- `response.text` returns the raw response body as a plain string.
- `response.json()` parses a JSON response body directly into a Python dictionary, which can then be accessed with normal dictionary syntax.

A **POST** request, by contrast, sends data to a server to create or process something — for example, submitting a form or sending a message to a chat application. The data travels in the request body rather than the URL.

The full set of ideas in this lesson builds up in stages, from basic indexing all the way to a live API call:

```mermaid
flowchart TD
    A["Indexing and slicing on lists, strings, tuples"]
    B["Copying methods: slice, .copy, assignment"]
    C["Nesting: lists of dicts, dicts of lists"]
    D["Reading and writing files with 'with open' and pathlib"]
    E["Representing structured data as JSON"]
    F["Fetching JSON from a server with a GET request"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
```

## 3. Key Takeaways

- Indexing pulls one element by position; slicing (`start:stop:step`) pulls a sub-sequence, and both work on lists, tuples, and strings — but not on sets, which are unordered.
- Slicing and `.copy()` create an independent copy of a list; direct assignment (`=`) only creates a second name for the same underlying list.
- Data structures nest in two directions: a list of dictionaries groups records together, while a dictionary of lists groups repeated values under one key.
- Always open files with `with open(...) as f:` rather than manual `open()`/`close()` — it guarantees the file closes even if an error occurs, and `pathlib` keeps file paths portable across operating systems.
- JSON mirrors Python's dictionary structure (with lowercase `true`/`false`); `json.loads()` and `json.dumps()` convert between a JSON string and a Python object, `json.dump()` writes straight to a file, and the `requests` library's `GET`/`POST` calls move that same JSON data to and from a live server.

**Mental model:** Think of this lesson as a ladder — indexing and slicing are the bottom rung, copying and nesting build the next rungs, safe file handling and `pathlib` form the middle, and JSON plus a live `requests.get()` call are the top rung where all the earlier skills combine to pull real data from the outside world.
