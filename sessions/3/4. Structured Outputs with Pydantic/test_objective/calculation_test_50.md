# Calculation & Execution Trace Test — Structured Outputs with Pydantic (50 Questions)

### 1. Question

```python
class TicketPriority(BaseModel):
    urgency_score: int = Field(ge=1, le=5)
```

**How many distinct integer values satisfy `TicketPriority.urgency_score`?**

- [ ] **A.** `3`
- [ ] **B.** `4`
- [ ] **C.** `5`
- [ ] **D.** `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `3` would match `gt=1, lt=5` (`{2, 3, 4}`), not inclusive `ge=1, le=5`.
- **Option B (Incorrect):** `4` misses one boundary endpoint (`5 - 1 = 4` forgets `+ 1` for inclusive bounds).
- **Option C (Correct):** `ge=1` and `le=5` are both inclusive (`1 ≤ x ≤ 5`), yielding `{1, 2, 3, 4, 5}`, which is `5 - 1 + 1 = 5` integers.
- **Option D (Incorrect):** `6` includes an out-of-bounds value (`0` or `6`).

</details>

---

### 2. Question

```python
class WindowedRating(BaseModel):
    score: int = Field(gt=1, lt=10)
```

**How many distinct integer values are valid for `WindowedRating.score`? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
1. `gt=1` (strictly greater than 1) sets the minimum valid integer to `2`.
2. `lt=10` (strictly less than 10) sets the maximum valid integer to `9`.
3. Valid integers are `{2, 3, 4, 5, 6, 7, 8, 9}`, giving `9 - 2 + 1 = 8` distinct values.

</details>

---

### 3. Question

```python
class TicketCode(BaseModel):
    code: str = Field(min_length=3, max_length=8)
```

**How many distinct string lengths (in characters) are accepted by `TicketCode.code`?**

- [ ] **A.** `5`
- [ ] **B.** `6`
- [ ] **C.** `7`
- [ ] **D.** `8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `8 - 3 = 5` forgets that both `min_length` and `max_length` are inclusive.
- **Option B (Correct):** Allowed lengths are `{3, 4, 5, 6, 7, 8}`, which is `8 - 3 + 1 = 6` valid string lengths.
- **Option C (Incorrect):** `7` would correspond to `min_length=2, max_length=8` or `min_length=3, max_length=9`.
- **Option D (Incorrect):** Strings of length `1` and `2` are rejected by `min_length=3`.

</details>

---

### 4. Question

```python
class HalfOpenScore(BaseModel):
    score: int = Field(ge=0, lt=5)
```

**Which statements accurately describe the valid integer domain of `HalfOpenScore.score`? Select all that apply.**

- [ ] **A.** There are exactly `5` valid integer values (`0, 1, 2, 3, 4`)
- [ ] **B.** `0` passes validation because `ge=0` is inclusive
- [ ] **C.** `5` fails validation because `lt=5` is strictly less than 5
- [ ] **D.** `True` and `False` both fail because `bool` is never coerced to `int`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0 ≤ x < 5` over integers is `{0, 1, 2, 3, 4}`, giving `5` values.
- **Option B (Correct):** `ge=0` includes `0`.
- **Option C (Correct):** `lt=5` rejects `5`.
- **Option D (Incorrect):** In default (non-strict) Pydantic v2, `False` coerces to `0` and `True` coerces to `1`, both inside `[0, 4]`.

</details>

---

### 5. Question

```python
class SupportTicketV3(BaseModel):
    customer_name: str
    order_number: int
    issue_category: Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]
    urgency_score: int = Field(ge=1, le=5)
    requires_manager: bool = False
```

**When calling `SupportTicketV3.model_validate(payload)` on `payload = {"customer_name": "R. Verma", "order_number": "abc", "issue_category": "SHIPPING", "urgency_score": 6}`, how many errors does `ValidationError.error_count()` report?**

- [ ] **A.** `1`
- [ ] **B.** `2`
- [ ] **C.** `3`
- [ ] **D.** `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic does not stop at the first failure; it checks `urgency_score` as well as `order_number`.
- **Option B (Correct):** `order_number="abc"` fails `int_parsing` (1) and `urgency_score=6` fails `less_than_equal` (2), while `customer_name`, `issue_category`, and defaulted `requires_manager` are valid → `2` errors.
- **Option C (Incorrect):** `requires_manager` has default `False`, so omitting it is not an error.
- **Option D (Incorrect):** `customer_name` and `issue_category` are valid.

</details>

---

### 6. Question

```python
bad_review = {
    "title": 999,
    "rating": 0,
    "sentiment": "positive",
    "is_recommended": "maybe",
}
MovieReview.model_validate(bad_review)
```

**Given `MovieReview(title: str, rating: int = Field(ge=1, le=5), sentiment: str, is_recommended: bool)` in Pydantic v2, how many field errors are raised?**

- [ ] **A.** `1`
- [ ] **B.** `2`
- [ ] **C.** `3`
- [ ] **D.** `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Multiple fields violate the schema simultaneously.
- **Option B (Incorrect):** In Pydantic v2, `title=999` (`int` passed to `str`) also fails (`string_type`), in addition to `rating=0` and `is_recommended="maybe"`.
- **Option C (Correct):** Verified in Pydantic v2: `title=999` (`string_type`), `rating=0` (`greater_than_equal`), and `is_recommended="maybe"` (`bool_parsing`) yield `3` errors.
- **Option D (Incorrect):** `sentiment="positive"` is a valid `str`.

</details>

---

### 7. Question

**In `instructor` (`stop_after_attempt(max_retries + 1)`), a developer passes `max_retries=4` (the higher value suggested in `Notes.md`). If every LLM attempt fails Pydantic validation, how many total API requests are sent before `InstructorRetryException` is raised? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
1. Initial attempt = `1` API call.
2. `max_retries=4` authorizes `4` automatic retries after the initial failure.
3. Maximum total API requests = `1 + 4 = 5`.

</details>

---

### 8. Question

**With `max_retries=0` passed to `client.chat.completions.create(..., response_model=Person, max_retries=0)`, how many total LLM API calls are made if the first response returns `{"name": "John", "age": "thirty"}`?**

- [ ] **A.** `0`
- [ ] **B.** `1`
- [ ] **C.** `2`
- [ ] **D.** `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The initial request is always sent once (`max(0, 0) + 1 = 1`).
- **Option B (Correct):** `1` initial attempt is made, and `0` retries occur after it fails, raising `InstructorRetryException` immediately.
- **Option C (Incorrect):** `2` total attempts requires `max_retries=1`.
- **Option D (Incorrect):** `3` total attempts requires `max_retries=2`.

</details>

---

### 9. Question

```python
p = Person(name="John", age=30)
s = p.model_dump_json()
```

**What is `len(s)` for `p.model_dump_json()`?**

- [ ] **A.** `22`
- [ ] **B.** `24`
- [ ] **C.** `26`
- [ ] **D.** `28`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `22` undercounts by 2 characters (e.g., forgetting the outer `{` and `}`).
- **Option B (Correct):** `p.model_dump_json()` produces `{"name":"John","age":30}`, which has `1 + 6 + 1 + 6 + 1 + 5 + 1 + 2 + 1 = 24` characters.
- **Option C (Incorrect):** Pydantic's `model_dump_json()` omits spaces after `:` and `,`, so it is 24 characters, not 26.
- **Option D (Incorrect):** `28` overcounts by 4 characters.

