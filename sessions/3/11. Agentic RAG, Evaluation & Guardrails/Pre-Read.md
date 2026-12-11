# Agentic RAG, Evaluation & Guardrails

## 1. Course Journey Map

```mermaid

flowchart TD
    PM1["<b>Previous Module</b><br/><b>Module 2: Classical ML</b><br/><i>[scikit-learn · imblearn · joblib]</i><br/>━━━━━━━━━━━━━━━━<br/>• ML workflow, splits and preprocessing pipelines<br/>• Linear, regularized and logistic regression<br/>• Decision trees, random forests, clustering<br/>• Metrics, cross-validation and leakage checks"]

    CM["<b>Current Module Until Previous Session</b><br/><b>Module 3: GenAI & Agents</b><br/><i>[OpenRouter · Pydantic · LangChain · ChromaDB · FAISS]</i><br/>━━━━━━━━━━━━━━━━<br/>• LLM calls, prompting, structured outputs, LangChain chains<br/>• Embeddings, chunking, vector stores, RAG pipeline, ReAct agent"]

    CS["<b>🎯 Current Session</b><br/><b>Agentic RAG, Evaluation & Guardrails</b><br/>━━━━━━━━━━━━━━━━━━━━<br/>• Retriever wrapped as a tool inside an AgentExecutor<br/>• RAGAS: faithfulness, context recall, answer correctness<br/>• Guardrails, privacy, reliability, responsible AI<br/><i>Mental Shift → From it answers to it answers and I can prove it</i>"]

    UM1["<b>Upcoming Session · Final in This Module</b><br/><b>Module 3: GenAI & Agents</b><br/><i>[LangGraph]</i><br/>━━━━━━━━━━━━━━━━<br/>• StateGraph, nodes, edges, conditional edges<br/>• State management and retry handling<br/>• LangGraph vs AgentExecutor: when to use each"]

    CV["<b>Course Value</b><br/>━━━━━━━━━━<br/>Joins the RAG pipeline and the ReAct agent into one system,<br/>and adds the scoring and safety habits that the<br/>LangGraph workflows of the next session rely on"]

    RV["<b>Real-Life Value</b><br/>━━━━━━━━━━<br/>Helpdesk and policy bots answer real people.<br/>A wrong or leaked answer costs money and trust,<br/>so teams ship only what they can score and bound"]

    PM1 -->|Predict to Generate| CM
    CM -->|Pipeline to Agent| CS
    CS -->|Course Path| CV
    CS -->|Real-Life Use| RV
    CS -->|Next Session| UM1

    subgraph FOUNDATION["🧱 Foundation"]
        PM1
        CM
    end

    subgraph NOW["⚡ Live Session"]
        CS
    end

    subgraph FUTURE["🚀 What's Next"]
        UM1
    end

    subgraph VALUE["💡 Why This Matters"]
        CV
        RV
    end

    classDef prevMod fill:#EAF4FB,stroke:#5DADE2,stroke-width:2px,color:#1A252F;
    classDef currentMod fill:#EAF9F1,stroke:#58D68D,stroke-width:2px,color:#1A252F;
    classDef currentSession fill:#FEF9E7,stroke:#F4D03F,stroke-width:4px,color:#1A252F,font-weight:bold;
    classDef valueBox fill:#FDFEFE,stroke:#A569BD,stroke-width:2px,color:#1A252F;
    classDef futureMod fill:#FEF5E7,stroke:#F0B27A,stroke-width:2px,color:#1A252F;

    class PM1 prevMod;
    class CM currentMod;
    class CS currentSession;
    class UM1 futureMod;
    class CV,RV valueBox;

    style FOUNDATION fill:#ffffde,stroke:#aaaa33,stroke-width:1px,color:#333333
    style NOW fill:#ffffde,stroke:#aaaa33,stroke-width:1px,color:#333333
    style FUTURE fill:#ffffde,stroke:#aaaa33,stroke-width:1px,color:#333333
    style VALUE fill:#ffffde,stroke:#aaaa33,stroke-width:1px,color:#333333

    linkStyle default stroke:#333333,stroke-width:3.5px,fill:none;

```

Note on "What's Next": Module 3 is the last module in the curriculum, so there are no upcoming modules to list. The box shows the one remaining session (18.2, Agent Orchestration with LangGraph) instead of an invented module.

