# Agent orchestration with LangGraph

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Explain how state, nodes and edges let LangGraph control an agent's workflow
- Build a state schema with `TypedDict` and a two-node "hello world" graph
- Route requests to different nodes with conditional edges and a routing function
- Add a retry loop and a give-up node that handle invalid model output

## 2. Detailed Explanation

### Where the ReAct agent falls short

A LangChain agent built on the **ReAct framework** runs a loop of three steps. In **Thought**, the model reasons about what to do next. In **Action**, it calls a tool or takes a step. In **Observation**, it reads the result of that action.

The agent makes its own decisions and runs its own control loop. A safety limit, such as a maximum of three or four iterations, stops it from looping forever. The loop repeats until the final observation becomes the final answer.

That freedom leaves two gaps:

- **No explicit structure.** Real workflows need a clear start, a clear end where the goal is achieved, and a defined path in between.
- **No state.** The agent keeps no record of what changed between step 1 and step 2. It has no initial, intermediate or final state to base decisions on.

**LangGraph** is an orchestration library that fills both gaps. With LangGraph orchestration, the developer defines the flow, not the model.

### Watching state change: a support ticket

Here is what "recording state" looks like in practice. A ticket-classifier agent gets a new ticket. Its state is a blank structure with five fields: ticket, customer email, category, response and ticket status.

| Stage                | What gets filled in                           | Still blank                       |
| -------------------- | --------------------------------------------- | --------------------------------- |
| Initial state        | Ticket text, customer email                   | Category, response, ticket status |
| Classifier stage     | Category set to "billing"                     | Response, ticket status           |
| Response stage       | Response such as "We acknowledge your ticket" | Ticket status                     |
| Status stage (final) | Ticket status set to "opened"                 | Nothing                           |

Every change is recorded, so you can always tell which stage produced which value. That visibility is what makes the agent more valuable.

A workflow can also have more than one path. Picture a classifier node, a create-ticket node and a status-check node. A brand-new complaint goes from the start to the classifier, which assigns a category. A customer who already complained and quotes a ticket number skips classification and goes straight to status check. Some jumps are simply not allowed. The start cannot leap to a later node when no path connects them.

### The three building blocks: state, nodes and edges

Every LangGraph workflow is made from three pieces:

- **State** is a shared structure with fixed fields. Nodes read it and update it as the workflow runs. In code it is a dictionary-like object.
- **Nodes** are workers. A node performs an action, such as assigning a category, and returns updates to the state.
- **Edges** are the guiding paths between two nodes. An edge decides which node runs next. A **conditional edge** picks the next node based on a condition in the state.

Two everyday pictures make this concrete.

**Bank or government office counters.** You visit an SBI branch with a file. Reception sends you to counter 1, where the file is marked. Counter 1 sends you to counter 4, then counter 6, and counter 8 finishes the work. The file is the state, each counter is a node, and each "go to the next counter" instruction is an edge. You can't walk from reception straight to counter 4 unless a path exists.

**A school notebook label.** The sticker has fixed fields for name, class, section and subject, just like a state object. A parent writes the name and class. A teacher writes the subject. A class friend fills in another field, and the principal writes the section. Each person is a node that updates only what they know. Edges connect people, such as parent to teacher, and some connections don't exist.

```mermaid
flowchart LR
    reception["Reception (start)"] --> counter1["Counter 1: mark the file"]
    counter1 --> counter4["Counter 4: add information"]
    counter4 --> counter6["Counter 6: update the file"]
    counter6 --> counter8["Counter 8: work finished (end)"]

    classDef startEnd fill:#D1FAE5,stroke:#059669,color:#065F46,stroke-width:2px
    classDef process fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A,stroke-width:2px

    class reception,counter8 startEnd
    class counter1,counter4,counter6 process
```

### Defining the state with TypedDict

You define the state as a class that inherits from `TypedDict`. If you know Pydantic, `TypedDict` plays the role of `BaseModel`, and `Optional` plays the role of an optional `Field`.

```python
from typing import TypedDict, Optional

class SupportState(TypedDict):
    request_text: str
    category: Optional[str]
    response: Optional[str]
    attempts: int
```

Here `request_text` is a required string, `category` and `response` are optional strings, and `attempts` is a compulsory integer.

