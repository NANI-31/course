# Calculation & Execution Trace Test: Calling LLMs with OpenRouter (50 Questions)

### 1. Question

A multi-turn conversation with OpenRouter begins on Turn 1 with `messages = [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}]`. Before each subsequent turn (`2, 3, ..., 6`), the client appends `1` `assistant` message and `1` `user` message.

What is `len(messages)` sent in the HTTP POST payload on Turn 6?

- [ ] **A.** `6`
- [ ] **B.** `10`
- [ ] **C.** `12`
- [ ] **D.** `14`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `6` counts turns rather than message dictionaries; each turn adds `2` messages.
- **Option B (Incorrect):** `10` is the length on Turn 5 (`2 × 5`).
- **Option C (Correct):** On Turn `k`, `len(messages) = 2k` (`1` system + `k` user + `k - 1` assistant = `2k`). At `k = 6`, `len(messages) = 2 × 6 = 12`.
- **Option D (Incorrect):** `14` is the length on Turn 7.

</details>

---

### 2. Question

Using the same stateless multi-turn pattern (`1` `system` + `1` `user` on Turn 1, then `+1 assistant` and `+1 user` before each new turn), a user completes a `4`-turn conversation (`Turn 1` through `Turn 4`).

How many total message dictionaries are transmitted across all 4 HTTP POST requests combined (`∑ 2k` for `k = 1..4`)?

- [ ] **A.** `8`
- [ ] **B.** `16`
- [ ] **C.** `20`
- [ ] **D.** `24`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `8` is the message count sent on Turn 4 alone.
- **Option B (Incorrect):** `16` equals `4 × 4`, forgetting that Turn 1 sends `2`, Turn 2 sends `4`, Turn 3 sends `6`, and Turn 4 sends `8`.
- **Option C (Correct):** `2 + 4 + 6 + 8 = 20` message dictionaries transmitted across the 4 calls.
- **Option D (Incorrect):** `24` overcounts by `4`.

</details>

---

### 3. Question

In `OpenRouter_LLM_Call.ipynb`, Cell 4 returns `"prompt_tokens": 14, "completion_tokens": 7` and Cell 16 returns `"prompt_tokens": 13, "completion_tokens": 15`.

What is the exact difference (`Cell 16 total_tokens - Cell 4 total_tokens`) between the two responses?

- [ ] **A.** `5`
- [ ] **B.** `7`
- [ ] **C.** `8`
- [ ] **D.** `21`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `5` does not match `28 - 21`.
- **Option B (Correct):** Cell 4 `total_tokens = 14 + 7 = 21`; Cell 16 `total_tokens = 13 + 15 = 28`. Difference = `28 - 21 = 7`.
- **Option C (Incorrect):** `8` is the difference in `completion_tokens` alone (`15 - 7 = 8`), ignoring that `prompt_tokens` dropped by `1`.
- **Option D (Incorrect):** `21` is Cell 4's `total_tokens`.

</details>

---

### 4. Question

Cell 11 of `OpenRouter_LLM_Call.ipynb` reported `"cost": 6.15e-06` USD for a single `"openai/gpt-4o-mini"` call (`"Name one moon of Jupiter."`).

If an automated job repeats an identical-sized call `5,000` times, what is the total cost in USD?

- [ ] **A.** `USD 0.003075`
- [ ] **B.** `USD 0.03075`
- [ ] **C.** `USD 0.3075`
- [ ] **D.** `USD 3.075`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Off by a factor of `10` (`500` calls, not `5,000`).
- **Option B (Correct):** `5,000 × 6.15e-06 = 5,000 × 0.00000615 = USD 0.03075`.
- **Option C (Incorrect):** Off by a factor of `10` (`50,000` calls).
- **Option D (Incorrect):** Off by a factor of `100` (`500,000` calls).

</details>

---

### 5. Question

In Cell 4 of `OpenRouter_LLM_Call.ipynb`, `usage` records:
- `prompt_tokens = 14`, `upstream_inference_prompt_cost = 2.1e-06`
- `completion_tokens = 7`, `upstream_inference_completions_cost = 4.2e-06`

Which per-million token prices (USD per 1M tokens) match these observed OpenRouter costs? (Select every correct statement)

- [ ] **A.** Input price is `USD 0.15` per 1M `prompt_tokens`.
- [ ] **B.** Output price is `USD 0.60` per 1M `completion_tokens`.
- [ ] **C.** Input price is `USD 1.50` per 1M `prompt_tokens`.
- [ ] **D.** Output price is `USD 0.30` per 1M `completion_tokens`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `(2.1e-06 / 14) × 1,000,000 = 1.5e-07 × 10⁶ = USD 0.15` per 1M input tokens.
- **Option B (Correct):** `(4.2e-06 / 7) × 1,000,000 = 6.0e-07 × 10⁶ = USD 0.60` per 1M output tokens.
- **Option C (Incorrect):** `10×` too high.
- **Option D (Incorrect):** Half of the actual output price (`0.60`).

</details>

---

### 6. Question

In Pre-Read 1's `call_openrouter`, the exponential backoff delay on a `429` response is `wait_time = 2 ** attempt` for `attempt = 0, 1, 2, ...`.

What is `wait_time` in seconds when `attempt == 4` (the 5th failed attempt)?

- [ ] **A.** `8` seconds
- [ ] **B.** `10` seconds
- [ ] **C.** `16` seconds
- [ ] **D.** `32` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `8` is `2 ** 3` (`attempt == 3`).
- **Option B (Incorrect):** `10` is linear `2 * 5`, not `2 ** 4`.
- **Option C (Correct):** `2 ** 4 = 16` seconds.
- **Option D (Incorrect):** `32` is `2 ** 5`.

</details>

---

### 7. Question

`video_summary.md` describes exponential backoff waiting `2^attempt` seconds (`2s, 4s, 8s`) across `3` failed attempts (`attempt = 1, 2, 3`) before a 4th attempt is tried.

What is the total cumulative backoff sleep time across those `3` retries?

- [ ] **A.** `7` seconds
- [ ] **B.** `12` seconds
- [ ] **C.** `14` seconds
- [ ] **D.** `16` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `7` is `1 + 2 + 4` (starting at `attempt = 0`).
- **Option B (Incorrect):** `12` is `2 + 4 + 6` (linear `2 * attempt`).
- **Option C (Correct):** `2¹ + 2² + 2³ = 2 + 4 + 8 = 14` seconds.
- **Option D (Incorrect):** `16` is `2⁴` alone.

</details>

---

### 8. Question

In the Notes' `call_with_retry(payload, max_retries=4)`, the loop uses `for attempt in range(1, max_retries + 1):` and `wait_seconds = 2 * attempt`.

If all `4` attempts receive HTTP `429`, what is the total sleep duration across the entire call?

- [ ] **A.** `12` seconds
- [ ] **B.** `15` seconds
- [ ] **C.** `20` seconds
- [ ] **D.** `30` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `12` covers only attempts `1, 2, 3` (`2 + 4 + 6`).
- **Option B (Incorrect):** `15` is `1 + 2 + 4 + 8` (`2 ** attempt`).
- **Option C (Correct):** For `attempt = 1, 2, 3, 4`, `2 * attempt` yields `2 + 4 + 6 + 8 = 20` seconds.
- **Option D (Incorrect):** `30` is `2 + 4 + 8 + 16`.

