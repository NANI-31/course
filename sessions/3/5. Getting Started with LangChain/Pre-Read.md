# Pre-Read: Getting Started with LangChain

---

## 1. What You'll Learn

In this pre-read, you will learn to:

- **Explain** why a framework like LangChain exists and what problems it removes compared with raw API calls
- **Set up** LangChain with OpenRouter as the model backend using `ChatOpenAI`
- **Build** reusable prompts with `PromptTemplate` and `ChatPromptTemplate`
- **Chain** several LLM calls together using `LLMChain` and `SequentialChain`

---

## 2. Detailed Explanation

### 2a. Why This Matters: The Quiz Script Nobody Wanted to Touch

A small ed-tech team in Bengaluru writes a script that reads a lecture transcript, asks an LLM for a short summary, and then asks the LLM again to write quiz questions from that summary. It works in a demo. Then the team wants to try a cheaper model, add a third step that translates the quiz into Hindi, and reuse the same summary prompt in another project. The model name and API settings are copied into six places, the prompts are long f-strings scattered across files, and the summary is pasted from one call into the next by hand.

A single typo in a variable name, `sumary` instead of `summary`, takes down the whole run, and the error only appears after the first paid call has finished.

_Each call was easy. The trouble began when there were several of them and nothing connected them._

> **LangChain** is a framework that provides standard building blocks, namely model connectors, prompt templates, and chains, for assembling applications out of one or more LLM calls.

Why this matters, beyond today's exercises:

- **Repeated plumbing is where bugs hide.** Client setup, message formatting, and passing outputs between calls look trivial, but they are copied and edited by hand in every script.
- **A prompt is a reusable asset.** Writing it once as a template with named blanks means you can fill it with different inputs without rewriting it.
- **Changing models should be a one-line change.** When the model connector lives in one place, trying a different model on OpenRouter does not mean editing the whole project.
- **Real applications are rarely one call.** Summarise, then generate, then translate is the normal shape of an LLM application, and chains give that shape a structure.
- **This builds directly on calling an LLM through an API**, since LangChain still makes the same calls underneath and only organises them.

### 2b. Common Problems With Raw API Calls

| #   | Problem                                     | Example                                                            | What's Really Happening                                                           |
| --- | ------------------------------------------- | ------------------------------------------------------------------ | --------------------------------------------------------------------------------- |
| 1   | Prompts as scattered f-strings              | The same summary prompt copied into three files                    | Any edit has to be repeated everywhere, and copies drift apart                    |
| 2   | Settings repeated everywhere                | Base URL, model name, and key written in six places                | Switching a model or rotating a key means hunting through the code                |
| 3   | Manual hand-off between calls               | Summary pasted by hand into the quiz prompt                        | Every extra step adds glue code that can break silently                           |
| 4   | Missing or misspelled variable              | `{audience}` left unfilled, or `sumary` typed instead of `summary` | The mistake only shows up at run time, often after a paid call                    |
| 5   | Hand-built message lists                    | Role dictionaries for system and user messages written manually    | The structure is easy to get wrong and is repeated in every call                  |
| 6   | Chain wiring mismatch                       | Step 1 outputs `summary` but step 2 expects `text`                 | The steps do not connect, because output names and input names must match         |
| 7   | Expecting the framework to change the model | Outputs change tone after a model swap and LangChain gets blamed   | LangChain standardises the plumbing, while the model still decides what it writes |

> **Watch out:** a framework removes repeated plumbing, but it does not make prompts better or answers more accurate. The quality of the output still depends on the model and on how well the prompt is written.

### 2c. Step-by-Step Method

> **Analogy — The Railway Coach Coupling:** every coach on a train has the same standard coupling, so an engine can pull coaches built at different factories without custom fittings. Nobody welds two coaches together by hand for each journey. LangChain gives model calls the same standard coupling, so prompts, models, and steps connect without hand-made joins.

**Step 1: Set up LangChain with OpenRouter** Why: one model connector, created once, replaces the settings that were copied into every script.

```
Before:  OpenAI(base_url=..., api_key=...) repeated in every file
After:   llm = ChatOpenAI(...) created once and reused everywhere
```

How to do it:

```bash
pip install langchain langchain-openai langchain-core
```

```python
import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)
```

OpenRouter exposes an OpenAI-compatible endpoint, which is why `ChatOpenAI` works with a different `base_url`. The key is read from an environment variable instead of being typed into the code.

**Step 2: Build prompt templates** Why: a template turns a long hand-written string into a reusable prompt with named blanks.

```
Before:  f"Summarise this lecture in 5 lines: {transcript}"   (rewritten each time)
After:   template with {transcript} blank, filled whenever needed
```

How to do it:

```python
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate

summary_prompt = PromptTemplate.from_template(
    "Summarise this lecture in 5 lines:\n{transcript}"
)

quiz_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a teaching assistant who writes clear quiz questions."),
    ("human", "Write 3 quiz questions from this summary:\n{summary}"),
])
```

`PromptTemplate` builds a single block of text, and `ChatPromptTemplate` builds a list of role-tagged messages such as system and human.

> **Watch out:** the names inside the curly braces are the names you must supply later. If a template expects `{summary}` and you provide `{text}`, the call fails.

**Step 3: Combine a prompt and a model into a chain** Why: a chain packages one prompt and one model into a single reusable step.

```
Before:  build prompt -> call client -> dig the text out of the response
After:   chain.invoke({"transcript": ...}) -> result
```