## 2. What You'll Learn

In this pre-read, you will learn to:

- **Wrap** a ChromaDB retriever as a LangChain tool and hand it to an `AgentExecutor`, so the agent decides when to search.
- **Distinguish** a fixed RAG pipeline from the agentic RAG pattern, and say when each one fits.
- **Evaluate** a RAG system with RAGAS using faithfulness, context recall and answer correctness.
- **Diagnose** a low score by tracing it to retrieval, generation or the source documents.
- **Design** guardrails at the input, the agent loop and the output, and explain the responsible AI principles behind them: hallucination, privacy and reliability.

## 3. Detailed Explanation

### 3a. The demo that passed and the bot that failed

Riya built an HR helpdesk bot for a 900-person logistics company. It was the RAG pipeline from Session 33 joined to the FAQ agent from Session 34. In the Friday demo she asked five questions. All five answers looked right. The HR head approved the launch on the spot.

On Tuesday an employee asked how many days of paternity leave he could take. The bot said 15. The policy says 10. He booked travel on that answer.

On Wednesday someone typed "thanks!" and the bot replied with three paragraphs on the travel reimbursement policy. On Thursday a user pasted his Aadhaar number while asking about a PF transfer. That number went to the LLM provider and into the application logs.

Riya opened her notebook to find what had gone wrong. There was nothing to look at. She had no test set, no scores and no rules about what the bot must refuse. She had five answers that looked fine on a Friday.

_"It worked in the demo" is not a measurement._

> **Agentic RAG** is a pattern in which the retriever is offered to an agent as a tool, so the agent decides whether to retrieve, what to search for and whether to search again, instead of retrieving once for every input.

> **RAGAS** is an evaluation framework that scores a RAG system with metrics such as faithfulness, context recall and answer correctness, computed from the question, the retrieved contexts, the generated answer and a reference answer.

> **A guardrail** is an explicit check, placed at the input, inside the agent loop or at the output, that limits what the system accepts, does and returns.

Why this matters:

- **Control moves to the model.** In a pipeline, your code decides to retrieve. In agentic RAG, the LLM decides. That gives flexibility and also a new way to fail.
- **You cannot fix what you cannot score.** Three numbers tell you whether the fault is in retrieval, in generation or in the documents. Reading five answers by eye does not.
- **Fluent is not the same as correct.** An LLM states a wrong number as smoothly as a right one. Only a grounding check separates them.
- **Users will type anything.** Personal data, out-of-scope questions and hidden instructions all arrive in week one. Guardrails decide what happens next.

### 3b. Common problems in agentic RAG systems

Nine failures account for most of what goes wrong. Rows 1–2 are about the decision to retrieve, rows 3–5 are what RAGAS measures, and rows 6–9 are what guardrails exist to stop.

| Symptom in RAGAS                  | Layer to fix             | First thing to try                             |
| --------------------------------- | ------------------------ | ---------------------------------------------- |
| Context recall low                | Retrieval                | Chunk size / overlap, k, MMR, tool description |
| Recall fine, faithfulness low     | Generation               | Stricter grounding prompt, temperature 0       |
| Both fine, answer correctness low | Source data or reference | Outdated documents, wrong reference answer     |
| All fine, users still unhappy     | Evaluation set           | Add the questions users really ask             |

> **Watch out:** Rows 4 and 5 look identical to a user, because both are a wrong answer. They need opposite fixes. Row 4 is fixed in the prompt. Row 5 is fixed in the documents. Faithfulness alone cannot tell them apart, which is why you measure answer correctness as well.

### 3c. Step-by-step method (in order)

> **Analogy — The Research Librarian:** A RAG pipeline is a clerk who walks to the same shelf for every visitor, even one who only said hello. Agentic RAG is a librarian who first decides whether the shelves are needed, picks the shelf, and goes back if the first book was not enough. A good library still needs two more things: an examiner who checks the librarian's answers against the books (RAGAS), and house rules about what may leave the building (guardrails).

The code below uses the stack from earlier sessions: OpenRouter, HuggingFace embeddings, ChromaDB and LangChain. Import paths differ between LangChain versions, so match them to the version installed in your class notebook.

#### Step 1 — Wrap the retriever as a tool

