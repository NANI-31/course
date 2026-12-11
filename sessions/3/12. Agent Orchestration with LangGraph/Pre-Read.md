# Agent Orchestration with LangGraph

Academic Session 36 (Week 18, Session 18.2) · Module 3: GenAI & Agents

## 1. Course Journey Map

```mermaid
flowchart TD

    subgraph FOUNDATION[":bricks: Foundation"]
        PM1["<b>Previous Module</b><br/><b>Module 2: Classical ML</b><br/><i>scikit-learn · imblearn · joblib</i><br/>━━━━━━━━━━━━━━━━<br/>• ML workflow, splits and cross-validation<br/>• Linear and logistic regression, regularization, metrics<br/>• Decision trees, random forests, KMeans<br/>• Leakage-free pipelines and explainability"]

        CM["<b>Current Module Until Previous Session</b><br/><b>Module 3: GenAI and Agents</b><br/><i>OpenRouter · Pydantic · LangChain · ChromaDB · FAISS · RAGAS</i><br/>━━━━━━━━━━━━━━━━<br/>• LLM calls, prompting, structured outputs, LangChain chains<br/>• Embeddings, RAG, ReAct agents, agentic RAG, guardrails"]

        PM1 -->|"Predict to Generate"| CM
    end

    subgraph NOW[":zap: Live Session"]
        CS["<b>🎯 Current Session</b><br/><b>Agent Orchestration with LangGraph</b><br/>━━━━━━━━━━━━━━━━━━━━<br/>• StateGraph: nodes, edges and shared state<br/>• Conditional edges and retry handling<br/>• LangGraph vs AgentExecutor: when to use each<br/><i>Mental Shift → Stop hoping the LLM picks the right path; draw the path yourself</i>"]
    end

    CM -->|"Loop to Graph"| CS

    subgraph VALUE["💡 Why This Matters"]
        CV["<b>Course Value</b><br/>━━━━━━━━━━<br/>Closing session of the course: your tools, retriever,<br/>RAGAS checks and guardrails from Sessions 17.2 and 18.1<br/>become steps in one controlled multi-step flow"]

        RV["<b>Real-Life Value</b><br/>━━━━━━━━━━<br/>A customer-facing agent needs a capped retry,<br/>a human-handoff branch and a flow<br/>your team can read, test and debug"]
    end

    CS -->|"Course Path"| CV
    CS -->|"Real-Life Use"| RV

    %% Color definitions
    classDef prevMod fill:#EAF4FB,stroke:#5DADE2,color:#1A252F,stroke-width:2px
    classDef currentMod fill:#EAF9F1,stroke:#58D68D,color:#1A252F,stroke-width:2px
    classDef currentSession fill:#FEF9E7,stroke:#F4D03F,color:#1A252F,stroke-width:4px,font-weight:bold
    classDef valueBox fill:#FDFEFE,stroke:#A569BD,color:#1A252F,stroke-width:2px

    class PM1 prevMod
    class CM currentMod
    class CS currentSession
    class CV,RV valueBox

    %% Section styling
    style FOUNDATION fill:#FFFFFF,stroke:#AAAA33,stroke-width:1px
    style NOW fill:#FFFFFF,stroke:#AAAA33,stroke-width:1px
    style VALUE fill:#FFFFFF,stroke:#AAAA33,stroke-width:1px

    %% Connection styling
    linkStyle 0,1,2,3 stroke:#333333,stroke-width:3.5px
```

## 2. What You'll Learn

In this pre-read, you will learn to:

- **Design** a multi-step agent workflow as a LangGraph `StateGraph` with named nodes and explicit transitions.
- **Define** a shared state and write nodes that read it and return only the keys they changed.
- **Implement** conditional edges that branch the flow based on what is in the state.
- **Build** a retry loop that is guaranteed to stop, using a counter in the state and an exit branch.
- **Justify** when a task needs LangGraph and when LangChain's `AgentExecutor` is enough.

## 3. Detailed Explanation

### 3a. The Agent That Would Not Stop

Meera's team ships the FAQ Helpdesk agent they built in Session 17.2. It is a ReAct agent inside an `AgentExecutor`, with one tool: a retriever over the company's policy documents. In testing it answers refund questions well.

