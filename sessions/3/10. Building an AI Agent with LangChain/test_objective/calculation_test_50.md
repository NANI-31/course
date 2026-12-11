# Calculation & Execution Trace Test 50 — Building an AI Agent with LangChain

### 1. Question

In Cell 5 of `Agentwithtools.ipynb`, `agent_executor.invoke({"input": "What is your refund policy?"})` executes one `search_faq` tool call and then produces `Final Answer`. How many total LLM invocations occur during this run?

- [ ] **A.** `1`
- [ ] **B.** `2`
- [ ] **C.** `3`
- [ ] **D.** `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** One LLM call only produces `Thought` + `Action: search_faq`; a second call is needed to read the `Observation` and produce `Final Answer`.
- **Option B (Correct):** Following `total_llm_calls = tool_iterations + final_answer`, `1 + 1 = 2` LLM calls occur.
- **Option C (Incorrect):** `3` LLM calls occur for a 2-tool query (such as Cell 6), not a 1-tool query.
- **Option D (Incorrect):** `4` LLM calls occurred in Cell 8 (3 `search_faq` calls + 1 final answer).

</details>

---

### 2. Question

In Cell 6 of `Agentwithtools.ipynb`, the agent handles `"My order was $150. What's 20% of that as a refund, and what is your refund policy?"` by invoking `calculate` once (`150 * 0.20`) and `search_faq` once (`refund policy`) before returning the combined answer. What are `(total_tool_calls, total_llm_calls)` for this execution?

- [ ] **A.** `(1, 2)`
- [ ] **B.** `(2, 2)`
- [ ] **C.** `(2, 3)`
- [ ] **D.** `(3, 4)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Two separate tools (`calculate` and `search_faq`) are invoked, not one.
- **Option B (Incorrect):** After receiving Observation 2, a 3rd LLM call is required to synthesize `Final Answer`.
- **Option C (Correct):** The run executes `2` tool calls (`calculate` and `search_faq`) and `2 + 1 = 3` LLM calls.
- **Option D (Incorrect):** `(3, 4)` corresponds to a 3-tool-call trace such as Cell 8.

</details>

---

### 3. Question

A customer asks a Helpdesk Agent equipped with `check_order_status`, `calculate`, and `search_faq`: `"Check order A1001's status, compute 15% of its 80-dollar cost, and tell me your refund window."` Assume `temperature=0`, zero formatting errors, and one tool invocation per sub-question. Select every accurate count for this healthy ReAct run.

- [ ] **A.** Total tool calls = `3`.
- [ ] **B.** `len(result["intermediate_steps"])` = `3` (when `return_intermediate_steps=True`).
- [ ] **C.** Total LLM calls = `4` (`3` action decisions + `1` final synthesis).
- [ ] **D.** Setting `max_iterations=2` is sufficient for this run to succeed cleanly.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** One call each to `check_order_status`, `calculate`, and `search_faq` gives `3` tool calls.
- **Option B (Correct):** Each executed tool call appends one `(AgentAction, observation)` tuple to `intermediate_steps`, yielding length `3`.
- **Option C (Correct):** `3` tool decisions + `1` final-answer generation = `4` LLM calls.
- **Option D (Incorrect):** `max_iterations=2` would terminate the agent before the 3rd tool call; Pre-Read Step 5 recommends `3 + 1 = 4` or `3 + 2 = 5`.

</details>

---

### 4. Question

An unsolvable query traps a ReAct agent in a repetitive tool-calling loop. Compare running with `AgentExecutor` defaults (`max_iterations=15`) against `safe_agent_executor` (`max_iterations=4`). How many times larger is the default tool-iteration count than the safe cap?

- [ ] **A.** `2.75×`
- [ ] **B.** `3.00×`
- [ ] **C.** `3.75×`
- [ ] **D.** `4.00×`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `(15 - 4) / 4 = 2.75` is the fractional excess, not the ratio `15 / 4`.
- **Option B (Incorrect):** `12 / 4 = 3.00`.
- **Option C (Correct):** Dividing the default cap by the safe cap gives `15 / 4 = 3.75×`.
- **Option D (Incorrect):** `16 / 4 = 4.00`.

</details>

---

### 5. Question

A ReAct prompt has a static base of `350` tokens (`system + tools + user`). In a 1-tool query (`2` LLM calls total), Step 1 appends `65` tokens (`thought + action + observation`) to `{agent_scratchpad}`.

What is the total number of input tokens sent across both LLM calls? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `765`

#### Explanations:
- **Call 1 (empty scratchpad):** `350` input tokens.
- **Call 2 (after Step 1):** `350 + 65 = 415` input tokens.
- **Total input tokens:** `350 + 415 = 765`.

</details>

---

### 6. Question

In `Agentwithtools.ipynb` Cell 1, what exact numeric values are inside the strings returned by `calculate.invoke("340 - 51")` and `calculate.invoke("15 * 0.2")`?

- [ ] **A.** `'289'` and `'3.0'`
- [ ] **B.** `'289.0'` and `'3'`
- [ ] **C.** `'299'` and `'3.0'`
- [ ] **D.** `'289'` and `'0.3'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `340 - 51` evaluates as integer `289` (`'289'`), and `15 * 0.2` evaluates as float `3.0` (`'3.0'`), verified directly in Cell 1's output.
- **Option B (Incorrect):** `340 - 51` involves two integers so Python produces `289`, while `15 * 0.2` involves a float so Python produces `3.0`.
- **Option C (Incorrect):** `340 - 51 = 289`, not `299`.
- **Option D (Incorrect):** `15 * 0.2 = 3.0`, not `0.3`.

</details>

---

### 7. Question

In Cell 10 of `Agentwithtools.ipynb`, order `A1001` costs `80` dollars and the user asks for `15%` of that as a potential restocking fee. If the agent passes `"80 * 0.15"` to `calculate`, what exact string does `calculate.invoke("80 * 0.15")` return?

- [ ] **A.** `'12'`
- [ ] **B.** `'12.0'`
- [ ] **C.** `'12.00'`
- [ ] **D.** `'1.2'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Multiplying `int` `80` by `float` `0.15` yields a Python `float` (`12.0`), so `str(12.0)` is `'12.0'`.
- **Option B (Correct):** `eval("80 * 0.15", {"__builtins__": {}}, {})` returns `12.0`, and `str(result)` returns `'12.0'`.
- **Option C (Incorrect):** `calculate` uses `str(result)`, not `f"{result:.2f}"`.
- **Option D (Incorrect):** `80 * 0.015 = 1.2`, whereas `80 * 0.15 = 12.0`.

</details>

---

### 8. Question

Following Pre-Read Step 5 ("Count the tool calls your hardest test question needs, then add one or two"), suppose your hardest test question requires `4` sequential tool calls and you add a buffer of `2`. What `max_iterations` do you configure on `AgentExecutor`, and how many total LLM calls occur on a clean, error-free run of that hardest question?

- [ ] **A.** `max_iterations=6`; `5` total LLM calls (`4` tool steps + `1` final answer)
- [ ] **B.** `max_iterations=6`; `6` total LLM calls
- [ ] **C.** `max_iterations=4`; `5` total LLM calls
- [ ] **D.** `max_iterations=5`; `4` total LLM calls

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `4 + 2 = 6` sets `max_iterations=6` as the ceiling, while an error-free 4-tool run exits early after `4` tool iterations + `1` final-answer call = `5` total LLM calls.
- **Option B (Incorrect):** `max_iterations=6` is a ceiling, not a fixed number of calls; the agent stops once `Final Answer:` is emitted on call 5.
- **Option C (Incorrect):** `4 + 2 = 6`, not `4`.
- **Option D (Incorrect):** `4` tool calls require `4 + 1 = 5` LLM calls, not `4`.