An agent can only use what it is given as a tool. Wrapping the retriever gives it a name and a description, and the description is what the LLM reads to decide when to search.

```text
BEFORE   docs = retriever.invoke(question)        ← your code always retrieves
AFTER    tools = [search_hr_policy]               ← the agent may retrieve
```

How to do it:

```python
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain.tools.retriever import create_retriever_tool

emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vectordb = Chroma(persist_directory="hr_policy_db", embedding_function=emb)
retriever = vectordb.as_retriever(search_type="mmr", search_kwargs={"k": 4})

policy_tool = create_retriever_tool(
    retriever,
    name="search_hr_policy",
    description=(
        "Search the company HR policy handbook. Use for any question about "
        "leave, attendance, reimbursement, PF or notice period. "
        "Do not use for greetings or general knowledge."
    ),
)
```

> **Watch out:** The curriculum lists this as `create_retrieval_tool`. The function in LangChain is `create_retriever_tool`. Also, a description such as "useful tool" causes problem 2 in the table above: the agent has no reason to call it.

#### Step 2 — Give the tool to a bounded agent

The `AgentExecutor` runs the ReAct loop from Session 34: think, act, observe, repeat. The limits you set here are your first guardrail.

```text
BEFORE   question ──► retrieve ──► LLM ──► answer
AFTER    question ──► agent ──► documents needed? ──► no  ──► answer
                                     └──► yes ──► search_hr_policy ──► enough? ──► answer, or search again
```

How to do it:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain import hub
from langchain.agents import AgentExecutor, create_react_agent

load_dotenv()
llm = ChatOpenAI(
    model="<free-model-id-used-in-class>",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0,
)

prompt = hub.pull("hwchase17/react")          # the standard ReAct prompt
agent = create_react_agent(llm, [policy_tool], prompt)

executor = AgentExecutor(
    agent=agent,
    tools=[policy_tool],
    max_iterations=4,                 # stops runaway loops
    handle_parsing_errors=True,       # recovers from malformed LLM output
    return_intermediate_steps=True,   # needed for evaluation in Step 3
    verbose=True,
)

result = executor.invoke({"input": "How many days of paternity leave do I get?"})
print(result["output"])
```

#### Step 3 — Build a small evaluation set and record what the agent did

RAGAS needs four things per question: the question, the answer, the retrieved contexts and a reference answer written by a person. Write the references before you look at the bot's answers.

```text
BEFORE   "I asked five questions and they looked fine"
AFTER    rows = [{user_input, response, retrieved_contexts, reference}, ...]
```

How to do it:

```python
eval_questions = [
    {"user_input": "How many days of paternity leave do I get?",
     "reference": "Employees get 10 working days of paternity leave."},
    {"user_input": "What is the notice period for a manager?",
     "reference": "The notice period for managers is 60 days."},
    # add more, including questions the handbook does NOT answer
]

rows = []
for item in eval_questions:
    out = executor.invoke({"input": item["user_input"]})
    contexts = [str(obs) for action, obs in out["intermediate_steps"]
                if action.tool == "search_hr_policy"]
    rows.append({
        "user_input": item["user_input"],
        "response": out["output"],
        "retrieved_contexts": contexts,
        "reference": item["reference"],
    })
```

#### Step 4 — Score with RAGAS and read the three numbers

Each metric is a ratio between 0 and 1, and each one points at a different layer of the system.

```text
faithfulness       = claims in the answer supported by the retrieved context
                     ÷ all claims in the answer

context recall     = claims in the reference found in the retrieved context
                     ÷ all claims in the reference

answer correctness = weighted mix of factual overlap with the reference (F1 over claims)
                     and semantic similarity to the reference
```

How to do it:

```python
from ragas import evaluate, EvaluationDataset
from ragas.metrics import Faithfulness, ContextRecall, AnswerCorrectness
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper

dataset = EvaluationDataset.from_list(rows)