</details>

---

### 9. Question

In Pre-Read 2 Section E, `call_with_retry(user_message, max_retries=4)` uses `for attempt in range(max_retries + 1):`.

If every HTTP call returns `429` with `Retry-After: 2`, how many total `requests.post(...)` calls are executed before returning `"Gave up after max retries"`?

- [ ] **A.** `3`
- [ ] **B.** `4`
- [ ] **C.** `5`
- [ ] **D.** `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `3` undercounts `range(5)`.
- **Option B (Incorrect):** `4` corresponds to `range(max_retries)`, not `range(max_retries + 1)`.
- **Option C (Correct):** `range(4 + 1)` iterates over `0, 1, 2, 3, 4` -> `5` total `requests.post` calls (`1` initial + `4` retries).
- **Option D (Incorrect):** `6` would require `max_retries=5`.

</details>

---

### 10. Question

OpenRouter's free models (`:free`) allow a maximum of `20` requests per minute. A batch script must process `45` prompts, sending up to `20` requests at the start of each 1-minute window (`t = 0s`, `t = 60s`, `t = 120s`).

How many requests are sent in the final (3rd) window? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
1. Window 1 (`t = 0s`) sends `20` requests (`25` remaining).
2. Window 2 (`t = 60s`) sends `20` requests (`5` remaining).
3. Window 3 (`t = 120s`) sends the remaining `45 - 40 = 5` requests.

</details>

---

### 11. Question

An API key on OpenRouter is configured with a spending cap of `USD 5.00`. Each request sent by a script costs `USD 0.00025`.

How many complete requests can be billed to this key before the `USD 5.00` limit is reached?

- [ ] **A.** `2,000`
- [ ] **B.** `12,500`
- [ ] **C.** `20,000`
- [ ] **D.** `200,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `2,000 × 0.00025 = USD 0.50`.
- **Option B (Incorrect):** `12,500 × 0.00025 = USD 3.125`.
- **Option C (Correct):** `5.00 / 0.00025 = 500,000 / 25 = 20,000` requests.
- **Option D (Incorrect):** `200,000 × 0.00025 = USD 50.00`.

</details>

---

### 12. Question

Look at `ask_llm` in Cell 17 of `OpenRouter_LLM_Call.ipynb`:

```python
messages = []
if system_message:
    messages.append({"role": "system", "content": system_message})
messages.append({"role": "user", "content": user_message})
```

What is `len(messages)` for Call 1 (`ask_llm("What is 12 * 8?")`) versus Call 2 (`ask_llm("Translate...", system_message="You are a translation assistant...")`)?

