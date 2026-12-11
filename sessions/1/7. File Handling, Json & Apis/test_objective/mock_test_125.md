# Mock Test — File Handling, JSON & APIs (125 Questions)

### 1. Question

Why does Python's `with open("data.txt", "r") as f:` pattern represent the professional standard over manually calling `open()` and `f.close()`?

- [ ] **A.** It automatically converts the file contents into a Python dictionary upon opening
- [ ] **B.** It guarantees the file handle is closed automatically when the indented block exits, even if an error occurs inside the block
- [ ] **C.** It caches the entire file in browser memory so subsequent script runs do not need disk access
- [ ] **D.** It bypasses operating system file permissions when reading restricted files

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Opening a file with `open()` returns a file stream (`TextIOWrapper`), not a parsed Python dictionary; JSON parsing requires `json.load()`.
- **Option B (Correct):** The `with` context manager ensures `f.close()` runs automatically as soon as the block finishes or raises an exception, preventing locked or leaked file handles.
- **Option C (Incorrect):** `with open(...)` does not cache files in browser memory; it manages the OS file descriptor lifecycle on disk.
- **Option D (Incorrect):** Context managers still respect OS permissions and will raise `PermissionError` if read/write access is denied.

</details>

---

### 2. Question

```python
nums = [10, 20, 30, 40, 50]
backup1 = nums[:]
backup2 = nums.copy()
backup3 = nums
nums.append(60)
```

Which statements accurately describe the state of `backup1`, `backup2`, and `backup3` after `nums.append(60)` executes? (Choose all that apply)

- [ ] **A.** `backup1` remains `[10, 20, 30, 40, 50]` because full slicing creates an independent copy
- [ ] **B.** `backup2` contains `60` because `.copy()` creates a second reference to the same list object
- [ ] **C.** `backup3` becomes `[10, 20, 30, 40, 50, 60]` because direct assignment binds another variable name to the exact same list in memory
- [ ] **D.** `backup2` remains `[10, 20, 30, 40, 50]` because `.copy()` creates a separate list copy independent of `nums`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Full slicing `nums[:]` allocates a new list object containing the elements at that moment, so appending to `nums` leaves `backup1` unchanged.
- **Option B (Incorrect):** `.copy()` creates a separate copy of the list, not an alias to the original object.
- **Option C (Correct):** Direct assignment (`backup3 = nums`) does not copy data; both `nums` and `backup3` point to the same underlying list object.
- **Option D (Correct):** `.copy()` behaves like `nums[:]` for a flat list of integers, creating an independent list unaffected by `nums.append(60)`.

</details>

---

### 3. Question

Which Python collection type does NOT support positional indexing (`obj[0]`) or slicing (`obj[1:3]`) because it is unordered and backed by hashing?

- [ ] **A.** `list`
- [ ] **B.** `tuple`
- [ ] **C.** `str`
- [ ] **D.** `set`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** Lists are ordered sequences that support both positive/negative indexing and slicing.
- **Option B (Incorrect):** Tuples are immutable ordered sequences that support indexing and slicing just like lists.
- **Option C (Incorrect):** Strings are character sequences that support positional indexing and slicing.
- **Option D (Correct):** Sets are unordered hash-backed collections and are not subscriptable, so attempting `some_set[0]` raises a `TypeError`.

</details>

---

### 4. Question

In Python's `open(path, mode)` function, what is the critical difference between mode `'w'` and mode `'a'` when targeting an existing file?

- [ ] **A.** Mode `'w'` reads the file first and returns its length, whereas mode `'a'` deletes the file
- [ ] **B.** Mode `'w'` erases and overwrites existing file contents, whereas mode `'a'` preserves existing contents and writes new data at the end
- [ ] **C.** Mode `'w'` only works on `.json` files, whereas mode `'a'` only works on `.txt` files
- [ ] **D.** Mode `'w'` automatically appends a newline character after every string, whereas mode `'a'` does not

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither `'w'` nor `'a'` opens a file for reading or deletes it permanently without replacement.
- **Option B (Correct):** Write mode (`'w'`) truncates an existing file (or creates a new one), wiping prior contents, whereas append mode (`'a'`) keeps existing contents intact and adds to the end.
- **Option C (Incorrect):** Both `'w'` and `'a'` work on any text file regardless of extension (`.txt`, `.csv`, `.json`, `.log`, etc.).
- **Option D (Incorrect):** Neither `'w'` nor `'a'` inserts automatic newline characters; you must include `\n` explicitly.

</details>

---

### 5. Question

Which statements accurately compare `f.read()`, `f.readlines()`, and `for line in f:` when reading text files in Python? (Choose all that apply)

- [ ] **A.** `f.read()` returns the entire file content as a single `str`, including embedded newline characters
- [ ] **B.** `f.readlines()` returns a `list` of strings where each line retains its trailing `\n` character (if present in the file)
- [ ] **C.** `for line in f:` reads lazily one line at a time, making it memory-efficient for very large files
- [ ] **D.** `f.readlines()` automatically strips leading and trailing whitespace and `\n` from every line

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `f.read()` loads all remaining characters from the file into a single Python `str`.
- **Option B (Correct):** `f.readlines()` splits the file into a list of line strings, preserving trailing `\n` characters on lines that end with one.
- **Option C (Correct):** Iterating directly over the file object (`for line in f:`) streams one line at a time without loading the entire file into memory at once.
- **Option D (Incorrect):** `f.readlines()` does not strip whitespace or `\n`; you must call `.strip()` manually if you want whitespace removed.

</details>

---

### 6. Question

In the `pathlib` module, what is the purpose of calling `data_path.parent.mkdir(parents=True, exist_ok=True)` before writing a file?

- [ ] **A.** It parses the file at `data_path` into a JSON dictionary and validates its keys
- [ ] **B.** It creates the parent directory (and any missing intermediate directories) without raising an error if the folder already exists
- [ ] **C.** It checks whether `data_path` already exists and deletes it if it is empty
- [ ] **D.** It converts a Windows backslash path into a URL for `requests.get()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `mkdir` operates on filesystem directories only and does not read or parse JSON.
- **Option B (Correct):** `parents=True` creates any missing ancestor directories, and `exist_ok=True` prevents a `FileExistsError` when the target directory already exists.
- **Option C (Incorrect):** `mkdir` creates directories; it never deletes files.
- **Option D (Incorrect):** `mkdir` creates directories on disk rather than constructing HTTP URLs.

</details>

---

### 7. Question

Which JSON-to-Python type mappings are accurate when parsing valid JSON via `json.loads()` or `json.load()`? (Choose all that apply)

- [ ] **A.** JSON `object` (`{...}`) maps to Python `dict`
- [ ] **B.** JSON `array` (`[...]`) maps to Python `tuple`
- [ ] **C.** JSON `true` / `false` map to Python `True` / `False`
- [ ] **D.** JSON `null` maps to Python `None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** JSON objects `{ "key": "value" }` parse into Python `dict` objects.
- **Option B (Incorrect):** JSON arrays `[...]` parse into Python `list` objects, not `tuple` objects.
- **Option C (Correct):** Lowercase JSON booleans `true` and `false` convert to Python's capitalized `True` and `False`.
- **Option D (Correct):** JSON `null` converts to Python `None`.

</details>

---

### 8. Question

What is the exact functional distinction between `json.loads()` and `json.load()` in Python's `json` module?

- [ ] **A.** `json.loads()` writes a JSON string to disk, whereas `json.load()` prints a JSON string to the console
- [ ] **B.** `json.loads()` parses a JSON-formatted string in memory, whereas `json.load()` reads and parses JSON directly from an open file object
- [ ] **C.** `json.loads()` handles nested lists of dictionaries, whereas `json.load()` only supports flat key-value pairs
- [ ] **D.** `json.loads()` requires `indent=2`, whereas `json.load()` forbids indentation

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither `loads` nor `load` writes to disk; `dump` writes to a file and `dumps` returns a string.
- **Option B (Correct):** The `s` in `loads` stands for "string" (Load from String), whereas `load(f)` takes a file-like object and reads + parses it in one step.
- **Option C (Incorrect):** Both functions support arbitrarily nested JSON objects and arrays.
- **Option D (Incorrect):** `indent` is a formatting parameter used for serialization (`dumps` / `dump`), not deserialization (`loads` / `load`).

</details>

---

### 9. Question

Which syntactic rules are strictly enforced by valid JSON even though standard Python syntax is more permissive? (Choose all that apply)

- [ ] **A.** Object keys must be double-quoted strings (`"key"`) rather than single-quoted strings
- [ ] **B.** Booleans must be lowercase (`true` and `false`) rather than `True` and `False`
- [ ] **C.** Trailing commas after the last item in an array or object are forbidden
- [ ] **D.** Inline `#` comments are valid inside JSON objects as long as they appear on their own line

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Standard JSON requires double quotes for all keys and string values; single quotes trigger `JSONDecodeError`.
- **Option B (Correct):** JSON mandates lowercase `true` and `false`, unlike Python's `True` and `False`.
- **Option C (Correct):** Trailing commas are legal in Python lists/dicts but invalid in JSON and cause `JSONDecodeError`.
- **Option D (Incorrect):** Comments (`#` or `//`) are not allowed anywhere in standard JSON.

</details>

---

### 10. Question

What does `file.writelines(lines)` do when writing a list of strings to a file opened in `'w'` mode?

- [ ] **A.** It writes each string in `lines` sequentially and automatically inserts `\n` between every string
- [ ] **B.** It writes each string in `lines` one after another without adding any extra newline characters
- [ ] **C.** It converts a list of dictionaries directly into formatted JSON lines
- [ ] **D.** It prompts the user before overwriting an existing file

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `writelines()` does NOT add newline characters automatically; strings without `\n` are concatenated directly on the same line.
- **Option B (Correct):** `writelines()` writes the strings in the iterable back-to-back as-is, so each entry must include its own trailing `\n` if line breaks are desired.
- **Option C (Incorrect):** `writelines()` expects strings, not dictionaries, and performs no JSON serialization.
- **Option D (Incorrect):** Opening in `'w'` mode silently overwrites any existing file without confirmation.

</details>

---

### 11. Question

Which statements accurately contrast HTTP `GET` and `POST` requests when interacting with web APIs? (Choose all that apply)

- [ ] **A.** `GET` is intended for reading or fetching data, whereas `POST` sends data to create or process a resource
- [ ] **B.** `GET` requests typically pass query parameters in the URL, whereas `POST` requests carry data in the request body
- [ ] **C.** `GET` requests are safe to repeat (idempotent), whereas repeating a `POST` request may create duplicate records or side effects
- [ ] **D.** `GET` requests always return plain text, whereas `POST` requests are the only method capable of returning JSON

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `GET` retrieves resources (e.g., weather forecasts), while `POST` submits data for creation or processing (e.g., submitting a form or calling an LLM API).
- **Option B (Correct):** Query parameters like `?latitude=19.076&longitude=72.877` travel in the URL for `GET`, while `POST` payloads travel in the request body.
- **Option C (Correct):** `GET` is read-only and idempotent, whereas repeated `POST` calls can trigger duplicate creations or charges.
- **Option D (Incorrect):** `GET` endpoints routinely return JSON (such as `https://api.github.com` or Open-Meteo).

</details>

---

### 12. Question

After calling `response = requests.get(url, timeout=10)`, which HTTP status code indicates that your client is sending too many requests and should pause with backoff before retrying?

- [ ] **A.** `200`
- [ ] **B.** `401`
- [ ] **C.** `404`
- [ ] **D.** `429`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `200` means OK (request succeeded).
- **Option B (Incorrect):** `401` means Unauthorized (missing or invalid API key/credentials).
- **Option C (Incorrect):** `404` means Not Found (incorrect endpoint URL or missing resource).
- **Option D (Correct):** `429` means Too Many Requests (rate limited); responsible pipelines wait using exponential backoff before retrying.

</details>

---

### 13. Question

Which practices are non-negotiable rules for protecting API keys and secrets in Python projects? (Choose all that apply)

- [ ] **A.** Store secrets in a `.env` file and load them via `load_dotenv()` and `os.environ.get("MY_API_KEY")`
- [ ] **B.** Add `.env` to `.gitignore` so secrets are never committed to version control
- [ ] **C.** Hardcode API keys inside Python scripts only if the repository is currently private
- [ ] **D.** Revoke and rotate an API key immediately if it is accidentally exposed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Environment variables loaded from `.env` keep credentials out of source code.
- **Option B (Correct):** Adding `.env` to `.gitignore` prevents accidental commits to GitHub or shared repositories.
- **Option C (Incorrect):** Hardcoding secrets in source code is always unsafe—even private repos can be shared, forked, or leaked in git history.
- **Option D (Correct):** Exposed keys must be revoked and rotated immediately rather than hoping nobody noticed.

</details>

---

### 14. Question

In the `requests` library, what does passing `timeout=10` to `requests.get(url, timeout=10)` accomplish?

- [ ] **A.** It instructs the remote server to cache the JSON response for 10 minutes
- [ ] **B.** It sets the maximum wait time of 10 seconds for a response before raising a `Timeout` exception
- [ ] **C.** It retries the HTTP request automatically 10 times on failure
- [ ] **D.** It limits the returned JSON response to 10 top-level keys

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `timeout` is a client-side wait limit in seconds, not a server-side cache directive.
- **Option B (Correct):** `timeout=10` prevents your script from hanging indefinitely by raising `requests.exceptions.Timeout` if the server does not respond within 10 seconds.
- **Option C (Incorrect):** `requests.get` does not automatically retry on `timeout`; retries must be coded explicitly (e.g., a loop with `try/except`).
- **Option D (Incorrect):** `timeout` affects network wait duration, not JSON payload size or key count.

</details>

---

### 15. Question

Which statement accurately explains the difference between `response.text` and `response.json()` on a `requests.Response` object?

- [ ] **A.** `response.text` returns the raw response body as a `str`, whereas `response.json()` parses a JSON response body into Python dicts/lists
- [ ] **B.** `response.text` only works for `POST` requests, whereas `response.json()` only works for `GET` requests
- [ ] **C.** `response.text` returns the HTTP status code, whereas `response.json()` returns the response headers
- [ ] **D.** `response.text` automatically writes the output to a `.txt` file on disk

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `response.text` exposes the raw text string from the HTTP body, while `response.json()` decodes JSON content directly into native Python objects (`dict` or `list`).
- **Option B (Incorrect):** Both attributes/methods work identically on `GET` and `POST` responses.
- **Option C (Incorrect):** The status code is accessed via `response.status_code`, and headers via `response.headers`.
- **Option D (Incorrect):** Neither `.text` nor `.json()` writes files to disk automatically.

</details>

---

### 16. Question

Why do data pipelines separate settings into a `config.json` file on disk rather than hardcoding parameters directly inside the Python fetching script? (Choose all that apply)

- [ ] **A.** It separates what to fetch (configuration) from how to fetch it (code)
- [ ] **B.** It improves reproducibility by allowing the same pipeline to run with updated settings without editing code
- [ ] **C.** It enables auditability when inputs and fetched results are persisted as JSON files
- [ ] **D.** It eliminates the need to install or import the `requests` library

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Storing cities, forecast days, or output paths in `config.json` cleanly decouples configuration from pipeline logic.
- **Option B (Correct):** Teams can swap `config.json` to rerun pipelines reproducibly across environments or experiments.
- **Option C (Correct):** Persisting configs and output JSON snapshots makes it clear what parameters produced each saved output.
- **Option D (Incorrect):** Python still needs `requests` (or another HTTP client) to perform live network calls.

</details>

---

### 17. Question

Which structural pattern represents a "list of dictionaries" versus a "dictionary of lists"?

- [ ] **A.** A list of dictionaries groups multiple structured records (one dict per record), whereas a dictionary of lists groups repeated values under named keys
- [ ] **B.** A list of dictionaries can only hold strings, whereas a dictionary of lists can only hold integers
- [ ] **C.** A list of dictionaries is indexed by key first and integer second, whereas a dictionary of lists is indexed by integer first and key second
- [ ] **D.** Neither structure can be serialized to JSON with `json.dumps()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For example, `products = [{"id": 1, "name": "Laptop"}, {"id": 2, "name": "Mouse"}]` stores individual records in a list, while `team_scores = {"alpha": [88, 92, 79]}` maps a group key to a series of scores.
- **Option B (Incorrect):** Both structures can hold arbitrary mixed data types (strings, numbers, booleans, nested objects).
- **Option C (Incorrect):** A list of dictionaries is indexed by integer position first (`products[0]["name"]`), whereas a dictionary of lists is indexed by string key first (`team_scores["alpha"][1]`).
- **Option D (Incorrect):** Both lists of dicts and dicts of lists serialize cleanly to JSON arrays and objects via `json.dumps()`.

</details>

---

### 18. Question

In `pathlib`, if `file_path = Path("data") / "forecast_results.json"`, which attribute evaluations are accurate? (Choose all that apply)

- [ ] **A.** `file_path.name` evaluates to `"forecast_results.json"`
- [ ] **B.** `file_path.suffix` evaluates to `".json"`
- [ ] **C.** `file_path.parent` evaluates to `Path("data")`
- [ ] **D.** `file_path.exists()` creates the file if it is missing and returns `True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.name` returns the final component (filename including extension).
- **Option B (Correct):** `.suffix` returns the file extension including the leading dot (`".json"`).
- **Option C (Correct):** `.parent` returns the parent directory `Path` object (`Path("data")`).
- **Option D (Incorrect):** `.exists()` only checks disk presence and returns `True` or `False`; it never creates files.

</details>

---

### 19. Question

When serializing Python data containing non-ASCII text (such as Hindi characters or emojis) with `json.dumps()`, which parameter preserves the actual Unicode characters instead of escaping them as `\uXXXX` sequences?

- [ ] **A.** `indent=2`
- [ ] **B.** `ensure_ascii=False`
- [ ] **C.** `sort_keys=True`
- [ ] **D.** `allow_nan=False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `indent=2` controls pretty-printing whitespace and line breaks, not Unicode escaping.
- **Option B (Correct):** By default `ensure_ascii=True` escapes non-ASCII characters; setting `ensure_ascii=False` keeps native Unicode characters intact.
- **Option C (Incorrect):** `sort_keys=True` orders dictionary keys alphabetically.
- **Option D (Incorrect):** `allow_nan=False` forbids `NaN`/`Infinity` float values.

</details>

---

### 20. Question

Why is `json.dump(obj, f)` preferred over manually formatting strings like `"name: Alice, age: 28"` when persisting structured data to disk?

- [ ] **A.** Plain text files cannot be opened with the `with` statement
- [ ] **B.** `json.dump()` writes structured key-value data that `json.load()` can restore cleanly without fragile custom string splitting
- [ ] **C.** `json.dump()` encrypts all strings automatically so API keys can be stored safely inside `.json` files
- [ ] **D.** Plain text files lose their contents after the Python process exits

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Plain text files work normally with `with open(...)`.
- **Option B (Correct):** Storing data in JSON preserves types, nesting, and delimiters natively so `json.load()` reconstructs the structure reliably without ad-hoc parsing code.
- **Option C (Incorrect):** JSON is plain readable text; it provides zero encryption and must never store secrets.
- **Option D (Incorrect):** All disk files—plain text or JSON—persist after the program ends.

</details>

---

### 21. Question

Which practices belong on an API engineering ethics and responsibility checklist? (Choose all that apply)

- [ ] **A.** Respect rate limits by adding delays and implementing backoff on HTTP `429`
- [ ] **B.** Cache responses locally during development to avoid hammering APIs repeatedly while testing
- [ ] **C.** Read Terms of Service because some APIs prohibit commercial usage or redistribution
- [ ] **D.** Request the largest possible dataset on every test run and display raw API stack traces to end users

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Respecting rate limits and backing off on `429` prevents overloading external services or getting banned.
- **Option B (Correct):** Local caching during development avoids redundant network calls.
- **Option C (Correct):** Checking Terms of Service ensures legal and ethical compliance (e.g., non-commercial restrictions).
- **Option D (Incorrect):** Responsible pipelines minimize data fetched to only needed fields and handle errors gracefully without exposing raw API errors to end users.

</details>

---

### 22. Question

What does the HTTP status code `401` tell you when calling an authenticated API endpoint?

- [ ] **A.** The endpoint URL path does not exist on the server
- [ ] **B.** The request succeeded and returned valid JSON
- [ ] **C.** Authentication failed due to a missing, expired, or invalid API key/authorization header
- [ ] **D.** The remote server encountered an internal crash while processing a valid request

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A missing endpoint URL returns `404` (Not Found).
- **Option B (Incorrect):** A successful response returns `200` (OK).
- **Option C (Correct):** `401` (Unauthorized) indicates invalid or missing authentication credentials, so you should verify your API key and headers.
- **Option D (Incorrect):** A server-side crash returns `500` (Internal Server Error).

</details>

---

### 23. Question

Which statement best describes the "Disk → Network → Disk" data pipeline pattern?

- [ ] **A.** Load settings from `config.json`, fetch live data via HTTP API, parse nested JSON, and write output to `results.json`
- [ ] **B.** Read a binary image from disk, compile it into C bytecode, and delete the source folder
- [ ] **C.** Send your local `.env` file over HTTP `GET` parameters to obtain a public API key
- [ ] **D.** Copy a list in memory using `=` and save only the memory address to a `.txt` file

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The end-to-end pipeline reads configuration from disk (`json.load()`), requests data over the network (`requests.get()`), extracts/flattens nested JSON, and persists results back to disk (`json.dump()`).
- **Option B (Incorrect):** Nothing in this pipeline compiles C bytecode or deletes folders.
- **Option C (Incorrect):** Exposing `.env` secrets in URL parameters would be a severe security breach.
- **Option D (Incorrect):** Variables and memory addresses vanish when the process exits and do not constitute a Disk → Network → Disk pipeline.

</details>

---

### 24. Question

In Python slicing `seq[start:stop:step]`, which statements are true? (Choose all that apply)

- [ ] **A.** The element at `start` is included, whereas the element at `stop` is excluded
- [ ] **B.** Negative indices count backward from the end of the sequence, with `-1` referring to the last element
- [ ] **C.** Using `seq[::-1]` reverses the entire sequence using a negative step of `-1`
- [ ] **D.** Slicing works on `list`, `tuple`, `str`, and `dict` equally using integer positions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Python slices are half-open intervals `[start, stop)`, including `start` and stopping just before `stop`.
- **Option B (Correct):** Negative indices index from the tail (`-1` is last, `-2` is second-to-last).
- **Option C (Correct):** Omitting `start` and `stop` with `step=-1` steps backward across the entire sequence, producing a reversed copy.
- **Option D (Incorrect):** Dictionaries are key-mapped, not integer-indexed sequences, so `d[1:3]` raises a `TypeError: unhashable type: 'slice'`.

</details>

---

### 25. Question

Why is flattening a list of nested JSON records (for example, extracting `u["id"]`, `u["name"]`, and `u["address"]["city"]` into a list of flat dictionaries) considered an essential pattern in data engineering?

- [ ] **A.** Because `json.loads()` cannot parse dictionaries that are nested more than one level deep
- [ ] **B.** Because tabular tools like Pandas DataFrames and CSV exporters expect flat, uniform row-and-column records rather than deeply nested trees
- [ ] **C.** Because Python refuses to iterate over lists of dictionaries with a `for` loop
- [ ] **D.** Because flattening automatically converts `None` values into `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `json.loads()` parses arbitrary nesting depths without issue.
- **Option B (Correct):** APIs return nested hierarchies, whereas downstream DataFrames, spreadsheets, and SQL tables require flat column-oriented dictionaries.
- **Option C (Incorrect):** Python iterates cleanly over lists of dictionaries using `for` loops or list comprehensions.
- **Option D (Incorrect):** Flattening selects and reshapes fields; missing-value defaults only occur if explicitly coded (e.g., via `.get(key, 0)`).

</details>

---

### 26. Question

What does `type(f)` return when `f` is opened with `with open("data.txt", "r") as f:` in Python?

- [ ] **A.** `<class 'str'>`
- [ ] **B.** `<class 'list'>`
- [ ] **C.** `<class '_io.TextIOWrapper'>`
- [ ] **D.** `<class 'pathlib.PosixPath'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `<class 'str'>` is the type of `f.read()`, not the file handle `f` itself.
- **Option B (Incorrect):** `<class 'list'>` is the type returned by `f.readlines()`, not `f`.
- **Option C (Correct):** `open()` returns a `_io.TextIOWrapper` stream object that wraps the underlying buffered file handle.
- **Option D (Incorrect):** `pathlib.PosixPath` is returned by `Path(...)`, not `open(...)`.

</details>

---

### 27. Question

Which statements accurately explain why `pathlib.Path` is preferred over hardcoded string paths such as `'C:\\Users\\alice\\data.txt'`? (Choose all that apply)

- [ ] **A.** `Path` objects adapt slash conventions automatically across Windows, macOS, and Linux
- [ ] **B.** The `/` operator cleanly joins directory and filename components (`Path("data") / "scores.txt"`)
- [ ] **C.** Hardcoded user-specific paths fail immediately when shared with teammates or deployed on another machine
- [ ] **D.** `Path("data/scores.txt")` automatically downloads missing files from GitHub

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `pathlib` abstracts OS path separators so the same code works portably across platforms.
- **Option B (Correct):** Overloading `/` on `Path` objects avoids brittle string concatenation and trailing-slash bugs.
- **Option C (Correct):** Absolute machine-specific paths break on other computers with different usernames or OS layouts.
- **Option D (Incorrect):** `pathlib` manages local filesystem paths only and never performs network downloads.

</details>

---

### 28. Question

When building a `safe_api_call()` wrapper, which two failure scenarios should you explicitly guard against in addition to checking `response.status_code == 200`?

- [ ] **A.** HTTP `429` rate limiting (handling with exponential backoff) and `requests.exceptions.Timeout`
- [ ] **B.** `KeyError` on `json.dumps()` and `SyntaxError` on `open()`
- [ ] **C.** `ZeroDivisionError` inside `response.text` and `NameError` inside `Path.mkdir()`
- [ ] **D.** Automatic conversion of `GET` requests into `POST` requests on status `404`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Production API helpers specifically check for `429` rate-limit responses (backing off via `time.sleep(2 ** attempt)`) and catch `requests.exceptions.Timeout` so slow networks do not crash the pipeline.
- **Option B (Incorrect):** `json.dumps()` does not raise `KeyError` and `open()` does not raise `SyntaxError` at runtime on valid syntax.
- **Option C (Incorrect):** Neither `response.text` nor `Path.mkdir()` triggers those exceptions.
- **Option D (Incorrect):** Turning a `404` `GET` into a `POST` is invalid and violates HTTP semantics.

</details>

---

### 29. Question

Why does `Pre-Notes.md` describe JSON as "the universal language of data exchange on the web"?

- [ ] **A.** Because JSON is executable binary machine code that runs directly on CPUs
- [ ] **B.** Because JSON is a lightweight text format that virtually every programming language can generate and parse cleanly
- [ ] **C.** Because JSON can only be created by Python's `json` module and read by JavaScript browsers
- [ ] **D.** Because JSON compresses files smaller than `.zip` archives by removing all keys

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** JSON is human-readable plain text, not binary machine code.
- **Option B (Correct):** Programs written in Python, JavaScript, Java, Go, Rust, etc. can all serialize and deserialize JSON seamlessly across networks.
- **Option C (Incorrect):** JSON is language-agnostic, supported natively or via standard libraries in nearly every language.
- **Option D (Incorrect):** JSON retains all keys explicitly in plain text and is not a binary compression format.

</details>

---

### 30. Question

Which common file-related errors and causes are paired correctly? (Choose all that apply)

- [ ] **A.** `FileNotFoundError` — the file path is misspelled, missing from the working directory, or not yet uploaded
- [ ] **B.** `PermissionError` — the script lacks OS read or write permissions for the target file or folder
- [ ] **C.** Empty file after opening — accidentally opening an existing file with `'w'` instead of `'r'`, wiping its contents
- [ ] **D.** `JSONDecodeError` — calling `with open("data.txt", "r") as f:` on a plain text file containing letters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `FileNotFoundError` occurs when `open(..., "r")` cannot find a file at the specified path.
- **Option B (Correct):** `PermissionError` occurs when OS permissions block read/write access.
- **Option C (Correct):** Opening an existing file in `'w'` mode immediately truncates it to zero bytes before anything is read.
- **Option D (Incorrect):** Opening a plain text file with `open()` does not invoke JSON decoding, so it cannot raise `JSONDecodeError` (it raises `UnsupportedOperation` only if you call `f.read()` in `'w'` mode).

</details>

---

### 31. Question

Which of the following Python expressions will return the last two elements of `nums = [10, 20, 30, 40, 50]` as `[40, 50]`? (Choose all that apply)

