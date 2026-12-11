# Mock Test 125 — Building an AI Agent with LangChain

### 1. Question

A customer support team deploys a standard RAG chatbot that indexes the store's FAQ policy PDF. A user asks: "My order ORD-1042 came three days ago and the box is damaged. Can I still get a refund?" The bot repeatedly replies with the generic 7-day refund policy paragraph without saying yes or no.

What is the fundamental reason the RAG pipeline fails to resolve this request?

- [ ] **A.** The vector database chunk size is too large to retrieve the refund policy paragraph accurately.
- [ ] **B.** A fixed RAG pipeline only retrieves static text and cannot call a live order-lookup tool to check when ORD-1042 was delivered.
- [ ] **C.** RAG pipelines require `temperature=0.9` to combine policy documents with order identifiers.
- [ ] **D.** The user included an uppercase order code (`ORD-1042`), which embeddings cannot encode.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The bot retrieved and returned the exact refund policy paragraph word for word, so retrieval chunking is not the problem.
- **Option B (Correct):** Static policy documents cannot reveal when a specific order was delivered; answering yes or no requires an agent with a tool that queries the live order system.
- **Option C (Incorrect):** Raising temperature adds randomness rather than tool-calling capability; predictable agents actually use `temperature=0`.
- **Option D (Incorrect):** Embedding models can encode alphanumeric strings, and the issue is missing live data lookup rather than embedding failure.

</details>

---

### 2. Question

Which statement best captures the architectural shift when moving from a LangChain chain or RAG pipeline to an AI agent?

- [ ] **A.** An agent replaces Python functions with prompt-only templates so no external code ever executes.
- [ ] **B.** An agent runs a fixed Retrieval -> Generation -> Output sequence faster by caching intermediate embeddings.
- [ ] **C.** Instead of following a developer-scripted fixed sequence for every query, an agent lets the LLM decide the next action dynamically in a loop.
- [ ] **D.** An agent eliminates the need for system prompts by automatically discovering functions on the local filesystem.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Agents explicitly depend on external Python functions wrapped as tools to look up live data or compute results.
- **Option B (Incorrect):** Retrieval -> Generation -> Output describes a fixed RAG pipeline, not an agent's dynamic decision loop.
- **Option C (Correct):** The core mental shift is moving from a scripted pipeline (same steps every time) to a decision-based loop where the LLM selects tools per question until it can answer.
- **Option D (Incorrect):** ReAct agents require a prompt template with explicit tool descriptions and formatting instructions; they do not scan the filesystem.

</details>

---

### 3. Question

Select every correct statement comparing a fixed RAG pipeline with a LangChain ReAct agent.

- [ ] **A.** A fixed RAG pipeline executes retrieval and generation in the same predetermined order for every user query.
- [ ] **B.** A ReAct agent can take zero tool calls for a simple greeting, one tool call for one query, and multiple tool calls for another.
- [ ] **C.** A fixed RAG pipeline natively selects between unrelated live APIs such as Cricbuzz, weather, and Yahoo Finance at runtime without agent logic.
- [ ] **D.** A ReAct agent requires explicit stop conditions such as `max_iterations` because its decision loop can repeat indefinitely if left unchecked.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** RAG follows a fixed Query -> Retrieval -> Generation -> Output pipeline regardless of the question.
- **Option B (Correct):** Because the path is not known in advance, an agent dynamically chooses as many (or as few) tool calls as the question requires.
- **Option C (Incorrect):** Choosing dynamically among live APIs like cricket, weather, or stock APIs is precisely why an agent loop is needed instead of a fixed RAG pipeline.
- **Option D (Correct):** The ReAct loop has no built-in exit other than producing a final answer, so `AgentExecutor` enforces limits like `max_iterations` and `max_execution_time`.

</details>

---

### 4. Question

In prompt engineering and LangChain, what does "ReAct" stand for, and how does it relate to Chain-of-Thought prompting?

- [ ] **A.** Recursive Activation; it replaces text reasoning with neural network weight updates during inference.
- [ ] **B.** Reason + Act; it extends chain-of-thought style reasoning by interleaving thoughts with tool actions and real observations.
- [ ] **C.** Retrieve + Actuate; it is a vector store indexing algorithm used before calling `ChatOpenAI`.
- [ ] **D.** Reactive Execution; it runs all available tools in parallel on every single user prompt.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** ReAct is a prompting pattern and does not update model weights during inference.
- **Option B (Correct):** ReAct stands for Reason + Act, related to chain-of-thought prompting, where the LLM reasons (`Thought`), invokes a tool (`Action`), and reads the returned result (`Observation`).
- **Option C (Incorrect):** ReAct is not a vector store indexing algorithm.
- **Option D (Incorrect):** Classic ReAct executes one chosen action sequentially per reasoning turn rather than running every tool in parallel.

</details>

---

### 5. Question

What is the exact repeating sequence of stages inside one iteration of the ReAct loop?

- [ ] **A.** Observation -> Action -> Thought
- [ ] **B.** Action -> Thought -> Observation
- [ ] **C.** Thought -> Action -> Observation
- [ ] **D.** Final Answer -> Thought -> Action

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** An observation cannot occur before an action has been chosen and executed.
- **Option B (Incorrect):** In ReAct, the model reasons about which tool to call before executing the action.
- **Option C (Correct):** Each ReAct step begins with a `Thought` (deciding what to do), followed by an `Action` (calling the tool with arguments), and an `Observation` (receiving and analyzing the tool output).
- **Option D (Incorrect):** `Final Answer` exits the loop once enough observations are gathered; it does not start each iteration.

</details>

---

### 6. Question

During a ReAct agent run, a tool returns an `Observation` that answers only half of the user's two-part question. What does the agent loop do next?

- [ ] **A.** It immediately terminates and returns the partial `Observation` as `Final Answer`.
- [ ] **B.** It returns to the `Thought` stage, appends the trace to `{agent_scratchpad}`, and decides the next `Action`.
- [ ] **C.** It raises `OutputParserException` because a single tool call must resolve the entire query.
- [ ] **D.** It resets `{agent_scratchpad}` to an empty string and restarts from the original prompt without memory of the first tool call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** When the observation does not yet hold the complete final answer, the loop continues rather than terminating early.
- **Option B (Correct):** LangChain pastes earlier Thoughts, Actions, and Observations into `{agent_scratchpad}` and sends the prompt back to the LLM for the next `Thought` stage.
- **Option C (Incorrect):** Multi-step tool calls are normal in ReAct and do not trigger `OutputParserException`.
- **Option D (Incorrect):** Clearing the scratchpad would make the agent forget what it already discovered and repeat the first step forever.

</details>

---

### 7. Question

Why does the conceptual ReAct loop diagram pose a real cost risk if deployed without `AgentExecutor` safeguards?

- [ ] **A.** Every `Observation` automatically re-indexes the entire vector store in cloud storage.
- [ ] **B.** The loop has no built-in exit other than finding a final answer, so an unresolvable step can trigger repeated LLM API calls.
- [ ] **C.** Each tool function runs on dedicated OpenAI GPU instances even when written in local Python.
- [ ] **D.** LangChain charges a per-docstring licensing fee whenever `verbose=True` is enabled.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Standard tool calls do not re-index vector databases on each observation.
- **Option B (Correct):** Because the loop only exits naturally when the model decides it has a final answer, a stuck agent keeps making billable LLM API calls unless capped by `max_iterations` or `max_execution_time`.
- **Option C (Incorrect):** Local Python tools execute locally; it is the repeated LLM reasoning calls that consume GPU compute and API budget on the provider's servers.
- **Option D (Incorrect):** `verbose=True` is simply local console logging and incurs no licensing fee.

</details>

---

### 8. Question

When a LangChain ReAct agent decides which tool to invoke for a user query, which parts of a Python tool function does the LLM actually inspect?

- [ ] **A.** Only the tool's name and description (docstring), along with any format hints placed in the prompt.
- [ ] **B.** The full Python AST and body of the function, including internal `if/else` branches and dictionary keys.
- [ ] **C.** The compiled bytecode in `__pycache__` generated when `@tool` wraps the function.
- [ ] **D.** Only the return type annotation (`-> str`), ignoring the function name and docstring.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The LLM never sees your Python implementation; it relies solely on the tool's name and description (populated from the docstring when using `@tool`).
- **Option B (Incorrect):** Function bodies and internal dictionary contents are not serialized into `{tools}`.
- **Option C (Incorrect):** Bytecode is never sent to the LLM.
- **Option D (Incorrect):** The name and description are the primary signals the LLM uses to select and format inputs for a tool.

</details>

---

### 9. Question

Select every element that a high-quality tool description should explicitly communicate to the LLM in a ReAct agent.

- [ ] **A.** What the tool does.
- [ ] **B.** When the LLM should (or should not) use the tool.
- [ ] **C.** The exact input format expected by the tool, with a concrete example.
- [ ] **D.** The Python version and memory address of the underlying function object.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Stating what the tool does lets the LLM map user intent to capability.
- **Option B (Correct):** Clarifying when to use (and not use) a tool prevents overlapping-tool confusion and skipped tools.
- **Option C (Correct):** Specifying the exact input format (such as `ORD-1042` rather than `order_id='ORD-1042'`) prevents malformed `Action Input` values.
- **Option D (Incorrect):** Runtime metadata like Python version or memory address is irrelevant and wastes prompt tokens.

</details>

---

### 10. Question

Why should `temperature=0` be configured on the `ChatOpenAI` or `ChatGroq` model powering a ReAct agent?

- [ ] **A.** Setting `temperature=0` disables the need for `{agent_scratchpad}` in `PromptTemplate`.
- [ ] **B.** An agent's output is parsed line by line, so `temperature=0` makes tool choices and formatting reproducible and debuggable across runs.
- [ ] **C.** Setting `temperature=0` doubles the `max_iterations` ceiling automatically.
- [ ] **D.** Higher temperatures cause `@tool` decorators to raise `TypeError` during import.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `{agent_scratchpad}` is always mandatory in `create_react_agent` regardless of temperature.
- **Option B (Correct):** With `temperature=0.7` or `0.9`, the same question may pick different tools or break line-by-line ReAct formatting across runs; `temperature=0` yields deterministic, debuggable traces.
- **Option C (Incorrect):** `temperature` is an LLM sampling parameter and does not alter `AgentExecutor` iteration limits.
- **Option D (Incorrect):** `@tool` decoration happens at Python definition time and is unaffected by the LLM's temperature setting.

</details>

---

### 11. Question

After decorating a Python function `def calculate(expression: str) -> str:` with `@tool` from `langchain_core.tools`, what type of object does `calculate` become?

- [ ] **A.** A standard Python generator that yields tokens one at a time.
- [ ] **B.** A LangChain `StructuredTool` object that exposes `.name`, `.description`, and `.invoke(...)`.
- [ ] **C.** A compiled Cython extension module.
- [ ] **D.** A raw `PromptTemplate` string formatted with `{tools}`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `@tool` does not turn the function into a Python generator.
- **Option B (Correct):** The `@tool` decorator wraps the Python function as a LangChain `StructuredTool`, storing the docstring in `.description` and requiring `.invoke(...)` to run.
- **Option C (Incorrect):** No Cython compilation occurs.
- **Option D (Incorrect):** A tool is a runnable LangChain tool object, not a `PromptTemplate`.

</details>

---

### 12. Question

A developer defines `calculate` using `@tool` and then executes `calculate("10 + 20")` in a notebook cell. What happens?

- [ ] **A.** It returns `'30'`.
- [ ] **B.** It returns `30` as an integer.
- [ ] **C.** It raises `TypeError: 'StructuredTool' object is not callable`.
- [ ] **D.** It launches an interactive ReAct loop in the terminal.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Direct function-call syntax fails on a `StructuredTool` object.
- **Option B (Incorrect):** Even with `.invoke("10 + 20")`, the function returns a string `'30'`, and direct calling raises a `TypeError`.
- **Option C (Correct):** Once decorated with `@tool`, `calculate` is a `StructuredTool` rather than a plain callable function, so calling `calculate("10 + 20")` raises `TypeError: 'StructuredTool' object is not callable`.
- **Option D (Incorrect):** Calling a standalone tool does not start `AgentExecutor`.

</details>

---

### 13. Question

Select every valid operation on the `@tool`-decorated `calculate` object in LangChain.

- [ ] **A.** `calculate.name` to read the tool's registered name.
- [ ] **B.** `calculate.description` to inspect the description derived from its docstring.
- [ ] **C.** `calculate.invoke("15 * 0.2")` to execute the tool directly during testing.
- [ ] **D.** `calculate("15 * 0.2")` to invoke the tool as a plain Python function.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.name` returns `'calculate'`.
- **Option B (Correct):** `.description` returns the docstring text passed to the LLM.
- **Option C (Correct):** `.invoke("15 * 0.2")` runs the underlying function and returns `'3.0'`.
- **Option D (Incorrect):** Calling a `StructuredTool` directly with parentheses raises `TypeError: 'StructuredTool' object is not callable`.

</details>

---

### 14. Question

How does defining a tool with `Tool(name="search_faq", func=faq_lookup, description=...)` differ from using the `@tool` decorator on `faq_lookup`?

- [ ] **A.** `Tool(...)` explicitly passes `name`, `func`, and `description` as arguments, whereas `@tool` derives the name from the function name and the description from its docstring.
- [ ] **B.** `Tool(...)` allows multiple positional arguments in text ReAct agents, whereas `@tool` only accepts integers.
- [ ] **C.** `Tool(...)` bypasses `AgentExecutor` and runs directly inside OpenAI's servers.
- [ ] **D.** `@tool` cannot return strings, whereas `Tool(...)` always returns strings.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Option A (`@tool`) uses the function's name and docstring automatically, while Option B (`Tool` class) explicitly specifies `name`, `func`, and `description`, allowing you to test the plain Python function `faq_lookup(...)` directly before wrapping it.
- **Option B (Incorrect):** Text ReAct agents pass a single string input to each tool regardless of whether `@tool` or `Tool` was used.
- **Option C (Incorrect):** Both tool wrappers run locally under `AgentExecutor`.
- **Option D (Incorrect):** Both `@tool` functions and `Tool` wrappers should return strings.

</details>

---

### 15. Question

What happens in Python if a developer places `@any` directly above `def helper(x: str) -> str:` without defining or importing `any` as a decorator first?

- [ ] **A.** Python treats `@any` as a wildcard decorator that automatically creates a LangChain tool.
- [ ] **B.** Python raises an error because a decorator name must already be defined before it can wrap a function.
- [ ] **C.** Python silently ignores `@any` and leaves `helper` as an ordinary function.
- [ ] **D.** Python maps `@any` to the built-in `any()` function and returns a boolean `True`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python has no built-in `@any` wildcard decorator for LangChain.
- **Option B (Correct):** As noted in the decorator rules, a decorator must be defined or imported before use (`from langchain_core.tools import tool`); using an undefined decorator name fails, and even Python's built-in `any(func)` raises `TypeError: 'function' object is not iterable`.
- **Option C (Incorrect):** Python always evaluates decorator expressions at function definition time rather than ignoring them.
- **Option D (Incorrect):** Calling built-in `any` on a function object fails with `TypeError` because a function is not iterable.

</details>

---

### 16. Question

When `search_faq.invoke("What's your refund policy?")` returns `"Refunds are available within 30 days of purchase with a valid receipt."`, how was that response produced?

- [ ] **A.** The `search_faq` tool internally called `gpt-4o-mini` to summarize the dictionary.
- [ ] **B.** The tool ran deterministic Python string matching against `FAQ_DATABASE` and fetched the stored text without calling any LLM.
- [ ] **C.** LangChain queried ChromaDB using cosine similarity on the dictionary keys.
- [ ] **D.** `AgentExecutor` generated the sentence from its pretraining weights.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** No LLM call occurs inside `search_faq`.
- **Option B (Correct):** `search_faq` simply lowercases the query, checks dictionary topics in `FAQ_DATABASE`, and returns the exact stored string—it is fetched, not AI-generated.
- **Option C (Incorrect):** `FAQ_DATABASE` is a plain Python dictionary, not a ChromaDB vector store.
- **Option D (Incorrect):** Calling `search_faq.invoke(...)` directly does not involve `AgentExecutor` or any LLM.

</details>

---

### 17. Question

Which three components must be passed to `create_react_agent(...)` to assemble a ReAct agent in LangChain?

- [ ] **A.** A vector store, a text splitter, and a CSV file path.
- [ ] **B.** An LLM (`llm`), a list of tools (`tools`), and a ReAct prompt template (`prompt`).
- [ ] **C.** `max_iterations`, `max_execution_time`, and `verbose`.
- [ ] **D.** A Pydantic `BaseModel`, a `StrOutputParser`, and `temperature`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Vector stores and splitters belong to RAG ingestion pipelines, not the required signature of `create_react_agent`.
- **Option B (Correct):** Creating a ReAct agent requires exactly three ingredients: `llm`, `tools`, and `prompt`.
- **Option C (Incorrect):** `max_iterations`, `max_execution_time`, and `verbose` are arguments to `AgentExecutor`, not `create_react_agent`.
- **Option D (Incorrect):** `create_react_agent` uses a ReAct output parser internally rather than taking a `StrOutputParser` or `BaseModel`.

</details>

---

### 18. Question

Select every placeholder that is compulsory inside a `PromptTemplate` passed to `create_react_agent`.

- [ ] **A.** `{tools}`
- [ ] **B.** `{tool_names}`
- [ ] **C.** `{agent_scratchpad}`
- [ ] **D.** `{max_iterations}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `{tools}` injects each tool's name and description into the prompt; omitting it causes `create_react_agent` to raise a `ValueError`.
- **Option B (Correct):** `{tool_names}` lists valid action names (`Action: one of [{tool_names}]`) and is compulsory for `create_react_agent`.
- **Option C (Correct):** `{agent_scratchpad}` holds the running history of previous Thoughts, Actions, and Observations on every loop turn.
- **Option D (Incorrect):** `max_iterations` is enforced by `AgentExecutor`, not injected as a prompt placeholder.

</details>

---

### 19. Question

What is the exact role of `{agent_scratchpad}` in a LangChain ReAct prompt?

- [ ] **A.** It stores API keys securely so they are never logged when `verbose=True`.
- [ ] **B.** It is the slot where LangChain pastes all earlier Thoughts, Actions, and Observations on each turn of the loop.
- [ ] **C.** It caches Python `eval` exceptions across separate user sessions.
- [ ] **D.** It specifies the list of allowed tool names separated by commas.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** API keys are stored in `.env` or Colab `userdata`, never in `{agent_scratchpad}`.
- **Option B (Correct):** Without `{agent_scratchpad}`, the LLM would have no memory of tools it already ran or observations it already received during the current query.
- **Option C (Incorrect):** Scratchpad contents are per-invocation loop traces, not cross-session exception caches.
- **Option D (Incorrect):** Comma-separated tool names belong to `{tool_names}`, not `{agent_scratchpad}`.

</details>

---

### 20. Question

How do responsibilities divide between the `agent` returned by `create_react_agent` and the `AgentExecutor` wrapper?