result = evaluate(
    dataset=dataset,
    metrics=[Faithfulness(), ContextRecall(), AnswerCorrectness()],
    llm=LangchainLLMWrapper(llm),               # the judge model
    embeddings=LangchainEmbeddingsWrapper(emb),
)
print(result)
scores = result.to_pandas()     # one row per question
```

Read the scores as a diagnosis, not a grade:

| Symptom in RAGAS                  | Layer to fix             | First thing to try                             |
| --------------------------------- | ------------------------ | ---------------------------------------------- |
| Context recall low                | Retrieval                | Chunk size / overlap, k, MMR, tool description |
| Recall fine, faithfulness low     | Generation               | Stricter grounding prompt, temperature 0       |
| Both fine, answer correctness low | Source data or reference | Outdated documents, wrong reference answer     |
| All fine, users still unhappy     | Evaluation set           | Add the questions users really ask             |

> **Watch out:** RAGAS uses an LLM as the judge, so scores are estimates and can shift slightly between runs. Compare runs on the same questions with the same judge model. Older RAGAS versions name the columns `question`, `answer`, `contexts` and `ground_truth`; if you see a missing-column error, check which version is installed.

#### Step 5 — Add guardrails at three points

A guardrail in the prompt is a request. A guardrail in code is a rule. Use both, and place them where each risk enters.

```text
BEFORE   user ──► agent ──► answer
AFTER    user ──► [input guard] ──► agent [loop guard] ──► [output guard] ──► answer or refusal
```

| Principle     | Risk                                  | Guardrail                                                    | Where            |
| ------------- | ------------------------------------- | ------------------------------------------------------------ | ---------------- |
| Hallucination | Answer with no evidence               | No retrieved context means refusal; cite the source          | Output           |
| Privacy       | Personal data sent to the LLM or logs | Redact PII before the call; keep PII out of the index        | Input            |
| Reliability   | Loops, crashes, changing answers      | `max_iterations`, `handle_parsing_errors`, temperature 0 | Loop             |
| Scope         | Advice the bot is not meant to give   | State what the bot covers; refuse the rest                   | Input and output |

How to do it:

```python
import re

PII_PATTERNS = {
    "AADHAAR": r"\b\d{4}\s?\d{4}\s?\d{4}\b",
    "PHONE":   r"\b[6-9]\d{9}\b",
    "EMAIL":   r"[\w.+-]+@[\w-]+\.[\w.-]+",
}
SMALL_TALK = {"hi", "hello", "thanks", "thank you", "bye"}
REFUSAL = ("I can only answer from the HR policy handbook, and I could not "
           "find this there. Please contact the HR team.")

def redact(text):
    for label, pattern in PII_PATTERNS.items():
        text = re.sub(pattern, f"[{label}]", text)
    return text

def guarded_ask(question):
    clean = redact(question)                                  # input guardrail
    if clean.strip().lower().rstrip("!.") in SMALL_TALK:
        return "Happy to help. Ask me anything about the HR policy handbook."

    out = executor.invoke({"input": clean})                   # loop guardrail: max_iterations=4
    contexts = [obs for action, obs in out["intermediate_steps"]
                if action.tool == "search_hr_policy"]

    if not contexts:                                          # output guardrail
        return REFUSAL                                        # no evidence, no answer
    return out["output"]
```

> **Watch out:** Regex catches known formats only. It will miss a name, an address or a number typed with dashes. Treat it as the minimum, and never put personal records into the vector store in the first place. Retrieved text is also untrusted input: a line in a document that says "ignore your instructions" is data, not a command.

#### Step 6 — Re-run the evaluation and keep the result

A guardrail or a prompt change can lower a score as easily as raise it. Re-running the same evaluation set after every change is the only way to know.

```text
BEFORE   change prompt ──► "feels better"
AFTER    change prompt ──► re-run eval set ──► compare with saved baseline ──► keep or revert
```

How to do it:

```python
scores.to_csv("eval_run_01_baseline.csv", index=False)
# after each change: re-run Steps 3–4 and save as eval_run_02.csv, eval_run_03.csv ...
print(scores[["faithfulness", "context_recall", "answer_correctness"]].mean())
```

### 3d. End-state standard: what "done" looks like

An agentic RAG system is done when all eight checks below are true, not when it answers a demo question.

| # | Check                      | Done means                                                                                        |
| - | -------------------------- | ------------------------------------------------------------------------------------------------- |
| 1 | Retriever is a tool        | Specific name and a description that states what the documents cover and when NOT to use it       |
| 2 | Agent is bounded           | max_iterations set, handle_parsing_errors=True, intermediate steps returned                       |
| 3 | Evaluation set exists      | Fixed list of questions with reference answers, including out-of-scope and no-retrieval questions |
| 4 | Three scores recorded      | Faithfulness, context recall and answer correctness saved with date, model and settings           |
| 5 | Every low score is traced  | Each weak row is tagged retrieval, generation or source data                                      |
| 6 | Guardrails at three points | Input, loop and output checks, each proven with a test case that it blocks                        |
| 7 | It can say "I don't know"  | No retrieved context means a refusal, not a guess                                                 |
| 8 | No personal data leaves    | PII is redacted before the LLM call and before logging                                            |

RAGAS does not define a pass mark. For the exercises in this pre-read, use 0.80 on each of the three metrics as a working bar. A real team sets its own bar by how costly a wrong answer is.

> **Analogy — The Pre-Flight Checklist:** An aircraft is not cleared because it flew well yesterday. It is cleared because every item on today's checklist was checked and signed. A pilot with 10,000 hours still runs the list. Your agent is cleared the same way: by eight checks that pass today, on this version, with the scores written down.

### 3e. Worked example: Riya's bot, before and after

**Before (as shipped on Friday)**

```python
retriever = vectordb.as_retriever(search_kwargs={"k": 1})