</details>

---

### 9. Question

Count the structural sizes in `Pre-Read.md` Steps 2 and 4 (`ORDERS`, `FAQ`, and `REACT_PROMPT`). Select every exact count.

- [ ] **A.** `ORDERS` contains `2` order ID keys (`ORD-1042` and `ORD-2077`).
- [ ] **B.** `FAQ` contains `3` topic keys (`refund`, `shipping`, and `cancel`).
- [ ] **C.** `REACT_PROMPT` contains `4` template placeholders (`{tools}`, `{tool_names}`, `{input}`, `{agent_scratchpad}`), of which `3` are highlighted as compulsory for `create_react_agent` plumbing.
- [ ] **D.** `AgentExecutor` in Step 5 defaults to `max_iterations=5` unless overridden.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ORDERS` in Step 2 defines exactly 2 entries: `"ORD-1042"` and `"ORD-2077"`.
- **Option B (Correct):** `FAQ` in Step 2 defines exactly 3 entries: `"refund"`, `"shipping"`, and `"cancel"`.
- **Option C (Correct):** `REACT_PROMPT` uses 4 variables total (`{tools}`, `{tool_names}`, `{input}`, `{agent_scratchpad}`), with `{tools}`, `{tool_names}`, and `{agent_scratchpad}` listed as compulsory.
- **Option D (Incorrect):** `AgentExecutor` defaults to `max_iterations=15`, not `5`.

</details>

---

### 10. Question

An API provider charges `0.15` USD per `1,000,000` input tokens and `0.60` USD per `1,000,000` output tokens. Suppose an agent batch executes `10,000` individual LLM calls, each averaging `1,200` input tokens and `150` output tokens. What is the total cost of those `10,000` LLM calls in USD?

- [ ] **A.** `1.80` USD
- [ ] **B.** `2.70` USD
- [ ] **C.** `3.60` USD
- [ ] **D.** `9.00` USD

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1.80` USD is only the input token cost (`12M × 0.15 / 1M`), omitting the output tokens.
- **Option B (Correct):** Input tokens = `10,000 × 1,200 = 12,000,000` (`12 × 0.15 = 1.80` USD). Output tokens = `10,000 × 150 = 1,500,000` (`1.5 × 0.60 = 0.90` USD). Total = `1.80 + 0.90 = 2.70` USD.
- **Option C (Incorrect):** `3.60` USD overcounts output cost by 2×.
- **Option D (Incorrect):** `9.00` USD applies output pricing to input volume.

</details>

---

### 11. Question

A 1-tool query normally completes in `2` LLM calls (`1` tool call + `1` final answer). On one run with `handle_parsing_errors=True`, the LLM emits conversational prose on its first attempt, triggering `1` parsing-error retry before completing the `1` tool call and `1` final answer. By what percentage did the total LLM call count increase due to that single formatting mistake?

- [ ] **A.** `25%`
- [ ] **B.** `33.33%`
- [ ] **C.** `50%`
- [ ] **D.** `100%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `25%` would be half a call on a 2-call baseline.
- **Option B (Incorrect):** `1 / 3 = 33.33%` divides by the new count (`3`) instead of the baseline count (`2`).
- **Option C (Correct):** Clean baseline = `2` LLM calls. With 1 retry = `1 + 1 + 1 = 3` LLM calls. Percentage increase = `((3 - 2) / 2) × 100 = 50%`.
- **Option D (Incorrect):** `100%` would require doubling from 2 calls to 4 calls.

</details>

---

### 12. Question

In Cell 8 of `Agentwithtools.ipynb` (`"What is your pet adoption policy?"`), the agent executed `3` `search_faq` actions before producing `Final Answer` (`4` total LLM calls). Suppose each of the `3` action-generating LLM calls produced `48` output tokens (`Thought + Action + Action Input`), and the 4th (final) LLM call produced `42` output tokens (`Thought + Final Answer`).

How many total output tokens did the LLM generate across the Cell 8 run? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `186`

#### Explanations:
- **3 action-selecting LLM calls:** `3 × 48 = 144` output tokens.
- **1 final-answer LLM call:** `42` output tokens.
- **Total output tokens:** `144 + 42 = 186`.

</details>

---

### 13. Question

An `AgentExecutor` is configured with `max_iterations=10` and `max_execution_time=30` (seconds). Each ReAct iteration takes `8.5` seconds (`0.5`s LLM call + `8.0`s external API tool call). How many tool iterations finish completely before `max_execution_time=30` stops the run during the subsequent iteration?

- [ ] **A.** `2` completed tool iterations
- [ ] **B.** `3` completed tool iterations
- [ ] **C.** `4` completed tool iterations
- [ ] **D.** `10` completed tool iterations

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** After 2 iterations, only `2 × 8.5 = 17.0` seconds have elapsed, which is still under 30 seconds.
- **Option B (Correct):** After `3` iterations, `3 × 8.5 = 25.5` seconds have elapsed (`< 30`s), so iteration 4 begins; completing iteration 4 would take `34.0` seconds (`> 30`s), so the 30-second time limit triggers after 3 completed iterations.
- **Option C (Incorrect):** `4 × 8.5 = 34.0` seconds exceeds the 30-second cap.
- **Option D (Incorrect):** `max_execution_time=30` triggers long before `max_iterations=10`.

</details>

---

### 14. Question

In a `sales.csv` table following Pre-Read Section 3e, the four rows have `units = [10, 20, 30, 40]` and `revenue = [100, 250, 350, 500]`. What is the numerical difference `average(revenue) - average(units)` computed from `column_average.invoke("revenue")` and `column_average.invoke("units")`?

- [ ] **A.** `250.00`
- [ ] **B.** `275.00`
- [ ] **C.** `300.00`
- [ ] **D.** `1,100.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `250.00` miscalculates the revenue mean as `275.00`.
- **Option B (Correct):** `sum(revenue) / 4 = 1200 / 4 = 300.00`; `sum(units) / 4 = 100 / 4 = 25.00`; difference = `300.00 - 25.00 = 275.00`.
- **Option C (Incorrect):** `300.00` is the mean revenue alone without subtracting mean units (`25.00`).
- **Option D (Incorrect):** `1,100.00` is the difference of the column sums (`1200 - 100`), not the column averages.

</details>

---

### 15. Question

Using the `ORDERS` and `FAQ` dictionaries from Pre-Read Step 2 (`ORD-1042`: Delivered `3` days ago, `amount=1499`; `ORD-2077`: In transit, `amount=899`; refund policy allows refunds within `7` days of delivery), select every accurate numerical value derived from those records.

- [ ] **A.** Combined order amount of `ORD-1042` and `ORD-2077` is `Rs 2398`.
- [ ] **B.** `ORD-1042` has `4` days remaining inside the 7-day refund window (`7 - 3 = 4`).
- [ ] **C.** A `20%` partial refund on `ORD-1042` (`1499 * 0.2`) equals `299.8`.
- [ ] **D.** `ORD-2077` was delivered `5` days ago.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1499 + 899 = 2398`.
- **Option B (Correct):** `ORD-1042` was delivered `3` days ago and refunds are allowed within `7` days, leaving `7 - 3 = 4` days.
- **Option C (Correct):** `1499 × 0.2 = 299.8`.
- **Option D (Incorrect):** `ORD-2077` has `status: "In transit"` and `days_ago: None`.

</details>

---

### 16. Question

In Cell 6 of `Agentwithtools.ipynb`, `calculate.invoke("150 * 0.20")` returns `'30.0'`. If a follow-up step runs `calculate.invoke("150 - 30.0")` to find the remaining non-refunded balance, what exact string is returned?

- [ ] **A.** `'120'`
- [ ] **B.** `'120.0'`
- [ ] **C.** `'30.0'`
- [ ] **D.** `'Error evaluating expression: unsupported operand'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Subtracting a `float` (`30.0`) from an `int` (`150`) produces a Python `float` (`120.0`), not an `int`.
- **Option B (Correct):** `eval("150 - 30.0", {"__builtins__": {}}, {})` yields `120.0`, and `str(120.0)` returns `'120.0'`.
- **Option C (Incorrect):** `150 - 30.0 = 120.0`, not `30.0`.
- **Option D (Incorrect):** Subtracting `float` from `int` is completely valid in Python.

</details>

---

### 17. Question

A QA test suite fires `50` out-of-scope queries that cause an agent to repeat `search_faq` until the iteration cap stops it. How many extra tool-step LLM calls are wasted across the `50` queries if `max_iterations` is left at the LangChain default (`15`) instead of being set to `4` (as in `safe_agent_executor`)?

- [ ] **A.** `200` extra LLM calls
- [ ] **B.** `550` extra LLM calls
- [ ] **C.** `750` extra LLM calls
- [ ] **D.** `950` extra LLM calls

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `50 × 4 = 200` is the total calls under `max_iterations=4`, not the wasted difference.
- **Option B (Correct):** Each stuck query wastes `15 - 4 = 11` extra LLM calls; across `50` queries, `50 × 11 = 550` extra LLM calls are wasted.
- **Option C (Incorrect):** `50 × 15 = 750` is the unguarded total without subtracting the 200 calls under `max_iterations=4`.
- **Option D (Incorrect):** `50 × (15 + 4) = 950` adds instead of subtracting.

</details>

---

### 18. Question

A 2-tool query runs with `handle_parsing_errors=True`. During the run, the LLM makes `2` ReAct formatting mistakes (`OutputParserException` retries), `1` hallucinated-tool mistake (returning an invalid-tool `Observation`), and then executes the `2` correct tool calls followed by `1` final-answer generation. How many total LLM calls occurred, and what is the minimum `max_iterations` needed for all non-final steps plus a `1`-step buffer?

- [ ] **A.** `5` total LLM calls; `max_iterations=4`
- [ ] **B.** `6` total LLM calls; `max_iterations=6`
- [ ] **C.** `3` total LLM calls; `max_iterations=3`
- [ ] **D.** `8` total LLM calls; `max_iterations=8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Counting all steps gives `2` parsing retries + `1` hallucinated tool + `2` valid tools = `5` non-final iterations, plus `1` final-answer LLM call = `6` total LLM calls; `max_iterations=4` would cut off the 5th non-final iteration.
- **Option B (Correct):** Non-final iterations = `2 + 1 + 2 = 5`, total LLM calls = `5 + 1 = 6`, and adding a `1`-step buffer to `5` iterations yields `max_iterations = 5 + 1 = 6`.
- **Option C (Incorrect):** `3` ignores both parsing retries and the hallucinated tool step.
- **Option D (Incorrect):** There are `6` total LLM calls, not `8`.

</details>

---

### 19. Question

A helpdesk ReAct agent processes `80` customer queries per hour. Every query completes in `2` tool iterations (`3` LLM calls), averaging `700` input tokens and `50` output tokens per LLM call.

How many total tokens (input + output combined) does the agent consume in `1` hour? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `180000`

#### Explanations:
- **Total LLM calls per hour:** `80 queries × 3 LLM calls/query = 240` LLM calls.
- **Total tokens per LLM call:** `700 input + 50 output = 750` tokens.
- **Total hourly tokens:** `240 × 750 = 180000` tokens.

</details>

---

### 20. Question

In a `sales.csv` dataset with `6` rows having `revenue = [1200, 800, 1500, 500, 900, 1100]`, what exact string does `column_average.invoke("revenue")` return using the Pre-Read Section 3e implementation (`f"Average {column}: {df[column].mean():,.2f}"`)?

- [ ] **A.** `'Average revenue: 1000'`
- [ ] **B.** `'Average revenue: 1,000.00'`
- [ ] **C.** `'Average revenue: 6,000.00'`
- [ ] **D.** `'Average revenue: 1,000.0'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Format spec `:,.2f` includes a comma separator and two decimal places.
- **Option B (Correct):** Sum = `1200 + 800 + 1500 + 500 + 900 + 1100 = 6000`; mean = `6000 / 6 = 1000.0`, formatted by `:,.2f` as `'Average revenue: 1,000.00'`.
- **Option C (Incorrect):** `6,000.00` is the sum, not the mean.
- **Option D (Incorrect):** `:,.2f` outputs two decimal places (`1,000.00`), not one.

</details>

---

### 21. Question

A ReAct agent starts with `base = 400` input tokens (`system + tools + user`). During a `3`-tool query (`4` LLM calls total), Step 1 adds `90` tokens (`thought + tool_call + tool_output`) to `{agent_scratchpad}`, Step 2 adds `110` tokens, and Step 3 adds `100` tokens. What is the cumulative total of input tokens sent across all `4` LLM calls?

- [ ] **A.** `700` tokens
- [ ] **B.** `1,600` tokens
- [ ] **C.** `2,190` tokens
- [ ] **D.** `2,800` tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `700` is only the input token size of Call 4 (`400 + 90 + 110 + 100`), not the cumulative sum across all 4 calls.
- **Option B (Incorrect):** `4 × 400 = 1,600` ignores the growing `{agent_scratchpad}` on Calls 2, 3, and 4.
- **Option C (Correct):** Call 1 = `400`; Call 2 = `400 + 90 = 490`; Call 3 = `490 + 110 = 600`; Call 4 = `600 + 100 = 700`. Total = `400 + 490 + 600 + 700 = 2,190` tokens.
- **Option D (Incorrect):** `4 × 700 = 2,800` assumes all 4 calls had the maximum Call-4 length.

</details>

---

### 22. Question

Suppose a ReAct agent has `base = 500` input tokens and adds a constant `120` tokens per step (`thought + tool_call + tool_output`) to `{agent_scratchpad}`. Compare a `1`-tool run (`2` LLM calls) against a `4`-tool run (`5` LLM calls). Select every accurate quantitative comparison.

- [ ] **A.** The `1`-tool run sends `1,120` cumulative input tokens (`500 + 620`).
- [ ] **B.** The `4`-tool run sends `3,700` cumulative input tokens (`500 + 620 + 740 + 860 + 980`).
- [ ] **C.** The `4`-tool run consumes approximately `3.30×` as many cumulative input tokens as the `1`-tool run (`3700 / 1120 ≈ 3.30`).
- [ ] **D.** The `4`-tool run consumes exactly `2.00×` as many cumulative input tokens as the `1`-tool run.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Call 1 (`500`) + Call 2 (`620`) = `1,120` cumulative input tokens.
- **Option B (Correct):** `500 + 620 + 740 + 860 + 980 = 3,700` cumulative input tokens.
- **Option C (Correct):** `3,700 / 1,120 = 3.30357... ≈ 3.30×` (because both the number of LLM calls AND the per-call scratchpad length grow together).
- **Option D (Incorrect):** Due to quadratic scratchpad accumulation, 4× more tool calls yields `3.30×` more cumulative input tokens relative to a 1-tool run, not `2.00×`.

</details>

---

### 23. Question

An engineering team compares two architectures on `1,000` mixed customer queries:
- **Fixed RAG pipeline:** Always runs `1` LLM call per query (`1,500` input tokens + `200` output tokens, because retrieved FAQ chunks are always stuffed into the prompt).
- **ReAct agent:** `40%` of queries need `0` tools (`1` LLM call: `600` in + `100` out), `40%` need `1` tool (`2` LLM calls averaging `700` in + `60` out per call), and `20%` need `2` tools (`3` LLM calls averaging `800` in + `60` out per call).