- [ ] **A.** Call 1 has `len(messages) = 1`; Call 2 has `len(messages) = 2`.
- [ ] **B.** Call 1 has `len(messages) = 2`; Call 2 has `len(messages) = 3`.
- [ ] **C.** Both calls have `len(messages) = 2` because `None` is appended as a `system` message.
- [ ] **D.** Call 1 has `len(messages) = 0`; Call 2 has `len(messages) = 1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Call 1, `system_message=None` skips the `if system_message:` block, leaving `1` `user` dict. In Call 2, `system_message` is truthy, appending `system` then `user` (`2` dicts).
- **Option B (Incorrect):** Neither call appends an `assistant` dict.
- **Option C (Incorrect):** `if None:` is `False`, so `None` is not appended.
- **Option D (Incorrect):** `user_message` is always appended.

</details>

---

### 13. Question

A prompt requires `38` output tokens for a complete natural answer (`"finish_reason": "stop"`). You run it twice: once with `"max_tokens": 15` (Run A) and once with `"max_tokens": 50` (Run B).

Which statements describe `completion_tokens` and `finish_reason` across Run A and Run B? (Select every correct statement)

- [ ] **A.** Run A stops at `15` `completion_tokens` with `"finish_reason": "length"`.
- [ ] **B.** Run B produces `38` `completion_tokens` with `"finish_reason": "stop"`.
- [ ] **C.** Run B produces `50` `completion_tokens` padded with spaces and `"finish_reason": "length"`.
- [ ] **D.** Run A shrinks its full explanation so all `38` tokens fit inside `15` tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Reaching the `max_tokens=15` ceiling cuts generation at `15` tokens and sets `finish_reason` to `"length"`.
- **Option B (Correct):** Because `38 < 50`, Run B finishes naturally at `38` tokens with `"finish_reason": "stop"`.
- **Option C (Incorrect):** Models do not pad up to `max_tokens`; they stop at the end-of-sequence token.
- **Option D (Incorrect):** The Notes explicitly state the model does not shrink its answer to fit `max_tokens`.

</details>

---

### 14. Question

Adapting the arithmetic verification from Cells 23–26 of `OpenRouter_LLM_Call.ipynb`, suppose a store starts with `160` apples, sells `25%` in the morning, and then sells `35` more in the afternoon.

How many apples remain at the end of the day?

- [ ] **A.** `85`
- [ ] **B.** `90`
- [ ] **C.** `100`
- [ ] **D.** `125`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Morning sales = `160 × 0.25 = 40`. Remaining = `160 - 40 - 35 = 85`.
- **Option B (Incorrect):** `90` would leave `5` too many.
- **Option C (Incorrect):** `100` ignores `15` sold apples.
- **Option D (Incorrect):** `125` only subtracts `35` (`160 - 35`), forgetting the morning `25%`.

</details>

---

### 15. Question

Adapting the Chain-of-Thought distance problem from Cell 27 of `OpenRouter_LLM_Call.ipynb`, a train travels `70 km` in the first hour and then increases its speed by `30 km/h` for the next `3` hours.

What is the total distance traveled in kilometers?

- [ ] **A.** `160` km
- [ ] **B.** `300` km
- [ ] **C.** `370` km
- [ ] **D.** `400` km

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `160` is `70 + 30 × 3`, forgetting that the new speed is `70 + 30 = 100 km/h`, not `30 km/h`.
- **Option B (Incorrect):** `300` is the distance for the last `3` hours only (`100 × 3`), omitting the first hour's `70 km`.
- **Option C (Correct):** First hour = `70 km`. Speed for next `3` hours = `70 + 30 = 100 km/h`, covering `100 × 3 = 300 km`. Total = `70 + 300 = 370 km`.
- **Option D (Incorrect):** `400` overcounts by `30 km`.

</details>

---

### 16. Question

At `"openai/gpt-4o-mini"` rates (`USD 0.15` per 1M input tokens, `USD 0.60` per 1M output tokens), a pipeline consumes `100,000` input tokens and `50,000` output tokens in a single day.

What is the total daily cost in USD?

- [ ] **A.** `USD 0.015`
- [ ] **B.** `USD 0.030`
- [ ] **C.** `USD 0.045`
- [ ] **D.** `USD 0.450`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `USD 0.015` is the input cost alone.
- **Option B (Incorrect):** `USD 0.030` is the output cost alone.
- **Option C (Correct):** Input = `(100,000 / 1,000,000) × 0.15 = 0.015`. Output = `(50,000 / 1,000,000) × 0.60 = 0.030`. Total = `0.015 + 0.030 = USD 0.045`.
- **Option D (Incorrect):** Off by a factor of `10`.

</details>

---

### 17. Question

Suppose `OPENROUTER_API_KEY = "sk-or-v1-abcdef1234567890"`. Compare Notebook Cell 0 (`print("Key loaded:", OPENROUTER_API_KEY[:8] + "...")`) against Pre-Read 1 (`print(api_key[:12] + "...")`).

What are the exact string lengths of the masked key expressions `OPENROUTER_API_KEY[:8] + "..."` and `api_key[:12] + "..."`?

- [ ] **A.** `8` and `12` characters
- [ ] **B.** `11` and `15` characters
- [ ] **C.** `10` and `14` characters
- [ ] **D.** `24` and `24` characters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Forgets the `3` dots in `"..."`.
- **Option B (Correct):** `"sk-or-v1"` (`8`) + `"..."` (`3`) = `11` chars; `"sk-or-v1-abc"` (`12`) + `"..."` (`3`) = `15` chars.
- **Option C (Incorrect):** `len("...")` is `3`, not `2`.
- **Option D (Incorrect):** Slicing restricts the prefix before appending `"..."`.

</details>

---

### 18. Question

A user conducts a `6`-turn conversation (`Turn 1` through `Turn 6`) with an OpenRouter model, starting with `1` `system` + `1` `user` on Turn 1 and appending `1` `assistant` + `1` `user` before each subsequent turn.

How many total message dictionaries are transmitted across all 6 API calls combined (`∑ 2k` for `k = 1..6`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `42`

#### Explanations:
1. On Turn `k`, `2k` messages are sent (`k=1→2`, `k=2→4`, `k=3→6`, `k=4→8`, `k=5→10`, `k=6→12`).
2. Summing: `2 + 4 + 6 + 8 + 10 + 12 = 6 × 7 = 42` message dictionaries.

</details>

---

### 19. Question

In Pre-Read 2's `call_with_retry`, an API call hits HTTP `429` twice in a row, each time with header `Retry-After: 4.5`, before succeeding with `200` on the 3rd attempt.

How many total seconds does `time.sleep(...)` pause across this call?

- [ ] **A.** `4.5` seconds
- [ ] **B.** `9.0` seconds
- [ ] **C.** `13.5` seconds
- [ ] **D.** `2.0` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Only counts 1 of the 2 `429` responses.
- **Option B (Correct):** `float("4.5") = 4.5s` on Attempt 1 + `4.5s` on Attempt 2 = `9.0` seconds; Attempt 3 returns `200` without sleeping.
- **Option C (Incorrect):** Attempt 3 succeeds, so no 3rd sleep occurs.
- **Option D (Incorrect):** `Retry-After` overrides default fallback `1` or `2`.

</details>

---

### 20. Question

In Cell 4, Cell 11, and Cell 16 of `OpenRouter_LLM_Call.ipynb`, `"openai/gpt-4o-mini"` charges `1.5e-07` USD per prompt token and `6.0e-07` USD per completion token.

Generating `1` output token costs how many times as much as sending `1` input token?

- [ ] **A.** `2`×
- [ ] **B.** `3`×
- [ ] **C.** `4`×
- [ ] **D.** `6`×

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `6.0e-07 / 1.5e-07` is not `2`.
- **Option B (Incorrect):** `3 × 1.5e-07 = 4.5e-07`.
- **Option C (Correct):** `6.0e-07 / 1.5e-07 = 6.0 / 1.5 = 4`×.
- **Option D (Incorrect):** `6 × 1.5e-07 = 9.0e-07`.

</details>

---

### 21. Question

A multi-turn assistant keeps a `system` message (`25` tokens). On every turn `1..5`, the `user` prompt is `15` tokens and the `assistant` reply is `30` tokens (and each new turn resends the entire conversation history).

Which statements about `prompt_tokens` across this 5-turn session are correct? (Select every correct statement)

- [ ] **A.** Turn 1 sends `40` `prompt_tokens`; Turn 2 sends `85` `prompt_tokens`.
- [ ] **B.** Each subsequent turn adds `45` `prompt_tokens` (`30` assistant + `15` user).
- [ ] **C.** Turn 5 sends `220` `prompt_tokens`.
- [ ] **D.** Cumulative `prompt_tokens` billed across all 5 turns equals `650`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Turn 1 = `25 + 15 = 40`. Turn 2 = `40 + 30 + 15 = 85`.
- **Option B (Correct):** Each turn appends `30` assistant + `15` user = `+45` tokens.
- **Option C (Correct):** Turn 3 = `130`, Turn 4 = `175`, Turn 5 = `220`.
- **Option D (Correct):** `40 + 85 + 130 + 175 + 220 = 650` cumulative `prompt_tokens`.

</details>

---

### 22. Question

Using the 5-turn conversation from Question 21 (`system = 25`, `user = 15`, `assistant = 30`), compare:
- **Stateless broken client** (forgets history, sending only `system + latest user` = `40` input tokens each turn for 5 turns)
- **Full-history client** (`40 + 85 + 130 + 175 + 220 = 650` input tokens across 5 turns)

How many times more cumulative `prompt_tokens` does the full-history client send compared to the broken stateless client?

- [ ] **A.** `2.50`×
- [ ] **B.** `3.25`×
- [ ] **C.** `4.00`×
- [ ] **D.** `5.50`×

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2.50 × 200 = 500 ≠ 650`.
- **Option B (Correct):** Broken client total = `5 × 40 = 200` input tokens. Ratio = `650 / 200 = 3.25`×.
- **Option C (Incorrect):** `4.00 × 200 = 800 ≠ 650`.
- **Option D (Incorrect):** `5.50` compares Turn 5 alone (`220`) to Turn 1 (`40`).

</details>

---

### 23. Question

A batch of `20` requests runs through Pre-Read 1's `call_openrouter(payload, api_key, max_retries=3)` (`timeout=10`, `wait_time = 2 ** attempt` for `429` only):
- `14` requests return `200` immediately.
- `2` requests return `400` immediately.
- `1` request returns `401` immediately.
- `1` request triggers `requests.exceptions.Timeout` (after `10s`).
- `1` request returns `429`, then `200`.
- `1` request returns `429`, `429`, then `200`.

Which counts accurately summarize this batch? (Select every correct statement)