- [ ] **A.** The `agent` executes Python functions directly on disk, while `AgentExecutor` only formats the system prompt.
- [ ] **B.** The `agent` only decides the next step (or final answer) from the current prompt, while `AgentExecutor` runs the loop, executes tools, feeds back observations, and enforces stop limits.
- [ ] **C.** `AgentExecutor` chooses which tool to call using regex rules, while the `agent` runs `eval()`.
- [ ] **D.** Both perform identical roles; `AgentExecutor` is only used when `verbose=False`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The `agent` runnable never executes tool functions itself; it only emits parsed action/finish instructions.
- **Option B (Correct):** As summarized in Step 5 of the Pre-Read, the agent only decides; `AgentExecutor` orchestrates the loop—calling the LLM, running the selected tool, passing back the `Observation`, and enforcing `max_iterations` / `max_execution_time`.
- **Option C (Incorrect):** The LLM inside `agent` selects tools via reasoning, not hardcoded regex rules in `AgentExecutor`.
- **Option D (Incorrect):** You cannot run the loop automatically without `AgentExecutor` (or a custom loop), regardless of `verbose`.

</details>

---

### 21. Question

If you instantiate `AgentExecutor(agent=agent, tools=tools)` without specifying `max_iterations` or `max_execution_time`, what default values apply in LangChain?

- [ ] **A.** `max_iterations=5` and `max_execution_time=30`
- [ ] **B.** `max_iterations=10` and `max_execution_time=60`
- [ ] **C.** `max_iterations=15` and `max_execution_time=None`
- [ ] **D.** `max_iterations=1` and `max_execution_time=15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `5` and `30` are recommended safe values shown in the Pre-Read/Notes examples, not the library defaults.
- **Option B (Incorrect):** `10` is used in one lecture snippet, not the default in `AgentExecutor`'s source code.
- **Option C (Correct):** Inspecting `AgentExecutor` source code shows that `max_iterations` defaults to `15` and `max_execution_time` defaults to `None`.
- **Option D (Incorrect):** `max_iterations=1` would prevent any multi-step query from completing and is not the default.

</details>

---

### 22. Question

What does setting `handle_parsing_errors=True` in `AgentExecutor` accomplish?

- [ ] **A.** It suppresses Python `KeyError` exceptions raised inside a custom tool's dictionary lookup.
- [ ] **B.** When the LLM outputs prose that does not match the `Action:` / `Action Input:` format, it sends the parsing error back to the LLM to retry instead of crashing with `OutputParserException`.
- [ ] **C.** It automatically strips quotes and whitespace from `Action Input` strings before calling any tool.
- [ ] **D.** It hides deprecation warnings emitted by `langchain_classic`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unhandled Python exceptions inside tools still crash the run; tools themselves must handle errors like missing keys and return strings.
- **Option B (Correct):** `handle_parsing_errors=True` catches `OutputParserException` from malformed LLM replies and feeds a correction message back into the loop so the LLM can reformat its answer.
- **Option C (Incorrect):** Input cleaning (`.strip().strip("'\"").upper()`) must still be implemented inside the Python tool function.
- **Option D (Incorrect):** Deprecation warnings are suppressed via `warnings.filterwarnings(...)`, not `handle_parsing_errors`.

</details>

---

### 23. Question

How does changing `verbose=True` to `verbose=False` affect `AgentExecutor.invoke(...)`?

- [ ] **A.** `verbose=False` prevents the agent from calling more than one tool.
- [ ] **B.** `verbose=False` runs the agent silently without printing intermediate Thoughts, Actions, and Observations, returning only the final dictionary result.
- [ ] **C.** `verbose=False` disables `{agent_scratchpad}` so intermediate steps are not passed to the LLM.
- [ ] **D.** `verbose=False` converts the agent into a fixed RAG chain.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `verbose` only controls console logging and has no effect on how many tools the agent calls.
- **Option B (Correct):** With `verbose=True`, the executor prints every Thought, Action, Action Input, and Observation; with `verbose=False`, it runs silently and only returns the response dictionary (from which `response["output"]` is printed).
- **Option C (Incorrect):** `{agent_scratchpad}` continues to function identically under `verbose=False`.
- **Option D (Incorrect):** The ReAct decision loop still executes normally when `verbose=False`.

</details>

---

### 24. Question

Select every reason why checking `result["intermediate_steps"]` (with `return_intermediate_steps=True`) is essential even when `result["output"]` appears plausible.

- [ ] **A.** An agent might skip all tools and hallucinate a confident answer from LLM memory, leaving `result["intermediate_steps"]` as `[]`.
- [ ] **B.** Inspecting `(action, observation)` tuples verifies that every factual claim in `result["output"]` actually came from a tool `Observation`.
- [ ] **C.** You can verify both which tool was selected (`action.tool`) and what exact input string was passed (`action.tool_input`).
- [ ] **D.** `result["output"]` is always encrypted unless `return_intermediate_steps=True` is enabled.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In Problem 7 ("Skipped tool"), an agent can fabricate a delivery date with zero tool calls; `result["intermediate_steps"] == []` exposes this immediately.
- **Option B (Correct):** The End-State Standard requires confirming that every fact in the Final Answer appears in an Observation.
- **Option C (Correct):** Iterating `for action, observation in result["intermediate_steps"]:` reveals `action.tool`, `action.tool_input`, and `observation`.
- **Option D (Incorrect):** `result["output"]` is plain text regardless of `return_intermediate_steps`.

</details>

---

### 25. Question

In older LangChain tutorials, which deprecated single-call function built an agent equivalent to `create_react_agent` + `AgentExecutor`, and which agent type string did it use?

- [ ] **A.** `build_rag_agent(..., agent=AgentType.FIXED_CHAIN)`
- [ ] **B.** `initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, ...)`
- [ ] **C.** `create_structured_chat(..., agent=AgentType.OPENAI_FUNCTIONS)`
- [ ] **D.** `run_react_pipeline(llm, prompt, agent=AgentType.REACT_LEGACY)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither `build_rag_agent` nor `AgentType.FIXED_CHAIN` exists in the course materials.
- **Option B (Correct):** Step 5 of the Pre-Read specifically highlights `initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, ...)` as the deprecated older pattern that accepted `max_iterations` and `handle_parsing_errors`.
- **Option C (Incorrect):** `ZERO_SHOT_REACT_DESCRIPTION` is the ReAct-from-descriptions agent type highlighted in the curriculum, not `OPENAI_FUNCTIONS`.
- **Option D (Incorrect):** `run_react_pipeline` and `REACT_LEGACY` are not LangChain APIs.

</details>

---
### 26. Question

According to the Course Journey Map in the Pre-Read, how does the "Building an AI Agent with LangChain" session connect to the two remaining sessions of Module 3?

- [ ] **A.** It replaces RAG completely so vector stores are never used again.
- [ ] **B.** Custom tools and `AgentExecutor` form the base for Agentic RAG (where the retriever becomes a tool) and the baseline that LangGraph `StateGraph` orchestration is compared against.
- [ ] **C.** It teaches classical scikit-learn hyperparameter tuning before moving back to `joblib`.
- [ ] **D.** It introduces `RAGAS` faithfulness metrics before any tool decorator is introduced.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** RAG is not discarded; in the next session, the retriever itself is wrapped as a tool for Agentic RAG.
- **Option B (Correct):** The Course Journey Map explicitly notes that tools and `AgentExecutor` are the foundation for Agentic RAG and the baseline compared against LangGraph (`StateGraph` with nodes, conditional edges, and retry handling).
- **Option C (Incorrect):** scikit-learn and `joblib` belong to the previous Module 2 (Classical ML).
- **Option D (Incorrect):** `RAGAS` evaluation is covered in the upcoming Agentic RAG, Evaluation & Guardrails session, not before tools.

</details>

---

### 27. Question

In the Notes on Python internals behind `@tool`, which related advanced Python concepts are grouped alongside decorators as key mechanisms explaining how Python behaves behind the scenes?