How to do it:

```python
from langchain.chains import LLMChain

summary_chain = LLMChain(llm=llm, prompt=summary_prompt, output_key="summary")
result = summary_chain.invoke({"transcript": transcript})
print(result["summary"])
```

The `output_key` gives the result a name, which is what lets the next step find it.

**Step 4: Connect chains with a `SequentialChain`** Why: when one step's output feeds the next step, the framework should do the hand-off instead of your glue code.

```
Before:  call 1 -> copy summary by hand -> call 2
After:   transcript -> [summary_chain] -> summary -> [quiz_chain] -> quiz
```

How to do it:

```python
from langchain.chains import SequentialChain

quiz_chain = LLMChain(llm=llm, prompt=quiz_prompt, output_key="quiz")

pipeline = SequentialChain(
    chains=[summary_chain, quiz_chain],
    input_variables=["transcript"],
    output_variables=["summary", "quiz"],
)
output = pipeline.invoke({"transcript": transcript})
```

> **Watch out:** the `output_key` of one chain must match the variable name the next prompt expects. Here `summary` connects the two steps, and a mismatch breaks the chain.

### 2d. End-State Standard

| Checkpoint             | Done Looks Like                                                                 |
| ---------------------- | ------------------------------------------------------------------------------- |
| One model connector    | The model, base URL, and key are set in one place and read from the environment |
| Prompts as templates   | Every prompt is a template with named variables, not a pasted string            |
| Names match            | Template variables, output keys, and chain inputs use consistent names          |
| Steps chained          | Multi-step flows pass results through a chain, not through manual copying       |
| Expectations realistic | Output quality is judged on the prompt and model, not on the framework          |

> **Analogy — The Restaurant Kitchen Pass:** in a busy kitchen, each station prepares one part of a dish and sends it through a fixed pass to the next station, so the starter cook never walks a plate across the kitchen. Every plate carries a ticket with the exact order. Named variables and output keys are those tickets, and a chain is the pass between stations.

### 2e. Worked Example: Before / After

**Before (broken):** a script that summarises a lecture and then writes quiz questions.

```python
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key="sk-or-xxxx")
transcript = open("lecture.txt").read()

r1 = client.chat.completions.create(
    model="openai/gpt-4o-mini",
    messages=[{"role": "user", "content": f"Summarise this lecture in 5 lines: {transcript}"}],
)
summary = r1.choices[0].message.content

r2 = client.chat.completions.create(
    model="openai/gpt-4o-mini",
    messages=[{"role": "user", "content": f"Write 3 quiz questions from this: {sumary}"}],
)
```

**Problems Found:**

- The API key is typed directly into the code, and the base URL and model name are repeated in both calls (2b: settings repeated everywhere).
- Both prompts are f-strings built by hand, so reusing them means copying them (2b: prompts as scattered f-strings).
- The second prompt uses `sumary`, a misspelled name that only fails after the first paid call has completed (2b: missing or misspelled variable).
- The summary is taken out of the first response and placed into the second prompt by hand (2b: manual hand-off between calls).

**After (fixed):**

```python
import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain.chains import LLMChain, SequentialChain

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)

summary_prompt = PromptTemplate.from_template("Summarise this lecture in 5 lines:\n{transcript}")
quiz_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a teaching assistant who writes clear quiz questions."),
    ("human", "Write 3 quiz questions from this summary:\n{summary}"),
])

summary_chain = LLMChain(llm=llm, prompt=summary_prompt, output_key="summary")
quiz_chain = LLMChain(llm=llm, prompt=quiz_prompt, output_key="quiz")

pipeline = SequentialChain(
    chains=[summary_chain, quiz_chain],
    input_variables=["transcript"],
    output_variables=["summary", "quiz"],
)
output = pipeline.invoke({"transcript": open("lecture.txt").read()})
```

The model is configured once, the prompts are reusable templates with checked variable names, and the summary passes to the quiz step automatically, which meets the end-state standard in 2d.

---

## 3. Practice Exercises

**1. Pattern Recognition: Spot The Problem** A template is defined as `PromptTemplate.from_template("Explain {topic} to a {audience}")`, but the code supplies only `{"topic": "joins"}`. Without running it, name the problem and which row of the table in 2b it matches.

**2. Spot The Error: Predict The Downstream Failure** `summary_chain` is created with `output_key="summary"`, but the next prompt in the `SequentialChain` is written with the blank `{text}`. Predict what happens when the pipeline runs, and at which step it fails.

**3. Real-Life Application: Apply It** A Hyderabad real-estate company wants to turn a property's raw details into a polished listing description, then translate it into Hindi, then write a short social media post from it. Describe the prompts, the variable and output names, and how you would chain the three steps. Justify your choices.

**4. Concept Detective: Explain The Surprising Result** A colleague changes only the `model` value in `ChatOpenAI`, and the tone of every answer changes. They conclude that LangChain is unreliable. Explain what actually happened, referencing the relevant row in 2b.

**5. Planning Ahead: Build A Checklist** Before you submit any LangChain pipeline in this course, build a 5-point yes/no checklist you can run through in under 2 minutes to catch the most common mistakes from today's session.

---

`LLMChain` and `SequentialChain` are the older chain classes. Recent LangChain versions mark them as legacy, and in LangChain 1.x they are imported from the `langchain-classic` package instead of `langchain.chains`. Since the session covers them, please confirm the version students will install so the imports in the pre-read match.