Which architecture uses fewer total tokens across the `1,000` queries, and by how many tokens?

- [ ] **A.** Fixed RAG uses `296,000` fewer tokens.
- [ ] **B.** The ReAct agent uses `296,000` fewer tokens.
- [ ] **C.** Both architectures consume the exact same `1,700,000` tokens.
- [ ] **D.** The ReAct agent uses `516,000` fewer tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Fixed RAG consumes `1,700,000` tokens, which is more than the ReAct agent's `1,404,000` tokens.
- **Option B (Correct):**
  - Fixed RAG: `1,000 × (1,500 + 200) = 1,700,000` tokens.
  - ReAct 0-tool (`400` queries): `400 × 1 × (600 + 100) = 280,000` tokens.
  - ReAct 1-tool (`400` queries): `400 × 2 × (700 + 60) = 608,000` tokens.
  - ReAct 2-tool (`200` queries): `200 × 3 × (800 + 60) = 516,000` tokens.
  - ReAct total = `280,000 + 608,000 + 516,000 = 1,404,000` tokens.
  - Savings with ReAct = `1,700,000 - 1,404,000 = 296,000` fewer tokens.
- **Option C (Incorrect):** `1,700,000` vs `1,404,000` are not equal.
- **Option D (Incorrect):** `516,000` is the token total of the 2-tool group alone, not the savings.

</details>

---

### 24. Question

A ReAct agent starts with `base = 300` input tokens (`system + tools + user`). Each tool iteration appends `45` tokens (`Thought + Action + Action Input`) and `40` tokens (`Observation`) to `{agent_scratchpad}`. During a `4`-tool query (`5` LLM calls total), what is the cumulative sum of input tokens sent across all `5` LLM calls? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2350`

#### Explanations:
Each completed tool step adds `45 + 40 = 85` tokens to `{agent_scratchpad}`:
- **Call 1:** `300`
- **Call 2:** `300 + 85 = 385`
- **Call 3:** `385 + 85 = 470`
- **Call 4:** `470 + 85 = 555`
- **Call 5:** `555 + 85 = 640`
- **Cumulative input tokens:** `300 + 385 + 470 + 555 + 640 = 2350`.

</details>

---

### 25. Question

A 1-tool query has `base = 400` input tokens and adds `100` tokens per step (`thought + tool_call + tool_output`) to `{agent_scratchpad}`. Normally, it completes cleanly in `1` tool call (`2` LLM calls). Because of vague docstrings (Problem 1), the agent calls `2` wrong tools before calling the right tool on its 3rd step (`3` tool calls -> `4` LLM calls total). Select every accurate statement about this docstring defect's quantitative impact.

- [ ] **A.** The clean run consumes `900` cumulative input tokens (`400 + 500`).
- [ ] **B.** The defective run consumes `2,200` cumulative input tokens (`400 + 500 + 600 + 700`).
- [ ] **C.** Vague docstrings added `1,300` extra input tokens (`2,200 - 900`), more than doubling input token consumption.
- [ ] **D.** Vague docstrings added only `200` extra input tokens across the entire run.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Clean 1-tool run (`2` LLM calls): `400 + 500 = 900` cumulative input tokens.
- **Option B (Correct):** Defective 3-tool run (`4` LLM calls): `400 + 500 + 600 + 700 = 2,200` cumulative input tokens.
- **Option C (Correct):** `2,200 - 900 = 1,300` extra input tokens (`2,200 / 900 ≈ 2.44×` the clean cost).
- **Option D (Incorrect):** `200` ignores the repeated `base` prompt re-sent on Calls 3 and 4 plus the growing scratchpad.

</details>

---
### 26. Question

A runaway agent query gets stuck repeating `get_order_status` until `AgentExecutor` halts at its iteration ceiling (without emitting `Final Answer`). The base prompt is `450` input tokens, and each prior iteration adds `90` tokens (`thought + action + observation`) to `{agent_scratchpad}`. How many cumulative input tokens are saved per stuck query by setting `max_iterations=4` (`4` LLM calls) instead of leaving LangChain's default `max_iterations=15` (`15` LLM calls)?

- [ ] **A.** `2,340` tokens saved
- [ ] **B.** `13,860` tokens saved
- [ ] **C.** `16,200` tokens saved
- [ ] **D.** `9,900` tokens saved

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2,340` is the cumulative input token cost when capped at `max_iterations=4` (`450 + 540 + 630 + 720 = 2,340`), not the savings.
- **Option B (Correct):**
  - Capped at `4` calls: `450 + 540 + 630 + 720 = 2,340` tokens.
  - Default `15` calls (`a_1 = 450`, `a_15 = 450 + 14 × 90 = 1,710`): `15 × (450 + 1,710) / 2 = 16,200` tokens.
  - Savings = `16,200 - 2,340 = 13,860` input tokens saved.
- **Option C (Incorrect):** `16,200` is the full 15-call cost without subtracting the 4-call cost.
- **Option D (Incorrect):** `11 × 900 = 9,900` uses a wrong average step size.

</details>

---

### 27. Question

Continuing Question 26, suppose `1,000` stuck queries occur in a month and the LLM provider bills `1.50` USD per `1,000,000` input tokens. How much monthly input-token cost (in USD) is saved by setting `max_iterations=4` instead of leaving `max_iterations=15`?

- [ ] **A.** `3.51` USD
- [ ] **B.** `20.79` USD
- [ ] **C.** `24.30` USD
- [ ] **D.** `13.86` USD

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3.51` USD (`2.34M × 1.50 / 1M`) is the cost of running with `max_iterations=4`, not the savings.
- **Option B (Correct):** `1,000 stuck queries × 13,860 saved input tokens = 13,860,000` tokens (`13.86` million). `13.86 × 1.50 = 20.79` USD saved per month.
- **Option C (Incorrect):** `24.30` USD (`16.2M × 1.50 / 1M`) is the full unguarded 15-iteration cost.
- **Option D (Incorrect):** `13.86` is the number of millions of tokens saved before multiplying by `1.50` USD/1M.

</details>

---

### 28. Question

A 2-tool query (`"My order was 150 dollars. What is 20% of it, and what is your refund policy?"`) starts with `base = 360` input tokens and adds `75` tokens per completed tool step to `{agent_scratchpad}`. On a flawed prompt without dollar-amount examples, the LLM first sends `"$150 * 0.2"` to `calculate` (returning `"Error evaluating expression..."`), then retries `calculate` with `"150 * 0.2"`, then calls `search_faq("refund policy")`, and finally emits `Final Answer`. Select every accurate quantitative fact comparing this `3`-tool-step run (`4` LLM calls) against a clean `2`-tool-step run (`3` LLM calls).

- [ ] **A.** The clean `2`-tool run consumes `1,305` cumulative input tokens (`360 + 435 + 510`).
- [ ] **B.** The retry run consumes `1,890` cumulative input tokens (`360 + 435 + 510 + 585`).
- [ ] **C.** That single `$`-sign mistake added `585` extra cumulative input tokens.
- [ ] **D.** Both runs execute the exact same number of LLM calls (`3`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Clean run (3 LLM calls): `360 + 435 + 510 = 1,305` input tokens.
- **Option B (Correct):** Failed-then-retried run (4 LLM calls): `360 + 435 + 510 + 585 = 1,890` input tokens.
- **Option C (Correct):** `1,890 - 1,305 = 585` extra input tokens caused by the extra Call 4.
- **Option D (Incorrect):** The retry run takes `4` LLM calls, compared to `3` for the clean run.

</details>

---

### 29. Question

An API provider charges `0.25` USD per `1,000,000` input tokens and `1.00` USD per `1,000,000` output tokens. Every ReAct agent run consumes `3,000` total input tokens and `250` total output tokens. With a strict daily budget of `10.00` USD, what is the maximum number of complete agent runs you can afford per day?

- [ ] **A.** `1,000` runs
- [ ] **B.** `4,000` runs
- [ ] **C.** `10,000` runs
- [ ] **D.** `13,333` runs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `1,000` runs cost only `1.00` USD.
- **Option B (Incorrect):** `4,000` runs cost only `4.00` USD.
- **Option C (Correct):** Per-run input cost = `(3,000 / 1,000,000) × 0.25 = 0.00075` USD. Per-run output cost = `(250 / 1,000,000) × 1.00 = 0.00025` USD. Total per-run cost = `0.00075 + 0.00025 = 0.001` USD. Maximum daily runs = `10.00 / 0.001 = 10,000` runs.
- **Option D (Incorrect):** `13,333` ignores the output token cost (`0.00025` USD per run).

</details>

---

### 30. Question

A production helpdesk ReAct agent processes `500` queries per day with the following distribution:
- `60%` require `1` tool call (`2` LLM calls, `900` total input + `100` total output tokens per query)
- `30%` require `2` tool calls (`3` LLM calls, `1,800` total input + `150` total output tokens per query)
- `10%` hit the `max_iterations=4` safety cap (`4` LLM calls, `2,600` total input + `200` total output tokens per query)

How many total LLM calls occur across all `500` queries in one day? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1250`