- [ ] **A.** Generators
- [ ] **B.** Iterators and iterables
- [ ] **C.** Pointer arithmetic and manual `malloc`
- [ ] **D.** Decorators themselves (functions that alter another function's behavior)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Both `Notes.md` and `video_summary.md` list generators alongside decorators as related advanced Python concepts.
- **Option B (Correct):** Iterators and iterables are listed in the same table explaining how Python loops and wraps behaviors behind the scenes.
- **Option C (Incorrect):** Manual `malloc` and C pointer arithmetic are not part of Python's decorator/iterator family covered in the Notes.
- **Option D (Correct):** Decorators alter the behavior of a wrapped function without modifying its original source code.

</details>

---

### 28. Question

Why does Step 3 of the Pre-Read warn developers to keep every text ReAct agent tool to a single string input and clean it inside the function?

- [ ] **A.** Text ReAct agents pass each tool exactly one string (`Action Input`), and LLMs frequently include extra whitespace or surrounding quotes like `"ORD-1042"`.
- [ ] **B.** Python functions decorated with `@tool` raise a `SyntaxError` if `.strip()` is omitted.
- [ ] **C.** `AgentExecutor` automatically converts every `Action Input` into a Python `tuple` unless `.strip()` is called.
- [ ] **D.** Single-string inputs are required to bypass OpenRouter billing checks.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A classic text ReAct prompt passes a single `Action Input` string to the chosen tool, and models often leave surrounding quotes or spaces attached (e.g. `'"ORD-1042"'`), so stripping whitespace/quotes inside the tool prevents lookup misses.
- **Option B (Incorrect):** Python does not enforce `.strip()` via `SyntaxError`; failing to sanitize causes runtime lookup failures instead.
- **Option C (Incorrect):** `AgentExecutor` passes the parsed string, not a tuple, in a single-input text ReAct setup.
- **Option D (Incorrect):** Input formatting has nothing to do with billing checks.

</details>

---

### 29. Question

Select every requirement from the End-State Standard (Section 3d) that must be satisfied before an agent build is considered "done."

- [ ] **A.** Every tool returns a string even on failure, has a unique name, takes one string input, and clearly states what, when, and input format.
- [ ] **B.** `max_iterations` is set explicitly (e.g., 3 to 6 for a mini-build) and `handle_parsing_errors=True` is enabled on `AgentExecutor`.
- [ ] **C.** Every fact appearing in the `Final Answer` is verified to appear in a tool `Observation` in the trace.
- [ ] **D.** The agent is only tested on one happy-path question because error handling is verified automatically by `create_react_agent`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Section 3d specifies unique names, one string input, full description (what, when, input format), and string return even on failure.
- **Option B (Correct):** Explicit `max_iterations` and `handle_parsing_errors=True` are mandatory executor safeguards in the End-State Standard.
- **Option C (Correct):** The Trace row requires `verbose=True` during development and confirming that every fact in the Final Answer came from an Observation.
- **Option D (Incorrect):** Using the circuit-breaker analogy, Section 3d requires passing four test categories: one-tool, two-tool, out-of-scope, and bad input.

</details>

---

### 30. Question

What happens if a custom tool raises an unhandled Python `KeyError` when queried with an unknown order ID instead of catching it and returning an error string?

- [ ] **A.** `AgentExecutor` automatically converts `KeyError` into a polite `"Order not found"` `Observation` for the user.
- [ ] **B.** The unhandled Python exception propagates out and crashes the entire agent run.
- [ ] **C.** `handle_parsing_errors=True` catches the `KeyError` and rewrites the tool's dictionary.
- [ ] **D.** The LLM silently patches the missing key into the Python dictionary on the next `Thought`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unlike parsing errors with `handle_parsing_errors=True`, an unhandled exception inside a tool function aborts the run (Problem 8: Tool crash).
- **Option B (Correct):** Using `ORDERS[order_id]` on a missing key raises `KeyError`, ending the whole run; using `ORDERS.get(order_id)` and returning `"No order found..."` lets the agent read the `Observation` and respond gracefully.
- **Option C (Incorrect):** `handle_parsing_errors=True` only handles `OutputParserException` from malformed LLM output, not runtime exceptions inside Python tools.
- **Option D (Incorrect):** The LLM has no ability to mutate local Python dictionaries directly.

</details>

---

### 31. Question

Why do the Notes and `Agentwithtools.ipynb` import `create_react_agent` and `AgentExecutor` from `langchain_classic.agents` and deserialize or pull the hub prompt via `Client` instead of using a single `langchain.agents` import?

- [ ] **A.** LangChain moved to newer APIs (v1/v2), so classic `create_react_agent` and `AgentExecutor` live in `langchain-classic`, and direct `hub.pull` failed in the legacy setup without `Client` / `loads` deserialization.
- [ ] **B.** `langchain_classic` is only required when running on CPU instead of GPU.
- [ ] **C.** `create_react_agent` was renamed to `ChatOpenAI` in LangChain v2.
- [ ] **D.** `AgentExecutor` only supports `search_faq` when imported from `langchain_classic`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `Notes.md` and `Pre-Read.md` explain that in LangChain 1.x/2.x, classic ReAct agent APIs moved to `langchain-classic` (`langchain_classic.agents`), and pulling `"hwchase17/react"` required `Client` (`pull_prompt` or `loads(prompt_str)` deserialization).
- **Option B (Incorrect):** The package split is a LangChain version architecture change, unrelated to CPU vs GPU.
- **Option C (Incorrect):** `ChatOpenAI` is the LLM wrapper class, not a renamed `create_react_agent`.
- **Option D (Incorrect):** `AgentExecutor` works with any LangChain tools.

</details>

---

### 32. Question

In `Notes.md` and `video_summary.md`, when the agent is asked to compute 20% of a 150-dollar order, the LLM sometimes passes a dollar symbol inside the expression to `calculate`, causing `eval` to fail. Select every recommended fix documented in the course notes.

- [ ] **A.** Update the `calculate` tool implementation so it filters out or ignores the `$` symbol before evaluating.
- [ ] **B.** Improve the prompt with one-shot or few-shot examples showing dollar amounts converted into clean arithmetic expressions (with few-shot examples working best).
- [ ] **C.** Set `verbose=False` so `eval` ignores non-numeric characters automatically.
- [ ] **D.** Replace `create_react_agent` with `temperature=1.0` so `eval` parses currency symbols natively.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Filtering or stripping problematic characters like `$` inside `calculate` prevents `eval` from raising a syntax error.
- **Option B (Correct):** `Notes.md` explicitly recommends adding one-shot or few-shot examples in the prompt showing how to strip currency symbols when forming expressions, noting few-shot examples tend to work better.
- **Option C (Incorrect):** `verbose=False` only hides console trace printing; it does not alter `eval()` behavior.
- **Option D (Incorrect):** Raising temperature increases unpredictability and does not enable Python `eval()` to parse `$`.

</details>

---

### 33. Question

What is the expected behavior when a properly configured FAQ + calculator ReAct agent receives an out-of-scope query like `"What is your pet adoption policy?"`?

- [ ] **A.** It invents a plausible 14-day pet adoption policy from general pretraining knowledge.
- [ ] **B.** It searches the available FAQ tool, finds no pet adoption information, and tells the user that it could not find that policy in the knowledge base.
- [ ] **C.** It calls `calculate` with `"pet adoption"` to convert the words into an integer.
- [ ] **D.** It automatically scrapes external websites using `AgentExecutor`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Hallucinating policies not backed by tool observations violates grounding and agent constraints.
- **Option B (Correct):** An agent can only answer from the tools it has; when `search_faq` finds no matching policy, the correct behavior is reporting that no pet adoption policy information was found.
- **Option C (Incorrect):** `calculate` is clearly described for arithmetic expressions, not policy lookups.
- **Option D (Incorrect):** `AgentExecutor` has no built-in web scraper unless you explicitly define and provide such a tool.

</details>

---

### 34. Question

Why does the Pre-Read caution that "`max_iterations` is a ceiling, not a target"?

- [ ] **A.** Because `AgentExecutor` always runs exactly `max_iterations` loops even if it finds the `Final Answer` on loop 1.
- [ ] **B.** Because setting `max_iterations` too low (such as `1` for a two-tool question) aborts valid runs prematurely with `"Agent stopped due to iteration limit or time limit."`
- [ ] **C.** Because `max_iterations` sets the minimum number of tools every user question must invoke.
- [ ] **D.** Because setting `max_iterations` above `2` disables `handle_parsing_errors`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The executor exits immediately as soon as the agent outputs `Final Answer`; it does not pad unused iterations.
- **Option B (Correct):** `max_iterations` caps runaway loops, so you must count the tool calls needed by your hardest valid test question and add a buffer of 1 or 2—setting it too low cuts off legitimate multi-tool workflows.
- **Option C (Incorrect):** It is an upper bound (maximum), not a minimum.
- **Option D (Incorrect):** `max_iterations` and `handle_parsing_errors` operate independently.

</details>

---

### 35. Question

In Section 3b's table of 8 common agent failure modes, which four problems are explicitly flagged as usually caused by weak tool descriptions (meaning you should fix the description wording before touching Python logic)?

- [ ] **A.** Problem 1 (Vague tool description) and Problem 2 (Overlapping tools)
- [ ] **B.** Problem 3 (Wrong input format) and Problem 7 (Skipped tool)
- [ ] **C.** Problem 5 (Runaway loop) and Problem 8 (Tool crash)
- [ ] **D.** Problem 4 (Parsing error) and Problem 6 (Hallucinated tool)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Section 3b's Watch Out box explicitly groups Problems 1 and 2 as description issues because vague or identical docstrings prevent clear tool selection.
- **Option B (Correct):** Problems 3 (wrong input format like `order_id='ORD-1042'`) and 7 (skipped tool) are also grouped in that same Watch Out note as usually solved by sharper descriptions stating exact input format and when to use the tool.
- **Option C (Incorrect):** Problem 5 is solved primarily by executor limits/loop control, and Problem 8 (`KeyError`) is a Python defensive-coding bug inside the tool body.
- **Option D (Incorrect):** Problem 4 (`OutputParserException`) relates to ReAct prompt formatting and `handle_parsing_errors=True`, while Problem 6 is calling a non-existent tool name.

</details>

---

### 36. Question

A helpdesk agent has three tools configured as follows:

```rust
Tool A   name: get_order_status
         description: Look up ONE order by its id, for example ORD-1042.

Tool B   name: search_faq
         description: Finds information about the store.

Tool C   name: search_policy
         description: Finds information about the store.
```

A customer asks: `"How long does delivery usually take?"` Which two tools will the agent struggle to choose between, and which failure mode from Section 3b does this illustrate?

- [ ] **A.** `get_order_status` and `search_faq`; Problem 8 (Tool crash).
- [ ] **B.** `search_faq` and `search_policy`; Problem 2 (Overlapping tools) combined with Problem 1 (Vague tool description).
- [ ] **C.** `get_order_status` and `search_policy`; Problem 4 (Parsing error).
- [ ] **D.** All three tools equally; Problem 6 (Hallucinated tool).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `get_order_status` clearly states it looks up ONE order by ID, which does not fit a general delivery-time policy question.
- **Option B (Correct):** `search_faq` and `search_policy` have identical, vague descriptions (`"Finds information about the store."`), causing the agent to guess or flip-flop between them (Problem 2: Overlapping tools, plus Problem 1: Vague description).
- **Option C (Incorrect):** This is a tool-description ambiguity issue, not a ReAct line-parsing failure.
- **Option D (Incorrect):** All three tools exist in the tool list, so this is not a hallucinated tool.

</details>

---

### 37. Question

A teammate tests a helpdesk agent with `"Where is my order ORD-2077?"`. The `ORDERS` dictionary marks `ORD-2077` as `"In transit"`, yet the agent replies: `"Your order ORD-2077 was delivered yesterday."` Printing `result["intermediate_steps"]` outputs `[]`.

Which failure mode occurred?

- [ ] **A.** Problem 5 (Runaway loop), because the agent ran 15 times before defaulting to `"delivered"`.
- [ ] **B.** Problem 7 (Skipped tool), because the LLM skipped calling `get_order_status` and fabricated a confident answer from guesswork.
- [ ] **C.** Problem 8 (Tool crash), because `ORDERS.get("ORD-2077")` threw a `KeyError`.
- [ ] **D.** Problem 4 (Parsing error), because `handle_parsing_errors=True` erased `intermediate_steps`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A runaway loop produces a non-empty `intermediate_steps` list of repeated actions, not `[]`.
- **Option B (Correct):** An empty `intermediate_steps` list (`[]`) proves zero tools were called; the agent produced a confident `Final Answer` directly without invoking `get_order_status` (Problem 7: Skipped tool).
- **Option C (Incorrect):** If a tool had been called and crashed with `KeyError`, execution would have aborted with an exception traceback rather than returning a polite fabricated `Final Answer`.
- **Option D (Incorrect):** `handle_parsing_errors=True` retries parsing; it does not wipe out valid tool steps or fabricate delivery dates.

</details>

---

### 38. Question

To prevent the skipped-tool hallucination seen in Question 37 (`result["intermediate_steps"] == []` on `"Where is my order ORD-2077?"`), select every effective change recommended in the Pre-Read.

- [ ] **A.** Add an explicit rule in the ReAct prompt instructing the agent to use tools and never guess order details.
- [ ] **B.** Sharpen the `get_order_status` tool description to state explicitly `"Use for any question about where an order is or when it was delivered."`
- [ ] **C.** Set `max_iterations=0` so the agent is forced to answer without looping.
- [ ] **D.** Raise `temperature` from `0` to `0.9` so the model explores more tool names creatively.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Step 4's `REACT_PROMPT` explicitly includes `"Use the tools to answer. Never guess order details."` to discourage answering from parametric memory.
- **Option B (Correct):** Making the tool description explicit about when to call it directly addresses Problem 7 (Skipped tool).
- **Option C (Incorrect):** `max_iterations=0` prevents tool execution entirely rather than enforcing tool use.
- **Option D (Incorrect):** Raising temperature increases randomness and degrades reliable tool selection.

</details>

---

### 39. Question

An agent calls `get_order_status` with `Action Input: order_id='ORD-1042'`. Inside the tool, the code runs `ORDERS[order_id]` without stripping quotes or prefixes. Which two problems from Section 3b occur together here?

- [ ] **A.** Problem 3 (Wrong input format) and Problem 8 (Tool crash)
- [ ] **B.** Problem 1 (Vague description) and Problem 4 (Parsing error)
- [ ] **C.** Problem 6 (Hallucinated tool) and Problem 7 (Skipped tool)
- [ ] **D.** Problem 2 (Overlapping tools) and Problem 5 (Runaway loop)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing `order_id='ORD-1042'` when the tool expects `'ORD-1042'` is Problem 3 (Wrong input format), and indexing `ORDERS[order_id]` directly instead of `.get()` raises an uncaught `KeyError`, which is Problem 8 (Tool crash).
- **Option B (Incorrect):** `OutputParserException` (Problem 4) happens when the LLM fails to emit `Action:` / `Action Input:` lines, whereas here the Action was parsed and the tool crashed in Python.
- **Option C (Incorrect):** `get_order_status` was neither hallucinated nor skipped; it was invoked with an uncleaned argument.
- **Option D (Incorrect):** The crash stops the run immediately rather than causing tool flip-flopping or a 15-step runaway loop.

</details>

---

### 40. Question

An `AgentExecutor` is configured with default `handle_parsing_errors=False`. During a run, the LLM outputs:

```rust
Sure! Let me look up that order for you right away so we can check your refund eligibility.
```

What happens immediately?

- [ ] **A.** `AgentExecutor` treats the sentence as `Final Answer` and completes cleanly.
- [ ] **B.** The run stops with `OutputParserException` (Problem 4: Parsing error).
- [ ] **C.** `AgentExecutor` automatically calls `get_order_status` using the word `"order"` as input.
- [ ] **D.** The executor waits 30 seconds and then invokes `search_faq`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because the reply lacks `Final Answer:` or `Action:` / `Action Input:`, the ReAct output parser cannot parse it.
- **Option B (Correct):** As shown in Section 3b (Problem 4) and Step 4, friendly conversational prose without ReAct labels causes `OutputParserException`, crashing the run unless `handle_parsing_errors=True` is set.
- **Option C (Incorrect):** `AgentExecutor` never guesses a tool from conversational text.
- **Option D (Incorrect):** No timer delay or fallback tool call occurs on a parsing exception.

</details>

---

### 41. Question

During a verbose trace, you see the LLM emit `Action: lookup_customer` when `tools = [get_order_status, search_faq]`. What does `AgentExecutor` feed back as the `Observation`?

- [ ] **A.** It imports `lookup_customer` dynamically from `langchain_core.tools`.
- [ ] **B.** It returns an Observation stating that `lookup_customer` is not a valid tool, corresponding to Problem 6 (Hallucinated tool).
- [ ] **C.** It silently redirects the call to `search_faq` without telling the LLM.
- [ ] **D.** It terminates the Python interpreter with `SystemExit`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `AgentExecutor` cannot invent or import non-existent tools.
- **Option B (Correct):** Section 3b Problem 6 ("Hallucinated tool") explicitly describes this behavior: the `Observation` tells the agent that the chosen tool (`lookup_customer`) is not valid / not in the available tool list.
- **Option C (Incorrect):** Executors never silently remap an invalid tool name to a different tool.
- **Option D (Incorrect):** An invalid tool name produces an error `Observation` back into the loop rather than calling `SystemExit`.

</details>

---

### 42. Question

A developer builds `AgentExecutor(agent=agent, tools=tools)` without setting `max_iterations`. The agent enters a loop calling `get_order_status` with the same malformed ID over and over. When does it stop?

- [ ] **A.** After 3 iterations automatically.
- [ ] **B.** After 5 iterations automatically.
- [ ] **C.** After 15 iterations (the default `max_iterations` limit), illustrating Problem 5 (Runaway loop).
- [ ] **D.** Never, because `max_iterations` defaults to `None` while `max_execution_time` defaults to `15`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `3` is not the default limit.
- **Option B (Incorrect):** `5` is only used when explicitly passed as `max_iterations=5`.
- **Option C (Correct):** `AgentExecutor` defaults to `max_iterations=15` and `max_execution_time=None`, so an unguarded runaway loop repeats 15 times before stopping (Pre-Read Section 3b Problem 5 & Step 5).
- **Option D (Incorrect):** You have the defaults reversed: `max_iterations` defaults to `15`, and `max_execution_time` defaults to `None`.

</details>

---

### 43. Question

A user asks: `"My order was $150. What's 20% of that as a refund, and what is your refund policy?"` On one test run, the agent passes `"$150 * 0.2"` to `calculate`, and `eval` fails because of `$`. Select every valid way to address this failure mode based on the Notes and Pre-Read.

- [ ] **A.** Strip `"$"` (e.g., `expression.replace("$", "")`) inside `calculate` before calling `eval`.
- [ ] **B.** Add few-shot examples to the ReAct prompt demonstrating dollar questions translated into pure numeric expressions like `150 * 0.2`.
- [ ] **C.** Clarify in `calculate`'s docstring that inputs must contain numbers and operators only, without currency symbols like `$`.
- [ ] **D.** Remove `calculate` from `tools` so the LLM always computes arithmetic mentally without calling any tool.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `Notes.md` explicitly suggests updating `calculate` so it ignores/strips the `$` symbol.
- **Option B (Correct):** `Notes.md` also recommends adding one-shot or few-shot examples with dollar amounts in the prompt, noting few-shot works better.
- **Option C (Correct):** Specifying exact input format in the tool docstring directly prevents Wrong Input Format errors (Pre-Read Step 3).
- **Option D (Incorrect):** Removing the calculator tool forces unreliable LLM mental math instead of grounded tool execution.

</details>

---

### 44. Question

Consider this code from Exercise 2 of the Pre-Read (assuming the missing prompt placeholders were already added):

```python
executor = AgentExecutor(agent=agent, tools=tools, max_iterations=1)
executor.invoke({"input": "Is ORD-2077 delivered, and what is the shipping time?"})
```

Assuming the agent needs `get_order_status` and `search_faq`, what goes wrong during execution?

- [ ] **A.** The agent answers both parts in iteration 1 without needing a second iteration.
- [ ] **B.** After calling the first tool in iteration 1, the executor hits `max_iterations=1` and stops with `"Agent stopped due to iteration limit or time limit."` before it can call the second tool or produce the Final Answer.
- [ ] **C.** `AgentExecutor` ignores `max_iterations=1` whenever two questions are separated by `"and"`.
- [ ] **D.** `create_react_agent` automatically increases `max_iterations` to `4` at runtime.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A classic ReAct loop executes one `Action` per iteration; answering a two-tool query requires calling both tools (at least 2 tool iterations) plus producing the Final Answer.
- **Option B (Correct):** With `max_iterations=1`, the agent completes at most one tool step and is terminated by the iteration ceiling before completing the second lookup or synthesizing the answer.
- **Option C (Incorrect):** `AgentExecutor` enforces `max_iterations` strictly regardless of query phrasing.
- **Option D (Incorrect):** `create_react_agent` never modifies `AgentExecutor` parameters.

</details>

---

### 45. Question

In the broken CSV Analyst (`sales.csv`) example in Section 3e of the Pre-Read, why does giving `@tool def tool1` and `@tool def tool2` the identical docstring `"""Useful for data."""` break the agent?

- [ ] **A.** LangChain raises `DuplicateDocstringError` during `@tool` decoration.
- [ ] **B.** The LLM never sees the Python function bodies (`df.groupby(...)` vs `df[x].mean()`), so meaningless names and identical docstrings give it no way to know which tool computes region totals versus column averages.
- [ ] **C.** `PromptTemplate` deletes any tool whose docstring contains fewer than five words.
- [ ] **D.** `pandas` disables `groupby` when two `@tool` docstrings match.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangChain does not raise a `DuplicateDocstringError`; the failure happens semantically at runtime when the LLM tries to pick a tool.
- **Option B (Correct):** Because the LLM only sees tool names and docstrings, `tool1` and `tool2` with `"Useful for data."` trigger Problems 1 (Vague tool description) and 2 (Overlapping tools).
- **Option C (Incorrect):** `PromptTemplate` does not filter out short docstrings.
- **Option D (Incorrect):** `pandas` has no knowledge of LangChain decorators or docstrings.

</details>

---

### 46. Question

Select every defect present in the "Before (broken)" CSV Analyst code from Section 3e of the Pre-Read:

```python
@tool
def tool1(x: str) -> str:
    """Useful for data."""
    return str(df.groupby("region")["revenue"].sum())

@tool
def tool2(x: str) -> str:
    """Useful for data."""
    return str(df[x].mean())

llm = ChatOpenAI(model=MODEL_ID, base_url=BASE_URL, api_key=API_KEY, temperature=0.9)
prompt = PromptTemplate.from_template(
    "Answer the question about the sales data.\n\nQuestion: {input}\n{agent_scratchpad}"
)
agent = create_react_agent(llm, [tool1, tool2], prompt)
executor = AgentExecutor(agent=agent, tools=[tool1, tool2])
```

- [ ] **A.** `prompt` is missing `{tools}` and `{tool_names}`, causing `create_react_agent` to raise `ValueError`.
- [ ] **B.** `tool2` indexes `df[x]` directly with raw `Action Input`, so inputs like `'units'` or `average units` raise `KeyError` and crash the run.
- [ ] **C.** `temperature=0.9` causes non-deterministic tool choices across runs.
- [ ] **D.** `AgentExecutor` omits `max_iterations`, `handle_parsing_errors=True`, `verbose=True`, and `return_intermediate_steps=True`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Defect 1 in Section 3e: missing `{tools}` and `{tool_names}` makes `create_react_agent` raise `ValueError` immediately.
- **Option B (Correct):** Defect 3 in Section 3e: passing unvalidated, unstripped `x` directly into `df[x]` risks `KeyError` (Tool crash).
- **Option C (Correct):** Defect 4 in Section 3e: `temperature=0.9` makes tool selection vary across runs instead of staying deterministic (`temperature=0`).
- **Option D (Correct):** Defects 5 & 6 in Section 3e: missing loop/parsing safeguards and missing trace visibility (`verbose`, `return_intermediate_steps`).

</details>

---

### 47. Question

A company wants to build an assistant that handles three unrelated user requests: live cricket scores (Cricbuzz API), today's rain forecast (Weather API), and stock price lookups (Yahoo Finance API). Based on `Notes.md`, why should they choose an agent over a fixed RAG pipeline?

- [ ] **A.** A fixed RAG pipeline runs Retrieval -> Generation in the same scripted order on static documents, whereas an agent dynamically picks the matching external API tool for each question.
- [ ] **B.** RAG cannot run in Python when `langchain_openai` is installed.
- [ ] **C.** An agent automatically merges Cricbuzz, Weather, and Yahoo Finance into a single CSV file without any tools.
- [ ] **D.** Fixed RAG pipelines can only accept questions shorter than 10 characters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` uses this exact three-API scenario (Cricbuzz, weather, Yahoo Finance) to show why dynamic tool selection in an agent loop is required when queries need different live APIs.
- **Option B (Incorrect):** RAG pipelines work seamlessly alongside `langchain_openai`.
- **Option C (Incorrect):** Agents still require explicit Python tools wrapping each external API.
- **Option D (Incorrect):** There is no 10-character limit on RAG queries.

</details>

---

### 48. Question

A developer leaves `temperature=0.7` on their ReAct agent LLM. On Monday, `"My order was 150 dollars. What is 20% of it?"` calls `calculate("150 * 0.2")` and succeeds. On Tuesday, the exact same input fails or calls a different sequence. What is the best explanation from `Notes.md` and `Pre-Read.md`?

- [ ] **A.** `AgentExecutor` rotates `tools` list order every 24 hours.
- [ ] **B.** Non-zero `temperature` introduces sampling randomness into the LLM's reasoning and `Action Input` formatting, producing different traces across runs; setting `temperature=0` fixes this.
- [ ] **C.** `@tool` docstrings expire after one run unless re-decorated.
- [ ] **D.** Python's `eval()` returns random floats unless `random.seed(0)` is set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `AgentExecutor` never alters the order of `tools`.
- **Option B (Correct):** Both `Pre-Read.md` (Step 1) and `Notes.md` explain that temperature controls LLM creativity/randomness—so `temperature=0.7` can pick different tools or emit invalid inputs on different runs, whereas `temperature=0` makes behavior consistent.
- **Option C (Incorrect):** `@tool` metadata never expires.
- **Option D (Incorrect):** `eval("150 * 0.2")` is completely deterministic.

</details>

---

### 49. Question

Before presenting your custom Helpdesk Agent to stakeholders, Section 3d ("Tests") and the Circuit Breaker analogy recommend running four specific test cases. Select every test case from that four-question suite.

- [ ] **A.** A one-tool question (e.g., asking for a single order's status).
- [ ] **B.** A two-tool question (e.g., requiring both order lookup and policy lookup).
- [ ] **C.** An out-of-scope question that no tool can answer (to confirm the agent refuses/reports missing info cleanly).
- [ ] **D.** A bad-input question such as a nonexistent order ID (to verify the tool returns a helpful string instead of crashing).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** One-tool queries verify basic single-step tool selection.
- **Option B (Correct):** Two-tool queries verify multi-step scratchpad chaining and sufficient `max_iterations`.
- **Option C (Correct):** Out-of-scope queries test that the agent does not hallucinate when tools lack the answer (tripping the "circuit breaker" cleanly).
- **Option D (Correct):** Bad inputs (like `ORD-9999`) verify graceful string error handling rather than `KeyError` crashes.

</details>

---

### 50. Question

In `Pre-Read.md` Step 2, the `order_status` function begins with:

```python
order_id = order_id.strip().strip("'\"").upper()
```

Suppose the LLM emits `Action Input: 'ord-1042' ` (lowercase with single quotes and a trailing space). What does this single line of sanitization ensure?

- [ ] **A.** It transforms `'ord-1042' ` into `'ORD-1042'`, allowing `ORDERS.get(order_id)` to match the `"ORD-1042"` dictionary key cleanly.
- [ ] **B.** It deletes the `"ORD-1042"` entry from `ORDERS` so it cannot be queried twice.
- [ ] **C.** It converts the string into a JSON list `["ORD", "1042"]`.
- [ ] **D.** It triggers `handle_parsing_errors=True` before calling `ORDERS.get`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.strip()` removes surrounding whitespace, `.strip("'\"")` removes single or double quotes attached by the LLM, and `.upper()` normalizes case so `'ord-1042' ` becomes `"ORD-1042"`.
- **Option B (Incorrect):** String cleaning does not mutate the `ORDERS` dictionary.
- **Option C (Incorrect):** `.strip()` and `.upper()` return a `str`, not a `list`.
- **Option D (Incorrect):** This runs inside the Python tool function after action parsing has already succeeded.

</details>

---
### 51. Question

Step 2 of the Pre-Read advises testing plain Python functions like `order_status("ORD-1042")` and `order_status("ORD-9999")` before connecting any LLM. Why is this ordering critical?

- [ ] **A.** LangChain raises `RuntimeError` if a function is not executed at least once prior to `@tool` decoration.
- [ ] **B.** If the underlying Python logic fails or crashes on missing keys, no prompt engineering or LLM configuration can rescue the agent; isolated testing separates Python bugs from LLM reasoning bugs.
- [ ] **C.** Running a Python function once permanently caches its dictionary into OpenAI's weights.
- [ ] **D.** `@tool` strips all `if/else` statements unless the function has already printed output.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python and LangChain do not require pre-execution before decorating a function.
- **Option B (Correct):** As Step 2 states, "If the function is wrong, no prompt will rescue the agent." Testing tools standalone proves the tool handles valid and invalid inputs before debugging LLM prompt/loop behavior.
- **Option C (Incorrect):** Local execution never modifies LLM weights.
- **Option D (Incorrect):** `@tool` preserves the entire function body intact.

</details>

---

### 52. Question

Inspect the code from Exercise 2 of the Pre-Read:

```python
prompt = PromptTemplate.from_template("""Answer using these tools:
{tools}
Tool names: {tool_names}
Question: {input}""")

agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, max_iterations=1)

executor.invoke({"input": "Is ORD-2077 delivered, and what is the shipping time?"})
```

Select every true statement about what fails or is missing in this snippet.

- [ ] **A.** `create_react_agent(llm, tools, prompt)` fails first because `prompt` is missing the compulsory `{agent_scratchpad}` placeholder.
- [ ] **B.** Even after adding `{agent_scratchpad}`, `max_iterations=1` is too small for a two-tool question (`ORD-2077` status + shipping time), so the executor stops before completing both lookups.
- [ ] **C.** `handle_parsing_errors=True` is missing on `AgentExecutor`, leaving the run vulnerable to crashing on `OutputParserException`.
- [ ] **D.** `PromptTemplate.from_template` fails because `{input}` cannot be the last line of a prompt.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `{tools}`, `{tool_names}`, and `{agent_scratchpad}` are all compulsory in `create_react_agent`; omitting `{agent_scratchpad}` raises a `ValueError` right at agent creation.
- **Option B (Correct):** Answering two distinct lookups requires at least two tool iterations, so `max_iterations=1` terminates the run prematurely.
- **Option C (Correct):** `handle_parsing_errors=True` (and `verbose=True` / `return_intermediate_steps=True`) is omitted from `AgentExecutor`.
- **Option D (Incorrect):** `{input}` can appear anywhere in a `PromptTemplate`; its position is not the cause of failure.

</details>

---

### 53. Question

Compare the `search_faq` implementation in `Notes.md` with the one in `Agentwithtools.ipynb` (Cell 2):

```python
# Notes.md version
for topic, answer in FAQ_DATABASE.items():
    if topic in query:
        return answer

# Agentwithtools.ipynb Cell 2 version
for topic, answer in FAQ_DATABASE.items():
    if topic in query_lower or any(word in query_lower for word in topic.split()):
        return answer
```

What unintended side effect does the Cell 2 version introduce when `FAQ_DATABASE` has keys `"refund policy"`, `"shipping time"`, and `"warranty"`?

- [ ] **A.** Querying `"pet adoption policy"` matches `"policy"` from `"refund policy".split()` and wrongly returns the refund policy instead of not-found.
- [ ] **B.** Querying `"refund policy"` always returns `"warranty"` because `any()` reverses dictionary order.
- [ ] **C.** Querying `"warranty"` raises `AttributeError` because `"warranty"` has no spaces.
- [ ] **D.** The Cell 2 version calls the OpenAI API twice on every loop iteration.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 8 of `Agentwithtools.ipynb`, passing `"pet adoption policy"` matches the word `"policy"` inside `"refund policy".split()`, returning the refund policy text even though the query was about pet adoption.
- **Option B (Incorrect):** `"refund policy"` matches the first key `"refund policy"` directly and returns it.
- **Option C (Incorrect):** `"warranty".split()` returns `["warranty"]`, which works without error.
- **Option D (Incorrect):** Neither version makes any LLM API call; both run pure local string matching.

</details>

---

### 54. Question

An agent is wrapped in `AgentExecutor(agent=agent, tools=tools, max_iterations=4, max_execution_time=30)`. At 6.2 seconds of runtime, the agent finishes its 4th tool iteration without finding a final answer and stops with `"Agent stopped due to iteration limit or time limit."` Why did it stop at 6.2 seconds instead of waiting until 30 seconds?

- [ ] **A.** `AgentExecutor` stops as soon as EITHER `max_iterations` OR `max_execution_time` is reached, whichever comes first.
- [ ] **B.** `max_execution_time=30` is measured in milliseconds in LangChain.
- [ ] **C.** Each tool iteration counts as 7.5 seconds of simulated wall-clock time.
- [ ] **D.** `ChatOpenAI` hard-codes a 6-second timeout on all responses.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As stated in `Notes.md`, the run stops at 4 iterations or 30 seconds, whichever limit is hit first.
- **Option B (Incorrect):** `max_execution_time` is specified in seconds (confirmed by `# seconds` in Cell 9 of `Agentwithtools.ipynb`).
- **Option C (Incorrect):** Tool iterations do not add fixed simulated seconds.
- **Option D (Incorrect):** `ChatOpenAI` does not hard-code a 6-second timeout.

</details>

---

### 55. Question

You are configuring `max_iterations` for a helpdesk agent whose hardest valid test question requires calling `get_order_status` once and `search_faq` once (2 tool calls total). Following Step 5 of the Pre-Read, what is the best `max_iterations` setting?

- [ ] **A.** `max_iterations=1` so the agent is forced to answer fast.
- [ ] **B.** `max_iterations=4` or `5` (tool calls needed by the hardest test question plus a buffer of 1 or 2 for a retry or recovery).
- [ ] **C.** `max_iterations=15` so it never triggers an early stop even if stuck.
- [ ] **D.** `max_iterations=0` so `AgentExecutor` chooses dynamically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `max_iterations=1` cuts off a valid two-tool question after only one tool call.
- **Option B (Correct):** Pre-Read Step 5 explicitly advises: "Count the tool calls your hardest test question needs, then add one or two" (and Section 3d specifies 3 to 6 for a mini-build).
- **Option C (Incorrect):** Leaving `15` allows up to 15 wasted LLM calls on a runaway loop.
- **Option D (Incorrect):** `max_iterations=0` prevents the loop from executing any tool iterations.

</details>

---

### 56. Question

Select every condition that causes `safe_agent_executor` (configured with `max_iterations=4` and `max_execution_time=30`) to terminate with `"Agent stopped due to iteration limit or time limit."`

- [ ] **A.** The agent completes 4 tool actions without emitting `Final Answer:`.
- [ ] **B.** A slow external API tool causes total elapsed wall-clock time to exceed 30 seconds before a `Final Answer:` is produced.
- [ ] **C.** The agent produces `Final Answer:` after 1 tool call in 1.8 seconds.
- [ ] **D.** `verbose=True` prints more than 10 lines to stdout.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Hitting the 4-iteration cap without finishing triggers the iteration-limit stop message.
- **Option B (Correct):** Exceeding `max_execution_time=30` seconds triggers the time-limit stop message.
- **Option C (Incorrect):** Emitting `Final Answer:` exits the loop normally and returns the answer.
- **Option D (Incorrect):** Console output line count from `verbose=True` never triggers a stop limit.

</details>

---

### 57. Question

In the fixed CSV Analyst (`sales.csv`, columns `region`, `product`, `units`, `revenue`) from Section 3e of the Pre-Read:

```python
NUMERIC = ("units", "revenue")

@tool
def column_average(column: str) -> str:
    """Average of ONE numeric column. Input: the column name only,
    either units or revenue. Use for any question about an average."""
    column = column.strip().strip("'\"").lower()
    if column not in NUMERIC:
        return f"'{column}' is not a numeric column. Valid inputs: units, revenue."
    return f"Average {column}: {df[column].mean():,.2f}"
```

Why is the `if column not in NUMERIC:` check essential even though `sales.csv` also has columns `region` and `product`?

- [ ] **A.** Calling `df["region"].mean()` or `df["unknown"].mean()` would raise a Python exception (`TypeError` or `KeyError`) and crash the agent; returning a helpful string lets the agent recover or tell the user.
- [ ] **B.** `pandas` forbids calling `.mean()` on columns whose names are longer than 7 letters.
- [ ] **C.** `NUMERIC` converts string columns into integers automatically.
- [ ] **D.** Without `if column not in NUMERIC:`, `AgentExecutor` deletes `sales.csv`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `region` and `product` are categorical text columns (so `.mean()` fails with `TypeError`), and nonexistent names raise `KeyError`. Whitelisting `NUMERIC` ensures the tool always returns a clean string instead of crashing (fixing Problem 8).
- **Option B (Incorrect):** Column name length is irrelevant in `pandas`.
- **Option C (Incorrect):** `NUMERIC` is a tuple used for membership validation, not type conversion.
- **Option D (Incorrect):** `AgentExecutor` never deletes CSV files.

</details>

---

### 58. Question

Look closely at `revenue_by_region` from Section 3e of the Pre-Read:

```python
@tool
def revenue_by_region(query: str) -> str:
    """Total revenue for every region, highest first. Input: the word all.
    Use for any question that compares or ranks regions."""
    totals = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    return "; ".join(f"{region}: {value:,.0f}" for region, value in totals.items())
```

Notice that `query` is not used inside the function body. Why does the function still accept `query: str` and tell the LLM `Input: the word all`?

- [ ] **A.** Classic text ReAct prompts always emit an `Action Input:` line for every `Action:`, so keeping a single `str` parameter with a clear expected input (`all`) avoids argument-mismatch errors when `AgentExecutor` invokes the tool.
- [ ] **B.** `df.groupby("region")` reads the `query` variable implicitly from the call stack.
- [ ] **C.** `@tool` refuses to decorate zero-argument functions in Python 3.
- [ ] **D.** Passing `"all"` instructs `pandas` to skip NaN rows.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Step 3 explains that a text ReAct agent passes each tool one string (`Action Input`), and tells the LLM the exact input format (`Input: the word all`) so the model never stalls wondering what argument to supply.
- **Option B (Incorrect):** `pandas.DataFrame.groupby` never reads unused local variables from the stack.
- **Option C (Incorrect):** The design choice is specifically to align cleanly with ReAct's single-string `Action Input` contract.
- **Option D (Incorrect):** `"all"` is never passed to `pandas`; it is purely a clean dummy input token for the ReAct parser.

</details>

---

### 59. Question

Compare how API keys and LLM clients are initialized across the three course environments (`Pre-Read.md`, `Notes.md` Colab snippet, and `Agentwithtools.ipynb`). Select every accurate statement.

- [ ] **A.** `Pre-Read.md` configures `ChatOpenAI` with `base_url="https://openrouter.ai/api/v1"` and `os.getenv("OPENROUTER_API_KEY")` loaded via `dotenv`.
- [ ] **B.** `Notes.md` shows a Google Colab setup using `from google.colab import userdata` and `userdata.get("OPENAI_API_KEY")` with `gpt-4o-mini`.
- [ ] **C.** `Agentwithtools.ipynb` loads `.env` via `load_dotenv` and initializes `ChatGroq(model="qwen/qwen3.8-27b", temperature=0.0)`.
- [ ] **D.** All three environments require `userdata.get("GROQ_API_KEY")` and fail if run outside Google Colab.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Step 1 uses `ChatOpenAI(..., base_url="https://openrouter.ai/api/v1", api_key=os.getenv("OPENROUTER_API_KEY"), temperature=0)`.
- **Option B (Correct):** `Notes.md` explicitly documents the Colab setup using `userdata.get("OPENAI_API_KEY")` and `model="gpt-4o-mini"`.
- **Option C (Correct):** `Agentwithtools.ipynb` Cells 0, 3, and 4 load `./.env` and `../.env` and instantiate `ChatGroq(model="qwen/qwen3.8-27b", temperature=0.0)`.
- **Option D (Incorrect):** Only the Colab snippet in `Notes.md` uses `google.colab.userdata`; the Pre-Read and notebook work locally with `.env` files.

</details>

---

### 60. Question

In `Notes.md` and `Agentwithtools.ipynb` (Cells 3–4), why were the commented-out `hub.pull("hwchase17/react")` lines replaced or paired with `loads(prompt_str)` / `Client().pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True)`?

- [ ] **A.** In the legacy/classic LangChain environment, direct `hub.pull` failed, requiring either fetching via a hub client + deserializing with `loads` or using `langsmith.Client().pull_prompt(..., dangerously_pull_public_prompt=True)`.
- [ ] **B.** `"hwchase17/react"` is a binary PyTorch checkpoint that requires `torch.load`.
- [ ] **C.** `PromptTemplate` cannot hold more than 3 lines unless downloaded from LangSmith.
- [ ] **D.** `AgentExecutor` deletes local `PromptTemplate` objects unless `dangerously_pull_public_prompt=True` is set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` explains that direct `hub.pull` failed in the legacy setup and needed `loads(prompt_str)` deserialization, while `Agentwithtools.ipynb` Cell 4 shows the working `langsmith.Client().pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True)` update.
- **Option B (Incorrect):** `"hwchase17/react"` is a text prompt template, not a PyTorch weight file.
- **Option C (Incorrect):** Pre-Read Step 4 demonstrates writing a multi-line `REACT_PROMPT` locally with `PromptTemplate.from_template(...)`.
- **Option D (Incorrect):** Local `PromptTemplate` objects work directly without LangSmith.

</details>

---

### 61. Question

A customer asks: `"What is your return and refund window?"` After running the agent, `result["output"]` says `"Standard shipping takes 5-7 business days."` Inspecting `result["intermediate_steps"]` reveals:

```rust
tool='search_faq', tool_input='shipping time' -> 'Standard shipping takes 5-7 business days.'
```

What happened, and why was checking `intermediate_steps` diagnostic?

- [ ] **A.** The agent called `search_faq` with the wrong query (`'shipping time'` instead of `'refund policy'`), and `intermediate_steps` proves the mismatch came from tool input selection rather than hallucination.
- [ ] **B.** `search_faq` returned the shipping policy because `eval()` crashed on `'refund'`.
- [ ] **C.** `AgentExecutor` swapped the `Final Answer` with `Action Input`.
- [ ] **D.** `temperature=0` reversed the dictionary keys in `FAQ_DATABASE`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `intermediate_steps` records the exact `action.tool`, `action.tool_input`, and `observation`, proving `search_faq` faithfully returned what was asked (`'shipping time'`), so the error was the LLM's `Action Input` choice.
- **Option B (Incorrect):** `search_faq` does not call `eval()`.
- **Option C (Incorrect):** `AgentExecutor` never swaps outputs with inputs.
- **Option D (Incorrect):** `temperature=0` does not mutate Python dictionaries.

</details>

---

### 62. Question

Why does `Agentwithtools.ipynb` Cell 0 include `warnings.filterwarnings("ignore", category=DeprecationWarning, module="jupyter_client.session")` and why does `Notes.md` also discuss filtering `DeprecationWarning`?

- [ ] **A.** Legacy LangChain v1 packages and Jupyter client internals emit verbose deprecation warnings that clutter the readable ReAct trace, so filtering them keeps notebook output clean without affecting execution.
- [ ] **B.** `DeprecationWarning` prevents `create_react_agent` from calling `search_faq`.
- [ ] **C.** Filtering `DeprecationWarning` automatically upgrades `langchain_classic` to LangChain v2.
- [ ] **D.** `AgentExecutor` treats `DeprecationWarning` as `OutputParserException`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Notes.md` explains that using LangChain version 1/classic patterns fills output with deprecation warnings about outdated APIs, and `warnings.filterwarnings("ignore", category=DeprecationWarning)` keeps the trace readable.
- **Option B (Incorrect):** Warnings do not block tool calls.
- **Option C (Incorrect):** `warnings.filterwarnings` only suppresses warning display; it does not upgrade packages.
- **Option D (Incorrect):** Python warnings are not caught as LangChain `OutputParserException`s.