On day two a customer asks, "Can I get a refund on a gift card I bought with reward points?" The policy documents say nothing about reward points. The agent searches the documents and finds nothing useful. So it searches again with slightly different words. And again. Fifteen tool calls later it hits `max_iterations` and the customer sees: _Agent stopped due to iteration limit or time limit._

Meera opens the logs expecting a bug. There is none. Every single step was a reasonable thing for the LLM to try. The team had simply never told the agent what should happen when a search comes back empty: how many retries are allowed, and where to go after the last one. The LLM was deciding the route on every step, and nobody had given it a route.

Meera writes one line on the whiteboard:

_"The agent wasn't wrong. It was lost, because we never drew it a map."_

> **Agent orchestration** is the practice of explicitly defining the steps an agent may take, the order and conditions under which it moves between them, and the data it carries from step to step, instead of leaving the whole control flow to the LLM.

> **LangGraph** is a library for building that map in code as a `StateGraph`: **nodes** are the steps (Python functions), **edges** are the allowed moves between steps, and a shared **state** is the data every node can read and update.

Why this matters:

- **Predictability:** The same situation follows the same path every time, because the path is written in your code and not re-decided by the LLM on each run.
- **Controlled failure:** A retry happens a fixed number of times and then exits to a fallback you chose, such as a handoff to a human.
- **Debuggability:** When something goes wrong you can name the node it happened in and the edge that led there, instead of reading a long trace of LLM thoughts.
- **Reuse of what you built:** Your retriever, tools, RAGAS checks and guardrails from Sessions 17.1 to 18.1 become nodes. You are arranging them, not rewriting them.

### 3b. Common Problems in a LangGraph Flow

Almost every broken graph fails in one of four areas: the choice of tool, the state, the wiring, or the routing.

| #   | Area    | Problem                | One example                                | What you see                 |
| --- | ------- | ---------------------- | ------------------------------------------ | ---------------------------- |
| 1   | Choice  | Wrong tool for the job | One-step FAQ lookup built as a graph       | More code, no benefit        |
| 2   | State   | Missing start value    | `invoke()` without `"attempts": 0`         | `KeyError: 'attempts'`       |
| 3   | State   | Lost update            | Node edits state in place, returns nothing | Next node sees the old value |
| 4   | State   | Misspelt key           | Node returns `{"drfat": ...}`              | Update dropped, no error     |
| 5   | State   | Overwritten list       | Two nodes each return `{"log": [...]}`     | Only the last entry survives |
| 6   | Wiring  | Unknown node name      | `add_edge("generate", "checker")`          | `ValueError` at `compile()`  |
| 7   | Wiring  | Dead-end node          | `"check"` has no outgoing edge             | Run stops early, no error    |
| 8   | Routing | Unmapped route         | Router returns `"give_up"`, map lacks it   | `KeyError: 'give_up'`        |
| 9   | Routing | Endless retry          | Retry edge with no attempt counter         | `GraphRecursionError`        |

> **Watch out:** Problems 3, 4, 5 and 7 raise **no error at all**. The graph runs, returns a result, and the result is wrong. A graph that finishes without an error is not a graph that works. You have to check the final state against what you expected.

### 3c. Step-by-Step Method (In Order)

> **Analogy — Railway Network:** Building a graph is like laying out a railway line. **Nodes** are stations where work happens. **Edges** are the tracks, and a train can only go where track has been laid. A **conditional edge** is a junction with a signal that reads the train's paperwork and switches it left or right. The **state** is that paperwork: one folder that travels with the train and gets stamped at each station. `compile()` is the safety inspection before the line opens.

The running example is Meera's helpdesk flow: retrieve policy text, generate an answer, check the answer against the policy, then finish, retry, or hand off to a human.

#### Step 1 — Decide: AgentExecutor or LangGraph?

A graph is extra code, so first confirm the task needs one. If you cannot name a branch, a loop or a required order of steps, you probably do not need LangGraph.

```text
Before:  "It's an agent task, so I'll use the newest tool."
After:   "Retrieve must come before generate, the answer must be checked,
          and a failed check retries at most 3 times  ->  LangGraph."
```

How to do it:

| Question                   | AgentExecutor                     | LangGraph                     |
| -------------------------- | --------------------------------- | ----------------------------- |
| Who decides the next step? | The LLM, every step               | Your edges and routers        |
| How is the flow described? | A prompt plus a tool list         | Nodes and edges in code       |
| How do retries stop?       | `max_iterations` (one global cap) | Your counter, per loop        |
| Where does data live?      | Scratchpad of thoughts            | A typed state you define      |
| Best for                   | Open-ended tool use, quick builds | Fixed steps, branches, checks |

```text

Choose LangGraph if you answer YES to any of these:
  1. Must some steps always happen, in a fixed order?
  2. Does the flow branch on a result (pass / fail, found / not found)?
  3. Does any step need a retry with its own limit and its own fallback?

All NO  ->  AgentExecutor (Session 17.2) is enough.
```

#### Step 2 — Define the state

The state is the only way nodes share information, so decide its keys before writing any node. Every value a later step needs must have a key here.

```text
Before:  question, context, draft, attempts   (loose variables scattered across cells)
After:   HelpdeskState                         (one typed dictionary that every node receives)
```

How to do it:

```python
# Google Colab (run in a cell)
!pip install -U langgraph
```

```bash
# Local machine (run in a terminal, inside your virtual environment)
pip install -U langgraph
```

```python
from typing import TypedDict

class HelpdeskState(TypedDict):
    question: str     # set once, when the graph is invoked
    context: str      # written by the retrieve node
    draft: str        # written by the generate node
    grounded: bool    # written by the check node
    attempts: int     # counts how many times generate has run
```

> **Watch out:** By default, a returned value **replaces** what the key held before. That is right for `draft`, but wrong for a key meant to collect items, such as a list of log messages: each node would wipe out the previous node's entry. To make a key accumulate, declare it as `Annotated[list, operator.add]` (with `from typing import Annotated` and `import operator`).

#### Step 3 — Write each node as a function

A node is a plain Python function: it receives the current state and returns a dictionary holding only the keys it changed. LangGraph merges that dictionary into the state for you.

```text
Before:  def generate(state):
             state["draft"] = "..."            # edits in place, returns nothing -> update is lost

After:   def generate(state):
             return {"draft": "..."}           # returns the change -> LangGraph merges it
```

How to do it:

```python
def retrieve(state: HelpdeskState) -> dict:
    # In class: call your ChromaDB retriever from Session 16.3 here
    return {"context": "Refunds are processed within 7 working days."}

def generate(state: HelpdeskState) -> dict:
    # In class: call your LLM with state["question"] and state["context"]
    answer = "Refunds take 7 working days."
    return {"draft": answer, "attempts": state["attempts"] + 1}

def check(state: HelpdeskState) -> dict:
    # In class: an LLM or RAGAS-style faithfulness check from Session 18.1
    return {"grounded": "7 working days" in state["draft"]}

def fallback(state: HelpdeskState) -> dict:
    return {"draft": "I could not confirm this. Connecting you to a human agent."}
```

> **Watch out:** A key that is misspelt in the returned dictionary (`"drfat"` instead of `"draft"`) is not reported. The update is simply dropped. Copy key names from the state class instead of typing them from memory.

#### Step 4 — Register nodes and wire the fixed edges

Functions are not part of the graph until you register them with `add_node`, and nothing runs until an edge leads to it. `START` and `END` are LangGraph's built-in entry and exit points.

```text
Before:  retrieve   generate   check   fallback        (four unconnected functions)

After:   START --> retrieve --> generate --> check
                                             fallback --> END
```

How to do it:

```python
from langgraph.graph import StateGraph, START, END

builder = StateGraph(HelpdeskState)

builder.add_node("retrieve", retrieve)    # (name, function)
builder.add_node("generate", generate)
builder.add_node("check", check)
builder.add_node("fallback", fallback)

builder.add_edge(START, "retrieve")       # (from, to)
builder.add_edge("retrieve", "generate")
builder.add_edge("generate", "check")
builder.add_edge("fallback", END)
```

> **Watch out:** Edges refer to nodes by their **name string**, not by the function. `add_edge("generate", "checker")` fails at `compile()` with `ValueError: Found edge ending at unknown node`. A node with no outgoing edge is worse: it raises nothing, and the run quietly ends there.

#### Step 5 — Add a conditional edge for the branch

