# Calculation & Execution Tracing Test — File Handling, JSON & APIs (50 Questions)

### 1. Question

```python
with open("metrics.txt", "w") as f:
    f.writelines(["Accuracy: 0.94\n", "Precision: 0.91\n", "Recall: 0.88\n"])

with open("metrics.txt", "r") as f:
    content = f.read()
```

What exact integer does `len(content)` return?

- [ ] **A.** `42`
- [ ] **B.** `45`
- [ ] **C.** `48`
- [ ] **D.** `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `42` omits the three `\n` characters (`45 − 3 = 42`).
- **Option B (Correct):** `"Accuracy: 0.94\n"` (15 chars) + `"Precision: 0.91\n"` (16 chars) + `"Recall: 0.88\n"` (14 chars) = `15 + 16 + 14 = 45` characters.
- **Option C (Incorrect):** `48` overcounts by 3 characters.
- **Option D (Incorrect):** `3` is `len(f.readlines())` (line count), not `len(f.read())` (character count).

</details>

---

### 2. Question

```python
with open("data.txt", "rb") as f:
    raw = f.read()
```

On Windows, `data.txt` holds 26 ASCII uppercase letters (`A`–`Z`) across 13 lines (`A`..`H`, `IJKL`, `MNOP`, `QRST`, `UVWX`, `YZ`) with `\r\n` endings on the first 12 lines and no trailing newline after `YZ`. How many bytes does `len(raw)` equal?

- [ ] **A.** `26`
- [ ] **B.** `38`
- [ ] **C.** `50`
- [ ] **D.** `52`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `26` counts only the 26 letters and ignores the 12 `\r\n` line endings.
- **Option B (Incorrect):** `38` is the text-mode character count (`26 + 12`), where `\r\n` is normalized to `\n`.
- **Option C (Correct):** Binary mode `'rb'` preserves raw CRLF bytes: `26` letter bytes + `12 × 2` (`\r\n`) bytes = `50` bytes.
- **Option D (Incorrect):** `52` assumes a 13th `\r\n` after `YZ`, which does not exist in `data.txt`.

</details>

---

### 3. Question

```python
import json

d = {"name": "Riya", "score": 91, "passed": True}
s_compact = json.dumps(d)
```

Note that `json.dumps(d)` puts one space after each `:` and `,` by default. What is `len(s_compact)`?

- [ ] **A.** `41`
- [ ] **B.** `45`
- [ ] **C.** `49`
- [ ] **D.** `53`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `41` omits the 4 spaces after colons/commas (`45 − 4`).
- **Option B (Correct):** `s_compact` is `'{"name": "Riya", "score": 91, "passed": true}'`, which contains exactly `45` characters.
- **Option C (Incorrect):** `49` overcounts by 4 characters.
- **Option D (Incorrect):** `53` is the length when `indent=2` is used (`len(json.dumps(d, indent=2)) == 53`).

</details>

---

### 4. Question

```python
nums = [10, 20, 30, 40, 50, 60, 70, 80]
sub = nums[1:7:2]
```

What is `sum(sub)`?

- [ ] **A.** `100`
- [ ] **B.** `120`
- [ ] **C.** `140`
- [ ] **D.** `160`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `100` corresponds to `20 + 80` or misindexed slicing.
- **Option B (Correct):** `nums[1:7:2]` selects indices `1, 3, 5` → `[20, 40, 60]`. Their sum is `20 + 40 + 60 = 120`.
- **Option C (Incorrect):** `140` wrongly includes index 7 (`80`) or starts at `40`.
- **Option D (Incorrect):** `160` sums `[10, 30, 50, 70]` (`nums[0:8:2]`).

</details>

---

### 5. Question

```python
# From Pre-Notes.md Section E
temp_kelvin = 305.15
temp_celsius = temp_kelvin - 273.15
```

What is `temp_celsius` in °C?

- [ ] **A.** `31.0`
- [ ] **B.** `32.0`
- [ ] **C.** `32.15`
- [ ] **D.** `578.3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `304.15 − 273.15 = 31.0`.
- **Option B (Correct):** `305.15 − 273.15 = 32.0` °C (as shown in `Pre-Notes.md`).
- **Option C (Incorrect):** The `.15` decimal parts cancel cleanly (`305.15 − 273.15 = 32.0`).
- **Option D (Incorrect):** `578.3` adds `273.15` instead of subtracting.

</details>

---

### 6. Question

```python
import time

# Exponential backoff rule from safe_api_call(): time.sleep(2 ** attempt)
# Suppose HTTP 429 occurs on attempt = 4.
sleep_sec = 2 ** 4
```

How many seconds does `time.sleep(2 ** attempt)` pause on `attempt = 4`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `16`

#### Explanations:
1. Using the exponential backoff formula `2 ** attempt` with `attempt = 4`:
2. `2⁴ = 16` seconds.

</details>

---

### 7. Question

```python
from pathlib import Path

p = Path("sessions") / "1" / "data" / "forecast_results.json"
```

How many components are in `p.parts`, and how many `Path` objects are yielded by `list(p.parents)`?

- [ ] **A.** `4` parts and `4` parents (`sessions/1/data`, `sessions/1`, `sessions`, `.`)
- [ ] **B.** `4` parts and `3` parents
- [ ] **C.** `3` parts and `4` parents
- [ ] **D.** `5` parts and `4` parents

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p.parts` is `('sessions', '1', 'data', 'forecast_results.json')` (length `4`), and `p.parents` yields `Path('sessions/1/data')`, `Path('sessions/1')`, `Path('sessions')`, and `Path('.')` (length `4`).
- **Option B (Incorrect):** `p.parents` includes `Path('.')` as the final relative root, making 4 parents rather than 3.
- **Option C (Incorrect):** `p.parts` includes the filename `forecast_results.json`, giving 4 parts.
- **Option D (Incorrect):** There are 4 path segments, not 5.

</details>

---

### 8. Question

```python
all_students = list(range(1, 181))  # Roll numbers 1..180
section_b = all_students[60:120]
```

Which numerical facts about `section_b` are accurate? (Choose all that apply)

- [ ] **A.** `len(section_b)` equals `60`
- [ ] **B.** `section_b[0]` equals `61`
- [ ] **C.** `section_b[-1]` equals `120`
- [ ] **D.** `section_b[-1] - section_b[0]` equals `60`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Slice length is `stop − start = 120 − 60 = 60`.
- **Option B (Correct):** Index `60` holds roll number `61`.
- **Option C (Correct):** Index `119` (the last included index before `120`) holds roll number `120`.
- **Option D (Incorrect):** `120 − 61 = 59`, not `60`.

</details>

---

### 9. Question

```python
with open("items.csv", "w") as f:
    f.writelines(["item,qty\n", "pen,10\n", "book,5\n"])