#### Explanations:
- **1-tool queries (`60%` of `500` = `300`):** `300 × 2 = 600` LLM calls.
- **2-tool queries (`30%` of `500` = `150`):** `150 × 3 = 450` LLM calls.
- **Capped queries (`10%` of `500` = `50`):** `50 × 4 = 200` LLM calls.
- **Total daily LLM calls:** `600 + 450 + 200 = 1250`.

</details>

---

### 31. Question

Using the exact same `500`-query daily workload from Question 30, what is the combined total token volume (all input + output tokens) consumed by the agent in one day?

- [ ] **A.** `645,000` tokens
- [ ] **B.** `732,500` tokens
- [ ] **C.** `815,000` tokens
- [ ] **D.** `1,250,000` tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `645,000` omits the output tokens (`300×100 + 150×150 + 50×200 = 62,500`) or miscounts the capped queries.
- **Option B (Correct):**
  - 1-tool group (`300` queries): `300 × (900 + 100) = 300,000` tokens.
  - 2-tool group (`150` queries): `150 × (1,800 + 150) = 292,500` tokens.
  - Capped group (`50` queries): `50 × (2,600 + 200) = 140,000` tokens.
  - Total = `300,000 + 292,500 + 140,000 = 732,500` tokens.
- **Option C (Incorrect):** `815,000` overcounts token volume.
- **Option D (Incorrect):** `1,250,000` uses `1,000` tokens per LLM call instead of per-query totals.

</details>

---

### 32. Question

A developer adds one extra tool with a `40`-token docstring to `tools`, increasing the static `{tools}` section of the ReAct prompt from `400` to `440` base tokens. Consider a workload of `10,000` `2`-tool runs (`3` LLM calls per run). Select every accurate impact of adding those `40` tokens to `{tools}`.

- [ ] **A.** Every individual LLM call receives `40` additional input tokens.
- [ ] **B.** Each `2`-tool run (`3` LLM calls) receives `120` additional input tokens (`3 × 40`).
- [ ] **C.** Across `10,000` runs, total input tokens increase by `1,200,000` tokens (`10,000 × 120`).
- [ ] **D.** Across `10,000` runs, total input tokens increase by only `40,000` tokens because `{tools}` is sent only on Call 1.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `PromptTemplate` formats `{tools}` into the prompt on every single turn of the ReAct loop.
- **Option B (Correct):** Across `3` LLM calls in a `2`-tool run, the extra `40` tokens are sent `3` times = `120` tokens per run.
- **Option C (Correct):** `10,000 × 120 = 1,200,000` additional input tokens across the workload.
- **Option D (Incorrect):** `{tools}` is re-sent on every LLM call in the loop, not just Call 1.

</details>

---

### 33. Question

Suppose each LLM reasoning call takes `0.6` seconds and each external tool call takes `0.4` seconds. A `3`-tool query executes sequentially (`4` LLM calls + `3` tool calls). If `2` parsing-error retries also occur (`0.6`s per retry LLM call, with zero tool execution on retries), what are the clean-run latency and the `2`-retry-run latency?

- [ ] **A.** `3.0`s clean; `4.2`s with 2 retries
- [ ] **B.** `3.6`s clean; `4.8`s with 2 retries
- [ ] **C.** `4.2`s clean; `5.4`s with 2 retries
- [ ] **D.** `2.4`s clean; `3.6`s with 2 retries

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3.0`s counts only 3 LLM calls instead of 4 (`3` actions + `1` final answer).
- **Option B (Correct):** Clean run = `(4 × 0.6) + (3 × 0.4) = 2.4 + 1.2 = 3.6` seconds. Adding `2` parsing retries adds `2 × 0.6 = 1.2` seconds -> `3.6 + 1.2 = 4.8` seconds.
- **Option C (Incorrect):** `4.2`s counts an extra LLM call on the clean run.
- **Option D (Incorrect):** `2.4`s omits the `3 × 0.4 = 1.2`s tool execution time.

</details>

---

### 34. Question

On a `1`-tool query, the LLM makes a formatting mistake on Call 1 (`400` input + `40` output tokens), and `AgentExecutor` is configured in two ways:
- **Config A (`handle_parsing_errors=True`):** Recovers in-loop with `1` retry call (`700` tokens total) before proceeding cleanly.
- **Config B (`handle_parsing_errors=False`):** Crashes immediately with `OutputParserException`, forcing the client app to restart the entire query from scratch (`2` LLM calls totaling `1,300` tokens).

How many tokens are saved on this query by enabling `handle_parsing_errors=True` instead of restarting from scratch?

- [ ] **A.** `400` tokens saved
- [ ] **B.** `600` tokens saved
- [ ] **C.** `700` tokens saved
- [ ] **D.** `1,300` tokens saved

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `400` is only the input token size of Call 1.
- **Option B (Correct):** Restarting from scratch spends `1,300` extra tokens versus `700` tokens for an in-loop recovery retry, saving `1,300 - 700 = 600` tokens (and avoiding a crashed user session).
- **Option C (Incorrect):** `700` is Config A's retry cost, not the difference.
- **Option D (Incorrect):** `1,300` is Config B's restart cost without subtracting Config A's `700` tokens.

</details>

---

### 35. Question

A ReAct prompt has `base = 380` input tokens. After each completed tool call, `{agent_scratchpad}` grows by `95` tokens. An agent executes `3` sequential tool calls (`4` LLM calls total), and each of the `4` LLM calls outputs `50` tokens.

What is the combined total number of tokens (all input tokens + all output tokens) consumed by this 4-call run? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2290`

#### Explanations:
- **Input tokens per call:**
  - Call 1: `380`
  - Call 2: `380 + 95 = 475`
  - Call 3: `475 + 95 = 570`
  - Call 4: `570 + 95 = 665`
  - Sum of input tokens = `380 + 475 + 570 + 665 = 2090`.
- **Total output tokens:** `4 calls × 50 = 200`.
- **Combined total tokens:** `2090 + 200 = 2290`.

</details>

---

### 36. Question

Trace these four calls to `calculate.invoke(...)` using the exact definition in Cell 1 of `Agentwithtools.ipynb`:

```python
@tool
def calculate(expression: str) -> str:
    """..."""
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error evaluating expression: {e}"
```

1. `calculate.invoke("15 * 0.2")`
2. `calculate.invoke("340 - 51")`
3. `calculate.invoke("80 * 0.15")`
4. `calculate.invoke("abs(-5)")`

What are the exact four return values in order?

- [ ] **A.** `'3.0'`, `'289'`, `'12.0'`, `'5'`
- [ ] **B.** `'3.0'`, `'289'`, `'12.0'`, `"Error evaluating expression: name 'abs' is not defined"`
- [ ] **C.** `'3'`, `'289.0'`, `'12'`, `'5'`
- [ ] **D.** `'3.0'`, `'289'`, `'12.0'`, `"Error evaluating expression: invalid syntax"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `{"__builtins__": {}}` empties all Python builtins inside `eval`, `abs` is not defined and raises `NameError`.
- **Option B (Correct):** Calls 1–3 return `'3.0'`, `'289'`, and `'12.0'`; Call 4 catches `NameError: name 'abs' is not defined` and returns `"Error evaluating expression: name 'abs' is not defined"`.
- **Option C (Incorrect):** `15 * 0.2` and `80 * 0.15` produce floats (`'3.0'`, `'12.0'`), `340 - 51` produces int `'289'`, and `abs(-5)` fails.
- **Option D (Incorrect):** `abs(-5)` is syntactically valid Python, so it raises `NameError`, not `SyntaxError`.

</details>

---

### 37. Question

Trace `search_faq.invoke(...)` from Cell 2 of `Agentwithtools.ipynb`:

```python
FAQ_DATABASE = {
    "refund policy": "Refunds are available within 30 days of purchase with a valid receipt.",
    "shipping time": "Standard shipping takes 5-7 business days; express shipping takes 1-2 business days.",
    "warranty": "All products include a 1-year limited warranty covering manufacturing defects.",
}

@tool
def search_faq(query: str) -> str:
    query_lower = query.lower()
    for topic, answer in FAQ_DATABASE.items():
        if topic in query_lower or any(word in query_lower for word in topic.split()):
            return answer
    return "No matching FAQ entry found for that topic."
```

Select every accurate `(input -> output)` trace for this exact function.

- [ ] **A.** `search_faq.invoke("warranty")` -> `"All products include a 1-year limited warranty covering manufacturing defects."`
- [ ] **B.** `search_faq.invoke("When does express shipping arrive?")` -> `"Standard shipping takes 5-7 business days; express shipping takes 1-2 business days."`
- [ ] **C.** `search_faq.invoke("pet policy")` -> `"Refunds are available within 30 days of purchase with a valid receipt."`
- [ ] **D.** `search_faq.invoke("cancel order")` -> `"Refunds are available within 30 days of purchase with a valid receipt."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `"warranty"` matches the third dictionary key directly.
- **Option B (Correct):** `"shipping"` from `"shipping time".split()` appears in `"when does express shipping arrive?"`, returning the shipping entry.
- **Option C (Correct):** `"policy"` from `"refund policy".split()` appears in `"pet policy"`, producing the same false-positive match observed in Cell 8.
- **Option D (Incorrect):** Neither `"cancel"` nor `"order"` matches any word in `"refund"`, `"policy"`, `"shipping"`, `"time"`, or `"warranty"`, so it returns `"No matching FAQ entry found for that topic."`.

</details>

---

### 38. Question

In Cell 8 of `Agentwithtools.ipynb`, the agent runs `"What is your pet adoption policy?"`. Inspect the recorded `intermediate_steps` sequence (0-indexed):
- Step `0`: `search_faq("pet adoption policy")`
- Step `1`: `search_faq("pet policy")`
- Step `2`: `search_faq("adoption")`

What are `(total_tool_calls, index_of_not_found_observation, total_llm_calls)`?

- [ ] **A.** `(3, 2, 4)`
- [ ] **B.** `(3, 3, 4)`
- [ ] **C.** `(2, 1, 3)`
- [ ] **D.** `(3, 0, 3)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `3` tool calls occurred; Step index `0` and Step index `1` returned the refund policy (due to `"policy"`), while Step index `2` (`"adoption"`) returned `"No matching FAQ entry found for that topic."`; and `3 + 1 = 4` total LLM calls executed.
- **Option B (Incorrect):** In 0-based indexing on a 3-element list, the third step has index `2`, not `3`.
- **Option C (Incorrect):** Three `search_faq` calls occurred in Cell 8, not two.
- **Option D (Incorrect):** Index `0` returned the refund policy, and `4` LLM calls ran (not `3`).

</details>

---

### 39. Question

Trace `order_status` from Pre-Read Step 2 on input `'  "ord-1042"  '`:

```python
ORDERS = {
    "ORD-1042": {"status": "Delivered", "days_ago": 3, "amount": 1499},
    "ORD-2077": {"status": "In transit", "days_ago": None, "amount": 899},
}

def order_status(order_id: str) -> str:
    order_id = order_id.strip().strip("'\"").upper()
    order = ORDERS.get(order_id)
    if order is None:
        return f"No order found with id {order_id}. Ask the customer to recheck it."
    if order["status"] == "Delivered":
        return f"Order {order_id}: Delivered {order['days_ago']} days ago. Amount: Rs {order['amount']}."
    return f"Order {order_id}: {order['status']}. Amount: Rs {order['amount']}."