A fixed edge always goes to the same place. When the next step depends on a result, you need a conditional edge: a small **router** function reads the state and returns a label, and a **path map** turns that label into the next node.

```text
Before:  check --> ?                      (the flow has no way to react to the result)

After:   check --["done"]----> END
         check --["give_up"]-> fallback --> END
```

How to do it:

```python
def route_after_check(state: HelpdeskState) -> str:
    if state["grounded"]:
        return "done"
    return "give_up"

builder.add_conditional_edges(
    "check",                 # the node the branch leaves from
    route_after_check,       # the router: state in, label out
    {"done": END, "give_up": "fallback"},   # the path map: label -> next node
)
```

> **Watch out:** A router only **chooses**; it must not try to change the state, because its return value is read as a label and not as an update. And every label it can return must be a key in the path map, or the run fails with a `KeyError` on that label.

#### Step 6 — Add retry handling that is guaranteed to stop

A retry is just a conditional edge that points backwards. That makes a loop, and a loop needs two things or it never ends: a counter stored in the state, and a branch that leaves the loop when the counter reaches its cap.

```text
Before:  check --["retry"]--> generate --> check --["retry"]--> generate ...   (no way out)

After:   check --["done"]-----> END
         check --["retry"]----> generate        (only while attempts < 3)
         check --["give_up"]--> fallback --> END
```

How to do it (this replaces the router and the `add_conditional_edges` call from Step 5):

```python
MAX_ATTEMPTS = 3

def route_after_check(state: HelpdeskState) -> str:
    if state["grounded"]:
        return "done"
    if state["attempts"] >= MAX_ATTEMPTS:
        return "give_up"
    return "retry"

builder.add_conditional_edges(
    "check",
    route_after_check,
    {"done": END, "retry": "generate", "give_up": "fallback"},
)
```

The counter itself is incremented inside the node that is being retried. You already did this in Step 3: `generate` returns `"attempts": state["attempts"] + 1`.

> **Watch out:** LangGraph has a built-in `recursion_limit` that stops a runaway graph with a `GraphRecursionError`. Treat it as an emergency brake and not as your retry logic: it crashes the run instead of reaching your fallback, and its default value differs between LangGraph versions (25 in older releases, far higher in recent ones).

#### Step 7 — Compile, run, and look at the graph

`compile()` checks the wiring and turns the builder into something you can run. Then run it once per path you designed, and compare the final state with what you predicted.

```text
Before:  builder                 (a description of the graph; it cannot run)
After:   app = builder.compile() (a runnable graph with .invoke())
```

How to do it:

```python
app = builder.compile()

result = app.invoke(
    {"question": "How long do refunds take?", "attempts": 0},   # the starting state
    config={"recursion_limit": 20},                              # emergency brake
)

print(result["draft"])       # the final answer
print(result["attempts"])    # how many times generate ran

# See the graph you actually built (paste the output into any Mermaid viewer)
print(app.get_graph().draw_mermaid())
```

> **Watch out:** Give every key that a node **reads** a starting value in `invoke()`. Here `generate` reads `state["attempts"]`, so leaving out `"attempts": 0` fails on the first run with `KeyError: 'attempts'`.

### 3d. End-State Standard

A graph is finished when all eight lines below are a yes. "It ran once without an error" is not on the list.

| #   | A LangGraph flow is DONE when...                           | Check (yes / no)                   |
| --- | ---------------------------------------------------------- | ---------------------------------- |
| 1   | LangGraph is justified in one sentence                     | Branch, loop or fixed order named? |
| 2   | Every state key is declared in one TypedDict               | No key invented inside a node?     |
| 3   | Every node returns a dict of only the keys it changed      | No in-place edits, no bare return? |
| 4   | Every node is reachable from START                         | Incoming edge in the drawn graph?  |
| 5   | Every path ends at END on purpose                          | No node without an outgoing edge?  |
| 6   | Every router return value is a key in its path map         | Each branch has a mapped target?   |
| 7   | Every loop has a counter in state and an exit branch       | Cap is a named constant?           |
| 8   | Three runs pass: happy, retry-then-pass, retries exhausted | Each ends where you predicted?     |

> **Analogy — Electrical Inspection:** An electrician does not sign off a house because the lights came on once. Every wire must end at a terminal (no dead ends), every switch must lead to something (no unmapped routes), and every circuit must have a breaker that trips before the wiring overheats (a retry cap that fires before the recursion limit does). The inspection is done with the fault deliberately switched on, which is why line 8 makes you run the failing paths and not only the happy one.

### 3e. Worked Example — Before/After

A finance team wants a flow that pulls the vendor and amount out of an invoice (the structured-output task from Session 14.3), validates the result, retries the extraction if validation fails, and sends the invoice to manual review after 2 failed attempts.

**Before (broken)**

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class InvoiceState(TypedDict):
    text: str
    fields: dict
    valid: bool
    attempts: int
    status: str

def extract(state):
    # LLM extraction would go here
    state["fields"] = {"vendor": "Asha Traders", "amount": "12,500"}

def validate(state):
    amount = state["fields"].get("amount")
    return {"vaild": isinstance(amount, float)}

def save(state):
    return {"status": "saved"}

def manual_review(state):
    return {"status": "sent to manual review"}

def route(state):
    if state["valid"]:
        return "ok"
    return "retry"

builder = StateGraph(InvoiceState)
builder.add_node("extract", extract)
builder.add_node("validate", validate)
builder.add_node("save", save)
builder.add_node("manual_review", manual_review)

builder.add_edge(START, "extract")
builder.add_edge("extract", "validator")
builder.add_conditional_edges("validate", route, {"ok": "save", "retry": "extract"})
builder.add_edge("save", END)

app = builder.compile()
app.invoke({"text": "messy invoice"})
```

**Problems Found**

1. **Unknown node name (3b #6, Step 4).** The edge points to `"validator"`, but the node is registered as `"validate"`. `compile()` stops with `ValueError: Found edge ending at unknown node`.
2. **Lost update (3b #3, Step 3).** `extract` edits `state` in place and returns nothing, so `fields` never reaches the state. `validate` then fails with `KeyError: 'fields'`.
3. **Misspelt key (3b #4, Step 3).** `validate` returns `"vaild"`. The update is dropped without any message, and `route` fails with `KeyError: 'valid'`.
4. **Endless retry (3b #9, Step 6).** `route` can only return `"ok"` or `"retry"`, and nothing ever increments `attempts`. An invoice that never validates loops until `GraphRecursionError`.
5. **Unreachable node (3d line 4).** `manual_review` is registered but no edge leads to it and none leaves it. `compile()` does not complain about this. The handoff the finance team asked for can never happen.
6. **Missing start value (3b #2, Step 7).** `invoke()` passes only `text`. Once the counter is added, `attempts` needs a starting value of 0.

Notice the order: each fix only reveals the next error, and problems 4 and 5 would never have shown up on a clean invoice.

**After (fixed)**

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

MAX_ATTEMPTS = 2

class InvoiceState(TypedDict):
    text: str
    fields: dict
    valid: bool
    attempts: int
    status: str

# Stand-in for the LLM: what it "returns" on attempt 1, attempt 2, ...
FAKE_LLM = {
    "clean invoice":   [{"vendor": "Asha Traders", "amount": 12500.0}],
    "messy invoice":   [{"vendor": "Asha Traders", "amount": "12,500"},
                        {"vendor": "Asha Traders", "amount": 12500.0}],
    "unreadable scan": [{"vendor": "Asha Traders", "amount": "N/A"}],
}

def extract(state: InvoiceState) -> dict:
    outputs = FAKE_LLM[state["text"]]
    fields = outputs[min(state["attempts"], len(outputs) - 1)]
    return {"fields": fields, "attempts": state["attempts"] + 1}    # fixes 2 and 4

def validate(state: InvoiceState) -> dict:
    amount = state["fields"].get("amount")
    return {"valid": isinstance(amount, float)}                       # fixes 3

def save(state: InvoiceState) -> dict:
    return {"status": "saved"}

def manual_review(state: InvoiceState) -> dict:
    return {"status": "sent to manual review"}

def route_after_validate(state: InvoiceState) -> str:
    if state["valid"]:
        return "ok"
    if state["attempts"] >= MAX_ATTEMPTS:                             # fixes 4
        return "give_up"
    return "retry"

builder = StateGraph(InvoiceState)
builder.add_node("extract", extract)
builder.add_node("validate", validate)
builder.add_node("save", save)
builder.add_node("manual_review", manual_review)

builder.add_edge(START, "extract")
builder.add_edge("extract", "validate")                               # fixes 1
builder.add_conditional_edges(
    "validate",
    route_after_validate,
    {"ok": "save", "retry": "extract", "give_up": "manual_review"},   # fixes 5
)
builder.add_edge("save", END)
builder.add_edge("manual_review", END)                                # fixes 5

app = builder.compile()

for text in ["clean invoice", "messy invoice", "unreadable scan"]:
    result = app.invoke({"text": text, "attempts": 0},                # fixes 6
                        config={"recursion_limit": 20})
    print(f"{text:16} -> {result['status']:22} attempts={result['attempts']}")
```