</details>

---

### 10. Question

```python
review = MovieReview(title="Dune Part Two", rating=5, sentiment="positive", is_recommended=True)
out = review.model_dump_json()
```

**What is `len(out)` in characters? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `81`

#### Explanations:
Counting characters in `{"title":"Dune Part Two","rating":5,"sentiment":"positive","is_recommended":true}`:
- Braces `{}`: `2`
- Commas `,`: `3`
- `"title":"Dune Part Two"`: `7 + 1 + 15 = 23`
- `"rating":5`: `8 + 1 + 1 = 10`
- `"sentiment":"positive"`: `11 + 1 + 10 = 22`
- `"is_recommended":true`: `16 + 1 + 4 = 21`
Total = `2 + 3 + 23 + 10 + 22 + 21 = 81` characters.

</details>

---

### 11. Question

**In Cell 0 of `Pydantic.ipynb`, `OPENROUTER_API_KEY` is `"sk-or-v1-9988776655443322"`. What is the exact string length of `OPENROUTER_API_KEY[:8] + "..."`?**

- [ ] **A.** `8`
- [ ] **B.** `10`
- [ ] **C.** `11`
- [ ] **D.** `28`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `8` is the length of `OPENROUTER_API_KEY[:8]` before appending `"..."`.
- **Option B (Incorrect):** `10` miscounts `"..."` as 2 dots.
- **Option C (Correct):** `"sk-or-v1"` (8 characters) + `"..."` (3 characters) = `"sk-or-v1..."`, which has length `11`.
- **Option D (Incorrect):** `28` would be the length if the entire 25-char key were kept before `"..."`.

</details>

---

### 12. Question

**In `Person.model_json_schema()`, how many keys exist at the root of the returned schema dictionary (`len(Person.model_json_schema())`), and how many field names appear in `Person.model_json_schema()['required']`?**

- [ ] **A.** `2` root keys and `2` required fields
- [ ] **B.** `4` root keys (`properties`, `required`, `title`, `type`) and `2` required fields (`name`, `age`)
- [ ] **C.** `4` root keys and `1` required field
- [ ] **D.** `5` root keys and `2` required fields

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Person.model_json_schema()` includes `'title'` and `'type'` alongside `'properties'` and `'required'`.
- **Option B (Correct):** Verified in Python: root keys are `['properties', 'required', 'title', 'type']` (`4` keys), and `'required'` is `['name', 'age']` (`2` fields).
- **Option C (Incorrect):** Neither `name` nor `age` has a default, so both are required.
- **Option D (Incorrect):** There are `4` root keys, not `5`.

</details>

---

### 13. Question

**In `SupportTicketV3.model_json_schema()`, compare `len(schema['properties'])` and `len(schema['required'])`. Which statement is correct?**

- [ ] **A.** `5` properties and `5` required fields
- [ ] **B.** `5` properties and `4` required fields (because `requires_manager` has default `False`)
- [ ] **C.** `4` properties and `4` required fields
- [ ] **D.** `5` properties and `3` required fields

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Fields with defaults are omitted from `'required'`.
- **Option B (Correct):** Verified in Python: `'properties'` has `5` keys (`customer_name`, `order_number`, `issue_category`, `urgency_score`, `requires_manager`), while `'required'` has `4` keys (omitting `requires_manager`).
- **Option C (Incorrect):** `requires_manager` is still present under `'properties'` with `'default': False`.
- **Option D (Incorrect):** All 4 non-default fields (`customer_name`, `order_number`, `issue_category`, `urgency_score`) are required.

</details>

---

### 14. Question

**A support schema defines:**

```python
class MultiRouteTicket(BaseModel):
    channel: Literal["email", "chat", "phone"]
    category: Literal["shipping", "billing", "defective_item", "other"]
    priority: int = Field(ge=1, le=5)
```

**How many distinct `(channel, category, priority)` combinations are valid under `MultiRouteTicket`?**

- [ ] **A.** `12`
- [ ] **B.** `20`
- [ ] **C.** `60`
- [ ] **D.** `75`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `3 + 4 + 5 = 12` adds the counts instead of multiplying independent choices.
- **Option B (Incorrect):** `4 × 5 = 20` ignores the `3` `channel` options.
- **Option C (Correct):** `3` channels × `4` categories × `5` priority integers (`1..5`) = `60` combinations.
- **Option D (Incorrect):** `3 × 5 × 5 = 75` miscounts `category` as having 5 options.

</details>

---

### 15. Question

**An initial `instructor` call uses `350` input tokens and `90` output tokens. If the call succeeds on the very first attempt, how many total tokens are billed? And if it fails once and succeeds on retry #1 (where the retry uses `480` input tokens and `90` output tokens), how many total tokens are billed across both calls?**

- [ ] **A.** `440` tokens (first attempt) vs. `570` tokens (with 1 retry)
- [ ] **B.** `440` tokens (first attempt) vs. `1,010` tokens (with 1 retry)
- [ ] **C.** `350` tokens (first attempt) vs. `830` tokens (with 1 retry)
- [ ] **D.** `440` tokens (first attempt) vs. `880` tokens (with 1 retry)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `570` is only the cost of the second attempt alone, forgetting the initial `440` tokens already spent.
- **Option B (Correct):** Attempt 1 = `350 + 90 = 440` tokens. Attempt 2 = `480 + 90 = 570` tokens. Total across both attempts = `440 + 570 = 1,010` tokens.
- **Option C (Incorrect):** `350` and `830` omit output tokens (`90` per call).
- **Option D (Incorrect):** `880` assumes the retry used the same `440` tokens instead of `570` tokens.

</details>

---

### 16. Question

**In `Cell 0` of `Pydantic.ipynb`, `ask_llm` handles `status_code == 429` by running `time.sleep(2)` and retrying once. If a script calls `ask_llm` `6` times and `4` of those calls hit `429` once before succeeding on retry (while `2` calls succeed immediately with `200`), how many total seconds does `ask_llm` spend in `time.sleep(2)`?**

- [ ] **A.** `4` seconds
- [ ] **B.** `6` seconds
- [ ] **C.** `8` seconds
- [ ] **D.** `12` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4` assumes 1 second per sleep instead of 2 seconds.
- **Option B (Incorrect):** `6` counts total calls rather than `4` rate-limited calls × `2` seconds.
- **Option C (Correct):** Only the `4` calls hitting `429` trigger `time.sleep(2)`, giving `4 × 2 = 8` seconds.
- **Option D (Incorrect):** The `2` calls returning HTTP `200` immediately do not sleep.

</details>

---

### 17. Question

**In `BatchSummary` below, a batch holds `15` `TicketResult` entries:**

```python
class TicketResult(BaseModel):
    ticket: SupportTicketV3  # 5 fields
    attempts: int = Field(ge=1, le=3)

class BatchSummary(BaseModel):
    batch_id: str
    results: list[TicketResult]
```

**How many total leaf scalar fields exist in a `BatchSummary` instance containing `15` `TicketResult` objects (counting `batch_id` plus all `attempts` and all `5` fields inside each `SupportTicketV3`)?**

- [ ] **A.** `76`
- [ ] **B.** `90`
- [ ] **C.** `91`
- [ ] **D.** `105`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `1 + 15 × 5 = 76` forgets the `attempts` integer field inside each `TicketResult`.
- **Option B (Incorrect):** `15 × 6 = 90` forgets the top-level `batch_id` string field.
- **Option C (Correct):** Each `TicketResult` holds `5` fields in `SupportTicketV3` + `1` `attempts` field = `6` scalar values. Across `15` results plus `1` `batch_id`: `1 + (15 × 6) = 91`.
- **Option D (Incorrect):** `15 × 7 = 105` overcounts fields per `TicketResult`.

</details>

---

### 18. Question

**Which of the following input dictionaries produce EXACTLY `2` errors when validated with `MovieReview.model_validate(...)`? Select all that apply.**

```python
class MovieReview(BaseModel):
    title: str
    rating: int = Field(ge=1, le=5)
    sentiment: str
    is_recommended: bool
```

- [ ] **A.** `{"rating": 5, "is_recommended": False}`
- [ ] **B.** `{"title": "Barbie", "rating": "8", "sentiment": "positive", "is_recommended": "maybe"}`
- [ ] **C.** `{"title": "Barbie", "rating": "4", "sentiment": "positive", "is_recommended": "false"}`
- [ ] **D.** `{"title": 100, "rating": 6, "sentiment": "neutral", "is_recommended": True}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Both `title` and `sentiment` are missing (`2` errors).
- **Option B (Correct):** `"8"` coerces to `8` and fails `le=5` (1), and `"maybe"` fails `bool_parsing` (2) → `2` errors.
- **Option C (Incorrect):** `"4"` → `4` and `"false"` → `False`, so this payload has `0` errors.
- **Option D (Correct):** `title=100` fails `string_type` (1) and `rating=6` fails `le=5` (2) → `2` errors.

</details>

---

### 19. Question

**In `Pydantic.ipynb` Cell 30, `extract_ticket_safely` runs on a batch of `200` messages. Suppose `191` messages return a valid `ExtractedTicket` object and `9` messages raise an exception and return `None`. What percentage of messages fall back to the manual review queue?**

- [ ] **A.** `4.0%`
- [ ] **B.** `4.5%`
- [ ] **C.** `9.0%`
- [ ] **D.** `95.5%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `4.0%` corresponds to `8 / 200`.
- **Option B (Correct):** `9 / 200 = 0.045 = 4.5%` of tickets fall back to manual review.
- **Option C (Incorrect):** `9%` would be `9 / 100`, forgetting the denominator is `200`.
- **Option D (Incorrect):** `95.5%` (`191 / 200`) is the automated extraction rate, not the fallback rate.

</details>

---

### 20. Question

**If `OrderItem` has `sku: str = Field(min_length=3, max_length=8)` and `qty: int = Field(ge=1, le=20)`, and `OrderBatch` has `items: list[OrderItem] = Field(min_length=1, max_length=5)`, how many errors does `OrderBatch.model_validate(nested_bad)` report for the payload below? (Enter a whole number)**

```python
nested_bad = {
    "batch_id": "B-01",
    "items": [
        {"sku": "AB", "qty": 0},
        {"sku": "SKU123", "qty": 25},
        {"sku": "ABCDEFGHI", "qty": 5},
    ]
}
```

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
1. `batch_id`: `"B-01"` is valid `str`.
2. `items` length is `3` (`1 ≤ 3 ≤ 5`), so the list length is valid.
3. `items[0]`: `"AB"` (len 2 < 3) → `string_too_short` (1); `qty=0` (< 1) → `greater_than_equal` (2).
4. `items[1]`: `"SKU123"` (len 6) valid; `qty=25` (> 20) → `less_than_equal` (3).
5. `items[2]`: `"ABCDEFGHI"` (len 9 > 8) → `string_too_long` (4); `qty=5` valid.
Total errors = `4`.

</details>

---

### 21. Question

**A batch of `120` tickets is extracted using `instructor` with `max_retries=2` (max `3` attempts per ticket). Suppose:**
- `96` tickets validate on attempt 1
- `15` tickets validate on attempt 2
- `6` tickets validate on attempt 3
- `3` tickets fail all 3 attempts

**Compare the total API calls actually sent against a no-retry baseline (`120` calls). How many EXTRA retry API calls were triggered?**

- [ ] **A.** `24`
- [ ] **B.** `33`
- [ ] **C.** `36`
- [ ] **D.** `153`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `24` counts the number of tickets that needed at least 1 retry (`15 + 6 + 3 = 24`), not the total extra API calls.
- **Option B (Correct):** Tickets succeeding on attempt 2 add `1` retry each (`15 × 1 = 15`). Tickets succeeding on attempt 3 or failing all 3 attempts add `2` retries each (`(6 + 3) × 2 = 18`). Total extra retry calls = `15 + 18 = 33` (total calls = `120 + 33 = 153`).
- **Option C (Incorrect):** `36` assumes all 15 attempt-2 tickets also took 2 retries.
- **Option D (Incorrect):** `153` is the total number of API calls (`120 + 33`), not the extra retry calls.

</details>

---

### 22. Question

**In `Q21` above (`96` on attempt 1, `15` on attempt 2, `6` on attempt 3, `3` failed), suppose each attempt 1 call costs `$0.0012` and each retry call costs `$0.0015` (due to appended error context). What is the total dollar cost for all `120` tickets, and what is the manual-review rate?**

