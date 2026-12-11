# Building an AI Agent with LangChain

## 1. Course Journey Map

```mermaid
flowchart TD

    subgraph FOUNDATION["🧱 Foundation"]
        PM1["**Previous Module**<br/>**Module 2: Classical ML**<br/>scikit-learn · imblearn · joblib<br/>━━━━━━━━━━━━━━━━<br/>• Framed ML problems and split data<br/>• Built leakage-free preprocessing pipelines<br/>• Trained regression, classification, tree and ensemble models<br/>• Tuned, compared and explained models"]

        CM["**Current Module Until Previous Session**<br/>**Module 3: GenAI & Agents**<br/>OpenRouter · Pydantic · LangChain · ChromaDB · FAISS<br/>━━━━━━━━━━━━━━━━<br/>• LLM fundamentals and raw OpenRouter calls<br/>• Prompt engineering and Pydantic structured outputs<br/>• LangChain chains, output parsers, multi-step workflows<br/>• Embeddings, chunking, vector stores and retrieval<br/>• End-to-end RAG pipeline with grounded answers"]

        PM1 -->|"Predict to Generate"| CM
    end

    subgraph NOW["⚡ Live Session"]
        CS["**Current Session**<br/>**Building an AI Agent with LangChain**<br/>━━━━━━━━━━━━━━━━━━━━<br/>• Define custom tools the LLM can call<br/>• Run the ReAct loop with AgentExecutor<br/>• Control runs with max_iterations and handle_parsing_errors<br/>• Mini-build: CSV Analyst or FAQ Helpdesk agent<br/><i>Mental Shift → From a pipeline you script to a loop where the LLM picks the next step</i>"]
    end

    CM -->|"Chains to Agents"| CS

    subgraph FUTURE["🚀 What's Next"]
        UM1["**Upcoming Session (Module 3)**<br/>**Agentic RAG, Evaluation & Guardrails**<br/>LangChain · ChromaDB · RAGAS<br/>━━━━━━━━━━━━━━━━<br/>• Retriever wrapped as an agent tool<br/>• RAGAS: correctness, context recall, faithfulness<br/>• Guardrails, privacy and responsible AI"]

        UM2["**Upcoming Session (Module 3)**<br/>**Agent Orchestration with LangGraph**<br/>LangGraph<br/>━━━━━━━━━━━━━━━━<br/>• StateGraph with nodes and conditional edges<br/>• State management and retry handling<br/>• LangGraph vs AgentExecutor: when to use each"]

        UM1 -->|"Loop to Graph"| UM2
    end

    CS -->|"Next Modules"| UM1

    subgraph VALUE["💡 Why This Matters"]
        CV["**Course Value**<br/>━━━━━━━━━━<br/>Tools and AgentExecutor are the base for Agentic RAG,<br/>where the retriever becomes a tool, and the baseline<br/>that LangGraph orchestration is compared against"]

        RV["**Real-Life Value**<br/>━━━━━━━━━━<br/>Helpdesk and analytics assistants must look things up<br/>and compute, not just write text: check a policy,<br/>query a sales sheet, then answer from the result"]
    end

    CS -->|"Course Path"| CV
    CS -->|"Real-Life Use"| RV

    classDef prevMod fill:#eaf4fb,stroke:#5dade2,stroke-width:2px,color:#1a252f
    classDef currentMod fill:#eaf9f1,stroke:#58d68d,stroke-width:2px,color:#1a252f
    classDef currentSession fill:#fef9e7,stroke:#f4d03f,stroke-width:4px,color:#1a252f
    classDef futureMod fill:#fef5e7,stroke:#f0b27a,stroke-width:2px,color:#1a252f
    classDef valueBox fill:#fdfeff,stroke:#a569bd,stroke-width:2px,color:#1a252f

    class PM1 prevMod
    class CM currentMod
    class CS currentSession
    class UM1,UM2 futureMod
    class CV,RV valueBox
```

Module 3 is the last module in the curriculum, so the What's Next lane shows its two remaining sessions instead of later modules.

## 2. What You'll Learn

In this pre-read, you will learn to:

- **Distinguish** an agent from a chain, and decide which one a task needs.
- **Define** custom tools with clear names, typed inputs and descriptions the LLM can choose from.
- **Assemble** a ReAct agent and run it through `AgentExecutor`.
- **Trace** the Thought → Action → Observation loop to see why the agent picked each tool.
- **Control** execution with `max_iterations` and `handle_parsing_errors` so a run always ends safely.

## 3. Detailed Explanation

### 3a. The Bot That Knew Everything and Did Nothing

Meera runs customer support for a small online store. Last month her team launched a RAG chatbot, built exactly like the pipeline from the previous session. It answers policy questions from the FAQ document, and it does that well.

On Monday a customer types: "My order ORD-1042 came three days ago and the box is damaged. Can I still get a refund?"

The bot replies with the refund policy paragraph, word for word. The customer asks again, this time in capital letters. The bot returns the same paragraph. It cannot check when ORD-1042 was delivered, so it cannot say yes or no. The customer leaves and Meera gets the escalation.

Reading the transcript that evening, she writes one line in her notes:

_"The bot knew the policy by heart. It just couldn't look anything up."_

> **An AI agent** is a program in which an LLM, given a goal, repeatedly chooses a tool to call, reads the tool's result, and decides the next step until it can give a final answer.

> **ReAct** is the prompting pattern most text agents use: the LLM writes a Thought (reasoning), an Action (which tool, with what input), then reads an Observation (the tool's result), and repeats.

Why this matters:

- **Answers often need live data.** A policy document cannot tell you when one order was delivered. A tool that queries the order system can.
- **The path is not known in advance.** A chain runs the same steps for every question. An agent picks steps per question: one lookup for some, three for others, none for a greeting.
- **Freedom needs limits.** A loop that chooses its own steps can also repeat itself or call the wrong tool. You set the stop conditions, and LangChain's `AgentExecutor` enforces them.

### 3b. Common Problems in Agent Builds

Almost every broken agent you will meet in this course fails in one of eight ways.

| Problem               | What you see                             | Example                                                     |
| --------------------- | ---------------------------------------- | ----------------------------------------------------------- |
| 1. Vague tool         | Agent picks the wrong tool, or no tool   | Description says only:                                      |
| description           | at all                                   | Useful for orders                                           |
| 2. Overlapping tools  | Agent flip-flops between two tools that  | `search_faq` and `search_policy` both say: finds store      |
|                       | sound alike                              | information                                                 |
| 3. Wrong input format | Tool returns an error or an empty result | Action Input:                                               |
|                       |                                          | `order_id='ORD-1042'` when the tool expects `ORD-1042`      |
| 4. Parsing error      | Run stops with `OutputParserException`   | LLM writes a friendly paragraph instead of Action / Action  |
|                       |                                          | Input lines                                                 |
| 5. Runaway loop       | Same Action repeats until the iteration  | `get_order_status` called 15 times with the same wrong id   |
|                       | limit                                    |                                                             |
| 6. Hallucinated tool  | Observation says the tool is not valid   | Action: `lookup_customer`, which is not in the tool list    |
| 7. Skipped tool       | Confident answer with zero tool calls    | Agent states a delivery date it never looked up             |
| 8. Tool crash         | Python exception ends the whole run      | `KeyError` inside the tool when the order id does not exist |

> **Watch out:** The LLM never sees your Python code. It sees only each tool's name and description. Problems 1, 2, 3 and 7 are usually description problems, so fix the wording before you touch the logic.

### 3c. Step-by-Step Method (In Order)

> **Analogy — The New Intern at the Help Desk:** You hire a bright intern (the LLM). You hand over labelled tools: the order system and the policy binder. You teach a routine for thinking aloud before acting (ReAct). A supervisor carries out each request and watches the clock (AgentExecutor). And you set one rule: at most five lookups per ticket, then report back.

The running example is the FAQ Helpdesk agent Meera needed. The code below uses the classic `AgentExecutor` API named in the curriculum.

#### Step 1 — Set up a predictable LLM

An agent's output is parsed line by line, so the model must behave the same way each run. Set `temperature=0`.

```
BEFORE  temperature=0.7  →  same question, different tool on different runs
AFTER   temperature=0    →  same question, same tool, a trace you can debug
```

How to do it:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(
    model="PASTE_THE_OPENROUTER_MODEL_ID_USED_IN_CLASS",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0,
)
```

#### Step 2 — Write each tool as a plain function and test it alone

A tool is ordinary Python. If the function is wrong, no prompt will rescue the agent. Make it return a string in every case, including failure, so the agent can read the problem and react.

```
BEFORE  ORDERS[order_id]            →  KeyError, the whole run crashes
AFTER   ORDERS.get(order_id) + msg  →  "No order found...", the agent tells the customer
```

How to do it:

```python
ORDERS = {
    "ORD-1042": {"status": "Delivered", "days_ago": 3, "amount": 1499},
    "ORD-2077": {"status": "In transit", "days_ago": None, "amount": 899},
}

FAQ = {
    "refund": "Refunds are allowed within 7 days of delivery for damaged or unopened items.",
    "shipping": "Standard shipping takes 3 to 5 business days.",
    "cancel": "Orders can be cancelled any time before they are shipped.",
}

def order_status(order_id: str) -> str:
    order_id = order_id.strip().strip("'\"").upper()
    order = ORDERS.get(order_id)
    if order is None:
        return f"No order found with id {order_id}. Ask the customer to recheck it."
    if order["status"] == "Delivered":
        return f"Order {order_id}: Delivered {order['days_ago']} days ago. Amount: Rs {order['amount']}."
    return f"Order {order_id}: {order['status']}. Amount: Rs {order['amount']}."

def faq_lookup(question: str) -> str:
    q = question.lower()
    hits = [text for key, text in FAQ.items() if key in q]
    return " ".join(hits) if hits else "No FAQ entry matches this question."

# Test before any LLM is involved
print(order_status("ORD-1042"))
print(order_status("ORD-9999"))
print(faq_lookup("What is the refund rule?"))
```

#### Step 3 — Wrap the functions as tools with sharp descriptions

The name and description are the only things the LLM reads when choosing. A good description states what the tool does, when to use it, and the exact input format.

```
BEFORE  "Gets order info."
AFTER   "Look up the live status of ONE order. Input: the order id only,
         for example ORD-1042. Use for any question about where an order
         is or when it was delivered."
```

How to do it:

```python
# Option A: the @tool decorator (the docstring becomes the description)
from langchain_core.tools import tool

@tool
def get_order_status(order_id: str) -> str:
    """Look up the live status of ONE order. Input: the order id only,
    for example ORD-1042. Use for any question about where an order is
    or when it was delivered."""
    return order_status(order_id)
```

```python
# Option B: the Tool class (name and description passed explicitly)
from langchain_core.tools import Tool

search_faq = Tool(
    name="search_faq",
    func=faq_lookup,
    description=(
        "Search store policies on refunds, shipping and cancellation. "
        "Input: one keyword or a short question, for example refund. "
        "Use for any policy question. Do not use for a specific order."
    ),
)

tools = [get_order_status, search_faq]
```

> **Watch out:** A text ReAct agent passes each tool exactly one string. Keep every tool to a single string input, and clean it inside the function. Models often send `"ORD-1042"` with the quotes still attached.

#### Step 4 — Write the ReAct prompt

The prompt teaches the Thought / Action / Observation routine. The output parser depends on these exact labels.

```
BEFORE  LLM replies: "Sure! Let me check that order for you..."   (cannot be parsed)
AFTER   LLM replies: "Action: get_order_status" + "Action Input: ORD-1042"
```

How to do it:

```python
from langchain_core.prompts import PromptTemplate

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

Three placeholders are compulsory: `{tools}`, `{tool_names}` and `{agent_scratchpad}`. The scratchpad is where LangChain pastes all earlier Thoughts, Actions and Observations on each turn of the loop.

#### Step 5 — Create the agent and wrap it in AgentExecutor with limits

The agent only decides. `AgentExecutor` runs the loop: it calls the LLM, runs the chosen tool, feeds back the Observation, and stops the run.

```
BEFORE  AgentExecutor(agent=agent, tools=tools)
        →  up to 15 loops by default, crashes on the first badly formatted reply
AFTER   AgentExecutor(..., max_iterations=5, handle_parsing_errors=True)
        →  stops after 5 loops, sends format errors back to the LLM to retry
```

How to do it:

```python
# langchain 0.x (0.2 / 0.3)
from langchain.agents import AgentExecutor, create_react_agent
```

```python
# langchain 1.x: the classic agents live in a separate package
# pip install langchain-classic
from langchain_classic.agents import AgentExecutor, create_react_agent
```

```python
agent = create_react_agent(llm, tools, REACT_PROMPT)

executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,                    # print the Thought / Action trace
    max_iterations=5,                # hard stop on loops
    handle_parsing_errors=True,      # recover from badly formatted replies
    return_intermediate_steps=True,  # keep the steps for inspection
)
```

Older tutorials build the same thing in one call with `initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, ...)`. It is deprecated, but you should recognise it. It accepts the same `max_iterations` and `handle_parsing_errors` arguments.

> **Watch out:** `max_iterations` is a ceiling, not a target. Set it too low and a valid two-tool question ends with "Agent stopped due to iteration limit or time limit." Count the tool calls your hardest test question needs, then add one or two.

#### Step 6 — Run it and read the trace

A correct final answer is not enough. Read the trace to confirm the agent reached it by calling the right tools.

```
BEFORE  you check only result["output"]         →  a guessed answer looks fine
AFTER   you check result["intermediate_steps"]  →  every fact maps to an Observation
```

How to do it:

```python
result = executor.invoke({
    "input": "My order ORD-1042 came damaged. Can I still get a refund?"
})

print(result["output"])

for action, observation in result["intermediate_steps"]:
    print(action.tool, "|", action.tool_input, "→", observation)
```

What a healthy trace looks like:

```
Thought: I need to know when this order was delivered.
Action: get_order_status
Action Input: ORD-1042
Observation: Order ORD-1042: Delivered 3 days ago. Amount: Rs 1499.
Thought: Now I need the refund rule.
Action: search_faq
Action Input: refund
Observation: Refunds are allowed within 7 days of delivery for damaged or unopened items.
Thought: I now know the final answer
Final Answer: Yes. ORD-1042 was delivered 3 days ago, which is inside the
7-day refund window for damaged items.
```

The agent chose two tools, in a sensible order, without being told the order. That is the tool selection logic this session is about.

### 3d. End-State Standard

An agent is finished when it meets all six rows below, not when it answers one question correctly.

| Area     | Done means                                                                 |
| -------- | -------------------------------------------------------------------------- |
| Tools    | Each tool has a unique name, one string input, and a description that says |
|          | what it does, when to use it and the input format. It returns a string     |
|          | even when it fails.                                                        |
| Prompt   | Contains `{tools}`, `{tool_names}`, `{input}` and                          |
|          | `{agent_scratchpad}`, and shows the Thought / Action / Action              |
|          | Input / Observation / Final Answer format.                                 |
| LLM      | `temperature=0`, so the same question gives the same tool choice.          |
| Executor | `max_iterations` is set explicitly (3 to 6 for a mini-build) and           |
|          | `handle_parsing_errors=True`.                                              |
| Trace    | `verbose=True` during development. Every fact in the Final Answer          |
|          | appears in an Observation.                                                 |
| Tests    | Passes 4 questions: one-tool, two-tool, out-of-scope, and bad              |
|          | input (for example a wrong order id).                                      |

> **Analogy — The Circuit Breaker:** An electrician does not call house wiring finished when the lights turn on. It is finished when a deliberate fault trips the breaker. In the same way, your agent is finished when you have given it a question it cannot solve and watched it stop cleanly.

### 3e. Worked Example — Before/After

The second mini-build option is a CSV Analyst. The file `sales.csv` has four columns: `region`, `product`, `units`, `revenue`.

**Before (broken)**

```python
import pandas as pd
df = pd.read_csv("sales.csv")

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
    "Answer the question about the sales data.

Question: {input}
{agent_scratchpad}"
)

agent = create_react_agent(llm, [tool1, tool2], prompt)
executor = AgentExecutor(agent=agent, tools=[tool1, tool2])

executor.invoke({"input": "Which region earns the most, and what is the average units sold?"})
```

**Problems Found**

1. The prompt has no `{tools}` or `{tool_names}`, so `create_react_agent` raises a `ValueError` before anything runs (Step 4).
2. `tool1` and `tool2` have meaningless names and identical descriptions. The LLM cannot tell them apart (3b Problems 1 and 2, Step 3).
3. `tool2` puts the raw Action Input straight into `df[x]`. An input like `average units` or `'units'` raises `KeyError` and ends the run (3b Problems 3 and 8, Step 2).
4. `temperature=0.9` makes tool choice change between runs (Step 1).
5. No `max_iterations`, so a confused agent may loop 15 times. No `handle_parsing_errors`, so one badly formatted reply crashes the run (3b Problems 4 and 5, Step 5).
6. No `verbose` and no intermediate steps, so a skipped tool would go unnoticed (3b Problem 7, Step 6).

**After (fixed)**

```python
import pandas as pd
df = pd.read_csv("sales.csv")
NUMERIC = ("units", "revenue")

@tool
def revenue_by_region(query: str) -> str:
    """Total revenue for every region, highest first. Input: the word all.
    Use for any question that compares or ranks regions."""
    totals = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
    return "; ".join(f"{region}: {value:,.0f}" for region, value in totals.items())

@tool
def column_average(column: str) -> str:
    """Average of ONE numeric column. Input: the column name only,
    either units or revenue. Use for any question about an average."""
    column = column.strip().strip("'\"").lower()
    if column not in NUMERIC:
        return f"'{column}' is not a numeric column. Valid inputs: units, revenue."
    return f"Average {column}: {df[column].mean():,.2f}"

tools = [revenue_by_region, column_average]

llm = ChatOpenAI(model=MODEL_ID, base_url=BASE_URL, api_key=API_KEY, temperature=0)

agent = create_react_agent(llm, tools, REACT_PROMPT)   # the prompt from Step 4

executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=4,
    handle_parsing_errors=True,
    return_intermediate_steps=True,
)

result = executor.invoke(
    {"input": "Which region earns the most, and what is the average units sold?"}
)
```

Reuse the Step 4 prompt, changing only its first line to describe a sales data analyst.

The fixed agent calls `revenue_by_region`, then `column_average`, and answers from the two Observations. It meets every row of the 3d standard once the four test questions pass.

## 4. Practice Exercises

### Exercise 1: Pattern Recognition — Spot The Problem

A helpdesk agent has these three tools. A customer asks: "How long does delivery usually take?"

```
Tool A   name: get_order_status
         description: Look up ONE order by its id, for example ORD-1042.

Tool B   name: search_faq
         description: Finds information about the store.

Tool C   name: search_policy
         description: Finds information about the store.
```

Which tools will the agent struggle to choose between, and which row of the 3b table does this match? Rewrite the two weak descriptions so the choice becomes obvious.

### Exercise 2: Spot The Error — What Will Break

Read the code without running it.

```python
prompt = PromptTemplate.from_template("""Answer using these tools:
{tools}
Tool names: {tool_names}
Question: {input}""")

agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, max_iterations=1)

executor.invoke({"input": "Is ORD-2077 delivered, and what is the shipping time?"})
```

Which line fails first, and why? After you fix that line, what goes wrong next for this particular question? Name one more setting that is missing.

### Exercise 3: Real-Life Application — Apply It

Pick a place you know well: a college library, a hostel mess, or a coaching centre front desk. Design a two-tool agent for it.

- For each tool, write the name, the single string input, and a description covering what, when and input format.
- Write one user question that needs both tools.
- Choose a `max_iterations` value and justify it in one sentence.

### Exercise 4: Concept Detective — Explain the Surprising Result

A teammate runs the helpdesk agent from Section 3c with this question: "Where is my order ORD-2077?"

The agent answers: "Your order ORD-2077 was delivered yesterday." The `ORDERS` data says ORD-2077 is in transit. When your teammate prints `result["intermediate_steps"]`, it is an empty list.

How did a confident answer appear with no tool call? Which row of the 3b table is this? Suggest two changes, one to the prompt and one to a tool description, that make this less likely.

### Exercise 5: Planning Ahead — Build a Checklist

Write a 5-point checklist you will run before showing any agent to someone else. Each point must be a yes/no question, and the whole list must take under 2 minutes. Use the 3d standard as your source. The first point is done for you.

- [ ] Is `max_iterations` set explicitly in `AgentExecutor`?
- [ ] Point 2:
- [ ] Point 3:
- [ ] Point 4:
- [ ] Point 5:
