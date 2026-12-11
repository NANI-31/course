# Building an AI agent with LangChain

## 1. What You'll Learn in This Section

In this lesson, you'll learn to:

- Explain how a ReAct agent's thought, action, observation loop differs from a fixed RAG pipeline
- Build LangChain tools from plain Python functions with the `@tool` decorator and clear docstrings
- Assemble and run a ReAct agent with `create_react_agent` and `AgentExecutor`
- Protect an agent from runaway loops with `max_iterations` and `max_execution_time`

## 2. Detailed Explanation

### From a fixed pipeline to a decision-based loop

Let's start with something you already know. In **Retrieval-Augmented Generation (RAG)**, a query goes to a retriever, which returns related documents. Those documents and the original query then go to an LLM, which writes the answer.

That's a **fixed pipeline**. Retrieval, then generation, in the same order every single time.

Now picture a chat assistant such as ChatGPT getting two very different questions:

- "Who won the cricket match between India and New Zealand?"
- "Will it rain today?" A good reply might be "there is a 20% chance of rain."

A fixed RAG pipeline can't handle both. The cricket answer needs live data from a source like a Cricbuzz API. The rain answer needs weather information. A stock question would need something like the Yahoo Finance API.

So the assistant has to decide, on its own, which API fits which question. That is the big shift in this lesson. An agent runs a **decision-based loop**, which means it picks the next best action at every step instead of following a script.

### The ReAct framework and its loop

**ReAct** stands for **Reason + Act**. It's a prompting style from prompt engineering, related to chain-of-thought prompting. The model thinks about what to do, acts on that decision, then looks at what happened.

Here are the three stages of the **ReAct loop**:

1. **Thought:** the model decides which tool to call.
2. **Action:** the agent calls that tool with arguments.
3. **Observation:** the agent receives the tool's result and analyzes it.

If the observation holds the final answer, the agent returns it. If not, it goes back to the thought stage and tries again.

```mermaid
flowchart TD
    A[User question] --> B[Thought: Which tool should I call?]
    B --> C[Action: Call the tool with arguments]
    C --> D[Observation: Read the tool result]
    D --> E{Is this the final answer?}
    E -->|No| B
    E -->|Yes| F[Return the final answer]
```

Notice the loop has no built-in exit other than finding an answer. Keep that in mind, because it comes back later as a real cost problem.

### Tools give an agent its abilities

An agent can only decide between options it actually has. Those options are **tools**. In LangChain, a tool is nothing more than a simple Python function, and each function is one tool.

Say you give an agent addition, subtraction and multiplication tools. Then you ask: "X has 2 chocolates and Y has 4 chocolates. How many do both have?" The LLM decides to call the addition tool, passes the arguments 2 and 4, and the tool returns the result.

Any extra capability your agent needs gets added the same way, through another tool.

### The `@tool` decorator and the `calculate` tool

LangChain turns a Python function into a tool with the `@tool` decorator. Here's the first tool. It takes an arithmetic expression as a string and resolves it with Python's built-in `eval`. If evaluation fails, it returns an error message instead of crashing.

```python
from langchain_core.tools import tool

@tool
def calculate(expression: str) -> str:
    """Evaluates a basic arithmetic expression. Example: '15 * 0.2'"""
    try:
        result = eval(expression)
        return str(result)
    except Exception:
        return "Error evaluating expression"
```

Once the decorator runs, `calculate` is no longer a plain Python function. It becomes a LangChain object called a **structured tool**. Calling it the normal way fails:

```text
calculate("10 + 20")
TypeError: 'StructuredTool' object is not callable
```

A LangChain object must be **invoked** instead. The tool also carries a name and a description, and the description comes straight from the docstring:

```python
print(calculate.name)         # calculate
print(calculate.description)  # the docstring text
print(calculate.invoke("15 * 0.2"))
```

The `invoke` call passes the expression string, and the tool does the arithmetic. Grasping this difference between a Python function and a LangChain tool is your first important step.

**Watch out for:** treating a decorated tool like a regular function. If you see `'StructuredTool' object is not callable`, switch to `.invoke(...)`.

### Why the docstring decides which tool gets picked

A **docstring** is the explanation written inside a function that says what the function does. For an agent, it's one of the most important parts of the code.

Imagine an agent with three similar-looking tools: `calculate`, `operate` and `manipulate`. All of them work on some kind of expression. The agent has no built-in way to tell them apart. It decides based on each tool's docstring.

Without a clear docstring, the LLM can only guess from the function name. Tool selection then becomes a guessing game. A clear, unambiguous docstring tells the model exactly when to use the tool. A single function can also describe several actions or steps in its docstring.

### How decorators work in Python

A **decorator** is a function whose job is to wrap a different function and change how it behaves.

A normal function like `f(x, y)` has a simple default: you call it with values and it returns an output. The `@tool` decorator overrides that default. The wrapped `calculate` can no longer be called directly and must be called as `calculate.invoke(expression)`.

A couple of rules are worth knowing:

- A decorator must be defined before you use it. Writing an undefined name like `@any` above a function raises an error, because nothing called `any` has been defined as a decorator.
- `@tool` works because you import it from `langchain_core.tools`.
- You can write custom decorators too, for example one that makes a function operate on a Pydantic class.

Here's a fun way to picture it. `@tool` is like a magic wand from Harry Potter. Wave it over an ordinary function and the function gains new powers, becoming a LangChain object.

Decorators belong to a small family of advanced Python concepts that explain how Python works behind the scenes:

| Concept                 | What it is                                                              |
| ----------------------- | ----------------------------------------------------------------------- |
| Decorators              | Functions that alter the behaviour of another function                  |
| Generators              | A kind of function that behaves very differently from a normal function |
| Iterators and iterables | The idea behind how Python loops over collections                       |

### The `search_faq` tool

**FAQ** means frequently asked questions: the common, repeated ones like "when will my order arrive?" The second tool searches a small company FAQ database stored as a dictionary.

```python
FAQ_DATABASE = {
    "refund policy": "Refunds are available within 30 days of purchase with a valid receipt.",
    "shipping time": "Standard shipping takes 5-7 business days.",
    "warranty": "All products include a 1-year limited warranty.",
}

@tool
def search_faq(query: str) -> str:
    """Search the company FAQ database for a topic like refund policy,
    shipping time, or warranty. Use this for any question about company
    policies. Returns the matching FAQ answer or a not-found message."""
    query = query.lower()
    for topic, answer in FAQ_DATABASE.items():
        if topic in query:
            return answer
    return "No matching FAQ entry found for that topic."
```

Walk through it line by line:

- The query is lowercased first, since users may type in upper case or proper case.
- The loop checks each topic and answer in the database.
- If a topic appears in the query, the matching answer comes back. Otherwise you get the not-found message.

Try it out:

```python
print(search_faq.invoke("What is your refund policy?"))
# Refunds are available within 30 days of purchase with a valid receipt.
```

**Watch out for:** mistaking this output for an AI-generated reply. It's fetched, not generated. No LLM is called here. The tool just finds the matching key and returns the stored text exactly as written.

### Setting up the LLM in Colab

The agent runs in a Google Colab notebook against the **GPT-4o mini** model through the OpenAI API. The notebook installs `langchain-openai`.

A quick note on versions. LangChain has moved to version 2, but this agent code uses the legacy (version 1) approach. The older agent functions caused import errors, so the fix was to upgrade `langchain-core` to the latest version and install `langchain-classic`. The agent imports then come from the classic package. Newer LangChain versions use a slightly different function instead of `create_react_agent`.

The API key lives in Colab's secrets and is read with `userdata`, not with `os.environ`. This snippet needs a Colab secret and an OpenAI key, so read it rather than run it:

```python
# read-only: needs Google Colab secrets and an OpenAI API key
from langchain_classic.agents import create_react_agent, AgentExecutor
from google.colab import userdata
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", api_key=userdata.get("OPENAI_API_KEY"))
```

### Building the ReAct agent

Creating an agent takes just three ingredients:

1. A large language model (`llm`).
2. The tools the agent can call (`tools`).
3. A prompt that tells the agent how to work (`react_prompt`).

The prompt here is a public ReAct prompt pulled from the **hub**. The hub is like a repository that stores reusable prompts, models and other assets. This block depends on the model above and a network pull, so it's for reading:

```python
# read-only: depends on the live llm and a hub download
tools = [calculate, search_faq]
react_prompt = hub.pull("hwchase17/react")

agent = create_react_agent(llm=llm, tools=tools, prompt=react_prompt)
```

In `llm=llm`, the left side is the argument name and the right side is the value. The value reads `llm` only because the model variable was named `llm`. Had it been named `llm_a`, you'd write `llm=llm_a`. The same goes for `tools=tools` and `prompt=react_prompt`.

A few extra points:

- You could write your own ReAct prompt with a chat prompt template, and that's perfectly fine. Pulling one from the hub just shows you what a ReAct prompt looks like.
- Pulling a public prompt carries some risk. In the legacy setup, the direct `hub.pull` call failed. The working fix fetched the prompt string with a hub client, then deserialized it with `loads` into a proper LangChain prompt template. That deserialization step was the missing piece.
- LangChain offers more than one way to build an agent. `create_agent` is one. `create_react_agent` is the choice when the agent should follow the ReAct framework.

So how is an agent different from a chain? A **chain** is a fixed sequence: prompt, then LLM, then output parser, invoked with `model.invoke` or `chain.invoke`. An agent receives tools and a ReAct prompt through `create_react_agent`, then decides its own steps inside the ReAct loop.

### Running the agent with `AgentExecutor`

You don't run the agent directly. You wrap it in an **`AgentExecutor`**, which drives the loop. This calls the live model, so read it rather than run it:

```python
# read-only: calls the OpenAI model through the agent
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

response = agent_executor.invoke({"input": "What is your refund policy?"})
print(response["output"])
```

With `verbose=True`, the executor prints every step: each thought, the chosen tool, the input passed and the observation. It's similar to ChatGPT showing "analyzing" or "calling a function" while it works. With `verbose=False`, the agent runs silently and prints only the final output.

For the refund question, the verbose trace looks like this:

| Step         | Content                                                                  |
| ------------ | ------------------------------------------------------------------------ |
| Thought      | "I need to find information about the company's refund policy."          |
| Action       | Call `search_faq` with the input "refund policy"                         |
| Observation  | "Refunds are available within 30 days of purchase with a valid receipt." |
| Thought      | "I now know the final answer."                                           |
| Final answer | "Refunds are available within 30 days of purchase with a valid receipt." |

Here's the exciting part. Nobody told the agent to use `search_faq` instead of `calculate`. It picked the right tool on its own.

Because this code uses LangChain version 1 packages, the output fills up with **deprecation warnings**. A deprecation warning means a package is outdated and will be removed, so code should migrate to the newer version. To keep the output readable, filter them out:

```python
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
```

### Multi-step and out-of-scope queries

Now give the agent two tasks at once: "My order was $150. What's 20% of that as a refund, and what is your refund policy?"

The loop handles it piece by piece:

1. **Thought:** it needs to calculate the amount and also find the refund policy.
2. **Action:** call `calculate` with `150 * 0.2`.
3. **Observation:** `30`. Not the final answer yet, so the loop continues.
4. **Thought:** it still needs the refund policy.
5. **Action:** call `search_faq` with "refund policy".
6. **Observation:** "Refunds are available within 30 days of purchase with a valid receipt."
7. **Thought:** it now has both pieces.
8. **Final answer:** 20% of the 150-dollar order is 30 dollars, and refunds are available within 30 days of purchase with a valid receipt.

![Animation of the ReAct loop stepping through the two-part refund query, highlighting each stage while the verbose trace fills in](https://s13n-curr-images-bucket.s3.ap-south-1.amazonaws.com/note-images/176151/react-loop-trace.gif)

_Notice that the first observation is not the final answer, so the loop goes back to the thought stage and calls `search_faq` before it can return both pieces together._

You can check both tool calls yourself without any LLM:

```python
print(calculate.invoke("150 * 0.2"))
print(search_faq.invoke("refund policy"))
```

This prints `30.0` and then the refund policy text.

**Watch out for:** the dollar sign. On one run, the agent didn't finish the calculation because the expression reached `eval` with a `$` that can't be evaluated. You have two fixes:

- Update the `calculate` tool so it ignores the dollar symbol.
- Improve the prompt with one-shot or few-shot examples that include dollar amounts and show how to calculate them. Few-shot examples tend to work better.

Also expect some variation between runs. The LLM acts as the brain of the agent and has some creativity, so it won't make the exact same decision every time. The model's **temperature** setting controls this. Running the same query two or three times may also succeed.

What about a question the tools can't answer? An agent can only use the tools it has, and only if they fit the question. Ask "What is your pet adoption policy?" and the agent finds no matching FAQ entry. It replies that it couldn't find specific information about a pet adoption policy. That's exactly the right behaviour.

### The safe agent executor

Remember that the ReAct loop only stops when it finds an answer? That makes it dangerous. If the agent can't resolve a step, it may keep looping. Every LLM call runs on OpenAI's servers and uses GPU time, so an infinite loop can produce a very large bill.

A **safe agent executor** caps the loop. This one also calls the live model, so read it:

```python
# read-only: calls the OpenAI model through the agent
safe_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=4,
    max_execution_time=30,
)
```

The run stops at 4 iterations or 30 seconds, whichever comes first. The agent then reports "Agent stopped due to iteration limit or time limit."

If you don't set these arguments, defaults apply. The `AgentExecutor` source code shows `max_iterations` defaults to 15 and `max_execution_time` defaults to `None`. Reading a class's source code is how you find any function's default argument values.

### Practice: a help-desk agent

Ready to try it yourself? Build a third tool, `check_order_status`, and add it to `calculate` and `search_faq` in a `helpdesk_tools` list. Then:

1. Write `check_order_status` as a decorated tool with a clear docstring.
2. Create the agent with `create_react_agent`, passing `tools=helpdesk_tools`.
3. Wrap it in an `AgentExecutor` with `max_iterations` and `max_execution_time` set.
4. Invoke it with an input and watch how the loop runs and how the output prints.

As you work, lean on debugging. Python, machine learning, generative AI and LangChain together hold far too many frameworks to memorise. Understanding what an error means and why it happened is the skill that carries you.

A simple ReAct agent needs only an LLM, tools and a prompt. Things get complex when an agent must talk to external tools or APIs and you have to design the whole architecture.

## 3. Key Takeaways

- RAG is a fixed pipeline, while an agent runs a decision-based ReAct loop of thought, action and observation.
- A tool is a Python function turned into a LangChain structured tool by `@tool`, and you call it with `.invoke(...)`.
- Docstrings tell the LLM which tool fits which question, so write them clearly.
- `create_react_agent` combines an LLM, tools and a ReAct prompt, and `AgentExecutor` runs it, with `verbose=True` showing every step.
- Set `max_iterations` and `max_execution_time` so a stuck loop can't run up a huge bill.

**In one line:** give the agent well-described tools, let the ReAct loop choose among them, and always cap how long that loop can run.