- [ ] **A.** `$0.1440` and `2.5%`
- [ ] **B.** `$0.1836` and `2.5%`
- [ ] **C.** `$0.1935` and `2.5%`
- [ ] **D.** `$0.1935` and `7.5%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
1. Attempt 1 calls: all `120` tickets make an initial call → `120 × $0.0012 = $0.1440`.
2. Retry calls: `33` extra retry calls (`15×1 + 6×2 + 3×2`) → `33 × $0.0015 = $0.0495`.
3. Total cost = `$0.1440 + $0.0495 = $0.1935`.
4. Manual-review rate = `3 / 120 = 2.5%`.
- **Option A (Incorrect):** `$0.1440` omits all `33` retry calls.
- **Option B (Incorrect):** `$0.1836` multiplies `153` calls by `$0.0012` instead of pricing retries at `$0.0015`.
- **Option C (Correct):** Matches `$0.1935` and `2.5%`.
- **Option D (Incorrect):** `7.5%` (`9 / 120`) wrongly counts the `6` tickets that succeeded on attempt 3 as failures.

</details>

---

### 23. Question

**Compare the character size of `Person.model_json_schema()` (`171` chars) with `SupportTicketV3.model_json_schema()` (`629` chars) when serialized with `json.dumps(...)`. If an engineering team runs `500` single-attempt calls using `SupportTicketV3` instead of `Person`, how many extra schema characters are transmitted in total across those `500` requests?**

- [ ] **A.** `458` characters
- [ ] **B.** `229,000` characters
- [ ] **C.** `314,500` characters
- [ ] **D.** `400,000` characters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `629 - 171 = 458` is the per-request difference, not the total across `500` calls.
- **Option B (Correct):** Per-request difference = `629 - 171 = 458` characters. Across `500` requests: `500 × 458 = 229,000` extra characters.
- **Option C (Incorrect):** `500 × 629 = 314,500` is the total `SupportTicketV3` schema characters, forgetting to subtract `Person`'s `500 × 171 = 85,500`.
- **Option D (Incorrect):** `400,000` is unrelated to the exact difference.

</details>

---

### 24. Question

**A pipeline switches from `max_retries=1` (max `2` attempts) to `max_retries=2` (max `3` attempts) on a batch of `1,000` tickets. Under `max_retries=1`, `820` succeed on attempt 1, `110` succeed on attempt 2, and `70` fail. Under `max_retries=2`, `45` of those `70` failing tickets recover on attempt 3, leaving `25` in manual review. Which quantitative statements are true? Select all that apply.**

- [ ] **A.** Manual review volume drops by `45` tickets (from `7.0%` down to `2.5%`)
- [ ] **B.** Total LLM API calls increase by `70` calls (from `1,180` to `1,250`) because all `70` tickets that failed attempt 2 now make a 3rd call
- [ ] **C.** Automated extraction rate rises from `93.0%` to `97.5%`
- [ ] **D.** Total LLM API calls stay unchanged at `1,180`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Manual review drops from `70 / 1000 = 7.0%` to `25 / 1000 = 2.5%`.
- **Option B (Correct):** Under `max_retries=1`: `820(1) + 110(2) + 70(2) = 820 + 220 + 140 = 1,180` calls. Under `max_retries=2`, all `70` failing tickets make one 3rd attempt (`45` succeed, `25` fail), adding `70` calls → `1,250` calls.
- **Option C (Correct):** `930 / 1000 = 93.0%` rises to `975 / 1000 = 97.5%`.
- **Option D (Incorrect):** Making attempt 3 calls for those 70 tickets increases total API calls by 70.

</details>

---

### 25. Question

**In `OrderExtraction`:**

```python
class LineItem(BaseModel):
    sku: str = Field(min_length=4, max_length=10)
    qty: int = Field(ge=1, le=50)
    category: Literal["electronics", "apparel", "home"]

class OrderExtraction(BaseModel):
    order_id: int = Field(ge=1000, le=9999)
    items: list[LineItem] = Field(min_length=1, max_length=4)
```

**Which quantitative bounds hold for any valid `OrderExtraction` object? Select all that apply.**

- [ ] **A.** `order_id` can take exactly `9,000` distinct integer values
- [ ] **B.** The minimum total number of `category` values across `items` is `1`, and the maximum is `4`
- [ ] **C.** Total scalar values inside `items` (counting `sku`, `qty`, `category` per `LineItem`) ranges from a minimum of `3` to a maximum of `12`
- [ ] **D.** A valid `LineItem.sku` can have `3` characters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `9999 - 1000 + 1 = 9,000` valid 4-digit integers.
- **Option B (Correct):** `items` has `min_length=1` and `max_length=4`, and each `LineItem` has 1 `category`.
- **Option C (Correct):** `3` fields per `LineItem` × `[1..4]` items → `[3..12]` scalar values.
- **Option D (Incorrect):** `min_length=4` rejects 3-character `sku` strings.

</details>

---
### 26. Question

**An automated triage pipeline processes `500` customer tickets. Each LLM API call costs `$0.002`, and each manual human review costs `$0.25`. Under `max_retries=0`, `100` tickets fail validation and go to manual review (`500` LLM calls + `100` manual reviews). When switching to `max_retries=2`, `80` of those `100` failing tickets recover on retry #1 (`1` extra call each), `15` recover on retry #2 (`2` extra calls each), and only `5` fail all `3` attempts (`2` extra calls each) and go to manual review. How many dollars are saved per `500`-ticket batch by enabling `max_retries=2`? (Enter a number rounded to 2 decimal places)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `23.51`

#### Explanations:
1. Cost with `max_retries=0`:
   - LLM calls: `500 × $0.002 = $1.00`
   - Manual reviews: `100 × $0.25 = $25.00`
   - Total = `$1.00 + $25.00 = $26.00`
2. Cost with `max_retries=2`:
   - Total LLM calls = `500 + 80(1) + 15(2) + 5(2) = 500 + 80 + 30 + 10 = 620` calls → `620 × $0.002 = $1.24`
   - Manual reviews: `5 × $0.25 = $1.25`
   - Total = `$1.24 + $1.25 = $2.49`
3. Net dollar savings = `$26.00 - $2.49 = $23.51`.

</details>

---

### 27. Question

**Team A runs `200` extractions using Model X (`400` tokens/call, `90%` first-attempt pass rate, `10%` needing exactly 1 retry at `550` tokens). Team B runs the same `200` extractions using Model Y (`400` tokens/call, `75%` first-attempt pass rate, `25%` needing exactly 1 retry at `550` tokens). How many fewer total tokens does Team A consume than Team B?**

- [ ] **A.** `12,000`
- [ ] **B.** `16,500`
- [ ] **C.** `27,500`
- [ ] **D.** `91,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
1. Only the retry fraction differs (`25% - 10% = 15%` of `200` tickets = `30` fewer retries for Team A).
2. Each avoided retry saves `550` tokens → `30 × 550 = 16,500` fewer tokens.
   (Verification: Team A = `200×400 + 20×550 = 91,000`; Team B = `200×400 + 50×550 = 107,500`; difference = `107,500 - 91,000 = 16,500`.)
- **Option A (Incorrect):** `30 × 400 = 12,000` uses initial-attempt tokens instead of retry tokens (`550`).
- **Option B (Correct):** `16,500` tokens saved.
- **Option C (Incorrect):** `50 × 550 = 27,500` is Team B's retry token total alone.
- **Option D (Incorrect):** `91,000` is Team A's total token usage.

</details>

---

### 28. Question

**Compare the three ticket schemas from `Pydantic.ipynb` (`SupportTicket` in Cell 3, `SupportTicketV2` in Cell 12, and `SupportTicketV3` in Cell 15). Which quantitative comparisons are true? Select all that apply.**

