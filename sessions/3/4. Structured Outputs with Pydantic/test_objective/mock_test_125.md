# Mock Test — Structured Outputs with Pydantic (125 Questions)

### 1. Question

**In the Session 14.3 mental map, what is the primary paradigm shift introduced by Structured Outputs with Pydantic?**

- [ ] **A.** Moving from REST APIs to GraphQL queries for every model call
- [ ] **B.** Moving from hoping a prompt produces usable JSON to guaranteeing a validated, typed Python object every time
- [ ] **C.** Replacing Python classes with untyped dictionaries to speed up LLM inference
- [ ] **D.** Training an LLM from scratch so it never generates natural-language prose

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither GraphQL nor replacing REST endpoints is part of the session's paradigm shift; OpenRouter and OpenAI clients still use standard HTTP chat completions.
- **Option B (Correct):** The pre-read explicitly frames the shift as moving from hoping a prompt produces usable JSON to guaranteeing a validated, typed Python object on every call.
- **Option C (Incorrect):** Pydantic replaces untyped dictionaries with strongly typed `BaseModel` classes, not the other way around.
- **Option D (Incorrect):** Structured outputs enforce schema validation at the application/tool-calling layer rather than retraining the underlying LLM weights.

</details>

---

### 2. Question

**Why does relying solely on a prompt instruction like "Return JSON with keys: name, order_number, issue_category" break automated software pipelines in production? Select all that apply.**

- [ ] **A.** The LLM returns a plain string that may include markdown code fences or extra text, causing `json.loads()` to fail
- [ ] **B.** A prompt alone cannot enforce that categorical values strictly match the allowed set (e.g., preventing invented categories)
- [ ] **C.** Prompts automatically strip all integer types and convert every dictionary key to XML
- [ ] **D.** Downstream systems like databases and ticket-management software require valid structured formats rather than malformed text

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Raw LLM responses are strings and frequently arrive wrapped in extra characters or markdown code fences, which breaks `json.loads()`.
- **Option B (Correct):** A prompt is only a suggestion to the model and cannot guarantee that an output strictly belongs to a fixed set of categories.
- **Option C (Incorrect):** Prompts do not convert JSON keys to XML or strip integer types automatically.
- **Option D (Correct):** Databases and external software systems exchange structured JSON or XML payloads and break when fed malformed text.

</details>

---

### 3. Question

**In the Object-Oriented Programming (OOP) carton-box analogy used in the lecture notes, how do a Pydantic `BaseModel` subclass and an instance of that class correspond?**

- [ ] **A.** The class is the filled physical box, and the instance is the manufacturing template
- [ ] **B.** The class is the design template specifying exact compartments and types, and the instance is an actual box filled with concrete values
- [ ] **C.** Both the class and the instance are plain JSON strings stored on disk
- [ ] **D.** The class represents a single row in a SQL table, while the instance represents the entire database schema

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses the relationship: the class is the blueprint/template, while the instance holds concrete runtime values.
- **Option B (Correct):** A `BaseModel` subclass defines the box compartments and their types (like a SQL table schema), and each instantiated object is an actual box holding specific values (like a row in the table).
- **Option C (Incorrect):** Neither a Pydantic class nor an instance is a JSON string; serialization to JSON requires calling `.model_dump_json()`.
- **Option D (Incorrect):** The class corresponds to the table schema (columns and types), whereas an instance corresponds to a single row.

</details>

---

### 4. Question

```python
from pydantic import BaseModel

class SupportTicket(BaseModel):
    customer_name: str
    order_number: int
    issue_description: str

ticket = SupportTicket(
    customer_name="Rohan Verma",
    order_number=48213,
    issue_description="Item arrived cracked",
)
```

**What does `type(ticket)` evaluate to after creating `ticket` above?**

- [ ] **A.** `<class 'dict'>`
- [ ] **B.** `<class 'str'>`
- [ ] **C.** `<class '__main__.SupportTicket'>`
- [ ] **D.** `<class 'pydantic.main.BaseModel'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A Pydantic model instance is not a Python `dict`; you must call `.model_dump()` to obtain a dictionary.
- **Option B (Incorrect):** It is not a JSON string; you must call `.model_dump_json()` to serialize it to a string.
- **Option C (Correct):** `ticket` is a concrete instance of the `SupportTicket` class defined in `__main__`, so `type(ticket)` returns `<class '__main__.SupportTicket'>`.
- **Option D (Incorrect):** While `SupportTicket` inherits from `BaseModel`, `type(ticket)` returns the most specific runtime class (`SupportTicket`), not the parent `BaseModel`.

</details>

---

### 5. Question

**Which statements accurately describe what a Pydantic subclass gains by inheriting from `BaseModel`? Select every correct statement.**

- [ ] **A.** It inherits automatic runtime type checking and compatible type coercion for declared fields
- [ ] **B.** It gains built-in conversion methods such as `model_validate`, `model_validate_json`, `model_dump`, and `model_dump_json`
- [ ] **C.** It automatically opens an authenticated HTTPS connection to OpenRouter upon class definition
- [ ] **D.** It acquires the ability to generate its JSON Schema representation via `model_json_schema()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Inheriting from `BaseModel` enables runtime schema enforcement and automatic coercion of compatible values.
- **Option B (Correct):** Every `BaseModel` subclass inherits Pydantic v2's serialization and deserialization methods automatically.
- **Option C (Incorrect):** `BaseModel` is pure Python data validation; connecting to OpenRouter requires an `OpenAI` client configured with OpenRouter's `base_url` and API key.
- **Option D (Correct):** `BaseModel` provides `.model_json_schema()`, which `instructor` uses behind the scenes to build tool parameter definitions.

</details>

---

### 6. Question

**Why does the Pre-Read warn against defining every field in a Pydantic schema as `str` "to be safe"?**

- [ ] **A.** Pydantic limits `BaseModel` classes to at most two `str` attributes
- [ ] **B.** Declaring every field as `str` defeats Pydantic's type enforcement, leading to downstream runtime errors when numeric or boolean operations are performed
- [ ] **C.** Strings cannot be serialized by `model_dump_json()`
- [ ] **D.** `instructor` refuses to patch clients when a model contains `str` fields

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** There is no two-field limit on `str` attributes in Pydantic.
- **Option B (Correct):** If `rating` is declared as `str`, Pydantic accepts `"4"` as a string; performing `rating > 3` later in application code then causes a runtime `TypeError` (or `KeyError` if treated like a dict).
- **Option C (Incorrect):** `str` fields serialize cleanly to JSON strings via `model_dump_json()`.
- **Option D (Incorrect):** Nearly all schemas used with `instructor` (such as `Person` and `ExtractedTicket`) include `str` fields.

</details>

---

### 7. Question

```python
from pydantic import BaseModel, Field

class MovieReview(BaseModel):
    title: str
    rating: int = Field(ge=1, le=5)
    sentiment: str
    is_recommended: bool

review = MovieReview(
    title="Oppenheimer",
    rating="4",
    sentiment="positive",
    is_recommended="true",
)
```

**Which statement accurately describes the outcome of running this code?**

