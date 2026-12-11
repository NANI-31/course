# Topic 32 Mock Test — Agent Orchestration with LangGraph (125 Questions)

### 1. Question

Meera's team deploys a ReAct-based FAQ Helpdesk agent inside LangChain's `AgentExecutor` with a policy-document retriever tool. When a customer asks about a topic absent from the policy ("Can I get a refund on a gift card I bought with reward points?"), the agent runs 15 tool calls before stopping with an iteration limit error.

What is the fundamental root cause of this failure according to the Pre-Read?

- [ ] **A.** The retriever returned corrupted vectors from ChromaDB, causing a Python exception inside the tool
- [ ] **B.** The LLM was deciding the route at every step, and the team never explicitly defined what should happen after an empty search or how many retries were allowed
- [ ] **C.** `AgentExecutor` cannot invoke a retriever tool more than once per conversation turn
- [ ] **D.** ReAct agents require `Annotated[list, operator.add]` on their internal scratchpad to terminate

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The logs showed no software bug or corrupted vectors; each search step was a reasonable thing for the LLM to try when finding nothing useful.
- **Option B (Correct):** As explained in Section 3a of the Pre-Read ("The Agent That Would Not Stop"), the LLM controlled routing at every step without an explicit map specifying retry limits or a fallback path after empty results, so it kept rephrasing queries until hitting `max_iterations`.
- **Option C (Incorrect):** `AgentExecutor` can invoke tools repeatedly up to `max_iterations`, which is why it executed 15 tool calls before stopping.
- **Option D (Incorrect):** `Annotated[list, operator.add]` is a LangGraph state reducer feature for accumulating list keys in a `StateGraph`, not a requirement for `AgentExecutor` termination.

</details>

---

### 2. Question

In the Pre-Read's definition of agent orchestration and LangGraph, which of the following statements accurately describe how a `StateGraph` operates? (Choose all that apply)

- [ ] **A.** Nodes are steps implemented as Python functions that receive the current state and return updates
- [ ] **B.** Edges define the allowed transitions between nodes in the workflow
- [ ] **C.** Shared state is the data structure carried from step to step that every node can read and update
- [ ] **D.** The LLM autonomously invents new edges and nodes at runtime whenever it encounters an unexpected query

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In LangGraph, nodes are Python functions (workers) that accept the shared state and return a dictionary containing only the keys they modified.
- **Option B (Correct):** Edges specify the allowed moves between nodes, ensuring the flow follows developer-defined paths.
- **Option C (Correct):** Shared state is the typed dictionary-like object carried across steps so every node can read prior outputs and write new values.
- **Option D (Incorrect):** LangGraph moves control flow out of the LLM and into explicit code; nodes and edges must be registered and wired before `compile()`.

</details>

---

### 3. Question

According to the Pre-Read's "Railway Network" analogy for building a LangGraph workflow, how do the components map to railway concepts?

- [ ] **A.** Nodes are tracks, edges are stations, state is the locomotive, and `compile()` is the ticket counter
- [ ] **B.** Nodes are stations where work happens, edges are tracks, a conditional edge is a junction with a signal, state is the paperwork traveling with the train, and `compile()` is the safety inspection before the line opens
- [ ] **C.** State is the track, conditional edges are stations, and `END` is the safety inspection
- [ ] **D.** `AgentExecutor` is the railway line, while `StateGraph` is a single train passenger

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reverses nodes and edges; stations do work (nodes) and tracks connect them (edges).
- **Option B (Correct):** Section 3c of the Pre-Read maps nodes to stations, edges to tracks, conditional edges to junctions with signals reading the paperwork, state to the paperwork stamped at each station, and `compile()` to the pre-opening safety inspection.
- **Option C (Incorrect):** State is the paperwork folder carrying data across stations, not the track itself.
- **Option D (Incorrect):** `StateGraph` is the railway network/map drawn in code, whereas `AgentExecutor` lets the LLM pick its own path at each step.

</details>

---

### 4. Question

Consider the "SBI bank branch / government office counters" and "school notebook label" analogies in the Notes. Which design principles of LangGraph do these analogies illustrate? (Choose all that apply)

- [ ] **A.** State has fixed fields, and each worker only updates the fields relevant to its step
- [ ] **B.** A workflow can only move along defined paths between steps; you cannot jump directly between unconnected counters
- [ ] **C.** Every node must rewrite the entire state from scratch and delete previous counters' entries
- [ ] **D.** Every stage's change to the file/label is recorded and traceable

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Like a parent, teacher, friend, and principal each filling in specific fields on a notebook label, each node updates only the keys it is responsible for.
- **Option B (Correct):** Like bank counters where reception sends you to counter 1, then 4, 6, and 8, execution can only travel along wired edges.
- **Option C (Incorrect):** Nodes return only the keys they changed, preserving other fields already populated in the shared state.
- **Option D (Correct):** Tracking how the file/ticket evolves from counter to counter provides visibility into which stage produced which value.

</details>

---

### 5. Question

What are the two fundamental gaps identified in the Notes for a basic LangChain agent built on the ReAct framework (Thought → Action → Observation)?

- [ ] **A.** Lack of GPU acceleration and inability to call OpenRouter endpoints
- [ ] **B.** No explicit workflow structure (clear start, defined intermediate paths, clear end) and no explicit shared state tracking changes across steps
- [ ] **C.** Inability to accept string inputs and lack of Python dictionary support
- [ ] **D.** Lack of Pydantic `BaseModel` syntax and inability to use `temperature=0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Hardware acceleration and OpenRouter API compatibility are unrelated to the ReAct control-loop limitations discussed in the Notes.
- **Option B (Correct):** Both `Notes.md` and `video_summary.md` highlight that ReAct agents leave two gaps: no explicit structure (start, defined path, end) and no explicit state tracking what changed between step 1 and step 2.
- **Option C (Incorrect):** ReAct agents process string inputs and run in Python without issue.
- **Option D (Incorrect):** ReAct agents can use `temperature=0` and structured outputs; the gap is orchestration structure and explicit intermediate state.

</details>

---

### 6. Question

In the Pre-Read's comparison between `AgentExecutor` and `LangGraph`, when is `AgentExecutor` still sufficient without needing a `StateGraph`?

- [ ] **A.** Whenever a workflow requires a fixed order of steps such as retrieve before generate before check
- [ ] **B.** Whenever a failed validation check must retry up to 3 times and then route to a human handoff
- [ ] **C.** When the task involves open-ended tool use or a simple one-step lookup with no required order, branches, or per-loop retry caps
- [ ] **D.** Whenever a workflow must guarantee predictable, identical branching paths for compliance auditing

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Fixed step ordering ("Must some steps always happen, in a fixed order?") is Criterion 1 for choosing LangGraph.
- **Option B (Incorrect):** Branching on pass/fail and capped per-loop retries with a fallback are Criteria 2 and 3 for choosing LangGraph.
- **Option C (Correct):** Section 3c Step 1 states that if you answer NO to fixed step order, result-based branching, and per-step capped retries (such as a simple one-step FAQ lookup or open-ended math/tool problem), `AgentExecutor` is enough and building a graph adds unnecessary code.
- **Option D (Incorrect):** Predictable, traceable branching paths are a core reason to choose LangGraph over `AgentExecutor`.

</details>

---

### 7. Question

Which of the following are listed in the Pre-Read as key benefits of LangGraph orchestration? (Choose all that apply)

- [ ] **A.** Predictability: the same situation follows the same code-defined path every run
- [ ] **B.** Controlled failure: retries run a fixed number of times before exiting to a chosen fallback
- [ ] **C.** Debuggability: failures can be pinned to a specific node name and incoming edge
- [ ] **D.** Reuse: existing retrievers, tools, RAGAS checks, and guardrails become nodes without being rewritten

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Section 3a explicitly lists Predictability because paths are written in code rather than re-decided by the LLM on every step.
- **Option B (Correct):** Controlled failure ensures capped retries route to an explicit fallback such as human handoff.
- **Option C (Correct):** Debuggability lets developers identify the exact node and edge involved instead of sifting through long LLM thought traces.
- **Option D (Correct):** Reuse lets prior course components (ChromaDB retrievers, tools, RAGAS checks, guardrails) serve directly as nodes in the graph.

</details>

---

### 8. Question

Look at the following `SupportState` definition from the Notes and notebook:

```python
from typing import TypedDict, Optional

class SupportState(TypedDict):
    request_text: str
    category: Optional[str]
    response: Optional[str]
    attempts: int
```

What does `type(initial_state)` evaluate to at runtime after creating `initial_state = SupportState(request_text="...", category=None, response=None, attempts=0)`?

- [ ] **A.** `<class 'SupportState'>`
- [ ] **B.** `<class 'pydantic.BaseModel'>`
- [ ] **C.** `<class 'dict'>`
- [ ] **D.** `<class 'langgraph.State'>`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `TypedDict` is a static typing construct; it does not create a custom runtime class instance.
- **Option B (Incorrect):** `SupportState` inherits from `TypedDict`, not `pydantic.BaseModel`.
- **Option C (Correct):** As demonstrated in Cell 1 of the notebook and explained in `Notes.md`, a `TypedDict` instance is a plain Python `dict` at runtime (`<class 'dict'>`).
- **Option D (Incorrect):** There is no `langgraph.State` runtime wrapper returned when instantiating a `TypedDict`.

</details>

---

### 9. Question

Why does `Notes.md` compare `TypedDict` and `Optional` to Pydantic's `BaseModel` and optional `Field` when defining LangGraph state?

- [ ] **A.** Because `TypedDict` automatically validates regex patterns and numeric bounds at runtime like Pydantic
- [ ] **B.** Because `TypedDict` defines the fixed schema of state keys and distinguishes required fields (like `request_text: str`) from fields that can initially be `None` (like `category: Optional[str]`)
- [ ] **C.** Because LangGraph raises a `ValidationError` whenever a node omits any key declared in `TypedDict`
- [ ] **D.** Because `TypedDict` instances are immutable tuples that cannot be copied

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Plain `TypedDict` provides type annotations rather than Pydantic runtime field validation.
- **Option B (Correct):** `Notes.md` draws this analogy to explain schema definition: `TypedDict` acts like `BaseModel` by declaring the fixed state structure, while `Optional[str]` marks fields that start as `None` until populated by a node.
- **Option C (Incorrect):** Nodes intentionally return partial dicts containing only the keys they changed; LangGraph merges those updates into the state without requiring every key to be returned.
- **Option D (Incorrect):** `TypedDict` instances are standard mutable Python dictionaries at runtime, not tuples.

</details>

---

### 10. Question

Which statements accurately describe how a LangGraph node function interacts with the shared state? (Choose all that apply)

- [ ] **A.** A node receives the current state dictionary as its input argument
- [ ] **B.** A node must return a dictionary containing only the state keys it changed
- [ ] **C.** Modifying `state["draft"] = "..."` in place without returning a dictionary causes the update to be lost silently
- [ ] **D.** Returning a misspelt key such as `{"drfat": "..."}` immediately raises a `KeyError` at `compile()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Every node function takes `state` (typed as the state `TypedDict`) as input.
- **Option B (Correct):** Returning a dict with only the modified keys lets LangGraph merge those updates into the shared state while preserving untouched fields.
- **Option C (Correct):** Problem #3 in Section 3b of the Pre-Read ("Lost update") warns that editing `state` in place and returning `None` leaves the next node seeing the old value with no error raised.
- **Option D (Incorrect):** Problem #4 ("Misspelt key") warns that returning a misspelt key like `"drfat"` drops the update silently without raising an error at `compile()` or during execution.

</details>

---

### 11. Question

Which of the following LangGraph problems from Section 3b of the Pre-Read fail **silently** (raising no Python or LangGraph exception during `compile()` or `invoke()`)? (Choose all that apply)

- [ ] **A.** Lost update: a node edits `state` in place and returns nothing
- [ ] **B.** Misspelt key: a node returns `{"drfat": "..."}` instead of `{"draft": "..."}`
- [ ] **C.** Overwritten list: two nodes return `{"log": [...]}` on a plain `list` key without a reducer
- [ ] **D.** Dead-end node: a node has no outgoing edge to another node or `END`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Editing in place and returning nothing raises no error; downstream nodes simply read the stale value.
- **Option B (Correct):** A misspelt key in a node's returned dict is silently ignored/dropped rather than raising a schema error.
- **Option C (Correct):** Without `Annotated[list, operator.add]`, each returned list overwrites the previous value without error, leaving only the last node's entry.
- **Option D (Correct):** A node with no outgoing edge silently terminates the run early without raising an exception.

</details>

---

### 12. Question

Which of the following errors are raised **at `compile()` time** rather than waiting until `invoke()`?

- [ ] **A.** `KeyError: 'attempts'` when `invoke()` omits an initial value for `"attempts"`
- [ ] **B.** `ValueError: Found edge ending at unknown node` when `add_edge("generate", "checker")` references an unregistered node name
- [ ] **C.** `KeyError: 'give_up'` when a router function returns `"give_up"` but the path map lacks `"give_up"`
- [ ] **D.** `GraphRecursionError` when a retry edge loops indefinitely without an exit condition

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Missing initial keys in `invoke()` fail at runtime inside the first node that reads the missing key.
- **Option B (Correct):** `compile()` performs structural wiring verification and raises `ValueError` if an edge points to a node string that was never registered with `add_node()`.
- **Option C (Incorrect):** Router functions are evaluated during `invoke()`, so an unmapped return label raises `KeyError` at runtime when that branch is taken.
- **Option D (Incorrect):** `GraphRecursionError` occurs at runtime when execution exceeds `recursion_limit`.

</details>

---

### 13. Question

In a LangGraph conditional edge setup, who decides the next node to execute?

- [ ] **A.** The LLM directly picks the target node name inside its prompt response
- [ ] **B.** The routing function attached to `add_conditional_edges` reads the state and returns a label, which the path map resolves to the next node
- [ ] **C.** The `TypedDict` schema automatically selects the next node based on field types
- [ ] **D.** `AgentExecutor` intercepts the state and chooses the node via ReAct Thought-Action-Observation

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As `Notes.md` warns ("Watch out for: saying 'the LLM picks the next node'"), the LLM only produces content/classification inside a node; it does not choose the next node.
- **Option B (Correct):** The routing function (code on the edge) inspects the state, returns a label, and the path map maps that label to the next node.
- **Option C (Incorrect):** `TypedDict` defines the state schema, not routing behavior.
- **Option D (Incorrect):** `AgentExecutor` is LangChain's ReAct runner and is not part of a LangGraph `StateGraph` conditional edge.

</details>

---

### 14. Question

Why does the Pre-Read emphasize that a router function in `add_conditional_edges` must **not** try to modify the state?

- [ ] **A.** Because LangGraph treats the router's return value strictly as a routing label to look up in the path map, not as a state update dictionary
- [ ] **B.** Because routers execute before `START` when the state dictionary does not yet exist
- [ ] **C.** Because Python prohibits reading `TypedDict` keys inside functions passed to `add_conditional_edges`
- [ ] **D.** Because routers are automatically compiled into `END` nodes if they return a `dict`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section 3c Step 5 states: "A router only chooses; it must not try to change the state, because its return value is read as a label and not as an update."
- **Option B (Incorrect):** Routers run after a source node completes, so the state already exists.
- **Option C (Incorrect):** Routers explicitly read `state` keys (such as `state["grounded"]` or `state["category"]`) to decide which label to return.
- **Option D (Incorrect):** Returning an unhashable `dict` instead of a mapped string label would fail path map lookup, not turn the router into `END`.

</details>

---

### 15. Question

What is the correct purpose of `END` in a LangGraph `StateGraph`?

- [ ] **A.** It is an optional comment marker used only by `draw_mermaid()`
- [ ] **B.** It is LangGraph's mandatory built-in exit point telling the graph that a path is complete and to return the final state
- [ ] **C.** It resets all state fields back to `None` before returning to `START`
- [ ] **D.** It automatically triggers `give_up` whenever `attempts` reaches 1

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `END` is an actual runtime graph sentinel imported from `langgraph.graph`, not just a visual comment.
- **Option B (Correct):** Both `Notes.md` and `Pre-Read.md` stress that `END` is the built-in exit point; reaching `END` signals that the workflow is finished and returns the final state.
- **Option C (Incorrect):** Reaching `END` preserves and returns the final state rather than resetting fields to `None`.
- **Option D (Incorrect):** Routing to `give_up` or `END` is governed by your explicit edges and conditional routers.

</details>

---

### 16. Question

In `Pre-Read.md` Section 3c Step 2, how must a state key be declared if multiple nodes should append items to a list rather than overwriting previous entries?

- [ ] **A.** `log: list = []`
- [ ] **B.** `log: Optional[list]`
- [ ] **C.** `log: Annotated[list, operator.add]`
- [ ] **D.** `log: list[str] | None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A plain `list` key uses LangGraph's default overwrite behavior, so each node's returned list replaces the previous one.
- **Option B (Incorrect):** `Optional[list]` still overwrites the key on each node return rather than appending.
- **Option C (Correct):** Declaring `Annotated[list, operator.add]` (importing `Annotated` from `typing` and `operator`) attaches an addition reducer so returned lists concatenate onto the existing list.
- **Option D (Incorrect):** A union type annotation does not specify a reducer function, so updates still overwrite.

</details>

---

### 17. Question

In the Notes' ticket-classifier example (`classify_request` in `SupportState`), why is `classify_request` considered a **node** rather than an **edge**?

- [ ] **A.** Because it performs actual work (invoking the LLM and returning `{"category": category}`) rather than choosing which step runs next
- [ ] **B.** Because it is passed as the third argument to `add_edge()`
- [ ] **C.** Because it returns `END` directly when the category is `"Refund"`
- [ ] **D.** Because edges cannot be written in Python and must be drawn in Mermaid

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` explicitly warns against calling `classify_request` an edge: nodes are workers that perform actions and return state updates, whereas edges describe transitions between nodes.
- **Option B (Incorrect):** `add_edge` takes two arguments `(from_node, to_node)`, and nodes are registered via `add_node`.
- **Option C (Incorrect):** `classify_request` returns `{"category": category}`, never `END`.
- **Option D (Incorrect):** Edges and conditional routers are written directly in Python via `add_edge` and `add_conditional_edges`.

</details>

---

### 18. Question

Which of the following statements about `recursion_limit` in LangGraph are accurate according to Section 3c Step 6 of the Pre-Read? (Choose all that apply)

- [ ] **A.** It is a built-in safety limit that raises `GraphRecursionError` when a runaway graph exceeds the step cap
- [ ] **B.** It should be treated as an emergency brake rather than primary retry logic, because hitting it crashes the run instead of routing to a fallback node
- [ ] **C.** Its default value differs across LangGraph versions (25 in older releases, higher in recent ones)
- [ ] **D.** Setting `config={"recursion_limit": 20}` automatically sends the output to `give_up` on step 20 without raising an exception

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `recursion_limit` stops infinite or runaway loops by raising `GraphRecursionError`.
- **Option B (Correct):** The Pre-Read advises using an explicit state counter + exit branch for retries so the flow reaches your chosen fallback cleanly instead of crashing.
- **Option C (Correct):** The Pre-Read notes that default `recursion_limit` varies across LangGraph versions (25 in older releases, far higher in recent ones).
- **Option D (Incorrect):** Reaching `recursion_limit` raises `GraphRecursionError`; it does not redirect execution to `give_up`.

</details>

---

### 19. Question

Which two things must every retry loop in a LangGraph `StateGraph` include to guarantee termination before hitting `recursion_limit`?