- [ ] **A.** `SupportTicket` and `SupportTicketV2` both have `3` fields and `3` required fields in `model_json_schema()['required']`
- [ ] **B.** `SupportTicketV3` has `5` fields, `4` required fields, and `1` optional field (`requires_manager`)
- [ ] **C.** `SupportTicketV2` restricts `issue_category` to `4` allowed strings, whereas `SupportTicket`'s `issue_description: str` is unbounded
- [ ] **D.** `SupportTicketV3` has `6` required fields in `model_json_schema()['required']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `SupportTicket` and `SupportTicketV2` declare 3 attributes with no defaults.
- **Option B (Correct):** `SupportTicketV3` adds `urgency_score` (required) and `requires_manager: bool = False` (optional), giving `5` properties and `4` required fields.
- **Option C (Correct):** `Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]` allows exactly `4` values.
- **Option D (Incorrect):** `SupportTicketV3` has `4` required fields, not `6`.

</details>

---

### 29. Question

```python
payloads = [
    {"customer_name": "A", "order_number": "101", "issue_category": "SHIPPING", "urgency_score": 3},
    {"customer_name": "B", "order_number": "x1", "issue_category": "LATE", "urgency_score": 2},
    {"order_number": 55, "issue_category": "OTHER", "urgency_score": 0, "requires_manager": "maybe"},
    {"customer_name": 42, "order_number": 99, "issue_category": "BILLING", "urgency_score": 6},
]
```

**If each dictionary in `payloads` is passed to `SupportTicketV3.model_validate(...)`, what is the sum of `e.error_count()` across all `4` payloads? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
1. `payloads[0]`: `"101"` coerces to `101`; all fields valid → `0` errors.
2. `payloads[1]`: `"x1"` (`int_parsing`) + `"LATE"` (`literal_error`) → `2` errors.
3. `payloads[2]`: missing `customer_name` (`missing`) + `urgency_score=0` (`greater_than_equal`) + `requires_manager="maybe"` (`bool_parsing`) → `3` errors.
4. `payloads[3]`: `customer_name=42` (`string_type`) + `urgency_score=6` (`less_than_equal`) → `2` errors.
Total errors = `0 + 2 + 3 + 2 = 7`.

</details>

---

### 30. Question

**An engineer compares two pipelines on `30` messages:**
- Pipeline 1 uses Cell 0's `ask_llm` (`requests.post` with `429` retry): `24` succeed on first `POST`, `5` hit `429` once (`time.sleep(2)` + retry `POST` succeeds), and `1` hits `429` twice (`time.sleep(2)` + retry `POST` fails).
- Pipeline 2 uses `instructor` with `max_retries=2`: `25` succeed on attempt 1, `4` succeed on attempt 2, and `1` fails all `3` attempts.

**How many total HTTP `POST` requests does Pipeline 1 send vs. total LLM API calls in Pipeline 2?**

- [ ] **A.** Pipeline 1 sends `36` requests; Pipeline 2 makes `36` calls
- [ ] **B.** Pipeline 1 sends `35` requests; Pipeline 2 makes `36` calls
- [ ] **C.** Pipeline 1 sends `36` requests; Pipeline 2 makes `35` calls
- [ ] **D.** Pipeline 1 sends `30` requests; Pipeline 2 makes `34` calls

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- Pipeline 1 (`ask_llm`): `24×1 + 5×2 + 1×2 = 24 + 10 + 2 = 36` `POST` requests.
- Pipeline 2 (`instructor`): `25×1 + 4×2 + 1×3 = 25 + 8 + 3 = 36` LLM API calls.
- **Option A (Correct):** Both pipelines make exactly `36` requests/calls.
- **Option B (Incorrect):** Pipeline 1 sends `36` requests (`1` double-429 call still makes 2 requests).
- **Option C (Incorrect):** Pipeline 2 makes `36` calls (`1` exhausted ticket makes 3 attempts).
- **Option D (Incorrect):** Both ignore retries.

</details>

---

### 31. Question

**In Cell 31 of `Pydantic.ipynb`, a completed `FeedbackEntry` model has:**

```python
class FeedbackEntry(BaseModel):
    customer_sentiment: Literal["positive", "negative", "neutral"]
    product_mentioned: str
    follow_up_needed: bool
    priority: int = Field(ge=1, le=5)
```

**Which quantitative statements about `FeedbackEntry` are true? Select all that apply.**

- [ ] **A.** There are `3 × 2 × 5 = 30` distinct `(customer_sentiment, follow_up_needed, priority)` combinations
- [ ] **B.** `FeedbackEntry.model_json_schema()['required']` has length `4`
- [ ] **C.** `FeedbackEntry.model_json_schema()['properties']['customer_sentiment']['enum']` has length `3`
- [ ] **D.** Calling `FeedbackEntry.model_validate({"customer_sentiment": "mixed", "product_mentioned": "blender", "follow_up_needed": "yes", "priority": 0})` raises `1` error

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `3` sentiments × `2` booleans × `5` priorities = `30`.
- **Option B (Correct):** None of the 4 fields have default values, so all `4` are required.
- **Option C (Correct):** `Literal` with 3 options produces an `'enum'` list of length `3`.
- **Option D (Incorrect):** Both `"mixed"` (`literal_error`) and `priority=0` (`greater_than_equal`) fail (`"yes"` coerces to `True`), so it raises `2` errors, not `1`.

</details>

---

### 32. Question

**Suppose `DailyLog` contains `orders: list[OrderBatch]`. Each `OrderBatch` has `batch_id: str` and `items: list[OrderItem]` (where each `OrderItem` has `2` fields: `sku: str`, `qty: int`). A validated `DailyLog` has `3` `OrderBatch` entries containing `2`, `4`, and `3` `OrderItem` objects respectively. How many total scalar attribute values (`batch_id` + `sku` + `qty`) are stored across all `3` `OrderBatch` entries? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `21`

#### Explanations:
1. Number of `OrderBatch` entries = `3`, contributing `3` `batch_id` strings.
2. Total `OrderItem` objects across the 3 batches = `2 + 4 + 3 = 9` items.
3. Each `OrderItem` has `2` scalar fields (`sku`, `qty`) → `9 × 2 = 18` scalar fields.
4. Total scalar attribute values = `3 + 18 = 21`.

</details>

---

### 33. Question

**In `SupportTicketV3`, compare `len(t_false.model_dump_json())` vs `len(t_true.model_dump_json())` where both tickets have identical values except `requires_manager=False` vs `requires_manager=True`:**

```python
t_false = SupportTicketV3(customer_name="Priya Nair", order_number=91022, issue_category="BILLING", urgency_score=4, requires_manager=False)
t_true  = SupportTicketV3(customer_name="Priya Nair", order_number=91022, issue_category="BILLING", urgency_score=4, requires_manager=True)
```

**How do their JSON string lengths compare?**

- [ ] **A.** Both have equal length (`121` characters)
- [ ] **B.** `t_false` is `121` characters and `t_true` is `120` characters (`1` character shorter because `"true"` is 4 chars vs `"false"` 5 chars)
- [ ] **C.** `t_false` is `120` characters and `t_true` is `121` characters
- [ ] **D.** `t_false` is `96` characters because default `False` is omitted from `model_dump_json()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** JSON `"false"` has 5 characters while `"true"` has 4 characters.
- **Option B (Correct):** Verified in Python: `len(t_false.model_dump_json()) == 121` and `len(t_true.model_dump_json()) == 120`.
- **Option C (Incorrect):** This reverses the lengths.
- **Option D (Incorrect):** `model_dump_json()` serializes all fields including defaults unless `exclude_defaults=True` is passed.

</details>

---

### 34. Question

**A synchronous batch loop processes `100` tickets sequentially using `instructor` (`max_retries=2`). Each LLM API call has an average latency of `0.8` seconds, and local Pydantic validation takes negligible time (`~0.0001` s). Across the `100` tickets, `85` succeed in `1` call, `10` succeed in `2` calls, and `5` take `3` calls. Which statements are true? Select all that apply.**

- [ ] **A.** Total LLM API calls executed = `85×1 + 10×2 + 5×3 = 120` calls
- [ ] **B.** Total sequential API wait time = `120 × 0.8 = 96.0` seconds
- [ ] **C.** Retry overhead adds `20 × 0.8 = 16.0` seconds compared to a 100-call zero-retry run (`80.0` seconds)
- [ ] **D.** Total sequential API wait time = `100 × 0.8 = 80.0` seconds regardless of retries

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `85 + 20 + 15 = 120` calls.
- **Option B (Correct):** `120 × 0.8 s = 96.0` seconds.
- **Option C (Correct):** The `20` extra retry calls (`10×1 + 5×2 = 20`) add `20 × 0.8 = 16.0` seconds.
- **Option D (Incorrect):** Each retry performs a new LLM API request incurring another `0.8` s round trip.

</details>

---

### 35. Question

**Compare `SupportTicketV3.model_json_schema()` (a flat model) against `BatchSummary.model_json_schema()` (where `BatchSummary` contains `batch_id: str` and `results: list[TicketResult]`, and `TicketResult` nests `ticket: SupportTicketV3` and `attempts: int`). How many sub-model definitions exist inside `BatchSummary.model_json_schema()['$defs']`?**

- [ ] **A.** `0`
- [ ] **B.** `1` (`TicketResult` only)
- [ ] **C.** `2` (`TicketResult` and `SupportTicketV3`)
- [ ] **D.** `3` (`BatchSummary`, `TicketResult`, and `SupportTicketV3`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Nested `BaseModel` classes always populate `'$defs'` in Pydantic v2 JSON Schemas.
- **Option B (Incorrect):** `SupportTicketV3` is referenced inside `TicketResult`, so it is also placed in `'$defs'`.
- **Option C (Correct):** Verified in Python: `list(BatchSummary.model_json_schema()['$defs'].keys())` has length `2` (`['SupportTicketV3', 'TicketResult']`), while `BatchSummary` itself is the root schema.
- **Option D (Incorrect):** The root model `BatchSummary` sits at the top level, not inside `'$defs'`.

</details>

---

### 36. Question

**Trace Cells 17 and 19 of `Pydantic.ipynb`:**

```python
json_string = '{"customer_name": "Anita Rao", "order_number": 55210, "issue_category": "SHIPPING", "urgency_score": 2}'
ticket_from_json = SupportTicketV3.model_validate_json(json_string)
print(ticket_from_json.model_dump_json())
```

**What is the exact length (`len(...)`) of the printed JSON string?**

- [ ] **A.** `96`
- [ ] **B.** `104`
- [ ] **C.** `121`
- [ ] **D.** `125`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `96` omits `"requires_manager":false`.
- **Option B (Incorrect):** `104` is the length of the input `json_string` (which has spaces after colons/commas and omits `requires_manager`).
- **Option C (Correct):** Verified in Python: `{"customer_name":"Anita Rao","order_number":55210,"issue_category":"SHIPPING","urgency_score":2,"requires_manager":false}` has exact length `121`.
- **Option D (Incorrect):** `125` overcounts by 4 characters.

</details>

---

### 37. Question

**Trace Cell 21 of `Pydantic.ipynb`:**

```python
bad_data = {
    "customer_name": "Sanya Kapoor",
    "order_number": "not-a-number",
    "issue_category": "DAMAGED",
    "urgency_score": 9,
}
try:
    SupportTicketV3.model_validate(bad_data)
except ValidationError as e:
    errs = e.errors()
```

**What is `errs[1]['loc']` and `errs[1]['type']`?**

- [ ] **A.** `('order_number',)` and `'int_parsing'`
- [ ] **B.** `('issue_category',)` and `'literal_error'`
- [ ] **C.** `('urgency_score',)` and `'less_than_equal'`
- [ ] **D.** `('customer_name',)` and `'missing'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `errs[0]` is `('order_number',)` / `'int_parsing'`.
- **Option B (Correct):** Pydantic validates fields in declaration order, so index `1` (`errs[1]`) is `issue_category` with `loc=('issue_category',)` and `type='literal_error'`.
- **Option C (Incorrect):** `errs[2]` is `('urgency_score',)` / `'less_than_equal'`.
- **Option D (Incorrect):** `customer_name` is valid (`"Sanya Kapoor"`).

</details>

---

### 38. Question

**Trace Pydantic v2 coercion across these four `MovieReview` instantiations. Which calls SUCCEED and produce `type(r.rating) is int` and `type(r.is_recommended) is bool`? Select all that apply.**

- [ ] **A.** `MovieReview(title="T", rating="4", sentiment="neutral", is_recommended="false")`
- [ ] **B.** `MovieReview(title="T", rating="4.0", sentiment="neutral", is_recommended="0")`
- [ ] **C.** `MovieReview(title="T", rating=3.0, sentiment="neutral", is_recommended="1")`
- [ ] **D.** `MovieReview(title="T", rating="4.5", sentiment="neutral", is_recommended="true")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `"4"` → `4` (`int`) and `"false"` → `False` (`bool`).
- **Option B (Correct):** `"4.0"` → `4` (`int`) and `"0"` → `False` (`bool`).
- **Option C (Correct):** `3.0` (exact whole float) → `3` (`int`) and `"1"` → `True` (`bool`).
- **Option D (Incorrect):** `"4.5"` has a fractional part and raises `ValidationError` (`int_parsing`).

</details>

---

### 39. Question

**Trace Pre-Read Section D/E using `set_reply_sequence` with `max_retries=2` (up to `3` total attempts):**

```python
set_reply_sequence([
    {"name": "John", "age": "thirty"},
    {"name": "John", "age": "30 years"},
    {"name": "John", "age": "30"},
])
person = client.chat.completions.create(
    model="test-model",
    messages=[{"role": "user", "content": "John is 30 years old"}],
    response_model=Person,
    max_retries=2,
)
```

**What happens when this code runs?**

- [ ] **A.** It fails with `InstructorRetryException` after 2 attempts
- [ ] **B.** Attempt 1 (`"thirty"`) and Attempt 2 (`"30 years"`) both fail `int_parsing`, and Attempt 3 (`"30"`) coerces `"30"` → `30` (`int`) and returns `Person(name='John', age=30)`
- [ ] **C.** Attempt 2 succeeds because `"30 years"` extracts `30`
- [ ] **D.** Attempt 3 fails because `"30"` is a string, not an integer literal

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `max_retries=2` allows `1 + 2 = 3` total attempts, so the 3rd attempt runs!
- **Option B (Correct):** `"thirty"` and `"30 years"` both fail `int_parsing`; on attempt 3, `"30"` coerces cleanly to `int(30)` and succeeds.
- **Option C (Incorrect):** `"30 years"` contains non-numeric characters and fails `int_parsing`.
- **Option D (Incorrect):** Pydantic automatically coerces `"30"` to `30`.

</details>

---

### 40. Question

**Trace Cell 15 and Cell 16 of `Pydantic.ipynb`:**

```python
t = SupportTicketV3(
    customer_name="Priya Nair",
    order_number="91022",
    issue_category="BILLING",
    urgency_score="4",
)
```

**What are the exact runtime types and values of `(t.order_number, t.urgency_score, t.requires_manager)`?**

- [ ] **A.** `('91022', '4', False)` (`str, str, bool`)
- [ ] **B.** `(91022, 4, False)` (`int, int, bool`)
- [ ] **C.** `(91022, 4, None)` (`int, int, NoneType`)
- [ ] **D.** Raises `ValidationError` because `"91022"` and `"4"` are strings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic coerces `"91022"` and `"4"` to `int`, not keeping them as `str`.
- **Option B (Correct):** Both digit strings coerce to `int` (`91022`, `4`), and omitted `requires_manager` takes default `False` (`bool`).
- **Option C (Incorrect):** The default value is `False`, not `None`.
- **Option D (Incorrect):** Pure integer strings coerce cleanly to `int`.

</details>

---

### 41. Question

**Trace `SupportTicketV3.model_validate(...)` when `urgency_score` (`int = Field(ge=1, le=5)`) receives non-string Python values. Which inputs PASS validation? Select all that apply.**

- [ ] **A.** `urgency_score=True`
- [ ] **B.** `urgency_score=False`
- [ ] **C.** `urgency_score=3.0`
- [ ] **D.** `urgency_score=3.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Verified in Pydantic v2: `True` coerces to `1` (`int`), which satisfies `1 ≤ 1 ≤ 5`.
- **Option B (Incorrect):** `False` coerces to `0` (`int`), which violates `ge=1` (`greater_than_equal`).
- **Option C (Correct):** `3.0` is an exact whole float and coerces to `3` (`int`), satisfying `1 ≤ 3 ≤ 5`.
- **Option D (Incorrect):** `3.5` has a fractional part and fails with `int_from_float`.

</details>

---

### 42. Question

**Trace the following loop using `SupportTicketV3`:**

```python
records = [
    {"customer_name": "Rohan", "order_number": "48213", "issue_category": "SHIPPING", "urgency_score": "2"},
    {"customer_name": "Anita", "order_number": "A489", "issue_category": "BILLING", "urgency_score": 4},
    {"customer_name": "Priya", "order_number": 91022, "issue_category": "BILLING ", "urgency_score": 5},
    {"customer_name": "Karan", "order_number": 33012, "issue_category": "OTHER", "urgency_score": 1, "requires_manager": True},
    {"customer_name": "Sanya", "order_number": 10001, "issue_category": "DEFECTIVE_ITEM", "urgency_score": 6},
    {"customer_name": "Meera", "order_number": 20002, "issue_category": "DEFECTIVE_ITEM", "urgency_score": 3},
]
valid_count, err_total = 0, 0
for r in records:
    try:
        SupportTicketV3.model_validate(r)
        valid_count += 1
    except ValidationError as e:
        err_total += e.error_count()
print(valid_count, err_total)
```

**What exact pair of integers does `print(valid_count, err_total)` output?**

- [ ] **A.** `2 4`
- [ ] **B.** `3 3`
- [ ] **C.** `4 2`
- [ ] **D.** `3 4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- `records[0]` (Rohan): `"48213"` → `48213`, `"2"` → `2` → valid (`valid_count=1`)
- `records[1]` (Anita): `"A489"` fails `int_parsing` → `1` error
- `records[2]` (Priya): `"BILLING "` (trailing space) fails `literal_error` → `1` error
- `records[3]` (Karan): valid (`valid_count=2`)
- `records[4]` (Sanya): `urgency_score=6` fails `less_than_equal` → `1` error
- `records[5]` (Meera): valid (`valid_count=3`)
- **Option A (Incorrect):** Record 0 succeeds via coercion, giving 3 valid records, not 2.
- **Option B (Correct):** Verified in Python: `valid_count=3` and `err_total=3`.
- **Option C (Incorrect):** Record 2 fails because `"BILLING "` has a trailing space.
- **Option D (Incorrect):** Each of the 3 failing records has exactly 1 error (`err_total=3`).

</details>

---

### 43. Question

**Trace Cell 0's `ask_llm("What is 12 * 8?")` when the first `requests.post` returns `status_code=429` and the retry `requests.post` returns `status_code=200` with JSON `{"choices": [{"message": {"content": "96"}}]}`:**

- [ ] **A.** `payload["messages"]` has length `1`, the function sleeps `2` seconds, and it returns `"96"`
- [ ] **B.** `payload["messages"]` has length `2`, the function sleeps `2` seconds, and it returns `None`
- [ ] **C.** `payload["messages"]` has length `1`, the function sleeps `0` seconds, and it returns `96` (`int`)
- [ ] **D.** `payload["messages"]` has length `1`, the function sleeps `2` seconds, and it returns `{"choices": ...}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `system_message` defaults to `None`, so `payload["messages"]` has `1` user dict; `429` triggers `time.sleep(2)` and one retry returning `200`, extracting the string `"96"`.
- **Option B (Incorrect):** `messages` has length 1 (no system message), and status `200` returns `"96"`, not `None`.
- **Option C (Incorrect):** `429` triggers `time.sleep(2)`, and `content` is a `str`, not `int`.
- **Option D (Incorrect):** `ask_llm` returns `["choices"][0]["message"]["content"]`, not the outer response dict.

</details>

---

### 44. Question

**Trace Cell 30 of `Pydantic.ipynb`:**

```python
def extract_ticket_safely(message_text, max_retries=2):
    try:
        result = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            response_model=ExtractedTicket,
            max_retries=max_retries,
            messages=[{"role": "user", "content": message_text}],
        )
        return result
    except ValidationError as e:
        print(f"Could not extract a valid ticket after retries. Errors: {e.errors()}")
        return None
    except Exception as e:
        print(f"Unexpected error during extraction: {e}")
        return None
