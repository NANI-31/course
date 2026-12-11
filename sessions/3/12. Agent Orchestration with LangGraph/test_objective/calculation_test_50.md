# Topic 32 Calculation & Execution-Tracing Test — Agent Orchestration with LangGraph (50 Questions)

### 1. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 7 (`branching_builder`), the graph registers `classify`, `respond_refund`, `respond_technical`, and `respond_general`, wires `set_entry_point("classify")`, adds conditional edges from `classify` to the 3 response nodes, and adds 3 fixed edges from the response nodes to `END`.

How many total nodes are executed during a single `branching_graph.invoke(initial_state)` call regardless of which valid category is returned? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2`

#### Explanations:
Regardless of whether the LLM outputs `REFUND`, `TECHNICAL`, or `GENERAL`, every path runs:
1. `classify` (entry node)
2. Exactly one of `respond_refund`, `respond_technical`, or `respond_general`
Then it exits to `END`. Total worker node executions = **2**.

</details>

---

### 2. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 10 (`retry_graph`), `classify_with_tracking` sets `"attempts": state["attempts"] + 1`, and `route_after_classification` retries while `state["attempts"] < 3`.

If a request is initialized with `"attempts": 0` and the LLM returns `"UNKNOWN"` on every call, how many times is `llm.invoke()` called before `give_up` runs?

- [ ] **A.** 2 times
- [ ] **B.** 3 times
- [ ] **C.** 4 times
- [ ] **D.** 5 times

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** After 2 calls, `attempts == 2`, and `2 < 3` is still `True`, so it retries a 3rd time.
- **Option B (Correct):** Call 1 sets `attempts=1` (`1 < 3` → retry); Call 2 sets `attempts=2` (`2 < 3` → retry); Call 3 sets `attempts=3` (`3 < 3` is `False` → `give_up`). Total = 3 `llm.invoke()` calls.
- **Option C (Incorrect):** `attempts < 3` (strict inequality) stops at 3, not 4.
- **Option D (Incorrect):** Only 3 calls occur before routing to `give_up`.

</details>

---

### 3. Question

In `Pre-Read.md` Section 3e (`InvoiceState`), `MAX_ATTEMPTS = 2`. Suppose an `"unreadable scan"` invoice enters the fixed graph with `attempts = 0`, fails `validate` on every try, and exits via `manual_review` → `END`.

How many times does `validate` execute on this single `invoke()` call?

- [ ] **A.** 1 time
- [ ] **B.** 2 times
- [ ] **C.** 3 times
- [ ] **D.** 4 times

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** After `validate` runs the first time, `attempts == 1 < 2`, so it retries `extract` → `validate`.
- **Option B (Correct):** Attempt 1 runs `extract` (`attempts=1`) → `validate` (`valid=False` → retry). Attempt 2 runs `extract` (`attempts=2`) → `validate` (`valid=False`, `2 >= 2` → `give_up` → `manual_review`). Thus `validate` runs 2 times.
- **Option C (Incorrect):** `MAX_ATTEMPTS = 2` caps extraction/validation pairs at 2.
- **Option D (Incorrect):** Only 2 pairs execute before `manual_review`.

</details>

---

### 4. Question

In `Pre-Read.md` Exercise 4, a `StateGraph` defines `log: Annotated[list, operator.add]`, starting with `{"log": ["init"]}`. Five sequential nodes (`n1` through `n5`) execute, where `n1` returns `{"log": ["a"]}`, `n2` returns `{"log": ["b", "c"]}`, `n3` returns `{"log": []}`, `n4` returns `{"log": ["d"]}`, and `n5` returns `{}` (no `"log"` key).

What is `len(result["log"])` after `invoke` completes? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Using `operator.add` list concatenation from `["init"]`:
- Initial: `["init"]` (length 1)
- `n1`: `+ ["a"]` → length 2
- `n2`: `+ ["b", "c"]` → length 4
- `n3`: `+ []` → length 4
- `n4`: `+ ["d"]` → length 5
- `n5`: `{}` (no change to `log`) → length **5**.

</details>

---

### 5. Question

Suppose a `StateGraph` uses a plain `list` key (WITHOUT `Annotated[list, operator.add]`): `tags: list`. Starting from `{"tags": ["s0", "s1"]}`, three sequential nodes execute:
- `a` returns `{"tags": ["a1", "a2", "a3"]}`
- `b` returns `{"tags": ["b1"]}`
- `c` returns `{}`

What is `result["tags"]` at `END`?

- [ ] **A.** `["s0", "s1", "a1", "a2", "a3", "b1"]`
- [ ] **B.** `["b1"]`
- [ ] **C.** `[]`
- [ ] **D.** `["s0", "s1"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Concatenation only happens with `Annotated[list, operator.add]`.
- **Option B (Correct):** Without a reducer, `a` replaces `["s0", "s1"]` with `["a1", "a2", "a3"]`, `b` replaces that with `["b1"]`, and `c` returns `{}` (leaving `tags` untouched), so `["b1"]` survives.
- **Option C (Incorrect):** `c` returning `{}` does not overwrite `tags` with `[]`.
- **Option D (Incorrect):** Both `a` and `b` overwrote the initial list.

</details>

---

### 6. Question

In `Pre-Read.md` Section 3c (`HelpdeskState`), `retrieve` takes 0 LLM tokens, `generate` uses 400 input tokens and 100 output tokens, and `check` uses 550 input tokens and 50 output tokens. `fallback` uses 0 LLM tokens.

If a query runs `retrieve` → `generate` → `check` (passes on attempt 1) → `END`, what is the total token count consumed?

- [ ] **A.** 500 tokens
- [ ] **B.** 600 tokens
- [ ] **C.** 1,100 tokens
- [ ] **D.** 2,200 tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 500 tokens is only `generate` (`400 + 100`), omitting `check`.
- **Option B (Incorrect):** 600 tokens is only `check` (`550 + 50`), omitting `generate`.
- **Option C (Correct):** Total tokens = `(400 + 100) + (550 + 50) = 500 + 600 = 1,100` tokens.
- **Option D (Incorrect):** 2,200 tokens corresponds to 2 full cycles, whereas this query passed on attempt 1.

</details>

---

### 7. Question

In `Notes.md`'s `retry_graph`, suppose `gpt-4o-mini` costs $0.15 per 1M input tokens and $0.60 per 1M output tokens. Each call to `classify_with_tracking` sends 200 input tokens and receives 5 output tokens.

What is the exact LLM cost of **20,000** `classify_with_tracking` calls?

- [ ] **A.** $0.66
- [ ] **B.** $0.60
- [ ] **C.** $0.06
- [ ] **D.** $1.26

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Input tokens = `20,000 × 200 = 4,000,000` (4M) → `4 × $0.15 = $0.60`. Output tokens = `20,000 × 5 = 100,000` (0.1M) → `0.1 × $0.60 = $0.06`. Total = `$0.60 + $0.06 = $0.66`.
- **Option B (Incorrect):** $0.60 ignores output token costs.
- **Option C (Incorrect):** $0.06 ignores input token costs.
- **Option D (Incorrect):** $1.26 doubles the input cost.

</details>

---

### 8. Question

Consider a linear `StateGraph` (`START -> n1 -> n2 -> n3 -> END`) compiled with `MemorySaver()` and invoked once with `config={"configurable": {"thread_id": "t1"}}`.

How many checkpoint snapshots are recorded in `list(app.get_state_history(config))` after that single `invoke()` finishes? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Verified in LangGraph 1.2.16:
- Step `-1`: initial input state (`next=('__start__',)`)
- Step `0`: after `__start__` (`next=('n1',)`)
- Step `1`: after `n1` (`next=('n2',)`)
- Step `2`: after `n2` (`next=('n3',)`)
- Step `3`: after `n3` (`next=()`, terminal state)
Total checkpoints in `get_state_history` = **5** (for an `N`-node linear chain, 1 turn creates `N + 2` checkpoints).

</details>

---

### 9. Question

A 3-node linear graph (`START -> n1 -> n2 -> n3 -> END`) is compiled with `checkpointer=MemorySaver()` and `interrupt_before=["n2"]`. You run Turn 1: `app.invoke(init_state, config=cfg)` (which pauses before `n2`), and then resume with `app.invoke(None, config=cfg)`.

How many node functions run before the interrupt, and how many node functions run during the `invoke(None, ...)` resume call?

- [ ] **A.** 1 node before interrupt; 2 nodes on resume
- [ ] **B.** 2 nodes before interrupt; 1 node on resume
- [ ] **C.** 0 nodes before interrupt; 3 nodes on resume
- [ ] **D.** 1 node before interrupt; 3 nodes on resume

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `interrupt_before=["n2"]` allows `n1` to run (1 node), pauses right before `n2` (`get_state(cfg).next == ('n2',)`), and then `invoke(None, config=cfg)` resumes from the checkpoint to execute `n2` and `n3` (2 nodes) before reaching `END`.
- **Option B (Incorrect):** Pausing before `n2` means `n2` has not run yet.
- **Option C (Incorrect):** `n1` executes before reaching `n2`.
- **Option D (Incorrect):** `n1` is not re-run on `invoke(None, config=cfg)`.

</details>

---

### 10. Question

Compare `interrupt_before=["n2"]` vs `interrupt_after=["n1"]` on the same 3-node linear graph (`START -> n1 -> n2 -> n3 -> END`) with `MemorySaver()`. Which statements are TRUE? (Choose all that apply)

- [ ] **A.** Both configurations pause after `n1` completes and report `get_state(cfg).next == ('n2',)`
- [ ] **B.** Both configurations record 3 checkpoints at the pause point (`steps -1, 0, 1`)
- [ ] **C.** Both configurations complete `n2` and `n3` when resumed with `app.invoke(None, config=cfg)`
- [ ] **D.** `interrupt_after=["n1"]` skips `n2` on resume and jumps straight to `n3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Verified in LangGraph 1.2.16: in a linear `n1 -> n2` transition, pausing right after `n1` and pausing right before `n2` stop at the exact same boundary with `next == ('n2',)`.
- **Option B (Correct):** At the pause point, `len(list(get_state_history(cfg)))` is 3 in both cases.
- **Option C (Correct):** Resuming with `None` runs `n2` then `n3` to `END` in both cases (reaching 5 total checkpoints).
- **Option D (Incorrect):** Resuming continues cleanly at `next` (`'n2'`), never skipping `n2`.

</details>

---

### 11. Question

In `Pre-Read.md` Exercise 2 (`QuizState`), `write_question` sets `question = f"What is {state['topic']}?"` and `review` checks `len(state["question"]) > 40`. What is the minimum `len(state["topic"])` required for `review` to set `ok = True` on the very first attempt? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `32`

#### Explanations:
The template string `"What is " + topic + "?"` has fixed prefix `"What is "` (length 8) + suffix `"?"` (length 1) = **9** fixed characters.
To satisfy `len(question) > 40`, we need `len(question) >= 41`:
`9 + len(topic) >= 41` → `len(topic) >= 32`.
Verify: when `len(topic) == 31`, `len(question) == 40` (`40 > 40` is `False`). When `len(topic) == 32`, `len(question) == 41` (`41 > 40` is `True`).

</details>

---

### 12. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 11 (`lab_builder`), you extend `retry_builder` with `VALID_CATEGORIES_V2 = {"REFUND", "TECHNICAL", "GENERAL", "URGENT"}` and `respond_urgent`. Counting `START` and `END` transitions, how many total `add_node` calls and how many total `add_edge` (fixed, non-conditional) calls are needed for `lab_builder` if `set_entry_point("classify")` is used?

- [ ] **A.** 6 `add_node` calls and 5 `add_edge` calls (`respond_refund`, `respond_technical`, `respond_general`, `respond_urgent`, `give_up` → `END`)
- [ ] **B.** 5 `add_node` calls and 4 `add_edge` calls
- [ ] **C.** 6 `add_node` calls and 6 `add_edge` calls
- [ ] **D.** 7 `add_node` calls and 5 `add_edge` calls

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `lab_builder` registers 6 nodes (`classify`, `respond_refund`, `respond_technical`, `respond_general`, `respond_urgent`, `give_up`), uses `set_entry_point("classify")` for entry, uses 1 `add_conditional_edges` out of `classify` (with 6 path-map entries), and adds 5 fixed `add_edge(..., END)` calls for the 5 terminal nodes.
- **Option B (Incorrect):** 5 nodes and 4 `END` edges describes Cell 10 before adding `respond_urgent`.
- **Option C (Incorrect):** With `set_entry_point("classify")`, `classify` has conditional outgoing edges rather than a fixed `add_edge`.
- **Option D (Incorrect):** There are 6 worker nodes, not 7.

</details>

---

### 13. Question

Suppose a retry loop in LangGraph has a single self-looping node `step` (`START -> step`, `step -> step` while `attempts < K`, else `step -> END`), initialized with `attempts = 0` and incremented by `+1` per run of `step`.

If `K = 6`, what is the **minimum** `recursion_limit` integer that allows `app.invoke({"attempts": 0}, config={"recursion_limit": L})` to finish without `GraphRecursionError`?

- [ ] **A.** 5
- [ ] **B.** 6
- [ ] **C.** 7
- [ ] **D.** 8

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 5 is less than the 6 iterations of `step`.
- **Option B (Incorrect):** Just as `K = 3` requires `recursion_limit >= 4` (verified in LangGraph 1.2.16 where `recursion_limit = K` fails right after the `K`-th loop execution), `K = 6` fails at `recursion_limit = 6`.
- **Option C (Correct):** `step` runs `K = 6` times plus the `__start__` transition superstep, requiring `L = K + 1 = 7` as the minimum `recursion_limit`.
- **Option D (Incorrect):** 8 works, but it is not the minimum (`7` already succeeds).

</details>

---

### 14. Question

A `StateGraph` node `enrich` runs inside a loop that executes 4 times. Each time `enrich` runs, it returns:

```python
{"scores": [state["attempts"] * 10], "attempts": state["attempts"] + 1}
```

where `scores: Annotated[list, operator.add]` starts as `[]` and `attempts: int` starts as `0`.

After 4 executions of `enrich`, what is `sum(result["scores"])`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `60`

#### Explanations:
Trace each of the 4 executions of `enrich`:
- Run 1 (`attempts` in = `0`): appends `[0]`, updates `attempts` to `1`.
- Run 2 (`attempts` in = `1`): appends `[10]`, updates `attempts` to `2`.
- Run 3 (`attempts` in = `2`): appends `[20]`, updates `attempts` to `3`.
- Run 4 (`attempts` in = `3`): appends `[30]`, updates `attempts` to `4`.
`result["scores"]` = `[0, 10, 20, 30]`, and `sum([0, 10, 20, 30])` = **60**.

</details>

---

### 15. Question

In `Pre-Read.md` Section 3c (`HelpdeskState`), `MAX_ATTEMPTS = 3`. What are the exact node execution counts on each of the three End-State Standard test paths (Line 8: happy, retry-then-pass on attempt 2, retries exhausted)?

- [ ] **A.** Happy: 3 nodes; Retry-then-pass (attempt 2): 5 nodes; Retries exhausted: 8 nodes
- [ ] **B.** Happy: 2 nodes; Retry-then-pass (attempt 2): 4 nodes; Retries exhausted: 7 nodes
- [ ] **C.** Happy: 3 nodes; Retry-then-pass (attempt 2): 6 nodes; Retries exhausted: 9 nodes
- [ ] **D.** Happy: 4 nodes; Retry-then-pass (attempt 2): 5 nodes; Retries exhausted: 7 nodes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Happy (pass on attempt 1): `retrieve` → `generate` → `check` → `END` = **3** node executions.
  - Retry-then-pass (attempt 2): `retrieve` → `generate` → `check` → `generate` → `check` → `END` = **5** node executions.
  - Retries exhausted (3 attempts): `retrieve` → `generate` → `check` → `generate` → `check` → `generate` → `check` → `fallback` → `END` = **8** node executions.
- **Option B (Incorrect):** Undercounts by 1 on each path (missing `retrieve` or `fallback`).
- **Option C (Incorrect):** `retrieve` runs only once at the start, not on retries.
- **Option D (Incorrect):** Happy path does not execute `fallback` (3 nodes, not 4).

</details>

---

### 16. Question

A LangGraph classifier (`retry_graph`) handles 1,000 tickets/day. Suppose 82% succeed on attempt 1, 12% succeed on attempt 2, and 6% exhaust 3 attempts (`give_up`). What is the average number of `classify_with_tracking` executions per ticket?

- [ ] **A.** 1.18
- [ ] **B.** 1.24
- [ ] **C.** 1.30
- [ ] **D.** 1.42

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** 1.18 undercounts the 3rd-attempt tickets (`0.82×1 + 0.12×2 + 0.06×2 = 1.18`).
- **Option B (Correct):** Expected classifications per ticket = `(0.82 × 1) + (0.12 × 2) + (0.06 × 3) = 0.82 + 0.24 + 0.18 = 1.24`.
- **Option C (Incorrect):** 1.30 overestimates retry frequency.
- **Option D (Incorrect):** 1.42 overestimates retry frequency.

</details>

---

### 17. Question

Suppose a `StateGraph` has `State` keys:
- `a: int` (plain overwrite)
- `b: Annotated[list, operator.add]`
- `c: Optional[str]` (plain overwrite)

Initial input is `{"a": 1, "b": [10], "c": None}`. Node 1 returns `{"a": 2, "b": [20, 30]}`. Node 2 returns `{"c": "ok", "b": [40]}`.

Which values appear in the final state? (Choose all that apply)

- [ ] **A.** `final["a"] == 2`
- [ ] **B.** `final["b"] == [10, 20, 30, 40]`
- [ ] **C.** `final["c"] == "ok"`
- [ ] **D.** `len(final["b"]) == 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Node 1 sets `a = 2`, and Node 2 omits `"a"`, preserving `2`.
- **Option B (Correct):** `[10] + [20, 30] + [40]` yields `[10, 20, 30, 40]`.
- **Option C (Correct):** Node 2 overwrites `c` from `None` to `"ok"`.
- **Option D (Incorrect):** `len(final["b"])` is `4`, not `3`.

</details>

---

### 18. Question

In `Pre-Read.md` Section 3e (`InvoiceState`), `FAKE_LLM` has:
- `"clean invoice"` (succeeds attempt 1)
- `"messy invoice"` (succeeds attempt 2)
- `"unreadable scan"` (fails attempts 1 and 2 → `manual_review`)

If `extract` costs $0.002 per call and `validate`, `save`, and `manual_review` are pure Python ($0.000), what is the total cost of processing 500 clean invoices, 300 messy invoices, and 200 unreadable scans?

- [ ] **A.** $2.00
- [ ] **B.** $2.60
- [ ] **C.** $3.00
- [ ] **D.** $3.40

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** $2.00 corresponds to 1,000 `extract` calls (assuming 1 call per invoice without retries).
- **Option B (Incorrect):** $2.60 omits the retry on unreadable scans (`500×1 + 300×2 + 200×1 = 1,300` calls).
- **Option C (Correct):** Total `extract` calls = `(500 × 1) + (300 × 2) + (200 × 2) = 500 + 600 + 400 = 1,500` calls. Cost = `1,500 × $0.002 = $3.00`.
- **Option D (Incorrect):** $3.40 overcounts `extract` calls (1,700 calls).

</details>

---

### 19. Question

A 2-node linear `StateGraph` (`START -> a -> b -> END`) is compiled with `MemorySaver()` and invoked for **3** sequential turns on the **same** `thread_id="session_42"`.

How many total checkpoint entries exist in `list(app.get_state_history({"configurable": {"thread_id": "session_42"}}))` after Turn 3? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
For a 2-node linear graph (`a -> b -> END`), each `invoke()` turn appends **4** checkpoints (`step -1` input, `step 0` before `a`, `step 1` before `b`, `step 2` final).
Across 3 sequential turns on the same `thread_id`: `3 × 4 = 12` checkpoints.

</details>

---

### 20. Question

In `Pre-Read.md` Section 3c, suppose `HelpdeskState` has `MAX_ATTEMPTS = 4` instead of `3`. How many `check` executions occur when a query passes on attempt 4, and how many `check` executions occur when a query exhausts all 4 attempts and goes to `fallback`?

- [ ] **A.** 4 when passing on attempt 4; 4 when exhausting retries
- [ ] **B.** 4 when passing on attempt 4; 5 when exhausting retries
- [ ] **C.** 3 when passing on attempt 4; 4 when exhausting retries
- [ ] **D.** 5 when passing on attempt 4; 4 when exhausting retries

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Every `generate` execution is followed immediately by `check`, and `route_after_check` decides after the 4th `check` whether `"done"` (`grounded=True`) or `"give_up"` (`attempts >= 4`). So both paths run `check` exactly **4** times!
- **Option B (Incorrect):** `fallback` does not loop back to `check`.
- **Option C (Incorrect):** Passing on attempt 4 requires running `generate` and `check` 4 times.
- **Option D (Incorrect):** Passing on attempt 4 runs `check` 4 times, not 5.

</details>

---

### 21. Question

A customer-support LangGraph pipeline has:
- `classify`: 180 input tokens, 12 output tokens (runs 1–3 times, `MAX_ATTEMPTS = 3`)
- `respond_refund` / `respond_technical` / `respond_general` / `give_up`: 0 LLM tokens
- Input price: $0.15 per 1M tokens; Output price: $0.60 per 1M tokens

Out of 50,000 requests:
- 40,000 classify on attempt 1,
- 7,500 classify on attempt 2,
- 2,500 classify 3 times (either passing on attempt 3 or going to `give_up`).

Compute the total LLM call count and total dollar cost across all 50,000 requests.

- [ ] **A.** 62,500 calls and $2.1375
- [ ] **B.** 60,000 calls and $2.0520
- [ ] **C.** 62,500 calls and $1.6875
- [ ] **D.** 65,000 calls and $2.2230

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Total LLM calls = `(40,000 × 1) + (7,500 × 2) + (2,500 × 3) = 40,000 + 15,000 + 7,500 = 62,500` calls.
  - Input tokens = `62,500 × 180 = 11,250,000` (11.25M) → `11.25 × $0.15 = $1.6875`.
  - Output tokens = `62,500 × 12 = 750,000` (0.75M) → `0.75 × $0.60 = $0.4500`.
  - Total cost = `$1.6875 + $0.4500 = $2.1375`.
- **Option B (Incorrect):** 60,000 calls undercounts 3-attempt tickets as 2 attempts.
- **Option C (Incorrect):** $1.6875 omits the output token cost ($0.4500).
- **Option D (Incorrect):** 65,000 calls overcounts by 2,500 calls.

</details>

---

### 22. Question

Compare two `StateGraph` configurations for a 5-stage pipeline (`s1 -> s2 -> s3 -> s4 -> s5 -> END`) with `MemorySaver()`:
- Graph X has no interrupts and runs to completion in 1 `invoke()`.
- Graph Y has `interrupt_before=["s3", "s5"]`, so the operator calls `invoke(init, cfg)`, resumes with `invoke(None, cfg)`, and resumes once more with `invoke(None, cfg)`.

Which statements about execution counts and checkpoints are TRUE? (Choose all that apply)

- [ ] **A.** Both Graph X and Graph Y execute each of the 5 nodes (`s1`..`s5`) exactly once
- [ ] **B.** Graph Y executes 2 nodes (`s1`, `s2`) before the 1st pause, 2 nodes (`s3`, `s4`) on the 1st resume, and 1 node (`s5`) on the 2nd resume
- [ ] **C.** At completion, both Graph X and Graph Y record 7 total checkpoints (`5 + 2`), because `invoke(None, cfg)` resumes from the paused checkpoint without adding extra input checkpoints
- [ ] **D.** Graph Y re-runs `s1` and `s2` on every `invoke(None, cfg)` resume

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Interrupts pause and resume execution from checkpoints without re-executing completed nodes.
- **Option B (Correct):** `interrupt_before=["s3", "s5"]` pauses before `s3` (after `s1, s2`), then runs `s3, s4` and pauses before `s5`, then runs `s5` to `END`.
- **Option C (Correct):** Verified in LangGraph 1.2.16: Graph X records 7 checkpoints (`-1` through `5`), and Graph Y records 4 checkpoints at pause 1, 6 at pause 2, and 7 at completion—the same `N + 2 = 7` checkpoints because `invoke(None, cfg)` resumes without creating extra input snapshots.
- **Option D (Incorrect):** `invoke(None, cfg)` continues from the paused `next` node rather than restarting from `START`.

</details>

---

### 23. Question

Let's compare `AgentExecutor` vs `LangGraph` (`HelpdeskState` with `MAX_ATTEMPTS = 3`) across 1,000 difficult out-of-policy questions:
- In `AgentExecutor`, every out-of-policy question hits `max_iterations = 12` before crashing with an iteration-limit message; each iteration calls the LLM (650 input + 120 output tokens).
- In `LangGraph`, `retrieve` uses 0 LLM tokens, `generate` uses 400 input + 100 output tokens, `check` uses 500 input + 30 output tokens, and `fallback` uses 0 LLM tokens. Every out-of-policy question runs 3 `generate` + `check` cycles and exits cleanly via `fallback`.

How many **fewer** total tokens (input + output combined) does `LangGraph` use across all 1,000 questions compared to `AgentExecutor`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6150000`

#### Explanations:
Compute tokens per question:
- `AgentExecutor` per question: `12 × (650 + 120) = 12 × 770 = 9,240` tokens.
- `LangGraph` per question: `3 × ((400 + 100) + (500 + 30)) = 3 × (500 + 530) = 3 × 1,030 = 3,090` tokens.
- Savings per question: `9,240 − 3,090 = 6,150` tokens.
Across 1,000 questions: `1,000 × 6,150 = 6,150,000` fewer tokens.

</details>

---

### 24. Question

In `Pre-Read.md` Section 3c (`HelpdeskState`), suppose `MAX_ATTEMPTS = 3`, and we add a third condition: `retrieve` is only called once at `START`, while `generate` + `check` can loop up to 3 times. However, a developer modifies `route_after_check` to send failed checks back to `retrieve` instead of `generate` (`"retry": "retrieve"`), while `retrieve` does NOT touch `attempts` (`return {"context": ...}`).

If `check` returns `grounded = False` on all 3 attempts, compare the **node execution count** and **minimum `recursion_limit`** of the original (`"retry": "generate"`) vs modified (`"retry": "retrieve"`) graph:

- [ ] **A.** Original: 8 node executions, min `recursion_limit = 9`; Modified: 10 node executions, min `recursion_limit = 11`
- [ ] **B.** Original: 8 node executions, min `recursion_limit = 8`; Modified: 10 node executions, min `recursion_limit = 10`
- [ ] **C.** Original: 7 node executions, min `recursion_limit = 8`; Modified: 9 node executions, min `recursion_limit = 10`
- [ ] **D.** Original: 8 node executions, min `recursion_limit = 9`; Modified: 8 node executions, min `recursion_limit = 9`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Original: `retrieve` (1) + 3×(`generate` + `check`) (6) + `fallback` (1) = **8** node executions; with the `__start__` step, minimum `recursion_limit = 8 + 1 = 9`.
  - Modified (`"retry": "retrieve"`): 3×(`retrieve` + `generate` + `check`) (9) + `fallback` (1) = **10** node executions (since `retrieve` runs 2 extra times on retries 1 and 2); minimum `recursion_limit = 10 + 1 = 11`.
- **Option B (Incorrect):** Off by 1 on `recursion_limit` (forgetting the `__start__` superstep).
- **Option C (Incorrect):** Undercounts node executions by 1.
- **Option D (Incorrect):** Re-running `retrieve` on 2 retries adds 2 extra node executions.

</details>

---

### 25. Question

Consider a `StateGraph` with state:

```python
class MetricsState(TypedDict):
    steps: Annotated[list, operator.add]
    tokens: int
    attempts: int
```

Initial state: `{"steps": ["start"], "tokens": 0, "attempts": 0}`.
- `fetch` returns `{"steps": ["fetch"], "tokens": state["tokens"] + 120}`
- `classify` returns `{"steps": ["classify"], "tokens": state["tokens"] + 200, "attempts": state["attempts"] + 1}`
- `route` retries `classify` if `attempts < 2`, else moves to `respond`
- `respond` returns `{"steps": ["respond"], "tokens": state["tokens"] + 50}`

After `fetch` → `classify` (attempt 1) → `classify` (attempt 2) → `respond` → `END`, what are `final["steps"]`, `final["tokens"]`, and `final["attempts"]`?

- [ ] **A.** `len(steps) = 5`, `tokens = 570`, `attempts = 2`
- [ ] **B.** `len(steps) = 4`, `tokens = 570`, `attempts = 2`
- [ ] **C.** `len(steps) = 5`, `tokens = 370`, `attempts = 2`
- [ ] **D.** `len(steps) = 5`, `tokens = 570`, `attempts = 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - `steps`: `["start"] + ["fetch"] + ["classify"] + ["classify"] + ["respond"]` → length **5**.
  - `tokens`: `0 → +120 (120) → +200 (320) → +200 (520) → +50 (570)`.
  - `attempts`: `0 → +1 (1) → +1 (2)`.
- **Option B (Incorrect):** Misses `"start"` from the initial list.
- **Option C (Incorrect):** Only counts 1 execution of `classify` instead of 2.
- **Option D (Incorrect):** `classify` ran twice, so `attempts` is `2`.

</details>

---
### 26. Question

A support team runs `HelpdeskState` (`Pre-Read.md` Section 3c) with `MAX_ATTEMPTS = 3` on 10,000 customer queries:
- 60% pass `check` on attempt 1 (`retrieve` → `generate` → `check` → `END`)
- 25% pass `check` on attempt 2 (2 `generate` + 2 `check` runs)
- 15% fail all 3 attempts and go to `fallback` (3 `generate` + 3 `check` runs)

What is the total number of **worker node executions** (counting `retrieve`, `generate`, `check`, and `fallback`) across all 10,000 queries?

- [ ] **A.** 42,500
- [ ] **B.** 45,000
- [ ] **C.** 48,000
- [ ] **D.** 50,000

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - 6,000 queries × 3 nodes (`retrieve`, `generate`, `check`) = 18,000
  - 2,500 queries × 5 nodes (`retrieve`, 2×`generate`, 2×`check`) = 12,500
  - 1,500 queries × 8 nodes (`retrieve`, 3×`generate`, 3×`check`, `fallback`) = 12,000
  Total = `18,000 + 12,500 + 12,000 = 42,500` node executions.
- **Option B (Incorrect):** 45,000 overcounts the 2-attempt or 3-attempt groups.
- **Option C (Incorrect):** 48,000 assumes higher retry rates or extra `retrieve` executions.
- **Option D (Incorrect):** 50,000 assumes an average of 5 nodes per query across the entire dataset (actual average is 4.25).

</details>

---

### 27. Question

A 4-node linear `StateGraph` (`START -> a -> b -> c -> d -> END`) uses `MemorySaver()` with separate `thread_id`s: `"user_1"` runs 3 turns, `"user_2"` runs 2 turns, and `"user_3"` runs 1 turn.

How many checkpoints exist in `"user_1"`'s history, `"user_2"`'s history, and across all three threads combined?

- [ ] **A.** `"user_1"`: 18; `"user_2"`: 12; Combined: 36
- [ ] **B.** `"user_1"`: 15; `"user_2"`: 10; Combined: 30
- [ ] **C.** `"user_1"`: 12; `"user_2"`: 8; Combined: 24
- [ ] **D.** `"user_1"`: 18; `"user_2"`: 18; Combined: 54

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A 4-node linear graph generates `4 + 2 = 6` checkpoints per full turn (`step -1` through `step 4`). Therefore: `"user_1"` = `3 × 6 = 18`, `"user_2"` = `2 × 6 = 12`, `"user_3"` = `1 × 6 = 6`, combined = `18 + 12 + 6 = 36`.
- **Option B (Incorrect):** Uses `5` checkpoints per turn instead of `4 + 2 = 6`.
- **Option C (Incorrect):** Uses `4` checkpoints per turn instead of `6`.
- **Option D (Incorrect):** `thread_id` isolates histories per thread, so `"user_2"` does not inherit `"user_1"`'s checkpoints.

</details>

---

### 28. Question

In `Pre-Read.md` Section 3e (`InvoiceState`), compare two configurations over a batch of 2,000 messy invoices that **all** succeed on attempt 2 (attempt 1 fails validation, attempt 2 succeeds):
- Config A (`MAX_ATTEMPTS = 2`): `extract` runs twice (400 tokens/call) and `validate` runs twice (0 LLM tokens); saves on attempt 2.
- Config B (`MAX_ATTEMPTS = 1`): `extract` runs once (400 tokens/call) and `validate` runs once (0 LLM tokens); routes to `manual_review` at $0.25 human labor cost per invoice.

If LLM tokens cost $0.50 per 1M tokens, which statements accurately quantify the trade-off across all 2,000 messy invoices? (Choose all that apply)

- [ ] **A.** Config A consumes `1,600,000` total tokens (1.6M) and costs $0.80 in LLM fees with $0 manual review labor
- [ ] **B.** Config B consumes `800,000` total tokens (0.8M) and costs $0.40 in LLM fees plus $500.00 in manual review labor ($500.40 total)
- [ ] **C.** Adding the single retry (`MAX_ATTEMPTS = 2`) saves $499.60 across the 2,000 messy invoices
- [ ] **D.** Config B is cheaper overall because it halves the LLM token spend

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Config A runs `2,000 × 2 = 4,000` `extract` calls → `4,000 × 400 = 1,600,000` tokens → `1.6 × $0.50 = $0.80`, with zero manual reviews.
- **Option B (Correct):** Config B runs `2,000 × 1 = 2,000` `extract` calls → `800,000` tokens (`$0.40`) plus `2,000 × $0.25 = $500.00` manual review = `$500.40`.
- **Option C (Correct):** `$500.40 − $0.80 = $499.60` net savings from the retry loop.
- **Option D (Incorrect):** Halving a $0.80 LLM bill to $0.40 while triggering $500.00 in manual review labor is far more expensive.

</details>

---

### 29. Question

Look at this `StateGraph` with an approval interrupt inside a retry loop:

```python
class ReviewState(TypedDict):
    draft: str
    approved: bool
    attempts: int
    events: Annotated[list, operator.add]

def write(s: ReviewState) -> dict:
    return {"draft": f"v{s['attempts']+1}", "attempts": s["attempts"] + 1, "events": [f"write_{s['attempts']+1}"]}

def publish(s: ReviewState) -> dict:
    return {"events": ["published"]}

def route_review(s: ReviewState) -> str:
    if s["approved"]:
        return "ok"
    if s["attempts"] >= 2:
        return "stop"
    return "retry"
```

Wiring: `START -> write`, `write -> (route_review: {"ok": "publish", "retry": "write", "stop": END})`, `publish -> END`, compiled with `MemorySaver()` and `interrupt_after=["write"]`.
Suppose a human reviewer inspects after attempt 1 (leaves `approved=False`) and calls `invoke(None, cfg)`, then after attempt 2 calls `update_state(cfg, {"approved": True})` and `invoke(None, cfg)`.

How many total `write` executions, `publish` executions, and elements in `final["events"]` occur?

- [ ] **A.** 2 `write` executions, 1 `publish` execution, and `len(events) == 3` (`['write_1', 'write_2', 'published']`)
- [ ] **B.** 2 `write` executions, 0 `publish` executions, and `len(events) == 2`
- [ ] **C.** 3 `write` executions, 1 `publish` execution, and `len(events) == 4`
- [ ] **D.** 1 `write` execution, 1 `publish` execution, and `len(events) == 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Run 1 executes `write` (`draft="v1"`, `attempts=1`, `events=["write_1"]`) and pauses after `write`. Since `approved` is `False` and `attempts < 2`, `invoke(None, cfg)` takes `"retry"` back to `write`, which executes (`draft="v2"`, `attempts=2`, `events=["write_2"]`) and pauses after `write`. Updating `approved=True` and calling `invoke(None, cfg)` evaluates `if s["approved"]` first, routing `"ok"` → `publish` (`events=["published"]`) → `END`. Total: 2 `write`, 1 `publish`, 3 `events`.
- **Option B (Incorrect):** `route_review` checks `if s["approved"]` before `if s["attempts"] >= 2`, so `approved=True` routes to `publish` even at `attempts == 2`.
- **Option C (Incorrect):** Only 2 `write` executions occur.
- **Option D (Incorrect):** `approved` started as `False`, so attempt 1 retried before approval.

</details>

---

### 30. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 11 (`lab_builder`), suppose a single LLM call in `classify_with_tracking_v2` takes 180 ms, while all Python response nodes (`respond_refund`, `respond_technical`, `respond_general`, `respond_urgent`, `give_up`) take 5 ms each, and edge routing takes negligible (~0 ms) time.

On a day with 10,000 requests:
- 8,500 classify on attempt 1,
- 1,000 classify on attempt 2,
- 500 classify 3 times (ending at `respond_*` or `give_up`).

What is the total cumulative latency across all 10,000 requests (in seconds)?

- [ ] **A.** 2,160 seconds
- [ ] **B.** 2,210 seconds
- [ ] **C.** 1,850 seconds
- [ ] **D.** 2,520 seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2,160` seconds (`12,000 × 0.180`) forgets the 5 ms spent in the final response/`give_up` node (`10,000 × 0.005 = 50` s).
- **Option B (Correct):** Total `classify_with_tracking_v2` calls = `8,500×1 + 1,000×2 + 500×3 = 8,500 + 2,000 + 1,500 = 12,000` calls → `12,000 × 180 ms = 2,160,000 ms = 2,160 s`. Every single one of the 10,000 requests executes exactly 1 terminal node (`5 ms`) → `10,000 × 5 ms = 50,000 ms = 50 s`. Total = `2,160 + 50 = 2,210` seconds.
- **Option C (Incorrect):** `1,850` seconds ignores retries and terminal nodes (`10,000 × 0.185`).
- **Option D (Incorrect):** `2,520` seconds overcounts calls (`14,000 × 0.180`).

</details>

---

### 31. Question

A `StateGraph` loops through a 2-node retry cycle (`draft -> critique -> draft ...`) with `MAX_RETRIES = 5` (meaning `draft` runs up to 5 times and `critique` runs up to 5 times before routing `"give_up"` to `escalate -> END`).

Compare the worst-case node execution count and minimum `recursion_limit` integer required when:
- Variant 1: `escalate` is wired `escalate -> END`
- Variant 2: `escalate` is omitted and `"give_up"` maps directly to `END`

Which statements are TRUE? (Choose all that apply)

- [ ] **A.** Variant 1 executes `11` nodes (`5 × 2 + 1`) and requires minimum `recursion_limit = 12`
- [ ] **B.** Variant 2 executes `10` nodes (`5 × 2`) and requires minimum `recursion_limit = 11`
- [ ] **C.** Variant 1 executes `10` nodes and requires minimum `recursion_limit = 10`
- [ ] **D.** Setting `recursion_limit = 10` causes `GraphRecursionError` in both Variant 1 and Variant 2

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Variant 1 runs 5×(`draft` + `critique`) + `escalate` = 11 node executions; plus the `__start__` superstep, minimum `recursion_limit = 12`.
- **Option B (Correct):** Variant 2 runs 5×(`draft` + `critique`) = 10 node executions before `critique`'s router points to `END`; plus the `__start__` superstep, minimum `recursion_limit = 11`.
- **Option C (Incorrect):** Variant 1 includes `escalate` (11th node execution), so both node count and `recursion_limit` are higher.
- **Option D (Correct):** Because even Variant 2 requires `recursion_limit >= 11`, setting `recursion_limit = 10` triggers `GraphRecursionError` in both variants.

</details>

---

### 32. Question

Consider two state designs on a 3-node sequential graph (`n1 -> n2 -> n3 -> END`) where each node updates a field:
- Graph 1: `items: Annotated[list, operator.add]`, starting with `{"items": ["s"]}`, and each of `n1, n2, n3` returns `{"items": ["x", "y"]}`.
- Graph 2: `count: int`, starting with `{"count": 1}`, and each of `n1, n2, n3` returns `{"count": state["count"] * 2 + 1}`.

What are `len(res1["items"])` and `res2["count"]` at `END`?

- [ ] **A.** `len(res1["items"]) = 7` and `res2["count"] = 15`
- [ ] **B.** `len(res1["items"]) = 6` and `res2["count"] = 15`
- [ ] **C.** `len(res1["items"]) = 7` and `res2["count"] = 7`
- [ ] **D.** `len(res1["items"]) = 2` and `res2["count"] = 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Graph 1: initial `["s"]` (1) + `n1` (2) + `n2` (2) + `n3` (2) = `1 + 6 = 7` elements.
  - Graph 2: `1 → n1: 2(1)+1 = 3 → n2: 2(3)+1 = 7 → n3: 2(7)+1 = 15`.
- **Option B (Incorrect):** Misses the initial `"s"` element in Graph 1.
- **Option C (Incorrect):** `7` is `count` after `n2`, missing `n3`.
- **Option D (Incorrect):** Would only hold if `items` overwrote and `count` did not accumulate across nodes.

</details>

---

### 33. Question

Suppose you run a `StateGraph` (`START -> draft -> pay -> END`) with `MemorySaver()` and `interrupt_before=["pay"]` on `thread_id="inv-9"`:
1. `g.invoke({"amount": 450.0, "approved": False, "log": []}, config=cfg)`
2. `g.update_state(cfg, {"approved": True, "log": ["human_ok"]})`
3. `g.invoke(None, config=cfg)`

How many total checkpoints exist in `list(g.get_state_history(cfg))` right after Step 1, right after Step 2, and right after Step 3?

- [ ] **A.** Step 1: 3; Step 2: 4; Step 3: 5
- [ ] **B.** Step 1: 2; Step 2: 3; Step 3: 4
- [ ] **C.** Step 1: 3; Step 2: 3; Step 3: 5
- [ ] **D.** Step 1: 4; Step 2: 5; Step 3: 6

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Verified directly in LangGraph 1.2.16: Step 1 pauses before `pay` with 3 checkpoints (`step -1`, `step 0`, `step 1`). Step 2 (`update_state`) writes a new checkpoint reflecting the manual human edit, raising history length to 4. Step 3 executes `pay` to `END`, raising history length to 5.
- **Option B (Incorrect):** Undercounts the initial `-1` and `0` checkpoints.
- **Option C (Incorrect):** `update_state` creates a new checkpoint in history rather than mutating the paused checkpoint in place.
- **Option D (Incorrect):** Overcounts by 1 at every stage.

</details>

---

### 34. Question

In Question 33's `draft -> pay -> END` workflow, where `draft` returns `{"log": ["drafted"]}`, `update_state` passes `{"approved": True, "log": ["human_ok"]}`, and `pay` returns `{"log": [f"paid:{s['amount']}:{s['approved']}"]}` (with `log: Annotated[list, operator.add]`), what is the exact value of `final["log"]` after Step 3?

- [ ] **A.** `['human_ok', 'paid:450.0:True']`
- [ ] **B.** `['drafted', 'human_ok', 'paid:450.0:True']`
- [ ] **C.** `['drafted', 'paid:450.0:False']`
- [ ] **D.** `['paid:450.0:True']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `update_state` respects field reducers (`operator.add`), so `["human_ok"]` appends onto `["drafted"]` instead of wiping it out.
- **Option B (Correct):** Verified in LangGraph 1.2.16: `draft` sets `['drafted']`, `update_state` appends `'human_ok'` and updates `approved=True`, and `pay` reads `amount=450.0` and `approved=True` to append `'paid:450.0:True'`, producing `['drafted', 'human_ok', 'paid:450.0:True']`.
- **Option C (Incorrect):** `update_state` updated `approved` to `True` before `pay` executed.
- **Option D (Incorrect):** `log` uses `Annotated[list, operator.add]`, so earlier entries are preserved.

</details>

---

### 35. Question

Suppose a `StateGraph` processes 500 tickets where 400 pass on attempt 1 and 100 require 2 attempts. Each ticket runs through:
- `classify` (200 input tokens, 10 output tokens) — runs once or twice
- `respond` (0 LLM tokens) — runs once
- Wait: suppose `classify` has an average latency of 250 ms/call and `respond` takes 10 ms/call.

What is the total LLM call count, total token count (input + output), and total sequential processing time across all 500 tickets?

- [ ] **A.** 600 LLM calls, 126,000 tokens, 155.0 seconds
- [ ] **B.** 500 LLM calls, 105,000 tokens, 130.0 seconds
- [ ] **C.** 600 LLM calls, 120,000 tokens, 150.0 seconds
- [ ] **D.** 600 LLM calls, 126,000 tokens, 150.0 seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - LLM calls: `400×1 + 100×2 = 600` calls.
  - Tokens: `600 × (200 + 10) = 600 × 210 = 126,000` tokens.
  - Sequential time: `(600 × 0.250 s) + (500 × 0.010 s) = 150.0 + 5.0 = 155.0` seconds.
- **Option B (Incorrect):** Ignores the 100 retries.
- **Option C (Incorrect):** Ignores output tokens (`10 × 600`) and `respond` latency (`5.0 s`).
- **Option D (Incorrect):** Forgets the `500 × 10 ms = 5.0 s` spent in `respond`.

</details>

---

### 36. Question

Trace the exact Python execution of Cells 0, 3, and 4 of `Agent Orchestration with LangGraph.ipynb`:

```python
initial_state: SupportState = {
    "request_text": "I was charged twice for my CloudNest subscription this month.",
    "category": None,
    "response": None,
    "attempts": 0,
}
result = graph.invoke(initial_state)   # classify sets category="REFUND", respond sets generic response
print(result["category"], result["attempts"], initial_state["category"])
```

What is printed by that final `print(...)` statement?

- [ ] **A.** `REFUND 0 REFUND`
- [ ] **B.** `REFUND 0 None`
- [ ] **C.** `REFUND 1 None`
- [ ] **D.** `None 0 None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 4 proves `initial_state` is NOT mutated in place by `graph.invoke(initial_state)`.
- **Option B (Correct):** In Cell 3, `classify_request` sets `result["category"] = "REFUND"`, neither `classify` nor `respond_general` changes `attempts` (stays `0`), and `initial_state["category"]` remains `None`. Output: `REFUND 0 None`.
- **Option C (Incorrect):** `classify_request` (Cell 2/3) does not increment `attempts` (`classify_with_tracking` in Cell 8 does).
- **Option D (Incorrect):** `result["category"]` is updated to `"REFUND"`.

</details>

---

### 37. Question

Trace Cell 6 and Cell 7 (`branching_graph`) of `Agent Orchestration with LangGraph.ipynb` when `llm.invoke()` returns `"  technical \n"` for `request_text = "502 error on webhook"`.

Which exact statements describe the execution trace? (Choose all that apply)

- [ ] **A.** `classify_request` strips whitespace and uppercases the string, returning `{"category": "TECHNICAL"}`
- [ ] **B.** `route_by_category` returns `"respond_technical"`
- [ ] **C.** `respond_technical` returns `{"response": "Technical issue received: '502 error on webhook'. Routed to technical support queue."}`
- [ ] **D.** `result["attempts"]` becomes `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `"  technical \n".strip().upper()` evaluates to `"TECHNICAL"`.
- **Option B (Correct):** Cell 6 matches `category == "TECHNICAL"` and returns `"respond_technical"`.
- **Option C (Correct):** Cell 5 formats `state['request_text']` into that exact response string.
- **Option D (Incorrect):** `branching_builder` (Cell 7) uses `classify_request` (Cell 2), not `classify_with_tracking` (Cell 8), so `attempts` remains `0`.

</details>

---

### 38. Question

Trace Cell 8 & Cell 10 (`retry_graph`) of `Agent Orchestration with LangGraph.ipynb` when `retry_initial_state` starts with `attempts = 0` and the LLM returns `["BILLING", "URGENT", "URGENT"]` across calls 1, 2, and 3:

```python
VALID_CATEGORIES = {"REFUND", "TECHNICAL", "GENERAL"}
```

What does `print(result["category"], result["attempts"], result["response"][:18])` output?

- [ ] **A.** `URGENT 3 URGENT request fla`
- [ ] **B.** `URGENT 3 Unable to classify`
- [ ] **C.** `GENERAL 3 General inquiry re`
- [ ] **D.** `BILLING 1 Unable to classify`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 10 uses `VALID_CATEGORIES = {"REFUND", "TECHNICAL", "GENERAL"}` (NOT `VALID_CATEGORIES_V2` from Cell 11), so `"URGENT"` is still invalid in Cell 10!
- **Option B (Correct):** Call 1: `"BILLING"` (`attempts=1 < 3` → retry). Call 2: `"URGENT"` (`attempts=2 < 3` → retry). Call 3: `"URGENT"` (`attempts=3`, `3 < 3` is False → `"give_up"`). `give_up_node` sets `"Unable to classify this request automatically after 3 attempts -- routing to a human agent for manual triage."`. Output: `URGENT 3 Unable to classify`.
- **Option C (Incorrect):** `retry_graph` never falls back to `respond_general` for invalid categories.
- **Option D (Incorrect):** Calls 2 and 3 execute before `give_up` triggers.

</details>

---

### 39. Question

Now trace the completed **Cell 11 (`lab_builder`)** from `Agent Orchestration with LangGraph.ipynb` using `VALID_CATEGORIES_V2 = {"REFUND", "TECHNICAL", "GENERAL", "URGENT"}` and the exact same LLM sequence `["BILLING", "URGENT", "IGNORED"]` starting from `attempts = 0` and `request_text = "Server down!"`.

What are `result["category"]`, `result["attempts"]`, and `result["response"]`?

- [ ] **A.** `category = "URGENT"`, `attempts = 2`, `response = "URGENT request flagged: 'Server down!'. Escalated immediately to on-call support."`
- [ ] **B.** `category = "IGNORED"`, `attempts = 3`, `response = "Unable to classify..."`
- [ ] **C.** `category = "BILLING"`, `attempts = 1`, `response = "General inquiry..."`
- [ ] **D.** `category = "URGENT"`, `attempts = 3`, `response = "URGENT request flagged..."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Call 1 returns `"BILLING"` (`attempts=1`, not in `VALID_CATEGORIES_V2`, `1 < 3` → retry). Call 2 returns `"URGENT"` (`attempts=2`, IS in `VALID_CATEGORIES_V2`!), so `route_after_classification_v2` routes immediately to `"respond_urgent"` → `END` without making Call 3! `respond_urgent` sets `"URGENT request flagged: 'Server down!'. Escalated immediately to on-call support."`.
- **Option B (Incorrect):** Call 3 is never invoked because Call 2 succeeded with `"URGENT"`.
- **Option C (Incorrect):** `"BILLING"` triggers a retry, not `respond_general`.
- **Option D (Incorrect):** `attempts` stops at `2`, not `3`.

</details>

---

### 40. Question

Trace the following `StateGraph` execution carefully:

```python
from typing import TypedDict, Annotated
import operator
from langgraph.graph import StateGraph, START, END

class TraceState(TypedDict):
    path: Annotated[list, operator.add]
    val: int

def a(s: TraceState) -> dict:
    return {"path": ["a"], "val": s["val"] + 3}

def b(s: TraceState) -> dict:
    s["val"] = 999  # in-place mutation without returning "val"
    return {"path": ["b"]}

def c(s: TraceState) -> dict:
    return {"path": ["c"], "val": s["val"] * 2}

g = StateGraph(TraceState)
g.add_node("a", a)
g.add_node("b", b)
g.add_node("c", c)
g.add_edge(START, "a")
g.add_edge("a", "b")
g.add_edge("b", "c")
g.add_edge("c", END)

res = g.compile().invoke({"path": [], "val": 4})
print(res["path"], res["val"])
```

What does `print(res["path"], res["val"])` output?

- [ ] **A.** `['a', 'b', 'c'] 1998`
- [ ] **B.** `['a', 'b', 'c'] 14`
- [ ] **C.** `['c'] 14`
- [ ] **D.** `['a', 'b', 'c'] 7`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Node `b` mutated `s["val"] = 999` in place without returning `"val"` in its returned dict (Problem #3: Lost update!), so `999` is NOT persisted into the graph state for `c`.
- **Option B (Correct):** Node `a` sets `val = 4 + 3 = 7`. Node `b` only returns `{"path": ["b"]}`, so LangGraph keeps `val = 7` for `c`. Node `c` computes `7 * 2 = 14`. `path` accumulates `['a', 'b', 'c']`. Output: `['a', 'b', 'c'] 14`.
- **Option C (Incorrect):** `path` uses `Annotated[list, operator.add]`, so all three entries survive.
- **Option D (Incorrect):** Node `c` doubles `7` to `14`.

</details>

---

### 41. Question

Trace this `StateGraph` containing a misspelt key (Problem #4 from `Pre-Read.md` Section 3b):

```python
class DraftState(TypedDict):
    topic: str
    draft: str
    score: int

def make_draft(s: DraftState) -> dict:
    return {"draft": f"Guide on {s['topic']}"}

def polish(s: DraftState) -> dict:
    return {"drfat": f"Polished {s['draft']}", "score": 95}

g = StateGraph(DraftState)
g.add_node("make_draft", make_draft)
g.add_node("polish", polish)
g.add_edge(START, "make_draft")
g.add_edge("make_draft", "polish")
g.add_edge("polish", END)

res = g.compile().invoke({"topic": "LangGraph", "draft": "", "score": 0})
print(res["draft"], res["score"], "drfat" in res)
```

What does `print(res["draft"], res["score"], "drfat" in res)` output?

- [ ] **A.** `Guide on LangGraph 95 False`
- [ ] **B.** `Polished Guide on LangGraph 95 False`
- [ ] **C.** `Guide on LangGraph 95 True`
- [ ] **D.** Raises `KeyError: 'drfat'` inside `polish`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `make_draft` updates `draft` to `"Guide on LangGraph"`. `polish` returns `"drfat"` (misspelt, not a declared `DraftState` key—silently dropped, so `"drfat" in res` is `False` and `res["draft"]` stays `"Guide on LangGraph"`) while `"score": 95` updates normally!
- **Option B (Incorrect):** `"Polished ..."` was written to `"drfat"`, which was ignored.
- **Option C (Incorrect):** Undeclared keys returned by nodes are dropped and do not appear in the final state `res`.
- **Option D (Incorrect):** Misspelt keys fail silently without raising `KeyError`.

</details>

---

### 42. Question

Trace the `InvoiceState` fixed graph from `Pre-Read.md` Section 3e when `FAKE_LLM` is configured with:

```python
FAKE_LLM = {
    "batch_inv": [
        {"vendor": "V1", "amount": "100"},
        {"vendor": "V2", "amount": "200"},
        {"vendor": "V3", "amount": 300.0},
    ]
}
```

Wait—notice `MAX_ATTEMPTS = 2` in Section 3e! What is the exact output of:

```python
result = app.invoke({"text": "batch_inv", "attempts": 0}, config={"recursion_limit": 20})
print(result["fields"]["vendor"], result["valid"], result["status"], result["attempts"])
```

- [ ] **A.** `V3 True saved 3`
- [ ] **B.** `V2 False sent to manual review 2`
- [ ] **C.** `V1 False sent to manual review 2`
- [ ] **D.** `V2 True saved 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `MAX_ATTEMPTS = 2`, the graph stops after attempt 2 (`V2`) and never reaches index 2 (`V3`).
- **Option B (Correct):** Attempt 1 (`attempts=0 → 1`) picks `outputs[0]` (`"V1"`, `"100"` → `valid=False` → `"retry"`). Attempt 2 (`attempts=1 → 2`) picks `outputs[1]` (`"V2"`, `"200"` → `valid=False`). Since `attempts >= MAX_ATTEMPTS` (`2 >= 2`), `route_after_validate` returns `"give_up"` → `manual_review`, setting `status="sent to manual review"`. Output: `V2 False sent to manual review 2`.
- **Option C (Incorrect):** `fields` holds the attempt 2 dict (`"V2"`), which overwrote `"V1"`.
- **Option D (Incorrect):** `"200"` is a `str`, so `isinstance("200", float)` is `False`.

</details>

---

### 43. Question

Trace this `MemorySaver` multi-thread snippet:

```python
class CounterState(TypedDict):
    log: Annotated[list, operator.add]
    count: int

def inc(s: CounterState) -> dict:
    return {"log": [f"c={s['count']+1}"], "count": s["count"] + 1}

b = StateGraph(CounterState)
b.add_node("inc", inc)
b.add_edge(START, "inc")
b.add_edge("inc", END)
app = b.compile(checkpointer=MemorySaver())

cfg_a = {"configurable": {"thread_id": "A"}}
cfg_b = {"configurable": {"thread_id": "B"}}

app.invoke({"log": [], "count": 0}, config=cfg_a)
app.invoke({"log": [], "count": 10}, config=cfg_b)
res_a2 = app.invoke({"log": ["turn2"], "count": 5}, config=cfg_a)
print(res_a2["log"], res_a2["count"])
```

What is printed by `print(res_a2["log"], res_a2["count"])`?

- [ ] **A.** `['c=1', 'turn2', 'c=6'] 6`
- [ ] **B.** `['turn2', 'c=6'] 6`
- [ ] **C.** `['c=1', 'c=11', 'turn2', 'c=6'] 6`
- [ ] **D.** `['c=1', 'turn2', 'c=2'] 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Thread `"A"` and Thread `"B"` are isolated by `thread_id`. On Turn 1 of `"A"`, `log` becomes `['c=1']` and `count=1`. Turn 1 of `"B"` does not affect `"A"`. On Turn 2 of `"A"`, passing `{"log": ["turn2"], "count": 5}` applies the `operator.add` reducer to `log` (`['c=1'] + ['turn2']`) and overwrites `count` with `5`, then `inc` appends `'c=6'` and sets `count=6`. Output: `['c=1', 'turn2', 'c=6'] 6`.
- **Option B (Incorrect):** `operator.add` keeps `'c=1'` from Thread `"A"`'s Turn 1 checkpoint.
- **Option C (Incorrect):** `'c=11'` belongs to Thread `"B"` and never enters Thread `"A"`.
- **Option D (Incorrect):** Passing `"count": 5` on Turn 2 overwrote `count` to `5` before `inc` added `1`.

</details>

---

### 44. Question

Look at this `StateGraph` with a dead-end node (Problem #7 from `Pre-Read.md` Section 3b):

```python
class PipeState(TypedDict):
    step: str
    done: bool

b = StateGraph(PipeState)
b.add_node("first", lambda s: {"step": "first_ran"})
b.add_node("second", lambda s: {"step": "second_ran"})
b.add_node("finish", lambda s: {"done": True})

b.add_edge(START, "first")
b.add_edge("first", "second")
# Forgot b.add_edge("second", "finish") and b.add_edge("finish", END)!

app = b.compile()
out = app.invoke({"step": "init", "done": False})
print(out)
```

What happens when this script executes?

- [ ] **A.** `compile()` raises `ValueError: Node 'second' has no outgoing edge`
- [ ] **B.** `compile()` succeeds, `invoke()` runs `first` then `second`, quietly stops before `finish`, and prints `{'step': 'second_ran', 'done': False}`
- [ ] **C.** `compile()` succeeds, and `invoke()` raises `KeyError: 'finish'`
- [ ] **D.** `invoke()` runs `first`, `second`, and `finish` in alphabetical order

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Missing outgoing edges raise no exception at `compile()`.
- **Option B (Correct):** Execution follows `START -> first -> second` (`step` becomes `'second_ran'`), finds no outgoing edge from `second`, and terminates quietly without running `finish`, leaving `done=False`.
- **Option C (Incorrect):** `finish` is never referenced by any edge or router, so no `KeyError` occurs.
- **Option D (Incorrect):** Nodes never execute unless an edge leads to them.

</details>

---

### 45. Question

Trace this `StateGraph` with `QuizState` from `Pre-Read.md` Exercise 2 when fixed to `{"topic": "LangGraph Agents", "tries": 0}` and `{"accept": END, "again": "write_question", "stop": END}`:

```python
def write_question(state):
    return {"question": f"What is {state['topic']}?", "tries": state["tries"] + 1}

def review(state):
    return {"ok": len(state["question"]) > 24}

def route(state):
    if state["ok"]:
        return "accept"
    if state["tries"] > 3:
        return "stop"
    return "again"
```

What is `len(result["question"])`, `result["ok"]`, and `result["tries"]`?

- [ ] **A.** `25`, `True`, `1`
- [ ] **B.** `24`, `False`, `4`
- [ ] **C.** `25`, `True`, `4`
- [ ] **D.** `23`, `False`, `4`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"What is LangGraph Agents?"` has length `8 + 16 + 1 = 25`. Since `25 > 24` is `True`, `review` sets `ok=True` on attempt 1 (`tries=1`), and `route` returns `"accept"` → `END`.
- **Option B (Incorrect):** `"LangGraph Agents"` has 16 characters (`"LangGraph"` = 9, `" "` = 1, `"Agents"` = 6), making total length 25, not 24.
- **Option C (Incorrect):** It accepts on attempt 1, so `tries` is `1`.
- **Option D (Incorrect):** Length is 25, not 23.

</details>

---

### 46. Question

Trace what happens when `builder.compile()` is called on this graph (`Pre-Read.md` Section 3b #6 vs #8):

```python
b = StateGraph(HelpdeskState)
b.add_node("retrieve", retrieve)
b.add_node("generate", generate)
b.add_node("check", check)

b.add_edge(START, "retrieve")
b.add_edge("retrieve", "generate")
b.add_edge("generate", "check")
b.add_conditional_edges(
    "check",
    route_after_check,
    {"done": END, "retry": "generate", "give_up": "fallback"},
)
app = b.compile()
```

Note that `"fallback"` was **never** added via `b.add_node("fallback", fallback)`. What occurs?

- [ ] **A.** `b.compile()` succeeds, and `KeyError: 'fallback'` is only raised if `give_up` triggers at runtime
- [ ] **B.** `b.compile()` immediately raises `ValueError: Found edge ending at unknown node 'fallback'`
- [ ] **C.** `b.compile()` silently replaces `"fallback"` with `END`
- [ ] **D.** `b.compile()` raises `ValueError` only on `"retry"` because it points backwards

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `"fallback"` is explicitly named as a target node inside the `add_conditional_edges` path map, `compile()` checks all edge targets statically and catches the unknown node immediately.
- **Option B (Correct):** Just like `add_edge("generate", "checker")`, an unknown target node string in a conditional path map fails at `compile()` with `ValueError`.
- **Option C (Incorrect):** `compile()` never silently substitutes `END` for missing nodes.
- **Option D (Incorrect):** Backward edges to registered nodes like `"generate"` are completely valid.

</details>

---

### 47. Question

Trace this `StateGraph` combining `interrupt_before`, `Annotated[list, operator.add]`, and conditional routing:

```python
class OrderState(TypedDict):
    amount: int
    age_hours: int
    log: Annotated[list, operator.add]
    decision: str

def lookup(s: OrderState) -> dict:
    return {"log": ["looked_up"]}

def route_refund(s: OrderState) -> str:
    if s["amount"] < 500 and s["age_hours"] < 24:
        return "auto"
    return "human"

def auto_refund(s: OrderState) -> dict:
    return {"log": ["auto_refund"], "decision": "refunded"}

def human_agent(s: OrderState) -> dict:
    return {"log": ["human_agent"], "decision": "escalated"}

b = StateGraph(OrderState)
b.add_node("lookup", lookup)
b.add_node("auto_refund", auto_refund)
b.add_node("human_agent", human_agent)
b.add_edge(START, "lookup")
b.add_conditional_edges("lookup", route_refund, {"auto": "auto_refund", "human": "human_agent"})
b.add_edge("auto_refund", END)
b.add_edge("human_agent", END)

app = b.compile(checkpointer=MemorySaver(), interrupt_before=["human_agent"])
```

Suppose `cfg = {"configurable": {"thread_id": "ord-1"}}` and you call `s1 = app.invoke({"amount": 499, "age_hours": 24, "log": [], "decision": ""}, config=cfg)`.

Which statements accurately describe `s1` and `app.get_state(cfg)` right after that call? (Choose all that apply)

- [ ] **A.** Because `age_hours < 24` (`24 < 24`) is `False`, `route_refund` selects `"human"` → `"human_agent"`
- [ ] **B.** Execution pauses before `"human_agent"`, so `app.get_state(cfg).next == ('human_agent',)`
- [ ] **C.** `s1["log"]` is `['looked_up']` and `s1["decision"]` is still `""`
- [ ] **D.** Calling `app.invoke(None, config=cfg)` resumes into `auto_refund` and sets `decision = "refunded"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `amount < 500` and `age_hours < 24` must be `True` (strict `<`); since `24 < 24` is `False`, it routes to `"human"`.
- **Option B (Correct):** `interrupt_before=["human_agent"]` pauses right before executing `"human_agent"`, so `.next` is `('human_agent',)`.
- **Option C (Correct):** `lookup` has run (`log=['looked_up']`), while `human_agent` has not run yet (`decision=""`).
- **Option D (Incorrect):** Resuming runs the paused `next` node (`human_agent`), setting `decision="escalated"`, not `auto_refund`.

</details>

---

### 48. Question

Trace the following code that tests `route_by_category` from `Notes.md`:

```python
def route_by_category(state: SupportState) -> str:
    category = (state.get("category") or "").lower()
    if category == "refund":
        return "respond_refund"
    elif category == "technical":
        return "respond_technical"
    else:
        return "respond_general"

inputs = [
    {"category": "REFUND"},
    {"category": None},
    {},
    {"category": "Technical"},
]
out = [route_by_category(x) for x in inputs]
print(out)
```

What is printed by `print(out)`?

- [ ] **A.** `['respond_refund', 'respond_general', 'respond_general', 'respond_technical']`
- [ ] **B.** Raises `AttributeError: 'NoneType' object has no attribute 'lower'` on index 1
- [ ] **C.** `['respond_refund', 'respond_refund', 'respond_general', 'respond_technical']`
- [ ] **D.** `['respond_general', 'respond_general', 'respond_general', 'respond_general']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - `{"category": "REFUND"}` → `"refund"` → `'respond_refund'`
  - `{"category": None}` → `(None or "").lower()` = `""` → `'respond_general'`
  - `{}` → `(None or "").lower()` = `""` → `'respond_general'`
  - `{"category": "Technical"}` → `"technical"` → `'respond_technical'`
- **Option B (Incorrect):** The `or ""` guard prevents `None.lower()`, returning `""` safely.
- **Option C (Incorrect):** Index 1 (`None`) maps to `'respond_general'`, not `'respond_refund'`.
- **Option D (Incorrect):** `.lower()` normalizes `"REFUND"` and `"Technical"` so they match.

</details>

---

### 49. Question

Trace the node execution order and final `state` of this 4-node graph with a conditional retry loop:

```python
class Pipe(TypedDict):
    trace: Annotated[list, operator.add]
    val: int
    attempts: int

def init_step(s: Pipe) -> dict:
    return {"trace": ["init"], "val": s["val"] + 1}

def work_step(s: Pipe) -> dict:
    return {"trace": ["work"], "val": s["val"] * 2, "attempts": s["attempts"] + 1}

def check_step(s: Pipe) -> str:
    if s["val"] >= 10:
        return "ok"
    if s["attempts"] >= 3:
        return "fail"
    return "retry"

def fail_step(s: Pipe) -> dict:
    return {"trace": ["fail"], "val": -1}

b = StateGraph(Pipe)
b.add_node("init", init_step)
b.add_node("work", work_step)
b.add_node("fail", fail_step)
b.add_edge(START, "init")
b.add_edge("init", "work")
b.add_conditional_edges("work", check_step, {"ok": END, "retry": "work", "fail": "fail"})
b.add_edge("fail", END)

res = b.compile().invoke({"trace": [], "val": 1, "attempts": 0})
print(res["trace"], res["val"], res["attempts"])
```

What is printed?

- [ ] **A.** `['init', 'work', 'work', 'work'] 16 3`
- [ ] **B.** `['init', 'work', 'work'] 8 2`
- [ ] **C.** `['init', 'work', 'work', 'work', 'fail'] -1 3`
- [ ] **D.** `['init', 'work', 'work', 'work'] 12 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - Start: `val=1, attempts=0`
  - `init`: `val=2, trace=['init']`
  - `work` #1: `val=4, attempts=1, trace=['init', 'work']`. `4 >= 10` False, `1 >= 3` False → `"retry"`.
  - `work` #2: `val=8, attempts=2, trace=['init', 'work', 'work']`. `8 >= 10` False, `2 >= 3` False → `"retry"`.
  - `work` #3: `val=16, attempts=3, trace=['init', 'work', 'work', 'work']`. `check_step` checks `s["val"] >= 10` (`16 >= 10` True!) **before** checking `attempts >= 3`, so it returns `"ok"` → `END`!
- **Option B (Incorrect):** After 2 runs of `work`, `val` is `8 < 10`, so it retries once more.
- **Option C (Incorrect):** `val >= 10` is checked before `attempts >= 3`, so it exits cleanly via `"ok"` instead of `"fail"`.
- **Option D (Incorrect):** `2 × 2 × 2 × 2 = 16`, not `12`.

</details>

---

### 50. Question

Consider a full execution trace of `HelpdeskState` (`Pre-Read.md` Section 3c) with `trace: Annotated[list, operator.add]`, `MAX_ATTEMPTS = 3`, `retrieve` appending `["retrieve"]`, `generate` appending `[f"gen_{attempts+1}"]`, `check` appending `[f"chk_{attempts}"]`, and `fallback` appending `["fallback"]`.

If `generate` produces a grounded draft only on **attempt 2**, and we also run `app.compile(checkpointer=MemorySaver())` on `thread_id="h1"` for 1 turn, which values are exact at `END`? (Choose all that apply)

- [ ] **A.** `result["trace"] == ['retrieve', 'gen_1', 'chk_1', 'gen_2', 'chk_2']` (`len == 5`)
- [ ] **B.** `result["attempts"] == 2` and `result["grounded"] == True`
- [ ] **C.** `len(list(app.get_state_history({"configurable": {"thread_id": "h1"}}))) == 7` (5 node supersteps + 2 initial/start checkpoints)
- [ ] **D.** Minimum `recursion_limit` required for this 5-node-execution path (with `check` pointing `"done": END`) is `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Execution runs `retrieve` → `generate` (1) → `check` (1, `False` → retry) → `generate` (2) → `check` (2, `True` → `done` → `END`), yielding those exact 5 trace entries.
- **Option B (Correct):** `attempts` was incremented twice (`2`) and `grounded` was set to `True` on `chk_2`.
- **Option C (Correct):** 5 executed node supersteps produce `5 + 2 = 7` checkpoints (`step -1` through `step 5`).
- **Option D (Correct):** 5 node executions plus the `__start__` transition superstep require `recursion_limit >= 6`.

</details>

---