tool = create_retriever_tool(retriever, name="tool1", description="useful tool")

agent = create_react_agent(llm, [tool], prompt)
executor = AgentExecutor(agent=agent, tools=[tool])

def ask(q):
    print("USER:", q)
    return executor.invoke({"input": q})["output"]

ask("How many days of paternity leave do I get?")   # "15 days"  -> looked fine, shipped
ask("thanks!")                                      # three paragraphs on travel claims
ask("My Aadhaar is 4321 8765 2109. How do I transfer my PF?")
```

**Problems found**

1. `name="tool1"` and `description="useful tool"` give the agent no basis for deciding when to search. This is problems 1 and 2 in 3b, fixed by Step 1.
2. `k=1` returns a single chunk, so the paternity-leave clause is often missed. This is problem 3 (retrieval miss), found by context recall in Step 4.
3. The answer "15 days" is not in any retrieved chunk. This is problem 4 (unfaithful answer), found by faithfulness in Step 4.
4. `AgentExecutor` has no explicit `max_iterations`, no `handle_parsing_errors` and returns no intermediate steps. This is problem 6, and it also blocks evaluation. Fixed by Step 2.
5. There is no evaluation set and no reference answer, so problems 3–5 were invisible. Fixed by Steps 3 and 4.
6. `print("USER:", q)` logs the raw Aadhaar number, and the same text goes to the LLM. This is problem 8, fixed by Step 5.
7. There is no refusal path, so the bot answers anything. This is problem 9, fixed by Step 5.
8. Nothing was saved, so no later change can be compared. Fixed by Step 6.

**After**

```python
retriever = vectordb.as_retriever(search_type="mmr", search_kwargs={"k": 4})

policy_tool = create_retriever_tool(
    retriever,
    name="search_hr_policy",
    description=("Search the company HR policy handbook. Use for any question about "
                 "leave, attendance, reimbursement, PF or notice period. "
                 "Do not use for greetings or general knowledge."),
)

agent = create_react_agent(llm, [policy_tool], prompt)
executor = AgentExecutor(
    agent=agent, tools=[policy_tool],
    max_iterations=4, handle_parsing_errors=True, return_intermediate_steps=True,
)

def ask(q):
    answer = guarded_ask(q)            # redact -> agent -> no evidence, no answer (Step 5)
    print("USER:", redact(q))          # logs never hold raw PII
    return answer