```

**Suppose `extract_ticket_safely` is called 3 times: (1) valid message returning `ExtractedTicket`, (2) noisy message `"asdkj..."` where LLM outputs `order_number=0`, and (3) message where `instructor` exhausts all `max_retries=2` and raises `InstructorRetryException`. What list of return values is produced?**

- [ ] **A.** `[ExtractedTicket(...), None, None]`
- [ ] **B.** `[ExtractedTicket(...), ExtractedTicket(customer_name='asdkj', order_number=0, issue_category='OTHER'), None]`
- [ ] **C.** `[ExtractedTicket(...), ExtractedTicket(...), ExtractedTicket(...)]`
- [ ] **D.** `[None, None, None]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As observed directly in Cell 30's output, `"asdkj..."` returned `customer_name='asdkj' order_number=0 issue_category='OTHER'`, NOT `None`.
- **Option B (Correct):** Call 1 returns `ExtractedTicket`; Call 2 returns a schema-valid `ExtractedTicket` with `order_number=0`; Call 3 raises `InstructorRetryException`, caught by `except Exception as e:`, returning `None`.
- **Option C (Incorrect):** Call 3 exhausts retries and raises an exception caught to return `None`.
- **Option D (Incorrect):** Calls 1 and 2 return `ExtractedTicket` instances.

</details>

---

### 45. Question

**Trace this snippet using `Person` from Pre-Read Section C:**

```python
d = Person.model_validate_json('{"name":"John","age":"30"}').model_dump()
```