```

What is `(returned_string, len(returned_string))`?

- [ ] **A.** `("Order ORD-1042: Delivered 3 days ago. Amount: Rs 1499.", 54)`
- [ ] **B.** `("Order ORD-1042: Delivered 3 days ago. Amount: Rs 1499.", 52)`
- [ ] **C.** `("Order ord-1042: Delivered 3 days ago. Amount: Rs 1499.", 54)`
- [ ] **D.** `("No order found with id ORD-1042. Ask the customer to recheck it.", 63)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.strip().strip("'\"").upper()` converts `'  "ord-1042"  '` to `"ORD-1042"`. Matching `ORDERS["ORD-1042"]` takes the `"Delivered"` branch, returning `"Order ORD-1042: Delivered 3 days ago. Amount: Rs 1499."`, which has exact length `54` characters.
- **Option B (Incorrect):** Counting every character including spaces and punctuation gives `54`, not `52`.
- **Option C (Incorrect):** `.upper()` converts `"ord-1042"` to `"ORD-1042"`.
- **Option D (Incorrect):** `"ORD-1042"` exists in `ORDERS`, so `order is None` is `False`.

</details>

---

### 40. Question

Compare how many distinct policy sentences are returned when querying `"Refund and shipping policy?"` against:
1. `faq_lookup` in `Pre-Read.md` Step 2 (`FAQ` keys `"refund"`, `"shipping"`, `"cancel"` using `hits = [text for key, text in FAQ.items() if key in q]`)
2. `search_faq` in `Notes.md` (`FAQ_DATABASE` keys `"refund policy"`, `"shipping time"`, `"warranty"` using `for topic, answer in FAQ_DATABASE.items(): if topic in query: return answer`)

How many policy sentences does each return?

- [ ] **A.** `faq_lookup` returns `2` policies; `search_faq` returns `1` policy (`"refund policy"`).
- [ ] **B.** `faq_lookup` returns `2` policies (refund and shipping); `search_faq` (`Notes.md`) returns `0` policies (`"No matching FAQ entry found for that topic."`) because neither `"refund policy"` nor `"shipping time"` appears as an exact contiguous substring in `"refund and shipping policy?"`.
- [ ] **C.** Both return `2` policies.
- [ ] **D.** `faq_lookup` returns `1` policy; `search_faq` returns `2` policies.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In `"refund and shipping policy?"`, the contiguous substring `"refund policy"` is interrupted by `"and shipping"`. Neither `"refund policy"`, `"shipping time"`, nor `"warranty"` is a contiguous substring of `"refund and shipping policy?"`, so `Notes.md`'s `search_faq` returns `0` matched policies.
- **Option B (Correct):** `faq_lookup` checks single keywords `"refund"` and `"shipping"` (both present) and returns both policies (`2`), whereas `Notes.md`'s `if topic in query:` requires exact phrase `"refund policy"` or `"shipping time"` and finds `0` matches.
- **Option C (Incorrect):** `Notes.md`'s `if topic in query:` exits with the not-found message.
- **Option D (Incorrect):** `faq_lookup` finds `2` hits, not `1`.

</details>

---

### 41. Question

Run the fixed CSV Analyst tools from Pre-Read Section 3e on this 5-row `sales.csv` DataFrame:

```python
df = pd.DataFrame({
    "region": ["North", "North", "South", "South", "East"],
    "product": ["A", "B", "A", "B", "A"],
    "units": [10, 20, 5, 15, 10],
    "revenue": [1000, 2000, 500, 1000, 800],
})
```

Select every exact return string produced by `revenue_by_region` and `column_average`.

- [ ] **A.** `revenue_by_region.invoke("all")` returns `"North: 3,000; South: 1,500; East: 800"`.
- [ ] **B.** `column_average.invoke("units")` returns `"Average units: 12.00"`.
- [ ] **C.** `column_average.invoke("revenue")` returns `"Average revenue: 1,060.00"`.
- [ ] **D.** `column_average.invoke("product")` returns `"Average product: 0.00"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `North` = `1000 + 2000 = 3,000`; `South` = `500 + 1000 = 1,500`; `East` = `800`. Sorted descending: `"North: 3,000; South: 1,500; East: 800"`.
- **Option B (Correct):** Sum of `units` = `10 + 20 + 5 + 15 + 10 = 60`; `60 / 5 = 12.00`.
- **Option C (Correct):** Sum of `revenue` = `1000 + 2000 + 500 + 1000 + 800 = 5300`; `5300 / 5 = 1,060.00`.
- **Option D (Incorrect):** `"product"` is not in `NUMERIC = ("units", "revenue")`, so it returns `"'product' is not a numeric column. Valid inputs: units, revenue."`.

</details>

---

### 42. Question

Suppose a student completes Cell 10 of `Agentwithtools.ipynb` WITHOUT sanitizing `order_id`:

```python
ORDER_STATUS_DB = {
    "A1001": "Shipped, arriving in 2 days",
    "A1002": "Processing",
    "A1003": "Delivered on March 3rd",
}

@tool
def check_order_status(order_id: str) -> str:
    """Look up order status by ID."""
    return ORDER_STATUS_DB.get(order_id, "Not found")
```

An agent calls `check_order_status.invoke(x)` for each `x` in `["A1001", "a1002", "'A1003'", "A1002"]`. How many of the `4` calls return `"Not found"`?

- [ ] **A.** `0`
- [ ] **B.** `1`
- [ ] **C.** `2`
- [ ] **D.** `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `"a1002"` and `"'A1003'"` do not match exact keys `"A1002"` and `"A1003"`.
- **Option B (Incorrect):** Two inputs fail, not one.
- **Option C (Correct):** `"A1001"` matches (`"Shipped..."`), `"a1002"` fails due to lowercase (`"Not found"`), `"'A1003'"` fails due to surrounding single quotes (`"Not found"`), and `"A1002"` matches (`"Processing"`). Thus `2` of the `4` calls return `"Not found"`.
- **Option D (Incorrect):** Both `"A1001"` and `"A1002"` match cleanly.

</details>

---

### 43. Question

In Pre-Read Step 6, `result["intermediate_steps"]` is inspected after running `"My order ORD-1042 came damaged. Can I still get a refund?"`. Using 0-based indexing on `result["intermediate_steps"]`, what are `(action.tool, action.tool_input)` at index `0` and index `1`?

- [ ] **A.** Index `0`: `("get_order_status", "ORD-1042")`; Index `1`: `("search_faq", "refund")`
- [ ] **B.** Index `0`: `("search_faq", "refund")`; Index `1`: `("get_order_status", "ORD-1042")`
- [ ] **C.** Index `0`: `("get_order_status", "ORD-1042")`; Index `1`: `("Final Answer", "Yes...")`
- [ ] **D.** Index `0`: `("calculate", "7 - 3")`; Index `1`: `("get_order_status", "ORD-1042")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Step 6 trace first runs `Action: get_order_status` with `Action Input: ORD-1042` (index `0`), then runs `Action: search_faq` with `Action Input: refund` (index `1`).
- **Option B (Incorrect):** That reverses the order in the Step 6 trace.
- **Option C (Incorrect):** `Final Answer` is never stored inside `intermediate_steps`.
- **Option D (Incorrect):** No `calculate` tool exists in the Step 3–6 helpdesk agent.

</details>

---

### 44. Question

In Cell 6 of `Agentwithtools.ipynb`, `calculate.invoke("150 * 0.20")` returns `'30.0'`, and the agent writes `"20% of your $150 order is $30.00."` in `response["output"]`. What is `len(calculate.invoke("150 * 0.20"))`, and why does it differ from `'30.00'`?

- [ ] **A.** Length is `4` (`'30.0'`), because `str(150 * 0.20)` uses Python's default float string representation rather than 2-decimal currency formatting (`:.2f`), which the LLM added when writing the `Final Answer`.
- [ ] **B.** Length is `5` (`'30.00'`), because `calculate` formats every result with `:.2f`.
- [ ] **C.** Length is `2` (`'30'`), because `eval` returns an integer.
- [ ] **D.** Length is `6` (`'$30.00'`), because `calculate` prepends a dollar sign.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `150 * 0.20` evaluates to `30.0`, `str(30.0)` is `'30.0'` (`len == 4`), and the LLM later formatted `$30.00` in natural language for the `Final Answer`.
- **Option B (Incorrect):** Unlike `column_average` in `Pre-Read.md` (`:,.2f`), `calculate` uses plain `str(result)`.
- **Option C (Incorrect):** `150 * 0.20` is a float (`30.0`), not an integer (`30`).
- **Option D (Incorrect):** `calculate` never adds `$`.

</details>

---

### 45. Question

Suppose you pass a 5-query test list `["refund", "shipping", "warranty", "pet policy", "adoption"]` through `search_faq.invoke(q)` using the exact implementation in Cell 2 of `Agentwithtools.ipynb`:

```python
for topic, answer in FAQ_DATABASE.items():
    if topic in query_lower or any(word in query_lower for word in topic.split()):
        return answer
return "No matching FAQ entry found for that topic."
```