</details>

---

### 63. Question

What happens in `Agentwithtools.ipynb` if a user asks `"My order was 150 dollars. What's 20% of that as a refund?"` and the LLM outputs `Action Input: 150 * 20%` to `calculate`?

- [ ] **A.** `calculate` converts `20%` into `0.20` and returns `'30.0'`.
- [ ] **B.** Python `eval("150 * 20%", {"__builtins__": {}}, {})` raises `SyntaxError`, and `calculate`'s `except Exception as e:` block catches it and returns `"Error evaluating expression: invalid syntax (<string>, line 1)"`.
- [ ] **C.** `AgentExecutor` crashes with an unhandled `ZeroDivisionError`.
- [ ] **D.** `calculate` returns `'3000'` by ignoring `%`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python treats `%` as the modulo operator expecting a right-hand operand, not as a percentage sign.
- **Option B (Correct):** `"150 * 20%"` is invalid Python syntax; inside `calculate`, `try ... except Exception as e:` catches the `SyntaxError` and returns an error string starting with `"Error evaluating expression:"`, letting the agent read the `Observation` and retry with `150 * 0.2`.
- **Option C (Incorrect):** Because `calculate` wraps `eval` in `try/except`, no unhandled exception crashes `AgentExecutor`.
- **Option D (Incorrect):** `calculate` does not strip `%` before `eval`.

</details>

---

### 64. Question

Look at Cell 10 of `Agentwithtools.ipynb`:

```python
ORDER_STATUS_DB = {
    "A1001": "Shipped, arriving in 2 days",
    "A1002": "Processing",
    "A1003": "Delivered on March 3rd",
}

@tool
def check_order_status(order_id: str) -> str:
    """___"""
    return ORDER_STATUS_DB.get(order_id, ___)
```

Which default fallback value should fill the blank inside `ORDER_STATUS_DB.get(order_id, ___)`?

- [ ] **A.** `None`, so `AgentExecutor` raises `TypeError` when concatenating the observation.
- [ ] **B.** A clear human-readable string such as `"Order ID not found. Please check the order ID and try again."`
- [ ] **C.** `KeyError(order_id)`, so the executor immediately aborts.
- [ ] **D.** `""` (empty string) so the LLM thinks the order does not need an answer.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Returning `None` violates the rule that tools must return strings in every case, including failure.
- **Option B (Correct):** Returning an informative string lets the agent observe that the order ID was not found and instruct the customer to double-check it.
- **Option C (Incorrect):** Returning or raising an exception breaks graceful agent recovery.
- **Option D (Incorrect):** An empty string gives the LLM no explanation of what went wrong, often triggering repeated retries (runaway loop).

</details>

---

### 65. Question

Compare `faq_lookup` in `Pre-Read.md` Step 2 with `search_faq` in `Notes.md`:

```python
# Pre-Read.md Step 2
hits = [text for key, text in FAQ.items() if key in q]
return " ".join(hits) if hits else "No FAQ entry matches this question."

# Notes.md
for topic, answer in FAQ_DATABASE.items():
    if topic in query:
        return answer
return "No matching FAQ entry found for that topic."
```

Suppose a user asks `"What are your refund and shipping rules?"` (assuming keys `"refund"` / `"refund policy"` and `"shipping"` / `"shipping time"` exist). How do the two implementations behave differently?

- [ ] **A.** The Pre-Read version collects every matching FAQ entry (`hits`) and joins them so both refund and shipping policies are returned, whereas the `Notes.md` loop returns immediately on the first match (`refund policy`) and skips checking `"shipping time"`.
- [ ] **B.** The `Notes.md` version returns all matching entries, while the Pre-Read version stops at the first match.
- [ ] **C.** Both versions return `"No matching FAQ entry found"` because neither handles `"and"`.
- [ ] **D.** Both versions raise `ValueError` when two keys appear in one query.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `[text for key, text in FAQ.items() if key in q]` evaluates all keys and joins every hit with `" ".join(hits)`, whereas `for ...: if ...: return answer` exits on the very first matching key.
- **Option B (Incorrect):** That reverses the behavior of the two snippets.
- **Option C (Incorrect):** Substring checks (`key in q` / `topic in query`) match regardless of `"and"`.
- **Option D (Incorrect):** Neither implementation raises `ValueError` on multiple matches.

</details>

---

### 66. Question