- [ ] **A.** `nums[-2:]`
- [ ] **B.** `nums[3:5]`
- [ ] **C.** `nums[3:]`
- [ ] **D.** `nums[-2:-1]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `nums[-2:]` starts at the second-to-last element (`40`) and slices through the end (`[40, 50]`).
- **Option B (Correct):** `nums[3:5]` starts at index 3 (`40`) and stops before index 5 (`[40, 50]`).
- **Option C (Correct):** `nums[3:]` starts at index 3 (`40`) and includes all remaining elements (`[40, 50]`).
- **Option D (Incorrect):** `nums[-2:-1]` stops before index `-1`, returning `[40]` only.

</details>

---

### 32. Question

What is the role of HTTP request headers such as `Authorization: Bearer <key>` when calling a protected API?

- [ ] **A.** To specify how many spaces `json.dumps()` should indent the saved output file
- [ ] **B.** To transmit request metadata, such as authentication credentials, separately from the URL path and body
- [ ] **C.** To force a `POST` request to behave identically to a `GET` request
- [ ] **D.** To automatically create a local `.env` file on the user's hard drive

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `indent` is a local Python `json` serialization option, unrelated to HTTP headers.
- **Option B (Correct):** HTTP headers carry metadata about the request—most commonly authentication tokens (`Authorization`), content types, or user-agent strings.
- **Option C (Incorrect):** Headers do not convert HTTP methods (`POST` vs `GET`).
- **Option D (Incorrect):** Headers travel over the network with the HTTP request and do not create `.env` files.

</details>

---

### 33. Question

Why does `Pre-Notes.md` emphasize that variables in memory disappear when a program ends whereas files on disk survive?

- [ ] **A.** Because Python variables are encrypted and deleted by the CPU after 10 seconds
- [ ] **B.** Because RAM (memory) is volatile to the running process, whereas disk storage provides persistent state across program runs
- [ ] **C.** Because files on disk cannot be modified once written with `'w'` mode
- [ ] **D.** Because JSON objects can only exist on disk and never in Python memory

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Variables live until the process exits or they go out of scope, not on a 10-second encryption timer.
- **Option B (Correct):** File I/O bridges volatile process memory and durable disk storage so logs, datasets, and configs persist after your script finishes.
- **Option C (Incorrect):** Files can be overwritten (`'w'`) or appended (`'a'`) at any time.
- **Option D (Incorrect):** JSON strings and parsed Python dicts/lists exist in memory before being written to disk.

</details>

---

### 34. Question

Which statement accurately describes the four functions in Python's `json` module?

- [ ] **A.** `loads` and `load` convert JSON → Python, whereas `dumps` and `dump` convert Python → JSON
- [ ] **B.** `loads` and `dumps` operate on open file handles, whereas `load` and `dump` operate on strings
- [ ] **C.** `dump` returns a formatted JSON string, whereas `dumps` requires an open file handle
- [ ] **D.** All four functions require the `requests` library to be imported first

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `load`/`loads` deserialize JSON into Python objects; `dump`/`dumps` serialize Python objects into JSON.
- **Option B (Incorrect):** The `s` suffix indicates string operations (`loads`/`dumps`), while `load`/`dump` operate on file objects.
- **Option C (Incorrect):** `dumps()` returns a string; `dump(obj, f)` writes to an open file object `f` and returns `None`.
- **Option D (Incorrect):** `json` is part of Python's standard library and has no dependency on `requests`.

</details>

---

### 35. Question

When reading a large multi-gigabyte log file in Python, which file-reading pattern avoids exhausting system RAM?

- [ ] **A.** Calling `f.read()` and slicing the resulting string
- [ ] **B.** Calling `f.readlines()` and indexing from `0` to `len(lines)`
- [ ] **C.** Iterating directly over the file object with `for line in f:`
- [ ] **D.** Calling `json.load(f)` on the plain text log file

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `f.read()` loads the entire multi-gigabyte file into RAM as one string.
- **Option B (Incorrect):** `f.readlines()` loads every line simultaneously into a giant list in RAM.
- **Option C (Correct):** `for line in f:` streams one line at a time lazily, keeping memory usage tiny regardless of file size.
- **Option D (Incorrect):** `json.load(f)` reads the full stream and fails with `JSONDecodeError` on non-JSON logs.

</details>

---

### 36. Question

```python
response = {
    "city": "Mumbai",
    "main": {"temp": 305.15, "humidity": 78}
}
rain = response['rain']['1h']
```

A teammate runs the code above against a weather API response and hits `KeyError: 'rain'`. How should you rewrite the lookup so it safely evaluates to `0` whenever `'rain'` or `'1h'` is missing?

- [ ] **A.** `rain = response.get('rain', {}).get('1h', 0)`
- [ ] **B.** `rain = response['rain'].get('1h', 0)`
- [ ] **C.** `rain = response.get('rain', 0)['1h']`
- [ ] **D.** `rain = json.loads(response).get('rain', 0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** If `'rain'` is absent, `.get('rain', {})` returns an empty dictionary `{}`, so chaining `.get('1h', 0)` safely returns `0` without raising `KeyError`.
- **Option B (Incorrect):** `response['rain']` still raises `KeyError: 'rain'` before `.get()` is reached.
- **Option C (Incorrect):** If `'rain'` is missing, `.get('rain', 0)` returns integer `0`, and `0['1h']` raises `TypeError: 'int' object is not subscriptable`.
- **Option D (Incorrect):** `response` is already a Python `dict`, so passing it to `json.loads()` raises `TypeError`.

</details>

---

### 37. Question

```python
payload = {'name': 'Riya', 'passed': True}
data = json.loads(payload)
```

Why does running this snippet fail, and which exceptions or errors apply depending on the mistake? (Choose all that apply)

- [ ] **A.** `json.loads(payload)` raises `TypeError` because `payload` is already a Python `dict`, not a `str`
- [ ] **B.** Even if wrapped in single quotes as `"{'name': 'Riya', 'passed': True}"`, `json.loads()` would raise `JSONDecodeError` because JSON requires double quotes and lowercase `true`
- [ ] **C.** `json.loads()` automatically fixes Python `True` into JSON `true` when given a dict
- [ ] **D.** If `import json` was omitted earlier in the script, Python raises `NameError: name 'json' is not defined` before `json.loads()` even runs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `json.loads()` expects a `str`, `bytes`, or `bytearray`, so passing a `dict` directly raises `TypeError`.
- **Option B (Correct):** Single-quoted keys/strings and capitalized `True` violate JSON syntax and trigger `json.JSONDecodeError`.
- **Option C (Incorrect):** `json.loads()` parses strings into Python; it never accepts a `dict` to auto-fix it.
- **Option D (Correct):** Forgetting `import json` produces `NameError` when referencing `json`.

</details>

---

### 38. Question

```python
f = open('results.txt', 'w')
for score in [88, 92, 79]:
    f.write(f"Score: {score}\n")
x = 1 / 0  # Unhandled bug before close()
f.close()
```

What risk occurs in this script when the `ZeroDivisionError` triggers before `f.close()`, and how should it be fixed?

- [ ] **A.** The file handle remains open/locked in an unclosed state (and buffered writes may not flush cleanly); replacing manual `open`/`close` with `with open('results.txt', 'w') as f:` guarantees automatic closing even when the error occurs
- [ ] **B.** Python automatically deletes `results.txt` from disk whenever `f.close()` is skipped
- [ ] **C.** Switching `'w'` to `'r'` allows `f.write()` to succeed without needing `f.close()`
- [ ] **D.** Placing `f.close()` inside the `for` loop ensures all three scores are written safely

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** An exception prior to `f.close()` skips closing the handle; using a `with` context manager guarantees the file is flushed and closed cleanly during stack unwinding.
- **Option B (Incorrect):** Python does not delete the file on unhandled exceptions; it leaves the handle unclosed until garbage collection or process termination.
- **Option C (Incorrect):** Calling `f.write()` on a file opened in `'r'` mode raises `io.UnsupportedOperation: not writable`.
- **Option D (Incorrect):** Closing the file on iteration 1 causes `ValueError: I/O operation on closed file` on iteration 2.

</details>

---

### 39. Question

```python
with open("data.txt", "w") as f:
    content = f.read()
```

A student intending to inspect `data.txt` accidentally runs the code above, then immediately runs `with open("data.txt", "r") as f: print(repr(f.read()))`. What happens in both steps? (Choose all that apply)

- [ ] **A.** The first `with` block opens `data.txt` in `'w'` mode, immediately erasing its prior contents on disk
- [ ] **B.** Calling `f.read()` inside the `'w'` block raises `io.UnsupportedOperation: not readable`
- [ ] **C.** The subsequent read in `'r'` mode prints `''` (an empty string) because the file was wiped when opened in `'w'` mode
- [ ] **D.** Because `f.read()` raised an error, Python restores the original contents of `data.txt` automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Merely opening an existing file with mode `'w'` truncates it to 0 bytes before any method is called on `f`.
- **Option B (Correct):** A file opened in `'w'` (write-only) mode does not permit `.read()`, raising `io.UnsupportedOperation`.
- **Option C (Correct):** Once truncated, reading the file afterward in `'r'` mode returns `''`.
- **Option D (Incorrect):** Python does not roll back file truncation when an exception occurs inside the `with` block.

</details>

---

### 40. Question

```python
rows = ["name,score", "Riya,91", "Bob,88"]
with open("scores.csv", "w") as f:
    f.writelines(rows)
```

When a data analyst opens `scores.csv`, why do all three entries appear smashed together on a single line (`name,scoreRiya,91Bob,88`)?

- [ ] **A.** Because `.csv` files must be written with `json.dump()` instead of `writelines()`
- [ ] **B.** Because `f.writelines()` does not insert newline characters automatically, and none of the strings in `rows` end with `\n`
- [ ] **C.** Because `'w'` mode strips `\n` characters before saving to disk
- [ ] **D.** Because `f.writelines()` only inserts line breaks when opened in `'a'` mode

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** CSV files are plain text files, not JSON files.
- **Option B (Correct):** `writelines()` writes strings consecutively with no separator; each row must explicitly end with `\n` (e.g., `"name,score\n"`).
- **Option C (Incorrect):** `'w'` mode preserves any `\n` characters included in the strings.
- **Option D (Incorrect):** `'a'` mode also requires explicit `\n` characters when calling `write()` or `writelines()`.

</details>

---

### 41. Question

You want to pull Section B students (roll numbers 61 through 120, which correspond to 0-based list indices `60` through `119`) from a combined `all_students` list sorted by roll number starting at 1. Which slice extracts Section B accurately?

- [ ] **A.** `all_students[61:120]`
- [ ] **B.** `all_students[60:120]`
- [ ] **C.** `all_students[60:119]`
- [ ] **D.** `all_students[59:120]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Index `61` starts at roll number 62 (skipping roll 61), and `120` stops at index 119.
- **Option B (Correct):** Since `stop` is exclusive, `all_students[60:120]` includes indices `60, 61, ..., 119` (exactly 60 students: roll numbers 61 to 120).
- **Option C (Incorrect):** Stopping at `119` excludes index `119` (roll number 120).
- **Option D (Incorrect):** Starting at `59` wrongly includes roll number 60 from Section A.

</details>

---

### 42. Question

```python
with open("run_log.txt", "a") as f:
    f.write("Run 1 completed\n")

with open("run_log.txt", "a") as f:
    f.write("Run 2 completed\n")

with open("run_log.txt", "r") as f:
    lines = f.readlines()
```

Assuming `run_log.txt` did not exist before this code ran, what is `len(lines)` at the end? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2`

#### Explanations:
1. The first `'a'` block creates `run_log.txt` (since append mode creates a file if absent) and writes `"Run 1 completed\n"`.
2. The second `'a'` block appends `"Run 2 completed\n"` to the end without overwriting line 1.
3. Reading with `f.readlines()` returns `["Run 1 completed\n", "Run 2 completed\n"]`, which has length `2`.

</details>

---

### 43. Question

A developer mistakenly pushes a `.env` file containing `OPENAI_API_KEY=sk-live-9988` to a public GitHub repository, notices 2 minutes later, and deletes `.env` in a second commit. Why is the key STILL compromised, and what actions are mandatory? (Choose all that apply)

- [ ] **A.** Git commit history retains the `.env` file in earlier commits, and automated bots continuously scrape public commits
- [ ] **B.** The developer must immediately revoke and rotate the exposed API key in the provider dashboard
- [ ] **C.** The developer should add `.env` to `.gitignore` so future commits do not track local secret files
- [ ] **D.** Deleting `.env` in a follow-up commit permanently erases all traces of the key from GitHub's commit history

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Git stores every historical snapshot, and public commit feeds are monitored by secret-scanning bots within seconds.
- **Option B (Correct):** As stated in `Pre-Notes.md`, any exposed key must be revoked and rotated immediately.
- **Option C (Correct):** Adding `.env` to `.gitignore` prevents future accidental tracking.
- **Option D (Incorrect):** A normal delete commit leaves the secret readable in the previous commit.

</details>

---

### 44. Question

```python
import requests

response = requests.get("https://api.example.com/items", timeout=10)
data = response.json()
```

Why is calling `response.json()` unconditionally without checking `response.status_code` risky in production code?

- [ ] **A.** If the server returns `404` HTML or `500` plain text, `response.json()` raises `requests.exceptions.JSONDecodeError` (or `ValueError`) instead of handling the failure cleanly
- [ ] **B.** `response.json()` converts `status_code` from `200` to `404` automatically
- [ ] **C.** `response.json()` sends a second `POST` request to the server
- [ ] **D.** `response.json()` only works when `timeout` is omitted

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Error responses (e.g., `404` web pages or `502` gateway errors) frequently return HTML or plain text rather than JSON, causing `response.json()` to crash unless `response.status_code == 200` is verified first.
- **Option B (Incorrect):** Calling `.json()` never alters `.status_code`.
- **Option C (Incorrect):** `.json()` parses the already-received response body locally.
- **Option D (Incorrect):** `.json()` works regardless of whether `timeout` was passed.

</details>

---

### 45. Question

```python
tags_set = {"python", "json", "api"}
first_tag = tags_set[0]
```

What happens when a developer runs this snippet to inspect the first tag in `tags_set`?

- [ ] **A.** It returns `"python"` because Python preserves insertion order in sets
- [ ] **B.** It raises `TypeError: 'set' object is not subscriptable` because sets are unordered and do not support indexing
- [ ] **C.** It returns `"api"` because sets sort strings alphabetically before indexing
- [ ] **D.** It returns a `set` slice `{"python"}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sets do not preserve positional order and cannot be indexed with `[0]`.
- **Option B (Correct):** As warned in `Notes.md` and `video_summary.md`, sets are hash-backed and not subscriptable; convert to a `list` (`list(tags_set)[0]`) or use a `list`/`tuple` if positional access is required.
- **Option C (Incorrect):** Sets do not sort elements or support `[0]`.
- **Option D (Incorrect):** Subscripting a set raises `TypeError`.

</details>

---

### 46. Question

```python
from pathlib import Path

out_file = Path("reports") / "2026" / "summary.json"
out_file.parent.mkdir(parents=True, exist_ok=True)
```

Which statements describe the effect of executing these lines? (Choose all that apply)

- [ ] **A.** `out_file.parent` resolves to `Path("reports/2026")` (or `reports\2026` on Windows)
- [ ] **B.** Both `reports` and `reports/2026` directories are created if they do not already exist
- [ ] **C.** An empty `summary.json` file is created automatically inside `reports/2026`
- [ ] **D.** Re-running the same code when `reports/2026` already exists succeeds without raising `FileExistsError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `.parent` strips the final component (`summary.json`), yielding the parent directory `reports/2026`.
- **Option B (Correct):** `parents=True` creates all missing parent folders in the path (`reports` and `2026`).
- **Option C (Incorrect):** `mkdir()` only creates directories; `summary.json` is not created until you open it with `'w'` or `'a'`.
- **Option D (Correct):** `exist_ok=True` suppresses `FileExistsError` when the directory already exists.

</details>

---

### 47. Question

```python
import json

raw = '{"city": "Delhi", "aqi": 185, "alerts": ["dust", "smog"], "sensor_ok": true, "notes": null}'
parsed = json.loads(raw)
```

Which expressions evaluate correctly on `parsed`? (Choose all that apply)

- [ ] **A.** `parsed["alerts"][-1]` evaluates to `"smog"`
- [ ] **B.** `type(parsed["sensor_ok"])` is `bool` with value `True`
- [ ] **C.** `parsed["notes"] is None` evaluates to `True`
- [ ] **D.** `type(parsed["aqi"])` is `str` because it came from a JSON string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `parsed["alerts"]` is `["dust", "smog"]`, and index `-1` selects `"smog"`.
- **Option B (Correct):** JSON `true` parses to Python `True` (`bool`).
- **Option C (Correct):** JSON `null` parses to Python `None`.
- **Option D (Incorrect):** Unquoted JSON numbers like `185` parse into Python `int`, not `str`.

</details>

---

### 48. Question

During development, you are testing a weather data pipeline that loops over 20 cities and calls an external API with a strict rate limit of 30 requests per minute. Which development practices are recommended? (Choose all that apply)

- [ ] **A.** Save a sample API JSON response locally and develop parsing/flattening logic against the cached file
- [ ] **B.** Add a small delay or exponential backoff when `response.status_code == 429` is returned
- [ ] **C.** Request only the fields needed (such as `daily=temperature_2m_max`) rather than requesting every unused metric
- [ ] **D.** Run the live 20-city loop inside an infinite `while True:` loop without `time.sleep()` to benchmark server speed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Caching responses during development avoids hammering APIs while iterating on parsing logic.
- **Option B (Correct):** Respecting rate limits and backing off on `429` protects your access and the provider's infrastructure.
- **Option C (Correct):** Minimizing fetched data reduces bandwidth, latency, and quota usage.
- **Option D (Incorrect):** Hammering an API in an unthrottled infinite loop violates API ethics and triggers `429` bans.

</details>

---

### 49. Question

```python
config = {
    "cities": ["Mumbai", "Delhi"],
    "settings": {"forecast_days": 7, "units": "celsius"}
}
```

You pass `config` directly to `requests.get("https://api.open-meteo.com/v1/forecast", params=..., timeout=10)` to fetch `Mumbai`'s forecast. Which expression extracts `"Mumbai"` and `7` from `config`?

- [ ] **A.** `config["cities"][0]` and `config["settings"]["forecast_days"]`
- [ ] **B.** `config["cities"]["Mumbai"]` and `config["settings"][0]`
- [ ] **C.** `config[0]["cities"]` and `config[1]["forecast_days"]`
- [ ] **D.** `config.get("cities").get(0)` and `config["settings"].forecast_days`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `config["cities"]` is a `list` indexed with `[0]` (`"Mumbai"`), and `config["settings"]` is a `dict` keyed with `["forecast_days"]` (`7`).
- **Option B (Incorrect):** A `list` cannot be indexed with string `"Mumbai"`, and a `dict` has no integer key `0`.
- **Option C (Incorrect):** `config` is a `dict`, so integer indexing `config[0]` raises `KeyError`.
- **Option D (Incorrect):** Lists do not have a `.get()` method, and dictionaries do not expose keys as attributes (`.forecast_days`).

</details>

---

### 50. Question

```python
users = [
    {"id": 1, "name": "Alice", "address": {"city": "Mumbai"}},
    {"id": 2, "name": "Bob",   "address": {"city": "Delhi"}},
    {"id": 3, "name": "Charlie", "address": {"city": "Bangalore"}}
]
flat_users = [
    {"id": u["id"], "name": u["name"], "city": u["address"]["city"]}
    for u in users
]
```

What does `flat_users[-1]["city"]` evaluate to after running this comprehension?

- [ ] **A.** `"Mumbai"`
- [ ] **B.** `"Delhi"`
- [ ] **C.** `"Bangalore"`
- [ ] **D.** `KeyError: 'city'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `"Mumbai"` is in `flat_users[0]["city"]`.
- **Option B (Incorrect):** `"Delhi"` is in `flat_users[1]["city"]`.
- **Option C (Correct):** `flat_users[-1]` selects the last flattened dictionary (`Charlie`), whose `"city"` key holds `"Bangalore"`.
- **Option D (Incorrect):** The comprehension explicitly creates the `"city"` key in every flattened dictionary.

</details>

---

### 51. Question

```python
with open("data.txt", "r") as f:
    first_read = f.read()
    second_read = f.read()
```

After reading a non-empty file with `first_read = f.read()`, what do `second_read` and `type(second_read)` equal?

- [ ] **A.** `second_read` equals `""` (empty string) and `type(second_read)` is `<class 'str'>`
- [ ] **B.** `second_read` repeats the full file content and `type(second_read)` is `<class 'str'>`
- [ ] **C.** `second_read` equals `None` and `type(second_read)` is `<class 'NoneType'>`
- [ ] **D.** Calling `f.read()` a second time raises `EOFError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The first `f.read()` advances the file cursor to the end of the file; calling `f.read()` again at EOF returns an empty string `""` of type `<class 'str'>` (as demonstrated in `python_basics_6.ipynb` Cell 35 & 38).
- **Option B (Incorrect):** File handles do not rewind automatically between `.read()` calls.
- **Option C (Incorrect):** `.read()` always returns a `str`, never `None`.
- **Option D (Incorrect):** `.read()` signals end-of-file by returning `""`, not by raising `EOFError`.

</details>

---

### 52. Question

```python
import time
import requests

def safe_api_call(url, params=None, retries=3):
    for attempt in range(retries):
        try:
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 429:
                time.sleep(2 ** attempt)
            else:
                return None
        except requests.exceptions.Timeout:
            time.sleep(2)
    return None
```

What happens when the server responds with HTTP `404` on `attempt == 0`?

- [ ] **A.** The function sleeps for `1` second and retries up to `3` times
- [ ] **B.** The function immediately returns `None` without retrying because `404` hits the `else` branch
- [ ] **C.** The function catches `requests.exceptions.Timeout` and sleeps for `2` seconds
- [ ] **D.** The function raises `KeyError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Exponential backoff (`time.sleep(2 ** attempt)`) only triggers for status `429`.
- **Option B (Correct):** Status `404` is neither `200` nor `429`, so execution enters `else: return None` immediately—appropriate because retrying a wrong URL will not fix a `404`.
- **Option C (Incorrect):** A `404` response is a completed HTTP response, not a `Timeout` exception.
- **Option D (Incorrect):** No dictionary key lookup occurs on a `404`.

</details>

---

### 53. Question

In the same `safe_api_call(url, retries=3)` function above, which outcomes will trigger a retry on the next loop iteration? (Choose all that apply)

- [ ] **A.** Receiving HTTP status code `429` on `attempt = 0`
- [ ] **B.** Raising `requests.exceptions.Timeout` on `attempt = 1`
- [ ] **C.** Receiving HTTP status code `401` on `attempt = 0`
- [ ] **D.** Receiving HTTP status code `200` on `attempt = 0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** On `429`, the function sleeps `2 ** attempt` seconds and continues to the next `attempt`.
- **Option B (Correct):** On `Timeout`, the `except` block sleeps `2` seconds and continues to the next `attempt`.
- **Option C (Incorrect):** `401` falls into `else: return None` and exits the function immediately.
- **Option D (Incorrect):** `200` returns `response.json()` immediately without needing further retries.

</details>

---

### 54. Question

```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("MY_API_KEY")
```

If the `.env` file is missing or `MY_API_KEY` is not defined inside it, what is the value of `api_key`?

- [ ] **A.** Python raises `KeyError: 'MY_API_KEY'`
- [ ] **B.** `None`
- [ ] **C.** `"your_key_here"`
- [ ] **D.** `FileNotFoundError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `os.environ["MY_API_KEY"]` raises `KeyError`, whereas `.get("MY_API_KEY")` safely returns `None` by default.
- **Option B (Correct):** `os.environ.get(...)` uses dictionary `.get()` semantics, returning `None` when the key is absent, and `load_dotenv()` silently returns `False` without crashing if `.env` is missing.
- **Option C (Incorrect):** `"your_key_here"` is only returned if present in `.env` or passed as a default argument to `.get()`.
- **Option D (Incorrect):** `load_dotenv()` does not raise `FileNotFoundError` when `.env` is absent.

</details>

---

### 55. Question

```python
from pathlib import Path

Path("data").mkdir(exist_ok=True)
file_path = Path("data") / "scores.txt"
print(file_path.exists())
```

If the `"data"` folder was just created empty, what does `print(file_path.exists())` output?

- [ ] **A.** `True`
- [ ] **B.** `False`
- [ ] **C.** `None`
- [ ] **D.** `FileNotFoundError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Path("data") / "scores.txt"` only constructs a path object in memory; it does not create `scores.txt` on disk.
- **Option B (Correct):** Because `scores.txt` has not been created yet inside `"data"`, `.exists()` returns `False` (as seen in `python_basics_6.ipynb` Cell 52).
- **Option C (Incorrect):** `.exists()` always returns a `bool` (`True` or `False`).
- **Option D (Incorrect):** Checking `.exists()` never raises `FileNotFoundError`.

</details>

---

### 56. Question

```python
# config.json on disk:
# {
#   "model_name": "RandomForest",
#   "epochs": 50,
# }
with open("config.json", "r") as f:
    cfg = json.load(f)
```

Why does loading `config.json` fail when a developer adds a `#` comment or leaves a trailing comma after `50,`?

- [ ] **A.** Because `with open("config.json", "r")` cannot read files larger than 2 lines
- [ ] **B.** Because strict JSON forbids both comments and trailing commas, causing `json.load(f)` to raise `JSONDecodeError`
- [ ] **C.** Because `json.load(f)` requires keys to be unquoted identifiers
- [ ] **D.** Because `epochs` must be quoted as `"50"` in JSON

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** File size has nothing to do with syntax errors.
- **Option B (Correct):** Standard JSON disallows `#` comments and trailing commas; either causes `json.JSONDecodeError`.
- **Option C (Incorrect):** JSON keys must always be double-quoted strings.
- **Option D (Incorrect):** Numeric values like `50` are valid unquoted numbers in JSON.

</details>

---

### 57. Question

```python
scores_a = [88, 92, 79]
scores_b = scores_a
scores_b.append(95)
scores_c = scores_a[:]
scores_c.append(100)
```

Which statements accurately reflect the contents of `scores_a`, `scores_b`, and `scores_c` after execution? (Choose all that apply)

- [ ] **A.** `scores_a` is `[88, 92, 79, 95]`
- [ ] **B.** `scores_b` is `[88, 92, 79, 95]`
- [ ] **C.** `scores_c` is `[88, 92, 79, 95, 100]`
- [ ] **D.** `scores_a` is `[88, 92, 79, 95, 100]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `scores_b = scores_a` aliases the same list, so `scores_b.append(95)` mutates `scores_a` as well. `scores_c = scores_a[:]` then copies the 4-element list, so appending `100` to `scores_c` does not affect `scores_a`.
- **Option B (Correct):** `scores_b` points to the same list as `scores_a`, so both equal `[88, 92, 79, 95]`.
- **Option C (Correct):** `scores_c` copied the 4 elements `[88, 92, 79, 95]` and appended `100`, becoming `[88, 92, 79, 95, 100]`.
- **Option D (Incorrect):** `scores_c` is an independent slice copy, so `scores_c.append(100)` does not modify `scores_a`.

</details>

---

### 58. Question

```python
import json

student_str = '{"student": "Riya", "grades": {"math": 88, "science": 92, "english": 79}, "rank": 3}'
data = json.loads(student_str)
avg = sum(data["grades"].values()) / len(data["grades"])
```

What is the value of `round(avg, 2)`? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `86.33`

#### Explanations:
1. `json.loads(student_str)` parses `"grades"` into `{"math": 88, "science": 92, "english": 79}`.
2. Sum of grades = `88 + 92 + 79 = 259`.
3. Count of subjects = `len(data["grades"]) = 3`.
4. Average = `259 / 3 = 86.3333...`, which rounds to `86.33`.

</details>

---

### 59. Question

```python
import json

records = [{"city": "Mumbai", "temp_c": 32.0}, {"city": "Delhi", "temp_c": 29.5}]
s_compact = json.dumps(records)
s_pretty = json.dumps(records, indent=2)
```

How do `s_compact` and `s_pretty` differ when written to a log or configuration file?

- [ ] **A.** `s_compact` is a single-line JSON string optimized for minimal size in APIs/logs, whereas `s_pretty` adds newlines and 2-space indentation for human readability
- [ ] **B.** `s_compact` returns a `list` of dictionaries, whereas `s_pretty` returns a `str`
- [ ] **C.** `s_pretty` strips out keys with float values like `29.5`
- [ ] **D.** `s_compact` cannot be parsed back with `json.loads()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As summarized in `Pre-Notes.md`, omitting `indent` produces compact single-line JSON (best for APIs/logs), while `indent=2` formats multi-line indented JSON for human-edited configs.
- **Option B (Incorrect):** Both `s_compact` and `s_pretty` return Python `str` objects.
- **Option C (Incorrect):** `indent=2` changes whitespace formatting only, never data values.
- **Option D (Incorrect):** Both compact and indented JSON parse back identically via `json.loads()`.

</details>

---

### 60. Question

```python
with open("notes.txt", "r") as f:
    for line in f:
        print(line.strip())
```

Why is calling `line.strip()` inside `for line in f:` standard practice when printing lines from a text file?

- [ ] **A.** Because `for line in f:` yields each line with its trailing `\n`, and `print()` adds another `\n` by default—resulting in unwanted blank lines without `.strip()`
- [ ] **B.** Because `for line in f:` returns byte arrays that must be converted to strings by `.strip()`
- [ ] **C.** Because `.strip()` automatically splits comma-separated values into a list
- [ ] **D.** Because omitting `.strip()` raises `IndentationError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each line yielded by iterating over a file keeps its trailing `\n`. Since `print()` already appends a newline, `.strip()` removes the trailing `\n` (and surrounding whitespace) to prevent double-spaced output.
- **Option B (Incorrect):** Files opened in `'r'` text mode already yield `str` objects.
- **Option C (Incorrect):** `.split(",")` splits on commas; `.strip()` only trims leading/trailing whitespace.
- **Option D (Incorrect):** Omitting `.strip()` never causes `IndentationError`.

</details>

---

### 61. Question

You call an external weather API and receive HTTP status `500` (Internal Server Error). Which response strategies are appropriate? (Choose all that apply)

- [ ] **A.** Retry after a short delay (using bounded retries), since transient server errors may recover
- [ ] **B.** Log the error internally and report persistent `500` failures to the API provider if the outage continues
- [ ] **C.** Show a graceful message to end users rather than exposing raw API stack traces or internal payloads
- [ ] **D.** Immediately call `response.json()` assuming the weather forecast data is still valid

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Pre-Notes.md` notes that `500` indicates a server-side error where retrying (with limits) is reasonable.
- **Option B (Correct):** Logging and reporting ongoing `500` errors to the API provider helps diagnose upstream issues.
- **Option C (Correct):** Ethical error handling avoids showing raw API error internals to end users.
- **Option D (Incorrect):** A `500` response body is typically an error page or error message, not the expected forecast payload.

</details>

---

### 62. Question

```python
import requests

resp = requests.post(
    "https://api.example.com/orders",
    json={"item": "laptop", "qty": 1},
    headers={"Authorization": "Bearer token123"},
    timeout=10,
)
```

Why is `POST` used here instead of `GET`, and where does `{"item": "laptop", "qty": 1}` travel?

- [ ] **A.** `POST` sends data to create/process a new order on the server, and the JSON payload travels in the HTTP request body rather than the URL query string
- [ ] **B.** `POST` is used because `GET` requests do not accept `timeout=10`
- [ ] **C.** `POST` is idempotent so repeating this call 5 times guarantees only 1 order is created
- [ ] **D.** The JSON payload is appended onto the `Authorization` header

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Creating a new order mutates server state, so `POST` is appropriate and transmits the JSON payload in the request body.
- **Option B (Incorrect):** Both `requests.get()` and `requests.post()` accept `timeout=10`.
- **Option C (Incorrect):** `POST` is not idempotent; repeating it 5 times can create 5 duplicate orders.
- **Option D (Incorrect):** The `json=` argument is serialized into the request body, separate from `headers`.

</details>

---

### 63. Question

```python
from pathlib import Path

p = Path("sessions") / "1" / "data" / "products.csv"
```

Which statements about `p` are true? (Choose all that apply)

- [ ] **A.** `p.name` is `"products.csv"`
- [ ] **B.** `p.suffix` is `".csv"`
- [ ] **C.** `p.parent.name` is `"data"`
- [ ] **D.** `p.exists()` raises `FileNotFoundError` if `"sessions"` does not exist on disk

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `p.name` returns the filename `"products.csv"`.
- **Option B (Correct):** `p.suffix` returns the extension `".csv"`.
- **Option C (Correct):** `p.parent` is `Path("sessions/1/data")`, whose `.name` is `"data"`.
- **Option D (Incorrect):** `.exists()` safely returns `False` when any parent folder or the file itself does not exist.

</details>

---

### 64. Question

A student runs `with open("missing_file.txt", "r") as f:` in a notebook and immediately encounters `FileNotFoundError`. According to `Notes.md` and `video_summary.md`, what is the most likely root cause?

- [ ] **A.** The `with` statement only works with `'w'` mode, never `'r'` mode
- [ ] **B.** The file was not uploaded to the current working directory, or the relative path passed to `open()` does not match its actual location
- [ ] **C.** Python requires `import pathlib` before `open()` can read `.txt` files
- [ ] **D.** `"missing_file.txt"` contains invalid JSON syntax

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `with open(...)` works with all modes (`'r'`, `'w'`, `'a'`, etc.).
- **Option B (Correct):** Both `Notes.md` and `video_summary.md` highlight that `FileNotFoundError` almost always means the file isn't in the expected working directory or the path string has a mismatch—verify with `Path.exists()`.
- **Option C (Incorrect):** `open()` is built-in and does not require `pathlib`.
- **Option D (Incorrect):** `open()` does not inspect or parse JSON contents.

</details>

---

### 65. Question

```python
weather = {
    "city": "Mumbai",
    "weather": [{"main": "Clouds", "description": "scattered clouds"}],
    "main": {"temp": 305.15, "humidity": 78}
}
```

Which Python expression correctly extracts `"scattered clouds"` and converts `"temp"` from Kelvin to Celsius (`32.0`)?

- [ ] **A.** `weather["weather"][0]["description"]` and `weather["main"]["temp"] - 273.15`
- [ ] **B.** `weather["weather"]["description"][0]` and `weather["main"][0] - 273.15`
- [ ] **C.** `weather[0]["description"]` and `weather["temp"] - 273.15`
- [ ] **D.** `weather["weather"][1]["description"]` and `weather["main"]["temp"] + 273.15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `weather["weather"]` is a 1-element list, so `[0]["description"]` retrieves `"scattered clouds"`, and `305.15 - 273.15 = 32.0` °C.
- **Option B (Incorrect):** `weather["weather"]` is a list, so string indexing `["description"]` raises `TypeError`.
- **Option C (Incorrect):** `weather` is a dictionary without key `0` or top-level key `"temp"`.
- **Option D (Incorrect):** Index `[1]` is out of range for a 1-element list, and Kelvin to Celsius subtracts `273.15` rather than adding.

</details>

---

### 66. Question

```python
catalog = [
    {"id": 1, "name": "Laptop", "price": 65000},
    {"id": 2, "name": "Mouse",  "price": 899},
]
path = Path("data") / "catalog.json"
path.parent.mkdir(exist_ok=True)
with open(path, "w") as f:
    json.dump(catalog, f, indent=2)
with open(path, "r") as f:
    restored = json.load(f)
```

What does `type(restored)` and `restored[1]["price"]` evaluate to after this round-trip?

- [ ] **A.** `<class 'list'>` and `899`
- [ ] **B.** `<class 'dict'>` and `"899"`
- [ ] **C.** `<class 'str'>` and `899`
- [ ] **D.** `<class 'tuple'>` and `65000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `catalog` is serialized as a JSON array of objects and restored by `json.load()` back to a Python `list` of `dict`s, preserving `899` as an `int`.
- **Option B (Incorrect):** Top-level `catalog` is a `list`, and `899` remains an `int`, not a `str`.
- **Option C (Incorrect):** `json.load()` parses into Python objects (`list`), not a `str`.
- **Option D (Incorrect):** JSON arrays parse into `list`, not `tuple`, and index `1` is `"Mouse"` (`899`).

</details>

---

### 67. Question

Which scenario accurately illustrates why you should use `os.environ.get("API_KEY")` instead of committing `api_key = "sk-12345"` inside a notebook?

- [ ] **A.** Notebooks shared via GitHub, email, or LMS platforms expose hardcoded strings to anyone who views the `.ipynb` file, whereas environment variables keep secrets outside code
- [ ] **B.** `requests.get()` refuses to send headers unless the key comes from `os.environ`
- [ ] **C.** `os.environ.get()` automatically refreshes expired API keys with the provider
- [ ] **D.** Hardcoded string variables cannot be used inside f-strings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.ipynb` files are plain JSON text files; any hardcoded secret inside a cell is stored visibly in the repository or shared file, whereas `.env` + `os.environ.get()` isolates credentials locally.
- **Option B (Incorrect):** `requests` accepts any string in headers, which is why developers must enforce secret discipline themselves.
- **Option C (Incorrect):** `os.environ.get()` only reads local environment variables.
- **Option D (Incorrect):** Hardcoded strings work syntactically in f-strings, which makes leaking them easy if you aren't careful.

</details>

---

### 68. Question

In `Pre-Notes.md`, what three benefits are gained from structuring an end-to-end `config.json → API → results.json` pipeline? (Choose all that apply)

- [ ] **A.** Reproducibility — rerunning the exact pipeline cleanly with a new config
- [ ] **B.** Auditability — saved JSON outputs document what was fetched and when
- [ ] **C.** Separation — separating configuration (what to fetch) from code (how to fetch)
- [ ] **D.** Zero network dependency — the API call runs offline without internet access

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Reproducibility is explicitly listed as a core benefit of config-driven pipelines.
- **Option B (Correct):** Saving JSON files provides an auditable trail of fetched data.
- **Option C (Correct):** Decoupling config from code makes pipelines modular and maintainable.
- **Option D (Incorrect):** Fetching live data from an HTTP API still requires network connectivity unless using a local cache.

</details>

---

### 69. Question

```python
with open("data/scores.csv", "w") as f:
    f.writelines(["name,score\n", "Riya,91\n", "Bob,88\n"])

with open("data/scores.csv", "a") as f:
    f.write("Ananya,95\n")

with open("data/scores.csv", "r") as f:
    rows = f.readlines()
```

What is `rows[-1]` after executing all three blocks?

- [ ] **A.** `"Ananya,95\n"`
- [ ] **B.** `"Ananya,95"`
- [ ] **C.** `"Bob,88\n"`
- [ ] **D.** `["Ananya,95\n"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The `'a'` block appends `"Ananya,95\n"` at the end, and `f.readlines()` keeps the trailing `\n` on each line string.
- **Option B (Incorrect):** `readlines()` does not strip `\n`.
- **Option C (Incorrect):** `"Bob,88\n"` is `rows[-2]`, not `rows[-1]`.
- **Option D (Incorrect):** Indexing `rows[-1]` returns the string element itself, not a 1-element list.

</details>

---

### 70. Question

When building a pipeline that writes output to `config["output_path"]` (such as `"data/forecast_results.json"`), which defensive check prevents `FileNotFoundError` before opening the file in `'w'` mode?

- [ ] **A.** Ensuring the parent directory exists via `Path(config["output_path"]).parent.mkdir(parents=True, exist_ok=True)`
- [ ] **B.** Calling `f.readlines()` before opening in `'w'` mode
- [ ] **C.** Setting `timeout=10` inside `open()`
- [ ] **D.** Passing `indent=2` to `open()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** While `'w'` mode creates a missing *file*, it raises `FileNotFoundError` if the parent *directory* (e.g., `data/`) does not exist yet—creating the parent directory first prevents this crash.
- **Option B (Incorrect):** `f.readlines()` requires an already-open readable file handle.
- **Option C (Incorrect):** `open()` has no `timeout` parameter.
- **Option D (Incorrect):** `indent` is a `json.dump()` parameter, not an `open()` parameter.

</details>

---

### 71. Question

```python
# From python_basics_6.ipynb (Cells 21-22)
word = "python"
print(word[0])
print(word[1:4])
print(word[-2:])
print(word[-2::-1])
```

What are the four exact lines printed by this notebook sequence?

- [ ] **A.** `p`, `yth`, `on`, `ohtyp`
- [ ] **B.** `p`, `pyt`, `ho`, `nohtyp`
- [ ] **C.** `p`, `ytho`, `on`, `htyp`
- [ ] **D.** `p`, `yth`, `n`, `ohty`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `word[0]` is `'p'`; `word[1:4]` is `'yth'`; `word[-2:]` is `'on'`; `word[-2::-1]` starts at index `-2` (`'o'`) and steps backward by `-1` to index `0` (`'p'`), producing `'ohtyp'`.
- **Option B (Incorrect):** `word[1:4]` starts at index 1 (`'y'`), not 0, and `word[-2::-1]` skips `'n'`.
- **Option C (Incorrect):** `word[1:4]` stops before index 4 (`'o'` is excluded).
- **Option D (Incorrect):** `word[-2:]` includes two characters (`'on'`), and `word[-2::-1]` includes `'p'` at index 0.

</details>

---

### 72. Question

```python
# From python_basics_6.ipynb (Cells 24-27)
products = [
    {"id": 1, "name": "Laptop", "price": 65000, "tags": ["tech", "sale"]},
    {"id": 2, "name": "Mouse", "price": 900, "tags": ["tech"]},
]
print(products[1]["tags"][0][-2])
```

What single character does `print(products[1]["tags"][0][-2])` output in Cell 27?

- [ ] **A.** `t`
- [ ] **B.** `e`
- [ ] **C.** `c`
- [ ] **D.** `h`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `'t'` is at index `0` (`-4`) of `"tech"`.
- **Option B (Incorrect):** `'e'` is at index `1` (`-3`) of `"tech"`.
- **Option C (Correct):** `products[1]` is the Mouse dict, `["tags"][0]` is `"tech"`, and `[-2]` selects the second-to-last character `'c'`.
- **Option D (Incorrect):** `'h'` is at index `-1` of `"tech"`.

</details>

---

### 73. Question

```python
# From python_basics_6.ipynb (Cells 59-61)
sample_lines = [
    "Product, Price, Category\n",
    "Laptop,65000,Tech\n",
    "Mouse,900,Tech\n",
    "Desk,12000,Furniture\n",
]
with open("data/products.csv", "w") as file:
    file.writelines(sample_lines)
with open("data/products.csv", "r") as file:
    content = file.read()
    print(len(content))
```

What exact integer does `print(len(content))` output in Cell 61 of `python_basics_6.ipynb`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `79`

#### Explanations:
1. Line 1 `"Product, Price, Category\n"` = 25 characters.
2. Line 2 `"Laptop,65000,Tech\n"` = 18 characters.
3. Line 3 `"Mouse,900,Tech\n"` = 15 characters.
4. Line 4 `"Desk,12000,Furniture\n"` = 21 characters.
5. Total length = `25 + 18 + 15 + 21 = 79` characters (including the four `\n` characters).

</details>

---

### 74. Question

```python
# From python_basics_6.ipynb (Cells 42-43) using data.txt
with open("data.txt", "r") as f:
    lines = f.readlines()
```

Given the 13-line `data.txt` file (`A` through `H` on lines 1–8, then `IJKL`, `MNOP`, `QRST`, `UVWX`, `YZ` with no trailing newline after `YZ`), which statements about `lines` are true? (Choose all that apply)

- [ ] **A.** `type(lines)` is `list`
- [ ] **B.** `lines[0]` is `'A\n'`
- [ ] **C.** `lines[-1]` is `'YZ\n'`
- [ ] **D.** `lines[-1]` is `'YZ'` (without a trailing `\n`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `f.readlines()` returns a `list` of strings.
- **Option B (Correct):** Line 1 ends with a line break, so `lines[0]` is `'A\n'`.
- **Option C (Incorrect):** Because `data.txt` has no trailing newline at the end of `YZ`, `lines[-1]` does not contain `\n`.
- **Option D (Correct):** As shown in Cell 42 output, the final element is `'YZ'`.

</details>

---

### 75. Question

```python
# From python_basics_6.ipynb (Cells 65-68)
student = {"name": "Bob", "score": 88.5, "courses": ["Python", "SQL"], "passed": True}
json_output = json.dumps(student, indent=2)
print(json_output)
type(json_ouput)
```

Inspecting Cells 65–68 carefully, which statements accurately describe the code and its behavior? (Choose all that apply)

- [ ] **A.** `print(json_output)` formats `"passed": true` with lowercase `true` in the JSON string
- [ ] **B.** `type(json_output)` is `str`
- [ ] **C.** Cell 68 contains a variable-name typo (`json_ouput` missing the `'t'`), which raises `NameError` in a fresh kernel unless `json_ouput` was previously defined
- [ ] **D.** `json_output["name"]` returns `"Bob"` because `indent=2` preserves dictionary indexing

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `json.dumps()` serializes Python `True` as JSON lowercase `true`.
- **Option B (Correct):** `json.dumps()` returns a JSON-formatted `str`.
- **Option C (Correct):** Cell 66 defines `json_output`, whereas Cell 68 writes `type(json_ouput)` (missing `t`), which triggers `NameError` on a clean run.
- **Option D (Incorrect):** `json_output` is a `str`, so `json_output["name"]` raises `TypeError: string indices must be integers`.

</details>

---

### 76. Question

```python
# From python_basics_6.ipynb (Cells 9-11)
nums = [10, 20, 30, 40, 50]
a = nums[::2]
b = nums[::3]
c = nums[::-1]
```

What do `a`, `b`, and `c` evaluate to in the notebook?

- [ ] **A.** `a = [10, 30, 50]`, `b = [10, 40]`, `c = [50, 40, 30, 20, 10]`
- [ ] **B.** `a = [20, 40]`, `b = [30]`, `c = [50, 40, 30, 20]`
- [ ] **C.** `a = [10, 30]`, `b = [10, 40, 50]`, `c = [10, 20, 30, 40, 50]`
- [ ] **D.** `a = [10, 20, 30]`, `b = [10, 20]`, `c = [50, 40, 30, 20, 10]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `nums[::2]` steps by 2 (indices 0, 2, 4 → `[10, 30, 50]`); `nums[::3]` steps by 3 (indices 0, 3 → `[10, 40]`); `nums[::-1]` reverses the list (`[50, 40, 30, 20, 10]`).
- **Option B (Incorrect):** Positive slicing starts at index 0 (`10`), not index 1 or 2.
- **Option C (Incorrect):** `nums[::2]` includes index 4 (`50`), and `nums[::-1]` reverses rather than preserving forward order.
- **Option D (Incorrect):** The step value goes after the second colon (`[::step]`), not `[:stop]`.

</details>

---

### 77. Question

```python
# From python_basics_6.ipynb (Cell 2)
nums = (10, 20, 30, 40, 50)
print(nums[0])
print(nums[-1])
print(nums[-2])
```

What does Cell 2 demonstrate about tuples compared to lists?

- [ ] **A.** Tuples support the exact same positive and negative indexing syntax (`10`, `50`, `40`) as lists
- [ ] **B.** Tuples cannot use negative indices such as `nums[-1]`
- [ ] **C.** `nums[-2]` returns `(40, 50)` as a sub-tuple
- [ ] **D.** Indexing a tuple returns string values instead of integers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `list` and `tuple` are sequence types, so Cell 2 prints `10`, `50`, and `40` identically to Cell 1.
- **Option B (Incorrect):** Negative indexing works identically on all Python sequences (`list`, `tuple`, `str`).
- **Option C (Incorrect):** Single indexing (`nums[-2]`) returns the single element `40`, not a slice `(40, 50)`.
- **Option D (Incorrect):** Indexing preserves the stored element type (`int`).

</details>

---

### 78. Question

```python
# From python_basics_6.ipynb (Cells 48-54)
from pathlib import Path

data_dir = Path('data')
data_dir.mkdir(exist_ok=True)
file_path = data_dir / 'scores.txt'
print(file_path)
print(file_path.exists())
```

On a Linux/Colab Posix environment (as shown in the notebook output), what do `type(data_dir)` and `print(file_path)` produce?

- [ ] **A.** `pathlib.PosixPath` and `data/scores.txt`
- [ ] **B.** `str` and `data\scores.txt`
- [ ] **C.** `_io.TextIOWrapper` and `scores.txt`
- [ ] **D.** `dict` and `Path('data/scores.txt')`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cells 49 and 52 output `pathlib.PosixPath` for `type(data_dir)` and `data/scores.txt` for `print(file_path)`.
- **Option B (Incorrect):** `Path('data')` returns a `Path` object (specifically `PosixPath` on Linux/Colab), not a `str`.
- **Option C (Incorrect):** `_io.TextIOWrapper` is returned by `open()`, not `Path()`.
- **Option D (Incorrect):** `Path` is not a `dict`, and `print(file_path)` calls `__str__`, printing `data/scores.txt`.

</details>

---

### 79. Question

```python
# From python_basics_6.ipynb (Cell 46)
c://user/dnd....etc
```

Why was `c://user/dnd....etc` written in Cell 46 under `# File paths` before introducing `from pathlib import Path`?

- [ ] **A.** As an illustrative anti-pattern showing a hardcoded OS-specific path that breaks portability across machines
- [ ] **B.** As valid Python syntax that automatically opens any file on Windows and Linux
- [ ] **C.** As the URL endpoint for GitHub's REST API
- [ ] **D.** As a required configuration header for `json.load()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The instructor typed an unquoted illustrative hardcoded path to contrast brittle machine-specific paths against portable `pathlib.Path` objects introduced immediately afterward in Cell 47.
- **Option B (Incorrect):** Unquoted `c://user/...` is invalid Python syntax (`SyntaxError`) if executed as code.
- **Option C (Incorrect):** It is a local filesystem path example, not a GitHub API URL.
- **Option D (Incorrect):** `json.load()` takes a file handle, not a hardcoded path header.

</details>

---

### 80. Question

```python
# From python_basics_6.ipynb (Cells 4-7)
nums = [10, 20, 30, 40, 50]
res1 = nums[1:4]
res2 = nums[:3]
res3 = nums[2:]
total = sum(res1) + sum(res2) + sum(res3)
```

What is the exact integer value of `total`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `270`

#### Explanations:
1. `res1 = nums[1:4]` = `[20, 30, 40]` → `sum = 90`.
2. `res2 = nums[:3]` = `[10, 20, 30]` → `sum = 60`.
3. `res3 = nums[2:]` = `[30, 40, 50]` → `sum = 120`.
4. `total = 90 + 60 + 120 = 270`.

</details>

---

### 81. Question

```python
# From python_basics_6.ipynb (Cells 39-40)
with open('data.txt', "w") as f:
    content = f.read()
    print(type(f.read()))
    print(content)
    print(type(content))
```

In Cell 39, the notebook author ran `f.read()` inside `open('data.txt', "w")` (truncating `data.txt`), and then ran Cell 40 (`open('data.txt', "r")`). What did Cell 40 print as its output?

- [ ] **A.** `<class 'str'>`, then a blank line, then `<class 'str'>`
- [ ] **B.** All 13 lines `A` through `YZ`
- [ ] **C.** `FileNotFoundError`
- [ ] **D.** `None`, then `<class 'NoneType'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because Cell 39 opened `data.txt` in `'w'` mode, the file was wiped to 0 bytes; when Cell 40 subsequently opened `data.txt` in `'r'` mode, `content` was `""`, printing `<class 'str'>`, an empty line (`print("")`), and `<class 'str'>`.
- **Option B (Incorrect):** The contents `A` through `YZ` were erased by `'w'` mode in Cell 39.
- **Option C (Incorrect):** `'w'` mode left an empty file on disk, so opening in `'r'` mode finds the file rather than raising `FileNotFoundError`.
- **Option D (Incorrect):** Reading an empty file returns `""` (`str`), never `None`.

</details>

---

### 82. Question

```python
# From python_basics_6.ipynb (Cells 69-70)
config = {
    "Project": "weather_pipeline",
    "version": "1.0",
    "cities": ["Mumbai", "Delhi", "Bangalore"],
    "settings": {
        "forecast_days": 7,
        "units": "celsius",
        "save_to_file": True
    },
    "output_path": "data/forecast_results.json"
}
Path("data").mkdir(exist_ok=True)
with open("data/config.json", "w") as f:
    json.dump(config, f, indent=2)
```

Which statements accurately describe `data/config.json` and the values inside `config`? (Choose all that apply)

- [ ] **A.** Inside `data/config.json`, `"save_to_file"` is written as lowercase `true`
- [ ] **B.** `config["cities"][-1]` evaluates to `"Bangalore"`
- [ ] **C.** `config["settings"]["forecast_days"]` evaluates to `7`
- [ ] **D.** `json.dump(config, f, indent=2)` returns the formatted JSON string and assigns it to `f`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `json.dump()` converts Python's `True` into JSON's lowercase `true`.
- **Option B (Correct):** `"cities"` is a 3-element list whose last item (`[-1]`) is `"Bangalore"`.
- **Option C (Correct):** `"settings"` is a nested dictionary containing `"forecast_days": 7`.
- **Option D (Incorrect):** `json.dump()` writes directly to file object `f` and returns `None`.

</details>

---

### 83. Question

```python
# From python_basics_6.ipynb (Cell 72)
import requests

response = requests.get("https://api.github.com", timeout=10)
print(response.status_code)
print(response.text)
print(type(response.json()))
```

What did Cell 72 print for `response.status_code` and `type(response.json())` when executed successfully?

- [ ] **A.** `200` and `<class 'dict'>`
- [ ] **B.** `"200"` and `<class 'str'>`
- [ ] **C.** `404` and `<class 'list'>`
- [ ] **D.** `200` and `<class 'requests.Response'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `response.status_code` is integer `200`, and GitHub's root API endpoint returns a JSON object (`{...}`), so `type(response.json())` prints `<class 'dict'>`.
- **Option B (Incorrect):** `status_code` is an `int`, not a `str`, and `response.json()` returns a `dict` rather than a `str`.
- **Option C (Incorrect):** `https://api.github.com` is a valid endpoint returning `200` and a JSON object (`dict`).
- **Option D (Incorrect):** `type(response)` is `requests.models.Response`, whereas `type(response.json())` is `dict`.

</details>

---

### 84. Question

```python
# From python_basics_6.ipynb (Cell 64)
import json

json_string = '{"name":"Riya","score":91,"passed":true}'
data = json.loads(json_string)
print(data)
print(type(data))
print(data['name'])
print(data["passed"])
```

What exact output does `print(data)` and `print(data["passed"])` produce?

- [ ] **A.** `{'name': 'Riya', 'score': 91, 'passed': True}` and `True`
- [ ] **B.** `{"name": "Riya", "score": 91, "passed": true}` and `true`
- [ ] **C.** `{'name': 'Riya', 'score': '91', 'passed': 'true'}` and `'true'`
- [ ] **D.** `JSONDecodeError` because there are no spaces after colons in `json_string`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `json.loads()` converts the JSON string into a Python `dict` with Python's `True` boolean, which prints as `{'name': 'Riya', 'score': 91, 'passed': True}` and `True`.
- **Option B (Incorrect):** Python dictionaries print with single-quoted strings and capitalized `True`.
- **Option C (Incorrect):** Numbers (`91`) and booleans (`true`) retain their `int` and `bool` types rather than turning into strings.
- **Option D (Incorrect):** Spaces after colons and commas are optional in valid JSON.

</details>

---

### 85. Question

```python
# From python_basics_6.ipynb (Cell 30-31)
team_scores = {
    "alpha": [88, 92, 79],
    "beta": [75, 80, 82]
}
print(team_scores["alpha"][1])
```

Which modifications to this code would print `82` instead of `92`? (Choose all that apply)

- [ ] **A.** `print(team_scores["beta"][2])`
- [ ] **B.** `print(team_scores["beta"][-1])`
- [ ] **C.** `print(team_scores["alpha"][-1])`
- [ ] **D.** `print(team_scores[1][2])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `"beta"` maps to `[75, 80, 82]`, and index `2` retrieves `82`.
- **Option B (Correct):** Index `-1` retrieves the last item of `"beta"`, which is `82`.
- **Option C (Incorrect):** `team_scores["alpha"][-1]` evaluates to `79`.
- **Option D (Incorrect):** `team_scores` is a `dict` without key `1`, raising `KeyError: 1`.

</details>

---

### 86. Question

```python
# From python_basics_6.ipynb (Cells 44) using data.txt
with open('data.txt', 'r') as f:
    for line in f:
        print(line.strip())
```

If `data.txt` has 13 lines (`A`, `B`, ..., `H`, `IJKL`, `MNOP`, `QRST`, `UVWX`, `YZ`), what is true about the output and memory behavior of Cell 44? (Choose all that apply)

- [ ] **A.** It prints 13 lines with no blank lines in between because `.strip()` removes trailing `\n`
- [ ] **B.** Only one line at a time is read into memory during iteration
- [ ] **C.** The final line printed is `YZ`
- [ ] **D.** Calling `f.readlines()` afterward inside the same `with` block returns all 13 lines again

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Removing the trailing `\n` with `.strip()` prevents `print()` from producing extra blank lines.
- **Option B (Correct):** Iterating `for line in f:` reads lazily one line at a time.
- **Option C (Correct):** The 13th line of `data.txt` is `YZ`.
- **Option D (Incorrect):** After iterating through the entire file, the file cursor is at EOF, so `f.readlines()` returns `[]`.

</details>

---

### 87. Question

```python
# Comparing notebook Cell 59 vs Notes.md sample_lines
nb_lines = [
    "Product, Price, Category\n",
    "Laptop,65000,Tech\n",
    "Mouse,900,Tech\n",
    "Desk,12000,Furniture\n",
]
notes_lines = [
    "product,price,category\n",
    "laptop,65000,tech\n",
    "mouse,900,tech\n",
    "desk,furniture\n",
]
```

Why does `len(content)` equal `79` in `python_basics_6.ipynb` Cell 61 whereas `Notes.md` reports `71` for its example?

- [ ] **A.** The notebook header has spaces after commas (`Product, Price, Category`) and includes `12000,` on the `Desk` row, making it 8 characters longer
- [ ] **B.** `Notes.md` opened the file in `'a'` mode while the notebook used `'w'` mode
- [ ] **C.** `Notes.md` stripped all `\n` characters before calling `len(content)`
- [ ] **D.** The notebook automatically converted the CSV into JSON before calling `len(content)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the notebook, `"Product, Price, Category\n"` adds 2 spaces (+2) and `"Desk,12000,Furniture\n"` includes `"12000,"` (+6), totaling `+8` characters (`71 + 8 = 79`).
- **Option B (Incorrect):** Both examples used `'w'` mode.
- **Option C (Incorrect):** Both `len(content)` measurements include the 4 newline characters.
- **Option D (Incorrect):** Neither snippet converts the CSV to JSON.

</details>

---

### 88. Question

```python
# From python_basics_6.ipynb (Cells 12-19)
nums = [10, 20, 30, 40, 50]
backup = nums[:]
backup2 = nums.copy()
backup3 = nums
nums.append(60)
backup3.append(70)
```

What is `len(nums) + len(backup) + len(backup2) + len(backup3)` after both `.append()` calls execute?

- [ ] **A.** `24`
- [ ] **B.** `22`
- [ ] **C.** `20`
- [ ] **D.** `23`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `nums` and `backup3` refer to the same list, so after appending `60` and `70`, both have length `7`. `backup` and `backup2` are independent copies of the original 5-element list, so both have length `5`. Total = `7 + 5 + 5 + 7 = 24`.
- **Option B (Incorrect):** `22` misses that `backup3.append(70)` also increases `len(nums)` (or vice versa).
- **Option C (Incorrect):** `20` assumes none of the lists grew past 5 elements.
- **Option D (Incorrect):** `23` miscounts the shared reference lengths.

</details>

---

### 89. Question

```python
# From Pre-Notes.md Section E
response = {
    "city": "Mumbai",
    "country": "IN",
    "weather": [{"main": "Clouds", "description": "scattered clouds"}],
    "main": {"temp": 305.15, "feels_like": 310.2, "humidity": 78},
    "wind": {"speed": 5.1, "deg": 240}
}
```

Which statements accurately trace expressions on `response`? (Choose all that apply)

- [ ] **A.** `response["weather"][0]["main"]` evaluates to `"Clouds"`
- [ ] **B.** `response.get("rain", {}).get("1h", 0)` evaluates to `0` without raising an exception
- [ ] **C.** `response["wind"]["speed"]` evaluates to `5.1`
- [ ] **D.** `response["weather"]["main"]` evaluates to `"Clouds"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `"weather"` holds a list containing one dict, so `[0]["main"]` returns `"Clouds"`.
- **Option B (Correct):** `"rain"` is missing, so `.get("rain", {})` returns `{}` and `.get("1h", 0)` returns `0`.
- **Option C (Correct):** `"wind"` is a dict whose `"speed"` key holds `5.1`.
- **Option D (Incorrect):** `response["weather"]` is a `list`, so indexing with string `"main"` raises `TypeError: list indices must be integers or slices, not str`.

</details>

---

### 90. Question

```python
# Based on data.txt in the course folder
with open("data.txt", "r") as f:
    txt = f.read()
```

In text mode (`"r"`), `data.txt` contains 8 single-letter lines (`A`–`H`), 4 four-letter lines (`IJKL`, `MNOP`, `QRST`, `UVWX`), 1 two-letter line (`YZ`, with no trailing newline), and 12 `\n` line breaks. What does `len(txt)` return? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `38`

#### Explanations:
1. Letters: `8 × 1 + 4 × 4 + 1 × 2 = 8 + 16 + 2 = 26` letters (`A` through `Z`).
2. Newlines in text mode (universal newlines translate `\r\n` to `\n`): 12 line breaks after the first 12 lines (`YZ` has no trailing newline).
3. Total string length `len(txt) = 26 + 12 = 38`.

</details>

---

### 91. Question

```python
import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 19.076, "longitude": 72.877, "daily": "temperature_2m_max", "forecast_days": 7}
response = requests.get(url, params=params, timeout=10)
```

When `requests.get()` executes this call, how are `params` transmitted to the Open-Meteo server?

- [ ] **A.** Appended as URL query string parameters (`?latitude=19.076&longitude=72.877&...`) on the `GET` request
- [ ] **B.** Written to a local `params.json` file and uploaded via `POST`
- [ ] **C.** Encrypted inside the `timeout` argument
- [ ] **D.** Sent inside HTTP `Authorization` headers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `requests.get(..., params=params)` encodes the dictionary as key-value query parameters in the request URL.
- **Option B (Incorrect):** `requests.get()` issues a `GET` request and never creates local JSON files.
- **Option C (Incorrect):** `timeout=10` is a local client wait limit in seconds.
- **Option D (Incorrect):** `params=` modifies the URL query string, not HTTP `headers`.

</details>

---

### 92. Question

```python
# Debugging a notebook cell
data = {"temp": 32, "humidity": 70, "wind": {"speed": 12}}
print(data['rainfall'])
```

Why does this code fail, and how does `data.get('rainfall', 0)` resolve it?

- [ ] **A.** `data['rainfall']` raises `KeyError: 'rainfall'` because `'rainfall'` is not in `data`; `data.get('rainfall', 0)` safely returns the fallback `0` instead of crashing
- [ ] **B.** `data['rainfall']` raises `IndexError` because `data` has only 3 keys
- [ ] **C.** `data.get('rainfall', 0)` inserts `'rainfall': 0` permanently into `data`
- [ ] **D.** Single quotes around `'rainfall'` are invalid in Python dictionaries

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Direct bracket lookup `data[key]` raises `KeyError` on absent keys, whereas `.get(key, default)` returns `default` (`0`) cleanly.
- **Option B (Incorrect):** Dictionaries raise `KeyError`, not `IndexError`.
- **Option C (Incorrect):** `.get()` is read-only and does not mutate the dictionary (unlike `.setdefault()`).
- **Option D (Incorrect):** Single quotes are completely valid in Python dicts (unlike strict JSON).

</details>

---

### 93. Question

```python
from pathlib import Path

p = Path("data") / "products.csv"
print(p.parent)
print(p.name)
print(p.suffix)
```

What does this snippet print across its three `print()` statements?

- [ ] **A.** `data`, `products.csv`, `.csv`
- [ ] **B.** `data/`, `products`, `csv`
- [ ] **C.** `.`, `data/products.csv`, `.csv`
- [ ] **D.** `data`, `products`, `.csv`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p.parent` prints `data`, `p.name` prints `products.csv`, and `p.suffix` includes the dot (`.csv`).
- **Option B (Incorrect):** `p.parent` has no trailing slash, `p.name` keeps the extension, and `p.suffix` includes the leading `.`.
- **Option C (Incorrect):** `p.parent` is `data`, not `.`, and `p.name` is just the filename without the parent folder.
- **Option D (Incorrect):** `p.name` includes `.csv`; `p.stem` is what returns `"products"` without the extension.

</details>

---

### 94. Question

```python
# Debugging a JSON load failure
raw_text = "{'city': 'Mumbai', 'temp': 32, 'rain': False,}"
obj = json.loads(raw_text)
```

Which defects inside `raw_text` each independently violate the JSON specification and cause `json.loads(raw_text)` to raise `JSONDecodeError`? (Choose all that apply)

- [ ] **A.** Single quotes (`'...'`) instead of double quotes (`"..."`) on keys and string values
- [ ] **B.** Capitalized Python boolean `False` instead of lowercase JSON `false`
- [ ] **C.** Trailing comma after `False` before `}`
- [ ] **D.** Using the integer `32` without quotes around it

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** JSON requires double quotes for all keys and string values.
- **Option B (Correct):** JSON requires lowercase `false`, not Python `False`.
- **Option C (Correct):** Trailing commas are illegal in JSON.
- **Option D (Incorrect):** Unquoted numeric literals like `32` are completely valid in JSON.

</details>

---

### 95. Question

```python
# From python_basics_6.ipynb (Cells 42 & 44)
with open("data.txt", "r") as f:
    lines = f.readlines()

result = [line.strip() for line in lines if len(line.strip()) == 4]
```

Based on `data.txt` (`A`–`H`, `IJKL`, `MNOP`, `QRST`, `UVWX`, `YZ`), what is `result`?

- [ ] **A.** `['IJKL', 'MNOP', 'QRST', 'UVWX']`
- [ ] **B.** `['IJKL\n', 'MNOP\n', 'QRST\n', 'UVWX\n']`
- [ ] **C.** `['IJKL', 'MNOP', 'QRST']`
- [ ] **D.** `[]` because `\n` makes every line length 5

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.strip()` removes `\n`, leaving `'IJKL'`, `'MNOP'`, `'QRST'`, and `'UVWX'` each with length `4`.
- **Option B (Incorrect):** The comprehension collects `line.strip()`, so `\n` is removed from each element in `result`.
- **Option C (Incorrect):** `'UVWX'` also has 4 letters (`len("UVWX") == 4`).
- **Option D (Incorrect):** `len(line.strip())` strips `\n` before checking `== 4`.

</details>

---

### 96. Question

```python
import json

cfg = {"lr": 0.001, "epochs": 50}
with open("cfg.json", "w") as f:
    json.dump(cfg, f)

with open("cfg.json", "r") as f:
    raw_str = f.read()
```

Without passing `indent=...` to `json.dump()`, what does `raw_str` contain?

- [ ] **A.** `'{"lr": 0.001, "epochs": 50}'` on a single line
- [ ] **B.** A multi-line string indented by 2 spaces automatically
- [ ] **C.** A Python `dict` object rather than a `str`
- [ ] **D.** An empty string `""` because `indent` is required for `json.dump()` to write anything

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Omitting `indent` writes compact single-line JSON, which `f.read()` reads back as `'{"lr": 0.001, "epochs": 50}'`.
- **Option B (Incorrect):** Multi-line indentation only happens when `indent` is explicitly set (e.g., `indent=2`).
- **Option C (Incorrect):** `f.read()` always returns a `str`.
- **Option D (Incorrect):** `indent` defaults to `None` (compact mode) and writes normally.

</details>

---

### 97. Question

```python
# Tracing notebook Cell 35
f = open("data.txt", "r")
content = f.read()
print(type(content))
print(type(f.read()))
f.close()
```

Why did Cell 35 print `<class 'str'>` for `type(f.read())` even though `f.read()` had nothing left to read?

- [ ] **A.** Because `f.read()` returns an empty string `""` at end-of-file, and `""` is still an instance of `str`
- [ ] **B.** Because `f.read()` automatically rewinds to line 1 after `content` is assigned
- [ ] **C.** Because `type()` converts `None` into `<class 'str'>`
- [ ] **D.** Because `f.close()` was placed after `print()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `.read()` at EOF returns `""`, whose type is `<class 'str'>`.
- **Option B (Incorrect):** File cursors do not auto-rewind; you would need `f.seek(0)` to rewind.
- **Option C (Incorrect):** `type(None)` is `<class 'NoneType'>`, not `<class 'str'>`.
- **Option D (Incorrect):** `f.close()` must come after reading, otherwise calling `f.read()` would raise `ValueError: I/O operation on closed file`.

</details>

---

### 98. Question

```python
from pathlib import Path

with open("data.txt", "r") as f:
    lines = f.readlines()

selected = lines[8:12]
joined = "".join(item.strip() for item in selected)
```

Using the 13-line `data.txt` (`A`..`H` at indices `0`..`7`, `IJKL` at `8`, `MNOP` at `9`, `QRST` at `10`, `UVWX` at `11`, `YZ` at `12`), what is `len(joined)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `16`

#### Explanations:
1. `lines[8:12]` selects indices `8, 9, 10, 11`, which are `'IJKL\n'`, `'MNOP\n'`, `'QRST\n'`, and `'UVWX\n'`.
2. Stripping `\n` from each gives `'IJKL'`, `'MNOP'`, `'QRST'`, and `'UVWX'` (4 characters each).
3. Concatenating them yields `'IJKLMNOPQRSTUVWX'`, which has length `4 × 4 = 16`.

</details>

---

### 99. Question

```python
import requests

try:
    r = requests.get("https://api.github.com", timeout=0.001)
    print(r.status_code)
except requests.exceptions.Timeout:
    print("Timed out")
```

If the server takes 150 ms to respond, what happens when this snippet executes?

- [ ] **A.** `requests.get` raises `requests.exceptions.Timeout`, and `"Timed out"` is printed
- [ ] **B.** `requests.get` waits the full 150 ms and prints `200`
- [ ] **C.** `r.status_code` is set to `429` automatically
- [ ] **D.** Python ignores `timeout` values below `1` second

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.001` seconds (1 ms) is far shorter than 150 ms, so `requests` aborts waiting, raises `Timeout`, and the `except` block prints `"Timed out"`.
- **Option B (Incorrect):** `requests` enforces the `timeout` parameter and does not wait past 1 ms.
- **Option C (Incorrect):** Client-side timeouts raise an exception rather than fabricating HTTP status `429`.
- **Option D (Incorrect):** `timeout` accepts positive floats including sub-second values like `0.001`.

</details>

---

### 100. Question

```python
# Tracing pipeline steps from Pre-Notes.md Section H
# Step 1: Load config.json -> {"cities": ["Mumbai", "Delhi"], "settings": {"forecast_days": 5}, "output_path": "data/out.json"}
# Step 2: Build params -> {"latitude": 19.076, "longitude": 72.877, "daily": "temperature_2m_max", "forecast_days": config["settings"]["forecast_days"]}
# Step 3: Fetch response (status 200) -> {"daily": {"time": ["d1", "d2", "d3", "d4", "d5"], "temperature_2m_max": [32.1, 33.0, 31.8, 32.5, 33.4]}}
# Step 4: output = {"city": config["cities"][0], "forecast": response.json()["daily"]}
# Step 5: json.dump(output, f, indent=2)
```

After Step 5 completes, which expressions evaluate correctly if you reload `data/out.json` into `saved = json.load(f)`? (Choose all that apply)

- [ ] **A.** `saved["city"]` equals `"Mumbai"`
- [ ] **B.** `len(saved["forecast"]["temperature_2m_max"])` equals `5`
- [ ] **C.** `saved["forecast"]["temperature_2m_max"][-1]` equals `33.4`
- [ ] **D.** `saved["settings"]["forecast_days"]` equals `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `config["cities"][0]` is `"Mumbai"`, stored under `"city"`.
- **Option B (Correct):** `"daily"` contains 5 daily max temperatures (`forecast_days = 5`).
- **Option C (Correct):** The final element (`[-1]`) of `temperature_2m_max` is `33.4`.
- **Option D (Incorrect):** `output` only stored `"city"` and `"forecast"`, not `"settings"`, so `saved["settings"]` raises `KeyError`.

</details>

---

### 101. Question

```python
import json

student = {"name": "Bob", "score": 88.5, "courses": ["Python", "SQL"], "passed": True}
compact = json.dumps(student)
pretty = json.dumps(student, indent=2)
```

How many extra characters does `indent=2` add to `pretty` compared to `compact` (`len(pretty) - len(compact)`)?

- [ ] **A.** `18`
- [ ] **B.** `22`
- [ ] **C.** `26`
- [ ] **D.** `32`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `18` undercounts the indentation spaces and newlines added across the nested array.
- **Option B (Correct):** `compact` is `'{"name": "Bob", "score": 88.5, "courses": ["Python", "SQL"], "passed": true}'` (76 characters), while `pretty` spans 9 lines with 2-space/4-space indentation (98 characters), giving `98 − 76 = 22` extra characters.
- **Option C (Incorrect):** `26` overcounts by 4 characters.
- **Option D (Incorrect):** `32` overcounts by 10 characters.

</details>

---

### 102. Question

```python
import time
import requests

def safe_api_call(url, retries=4):
    for attempt in range(retries):
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 429:
            time.sleep(2 ** attempt)
        else:
            return None
    return None
```

Suppose the API returns HTTP `429` on the first three calls (`attempt` = `0`, `1`, `2`) and HTTP `200` on the fourth call (`attempt` = `3`). What is the total time spent sleeping via `time.sleep(2 ** attempt)`?

- [ ] **A.** `6` seconds
- [ ] **B.** `7` seconds
- [ ] **C.** `8` seconds
- [ ] **D.** `15` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2 + 4 = 6` omits `attempt = 0` (`2⁰ = 1` second).
- **Option B (Correct):** Sleeps occur on `attempt = 0` (`2⁰ = 1` s), `attempt = 1` (`2¹ = 2` s), and `attempt = 2` (`2² = 4` s). On `attempt = 3`, status `200` returns immediately without sleeping. Total = `1 + 2 + 4 = 7` seconds.
- **Option C (Incorrect):** `8` seconds would only happen if a 4th sleep (`2³`) ran, or if `2 ** 3` alone were counted.
- **Option D (Incorrect):** `1 + 2 + 4 + 8 = 15` wrongly adds a sleep on `attempt = 3`.

</details>

---

### 103. Question

```python
with open("data.txt", "rb") as f:
    raw_bytes = f.read()

with open("data.txt", "r") as f:
    text_str = f.read()
```

On Windows, `data.txt` (lines `A`..`H`, `IJKL`, `MNOP`, `QRST`, `UVWX`, `YZ` with no final newline) uses `\r\n` for its 12 line endings. Which statements accurately quantify `raw_bytes` and `text_str`? (Choose all that apply)

- [ ] **A.** `len(raw_bytes)` is `50` bytes (`26` letter bytes + `12 × 2` CRLF bytes)
- [ ] **B.** `len(text_str)` is `38` characters because Python's text mode translates `\r\n` to `\n` (`26 + 12`)
- [ ] **C.** `len(raw_bytes) - len(text_str)` equals `12`, matching the number of `\r` carriage-return bytes
- [ ] **D.** `len(raw_bytes)` equals `38` bytes because binary mode strips `\r` automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Binary mode `'rb'` reads raw bytes without newline translation: `26 + 24 = 50` bytes.
- **Option B (Correct):** Universal newline mode in `'r'` maps each `\r\n` pair to a single `\n`, yielding `26 + 12 = 38` characters.
- **Option C (Correct):** The difference `50 − 38 = 12` equals the 12 `\r` characters present in Windows CRLF line endings.
- **Option D (Incorrect):** Binary mode (`'rb'`) never translates or strips `\r`.

</details>

---

### 104. Question

```python
from pathlib import Path

sample_lines = [
    "product,price,category\n",
    "laptop,65000,tech\n",
    "mouse,900,tech\n",
    "desk,furniture\n",
]
with open("products.csv", "w") as f:
    f.writelines(sample_lines)
with open("products.csv", "r") as f:
    content = f.read()
```

What is `len(content)` for this `Notes.md` version of `products.csv`?

- [ ] **A.** `67`
- [ ] **B.** `71`
- [ ] **C.** `75`
- [ ] **D.** `79`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `67` omits the 4 `\n` characters (`71 − 4 = 67`).
- **Option B (Correct):** Summing the lengths: `23 + 18 + 15 + 15 = 71` characters (matching `Notes.md` line 196).
- **Option C (Incorrect):** `75` overcounts by 4 characters.
- **Option D (Incorrect):** `79` is the length of the modified `python_basics_6.ipynb` version (which includes spaces in the header and `12000,` in the `Desk` row).

</details>

---

### 105. Question

```python
# Combining Path parts and slicing
from pathlib import Path

p = Path("sessions") / "1" / "7. File Handling" / "data" / "products.csv"
parts_count = len(p.parts)
```

What integer value does `parts_count` hold? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
1. `p.parts` splits the relative `Path` into its individual path components: `('sessions', '1', '7. File Handling', 'data', 'products.csv')`.
2. Counting the components gives `5`.

</details>

---

### 106. Question

An API allows at most 30 requests per minute. Your pipeline needs to fetch weather data for 150 cities, and each city requires 1 API call taking 0.2 seconds of network time (including retries, assume 0 errors). If you insert a fixed delay so you never exceed 30 requests per minute (i.e., 1 request every 2.0 seconds total cycle time), how long does fetching all 150 cities take?

- [ ] **A.** `30` seconds
- [ ] **B.** `150` seconds (2.5 minutes)
- [ ] **C.** `300` seconds (5.0 minutes)
- [ ] **D.** `600` seconds (10.0 minutes)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 30 seconds at 1 request per 2 seconds would only complete 15 requests.
- **Option B (Incorrect):** 150 seconds corresponds to 1 request per second (60 requests/min), which exceeds the 30 req/min limit.
- **Option C (Correct):** At 30 requests/minute (0.5 requests/second, or 2 seconds per request cycle), `150 ÷ 30 = 5.0` minutes = `300` seconds.
- **Option D (Incorrect):** 600 seconds corresponds to 15 requests/minute.

</details>

---

### 107. Question

```python
data = list(range(1, 201))  # 200 items: [1, 2, ..., 200]
page_a = data[60:120]
page_b = page_a[::3]
```

Which statements about `page_a` and `page_b` are true? (Choose all that apply)

- [ ] **A.** `len(page_a)` is `60`
- [ ] **B.** `page_a[0]` is `61` and `page_a[-1]` is `120`
- [ ] **C.** `len(page_b)` is `20`
- [ ] **D.** `page_b[-1]` is `120`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `120 − 60 = 60` elements in `page_a`.
- **Option B (Correct):** Index `60` of `[1..200]` is `61`, and index `119` is `120`.
- **Option C (Correct):** `60 ÷ 3 = 20` elements in `page_b` (`61, 64, ..., 118`).
- **Option D (Incorrect):** Starting at `61` with step `3`, the indices taken are `0, 3, 6, ..., 57` (`61 + 57 = 118`), so `page_b[-1]` is `118`, not `120`.

</details>

---

### 108. Question

```python
records = [
    {"id": 1, "name": "A", "metrics": {"temp": 300.15, "humidity": 70}},
    {"id": 2, "name": "B", "metrics": {"temp": 303.15, "humidity": 65}},
    {"id": 3, "name": "C", "metrics": {"temp": 306.15, "humidity": 60}},
]
temps_c = [round(r["metrics"]["temp"] - 273.15, 2) for r in records]
avg_temp_c = sum(temps_c) / len(temps_c)
```

What is `avg_temp_c` in °C?

- [ ] **A.** `27.0`
- [ ] **B.** `30.0`
- [ ] **C.** `33.0`
- [ ] **D.** `303.15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `27.0` °C is only the first city (`300.15 − 273.15`).
- **Option B (Correct):** Converting each Kelvin temperature gives `[27.0, 30.0, 33.0]` °C; their average is `(27.0 + 30.0 + 33.0) / 3 = 30.0` °C.
- **Option C (Incorrect):** `33.0` °C is only the third city (`306.15 − 273.15`).
- **Option D (Incorrect):** `303.15` is the average in Kelvin, not Celsius.

</details>

---

### 109. Question

```python
import json

config = {
    "Project": "weather_pipeline",
    "version": "1.0",
    "cities": ["Mumbai", "Delhi", "Bangalore"],
    "settings": {
        "forecast_days": 7,
        "units": "celsius",
        "save_to_file": True
    },
    "output_path": "data/forecast_results.json"
}
```

How many total top-level keys does `config` have, and how many leaf scalar values (strings, integers, booleans) exist across the entire nested structure?

- [ ] **A.** `5` top-level keys and `9` leaf scalar values
- [ ] **B.** `5` top-level keys and `8` leaf scalar values
- [ ] **C.** `8` top-level keys and `9` leaf scalar values
- [ ] **D.** `4` top-level keys and `9` leaf scalar values

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Top-level keys are `"Project"`, `"version"`, `"cities"`, `"settings"`, and `"output_path"` (`5` keys). Leaf scalars are `"weather_pipeline"` (1), `"1.0"` (2), `"Mumbai"` (3), `"Delhi"` (4), `"Bangalore"` (5), `7` (6), `"celsius"` (7), `True` (8), and `"data/forecast_results.json"` (9) = `9` total.
- **Option B (Incorrect):** `8` omits one of the 3 cities or `"output_path"`.
- **Option C (Incorrect):** `"forecast_days"`, `"units"`, and `"save_to_file"` are nested inside `"settings"`, not top-level keys.
- **Option D (Incorrect):** There are 5 top-level keys, not 4.

</details>

---

### 110. Question

```python
with open("events.log", "w") as f:
    f.write("start\n")
with open("events.log", "a") as f:
    f.writelines(["step1\n", "step2\n"])
with open("events.log", "w") as f:
    f.write("reset\n")
with open("events.log", "a") as f:
    f.write("done\n")
with open("events.log", "r") as f:
    final_lines = f.readlines()
```

What are `len(final_lines)` and `final_lines[0]` after all four write/append blocks complete?

- [ ] **A.** `2` and `"reset\n"`
- [ ] **B.** `5` and `"start\n"`
- [ ] **C.** `4` and `"step1\n"`
- [ ] **D.** `1` and `"done\n"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The third block opens `events.log` in `'w'` mode, erasing `"start\n"`, `"step1\n"`, and `"step2\n"` and writing `"reset\n"`. The fourth block appends `"done\n"`, leaving 2 lines starting with `"reset\n"`.
- **Option B (Incorrect):** Opening in `'w'` mode in block 3 overwrote the earlier 3 lines.
- **Option C (Incorrect):** Block 3 truncated the file.
- **Option D (Incorrect):** Block 4 used `'a'` mode, preserving `"reset\n"`.

</details>

---

### 111. Question

In a multi-step pipeline, you fetch 5 pages from a paginated API. Each page returns a JSON object `{"page": p, "items": [...]}` containing 25 user records, where each user record has 4 fields (`id`, `name`, `email`, `address.city`) flattened into a list of flat dictionaries `flat_rows`. Which quantities are accurate? (Choose all that apply)

- [ ] **A.** `len(flat_rows)` equals `125` dictionaries
- [ ] **B.** The total number of extracted key-value entries across all dictionaries in `flat_rows` is `500`
- [ ] **C.** Saving `flat_rows` to a CSV with a 1-line header produces `126` lines
- [ ] **D.** `flat_rows` has `5` dictionaries, one per API page

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `5 pages × 25 users/page = 125` flattened user dicts.
- **Option B (Correct):** `125 dicts × 4 fields/dict = 500` key-value entries.
- **Option C (Correct):** `1 header line + 125 data rows = 126` lines.
- **Option D (Incorrect):** Flattening combines all pages' user items into one flat list of 125 records rather than 5 page objects.

</details>

---

### 112. Question

```python
import time

def total_wait_on_timeouts_and_429(events):
    wait = 0
    for attempt, event in enumerate(events):
        if event == 429:
            wait += 2 ** attempt
        elif event == "timeout":
            wait += 2
        elif event == 200:
            break
    return wait

result = total_wait_on_timeouts_and_429([429, "timeout", 429, 429, 200])
```

Modeling the retry wait rule from `safe_api_call()` (`2 ** attempt` on `429`, `2` seconds on `Timeout`), what integer value does `result` equal? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15`

#### Explanations:
1. `attempt = 0`: `429` → wait `+= 2⁰ = 1` (cumulative `1`).
2. `attempt = 1`: `"timeout"` → wait `+= 2` (cumulative `3`).
3. `attempt = 2`: `429` → wait `+= 2² = 4` (cumulative `7`).
4. `attempt = 3`: `429` → wait `+= 2³ = 8` (cumulative `15`).
5. `attempt = 4`: `200` → loop breaks without adding sleep. Total = `15` seconds.

</details>

---

### 113. Question

```python
products = [
    {"id": 1, "name": "Laptop", "price": 65000, "tags": ["tech", "sale"]},
    {"id": 2, "name": "Mouse",  "price": 900,   "tags": ["tech"]},
    {"id": 3, "name": "Desk",   "price": 12000, "tags": ["furniture", "office"]},
]
total_tags = sum(len(p["tags"]) for p in products)
total_price = sum(p["price"] for p in products)
```

What do `total_tags` and `total_price` equal?

- [ ] **A.** `total_tags = 5`, `total_price = 77900`
- [ ] **B.** `total_tags = 3`, `total_price = 77900`
- [ ] **C.** `total_tags = 5`, `total_price = 77000`
- [ ] **D.** `total_tags = 6`, `total_price = 78900`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Tag counts = `2 + 1 + 2 = 5`. Prices = `65000 + 900 + 12000 = 77900`.
- **Option B (Incorrect):** `3` is the number of products, not the sum of tag list lengths.
- **Option C (Incorrect):** `77000` omits the `900` price of `"Mouse"`.
- **Option D (Incorrect):** Both `total_tags` and `total_price` are miscalculated.

</details>

---

### 114. Question

```python
team_scores = {
    "alpha": [88, 92, 79],
    "beta":  [75, 80, 82],
    "gamma": [91, 85, 94],
}
top_two = [sorted(scores)[-2:] for scores in team_scores.values()]
```

Which statements accurately characterize `top_two`? (Choose all that apply)

- [ ] **A.** `top_two[0]` is `[88, 92]`
- [ ] **B.** `top_two[1]` is `[80, 82]`
- [ ] **C.** `top_two[2]` is `[91, 94]`
- [ ] **D.** `sorted(scores)` modifies the lists inside `team_scores` in place

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `sorted([88, 92, 79])` is `[79, 88, 92]`, and `[-2:]` gives `[88, 92]`.
- **Option B (Correct):** `sorted([75, 80, 82])[-2:]` gives `[80, 82]`.
- **Option C (Correct):** `sorted([91, 85, 94])[-2:]` gives `[91, 94]`.
- **Option D (Incorrect):** Built-in `sorted()` returns a new sorted list and leaves the original lists in `team_scores` unchanged (unlike `.sort()`).

</details>

---

### 115. Question

```python
# Synthesis: File I/O + JSON + Slicing
import json

payload = '{"items": [10, 20, 30, 40, 50, 60], "meta": {"ok": true}}'
obj = json.loads(payload)
subset = obj["items"][1::2]
```

What is `sum(subset)` when `obj["meta"]["ok"]` is `True`?

- [ ] **A.** `90`
- [ ] **B.** `120`
- [ ] **C.** `100`
- [ ] **D.** `60`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `90` is `sum([10, 30, 50])` from `[0::2]`, not `[1::2]`.
- **Option B (Correct):** `obj["items"][1::2]` starts at index `1` (`20`) and steps by `2`, yielding `[20, 40, 60]`. Their sum is `20 + 40 + 60 = 120`.
- **Option C (Incorrect):** `100` does not match any valid stride-2 slice of `[10..60]`.
- **Option D (Incorrect):** `60` is only the last element.

</details>

---

### 116. Question

In an end-to-end pipeline, `safe_api_call()` retries up to `retries=3` times with `timeout=10` seconds per request. If all 3 attempts hit `requests.exceptions.Timeout` (which sleeps `2` seconds after each timeout), what is the total worst-case elapsed time before `safe_api_call()` returns `None`?

- [ ] **A.** `10` seconds
- [ ] **B.** `30` seconds
- [ ] **C.** `34` seconds
- [ ] **D.** `36` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `10` seconds covers only 1 timeout without retries or sleep.
- **Option B (Incorrect):** `30` seconds counts the `3 × 10 = 30` s timeouts but omits the `time.sleep(2)` calls in the `except` block.
- **Option C (Incorrect):** `34` seconds assumes the final timeout skips `time.sleep(2)`, whereas in the `Pre-Notes.md` code `except Timeout: time.sleep(2)` executes on all 3 iterations.
- **Option D (Correct):** Each of the 3 iterations waits `10` s for timeout + `2` s in `time.sleep(2)` = `12` s per attempt, so `3 × 12 = 36` seconds total.

</details>

---

### 117. Question

```python
import json

entries = [
    {"city": "Mumbai", "rain": {"1h": 4.2}},
    {"city": "Delhi"},
    {"city": "Pune", "rain": {}},
]
total_rain = sum(e.get("rain", {}).get("1h", 0) for e in entries)
```

What does `total_rain` evaluate to?

- [ ] **A.** `4.2`
- [ ] **B.** `0`
- [ ] **C.** `KeyError: 'rain'`
- [ ] **D.** `TypeError: unsupported operand type(s) for +: 'float' and 'NoneType'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Mumbai yields `4.2`; Delhi misses `"rain"` so `.get("rain", {})` returns `{}` and `.get("1h", 0)` returns `0`; Pune has `"rain": {}` so `.get("1h", 0)` returns `0`. Sum = `4.2 + 0 + 0 = 4.2`.
- **Option B (Incorrect):** Mumbai contributes `4.2`.
- **Option C (Incorrect):** `.get()` prevents `KeyError`.
- **Option D (Incorrect):** Passing default `0` to `.get("1h", 0)` prevents `None` from being returned.

</details>

---

### 118. Question

```python
with open("report.csv", "w") as f:
    f.writelines(["id,score\n", "1,90\n", "2,85\n"])

with open("report.csv", "r") as f:
    text = f.read()
```

What is `len(text)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `19`

#### Explanations:
1. `"id,score\n"` = `9` characters.
2. `"1,90\n"` = `5` characters.
3. `"2,85\n"` = `5` characters.
4. Total = `9 + 5 + 5 = 19` characters.

</details>

---

### 119. Question

```python
from pathlib import Path

base = Path("projects") / "weather_app"
cfg_path = base / "config" / "settings.json"
```

Which statements about `cfg_path` are true? (Choose all that apply)

- [ ] **A.** `len(cfg_path.parts)` is `4`
- [ ] **B.** `cfg_path.parent.name` is `"config"`
- [ ] **C.** `cfg_path.parent.parent` equals `Path("projects/weather_app")`
- [ ] **D.** `cfg_path.suffix` is `"json"` (without the dot)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `cfg_path.parts` is `('projects', 'weather_app', 'config', 'settings.json')`, which has length `4`.
- **Option B (Correct):** `cfg_path.parent` is `projects/weather_app/config`, so `.name` is `"config"`.
- **Option C (Correct):** Going up two `.parent` levels lands on `Path("projects/weather_app")`.
- **Option D (Incorrect):** `pathlib` `.suffix` always includes the leading period: `".json"`.

</details>

---

### 120. Question

A pipeline script reads `config.json`, calls an API 3 times, parses each response with `response.json()`, and writes 3 output files using `with open(..., "w")`. Which statements correctly classify the Python types produced at each stage? (Choose all that apply)

- [ ] **A.** `with open("config.json", "r") as f:` binds `f` to a `_io.TextIOWrapper`
- [ ] **B.** `config = json.load(f)` produces a `dict` (assuming the root JSON is `{...}`)
- [ ] **C.** `response.text` produces a `str`, whereas `response.json()` produces a `dict` or `list`
- [ ] **D.** `json.dump(output, f, indent=2)` returns the saved `dict` so you can inspect it immediately

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `open()` returns a `_io.TextIOWrapper` file handle.
- **Option B (Correct):** `json.load()` deserializes a JSON object into a Python `dict`.
- **Option C (Correct):** `response.text` is raw `str`, while `response.json()` parses JSON into native Python objects (`dict` or `list`).
- **Option D (Incorrect):** `json.dump()` writes to the file stream and returns `None`.

</details>

---

### 121. Question

```python
import json

raw = '{"user": {"id": 42, "roles": ["admin", "ml_eng"]}, "active": true}'
parsed = json.loads(raw)
roles_copy = parsed["user"]["roles"][:]
roles_alias = parsed["user"]["roles"]
roles_alias.append("viewer")
```

What are `len(parsed["user"]["roles"])` and `len(roles_copy)` after the code runs?

- [ ] **A.** `3` and `2`
- [ ] **B.** `3` and `3`
- [ ] **C.** `2` and `2`
- [ ] **D.** `2` and `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `roles_copy` used slice copying `[:]`, preserving the 2-element list `["admin", "ml_eng"]`. `roles_alias` used direct assignment `=`, so `roles_alias.append("viewer")` mutated `parsed["user"]["roles"]` to length `3`.
- **Option B (Incorrect):** `roles_copy` is an independent slice copy and stays length `2`.
- **Option C (Incorrect):** `roles_alias` mutates the original list in `parsed` to length `3`.
- **Option D (Incorrect):** The lengths are `3` for `parsed["user"]["roles"]` and `2` for `roles_copy`, not the reverse.

</details>

---

### 122. Question

```python
# Synthesis: Slicing + JSON serialization
import json

nums = [10, 20, 30, 40, 50]
payload = json.dumps({"rev": nums[::-1], "step2": nums[::2]})
restored = json.loads(payload)
```

What does `restored["rev"][1] + restored["step2"][-1]` evaluate to?

- [ ] **A.** `70`
- [ ] **B.** `90`
- [ ] **C.** `60`
- [ ] **D.** `50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `70` results from adding `20 + 50` instead of `40 + 50`.
- **Option B (Correct):** `nums[::-1]` is `[50, 40, 30, 20, 10]`, so index `1` is `40`. `nums[::2]` is `[10, 30, 50]`, so index `-1` is `50`. After JSON round-trip, `40 + 50 = 90`.
- **Option C (Incorrect):** `60` results from adding `10 + 50`.
- **Option D (Incorrect):** `50` omits `restored["rev"][1]`.

</details>

---

### 123. Question

You are debugging a script that executes these four steps in sequence: (1) loads `.env` using `load_dotenv()`, (2) reads `config.json` with `json.load()`, (3) calls `requests.get(url, headers={"Authorization": f"Bearer {api_key}"}, timeout=10)`, and (4) writes `response.json()` to disk using `json.dump()`. If Step 3 returns `status_code == 401`, which root causes should you investigate first? (Choose all that apply)

- [ ] **A.** `MY_API_KEY` is missing or misspelled in `.env`, causing `os.environ.get("MY_API_KEY")` to return `None` (`"Bearer None"`)
- [ ] **B.** The API key inside `.env` was revoked or expired on the provider dashboard
- [ ] **C.** The `Authorization` header format required by the API differs from `Bearer <key>`
- [ ] **D.** `json.dump()` in Step 4 failed to pass `indent=2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** If `.env` lacks `MY_API_KEY`, `os.environ.get()` returns `None`, sending `"Bearer None"` and triggering HTTP `401 Unauthorized`.
- **Option B (Correct):** A revoked or expired API key results in `401`.
- **Option C (Correct):** Sending credentials in the wrong header name/scheme causes `401`.
- **Option D (Incorrect):** Step 4 hasn't even run cleanly yet, and `indent=2` has nothing to do with HTTP `401` authentication.

</details>

---

### 124. Question

```python
with open("data.txt", "r") as f:
    lines = f.readlines()

# Count total characters across lines 0..7 (single-letter lines) and line 12 ('YZ') after .strip()
count = sum(len(x.strip()) for x in lines[:8]) + len(lines[12].strip())
```

Using the 13-line `data.txt` (`A`–`H` on lines 0–7, `IJKL`..`UVWX` on lines 8–11, `YZ` on line 12), what integer value does `count` equal? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
1. `lines[:8]` contains 8 single-letter lines (`'A\n'` through `'H\n'`), each with `.strip()` length `1` → `8 × 1 = 8`.
2. `lines[12]` is `'YZ'`, with `.strip()` length `2`.
3. `count = 8 + 2 = 10`.

</details>

---

### 125. Question

Which checklist accurately captures the complete lifecycle of building a production-ready File + JSON + API integration in Python? (Choose all that apply)

- [ ] **A.** Manage file paths portably via `pathlib.Path` and ensure parent directories exist with `.mkdir(parents=True, exist_ok=True)`
- [ ] **B.** Always use `with open(...)` so file streams close automatically on both normal completion and exceptions
- [ ] **C.** Protect API credentials in `.env` (excluded via `.gitignore`), pass `timeout` on `requests` calls, verify `status_code == 200` before `.json()`, and handle `429` with backoff
- [ ] **D.** Navigate nested API JSON safely using `.get()` fallbacks, flatten records for analysis, and persist outputs with `json.dump(..., indent=2)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Portable paths and defensive directory creation prevent `FileNotFoundError` across OS environments.
- **Option B (Correct):** Context managers guarantee safe resource cleanup.
- **Option C (Correct):** Secret hygiene, timeouts, status verification, and `429` backoff form the core of reliable, ethical API engineering.
- **Option D (Correct):** Safe `.get()` access, record flattening, and structured `json.dump()` persistence complete the Disk → Network → Disk workflow.

</details>