- [ ] **A.** Total `requests.post` HTTP calls = `23` (`14 + 2 + 1 + 1 + 2 + 3`).
- [ ] **B.** Total backoff `time.sleep` seconds = `4` (`1s + 1s + 2s`).
- [ ] **C.** Total combined backoff sleep + timeout wait = `14` seconds (`4s + 10s`).
- [ ] **D.** `16` requests returned `200` eventually, while `4` failed (`2` `400`, `1` `401`, `1` `Timeout`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `14×1 + 2×1 + 1×1 + 1×1 + 1×2 + 1×3 = 23` POST calls.
- **Option B (Correct):** First `429` sleeps `2⁰ = 1s`; second `429` sleeps `2⁰ + 2¹ = 1 + 2 = 3s`; total sleep = `4s`.
- **Option C (Correct):** `Timeout` takes `10s` and aborts immediately without sleeping -> `4 + 10 = 14s`.
- **Option D (Correct):** `14 + 2 = 16` succeeded (`200`); `2 + 1 + 1 = 4` failed without retry.

</details>

---

### 24. Question

Compare Pre-Read 1's `call_openrouter` (`2 ** attempt` for `attempt in range(4)`) against the Notes' `call_with_retry` (`2 * attempt` for `attempt in range(1, 5)`). Suppose on a given request, the first `3` attempts return `429` and the `4th` attempt returns `200`.

How many fewer seconds does Pre-Read 1 sleep than the Notes implementation?

- [ ] **A.** `3` seconds
- [ ] **B.** `5` seconds
- [ ] **C.** `7` seconds
- [ ] **D.** `12` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3` does not equal `12 - 7`.
- **Option B (Correct):** Pre-Read 1 sleeps at `attempt = 0, 1, 2`: `1 + 2 + 4 = 7s`. Notes sleeps at `attempt = 1, 2, 3`: `2 + 4 + 6 = 12s`. Difference = `12 - 7 = 5` seconds.
- **Option C (Incorrect):** `7` is Pre-Read 1's sleep total, not the difference.
- **Option D (Incorrect):** `12` is the Notes' sleep total, not the difference.

</details>

---

### 25. Question

Suppose a support chatbot conducts `20,000` independent `3`-turn sessions using `"openai/gpt-4o-mini"` (`USD 0.15` per 1M input tokens, `USD 0.60` per 1M output tokens). In every `3`-turn session:
- `system` message = `20` tokens
- Every `user` message = `10` tokens
- Every `assistant` reply = `30` tokens
- Full history is resent on Turns 1, 2, and 3.

What is the total USD cost across all `20,000` sessions combined? (Enter a decimal number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.71`

#### Explanations:
1. Per-session input tokens across 3 turns:
   - Turn 1: `20 + 10 = 30`
   - Turn 2: `30 + 30 + 10 = 70`
   - Turn 3: `70 + 30 + 10 = 110`
   - Total input per session = `30 + 70 + 110 = 210` tokens.
2. Per-session output tokens = `3 × 30 = 90` tokens.
3. Across `20,000` sessions:
   - Total input tokens = `20,000 × 210 = 4,200,000` (`4.2M`) -> `4.2 × 0.15 = USD 0.63`.
   - Total output tokens = `20,000 × 90 = 1,800,000` (`1.8M`) -> `1.8 × 0.60 = USD 1.08`.
4. Total cost = `0.63 + 1.08 = USD 1.71`.

</details>

---
### 26. Question

An LLM has a finite context window limit of `1,000` tokens (input + output combined on a single request). A multi-turn chatbot sends a `system` message (`100` tokens), and each turn consists of a `40`-token `user` prompt and an `80`-token `assistant` reply (with all prior turns resent).

What is the maximum number of complete turns (`k`) that fit within the `1,000`-token window without truncation or summarization?

- [ ] **A.** `6` turns
- [ ] **B.** `7` turns
- [ ] **C.** `8` turns
- [ ] **D.** `9` turns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Turn `6` uses `100 + 6 × 120 = 820` tokens, leaving room for Turn `7`.
- **Option B (Correct):** On Turn `k`, input = `100 + 40 + (k - 1) × 120`, and adding Turn `k`'s `80`-token reply gives `100 + 120k ≤ 1,000` -> `120k ≤ 900` -> `k ≤ 7.5`. So `k = 7` turns fits (`940 ≤ 1,000`), while Turn `8` requires `1,060 > 1,000`.
- **Option C (Incorrect):** Turn `8` requires `100 + 8 × 120 = 1,060` tokens, exceeding `1,000`.
- **Option D (Incorrect):** Turn `9` requires `1,180` tokens.

</details>

---

### 27. Question

A support team scales the ticket urgency classifier from Cells 29–30 of `OpenRouter_LLM_Call.ipynb` to `100,000` tickets using `"openai/gpt-4o-mini"` (`USD 0.15` per 1M input tokens, `USD 0.60` per 1M output tokens):
- **Zero-shot template:** `45` `prompt_tokens` and `2` `completion_tokens` per ticket.
- **Few-shot template:** `145` `prompt_tokens` and `2` `completion_tokens` per ticket.

Which statements accurately quantify the costs across `100,000` tickets? (Select every correct statement)

- [ ] **A.** Zero-shot costs `USD 0.795` total (`USD 0.675` input + `USD 0.120` output).
- [ ] **B.** Few-shot costs `USD 2.295` total (`USD 2.175` input + `USD 0.120` output).
- [ ] **C.** Switching from zero-shot to few-shot adds `USD 1.50` across all `100,000` tickets.
- [ ] **D.** Few-shot increases output token cost by `USD 1.50`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `4.5M × 0.15 + 0.2M × 0.60 = 0.675 + 0.120 = USD 0.795`.
- **Option B (Correct):** `14.5M × 0.15 + 0.2M × 0.60 = 2.175 + 0.120 = USD 2.295`.
- **Option C (Correct):** `2.295 - 0.795 = USD 1.50` (`10M` extra input tokens × `0.15`/1M).
- **Option D (Incorrect):** Both templates produce `2` output tokens per ticket (`USD 0.120`), so output cost is unchanged.

</details>

---

### 28. Question

A script sends `25` sequential requests to a rate-limited endpoint using Pre-Read 2's `call_with_retry`:
- Requests `1` through `20` each take `0.2s` of network time and return `200` on their first try.
- Request `21` takes `0.2s` and returns `429` (`Retry-After: 5.0`), sleeps `5.0s`, takes `0.2s` and returns `429` (`Retry-After: 5.0`), sleeps `5.0s`, then takes `0.2s` and returns `200`.
- Requests `22` through `25` each take `0.2s` and return `200` on their first try.

What is the total elapsed wall-clock time in seconds for all `25` requests?

- [ ] **A.** `10.0` seconds
- [ ] **B.** `14.8` seconds
- [ ] **C.** `15.4` seconds
- [ ] **D.** `20.0` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `10.0` counts only the two `5.0s` sleeps, ignoring all HTTP round-trips.
- **Option B (Incorrect):** `14.8` misses the `3 × 0.2 = 0.6s` HTTP time for Request 21's attempts.
- **Option C (Correct):** Requests `1..20` = `20 × 0.2 = 4.0s`. Request `21` = `3 × 0.2 + 2 × 5.0 = 10.6s`. Requests `22..25` = `4 × 0.2 = 0.8s`. Total = `4.0 + 10.6 + 0.8 = 15.4` seconds.
- **Option D (Incorrect):** `20.0` overcounts sleeps.

</details>

---

### 29. Question

A user prompt (`30` tokens) requires a `90`-token explanation to finish naturally (`"finish_reason": "stop"`). Compare two approaches:
- **Run A (truncated + continued):** First call uses `max_tokens=45`, getting `45` output tokens (`"finish_reason": "length"`). Second call sends `[user(30), assistant(45), user("Continue")(5)]` (`80` input tokens) and gets the remaining `45` output tokens (`"stop"`).
- **Run B (untruncated):** Single call with `max_tokens=150`, receiving `90` output tokens (`"stop"`).

How many extra total `prompt_tokens` and `completion_tokens` does Run A consume compared to Run B?

- [ ] **A.** `80` extra `prompt_tokens` and `0` extra `completion_tokens`
- [ ] **B.** `30` extra `prompt_tokens` and `45` extra `completion_tokens`
- [ ] **C.** `80` extra `prompt_tokens` and `45` extra `completion_tokens`
- [ ] **D.** `0` extra tokens overall

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Run A `prompt_tokens = 30 + 80 = 110` (vs `30` in Run B -> `+80` extra input tokens). Run A `completion_tokens = 45 + 45 = 90` (vs `90` in Run B -> `0` extra output tokens).
- **Option B (Incorrect):** Output tokens sum to `90` in both runs.
- **Option C (Incorrect):** Output tokens are not `135`.
- **Option D (Incorrect):** Resending the prompt + partial reply + `"Continue"` adds `80` input tokens.

</details>

---

### 30. Question

An engineer runs a temperature sweep across `50` prompts at `3` temperatures (`0.0`, `0.7`, `1.8`) on `"openai/gpt-4o-mini"` (`USD 0.15`/1M input, `USD 0.60`/1M output), using a key with a `USD 5.00` spending limit. Every call uses `500` input tokens and `200` output tokens.

What is the total cost of the sweep, and how much credit remains under the `USD 5.00` key limit?

- [ ] **A.** Cost = `USD 0.02925`; remaining = `USD 4.97075`.
- [ ] **B.** Cost = `USD 0.00975`; remaining = `USD 4.99025`.
- [ ] **C.** Cost = `USD 0.29250`; remaining = `USD 4.70750`.
- [ ] **D.** Cost = `USD 0.01950`; remaining = `USD 4.98050`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total calls = `50 × 3 = 150`. Cost per call = `500 × 1.5e-07 + 200 × 6.0e-07 = 7.5e-05 + 1.2e-04 = USD 0.000195`. Total cost = `150 × 0.000195 = USD 0.02925`. Remaining = `5.00 - 0.02925 = USD 4.97075`.
- **Option B (Incorrect):** `0.00975` is only `50` calls (`1` temperature), forgetting `× 3`.
- **Option C (Incorrect):** Off by a factor of `10`.
- **Option D (Incorrect):** `0.01950` corresponds to `100` calls, not `150`.

</details>

---

### 31. Question

Using Pre-Read 1's `call_openrouter(payload, api_key, max_retries=3)` (`wait_time = 2 ** attempt`, `timeout=10`), suppose every `429` HTTP response returns after `1.5s` of round-trip latency.

What is the total elapsed time from start to return when all `3` attempts (`attempt = 0, 1, 2`) return `429` and the function exits with `Max retries (3) exceeded`?

- [ ] **A.** `7.0` seconds
- [ ] **B.** `10.5` seconds
- [ ] **C.** `11.5` seconds
- [ ] **D.** `14.5` seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `7.0` is only the sleep time (`1 + 2 + 4`), omitting the `3` HTTP round-trips.
- **Option B (Incorrect):** `10.5` misses `1.0s`.
- **Option C (Correct):** HTTP round-trip time = `3 × 1.5 = 4.5s`. Sleep time across `attempt = 0, 1, 2` = `1 + 2 + 4 = 7.0s`. Total = `4.5 + 7.0 = 11.5` seconds.
- **Option D (Incorrect):** `14.5` adds an extra `3.0s`.

</details>

---

### 32. Question

A batch of `100` requests runs through Pre-Read 1's `call_openrouter(payload, api_key, max_retries=3)` (`wait_time = 2 ** attempt`):
- `82` requests return `200` on attempt 1.
- `6` requests return `429` once, then `200` on attempt 2.
- `4` requests return `429` on all `3` attempts and fail.
- `3` requests return `401` immediately.
- `2` requests return `404` immediately.
- `2` requests return `400` immediately.
- `1` request raises `ConnectionError` immediately.

Which summary metrics are exact? (Select every correct statement)

- [ ] **A.** Total `requests.post` HTTP calls = `114`.
- [ ] **B.** Total `200` successes = `88`.
- [ ] **C.** Total sleep time across all retries = `34` seconds.
- [ ] **D.** Total `requests` failing without any retry = `8` (`3` `401` + `2` `404` + `2` `400` + `1` `ConnectionError`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `82×1 + 6×2 + 4×3 + 3×1 + 2×1 + 2×1 + 1×1 = 82 + 12 + 12 + 3 + 2 + 2 + 1 = 114` POST calls.
- **Option B (Correct):** `82 + 6 = 88` requests succeeded with `200`.
- **Option C (Correct):** `6` single-retry requests × `1s` (`2⁰`) = `6s`; `4` triple-429 requests × `(1 + 2 + 4 = 7s)` = `28s`; total sleep = `6 + 28 = 34` seconds.
- **Option D (Correct):** `3 + 2 + 2 + 1 = 8` requests aborted immediately with `0` retries.

</details>

---

### 33. Question

A 4-turn conversation starts with a `40`-token `system` message. On each of the `4` turns, the `user` sends `20` tokens and the `assistant` generates `50` tokens (resending full conversation history on every turn).

What is the cumulative `total_tokens` (`prompt_tokens + completion_tokens` summed across all 4 API calls)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `860`

#### Explanations:
1. `prompt_tokens` per turn (`+70` per turn from `50` assistant + `20` user):
   - Turn 1: `40 + 20 = 60`
   - Turn 2: `60 + 70 = 130`
   - Turn 3: `130 + 70 = 200`
   - Turn 4: `200 + 70 = 270`
   - Cumulative `prompt_tokens` = `60 + 130 + 200 + 270 = 660`.
2. Cumulative `completion_tokens` = `4 × 50 = 200`.
3. Cumulative `total_tokens` = `660 + 200 = 860`.

</details>

---

### 34. Question

Suppose an endpoint returns `429` (`Retry-After: 2.0`) on Attempts 1, 2, and 3, and returns `200` on Attempt 4. Compare calling it with `max_retries=3` using:
- **Function P1 (Pre-Read 1):** `for attempt in range(max_retries):` with `wait_time = 2 ** attempt`
- **Function P2 (Pre-Read 2):** `for attempt in range(max_retries + 1):` with `Retry-After: 2.0`

Which outcomes occur for P1 and P2?

- [ ] **A.** P1 executes `3` attempts, sleeps `7` seconds (`1+2+4`), and fails with `"Max retries (3) exceeded"`; P2 executes `4` attempts, sleeps `6.0` seconds (`2.0×3`), and returns `(content, 3)`.
- [ ] **B.** Both P1 and P2 reach Attempt 4 and succeed.
- [ ] **C.** P1 succeeds on Attempt 3, while P2 fails on Attempt 3.
- [ ] **D.** P2 sleeps `8.0` seconds before returning `(content, 4)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** P1 uses `range(3)` (`0, 1, 2`), so it stops after 3 `429`s having slept `1 + 2 + 4 = 7s`. P2 uses `range(4)` (`0, 1, 2, 3`), sleeping `2.0s` three times (`6.0s`) and succeeding at `attempt = 3` (Attempt 4).
- **Option B (Incorrect):** P1 only runs `3` attempts.
- **Option C (Incorrect):** Attempt 3 returned `429`, not `200`.
- **Option D (Incorrect):** Attempt 4 (`attempt = 3`) returns `200` immediately without a 4th sleep.

</details>

---

### 35. Question

An evaluation dataset has `60` support tickets (scaled `12×` from Cell 28's `5` tickets). Each ticket is evaluated once with `zero_shot_template` and once with `few_shot_template` using `"meta-llama/llama-3.1-8b-instruct:free"` (capped at `20` requests/minute). Zero-shot gets `48/60` right; few-shot gets `60/60` right.

Which quantitative statements about this `120`-request evaluation are true? (Select every correct statement)

- [ ] **A.** Accuracy improves from `80%` to `100%` (`+12` newly solved tickets).
- [ ] **B.** Total API calls across both templates = `120` requests (assuming no `429` retries).
- [ ] **C.** Respecting the `20` req/min free-tier cap requires `6` one-minute windows (`120 / 20 = 6`).
- [ ] **D.** All `120` requests can run in `1` minute without triggering HTTP `429`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `48/60 = 80%`, `60/60 = 100%`, `60 - 48 = 12`.
- **Option B (Correct):** `60` zero-shot + `60` few-shot = `120` requests.
- **Option C (Correct):** `120 / 20 = 6` minute windows.
- **Option D (Incorrect):** Exceeding `20` requests per minute triggers `429`.

</details>

---

### 36. Question

Trace Cell 4 and Cell 5 of `OpenRouter_LLM_Call.ipynb` using the actual JSON dictionary stored in `data`:

```python
data = {
    'id': 'gen-1791989230-dQ2TVRJI2thrtXD6916x',
    'model': 'openai/gpt-4o-mini',
    'choices': [{'index': 0, 'finish_reason': 'stop', 'message': {'role': 'assistant', 'content': 'Hello! How are you today?'}}],
    'usage': {'prompt_tokens': 14, 'completion_tokens': 7, 'total_tokens': 21}
}
reply_text = data["choices"][0]["message"]["content"]
print(len(data["choices"]), len(reply_text.split()), data["usage"]["total_tokens"])
```

What exact output is printed?

- [ ] **A.** `1 5 21`
- [ ] **B.** `1 6 21`
- [ ] **C.** `0 5 14`
- [ ] **D.** `1 25 21`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `len(data["choices"])` is `1`; `reply_text.split()` splits `'Hello! How are you today?'` into `5` whitespace-separated words (`['Hello!', 'How', 'are', 'you', 'today?']`); `data["usage"]["total_tokens"]` is `21`.
- **Option B (Incorrect):** There are `5` words, not `6`.
- **Option C (Incorrect):** `len(choices)` is `1` and `total_tokens` is `21`.
- **Option D (Incorrect):** `len(reply_text)` (characters) is `25`, whereas `len(reply_text.split())` (words) is `5`.

</details>

---

### 37. Question

Trace Cell 9 of `OpenRouter_LLM_Call.ipynb` sequentially:

```python
messages = [
    {"role": "system", "content": "You are a helpful trivia assistant."},
    {"role": "user", "content": "What is the tallest mountain on Earth?"},
]
# Call 1 sent with `messages` -> len_1 = len(messages)
# first_reply extracted
messages.append({"role": "assistant", "content": first_reply})
messages.append({"role": "user", "content": "How tall is it, in meters?"})
# Call 2 sent with `messages` -> len_2 = len(messages)
print(len_1, len_2, messages[-1]["role"], messages[-2]["role"])
```

What exact output does `print(...)` produce?

- [ ] **A.** `2 4 user assistant`
- [ ] **B.** `2 4 assistant user`
- [ ] **C.** `1 3 user assistant`
- [ ] **D.** `2 3 user system`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Before Call 1, `len_1 = 2`. After appending `assistant` (index `2`) and `user` (index `3`), `len_2 = 4`, `messages[-1]["role"]` is `'user'`, and `messages[-2]["role"]` is `'assistant'`.
- **Option B (Incorrect):** `messages[-1]` is the latest item appended (`user`), not `assistant`.
- **Option C (Incorrect):** Initial list includes both `system` and `user` (`2` items).
- **Option D (Incorrect):** Two items were appended, making `len_2 = 4`.

</details>

---

### 38. Question

Trace `extract_reply` from Cell 13 of `OpenRouter_LLM_Call.ipynb`:

```python
def extract_reply(response_json):
    choices = response_json.get("choices")
    if not choices:
        return None
    return choices[0].get("message", {}).get("content")

results = [
    extract_reply({"choices": [{"message": {"content": "OK"}}]}),
    extract_reply({"choices": []}),
    extract_reply({"error": {"code": 401}}),
    extract_reply({"choices": [{"finish_reason": "stop"}]}),
]
print(results)
```

What is the exact printed list `results`?

- [ ] **A.** `['OK', None, None, None]`
- [ ] **B.** `['OK', None, None, {}]`
- [ ] **C.** `['OK', [], None, None]`
- [ ] **D.** Raises `KeyError` on the 4th call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Call 1 returns `'OK'`. Call 2 has `choices = []` (`if not choices:` -> `None`). Call 3 has `choices = None` (`if not choices:` -> `None`). Call 4 has `choices[0].get("message", {})` returning `{}` and `.get("content")` returning `None`.
- **Option B (Incorrect):** `.get("content")` on `{}` returns `None`, not `{}`.
- **Option C (Incorrect):** Call 2 enters `if not choices:` and returns `None`, not `[]`.
- **Option D (Incorrect):** `.get("message", {})` avoids `KeyError`.

</details>

---

### 39. Question

Trace `parse_response_safely` from Pre-Read 1:

```python
def parse_response_safely(response_json):
    choices = response_json.get("choices", [])
    if not choices:
        return None, "No choices returned in response"
    content = choices[0].get("message", {}).get("content")
    if content is None:
        return None, "Response missing message content"
    return content, None

a = parse_response_safely({"error": {"code": 429}})
b = parse_response_safely({"choices": [{"message": {"role": "assistant"}}]})
c = parse_response_safely({"choices": [{"message": {"content": "Paris"}}]})
print(a[1] == b[1], c)
```

What does `print(a[1] == b[1], c)` output?

- [ ] **A.** `False ('Paris', None)`
- [ ] **B.** `True ('Paris', None)`
- [ ] **C.** `False (None, 'No choices returned in response')`
- [ ] **D.** `True ('Paris', 'No choices returned in response')`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `a[1]` is `'No choices returned in response'`, while `b[1]` is `'Response missing message content'`, so `a[1] == b[1]` is `False`. `c` returns `('Paris', None)`.
- **Option B (Incorrect):** `a[1]` and `b[1]` are different diagnostic strings.
- **Option C (Incorrect):** `c` has valid `"choices"` and `"content"`, returning `('Paris', None)`.
- **Option D (Incorrect):** Both components are wrong.

</details>

---

### 40. Question

Trace Cell 15 of `OpenRouter_LLM_Call.ipynb` when mocked `requests.post` returns status codes `[429, 200]` in sequence with `max_retries=3`:

```python
def call_with_retry(payload, max_retries=3):
    for attempt in range(max_retries):
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()
        if response.status_code == 429:
            wait_seconds = 2 ** attempt
            print(f"Rate limited. Waiting {wait_seconds}s before retry {attempt + 1}/{max_retries}...")
            time.sleep(wait_seconds)
            continue
        return None
    return None
```

What exact log line is printed, and how many `time.sleep` calls occur?

- [ ] **A.** Prints `"Rate limited. Waiting 1s before retry 1/3..."` and calls `time.sleep(1)` once.
- [ ] **B.** Prints `"Rate limited. Waiting 2s before retry 1/3..."` and calls `time.sleep(2)` once.
- [ ] **C.** Prints `"Rate limited. Waiting 1s before retry 0/3..."` and calls `time.sleep(1)` twice.
- [ ] **D.** Prints nothing and calls `time.sleep` zero times.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On `attempt=0` (`429`), `wait_seconds = 2 ** 0 = 1`, `attempt + 1 = 1`, printing `"Rate limited. Waiting 1s before retry 1/3..."` and calling `time.sleep(1)`. On `attempt=1` (`200`), it returns immediately.
- **Option B (Incorrect):** `2 ** 0` is `1`, not `2`.
- **Option C (Incorrect):** The format string prints `attempt + 1` (`1/3`), and only `1` sleep occurs.
- **Option D (Incorrect):** The first `429` triggers the log and sleep.

</details>

---

### 41. Question

Trace Pre-Read 2's output formatting loop:

```python
for i, attempts_used in enumerate([0, 1, 3]):
    print(f"Request {i+1}: succeeded after {attempts_used} retr{'y' if attempts_used==1 else 'ies'}")
```

What exact 3 lines are printed?

- [ ] **A.** `Request 1: succeeded after 0 retries`, `Request 2: succeeded after 1 retry`, `Request 3: succeeded after 3 retries`
- [ ] **B.** `Request 0: succeeded after 0 retry`, `Request 1: succeeded after 1 retries`, `Request 2: succeeded after 3 retries`
- [ ] **C.** `Request 1: succeeded after 0 retry`, `Request 2: succeeded after 1 retry`, `Request 3: succeeded after 3 retry`
- [ ] **D.** `Request 1: succeeded after 1 retries`, `Request 2: succeeded after 2 retries`, `Request 3: succeeded after 4 retries`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `i+1` produces `1, 2, 3`. The ternary `'y' if attempts_used==1 else 'ies'` yields `'retries'` for `0` and `3`, and `'retry'` for `1`.
- **Option B (Incorrect):** Starts at `Request 0` instead of `Request 1`, and swaps pluralization.
- **Option C (Incorrect):** `0` and `3` use `'retries'`, not `'retry'`.
- **Option D (Incorrect):** `attempts_used` is printed directly without `+ 1`.

</details>

---

### 42. Question

Trace `ask_llm` from Cell 17 of `OpenRouter_LLM_Call.ipynb` across `10` sequential calls:
- `7` calls receive `200` on their first request.
- `2` calls receive `429`, sleep `2s`, retry once, and receive `200`.
- `1` call receives `429`, sleeps `2s`, retries once, receives `429` again, and returns `None`.

How many total seconds does `time.sleep(2)` pause across all `10` calls combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
1. The `7` immediate `200` calls sleep `0` times (`0s`).
2. The `2` recovered `429` calls each sleep once (`2 × 2 = 4s`).
3. The `1` failed `429` call sleeps once (`1 × 2 = 2s`) before its single retry fails and returns `None`.
4. Total sleep = `4 + 2 = 6` seconds.

</details>

---

### 43. Question

Trace Cell 29 and Cell 30 of `OpenRouter_LLM_Call.ipynb` on the `5` `test_cases`:
- `zero_shot_template`: matches expected on cases `0, 1, 2, 4`; predicts `"LOW"` instead of `"HIGH"` on case `3`.
- `few_shot_template`: matches expected on all `5` cases `0..4`.

Which statements accurately reflect the execution trace of Cells 29 and 30? (Select every correct statement)

- [ ] **A.** Cell 29 prints `[FAIL]` once (on index `3`) and ends with `Score: 4/5`.
- [ ] **B.** Cell 30 prints `[PASS]` `5` times and ends with `Score: 5/5`.
- [ ] **C.** In Cell 29, `correct` increments on `True` (`+1`) four times and on `False` (`+0`) once.
- [ ] **D.** Cell 29 prints `Score: 3/5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 29's captured output shows `[PASS]` on indices `0, 1, 2, 4`, `[FAIL]` on index `3`, and `Score: 4/5`.
- **Option B (Correct):** Cell 30's captured output shows `5` `[PASS]` lines and `Score: 5/5`.
- **Option C (Correct):** `correct += is_correct` adds `1` for each `True` and `0` for `False`.
- **Option D (Incorrect):** Cell 29 scored `4/5`, not `3/5`.

</details>

---

### 44. Question

Compare the API key prefix masking across the three code snippets in the course:
- Notebook Cell 0: `OPENROUTER_API_KEY[:8] + "..."`
- Pre-Read 1: `api_key[:12] + "..."`
- Notes: `OPENROUTER_API_KEY[:16] + "..."`

Given `key = "sk-or-v1-1234567890abcdef"`, which exact strings are produced by Cell 0, Pre-Read 1, and Notes respectively?

- [ ] **A.** `'sk-or-v1...'`, `'sk-or-v1-123...'`, `'sk-or-v1-1234567...'`
- [ ] **B.** `'sk-or-v1-...'`, `'sk-or-v1-1234...'`, `'sk-or-v1-12345678...'`
- [ ] **C.** `'sk-or-v1'`, `'sk-or-v1-123'`, `'sk-or-v1-1234567'`
- [ ] **D.** `'sk-or-v...'`, `'sk-or-v1-12...'`, `'sk-or-v1-123456...'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Indexing `[:8]` takes indices `0..7` = `'sk-or-v1'` + `'...'`; `[:12]` takes `0..11` = `'sk-or-v1-123'` + `'...'`; `[:16]` takes `0..15` = `'sk-or-v1-1234567'` + `'...'`.
- **Option B (Incorrect):** Takes `9`, `13`, `17` characters instead of `8`, `12`, `16`.
- **Option C (Incorrect):** Omits `+ "..."`.
- **Option D (Incorrect):** Takes `7`, `11`, `15` characters.

</details>

---

### 45. Question

Trace Pre-Read 2's `call_llm` function:

```python
if response.status_code == 200:
    return response.json()["choices"][0]["message"]["content"]
elif response.status_code == 401:
    error = response.json()["error"]["message"]
    return f"Authentication failed ({response.status_code}): {error}"
elif response.status_code == 429:
    error = response.json()["error"]["message"]
    return f"Rate limited ({response.status_code}): {error}"
else:
    return f"Unexpected error ({response.status_code}): {response.text}"
```

Suppose `response` has `status_code = 404` and `response.text = '{"error":{"message":"Not Found"}}'`.

Which branch executes and what exact string is returned?

- [ ] **A.** The `else` branch returns `'Unexpected error (404): {"error":{"message":"Not Found"}}'`.
- [ ] **B.** The `401` branch returns `'Authentication failed (404): Not Found'`.
- [ ] **C.** The `429` branch returns `'Rate limited (404): Not Found'`.
- [ ] **D.** It raises `KeyError: 'choices'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `404` does not match `200`, `401`, or `429`, so it enters `else:` and formats `f"Unexpected error ({response.status_code}): {response.text}"`.
- **Option B (Incorrect):** `401` branch only runs when `status_code == 401`.
- **Option C (Incorrect):** `429` branch only runs when `status_code == 429`.
- **Option D (Incorrect):** `"choices"` is only indexed inside `if response.status_code == 200:`.

</details>

---

### 46. Question

Trace `chat(user_query)` from `video_summary.md` Section 15:

```python
conversation_history = [{"role": "system", "content": "You are a helpful programming tutor."}]

def chat(user_query):
    conversation_history.append({"role": "user", "content": user_query})
    res = requests.post(URL, headers=headers, json={"model": "openai/gpt-4o-mini", "messages": conversation_history}).json()
    reply = res["choices"][0]["message"]["content"]
    conversation_history.append({"role": "assistant", "content": reply})
    return reply
```

You call `chat("What is a list?")` (succeeds `200`), then `chat("What is a dict?")` (succeeds `200`), then `chat("What is a set?")` (server returns `429` with `{"error": ...}`, raising `KeyError` caught by an outer `try/except`).

What is `len(conversation_history)` after these 3 calls, and what is `conversation_history[-1]["role"]`?

- [ ] **A.** `len = 6`, `role = 'user'`
- [ ] **B.** `len = 5`, `role = 'assistant'`
- [ ] **C.** `len = 7`, `role = 'assistant'`
- [ ] **D.** `len = 4`, `role = 'user'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Initially `len = 1` (`system`). Call 1 appends `user` + `assistant` (`len = 3`). Call 2 appends `user` + `assistant` (`len = 5`). Call 3 appends `user` (`len = 6`), then crashes on `res["choices"]` before appending `assistant`, leaving `conversation_history[-1]["role"] == 'user'`.
- **Option B (Incorrect):** Call 3 already appended `"What is a set?"` before raising `KeyError`.
- **Option C (Incorrect):** Call 3 never appended `"assistant"`.
- **Option D (Incorrect):** Undercounts by 2 messages.

</details>

---

### 47. Question

Trace the Notes version of `call_with_retry(payload, max_retries=2)`:

```python
def call_with_retry(payload, max_retries=2):
    for attempt in range(1, max_retries + 1):
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()
        if response.status_code == 429:
            wait_seconds = 2 * attempt
            print(f"Rate limited. Waiting {wait_seconds} seconds...")
            time.sleep(wait_seconds)
        else:
            return None
    print("Maximum retries exceeded.")
    return None
```

Suppose both calls return `429`.

Which statements accurately trace the execution? (Select every correct statement)

- [ ] **A.** It prints `"Rate limited. Waiting 2 seconds..."` then `"Rate limited. Waiting 4 seconds..."`.
- [ ] **B.** It sleeps a total of `6` seconds (`2 + 4`).
- [ ] **C.** It prints `"Maximum retries exceeded."` and returns `None`.
- [ ] **D.** It executes `3` `requests.post` calls.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `range(1, 3)` iterates `attempt = 1` (`2 * 1 = 2`) and `attempt = 2` (`2 * 2 = 4`).
- **Option B (Correct):** Total sleep = `2 + 4 = 6` seconds.
- **Option C (Correct):** After `attempt = 2` finishes sleeping, the loop exits and executes `print("Maximum retries exceeded."); return None`.
- **Option D (Incorrect):** `range(1, 3)` runs only `2` iterations (`1` and `2`), so `2` `requests.post` calls occur.

</details>

---

### 48. Question

Starting from an empty conversation in Cell 9 of `OpenRouter_LLM_Call.ipynb`, `messages` is initialized with `1` `system` dict and `1` `user` dict. You run Turn 1, append `assistant` + `user`, run Turn 2, append `assistant` + `user`, run Turn 3, append `assistant` + `user`, and run Turn 4 (without yet appending Turn 4's `assistant` reply).

What is `len(messages)` at the moment Turn 4's `requests.post` is sent? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
1. Turn 1 sends `2` dicts (`system`, `user1`).
2. Turn 2 appends `assistant1`, `user2` -> `4` dicts.
3. Turn 3 appends `assistant2`, `user3` -> `6` dicts.
4. Turn 4 appends `assistant3`, `user4` -> `8` dicts (`2 × 4 = 8`).

</details>

---

### 49. Question

Inspect the exact JSON returned in Cell 11 of `OpenRouter_LLM_Call.ipynb`:

```python
data = {
    "id": "gen-1791986937-dBUHPXgU03Ayt0qWQSk3",
    "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": "One moon of Jupiter is Europa."}}],
    "usage": {"prompt_tokens": 13, "completion_tokens": 7, "total_tokens": 20, "cost": 6.15e-06}
}
```

What are the exact Python types returned by `type(data).__name__`, `type(data["choices"]).__name__`, `type(data["choices"][0]).__name__`, and `type(data["usage"]["cost"]).__name__` in order?

- [ ] **A.** `dict`, `list`, `dict`, `float`
- [ ] **B.** `list`, `dict`, `list`, `int`
- [ ] **C.** `dict`, `dict`, `dict`, `str`
- [ ] **D.** `str`, `list`, `dict`, `float`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `data` is a `dict`; `data["choices"]` is a `list` of choice objects; `data["choices"][0]` is a `dict`; `6.15e-06` is a `float`.
- **Option B (Incorrect):** `data` is a `dict`, not a `list`, and `6.15e-06` is `float`, not `int`.
- **Option C (Incorrect):** `choices` is a `list`, and `cost` is a `float`, not `str`.
- **Option D (Incorrect):** `response.json()` parses JSON into a `dict`, not `str`.

</details>

---

### 50. Question

In `OpenRouter_LLM_Call.ipynb`, the three live OpenRouter calls with printed `usage["cost"]` recorded:
- Cell 4: `6.3e-06` USD
- Cell 11: `6.15e-06` USD
- Cell 16: `1.095e-05` USD (`10.95e-06` USD)

What is the combined cost of all three notebook calls in micro-dollars (`10⁻⁶` USD)? (Enter a decimal number rounded to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `23.4`

#### Explanations:
1. Convert each cost into units of `10⁻⁶` USD (micro-dollars):
   - Cell 4: `6.3 × 10⁻⁶` = `6.3` micro-dollars.
   - Cell 11: `6.15 × 10⁻⁶` = `6.15` micro-dollars.
   - Cell 16: `1.095 × 10⁻⁵` = `10.95 × 10⁻⁶` = `10.95` micro-dollars.
2. Sum: `6.3 + 6.15 + 10.95 = 23.4` micro-dollars (`2.34e-05` USD).

</details>