- [ ] **A.** It raises a `ValidationError` because `"4"` is a string and not an `int`
- [ ] **B.** It raises a `ValidationError` because `"true"` is a string and not a Python `bool`
- [ ] **C.** It succeeds, coercing `review.rating` to `4` (`int`) and `review.is_recommended` to `True` (`bool`)
- [ ] **D.** It succeeds, keeping `review.rating` as `"4"` (`str`) and `review.is_recommended` as `"true"` (`str`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Pydantic automatically coerces unambiguous numeric strings like `"4"` into integers (`4`).
- **Option B (Incorrect):** Pydantic automatically coerces boolean strings like `"true"` and `"false"` into `bool` values (`True` / `False`).
- **Option C (Correct):** Compatible types are safely coerced at instantiation, so `review.rating` becomes `int(4)` (satisfying `1 ≤ 4 ≤ 5`) and `review.is_recommended` becomes `bool(True)`.
- **Option D (Incorrect):** Pydantic converts the values to their declared field types rather than leaving them as strings.

</details>

---

### 8. Question

**Which of the following statements about Pydantic's type coercion behavior are true? Select all that apply.**

- [ ] **A.** Coercion means Pydantic is completely loose about types and converts any non-empty string into an integer
- [ ] **B.** Coercion only occurs when the conversion is unambiguous and safe, such as `"48910"` → `48910` or `"false"` → `False`
- [ ] **C.** Passing `"excellent"` or `"A48910"` for an `int` field raises a `ValidationError` because it cannot be parsed as an integer
- [ ] **D.** Even if a value is a valid `int` (such as `8`), it still fails validation if it violates a `Field(ge=1, le=5)` range constraint

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B, C, D**

#### Explanations:
- **Option A (Incorrect):** The Pre-Read specifically warns against assuming coercion makes Pydantic "loose"; incompatible strings are strictly rejected.
- **Option B (Correct):** Unambiguous conversions like numeric strings to `int` and `"true"`/`"false"` to `bool` are performed automatically.
- **Option C (Correct):** Non-numeric strings like `"excellent"` or `"A48910"` trigger an `int_parsing` `ValidationError`.
- **Option D (Correct):** Type validation and `Field` constraint validation are both enforced; `8` is a valid `int` but violates `le=5`.

</details>

---

### 9. Question

**In the form-processing clerk analogy from the Pre-Read, which three distinct failure reasons does Pydantic clearly distinguish in a `ValidationError`?**

- [ ] **A.** Syntax errors, indentation errors, and import errors
- [ ] **B.** Uncoercible incompatible types, missing required fields, and violated `Field` constraints
- [ ] **C.** HTTP 404 errors, HTTP 429 rate limits, and network timeouts
- [ ] **D.** Memory leaks, thread deadlocks, and disk-full exceptions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Those are Python parse/load errors, not runtime Pydantic `ValidationError` categories.
- **Option B (Correct):** Section B of the Pre-Read explicitly demonstrates these three failure modes: uncoercible string → `int`, missing required field (`Field required`), and out-of-range value violating `Field(ge=1, le=5)`.
- **Option C (Incorrect):** HTTP status codes and timeouts are API/network transport errors handled outside Pydantic field validation.
- **Option D (Incorrect):** System-level resource failures are unrelated to schema validation.

</details>

---

### 10. Question

**What is the role of `typing.Literal` in a Pydantic `BaseModel`?**

- [ ] **A.** It allows a field to accept any arbitrary string as long as it is non-empty
- [ ] **B.** It restricts a field to an exact, fixed set of predefined allowed values, behaving like a drop-down menu
- [ ] **C.** It automatically trims leading and trailing whitespace before validating a string
- [ ] **D.** It encrypts sensitive fields such as API keys before JSON serialization

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** An unbounded `str` allows arbitrary text; `Literal` specifically prevents arbitrary strings.
- **Option B (Correct):** `Literal["shipping", "billing", "defective item", "other"]` constrains the field strictly to those exact values.
- **Option C (Incorrect):** `Literal` requires an exact match; even a single trailing space like `"billing "` fails validation.
- **Option D (Incorrect):** `Literal` performs categorical value restriction, not encryption.

</details>

---

### 11. Question

```python
from typing import Literal
from pydantic import BaseModel, Field

class SupportTicketV3(BaseModel):
    customer_name: str
    order_number: int
    issue_category: Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]
    urgency_score: int = Field(ge=1, le=5, description="Urgency from 1 (low) to 5 (critical)")
    requires_manager: bool = False
```

**Which statements about `SupportTicketV3` are true? Select every correct statement.**

- [ ] **A.** `urgency_score` accepts integers `1, 2, 3, 4, 5` and rejects `0` and `6`
- [ ] **B.** `requires_manager` is optional during instantiation and defaults to `False` when omitted
- [ ] **C.** The `description` passed to `Field(...)` serves purely as semantic documentation/schema metadata and helps guide an LLM on what `1` vs `5` means
- [ ] **D.** Setting `issue_category="shipping"` (lowercase) succeeds because `Literal` is case-insensitive

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ge=1` (greater than or equal to 1) and `le=5` (less than or equal to 5) define the inclusive integer range `[1, 5]`.
- **Option B (Correct):** Assigning `= False` provides a default value, so callers can omit `requires_manager`.
- **Option C (Correct):** `Field(..., description=...)` attaches human- and LLM-readable schema metadata (included in `model_json_schema()`) clarifying the scale's direction.
- **Option D (Incorrect):** `Literal` matching is exact and case-sensitive; `"shipping"` does not match `"SHIPPING"`.

</details>

---

### 12. Question

**Which Pydantic v2 method takes a raw JSON string (such as `"{\"customer_name\": \"Anita Rao\", ...}"`) and returns a validated `BaseModel` instance?**

- [ ] **A.** `Model.model_validate(json_str)`
- [ ] **B.** `Model.model_validate_json(json_str)`
- [ ] **C.** `instance.model_dump_json()`
- [ ] **D.** `instance.model_dump()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `model_validate()` expects a Python dictionary (or mapping/object), not a raw JSON string.
- **Option B (Correct):** `model_validate_json()` parses a JSON string, validates it against the schema, and returns a typed `BaseModel` instance.
- **Option C (Incorrect):** `model_dump_json()` serializes an already-validated instance *into* a JSON string.
- **Option D (Incorrect):** `model_dump()` converts an instance *into* a Python dictionary.

</details>

---

### 13. Question

**Consider the round-trip conversion diagram in the lecture notes. Which pairings of method and direction are accurate? Select all that apply.**

- [ ] **A.** Python dictionary → Validated Pydantic object: `Model.model_validate(data_dict)`
- [ ] **B.** Validated Pydantic object → Python dictionary: `obj.model_dump()`
- [ ] **C.** Validated Pydantic object → JSON string: `obj.model_dump_json()`
- [ ] **D.** JSON string → Python dictionary without validation: `Model.model_validate_json(json_str)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `model_validate` converts a Python dictionary into a validated `BaseModel` instance.
- **Option B (Correct):** `model_dump` converts a validated `BaseModel` instance into a Python dictionary.
- **Option C (Correct):** `model_dump_json` serializes a validated `BaseModel` instance into a JSON string for external systems.
- **Option D (Incorrect):** `model_validate_json` returns a validated `BaseModel` instance (enforcing all types and constraints), not an unvalidated Python dictionary.

</details>

---

### 14. Question

**What happens when multiple fields in an input dictionary simultaneously violate a `BaseModel` schema during `Model.model_validate(bad_data)`?**

- [ ] **A.** Pydantic halts immediately on the very first invalid field and ignores the remaining fields
- [ ] **B.** Pydantic silently replaces every invalid field with `None`
- [ ] **C.** Pydantic validates the entire payload and aggregates all field-level errors into a single `ValidationError`
- [ ] **D.** Pydantic automatically calls OpenRouter to fix the bad fields

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Pydantic does not fail fast on just the first field; it collects all schema violations in one pass.
- **Option B (Incorrect):** Invalid values are never silently replaced with `None`.
- **Option C (Correct):** As shown in Notes and Cell 20 of `Pydantic.ipynb`, `ValidationError` aggregates every field violation at once (e.g., all 3 errors for `order_number`, `issue_category`, and `urgency_score`), accessible via `e.errors()`.
- **Option D (Incorrect):** Pydantic performs deterministic local validation and never makes external LLM API calls.

</details>

---

### 15. Question

**In the `ValidationError` object caught in `except ValidationError as e:`, what does each dictionary returned by `e.errors()` contain?**

- [ ] **A.** Only a plain string of the entire stack trace
- [ ] **B.** Structured metadata including `'loc'` (the field path tuple), `'msg'` (human-readable problem), and `'type'` (error code)
- [ ] **C.** The OpenRouter HTTP headers and billing token count
- [ ] **D.** A corrected Python dictionary with all invalid fields coerced to defaults

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `e.errors()` returns a Python `list` of structured error `dict` objects, not a raw stack trace string.
- **Option B (Correct):** Cell 21 and Pre-Read Section B demonstrate indexing `error['loc']` (e.g., `('order_number',)`), `error['msg']`, and inspecting error types like `'int_parsing'` or `'literal_error'`.
- **Option C (Incorrect):** Pydantic `ValidationError` has no awareness of HTTP headers or token billing.
- **Option D (Incorrect):** `e.errors()` describes validation failures; it does not repair invalid payloads.

</details>

---

### 16. Question

**How is the `OpenAI` Python SDK configured to route requests through OpenRouter instead of directly to OpenAI's endpoint?**

- [ ] **A.** By setting `base_url="https://openrouter.ai/api/v1"` and passing your `OPENROUTER_API_KEY` as `api_key`
- [ ] **B.** By replacing `OpenAI` with `OpenRouterClient` from `pydantic`
- [ ] **C.** By setting `model="openrouter://all"` with no API key
- [ ] **D.** By installing a custom kernel patch in Google Colab

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** OpenRouter exposes an OpenAI-compatible API at `https://openrouter.ai/api/v1`, so overriding `base_url` and `api_key` on `OpenAI(...)` routes calls through OpenRouter to any supported model.
- **Option B (Incorrect):** `pydantic` does not provide an `OpenRouterClient` class.
- **Option C (Incorrect):** An API key is required; omitting it raises a missing-credentials error.
- **Option D (Incorrect):** No custom kernel patch is required; only standard `openai` and `instructor` packages are used.

</details>

---

### 17. Question

**In the lecture's payment-gateway analogy for `OpenAI` + OpenRouter, what do the `OpenAI` client and OpenRouter represent respectively?**

- [ ] **A.** `OpenAI` is the database, and OpenRouter is the SQL schema
- [ ] **B.** `OpenAI` is your bank card (HDFC card), and OpenRouter is the payment gateway/UPI routing your request to any merchant bank (GPT-4o, Claude, Gemini, Llama)
- [ ] **C.** `OpenAI` is the LLM prompt, and OpenRouter is the `ValidationError` handler
- [ ] **D.** `OpenAI` is the manual-review queue, and OpenRouter is the retry counter

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The SQL schema analogy applies to Pydantic's `BaseModel`, not to OpenRouter.
- **Option B (Correct):** The Notes explicitly compare the `OpenAI` SDK client to an HDFC Bank card and OpenRouter to UPI/a payment gateway that interoperates across different model providers.
- **Option C (Incorrect):** Neither OpenAI nor OpenRouter represents prompts or validation error handlers.
- **Option D (Incorrect):** Manual review and retry counters belong to the `instructor` + application error-handling layer.

</details>

---

### 18. Question

**What does `client = instructor.from_openai(base_client)` enable when calling `client.chat.completions.create(...)`?**

- [ ] **A.** It turns the LLM into an image generator that returns PNG bytes
- [ ] **B.** It patches the client so you can pass `response_model=YourPydanticModel` and receive a validated Pydantic object directly instead of a raw `ChatCompletion`
- [ ] **C.** It caches all LLM responses in Google Colab Secrets so future calls are free
- [ ] **D.** It disables all network calls and runs the LLM locally on CPU

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `instructor` enforces structured text/JSON outputs into Pydantic models, not image generation.
- **Option B (Correct):** `instructor.from_openai` wraps the OpenAI-compatible client, accepting `response_model` and `max_retries` and returning a validated instance of the Pydantic model.
- **Option C (Incorrect):** Google Colab Secrets (`userdata`) only stores environment secrets like `OPENROUTER_API_KEY`, not LLM response caches.
- **Option D (Incorrect):** Requests still go to the configured API endpoint (such as OpenRouter).

</details>

---

### 19. Question

**According to the Pre-Read, how does `instructor` enforce your Pydantic schema behind the scenes by default?**

- [ ] **A.** By appending `"Output ONLY valid JSON, no markdown"` to the system prompt and calling `eval()` on the reply
- [ ] **B.** By converting `YourModel.model_json_schema()` into an OpenAI-style `tools` function definition and setting `tool_choice` to force the model to call it
- [ ] **C.** By translating the Pydantic class into XML and parsing it with BeautifulSoup
- [ ] **D.** By fine-tuning the model weights for one epoch before answering

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `instructor` does not rely solely on plain prompt engineering or unsafe `eval()`; the Pre-Read explicitly warns against assuming it merely uses JSON-mode prompt instructions.
- **Option B (Correct):** By default (`Mode.TOOLS`), `instructor` converts `model_json_schema()` into a `tools` function schema and forces `tool_choice` to invoke that function.
- **Option C (Incorrect):** XML and BeautifulSoup are not used by `instructor`.
- **Option D (Incorrect):** No weight fine-tuning occurs during inference.

</details>

---

### 20. Question

**Why does the Pre-Read emphasize that any LLM used with `instructor`'s default mode must support tool/function calling?**

- [ ] **A.** Because `instructor` executes Python code inside the LLM's cloud container
- [ ] **B.** Because `instructor` sends the Pydantic schema as a `tools` function definition with `tool_choice` forced to that function, which text-only models without tool-calling support cannot handle
- [ ] **C.** Because Pydantic's `BaseModel` cannot validate strings unless tool calling is enabled in Python
- [ ] **D.** Because OpenRouter blocks all requests that omit `tool_choice`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Tool calling here means structured JSON argument generation for a declared function schema, not remote code execution inside the LLM provider.
- **Option B (Correct):** Since `instructor` uses OpenAI-style `tools` and `tool_choice` by default, the target model must support tool/function calling.
- **Option C (Incorrect):** Pydantic validates Python objects locally regardless of whether an LLM is used.
- **Option D (Incorrect):** OpenRouter supports normal chat completions without `tool_choice` (as shown in `ask_llm` in Cell 0 and `base_client` in Cell 25).

</details>

---

### 21. Question

**How does `instructor` behave automatically when `max_retries > 0` and the LLM's first response fails Pydantic validation?**

- [ ] **A.** It silently drops the invalid field and returns a partial object
- [ ] **B.** It feeds the Pydantic validation error back to the LLM and requests a corrected response up to the retry budget
- [ ] **C.** It immediately prints `"Falling back to manual review"` without making another API call
- [ ] **D.** It switches `base_url` from OpenRouter to Anthropic automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Partial or unvalidated instances are never returned.
- **Option B (Correct):** Instructor automatically sends the validation discrepancy back to the LLM so the model can self-correct on subsequent attempts.
- **Option C (Incorrect):** Manual review fallback is an application-level `try`/`except` pattern implemented around `client.chat.completions.create`, triggered only after retries are exhausted.
- **Option D (Incorrect):** `instructor` reuses the same patched client and `base_url`.

</details>

---

### 22. Question

**Which architectural benefits does the manual-review fallback pattern provide in automated production pipelines? Select all that apply.**

- [ ] **A.** A single malformed or ambiguous record does not crash an entire batch processing job (e.g., ticket #4 out of 100)
- [ ] **B.** Validation error logs preserve an audit trail explaining exactly why extraction failed for a record
- [ ] **C.** Failed records can be routed seamlessly to a human-in-the-loop (HITL) triage queue while valid records proceed to the database
- [ ] **D.** It guarantees 100% accuracy on every record with zero human intervention ever needed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Catching errors per record ensures that one bad message (such as the 4th of 100 tickets) does not halt processing for tickets 5–100.
- **Option B (Correct):** Logging the validation discrepancy records exactly which field(s) failed schema enforcement.
- **Option C (Correct):** Returning `None` or `{"status": "manual_review", ...}` lets downstream code route failures to human triage while saving valid extractions to the database.
- **Option D (Incorrect):** No retry mechanism guarantees 100% automated success on arbitrary inputs; that is precisely why human fallback queues exist.

</details>

---

### 23. Question

**In the `process_customer_ticket` production pattern from `video_summary.md`, why are there two separate `except` blocks (`except ValidationError` and `except Exception`)?**

- [ ] **A.** `ValidationError` handles schema violations routed to human triage, while the general `Exception` handles network/API failures (like timeouts) routed to a dead-letter/error queue
- [ ] **B.** Python requires at least two `except` blocks inside every `try` statement
- [ ] **C.** The first `except` catches syntax errors in the Python file, and the second fixes missing imports
- [ ] **D.** `ValidationError` catches successful responses, and `Exception` catches `Literal` definitions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Separating schema/validation failures from infrastructure/API failures (like request timeouts or rate limits) enables distinct operational routing (manual review vs. dead-letter/API error handling).
- **Option B (Incorrect):** Python allows a single `except` block; two are used here for distinct error semantics.
- **Option C (Incorrect):** Syntax errors prevent the module from loading and cannot be caught inside the function's own `try` block.
- **Option D (Incorrect):** Successful responses do not raise exceptions.

</details>

---

### 24. Question

**Which statements accurately contrast Pydantic's role with Instructor's role? Select every correct statement.**

- [ ] **A.** Pydantic defines the typed schema and performs local validation/serialization after data exists
- [ ] **B.** Instructor wraps the LLM client, turns the Pydantic schema into a tool call, and manages automatic validation retries
- [ ] **C.** Pydantic maintains a clean separation of concerns between deterministic data validation and generative LLM reasoning
- [ ] **D.** Instructor replaces Pydantic entirely so you no longer need `BaseModel` classes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pydantic handles schema declaration (`BaseModel`, `Field`, `Literal`), runtime validation, coercion, and JSON/dict conversion.
- **Option B (Correct):** Instructor is built on top of Pydantic to enforce schemas on LLM API calls and retry validation failures automatically.
- **Option C (Correct):** `video_summary.md` highlights Separation of Concerns: generative LLM reasoning stays separate from deterministic schema validation.
- **Option D (Incorrect):** Instructor depends on Pydantic `BaseModel` classes passed via `response_model`.

</details>

---

### 25. Question

**According to the engineering best practices in `video_summary.md`, which practices should you follow when designing production LLM extraction schemas? Select all that apply.**

- [ ] **A.** Constrain finite categorical strings with `Literal` instead of leaving them as unbounded `str`
- [ ] **B.** Annotate numeric scores and ratings with `Field(ge=..., le=..., description=...)`
- [ ] **C.** Test models against adversarially malformed or ambiguous customer inputs
- [ ] **D.** Omit error handling around LLM extraction calls so that any invalid ticket immediately terminates the server

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Using `Literal` prevents the LLM from inventing unexpected category strings.
- **Option B (Correct):** `Field` bounds enforce numeric ranges while `description` documents semantic meaning for the LLM and engineers.
- **Option C (Correct):** Testing adversarial/vague inputs ensures fallback queues and constraints behave safely.
- **Option D (Incorrect):** Production pipelines must wrap extraction calls in `try`/`except` blocks so individual failures never crash batch or server workflows.

</details>

---
### 26. Question

**In the Pre-Read's Quick Reference table, what should you use when an LLM occasionally returns a field with the wrong type (e.g., `"thirty"` for an `int` field)?**

- [ ] **A.** Write a custom regex parser that guesses integers from English words
- [ ] **B.** Rely on `instructor`'s automatic retry by setting `max_retries > 0`
- [ ] **C.** Change the schema field type from `int` to `str` so validation never fails
- [ ] **D.** Disable Pydantic validation on all numeric attributes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Writing ad-hoc English-word parsers duplicates work and misses other type/constraint mismatches.
- **Option B (Correct):** The Quick Reference table recommends setting `max_retries > 0` so `instructor` feeds the validation error back to the model for automatic recovery.
- **Option C (Incorrect):** Changing fields to `str` is explicitly flagged as a common trap that causes downstream type errors.
- **Option D (Incorrect):** Disabling validation defeats the entire purpose of structured outputs.

</details>

---

### 27. Question

**What does the Pre-Read identify as the common trap regarding `max_retries` when calling `client.chat.completions.create(..., response_model=...)`?**

- [ ] **A.** Setting `max_retries=2` causes an infinite retry loop that drains your OpenRouter balance
- [ ] **B.** Setting `max_retries=0` (or leaving an unchecked library default) and being surprised when a single bad LLM response fails outright
- [ ] **C.** Passing `max_retries` raises a `SyntaxError` unless `response_model` is `None`
- [ ] **D.** `max_retries` only applies to `str` fields and never retries `int` or `Literal` errors

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A finite integer `max_retries` caps total retries and never causes an infinite loop.
- **Option B (Correct):** Section D warns that automatic retry only helps if you have budgeted for more than one attempt (`max_retries > 0`).
- **Option C (Incorrect):** `max_retries` is a valid keyword argument added by `instructor` specifically for `response_model` calls.
- **Option D (Incorrect):** `instructor` retries any Pydantic `ValidationError`, including `int_parsing`, `literal_error`, and `Field` constraint errors.

</details>

---

### 28. Question

**In Section E of the Pre-Read, what happens when `instructor` exhausts all configured retries and the model's response still fails Pydantic validation?**

- [ ] **A.** `instructor` returns `None` silently without raising an error
- [ ] **B.** `instructor` returns a dictionary containing only the valid fields
- [ ] **C.** `instructor` raises `InstructorRetryException` so your application can catch it explicitly
- [ ] **D.** `instructor` strips the failing field from the `BaseModel` class definition

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `instructor` raises an exception rather than silently returning `None` (returning `None` only happens if your wrapper function catches the exception and returns `None`).
- **Option B (Incorrect):** Partial dictionaries are never returned when `response_model` validation fails.
- **Option C (Correct):** As verified in Pre-Read Section E, exhausting retries raises `InstructorRetryException`.
- **Option D (Incorrect):** Schema definitions on `BaseModel` classes are never mutated at runtime on failure.

</details>

---

### 29. Question

**Why does Section E of the Pre-Read warn against catching a broad `Exception` and silently swallowing it?**

- [ ] **A.** Because Python forbids `except Exception:` inside functions that call `instructor`
- [ ] **B.** Because silently swallowing it masks recurring structured-output failures and hides the underlying validation error showing which field the model keeps getting wrong
- [ ] **C.** Because `except Exception:` automatically retries the LLM call 100 times
- [ ] **D.** Because catching `Exception` converts the Pydantic object into a raw string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python permits `except Exception:`, and production wrappers even use it for unexpected network errors—provided they log it.
- **Option B (Correct):** Swallowing the exception silently hides systematic extraction bugs and discards diagnostic details about which field failed.
- **Option C (Incorrect):** A bare `except` block does not re-invoke the API unless you explicitly code a loop.
- **Option D (Incorrect):** An exception handler runs only when `create()` failed to return a valid object.

</details>

---

### 30. Question

**In `Person.model_json_schema()` shown in Section C of the Pre-Read, which JSON Schema keys describe a required `BaseModel` with `name: str` and `age: int`? Select every correct statement.**

- [ ] **A.** `"type": "object"` at the root of the schema
- [ ] **B.** `"properties"` mapping `"name"` to `"type": "string"` and `"age"` to `"type": "integer"`
- [ ] **C.** `"required": ["name", "age"]` listing both mandatory fields
- [ ] **D.** `"max_retries": 2` embedded inside the Pydantic schema dictionary

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pydantic represents a `BaseModel` as a JSON Schema `"object"`.
- **Option B (Correct):** Each attribute appears under `"properties"` with its JSON Schema type (`"string"` for `str`, `"integer"` for `int`).
- **Option C (Correct):** Fields without default values are listed in `"required"`.
- **Option D (Incorrect):** `max_retries` is an `instructor` runtime call parameter, not part of `model_json_schema()`.

</details>

---

### 31. Question

**How does `Field(ge=1, le=5, description="...")` help both deterministic validation and generative LLM extraction?**

- [ ] **A.** `ge=1` and `le=5` enforce numeric bounds in Pydantic, while `description` populates the JSON Schema passed to the LLM so it knows `1` is low and `5` is critical
- [ ] **B.** `description` restricts string length while `ge` and `le` set the OpenRouter temperature
- [ ] **C.** `Field` converts `int` attributes into `Literal` enums automatically
- [ ] **D.** `description` is stripped before `model_json_schema()` is sent to the LLM

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ge`/`le` perform deterministic range enforcement locally, and `description` supplies semantic guidance inside the generated JSON Schema sent to the model.
- **Option B (Incorrect):** `ge` and `le` validate numeric values (`>=` and `<=`), not LLM sampling temperature.
- **Option C (Incorrect):** `Field` constrains or annotates the declared type; it does not convert `int` into `Literal`.
- **Option D (Incorrect):** Descriptions are intentionally preserved in `model_json_schema()` so the LLM sees what the score scale means.

</details>

---

### 32. Question

**Why does `Notes.md` describe a Pydantic `BaseModel` as analogous to a SQL table schema?**

- [ ] **A.** Because `BaseModel` writes `.sqlite` database files automatically on instantiation
- [ ] **B.** Because each `BaseModel` attribute acts like a named column with a declared data type, and each instance acts like a single row conforming to that schema
- [ ] **C.** Because Pydantic translates all Python classes into SQL `SELECT` queries
- [ ] **D.** Because SQL tables only support `str` and `int` types

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic validates in-memory data structures and does not create SQLite files automatically.
- **Option B (Correct):** `Notes.md` draws the parallel between SQL tables (columns with declared types) and `BaseModel` classes (attributes with declared type annotations), where instances correspond to rows.
- **Option C (Incorrect):** Pydantic does not generate SQL queries.
- **Option D (Incorrect):** Both SQL tables and Pydantic support many types beyond `str` and `int` (booleans, floats, dates, etc.).

</details>

---

### 33. Question

**Which statements about `base_client` (unpatched `OpenAI`) vs `client` (`instructor.from_openai(base_client)`) are accurate? Select all that apply.**

- [ ] **A.** Calling `base_client.chat.completions.create(...)` returns an `openai.types.chat.chat_completion.ChatCompletion` object containing raw text
- [ ] **B.** Calling `client.chat.completions.create(..., response_model=ExtractedTicket)` returns an instance of `ExtractedTicket`
- [ ] **C.** `instructor.from_openai(base_client)` requires replacing `base_url="https://openrouter.ai/api/v1"` with OpenAI's default URL
- [ ] **D.** When using `response_model=ExtractedTicket`, you no longer need a prompt template instructing the model to format JSON manually

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Cell 26 of `Pydantic.ipynb` confirms `type(response)` on the unpatched client is `openai.types.chat.chat_completion.ChatCompletion`.
- **Option B (Correct):** Cell 29 confirms the patched client returns `<class '__main__.ExtractedTicket'>`.
- **Option C (Incorrect):** `instructor.from_openai(base_client)` preserves `base_client`'s `base_url="https://openrouter.ai/api/v1"`.
- **Option D (Correct):** As noted in `Notes.md`, the schema itself enforces structure via tool calling, eliminating brittle JSON formatting prompts.

</details>

---

### 34. Question

**In the `Pre-Read` verification note (lines 59–60), why did the Pre-Read use a local mock server (`http://localhost:8767/v1`) in Sections C–E while class/notebook code uses `https://openrouter.ai/api/v1`?**

- [ ] **A.** Because `instructor` only works on `localhost` in production
- [ ] **B.** Because the Pre-Read authoring sandbox could not reach `openrouter.ai`, so a local test server replicated OpenRouter's request/response contract to verify real `instructor` retries
- [ ] **C.** Because OpenRouter does not support `instructor.from_openai`
- [ ] **D.** Because `OPENROUTER_API_KEY` cannot be read from environment variables

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In real applications and the class notebook, `instructor` connects directly to OpenRouter's live URL.
- **Option B (Correct):** The Pre-Read explicitly explains that the local harness simulated OpenRouter's contract inside an offline sandbox so `instructor`'s real retry behavior could be executed and verified.
- **Option C (Incorrect):** OpenRouter is OpenAI-compatible and works seamlessly with `instructor.from_openai`.
- **Option D (Incorrect):** `os.getenv("OPENROUTER_API_KEY")` / `os.environ.get(...)` / `userdata.get(...)` are the standard ways to load the key.

</details>

---

### 35. Question

**Which external formats are cited in `Notes.md` as standard ways software applications exchange structured data in client-server architectures?**

- [ ] **A.** JSON and XML
- [ ] **B.** JPEG and MP3
- [ ] **C.** Docx and PDF
- [ ] **D.** Bytecode and Assembly

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` states: "Most software applications exchange data with external systems in one of two formats: JSON or XML."
- **Option B (Incorrect):** JPEG and MP3 are media formats, not structured API data-interchange formats.
- **Option C (Incorrect):** Docx and PDF are document presentation formats.
- **Option D (Incorrect):** Bytecode and assembly are low-level executable instructions.

</details>

---

### 36. Question

**You define `issue_category: Literal["shipping", "billing", "defective item", "other"]`. An LLM outputs `"billing "` (with one trailing space). What happens when Pydantic validates this payload?**

- [ ] **A.** Pydantic strips whitespace automatically and accepts `"billing"`
- [ ] **B.** Pydantic coerces `"billing "` to `"other"`
- [ ] **C.** Pydantic raises a `ValidationError` (`literal_error`) because `Literal` matching is exact
- [ ] **D.** Pydantic trims the trailing space only if `Field(ge=1)` is also set

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** By default, Pydantic `Literal` does not strip whitespace.
- **Option B (Incorrect):** Pydantic never silently falls back to `"other"`.
- **Option C (Correct):** `Notes.md` explicitly warns: "Even one extra space, as in `'billing '`, triggers a validation error."
- **Option D (Incorrect):** `Field(ge=1)` applies to numeric bounds, not string whitespace stripping.

</details>

---

### 37. Question

**In Cell 1 of `Pydantic.ipynb`, calling `ask_llm(prompt)` without `instructor` returned:**

````rust
```json
{
  "name": "Rohan Verma",
  "order_number": "48213",
  "issue_category": "SHIPPING"
}
```
````

**Which two structural problems would break downstream typed Python/database code if you naively passed this output to `json.loads()` and treated `order_number` as an `int`?**

- [ ] **A.** The output is wrapped in markdown code fences (` ```json ... ``` `), causing `json.loads()` to fail, and `"order_number"` was returned as the string `"48213"` rather than an integer
- [ ] **B.** The keys are uppercase instead of lowercase, and `Rohan Verma` contains a space
- [ ] **C.** `json.loads()` only accepts XML, and `"SHIPPING"` is shorter than 10 characters
- [ ] **D.** The output is missing curly braces `{}` and uses single quotes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 1's actual output includes markdown fences (which crash `json.loads()`) and quotes around `"48213"` (a string instead of `int`).
- **Option B (Incorrect):** The keys are lowercase (`name`, `order_number`, `issue_category`), and spaces in customer names are completely valid.
- **Option C (Incorrect):** `json.loads()` parses JSON, not XML, and `"SHIPPING"` has no 10-character requirement.
- **Option D (Incorrect):** The JSON object inside the fences has valid `{}` braces and double quotes.

</details>

---

### 38. Question

**An API payload has a misspelled key `"customr_name": "Anita Rao"` instead of `"customer_name"` when validating against `SupportTicketV3`. What does Pydantic report?**

- [ ] **A.** It fuzzy-matches `"customr_name"` to `"customer_name"` and succeeds
- [ ] **B.** It raises a `ValidationError` reporting `"Field required"` (`missing`) for `'customer_name'`
- [ ] **C.** It raises a `KeyError` inside `model_validate` without creating a `ValidationError`
- [ ] **D.** It sets `customer_name` to `"Unknown"` automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic does not fuzzy-match misspelled field names.
- **Option B (Correct):** As noted in `Notes.md`, a misspelled field name leaves the declared required field absent, triggering a `missing` (`Field required`) error on `'customer_name'`.
- **Option C (Incorrect):** Pydantic raises `ValidationError`, not `KeyError`.
- **Option D (Incorrect):** `customer_name: str` has no default value, so it cannot be populated automatically.

</details>

---

### 39. Question

**In `Pydantic.ipynb` Cell 30, `extract_ticket_safely("asdkj not really a support message at all, just noise")` is executed with `response_model=ExtractedTicket`. Why did it print `customer_name='asdkj' order_number=0 issue_category='OTHER'` instead of falling back to manual review?**

- [ ] **A.** Because `ExtractedTicket` had no `Field` constraints forbidding `order_number=0` or arbitrary `customer_name` strings, so the LLM hallucinated schema-valid values that passed Pydantic's type checks
- [ ] **B.** Because `extract_ticket_safely` ignores `ValidationError` and constructs a dummy object with `order_number=0`
- [ ] **C.** Because `max_retries=2` converts `None` into `'OTHER'` automatically
- [ ] **D.** Because OpenRouter replaces empty messages with `"asdkj"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notice Cell 30's real output: `"asdkj"` is a valid `str`, `0` is a valid `int`, and `'OTHER'` is in `Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]`. Because `ExtractedTicket` only checked types and categories (not `order_number >= 1` or semantic validity), the LLM filled the schema with plausible placeholders (`order_number=0`, `issue_category='OTHER'`).
- **Option B (Incorrect):** The `except ValidationError` block returns `None`; it was never entered because validation succeeded!
- **Option C (Incorrect):** `max_retries=2` only triggers on validation errors.
- **Option D (Incorrect):** `"asdkj"` came directly from the noisy user input string `"asdkj not really a support message at all, just noise"`.

</details>

---

### 40. Question

**Based on the Cell 30 observation where `"asdkj ..."` yielded `order_number=0`, which schema improvement would immediately reject `order_number=0` as invalid and force a retry or manual review? Select all that apply.**

- [ ] **A.** Changing `order_number: int` to `order_number: int = Field(ge=1)` (or `gt=0`)
- [ ] **B.** Making `order_number: Optional[int] = None` if messages might legitimately lack an order number
- [ ] **C.** Changing `order_number: int` to `order_number: str`
- [ ] **D.** Setting `max_retries=0` without changing `ExtractedTicket`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Adding `Field(ge=1)` or `Field(gt=0)` forbids `0` as a placeholder integer.
- **Option B (Correct):** Making `order_number` optional (`None` by default) prevents the LLM from inventing a fake `0` when no order number exists in the text.
- **Option C (Incorrect):** Changing `order_number` to `str` weakens validation and would allow `"0"` or `"none"`.
- **Option D (Incorrect):** Since `order_number=0` passed validation on the first try, `max_retries=0` would still accept `order_number=0`.

</details>

---

### 41. Question

**Suppose you are processing a batch of 100 customer support messages in a loop. On message #4, the LLM keeps returning an invalid category even after `max_retries=2`. What happens in the pipeline if you do NOT wrap `client.chat.completions.create(...)` in `try`/`except`?**

- [ ] **A.** Message #4 is automatically skipped and messages #5–100 are processed normally
- [ ] **B.** An unhandled `InstructorRetryException` (or error) crashes the script at message #4, preventing messages #5–100 from being processed
- [ ] **C.** Pydantic stores message #4 in a built-in SQL manual-review table automatically
- [ ] **D.** `instructor` switches to `ask_llm` for messages #5–100

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Skipping failed messages and continuing requires explicit `try`/`except` handling as shown in `Notes.md` and `video_summary.md`.
- **Option B (Correct):** Without `try`/`except`, the uncaught exception terminates the batch loop at ticket #4.
- **Option C (Incorrect):** Neither Pydantic nor `instructor` includes a built-in SQL manual-review table.
- **Option D (Incorrect):** `instructor` never falls back to a user-defined `ask_llm` function.

</details>

---

### 42. Question

**A developer writes the following production wrapper using `instructor`:**

```python
try:
    result = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        response_model=ExtractedTicket,
        max_retries=2,
        messages=[{"role": "user", "content": msg}],
    )
except Exception as e:
    return None
```

**Why does Pre-Read Section E criticize catching bare `Exception` and immediately returning `None` without logging `e`?**

- [ ] **A.** It hides whether failures are due to validation mismatches on a specific field or network/API outages, making debugging recurring schema problems impossible
- [ ] **B.** Returning `None` from an `except` block is a Python syntax error
- [ ] **C.** `instructor` deletes the OpenRouter API key when `Exception` is caught
- [ ] **D.** Catching `Exception` prevents `max_retries=2` from executing inside `create()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section E explicitly notes that silently swallowing a broad `Exception` masks genuine, recurring structured-output failures; logging the exception and its underlying validation errors reveals which field the model keeps failing.
- **Option B (Incorrect):** Returning `None` from an `except` block is valid Python.
- **Option C (Incorrect):** Exceptions never modify environment secrets.
- **Option D (Incorrect):** `instructor`'s internal retries happen inside `create()` before any exception reaches the caller's `except` block.

</details>

---

### 43. Question

**What happens when you initialize `OpenAI(base_url="https://openrouter.ai/api/v1", api_key=None)` and call a model like `"openai/gpt-4o-mini"`?**

- [ ] **A.** OpenRouter processes the request for free in guest mode
- [ ] **B.** The client fails with a missing credentials / authentication error because an OpenRouter API key is required
- [ ] **C.** `instructor` automatically reads `OPENROUTER_API_KEY` from the local browser history
- [ ] **D.** The call falls back to `SupportTicket` local validation

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** OpenRouter requires a valid API key and does not provide anonymous guest completion calls.
- **Option B (Correct):** `Notes.md` specifically warns: "without the key, the client raises a 'missing credentials, please pass API key' error."
- **Option C (Incorrect):** Neither `openai` nor `instructor` reads browser history.
- **Option D (Incorrect):** An LLM client cannot execute without valid API credentials.

</details>

---

### 44. Question

**Look closely at Cell 0 of `Pydantic.ipynb`:**

```python
try:
    from google.colab import userdata
    OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
except Exception:
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
```

**Why is this `try`/`except` pattern followed immediately by `if not OPENROUTER_API_KEY: raise ValueError(...)`?**

- [ ] **A.** So the code works both inside Google Colab (via `userdata.get`) and locally outside Colab (via `os.environ.get`), while failing fast with a clear message if neither source provides the key
- [ ] **B.** Because `userdata.get` returns a `ValidationError` on every valid key
- [ ] **C.** To automatically generate a new OpenRouter API key when one is missing
- [ ] **D.** To convert the API key string into an integer

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Outside Google Colab, importing `google.colab` raises `ModuleNotFoundError` (caught by `except Exception`), so it falls back to `os.environ.get`; if still missing/empty, raising `ValueError` tells the user exactly how to configure Colab Secrets.
- **Option B (Incorrect):** `userdata.get` returns the secret string, not a `ValidationError`.
- **Option C (Incorrect):** API keys cannot be auto-generated by client code.
- **Option D (Incorrect):** API keys remain strings (e.g., starting with `sk-or-v1...`).

</details>

---

### 45. Question

**In Cell 0 of `Pydantic.ipynb`, what bug exists right after the `if not OPENROUTER_API_KEY:` check if someone tries to run Cell 0 locally outside Google Colab?**

```python
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found...")

print("Key loaded:", OPENROUTER_API_KEY[:8] + "...")
OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
```

- [ ] **A.** `OPENROUTER_API_KEY[:8]` reverses the API key string
- [ ] **B.** Calling `userdata.get("OPENROUTER_API_KEY")` unconditionally on the next line raises a `NameError` outside Colab because `from google.colab import userdata` failed in the `try` block
- [ ] **C.** `requests.post` cannot accept an `Authorization` header
- [ ] **D.** `time.sleep(2)` blocks indefinitely on Windows

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[:8]` slices the first 8 characters; it does not reverse the string (`[::-1]`).
- **Option B (Correct):** In Cell 0 of `Pydantic.ipynb`, line `OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")` appears *again* outside the `try` block, so running locally outside Colab where `google.colab` doesn't exist would raise `NameError: name 'userdata' is not defined`.
- **Option C (Incorrect):** `Authorization: Bearer ...` is the standard OpenRouter HTTP header.
- **Option D (Incorrect):** `time.sleep(2)` sleeps for 2 seconds and resumes.

</details>

---

### 46. Question

**In Cell 0's `ask_llm` helper, how does the function respond when OpenRouter returns HTTP status code `429`?**

- [ ] **A.** It raises a `ValidationError` immediately
- [ ] **B.** It prints a rate-limit message, waits 2 seconds (`time.sleep(2)`), retries the `requests.post` call once, and returns `None` if the retry also fails
- [ ] **C.** It loops forever with exponential backoff until status `200` is returned
- [ ] **D.** It automatically upgrades the OpenRouter billing tier

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ask_llm` does not use Pydantic or raise `ValidationError`.
- **Option B (Correct):** Cell 0 explicitly checks `elif response.status_code == 429:`, sleeps 2 seconds, issues one retry `requests.post`, returns content if 200, or prints `"Retry also failed: ..."` and returns `None`.
- **Option C (Incorrect):** There is no loop; it retries only once.
- **Option D (Incorrect):** Client code cannot upgrade billing tiers.

</details>

---

### 47. Question

**In `Notes.md`, a developer wants to send a validated `SupportTicketV3` object to an external REST webhook or database expecting JSON. Why shouldn't they pass the `SupportTicketV3` Python object directly as a raw string?**

- [ ] **A.** Because a `SupportTicketV3` instance is a Python object, not a JSON string; they should call `.model_dump_json()` (or `.model_dump()` for a dict) first
- [ ] **B.** Because `SupportTicketV3` objects are deleted immediately after `__init__` finishes
- [ ] **C.** Because Pydantic objects store all integers as hexadecimal strings
- [ ] **D.** Because REST webhooks only accept `ValidationError` objects

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` emphasizes that `ticket` is a Python class instance, not JSON; external systems require `.model_dump_json()` (for JSON text) or `.model_dump()` (for a Python dict passed to a JSON encoder).
- **Option B (Incorrect):** Instances persist normally in Python memory like any object.
- **Option C (Incorrect):** Integers are stored as standard Python `int` values.
- **Option D (Incorrect):** Webhooks expect serialized domain data, not exception objects.

</details>

---

### 48. Question

**Which of the following inputs to `MovieReview(title=..., rating=..., sentiment=..., is_recommended=...)` from Pre-Read Section B will SUCCEED with Pydantic coercion? Select all that apply.**

```python
class MovieReview(BaseModel):
    title: str
    rating: int = Field(ge=1, le=5)
    sentiment: str
    is_recommended: bool
```

- [ ] **A.** `title="Test", rating="3", sentiment="neutral", is_recommended="false"`
- [ ] **B.** `title="Test", rating="4.0", sentiment="positive", is_recommended="1"`
- [ ] **C.** `title="Test", rating="4.5", sentiment="positive", is_recommended="true"`
- [ ] **D.** `title="Test", rating=5, sentiment="positive", is_recommended="maybe"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `"3"` coerces to `3` (`1 ≤ 3 ≤ 5`) and `"false"` coerces to `False`.
- **Option B (Correct):** In Pydantic v2, `"4.0"` coerces cleanly to `int(4)` (since it has no fractional part) and `"1"` coerces to `True`.
- **Option C (Incorrect):** `"4.5"` has a fractional part and cannot be parsed as a valid integer (`int_parsing` `ValidationError`).
- **Option D (Incorrect):** `"maybe"` cannot be unambiguously coerced to a boolean (`bool_parsing` `ValidationError`).

</details>

---

### 49. Question

**You are filling in the `FeedbackEntry` practice exercise in Cell 31 of `Pydantic.ipynb` for analyzing product reviews (`"The new blender is great but shipping took way too long -- 10 days! Might return it if it happens again."`). Which field definitions match the template placeholders?**

```python
class FeedbackEntry(BaseModel):
    customer_sentiment: Literal[___, ___, ___]
    product_mentioned: ___
    follow_up_needed: ___
    priority: int = Field(ge=___, le=___)
```

- [ ] **A.** `Literal["positive", "negative", "neutral"]` (or `"mixed"`), `str`, `bool`, and `Field(ge=1, le=5)`
- [ ] **B.** `Literal[1, 2, 3]`, `int`, `Literal["yes"]`, and `Field(ge=100, le=10)`
- [ ] **C.** `Literal["blender"]`, `float`, `int`, and `Field(ge="high", le="low")`
- [ ] **D.** `Literal[True, False, None]`, `bool`, `str`, and `Field(ge=0, le=0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Three sentiment categories (e.g. `"positive"`, `"negative"`, `"neutral"`), product name (`str`), boolean flag (`bool`), and an integer priority range such as `1` to `5` fit the template cleanly.
- **Option B (Incorrect):** `ge=100, le=10` is an impossible empty range, and sentiment/product types do not match.
- **Option C (Incorrect):** `ge` and `le` require numeric bounds, not strings `"high"`/`"low"`.
- **Option D (Incorrect):** `ge=0, le=0` allows only `0` for priority, and `product_mentioned` should be a string, not `bool`.

</details>

---

### 50. Question

**Why does `instructor.from_openai` work with OpenRouter even though `instructor`'s method is named `from_openai` and you want to call `"anthropic/claude-3.5-sonnet"` or `"google/gemini-2.0-flash-001"`?**

- [ ] **A.** Because OpenRouter exposes an OpenAI-compatible Chat Completions API at `https://openrouter.ai/api/v1` and routes the `model` string to the chosen provider (provided the model supports tool calling)
- [ ] **B.** Because OpenAI owns Anthropic and Google
- [ ] **C.** Because `instructor.from_openai` translates Python into Anthropic's proprietary SDK automatically without using `base_url`
- [ ] **D.** Because Pydantic forces OpenAI's servers to forward requests to Google

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in Pre-Read Section C and `Notes.md`, OpenRouter implements the OpenAI-compatible API specification, so patching an `OpenAI(base_url="https://openrouter.ai/api/v1", ...)` client with `instructor.from_openai` works across OpenRouter-hosted models that support tool calling.
- **Option B (Incorrect):** OpenAI, Anthropic, and Google are separate companies; OpenRouter acts as the unified gateway.
- **Option C (Incorrect):** Routing depends explicitly on setting `base_url="https://openrouter.ai/api/v1"` on the `OpenAI` client.
- **Option D (Incorrect):** Pydantic does not control server-side routing at OpenAI.

</details>

---
### 51. Question

**In a user-facing chatbot (Practice Exercise 5 of the Pre-Read), an `instructor` call exhausts `max_retries=2` and raises `InstructorRetryException`. Which response strategy is recommended for production UX?**

- [ ] **A.** Display the raw Python traceback and `ValidationError` JSON directly to the end user
- [ ] **B.** Catch `InstructorRetryException`, log the validation error internally for engineering diagnostics, and either fall back to a safe default, ask the user to rephrase, or route to human review
- [ ] **C.** Increase `max_retries` to `1000` inside an infinite `while True:` loop
- [ ] **D.** Silently swallow the exception and return an empty string as if extraction succeeded

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Exposing raw stack traces degrades UX and leaks internal schema details.
- **Option B (Correct):** Pre-Read Section E explicitly recommends catching the retry exception, logging the underlying validation details, and gracefully falling back (default, rephrase prompt, or manual review).
- **Option C (Incorrect):** Excessive retries burn tokens and time out user requests.
- **Option D (Incorrect):** Silently swallowing exceptions masks recurring schema failures.

</details>

---

### 52. Question

**Consider the automated ticket triage workflow diagram in `video_summary.md`:**

```rust
Customer Message -> [OpenRouter / LLM Call via Instructor]
   |-- Valid Response -> [Pydantic Type Check] -> [Save to Database / Dispatch]
   |-- Validation Failure -> auto-retry up to max_retries
   '-- [Max Retries Exhausted] -> [Log Warning & Route to Manual Human Review Queue]
```

**Which scenarios would trigger routing a ticket to the Manual Human Review Queue rather than saving directly to the database? Select all that apply.**

- [ ] **A.** Every LLM retry attempt returns an invalid `issue_category` not in `Literal[...]`
- [ ] **B.** The initial attempt fails `urgency_score <= 5`, and retry #1 fixes it to `urgency_score=4`
- [ ] **C.** After exhausting retries, `urgency_score` is still `9` or `order_number` is still `"unknown"`
- [ ] **D.** The initial attempt succeeds with `requires_manager` omitted (taking default `False`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** If all retry attempts fail `Literal` validation, retries are exhausted and the ticket routes to manual review.
- **Option B (Incorrect):** If retry #1 succeeds, Pydantic validation passes and the ticket is saved to the database.
- **Option C (Correct):** Persistent constraint (`urgency_score=9`) or type (`"unknown"`) failures after max retries trigger the fallback queue.
- **Option D (Incorrect):** Omitting a field with a default (`requires_manager: bool = False`) is completely valid and succeeds immediately.

</details>

---

### 53. Question

**In `SupportTicketV3`, why does omitting `requires_manager` succeed while omitting `customer_name` raises a `ValidationError`?**

- [ ] **A.** Because `bool` fields are always optional in Python, whereas `str` fields are always required
- [ ] **B.** Because `requires_manager: bool = False` defines a default value (`False`), whereas `customer_name: str` has no default and is therefore required
- [ ] **C.** Because `SupportTicketV3` only checks the first four attributes
- [ ] **D.** Because `customer_name` appears before `issue_category`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A `bool` field without a default (such as `is_recommended: bool` in `MovieReview`) is strictly required.
- **Option B (Correct):** Default values determine optionality in Pydantic: `= False` makes `requires_manager` optional, while fields without defaults remain mandatory.
- **Option C (Incorrect):** Pydantic validates all declared model fields regardless of position.
- **Option D (Incorrect):** Attribute order does not determine whether a field is required.

</details>

---

### 54. Question

**An engineer writes `model="openai/gpt-4o-mini"` on an `OpenAI` client where `base_url` was accidentally omitted (defaulting to OpenAI's official endpoint), passing an `OPENROUTER_API_KEY`. What happens?**

- [ ] **A.** The request fails authentication/model lookup because OpenAI's endpoint does not recognize OpenRouter keys or `"openai/gpt-4o-mini"` vendor-prefixed model IDs
- [ ] **B.** OpenAI automatically forwards the request to OpenRouter
- [ ] **C.** `instructor` corrects `base_url` to OpenRouter automatically
- [ ] **D.** Pydantic validates the key locally and returns a mock response

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` warns that calling `"openai/gpt-4o-mini"` requires either routing through OpenRouter (`base_url="https://openrouter.ai/api/v1"`) with an OpenRouter key, or using OpenAI's endpoint with an OpenAI key and OpenAI's model name.
- **Option B (Incorrect):** OpenAI's servers do not forward requests to OpenRouter.
- **Option C (Incorrect):** `instructor.from_openai` wraps the provided client without altering its `base_url`.
- **Option D (Incorrect):** Pydantic never intercepts HTTP client calls to fabricate mock responses.

</details>

---

### 55. Question

**Suppose you pass a plain Python `int` `12345` for `customer_name: str` in `SupportTicketV3` (`Pydantic v2`). Based on Pydantic v2's strict string handling, what happens?**

- [ ] **A.** Pydantic automatically coerces `12345` to `"12345"`
- [ ] **B.** Pydantic raises a `ValidationError` (`string_type`: Input should be a valid string) because Pydantic v2 does not coerce `int` to `str`
- [ ] **C.** Pydantic turns `customer_name` into `None`
- [ ] **D.** Pydantic converts `12345` to `"one two three four five"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** While Pydantic v1 coerced integers to strings, Pydantic v2 (used throughout this course, `pydantic 2.12–2.13`) intentionally rejects raw `int` inputs for `str` fields.
- **Option B (Correct):** Verified in Pydantic v2: passing `customer_name=123` raises `ValidationError` with `type='string_type'`.
- **Option C (Incorrect):** Invalid types raise `ValidationError` rather than becoming `None`.
- **Option D (Incorrect):** Pydantic never converts integers to English words.

</details>

---

### 56. Question

**Which inputs for `urgency_score: int = Field(ge=1, le=5)` in `SupportTicketV3` will trigger a `ValidationError`? Select all that apply.**

- [ ] **A.** `urgency_score=0`
- [ ] **B.** `urgency_score=5`
- [ ] **C.** `urgency_score=6`
- [ ] **D.** `urgency_score=4.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `0 < 1`, violating `ge=1` (`greater_than_equal`).
- **Option B (Incorrect):** `5` satisfies `1 ≤ 5 ≤ 5` because `le=5` is inclusive.
- **Option C (Correct):** `6 > 5`, violating `le=5` (`less_than_equal`).
- **Option D (Correct):** A `float` with a non-zero fractional part (`4.5`) cannot coerce to `int` and raises `int_from_float`.

</details>

---

### 57. Question

**A team is building a document extraction pipeline using `instructor` and wants to swap from `"openai/gpt-4o-mini"` to `"anthropic/claude-3.5-sonnet"` on OpenRouter. What code changes are required?**

- [ ] **A.** Rewrite all `BaseModel` classes into Anthropic's custom XML schema format
- [ ] **B.** Change only the `model="..."` string in `client.chat.completions.create(...)` (assuming the chosen model supports tool calling), keeping `base_url`, `instructor.from_openai`, and `response_model` unchanged
- [ ] **C.** Uninstall Pydantic and install a separate `anthropic-pydantic` library
- [ ] **D.** Remove `max_retries` because only OpenAI models support retries

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic `BaseModel` definitions are model-agnostic.
- **Option B (Correct):** OpenRouter acts as a unified gateway for GPT, Claude, Gemini, and Llama models via the same OpenAI-compatible client, so switching models only requires updating the `model` identifier (provided the model supports tool calling).
- **Option C (Incorrect):** No separate Pydantic package exists per vendor.
- **Option D (Incorrect):** `instructor`'s retry loop works across any provider/model wrapped via `from_openai`.

</details>

---

### 58. Question

**In `Notes.md`, how does the author suggest students practice writing Pydantic and `instructor` code without relying on Google Colab's auto-completion?**

- [ ] **A.** Delete Python from Colab and write pseudocode on paper only
- [ ] **B.** Turn off inline completions in Colab under Settings → AI assistance → "Show AI-powered inline completions", while still using an AI assistant to explain unfamiliar lines
- [ ] **C.** Set `max_retries=0` in every notebook cell
- [ ] **D.** Disable `ValidationError` globally in Python

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Active coding practice in Colab is encouraged, not paper-only pseudocode.
- **Option B (Correct):** `Notes.md` explicitly recommends disabling "Show AI-powered inline completions" under Settings → AI assistance to practice coding unaided, and working through easy/medium/hard Pydantic exercises.
- **Option C (Incorrect):** `max_retries` is an `instructor` API parameter, not a Colab editor setting.
- **Option D (Incorrect):** Disabling `ValidationError` is neither possible nor recommended.

</details>

---

### 59. Question

**You call `SupportTicketV3.model_validate_json(raw_str)` where `raw_str` is NOT valid JSON at all (e.g., `"Here is your ticket: {bad json"` with trailing text and unquoted keys). What does Pydantic do?**

- [ ] **A.** It silently repairs the broken JSON using regex
- [ ] **B.** It raises a `ValidationError` (`json_invalid`) indicating invalid JSON syntax
- [ ] **C.** It returns an empty `SupportTicketV3` object
- [ ] **D.** It calls OpenRouter automatically to reformat `raw_str`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `model_validate_json` requires valid JSON syntax and does not guess/repair malformed JSON text.
- **Option B (Correct):** Pydantic v2 wraps malformed JSON parsing failures inside `ValidationError` (`type='json_invalid'`), so `except ValidationError` catches both malformed JSON and schema violations cleanly.
- **Option C (Incorrect):** Invalid input never returns an empty model instance.
- **Option D (Incorrect):** Pydantic operates strictly locally.

</details>

---

### 60. Question

**Compare `TicketV3` from `Notes.md` (`Literal["shipping", "billing", "defective item", "other"]`) with `SupportTicketV3` from `Pydantic.ipynb` (`Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]`). What happens if an LLM trained on the Notes' lowercase prompt outputs `"defective item"` into `Pydantic.ipynb`'s `SupportTicketV3`?**

- [ ] **A.** It succeeds because Pydantic normalizes underscores and spaces
- [ ] **B.** It raises a `ValidationError` (`literal_error`) because both casing and space vs. underscore differ from `"DEFECTIVE_ITEM"`
- [ ] **C.** It coerces `"defective item"` to `"OTHER"`
- [ ] **D.** It automatically updates the `Literal` tuple at runtime

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Literal` does not normalize spaces, underscores, or letter casing.
- **Option B (Correct):** Exact string equality is required for `Literal`, so `"defective item"` fails against `Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]`.
- **Option C (Incorrect):** Failed `Literal` checks never fall back to `"OTHER"`.
- **Option D (Incorrect):** Type annotations on a class are immutable at runtime validation.

</details>

---

### 61. Question

**Which scenarios illustrate why "Schema Enforcement over Prompting" (from `video_summary.md`) is superior for enterprise microservices? Select every correct statement.**

- [ ] **A.** It eliminates brittle prompt tricks like `"Output ONLY valid JSON, do not include markdown"`
- [ ] **B.** Clean `model_dump_json()` serialization integrates directly with SQL databases, REST webhooks, and messaging queues
- [ ] **C.** It separates generative reasoning (the LLM) from deterministic contract enforcement (Pydantic)
- [ ] **D.** It removes the need for an API key when calling OpenRouter

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `video_summary.md` explicitly lists eliminating brittle JSON-formatting prompt hacks as a core architectural advantage.
- **Option B (Correct):** Standardized JSON output feeds directly into downstream databases, webhooks, and queues.
- **Option C (Correct):** Separation of concerns keeps probabilistic generation distinct from deterministic validation.
- **Option D (Incorrect):** OpenRouter always requires an API key regardless of schema enforcement.

</details>

---

### 62. Question

**In `Notes.md`, the `SupportTicket` -> `Student` examples illustrate that multiple independent instances (`rahul`, `rani`) can be created from a single `BaseModel` class. What happens if you modify `rahul.roll_number = 99999` after instantiation?**

- [ ] **A.** `rani.roll_number` also changes to `99999` because they share one carton box
- [ ] **B.** Only `rahul`'s instance attribute changes (note also that by default Pydantic models allow attribute assignment unless configured frozen), while `rani` keeps `48214`
- [ ] **C.** Both instances convert into Python dictionaries
- [ ] **D.** `Student` deletes `rani` from memory

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Each instance is its own separate object ("box") with independent attribute values.
- **Option B (Correct):** Changing an instance attribute on `rahul` affects only `rahul`, leaving `rani` untouched.
- **Option C (Incorrect):** Modifying an attribute does not convert objects into dictionaries.
- **Option D (Incorrect):** Mutating one instance has no effect on other instances' lifetimes.

</details>

---

### 63. Question

**Suppose an LLM returns `{"customer_name": "R. Verma", "order_number": 55210, "issue_category": "SHIPPING", "urgency_score": 2, "extra_hallucinated_field": "abc"}` when validating against `SupportTicketV3` (using default Pydantic `BaseModel` settings). What happens?**

- [ ] **A.** Pydantic raises a `ValidationError` for the extra key by default
- [ ] **B.** By default (`extra='ignore'`), Pydantic ignores the extra key and returns a valid `SupportTicketV3` instance with only the 5 declared fields
- [ ] **C.** Pydantic adds `extra_hallucinated_field` as a new attribute on `SupportTicketV3` permanently
- [ ] **D.** Pydantic replaces `customer_name` with `"abc"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Raising on extra fields requires `model_config = ConfigDict(extra='forbid')`; the default in Pydantic v2 is `extra='ignore'`.
- **Option B (Correct):** With default `BaseModel` configuration, undeclared extra fields are ignored during validation, leaving the validated object with only its declared schema fields.
- **Option C (Incorrect):** Extra keys are discarded, not added to the class or instance.
- **Option D (Incorrect):** Existing valid fields are never overwritten by extra keys.

</details>

---

### 64. Question

**Why does `Notes.md` mention `order_date` and `due_date` alongside `Literal["pending", "shipped", "delivered", "delayed"]` in an order-management system?**

- [ ] **A.** To illustrate that `BaseModel` schemas can combine integer IDs, date types, and `Literal`-constrained status strings in real domain models beyond support tickets
- [ ] **B.** Because `SupportTicketV3` requires `order_date` as a hidden sixth field
- [ ] **C.** Because `Literal` only works when paired with at least two date fields
- [ ] **D.** To show that Pydantic cannot validate strings unless dates are present

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` uses order management (integer order number, date types for order/due dates, and `Literal` status) as a second domain example showing how Pydantic gives full structural control.
- **Option B (Incorrect):** `SupportTicketV3` only has 5 fields (`customer_name`, `order_number`, `issue_category`, `urgency_score`, `requires_manager`).
- **Option C (Incorrect):** `Literal` works independently on any field.
- **Option D (Incorrect):** String validation has no dependency on date fields.

</details>

---

### 65. Question

**Which failure mode from `video_summary.md` (`process_customer_ticket`) should route a message to a dead-letter/API-error queue rather than the human schema-triage review queue?**

- [ ] **A.** `ValidationError` raised when `issue_category` is `"refund"` instead of `"billing"`
- [ ] **B.** Network timeout or HTTP 503 outage caught by `except Exception as e:`
- [ ] **C.** `ValidationError` raised when `urgency_score` is `0`
- [ ] **D.** `ValidationError` raised when `order_number` is `"not-a-number"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A `Literal` mismatch is a schema validation failure routed to manual triage review.
- **Option B (Correct):** `video_summary.md` explicitly routes schema violations (`ValidationError`) to human triage review, while network/API exceptions (`except Exception`) are routed to the dead-letter/API-error queue.
- **Option C (Incorrect):** An out-of-bounds `urgency_score` is a schema violation, not an API outage.
- **Option D (Incorrect):** An unparseable `order_number` is a schema violation.

</details>

---

### 66. Question

**A developer inspects `extract_ticket_safely` in `Pydantic.ipynb` Cell 30 and notices a subtle mismatch compared to Pre-Read Section E:**

```python
# Pre-Read Section E:
# Caught exception when retries exhausted: InstructorRetryException
# Cell 30:
try:
    result = client.chat.completions.create(..., response_model=ExtractedTicket, max_retries=max_retries)
    return result
except ValidationError as e:
    print(f"Could not extract a valid ticket after retries. Errors: {e.errors()}")
    return None
except Exception as e:
    print(f"Unexpected error during extraction: {e}")
    return None
```

**Given that `InstructorRetryException` in `instructor` inherits from `Exception` (and NOT from `pydantic.ValidationError`), which `except` block in Cell 30 actually executes when `instructor` exhausts all retries?**

- [ ] **A.** `except ValidationError as e:` executes first because `InstructorRetryException` is a subclass of `ValidationError`
- [ ] **B.** `except Exception as e:` executes because `InstructorRetryException` inherits from `InstructorError -> Exception`, not `ValidationError`
- [ ] **C.** Neither `except` block executes and Python crashes with `SystemExit`
- [ ] **D.** Both `except` blocks execute sequentially for the same exception

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In `instructor`, `InstructorRetryException`'s MRO is `InstructorRetryException -> InstructorError -> Exception`; it does not inherit from `ValidationError`.
- **Option B (Correct):** Because `InstructorRetryException` is not a `ValidationError`, Python skips `except ValidationError:` and enters `except Exception as e:` (which still safely logs and returns `None`!). Pre-Read Section E specifically recommends catching `InstructorRetryException` explicitly so retry exhaustion isn't conflated with general exceptions.
- **Option C (Incorrect):** `except Exception as e:` catches `InstructorRetryException` cleanly.
- **Option D (Incorrect):** Python executes at most one matching `except` handler per raised exception.

</details>

---

### 67. Question

**In `Pre-Read` Section C, `instructor` adds `"description"` and per-property `"title"` keys when converting `Person` into a tool schema. Why did the author omit them from the simplified JSON snippet in the reading?**

- [ ] **A.** Because OpenRouter rejects schemas that contain `"title"` keys
- [ ] **B.** For visual brevity in the reading while accurately noting that `Person.model_json_schema()` generates the full `parameters` schema sent to the model
- [ ] **C.** Because Pydantic v2 removed `"title"` from `model_json_schema()`
- [ ] **D.** Because `Person` has no `str` attributes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** OpenRouter and OpenAI accept standard JSON Schema `"title"` and `"description"` keys without issue.
- **Option B (Correct):** Section C explicitly explains: "(the real request also includes an auto-generated `description` field and per-property `title`s, left out below for brevity)".
- **Option C (Incorrect):** Pydantic v2 includes `"title"` on both the root schema and every property by default.
- **Option D (Incorrect):** `Person` has `name: str`.

</details>

---

### 68. Question

**Suppose you are extracting structured tickets where 10% of incoming messages are completely off-topic spam (like `"win a free prize now"`). Using `ExtractedTicket(customer_name: str, order_number: int, issue_category: Literal[...])` without extra constraints, what risk was demonstrated in Cell 30?**

- [ ] **A.** The LLM will refuse to answer and delete the database
- [ ] **B.** The LLM may fabricate plausible placeholder values (such as `order_number=0` and `issue_category='OTHER'`) that satisfy the loose schema instead of triggering a validation failure
- [ ] **C.** `ExtractedTicket` will automatically classify spam as `ValidationError`
- [ ] **D.** `instructor` will switch to `max_retries=100`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The LLM simply fills the forced tool schema as best it can.
- **Option B (Correct):** Cell 30 empirically demonstrated this exact behavior: given `"asdkj not really a support message at all, just noise"`, the model returned `customer_name='asdkj' order_number=0 issue_category='OTHER'`, passing `ExtractedTicket` validation.
- **Option C (Incorrect):** Without explicit semantic fields (e.g., `is_valid_ticket: bool`) or tighter `Field` constraints (`order_number: int = Field(ge=1)`), Pydantic cannot tell spam from a real ticket.
- **Option D (Incorrect):** `max_retries` never changes dynamically on its own.

</details>

---

### 69. Question

**Which of the following practices directly helps reduce silent hallucinations like `order_number=0` on noisy inputs? Select all that apply.**

- [ ] **A.** Using `Optional[int] = None` when a field may genuinely be absent in the text
- [ ] **B.** Adding `Field(ge=1)` when positive order IDs are required
- [ ] **C.** Including a clear `Field(description=...)` or an explicit category/flag for non-ticket noise
- [ ] **D.** Removing `response_model` and parsing raw LLM text with `eval()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Allowing `None` lets the model report missing information honestly instead of inventing `0`.
- **Option B (Correct):** `Field(ge=1)` prevents `0` or negative numbers from passing validation.
- **Option C (Correct):** Descriptions and dedicated classification flags guide the LLM on how to handle noise explicitly.
- **Option D (Incorrect):** `eval()` on raw LLM output is both brittle and a severe security vulnerability.

</details>

---

### 70. Question

**In `Pre-Read` Section B, why did `MovieReview(title="Barbie", rating=5, is_recommended=True)` fail even though `title`, `rating`, and `is_recommended` were all valid values?**

- [ ] **A.** Because `rating=5` exceeds `le=5`
- [ ] **B.** Because `sentiment` (a required `str` field with no default) was omitted, triggering `"Field required"` at `loc=('sentiment',)`
- [ ] **C.** Because `"Barbie"` is too short for `title`
- [ ] **D.** Because `is_recommended` must be passed as `"true"` instead of `True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `5 <= 5` is valid under `le=5`.
- **Option B (Correct):** Pre-Read Section B uses this exact call to demonstrate missing required field detection: `Missing required field: Field required | field: ('sentiment',)`.
- **Option C (Incorrect):** `title: str` has no `min_length` constraint in `MovieReview`.
- **Option D (Incorrect):** Native Python `True` is the exact expected type for `bool`.

</details>

---

### 71. Question

**Trace Cell 9 of `Pydantic.ipynb`:**

```python
class SupportTicket(BaseModel):
    customer_name: str
    order_number: int
    issue_description: str

ticket2 = SupportTicket(
    customer_name="Anita Rao",
    order_number="48910",
    issue_description="Billing question",
)
print(ticket2.order_number, type(ticket2.order_number))
```

**What exact output does this cell produce?**

- [ ] **A.** `48910 <class 'str'>`
- [ ] **B.** `48910 <class 'int'>`
- [ ] **C.** `"48910" <class 'str'>`
- [ ] **D.** `ValidationError` is raised

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic coerces `"48910"` to `int`, so its runtime type is `<class 'int'>`, not `<class 'str'>`.
- **Option B (Correct):** Cell 9's exact output is `48910 <class 'int'>`.
- **Option C (Incorrect):** `print(str)` in Python prints without surrounding quotes, and the type is `int`.
- **Option D (Incorrect):** `"48910"` contains only digits and parses cleanly into an integer.

</details>

---

### 72. Question

**Trace Cell 10 of `Pydantic.ipynb`:**

```python
ticket3 = SupportTicket(
    customer_name="Anita Rao",
    order_number="A48910",
    issue_description="Billing question",
)
print(ticket2.order_number, type(ticket2.order_number))
```

**What happens when Cell 10 runs?**

- [ ] **A.** `order_number` is coerced to `48910` by stripping `'A'`
- [ ] **B.** `ValidationError` is raised on `order_number` with error type `int_parsing` (`unable to parse string as an integer`), so the `print` line never executes
- [ ] **C.** `order_number` defaults to `0`
- [ ] **D.** `ticket2.order_number` prints `A48910 <class 'str'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic does not strip alphabetic prefixes like `'A'` when parsing integers.
- **Option B (Correct):** Cell 10's exact output is `ValidationError: 1 validation error for SupportTicket ... [type=int_parsing, input_value='A48910', input_type=str]`, aborting before `print(...)`.
- **Option C (Incorrect):** No default value exists for `order_number`.
- **Option D (Incorrect):** Execution stops on the `SupportTicket(...)` call before reaching `print`.

</details>

---

### 73. Question

**In Cell 0 of `Pydantic.ipynb`, what does `print("Key loaded:", OPENROUTER_API_KEY[:8] + "...")` display for a key starting with `"sk-or-v1-99887766"`?**

- [ ] **A.** `Key loaded: sk-or-v1-99887766...`
- [ ] **B.** `Key loaded: sk-or-v1...`
- [ ] **C.** `Key loaded: ...99887766`
- [ ] **D.** `Key loaded: sk-or-v...`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[:8]` takes only the first 8 characters, not the full key.
- **Option B (Correct):** `"sk-or-v1"` has length 8 (`s-k---o-r---v-1`), so `OPENROUTER_API_KEY[:8] + "..."` prints `Key loaded: sk-or-v1...` (matching Cell 0's actual output) without leaking the secret.
- **Option C (Incorrect):** `[:8]` slices from the start, not the end.
- **Option D (Incorrect):** `"sk-or-v"` is only 7 characters.

</details>

---

### 74. Question

**In Cell 0 of `Pydantic.ipynb`, examine the two `ask_llm` calls:**

```python
print(ask_llm("What is 12 * 8?"))
print(ask_llm(
    "Translate 'good morning' to French.",
    system_message="You are a translation assistant. Reply with only the translation, nothing else."
))
```

**Which statements accurately describe what `ask_llm` sends in the HTTP `payload` for the second call? Select all that apply.**

- [ ] **A.** `messages` has length 2: a `"system"` message followed by a `"user"` message
- [ ] **B.** `model` defaults to `"openai/gpt-4o-mini"` and `temperature` defaults to `0.7`
- [ ] **C.** `response_model` is included in `payload` automatically by `ask_llm`
- [ ] **D.** `ask_llm` extracts the reply via `data["choices"][0]["message"]["content"]` when `status_code == 200`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** When `system_message` is truthy, `ask_llm` appends `{"role": "system", ...}` first and `{"role": "user", ...}` second.
- **Option B (Correct):** The function signature specifies `model="openai/gpt-4o-mini", temperature=0.7`.
- **Option C (Incorrect):** `ask_llm` uses raw `requests.post` without `instructor` or `response_model`.
- **Option D (Correct):** On HTTP 200, `ask_llm` returns `data["choices"][0]["message"]["content"]`.

</details>

---

### 75. Question

**In Cell 25 and Cell 26 of `Pydantic.ipynb`, `base_client` (before `instructor.from_openai`) is used to call `openai/gpt-4o-mini`. What does `type(response)` return?**

- [ ] **A.** `<class '__main__.ExtractedTicket'>`
- [ ] **B.** `openai.types.chat.chat_completion.ChatCompletion`
- [ ] **C.** `<class 'dict'>`
- [ ] **D.** `<class 'str'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** An `ExtractedTicket` instance is only returned after patching with `instructor.from_openai` and passing `response_model=ExtractedTicket`.
- **Option B (Correct):** Cell 26's exact output is `openai.types.chat.chat_completion.ChatCompletion`.
- **Option C (Incorrect):** The OpenAI v2 SDK returns a typed `ChatCompletion` object, not a plain `dict`.
- **Option D (Incorrect):** The raw text lives inside `response.choices[0].message.content`, while `response` itself is a `ChatCompletion` object.

</details>

---
### 76. Question

**Trace Cell 16 of `Pydantic.ipynb`:**

```python
class SupportTicketV3(BaseModel):
    customer_name: str
    order_number: int
    issue_category: Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]
    urgency_score: int = Field(ge=1, le=5, description="Urgency from 1 (low) to 5 (critical)")
    requires_manager: bool = False

t = SupportTicketV3(
    customer_name="Priya Nair",
    order_number=91022,
    issue_category="BILLING",
    urgency_score=4,
)
print(t)
```

**What exact output is printed by `print(t)`?**

- [ ] **A.** `{'customer_name': 'Priya Nair', 'order_number': 91022, 'issue_category': 'BILLING', 'urgency_score': 4, 'requires_manager': False}`
- [ ] **B.** `customer_name='Priya Nair' order_number=91022 issue_category='BILLING' urgency_score=4 requires_manager=False`
- [ ] **C.** `customer_name='Priya Nair' order_number=91022 issue_category='BILLING' urgency_score=4`
- [ ] **D.** `ValidationError: Field required [requires_manager]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is the dictionary representation returned by `t.model_dump()`, not `print(t)`.
- **Option B (Correct):** Cell 16 prints Pydantic's default `__str__` format (`key=value` space-separated), including the defaulted `requires_manager=False`.
- **Option C (Incorrect):** `requires_manager=False` is included in `print(t)` even when omitted during instantiation.
- **Option D (Incorrect):** `requires_manager` has default `False`, so omitting it succeeds without error.

</details>

---

### 77. Question

**Trace Cells 17 and 19 of `Pydantic.ipynb`:**

```python
data_dict = {"customer_name": "Karan Mehta", "order_number": 33012, "issue_category": "OTHER", "urgency_score": 1}
ticket_from_dict = SupportTicketV3.model_validate(data_dict)
print(ticket_from_dict.model_dump_json())
```

**What exact JSON string does `ticket_from_dict.model_dump_json()` print?**

- [ ] **A.** `{"customer_name": "Karan Mehta", "order_number": 33012, "issue_category": "OTHER", "urgency_score": 1, "requires_manager": False}`
- [ ] **B.** `{"customer_name":"Karan Mehta","order_number":33012,"issue_category":"OTHER","urgency_score":1,"requires_manager":false}`
- [ ] **C.** `{"customer_name":"Karan Mehta","order_number":"33012","issue_category":"OTHER","urgency_score":1}`
- [ ] **D.** `customer_name='Karan Mehta' order_number=33012 issue_category='OTHER' urgency_score=1 requires_manager=False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Valid JSON uses lowercase `false` (not Python's `False`), and Pydantic's `model_dump_json()` outputs compact JSON without spaces after `:` or `,`.
- **Option B (Correct):** Cell 19's exact output is `{"customer_name":"Karan Mehta","order_number":33012,"issue_category":"OTHER","urgency_score":1,"requires_manager":false}`.
- **Option C (Incorrect):** `order_number` is an integer (`33012`), not a string, and `requires_manager` is serialized with its default `false`.
- **Option D (Incorrect):** That is `print(ticket_from_dict)`, not `model_dump_json()`.

</details>

---

### 78. Question

**Trace Cells 20 and 21 of `Pydantic.ipynb`:**

```python
bad_data = {
    "customer_name": "Sanya Kapoor",
    "order_number": "not-a-number",
    "issue_category": "DAMAGED",
    "urgency_score": 9,
}
try:
    ticket = SupportTicketV3.model_validate(bad_data)
except ValidationError as e:
    for error in e.errors():
        print(f"Field: {error['loc']}, Problem: {error['msg']}")
```

**Which lines appear in the exact printed output? Select all that apply.**

- [ ] **A.** `Field: ('order_number',), Problem: Input should be a valid integer, unable to parse string as an integer`
- [ ] **B.** `Field: ('issue_category',), Problem: Input should be 'SHIPPING', 'BILLING', 'DEFECTIVE_ITEM' or 'other'`
- [ ] **C.** `Field: ('issue_category',), Problem: Input should be 'SHIPPING', 'BILLING', 'DEFECTIVE_ITEM' or 'OTHER'`
- [ ] **D.** `Field: ('urgency_score',), Problem: Input should be less than or equal to 5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `'not-a-number'` fails `int_parsing` with this exact `loc` tuple and message.
- **Option B (Incorrect):** In `SupportTicketV3` in the notebook, the fourth literal is uppercase `'OTHER'`, not `'other'`.
- **Option C (Correct):** Cell 21's exact second output line lists `'SHIPPING', 'BILLING', 'DEFECTIVE_ITEM' or 'OTHER'`.
- **Option D (Correct):** `urgency_score=9` violates `le=5`, producing `'Input should be less than or equal to 5'`.

</details>

---

### 79. Question

**In Cell 21 vs `Notes.md`, notice the difference in the `f`-string:**
- Cell 21: `print(f"Field: {error['loc']}, Problem: {error['msg']}")`
- `Notes.md`: `print(f"Field: {err['loc'][0]}, Problem: {err['msg']}")`

**What does `error['loc']` vs `err['loc'][0]` evaluate to for the `order_number` error?**

- [ ] **A.** `error['loc']` is `"order_number"` and `err['loc'][0]` is `'o'`
- [ ] **B.** `error['loc']` is the tuple `('order_number',)` and `err['loc'][0]` is the string `'order_number'`
- [ ] **C.** `error['loc']` is `[0]` and `err['loc'][0]` is `0`
- [ ] **D.** `error['loc']` is `None` and `err['loc'][0]` raises `TypeError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `error['loc']` is a tuple of path segments, not a bare string, so `[0]` indexes the tuple element rather than the first character `'o'`.
- **Option B (Correct):** Pydantic represents field location paths as tuples (useful for nested models); indexing `[0]` extracts `'order_number'`.
- **Option C (Incorrect):** `loc` contains field names (and list indices for nested arrays), not `[0]` for top-level attributes.
- **Option D (Incorrect):** `loc` is always a non-empty tuple for field errors.

</details>

---

### 80. Question

**Trace Pre-Read Section A:**

```python
class MovieReview(BaseModel):
    title: str
    rating: int
    sentiment: str
    is_recommended: bool

review = MovieReview(title="Dune Part Two", rating=5, sentiment="positive", is_recommended=True)
print("As dict:", review.model_dump())
print("As JSON:", review.model_dump_json())
```

**Which statements accurately compare `review.model_dump()` and `review.model_dump_json()`? Select all that apply.**

- [ ] **A.** `review.model_dump()` returns a Python `dict` where `is_recommended` has Python boolean `True` (capital `T`)
- [ ] **B.** `review.model_dump_json()` returns a `str` where `is_recommended` is serialized as JSON `true` (lowercase `t`)
- [ ] **C.** `type(review.model_dump())` is `<class 'dict'>` and `type(review.model_dump_json())` is `<class 'str'>`
- [ ] **D.** `review.model_dump_json()` mutates `review.rating` from `int` to `str` inside `review`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `model_dump()` produces a native Python dictionary with Python `bool` `True`.
- **Option B (Correct):** `model_dump_json()` produces a JSON-formatted `str` with standard JSON `true`.
- **Option C (Correct):** The return types are `dict` and `str` respectively.
- **Option D (Incorrect):** Serialization methods are read-only and never mutate the underlying model instance.

</details>

---

### 81. Question

**Trace Pre-Read Section D with `instructor`:**

```python
class Person(BaseModel):
    name: str
    age: int

set_reply_sequence([
    {"name": "John", "age": "thirty"},
    {"name": "John", "age": 30},
])

person = client.chat.completions.create(
    model="test-model",
    messages=[{"role": "user", "content": "John is 30 years old"}],
    response_model=Person,
    max_retries=2,
)
print("Final result after automatic retry:", person)
```

**What happens during execution of `client.chat.completions.create(...)`?**

- [ ] **A.** Attempt 1 returns `{"name": "John", "age": "thirty"}`, which fails `int_parsing`; `instructor` feeds the `ValidationError` back to the model; Attempt 2 returns `{"name": "John", "age": 30}`, returning `Person(name='John', age=30)`
- [ ] **B.** Attempt 1 succeeds because `"thirty"` is coerced to `30` by Pydantic
- [ ] **C.** `InstructorRetryException` is raised immediately after Attempt 1
- [ ] **D.** Attempt 2 is never called because `max_retries=2` disables retries

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section D runs this exact sequence: attempt 1 fails on `"thirty"`, `instructor` automatically sends the error back, and attempt 2 succeeds with `name='John' age=30`.
- **Option B (Incorrect):** Pydantic only parses digit strings like `"30"`, never English words like `"thirty"`.
- **Option C (Incorrect):** `max_retries=2` allows retries after attempt 1 fails, so it does not raise when attempt 2 succeeds.
- **Option D (Incorrect):** `max_retries=2` enables automatic retries.

</details>

---

### 82. Question

**Trace Pre-Read Section E with `instructor`:**

```python
set_reply_sequence([{"name": "John", "age": "thirty"}])

try:
    person = client.chat.completions.create(
        model="test-model",
        messages=[{"role": "user", "content": "John is 30 years old"}],
        response_model=Person,
        max_retries=1,
    )
    print("Unexpectedly succeeded:", person)
except Exception as e:
    print(f"Raised as expected after exhausting retries: {type(e).__name__}")
```

**What exact output is printed?**

- [ ] **A.** `Unexpectedly succeeded: name='John' age=30`
- [ ] **B.** `Raised as expected after exhausting retries: ValidationError`
- [ ] **C.** `Raised as expected after exhausting retries: InstructorRetryException`
- [ ] **D.** `Raised as expected after exhausting retries: KeyError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Every attempt returns `"thirty"`, which never validates as `int`.
- **Option B (Incorrect):** `instructor` wraps exhausted validation retries in `InstructorRetryException`, not bare `ValidationError`.
- **Option C (Correct):** Pre-Read Section E's exact output is `Raised as expected after exhausting retries: InstructorRetryException`.
- **Option D (Incorrect):** No `KeyError` occurs because both `"name"` and `"age"` keys are present.

</details>

---

### 83. Question

**In Cell 29 of `Pydantic.ipynb`, examine the code and its output:**

```python
class ExtractedTicket(BaseModel):
    customer_name: str
    order_number: int
    issue_category: Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]

result = client.chat.completions.create(
    model="openai/gpt-4o-mini",
    response_model=ExtractedTicket,
    messages=[
        {"role": "user", "content": "Hi, this is Rohan Verma, order #48213 — the item arrived cracked."}
    ],
)
print(result)
print(type(result))
print(result.issue_category)
```

**Which statements accurately reflect the output of those three `print` lines? Select all that apply.**

- [ ] **A.** Line 1 prints `customer_name='Rohan Verma' order_number=48213 issue_category='DEFECTIVE_ITEM'`
- [ ] **B.** Line 2 prints `<class '__main__.ExtractedTicket'>`
- [ ] **C.** Line 3 prints `DEFECTIVE_ITEM`
- [ ] **D.** Line 2 prints `<class 'openai.types.chat.chat_completion.ChatCompletion'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 29 extracts `Rohan Verma`, `48213`, and `'DEFECTIVE_ITEM'`.
- **Option B (Correct):** Because `client` was patched with `instructor.from_openai` and `response_model=ExtractedTicket` was passed, `type(result)` is `<class '__main__.ExtractedTicket'>`.
- **Option C (Correct):** Dot-access `result.issue_category` returns `'DEFECTIVE_ITEM'`.
- **Option D (Incorrect):** `ChatCompletion` is only returned by the unpatched `base_client` (Cell 26).

</details>

---

### 84. Question

**Which error type (`err['type']`) does Pydantic v2 emit when `MovieReview(title="T", rating=4.5, sentiment="neutral", is_recommended=True)` fails validation?**

- [ ] **A.** `int_parsing`
- [ ] **B.** `int_from_float`
- [ ] **C.** `less_than_equal`
- [ ] **D.** `literal_error`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `int_parsing` occurs when a `str` (like `"4.5"` or `"A48910"`) cannot be parsed as an integer.
- **Option B (Correct):** When a Python `float` with a fractional part (`4.5`) is passed to an `int` field, Pydantic v2 emits `type='int_from_float'` (`Input should be a valid integer, got a number with a fractional part`).
- **Option C (Incorrect):** `4.5` is not rejected by `le=5`; it fails the integer fractional check before range bounds.
- **Option D (Incorrect):** `rating` is not a `Literal` field.

</details>

---

### 85. Question

**What happens when you instantiate `MovieReview(title="T", rating="4.0", sentiment="neutral", is_recommended="0")` in Pydantic v2?**

- [ ] **A.** Fails with `int_parsing` on `"4.0"`
- [ ] **B.** Fails with `bool_parsing` on `"0"`
- [ ] **C.** Succeeds with `rating=4` (`int`) and `is_recommended=False` (`bool`)
- [ ] **D.** Succeeds with `rating=4.0` (`float`) and `is_recommended="0"` (`str`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** In Pydantic v2, numeric strings representing exact whole numbers like `"4.0"` parse cleanly into `int(4)`.
- **Option B (Incorrect):** `"0"` is unambiguously coerced by Pydantic into `False` (and `"1"` into `True`).
- **Option C (Correct):** Verified in Python with Pydantic v2: `"4.0"` → `4` (`int`) and `"0"` → `False` (`bool`).
- **Option D (Incorrect):** Pydantic enforces the declared `int` and `bool` types rather than storing `float` and `str`.

</details>

---

### 86. Question

**Look at `Person.model_json_schema()` in Pydantic v2:**

```python
class Person(BaseModel):
    name: str
    age: int
```

**What does `Person.model_json_schema()` return?**

- [ ] **A.** `{'properties': {'name': {'title': 'Name', 'type': 'string'}, 'age': {'title': 'Age', 'type': 'integer'}}, 'required': ['name', 'age'], 'title': 'Person', 'type': 'object'}`
- [ ] **B.** `{'name': str, 'age': int}`
- [ ] **C.** `'{"name": "string", "age": "integer"}'`
- [ ] **D.** `['name', 'age']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Verified directly in Python: `Person.model_json_schema()` returns a standard JSON Schema `dict` containing `'properties'` (with `'title'` and `'type'` per field), `'required'`, `'title'`, and `'type': 'object'`.
- **Option B (Incorrect):** Python type objects like `str` and `int` are not valid JSON Schema type declarations.
- **Option C (Incorrect):** `model_json_schema()` returns a Python `dict`, not a JSON string.
- **Option D (Incorrect):** It returns a full JSON Schema dictionary, not just a list of field names.

</details>

---

### 87. Question

**If you inspect `SupportTicketV3.model_json_schema()`, which field is listed under `"properties"` but OMITTED from `"required"`?**

- [ ] **A.** `customer_name`
- [ ] **B.** `order_number`
- [ ] **C.** `urgency_score`
- [ ] **D.** `requires_manager`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `customer_name: str` has no default, so it is in `"required"`.
- **Option B (Incorrect):** `order_number: int` has no default, so it is in `"required"`.
- **Option C (Incorrect):** `urgency_score: int = Field(ge=1, le=5, ...)` has no default value, so it is in `"required"`.
- **Option D (Correct):** `requires_manager: bool = False` has a default value (`False`), so JSON Schema includes it in `"properties"` (with `"default": false`) and omits it from `"required"`.

</details>

---

### 88. Question

**In `SupportTicketV3.model_json_schema()`, what keys appear inside `schema['properties']['urgency_score']`? Select all that apply.**

- [ ] **A.** `'description': 'Urgency from 1 (low) to 5 (critical)'`
- [ ] **B.** `'minimum': 1` and `'maximum': 5`
- [ ] **C.** `'type': 'integer'`
- [ ] **D.** `'enum': ['1', '2', '3', '4', '5']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Field(..., description=...)` maps directly to JSON Schema `'description'`.
- **Option B (Correct):** `ge=1` and `le=5` map to JSON Schema `'minimum': 1` and `'maximum': 5`.
- **Option C (Correct):** `int` maps to `'type': 'integer'`.
- **Option D (Incorrect):** An `int` with `ge`/`le` generates numeric bounds (`minimum`/`maximum`), not a string `'enum'`.

</details>

---

### 89. Question

**What is the key difference between `SupportTicketV3.model_validate(x)` and `SupportTicketV3.model_validate_json(x)` when `x` is a JSON string?**

- [ ] **A.** `model_validate_json(x)` parses the JSON string and validates it into a `SupportTicketV3` object, whereas `model_validate(x)` expects a Python `dict`/object and fails with `ValidationError` (`model_type`) if given a `str`
- [ ] **B.** Both behave identically on JSON strings
- [ ] **C.** `model_validate(x)` parses JSON faster than `model_validate_json(x)`
- [ ] **D.** `model_validate_json(x)` returns a `dict` while `model_validate(x)` returns a `str`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `model_validate` validates Python mappings/objects (`dict`), so passing a raw JSON `str` triggers a `model_type` `ValidationError`, whereas `model_validate_json` specifically parses JSON strings.
- **Option B (Incorrect):** They expect different input types (`dict`/object vs JSON `str`/`bytes`).
- **Option C (Incorrect):** `model_validate` rejects JSON strings altogether.
- **Option D (Incorrect):** Both return a validated `SupportTicketV3` instance when given their expected input format.

</details>

---

### 90. Question

**Consider this debugging snippet using `SupportTicketV3`:**

```python
payload = {
    "customer_name": "R. Verma",
    "order_number": 55210,
    "issue_category": "shipping",
    "urgency_score": 1,
}
SupportTicketV3.model_validate(payload)
```

**Given `SupportTicketV3` from `Pydantic.ipynb` (`issue_category: Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]`), how many validation errors are raised?**

- [ ] **A.** 0 (it succeeds cleanly)
- [ ] **B.** 1 (only `issue_category` fails `literal_error`)
- [ ] **C.** 2 (`issue_category` and `requires_manager` fail)
- [ ] **D.** 4 (all provided keys fail)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"shipping"` is lowercase, whereas the notebook's `SupportTicketV3` requires uppercase `"SHIPPING"`.
- **Option B (Correct):** `customer_name`, `order_number`, and `urgency_score=1` (`1 >= 1`) are valid, and `requires_manager` uses its default `False`; only `issue_category` fails with `literal_error` (1 error).
- **Option C (Incorrect):** `requires_manager` is optional with default `False`.
- **Option D (Incorrect):** Three of the four provided fields are completely valid.

</details>

---

### 91. Question

**What happens when you call `ticket.model_dump()` on `t = SupportTicketV3(customer_name="Priya Nair", order_number=91022, issue_category="BILLING", urgency_score=4)`?**

- [ ] **A.** It returns `{'customer_name': 'Priya Nair', 'order_number': 91022, 'issue_category': 'BILLING', 'urgency_score': 4, 'requires_manager': False}`
- [ ] **B.** It returns `{'customer_name': 'Priya Nair', 'order_number': 91022, 'issue_category': 'BILLING', 'urgency_score': 4}` (omitting `requires_manager`)
- [ ] **C.** It returns a JSON string instead of a dictionary
- [ ] **D.** It raises an `AttributeError` in Pydantic v2

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `model_dump()` includes all model fields (including defaulted fields like `requires_manager: False`) in a Python `dict`.
- **Option B (Incorrect):** Defaulted fields are only omitted if you explicitly pass `exclude_defaults=True`.
- **Option C (Incorrect):** `model_dump()` returns a `dict`; `model_dump_json()` returns a `str`.
- **Option D (Incorrect):** `model_dump()` is a core `BaseModel` method in Pydantic v2 (replacing Pydantic v1's `.dict()`).

</details>

---

### 92. Question

**In `Pydantic.ipynb` Cell 13:**

```python
class SupportTicketV2(BaseModel):
    customer_name: str
    order_number: int
    issue_category: Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]

ticket3 = SupportTicketV2(
    customer_name="Anita Rao",
    order_number=48910,
    issue_category="BILLING",
)
```

**If a developer tries to run `ticket3["issue_category"]` in Python, what error occurs?**

- [ ] **A.** `ValidationError`
- [ ] **B.** `TypeError: 'SupportTicketV2' object is not subscriptable`
- [ ] **C.** `KeyError: 'issue_category'`
- [ ] **D.** No error; it returns `'BILLING'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ValidationError` only occurs during model creation/validation, not attribute access.
- **Option B (Correct):** As emphasized in `Notes.md` and the Pre-Read (`review["rating"]` trap), a Pydantic `BaseModel` instance is a Python object, not a `dict`—you access fields via dot notation (`ticket3.issue_category`), whereas bracket indexing `ticket3[...]` raises `TypeError`!
- **Option C (Incorrect):** `KeyError` happens on missing dict keys, whereas `SupportTicketV2` does not implement `__getitem__` at all.
- **Option D (Incorrect):** Bracket subscripting fails unless converted first via `ticket3.model_dump()["issue_category"]`.

</details>

---

### 93. Question

**Which of the following lines would fix `ticket3["issue_category"]` safely? Select all that apply.**

- [ ] **A.** `ticket3.issue_category`
- [ ] **B.** `ticket3.model_dump()["issue_category"]`
- [ ] **C.** `json.loads(ticket3.model_dump_json())["issue_category"]`
- [ ] **D.** `ticket3.model_validate("issue_category")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Direct attribute dot access (`ticket3.issue_category`) is the idiomatic Pydantic way.
- **Option B (Correct):** Converting to a dictionary via `.model_dump()` supports bracket indexing.
- **Option C (Correct):** Parsing `.model_dump_json()` via `json.loads()` yields a `dict` supporting bracket indexing (though `.model_dump()` is much cleaner).
- **Option D (Incorrect):** `model_validate("issue_category")` attempts to validate a string as a full `SupportTicketV2` model and fails.

</details>

---

### 94. Question

**Examine this buggy snippet inspired by Cell 21 of `Pydantic.ipynb`:**

```python
try:
    SupportTicketV3.model_validate(bad_data)
except ValidationError as e:
    print(e.errors()['msg'])
```

**Why does `e.errors()['msg']` raise a `TypeError`?**

- [ ] **A.** Because `e.errors()` returns a `list` of dictionaries (one per field error), so it must be indexed by integer or iterated (`for error in e.errors(): error['msg']`), not indexed directly with `'msg'`
- [ ] **B.** Because `'msg'` was removed in Pydantic v2
- [ ] **C.** Because `e.errors` is an attribute rather than a method
- [ ] **D.** Because `ValidationError` has no `errors()` method

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `e.errors()` returns a `list[ErrorDetails]` (e.g., `[{'type': ..., 'loc': ..., 'msg': ...}, ...]`), so indexing a list with string `'msg'` raises `TypeError: list indices must be integers or slices, not str`.
- **Option B (Incorrect):** Each error dict in `e.errors()` does contain `'msg'`.
- **Option C (Incorrect):** `e.errors()` is indeed a method call.
- **Option D (Incorrect):** `ValidationError.errors()` is the standard diagnostic method used in both the Pre-Read and `Pydantic.ipynb`.

</details>

---

### 95. Question

**In `Pre-Read` Section B, why did `MovieReview(title="Barbie", rating=8, sentiment="positive", is_recommended=True)` print `Input should be less than or equal to 5`?**

- [ ] **A.** Because `rating=8` failed `Field(ge=1, le=5)` with error type `'less_than_equal'`
- [ ] **B.** Because `rating=8` failed integer parsing
- [ ] **C.** Because `"Barbie"` exceeded `max_length=5`
- [ ] **D.** Because `is_recommended=True` conflicts with `rating=8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `8` is a valid `int`, so it passes type checking, then fails the `le=5` constraint (`8 <= 5` is False), producing `'Input should be less than or equal to 5'`.
- **Option B (Incorrect):** `8` is already an integer.
- **Option C (Incorrect):** `title: str` has no `max_length` constraint.
- **Option D (Incorrect):** There is no cross-field validator linking `is_recommended` and `rating`.

</details>

---

### 96. Question

**Suppose you pass `{"customer_name": "R. Verma", "order_number": "48910", "issue_category": "SHIPPING", "urgency_score": True}` to `SupportTicketV3.model_validate(...)` in Pydantic v2. Wait — what happens with `urgency_score=True`?**

- [ ] **A.** It raises `ValidationError` because `bool` is never accepted for `int`
- [ ] **B.** In Python (`bool` is a subclass of `int`), Pydantic v2 coerces `True` to `1`, which satisfies `ge=1, le=5`, so validation succeeds with `urgency_score=1`
- [ ] **C.** It coerces `True` to `5`
- [ ] **D.** It leaves `urgency_score` as `True` without converting to `int`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unless `strict=True` is set, Pydantic v2 accepts `True` for non-strict `int` fields and coerces it to `1`.
- **Option B (Correct):** Empirically verified in Python on Pydantic v2.12.5: `True` converts to `int(1)`, which satisfies `1 <= 1 <= 5` (whereas `False` would coerce to `0` and fail `ge=1`!).
- **Option C (Incorrect):** `int(True)` in Python is `1`, not `5`.
- **Option D (Incorrect):** Pydantic converts `True` to `int(1)` (`type(urgency_score).__name__ == 'int'`).

</details>

---

### 97. Question

**In `Pydantic.ipynb` Cell 0, what happens if OpenRouter returns HTTP `500` (Internal Server Error) to `ask_llm("Hello")`?**

- [ ] **A.** `ask_llm` sleeps 2 seconds and retries once
- [ ] **B.** `ask_llm` enters the `else:` branch, prints `Request failed: 500 - ...`, and returns `None`
- [ ] **C.** `ask_llm` raises `ValidationError`
- [ ] **D.** `ask_llm` returns `"500"` as a string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The 2-second retry in Cell 0 only triggers when `response.status_code == 429` (rate limited).
- **Option B (Correct):** Any status code other than `200` or `429` falls into the `else:` branch, prints the status and response body, and returns `None`.
- **Option C (Incorrect):** `ask_llm` does not use Pydantic.
- **Option D (Incorrect):** It returns `None`, not `"500"`.

</details>

---

### 98. Question

**In `Pydantic.ipynb`, examine the progression of schemas across Cells 3, 12, and 15:**
- `SupportTicket` (Cell 3): `customer_name`, `order_number`, `issue_description`
- `SupportTicketV2` (Cell 12): `customer_name`, `order_number`, `issue_category: Literal[...]`
- `SupportTicketV3` (Cell 15): adds `urgency_score: int = Field(ge=1, le=5, ...)` and `requires_manager: bool = False`

**Which capabilities are newly introduced in `SupportTicketV3` that were NOT present in `SupportTicketV2`? Select all that apply.**

- [ ] **A.** Numerical range validation via `Field(ge=1, le=5)`
- [ ] **B.** Semantic field metadata via `Field(..., description=...)`
- [ ] **C.** An optional field with a default value (`requires_manager: bool = False`)
- [ ] **D.** Categorical restriction via `Literal`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Field(ge=1, le=5)` was introduced in `SupportTicketV3` (Cell 15).
- **Option B (Correct):** `description=...` on `Field` was introduced in `SupportTicketV3`.
- **Option C (Correct):** `requires_manager: bool = False` was introduced in `SupportTicketV3`.
- **Option D (Incorrect):** `Literal` was already introduced in `SupportTicketV2` (Cell 12).

</details>

---

### 99. Question

**In Cell 22 of `Pydantic.ipynb`, `!pip install instructor` shows installed dependencies in the Colab environment. Which packages appear directly in that output as dependencies of `instructor`? Select all that apply.**

- [ ] **A.** `openai` (`2.54.0` satisfying `<4.0.0,>=2.0.0`)
- [ ] **B.** `pydantic` (`2.13.5` satisfying `<3.0.0,>=2.8.0`) and `pydantic-core`
- [ ] **C.** `requests` and `jiter`
- [ ] **D.** `tensorflow` and `scikit-learn`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 22 output explicitly lists `openai<4.0.0,>=2.0.0 ... (2.54.0)`.
- **Option B (Correct):** Cell 22 output lists `pydantic<3.0.0,>=2.8.0 ... (2.13.5)` and `pydantic-core`.
- **Option C (Correct):** Cell 22 output lists `requests` and `jiter`.
- **Option D (Incorrect):** Deep learning / classical ML libraries (`tensorflow`, `scikit-learn`) are not dependencies of `instructor`.

</details>

---

### 100. Question

**Consider this line from `Notes.md` vs `Pydantic.ipynb`:**

```python
# Notes.md:
json_string = '{"customer_name": "R. Verma", "order_number": 55210, "issue_category": "shipping", "urgency_score": 2}'
ticket_from_json = SupportTicketV3.model_validate_json(json_string)
```

**Why would passing Python single quotes around the entire JSON keys/values like `"{'customer_name': 'R. Verma'}"` fail in `model_validate_json(...)`?**

- [ ] **A.** Because standard JSON requires double quotes (`"..."`) for keys and string values, so single-quoted Python-dict syntax causes `model_validate_json` to raise `ValidationError` (`json_invalid`)
- [ ] **B.** Because Pydantic only accepts uppercase keys in JSON
- [ ] **C.** Because `model_validate_json` does not allow spaces inside strings like `"R. Verma"`
- [ ] **D.** Because `order_number` must be quoted in JSON

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** JSON syntax strictly mandates double quotes; single quotes are valid in Python dict literals (for `model_validate`) but invalid JSON (failing `model_validate_json` with `json_invalid`).
- **Option B (Incorrect):** JSON keys are case-sensitive and lowercase keys are standard here.
- **Option C (Incorrect):** Spaces inside JSON string values are completely valid.
- **Option D (Incorrect):** Numeric fields like `55210` are unquoted JSON numbers.

</details>

---
### 101. Question

```python
class SupportTicketV3(BaseModel):
    customer_name: str
    order_number: int
    issue_category: Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]
    urgency_score: int = Field(ge=1, le=5)
    requires_manager: bool = False
```

**How many distinct `(issue_category, urgency_score, requires_manager)` combinations are valid under `SupportTicketV3`? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `40`

#### Explanations:
1. `issue_category` uses `Literal` with `4` allowed string values (`"SHIPPING"`, `"BILLING"`, `"DEFECTIVE_ITEM"`, `"OTHER"`).
2. `urgency_score` has `Field(ge=1, le=5)` with type `int`, which permits `5 - 1 + 1 = 5` inclusive integer values (`1, 2, 3, 4, 5`).
3. `requires_manager` has type `bool`, which permits `2` boolean values (`False`, `True`).
4. Multiplying the independent valid choices gives `4 × 5 × 2 = 40` valid combinations.

</details>

---

### 102. Question

```python
bad_payload = {
    "order_number": "A48910",
    "issue_category": "BILLING ",
    "urgency_score": 0,
    "requires_manager": "unsure",
}
SupportTicketV3.model_validate(bad_payload)
```

**How many total field errors does `e.error_count()` (or `len(e.errors())`) report when validating `bad_payload` against `SupportTicketV3`? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Pydantic collects every schema violation in a single pass:
1. `customer_name`: omitted required field → `missing` (1)
2. `order_number`: `"A48910"` cannot parse as `int` → `int_parsing` (2)
3. `issue_category`: `"BILLING "` has a trailing space → `literal_error` (3)
4. `urgency_score`: `0` violates `ge=1` → `greater_than_equal` (4)
5. `requires_manager`: `"unsure"` cannot coerce to `bool` → `bool_parsing` (5)
Total errors = `5`.

</details>

---

### 103. Question

**In `instructor`'s retry implementation (`stop_after_attempt(max_retries + 1)`), if you configure `max_retries=3` on `client.chat.completions.create(..., response_model=ExtractedTicket)`, what is the maximum total number of LLM API calls made for a single message if every attempt fails validation? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
1. `instructor` performs `1` initial LLM API call.
2. When validation fails, `max_retries=3` authorizes up to `3` automatic correction retries after the initial attempt.
3. Maximum total API calls = `1 + 3 = 4` before raising `InstructorRetryException`.

</details>

---

### 104. Question

**A support pipeline processes a batch of `100` customer messages using `instructor` with `max_retries=2` (up to `1 + 2 = 3` total attempts per ticket). Across the batch, `80` tickets validate on attempt 1, `12` validate on attempt 2, `5` validate on attempt 3, and `3` fail all 3 attempts (routed to manual review). How many total LLM API calls are sent across the entire batch? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `128`

#### Explanations:
Multiply each ticket group by the number of API attempts it required:
- Attempt 1 successes: `80 × 1 = 80` calls
- Attempt 2 successes: `12 × 2 = 24` calls
- Attempt 3 successes: `5 × 3 = 15` calls
- Exhausted failures (3 attempts each): `3 × 3 = 9` calls
Total LLM API calls = `80 + 24 + 15 + 9 = 128`.

</details>

---

### 105. Question

**In a batch of `250` tickets run through `extract_ticket_safely`, `205` succeed on attempt 1, `30` succeed on attempt 2, `10` succeed on attempt 3, and `5` fail all retries and return `None` for manual review. What percentage of tickets are automated extractions (i.e., do NOT require manual review)? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `98`

#### Explanations:
1. Total tickets processed = `250`.
2. Tickets routed to manual review = `5`.
3. Automatically extracted tickets = `250 - 5 = 245` (also `205 + 30 + 10 = 245`).
4. Automated extraction rate = `(245 / 250) × 100 = 98%`.

</details>

---

### 106. Question

**Suppose an initial `instructor` extraction call consumes `400` input tokens and `100` output tokens. Each validation-retry call consumes `550` input tokens (original prompt + schema + Pydantic error feedback) and `100` output tokens. For a single ticket that fails its initial attempt and succeeds on its second retry (3rd total attempt), how many total tokens are consumed? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1800`

#### Explanations:
1. Initial attempt (attempt 1): `400 + 100 = 500` tokens.
2. Retry 1 (attempt 2): `550 + 100 = 650` tokens.
3. Retry 2 (attempt 3): `550 + 100 = 650` tokens.
4. Total tokens consumed = `500 + 650 + 650 = 1800`.

</details>

---

### 107. Question

```python
t = SupportTicketV3(
    customer_name="Priya Nair",
    order_number=91022,
    issue_category="BILLING",
    urgency_score=4,
)
s = t.model_dump_json()
```

**Using Pydantic's compact `model_dump_json()` output (`{"customer_name":"Priya Nair","order_number":91022,"issue_category":"BILLING","urgency_score":4,"requires_manager":false}`), what is `len(s)` in characters? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `121`

#### Explanations:
Counting characters in `{"customer_name":"Priya Nair","order_number":91022,"issue_category":"BILLING","urgency_score":4,"requires_manager":false}`:
- Braces `{` and `}`: `2`
- Four separating commas `,`: `4`
- `"customer_name":"Priya Nair"`: `15 + 1 + 12 = 28`
- `"order_number":91022`: `14 + 1 + 5 = 20`
- `"issue_category":"BILLING"`: `16 + 1 + 9 = 26`
- `"urgency_score":4`: `15 + 1 + 1 = 17`
- `"requires_manager":false`: `18 + 1 + 5 = 24`
Total = `2 + 4 + 28 + 20 + 26 + 17 + 24 = 121` characters.

</details>

---

### 108. Question

```python
class OrderItem(BaseModel):
    sku: str
    qty: int = Field(ge=1)
    unit_price: float = Field(gt=0)

class Order(BaseModel):
    order_id: int
    customer_name: str
    items: list[OrderItem]
```

**If a validated `Order` instance contains `6` `OrderItem` objects inside `items`, how many total scalar attribute values exist across the top-level `Order` fields (`order_id`, `customer_name`) plus all attributes inside the `6` `OrderItem` objects? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `20`

#### Explanations:
1. Top-level scalar fields on `Order`: `2` (`order_id`, `customer_name`).
2. Each `OrderItem` has `3` scalar fields (`sku`, `qty`, `unit_price`).
3. Across `6` `OrderItem` objects: `6 × 3 = 18` scalar fields.
4. Total = `2 + 18 = 20` scalar field values.

</details>

---

### 109. Question

```python
class RangeCheck(BaseModel):
    val: int = Field(gt=0, lt=6)
```

**How many distinct integer values are accepted by `RangeCheck`? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
1. `gt=0` requires `val > 0`, so the smallest valid integer is `1`.
2. `lt=6` requires `val < 6`, so the largest valid integer is `5`.
3. Valid integers are `{1, 2, 3, 4, 5}`, giving `5` distinct values.

</details>

---

### 110. Question

**A batch of `1,000` tickets is extracted with `max_retries=2`. Suppose `900` tickets succeed on attempt 1 (`500` tokens each), `80` succeed on attempt 2 (`1,150` tokens total each), and `20` take 3 attempts (`1,800` tokens total each). What is the percentage increase in total tokens consumed compared to an ideal zero-retry baseline (`1,000 × 500 = 500,000` tokens)? (Enter a number rounded to 1 decimal place)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15.6`

#### Explanations:
1. Baseline (zero retries): `1,000 × 500 = 500,000` tokens.
2. Actual tokens consumed: `(900 × 500) + (80 × 1,150) + (20 × 1,800) = 450,000 + 92,000 + 36,000 = 578,000` tokens.
3. Retry token overhead: `578,000 - 500,000 = 78,000` tokens.
4. Percentage increase: `(78,000 / 500,000) × 100 = 15.6%`.

</details>

---

### 111. Question

**Compare `MovieReview` (`Pre-Read` Section B) and `SupportTicketV3` (`Pydantic.ipynb` Cell 15) when inspecting `.model_json_schema()`. Which statements are true? Select all that apply.**

- [ ] **A.** `MovieReview.model_json_schema()['required']` has length `4` because none of its 4 fields have default values
- [ ] **B.** `SupportTicketV3.model_json_schema()['required']` has length `4` even though it has `5` fields, because `requires_manager` defaults to `False`
- [ ] **C.** Both models have `'type': 'object'` at the top level of their schema dictionary
- [ ] **D.** Both models omit `description` from every property in `model_json_schema()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `MovieReview` defines `title`, `rating`, `sentiment`, and `is_recommended` with no defaults, so all 4 are required.
- **Option B (Correct):** `SupportTicketV3` has 5 properties, and `requires_manager: bool = False` is excluded from `'required'`, leaving 4 required fields.
- **Option C (Correct):** Every `BaseModel` schema has `'type': 'object'` at the root.
- **Option D (Incorrect):** `SupportTicketV3.urgency_score` includes `'description': 'Urgency from 1 (low) to 5 (critical)'` in its property schema.

</details>

---

### 112. Question

**Which combinations of `Field` bounds define an interval containing EXACTLY `4` valid integers? Select all that apply.**

- [ ] **A.** `Field(ge=1, le=4)`
- [ ] **B.** `Field(gt=0, lt=5)`
- [ ] **C.** `Field(ge=1, lt=5)`
- [ ] **D.** `Field(ge=1, le=5)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 ≤ x ≤ 4` gives `{1, 2, 3, 4}` (`4` integers).
- **Option B (Correct):** `0 < x < 5` gives `{1, 2, 3, 4}` (`4` integers).
- **Option C (Correct):** `1 ≤ x < 5` gives `{1, 2, 3, 4}` (`4` integers).
- **Option D (Incorrect):** `1 ≤ x ≤ 5` gives `{1, 2, 3, 4, 5}` (`5` integers).

</details>

---

### 113. Question

**An engineer builds a nested schema for multi-item order extraction:**

```python
class LineItem(BaseModel):
    product_name: str = Field(min_length=2, max_length=40)
    quantity: int = Field(ge=1, le=99)

class OrderExtraction(BaseModel):
    customer_name: str
    items: list[LineItem] = Field(min_length=1)
```

**Which of the following payloads will FAIL validation against `OrderExtraction`? Select all that apply.**

- [ ] **A.** `{"customer_name": "A. Sen", "items": []}`
- [ ] **B.** `{"customer_name": "A. Sen", "items": [{"product_name": "X", "quantity": 2}]}`
- [ ] **C.** `{"customer_name": "A. Sen", "items": [{"product_name": "Blender", "quantity": 100}]}`
- [ ] **D.** `{"customer_name": "A. Sen", "items": [{"product_name": "Blender", "quantity": "3"}]}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `items: []` has length `0`, violating `Field(min_length=1)` on the list.
- **Option B (Correct):** `"X"` has length `1`, violating `min_length=2` on `product_name`.
- **Option C (Correct):** `quantity=100` violates `le=99`.
- **Option D (Incorrect):** `"Blender"` has length `7` (`2 ≤ 7 ≤ 40`), and `"3"` coerces to `int(3)` (`1 ≤ 3 ≤ 99`), so this payload succeeds!

</details>

---

### 114. Question

**In `OrderExtraction` above, suppose `items` contains 2 `LineItem` objects: the first has `product_name=""` (length 0) and `quantity=0`, while the second has `product_name="Mug"` and `quantity=1`. What does `error['loc']` look like for the two errors inside `ValidationError`?**

- [ ] **A.** `('items', 0, 'product_name')` and `('items', 0, 'quantity')`
- [ ] **B.** `('product_name',)` and `('quantity',)`
- [ ] **C.** `('items', 1, 'product_name')` and `('items', 1, 'quantity')`
- [ ] **D.** `('OrderExtraction', 'items')`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For nested lists of `BaseModel` objects, Pydantic's `loc` tuple includes the parent field name (`'items'`), the 0-based list index (`0`), and the inner attribute name (`'product_name'` / `'quantity'`).
- **Option B (Incorrect):** Top-level tuples omit the nested `'items'` and index `0` path components.
- **Option C (Incorrect):** Index `1` refers to the second item (`"Mug"`, `1`), which is valid.
- **Option D (Incorrect):** The model class name is never placed inside `loc`.

</details>

---

### 115. Question

**In `BatchSummary` containing `results: list[TicketResult]`, where `TicketResult` nests `ticket: SupportTicketV3` and `attempts: int`, which statements about `BatchSummary.model_json_schema()` are accurate? Select all that apply.**

- [ ] **A.** Pydantic places nested model schemas (`TicketResult` and `SupportTicketV3`) inside a `'$defs'` dictionary and references them via `'$ref'`
- [ ] **B.** Calling `batch.model_dump()` recursively converts `results`, `TicketResult`, and `SupportTicketV3` into nested Python dicts and lists
- [ ] **C.** Calling `batch.model_dump_json()` produces a single valid JSON string representing the entire nested hierarchy
- [ ] **D.** Nested `BaseModel` fields bypass validation when passed to `model_validate_json()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Verified in Python: nested `BaseModel` classes generate a `'$defs'` section with `'SupportTicketV3'` and `'TicketResult'` referenced via `'$ref'`.
- **Option B (Correct):** `model_dump()` recursively serializes nested models and lists into plain Python dicts/lists.
- **Option C (Correct):** `model_dump_json()` serializes the entire nested structure into a single JSON string.
- **Option D (Incorrect):** `model_validate_json()` recursively validates every nested model and list element.

</details>

---

### 116. Question

**Consider a pipeline using `instructor` with `max_retries=2` across `50` messages. Suppose `1` message triggers a network timeout (not a validation error) on its first call, `40` succeed on attempt 1, `6` succeed on attempt 2, and `3` fail validation on all `3` attempts. Which statements are true? Select all that apply.**

- [ ] **A.** In `process_customer_ticket` (`video_summary.md`), the `3` validation-exhausted messages should route to the manual human review queue, while the network timeout routes to the API-error/dead-letter queue
- [ ] **B.** The `46` messages that validated (attempts 1 and 2) are saved directly to the database, yielding a `92%` automated extraction rate (`46 / 50`)
- [ ] **C.** Total validation-retry attempts across the `49` messages that didn't hit a timeout equal `40×1 + 6×2 + 3×3 = 61` API calls
- [ ] **D.** The network timeout forces the entire 50-message batch to roll back the `46` valid tickets

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `process_customer_ticket` distinguishes schema failures (manual review) from infrastructure exceptions (API error log/dead-letter queue).
- **Option B (Correct):** `40 + 6 = 46` out of `50` messages succeeded (`46 / 50 = 92%`).
- **Option C (Correct):** `40(1) + 6(2) + 3(3) = 40 + 12 + 9 = 61` calls across those 49 messages.
- **Option D (Incorrect):** Wrapping each record inside `try`/`except` isolates individual failures so valid records are preserved.

</details>

---

### 117. Question

**You have a `SupportTicketV3` schema where `order_number` is changed to `int = Field(ge=10000, le=99999)` (5-digit order IDs) and `urgency_score: int = Field(ge=1, le=5)`. Which payloads fail validation? Select all that apply.**

- [ ] **A.** `{"customer_name": "A", "order_number": "09999", "issue_category": "OTHER", "urgency_score": 3}`
- [ ] **B.** `{"customer_name": "A", "order_number": "48213", "issue_category": "SHIPPING", "urgency_score": "5"}`
- [ ] **C.** `{"customer_name": "A", "order_number": 100000, "issue_category": "BILLING", "urgency_score": 1}`
- [ ] **D.** `{"customer_name": "A", "order_number": 48213, "issue_category": "DEFECTIVE_ITEM", "urgency_score": False}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `"09999"` coerces to `9999`, which is `< 10000` and fails `ge=10000`.
- **Option B (Incorrect):** `"48213"` coerces to `48213` (`10000 ≤ 48213 ≤ 99999`) and `"5"` coerces to `5` (`1 ≤ 5 ≤ 5`), so it succeeds!
- **Option C (Correct):** `100000 > 99999`, failing `le=99999`.
- **Option D (Correct):** `False` coerces to `0`, which fails `ge=1` on `urgency_score`.

</details>

---

### 118. Question

**In `Pydantic.ipynb` Cell 0, `ask_llm` handles HTTP `429` by sleeping `2` seconds and retrying once. Suppose a script runs `10` sequential `ask_llm` calls: `7` return HTTP `200` immediately, `2` hit HTTP `429` once and then `200` on retry, and `1` hits HTTP `429` twice and returns `None`. Which statements are true? Select all that apply.**

- [ ] **A.** Total HTTP `POST` requests sent by `ask_llm` equal `7×1 + 2×2 + 1×2 = 13`
- [ ] **B.** Total `time.sleep(2)` wait time incurred is `3 × 2 = 6` seconds
- [ ] **C.** `ask_llm` returns `9` non-`None` strings and `1` `None` value
- [ ] **D.** The 3rd `429` ticket triggers a `ValidationError` inside `ask_llm`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The 7 immediate successes take 1 request each (`7`), and the 3 rate-limited calls take 2 requests each (`6`), totaling `13` HTTP requests.
- **Option B (Correct):** Each of the 3 calls entering `elif response.status_code == 429:` sleeps `2` seconds once, totaling `6` seconds.
- **Option C (Correct):** `7 + 2 = 9` succeed with content strings, and `1` fails on retry and returns `None`.
- **Option D (Incorrect):** `ask_llm` does not invoke Pydantic and returns `None` instead of raising `ValidationError`.

</details>

---

### 119. Question

**Why does `instructor`'s `Mode.TOOLS` architecture require fewer prompt tokens for formatting instructions compared to manual few-shot JSON prompting, yet potentially increase schema tokens on complex models? Select all that apply.**

- [ ] **A.** Because `instructor` automatically sends `YourModel.model_json_schema()` inside the API `tools` parameter rather than relying on hand-written formatting prose in `messages`
- [ ] **B.** Because adding `Field(description=...)` and `Literal[...]` options increases the JSON Schema size sent on every call (and on any validation retries)
- [ ] **C.** Because Pydantic's `BaseModel` sends the entire Python source file of `pydantic` to OpenRouter
- [ ] **D.** Because each retry appends the validation error context back to the model so it can self-correct

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `instructor` converts `model_json_schema()` into an API tool schema, removing hand-written JSON formatting templates.
- **Option B (Correct):** Richer schemas (`Field` descriptions, nested models, long `Literal` lists) add schema tokens to each API request.
- **Option C (Incorrect):** Only the generated JSON Schema is sent, never Pydantic's Python library source code.
- **Option D (Correct):** On failed attempts, `instructor` feeds the validation error back to the model, adding retry input tokens.

</details>

---

### 120. Question

**Examine this multi-step serialization & validation trace:**

```python
raw = '{"customer_name":"Anita Rao","order_number":"55210","issue_category":"SHIPPING","urgency_score":"2"}'
obj = SupportTicketV3.model_validate_json(raw)
d = obj.model_dump()
j = obj.model_dump_json()
```

**Which statements about `obj`, `d`, and `j` are true? Select all that apply.**

- [ ] **A.** `type(obj.order_number)` is `int` and `type(obj.urgency_score)` is `int` despite being quoted strings in `raw`
- [ ] **B.** `d` contains `5` keys because `'requires_manager': False` is included
- [ ] **C.** `len(j)` is longer than `len(raw)` because `j` adds `,"requires_manager":false` (`25` chars) while removing `4` quote characters around `"55210"` and `"2"` (`net +21` chars)
- [ ] **D.** `SupportTicketV3.model_validate(d) == obj` evaluates to `True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `model_validate_json` coerces `"55210"` → `55210` (`int`) and `"2"` → `2` (`int`).
- **Option B (Correct):** `model_dump()` outputs all `5` fields including defaulted `'requires_manager': False`.
- **Option C (Correct):** `raw` has length `103`; `j` removes `4` quotes around the two coerced integers (`-4`) and appends `,"requires_manager":false` (`+25`), giving `103 + 21 = 124` characters.
- **Option D (Correct):** Re-validating `d` produces an equal `SupportTicketV3` instance (`==` compares field values in Pydantic `BaseModel`).

</details>

---

### 121. Question

**Which differences exist between `SupportTicketV3` in `Notes.md` vs `SupportTicketV3` in `Pydantic.ipynb`? Select all that apply.**

- [ ] **A.** `Notes.md` uses lowercase `Literal["shipping", "billing", "defective item", "other"]` (with a space in `"defective item"`), whereas `Pydantic.ipynb` uses uppercase `Literal["SHIPPING", "BILLING", "DEFECTIVE_ITEM", "OTHER"]` (with an underscore)
- [ ] **B.** `video_summary.md` uses `"defective_item"` in lowercase with an underscore (`Literal["shipping", "billing", "defective_item", "other"]`)
- [ ] **C.** Both `Notes.md` and `Pydantic.ipynb` use `urgency_score: int = Field(ge=1, le=5, ...)` and `requires_manager: bool = False`
- [ ] **D.** `Pydantic.ipynb` uses `ge=0, le=10` for `urgency_score`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Comparing `Notes.md` line 159 vs `Pydantic.ipynb` Cell 15 confirms lowercase with space vs uppercase with underscore.
- **Option B (Correct):** `video_summary.md` line 137 uses `Literal["shipping", "billing", "defective_item", "other"]`.
- **Option C (Correct):** Both define `urgency_score: int = Field(ge=1, le=5, ...)` and `requires_manager: bool = False`.
- **Option D (Incorrect):** `Pydantic.ipynb` Cell 15 uses `ge=1, le=5`, not `0` to `10`.

</details>

---

### 122. Question

**In a multi-stage agent system (as highlighted in the Pre-Read Mental Map connecting Module 3 to LangChain and future agent sessions), why is Pydantic + `instructor` foundational for downstream tool-using agents? Select all that apply.**

- [ ] **A.** Subsequent agent steps and tools need reliably typed Python objects rather than raw strings that hopefully contain JSON
- [ ] **B.** Schemas act as explicit contracts between generative LLM reasoning and deterministic downstream code/databases
- [ ] **C.** `ValidationError` and `InstructorRetryException` provide structured failure signals and automatic error-feedback loops
- [ ] **D.** Pydantic eliminates the need for API keys when calling frameworks like LangChain

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The Mental Map's "Course Value" explicitly states: "Every later agent session depends on tools and steps exchanging reliably-typed data, not raw strings hopefully containing JSON."
- **Option B (Correct):** Schemas enforce clean separation of concerns between probabilistic generation and deterministic software interfaces.
- **Option C (Correct):** Structured validation traces drive both automatic retries and safe production fallbacks.
- **Option D (Incorrect):** Frameworks like LangChain still require provider/gateway API keys.

</details>

---

### 123. Question

**Suppose an e-commerce team defines `OrderReview(BaseModel)` with `rating: int = Field(ge=1, le=5)` and `tags: list[Literal["fast", "damaged", "late", "accurate"]] = Field(min_length=1, max_length=2)`. How many distinct valid `tags` lists of length 1 or 2 exist (assuming order matters and duplicates like `["fast", "fast"]` are allowed by `list[...]`)?**

- [ ] **A.** `4`
- [ ] **B.** `16`
- [ ] **C.** `20`
- [ ] **D.** `24`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4` counts only lists of length 1.
- **Option B (Incorrect):** `16` (`4 × 4`) counts only lists of length 2.
- **Option C (Correct):** There are `4` valid lists of length 1 (`min_length=1`) plus `4 × 4 = 16` valid lists of length 2 (`max_length=2`), totaling `4 + 16 = 20`.
- **Option D (Incorrect):** `24` overcounts by 4.

</details>

---

### 124. Question

**Which statements accurately synthesize `ValidationError` behavior across `Pydantic.ipynb`, `Notes.md`, and `Pre-Read.md`? Select all that apply.**

- [ ] **A.** Calling `Model.model_validate(...)` or `Model.model_validate_json(...)` directly raises `pydantic.ValidationError` on invalid input
- [ ] **B.** Calling `client.chat.completions.create(..., response_model=Model, max_retries=k)` via `instructor` automatically retries up to `k` times upon internal `ValidationError` and raises `InstructorRetryException` if all `1 + k` attempts fail
- [ ] **C.** `e.errors()` on a `ValidationError` returns a list of per-field error dictionaries containing `'loc'`, `'msg'`, and `'type'`
- [ ] **D.** `ValidationError` only catches missing fields and ignores `Field(ge=..., le=...)` violations

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Direct Pydantic validation raises `pydantic.ValidationError`.
- **Option B (Correct):** `instructor` catches internal `ValidationError`s to retry and raises `InstructorRetryException` once retries are exhausted.
- **Option C (Correct):** `e.errors()` exposes `'loc'`, `'msg'`, `'type'`, etc., for each failing field.
- **Option D (Incorrect):** `ValidationError` catches type mismatches, missing fields, `Literal` mismatches, and `Field` constraints together.

</details>

---

### 125. Question

**You are auditing a production `extract_ticket` pipeline processing `400` support messages/hour at `$0.002` per LLM API call. With `max_retries=2` (`1 + 2` max attempts), `85%` succeed on attempt 1, `10%` on attempt 2, `3%` on attempt 3, and `2%` exhaust all `3` attempts and go to manual review. What is the hourly API cost and how many messages/hour go to manual review?**

- [ ] **A.** `$0.80`/hour and `8` manual-review messages/hour
- [ ] **B.** `$0.96`/hour and `8` manual-review messages/hour
- [ ] **C.** `$0.96`/hour and `20` manual-review messages/hour
- [ ] **D.** `$1.20`/hour and `12` manual-review messages/hour

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
1. Counts out of `400` messages/hour:
   - Attempt 1 (`85%`): `340` messages × `1` call = `340` calls
   - Attempt 2 (`10%`): `40` messages × `2` calls = `80` calls
   - Attempt 3 (`3%`): `12` messages × `3` calls = `36` calls
   - Manual review failures (`2%`): `8` messages × `3` calls = `24` calls
2. Total API calls/hour = `340 + 80 + 36 + 24 = 480` calls.
3. Hourly API cost = `480 × $0.002 = $0.96`/hour, with `8` messages/hour routed to manual review.
- **Option A (Incorrect):** `$0.80` assumes `400` calls (zero retries).
- **Option B (Correct):** Matches `$0.96`/hour and `8` manual-review messages/hour.
- **Option C (Incorrect):** `2%` of `400` is `8`, not `20`.
- **Option D (Incorrect):** `1.20` assumes every message takes all 3 calls (`600` calls).

</details>

---