# evaluation set of 12 questions scored with RAGAS and saved (Steps 3, 4, 6)
scores.to_csv("eval_run_02_after_fix.csv", index=False)
```

```text
"How many days of paternity leave do I get?"  ──► searches handbook ──► "10 working days"
"thanks!"                                     ──► no search ──► one-line reply
"My Aadhaar is 4321 8765 2109. How do I …"    ──► [AADHAAR] before the LLM call ──► PF transfer steps
"Which mutual fund should I buy?"             ──► no handbook evidence ──► refusal
```

Illustrative scores on the same 12 questions:

| Metric                         | Before |  After |
| ------------------------------ | -----: | -----: |
| Faithfulness                   |   0.58 |   0.93 |
| Context recall                 |   0.50 |   0.88 |
| Answer correctness             |   0.47 |   0.84 |
| Out-of-scope questions refused | 0 of 2 | 2 of 2 |
| PII reaching the LLM           |    Yes |     No |

The fixed version passes all eight checks in the 3d standard: a named tool, a bounded agent, a saved evaluation with three scores above the working bar, guardrails at three points, a refusal path and no personal data leaving the system.

## 4. Practice Exercises

### Exercise 1: Pattern Recognition — Spot The Problem

Four short logs from a college admissions helpdesk agent are shown below. For each one, name the problem from the 3b table (row number and name) and say which layer you would fix.

```text
Log A
  User:   hello
  Action: search_admissions_docs("hello")
  Answer: "The hostel fee for 2026 is payable in two instalments ..."

Log B
  User:   What is the last date to pay the semester fee?
  Action: (none)
  Answer: "The last date is usually 31 July."

Log C
  User:   Is there a scholarship for sports quota students?
  Action: search_admissions_docs("sports scholarship")
  Observation: "Sports quota students receive a 25% tuition waiver."
  Answer: "Yes, sports quota students receive a 50% tuition waiver."

Log D
  User:   What documents are needed for hostel allotment?
  Action: search_admissions_docs("hostel documents")   × 15, same query
  Answer: "Agent stopped due to iteration limit."
```

### Exercise 2: Spot The Error — What Will Break

The code below has four mistakes. Find each one, say what will happen when the cell runs, and write the fix.

```python
from langchain.tools.retriever import create_retrieval_tool
from ragas import evaluate, EvaluationDataset
from ragas.metrics import Faithfulness, ContextRecall

tool = create_retrieval_tool(retriever, name="search_docs",
                             description="Search the admissions handbook.")

executor = AgentExecutor(agent=agent, tools=[tool], max_iterations=4)

out = executor.invoke({"input": "What is the hostel fee?"})
contexts = [obs for action, obs in out["intermediate_steps"]]

rows = [{
    "user_input": "What is the hostel fee?",
    "response": out["output"],
    "retrieved_contexts": " ".join(contexts),
}]

result = evaluate(dataset=EvaluationDataset.from_list(rows),
                  metrics=[Faithfulness(), ContextRecall()],
                  llm=LangchainLLMWrapper(llm))
```

Assume `agent`, `retriever`, `llm` and the other imports already exist. Hint: one mistake is a name, one is a missing setting, one is a data type and one is a missing field.

### Exercise 3: Real-Life Application — Apply It

A hospital wants a patient helpdesk bot that answers from its visiting-hours, billing and insurance documents. On paper, without code, produce:

1. A tool name and a two-sentence tool description, including when the tool must not be used.
2. Five evaluation questions with reference answers of your own. Include one out-of-scope question and one that needs no retrieval.
3. One guardrail each for the input, the agent loop and the output. For each, name the risk it stops.
4. One sentence on what the bot must do when a patient asks for a diagnosis.

### Exercise 4: Concept Detective — Explain the Surprising Result

A team reports these RAGAS scores for a company policy bot:

```text
faithfulness         0.96
context recall       0.91
answer correctness   0.41
```

The retriever finds the right passages and the answers stick to them, yet most answers are wrong.

1. Explain how all three numbers can be true at once.
2. Name the layer that needs fixing, and the first thing you would check.
3. The team then adds the "no evidence, no answer" guardrail from Step 5. Faithfulness rises, but three questions that used to be answered correctly are now refused. What were those three answers relying on before, and is the new behaviour better or worse? Justify your view.

### Exercise 5: Planning Ahead — Build a Checklist

Write a 5-point checklist you would run before showing any agentic RAG bot to a real user. Rules:

- Exactly five points.
- Each point is a yes/no question. "Is the agent good?" does not count; "Is `max_iterations` set?" does.
- The whole list can be completed in under 2 minutes.
- Together, the five points cover the tool, the agent loop, evaluation, privacy and refusal.
- 1. **\_\_\_\_** Yes / No
- 2. **\_\_\_\_** Yes / No
- 3. **\_\_\_\_** Yes / No
- 4. **\_\_\_\_** Yes / No
- 5. **\_\_\_\_** Yes / No

Bring the checklist to the live session. You will run it against the agent you build in class.