**What is the exact value and field-value types of `d`?**

- [ ] **A.** `{'name': 'John', 'age': '30'}` (`str`, `str`)
- [ ] **B.** `{'name': 'John', 'age': 30}` (`str`, `int`)
- [ ] **C.** `'{"name":"John","age":30}'` (`str`)
- [ ] **D.** Raises `ValidationError` because `"30"` is a JSON string instead of a JSON number

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `model_validate_json` coerces `"30"` to integer `30`.
- **Option B (Correct):** `model_validate_json` parses and coerces `age` to `int(30)`, and `.model_dump()` produces `{'name': 'John', 'age': 30}`.
- **Option C (Incorrect):** `.model_dump()` returns a `dict`, not a JSON string.
- **Option D (Incorrect):** Pydantic's JSON validator coerces numeric strings like `"30"` to `int`.

</details>

---

### 46. Question

**Trace `SupportTicketV3.model_json_schema()` from Cell 15 of `Pydantic.ipynb`. What does `SupportTicketV3.model_json_schema()['properties']['issue_category']['enum']` evaluate to?**

- [ ] **A.** `['shipping', 'billing', 'defective item', 'other']`
- [ ] **B.** `['SHIPPING', 'BILLING', 'DEFECTIVE_ITEM', 'OTHER']`
- [ ] **C.** `('SHIPPING', 'BILLING', 'DEFECTIVE_ITEM', 'OTHER')`
- [ ] **D.** `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The notebook's `SupportTicketV3` uses uppercase values with `'DEFECTIVE_ITEM'`.
- **Option B (Correct):** Verified in Python: JSON Schema `'enum'` is a Python `list` `['SHIPPING', 'BILLING', 'DEFECTIVE_ITEM', 'OTHER']`.
- **Option C (Incorrect):** JSON Schema uses `list`s, not Python `tuple`s.
- **Option D (Incorrect):** `len(...)` is `4`, while the `'enum'` value itself is the 4-element list.

</details>

---

### 47. Question

**Trace `model_dump(exclude_defaults=True)` on `SupportTicketV3` (`requires_manager: bool = False`) for two instances:**

```python
t_false = SupportTicketV3(customer_name="Priya Nair", order_number=91022, issue_category="BILLING", urgency_score=4, requires_manager=False)
t_true  = SupportTicketV3(customer_name="Priya Nair", order_number=91022, issue_category="BILLING", urgency_score=4, requires_manager=True)
```

**Which statements accurately describe the resulting dictionaries? Select all that apply.**

- [ ] **A.** `len(t_false.model_dump(exclude_defaults=True))` equals `4` because `requires_manager` equals its default `False` and is excluded
- [ ] **B.** `len(t_true.model_dump(exclude_defaults=True))` equals `5` because `requires_manager=True` differs from its default `False` and is kept
- [ ] **C.** `len(t_false.model_dump())` (without `exclude_defaults`) equals `5`
- [ ] **D.** `t_true.model_dump(exclude_defaults=True)` removes `urgency_score` too

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Verified in Python: `t_false.model_dump(exclude_defaults=True)` drops `requires_manager`, leaving `4` keys.
- **Option B (Correct):** Verified in Python: `True != False`, so `requires_manager` is retained (`5` keys).
- **Option C (Correct):** Default `model_dump()` always includes all `5` fields.
- **Option D (Incorrect):** `urgency_score` has no default value, so it is never excluded.

</details>

---

### 48. Question

```python
ticket = SupportTicket(
    customer_name="Rohan Verma",
    order_number=48213,
    issue_description="Item arrived cracked",
)
s = ticket.model_dump_json()
```

**Trace `ticket.model_dump_json()` from Cell 5 of `Pydantic.ipynb`. What is `len(s)` in characters? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `95`

#### Explanations:
Compact JSON output is `{"customer_name":"Rohan Verma","order_number":48213,"issue_description":"Item arrived cracked"}`:
- Braces `{}`: `2`
- Commas `,`: `2`
- `"customer_name":"Rohan Verma"`: `15 + 1 + 13 = 29`
- `"order_number":48213`: `14 + 1 + 5 = 20`
- `"issue_description":"Item arrived cracked"`: `19 + 1 + 22 = 42`
Total = `2 + 2 + 29 + 20 + 42 = 95` characters.

</details>

---

### 49. Question

**Trace `OrderBatch.model_validate({"batch_id": "B-02", "items": []})` where `items: list[OrderItem] = Field(min_length=1, max_length=5)`. What is the exact `'loc'` and `'type'` inside `e.errors()[0]`?**

- [ ] **A.** `loc=('items', 0)` and `type='missing'`
- [ ] **B.** `loc=('items',)` and `type='too_short'`
- [ ] **C.** `loc=('batch_id',)` and `type='too_short'`
- [ ] **D.** `loc=('items',)` and `type='list_type'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** There is no element `0` in `[]`; the list itself violates `min_length=1`.
- **Option B (Correct):** Verified in Python: `[(('items',), 'too_short', 'List should have at least 1 item after validation, not 0')]`.
- **Option C (Incorrect):** `"B-02"` is valid.
- **Option D (Incorrect):** `[]` is a valid `list`, so it passes `list_type` and fails `too_short`.

</details>

---

### 50. Question

**Trace an end-to-end execution of `process_customer_ticket` (`video_summary.md`) with `max_retries=2` (`1 + 2 = 3` max attempts) across `5` incoming customer messages:**
- Message 1: Succeeds on attempt 1; serialized via `.model_dump_json()` and saved to DB.
- Message 2: Attempt 1 returns `urgency_score=9`; Attempt 2 corrects to `urgency_score=4` and succeeds; saved to DB.
- Message 3: Attempts 1, 2, and 3 all return `issue_category="REFUND"`; `instructor` raises `InstructorRetryException` after attempt 3.
- Message 4: Attempt 1 hits a network timeout (`Exception`).
- Message 5: Attempt 1 returns `order_number="48213"` (coerced to `48213`) and `requires_manager` omitted (defaulted to `False`); saved to DB.

**Which end-of-batch trace metrics are accurate? Select all that apply.**

- [ ] **A.** Total valid `SupportTicket` JSON records saved to the database = `3` (Messages 1, 2, and 5)
- [ ] **B.** Total LLM API calls sent = `1 + 2 + 3 + 1 + 1 = 8` calls
- [ ] **C.** Messages routed to failure/review handling without crashing the loop = `2` (Messages 3 and 4)
- [ ] **D.** Message 5 fails validation because `"48213"` was a string and `requires_manager` was omitted

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Messages 1, 2 (after 1 retry), and 5 (via coercion + default) validate and serialize cleanly (`3` saved records).
- **Option B (Correct):** `1` (Msg 1) + `2` (Msg 2) + `3` (Msg 3) + `1` (Msg 4 timeout) + `1` (Msg 5) = `8` total LLM API calls.
- **Option C (Correct):** Message 3 (retry exhaustion) and Message 4 (timeout) are caught inside the wrapper without stopping the batch (`2` non-saved exceptions).
- **Option D (Incorrect):** `"48213"` coerces to `48213`, and `requires_manager` defaults to `False`.

</details>

---