The initial state is an instance of `SupportState`. This one holds a complaint about a double charge:

```python
initial_state = SupportState(
    request_text="I was charged twice for my CloudNest subscription this month.",
    category=None,
    response=None,
    attempts=0,
)
print(type(initial_state))
```

The category is unknown, there's no response yet, and no attempts have been made. Printing the type shows `<class 'dict'>`, because a `TypedDict` instance is a plain dict at runtime.

### The classifier node

The model is reached through LangChain's OpenAI integration, pointed at OpenRouter with an OpenRouter API key. This setup connects to a live API, so read it rather than run it.

```python
# read-only: connects to a live model API with your own key
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model=MODEL_NAME,
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL,
)
```

A **node** is just a function. Its input is the state, of type `SupportState`, and its output is a dictionary of updates.

```python
def classify_request(state: SupportState) -> dict:
    prompt = (
        "Classify this customer request into exactly one category: "
        "Refund, Technical, General. Reply with only the category word.

"
        f"Request: {state['request_text']}"
    )
    category = llm.invoke(prompt).content.strip()
    return {"category": category}
```

The function sends the prompt through `llm.invoke`, reads the category word and returns `{"category": category}`. Only the returned key gets updated. For the double-charge request, the category becomes "Refund", while `response` and `attempts` stay as they were.

**Watch out for:** calling `classify_request` an edge. It is a worker node because it does work, assigning the category. Edges only describe the path from one node to the next.

### Your first graph: a "hello world" workflow

The smallest useful graph uses `StateGraph` and `END` from `langgraph.graph`. `END` is mandatory, because every flow needs a defined end just as it needs a start.

```python
from langgraph.graph import StateGraph, END

def respond_general(state: SupportState) -> dict:
    return {"response": "Thanks for reaching out. A general support agent will follow up."}

builder = StateGraph(SupportState)
builder.add_node("classify", classify_request)
builder.add_node("respond", respond_general)

builder.set_entry_point("classify")
builder.add_edge("classify", "respond")
builder.add_edge("respond", END)

graph = builder.compile()
```

The build follows five steps:

1. Create a `StateGraph` that takes `SupportState` as its state schema.
2. Add two nodes, `classify` and `respond`.
3. Set the entry point to `classify`.
4. Add an edge from `classify` to `respond`, and from `respond` to `END`.
5. Compile the graph, then invoke it with the initial state.

Running the graph calls the model, so read this step rather than run it:

```python
# read-only: invoking the graph calls the live model
result = graph.invoke(initial_state)
print(result)
```

After the run, the category is "Refund" and the response is the general "Thanks for reaching out" message. Attempts stays 0. You can invoke the same graph with other requests, such as "API authentication key expired".

This orchestration has no branching, and that's its weakness. Every customer gets the same generic reply, even one who wants a refund.

### Designing flows with conditional paths

Before writing more code, it helps to sketch a fuller ticket workflow:

1. The start node passes the request to the classifier.
2. A conditional decision sends a billing issue to the billing node and a technical issue to the technical node.
3. Either path then reaches a create-ticket node.
4. After the ticket is created, a conditional edge checks the ticket priority.
5. If it's urgent, the flow goes straight to the technical department with the ticket number for an urgent fix.
6. If it isn't urgent, the flow reaches the end. The customer gets the ticket number and is told it will be resolved within 24 hours.

If the technical department later asks for more information, the flow doesn't create a new ticket. It goes directly to the update step.

The LLM still makes decisions inside nodes. The orchestration, meaning how work moves from step to step, stays under your control. Designing it feels like a product manager's job: draw every possible path and node, review it, then refine it.

### Conditional routing by category

Now let's replace the single generic reply. First, define three response nodes. Each one only returns a response, though real nodes could do more complex work.

```python
def respond_refund(state: SupportState) -> dict:
    return {"response": "Refund request received. Our billing team will respond within 24 hours."}

def respond_technical(state: SupportState) -> dict:
    return {"response": "Technical issue received."}

def respond_general_v2(state: SupportState) -> dict:
    return {"response": "General inquiry received."}
```

Next comes a **routing function**. It reads the category from the state and returns the name of the next node.

```python
def route_by_category(state: SupportState) -> str:
    category = (state.get("category") or "").lower()
    if category == "refund":
        return "respond_refund"
    elif category == "technical":
        return "respond_technical"
    else:
        return "respond_general"

print(route_by_category({**initial_state, "category": "Refund"}))
```

With the category set to "Refund", this prints `respond_refund`. Now wire everything with `add_conditional_edges`:

```python
branching_builder = StateGraph(SupportState)
branching_builder.add_node("classify", classify_request)
branching_builder.add_node("respond_refund", respond_refund)
branching_builder.add_node("respond_technical", respond_technical)
branching_builder.add_node("respond_general", respond_general_v2)
branching_builder.set_entry_point("classify")
branching_builder.add_conditional_edges("classify", route_by_category, {
    "respond_refund": "respond_refund",
    "respond_technical": "respond_technical",
    "respond_general": "respond_general",
})
for name in ["respond_refund", "respond_technical", "respond_general"]:
    branching_builder.add_edge(name, END)
branching_graph = branching_builder.compile()
```

The three edges out of `classify` are conditional edges. The three edges into `END` are normal edges made with `add_edge`. When you invoke `branching_graph` with the double-charge request, `respond_refund` runs and returns the refund message. The billing team will respond within 24 hours.

So who decides the route? The LLM decides the classification. It does **not** decide which node runs next. The routing function `route_by_category`, attached to the conditional edge, makes that choice. In LangGraph, the LLM mostly performs actions inside nodes, while edges hold the workflow logic. A ReAct agent is different, because there the LLM decides thought, action and observation itself.

**Watch out for:** saying "the LLM picks the next node." Many people get this wrong. In LangGraph, code on the edge picks it.

### Retry loop with a give-up node

The classifier prompt asks for exactly one of three categories, but an LLM can still **hallucinate**, inventing a category outside the valid set. Imagine an email saying the customer was charged twice and their internet connection is down. The model might answer "Refund" once and "Technical" another time. It might even invent "Both", and no node exists for that.

Instead of leaving this to luck, send the request back for another try. A second attempt can fix a mistake, much like chain-of-thought prompting lets a model work through a small maths problem and correct itself. Another option is a Pydantic model whose field is restricted to a `Literal` of the allowed values.

Start with a state that tracks attempts and a classifier that counts each cycle:

```python
class RetryableState(TypedDict):
    request_text: str
    category: Optional[str]
    response: Optional[str]
    attempts: int

VALID_CATEGORIES = {"refund", "technical", "general"}

def classify_with_tracking(state: RetryableState) -> dict:
    prompt = (
        "Classify this customer request into exactly one category: "
        "Refund, Technical, General. Reply with only the category word.

"
        f"Request: {state['request_text']}"
    )
    category = llm.invoke(prompt).content.strip().lower()
    return {"category": category, "attempts": state["attempts"] + 1}
```

Then add a give-up node and the routing logic:

```python
def give_up(state: RetryableState) -> dict:
    return {"response": "Unable to classify this request automatically after 3 attempts."}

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

print(route_after_classification({**initial_state, "category": "both", "attempts": 1}))
print(route_after_classification({**initial_state, "category": "both", "attempts": 3}))
```

The two test calls print `retry` and then `give_up`. The rules are:

- Invalid category and fewer than 3 attempts → "retry".
- Invalid category and 3 attempts reached → "give_up".
- Valid category → the matching response node.

![Animated graph where classify returns the invalid category both three times, retries twice, then routes to give_up and END while the state panel updates attempts](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/note-images/176119/retry-loop.gif)

_Watch `attempts` in the state panel. While the category stays invalid, attempts 1 and 2 route back to `classify`, and at 3 attempts the flow goes to `give_up`, which sets the response before reaching `END`._

Finally, build the complete flow. The "retry" route points back to `classify`, which forms the loop.

```python
retry_builder = StateGraph(RetryableState)
retry_builder.add_node("classify", classify_with_tracking)
retry_builder.add_node("respond_refund", respond_refund)
retry_builder.add_node("respond_technical", respond_technical)
retry_builder.add_node("respond_general", respond_general_v2)
retry_builder.add_node("give_up", give_up)
retry_builder.set_entry_point("classify")
retry_builder.add_conditional_edges("classify", route_after_classification, {
    "retry": "classify", "give_up": "give_up",
    "respond_refund": "respond_refund",
    "respond_technical": "respond_technical",
    "respond_general": "respond_general",
})
for node in ["respond_refund", "respond_technical", "respond_general", "give_up"]:
    retry_builder.add_edge(node, END)
retry_graph = retry_builder.compile()
```