with open("items.csv", "r") as f:
    text = f.read()
```

What is `len(text)`?

- [ ] **A.** `20`
- [ ] **B.** `23`
- [ ] **C.** `25`
- [ ] **D.** `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `20` omits the 3 `\n` newline characters.
- **Option B (Correct):** `"item,qty\n"` (`9`) + `"pen,10\n"` (`7`) + `"book,5\n"` (`7`) = `9 + 7 + 7 = 23` characters.
- **Option C (Incorrect):** `25` overcounts by 2 characters.
- **Option D (Incorrect):** `3` is the line count, not the character count.

</details>

---

### 10. Question

An API enforces a rate limit of 45 requests per minute. How many seconds is the minimum uniform interval required between consecutive requests (`60 ÷ rate_limit`) to never exceed this limit?

- [ ] **A.** `0.75` seconds
- [ ] **B.** `1.25` seconds
- [ ] **C.** `1.33` seconds (4/3 seconds)
- [ ] **D.** `1.50` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `45 ÷ 60 = 0.75` requests per second, which is the rate, not the interval per request.
- **Option B (Incorrect):** `60 ÷ 1.25 = 48` requests/minute, which exceeds the 45 req/min limit.
- **Option C (Correct):** Minimum interval = `60 seconds ÷ 45 requests = 4/3 ≈ 1.333...` seconds per request.
- **Option D (Incorrect):** `1.50` seconds gives 40 requests/minute, which is slower than the maximum allowed 45 req/min pace.

</details>

---

### 11. Question

```python
with open("log.txt", "w") as f:
    f.write("A\nB\nC")

with open("log.txt", "r") as f:
    lines = f.readlines()
```

What are `len(lines)` and `len(lines[-1])`?

- [ ] **A.** `3` and `1`
- [ ] **B.** `3` and `2`
- [ ] **C.** `1` and `5`
- [ ] **D.** `4` and `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"A\nB\nC"` splits into `['A\n', 'B\n', 'C']`. Thus `len(lines)` is `3`, and `lines[-1]` is `'C'` (no trailing `\n`), which has length `1`.
- **Option B (Incorrect):** `'C'` has no trailing `\n`, so `len('C') == 1`, not `2`.
- **Option C (Incorrect):** `f.readlines()` splits on `\n` into 3 list items, not 1.
- **Option D (Incorrect):** There are 3 lines, not 4.

</details>

---

### 12. Question

```python
import json

payload = '{"a": [1, 2, 3], "b": {"x": 10, "y": 20}}'
obj = json.loads(payload)
result = sum(obj["a"]) + obj["b"]["x"] * obj["b"]["y"]
```

What does `result` evaluate to?

- [ ] **A.** `36`
- [ ] **B.** `206`
- [ ] **C.** `203`
- [ ] **D.** `66`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `6 + 10 + 20 = 36` adds `x` and `y` instead of multiplying them.
- **Option B (Correct):** `sum([1, 2, 3]) = 6`, and `10 × 20 = 200`, so `6 + 200 = 206`.
- **Option C (Incorrect):** `203` uses `len(obj["a"])` (`3`) instead of `sum(obj["a"])` (`6`).
- **Option D (Incorrect):** `66` miscomputes the product.

</details>

---

### 13. Question

```python
word = "FILEHANDLING"
slice_1 = word[4:8]
slice_2 = word[-4:]
```

What are `len(slice_1)`, `len(slice_2)`, and `slice_1 + slice_2`?

- [ ] **A.** `4`, `4`, and `"HANDLING"`
- [ ] **B.** `5`, `4`, and `"HANDLING"`
- [ ] **C.** `4`, `3`, and `"HANDING"`
- [ ] **D.** `4`, `4`, and `"EHANLING"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Indices `4, 5, 6, 7` of `"FILEHANDLING"` are `"HAND"` (`len = 4`), and the last 4 characters `[-4:]` are `"LING"` (`len = 4`). Concatenating yields `"HANDLING"`.
- **Option B (Incorrect):** `8 − 4 = 4`, not `5`.
- **Option C (Incorrect):** `word[-4:]` extracts 4 characters, not 3.
- **Option D (Incorrect):** Index 4 is `'H'` (0=`F`, 1=`I`, 2=`L`, 3=`E`, 4=`H`).

</details>

---

### 14. Question

```python
# Paginated API calculation
total_records = 340
page_size = 50
```

If each API call returns at most `page_size = 50` records, how many total API requests are needed to fetch all `340` records, and how many records are on the final page?

- [ ] **A.** `6` requests, `40` records on the final page
- [ ] **B.** `7` requests, `40` records on the final page
- [ ] **C.** `7` requests, `50` records on the final page
- [ ] **D.** `8` requests, `40` records on the final page

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `6 × 50 = 300` records, leaving 40 records unfetched.
- **Option B (Correct):** `340 ÷ 50 = 6` full pages (300 records) + `1` partial final page containing `340 % 50 = 40` records, totaling `7` API requests.
- **Option C (Incorrect):** Only 40 records remain for page 7 (`340 − 300 = 40`).
- **Option D (Incorrect):** 8 requests are unnecessary (`7 × 50 = 350 ≥ 340`).

</details>

---

### 15. Question

```python
with open("quotes.txt", "w") as f:
    f.writelines(["one", "two", "three"])

with open("quotes.txt", "r") as f:
    lines = f.readlines()
```

Because none of the strings in `writelines()` end with `\n`, what is `len(lines)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1`

#### Explanations:
1. `f.writelines(["one", "two", "three"])` concatenates the three strings without inserting newlines, writing `"onetwothree"` onto a single line.
2. `f.readlines()` returns `["onetwothree"]`, which has length `1`.

</details>

---

### 16. Question

```python
grades = {"math": 88, "science": 92, "english": 79, "cs": 97}
avg = sum(grades.values()) / len(grades)
```

What is the exact value of `avg`?

- [ ] **A.** `88.5`
- [ ] **B.** `89.0`
- [ ] **C.** `89.5`
- [ ] **D.** `90.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `88.5` corresponds to a sum of `354`, whereas `88 + 92 + 79 + 97 = 356`.
- **Option B (Correct):** `(88 + 92 + 79 + 97) / 4 = 356 / 4 = 89.0`.
- **Option C (Incorrect):** `89.5` corresponds to a sum of `358`.
- **Option D (Incorrect):** `90.0` corresponds to a sum of `360`.