```text
clean invoice    -> saved                  attempts=1
messy invoice    -> saved                  attempts=2
unreadable scan  -> sent to manual review  attempts=2
```

The fixed graph meets the 3d standard: one typed state, every node returns only what it changed, every node is reachable and leads to `END`, every route is mapped, the loop is capped at 2, and all three paths (happy, retry-then-pass, retries exhausted) end where predicted.

## 4. Practice Exercises

### Exercise 1: Pattern Recognition — Spot The Problem

Each snippet below shows exactly one problem from the 3b table. For each, write the problem number and whether it raises an error or fails silently.

```python
# A
def summarise(state):
    state["summary"] = "Customer wants a refund."

# B
def route(state):
    return "escalate" if state["angry"] else "ok"

builder.add_conditional_edges("classify", route, {"ok": END, "retry": "classify"})

# C
builder.add_node("reviewer", review_draft)
builder.add_edge("draft", "review")

# D
def route(state):
    return "pass" if state["score"] >= 0.8 else "redo"

builder.add_conditional_edges("grade", route, {"pass": END, "redo": "draft"})
```

### Exercise 2: Spot The Error — What Will Break

Read the graph below without running it, then answer the three questions.

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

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

1. Does `compile()` succeed? Why or why not?
2. What is the first error raised by `invoke()`, and which line causes it?
3. Suppose you fix that first error. What is the next error, and how many times has `write_question` run when it appears?

### Exercise 3: Real-Life Application — Apply It

A food-delivery app wants a support assistant for "an item is missing from my order" complaints. The rules from the operations team are:

- Look up the order. If the lookup fails, try again, but at most 2 times. After that, ask the customer to re-enter the order ID and stop.
- If the order is found and is under ₹500 and less than 24 hours old, issue the refund automatically.
- Otherwise, hand the case to a human agent.

On paper (no code needed), produce:

1. The state: every key and its type.
2. The nodes: a name and one line on what each does.
3. The edges: fixed edges, plus each router's labels and its path map.
4. The retry cap and the node where the counter is incremented.
5. One sentence explaining why this needs LangGraph and not an `AgentExecutor`.

### Exercise 4: Concept Detective — Explain the Surprising Result

Rohan adds a `log` key so that each node can record what it did. He expects three entries at the end.

```python
class S(TypedDict):
    log: list

builder = StateGraph(S)
builder.add_node("a", lambda state: {"log": ["retrieved"]})
builder.add_node("b", lambda state: {"log": ["generated"]})
builder.add_node("c", lambda state: {"log": ["checked"]})
builder.add_edge(START, "a")
builder.add_edge("a", "b")
builder.add_edge("b", "c")
builder.add_edge("c", END)

print(builder.compile().invoke({"log": []}))
```

```text
Expected:  {'log': ['retrieved', 'generated', 'checked']}
Actual:    {'log': ['checked']}
```

No error was raised and all three nodes ran. Explain what happened to the first two entries, and write the one-line change to the state class that produces the expected output.

### Exercise 5: Planning Ahead — Build a Checklist

Write your own 5-point pre-run checklist for any LangGraph flow, to be used just before you call `invoke()`. It must follow these rules:

- Exactly 5 points, one each for: the tool choice, the state, the wiring, the routing, and the retry.
- Every point is a yes/no question.
- Every point can be answered by reading the code, without running it.
- The whole checklist takes under 2 minutes to complete.

Then test it: run your checklist against the broken graph in 3e and note which of the six problems it catches and which it misses.