A developer runs `result = executor.invoke({"input": "Where is ORD-1042?"})` on an `AgentExecutor` initialized WITHOUT `return_intermediate_steps=True`. Next, they execute `print(result["intermediate_steps"])`. What happens?

- [ ] **A.** It prints the full list of `(AgentAction, observation)` tuples anyway.
- [ ] **B.** It raises `KeyError: 'intermediate_steps'` because `AgentExecutor` only includes `"intermediate_steps"` in the returned dictionary when `return_intermediate_steps=True` is set.
- [ ] **C.** It prints `None`.
- [ ] **D.** It re-runs the LLM automatically to reconstruct the steps.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** By default `return_intermediate_steps` is `False`, so `result` only contains keys like `"input"` and `"output"`.
- **Option B (Correct):** Pre-Read Step 5 explicitly adds `return_intermediate_steps=True` so `result["intermediate_steps"]` exists in Step 6; omitting it results in `KeyError: 'intermediate_steps'`.
- **Option C (Incorrect):** Indexing a missing dictionary key with `result["intermediate_steps"]` raises `KeyError`, not `None`.
- **Option D (Incorrect):** Dictionary key access never re-runs the agent.

</details>

---

### 67. Question

Select every task below that is better suited to a ReAct agent than a fixed LangChain chain.

- [ ] **A.** A helpdesk bot that must decide per user message whether to look up a live order status, search store policies, run a refund percentage calculation, or combine two of them.
- [ ] **B.** An analytics assistant that dynamically chooses between ranking regional revenues and computing a column average depending on the user's question.
- [ ] **C.** A batch script that always takes one paragraph, translates it to French, and formats it into JSON in the exact same two-step order every time.
- [ ] **D.** A general Q&A router that chooses dynamically between Cricbuzz, Weather, and Yahoo Finance APIs based on the incoming question.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Helpdesk queries vary between 0, 1, or 2+ tool calls, requiring dynamic selection.
- **Option B (Correct):** Section 3e's CSV analyst picks between `revenue_by_region` and `column_average` dynamically per query.
- **Option C (Incorrect):** A fixed two-step translate-then-format sequence is the textbook use case for a simple LangChain chain, not an agent loop.
- **Option D (Correct):** `Notes.md` uses Cricbuzz, Weather, and Yahoo Finance as the canonical example requiring an agent's dynamic decision loop.

</details>

---

### 68. Question

In Pre-Read Step 1, why can `ChatOpenAI` from `langchain_openai` talk to OpenRouter models (`OPENROUTER_API_KEY`) without installing a separate OpenRouter SDK?

- [ ] **A.** Passing `base_url="https://openrouter.ai/api/v1"` redirects `ChatOpenAI`'s OpenAI-compatible HTTP requests to OpenRouter's API endpoint using the OpenRouter key.
- [ ] **B.** `ChatOpenAI` automatically falls back to local `eval()` whenever `OPENROUTER_API_KEY` is set.
- [ ] **C.** `load_dotenv()` converts OpenRouter model IDs into local Ollama weights.
- [ ] **D.** `langchain_openai` embeds an OpenRouter browser proxy inside `PromptTemplate`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** OpenRouter exposes an OpenAI-compatible `/api/v1` endpoint, so `ChatOpenAI(model=..., base_url="https://openrouter.ai/api/v1", api_key=os.getenv("OPENROUTER_API_KEY"), temperature=0)` routes calls directly through OpenRouter.
- **Option B (Incorrect):** `ChatOpenAI` makes remote LLM API calls, not local `eval()`.
- **Option C (Incorrect):** `load_dotenv()` only loads environment variables from `.env`.
- **Option D (Incorrect):** `PromptTemplate` handles string formatting only.

</details>

---

### 69. Question

An agent is deployed with `AgentExecutor(agent=agent, tools=tools, handle_parsing_errors=True)` (leaving `max_iterations` and `max_execution_time` at defaults). A user triggers an unsolvable query where the agent keeps receiving `"No matching FAQ entry found"` and keeps retrying slightly different phrasing on every step. Why is `handle_parsing_errors=True` not enough to protect your API budget?

- [ ] **A.** Because valid tool calls with `"No matching FAQ entry found"` are NOT parsing errors; the loop will still run up to the default `max_iterations=15` (and unlimited `max_execution_time=None`), making up to 15+ LLM calls.
- [ ] **B.** Because `handle_parsing_errors=True` disables `max_iterations` completely.
- [ ] **C.** Because `handle_parsing_errors=True` doubles the token price per request on OpenAI/Groq.
- [ ] **D.** Because `AgentExecutor` retries every tool call 10 times internally when `handle_parsing_errors=True`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `handle_parsing_errors=True` only recovers from malformed ReAct output syntax (`OutputParserException`). When the LLM emits valid `Action:` syntax repeatedly (a runaway loop), only `max_iterations` (set low, like `4` or `5`) and `max_execution_time` cap API calls and cost.
- **Option B (Incorrect):** `handle_parsing_errors` does not disable `max_iterations`.
- **Option C (Incorrect):** Provider pricing is unaffected by `handle_parsing_errors`.
- **Option D (Incorrect):** `AgentExecutor` executes one tool call per valid Action.

</details>

---

### 70. Question

In `Agentwithtools.ipynb` Cell 4, what role does `AgentExecutor` play when `agent = create_react_agent(llm=llm, tools=tools, prompt=prompt_str)` is wrapped inside `agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)`?

- [ ] **A.** `AgentExecutor` replaces `prompt_str` with an empty template at runtime.
- [ ] **B.** `AgentExecutor` executes the loop: sending the prompt + scratchpad to `ChatGroq`, parsing `Action` / `Action Input`, invoking `calculate` or `search_faq`, injecting the `Observation`, and repeating until `Final Answer:` or a limit is reached.
- [ ] **C.** `AgentExecutor` converts `ChatGroq` into `ChatOpenAI` automatically.
- [ ] **D.** `AgentExecutor` executes both `calculate` and `search_faq` before calling `ChatGroq` even once.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `prompt_str` remains the exact ReAct prompt used inside `agent`.
- **Option B (Correct):** `AgentExecutor` is the runtime loop driver around the `create_react_agent` runnable.
- **Option C (Incorrect):** `AgentExecutor` uses whichever `llm` (`ChatGroq`) was passed into `create_react_agent`.
- **Option D (Incorrect):** The LLM must first reason (`Thought`) and select an `Action` before any tool runs.

</details>

---

### 71. Question

Inspect Cell 1 of `Agentwithtools.ipynb`:

```python
@tool
def calculate(expression: str) -> str:
    """Evaluates a basic arithmetic expression, e.g. '15 * 0.2' or '340 - 51'.
    Use this for any math the user asks about, such as percentages, totals, or differences."""
    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error evaluating expression: {e}"

print(calculate.name)
print(calculate.description)
print(calculate.invoke("15 * 0.2"))
print(calculate.invoke("150 * 0.2"))
```

What exact output do the last two `print` statements produce?

- [ ] **A.** `3` and `30`
- [ ] **B.** `3.0` and `30.0`
- [ ] **C.** `'15 * 0.2'` and `'150 * 0.2'`
- [ ] **D.** `Error evaluating expression: name 'eval' is not defined`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Multiplying an `int` by a `float` (`0.2`) in Python produces a `float` (`3.0` and `30.0`), so `str(result)` is `'3.0'` and `'30.0'`.
- **Option B (Correct):** Both `Agentwithtools.ipynb` Cell 1 outputs and `Notes.md` confirm `calculate.invoke("15 * 0.2")` prints `3.0` and `calculate.invoke("150 * 0.2")` prints `30.0`.
- **Option C (Incorrect):** `eval` evaluates the expression rather than echoing the string.
- **Option D (Incorrect):** `eval` itself executes in the outer Python scope; passing `{"__builtins__": {}}` restricts builtins inside the evaluated expression, not `eval` itself.

</details>

---

### 72. Question

Why does `Agentwithtools.ipynb` Cell 1 call `eval(expression, {"__builtins__": {}}, {})` instead of bare `eval(expression)` as shown in the simplified `Notes.md` snippet?

- [ ] **A.** Passing `{"__builtins__": {}}` as the globals dictionary blocks built-in functions (such as `__import__`, `open`, or `exec`) inside the evaluated string, reducing code-injection risk compared to bare `eval(expression)`.
- [ ] **B.** Passing `{"__builtins__": {}}` allows `eval` to parse currency symbols like `$` and `%`.
- [ ] **C.** Without `{"__builtins__": {}}`, Python `eval` returns an integer instead of a float for `15 * 0.2`.
- [ ] **D.** `{"__builtins__": {}}` is required by `@tool` whenever a function has a `try/except` block.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Providing an empty `__builtins__` dict (`{"__builtins__": {}}`) prevents expressions passed by the LLM or user from calling dangerous Python builtins like `__import__("os")` or `open(...)`.
- **Option B (Incorrect):** Empty builtins do not make `$` or `%` valid arithmetic syntax in Python.
- **Option C (Incorrect):** `15 * 0.2` produces `3.0` regardless of globals/locals dictionaries.
- **Option D (Incorrect):** `@tool` places no such requirement on `try/except` blocks.

</details>

---

### 73. Question

Based on Cell 1 of `Agentwithtools.ipynb`, select every accurate return value when calling `calculate.invoke(...)` with the given input strings.

- [ ] **A.** `calculate.invoke("340 - 51")` returns `'289'`.
- [ ] **B.** `calculate.invoke("len('abc')")` returns `'3'`.
- [ ] **C.** `calculate.invoke("len('abc')")` returns an error string starting with `"Error evaluating expression:"` because `len` is absent when `__builtins__` is `{}`.
- [ ] **D.** `calculate.invoke("10 / 0")` returns an error string starting with `"Error evaluating expression:"` (`division by zero`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `340 - 51` evaluates to integer `289`, and `str(289)` returns `'289'`.
- **Option B (Incorrect):** Because `{"__builtins__": {}}` strips all built-in functions including `len`, `len('abc')` raises `NameError`.
- **Option C (Correct):** The `NameError: name 'len' is not defined` is caught by `except Exception as e:`, returning `"Error evaluating expression: name 'len' is not defined"`.
- **Option D (Correct):** `10 / 0` raises `ZeroDivisionError`, which is caught and returned as `"Error evaluating expression: division by zero"`.

</details>

---

### 74. Question

Inspect Cell 2 of `Agentwithtools.ipynb`:

```python
FAQ_DATABASE = {
    "refund policy": "Refunds are available within 30 days of purchase with a valid receipt.",
    "shipping time": "Standard shipping takes 5-7 business days; express shipping takes 1-2 business days.",
    "warranty": "All products include a 1-year limited warranty covering manufacturing defects.",
}

@tool
def search_faq(query: str) -> str:
    """..."""
    query_lower = query.lower()
    for topic, answer in FAQ_DATABASE.items():
        if topic in query_lower or any(word in query_lower for word in topic.split()):
            return answer
    return "No matching FAQ entry found for that topic."
```

What does `search_faq.invoke("How long is delivery time?")` return?

- [ ] **A.** `"No matching FAQ entry found for that topic."`
- [ ] **B.** `"Standard shipping takes 5-7 business days; express shipping takes 1-2 business days."`
- [ ] **C.** `"Refunds are available within 30 days of purchase with a valid receipt."`
- [ ] **D.** `"All products include a 1-year limited warranty covering manufacturing defects."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Even though `"shipping time"` is not in `"how long is delivery time?"`, the word `"time"` from `"shipping time".split()` IS present in `query_lower`!
- **Option B (Correct):** Iteration 1 (`"refund policy"`): neither `"refund"` nor `"policy"` is in `"how long is delivery time?"`. Iteration 2 (`"shipping time"`): `"time"` in `["shipping", "time"]` matches `"time"` in `query_lower`, so it returns the shipping time string.
- **Option C (Incorrect):** Neither `"refund"` nor `"policy"` appears in the query.
- **Option D (Incorrect):** `"warranty"` is checked only after `"shipping time"`, which already matched and returned.

</details>

---

### 75. Question

In Cell 8 of `Agentwithtools.ipynb`, when `agent_executor.invoke({"input": "What is your pet adoption policy?"})` ran, the verbose trace showed three consecutive calls to `search_faq`:

```rust
Action 1: search_faq | Action Input: pet adoption policy -> Refunds are available within 30 days of purchase with a valid receipt.
Action 2: search_faq | Action Input: pet policy          -> Refunds are available within 30 days of purchase with a valid receipt.
Action 3: search_faq | Action Input: adoption            -> No matching FAQ entry found for that topic.
```

Why did Actions 1 and 2 return the refund policy while Action 3 returned `"No matching FAQ entry found for that topic."`?

- [ ] **A.** `any(word in query_lower for word in topic.split())` matched the single word `"policy"` from `"refund policy"` in both `"pet adoption policy"` and `"pet policy"`, whereas `"adoption"` contains neither `"refund"` nor `"policy"`.
- [ ] **B.** `FAQ_DATABASE` temporarily stores `"pet policy"` under `"refund policy"` after Cell 6.
- [ ] **C.** `search_faq` caches the previous `Observation` for the first two calls and clears it on the third call.
- [ ] **D.** `ChatGroq` forced `search_faq` to return refund text on the first two calls.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"refund policy".split()` produces `["refund", "policy"]`. Because `"policy"` is a substring of `"pet adoption policy"` and `"pet policy"`, the `any(...)` check matches the first dictionary entry (`"refund policy"`) in Actions 1 and 2, while `"adoption"` fails all keys and falls through to the not-found message.
- **Option B (Incorrect):** `FAQ_DATABASE` is never modified after Cell 2.
- **Option C (Incorrect):** `search_faq` is completely stateless with no cache.
- **Option D (Incorrect):** `ChatGroq` only generates the `Action Input` string; the tool's Python logic produced the return value.

</details>

---
### 76. Question

In Cell 5 of `Agentwithtools.ipynb`:

```python
response = agent_executor.invoke({"input": "What is your refund policy?"})
print(response["output"])
```

How many tool calls did the agent execute in the recorded notebook trace, and what was printed as `response["output"]`?

- [ ] **A.** 0 tool calls; the LLM answered from memory without calling `search_faq`.
- [ ] **B.** 1 tool call (`search_faq` with `"refund policy"`); printed `"Refunds are available within 30 days of purchase with a valid receipt."`
- [ ] **C.** 2 tool calls (`calculate` followed by `search_faq`); printed `"30.0"`.
- [ ] **D.** 3 tool calls (`search_faq` three times); printed `"No matching FAQ entry found for that topic."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 5's verbose output explicitly shows `Action: search_faq` and `Action Input: refund policy`.
- **Option B (Correct):** The recorded output in Cell 5 runs `search_faq("refund policy")` once, observes the stored refund string, thinks `"I now know the final answer"`, and prints `"Refunds are available within 30 days of purchase with a valid receipt."`
- **Option C (Incorrect):** No calculation was needed or performed for `"What is your refund policy?"`.
- **Option D (Incorrect):** Three `search_faq` calls occurred in Cell 8 (for pet adoption policy), not Cell 5.

</details>

---

### 77. Question

Examine the recorded output of Cell 6 in `Agentwithtools.ipynb` for `"My order was $150. What's 20% of that as a refund, and what is your refund policy?"`. Select every accurate statement about that trace.

- [ ] **A.** The agent first invoked `calculate` with `Action Input: 150 * 0.20` and received `Observation: 30.0`.
- [ ] **B.** The agent next invoked `search_faq` with `Action Input: refund policy` and received `"Refunds are available within 30 days of purchase with a valid receipt."`
- [ ] **C.** The final output combined both observations: `"20% of your $150 order is $30.00. Our refund policy states that refunds are available within 30 days of purchase with a valid receipt."`
- [ ] **D.** `calculate` failed because the prompt included `$150`, forcing `search_faq` to compute `30.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In Cell 6's captured stream output, Step 1 calls `calculate` with `150 * 0.20` and gets `30.0`.
- **Option B (Correct):** Step 2 calls `search_faq` with `refund policy` and receives the stored FAQ policy.
- **Option C (Correct):** The final `print(response["output"])` outputs that exact combined sentence.
- **Option D (Incorrect):** In Cell 6, `qwen/qwen3.8-27b` stripped the `$` itself when forming `Action Input: 150 * 0.20`, so `calculate` succeeded without error.

</details>

---

### 78. Question

In Cell 6 of `Agentwithtools.ipynb`, the raw captured stdout shows:

```rust
Action: calculate
Action Input: 150 * 0.2030.0Observation: 30.0
```

Why do `150 * 0.20` and `30.0` appear concatenated on the same line in LangChain's `verbose=True` output, whereas Cell 7 shows them neatly separated?

- [ ] **A.** `calculate` actually received `"150 * 0.2030.0"` and evaluated it to `30.0`.
- [ ] **B.** `verbose=True` streams the LLM's `Action Input` without a trailing newline and immediately prints the colored/inline tool return (`30.0`) before `Observation:`; Cell 7 is a manually formatted Markdown cell summarizing the trace cleanly.
- [ ] **C.** `ChatGroq` multiplies floats by `0.2030` automatically.
- [ ] **D.** LangChain injects `30.0` into `Action Input` after `AgentExecutor` finishes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `150 * 0.2030` equals `30.45`, not `30.0`; the `30.0` concatenated onto the line is the printed tool return value, not part of the input string.
- **Option B (Correct):** In Jupyter stream output from `AgentExecutor(verbose=True)`, the LLM's stop-sequence output ends right after `150 * 0.20` without a newline, so the callback prints the tool result `30.0` immediately adjacent to it; Cell 7 is a clean Markdown cell recreating the trace for readability.
- **Option C (Incorrect):** `ChatGroq` never alters arithmetic expressions silently.
- **Option D (Incorrect):** `Action Input` is printed before the tool returns.

</details>

---

### 79. Question

Why does Cell 0 of `Agentwithtools.ipynb` call `load_dotenv` twice with two relative paths?

```python
from dotenv import load_dotenv
load_dotenv("./.env")
load_dotenv("../.env")
```

- [ ] **A.** Calling `load_dotenv` twice doubles the Groq rate limit.
- [ ] **B.** It checks both the current notebook folder (`./.env`) and the parent directory (`../.env`) so API keys are loaded regardless of whether the `.env` file lives beside the notebook or one level up.
- [ ] **C.** `./.env` loads `calculate` and `../.env` loads `search_faq`.
- [ ] **D.** `dotenv` deletes `./.env` unless `../.env` is also loaded.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `load_dotenv` only reads environment variables from local `.env` files and has no effect on API rate limits.
- **Option B (Correct):** Checking both `./.env` and `../.env` makes the notebook resilient to running from a subfolder where the repo-root `.env` sits one directory above.
- **Option C (Incorrect):** Tools are defined in Python cells, not `.env` files.
- **Option D (Incorrect):** `load_dotenv` never deletes `.env` files.

</details>

---

### 80. Question

Inspect Cells 3 and 4 of `Agentwithtools.ipynb`:

```python
from langchain_groq import ChatGroq
from langchain_classic.agents import create_react_agent, AgentExecutor
from langsmith import Client

llm = ChatGroq(model="qwen/qwen3.8-27b", temperature=0.0)
tools = [calculate, search_faq]
hub = Client()
prompt_str = hub.pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True)
agent = create_react_agent(llm=llm, tools=tools, prompt=prompt_str)
```

Select every accurate statement about this setup.

- [ ] **A.** `llm` uses `temperature=0.0` for deterministic ReAct formatting and tool selection.
- [ ] **B.** If the `langchain-classic` package is not installed, `from langchain_classic.agents import create_react_agent, AgentExecutor` raises `ModuleNotFoundError`.
- [ ] **C.** `hub.pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True)` fetches the ReAct prompt template via `langsmith.Client`.
- [ ] **D.** `AgentExecutor` is passed `return_intermediate_steps=True` in Cell 4.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `temperature=0.0` is explicitly set on `ChatGroq`.
- **Option B (Correct):** Importing from `langchain_classic.agents` requires `langchain-classic` to be installed.
- **Option C (Correct):** Cell 4 uses `Client().pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True)`.
- **Option D (Incorrect):** In Cell 4, `AgentExecutor` is instantiated with only `(agent=agent, tools=tools, verbose=True)`—`return_intermediate_steps=True` is not passed there.

</details>

---

### 81. Question

Look at the fill-in-the-blank practice exercise in Cell 10 of `Agentwithtools.ipynb`:

```python
helpdesk_tools = [calculate, search_faq, ___]

helpdesk_agent = create_react_agent(llm=llm, tools=___, prompt=react_prompt)

helpdesk_executor = AgentExecutor(
    agent=___,
    tools=___,
    verbose=True,
    max_iterations=___,
    handle_parsing_errors=___,
)
```

Which sequence of values correctly completes the six blanks in order?

- [ ] **A.** `check_order_status`, `helpdesk_tools`, `helpdesk_agent`, `helpdesk_tools`, `5`, `True`
- [ ] **B.** `"check_order_status"`, `tools`, `agent`, `tools`, `0`, `False`
- [ ] **C.** `ORDER_STATUS_DB`, `helpdesk_executor`, `helpdesk_tools`, `helpdesk_agent`, `1`, `False`
- [ ] **D.** `check_order_status.invoke`, `react_prompt`, `llm`, `calculate`, `15`, `None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `helpdesk_tools` adds the `check_order_status` tool object; `create_react_agent` receives `tools=helpdesk_tools`; `AgentExecutor` receives `agent=helpdesk_agent`, `tools=helpdesk_tools`, a small positive `max_iterations` (such as `4` or `5`), and `handle_parsing_errors=True`.
- **Option B (Incorrect):** Passing the string `"check_order_status"` instead of the tool object fails, `tools` omits `check_order_status`, `max_iterations=0` prevents running, and `handle_parsing_errors=False` disables recovery.
- **Option C (Incorrect):** `ORDER_STATUS_DB` is a plain `dict`, not a tool; `helpdesk_executor` cannot be passed before it is created; `max_iterations=1` breaks the two-tool third query.
- **Option D (Incorrect):** Passing `.invoke` (a bound method) instead of the `StructuredTool` object fails, and `react_prompt` is not a list of tools.

</details>

---

### 82. Question

In Cell 10 of `Agentwithtools.ipynb`, the third test query is:

`"My order A1001 cost $80 -- what's 15% of that as a potential restocking fee, and is it shipped yet?"`

Assuming `check_order_status` is properly implemented against `ORDER_STATUS_DB = {"A1001": "Shipped, arriving in 2 days", ...}`, which two tools should the agent call, and what exact observation strings do they return?

- [ ] **A.** `calculate("80 * 0.15")` returning `'12.0'` and `check_order_status("A1001")` returning `'Shipped, arriving in 2 days'`.
- [ ] **B.** `calculate("80 * 15")` returning `'1200'` and `search_faq("A1001")` returning `'Shipped, arriving in 2 days'`.
- [ ] **C.** `search_faq("shipping time")` returning `'Standard shipping takes 5-7 business days; express shipping takes 1-2 business days.'` and `check_order_status("A1002")` returning `'Processing'`.
- [ ] **D.** `calculate("80 / 0.15")` returning `'533.33'` and `check_order_status("A1003")` returning `'Delivered on March 3rd'`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Computing 15% of 80 via `calculate` (`80 * 0.15`) produces `'12.0'`, and checking `A1001` via `check_order_status` returns `"Shipped, arriving in 2 days"` from `ORDER_STATUS_DB`.
- **Option B (Incorrect):** `80 * 15` is 1500%, not 15%, and `search_faq` does not contain order IDs.
- **Option C (Incorrect):** The user asked whether order `A1001` has shipped yet, not general shipping policy or `A1002`.
- **Option D (Incorrect):** Dividing by `0.15` and looking up `A1003` are both wrong for this query.

</details>

---

### 83. Question

Trace `order_status` from Pre-Read Step 2:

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

What exact string does `order_status(' "ord-2077" ')` return?

- [ ] **A.** `"No order found with id  \"ord-2077\" . Ask the customer to recheck it."`
- [ ] **B.** `"Order ORD-2077: In transit None days ago. Amount: Rs 899."`
- [ ] **C.** `"Order ORD-2077: In transit. Amount: Rs 899."`
- [ ] **D.** `"Order ord-2077: In transit. Amount: Rs 899."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `.strip()` removes outer spaces, `.strip("'\"")` removes the double quotes, and `.upper()` turns `'ord-2077'` into `'ORD-2077'`, which IS found in `ORDERS`.
- **Option B (Incorrect):** `order["status"]` is `"In transit"` (not `"Delivered"`), so the `if order["status"] == "Delivered":` branch is skipped and `days_ago` (`None`) is not printed.
- **Option C (Correct):** Execution falls through to the final `return`, producing `"Order ORD-2077: In transit. Amount: Rs 899."`.
- **Option D (Incorrect):** `.upper()` converts `ord-2077` to uppercase `ORD-2077`.

</details>

---

### 84. Question

Using the same `order_status` function and `ORDERS` dictionary from Question 83, select every exact return value below.

- [ ] **A.** `order_status("ORD-1042")` returns `"Order ORD-1042: Delivered 3 days ago. Amount: Rs 1499."`
- [ ] **B.** `order_status("ord-9999")` returns `"No order found with id ORD-9999. Ask the customer to recheck it."`
- [ ] **C.** `order_status("'ORD-1042'")` returns `"No order found with id 'ORD-1042'. Ask the customer to recheck it."`
- [ ] **D.** `order_status("ORD-2077")` does not print `None` anywhere in its return string.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `ORD-1042` has `status == "Delivered"`, matching the `if` branch cleanly.
- **Option B (Correct):** `.upper()` converts `"ord-9999"` to `"ORD-9999"`, which is absent from `ORDERS`, triggering the `order is None` return string with `ORD-9999`.
- **Option C (Incorrect):** `.strip("'\"")` strips the surrounding single quotes, so `'ORD-1042'` resolves to `"ORD-1042"` and succeeds.
- **Option D (Correct):** Because `ORD-2077` takes the final `return`, `"Order ORD-2077: In transit. Amount: Rs 899."` omits `days_ago` (`None`).

</details>

---

### 85. Question

Trace `faq_lookup` from Pre-Read Step 2:

```python
FAQ = {
    "refund": "Refunds are allowed within 7 days of delivery for damaged or unopened items.",
    "shipping": "Standard shipping takes 3 to 5 business days.",
    "cancel": "Orders can be cancelled any time before they are shipped.",
}

def faq_lookup(question: str) -> str:
    q = question.lower()
    hits = [text for key, text in FAQ.items() if key in q]
    return " ".join(hits) if hits else "No FAQ entry matches this question."
```

What exact string does `faq_lookup("Do you cancel and refund orders?")` return?

- [ ] **A.** `"Orders can be cancelled any time before they are shipped. Refunds are allowed within 7 days of delivery for damaged or unopened items."`
- [ ] **B.** `"Refunds are allowed within 7 days of delivery for damaged or unopened items. Orders can be cancelled any time before they are shipped."`
- [ ] **C.** `"Refunds are allowed within 7 days of delivery for damaged or unopened items."`
- [ ] **D.** `"No FAQ entry matches this question."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Even though `"cancel"` appears before `"refund"` in the user's question, the list comprehension iterates in `FAQ.items()` dictionary insertion order (`"refund"`, then `"shipping"`, then `"cancel"`).
- **Option B (Correct):** Both `"refund"` and `"cancel"` appear in `q`, so `hits` collects `[FAQ["refund"], FAQ["cancel"]]` and joins them with a single space in dictionary order.
- **Option C (Incorrect):** Because `faq_lookup` uses a list comprehension rather than an early `return`, it does not stop after `"refund"`.
- **Option D (Incorrect):** Two keys match `q`, so `hits` is non-empty.

</details>

---

### 86. Question

Consider `column_average` from Section 3e of the Pre-Read running on this 4-row `sales.csv` DataFrame:

```python
import pandas as pd
df = pd.DataFrame({
    "region": ["North", "South", "North", "West"],
    "product": ["A", "B", "B", "A"],
    "units": [10, 5, 15, 6],
    "revenue": [1000, 900, 500, 300],
})
NUMERIC = ("units", "revenue")

@tool
def column_average(column: str) -> str:
    """Average of ONE numeric column. Input: the column name only,
    either units or revenue. Use for any question about an average."""
    column = column.strip().strip("'\"").lower()
    if column not in NUMERIC:
        return f"'{column}' is not a numeric column. Valid inputs: units, revenue."
    return f"Average {column}: {df[column].mean():,.2f}"
```

What do `column_average.invoke(" 'Revenue' ")` and `column_average.invoke("region")` return, respectively?

- [ ] **A.** `'Average revenue: 675.00'` and `"'region' is not a numeric column. Valid inputs: units, revenue."`
- [ ] **B.** `"'Revenue' is not a numeric column..."` and `TypeError`
- [ ] **C.** `'Average Revenue: 675'` and `'Average region: 0.00'`
- [ ] **D.** `'Average revenue: 900.00'` and `KeyError: 'region'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.strip().strip("'\"").lower()` cleans `" 'Revenue' "` to `"revenue"`; the mean of `[1000, 900, 500, 300]` is `2700 / 4 = 675.0`, formatted with `:,.2f` as `675.00`. Meanwhile `"region"` is not in `NUMERIC`, so it returns `"'region' is not a numeric column. Valid inputs: units, revenue."`.
- **Option B (Incorrect):** Both outer spaces and quotes are stripped and `.lower()` normalizes `'Revenue'` to `'revenue'`; `"region"` is caught cleanly without raising `TypeError`.
- **Option C (Incorrect):** `:,.2f` always outputs two decimal places (`675.00`), and `"region"` is rejected before calling `.mean()`.
- **Option D (Incorrect):** `2700 / 4` is `675.00`, not `900.00`, and `"region"` is caught cleanly.

</details>

---

### 87. Question

Using the same 4-row `sales.csv` DataFrame from Question 86 (`North` revenues `1000` and `500`; `South` `900`; `West` `300`), what exact string does `revenue_by_region.invoke("all")` return?

```python
@tool
def revenue_by_region(query: str) -> str:
    """Total revenue for every region, highest first. Input: the word all.
    Use for any question that compares or ranks regions."""
    totals = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    return "; ".join(f"{region}: {value:,.0f}" for region, value in totals.items())
```

- [ ] **A.** `'North: 1,000; South: 900; North: 500; West: 300'`
- [ ] **B.** `'West: 300; South: 900; North: 1,500'`
- [ ] **C.** `'North: 1,500; South: 900; West: 300'`
- [ ] **D.** `'North: 1500.00; South: 900.00; West: 300.00'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `.groupby("region")["revenue"].sum()` aggregates the two `North` rows (`1000 + 500 = 1500`) into a single `"North"` entry.
- **Option B (Incorrect):** `.sort_values(ascending=False)` sorts highest-to-lowest (`1500`, `900`, `300`), not lowest-to-highest.
- **Option C (Correct):** `North` sums to `1500` (`1,500` with `:,.0f`), `South` is `900`, and `West` is `300`, joined by `"; "`.
- **Option D (Incorrect):** Format spec `:,.0f` includes the comma thousands separator and zero decimal places.

</details>

---

### 88. Question

Examine the `REACT_PROMPT` from Pre-Read Step 4:

```python
REACT_PROMPT = PromptTemplate.from_template("""You are a helpdesk assistant for an online store.
Use the tools to answer. Never guess order details.

Tools you can use:
{tools}

Use this format exactly:

Question: the question you must answer
Thought: what you should do next
Action: one of [{tool_names}]
Action Input: the input for that tool
Observation: the result of the tool
(Thought / Action / Action Input / Observation may repeat)
Thought: I now know the final answer
Final Answer: the answer to the original question

Begin!

Question: {input}
Thought:{agent_scratchpad}""")
```

Select every accurate statement about how this prompt operates inside `create_react_agent`.

- [ ] **A.** On the very first LLM call (iteration 1), `{agent_scratchpad}` is empty, so the prompt ends right after `Thought:`, prompting the LLM to continue with its first Thought and Action.
- [ ] **B.** `{tools}` expands to the names and descriptions of every tool in `tools`, while `{tool_names}` expands to the comma-separated list of tool names.
- [ ] **C.** Removing `"Thought: I now know the final answer\nFinal Answer: ..."` from the instructions can prevent the LLM from knowing how to exit the loop cleanly.
- [ ] **D.** `{input}` is automatically populated with the tool's `Observation` rather than the user's question.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Ending the template with `Thought:{agent_scratchpad}` primes the LLM to complete the `Thought:` on iteration 1 and appends prior steps inside `{agent_scratchpad}` on subsequent turns.
- **Option B (Correct):** LangChain fills `{tools}` with tool name + description pairs and `{tool_names}` with tool names.
- **Option C (Correct):** The ReAct output parser looks specifically for `Final Answer:` to finish the loop; without format instructions showing `Final Answer:`, parsing fails or loops stall.
- **Option D (Incorrect):** `{input}` receives the user's original question from `executor.invoke({"input": ...})`, while observations are appended inside `{agent_scratchpad}`.

</details>

---

### 89. Question

In Pre-Read Step 6, the developer runs:

```python
result = executor.invoke({
    "input": "My order ORD-1042 came damaged. Can I still get a refund?"
})

for action, observation in result["intermediate_steps"]:
    print(action.tool, "|", action.tool_input, "->", observation)
```

Given the healthy trace shown in Step 6 (`get_order_status` on `ORD-1042`, then `search_faq` on `refund`), how many lines does that `for` loop print, and what are `action.tool` on each line?

- [ ] **A.** 1 line: `get_order_status`
- [ ] **B.** 2 lines: first `get_order_status | ORD-1042 -> ...`, second `search_faq | refund -> ...`
- [ ] **C.** 3 lines: `get_order_status`, `search_faq`, and `Final Answer`
- [ ] **D.** 0 lines: `intermediate_steps` only logs failed tool calls

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Two tool calls were made (`get_order_status` and `search_faq`), so `intermediate_steps` has length 2.
- **Option B (Correct):** Each element of `result["intermediate_steps"]` is an `(AgentAction, observation)` tuple corresponding to one executed tool call; the `Final Answer` is stored in `result["output"]`, not in `intermediate_steps`.
- **Option C (Incorrect):** `Final Answer` is an `AgentFinish`, which goes into `result["output"]`, not `intermediate_steps`.
- **Option D (Incorrect):** `intermediate_steps` records every executed tool step (both successful and failed tool outputs).

</details>

---

### 90. Question

Suppose you modify Cell 2 of `Agentwithtools.ipynb` by replacing:

```python
if topic in query_lower or any(word in query_lower for word in topic.split()):
```

with the simpler check from `Notes.md`:

```python
if topic in query_lower:
```

Now you re-run Cell 8 (`"What is your pet adoption policy?"`). What will `search_faq.invoke("pet adoption policy")` and `search_faq.invoke("pet policy")` return?

- [ ] **A.** Both still return the refund policy text.
- [ ] **B.** Both now return `"No matching FAQ entry found for that topic."` because `"refund policy"`, `"shipping time"`, and `"warranty"` do not appear as full phrases inside `"pet adoption policy"` or `"pet policy"`.
- [ ] **C.** Both raise `KeyError: 'pet policy'`.
- [ ] **D.** The first returns `"shipping time"` and the second returns `"warranty"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The false match on `"policy"` only happened because of `any(word in query_lower for word in topic.split())`.
- **Option B (Correct):** With full-topic substring matching (`if topic in query_lower:`), neither `"refund policy"`, `"shipping time"`, nor `"warranty"` is in `"pet adoption policy"` or `"pet policy"`, eliminating the false positive from Cell 8.
- **Option C (Incorrect):** Iterating over `.items()` with `in` never raises `KeyError`.
- **Option D (Incorrect):** Neither `"shipping time"` nor `"warranty"` matches.

</details>

---

### 91. Question

Inspect Pre-Read Step 3, where one tool uses `@tool` and the other uses `Tool(...)`:

```python
@tool
def get_order_status(order_id: str) -> str:
    """Look up the live status of ONE order..."""
    return order_status(order_id)

search_faq = Tool(
    name="search_faq",
    func=faq_lookup,
    description="Search store policies on refunds, shipping and cancellation...",
)
```

Select every accurate statement about `get_order_status` and `search_faq`.

- [ ] **A.** Both `get_order_status.name` and `search_faq.name` return strings (`"get_order_status"` and `"search_faq"`).
- [ ] **B.** You can call `faq_lookup("refund")` directly as a plain Python function because `Tool(...)` did not overwrite the `faq_lookup` symbol, whereas `get_order_status("ORD-1042")` raises `TypeError` because `@tool` replaced `get_order_status` with a `StructuredTool`.
- [ ] **C.** Both `get_order_status.invoke("ORD-1042")` and `search_faq.invoke("refund")` work consistently as LangChain tools.
- [ ] **D.** `Tool(...)` cannot be placed in the same `tools = [...]` list as a `@tool`-decorated function.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both LangChain tool objects expose `.name` and `.description`.
- **Option B (Correct):** `Tool(...)` binds `func=faq_lookup` into a new variable `search_faq`, leaving `faq_lookup` callable directly, whereas `@tool` wraps `get_order_status` in-place as a `StructuredTool`.
- **Option C (Correct):** Both `StructuredTool` (`@tool`) and `Tool` implement the LangChain Runnable `.invoke(...)` interface.
- **Option D (Incorrect):** Line 226 of `Pre-Read.md` explicitly writes `tools = [get_order_status, search_faq]`, mixing both cleanly.

</details>

---

### 92. Question

Using `search_faq` exactly as written in Cell 2 of `Agentwithtools.ipynb`:

```python
FAQ_DATABASE = {
    "refund policy": "Refunds are available within 30 days of purchase with a valid receipt.",
    "shipping time": "Standard shipping takes 5-7 business days; express shipping takes 1-2 business days.",
    "warranty": "All products include a 1-year limited warranty covering manufacturing defects.",
}
```

What does `search_faq.invoke("How do I ship back a broken item?")` return?

- [ ] **A.** `"No matching FAQ entry found for that topic."`
- [ ] **B.** `"Standard shipping takes 5-7 business days; express shipping takes 1-2 business days."`
- [ ] **C.** `"All products include a 1-year limited warranty covering manufacturing defects."`
- [ ] **D.** `"Refunds are available within 30 days of purchase with a valid receipt."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Let's check every word in `topic.split()` across `FAQ_DATABASE`: `"refund"`, `"policy"`, `"shipping"`, `"time"`, `"warranty"`. None of those exact substrings appear in `"how do i ship back a broken item?"` (`"ship"` is not `"shipping"`—`"shipping" in "how do i ship..."` is `False`!). Therefore all three entries miss and it returns `"No matching FAQ entry found for that topic."`.
- **Option B (Incorrect):** `"shipping"` is longer than `"ship"`, so `"shipping" in query_lower` is `False`.
- **Option C (Incorrect):** `"warranty"` is not in the query.
- **Option D (Incorrect):** Neither `"refund"` nor `"policy"` is in the query.

</details>

---

### 93. Question

Compare Cell 4 and Cell 9 of `Agentwithtools.ipynb`:

```python
# Cell 4
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
)

# Cell 9
safe_agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=4,
    max_execution_time=30,  # seconds
    handle_parsing_errors=True,
)
```

Which three safeguards are added in Cell 9 that were missing in Cell 4?

- [ ] **A.** `max_iterations=4`, `max_execution_time=30`, and `handle_parsing_errors=True`
- [ ] **B.** `verbose=True`, `temperature=0.0`, and `tools=tools`
- [ ] **C.** `return_intermediate_steps=True`, `warnings.filterwarnings`, and `loads`
- [ ] **D.** `dangerously_pull_public_prompt=True`, `eval`, and `load_dotenv`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 9 explicitly adds `max_iterations=4` (capping loop steps), `max_execution_time=30` (30-second timeout), and `handle_parsing_errors=True` (recovering from malformed LLM outputs).
- **Option B (Incorrect):** `verbose=True` and `tools=tools` were already in Cell 4, and `temperature=0.0` is on `ChatGroq`.
- **Option C (Incorrect):** None of those three appear in Cell 9.
- **Option D (Incorrect):** Those belong to Cells 0, 1, and 4, not Cell 9.

</details>

---

### 94. Question

Compare the imports in Cell 3 of `Agentwithtools.ipynb` with the starter imports in Cell 10 of the same notebook:

```python
# Cell 3
from langchain_groq import ChatGroq
from langchain_classic.agents import create_react_agent, AgentExecutor
from langsmith import Client

# Cell 10 (practice template)
from langchain_core.tools import tool
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub
```

Select every true statement about running Cell 10 in a modern LangChain 1.x/2.x environment where Cell 3 required `langchain_classic` and `langsmith.Client`.

- [ ] **A.** `from langchain.agents import create_react_agent, AgentExecutor` in Cell 10 reflects the older LangChain 0.x import path and can raise an `ImportError` in newer versions unless changed to `langchain_classic.agents`.
- [ ] **B.** `from langchain import hub` in Cell 10 reflects the older hub import path and may fail in the newer environment compared to `from langsmith import Client` in Cell 3.
- [ ] **C.** `from langchain_core.tools import tool` works across both Cell 0 and Cell 10.
- [ ] **D.** Cell 10 already defines `react_prompt` and `helpdesk_tools` with zero missing blanks (`___`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `Pre-Read.md` Step 5 and `Notes.md` highlight that `create_react_agent` and `AgentExecutor` moved to `langchain_classic.agents` in LangChain 1.x+.
- **Option B (Correct):** Cell 3/4 updated `hub` to `langsmith.Client().pull_prompt(...)` specifically because the legacy `hub` pattern broke.
- **Option C (Correct):** `@tool` continues to be imported from `langchain_core.tools`.
- **Option D (Incorrect):** Cell 10 is an exercise template containing eight `___` placeholders and references `react_prompt` (whereas Cell 4 named the prompt `prompt_str`).

</details>

---

### 95. Question

In `Agentwithtools.ipynb` Cell 1, what does `calculate.invoke("10 + 20 * 2")` return?

- [ ] **A.** `'60'`
- [ ] **B.** `'50'`
- [ ] **C.** `50` (as an `int`, not a `str`)
- [ ] **D.** `"Error evaluating expression: invalid syntax"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Standard Python operator precedence evaluates `20 * 2` (`40`) before adding `10`.
- **Option B (Correct):** `eval("10 + 20 * 2", {"__builtins__": {}}, {})` computes `50`, and `return str(result)` converts it to the string `'50'`.
- **Option C (Incorrect):** `calculate` explicitly casts `str(result)` before returning.
- **Option D (Incorrect):** `"10 + 20 * 2"` is valid Python arithmetic syntax.

</details>

---

### 96. Question

Why does `calculate` in both `Notes.md` and `Agentwithtools.ipynb` return `str(result)` instead of returning the numeric `int` or `float` directly?

- [ ] **A.** ReAct prompt observations are pasted into `{agent_scratchpad}` as text, and `Pre-Read.md` specifies that every tool should return a string in every case (success or error) so the LLM can read it cleanly.
- [ ] **B.** Python's `eval()` can only return strings.
- [ ] **C.** `StructuredTool` raises `ValueError` if a function ever returns a float inside Python.
- [ ] **D.** `str(result)` automatically formats numbers with a `$` prefix.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Text ReAct agents embed tool outputs directly as `Observation: <string>` inside `{agent_scratchpad}`, and returning strings consistently (even on error) avoids type issues and lets the LLM read error feedback.
- **Option B (Incorrect):** Python `eval()` returns the evaluated value's native type (`int`, `float`, etc.), which is why `str(result)` is needed.
- **Option C (Incorrect):** The string-return convention is an agent/ReAct design standard emphasized in the Pre-Read.
- **Option D (Incorrect):** `str(30.0)` produces `'30.0'`, without any `$` symbol.

</details>

---

### 97. Question

Look closely at `check_order_status` in Cell 10 of `Agentwithtools.ipynb`:

```python
ORDER_STATUS_DB = {
    "A1001": "Shipped, arriving in 2 days",
    "A1002": "Processing",
    "A1003": "Delivered on March 3rd",
}

@tool
def check_order_status(order_id: str) -> str:
    """___"""
    return ORDER_STATUS_DB.get(order_id, ___)
```

Suppose the fallback blank is `"Order not found."` and you do NOT add `.strip().strip("'\"").upper()` before `.get(...)`. Select every input below that would wrongly return `"Order not found."` when passed to `check_order_status.invoke(...)`.

- [ ] **A.** `"a1001"` (lowercase)
- [ ] **B.** `"'A1001'"` (wrapped in quotes by the LLM)
- [ ] **C.** `"A1001 "` (trailing whitespace)
- [ ] **D.** `"A1001"` (exact uppercase key without whitespace or quotes)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dictionary keys are case-sensitive; `"a1001"` does not match `"A1001"` without `.upper()`.
- **Option B (Correct):** Quotes attached by an LLM (`"'A1001'"`) miss `"A1001"` unless `.strip("'\"")` is applied.
- **Option C (Correct):** Trailing spaces miss `"A1001"` unless `.strip()` is applied.
- **Option D (Incorrect):** Exact `"A1001"` matches the key directly and returns `"Shipped, arriving in 2 days"`.

</details>

---

### 98. Question

In `Pre-Read.md` Section 3d ("Tools"), each tool in `tools` must have a unique name. What happens if you give an agent two tools that share the exact same name or an empty `tools=[]` list?

- [ ] **A.** With duplicate tool names, `AgentExecutor` cannot reliably disambiguate which tool an `Action:` refers to, and with `tools=[]`, the agent has zero capabilities to look up live data or compute external results.
- [ ] **B.** With `tools=[]`, `create_react_agent` automatically imports `calculate` and `search_faq` from LangSmith.
- [ ] **C.** Duplicate tool names cause `AgentExecutor` to average both tools' outputs automatically.
- [ ] **D.** `tools=[]` forces `AgentExecutor` to run `max_iterations=15` tool calls anyway.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section 3d mandates unique tool names so the executor's tool-name lookup map is unambiguous, and `Notes.md` states an agent can only use the tools it actually has.
- **Option B (Incorrect):** LangSmith never auto-injects tools.
- **Option C (Incorrect):** Executors map `action.tool` to a single tool name; duplicates overwrite or fail validation.
- **Option D (Incorrect):** With no tools to invoke, the agent cannot execute valid tool actions.

</details>

---

### 99. Question

Trace the fixed CSV Analyst from Pre-Read Section 3e when asked:

`"Which region earns the most, and what is the average units sold?"`

Assuming `executor` has `max_iterations=4`, `tools = [revenue_by_region, column_average]`, and `temperature=0`, what is the healthy trace progression?

- [ ] **A.** Iteration 1: `Action: revenue_by_region`, `Action Input: all`; Iteration 2: `Action: column_average`, `Action Input: units`; Final Thought & `Final Answer` combining both observations—completing in 2 tool iterations (well under `max_iterations=4`).
- [ ] **B.** Iteration 1: `Action: column_average`, `Action Input: region`; Iteration 2: hits `max_iterations=4` and crashes.
- [ ] **C.** Iteration 1: returns `Final Answer` immediately with 0 tool calls.
- [ ] **D.** Iteration 1: calls `revenue_by_region` 4 times until `max_iterations=4` stops the run.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section 3e explicitly states: "The fixed agent calls `revenue_by_region`, then `column_average`, and answers from the two Observations." Two tool iterations sit comfortably within `max_iterations=4`.
- **Option B (Incorrect):** `column_average`'s sharp docstring states `"Input: the column name only, either units or revenue"`, so it asks for `units`, not `region`.
- **Option C (Incorrect):** `REACT_PROMPT` instructs the agent to use tools and never guess.
- **Option D (Incorrect):** With `temperature=0` and clear descriptions, it moves directly to `column_average` after observing regional totals.

</details>

---

### 100. Question

Select every reason why the Google Colab code snippet in `Notes.md`:

```python
from google.colab import userdata
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", api_key=userdata.get("OPENAI_API_KEY"))
```

differs from `Pre-Read.md` Step 1 and `Agentwithtools.ipynb` Cells 0–4.

- [ ] **A.** `from google.colab import userdata` only works inside Google Colab and raises `ModuleNotFoundError` in a standard local Jupyter/Python environment, where `load_dotenv()` + `os.getenv(...)` should be used instead.
- [ ] **B.** `Notes.md` uses `ChatOpenAI(model="gpt-4o-mini")` without a custom OpenRouter `base_url`, whereas `Pre-Read.md` passes `base_url="https://openrouter.ai/api/v1"` and `Agentwithtools.ipynb` uses `ChatGroq(model="qwen/qwen3.8-27b", temperature=0.0)`.
- [ ] **C.** `Notes.md`'s snippet omits `temperature=0`, whereas both `Pre-Read.md` and `Agentwithtools.ipynb` explicitly set `temperature=0` / `0.0`.
- [ ] **D.** `ChatOpenAI` does not work with `create_react_agent` unless `userdata` is imported.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `google.colab` is Colab-specific; local setups use `python-dotenv` (`load_dotenv()`) and environment variables.
- **Option B (Correct):** The three files illustrate three valid provider configurations: OpenAI direct (`Notes.md`), OpenRouter via `ChatOpenAI` (`Pre-Read.md`), and Groq via `ChatGroq` (`Agentwithtools.ipynb`).
- **Option C (Correct):** Explicit `temperature=0` is set in `Pre-Read.md` and `Agentwithtools.ipynb`, while the Colab snippet in `Notes.md` leaves `temperature` at its default.
- **Option D (Incorrect):** `ChatOpenAI` works with `create_react_agent` in any environment regardless of how the API key was loaded.

</details>

---
### 101. Question

In a standard ReAct loop with `AgentExecutor`, a user asks a two-part question that requires calling `calculate` once and `search_faq` once before synthesizing the reply. How many total LLM invocations does `AgentExecutor` make during this successful run?

- [ ] **A.** 1 LLM call (all thoughts, both tools, and the final answer are generated in one call).
- [ ] **B.** 2 LLM calls (one per tool; the executor writes the final answer without calling the LLM).
- [ ] **C.** 3 LLM calls (Call 1 selects `calculate`, Call 2 reads Observation 1 and selects `search_faq`, Call 3 reads Observation 2 and produces `Final Answer`).
- [ ] **D.** 5 LLM calls (one for each stage: Thought, Action, Observation, Thought, Final Answer).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** After each `Action`, the LLM stops and waits for `AgentExecutor` to execute the local tool and supply the `Observation`.
- **Option B (Incorrect):** After receiving Observation 2, the LLM must be called once more to synthesize the `Final Answer`.
- **Option C (Correct):** An N-tool sequential ReAct run without errors requires `N + 1` LLM calls (`iterations + final_answer`): `2 + 1 = 3` calls.
- **Option D (Incorrect):** `Thought` and `Action` are generated together in one LLM call, and `Observation` comes from the Python tool rather than an LLM call.

</details>

---

### 102. Question

Analyze the recorded trace of Cell 8 in `Agentwithtools.ipynb` for `"What is your pet adoption policy?"`, where the agent ran `search_faq("pet adoption policy")`, `search_faq("pet policy")`, and `search_faq("adoption")` before answering that no pet adoption policy exists. Select every accurate quantitative fact about that run.

- [ ] **A.** Total tool invocations = 3 (`search_faq` called 3 times).
- [ ] **B.** Total LLM calls = 4 (3 calls to select the 3 actions + 1 final call after Observation 3 to emit `Final Answer`).
- [ ] **C.** If `return_intermediate_steps=True` had been enabled, `len(result["intermediate_steps"])` would equal `3`.
- [ ] **D.** Total `calculate` invocations = 1.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 8 shows three `Action: search_faq` calls before the `Final Answer`.
- **Option B (Correct):** Each of the 3 actions came from an LLM call, plus 1 final LLM call after the third `"No matching FAQ entry found..."` observation, totaling `3 + 1 = 4` LLM calls.
- **Option C (Correct):** `intermediate_steps` contains one `(AgentAction, observation)` pair per executed tool call, giving length `3`.
- **Option D (Incorrect):** `calculate` was never called in Cell 8.

</details>

---

### 103. Question

A ReAct agent has a static base prompt (`system + tools + user`) of `320` tokens. A user query triggers 2 sequential tool calls (`3` LLM calls total). Step 1's LLM output (`Thought 1 + Action 1`) adds `50` tokens and Tool 1's `Observation` adds `30` tokens to `{agent_scratchpad}`. Step 2's LLM output (`Thought 2 + Action 2`) adds `60` tokens and Tool 2's `Observation` adds `40` tokens to `{agent_scratchpad}`.

What is the cumulative total number of input tokens sent across all 3 LLM calls? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1220`

#### Explanations:
Using the cumulative prompt growth formula `input_tokens(call k) = base + ∑ prior(thought_action + observation)`:
- **Call 1 (empty scratchpad):** `320` input tokens.
- **Call 2 (after Step 1):** `320 + (50 + 30) = 400` input tokens.
- **Call 3 (after Step 2, for Final Answer):** `400 + (60 + 40) = 500` input tokens.
- **Total input tokens across all 3 calls:** `320 + 400 + 500 = 1220`.

</details>

---

### 104. Question

An agent runs into an unsolvable loop where it keeps calling `get_order_status` repeatedly without ever emitting `Final Answer`. Compare running with `AgentExecutor` defaults (`max_iterations=15`) versus `safe_executor` (`max_iterations=4`). How many tool-step LLM calls are saved by setting `max_iterations=4`?

- [ ] **A.** 4 LLM calls saved
- [ ] **B.** 11 LLM calls saved
- [ ] **C.** 15 LLM calls saved
- [ ] **D.** 19 LLM calls saved

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `4` is the number of iterations executed by `safe_executor`, not the number saved.
- **Option B (Correct):** Default `max_iterations=15` allows 15 tool-step LLM calls before halting, whereas `max_iterations=4` halts after 4 calls, saving `15 - 4 = 11` LLM calls.
- **Option C (Incorrect):** `15` is the default limit itself; `safe_executor` still uses 4 iterations.
- **Option D (Incorrect):** `15 + 4 = 19` adds instead of subtracting.

</details>

---

### 105. Question

According to Pre-Read Step 5 ("Watch out: `max_iterations` is a ceiling, not a target"), suppose your hardest valid test question requires 3 sequential tool calls. Select every `max_iterations` choice that satisfies the Pre-Read guideline while avoiding excessive runaway cost.

- [ ] **A.** `max_iterations=4` (3 required steps + 1 buffer step)
- [ ] **B.** `max_iterations=5` (3 required steps + 2 buffer steps)
- [ ] **C.** `max_iterations=2` (cuts off the 3rd valid tool call)
- [ ] **D.** `max_iterations=1` (cuts off after the 1st tool call)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Adding a buffer of 1 (`3 + 1 = 4`) lets all 3 valid tool calls plus the final answer succeed while allowing 1 recovery turn if needed.
- **Option B (Correct):** Adding a buffer of 2 (`3 + 2 = 5`) directly follows Step 5's rule ("Count the tool calls your hardest test question needs, then add one or two").
- **Option C (Incorrect):** `2` is below the 3 tool calls needed, causing premature termination.
- **Option D (Incorrect):** `1` aborts after just one tool call.

</details>

---

### 106. Question

A helpdesk agent processes `200` tickets per day. Under normal execution, every ticket needs `1` tool call and `1` final-answer LLM call (`2` LLM calls per ticket). On `25%` of the daily tickets, the LLM makes `1` formatting mistake that triggers `handle_parsing_errors=True`, consuming `1` extra LLM retry call before succeeding.

How many total LLM calls does the helpdesk agent execute per day? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `450`

#### Explanations:
- **Baseline LLM calls for 200 tickets:** `200 × 2 = 400` LLM calls.
- **Affected tickets with 1 parsing retry (`25%` of `200`):** `0.25 × 200 = 50` tickets.
- **Extra retry LLM calls:** `50 × 1 = 50` LLM calls.
- **Total daily LLM calls:** `400 + 50 = 450`.

</details>

---

### 107. Question

Suppose every ReAct turn appends a constant `100` tokens (`thought + tool_call + tool_output`) to `{agent_scratchpad}`, starting from a `500`-token base prompt (`system + user`). Compare the final-call input token size of a 1-tool query (2 LLM calls) against a 5-tool query (6 LLM calls). How many MORE input tokens are sent on the 6th call of the 5-tool query than on the 2nd call of the 1-tool query?

- [ ] **A.** `100` more tokens
- [ ] **B.** `400` more tokens
- [ ] **C.** `500` more tokens
- [ ] **D.** `600` more tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Each additional tool step adds `100` tokens, and there are 4 more prior tool steps (`5 - 1 = 4`).
- **Option B (Correct):** On Call 2 of the 1-tool query, scratchpad has 1 step (`500 + 1 × 100 = 600` tokens). On Call 6 of the 5-tool query, scratchpad has 5 steps (`500 + 5 × 100 = 1,000` tokens). Difference: `1,000 - 600 = 400` tokens.
- **Option C (Incorrect):** `500` is the entire scratchpad on Call 6, forgetting to subtract Call 2's `100`-token scratchpad.
- **Option D (Incorrect):** `600` is the total input size on Call 2, not the difference.

</details>

---

### 108. Question

Examine the `REACT_PROMPT` template in Pre-Read Step 4 (`PromptTemplate.from_template(...)`). Select every true statement about its template variables (`input_variables`).

- [ ] **A.** There are `4` template placeholders in total: `{tools}`, `{tool_names}`, `{input}`, and `{agent_scratchpad}`.
- [ ] **B.** Exactly `3` of them (`{tools}`, `{tool_names}`, `{agent_scratchpad}`) are explicitly highlighted in Step 4 as compulsory for `create_react_agent` prompt plumbing.
- [ ] **C.** Omitting `{tools}` or `{tool_names}` causes `create_react_agent` to raise a `ValueError` before any LLM call runs.
- [ ] **D.** Replacing `{agent_scratchpad}` with `{history_list}` works automatically in `create_react_agent` without changing anything else.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Counting the placeholders in Step 4 yields `{tools}`, `{tool_names}`, `{input}`, and `{agent_scratchpad}` (4 variables).
- **Option B (Correct):** Step 4 states: "Three placeholders are compulsory: `{tools}`, `{tool_names}` and `{agent_scratchpad}`."
- **Option C (Correct):** Section 3e Defect 1 confirms `create_react_agent` raises `ValueError` when `{tools}` or `{tool_names}` is missing.
- **Option D (Incorrect):** `create_react_agent` specifically expects `{agent_scratchpad}` by exact name.

</details>

---

### 109. Question

A ReAct agent starts with `base_prompt = 420` tokens (`system + tools + user`). Each tool iteration appends `55` tokens (`thought + action`) and `35` tokens (`observation`) to `{agent_scratchpad}`. An agent successfully answers a query using `3` sequential tool calls plus `1` final-answer LLM call (`4` LLM calls total).

What is the total number of input tokens sent across all 4 LLM calls? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2220`

#### Explanations:
Each completed tool step adds `55 + 35 = 90` tokens to the scratchpad:
- **Call 1:** `420` tokens
- **Call 2:** `420 + 90 = 510` tokens
- **Call 3:** `510 + 90 = 600` tokens
- **Call 4 (Final Answer):** `600 + 90 = 690` tokens
- **Total input tokens:** `420 + 510 + 600 + 690 = 2220`.

</details>

---

### 110. Question

Why do production `AgentExecutor` wrappers (such as Cell 9 in `Agentwithtools.ipynb` and the safe executor in `Notes.md`) pair `max_iterations=4` WITH `max_execution_time=30` instead of relying on only one of them?

- [ ] **A.** Fast loops (like repeated `search_faq` calls in 0.5 seconds each) hit `max_iterations=4` within ~2 seconds before 30 seconds elapses, whereas a single hung external API call hits `max_execution_time=30` even during iteration 1 or 2.
- [ ] **B.** `max_iterations` only counts `calculate` calls while `max_execution_time` only counts `search_faq` calls.
- [ ] **C.** `AgentExecutor` multiplies `max_iterations × max_execution_time` to allow `120` iterations.
- [ ] **D.** Without `max_execution_time=30`, `max_iterations=4` defaults back to `15`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Iteration limits guard against rapid, repetitive LLM/tool spin (controlling token/API count), while wall-clock time limits guard against slow or stalled network tools (controlling latency).
- **Option B (Incorrect):** Both limits apply uniformly across all tools.
- **Option C (Incorrect):** They are independent ceilings (`whichever comes first`), never multiplied.
- **Option D (Incorrect):** Explicit `max_iterations=4` remains `4` even when `max_execution_time` is `None`.

</details>

---

### 111. Question

A customer-support deployment handles a batch of `120` user queries. `50%` of the queries require `1` tool call, `35%` require `2` tool calls, and `15%` are simple greetings/out-of-scope questions answered directly with `0` tool calls. Every query requires `tool_calls + 1` total LLM calls (with zero retries).

How many total LLM calls are executed across all 120 queries? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `264`

#### Explanations:
- **1-tool queries (`50%` of `120`):** `60` queries × `(1 + 1) = 120` LLM calls.
- **2-tool queries (`35%` of `120`):** `42` queries × `(2 + 1) = 126` LLM calls.
- **0-tool queries (`15%` of `120`):** `18` queries × `(0 + 1) = 18` LLM calls.
- **Total LLM calls:** `120 + 126 + 18 = 264`.

</details>

---

### 112. Question

Synthesize the progression across Module 3 shown in the Pre-Read Course Journey Map. Select every accurate comparison across fixed RAG, `AgentExecutor` (this session), Agentic RAG, and `LangGraph`.

- [ ] **A.** Fixed RAG executes retrieval then generation in a scripted sequence, whereas `AgentExecutor` lets the LLM choose tools inside a ReAct loop.
- [ ] **B.** In the upcoming Agentic RAG session, the RAG retriever itself is wrapped as a tool that an agent can decide when to call.
- [ ] **C.** In the upcoming LangGraph session, `AgentExecutor` is used as the baseline compared against `StateGraph` orchestration with explicit nodes, conditional edges, state management, and retry handling.
- [ ] **D.** `AgentExecutor` already implements custom `StateGraph` nodes and conditional edges internally via `@tool`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** This is the core mental shift of the session ("From a pipeline you script to a loop where the LLM picks the next step").
- **Option B (Correct):** The Course Journey Map explicitly states that in Agentic RAG, the retriever becomes an agent tool.
- **Option C (Correct):** The Course Journey Map states that `AgentExecutor` is the baseline that LangGraph's `StateGraph` (nodes, conditional edges, state management, retries) is compared against.
- **Option D (Incorrect):** `StateGraph` belongs to LangGraph, not `@tool` or classic `AgentExecutor`.

</details>

---

### 113. Question

An agent runs an unsolvable loop where every LLM call produces `45` output tokens and receives an average of `900` input tokens. Compare capping at `max_iterations=4` versus leaving the default `max_iterations=15` (assuming each run stops upon reaching its iteration cap without an extra final-answer call). How many total tokens (input + output) are saved per stuck query by setting `max_iterations=4`?

- [ ] **A.** `3,780` tokens saved
- [ ] **B.** `10,395` tokens saved
- [ ] **C.** `14,175` tokens saved
- [ ] **D.** `9,900` tokens saved

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `4 × (900 + 45) = 3,780` is the total tokens consumed when capped at 4 iterations, not the savings.
- **Option B (Correct):** Each iteration consumes `900 + 45 = 945` total tokens. Reducing from 15 to 4 iterations saves `15 - 4 = 11` iterations: `11 × 945 = 10,395` total tokens saved.
- **Option C (Incorrect):** `15 × 945 = 14,175` is the unguarded 15-iteration cost, forgetting to subtract the 4-iteration cost.
- **Option D (Incorrect):** `11 × 900 = 9,900` omits the `11 × 45 = 495` output tokens.

</details>

---

### 114. Question

A 2-tool query runs under `AgentExecutor(..., max_iterations=6, handle_parsing_errors=True)`. During execution, the LLM makes `2` formatting mistakes (triggering `handle_parsing_errors=True` retries without calling any tool), then executes `2` valid tool calls (`get_order_status` and `search_faq`), and finally emits `Final Answer`.

How many total LLM calls occur during this run? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- **2 parsing-error retries:** `2` LLM calls (each outputs unparseable text and receives the parsing-error prompt back).
- **2 valid tool calls:** `2` LLM calls (each selects a valid tool and receives an `Observation`).
- **1 final synthesis:** `1` LLM call (reads all observations and outputs `Final Answer`).
- **Total LLM calls:** `2 + 2 + 1 = 5` (which stays within `max_iterations=6`).

</details>

---

### 115. Question

Synthesizing tool design across all four course files, select every defensive coding practice shown in the reference implementations.

- [ ] **A.** Using `.get(key, fallback)` on dictionaries (`ORDERS` / `ORDER_STATUS_DB`) instead of `dict[key]` to prevent `KeyError` crashes.
- [ ] **B.** Normalizing string inputs with `.strip().strip("'\"").upper()` (or `.lower()`) to handle LLM quotes, spaces, and casing variations.
- [ ] **C.** Wrapping `eval(...)` inside `try ... except Exception` and passing `{"__builtins__": {}}` in `Agentwithtools.ipynb` to block built-in function abuse and return error strings instead of crashing.
- [ ] **D.** Returning `None` from failed tool calls so `AgentExecutor` automatically skips the `Observation` step.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `Pre-Read.md` (`ORDERS.get`) and `Agentwithtools.ipynb` (`ORDER_STATUS_DB.get`) use `.get()` with fallback strings.
- **Option B (Correct):** `order_status` and `column_average` use `.strip().strip("'\"").upper()` / `.lower()` while `search_faq` uses `.lower()`.
- **Option C (Correct):** Cell 1 of `Agentwithtools.ipynb` uses `eval(expression, {"__builtins__": {}}, {})` inside `try/except` to return a string on error.
- **Option D (Incorrect):** Every tool must return an informative string on failure, never `None`.

</details>

---

### 116. Question

Using the `column_average` tool from Pre-Read Section 3e on a `sales.csv` table whose four rows have `units = [12, 8, 20, 4]`, what numerical value does `column_average.invoke(" 'UNITS' ")` compute for the average units? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `11`

#### Explanations:
- Input `" 'UNITS' "` is cleaned by `.strip().strip("'\"").lower()` to `"units"`, which is in `NUMERIC = ("units", "revenue")`.
- Sum of `units`: `12 + 8 + 20 + 4 = 44`.
- Mean: `44 / 4 = 11` (formatted by the tool string as `"Average units: 11.00"`).

</details>

---

### 117. Question

Suppose a two-tool question (`"Order ORD-1042 came damaged; can I get a refund?"`) is executed with `return_intermediate_steps=True` under two configurations: Run A (`max_iterations=1`) and Run B (`max_iterations=5`). What are `len(result["intermediate_steps"])` in Run A and Run B, respectively?

- [ ] **A.** `0` in Run A and `1` in Run B
- [ ] **B.** `1` in Run A and `2` in Run B
- [ ] **C.** `2` in Run A and `3` in Run B
- [ ] **D.** `1` in Run A and `5` in Run B

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Run A executes 1 tool step (`get_order_status`) before stopping at `max_iterations=1`.
- **Option B (Correct):** `intermediate_steps` records one tuple per executed tool call. Run A stops after 1 tool call (`len == 1`), whereas Run B executes both `get_order_status` and `search_faq` (`len == 2`) before emitting `Final Answer`.
- **Option C (Incorrect):** `Final Answer` is stored in `result["output"]`, not appended to `intermediate_steps`.
- **Option D (Incorrect):** `max_iterations=5` is a ceiling, not a fixed target; Run B stops as soon as `Final Answer` is reached after 2 tool calls.

</details>

---

### 118. Question

A ReAct prompt has a static base of `405` tokens (`380` system/tools + `25` user query). Every completed tool iteration appends `80` tokens (`thought + action + observation`) to `{agent_scratchpad}`. A developer omits `max_iterations`, so an unsolvable query hits the default `max_iterations=15` tool-step LLM calls before terminating.

How many input tokens are sent on the 15th (final) LLM call alone? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1525`

#### Explanations:
- On Call 1, `{agent_scratchpad}` is empty (`0` prior steps): `405` tokens.
- On Call `k`, there are `k - 1` completed steps in `{agent_scratchpad}`: `input_tokens(k) = 405 + (k - 1) × 80`.
- For the 15th call (`k = 15`), `14` steps are in `{agent_scratchpad}`: `405 + 14 × 80 = 405 + 1120 = 1525` tokens.

</details>

---

### 119. Question

Select every reason why pairing `temperature=0`, `handle_parsing_errors=True`, `max_iterations=5`, and `return_intermediate_steps=True` makes a ReAct agent production- and debug-ready.

- [ ] **A.** `temperature=0` removes sampling randomness so tool choices and ReAct line formatting stay repeatable.
- [ ] **B.** `handle_parsing_errors=True` prevents a single conversational LLM reply from crashing the run with `OutputParserException`.
- [ ] **C.** `max_iterations=5` caps runaway API loops at 5 steps instead of LangChain's default 15.
- [ ] **D.** `return_intermediate_steps=True` exposes `(action, observation)` tuples so you can audit that every fact in `result["output"]` came from a tool `Observation`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Step 1 & Section 3d require `temperature=0` for consistent tool choices.
- **Option B (Correct):** Step 5 & Section 3d require `handle_parsing_errors=True` to recover from formatting slips.
- **Option C (Correct):** Step 5 & Section 3d cap mini-build loops around 3–6 iterations rather than the 15-iteration default.
- **Option D (Correct):** Step 6 & Section 3d require inspecting the trace so skipped tools and hallucinations cannot go undetected.

</details>

---

### 120. Question

Continuing Question 118 (`base = 405` input tokens on Call 1, plus `80` scratchpad tokens added after each step across `15` total LLM calls in the default runaway loop), what is the cumulative sum of input tokens sent across ALL 15 LLM calls? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `14475`

#### Explanations:
The input token counts per call form an arithmetic progression of `n = 15` terms:
- First term (`a_1`): `405`
- Last term (`a_15`, from Q118): `1525`
- Sum `S_15 = n × (a_1 + a_15) / 2 = 15 × (405 + 1525) / 2 = 15 × 1930 / 2 = 15 × 965 = 14475`.

</details>

---

### 121. Question

A stuck agent query triggers repeated LLM calls at a flat rate of `0.002` USD per LLM call. Leaving `AgentExecutor` at its default `max_iterations=15` runs `15` calls (`0.030` USD), whereas setting `max_iterations=4` runs `4` calls (`0.008` USD). What percentage of the stuck-loop cost is saved by capping at `max_iterations=4`?

- [ ] **A.** `26.67%`
- [ ] **B.** `50.00%`
- [ ] **C.** `73.33%`
- [ ] **D.** `85.00%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `4 / 15 = 26.67%` is the remaining cost fraction, not the percentage saved.
- **Option B (Incorrect):** `50.00%` would correspond to `7.5` iterations.
- **Option C (Correct):** Cost saved = `0.030 - 0.008 = 0.022` USD. Percentage saved = `(0.022 / 0.030) × 100 = (11 / 15) × 100 ≈ 73.33%`.
- **Option D (Incorrect):** `85.00%` would require stopping near 2 iterations (`12.75 / 15`).

</details>

---

### 122. Question

An API provider bills `0.15` USD per `1,000,000` input tokens and `0.60` USD per `1,000,000` output tokens. Your helpdesk ReAct agent handles `1,000` runs per day, averaging `2,400` cumulative input tokens and `300` total output tokens per run.

What is the total 30-day (monthly) LLM API cost in USD? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `16.20`

#### Explanations:
- **Total monthly runs:** `1,000 runs/day × 30 days = 30,000` runs.
- **Total monthly input tokens:** `30,000 × 2,400 = 72,000,000` (`72` million).
- **Input cost:** `72 × 0.15 = 10.80` USD.
- **Total monthly output tokens:** `30,000 × 300 = 9,000,000` (`9` million).
- **Output cost:** `9 × 0.60 = 5.40` USD.
- **Total 30-day cost:** `10.80 + 5.40 = 16.20` USD.

</details>

---

### 123. Question

A teammate builds the Helpdesk Agent combining `get_order_status`, `search_faq`, and `calculate`, and reports that for `"My order ORD-1042 cost Rs 1499. What is 10% of it?"`, the agent fails or gives a wrong answer. Select every valid diagnostic check grounded in the course materials.

- [ ] **A.** Inspect `result["intermediate_steps"]` (or run with `verbose=True`) to verify whether `calculate` was actually called or skipped.
- [ ] **B.** Check whether the LLM passed `"Rs 1499 * 0.1"` or `"$1499 * 0.1"` to `calculate`, causing `eval` to return an error string because currency text is invalid Python arithmetic.
- [ ] **C.** Test `calculate.invoke("1499 * 0.1")` directly in isolation (without the LLM) to verify the Python tool itself works.
- [ ] **D.** Call `calculate("1499 * 0.1")` directly without `.invoke(...)` because `@tool` functions only fail when `.invoke()` is used.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Checking `verbose=True` / `intermediate_steps` immediately shows which tools ran and what inputs they received.
- **Option B (Correct):** Currency symbols (`$` or `Rs `) inside `eval` expressions cause `SyntaxError` unless filtered out or prevented via prompt examples and sharp tool docstrings.
- **Option C (Correct):** Pre-Read Step 2 & `Notes.md` emphasize testing tools directly via `.invoke(...)` before debugging the LLM.
- **Option D (Incorrect):** Calling `calculate(...)` directly raises `TypeError: 'StructuredTool' object is not callable`; `.invoke(...)` is mandatory.

</details>

---

### 124. Question

Select every statement that accurately links LangChain's `PromptTemplate`, `create_react_agent`, and `AgentExecutor` APIs across the course materials.

- [ ] **A.** `create_react_agent(llm, tools, prompt)` binds the LLM, the tool list, and a ReAct prompt containing `{tools}`, `{tool_names}`, `{input}`, and `{agent_scratchpad}`.
- [ ] **B.** `AgentExecutor` accepts `agent`, `tools`, `verbose`, `max_iterations`, `max_execution_time`, `handle_parsing_errors`, and `return_intermediate_steps`.
- [ ] **C.** Passing `PromptTemplate.from_template(...)` without `{tools}` or `{tool_names}` raises `ValueError` in `create_react_agent`.
- [ ] **D.** `AgentExecutor.invoke({"input": "..."})` returns a dictionary containing `"output"`, and also `"intermediate_steps"` when `return_intermediate_steps=True`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Those are the exact three arguments and four template variables used in `Pre-Read.md` Steps 4–5 and `Agentwithtools.ipynb` Cell 4.
- **Option B (Correct):** All seven parameters appear across `Pre-Read.md` Step 5, `Notes.md`, and `Agentwithtools.ipynb` Cell 9.
- **Option C (Correct):** Confirmed in `Pre-Read.md` Section 3e Defect 1.
- **Option D (Correct):** Confirmed in `Pre-Read.md` Step 6 and `Agentwithtools.ipynb` Cells 5–8.

</details>

---

### 125. Question

A production helpdesk ReAct agent runs `200` queries in a test suite: `140` single-tool queries (`2` LLM calls each), `40` two-tool queries (`3` LLM calls each), and `20` adversarial out-of-scope queries that trigger a stuck loop capped at `max_iterations=5` (`5` LLM calls each before `AgentExecutor` stops them).

How many total LLM calls occur across the entire 200-query test suite? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `500`

#### Explanations:
- **140 single-tool queries:** `140 × 2 = 280` LLM calls.
- **40 two-tool queries:** `40 × 3 = 120` LLM calls.
- **20 capped runaway queries:** `20 × 5 = 100` LLM calls.
- **Total LLM calls:** `280 + 120 + 100 = 500`.

</details>

---