</details>

---

### 17. Question

```python
import json

d = {"city": "Mumbai", "temp": 32.0, "rain": False}
compact_len = len(json.dumps(d))
pretty_len = len(json.dumps(d, indent=4))
```

Which values match `compact_len`, `pretty_len`, and `pretty_len - compact_len`? (Choose all that apply)

- [ ] **A.** `compact_len` is `47`
- [ ] **B.** `pretty_len` is `61`
- [ ] **C.** `pretty_len - compact_len` is `14`
- [ ] **D.** `pretty_len - compact_len` is `10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `'{"city": "Mumbai", "temp": 32.0, "rain": false}'` has `47` characters.
- **Option B (Correct):** With `indent=4`, the JSON spans 5 lines (`{` + 3 indented key-value lines with 4 leading spaces each + `}`), totaling `61` characters.
- **Option C (Correct):** `61 − 47 = 14` extra whitespace/newline characters.
- **Option D (Incorrect):** The difference is `14`, not `10`.

</details>

---

### 18. Question

```python
# Timeout calculation
# A pipeline fetches 12 endpoints sequentially with timeout=10.
# 10 endpoints succeed in 0.4 s each; 2 endpoints hang and trigger Timeout.
```

Assuming no retries after a `Timeout`, what is the total network wait time across all 12 calls?

- [ ] **A.** `14.0` seconds
- [ ] **B.** `24.0` seconds
- [ ] **C.** `28.0` seconds
- [ ] **D.** `120.0` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `10 × 0.4 + 1 × 10 = 14.0` counts only 1 timeout instead of 2.
- **Option B (Correct):** `10 × 0.4 s = 4.0 s` for the successful calls + `2 × 10.0 s = 20.0 s` for the two timeouts = `24.0` seconds total.
- **Option C (Incorrect):** `28.0` adds `4` extra seconds (e.g., assuming 2-second sleeps that weren't configured).
- **Option D (Incorrect):** `120.0` assumes all 12 calls timed out.

</details>

---

### 19. Question

```python
nested = {
    "a": [10, 20, {"k": [100, 200, 300]}],
    "b": {"m": 5, "n": [7, 8]}
}
val = nested["a"][2]["k"][-2] + nested["b"]["n"][0]
```

What integer does `val` equal?

- [ ] **A.** `107`
- [ ] **B.** `207`
- [ ] **C.** `308`
- [ ] **D.** `208`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `nested["a"][2]["k"][0]` is `100`, not `[-2]`.
- **Option B (Correct):** `nested["a"][2]["k"][-2]` is `200`, and `nested["b"]["n"][0]` is `7`, so `200 + 7 = 207`.
- **Option C (Incorrect):** `300 + 8 = 308` uses `[-1]` and `[1]` instead of `[-2]` and `[0]`.
- **Option D (Incorrect):** `200 + 8 = 208` uses `n[1]` instead of `n[0]`.

</details>

---

### 20. Question

```python
# Computing memory/size of JSON output list
records = [{"id": i, "ok": True} for i in range(1, 6)]
```

How many total dictionaries and how many total key-value pairs exist inside `records`?

- [ ] **A.** `5` dictionaries and `10` key-value pairs
- [ ] **B.** `6` dictionaries and `12` key-value pairs
- [ ] **C.** `5` dictionaries and `5` key-value pairs
- [ ] **D.** `4` dictionaries and `8` key-value pairs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `range(1, 6)` produces 5 integers (`1, 2, 3, 4, 5`), creating `5` dicts each with `2` keys (`"id"`, `"ok"`), totaling `5 × 2 = 10` key-value pairs.
- **Option B (Incorrect):** `range(1, 6)` stops before `6`, so there are 5 items, not 6.
- **Option C (Incorrect):** Each dict has 2 keys, not 1.
- **Option D (Incorrect):** `range(1, 6)` has 5 elements (`6 − 1 = 5`).

</details>

---

### 21. Question

```python
import time

def run_with_backoff(statuses):
    total_sleep = 0
    for attempt, code in enumerate(statuses):
        if code == 200:
            return "OK", total_sleep
        elif code == 429:
            wait = 2 ** attempt
            total_sleep += wait
        else:
            return "FAIL", total_sleep
    return "EXHAUSTED", total_sleep

outcome = run_with_backoff([429, 429, 429, 429, 200])
```

What does `outcome` equal after tracing all iterations?

- [ ] **A.** `("OK", 15)`
- [ ] **B.** `("OK", 16)`
- [ ] **C.** `("OK", 31)`
- [ ] **D.** `("EXHAUSTED", 31)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `attempt=0` (`429`) adds `2⁰=1`; `attempt=1` (`429`) adds `2¹=2`; `attempt=2` (`429`) adds `2²=4`; `attempt=3` (`429`) adds `2³=8`; `attempt=4` (`200`) returns `("OK", 1+2+4+8) = ("OK", 15)`.
- **Option B (Incorrect):** `16` is `2⁴` alone, not the cumulative sum `1 + 2 + 4 + 8`.
- **Option C (Incorrect):** `31` includes `2⁴ = 16`, which does not execute because `attempt=4` has status `200`.
- **Option D (Incorrect):** `attempt=4` succeeds with `200`, returning `"OK"`.

</details>

---

### 22. Question

```python
# Multi-step file mode trace
with open("pipeline.log", "w") as f:
    f.writelines(["line1\n", "line2\n", "line3\n"])

with open("pipeline.log", "a") as f:
    f.write("line4\n")

with open("pipeline.log", "w") as f:
    f.write("reset\n")

with open("pipeline.log", "a") as f:
    f.writelines(["a\n", "bb\n"])

with open("pipeline.log", "r") as f:
    content = f.read()
    f.seek(0)
    line_count = len(f.readlines())
```

Which statements accurately report `len(content)` and `line_count` at the end? (Choose all that apply)