How many of the `5` queries return a policy entry from `FAQ_DATABASE` (i.e., do NOT return `"No matching FAQ entry found for that topic."`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- `"refund"` -> matches `"refund policy"` (1)
- `"shipping"` -> matches `"shipping time"` (2)
- `"warranty"` -> matches `"warranty"` (3)
- `"pet policy"` -> matches `"refund policy"` via the word `"policy"` in `"refund policy".split()` (4)
- `"adoption"` -> matches none -> returns `"No matching FAQ entry found for that topic."`
- Total returning an `FAQ_DATABASE` entry = `4`.

</details>

---

### 46. Question

Trace the execution of the `"Before (broken)"` CSV Analyst code in Pre-Read Section 3e line by line:

```python
1. df = pd.read_csv("sales.csv")
2. @tool
3. def tool1(x: str) -> str: ...
4. @tool
5. def tool2(x: str) -> str: ...
6. llm = ChatOpenAI(model=MODEL_ID, base_url=BASE_URL, api_key=API_KEY, temperature=0.9)
7. prompt = PromptTemplate.from_template("Answer the question about the sales data.\n\nQuestion: {input}\n{agent_scratchpad}")
8. agent = create_react_agent(llm, [tool1, tool2], prompt)
9. executor = AgentExecutor(agent=agent, tools=[tool1, tool2])
10. executor.invoke({"input": "Which region earns the most, and what is the average units sold?"})
```

Assuming `sales.csv` exists and `llm` initializes cleanly, which exact line fails first, and how many `AgentExecutor` iterations run before that failure?

- [ ] **A.** Line `8` (`create_react_agent`) fails first with `ValueError` due to missing `{tools}` and `{tool_names}`; `0` iterations run.
- [ ] **B.** Line `10` (`executor.invoke`) fails first after `1` iteration with `KeyError`.
- [ ] **C.** Line `7` (`PromptTemplate.from_template`) fails first with `SyntaxError`; `0` iterations run.
- [ ] **D.** Line `10` runs `15` iterations and stops with `"Agent stopped due to iteration limit or time limit."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section 3e Problem 1 states: "The prompt has no `{tools}` or `{tool_names}`, so `create_react_agent` raises a `ValueError` before anything runs." Thus Line `8` fails immediately with `0` loop iterations executed.
- **Option B (Incorrect):** Execution never reaches `AgentExecutor` (Line `9`) or `.invoke()` (Line `10`).
- **Option C (Incorrect):** `PromptTemplate.from_template` accepts any valid `{var}` placeholders without raising `SyntaxError`.
- **Option D (Incorrect):** Line `10` is never reached.

</details>

---

### 47. Question

Trace `calculate.invoke(...)` from Cell 1 of `Agentwithtools.ipynb` on four expressions:
1. `"10 + 5 * 2"`
2. `"(10 + 5) * 2"`
3. `"$10 + 5"`
4. `"__import__('math').sqrt(16)"`

Select every exact return value below.

- [ ] **A.** `"10 + 5 * 2"` returns `'20'`.
- [ ] **B.** `"(10 + 5) * 2"` returns `'30'`.
- [ ] **C.** `"$10 + 5"` returns an error string starting with `"Error evaluating expression:"` because `$` causes `SyntaxError`.
- [ ] **D.** `"__import__('math').sqrt(16)"` returns `'4.0'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `10 + (5 * 2) = 20` -> `'20'`.
- **Option B (Correct):** `(10 + 5) * 2 = 30` -> `'30'`.
- **Option C (Correct):** `$` is invalid Python syntax in `eval`, caught by `except Exception as e:`.
- **Option D (Incorrect):** Because `eval(expression, {"__builtins__": {}}, {})` clears `__builtins__`, `__import__` is undefined and raises `NameError`, returning `"Error evaluating expression: name '__import__' is not defined"`.

</details>

---

### 48. Question

In Pre-Read Exercise 2, suppose `{agent_scratchpad}` is added to `prompt` so `create_react_agent` succeeds, leaving `executor = AgentExecutor(agent=agent, tools=tools, max_iterations=1, return_intermediate_steps=True)`. You then run:

```python
result = executor.invoke({"input": "Is ORD-2077 delivered, and what is the shipping time?"})
```

Assuming the LLM begins by calling `get_order_status("ORD-2077")`, what is `len(result["intermediate_steps"])` when `executor` halts, and why?

- [ ] **A.** `0`, because `max_iterations=1` aborts before any tool runs.
- [ ] **B.** `1`, because `get_order_status` completes in Iteration 1, and then `max_iterations=1` stops the run before `search_faq` or `Final Answer` can execute.
- [ ] **C.** `2`, because both tools finish in Iteration 1.
- [ ] **D.** `15`, because `AgentExecutor` overrides `max_iterations=1` for two-part questions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `max_iterations=1` permits 1 tool-action iteration (`get_order_status`), so `intermediate_steps` has length `1`.
- **Option B (Correct):** Iteration 1 executes `get_order_status("ORD-2077")` and records `(action, observation)` in `intermediate_steps` (length `1`). Hitting `max_iterations=1`, the executor immediately halts with `"Agent stopped due to iteration limit or time limit."`
- **Option C (Incorrect):** Classic ReAct executes one tool action per iteration, so 2 tools cannot both run under `max_iterations=1`.
- **Option D (Incorrect):** Explicit `max_iterations=1` is never overridden to `15`.

</details>

---

### 49. Question

Trace the 3 sequential `.invoke(...)` calls at the bottom of Cell 10 in `Agentwithtools.ipynb` (once `check_order_status` is properly implemented and `helpdesk_executor` has `max_iterations=5`):
1. `"What's the status of order A1002?"`
2. `"What's your shipping time policy?"`
3. `"My order A1001 cost $80 -- what's 15% of that as a potential restocking fee, and is it shipped yet?"`

Assuming each query takes the minimum clean ReAct steps without retries or skipped tools, what are `(total_tool_calls, total_llm_calls)` across all 3 `helpdesk_executor.invoke(...)` calls combined?

- [ ] **A.** `(3, 6)`
- [ ] **B.** `(4, 7)`
- [ ] **C.** `(4, 4)`
- [ ] **D.** `(5, 8)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Query 3 requires 2 tools (`calculate` and `check_order_status`), so total tools = `1 + 1 + 2 = 4`, not `3`.
- **Option B (Correct):**
  - Call 1 (`A1002` status): `1` tool call (`check_order_status`), `2` LLM calls.
  - Call 2 (shipping policy): `1` tool call (`search_faq`), `2` LLM calls.
  - Call 3 (`15%` of `$80` + `A1001` shipped?): `2` tool calls (`calculate`, `check_order_status`), `3` LLM calls.
  - Totals = `1 + 1 + 2 = 4` tool calls, and `2 + 2 + 3 = 7` LLM calls.
- **Option C (Incorrect):** Each query also requires a final-answer LLM call after its tool observations (`+1` per `invoke`).
- **Option D (Incorrect):** No query here requires 3 tools.

</details>

---

### 50. Question

Audit the exact configuration counts in `Agentwithtools.ipynb` Cells 4 and 9 (`llm`, `tools`, `agent_executor`, `safe_agent_executor`). Select every true quantitative statement.

- [ ] **A.** `len(tools)` equals `2` (`[calculate, search_faq]`).
- [ ] **B.** `safe_agent_executor` in Cell 9 explicitly sets `3` protective/recovery settings (`max_iterations=4`, `max_execution_time=30`, `handle_parsing_errors=True`) in addition to `agent`, `tools`, and `verbose=True`.
- [ ] **C.** `ChatGroq` in Cell 4 sets `temperature=0.0`, and `FAQ_DATABASE` in Cell 2 contains `3` policy keys.
- [ ] **D.** `safe_agent_executor` sets `max_iterations=15` and `return_intermediate_steps=True`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 4 defines `tools = [calculate, search_faq]` (`len == 2`).
- **Option B (Correct):** Cell 9 passes `agent=agent, tools=tools, verbose=True, max_iterations=4, max_execution_time=30, handle_parsing_errors=True`.
- **Option C (Correct):** Cell 4 sets `temperature=0.0` on `ChatGroq(model="qwen/qwen3.8-27b", temperature=0.0)`, and Cell 2's `FAQ_DATABASE` has `3` keys (`"refund policy"`, `"shipping time"`, `"warranty"`).
- **Option D (Incorrect):** Cell 9 sets `max_iterations=4` (not `15`) and does not pass `return_intermediate_steps=True`.

</details>

---