- [ ] **A.** A `temperature=0` setting on `ChatOpenAI` and a `draw_mermaid()` call
- [ ] **B.** A counter stored in the state (incremented inside the retried node) and a conditional exit branch that routes out of the loop once the cap is reached
- [ ] **C.** A nested sub-node inside the classifier and an `AgentExecutor` wrapper
- [ ] **D.** An `Annotated[int, operator.add]` field and an unmapped router label

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither `temperature=0` nor visualization guarantees loop termination if the model keeps returning an invalid value.
- **Option B (Correct):** Section 3c Step 6 states that a loop needs two things or it never ends: a counter in state (e.g., `attempts`) and a branch that leaves the loop when the counter reaches its cap (e.g., `MAX_ATTEMPTS`).
- **Option C (Incorrect):** Both `Notes.md` and `video_summary.md` state that sub-nodes inside nodes are not recommended, and `AgentExecutor` is separate from `StateGraph`.
- **Option D (Incorrect):** An unmapped router label crashes the graph with `KeyError` rather than providing a clean exit branch.

</details>

---

### 20. Question

In `Pre-Read.md` Section 3d ("End-State Standard"), what does the "Electrical Inspection" analogy mean by saying "the inspection is done with the fault deliberately switched on"?

- [ ] **A.** You should disable `compile()` checks so broken edges can be tested in production
- [ ] **B.** You must test not only the happy path, but also the retry-then-pass path and the retries-exhausted (fallback) path to confirm every circuit breaker and branch works as predicted
- [ ] **C.** You should intentionally pass `None` for the `TypedDict` schema to trigger `KeyError` in production
- [ ] **D.** You must deploy the graph to Kubernetes before running `invoke()` locally

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `compile()` is the safety check itself and cannot be bypassed for a runnable `StateGraph`.
- **Option B (Correct):** Line 8 of the End-State Standard requires passing three runs: happy, retry-then-pass, and retries exhausted. Testing only the happy path misses endless loops and unreachable fallback nodes.
- **Option C (Incorrect):** Deliberately causing `KeyError` from missing initial keys is a bug (Problem #2), not the End-State Standard.
- **Option D (Incorrect):** Local verification of all three graph paths happens before deployment.

</details>

---

### 21. Question

Which of the following practices are explicitly recommended in `Notes.md` under design principles and real-world considerations? (Choose all that apply)

- [ ] **A.** Keep conditional business rules in edge routing functions outside the LLM
- [ ] **B.** Avoid nesting sub-nodes inside another node; represent distinct steps as separate nodes
- [ ] **C.** Validate LLM outputs (for example with Pydantic `Literal` fields) to prevent hallucinated categories
- [ ] **D.** Omit `END` edges whenever a retry loop exists so the graph terminates automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Notes.md` highlights "Conditional logic outside LLM: Complex business rules implemented as edge functions, not LLM requests."
- **Option B (Correct):** `Notes.md` explicitly states: "Creating sub-nodes inside the technical or general node is not recommended... Subnodes within nodes are not recommended; use separate nodes instead."
- **Option C (Correct):** `Notes.md` recommends validating LLM outputs (e.g., Pydantic model restricted to `Literal` allowed values) alongside retry loops.
- **Option D (Incorrect):** `END` is mandatory in LangGraph; omitting outgoing edges creates silent dead-end stops or infinite loops.

</details>

---

### 22. Question

In `Notes.md`, why can a retry loop around a classifier node actually succeed on a second or third attempt after the LLM initially outputs an invalid category?

- [ ] **A.** Because `StateGraph` automatically switches the OpenRouter API key to a larger model on attempt 2
- [ ] **B.** Because re-running gives the LLM another chance to self-correct, similar to how chain-of-thought prompting lets a model refine its reasoning
- [ ] **C.** Because `compile()` rewrites the prompt template after every failed edge transition
- [ ] **D.** Because `give_up` edits the prompt in place before `classify` runs again

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangGraph does not silently change the configured LLM model between retries.
- **Option B (Correct):** `Notes.md` explains that sending the request back for another try gives the LLM another chance to correct a mistake, analogous to chain-of-thought reasoning improving on subsequent attempts.
- **Option C (Incorrect):** `compile()` runs once before `invoke()` and never mutates prompts.
- **Option D (Incorrect):** `give_up` only executes after retries are exhausted and routes directly to `END`.

</details>

---

### 23. Question

What is the primary role of **LangSmith** as described in `Notes.md`?

- [ ] **A.** It replaces `StateGraph` and `TypedDict` in Python 3.12+
- [ ] **B.** It is a platform/tool for debugging, testing, evaluating, and deploying LLM applications, especially useful for evaluation and benchmarking
- [ ] **C.** It acts as a Docker container runtime replacing Kubernetes
- [ ] **D.** It is the mandatory checkpointer required to call `graph.invoke()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangSmith complements LangChain/LangGraph workflows; it does not replace `StateGraph` or `TypedDict`.
- **Option B (Correct):** `Notes.md` ("LangSmith and deployment") defines LangSmith as a tool for debugging, testing, evaluating, and deploying LLM applications, shining at evaluation and benchmarking.
- **Option C (Incorrect):** Docker, Kubernetes, Jenkins, and AWS ECS/Fargate are listed separately as DevOps/MLOps container and deployment tools.
- **Option D (Incorrect):** `graph.invoke()` works directly after `builder.compile()` without requiring LangSmith.

</details>

---

### 24. Question

According to `Notes.md`, which tools and platforms are typically part of the production deployment pipeline for an orchestrated agent (usually handled by an ML or MLOps engineer)? (Choose all that apply)

- [ ] **A.** Docker to package the application into a container image
- [ ] **B.** Kubernetes and Jenkins for orchestration and CI/CD automation
- [ ] **C.** Cloud compute services such as AWS ECS (Elastic Container Service) or Fargate
- [ ] **D.** Replacing all Python edges with SQL triggers inside ChromaDB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Notes.md` lists building a Docker image of the application as the first deployment step.
- **Option B (Correct):** `Notes.md` specifically mentions Kubernetes and Jenkins for orchestration and automation.
- **Option C (Correct):** `Notes.md` names Amazon's ECS (Elastic Container Service) or the lighter Fargate for cloud deployment.
- **Option D (Incorrect):** ChromaDB is a vector store used by retriever nodes, not a workflow engine with SQL triggers.

</details>

---

### 25. Question

In `Pre-Read.md` Section 3c Step 4, what is the difference between `START` and `set_entry_point("classify")` in LangGraph?

- [ ] **A.** `builder.add_edge(START, "classify")` and `builder.set_entry_point("classify")` serve the same purpose of defining which node executes first when the graph is invoked
- [ ] **B.** `START` can only connect to `END`, whereas `set_entry_point` connects to functions
- [ ] **C.** `set_entry_point` automatically compiles the graph without needing `builder.compile()`
- [ ] **D.** `START` skips the initial state dictionary passed to `invoke()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `add_edge(START, node_name)` (used in `Pre-Read.md`) and `set_entry_point(node_name)` (used in `Notes.md` and the notebook) designate the entry node where execution begins.
- **Option B (Incorrect):** `START` is the graph's entry sentinel and connects to your first worker node(s).
- **Option C (Incorrect):** `builder.compile()` is always required regardless of whether `add_edge(START, ...)` or `set_entry_point(...)` is used.
- **Option D (Incorrect):** Both entry mechanisms pass the initial state from `invoke()` directly to the entry node.

</details>

---
### 26. Question

In `Notes.md`, what does the statement "State is immutable between node executions but updated after each node completion" describe?

- [ ] **A.** Nodes cannot read state keys during execution
- [ ] **B.** Each node receives the current snapshot of state, runs its logic, and returns a dictionary of changes that LangGraph merges into the shared state once the node finishes
- [ ] **C.** State is permanently frozen after the entry node runs and cannot change in subsequent nodes
- [ ] **D.** Every `TypedDict` field must be wrapped in Python's `frozenset`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Nodes explicitly read `state[...]` keys as their input.
- **Option B (Correct):** As explained in `video_summary.md` and `Notes.md`, state stays consistent while a node executes and is updated via the returned update dict upon node completion.
- **Option C (Incorrect):** Subsequent nodes update state fields as they complete; only the snapshot seen inside a single node execution is updated cleanly after return.
- **Option D (Incorrect):** `TypedDict` uses standard Python types (`str`, `int`, `Optional[str]`, `Annotated[list, operator.add]`), not `frozenset`.

</details>

---

### 27. Question

Which sequence correctly orders the five-step graph-building workflow described in `Notes.md`?

- [ ] **A.** Compile graph → Add nodes → Define State → Add edges → Set entry point
- [ ] **B.** Define State (`TypedDict`) → Create node functions → Initialize `StateGraph` and add nodes + set entry point → Add normal/conditional edges to `END` → Compile and invoke
- [ ] **C.** Invoke graph → Add conditional edges → Define `TypedDict` → Compile graph
- [ ] **D.** Set entry point → Define `Optional` fields → Call `draw_mermaid()` → Register nodes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** You cannot compile a graph before defining the state, nodes, and edges.
- **Option B (Correct):** `Notes.md` ("Building a LangGraph Workflow") lays out the exact sequence: Step 1 Define State, Step 2 Create Nodes, Step 3 Initialize Graph (`StateGraph`, `add_node`, `set_entry_point`), Step 4 Add Edges (normal and conditional to `END`), Step 5 Compile and Execute (`compile()`, `invoke()`).
- **Option C (Incorrect):** `invoke()` is only available on the compiled graph at the final step.
- **Option D (Incorrect):** Nodes must be added before edges/visualizations, and state must be defined before creating `StateGraph`.

</details>

---

### 28. Question

Look at the Pre-Read's 8-point End-State Standard (Section 3d). Which checks verify structural wiring and routing completeness before you even inspect LLM output quality? (Choose all that apply)

- [ ] **A.** Every state key is declared in one `TypedDict` so no key is invented inside a node
- [ ] **B.** Every node is reachable from `START` via an incoming edge in the drawn graph
- [ ] **C.** Every path ends at `END` on purpose, leaving no node without an outgoing edge
- [ ] **D.** Every router return value is a key in its path map

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Check #2 ensures all keys live in one `TypedDict`, preventing dropped misspelt keys.
- **Option B (Correct):** Check #4 catches unreachable/orphaned nodes like `manual_review` in the broken invoice example.
- **Option C (Correct):** Check #5 catches dead-end nodes that quietly stop early without reaching `END`.
- **Option D (Correct):** Check #6 prevents runtime `KeyError` when a router emits an unmapped label.

</details>

---

### 29. Question

How can you visually inspect the actual nodes and edges you wired in a compiled LangGraph application `app` according to Section 3c Step 7 of the Pre-Read?

- [ ] **A.** `print(app.get_graph().draw_mermaid())`
- [ ] **B.** `print(app.compile().to_mermaid())`
- [ ] **C.** `print(StateGraph.visualize(app))`
- [ ] **D.** `print(app.invoke({"mermaid": True}))`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section 3c Step 7 explicitly uses `print(app.get_graph().draw_mermaid())` so the Mermaid graph syntax can be pasted into any Mermaid viewer to verify wiring.
- **Option B (Incorrect):** `app` is already compiled; `app.compile()` and `.to_mermaid()` are not the Pre-Read API calls.
- **Option C (Incorrect):** `StateGraph.visualize()` is not a valid method shown in the course materials.
- **Option D (Incorrect):** Passing `{"mermaid": True}` to `invoke()` runs the graph workflow, not a diagram exporter.

</details>

---

### 30. Question

In `Pre-Read.md` Section 3c Step 7, why does the author distinguish between `builder` and `app = builder.compile()`?

- [ ] **A.** `builder` is only a blueprint/description of the graph and cannot be invoked; `compile()` validates wiring and produces the runnable graph object `app`
- [ ] **B.** `builder` runs on GPU while `app` runs on CPU
- [ ] **C.** `compile()` automatically deletes `TypedDict` keys that have default `None` values
- [ ] **D.** `builder` only stores edges, while `app` creates the node functions using an LLM

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As shown in Step 7 (`Before: builder (a description of the graph; it cannot run)` → `After: app = builder.compile() (a runnable graph with .invoke())`), `compile()` checks wiring and returns the runnable graph.
- **Option B (Incorrect):** `compile()` has nothing to do with CPU/GPU placement.
- **Option C (Incorrect):** `compile()` preserves the full `TypedDict` state schema.
- **Option D (Incorrect):** Both nodes and edges are registered on `builder` before `compile()` is called.

</details>

---

### 31. Question

Which statement best captures the metaphor in `Notes.md`: "the LLM is the hero of a film, and LangGraph is the hero's best friend who keeps the story on track"?

- [ ] **A.** LangGraph replaces the LLM completely so no prompts or API calls are needed
- [ ] **B.** The LLM still handles content/reasoning tasks inside nodes, while LangGraph enforces the overall plot (the explicit steps, branches, and state transitions)
- [ ] **C.** LangGraph forces the LLM to always output `"General"` regardless of the user's request
- [ ] **D.** The LLM edits the Python `StateGraph` edges dynamically during filming

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangGraph orchestrates LLM calls inside nodes rather than eliminating the LLM.
- **Option B (Correct):** `Notes.md` emphasizes that LangGraph does not replace LLM intelligence inside nodes; it controls the workflow structure and transitions so the story stays on track.
- **Option C (Incorrect):** Proper conditional routing sends requests to the category-specific node determined by state.
- **Option D (Incorrect):** Edges are defined in Python code by the developer, not rewritten by the LLM at runtime.

</details>

---

### 32. Question

In `Pre-Read.md` Section 3c Step 1, a team is evaluating whether to use `AgentExecutor` or `LangGraph`. Which of the following scenarios require `LangGraph`? (Choose all that apply)

- [ ] **A.** A policy retriever must always run before answer generation, and the draft must always pass a faithfulness check before reaching the user
- [ ] **B.** A classifier output must branch to different response handlers depending on whether the category is valid, invalid with retries left, or exhausted
- [ ] **C.** An invoice extractor must retry up to 2 times if `amount` is not a `float`, then escalate to `manual_review`
- [ ] **D.** A standalone single-turn math calculator where the LLM simply picks tools in any order until done

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Fixed required ordering of steps (retrieve → generate → check) meets Criterion 1 for LangGraph.
- **Option B (Correct):** Conditional branching based on state results meets Criterion 2 for LangGraph.
- **Option C (Correct):** A step needing its own retry cap (`MAX_ATTEMPTS = 2`) and dedicated fallback (`manual_review`) meets Criterion 3 for LangGraph.
- **Option D (Incorrect):** Open-ended tool use like solving math problems without fixed step order or per-loop fallback is explicitly listed in `Notes.md` and `Pre-Read.md` as a good fit for `AgentExecutor`.

</details>

---

### 33. Question

In `Pre-Read.md` Section 3c Step 3, why does the author state: "Copy key names from the state class instead of typing them from memory"?

- [ ] **A.** Because `TypedDict` throws a `SyntaxError` if two files spell a key differently
- [ ] **B.** Because returning a misspelt key like `{"drfat": answer}` raises no exception—LangGraph silently drops the update and leaves the real `"draft"` key untouched
- [ ] **C.** Because Python automatically renames `TypedDict` keys to lowercase at compile time
- [ ] **D.** Because `compile()` converts misspelt keys into `END` transitions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python dictionaries accept any string key at runtime without a `SyntaxError`.
- **Option B (Correct):** Problem #4 in Section 3b ("Misspelt key") explains that a typo in a node's returned dictionary raises no error; the intended key stays stale or missing, causing subtle downstream failures.
- **Option C (Incorrect):** Python does not lowercase `TypedDict` keys.
- **Option D (Incorrect):** Misspelt keys do not create `END` edges; they are simply ignored by the state schema channels.

</details>

---

### 34. Question

When comparing `AgentExecutor` and `LangGraph` across five dimensions in `Notes.md` and `Pre-Read.md`, which statements are accurate? (Choose all that apply)

- [ ] **A.** In `AgentExecutor`, retries stop via a single global `max_iterations` cap; in `LangGraph`, you define explicit counters per loop
- [ ] **B.** In `AgentExecutor`, data lives in a scratchpad of thoughts/observations; in `LangGraph`, data lives in a typed shared state
- [ ] **C.** In `AgentExecutor`, debugging an error inside the loop is harder than in `LangGraph`, where each node execution and state change is inspectable
- [ ] **D.** In `LangGraph`, the LLM is prevented from ever running inside a node

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Step 1 compares `max_iterations` (one global cap) in `AgentExecutor` vs your own per-loop counter in `LangGraph`.
- **Option B (Correct):** `AgentExecutor` relies on a ReAct scratchpad, whereas `LangGraph` uses an explicit `TypedDict` state.
- **Option C (Correct):** `Notes.md` highlights that ReAct loops are hard to trace, while LangGraph makes it easy to see which node ran and what it updated.
- **Option D (Incorrect):** Nodes routinely call LLMs (e.g., `classify_request`, `generate`) to perform content tasks.

</details>

---

### 35. Question

In `Pre-Read.md` Section 3c Step 4, what happens if a developer adds a node `"check"` with `builder.add_node("check", check)` and wires an edge into `"check"`, but forgets to add any outgoing edge (neither `add_edge` nor `add_conditional_edges`) from `"check"`?

- [ ] **A.** `compile()` immediately raises `ValueError: Dead-end node 'check'`
- [ ] **B.** `compile()` succeeds and raises no error, and when `invoke()` runs, execution quietly stops after `"check"` without reaching `END` or raising an exception
- [ ] **C.** LangGraph automatically loops `"check"` back to `START` forever until `GraphRecursionError`
- [ ] **D.** LangGraph raises `KeyError: 'END'` during `add_node`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Section 3b Problem #7 and Step 4 explicitly note that a dead-end node raises **no error at all** at `compile()`.
- **Option B (Correct):** A node with no outgoing edge quietly ends the run right after that node executes, without raising an error—which is why End-State Standard Check #5 requires verifying every path ends at `END` on purpose.
- **Option C (Incorrect):** LangGraph does not invent backwards edges on dead-end nodes.
- **Option D (Incorrect):** `add_node` only registers the node name and function; it does not check outgoing edges.

</details>

---

### 36. Question

In `Notes.md` ("Designing flows with conditional paths"), consider the full customer-support ticket workflow before code is written:
1. Start passes the request to a classifier.
2. Conditional decision routes billing issues to the billing node and technical issues to the technical node.
3. Both paths merge at a create-ticket node.
4. After ticket creation, a conditional edge checks ticket priority.
5. Urgent tickets go straight to the technical department with the ticket number; non-urgent tickets end after giving the customer the ticket number and a 24-hour resolution notice.

If the technical department later asks the customer for more information, how should the workflow handle that update according to `Notes.md`?

- [ ] **A.** Re-run the entire workflow from `START` to create a brand-new ticket number
- [ ] **B.** Skip ticket creation and route directly to the update step on the existing ticket
- [ ] **C.** Route the ticket to `give_up` because priority can only be checked once
- [ ] **D.** Switch from `StateGraph` back to `AgentExecutor` mid-run

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Creating a duplicate ticket when additional info arrives breaks the ticket lifecycle.
- **Option B (Correct):** `Notes.md` explicitly states: "If the technical department later asks for more information, the flow doesn't create a new ticket. It goes directly to the update step."
- **Option C (Incorrect):** `give_up` is for exhausted retries/unclassifiable requests, not normal ticket updates.
- **Option D (Incorrect):** Explicit graph edges handle follow-up state routing inside LangGraph.

</details>

---

### 37. Question

A customer emails support: "I was charged twice for my subscription AND my internet connection is completely down." According to `Notes.md`, why does this realistic edge case motivate adding a retry loop with `VALID_CATEGORIES`?

- [ ] **A.** Because mixed complaints can confuse the LLM into oscillating between `"Refund"` and `"Technical"` or hallucinating an unmapped category like `"Both"`
- [ ] **B.** Because `TypedDict` crashes whenever `request_text` contains the word `"AND"`
- [ ] **C.** Because OpenRouter blocks prompts longer than 10 words
- [ ] **D.** Because `respond_refund` and `respond_technical` automatically merge into `"Both"` if neither matches

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` uses this exact example ("charged twice and their internet connection is down"): the model might reply `"Refund"`, `"Technical"`, or invent `"Both"`, for which no response node exists—so checking `category in VALID_CATEGORIES` and retrying (up to 3 attempts before `give_up`) prevents broken routing.
- **Option B (Incorrect):** `request_text: str` accepts any string content without error.
- **Option C (Incorrect):** OpenRouter handles normal paragraph-length prompts without issue.
- **Option D (Incorrect):** Separate nodes never auto-merge; an unmapped `"both"` string would trigger fallback or `KeyError` without validation/retry logic.

</details>

---

### 38. Question

In `Pre-Read.md` Section 3e ("Worked Example — Before/After"), a finance team wants a workflow that extracts `vendor` and `amount` from an invoice, validates `isinstance(amount, float)`, retries extraction if validation fails, and routes to `manual_review` after 2 failed attempts.

Why did the broken version in 3e hide problems #4 (endless retry) and #5 (unreachable `manual_review` node) when tested only on a `"clean invoice"`?

- [ ] **A.** Because a clean invoice validates on the very first attempt (`valid=True`), taking only the `"ok" -> "save" -> END` path and never exercising the retry loop or `manual_review` fallback
- [ ] **B.** Because `compile()` disables `manual_review` whenever the input string contains `"clean"`
- [ ] **C.** Because Python skips type checks for strings shorter than 20 characters
- [ ] **D.** Because `"clean invoice"` automatically sets `attempts = 2` on `START`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As noted at the bottom of Section 3e, problems 4 and 5 never appear on a happy-path clean invoice because `valid` is immediately `True`, so the `"retry"` loop and `"give_up"` branch are never entered.
- **Option B (Incorrect):** `compile()` has no awareness of runtime input text values like `"clean"`.
- **Option C (Incorrect):** `isinstance(amount, float)` checks the Python runtime type regardless of string length.
- **Option D (Incorrect):** `attempts` is passed in `invoke()`, not modified by the invoice text itself.

</details>

---

### 39. Question

Suppose a teammate builds a food-delivery support workflow (Exercise 3 in `Pre-Read.md`) for "an item is missing from my order" complaints with these business rules:
- Look up the order; if lookup fails, retry at most 2 times, then ask the customer to re-enter the order ID and stop.
- If found, order total < 500, and order age < 24 hours → issue refund automatically.
- Otherwise → hand the case to a human agent.

Which of the following node/edge designs accurately implement these rules in LangGraph? (Choose all that apply)

- [ ] **A.** Store an `attempts: int` counter in state and increment it inside the `lookup_order` node on each lookup try
- [ ] **B.** Use a conditional edge after `lookup_order` with labels such as `"found"`, `"retry"` (only while `attempts < 2` or capped at 2), and `"ask_reenter"` routing to a node that asks for the order ID and leads to `END`
- [ ] **C.** Put the `< 500` and `< 24 hours` refund-eligibility rule inside a Python conditional router function rather than asking the LLM to guess whether to refund
- [ ] **D.** Let `AgentExecutor` decide randomly whether to retry 1 time or 10 times before checking order age

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Incrementing `attempts` in state inside the retried `lookup_order` node ensures the loop is bounded.
- **Option B (Correct):** Branching on found vs retry (within the 2-retry limit) vs re-enter prompt → `END` captures the lookup branch cleanly.
- **Option C (Correct):** Deterministic business rules (`amount < 500` and `hours < 24`) belong in Python edge/routing logic outside the LLM (`Notes.md`: "Complex business rules implemented as edge functions, not LLM requests").
- **Option D (Incorrect):** Leaving retry limits to `AgentExecutor` violates the operations team's strict 2-retry cap and deterministic refund rules.

</details>

---

### 40. Question

In `Pre-Read.md` Section 3c, Meera's Helpdesk graph (`HelpdeskState`) has four nodes: `retrieve`, `generate`, `check`, and `fallback`. Suppose `generate` updates `draft` and increments `attempts`, and `check` sets `grounded` to `False` on attempt 1, `False` on attempt 2, and `True` on attempt 3 (`MAX_ATTEMPTS = 3`).

Which node runs immediately after `check` on attempt 3?

- [ ] **A.** `generate` (because `attempts >= 3` triggers one more retry)
- [ ] **B.** `fallback` (because `attempts == MAX_ATTEMPTS`)
- [ ] **C.** `END` (because `route_after_check` checks `if state["grounded"]: return "done"` first, mapping `"done"` to `END`)
- [ ] **D.** `retrieve` (to fetch fresh policy context)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Even if ungrounded, `attempts >= MAX_ATTEMPTS` would return `"give_up"`, never `"retry"`.
- **Option B (Incorrect):** `route_after_check` evaluates `if state["grounded"]: return "done"` **before** checking `if state["attempts"] >= MAX_ATTEMPTS:`. Since attempt 3 succeeded (`grounded == True`), it returns `"done"`.
- **Option C (Correct):** Because `grounded` became `True` on attempt 3, `"done"` maps directly to `END`, saving the valid draft without falling back to `fallback`.
- **Option D (Incorrect):** No edge leads from `check` back to `retrieve`.

</details>

---

### 41. Question

Consider a variation of `route_after_check` in `HelpdeskState` where a developer accidentally swaps the order of the two `if` checks:

```python
MAX_ATTEMPTS = 3

def route_after_check_buggy(state: HelpdeskState) -> str:
    if state["attempts"] >= MAX_ATTEMPTS:
        return "give_up"
    if state["grounded"]:
        return "done"
    return "retry"
```

What happens when `generate` produces a valid, grounded answer (`grounded=True`) on its **3rd and final attempt** (`attempts == 3`)?

- [ ] **A.** The graph returns `"done"` and saves the grounded answer at `END`
- [ ] **B.** The graph ignores `grounded=True`, routes to `"give_up"` (`fallback`), and discards the valid answer
- [ ] **C.** `compile()` rejects the router for checking `attempts` before `grounded`
- [ ] **D.** The graph retries a 4th time to confirm `grounded`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `attempts >= MAX_ATTEMPTS` (`3 >= 3`) is checked first, the function returns `"give_up"` before ever inspecting `state["grounded"]`.
- **Option B (Correct):** Swapping the conditions causes a valid answer produced on the last allowed attempt to be thrown away and replaced by the fallback message!
- **Option C (Incorrect):** `compile()` does not analyze `if`-statement ordering inside Python router functions.
- **Option D (Incorrect):** No path returns `"retry"` when `attempts >= MAX_ATTEMPTS`.

</details>

---

### 42. Question

A team uses LangGraph for a RAGAS-checked support pipeline (referencing Sessions 16.3–18.1 and Section 1/3a of the Pre-Read). Which prior course modules can be wired directly as nodes in a single `StateGraph` without rewriting their internal logic? (Choose all that apply)

- [ ] **A.** A ChromaDB or FAISS policy retriever node
- [ ] **B.** A Pydantic structured-output extractor node
- [ ] **C.** A RAGAS-style faithfulness / guardrail checker node
- [ ] **D.** A fallback human-handoff notification node

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Pre-Read Section 3a and 3c Step 3 explicitly mention wrapping the Session 16.3 ChromaDB retriever inside the `retrieve` node.
- **Option B (Correct):** Pre-Read Section 3e explicitly links the `extract` node to the Session 14.3 structured-output task, and `Notes.md` mentions Pydantic validation.
- **Option C (Correct):** Pre-Read Section 1 and 3a/3c explicitly mention turning RAGAS checks and guardrails from Sessions 17.2–18.1 into graph nodes (e.g., `check`).
- **Option D (Correct):** `fallback` / `give_up` / `manual_review` nodes handle escalated outputs cleanly at the end of exhausted retries.

</details>

---

### 43. Question

Suppose a developer builds a one-step FAQ lookup where a user asks a question, one LLM call summarizes the top retrieved snippet, and the answer is returned immediately—with no fixed multi-step pipeline, no pass/fail branch, and no per-step retry loop.

Based on Section 3b and 3c Step 1 of the Pre-Read, what is the likely outcome of implementing this as a `StateGraph`?

- [ ] **A.** `StateGraph` refuses to compile graphs with fewer than 3 nodes
- [ ] **B.** It falls under Problem #1 ("Wrong tool for the job"): extra boilerplate code with no orchestration benefit over a simpler chain or `AgentExecutor`
- [ ] **C.** It automatically converts into a ReAct loop at runtime
- [ ] **D.** It throws `GraphRecursionError` after 1 step

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A `StateGraph` compiles fine with even 1 or 2 nodes (e.g., the 2-node hello-world graph in `Notes.md`).
- **Option B (Correct):** Pre-Read Table 3b row #1 ("Choice: Wrong tool for the job") gives the exact example: "One-step FAQ lookup built as a graph -> More code, no benefit."
- **Option C (Incorrect):** A `StateGraph` executes its explicit edges; it never turns into a ReAct agent automatically.
- **Option D (Incorrect):** A linear 1-node or 2-node graph finishes in 1–2 steps cleanly without recursion errors.

</details>

---

### 44. Question

In `Notes.md`, a teammate proposes nesting three sub-nodes (`parse_error_code`, `check_logs`, `draft_patch`) *inside* the `respond_technical` node function using an internal hidden sub-loop instead of adding them to the main `StateGraph`.

Why does `Notes.md` advise against nesting sub-nodes inside a node?

- [ ] **A.** Python prohibits calling helper functions inside LangGraph nodes
- [ ] **B.** Nesting sub-nodes inside a single node hides intermediate state changes and transitions, undermining LangGraph's step-by-step traceability and debugging; separate steps should be separate nodes in the graph
- [ ] **C.** `compile()` raises `ValueError` whenever a node function has more than 5 lines of code
- [ ] **D.** Nested sub-nodes always double the OpenRouter API billing rate

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python allows helper calls, so the restriction is architectural/design guidance rather than a syntax error.
- **Option B (Correct):** `Notes.md` states: "Creating sub-nodes inside the technical or general node is not recommended... Subnodes within nodes are not recommended; use separate nodes instead," because separate nodes keep every transition and state update explicitly traceable.
- **Option C (Incorrect):** `compile()` does not inspect function line counts.
- **Option D (Incorrect):** API pricing depends on tokens/model calls, not function nesting.

</details>

---

### 45. Question

In `Pre-Read.md` Section 3c Step 2 & Exercise 4, a developer adds an audit key `log` to track every node that executes. Which of the following behaviors will occur if `log` is declared as `log: list` (without `Annotated[list, operator.add]`) and nodes `a`, `b`, `c` each return `{"log": ["node_name"]}`? (Choose all that apply)

- [ ] **A.** `compile()` and `invoke()` succeed without raising any exception
- [ ] **B.** Each node overwrites `state["log"]` with its own single-element list
- [ ] **C.** The final state contains `{'log': ['c']}` instead of `['a', 'b', 'c']`
- [ ] **D.** LangGraph raises `TypeError: cannot concatenate lists without reducer`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Problem #5 ("Overwritten list") is explicitly highlighted in Section 3b as a silent failure with no error raised.
- **Option B (Correct):** LangGraph's default channel update behavior replaces the previous value of a key when a node returns a new value for that key.
- **Option C (Correct):** As shown in Exercise 4 (`Actual: {'log': ['checked']}`), only the last executed node's entry survives.
- **Option D (Incorrect):** No `TypeError` is raised; LangGraph simply performs standard key replacement.

</details>

---

### 46. Question

In the `InvoiceState` example (`Pre-Read.md` Section 3e), why does `extract` use `outputs[min(state["attempts"], len(outputs) - 1)]` when simulating `FAKE_LLM`?

- [ ] **A.** To start indexing `outputs` at `1` on the first run and skip index `0`
- [ ] **B.** To select index `0` on attempt 1 (while `state["attempts"]` is `0`), index `1` on attempt 2, and safely clamp to the last element instead of raising `IndexError` if `attempts` exceeds `len(outputs) - 1`
- [ ] **C.** To decrement `state["attempts"]` back to `0` on `"unreadable scan"`
- [ ] **D.** Because LangGraph requires every node to call `min()` on `TypedDict` integers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** When `attempts` starts at `0`, `min(0, len(outputs) - 1)` selects index `0` (the first simulated LLM output).
- **Option B (Correct):** `"unreadable scan"` in `FAKE_LLM` has only 1 item (`len(outputs) == 1`). On the second call (`state["attempts"] == 1`), `min(1, 0)` evaluates to `0`, preventing `IndexError` while keeping the simulated output invalid.
- **Option C (Incorrect):** `extract` returns `"attempts": state["attempts"] + 1`, so `attempts` increases monotonically.
- **Option D (Incorrect):** `min()` is simply a safe indexing guard in the `FAKE_LLM` test harness.

</details>

---

### 47. Question

Suppose a customer support graph has `VALID_CATEGORIES = {"REFUND", "TECHNICAL", "GENERAL"}`, and the LLM node `classify_with_tracking` forgets `.upper()` and returns `"Refund"` (mixed case), while `route_after_classification` checks `if state["category"] not in VALID_CATEGORIES:`.

What happens when `"Refund"` is returned for a valid refund request?

- [ ] **A.** Python's set lookup treats `"Refund"` as equal to `"REFUND"` and routes directly to `respond_refund`
- [ ] **B.** `"Refund" not in {"REFUND", "TECHNICAL", "GENERAL"}` evaluates to `True`, causing unnecessary retries up to `MAX_ATTEMPTS` and eventually routing to `give_up`
- [ ] **C.** `TypedDict` automatically uppercases string values when merging node outputs
- [ ] **D.** `route_after_classification` raises `ValueError: case mismatch`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python string membership in a `set` is strictly case-sensitive (`"Refund" != "REFUND"`).
- **Option B (Correct):** Because `"Refund"` is not in `VALID_CATEGORIES`, the router treats a valid classification as invalid, wastes LLM retries, and routes to `give_up` if the LLM keeps returning `"Refund"`. That is why the notebook uses `.strip().upper()` (and `Notes.md` uses `.strip().lower()` paired with lowercase sets).
- **Option C (Incorrect):** `TypedDict` never transforms string casing.
- **Option D (Incorrect):** No `ValueError` is raised; the normal retry/give-up branches execute.

</details>

---

### 48. Question

Which of the following modifications would prevent an LLM from ever hallucinating an invalid category string like `"BOTH"` in the first place, according to `Notes.md`?

- [ ] **A.** Using a Pydantic model whose category field is restricted to `Literal["Refund", "Technical", "General"]` (structured output) alongside or before routing
- [ ] **B.** Setting `recursion_limit=1000`
- [ ] **C.** Removing `give_up` from the graph
- [ ] **D.** Changing `TypedDict` to a Python `set`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` explicitly recommends: "Another option is a Pydantic model whose field is restricted to a `Literal` of the allowed values," and repeats in Real-World Considerations: "Validation of LLM outputs (via Pydantic) prevents invalid categories."
- **Option B (Incorrect):** Raising `recursion_limit` only lets a failing loop burn more API calls before crashing.
- **Option C (Incorrect):** Removing `give_up` removes your safety fallback and would cause `KeyError` if the router returns `"give_up"`.
- **Option D (Incorrect):** `StateGraph` requires a typed schema like `TypedDict`, not a `set`.

</details>

---

### 49. Question

In `video_summary.md`, what distinguishes the state updates across the four stages of the ticket-classifier example (`Initial state` → `Classifier stage` → `Response stage` → `Status stage`)? (Choose all that apply)

- [ ] **A.** Initially `ticket` and `customer email` are populated while `category`, `response`, and `ticket status` are blank
- [ ] **B.** After the Classifier stage, `category` is populated (e.g., `"billing"`), while `response` and `ticket status` remain blank
- [ ] **C.** After the Status stage, all five fields are populated and traceable to the stage that produced them
- [ ] **D.** The Response stage clears `category` back to `None` before writing `response`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `Notes.md` (table in "Watching state change") and `video_summary.md` list `category`, `response`, and `ticket status` as initially blank/empty.
- **Option B (Correct):** Each stage updates only its own field (`category` first, then `response`, then `ticket status`).
- **Option C (Correct):** By the final stage, nothing is blank and every field value is traceable to the stage that wrote it.
- **Option D (Incorrect):** LangGraph merges partial updates, preserving `category` when `response` is written.

</details>

---

### 50. Question

A student implements `SupportState` from the notebook, runs `result = graph.invoke(initial_state)`, and then runs `print(initial_state)` in Cell 4. Why does `initial_state["category"]` still print `None` even though `result["category"]` printed `'REFUND'`?

- [ ] **A.** Because `graph.invoke(initial_state)` did not mutate the caller's `initial_state` dict in place; it returned a new final state dict `result`
- [ ] **B.** Because `classify_request` forgot to return `{"category": category}`
- [ ] **C.** Because `END` erases all keys in `initial_state` on exit
- [ ] **D.** Because Cell 4 ran before Cell 3 in the notebook output

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 3 outputs `result` with `'category': 'REFUND'`, and Cell 4 immediately prints `initial_state` showing `'category': None`, proving that LangGraph keeps `initial_state` untouched and returns the updated state as a separate dictionary (`result`).
- **Option B (Incorrect):** `classify_request` returned `{'category': 'REFUND'}`, which is visible in `result`.
- **Option C (Incorrect):** `END` does not erase `initial_state`; `initial_state` was never mutated by `invoke()`.
- **Option D (Incorrect):** Cell 4 ran sequentially after Cell 3 specifically to demonstrate non-mutation of the input dict.

</details>

---
### 51. Question

Review snippet A from Exercise 1 of `Pre-Read.md`:

```python
def summarise(state):
    state["summary"] = "Customer wants a refund."
```

Which problem from the 3b troubleshooting table does this snippet demonstrate, and how does it behave at runtime?

- [ ] **A.** Problem #3 (Lost update) — raises no error, and downstream nodes still see the old `summary` value
- [ ] **B.** Problem #4 (Misspelt key) — raises `KeyError` during `compile()`
- [ ] **C.** Problem #2 (Missing start value) — raises `KeyError: 'summary'` at `START`
- [ ] **D.** Problem #6 (Unknown node name) — raises `ValueError` at `compile()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `summarise` mutates `state["summary"]` in place and returns `None` instead of `{"summary": ...}`. Per Section 3b #3, LangGraph drops the in-place edit silently without raising any error.
- **Option B (Incorrect):** `"summary"` is not shown to be misspelt; the bug is missing the `return {...}` dictionary.
- **Option C (Incorrect):** Assigning `state["summary"] = ...` does not read `"summary"` before writing, so it would not raise `KeyError` at `START`.
- **Option D (Incorrect):** This snippet shows a node function body, not an `add_edge` call to an unregistered node.

</details>

---

### 52. Question

Review snippet B from Exercise 1 of `Pre-Read.md`:

```python
def route(state):
    return "escalate" if state["angry"] else "ok"

builder.add_conditional_edges("classify", route, {"ok": END, "retry": "classify"})
```

What happens when `compile()` and `invoke({"angry": True})` are executed on this graph?

- [ ] **A.** `compile()` immediately raises `ValueError: Unmapped route 'escalate'`
- [ ] **B.** `compile()` succeeds, and `invoke({"angry": True})` fails silently by returning `None`
- [ ] **C.** `compile()` succeeds, and `invoke({"angry": True})` raises `KeyError: 'escalate'` at runtime (Problem #8: Unmapped route)
- [ ] **D.** `invoke({"angry": True})` automatically routes `"escalate"` to `END`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `compile()` cannot inspect Python runtime return values inside `route(state)` to verify every possible string it might return.
- **Option B (Incorrect):** Unmapped routes do not fail silently—they raise a `KeyError` when LangGraph looks up the returned label in the path map.
- **Option C (Correct):** When `state["angry"]` is `True`, `route` returns `"escalate"`, which is missing from `{"ok": END, "retry": "classify"}`, triggering Problem #8 (`KeyError: 'escalate'`).
- **Option D (Incorrect):** LangGraph never guesses `END` for an unmapped conditional edge label.

</details>

---

### 53. Question

Review snippets C and D from Exercise 1 of `Pre-Read.md`:

```python
# C
builder.add_node("reviewer", review_draft)
builder.add_edge("draft", "review")

# D
def route(state):
    return "pass" if state["score"] >= 0.8 else "redo"

builder.add_conditional_edges("grade", route, {"pass": END, "redo": "draft"})
```

Which statements accurately compare snippets C and D? (Choose all that apply)

- [ ] **A.** Snippet C fails at `compile()` with `ValueError` (Problem #6: Unknown node name) because the node was registered as `"reviewer"`, not `"review"`
- [ ] **B.** Snippet D is a valid conditional edge setup as long as `"grade"` and `"draft"` are registered node names
- [ ] **C.** Snippet C fails silently during `invoke()` without raising any error
- [ ] **D.** Snippet D raises `KeyError: 'redo'` whenever `state["score"] < 0.8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** In Snippet C, `"reviewer"` was registered, but `add_edge` targets `"review"`, causing `ValueError` at `compile()`.
- **Option B (Correct):** In Snippet D, `route` only returns `"pass"` or `"redo"`, both of which exist in `{"pass": END, "redo": "draft"}`. Note that if `"redo"` loops back to `"draft"`, a retry counter + exit branch would still be needed if `score` can stay `< 0.8`.
- **Option C (Incorrect):** Unknown node names fail loudly at `compile()`, not silently during `invoke()`.
- **Option D (Incorrect):** `"redo"` is explicitly mapped in the path map dictionary.

</details>

---

### 54. Question

In `Pre-Read.md` Section 3d ("End-State Standard"), why is "It ran once without an error" explicitly rejected as a completion criterion? (Choose all that apply)

- [ ] **A.** Four common graph defects (lost updates, misspelt keys, overwritten lists, and dead-end nodes) raise no error at all
- [ ] **B.** A single happy-path run never exercises retry caps or fallback nodes (`give_up` / `manual_review`)
- [ ] **C.** An unmapped route label on an error branch will not raise `KeyError` until that specific failing branch is actually triggered
- [ ] **D.** `compile()` only runs during the second call to `invoke()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Section 3b warns that Problems #3, #4, #5, and #7 produce wrong results silently with zero exceptions.
- **Option B (Correct):** As seen in the broken `InvoiceState` example, endless retries and unreachable `manual_review` nodes stay hidden if you only test a clean happy-path invoice.
- **Option C (Correct):** Unmapped router keys (like `"stop"` in Exercise 2 or `"give_up"` in 3b #8) only crash when runtime conditions actually enter that branch.
- **Option D (Incorrect):** `compile()` is called explicitly once before `invoke()`, not inside the second `invoke()`.

</details>

---

### 55. Question

In `Pre-Read.md` Exercise 3 (the food-delivery missing-item support assistant), suppose a customer's order is found (`found = True`), the order amount is ₹620 (`>= 500`), and the order age is 4 hours (`< 24`).

According to the operations team's rules, which path should the conditional edge take?

- [ ] **A.** Retry `lookup_order` up to 2 times because the amount is over ₹500
- [ ] **B.** Issue the refund automatically
- [ ] **C.** Hand the case to a human agent
- [ ] **D.** Ask the customer to re-enter the order ID and stop

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Retries only apply if the order lookup itself fails (`found == False`).
- **Option B (Incorrect):** Automatic refunds require BOTH `amount < 500` AND `age < 24 hours`. Since ₹620 is not under ₹500, it is ineligible.
- **Option C (Correct):** Exercise 3 specifies: "If the order is found and is under ₹500 and less than 24 hours old, issue the refund automatically. Otherwise, hand the case to a human agent."
- **Option D (Incorrect):** Re-entering the order ID only occurs after 2 failed lookup attempts.

</details>

---

### 56. Question

In `Notes.md`, the ticket-classifier flow uses `classify_request` with `llm.invoke(prompt).content.strip()`. Why does `Agent Orchestration with LangGraph.ipynb` Cell 2 additionally chain `.upper()` (`result.content.strip().upper()`)?

- [ ] **A.** To normalize minor casing differences (e.g., `"Refund"` or `"refund "` → `"REFUND"`) so downstream equality checks against `"REFUND"` and `VALID_CATEGORIES` match reliably
- [ ] **B.** Because `TypedDict` rejects lowercase strings at runtime
- [ ] **C.** Because `END` only accepts uppercase strings
- [ ] **D.** To double the number of tokens charged by OpenRouter

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** LLMs can vary whitespace or casing (`"Refund"`, `"refund"`, `"REFUND\n"`). Calling `.strip().upper()` normalizes the token so set membership (`VALID_CATEGORIES = {"REFUND", "TECHNICAL", "GENERAL"}`) and string comparisons (`== "REFUND"`) work consistently.
- **Option B (Incorrect):** `TypedDict` accepts any string regardless of case.
- **Option C (Incorrect):** `END` is a sentinel object/string constant, unrelated to `category` casing.
- **Option D (Incorrect):** `.upper()` is a local Python string method that runs after the LLM API call returns.

</details>

---

### 57. Question

Suppose you are reviewing a teammate's `StateGraph` pull request using the 5-point pre-run checklist from Exercise 5 of `Pre-Read.md`. Which of the six bugs from the broken `InvoiceState` graph (Section 3e) can be caught strictly by reading the code before calling `invoke()`? (Choose all that apply)

- [ ] **A.** `add_edge("extract", "validator")` pointing to an unregistered node `"validator"` instead of `"validate"`
- [ ] **B.** `extract` mutating `state["fields"] = ...` without a `return` statement
- [ ] **C.** `validate` returning `{"vaild": ...}` instead of `{"valid": ...}`
- [ ] **D.** `manual_review` registered via `add_node` with no incoming or outgoing edges, plus missing `"attempts": 0` in `invoke(...)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Reading `add_node` vs `add_edge` strings immediately catches the `"validator"` vs `"validate"` mismatch.
- **Option B (Correct):** Inspecting `extract` immediately shows an in-place mutation with no `return dict`.
- **Option C (Correct):** Comparing `validate`'s returned key `"vaild"` against `InvoiceState` (`valid: bool`) catches the typo statically.
- **Option D (Correct):** Inspecting edges and the `invoke({...})` dictionary immediately reveals that `manual_review` is orphaned and `"attempts": 0` is missing.

</details>

---

### 58. Question

In `Pre-Read.md` Exercise 2, examine `QuizState` and its graph:

```python
class QuizState(TypedDict):
    topic: str
    question: str
    ok: bool
    tries: int

def write_question(state):
    return {"question": f"What is {state['topic']}?", "tries": state["tries"] + 1}

def review(state):
    return {"ok": len(state["question"]) > 40}

def route(state):
    if state["ok"]:
        return "accept"
    if state["tries"] > 3:
        return "stop"
    return "again"

builder = StateGraph(QuizState)
builder.add_node("write_question", write_question)
builder.add_node("review", review)
builder.add_edge(START, "write_question")
builder.add_edge("write_question", "review")
builder.add_conditional_edges("review", route, {"accept": END, "again": "write_question"})

app = builder.compile()
app.invoke({"topic": "RAG"})
```

Which statements accurately describe what happens when this code executes? (Choose all that apply)

- [ ] **A.** `builder.compile()` succeeds because `"write_question"` and `"review"` are both registered and all wired edge target strings exist
- [ ] **B.** `app.invoke({"topic": "RAG"})` raises `KeyError: 'tries'` inside `write_question` on the first run
- [ ] **C.** If you fix the initial input to `{"topic": "RAG", "tries": 0}`, the graph still crashes with `KeyError: 'stop'` after `write_question` runs 4 times
- [ ] **D.** If you fix the initial input to `{"topic": "RAG", "tries": 0}`, `len(state["question"])` is 12, so `ok` becomes `True` on attempt 1 and the graph exits cleanly

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All node names referenced in `add_edge` and the conditional path map (`"write_question"`, `"review"`, `END`) exist, so `compile()` passes.
- **Option B (Correct):** `write_question` reads `state["tries"]`, which was omitted from `invoke({"topic": "RAG"})`, raising `KeyError: 'tries'`.
- **Option C (Correct):** `"What is RAG?"` has length 12 (`<= 40`), so `ok` is always `False`. Because the exit condition is `state["tries"] > 3`, `tries=1, 2, 3` return `"again"`, and on the 4th run `tries=4` returns `"stop"`, which is missing from `{"accept": END, "again": "write_question"}`, raising `KeyError: 'stop'`.
- **Option D (Incorrect):** `review` checks `len(state["question"]) > 40`, and `12 > 40` is `False`.

</details>

---

### 59. Question

In Question 58's `QuizState` graph, suppose you pass `{"topic": "RAG", "tries": 0}` and add `"stop": END` to the path map. How many times does `write_question` execute before the graph finishes? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
Let's trace `tries` across each pass through `write_question` and `review`:
1. Start: `tries = 0`.
2. Run 1 of `write_question`: `question = "What is RAG?"` (len 12), `tries = 1`. `review`: `ok = False`. `route`: `1 > 3` is False → `"again"`.
3. Run 2 of `write_question`: `tries = 2`. `review`: `ok = False`. `route`: `2 > 3` is False → `"again"`.
4. Run 3 of `write_question`: `tries = 3`. `review`: `ok = False`. `route`: `3 > 3` is False → `"again"`.
5. Run 4 of `write_question`: `tries = 4`. `review`: `ok = False`. `route`: `4 > 3` is True → `"stop"` → `END`.
Thus `write_question` executes **4** times.

</details>

---

### 60. Question

In `Pre-Read.md` Section 3e ("After (fixed)"), `MAX_ATTEMPTS = 2`. Look at `route_after_validate`:

```python
def route_after_validate(state: InvoiceState) -> str:
    if state["valid"]:
        return "ok"
    if state["attempts"] >= MAX_ATTEMPTS:
        return "give_up"
    return "retry"
```

When `app.invoke({"text": "messy invoice", "attempts": 0})` runs with `FAKE_LLM["messy invoice"] = [{"vendor": "Asha Traders", "amount": "12,500"}, {"vendor": "Asha Traders", "amount": 12500.0}]`, what are `result["status"]` and `result["attempts"]`?

- [ ] **A.** `status = "saved"`, `attempts = 1`
- [ ] **B.** `status = "saved"`, `attempts = 2`
- [ ] **C.** `status = "sent to manual review"`, `attempts = 2`
- [ ] **D.** `status = "sent to manual review"`, `attempts = 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Attempt 1 extracts `"12,500"` (a `str`), so `isinstance(amount, float)` is `False` and it retries.
- **Option B (Correct):** On attempt 2 (`state["attempts"] == 1` going into `extract`), `outputs[1]` has `amount = 12500.0` (a `float`), `attempts` becomes `2`, `validate` sets `valid = True`, `route_after_validate` checks `if state["valid"]` first and returns `"ok"`, and `save` sets `status = "saved"`.
- **Option C (Incorrect):** That is the result for `"unreadable scan"`, not `"messy invoice"`.
- **Option D (Incorrect):** `MAX_ATTEMPTS` is 2, so `attempts` never reaches 3.

</details>

---

### 61. Question

A team builds a customer-support graph with two separate retry loops in sequence:
1. Loop 1 (`fetch_profile`): retries up to 2 times if the CRM lookup times out.
2. Loop 2 (`classify`): retries up to 3 times if the LLM returns an invalid category.

If the developer stores only a single shared integer key `attempts: int` in `State` without resetting it between loops, what bug occurs?

- [ ] **A.** If Loop 1 takes 2 attempts (`attempts == 2`), Loop 2 starts with `attempts == 2` and gets at most 1 try instead of 3 before hitting `attempts >= 3`
- [ ] **B.** LangGraph automatically resets `attempts` to `0` at every conditional edge
- [ ] **C.** `compile()` raises `ValueError: shared counter detected`
- [ ] **D.** `attempts` automatically converts into a `list` via `operator.add`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A single shared counter carries its accumulated count into the second loop unless you use separate state keys (e.g., `lookup_attempts` and `classify_attempts`) or explicitly reset the counter—highlighting why `Pre-Read.md` notes LangGraph uses per-loop counters in state.
- **Option B (Incorrect):** LangGraph never resets state keys automatically unless a node returns a reset value.
- **Option C (Incorrect):** `compile()` does not detect semantic counter reuse across nodes.
- **Option D (Incorrect):** Types never change dynamically at runtime.

</details>

---

### 62. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 2, `ChatOpenAI` is configured with `temperature=0`, `model="openai/gpt-4o-mini"`, and `base_url="https://openrouter.ai/api/v1"`. Why is `temperature=0` commonly chosen for a node like `classify_request`?

- [ ] **A.** To make the classifier's output as deterministic and consistent as possible when picking among fixed category labels (`REFUND`, `TECHNICAL`, `GENERAL`)
- [ ] **B.** Because `StateGraph` crashes with `TypeError` if `temperature > 0`
- [ ] **C.** Because `temperature=0` disables `recursion_limit`
- [ ] **D.** Because OpenRouter requires `temperature=0` for all `TypedDict` schemas

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Setting `temperature=0` reduces randomness in token sampling so classification into fixed categories stays consistent across runs.
- **Option B (Incorrect):** `StateGraph` accepts nodes wrapping LLMs at any valid temperature.
- **Option C (Incorrect):** `recursion_limit` is a LangGraph execution parameter independent of LLM sampling temperature.
- **Option D (Incorrect):** OpenRouter supports any standard `temperature` value.

</details>

---

### 63. Question

Suppose in `Notes.md`'s `branching_graph`, `classify_request` returns `{"category": "Billing"}` (an unexpected word not matching `"refund"`, `"technical"`, or `"general"`). Look closely at `route_by_category`:

```python
def route_by_category(state: SupportState) -> str:
    category = (state.get("category") or "").lower()
    if category == "refund":
        return "respond_refund"
    elif category == "technical":
        return "respond_technical"
    else:
        return "respond_general"
```

Which node runs next in `branching_graph` (which has no retry loop)?

- [ ] **A.** `respond_refund`
- [ ] **B.** `respond_technical`
- [ ] **C.** `respond_general`
- [ ] **D.** The graph raises `KeyError: 'Billing'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `"billing" == "refund"` is `False`.
- **Option B (Incorrect):** `"billing" == "technical"` is `False`.
- **Option C (Correct):** Because `route_by_category` falls back to an `else:` branch returning `"respond_general"`, `"Billing"` silently gets routed to `respond_general`—which is precisely why `retry_graph` adds `VALID_CATEGORIES` checking and retries!
- **Option D (Incorrect):** `route_by_category` returns `"respond_general"` (which is in the path map), not `"Billing"`.

</details>

---

### 64. Question

Look closely at the difference between `Notes.md` (`route_by_category`) and `Agent Orchestration with LangGraph.ipynb` Cell 6 (`route_by_category`) when `state` has `{"category": None}`:

```python
# Version 1 (Notes.md)
category = (state.get("category") or "").lower()

# Version 2 (Notebook Cell 6)
category = state.get("category", "GENERAL")
```

What happens in Version 2 (Notebook Cell 6) if `state["category"]` is explicitly `None` (rather than missing from the dict)?

- [ ] **A.** `state.get("category", "GENERAL")` returns `"GENERAL"`
- [ ] **B.** `state.get("category", "GENERAL")` returns `None` (because the key `"category"` exists with value `None`), and the `else:` branch still safely returns `"respond_general"`
- [ ] **C.** `state.get("category", "GENERAL")` raises `AttributeError: 'NoneType' object has no attribute 'upper'`
- [ ] **D.** `state.get("category", "GENERAL")` returns `"REFUND"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python's `dict.get(key, default)` only returns `default` when `key` is absent from the dictionary, not when `key` is present with value `None`.
- **Option B (Correct):** `state.get("category", "GENERAL")` returns `None`. In Cell 6, `None == "REFUND"` and `None == "TECHNICAL"` are both `False`, so the `else:` branch returns `"respond_general"`. Note that Version 1 uses `(state.get("category") or "").lower()` specifically so `.lower()` doesn't fail on `None`!
- **Option C (Incorrect):** Cell 6 does not call `.upper()` on `category` inside `route_by_category`.
- **Option D (Incorrect):** `None` never matches `"REFUND"`.

</details>

---

### 65. Question

In `Notes.md` and `video_summary.md`, why is a `TypedDict` state compared to a "shared notebook" or "folder traveling between office counters" rather than storing intermediate outputs in separate local Python variables?

- [ ] **A.** Because local variables inside one node function disappear when that function returns and are invisible to subsequent nodes and conditional edge routers
- [ ] **B.** Because Python forbids local variables inside functions registered with `add_node`
- [ ] **C.** Because `TypedDict` automatically writes all local variables to a SQL database
- [ ] **D.** Because LangGraph deletes all Python modules between node transitions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Step 2 ("Before: question, context, draft, attempts — loose variables scattered across cells") and `Notes.md` explain that the shared `TypedDict` state is the single structured container passed from node to node and inspected by routers.
- **Option B (Incorrect):** Nodes routinely use local variables (like `prompt`, `result`, `category`) before returning the state update dict.
- **Option C (Incorrect):** `TypedDict` is an in-memory typing/dictionary construct, not a SQL database.
- **Option D (Incorrect):** Modules stay loaded in Python memory normally.

</details>

---

### 66. Question

In `Pre-Read.md` Section 3c Step 3, suppose `HelpdeskState` includes `attempts: int`, and `generate` returns `{"draft": answer, "attempts": state["attempts"] + 1}`. A teammate instead writes:

```python
def generate(state: HelpdeskState) -> dict:
    answer = "Refunds take 7 working days."
    return {"draft": answer}

def check(state: HelpdeskState) -> dict:
    return {"grounded": "7 working days" in state["draft"], "attempts": state["attempts"] + 1}
```

Assuming `check` always sets `grounded = False`, does the retry loop (`check` → `generate` → `check`, `MAX_ATTEMPTS = 3`) still terminate cleanly at `fallback`?

- [ ] **A.** Yes, because `attempts` is incremented by 1 on every cycle before `route_after_check` runs, reaching 3 after 3 cycles and routing to `fallback`
- [ ] **B.** No, because `attempts` must strictly be incremented inside `generate` or LangGraph ignores the update
- [ ] **C.** No, because `check` is not allowed to return two keys in one dictionary
- [ ] **D.** Yes, because `check` automatically routes to `END` whenever `attempts` is 0

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** While Step 6 notes that incrementing in the retried node (`generate`) is standard, incrementing `attempts` in `check` still updates `state["attempts"]` by +1 per loop iteration before `route_after_check` evaluates `state["attempts"] >= MAX_ATTEMPTS`, so the loop still terminates at `fallback` after 3 iterations.
- **Option B (Incorrect):** LangGraph merges any valid `TypedDict` keys returned by any node (`generate` or `check`).
- **Option C (Incorrect):** Nodes can return as many updated state keys in a single dictionary as needed.
- **Option D (Incorrect):** When `attempts` is 1 or 2 and `grounded` is `False`, `route_after_check` returns `"retry"`, not `END`.

</details>

---

### 67. Question

Which of the following statements about `add_conditional_edges` in LangGraph are TRUE? (Choose all that apply)

- [ ] **A.** Its first argument is the source node name string from which execution branches
- [ ] **B.** Its second argument is a routing function that takes `state` and returns a string label
- [ ] **C.** Its third argument is a path map dictionary mapping each possible label to a target node name string or `END`
- [ ] **D.** Every target node name in the path map (except `END`) must be registered via `add_node` before `compile()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `add_conditional_edges(source_node, router_fn, path_map)` takes the departing node name first.
- **Option B (Correct):** The router receives the current `state` and returns a routing label string.
- **Option C (Correct):** The path map translates router return labels into destination node names or `END`.
- **Option D (Correct):** Referencing an unregistered node name in the path map causes `compile()` to fail with `ValueError` for an unknown node.

</details>

---

### 68. Question

A developer builds the `retry_graph` from `Notes.md` and tests it with an LLM that returns `"urgent"` (not in `VALID_CATEGORIES = {"refund", "technical", "general"}`) on all 3 attempts. Which node executes right before `END`?

- [ ] **A.** `classify`
- [ ] **B.** `respond_general`
- [ ] **C.** `give_up`
- [ ] **D.** `respond_technical`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** After attempt 3, `state["attempts"] < 3` is `False`, so `route_after_classification` returns `"give_up"`, not `"retry"`.
- **Option B (Incorrect):** `"urgent"` is not in `VALID_CATEGORIES`, so it never reaches `respond_general`.
- **Option C (Correct):** On attempt 3 (`attempts == 3`), `"urgent"` fails the `VALID_CATEGORIES` check and `attempts < 3` is `False`, so execution transitions to `give_up`, which sets the unable-to-classify response and moves to `END`.
- **Option D (Incorrect):** `"urgent"` does not match `"technical"`.

</details>

---

### 69. Question

Suppose a developer forgets `builder.add_edge("give_up", END)` in `retry_graph` (while keeping `respond_refund`, `respond_technical`, and `respond_general` wired to `END`). What happens when a request exhausts all 3 classification attempts?

- [ ] **A.** `compile()` refuses to build the graph with `ValueError: 'give_up' has no edge to END`
- [ ] **B.** `give_up` runs and sets `response`, and the graph stops right after `give_up` without error, though the explicit `END` wiring standard (3d #5) is violated
- [ ] **C.** `give_up` loops back to `classify` automatically
- [ ] **D.** `invoke()` raises `KeyError: 'give_up'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As established in Section 3b #7 and Step 4 of `Pre-Read.md`, a node with no outgoing edge raises **no error** at `compile()`.
- **Option B (Correct):** `give_up` is a dead-end node: it executes, updates `response`, and execution quietly stops without raising an exception—violating End-State Standard Check #5 ("Every path ends at END on purpose").
- **Option C (Incorrect):** LangGraph never creates implicit backward edges.
- **Option D (Incorrect):** `"give_up"` is registered in `add_node` and mapped in `add_conditional_edges`, so no `KeyError` occurs.

</details>

---

### 70. Question

In `Pre-Read.md` Section 3c Step 6, why does the author warn against using `config={"recursion_limit": 6}` as your retry limit instead of an explicit `attempts` counter + fallback branch?

- [ ] **A.** Because `recursion_limit` only works in `AgentExecutor`, not in `StateGraph`
- [ ] **B.** Because hitting `recursion_limit` raises an uncaught `GraphRecursionError` crash instead of cleanly routing to your fallback node (e.g., `fallback` or `give_up`)
- [ ] **C.** Because setting `recursion_limit` resets `TypedDict` values to `None`
- [ ] **D.** Because `recursion_limit` cannot be smaller than 25

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `recursion_limit` is specifically a LangGraph `config` option passed to `app.invoke(..., config={"recursion_limit": ...})`.
- **Option B (Correct):** `recursion_limit` is an emergency brake that terminates execution by raising `GraphRecursionError`; controlled failure requires a state counter + exit branch to a fallback node.
- **Option C (Incorrect):** `recursion_limit` caps supersteps; it does not reset state fields.
- **Option D (Incorrect):** Any positive integer (like `20` in Pre-Read Step 7 or `6`) can be passed as `recursion_limit`.

</details>

---

### 71. Question

Examine Cell 0 and Cell 2 of `Agent Orchestration with LangGraph.ipynb`:

```python
initial_state: SupportState = {
    "request_text": "I was charged twice for my CloudNest subscription this month.",
    "category": None,
    "response": None,
    "attempts": 0,
}

def classify_request(state: SupportState) -> dict:
    prompt = f"""Classify this customer request into exactly one category:
REFUND, TECHNICAL, or GENERAL. Reply with only the category word.

Request: {state['request_text']}"""
    result = llm.invoke(prompt)
    category = result.content.strip().upper()
    return {"category": category}

update = classify_request(initial_state)
print(update)
```

What is the exact output printed in Cell 2 when the LLM returns `"Refund"`?

- [ ] **A.** `{'request_text': 'I was charged twice for my CloudNest subscription this month.', 'category': 'REFUND', 'response': None, 'attempts': 0}`
- [ ] **B.** `{'category': 'REFUND'}`
- [ ] **C.** `REFUND`
- [ ] **D.** `{'category': 'Refund'}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Calling `classify_request(initial_state)` directly invokes only the Python function, not LangGraph's state merger, so it returns only `{"category": category}`.
- **Option B (Correct):** As shown in Cell 2's saved notebook output, `classify_request` strips and uppercases the LLM response and returns `{'category': 'REFUND'}`.
- **Option C (Incorrect):** `classify_request` returns a dictionary, not a bare string.
- **Option D (Incorrect):** `.upper()` converts `"Refund"` to `"REFUND"`.

</details>

---

### 72. Question

Look at Cell 3 of `Agent Orchestration with LangGraph.ipynb`:

```python
def respond_general(state: SupportState) -> dict:
    return {"response": f"Thanks for reaching out. A general support agent will follow up on: {state['request_text']}"}

graph_builder = StateGraph(SupportState)
graph_builder.add_node("classify", classify_request)
graph_builder.add_node("respond", respond_general)

graph_builder.set_entry_point("classify")
graph_builder.add_edge("classify", "respond")
graph_builder.add_edge("respond", END)

graph = graph_builder.compile()
result = graph.invoke(initial_state)
print(result)
```

Which statements accurately describe `result` in Cell 3? (Choose all that apply)

- [ ] **A.** `result["category"]` is `'REFUND'`
- [ ] **B.** `result["response"]` starts with `'Thanks for reaching out. A general support agent will follow up on: '` even though the category is `'REFUND'`
- [ ] **C.** `result["attempts"]` remains `0`
- [ ] **D.** `result["request_text"]` is erased because `respond_general` did not return `"request_text"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `classify` sets `category` to `'REFUND'`.
- **Option B (Correct):** Because Cell 3 uses a fixed edge (`add_edge("classify", "respond")`) with no conditional routing, even a `'REFUND'` request receives the generic `respond_general` reply—the exact limitation motivating Cell 7's branching graph!
- **Option C (Correct):** Neither `classify_request` nor `respond_general` modifies `attempts`, so it stays `0`.
- **Option D (Incorrect):** Partial state updates preserve untouched keys such as `request_text`.

</details>

---

### 73. Question

Look at Cell 9 of `Agent Orchestration with LangGraph.ipynb`:

```python
def check_classification(state: RetryableState) -> str:
    if state["category"] in VALID_CATEGORIES:
        return "valid"
    elif state["attempts"] < 3:
        return "retry"
    else:
        return "give_up"

retry_builder = StateGraph(RetryableState)
retry_builder.add_node("classify", classify_with_tracking)
retry_builder.add_node("respond_refund", respond_refund)
retry_builder.add_node("respond_technical", respond_technical)
retry_builder.add_node("respond_general", respond_general_v2)
retry_builder.add_node("give_up", give_up_node)

retry_builder.set_entry_point("classify")
retry_builder.add_conditional_edges(
    "classify",
    check_classification,
    {
        "valid": "classify",   # placeholder -- replaced by a second-level route below
        "retry": "classify",
        "give_up": "give_up",
    },
)
```

What would happen if someone accidentally compiled and invoked this **placeholder** graph from Cell 9 on a valid `"REFUND"` request without replacing it with Cell 10's `route_after_classification`?

- [ ] **A.** It would route cleanly to `respond_refund`
- [ ] **B.** `"valid"` maps back to `"classify"`, creating an infinite loop back to `"classify"` until `GraphRecursionError` is raised
- [ ] **C.** It would jump straight to `give_up` on attempt 3 because `"valid"` increments `attempts` to 3
- [ ] **D.** `compile()` would reject `"valid": "classify"` with `ValueError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither `respond_refund`, `respond_technical`, nor `respond_general` is reachable from `classify` in Cell 9's placeholder map.
- **Option B (Correct):** Because `state["category"]` is `"REFUND"` (which is in `VALID_CATEGORIES`), `check_classification` returns `"valid"` on every iteration, and `"valid"` maps to `"classify"`, causing an infinite self-loop until `GraphRecursionError`.
- **Option C (Incorrect):** `check_classification` tests `if state["category"] in VALID_CATEGORIES:` **before** checking `attempts < 3`, so it always returns `"valid"`, never `"give_up"`.
- **Option D (Incorrect):** Self-loops (`"classify"` → `"classify"`) are structurally valid in `compile()`.

</details>

---

### 74. Question

In Cell 10 of `Agent Orchestration with LangGraph.ipynb`, how many total nodes (excluding `START` and `END`) are registered in `retry_builder`, and how many fixed `add_edge(..., END)` calls are added?

- [ ] **A.** 4 nodes and 3 fixed `END` edges
- [ ] **B.** 5 nodes and 4 fixed `END` edges
- [ ] **C.** 5 nodes and 5 fixed `END` edges
- [ ] **D.** 6 nodes and 4 fixed `END` edges

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 10 adds `classify`, `respond_refund`, `respond_technical`, `respond_general`, and `give_up` (5 nodes), and wires all 4 terminal worker nodes to `END`.
- **Option B (Correct):** There are 5 registered nodes (`classify`, `respond_refund`, `respond_technical`, `respond_general`, `give_up`), and 4 fixed `add_edge(..., END)` edges (from `respond_refund`, `respond_technical`, `respond_general`, and `give_up`).
- **Option C (Incorrect):** `classify` has conditional edges (`add_conditional_edges`), not a direct `add_edge("classify", END)`.
- **Option D (Incorrect):** Only 5 nodes are registered via `add_node` in Cell 10.

</details>

---

### 75. Question

In Cell 10 of `Agent Orchestration with LangGraph.ipynb`, `retry_graph.invoke(retry_initial_state)` is called with `"I was charged twice for my CloudNest subscription this month."` and `attempts: 0`. If the LLM returns `"REFUND"` on the first call, what is printed by `print(result["category"], result["attempts"])`?

- [ ] **A.** `REFUND 0`
- [ ] **B.** `REFUND 1`
- [ ] **C.** `REFUND 3`
- [ ] **D.** `None 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `classify_with_tracking` increments `attempts` by 1 (`state["attempts"] + 1`), so `attempts` becomes `1`.
- **Option B (Correct):** As shown in Cell 10's saved output, `classify_with_tracking` runs once, setting `category='REFUND'` and `attempts=1`, then routes to `respond_refund` and `END`, printing `REFUND 1`.
- **Option C (Incorrect):** No retries occur because `"REFUND"` is valid on the first attempt.
- **Option D (Incorrect):** `category` is updated to `'REFUND'`.

</details>

---
### 76. Question

Look at Cell 11 (the lab extension) of `Agent Orchestration with LangGraph.ipynb`:

```python
VALID_CATEGORIES_V2 = {"REFUND", "TECHNICAL", "GENERAL", "URGENT"}

def respond_urgent(state: RetryableState) -> dict:
    return {"response": f"URGENT request flagged: '{state['request_text']}'. Escalated immediately to on-call support."}

def route_after_classification_v2(state: RetryableState) -> str:
    if state["category"] not in ___:
        if state["attempts"] < 3:
            return "retry"
        return "give_up"
    if state["category"] == "REFUND":
        return "respond_refund"
    elif state["category"] == "TECHNICAL":
        return "respond_technical"
    elif state["category"] == ___:
        return ___
    else:
        return "respond_general"
```

Which expressions correctly fill the three `___` blanks in `route_after_classification_v2` (from top to bottom), assuming `"respond_urgent"` is registered as a node and mapped in `add_conditional_edges`?

- [ ] **A.** `VALID_CATEGORIES`, `"URGENT"`, `"urgent"`
- [ ] **B.** `VALID_CATEGORIES_V2`, `"URGENT"`, `"respond_urgent"`
- [ ] **C.** `VALID_CATEGORIES_V2`, `"urgent"`, `"respond_urgent"`
- [ ] **D.** `VALID_CATEGORIES`, `"respond_urgent"`, `"URGENT"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Using `VALID_CATEGORIES` omits `"URGENT"`, causing `"URGENT"` classifications to trigger retries and fail to `give_up`.
- **Option B (Correct):** Checking `VALID_CATEGORIES_V2` accepts `"URGENT"`, matching `state["category"] == "URGENT"` (since `classify_with_tracking_v2` calls `.upper()`), and returning `"respond_urgent"` aligns with the naming convention of `"respond_refund"` and `"respond_technical"`.
- **Option C (Incorrect):** `classify_with_tracking_v2` uppercases the output, so `state["category"] == "urgent"` would never match `"URGENT"`.
- **Option D (Incorrect):** Both the category set (`VALID_CATEGORIES`) and the category/node string positions are swapped.

</details>

---

### 77. Question

In Cell 11 of `Agent Orchestration with LangGraph.ipynb`, which steps are required to complete `lab_builder` after filling in `route_after_classification_v2`? (Choose all that apply)

- [ ] **A.** Register `"classify"` (using `classify_with_tracking_v2`), `"respond_refund"`, `"respond_technical"`, `"respond_general"`, `"respond_urgent"`, and `"give_up"` with `add_node`
- [ ] **B.** Set `"classify"` as the entry point
- [ ] **C.** Include `"respond_urgent": "respond_urgent"` inside the path map passed to `add_conditional_edges`
- [ ] **D.** Add `lab_builder.add_edge("respond_urgent", END)` alongside the other response nodes and `give_up`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** All 6 nodes (the v2 classifier, 4 response handlers, and `give_up`) must be registered via `add_node`.
- **Option B (Correct):** Execution must enter at `"classify"`.
- **Option C (Correct):** Every label returned by `route_after_classification_v2` must appear in the conditional edge path map.
- **Option D (Correct):** Every terminal node (`respond_refund`, `respond_technical`, `respond_general`, `respond_urgent`, `give_up`) must connect to `END`.

</details>

---

### 78. Question

Examine the following snippet based on Cell 7 of `Agent Orchestration with LangGraph.ipynb`:

```python
branching_builder = StateGraph(SupportState)
branching_builder.add_node("classify", classify_request)
branching_builder.add_node("respond_refund", respond_refund)
branching_builder.add_node("respond_technical", respond_technical)
branching_builder.add_node("respond_general", respond_general_v2)

branching_builder.set_entry_point("classify")
branching_builder.add_conditional_edges(
    "classify",
    route_by_category,
    {
        "respond_refund": "respond_refund",
        "respond_technical": "respond_technical",
        "respond_general": "respond_general",
    },
)
branching_builder.add_edge("respond_refund", END)
branching_builder.add_edge("respond_technical", END)
branching_builder.add_edge("respond_general", END)
```

If `classify_request` returns `{"category": "TECHNICAL"}` for `"API authentication key expired"`, what is `result["response"]` after `branching_graph.invoke(...)`?

- [ ] **A.** `"Technical issue received."`
- [ ] **B.** `"Technical issue received: 'API authentication key expired'. Routed to technical support queue."`
- [ ] **C.** `"Thanks for reaching out. A general support agent will follow up on: API authentication key expired"`
- [ ] **D.** `"Unable to classify this request automatically after 3 attempts -- routing to a human agent for manual triage."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"Technical issue received."` is the simplified string in `Notes.md`, whereas Cell 5 of the notebook formats `request_text` into the response.
- **Option B (Correct):** Cell 5 defines `respond_technical` returning `f"Technical issue received: '{state['request_text']}'. Routed to technical support queue."`.
- **Option C (Incorrect):** That is `respond_general` from Cell 3, which is not used in `branching_builder`.
- **Option D (Incorrect):** `branching_builder` does not include `give_up_node`.

</details>

---

### 79. Question

Look at the `S` state graph from Exercise 4 of `Pre-Read.md`:

```python
from typing import TypedDict, Annotated
import operator
from langgraph.graph import StateGraph, START, END

class S(TypedDict):
    log: Annotated[list, operator.add]

builder = StateGraph(S)
builder.add_node("a", lambda state: {"log": ["retrieved"]})
builder.add_node("b", lambda state: {"log": ["generated"]})
builder.add_node("c", lambda state: {"log": ["checked"]})
builder.add_edge(START, "a")
builder.add_edge("a", "b")
builder.add_edge("b", "c")
builder.add_edge("c", END)

out = builder.compile().invoke({"log": ["started"]})
print(out)
```

What is printed by `print(out)`?

- [ ] **A.** `{'log': ['retrieved', 'generated', 'checked']}`
- [ ] **B.** `{'log': ['started', 'retrieved', 'generated', 'checked']}`
- [ ] **C.** `{'log': ['checked']}`
- [ ] **D.** `{'log': ['started', 'checked']}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `invoke({"log": ["started"]})` starts with `["started"]`, the `operator.add` reducer concatenates onto that initial list.
- **Option B (Correct):** With `Annotated[list, operator.add]`, `["started"] + ["retrieved"] + ["generated"] + ["checked"]` yields `{'log': ['started', 'retrieved', 'generated', 'checked']}`.
- **Option C (Incorrect):** That would happen only if `log` were declared as plain `list` without `operator.add`.
- **Option D (Incorrect):** Every node's update is preserved in order when `operator.add` is active.

</details>

---

### 80. Question

What happens if a node in the `S` graph from Question 79 returns `{"log": "checked"}` (a plain `str` instead of a `list`) when `log` is declared as `Annotated[list, operator.add]`?

- [ ] **A.** LangGraph automatically wraps `"checked"` into `["checked"]` and appends it
- [ ] **B.** `operator.add` attempts `list + str`, raising `TypeError: can only concatenate list (not "str") to list`
- [ ] **C.** `"checked"` silently replaces the list
- [ ] **D.** `compile()` raises `ValueError` before `invoke()` runs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `operator.add` performs standard Python `current_value + update_value`; it does not auto-box strings into lists.
- **Option B (Correct):** Concatenating a `list` and a `str` with `operator.add` raises Python's `TypeError: can only concatenate list (not "str") to list`.
- **Option C (Incorrect):** When a reducer like `operator.add` is attached, LangGraph invokes the reducer instead of replacing.
- **Option D (Incorrect):** `compile()` does not execute node lambdas to check runtime return types.

</details>

---

### 81. Question

Look closely at the broken `InvoiceState` graph from Section 3e of `Pre-Read.md`:

```python
def extract(state):
    state["fields"] = {"vendor": "Asha Traders", "amount": "12,500"}

def validate(state):
    amount = state["fields"].get("amount")
    return {"vaild": isinstance(amount, float)}

builder = StateGraph(InvoiceState)
builder.add_node("extract", extract)
builder.add_node("validate", validate)
builder.add_node("save", save)
builder.add_node("manual_review", manual_review)

builder.add_edge(START, "extract")
builder.add_edge("extract", "validator")
builder.add_conditional_edges("validate", route, {"ok": "save", "retry": "extract"})
builder.add_edge("save", END)
```

Suppose you fix **only** Bug #1 (`"validator"` → `"validate"`) so `compile()` succeeds, and then call `app.invoke({"text": "messy invoice"})`. What is the very first runtime error raised?

- [ ] **A.** `KeyError: 'valid'` inside `route`
- [ ] **B.** `KeyError: 'fields'` inside `validate`
- [ ] **C.** `GraphRecursionError` after 25 steps
- [ ] **D.** `KeyError: 'attempts'` inside `extract`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `validate` runs before `route`, and `validate` already crashes when reading `state["fields"]`.
- **Option B (Correct):** As explained in Section 3e ("Notice the order: each fix only reveals the next error"), once `"validator"` is fixed to `"validate"`, `extract` mutates `state["fields"]` in place and returns `None` (lost update), so `"fields"` is absent when `validate` runs `state["fields"].get("amount")`, raising `KeyError: 'fields'`.
- **Option C (Incorrect):** Execution crashes immediately in `validate` before reaching `route`.
- **Option D (Incorrect):** The broken `extract` function in 3e did not read `state["attempts"]`.

</details>

---

### 82. Question

Continuing Question 81 on the broken `InvoiceState` graph: after fixing Bug #1 (`"validator"` → `"validate"`) and Bug #2 (`extract` now returns `{"fields": ...}`), you run `app.invoke({"text": "messy invoice"})` again. What is the **next** runtime error raised?

- [ ] **A.** `KeyError: 'valid'` inside `route` (because `validate` returned `{"vaild": ...}` with a typo)
- [ ] **B.** `GraphRecursionError` immediately inside `extract`
- [ ] **C.** `ValueError` inside `save`
- [ ] **D.** `KeyError: 'give_up'` inside `manual_review`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Once `extract` returns `{"fields": ...}`, `validate` runs without error, but returns `{"vaild": False}` (misspelt key, silently dropped). When `route` evaluates `if state["valid"]:`, `"valid"` is missing from `state`, raising `KeyError: 'valid'`.
- **Option B (Incorrect):** `extract` completes cleanly before `validate` and `route`.
- **Option C (Incorrect):** Execution never reaches `save`.
- **Option D (Incorrect):** `manual_review` is unreachable in the broken graph.

</details>

---

### 83. Question

In `Notes.md`, a test call prints the output of `route_after_classification`:

```python
VALID_CATEGORIES = {"refund", "technical", "general"}

def route_after_classification(state: RetryableState) -> str:
    if state["category"] not in VALID_CATEGORIES:
        if state["attempts"] < 3:
            return "retry"
        return "give_up"
    if state["category"] == "refund":
        return "respond_refund"
    elif state["category"] == "technical":
        return "respond_technical"
    else:
        return "respond_general"
```

Which of the following test calls will return `"give_up"`? (Choose all that apply)

- [ ] **A.** `route_after_classification({"request_text": "...", "category": "both", "response": None, "attempts": 3})`
- [ ] **B.** `route_after_classification({"request_text": "...", "category": "both", "response": None, "attempts": 2})`
- [ ] **C.** `route_after_classification({"request_text": "...", "category": None, "response": None, "attempts": 3})`
- [ ] **D.** `route_after_classification({"request_text": "...", "category": "refund", "response": None, "attempts": 3})`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** `"both"` is not in `VALID_CATEGORIES`, and `3 < 3` is `False`, so it returns `"give_up"`.
- **Option B (Incorrect):** With `attempts == 2`, `2 < 3` is `True`, so it returns `"retry"`.
- **Option C (Correct):** `None` is not in `VALID_CATEGORIES`, and `3 < 3` is `False`, so it returns `"give_up"`.
- **Option D (Incorrect):** `"refund"` IS in `VALID_CATEGORIES`, so the outer `if` is skipped and it returns `"respond_refund"`.

</details>

---

### 84. Question

Look at this code snippet modeled after `Pre-Read.md` Section 3c:

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class FlowState(TypedDict):
    x: int
    y: int

def step1(state: FlowState) -> dict:
    return {"x": state["x"] + 5}

def step2(state: FlowState) -> dict:
    return {"y": state["x"] * 2}

b = StateGraph(FlowState)
b.add_node("s1", step1)
b.add_node("s2", step2)
b.add_edge(START, "s1")
b.add_edge("s1", "s2")
b.add_edge("s2", END)

res = b.compile().invoke({"x": 3, "y": 1})
print(res["x"], res["y"])
```

What does `print(res["x"], res["y"])` output?

- [ ] **A.** `8 6`
- [ ] **B.** `8 16`
- [ ] **C.** `3 6`
- [ ] **D.** `8 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `step2` sees the **updated** `state["x"]` (`8`) produced by `step1`, not the initial `3`.
- **Option B (Correct):** `step1` updates `x` from `3` to `3 + 5 = 8`. LangGraph merges that update before `step2` runs, so `step2` computes `y = 8 * 2 = 16`. Output: `8 16`.
- **Option C (Incorrect):** `x` was updated to `8` by `step1`.
- **Option D (Incorrect):** `y` was updated from `1` to `16` by `step2`.

</details>

---

### 85. Question

Consider a subtle bug in `HelpdeskState` (`Pre-Read.md` Section 3c):

```python
def retrieve(state: HelpdeskState) -> dict:
    return {"context": "Refunds are processed within 7 working days."}

def generate(state: HelpdeskState) -> dict:
    answer = "Refunds take 7 working days."
    return {"draft": answer, "attempts": state["attempts"] + 1}

def check(state: HelpdeskState) -> dict:
    return {"grounded": "7 working days" in state["draft"]}
```

If a student calls `app.invoke({"question": "How long do refunds take?"})` and **forgets** `"attempts": 0`, which node fails and with what exception?

- [ ] **A.** `retrieve` fails with `KeyError: 'attempts'`
- [ ] **B.** `generate` fails with `KeyError: 'attempts'`
- [ ] **C.** `check` fails with `KeyError: 'attempts'`
- [ ] **D.** No error is raised because `TypedDict` defaults `int` fields to `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `retrieve` does not read `state["attempts"]`, so it completes and writes `"context"`.
- **Option B (Correct):** As noted in Pre-Read Step 7, `generate` executes `state["attempts"] + 1`, which raises `KeyError: 'attempts'` because `"attempts"` was not initialized in `invoke()`.
- **Option C (Incorrect):** Execution crashes in `generate` before ever reaching `check`.
- **Option D (Incorrect):** Python `TypedDict` does not assign default values such as `0` to omitted keys.

</details>

---

### 86. Question

In `Pre-Read.md` Section 3c Step 5, look at `route_after_check` and its `add_conditional_edges` call:

```python
def route_after_check(state: HelpdeskState) -> str:
    if state["grounded"]:
        return "done"
    return "give_up"

builder.add_conditional_edges(
    "check",
    route_after_check,
    {"done": END, "give_up": "fallback"},
)
```

Which of the following changes would break the graph? (Choose all that apply)

- [ ] **A.** Changing `return "give_up"` to `return "fallback"` without changing the path map
- [ ] **B.** Changing `"done": END` in the path map to `"done": "END"` (a string literal instead of the `END` constant)
- [ ] **C.** Returning `{"next": "done"}` instead of `"done"` from `route_after_check`
- [ ] **D.** Renaming the `"done"` key to `"pass"` in BOTH `route_after_check` and the path map

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Returning `"fallback"` when the path map only has `"done"` and `"give_up"` causes `KeyError: 'fallback'` at runtime.
- **Option B (Correct):** `"END"` (unless explicitly registered with `add_node("END", ...)`) is treated as an unknown node name string, causing `ValueError` at `compile()`. Note that LangGraph's `END` constant is `"__end__"`, not `"END"`.
- **Option C (Correct):** Returning a `dict` instead of a hashable label string fails dictionary lookup in the path map (`TypeError: unhashable type: 'dict'`).
- **Option D (Incorrect):** Updating both the router return value and the path map key consistently keeps the wiring completely valid.

</details>

---

### 87. Question

Suppose you run `print(app.get_graph().draw_mermaid())` on the 2-node hello-world graph from `Agent Orchestration with LangGraph.ipynb` Cell 3 (`START` → `classify` → `respond` → `END`). Which nodes and edges appear in the Mermaid graph representation?

- [ ] **A.** Only `classify` and `respond` (LangGraph hides `START` and `END`)
- [ ] **B.** `__start__`, `classify`, `respond`, and `__end__` with directed edges `__start__ --> classify --> respond --> __end__`
- [ ] **C.** `classify`, `respond_refund`, `respond_technical`, `respond_general`
- [ ] **D.** Only conditional dashed edges between `START` and `END`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `draw_mermaid()` explicitly renders `__start__` and `__end__` terminals.
- **Option B (Correct):** `START` (`"__start__"`), `classify`, `respond`, and `END` (`"__end__"`) appear with solid edges connecting them sequentially.
- **Option C (Incorrect):** Those three response nodes belong to `branching_builder` (Cell 7), not Cell 3's hello-world graph.
- **Option D (Incorrect):** Cell 3 uses fixed edges (`add_edge`), not conditional edges.

</details>

---

### 88. Question

Examine this code using `RetryableState` and `classify_with_tracking` from `Agent Orchestration with LangGraph.ipynb` Cell 8 & Cell 10, where `llm` is mocked to return `["BILLING", "PAYMENT", "GENERAL"]` on calls 1, 2, and 3 respectively:

```python
retry_initial_state: RetryableState = {
    "request_text": "Where is my invoice?",
    "category": None,
    "response": None,
    "attempts": 0,
}
result = retry_graph.invoke(retry_initial_state)
```

What are `result["category"]`, `result["attempts"]`, and `result["response"]`?

- [ ] **A.** `category="BILLING"`, `attempts=1`, `response="Unable to classify..."`
- [ ] **B.** `category="GENERAL"`, `attempts=3`, `response="General inquiry received: 'Where is my invoice?'. A support agent will follow up shortly."`
- [ ] **C.** `category="GENERAL"`, `attempts=3`, `response="Unable to classify this request automatically after 3 attempts -- routing to a human agent for manual triage."`
- [ ] **D.** `category="PAYMENT"`, `attempts=2`, `response="Refund request received..."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"BILLING"` is not in `VALID_CATEGORIES = {"REFUND", "TECHNICAL", "GENERAL"}`, and `attempts=1 < 3`, so it retries.
- **Option B (Correct):** Call 1: `"BILLING"` (`attempts=1 < 3` → `"retry"`). Call 2: `"PAYMENT"` (`attempts=2 < 3` → `"retry"`). Call 3: `"GENERAL"` (`attempts=3`). In `route_after_classification`, `state["category"] not in VALID_CATEGORIES` is checked FIRST and is `False` (since `"GENERAL"` is valid!), so it routes to `"respond_general"`, setting `respond_general_v2`'s message.
- **Option C (Incorrect):** `give_up` only runs if the 3rd attempt ALSO produces an invalid category.
- **Option D (Incorrect):** `"PAYMENT"` is invalid, triggering a 3rd attempt.

</details>

---

### 89. Question

Suppose in Question 88, the mocked LLM instead returns `["BILLING", "PAYMENT", "ORDER"]` on calls 1, 2, and 3. How many times does `classify_with_tracking` execute, and what is the final value of `result["attempts"]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
Trace each step with `VALID_CATEGORIES = {"REFUND", "TECHNICAL", "GENERAL"}`:
1. Start: `attempts = 0`.
2. Call 1 of `classify_with_tracking`: returns `category = "BILLING"`, `attempts = 1`. Invalid and `1 < 3` → `"retry"`.
3. Call 2 of `classify_with_tracking`: returns `category = "PAYMENT"`, `attempts = 2`. Invalid and `2 < 3` → `"retry"`.
4. Call 3 of `classify_with_tracking`: returns `category = "ORDER"`, `attempts = 3`. Invalid and `3 < 3` is `False` → `"give_up"`.
5. `give_up_node` executes and goes to `END`.
Thus `classify_with_tracking` runs **3** times and `result["attempts"]` equals **3**.

</details>

---

### 90. Question

In `Agent Orchestration with LangGraph.ipynb`, compare `respond_general` (Cell 3) and `respond_general_v2` (Cell 5):

```python
# Cell 3
def respond_general(state: SupportState) -> dict:
    return {"response": f"Thanks for reaching out. A general support agent will follow up on: {state['request_text']}"}

# Cell 5
def respond_general_v2(state: SupportState) -> dict:
    return {"response": f"General inquiry received: '{state['request_text']}'. A support agent will follow up shortly."}
```

Which statements are true about these two functions? (Choose all that apply)

- [ ] **A.** Both functions accept `SupportState` and return a partial dictionary updating only the `"response"` key
- [ ] **B.** Both functions embed `state['request_text']` into the returned response string
- [ ] **C.** `respond_general_v2` is the node registered under the name `"respond_general"` in both `branching_builder` (Cell 7) and `retry_builder` (Cell 10)
- [ ] **D.** `respond_general_v2` resets `state["attempts"]` back to `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both functions take `state: SupportState` and return `{"response": ...}`.
- **Option B (Correct):** Both format `{state['request_text']}` into their response string.
- **Option C (Correct):** Cells 7 and 10 both execute `add_node("respond_general", respond_general_v2)`, demonstrating that a node's string name (`"respond_general"`) need not match the Python function name (`respond_general_v2`).
- **Option D (Incorrect):** Neither function includes `"attempts"` in its returned dictionary.

</details>

---

### 91. Question

Consider a developer who creates a `TypedDict` state with `Annotated[list, operator.add]` for a key `history`, and passes `{"history": []}` to `invoke()`:

```python
from typing import TypedDict, Annotated
import operator
from langgraph.graph import StateGraph, START, END

class AuditState(TypedDict):
    history: Annotated[list, operator.add]
    score: int

def n1(state: AuditState) -> dict:
    return {"history": ["n1"], "score": 10}

def n2(state: AuditState) -> dict:
    return {"score": 20}

def n3(state: AuditState) -> dict:
    return {"history": ["n3_a", "n3_b"]}

b = StateGraph(AuditState)
b.add_node("n1", n1)
b.add_node("n2", n2)
b.add_node("n3", n3)
b.add_edge(START, "n1")
b.add_edge("n1", "n2")
b.add_edge("n2", "n3")
b.add_edge("n3", END)

res = b.compile().invoke({"history": [], "score": 0})
```

What is `res` after `invoke` completes?

- [ ] **A.** `{'history': ['n1', 'n3_a', 'n3_b'], 'score': 20}`
- [ ] **B.** `{'history': ['n3_a', 'n3_b'], 'score': 20}`
- [ ] **C.** `{'history': ['n1', 'n2', 'n3_a', 'n3_b'], 'score': 30}`
- [ ] **D.** `KeyError: 'history'` inside `n2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `n1` appends `["n1"]` and sets `score=10`. `n2` leaves `history` untouched (no update returned for `history`) and overwrites `score=20`. `n3` appends `["n3_a", "n3_b"]`, yielding `['n1', 'n3_a', 'n3_b']` and `score: 20`.
- **Option B (Incorrect):** `operator.add` preserves `['n1']` rather than overwriting it.
- **Option C (Incorrect):** `n2` did not return `"history"`, and `score` is a plain `int` (without `operator.add`), so `20` replaces `10` rather than adding to `30`.
- **Option D (Incorrect):** Returning partial dicts without `"history"` is completely valid.

</details>

---

### 92. Question

What happens if you pass `config={"recursion_limit": 3}` when invoking the following 3-step linear graph?

```python
class S(TypedDict):
    v: int

b = StateGraph(S)
b.add_node("a", lambda s: {"v": s["v"] + 1})
b.add_node("b", lambda s: {"v": s["v"] + 1})
b.add_node("c", lambda s: {"v": s["v"] + 1})
b.add_edge(START, "a")
b.add_edge("a", "b")
b.add_edge("b", "c")
b.add_edge("c", END)
app = b.compile()
res = app.invoke({"v": 0}, config={"recursion_limit": 3})
```

- [ ] **A.** `res` returns `{'v': 3}` cleanly because exactly 3 nodes (`a`, `b`, `c`) run
- [ ] **B.** `GraphRecursionError` is raised because `recursion_limit=3` is too small for 3 sequential node steps plus termination
- [ ] **C.** `res` returns `{'v': 2}` and stops quietly at node `b`
- [ ] **D.** `compile()` raises `ValueError` because `recursion_limit` must be at least 25

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Let's trace carefully: in LangGraph, each node execution in a linear chain is one superstep (`a` = step 1, `b` = step 2, `c` = step 3), and after `c` transitions to `END` there are no more nodes to schedule, so `recursion_limit=3` succeeds with `{'v': 3}`! (Contrast with a loop where a 4th node step would be needed, or when `c` has another outgoing node.)
- **Option B (Incorrect):** `c` leads directly to `END` with no next node scheduled, so 3 supersteps complete within `recursion_limit=3`.
- **Option C (Incorrect):** `GraphRecursionError` never returns partial results silently.
- **Option D (Incorrect):** `recursion_limit` is passed to `invoke()`, not `compile()`, and has no minimum of 25.

</details>

---

### 93. Question

Wait—let's check the contrast with a **looping** graph! Look at this 1-node retry loop:

```python
class LoopS(TypedDict):
    attempts: int

def step(s: LoopS) -> dict:
    return {"attempts": s["attempts"] + 1}

def route(s: LoopS) -> str:
    return "retry" if s["attempts"] < 3 else "done"

b = StateGraph(LoopS)
b.add_node("step", step)
b.add_edge(START, "step")
b.add_conditional_edges("step", route, {"retry": "step", "done": END})
app = b.compile()
```

Wait: how many supersteps does `step` execute before reaching `END` (`attempts` starting at `0`), and what is the **minimum** `recursion_limit` integer that succeeds without raising `GraphRecursionError`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
We verified this directly in LangGraph 1.2.16:
- Calling `app.invoke({"attempts": 0}, config={"recursion_limit": 3})` raises `GraphRecursionError: Recursion limit of 3 reached without hitting a stop condition`.
- Why? `step` runs 3 times (`attempts` becomes 1, 2, 3), and LangGraph checks the recursion step counter against `recursion_limit` across supersteps including the final edge/termination check when looping, so `recursion_limit=3` hits the limit right after the 3rd loop execution, whereas `recursion_limit=4` completes cleanly with `{'attempts': 3}`.
Thus the minimum `recursion_limit` that succeeds is **4**.

</details>

---

### 94. Question

Examine the following `StateGraph` code where two nodes share the same function `bump`, registered under two different node names `"first"` and `"second"`:

```python
class CountState(TypedDict):
    n: int

def bump(state: CountState) -> dict:
    return {"n": state["n"] + 10}

b = StateGraph(CountState)
b.add_node("first", bump)
b.add_node("second", bump)
b.add_edge(START, "first")
b.add_edge("first", "second")
b.add_edge("second", END)

print(b.compile().invoke({"n": 5}))
```

What happens when this code runs?

- [ ] **A.** `add_node("second", bump)` raises `ValueError: function already registered`
- [ ] **B.** Both nodes execute sequentially, and `print(...)` outputs `{'n': 25}`
- [ ] **C.** Only `"first"` runs, outputting `{'n': 15}`
- [ ] **D.** `compile()` raises `ValueError` because node names must match function names

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangGraph keys nodes by their unique **node name string** (`"first"`, `"second"`), so reusing the same Python function under distinct node names is allowed.
- **Option B (Correct):** Starting at `n = 5`, `"first"` updates `n` to `15`, then `"second"` updates `n` to `25`, returning `{'n': 25}`.
- **Option C (Incorrect):** `"first"` connects directly to `"second"` before `END`.
- **Option D (Incorrect):** As seen in `Notes.md` and the notebook (`add_node("respond_general", respond_general_v2)`), node name strings do not have to match Python function names.

</details>

---

### 95. Question

What happens if you try to register the **same node name string** twice on the same `StateGraph` builder:

```python
b = StateGraph(SupportState)
b.add_node("respond", respond_general)
b.add_node("respond", respond_general_v2)
```

- [ ] **A.** LangGraph silently merges both functions into one parallel node
- [ ] **B.** LangGraph raises `ValueError: Node 'respond' already present.`
- [ ] **C.** LangGraph automatically renames the second node to `"respond_2"`
- [ ] **D.** Both functions run sequentially whenever `"respond"` is reached

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Duplicate node name strings are not merged.
- **Option B (Correct):** Each node in a `StateGraph` must have a unique string identifier; calling `add_node` twice with `"respond"` raises `ValueError`.
- **Option C (Incorrect):** LangGraph never auto-renames duplicate node names.
- **Option D (Incorrect):** Registration itself fails before `compile()` or `invoke()`.

</details>

---

### 96. Question

Look at this `StateGraph` snippet modeled on `Pre-Read.md` Section 3b Problem #8 and Exercise 1:

```python
class TriageState(TypedDict):
    urgency: str
    ticket_id: str

def check_urgency(state: TriageState) -> dict:
    return {}

def route_urgency(state: TriageState) -> str:
    return state["urgency"].lower()

b = StateGraph(TriageState)
b.add_node("triage", check_urgency)
b.add_node("normal_queue", lambda s: {"ticket_id": "N-100"})
b.add_edge(START, "triage")
b.add_conditional_edges("triage", route_urgency, {"low": "normal_queue", "medium": "normal_queue"})
b.add_edge("normal_queue", END)
app = b.compile()
```

Which inputs to `app.invoke(...)` will succeed, and which will fail? (Choose all that apply)

- [ ] **A.** `app.invoke({"urgency": "LOW"})` succeeds and returns `ticket_id="N-100"`
- [ ] **B.** `app.invoke({"urgency": "HIGH"})` raises `KeyError: 'high'` (unmapped route)
- [ ] **C.** `app.invoke({"urgency": "Medium"})` succeeds and returns `ticket_id="N-100"`
- [ ] **D.** `app.invoke({"urgency": "HIGH"})` succeeds because `check_urgency` returns `{}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `"LOW".lower()` is `"low"`, which maps to `"normal_queue"` → `END`, returning `ticket_id="N-100"`.
- **Option B (Correct):** `"HIGH".lower()` is `"high"`, which is absent from `{"low": "normal_queue", "medium": "normal_queue"}`, raising `KeyError: 'high'`.
- **Option C (Correct):** `"Medium".lower()` is `"medium"`, which maps to `"normal_queue"` → `END`.
- **Option D (Incorrect):** Returning `{}` simply leaves `state` unchanged; `route_urgency` still reads `state["urgency"]` (`"HIGH"`) and fails on `"high"`.

</details>

---

### 97. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 2, how is the OpenRouter API key retrieved in the Colab notebook, and how does `Notes.md` describe the same `ChatOpenAI` setup?

- [ ] **A.** Cell 2 reads `userdata.get("OPENROUTER_API_KEY")` from `google.colab`, and both point `base_url` to `"https://openrouter.ai/api/v1"`
- [ ] **B.** Cell 2 hardcodes the secret key inside `SupportState`
- [ ] **C.** `Notes.md` uses `AnthropicChat` instead of `ChatOpenAI`
- [ ] **D.** Both Cell 2 and `Notes.md` pass `api_key` inside `graph.invoke({"api_key": ...})`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notebook Cell 2 uses `from google.colab import userdata` and `api_key=userdata.get("OPENROUTER_API_KEY")` with `base_url="https://openrouter.ai/api/v1"`; `Notes.md` shows `ChatOpenAI(model=MODEL_NAME, api_key=OPENROUTER_API_KEY, base_url=OPENROUTER_BASE_URL)`.
- **Option B (Incorrect):** Secrets are never stored inside `SupportState`.
- **Option C (Incorrect):** Both use `from langchain_openai import ChatOpenAI`.
- **Option D (Incorrect):** The API key is configured on the `llm` client object, not passed in graph state.

</details>

---

### 98. Question

Suppose in `HelpdeskState` (`Pre-Read.md` Section 3c), a developer writes `check` using `state["draft"]` as follows, and forgets to connect `retrieve` → `generate`:

```python
builder = StateGraph(HelpdeskState)
builder.add_node("retrieve", retrieve)
builder.add_node("generate", generate)
builder.add_node("check", check)
builder.add_node("fallback", fallback)

builder.add_edge(START, "retrieve")
builder.add_edge("retrieve", "check")   # skipped "generate"!
builder.add_edge("generate", "check")
builder.add_conditional_edges("check", route_after_check, {"done": END, "retry": "generate", "give_up": "fallback"})
builder.add_edge("fallback", END)

app = builder.compile()
app.invoke({"question": "How long do refunds take?", "attempts": 0})
```

What happens when `app.invoke(...)` runs?

- [ ] **A.** `compile()` fails because `"generate"` has no incoming fixed edge from `"retrieve"`
- [ ] **B.** `retrieve` runs, then `check` runs immediately and raises `KeyError: 'draft'` because `generate` never executed to populate `"draft"`
- [ ] **C.** `check` runs with `draft=""` automatically and routes to `generate`
- [ ] **D.** `retrieve` automatically calls `generate` before moving to `check`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"generate"` has an incoming conditional edge (`"retry": "generate"`), and `compile()` does not check whether `"draft"` is populated before `"check"` runs.
- **Option B (Correct):** Because `"retrieve"` jumps directly to `"check"`, `"draft"` is not in the state dictionary yet, so `"7 working days" in state["draft"]` inside `check` raises `KeyError: 'draft'`.
- **Option C (Incorrect):** `TypedDict` does not auto-populate missing keys with `""`.
- **Option D (Incorrect):** Nodes only run along wired edges.

</details>

---

### 99. Question

Which of the following code snippets correctly demonstrates the `Pre-Read.md` rule: "A node receives the current state and returns a dictionary holding only the keys it changed"? (Choose all that apply)

- [ ] **A.** `def node_a(state: HelpdeskState) -> dict: return {"context": fetch_policy(state["question"])}`
- [ ] **B.** `def node_b(state: HelpdeskState) -> dict: state["attempts"] += 1; return {}`
- [ ] **C.** `def node_c(state: HelpdeskState) -> dict: return {"draft": make_answer(state), "attempts": state["attempts"] + 1}`
- [ ] **D.** `def node_d(state: HelpdeskState) -> dict: state["grounded"] = True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Returns only the newly computed `"context"` key in a dictionary.
- **Option B (Incorrect):** Returning `{}` and mutating `state["attempts"]` in place is unsafe/anti-pattern (and in LangGraph, returning `{}` does not signal a key update through channel reducers properly).
- **Option C (Correct):** Returns both updated keys (`"draft"` and `"attempts"`) cleanly in a new dictionary without mutating `state` in place.
- **Option D (Incorrect):** Mutating `state` in place and returning `None` drops the update completely (Problem #3: Lost update).

</details>

---

### 100. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 10, why is `retry_graph` superior to `branching_graph` (Cell 7) for production customer support? (Choose all that apply)

- [ ] **A.** `retry_graph` validates `state["category"] in VALID_CATEGORIES` instead of silently dumping unrecognized LLM outputs into `respond_general`
- [ ] **B.** `retry_graph` tracks `attempts` in `RetryableState` and retries up to 3 attempts (`attempts < 3`) if the LLM hallucinates an invalid category
- [ ] **C.** `retry_graph` provides a dedicated `give_up` node wired to `END` for human manual triage when 3 attempts fail
- [ ] **D.** `retry_graph` removes all `END` edges so the graph stays open forever

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `branching_graph` had an `else: return "respond_general"` catch-all that misrouted hallucinated categories (like `"BOTH"`), whereas `retry_graph` checks `VALID_CATEGORIES` first.
- **Option B (Correct):** `classify_with_tracking` increments `attempts`, and `route_after_classification` retries while `attempts < 3`.
- **Option C (Correct):** After 3 invalid attempts, `give_up_node` handles manual triage cleanly before `END`.
- **Option D (Incorrect):** All four terminal nodes (`respond_refund`, `respond_technical`, `respond_general`, `give_up`) explicitly connect to `END`.

</details>

---
### 101. Question

In `Pre-Read.md` Section 3e ("After (fixed)"), `InvoiceState` runs across three test inputs: `"clean invoice"` (succeeds on attempt 1), `"messy invoice"` (succeeds on attempt 2), and `"unreadable scan"` (exhausts `MAX_ATTEMPTS = 2` and routes to `manual_review`).

How many total node executions occur across **all three** test runs combined (counting every execution of `extract`, `validate`, `save`, and `manual_review`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `13`

#### Explanations:
Count node executions per test run:
- `"clean invoice"`: `extract` (1) → `validate` (1) → `save` (1) = **3** node executions.
- `"messy invoice"`: `extract` → `validate` → `extract` → `validate` → `save` = **5** node executions.
- `"unreadable scan"`: `extract` → `validate` → `extract` → `validate` → `manual_review` = **5** node executions.
Total = 3 + 5 + 5 = **13** node executions.

</details>

---

### 102. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 11 (`lab_builder`), you extend `retry_graph` by adding `"respond_urgent"` alongside `"classify"`, `"respond_refund"`, `"respond_technical"`, `"respond_general"`, and `"give_up"`.

In the completed `lab_builder` graph (excluding `START` and `END` themselves), how many registered worker nodes and how many conditional branch outcomes out of `"classify"` exist?

- [ ] **A.** 5 nodes and 4 branch outcomes
- [ ] **B.** 6 nodes and 5 branch outcomes
- [ ] **C.** 6 nodes and 6 branch outcomes (`retry`, `give_up`, `respond_refund`, `respond_technical`, `respond_general`, `respond_urgent`)
- [ ] **D.** 7 nodes and 6 branch outcomes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 5 nodes and 5 branch outcomes was Cell 10 (`retry_graph`) before adding `respond_urgent`.
- **Option B (Incorrect):** Adding `"respond_urgent"` adds both a 6th node and a 6th conditional path-map entry.
- **Option C (Correct):** The 6 nodes are `classify`, `respond_refund`, `respond_technical`, `respond_general`, `respond_urgent`, and `give_up`. Out of `classify`, `route_after_classification_v2` returns 6 possible labels (`"retry"`, `"give_up"`, `"respond_refund"`, `"respond_technical"`, `"respond_general"`, `"respond_urgent"`).
- **Option D (Incorrect):** Only 6 worker nodes are registered with `add_node` (excluding `START` and `END`).

</details>

---

### 103. Question

Suppose Meera's Helpdesk graph (`Pre-Read.md` Section 3c) adds an audit field `trace: Annotated[list, operator.add]` initialized to `[]`, and each node appends its own name (`["retrieve"]`, `["generate"]`, `["check"]`, `["fallback"]`).

If a customer question fails the faithfulness `check` on attempts 1 and 2, passes on attempt 3 (`MAX_ATTEMPTS = 3`), and exits to `END`, what is `len(result["trace"])`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
Trace the exact sequence of nodes executed:
1. `retrieve` (+1 → length 1)
2. `generate` (attempt 1, +1 → length 2)
3. `check` (grounded=False, retry, +1 → length 3)
4. `generate` (attempt 2, +1 → length 4)
5. `check` (grounded=False, retry, +1 → length 5)
6. `generate` (attempt 3, +1 → length 6)
7. `check` (grounded=True, done → `END`, +1 → length 7)
Total elements in `result["trace"]` = 1 + (2 × 3) = **7**.

</details>

---

### 104. Question

In Question 103's Helpdesk workflow, suppose the `retrieve` node makes 0 LLM calls, each `generate` call uses 450 input tokens + 150 output tokens, and each `check` node (RAGAS faithfulness judge) uses 600 input tokens + 50 output tokens.

If a request takes **3** `generate` + `check` cycles and then runs `fallback` (0 LLM calls), what is the total token consumption across the entire run?

- [ ] **A.** 1,250 tokens
- [ ] **B.** 2,500 tokens
- [ ] **C.** 3,750 tokens
- [ ] **D.** 4,200 tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 1,250 tokens is the cost of only 1 `generate` + `check` cycle (`600 + 650`).
- **Option B (Incorrect):** 2,500 tokens corresponds to 2 cycles.
- **Option C (Correct):** Each cycle uses `(450 + 150) + (600 + 50) = 600 + 650 = 1,250` tokens. Across 3 cycles: `3 × 1,250 = 3,750` tokens.
- **Option D (Incorrect):** Neither `retrieve` nor `fallback` calls the LLM here.

</details>

---

### 105. Question

In `Notes.md`'s `retry_graph`, `classify_with_tracking` invokes `gpt-4o-mini` (`classify` = 1 LLM call per visit). Across a batch of 100 incoming support tickets:
- 70 tickets classify validly on attempt 1,
- 20 tickets require 2 attempts,
- 10 tickets exhaust all 3 attempts and go to `give_up`.

How many total `llm.invoke()` calls are made across all 100 tickets? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `140`

#### Explanations:
Calculate LLM calls per group (`respond_*` and `give_up` make 0 LLM calls):
- 70 tickets × 1 call = 70 calls
- 20 tickets × 2 calls = 40 calls
- 10 tickets × 3 calls = 30 calls
Total = 70 + 40 + 30 = **140** `llm.invoke()` calls.

</details>

---

### 106. Question

In `Notes.md` / `Agent Orchestration with LangGraph.ipynb` Cell 10, `MAX_ATTEMPTS = 3` (`if state["attempts"] < 3: return "retry"`). Suppose a developer changes the condition to `if state["attempts"] <= 3: return "retry"` while keeping `attempts` initialized to `0` and incremented by `+1` inside `classify_with_tracking`.

If the LLM continuously returns `"INVALID"`, how many times will `classify_with_tracking` run before routing to `give_up`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
Trace `attempts` after each `classify_with_tracking` execution:
- Run 1: `attempts = 1`. `1 <= 3` is True → `"retry"`.
- Run 2: `attempts = 2`. `2 <= 3` is True → `"retry"`.
- Run 3: `attempts = 3`. `3 <= 3` is True → `"retry"`.
- Run 4: `attempts = 4`. `4 <= 3` is False → `"give_up"`.
Using `<= 3` causes an off-by-one bug: **4** executions instead of 3!

</details>

---

### 107. Question

Which of the following changes in `retry_graph` (`Agent Orchestration with LangGraph.ipynb` Cell 10) would cause an off-by-one discrepancy or crash? (Choose all that apply)

- [ ] **A.** Initializing `retry_initial_state["attempts"] = 1` instead of `0` while keeping `attempts < 3` (reduces max classifications to 2)
- [ ] **B.** Changing `attempts < 3` to `attempts <= 3` while starting at `0` (increases max classifications to 4)
- [ ] **C.** Initializing `retry_initial_state` without `"attempts"` at all (raises `KeyError: 'attempts'`)
- [ ] **D.** Initializing `retry_initial_state["category"] = None` and `retry_initial_state["response"] = None` (standard safe initialization)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Starting `attempts` at `1` makes `classify_with_tracking` output `attempts = 2` on call 1 and `3` on call 2, exiting to `give_up` after only 2 calls.
- **Option B (Correct):** Changing `< 3` to `<= 3` executes 4 classifications instead of 3.
- **Option C (Correct):** Omitting `"attempts"` causes `state["attempts"] + 1` to fail with `KeyError: 'attempts'`.
- **Option D (Incorrect):** Initializing `category=None` and `response=None` matches Cell 10's exact `retry_initial_state`.

</details>

---

### 108. Question

In `Pre-Read.md` Section 3c Step 6, `HelpdeskState` executes `retrieve` (1 step), then loops `(generate -> check)` up to `MAX_ATTEMPTS = 3` times, and finally runs `fallback` (1 step) if ungrounded.

What is the maximum total number of node executions on a single run when all 3 attempts fail (`grounded=False` every time), and what is the minimum `recursion_limit` integer needed for that worst-case path to finish cleanly without `GraphRecursionError`?

- [ ] **A.** 7 node executions; minimum `recursion_limit = 7`
- [ ] **B.** 8 node executions; minimum `recursion_limit = 8`
- [ ] **C.** 8 node executions; minimum `recursion_limit = 9`
- [ ] **D.** 6 node executions; minimum `recursion_limit = 6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 7 node executions misses `fallback`; the worst-case path executes 8 node functions (`retrieve`, 3×`generate`, 3×`check`, `fallback`).
- **Option B (Incorrect):** With 8 node executions plus the initial `__start__` transition step, `recursion_limit=8` raises `GraphRecursionError` right before `fallback` completes.
- **Option C (Correct):** The 8 node executions (`retrieve` → `generate` → `check` → `generate` → `check` → `generate` → `check` → `fallback`) plus the `__start__` superstep require a minimum `recursion_limit` of `9` to reach `END` without `GraphRecursionError`.
- **Option D (Incorrect):** 6 node executions corresponds to only 2 cycles without `fallback`.

</details>

---

### 109. Question

Consider a `StateGraph` with two `Annotated[list, operator.add]` fields, `nodes_visited` and `errors`, plus a plain `int` field `retries`:

```python
class PipeState(TypedDict):
    nodes_visited: Annotated[list, operator.add]
    errors: Annotated[list, operator.add]
    retries: int
```

Node `fetch` returns `{"nodes_visited": ["fetch"], "errors": ["timeout"]}`. Node `retry_fetch` returns `{"nodes_visited": ["fetch"], "retries": 1}`. Node `parse` returns `{"nodes_visited": ["parse"], "errors": []}`.

Starting from `{"nodes_visited": [], "errors": [], "retries": 0}`, what is the sum `len(final["nodes_visited"]) + len(final["errors"]) + final["retries"]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
Trace each field after all three nodes run:
- `nodes_visited`: `[] + ["fetch"] + ["fetch"] + ["parse"]` → length **3**.
- `errors`: `[] + ["timeout"] + []` → length **1**.
- `retries`: `0` → updated to **1**.
Sum = 3 + 1 + 1 = **5**.

</details>

---

### 110. Question

In `Pre-Read.md` Section 3e (`InvoiceState`), `FAKE_LLM` has 3 keys:
- `"clean invoice"`: 1 entry (valid float on attempt 1)
- `"messy invoice"`: 2 entries (invalid str on attempt 1, valid float on attempt 2)
- `"unreadable scan"`: 1 entry (invalid str on all attempts)

Across running all 3 inputs with `MAX_ATTEMPTS = 2`, how many times does `validate` return `{"valid": True}` vs `{"valid": False}`?

- [ ] **A.** `True` 2 times and `False` 3 times
- [ ] **B.** `True` 3 times and `False` 2 times
- [ ] **C.** `True` 2 times and `False` 2 times
- [ ] **D.** `True` 1 time and `False` 4 times

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - `"clean invoice"`: `validate` returns `True` (1st `True`).
  - `"messy invoice"`: attempt 1 returns `False` (1st `False`), attempt 2 returns `True` (2nd `True`).
  - `"unreadable scan"`: attempt 1 returns `False` (2nd `False`), attempt 2 returns `False` (3rd `False`).
  Total: `True` 2 times, `False` 3 times.
- **Option B (Incorrect):** `"unreadable scan"` never validates to `True`.
- **Option C (Incorrect):** `"unreadable scan"` runs `validate` twice, yielding two `False` outcomes (plus one from `"messy invoice"`).
- **Option D (Incorrect):** Both `"clean invoice"` and `"messy invoice"` validate to `True` once.

</details>

---

### 111. Question

A customer-support LangGraph pipeline has 4 stages: `classify` (150 input tokens, 10 output tokens), `retrieve` (0 LLM tokens), `draft_reply` (500 input tokens, 120 output tokens), and `faithfulness_check` (400 input tokens, 20 output tokens). Pricing is $0.15 per 1M input tokens and $0.60 per 1M output tokens.

If a ticket requires **2** `classify` attempts (first attempt invalid, second valid) and **1** pass through `retrieve` → `draft_reply` → `faithfulness_check`, what is the total LLM cost for **10,000** identical tickets?

- [ ] **A.** $2.76
- [ ] **B.** $3.15
- [ ] **C.** $1.92
- [ ] **D.** $4.50

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Per ticket: `2 × 150 + 500 + 400 = 1,200` input tokens and `2 × 10 + 120 + 20 = 160` output tokens. Across 10,000 tickets: `12M × $0.15 + 1.6M × $0.60 = $1.80 + $0.96 = $2.76`.
- **Option B (Incorrect):** $3.15 overestimates token counts or output cost.
- **Option C (Incorrect):** $1.92 omits part of the token total (e.g., `draft_reply` or output pricing).
- **Option D (Incorrect):** $4.50 significantly overcounts retry calls.

</details>

---

### 112. Question

Consider a support system comparing `AgentExecutor` vs `LangGraph` on a multi-step ticket workflow:
- Under `AgentExecutor`, an unguided agent on an unanswerable gift-card-with-rewards query hits `max_iterations = 15`, executing 15 LLM reasoning steps averaging 800 tokens each before failing.
- Under `LangGraph` (`HelpdeskState` with `MAX_ATTEMPTS = 3`), the graph executes `retrieve` (0 LLM tokens), 3 `generate` calls (500 tokens each), 3 `check` calls (400 tokens each), and `fallback` (0 LLM tokens).

How many fewer total tokens does the controlled `LangGraph` fallback path consume compared to the runaway `AgentExecutor` path? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9300`

#### Explanations:
- `AgentExecutor` runaway tokens: `15 × 800 = 12,000` tokens.
- `LangGraph` controlled fallback tokens: `(3 × 500) + (3 × 400) = 1,500 + 1,200 = 2,700` tokens.
- Savings: `12,000 − 2,700 = 9,300` fewer tokens (while also delivering a clean human-handoff fallback instead of an iteration-limit error).

</details>

---

### 113. Question

Which of the following accurately synthesize concepts across `Pre-Read.md`, `Notes.md`, `video_summary.md`, and `Agent Orchestration with LangGraph.ipynb`? (Choose all that apply)

- [ ] **A.** Replacing a ReAct `AgentExecutor` loop with a `StateGraph` shifts control flow from LLM thoughts to Python edges and routers while keeping LLM calls inside nodes
- [ ] **B.** Using Pydantic `Literal` validation inside a classifier node reduces invalid categories, while a state-tracked retry loop + `give_up` node provides defense-in-depth if invalid output still occurs
- [ ] **C.** Checking only a happy-path run violates End-State Standard Line 8 and hides silent bugs like unreachable `manual_review` nodes or missing exit branches
- [ ] **D.** `TypedDict` instances are plain Python `dict` objects at runtime, and `invoke()` returns an updated state dict without mutating the caller's `initial_state` dict

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Core thesis across all four source files ("LLM performs content tasks inside nodes; edges control workflow paths").
- **Option B (Correct):** `Notes.md` recommends both retry loops with `attempts` + `give_up` and Pydantic `Literal` output validation.
- **Option C (Correct):** `Pre-Read.md` Sections 3d & 3e demonstrate how testing only `"clean invoice"` hides infinite loops and orphaned `manual_review` nodes.
- **Option D (Correct):** Proven directly by Cells 0, 1, 3, and 4 of the notebook (`type(initial_state)` is `dict`, and `initial_state` remains unchanged after `graph.invoke(initial_state)`).

</details>

---

### 114. Question

Suppose a `StateGraph` has `n` linear nodes (`n1 → n2 → ... → nN → END`) and each node appends 2 items to `events: Annotated[list, operator.add]`, starting from `{"events": ["init"]}`.

If `len(result["events"])` equals `13` at `END`, how many nodes `n` are in the linear chain? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
The initial list has 1 item (`"init"`). Each of the `n` nodes appends 2 items:
`1 + 2 × n = 13`
`2 × n = 12`
`n = 6` nodes.

</details>

---

### 115. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 10 (`retry_graph`), suppose you test 4 distinct customer emails:
1. Email 1: LLM outputs `"REFUND"` on call 1.
2. Email 2: LLM outputs `"BILLING"` on call 1, `"REFUND"` on call 2.
3. Email 3: LLM outputs `"UNKNOWN"` on calls 1 and 2, `"TECHNICAL"` on call 3.
4. Email 4: LLM outputs `"BOTH"` on calls 1, 2, and 3.

Which of the following outcomes are correct across these 4 runs? (Choose all that apply)

- [ ] **A.** Email 1 ends at `respond_refund` with `attempts = 1`
- [ ] **B.** Email 2 ends at `respond_refund` with `attempts = 2`
- [ ] **C.** Email 3 ends at `respond_technical` with `attempts = 3`
- [ ] **D.** Email 4 ends at `give_up` with `attempts = 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Valid on attempt 1 → `respond_refund`, `attempts = 1`.
- **Option B (Correct):** `"BILLING"` is invalid (`attempts=1 < 3` → retry); `"REFUND"` on attempt 2 is valid → `respond_refund`, `attempts = 2`.
- **Option C (Correct):** Attempts 1 and 2 are invalid (`attempts < 3` → retry); attempt 3 yields `"TECHNICAL"` which is checked for validity **before** checking `attempts < 3`, so it routes to `respond_technical` with `attempts = 3`.
- **Option D (Correct):** All 3 attempts yield `"BOTH"` (invalid), and at `attempts = 3`, `attempts < 3` is `False`, so it routes to `give_up` with `attempts = 3`.

</details>

---

### 116. Question

In `Pre-Read.md` Section 3e (`InvoiceState`), suppose `MAX_ATTEMPTS` is increased from `2` to `4`, and `FAKE_LLM["slow invoice"]` contains 3 items:
`[{"amount": "bad1"}, {"amount": "bad2"}, {"amount": 499.5}]`.

What happens when `app.invoke({"text": "slow invoice", "attempts": 0})` runs?

- [ ] **A.** `status = "saved"`, `attempts = 3`
- [ ] **B.** `status = "saved"`, `attempts = 4`
- [ ] **C.** `status = "sent to manual review"`, `attempts = 4`
- [ ] **D.** `IndexError` on attempt 4

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Attempt 1 (`attempts=0` → `1`): `outputs[0]` (`"bad1"` → `valid=False`, `1 < 4` → retry). Attempt 2 (`attempts=1` → `2`): `outputs[1]` (`"bad2"` → `valid=False`, `2 < 4` → retry). Attempt 3 (`attempts=2` → `3`): `outputs[2]` (`499.5` is a `float` → `valid=True` → `"ok"` → `save`), ending with `status = "saved"` and `attempts = 3`.
- **Option B (Incorrect):** It passes validation on attempt 3 and exits via `save` without running a 4th attempt.
- **Option C (Incorrect):** `499.5` is a valid `float`, so it does not go to `manual_review`.
- **Option D (Incorrect):** Even if it reached attempt 4, `min(state["attempts"], len(outputs) - 1)` prevents `IndexError`.

</details>

---

### 117. Question

A team designs a LangGraph workflow with 1 entry node `classify`, 3 specialist nodes (`billing`, `tech`, `general`), 1 shared `create_ticket` node, a conditional priority check after `create_ticket` routing either to `urgent_dispatch` or `standard_close`, and `END` edges from both `urgent_dispatch` and `standard_close` (based on `Notes.md` "Designing flows with conditional paths").

How many total registered worker nodes (`add_node`) and how many fixed `add_edge` connections (`START → classify`, `billing → create_ticket`, `tech → create_ticket`, `general → create_ticket`, `urgent_dispatch → END`, `standard_close → END`) exist in this graph?

- [ ] **A.** 7 worker nodes and 6 fixed `add_edge` calls
- [ ] **B.** 7 worker nodes and 5 fixed `add_edge` calls
- [ ] **C.** 6 worker nodes and 6 fixed `add_edge` calls
- [ ] **D.** 8 worker nodes and 7 fixed `add_edge` calls

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The 7 worker nodes are `classify`, `billing`, `tech`, `general`, `create_ticket`, `urgent_dispatch`, and `standard_close`. The 6 fixed `add_edge` connections are `START → classify`, the 3 specialist edges into `create_ticket`, and the 2 exit edges (`urgent_dispatch → END`, `standard_close → END`).
- **Option B (Incorrect):** Omitting 1 fixed edge would miss either `START → classify` or one of the two `END` edges.
- **Option C (Incorrect):** Counting all 7 worker nodes gives 7, not 6.
- **Option D (Incorrect):** `START` and `END` are built-in sentinels, not registered worker nodes.

</details>

---

### 118. Question

Which of the following pairs of `(Problem, Symptom/Error)` accurately match Section 3b of `Pre-Read.md`? (Choose all that apply)

- [ ] **A.** Missing start value (`invoke()` omits `"attempts": 0`) → `KeyError: 'attempts'`
- [ ] **B.** Unknown node name (`add_edge("generate", "checker")`) → `ValueError` at `compile()`
- [ ] **C.** Unmapped route (router returns `"give_up"`, map lacks it) → `KeyError: 'give_up'`
- [ ] **D.** Endless retry (retry edge with no attempt counter) → `GraphRecursionError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Directly matches Table 3b row #2.
- **Option B (Correct):** Directly matches Table 3b row #6.
- **Option C (Correct):** Directly matches Table 3b row #8.
- **Option D (Correct):** Directly matches Table 3b row #9.

</details>

---

### 119. Question

Suppose a student defines `HelpdeskState` with `attempts: int`, initializes `attempts=0`, and puts `"attempts": state["attempts"] + 1` inside `generate`. However, they accidentally wire the retry edge from `check` back to **`retrieve`** instead of `generate` (`"retry": "retrieve"`), and `retrieve` returns `{"context": ..., "attempts": 0}` (resetting `attempts` to `0` on every retry).

What happens when `check` returns `grounded = False` on every draft?

- [ ] **A.** `attempts` keeps resetting to `0` inside `retrieve`, then becoming `1` in `generate`, so `attempts >= 3` is never reached and the run crashes with `GraphRecursionError`
- [ ] **B.** `generate` still reaches `attempts = 3` and exits cleanly to `fallback`
- [ ] **C.** `compile()` detects the cycle through `retrieve` and raises `ValueError`
- [ ] **D.** `retrieve` refuses to overwrite `"attempts"` because `"attempts"` is an `int`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Resetting `attempts` to `0` on every loop iteration defeats the loop counter: `attempts` oscillates `0 → 1 → 0 → 1...` forever until hitting `recursion_limit` and raising `GraphRecursionError`.
- **Option B (Incorrect):** `attempts` never reaches `2` or `3`.
- **Option C (Incorrect):** Multi-node cycles are structurally valid at `compile()` time.
- **Option D (Incorrect):** Plain `int` keys overwrite normally when returned by any node.

</details>

---

### 120. Question

In `Pre-Read.md` Section 3c Step 2 & Exercise 4, compare two `TypedDict` schemas when 4 sequential nodes (`n1 → n2 → n3 → n4 → END`) each return `{"log": ["step"]}`, starting from `{"log": []}`:
- Graph A declares `log: list`
- Graph B declares `log: Annotated[list, operator.add]`

What is `len(result_B["log"]) - len(result_A["log"])`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
- In Graph A (`log: list`), each node overwrites `log`, so only `n4`'s `["step"]` survives: `len(result_A["log"]) = 1`.
- In Graph B (`log: Annotated[list, operator.add]`), all 4 lists concatenate: `len(result_B["log"]) = 4`.
- Difference: `4 − 1 = 3`.

</details>

---

### 121. Question

A student combines concepts from Modules 2 and 3 into one orchestrated LangGraph workflow (as envisioned in Section 1 of `Pre-Read.md`):
1. Node `score_risk`: runs a `scikit-learn` / `joblib` churn model from Module 2.
2. Conditional edge: if `risk >= 0.7`, route to `draft_retention_offer`; else route to `standard_email`.
3. Node `guardrail_check`: runs a RAGAS/guardrail check from Session 18.1; retries `draft_retention_offer` up to `MAX_ATTEMPTS = 2`, else `human_handoff`.

Which LangGraph principles from `Pre-Read.md` and `Notes.md` does this architecture follow? (Choose all that apply)

- [ ] **A.** Reuse of existing ML models, retrievers, and guardrail checks as discrete nodes inside a single `StateGraph`
- [ ] **B.** Keeping deterministic threshold branching (`risk >= 0.7`) in a Python conditional router outside the LLM
- [ ] **C.** Bounded retry with a state counter and an explicit fallback (`human_handoff`)
- [ ] **D.** Leaving the entire workflow sequence to a ReAct `AgentExecutor` prompt

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Section 1 & 3a highlight turning earlier course components (retrievers, RAGAS checks, guardrails, tools) into nodes.
- **Option B (Correct):** `Notes.md` emphasizes placing business rules in conditional edge functions outside the LLM.
- **Option C (Correct):** `MAX_ATTEMPTS = 2` + `human_handoff` satisfies controlled failure.
- **Option D (Incorrect):** The workflow explicitly uses `StateGraph` orchestration rather than unguided ReAct routing.

</details>

---

### 122. Question

Look at the `Pre-Read.md` Section 3c Step 6 `route_after_check` logic:

```python
MAX_ATTEMPTS = 3

def route_after_check(state: HelpdeskState) -> str:
    if state["grounded"]:
        return "done"
    if state["attempts"] >= MAX_ATTEMPTS:
        return "give_up"
    return "retry"
```

Suppose `generate` was invoked **once** (`attempts = 1`), and `check` evaluates `"7 working days" in state["draft"]` where `draft = "Refunds are processed within 5 working days."`. What does `route_after_check` return?

- [ ] **A.** `"done"`
- [ ] **B.** `"retry"`
- [ ] **C.** `"give_up"`
- [ ] **D.** `None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"7 working days" in "Refunds are processed within 5 working days."` is `False`, so `state["grounded"]` is `False`.
- **Option B (Correct):** `grounded` is `False` and `attempts >= 3` (`1 >= 3`) is `False`, so `route_after_check` returns `"retry"`.
- **Option C (Incorrect):** `"give_up"` only triggers once `attempts >= 3` (while still ungrounded).
- **Option D (Incorrect):** `route_after_check` always returns one of `"done"`, `"give_up"`, or `"retry"`.

</details>

---

### 123. Question

In `Agent Orchestration with LangGraph.ipynb` Cell 6, look at `route_by_category`:

```python
def route_by_category(state: SupportState) -> str:
    category = state.get("category", "GENERAL")
    if category == "REFUND":
        return "respond_refund"
    elif category == "TECHNICAL":
        return "respond_technical"
    else:
        return "respond_general"
```

Suppose `state` is `{"request_text": "My app crashed", "category": "technical", "response": None, "attempts": 0}` (lowercase `"technical"`). Which node does `branching_graph` execute next?

- [ ] **A.** `respond_technical`
- [ ] **B.** `respond_general`
- [ ] **C.** `respond_refund`
- [ ] **D.** Raises `KeyError: 'technical'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 6 compares `category == "TECHNICAL"` without calling `.upper()`, so `"technical" == "TECHNICAL"` is `False`.
- **Option B (Correct):** Because `"technical"` matches neither `"REFUND"` nor `"TECHNICAL"`, execution falls into `else: return "respond_general"` (another reason why `classify_request` in Cell 2 normalizes with `.strip().upper()`!).
- **Option C (Incorrect):** `"technical" == "REFUND"` is `False`.
- **Option D (Incorrect):** The `else` branch returns `"respond_general"`, which is mapped in `add_conditional_edges`.

</details>

---

### 124. Question

When comparing deployment and observability in `Notes.md` (`LangSmith and deployment`), which statements are accurate? (Choose all that apply)

- [ ] **A.** LangSmith is used for debugging, testing, evaluating, and benchmarking LLM applications
- [ ] **B.** Production deployment typically involves containerizing with Docker and automating/orchestrating with tools like Kubernetes, Jenkins, AWS ECS, or Fargate
- [ ] **C.** Production deployment requires DevOps/MLOps skills and is typically handled by an ML or MLOps engineer
- [ ] **D.** Calling `builder.compile()` automatically builds a Docker image and deploys to AWS Fargate

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Notes.md` highlights LangSmith for debugging, testing, evaluating, benchmarking, and deploying LLM apps.
- **Option B (Correct):** `Notes.md` explicitly lists Docker, Kubernetes, Jenkins, AWS ECS, and Fargate.
- **Option C (Correct):** `Notes.md` notes that deployment is a separate DevOps/MLOps process usually handled by an ML engineer or MLOps engineer.
- **Option D (Incorrect):** `builder.compile()` creates an in-memory runnable Python graph, not a cloud deployment.

</details>

---

### 125. Question

A final-capstone audit of a customer-support `StateGraph` reveals the following four facts:
1. All 6 nodes (`classify`, `respond_refund`, `respond_technical`, `respond_general`, `respond_urgent`, `give_up`) are registered and reachable from `START`.
2. `classify` has a conditional edge with `route_after_classification_v2` checking `VALID_CATEGORIES_V2` and `attempts < 3`.
3. `respond_urgent` has **no** outgoing edge to `END`.
4. `audit_log` is declared as `audit_log: list` and updated by both `classify` and `respond_*`.

Which End-State Standard checks (Section 3d) or Troubleshooting items (Section 3b) are **still violated** by this graph? (Choose all that apply)

- [ ] **A.** End-State Check #5 / Problem #7 (Dead-end node): `respond_urgent` lacks an explicit edge to `END`, so urgent runs stop without intentionally reaching `END`
- [ ] **B.** Problem #5 (Overwritten list): `audit_log` lacks `Annotated[list, operator.add]`, so `respond_*` silently overwrites `classify`'s log entry
- [ ] **C.** Problem #6 (Unknown node name): `compile()` must fail with `ValueError` because `respond_urgent` has no edge to `END`
- [ ] **D.** Problem #9 (Endless retry): the loop has no exit branch

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `respond_urgent` is a dead-end node lacking `add_edge("respond_urgent", END)`, violating End-State Standard Check #5.
- **Option B (Correct):** Without `Annotated[list, operator.add]`, `audit_log` overwrites earlier entries silently (Problem #5).
- **Option C (Incorrect):** Missing an outgoing edge from a registered node does **not** raise `ValueError` at `compile()`; it fails silently at runtime by stopping early.
- **Option D (Incorrect):** `attempts < 3` with `give_up` provides a bounded exit branch.

</details>

---