- [ ] **A.** `line_count` equals `3`
- [ ] **B.** `len(content)` equals `11`
- [ ] **C.** `len(content)` equals `30`
- [ ] **D.** Re-opening in `'w'` mode in block 3 erased the 4 prior lines (`line1`–`line4`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** After block 3 resets the file to `"reset\n"`, block 4 appends `"a\n"` and `"bb\n"`, yielding `3` lines.
- **Option B (Correct):** `"reset\n"` (6 chars) + `"a\n"` (2 chars) + `"bb\n"` (3 chars) = `6 + 2 + 3 = 11` characters.
- **Option C (Incorrect):** Block 3 opened in `'w'` mode, wiping the first 4 lines so they do not contribute to `len(content)`.
- **Option D (Correct):** Mode `'w'` truncates existing file contents before writing `"reset\n"`.

</details>

---

### 23. Question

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

s_compact = json.dumps(config)
s_pretty = json.dumps(config, indent=2)
extra_chars = len(s_pretty) - len(s_compact)
```

Given `len(s_compact) == 214` and `len(s_pretty) == 258`, what is `extra_chars`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `44`

#### Explanations:
1. `len(s_pretty) = 258` characters (formatted across 15 lines with `indent=2`).
2. `len(s_compact) = 214` characters (single line).
3. `extra_chars = 258 − 214 = 44` extra characters of newlines and indentation spaces.

</details>

---

### 24. Question

A data pipeline fetches weather forecasts for 240 cities from an API limited to 60 requests per minute. Each request takes 0.25 seconds of network latency, and we throttle by sleeping `0.75` seconds after each call (1.0 second total cycle per request). Additionally, 10% of calls receive `429` once and retry once after sleeping `2⁰ = 1` second (+0.25 s retry network call). What is the total pipeline runtime in seconds?

- [ ] **A.** `240.0` seconds
- [ ] **B.** `264.0` seconds
- [ ] **C.** `270.0` seconds
- [ ] **D.** `300.0` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `240.0` seconds omits the 24 retries (`10% × 240 = 24`).
- **Option B (Incorrect):** `264.0` adds `24 × 1.0 = 24` s for the `1` s retry sleeps, omitting the `24 × 0.25 = 6.0` s retry network latency.
- **Option C (Correct):** Base 240 requests = `240 × (0.25 + 0.75) = 240.0` s. Retries = `0.10 × 240 = 24` retries, each adding `1.0 s (sleep) + 0.25 s (network) = 1.25 s`, so `24 × 1.25 = 30.0` s. Total = `240.0 + 30.0 = 270.0` seconds.
- **Option D (Incorrect):** `300.0` overestimates retry overhead.

</details>

---

### 25. Question

```python
a = [10, 20, 30]
b = a
c = a[:]
d = a.copy()

b.append(40)
c.append(50)
a[0] = 99
d.pop()

total = sum(a) + sum(b) + sum(c) + sum(d)
```

What is the exact value of `total`?

- [ ] **A.** `488`
- [ ] **B.** `518`
- [ ] **C.** `538`
- [ ] **D.** `429`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `488` omits `sum(d) = 30` (`518 − 30`).
- **Option B (Correct):** `a` and `b` alias the same list (`[99, 20, 30, 40]`, `sum = 189` each); `c` is an independent slice copy (`[10, 20, 30, 50]`, `sum = 110`); `d` is an independent `.copy()` popped once (`[10, 20]`, `sum = 30`). Total = `189 + 189 + 110 + 30 = 518`.
- **Option C (Incorrect):** `538` adds `20` too much.
- **Option D (Incorrect):** `429` assumes `b` was an independent copy (`[10, 20, 30, 40]`, `sum = 100`) instead of an alias of `a` (`189`).

</details>

---

### 26. Question

```python
weather_resp = {
    "city": "Mumbai",
    "weather": [{"main": "Clouds", "desc": "scattered"}],
    "main": {"temp": 305.15, "humidity": 78},
    "wind": {"speed": 5.1, "deg": 240}
}
```

Counting all keys across every dictionary in `weather_resp` (top-level + inner dicts inside `"weather"`, `"main"`, and `"wind"`), how many dictionary keys exist in total?

- [ ] **A.** `4`
- [ ] **B.** `7`
- [ ] **C.** `10`
- [ ] **D.** `11`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4` counts only the top-level keys (`"city"`, `"weather"`, `"main"`, `"wind"`).
- **Option B (Incorrect):** `7` counts only the leaf scalar values (`"Mumbai"`, `"Clouds"`, `"scattered"`, `305.15`, `78`, `5.1`, `240`) rather than all dictionary keys.
- **Option C (Correct):** Top-level (`4`: `"city"`, `"weather"`, `"main"`, `"wind"`) + `weather[0]` (`2`: `"main"`, `"desc"`) + `main` (`2`: `"temp"`, `"humidity"`) + `wind` (`2`: `"speed"`, `"deg"`) = `4 + 2 + 2 + 2 = 10` total dictionary keys.
- **Option D (Incorrect):** `11` overcounts by 1 key.

</details>

---

### 27. Question

```python
import json

city_obj = {"city": "दिल्ली"}  # 6 Devanagari Unicode characters
s_ascii = json.dumps(city_obj)
s_unicode = json.dumps(city_obj, ensure_ascii=False)
```

Because `ensure_ascii=True` (default) encodes each non-ASCII character as a 6-character `\uXXXX` escape sequence, how many characters longer is `s_ascii` than `s_unicode` (`len(s_ascii) - len(s_unicode)`)?

- [ ] **A.** `24`
- [ ] **B.** `30`
- [ ] **C.** `36`
- [ ] **D.** `48`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `24` undercounts the extra characters per escaped code point.
- **Option B (Correct):** Each of the `6` Devanagari characters becomes `6` ASCII characters (`\uXXXX`) instead of `1` Unicode character, adding `6 − 1 = 5` extra characters per character: `6 × 5 = 30` extra characters (`48 − 18 = 30`).
- **Option C (Incorrect):** `36` (`6 × 6`) forgets to subtract the 6 original character positions.
- **Option D (Incorrect):** `48` is the full `len(s_ascii)`, not the difference.

</details>

---

### 28. Question

```python
# Comparing CSV file sizes written via writelines()
rows_v1 = [
    "product,price,category\n",
    "laptop,65000,tech\n",
    "mouse,900,tech\n",
    "desk,furniture\n",
]
rows_v2 = [
    "Product, Price, Category\n",
    "Laptop,65000,Tech\n",
    "Mouse,900,Tech\n",
    "Desk,12000,Furniture\n",
]
```

Which quantitative statements about `"".join(rows_v1)` and `"".join(rows_v2)` are accurate? (Choose all that apply)

- [ ] **A.** `len("".join(rows_v1))` equals `71`
- [ ] **B.** `len("".join(rows_v2))` equals `79`
- [ ] **C.** `rows_v2` is `8` characters longer than `rows_v1`
- [ ] **D.** Both `rows_v1` and `rows_v2` produce `5` lines when read back with `readlines()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `23 + 18 + 15 + 15 = 71` characters (from `Notes.md`).
- **Option B (Correct):** `25 + 18 + 15 + 21 = 79` characters (from `python_basics_6.ipynb` Cell 61).
- **Option C (Correct):** `79 − 71 = 8` characters (+2 spaces in header + 6 characters for `"12000,"`).
- **Option D (Incorrect):** Both lists have 4 strings each ending with `\n`, so `f.readlines()` returns `4` lines, not `5`.

</details>

---

### 29. Question

An API client calls `safe_api_call(url, retries=5)` where `timeout=8` seconds per call and `429` waits `2 ** attempt` seconds. In one run, `attempt=0` times out (sleeps `2` s), `attempt=1` returns `429` immediately (`0.0` s network time), `attempt=2` times out (sleeps `2` s), `attempt=3` returns `429` immediately (`0.0` s network time), and `attempt=4` returns `200` in `0.5` seconds. What is the total elapsed time in seconds across this run? (Enter a number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `30.5`

#### Explanations:
1. `attempt = 0`: `Timeout` (`8.0` s) + sleep (`2.0` s) = `10.0` s.
2. `attempt = 1`: `429` (`0.0` s) + backoff sleep (`2¹ = 2.0` s) = `2.0` s.
3. `attempt = 2`: `Timeout` (`8.0` s) + sleep (`2.0` s) = `10.0` s.
4. `attempt = 3`: `429` (`0.0` s) + backoff sleep (`2³ = 8.0` s) = `8.0` s.
5. `attempt = 4`: `200` response (`0.5` s).
6. Total elapsed time = `10.0 + 2.0 + 10.0 + 8.0 + 0.5 = 30.5` seconds.

</details>

---

### 30. Question

```python
# Flattening paginated API records
# 40 pages × 15 user records/page; each flattened dict keeps 6 fields.
```

If you flatten all pages into a single list `flat_users` and write it to a CSV with 1 header row, which counts are correct? (Choose all that apply)

- [ ] **A.** `len(flat_users)` is `600`
- [ ] **B.** The flattened table contains `3,600` total field values (`rows × columns`)
- [ ] **C.** The exported CSV file has `601` lines
- [ ] **D.** The exported CSV file has `640` lines

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `40 × 15 = 600` user records.
- **Option B (Correct):** `600 × 6 = 3,600` data cells.
- **Option C (Correct):** `1` header line + `600` data rows = `601` lines.
- **Option D (Incorrect):** Page boundaries do not add extra lines to a flattened CSV.

</details>

---

### 31. Question

```python
with open("metrics.json", "w") as f:
    f.write('{"run": 1, "acc": 0.91}')
```

Now suppose you want to store 500 identical-length 25-character JSON records in a single JSON array file `[record1, ..., record500]` in compact form (`json.dumps(records)` adds `", "` = 2 chars between items and `"[]"` = 2 chars around the array). What is the total character count of the serialized string?

- [ ] **A.** `12,502`
- [ ] **B.** `13,500`
- [ ] **C.** `13,498`
- [ ] **D.** `13,502`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `12,502` omits the 499 `", "` separators (`499 × 2 = 998`).
- **Option B (Correct):** `500` records × `25` chars = `12,500` chars. Between `500` items there are `499` `", "` separators = `499 × 2 = 998` chars. Plus `[` and `]` = `2` chars. Total = `12,500 + 998 + 2 = 13,500` characters.
- **Option C (Incorrect):** `13,498` omits the outer `[` and `]` brackets.
- **Option D (Incorrect):** `13,502` counts `500` separators instead of `499`.

</details>

---

### 32. Question

```python
import json

raw = '[{"temp": 293.15}, {"temp": 298.15}, {"temp": 303.15}, {"temp": 308.15}]'
temps_c = [item["temp"] - 273.15 for item in json.loads(raw)]
mean_c = sum(temps_c) / len(temps_c)
```

What is `mean_c` in °C?

- [ ] **A.** `25.0`
- [ ] **B.** `27.5`
- [ ] **C.** `30.0`
- [ ] **D.** `300.65`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `25.0` is only the second temperature (`298.15 − 273.15`).
- **Option B (Correct):** Subtracting `273.15` gives `[20.0, 25.0, 30.0, 35.0]` °C. Mean = `(20 + 25 + 30 + 35) / 4 = 110 / 4 = 27.5` °C.
- **Option C (Incorrect):** `30.0` is only the third temperature.
- **Option D (Incorrect):** `300.65` is the mean in Kelvin, before subtracting `273.15`.

</details>

---

### 33. Question

Your script needs to fetch 1,000 items from an API that returns `20` items per page and enforces a limit of `10` requests per minute. How many minutes does it take to issue all required page requests at the maximum allowed rate of 10 requests per minute (assuming the first batch of 10 requests fires at `t = 0` and you wait 1 full minute between each batch of 10)?

- [ ] **A.** `4.0` minutes
- [ ] **B.** `4.5` minutes
- [ ] **C.** `5.0` minutes
- [ ] **D.** `50.0` minutes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `1,000 ÷ 20 = 50` total requests = `5` batches of `10` requests. Batch 1 runs at `t = 0` min, Batch 2 at `t = 1` min, Batch 3 at `t = 2` min, Batch 4 at `t = 3` min, and Batch 5 at `t = 4` min → `4.0` minutes elapsed from start to issuing the final batch.
- **Option B (Incorrect):** `4.5` minutes does not align with 1-minute batch boundaries.
- **Option C (Incorrect):** `5.0` minutes wrongly adds an extra 1-minute wait *after* the final batch completes.
- **Option D (Incorrect):** `50.0` minutes corresponds to 1 request/minute instead of 10 requests/minute.

</details>

---

### 34. Question

```python
records = [
    {"id": 1, "rain": {"1h": 2.5}},
    {"id": 2, "rain": {"1h": 0.5}},
    {"id": 3},
    {"id": 4, "rain": {}},
    {"id": 5, "rain": {"1h": 3.0}},
]
vals = [r.get("rain", {}).get("1h", 0) for r in records]
```

What are `sum(vals)` and the count of records where `vals[i] > 0`?

- [ ] **A.** `6.0` and `3`
- [ ] **B.** `6.0` and `5`
- [ ] **C.** `5.5` and `3`
- [ ] **D.** `3.0` and `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `vals` evaluates to `[2.5, 0.5, 0, 0, 3.0]`. Sum = `2.5 + 0.5 + 0 + 0 + 3.0 = 6.0`, and `3` entries are strictly greater than `0`.
- **Option B (Incorrect):** `5` counts all records, including the two `0` defaults.
- **Option C (Incorrect):** `5.5` omits `0.5` from record 2.
- **Option D (Incorrect):** `3.0` omits records 1 and 2.

</details>

---

### 35. Question

```python
# Binary vs text length comparison across 5 files
# Each file has 10 lines separated by CRLF (\r\n) and ends with a CRLF (\r\n).
# Each line has 8 ASCII characters before the line ending.
```

Across all 5 files combined, what is `(total bytes read in 'rb' mode) − (total characters read in 'r' mode)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `50`

#### Explanations:
1. Each file has `10` CRLF (`\r\n`) line endings.
2. In `'rb'` mode, each `\r\n` takes `2` bytes (`10 × 2 = 20` bytes per file + `80` letter bytes = `100` bytes).
3. In `'r'` text mode, universal newlines translate each `\r\n` to `\n` (`1` char), giving `80 + 10 = 90` chars per file.
4. Difference per file = `100 − 90 = 10` (one `\r` per line ending). Across `5` files: `5 × 10 = 50`.

</details>

---

### 36. Question

```python
# Tracing python_basics_6.ipynb Cell 42 with data.txt
with open("data.txt", "r") as f:
    lines = f.readlines()

# lines = ['A\n','B\n','C\n','D\n','E\n','F\n','G\n','H\n','IJKL\n','MNOP\n','QRST\n','UVWX\n','YZ']
sub = lines[2:10:2]
joined = "".join(x.strip() for x in sub)
```

What are `sub` and `len(joined)`?

- [ ] **A.** `['C\n', 'E\n', 'G\n', 'IJKL\n']` and `7`
- [ ] **B.** `['C\n', 'E\n', 'G\n', 'IJKL\n', 'MNOP\n']` and `11`
- [ ] **C.** `['B\n', 'D\n', 'F\n', 'H\n']` and `4`
- [ ] **D.** `['C\n', 'E\n', 'G\n']` and `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `lines[2:10:2]` selects indices `2` (`'C\n'`), `4` (`'E\n'`), `6` (`'G\n'`), and `8` (`'IJKL\n'`), stopping before `10`. Stripping `\n` and joining yields `'CEGIJKL'`, which has length `1 + 1 + 1 + 4 = 7`.
- **Option B (Incorrect):** Index `10` (`'MNOP\n'`) is excluded because `stop = 10` is exclusive.
- **Option C (Incorrect):** Slice starts at index `2` (`'C\n'`), not index `1` (`'B\n'`).
- **Option D (Incorrect):** Index `8` (`'IJKL\n'`) is `< 10`, so it is included.

</details>

---

### 37. Question

```python
# Tracing python_basics_6.ipynb Cells 35 & 38
with open("data.txt", "r") as f:
    a = f.read()
    b = f.read()
    c = f.readlines()
```

After this block executes on the 38-character `data.txt`, what are `len(a)`, `len(b)`, and `len(c)`?

- [ ] **A.** `38`, `0`, `0`
- [ ] **B.** `38`, `38`, `13`
- [ ] **C.** `38`, `0`, `13`
- [ ] **D.** `50`, `0`, `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `a = f.read()` consumes all `38` text-mode characters and moves the cursor to EOF. Subsequent `b = f.read()` returns `""` (`len = 0`), and `c = f.readlines()` returns `[]` (`len = 0`).
- **Option B (Incorrect):** Reading does not rewind the file cursor automatically.
- **Option C (Incorrect):** `f.readlines()` at EOF returns `[]`, not the 13 lines.
- **Option D (Incorrect):** `50` is `'rb'` byte length, whereas `'r'` text mode yields `38` characters.

</details>

---

### 38. Question

```python
# Tracing python_basics_6.ipynb Cells 21-22
word = "python"
out = word[-2::-1] + word[1:4]
```

What exact string and length does `out` evaluate to?

- [ ] **A.** `"ohtypyth"` (`len = 8`)
- [ ] **B.** `"nohtypyth"` (`len = 9`)
- [ ] **C.** `"ohtyptho"` (`len = 8`)
- [ ] **D.** `"ohtyth"` (`len = 6`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `word[-2::-1]` reverses from index `-2` (`'o'`) back to index `0` (`'p'`) → `"ohtyp"` (5 chars). `word[1:4]` extracts `"yth"` (3 chars). Concatenation gives `"ohtypyth"` (`len = 8`).
- **Option B (Incorrect):** `word[-2::-1]` excludes `'n'` at index `-1`.
- **Option C (Incorrect):** `word[1:4]` stops before index `4` (`'o'` is excluded).
- **Option D (Incorrect):** `word[-2::-1]` includes `'p'` at index `0`.

</details>

---

### 39. Question

```python
# Tracing python_basics_6.ipynb Cell 69-70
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
lines = json.dumps(config, indent=2).splitlines()
```

How many lines does `lines` contain (`len(lines)`), and what is `lines[0]`?

- [ ] **A.** `15` lines and `"{"`
- [ ] **B.** `13` lines and `"{"`
- [ ] **C.** `15` lines and `'  "Project": "weather_pipeline",'`
- [ ] **D.** `1` line and `'{"Project": "weather_pipeline", ...}'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `json.dumps(config, indent=2)` spans 15 lines: `{` (1), `"Project"` (2), `"version"` (3), `"cities": [` (4), 3 city lines (5–7), `],` (8), `"settings": {` (9), 3 setting lines (10–12), `},` (13), `"output_path"` (14), `}` (15). `lines[0]` is `"{"`.
- **Option B (Incorrect):** `13` misses the closing `],` and `},` lines or opening brackets.
- **Option C (Incorrect):** `lines[1]` is `'  "Project": "weather_pipeline",'`, whereas `lines[0]` is `"{"`.
- **Option D (Incorrect):** `indent=2` formats multi-line JSON, not 1 line.

</details>

---

### 40. Question

```python
# Tracing list/dict nesting from python_basics_6.ipynb Cell 30
team_scores = {
    "alpha": [88, 92, 79],
    "beta": [75, 80, 82]
}
x = team_scores["alpha"][-2:] + team_scores["beta"][:2]
```

What is `sum(x)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `326`

#### Explanations:
1. `team_scores["alpha"][-2:]` = `[92, 79]`.
2. `team_scores["beta"][:2]` = `[75, 80]`.
3. `x = [92, 79, 75, 80]`.
4. `sum(x) = 92 + 79 + 75 + 80 = 326`.

</details>

---

### 41. Question

```python
# Tracing python_basics_6.ipynb Cell 24-27
products = [
    {"id": 1, "name": "Laptop", "price": 65000, "tags": ["tech", "sale"]},
    {"id": 2, "name": "Mouse", "price": 900, "tags": ["tech"]},
]
code = products[0]["name"][1:4] + products[1]["tags"][0][-2:]
```

What exact string does `code` evaluate to?

- [ ] **A.** `"aptch"`
- [ ] **B.** `"Lapch"`
- [ ] **C.** `"aptec"`
- [ ] **D.** `"ptoec"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `products[0]["name"]` is `"Laptop"`, so `[1:4]` is `"apt"`. `products[1]["tags"][0]` is `"tech"`, so `[-2:]` is `"ch"`. Concatenated: `"aptch"`.
- **Option B (Incorrect):** `"Lap"` is `[0:3]`, not `[1:4]`.
- **Option C (Incorrect):** `"ec"` is `[1:3]`, not `[-2:]`.
- **Option D (Incorrect):** `"pto"` is `[2:5]`, not `[1:4]`.

</details>

---

### 42. Question

```python
with open("trace.txt", "w") as f:
    for i in range(1, 5):
        f.write(f"row-{i}\n")

with open("trace.txt", "r") as f:
    lines = f.readlines()

cleaned = [ln.strip() for ln in lines[1:3]]
```

Which statements accurately trace `lines` and `cleaned`? (Choose all that apply)

- [ ] **A.** `len(lines)` is `4`
- [ ] **B.** `cleaned` is `["row-2", "row-3"]`
- [ ] **C.** `sum(len(ln) for ln in lines)` is `24`
- [ ] **D.** `cleaned` is `["row-1", "row-2"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `range(1, 5)` writes 4 lines (`row-1\n` through `row-4\n`).
- **Option B (Correct):** `lines[1:3]` selects indices `1` and `2` (`row-2\n`, `row-3\n`), and `.strip()` removes `\n`.
- **Option C (Correct):** Each `"row-i\n"` has `6` characters; `4 × 6 = 24`.
- **Option D (Incorrect):** Index `0` (`row-1\n`) is skipped by slice `[1:3]`.

</details>

---

### 43. Question

```python
# Tracing pathlib path transformation
from pathlib import Path

p = Path("data") / "raw" / "weather_2026.json"
q = p.parent.parent / "processed" / f"{p.stem}_clean{p.suffix}"
```

What does `str(q)` evaluate to (using forward slashes)?

- [ ] **A.** `"data/processed/weather_2026_clean.json"`
- [ ] **B.** `"data/raw/processed/weather_2026_clean.json"`
- [ ] **C.** `"processed/weather_2026_clean.json"`
- [ ] **D.** `"data/processed/weather_2026.json_clean.json"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `p.parent` is `data/raw`, `p.parent.parent` is `data`, `p.stem` is `"weather_2026"`, and `p.suffix` is `".json"`, yielding `data/processed/weather_2026_clean.json`.
- **Option B (Incorrect):** `p.parent.parent` moves two levels up to `data`, not `data/raw`.
- **Option C (Incorrect):** `p.parent.parent` retains `data`, rather than reaching `.`.
- **Option D (Incorrect):** `p.stem` strips `.json`, so `.json` is not duplicated.

</details>

---

### 44. Question

```python
import json

src = '{"x": [1, 2, 3, 4], "y": {"k": 10}}'
d1 = json.loads(src)
d2 = d1
d3 = d1["x"][:]
d2["x"].append(5)
d3.append(99)
```

What is `len(d1["x"]) + len(d2["x"]) + len(d3)` after execution? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15`

#### Explanations:
1. `d2 = d1` makes `d2` an alias for the exact same dictionary `d1`, so `d2["x"]` and `d1["x"]` refer to the same list.
2. `d3 = d1["x"][:]` creates an independent 4-element copy `[1, 2, 3, 4]`.
3. `d2["x"].append(5)` changes `d1["x"]` and `d2["x"]` to `[1, 2, 3, 4, 5]` (length `5` each).
4. `d3.append(99)` changes `d3` to `[1, 2, 3, 4, 99]` (length `5`).
5. Total = `5 + 5 + 5 = 15`.

</details>

---

### 45. Question

```python
def trace_calls(responses):
    waits = 0
    calls = 0
    for attempt, r in enumerate(responses):
        calls += 1
        if r == 200:
            return calls, waits, "SUCCESS"
        elif r == 429:
            waits += 2 ** attempt
        elif r == "timeout":
            waits += 2
        else:
            return calls, waits, "ABORT"
    return calls, waits, "NONE"

res_a = trace_calls([429, "timeout", 429, 500])
res_b = trace_calls(["timeout", 429, "timeout", 200])
```

What do `res_a` and `res_b` evaluate to?

- [ ] **A.** `res_a = (4, 7, "ABORT")`, `res_b = (4, 6, "SUCCESS")`
- [ ] **B.** `res_a = (4, 7, "NONE")`, `res_b = (4, 6, "SUCCESS")`
- [ ] **C.** `res_a = (4, 6, "ABORT")`, `res_b = (4, 5, "SUCCESS")`
- [ ] **D.** `res_a = (3, 7, "ABORT")`, `res_b = (4, 8, "SUCCESS")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `res_a`: `attempt=0` (`429`) adds `2⁰=1`; `attempt=1` (`timeout`) adds `2`; `attempt=2` (`429`) adds `2²=4`; `attempt=3` (`500`) hits `else` and returns `(4, 1+2+4=7, "ABORT")`. In `res_b`: `attempt=0` (`timeout`) adds `2`; `attempt=1` (`429`) adds `2¹=2`; `attempt=2` (`timeout`) adds `2`; `attempt=3` (`200`) returns `(4, 2+2+2=6, "SUCCESS")`.
- **Option B (Incorrect):** Status `500` enters `else` and returns `"ABORT"`, not `"NONE"`.
- **Option C (Incorrect):** `2⁰ = 1` (not `0`), so both wait totals are 1 second higher.
- **Option D (Incorrect):** The `500` call still increments `calls += 1` (`calls = 4`).

</details>

---

### 46. Question

```python
import json

users = [
    {"id": 1, "name": "Alice", "address": {"city": "Mumbai"}},
    {"id": 2, "name": "Bob",   "address": {"city": "Delhi"}},
    {"id": 3, "name": "Charlie", "address": {"city": "Bangalore"}}
]
flat = [{"id": u["id"], "city": u["address"]["city"]} for u in users[::-1]]
```

Which statements accurately trace `flat`? (Choose all that apply)

- [ ] **A.** `flat[0]` is `{"id": 3, "city": "Bangalore"}`
- [ ] **B.** `flat[-1]["id"]` is `1`
- [ ] **C.** `len(json.dumps(flat))` counts `3` JSON objects inside `1` JSON array
- [ ] **D.** `flat[1]["city"]` is `"Mumbai"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `users[::-1]` reverses the list, putting Charlie (`id: 3`, `Bangalore`) at index `0`.
- **Option B (Correct):** Alice (`id: 1`) moves to the end (`flat[-1]`).
- **Option C (Correct):** Serializing `flat` produces a 1-array wrapper around 3 flat user JSON objects.
- **Option D (Incorrect):** `flat[1]` is Bob (`"Delhi"`), not Alice (`"Mumbai"`).

</details>

---

### 47. Question

```python
# Tracing file cursor and line reading on data.txt
with open("data.txt", "r") as f:
    first_three = [f.readline().strip() for _ in range(3)]
    remaining_lines = f.readlines()
```

On the 13-line `data.txt`, what are `first_three` and `len(remaining_lines)`?

- [ ] **A.** `['A', 'B', 'C']` and `10`
- [ ] **B.** `['A', 'B', 'C']` and `13`
- [ ] **C.** `['A\n', 'B\n', 'C\n']` and `10`
- [ ] **D.** `['A', 'B', 'C']` and `9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `f.readline()` 3 times consumes lines 1–3 (`'A'`, `'B'`, `'C'` after `.strip()`), advancing the cursor to line 4. `f.readlines()` then reads the remaining `13 − 3 = 10` lines.
- **Option B (Incorrect):** `f.readlines()` starts from the current cursor position (line 4), not line 1.
- **Option C (Incorrect):** `.strip()` removes `\n` from `first_three`.
- **Option D (Incorrect):** `13 − 3 = 10`, not `9`.

</details>

---

### 48. Question

```python
s = "ABCDEFGHIJ"
result = s[1:9][::-2]
```

What exact string does chained slicing `s[1:9][::-2]` produce?

- [ ] **A.** `"IGEC"`
- [ ] **B.** `"HFDB"`
- [ ] **C.** `"JHFDB"`
- [ ] **D.** `"CEGI"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `s[1:9]` produces `"BCDEFGHI"` (8 chars). Stepping backward by `-2` (`[::-2]`) starts from the end `'I'` and picks every 2nd character backward: `'I'`, `'G'`, `'E'`, `'C'` → `"IGEC"`.
- **Option B (Incorrect):** `"HFDB"` skips `'I'` and starts from `'H'`.
- **Option C (Incorrect):** `'J'` is at index `9` and was already excluded by `s[1:9]`.
- **Option D (Incorrect):** `"CEGI"` is in forward order (`[1::2]`), not reversed (`[::-2]`).

</details>

---

### 49. Question

```python
# End-to-end Disk -> Network -> Disk trace
# 1. config.json has {"cities": ["Mumbai", "Delhi"], "forecast_days": 7}
# 2. Pipeline loops over config["cities"] (2 cities).
# 3. For each city, API returns {"daily": {"temperature_2m_max": [7 floats]}}.
# 4. Pipeline builds output_list = [{"city": c, "temps": resp["daily"]["temperature_2m_max"]} for c in config["cities"]]
# 5. Saves output_list to results.json via json.dump(output_list, f, indent=2)
```

After reloading `saved = json.load(f)` from `results.json`, what is `len(saved) * len(saved[0]["temps"])`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `14`

#### Explanations:
1. `saved` contains `2` city dictionaries (`"Mumbai"` and `"Delhi"`), so `len(saved) = 2`.
2. Each dictionary's `"temps"` list contains `forecast_days = 7` temperature values, so `len(saved[0]["temps"]) = 7`.
3. `2 × 7 = 14`.

</details>

---

### 50. Question

```python
import json

# Pipeline summary calculation
records = [
    {"city": "Mumbai", "temps": [32.0, 33.0, 31.0]},
    {"city": "Delhi",  "temps": [28.0, 30.0, 29.0]},
]
report = {
    r["city"]: round(sum(r["temps"]) / len(r["temps"]), 2)
    for r in records
}
json_str = json.dumps(report)
restored = json.loads(json_str)
```

Which statements accurately trace `restored`? (Choose all that apply)

- [ ] **A.** `restored["Mumbai"]` equals `32.0`
- [ ] **B.** `restored["Delhi"]` equals `29.0`
- [ ] **C.** `restored["Mumbai"] - restored["Delhi"]` equals `3.0`
- [ ] **D.** `type(restored["Mumbai"])` is `str` after `json.loads()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(32.0 + 33.0 + 31.0) / 3 = 96.0 / 3 = 32.0`.
- **Option B (Correct):** `(28.0 + 30.0 + 29.0) / 3 = 87.0 / 3 = 29.0`.
- **Option C (Correct):** `32.0 − 29.0 = 3.0`.
- **Option D (Incorrect):** `json.loads()` preserves JSON floating-point numbers as Python `float`, not `str`.

</details>