```mermaid
flowchart TD
    startNode[Start] --> classifyNode[classify]

    classifyNode -->|"retry: invalid, attempts below 3"| classifyNode

    classifyNode -->|"give_up: invalid, 3 attempts"| giveUpNode[give_up]
    classifyNode -->|refund| refundNode[respond_refund]
    classifyNode -->|technical| techNode[respond_technical]
    classifyNode -->|general| generalNode[respond_general]

    giveUpNode --> endNode[END]
    refundNode --> endNode
    techNode --> endNode
    generalNode --> endNode

    classDef startEnd fill:#D1FAE5,stroke:#059669,color:#065F46,stroke-width:2px
    classDef classify fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A,stroke-width:2px
    classDef error fill:#FEE2E2,stroke:#DC2626,color:#991B1B,stroke-width:2px
    classDef refund fill:#FEF3C7,stroke:#D97706,color:#92400E,stroke-width:2px
    classDef technical fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95,stroke-width:2px
    classDef general fill:#CFFAFE,stroke:#0891B2,color:#164E63,stroke-width:2px

    class startNode,endNode startEnd
    class classifyNode classify
    class giveUpNode error
    class refundNode refund
    class techNode technical
    class generalNode general
```

The graph has five nodes. The loop repeats until the category is valid or attempts reach 3, and every response node plus `give_up` ends at `END`.

Two design questions come up often. If a ticket email mentions a name, email or customer ID, you can extract those and store them as extra state fields. Creating sub-nodes inside the technical or general node is not recommended, though. A retry loop around a node is fine, but nesting one node inside another is not.

### LangChain versus LangGraph

| Aspect                    | LangChain agent                                            | LangGraph workflow                                 |
| ------------------------- | ---------------------------------------------------------- | -------------------------------------------------- |
| Control flow              | ReAct loop of thought, action and observation              | Explicit graph of nodes and edges                  |
| Who decides the next step | The LLM                                                    | Routing functions on the edges                     |
| State                     | Not tracked between steps                                  | Shared state updated by each node                  |
| Best fit                  | Simpler tasks, such as an agent that solves maths problems | Complex decision flows, such as a ticket analyzer  |
| Debugging                 | Hard to trace an error inside the loop                     | Easy to inspect which node ran and what it changed |

The `END` node is compulsory in LangGraph. When the flow reaches it, the agent knows its work is done and returns the final output. Without it, execution stops only through limits such as maximum iterations. LangGraph also supports an attempts-based limit that you decide, like the retry count above.

You reach for LangGraph orchestration because an LLM's internal working isn't visible. When the decision logic must be controlled, LangGraph gives you that control and makes the workflow traceable. One way to picture it: the LLM is the hero of a film, and LangGraph is the hero's best friend who keeps the story on track.

### LangSmith and deployment

**LangSmith** is a tool for debugging, testing, evaluating and deploying LLM applications. It shines at evaluation and benchmarking, which matter most to model builders such as OpenAI.

Deploying an agent is a separate process that needs DevOps or MLOps knowledge. A typical path looks like this:

- Build a Docker image of the application.
- Use Kubernetes and Jenkins for orchestration and automation.
- Deploy on a cloud such as Amazon, using ECS (Elastic Container Service) or the lighter Fargate.

Deployment usually isn't one person's job. A machine learning engineer or an MLOps engineer typically handles it.

## 3. Key Takeaways

- A ReAct agent runs its own loop with no explicit structure and no recorded state. LangGraph orchestration adds both.
- State holds fixed fields, nodes do work and return state updates, and edges decide which node runs next.
- Build a graph by adding nodes, setting the entry point, adding edges to `END`, then compiling and invoking it.
- With conditional edges, the LLM classifies inside a node while a routing function on the edge picks the next node.
- A retry edge back to the classifier plus a `give_up` node keeps hallucinated categories from breaking the flow.

**Rule of thumb:** if the task is simple, a LangChain agent is enough. If the decision flow is complex and must be traceable, reach for LangGraph
