# Mock Test: Building AI Workflows in LangChain (125 Questions)

### 1. Question

Which sequence represents the foundational three-component base unit reused across all workflows in the LangChain lesson?

- [ ] **A.** Output parser -> Prompt template -> Large Language Model
- [ ] **B.** Prompt template -> Large Language Model -> Output parser
- [ ] **C.** Large Language Model -> Prompt template -> Output parser
- [ ] **D.** Prompt template -> Output parser -> Large Language Model

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** An output parser cannot run before the prompt template and LLM because it needs the model's generated response as its input.
- **Option B (Correct):** Every workflow in the lesson extends the base chain shape `template | llm | parser`, connecting a prompt template, an LLM, and an output parser.
- **Option C (Incorrect):** The LLM requires a formatted prompt from the prompt template first, so the prompt template precedes the LLM.
- **Option D (Incorrect):** The output parser processes the output produced by the LLM, so it must come after the LLM rather than before it.

</details>

---

### 2. Question

How is a "workflow" defined in the context of the LangChain lesson?

- [ ] **A.** A single prompt sent directly to an LLM without any template or parser
- [ ] **B.** A multiple-step process built by connecting a prompt template, an LLM, and an output parser, then reusing or extending that pattern for different jobs
- [ ] **C.** A database migration script that converts SQL tables into Pandas DataFrames
- [ ] **D.** An automated process that retrains LLM weights on private company documents

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sending a bare prompt without templates or parsers lacks parameterization and structured extraction, which workflows rely on.
- **Option B (Correct):** The notes define a workflow as a multi-step process extending beyond simple chains by connecting a prompt template, LLM, and output parser and adapting that pattern to tasks like structured extraction, summarization, grounded QA, and code generation.
- **Option C (Incorrect):** LangChain workflows orchestrate LLM calls and output parsing rather than performing SQL-to-Pandas database migrations.
- **Option D (Incorrect):** Grounding supplies facts in the prompt at inference time instead of retraining or modifying the LLM's weights.

</details>

---

### 3. Question

Which statements accurately describe what `StrOutputParser` does when placed at the end of a LangChain chain? Select every correct statement.

- [ ] **A.** It extracts only the AI-generated text content from the complex LLM response object
- [ ] **B.** It returns the extracted content as a plain Python string
- [ ] **C.** It validates enum constraints such as `Literal` fields on a Pydantic model
- [ ] **D.** It removes the need to manually dig the text content out of response metadata

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Raw LLM responses are complex objects containing metadata alongside the reply; `StrOutputParser` isolates only the generated content.
- **Option B (Correct):** Unlike `PydanticOutputParser`, which returns a typed model instance, `StrOutputParser` returns a plain string (`str`).
- **Option C (Incorrect):** Validating `Literal` fields and schema types is performed by `PydanticOutputParser` and Pydantic, not `StrOutputParser`.
- **Option D (Correct):** The notes explicitly highlight that `StrOutputParser` pulls out the AI-generated content so developers do not have to dig it out manually.

</details>

---

### 4. Question

Why is Pydantic referred to as the "best friend" of LangChain workflows in the lesson?

- [ ] **A.** It automatically downloads and hosts open-source LLMs locally without an API key
- [ ] **B.** It forces the LLM's output into a fixed, validated structure of typed fields suitable for downstream systems
- [ ] **C.** It compiles Python Pandas code into C++ for faster `eval()` execution
- [ ] **D.** It replaces `ChatPromptTemplate` so developers no longer need system or user messages

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic is a data validation library and does not download, host, or manage LLM weights or API keys.
- **Option B (Correct):** When downstream external systems (such as a ticketing system) consume model outputs, free text is insufficient; Pydantic defines fixed schemas, types, and validation rules that give model output a reliable structure.
- **Option C (Incorrect):** Pydantic has no role in compiling Pandas expressions or accelerating `eval()`.
- **Option D (Incorrect):** `ChatPromptTemplate` is still required alongside `PydanticOutputParser` to pass system instructions, format instructions, and user input.

</details>

---

### 5. Question

Which four workflow directions are demonstrated in the lesson as extensions of the base `Prompt template + LLM + parser` chain? Select every correct statement.

- [ ] **A.** Swapping in `PydanticOutputParser` for typed structured output extraction
- [ ] **B.** Using placeholders and `.partial()` for variable-length summarization
- [ ] **C.** Grounding an FAQ assistant so it answers strictly from supplied facts
- [ ] **D.** Code generation paired with `eval()` for a CSV copilot

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** The support ticket extractor replaces `StrOutputParser` with `PydanticOutputParser` to return `SupportTicket` objects.
- **Option B (Correct):** The summarization workflow introduces `{max_sentences}` in the system message to vary output length dynamically.
- **Option C (Correct):** The CloudNote FAQ bot uses `.partial(knowledge=faq_knowledge)` to restrict answers strictly to provided facts.
- **Option D (Correct):** The CSV copilot generates single-line Pandas expressions and executes them via `eval()` on a DataFrame.

</details>

---

### 6. Question

In the `SupportTicket` Pydantic model from the lesson notes, which type annotation enforces that `category` must match one of the allowed strings (`"shipping"`, `"refund"`, `"product_defect"`, `"billing"`, `"other"`)?

- [ ] **A.** `Optional[str]`
- [ ] **B.** `Literal[...]`
- [ ] **C.** `bool`
- [ ] **D.** `dict`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Optional[str]` is used for `order_id` so it can hold either a string or `None`, not a fixed set of categories.
- **Option B (Correct):** `Literal["shipping", "refund", "product_defect", "billing", "other"]` acts as validation so any value outside that list raises a validation/value error.
- **Option C (Incorrect):** `bool` is used for `wants_refund` to represent `True` or `False`.
- **Option D (Incorrect):** `dict` is not used for the `category` field in `SupportTicket`.

</details>

---

### 7. Question

What happens in the `SupportTicket` schema defined with `Literal` validation if an output parser attempts to validate a `category` value outside the five allowed options?

- [ ] **A.** Pydantic silently converts the unknown string to `"other"`
- [ ] **B.** Pydantic raises a validation error (value error)
- [ ] **C.** `StrOutputParser` automatically retries the LLM call with `temperature=0.7`
- [ ] **D.** `order_id` is overwritten with the invalid category string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Literal` enforces strict membership in the listed values rather than silently mapping unrecognized strings to `"other"`.
- **Option B (Correct):** As stated in the notes, `Literal` acts as validation so any value outside the allowed list raises a value/validation error.
- **Option C (Incorrect):** `StrOutputParser` is not part of the `SupportTicket` extraction chain and does not retry failed Pydantic validations.
- **Option D (Incorrect):** Validation errors reject invalid field values; they never mutate unrelated fields like `order_id`.

</details>

---

### 8. Question

Which statements accurately describe the three fields of the `SupportTicket` model? Select every correct statement.

- [ ] **A.** `order_id` is optional (`Optional[str]`) and evaluates to `None`/null when no order number is mentioned
- [ ] **B.** `wants_refund` is a Boolean (`bool`) that should be `True` only when the customer explicitly requests a refund
- [ ] **C.** `category` describes the issue type (such as shipping, refund, product defect, billing, or other)
- [ ] **D.** `order_id` must be an integer (`int`) and rejects alphanumeric IDs such as `"A1092"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** When a customer checks package arrival without an order number, `order_id` is `None`.
- **Option B (Correct):** Checking delivery status without asking for money back yields `wants_refund=False`, whereas explicitly asking for money back yields `wants_refund=True`.
- **Option C (Correct):** `category` classifies the ticket among the five support categories.
- **Option D (Incorrect):** `order_id` is typed as `Optional[str]`, specifically supporting alphanumeric order strings like `"A1092"`.

</details>

---

### 9. Question

How does the system prompt in `extraction_template` know which exact JSON keys (`order_id`, `category`, `wants_refund`) the LLM must produce even though the prompt text never manually lists them?

- [ ] **A.** `ChatOpenAI` inspects all `BaseModel` subclasses in the Python global namespace automatically
- [ ] **B.** `parser.get_format_instructions()` generates schema instructions from `SupportTicket` and injects them into `{format_instructions}`
- [ ] **C.** `StrOutputParser` appends field names after the LLM finishes generating text
- [ ] **D.** `ChatPromptTemplate.from_messages()` infers fields from the user's `{message}` string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ChatOpenAI` has no automatic mechanism that scans local `BaseModel` subclasses unless schema instructions or structured-output bindings are explicitly passed.
- **Option B (Correct):** `PydanticOutputParser(pydantic_object=SupportTicket)` inspects `SupportTicket` (including its field names, types, and `Field(description=...)` metadata) and `parser.get_format_instructions()` formats those rules for `{format_instructions}`.
- **Option C (Incorrect):** `StrOutputParser` is an output parser that runs after the LLM and never injects schema instructions into the prompt.
- **Option D (Incorrect):** A customer message is unstructured natural language and does not define schema keys.

</details>

---

### 10. Question

What is the primary role of calling `.partial(...)` on a `ChatPromptTemplate`?

- [ ] **A.** To execute only the first half of an LCEL chain without calling the LLM
- [ ] **B.** To pre-fill specific prompt placeholders in advance so callers do not need to supply them at `.invoke()` time
- [ ] **C.** To truncate long user inputs to half their token count
- [ ] **D.** To convert a `PydanticOutputParser` into a `StrOutputParser`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.partial()` operates on prompt templates before chain execution and does not skip the LLM step.
- **Option B (Correct):** Both `extraction_template` (`.partial(format_instructions=parser.get_format_instructions())`) and `faq_template` (`.partial(knowledge=faq_knowledge)`) pre-bind static/shared placeholders so `.invoke()` only requires runtime variables like `message` or `question`.
- **Option C (Incorrect):** `.partial()` binds template variable values; it does not truncate text length.
- **Option D (Incorrect):** `.partial()` is a prompt template method and does not alter parser types.

</details>

---

### 11. Question

Which workflows in the lesson use `.partial()` on `ChatPromptTemplate` to bind static context or schema instructions ahead of `.invoke()`? Select every correct statement.

- [ ] **A.** The `SupportTicket` extraction workflow (`format_instructions`)
- [ ] **B.** The CloudNote FAQ assistant workflow (`knowledge`)
- [ ] **C.** The `ReviewInsight` practice workflow (`format_instructions`)
- [ ] **D.** The summarization workflow (`max_sentences`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `extraction_template` calls `.partial(format_instructions=parser.get_format_instructions())`.
- **Option B (Correct):** `faq_template` calls `.partial(knowledge=faq_knowledge)`.
- **Option C (Correct):** `review_template` in Cell 35 of the notebook uses `.partial(format_instructions=parser.get_format_instructions())`.
- **Option D (Incorrect):** `summary_template` intentionally leaves `{max_sentences}` unbound so the caller supplies different sentence limits dynamically at `.invoke()` time.

</details>

---

### 12. Question

What Python type is returned when calling `extraction_chain.invoke({"message": ...})` where `extraction_chain = extraction_template | llm | parser`?

- [ ] **A.** A plain `str` containing JSON text
- [ ] **B.** A Python `dict` with keys `"order_id"`, `"category"`, and `"wants_refund"`
- [ ] **C.** An instance of the `SupportTicket` Pydantic class
- [ ] **D.** A `list` of tuples representing message roles

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A plain `str` is returned by `StrOutputParser`, whereas `PydanticOutputParser` parses the text into a Pydantic object.
- **Option B (Incorrect):** Although Pydantic models can be converted to dicts with `.model_dump()`, `PydanticOutputParser` returns an actual `SupportTicket` instance (`<class '__main__.SupportTicket'>`), not a raw `dict`.
- **Option C (Correct):** Both the notes and Cell 9's output confirm `type(ticket)` is `<class '__main__.SupportTicket'>`.
- **Option D (Incorrect):** Prompt templates format message tuples internally, not the output of `PydanticOutputParser`.

</details>

---

### 13. Question

Why does the lesson compare a parsed `SupportTicket` instance to a Python `list` with `.append()` and `.reverse()` versus `.upload()`?

- [ ] **A.** To demonstrate that `SupportTicket` inherits from Python's built-in `list` class
- [ ] **B.** To illustrate that every object exposes only the attributes and methods defined by its class, so you access fields on `SupportTicket` rather than treating it as text
- [ ] **C.** To show that Pydantic objects automatically reverse their field order before serialization
- [ ] **D.** To explain how `PydanticOutputParser` stores multiple tickets inside a single list

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SupportTicket` inherits from `pydantic.BaseModel`, not `list`.
- **Option B (Correct):** Just as `a.append()` and `a.reverse()` work on a `list` while `a.upload()` fails because `list` does not define it, `ticket` is a typed `SupportTicket` object whose fields (e.g., `ticket.order_id`) must be accessed rather than calling string methods on it.
- **Option C (Incorrect):** Pydantic does not reverse field order.
- **Option D (Incorrect):** A single `extraction_chain.invoke()` call parses one `SupportTicket` object, not a list of tickets.

</details>

---

### 14. Question

In the summarization workflow, why is `{max_sentences}` placed as a placeholder inside the system message instead of hardcoding a number like `1`?

- [ ] **A.** Because LangChain raises a syntax error if a system message contains any digits
- [ ] **B.** So callers can change the maximum summary length (e.g., 1, 2, or 5 sentences) at `.invoke()` time without rewriting the prompt template
- [ ] **C.** Because `StrOutputParser` only parses outputs when `{max_sentences}` is present in the system prompt
- [ ] **D.** So the LLM automatically determines the length of `long_text` in bytes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** System messages can contain digits freely; `{max_sentences}` is used for flexibility, not to avoid a syntax error.
- **Option B (Correct):** Placing `{max_sentences}` in the system message lets you pass different counts (`{"text": long_text, "max_sentences": 1}` or `2` or `5`) at invoke time without editing the template.
- **Option C (Incorrect):** `StrOutputParser` works regardless of what placeholders exist in the prompt template.
- **Option D (Incorrect):** `{max_sentences}` constrains summary sentence count, not byte-length calculation.

</details>

---

### 15. Question

In `ChatPromptTemplate.from_messages(...)`, which statements about prompt placeholders are true according to the lesson? Select every correct statement.

- [ ] **A.** Placeholders can appear inside the `"system"` message as well as the `"user"` message
- [ ] **B.** Any placeholder not pre-filled via `.partial()` must be supplied in the dictionary passed to `.invoke()`
- [ ] **C.** Placeholders are written inside curly braces such as `{text}` and `{max_sentences}`
- [ ] **D.** Only a single placeholder is allowed per `ChatPromptTemplate`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `extraction_template`, `summary_template`, `faq_template`, and `code_gen_template` all place variables inside the `"system"` message alongside user placeholders.
- **Option B (Correct):** Unbound variables such as `text` and `max_sentences` in `summary_template` must be provided in `.invoke({...})`.
- **Option C (Correct):** LangChain `ChatPromptTemplate` uses curly-brace variable syntax (`{knowledge}`, `{question}`, `{columns}`, etc.).
- **Option D (Incorrect):** Multiple placeholders are used in every workflow shown (for example, `code_gen_template` has three: `columns`, `sample_rows`, and `question`).

</details>

---

### 16. Question

What does "grounding" mean in the context of the CloudNote FAQ assistant?

- [ ] **A.** Training a new foundation model from scratch on CloudNote's support logs
- [ ] **B.** Instructing the LLM to answer strictly from the facts supplied in the prompt and admit when an answer is missing from those facts
- [ ] **C.** Connecting the LLM directly to an SQL database via `eval()`
- [ ] **D.** Setting `temperature=0.0` so the model refuses all questions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Grounding operates at prompt/inference time using supplied text rather than training a new model.
- **Option B (Correct):** Grounding provides authoritative facts in the prompt and instructs the LLM to answer using only those facts—saying it does not know and suggesting human support when the facts lack the answer.
- **Option C (Incorrect):** `eval()` is used in the CSV copilot for Pandas expressions, not in the grounded FAQ assistant.
- **Option D (Incorrect):** Temperature controls sampling randomness, whereas grounding is achieved by supplying facts and explicit constraints in the prompt.

</details>

---

### 17. Question

Which real-world analogy is used in the lesson notes to explain how a grounded FAQ assistant works?

- [ ] **A.** A closed-book pop quiz where notes are confiscated
- [ ] **B.** An open-book exam where the student receives the question paper and the textbook and must answer strictly from the textbook
- [ ] **C.** A courtroom cross-examination with no reference documents
- [ ] **D.** A factory assembly line where every worker performs the same welding step

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A closed-book quiz corresponds to relying purely on the LLM's parametric training memory, which fails for private information.
- **Option B (Correct):** The notes compare grounding to an open-book exam: the student (LLM) gets the question and the textbook (`faq_knowledge`) and must answer strictly from the textbook.
- **Option C (Incorrect):** No courtroom analogy appears in the lesson.
- **Option D (Incorrect):** No factory assembly line analogy is used in the notes.

</details>

---

### 18. Question

Why does the lesson note that even LLMs with 7 billion, 100 billion, or 1 trillion parameters still require grounding for business tasks?

- [ ] **A.** Because parameter counts above 100 billion disable Python string parsing
- [ ] **B.** Because private information—such as a confidential contract between Company A and Company B—was never public during pretraining, so the model could guess wrongly from general examples
- [ ] **C.** Because LLMs cannot read English sentences unless `.partial()` is called
- [ ] **D.** Because large parameter models ignore `"user"` messages unless `"system"` messages exceed 1,000 words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Model parameter count has nothing to do with Python string parsing.
- **Option B (Correct):** Regardless of scale (7B, 100B, or 1T parameters), LLMs have never seen private/confidential company data in training; without grounding, they may hallucinate or answer from generic past contracts.
- **Option C (Incorrect):** `.partial()` is merely a convenience for binding prompt variables, not a prerequisite for reading English.
- **Option D (Incorrect):** LLMs process `"user"` messages normally without any 1,000-word system prompt requirement.

</details>

---

### 19. Question

Which instructions are included in `faq_template`'s system prompt to enforce reliable grounding? Select every correct statement.

- [ ] **A.** Assign the assistant's role as a support FAQ assistant for the CloudNote app
- [ ] **B.** Instruct the model to answer using ONLY the facts provided in `{knowledge}`
- [ ] **C.** Instruct the model to say it does not know and suggest contacting human support if the answer is not in the facts
- [ ] **D.** Instruct the model to return a `SupportTicket` JSON object for every FAQ query

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The system prompt opens with `"You are a support FAQ assistant for the CloudNote app."`
- **Option B (Correct):** It explicitly states `"Answer the user's question using ONLY the facts below."`
- **Option C (Correct):** It provides the fallback rule: `"If the answer is not contained in these facts, say you don't know and suggest contacting human support."`
- **Option D (Incorrect):** `faq_chain` uses `StrOutputParser()`, not `PydanticOutputParser(pydantic_object=SupportTicket)`.

</details>

---

### 20. Question

In the CSV copilot workflow, why does the chain ask the LLM to generate a Pandas expression and execute it with `eval()` instead of passing the entire CSV directly to the LLM to compute sums by hand?

- [ ] **A.** LLMs are prohibited from reading numbers inside prompt templates
- [ ] **B.** Generating and executing Pandas code computes exact answers on real DataFrame data rather than relying on the LLM to perform arithmetic in text
- [ ] **C.** `eval()` automatically converts CSV files into Pydantic `BaseModel` schemas
- [ ] **D.** Pandas expressions do not require an API key to call `ChatOpenAI`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Sample rows containing numbers are explicitly passed to the prompt via `{sample_rows}`.
- **Option B (Correct):** The CSV copilot turns a natural-language question into a single line of Pandas code and runs it with `eval()` against the actual DataFrame so computations (sums, counts, aggregations) are exact.
- **Option C (Incorrect):** `eval()` evaluates Python expressions; it does not create Pydantic schemas.
- **Option D (Incorrect):** Generating the Pandas code still invokes `code_gen_chain`, which calls `ChatOpenAI` and requires a valid API key.

</details>

---

### 21. Question

Which pieces of DataFrame context does `ask_csv_copilot(df, question)` pass into `code_gen_chain.invoke(...)`? Select every correct statement.

- [ ] **A.** A comma-separated string of column names (`", ".join(df.columns)`)
- [ ] **B.** The first two rows serialized as a list of dictionaries (`df.head(2).to_dict(orient="records")`)
- [ ] **C.** The natural-language `{question}`
- [ ] **D.** Every row of the entire CSV file converted into XML

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `columns = ", ".join(df.columns)` supplies the schema's column names.
- **Option B (Correct):** `sample_rows = df.head(2).to_dict(orient="records")` supplies 2 sample rows so the LLM sees value types and formatting.
- **Option C (Correct):** `question` is passed to fill `{question}` in the user message.
- **Option D (Incorrect):** Passing every row in XML is never done; only 2 sample rows as Python dicts are included.

</details>

---

### 22. Question

Why does `code_gen_template`'s system prompt explicitly instruct the LLM: "Reply with ONLY the exact Python expression, no explanation, no markdown code fences, no variable assignment"?

- [ ] **A.** Because `StrOutputParser` crashes if it receives markdown backticks
- [ ] **B.** Because the returned string is passed straight into `eval(code, {"df": df, "pd": pd})`, which requires a valid Python expression rather than prose, ```python fences, or `x = ...` statements
- [ ] **C.** Because `ChatOpenAI` charges double per token for markdown fences
- [ ] **D.** Because Pandas raises a `KeyError` whenever a variable assignment appears anywhere in Python

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `StrOutputParser` happily returns any string, including markdown fences or prose; the failure occurs later at `eval()`.
- **Option B (Correct):** Python's `eval()` only evaluates single Python expressions—prose, markdown code fences (```` ```python ````), or assignment statements (`ans = ...`) cause `SyntaxError` in `eval()`.
- **Option C (Incorrect):** Token pricing does not double for markdown backticks.
- **Option D (Incorrect):** Assignments are valid Python statements for `exec()`, not `eval()`; it is `eval()` that rejects statements with `SyntaxError`, not Pandas raising `KeyError`.

</details>

---

### 23. Question

What is the difference between `df["product"].value_counts()` and `df["product"].nunique()` when answering "How many unique products are there?"

- [ ] **A.** `value_counts()` returns a Series mapping each unique product to its frequency count, whereas `nunique()` returns a single integer count of distinct products
- [ ] **B.** `nunique()` returns a DataFrame of duplicate rows, whereas `value_counts()` returns a single integer
- [ ] **C.** `value_counts()` ignores string columns, whereas `nunique()` works only on strings
- [ ] **D.** Both methods return identical scalar integer values in Pandas

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As noted in the lesson, `value_counts()` returns each unique value along with its frequency (more than needed), while `nunique()` is the concise single-line method returning the scalar number of unique values (`5`).
- **Option B (Incorrect):** This reverses and misstates what both methods return.
- **Option C (Incorrect):** Both `value_counts()` and `nunique()` work on string/object columns as well as numeric columns.
- **Option D (Incorrect):** `value_counts()` returns a `Series`, whereas `nunique()` returns an `int`.

</details>

---

### 24. Question

How does a "few-shot prompt" differ from a "zero-shot prompt" in the CSV copilot section of the lesson?

- [ ] **A.** A few-shot prompt sets `temperature=0`, while a zero-shot prompt sets `temperature=1`
- [ ] **B.** A zero-shot prompt contains instructions only, whereas a few-shot prompt includes instructions plus sample question-and-answer pairs showing expected single-line Pandas expressions
- [ ] **C.** A zero-shot prompt uses `PydanticOutputParser`, while a few-shot prompt uses `StrOutputParser`
- [ ] **D.** A few-shot prompt runs `eval()` multiple times until it finds a non-zero answer

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Zero-shot vs few-shot describes whether examples are included in the prompt, not the model's temperature setting.
- **Option B (Correct):** The lesson's comparison table defines zero-shot as "Instructions only" and one-shot/few-shot as "Instructions plus question-and-answer examples" to improve reliability when zero-shot output is wrong.
- **Option C (Incorrect):** Parser selection is independent of zero-shot vs few-shot prompting.
- **Option D (Incorrect):** Few-shot prompting guides generation before `eval()` rather than looping `eval()` blindly.

</details>

---

### 25. Question

According to the "Rule of thumb" at the end of the lesson notes, which tool or technique should you choose for each requirement? Select every correct statement.

- [ ] **A.** Reach for a Pydantic parser (`PydanticOutputParser`) if another external system will consume the output
- [ ] **B.** Ground the prompt in supplied facts if the answer depends on private facts the model never saw
- [ ] **C.** Add few-shot examples as a first fix when a zero-shot code-generation prompt produces wrong Pandas output
- [ ] **D.** Always replace `ChatPromptTemplate` with `eval()` when parsing customer support tickets

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The rule of thumb states: "if another system will consume the output, reach for a Pydantic parser."
- **Option B (Correct):** It also states: "If the answer depends on private facts, ground the prompt in those facts."
- **Option C (Correct):** The zero-shot vs few-shot section explicitly recommends adding a few Q&A examples as the first fix when zero-shot code generation fails.
- **Option D (Incorrect):** Support ticket extraction uses `ChatPromptTemplate`, `ChatOpenAI`, and `PydanticOutputParser`, never `eval()`.

</details>

### 26. Question

In `SupportTicket` and `ReviewInsight`, what purpose does `Field(description="...")` serve?

- [ ] **A.** It encrypts field values before sending them to the OpenAI API
- [ ] **B.** It documents each field's semantics and constraints so `PydanticOutputParser.get_format_instructions()` can guide the LLM on how to populate each key
- [ ] **C.** It specifies which CSV column `pd.read_csv()` should use as the DataFrame index
- [ ] **D.** It disables type checking on `bool` and `Optional[str]` attributes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Field(description=...)` adds schema metadata; it performs no encryption.
- **Option B (Correct):** Pydantic's `Field(description=...)` embeds clear instructions (e.g., `"True if the customer explicitly asks for a refund"`) into the JSON schema generated by `get_format_instructions()`, helping the LLM assign values accurately.
- **Option C (Incorrect):** `pd.read_csv()` does not read Pydantic `Field` descriptions.
- **Option D (Incorrect):** Type validation remains active regardless of `Field(description=...)`.

</details>

---

### 27. Question

Which statements accurately explain the role of the pipe operator `|` in `chain = template | llm | parser`? Select every correct statement.

- [ ] **A.** It composes the prompt template, LLM, and output parser sequentially into a single runnable chain
- [ ] **B.** The formatted prompt output from `template` is passed as input to `llm`
- [ ] **C.** The response object from `llm` is passed as input to `parser`
- [ ] **D.** It runs `template`, `llm`, and `parser` in random order and averages their strings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `video_summary.md` and the notebook show `template | llm | parser` composing the three stages sequentially via LangChain's pipe syntax.
- **Option B (Correct):** `template` formats variables into chat messages and pipes them to `llm`.
- **Option C (Correct):** `llm` returns an AI message object, which is piped into `parser` (`StrOutputParser` or `PydanticOutputParser`).
- **Option D (Incorrect):** Execution is strictly left-to-right sequential, never random or averaged.

</details>

---

### 28. Question

When building `ask_csv_copilot(df, question)`, why does the notebook pass `{"df": df, "pd": pd}` as the second argument to `eval(code, {"df": df, "pd": pd})`?

- [ ] **A.** To restrict `eval` to an explicit globals namespace containing only `df` (bound to the passed DataFrame) and `pd` (bound to Pandas), matching the prompt's `DataFrame named df` instruction
- [ ] **B.** To serialize the entire DataFrame into a JSON file named `pd.json`
- [ ] **C.** To force `eval()` to return a `SupportTicket` object instead of a number
- [ ] **D.** Because Python's `eval()` refuses to execute without at least two string keys in a dictionary

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing `{"df": df, "pd": pd}` binds the local DataFrame (even if named `orders` outside the function) to the name `df` expected by the generated expression and exposes `pd` for Pandas calls.
- **Option B (Incorrect):** No JSON file named `pd.json` is created.
- **Option C (Incorrect):** `eval()` returns whatever the Pandas expression evaluates to (e.g., an integer, float, or Series).
- **Option D (Incorrect):** `eval()` has no two-key minimum requirement; the dictionary explicitly provides `df` and `pd` as the evaluation namespace.

</details>

---

### 29. Question

What subtle naming catch does the lesson notes highlight when testing individual lines of the CSV copilot outside `ask_csv_copilot`?

- [ ] **A.** `pd.read_csv()` always renames `orders.csv` to `df.csv` on disk
- [ ] **B.** The DataFrame loaded in the notebook is named `orders`, whereas the prompt tells the LLM the DataFrame is named `df`, so standalone test lines outside `ask_csv_copilot` must reference `orders`
- [ ] **C.** Column names in `orders` are uppercase when using `eval()`
- [ ] **D.** `df.head(2)` removes the first two rows from `orders` permanently

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `pd.read_csv("orders.csv")` never renames files on disk.
- **Option B (Correct):** Inside `ask_csv_copilot(df, question)`, `eval` binds `"df": df`, so LLM-generated expressions using `df` work; outside the function, the variable is `orders`, so standalone lines like `", ".join(orders.columns)` must use `orders`.
- **Option C (Incorrect):** The column names remain lowercase (`order_id`, `product`, `quantity`, `price_each`).
- **Option D (Incorrect):** `.head(2)` is non-mutating and returns the top 2 rows without altering `orders`.

</details>

---

### 30. Question

Which statements accurately describe the practice review-analysis workflow introduced at the end of the lesson? Select every correct statement.

- [ ] **A.** It defines a Pydantic `BaseModel` (`ReviewInsight`) with `sentiment` and `one_line_summary` fields
- [ ] **B.** It pairs `PydanticOutputParser` with `ChatPromptTemplate` using `.partial(format_instructions=...)`
- [ ] **C.** It iterates over a list of product reviews, invoking `review_chain` once per review
- [ ] **D.** It executes `eval()` on each customer review string as Pandas code

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 35 defines `class ReviewInsight(BaseModel)` with `sentiment` and `one_line_summary`.
- **Option B (Correct):** It creates `parser = PydanticOutputParser(pydantic_object=ReviewInsight)` and binds `format_instructions` with `.partial()`.
- **Option C (Correct):** `analyze_reviews(reviews)` loops `for r in reviews:` and invokes `review_chain.invoke({"review": r})`, appending each `ReviewInsight` to `results`.
- **Option D (Incorrect):** `eval()` is part of the CSV copilot, not the review-analysis workflow.

</details>

---

### 31. Question

Which domains or data types are suggested in the lesson notes for practicing structured extraction and code-generation workflows beyond e-commerce orders and CloudNote FAQs?

- [ ] **A.** A healthcare dataset containing patient IDs
- [ ] **B.** Real-time 3D game physics engines written in C#
- [ ] **C.** Kernel-level Linux device driver assembly
- [ ] **D.** Blockchain proof-of-work mining pools

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The practice section explicitly notes that fluency comes from practicing on varied domains, "such as a healthcare dataset with patient IDs."
- **Option B (Incorrect):** Game physics engines are unrelated to the lesson.
- **Option C (Incorrect):** Kernel drivers are not mentioned in the lesson.
- **Option D (Incorrect):** Blockchain mining is not covered in the lesson.

</details>

---

### 32. Question

When comparing `StrOutputParser` and `PydanticOutputParser`, which scenario justifies choosing `PydanticOutputParser`?

- [ ] **A.** Displaying a free-form narrative summary directly to a human reader in the terminal
- [ ] **B.** Feeding extracted fields (`order_id`, `category`, `wants_refund`) into a downstream ticketing API that expects strict types and JSON keys
- [ ] **C.** Returning a single-line Pandas expression string to pass into `eval()`
- [ ] **D.** Printing a grounded FAQ answer sentence to stdout

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Human-readable summaries use `StrOutputParser`.
- **Option B (Correct):** Whenever an external system consumes the output and requires fixed fields and validated types, `PydanticOutputParser` is the right choice.
- **Option C (Incorrect):** `code_gen_chain` uses `StrOutputParser()` because `eval()` expects a plain Python expression string.
- **Option D (Incorrect):** `faq_chain` uses `StrOutputParser()` to return plain answer text.

</details>

---

### 33. Question

What is stored inside a raw LLM response before an output parser (`StrOutputParser` or `PydanticOutputParser`) processes it?

- [ ] **A.** Only a Python integer representing token count
- [ ] **B.** A complex message object (similar to a dictionary) containing the generated text content alongside metadata
- [ ] **C.** A compiled Pandas DataFrame
- [ ] **D.** A `.csv` file handle

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Raw LLM responses contain text content and metadata, not merely a single integer.
- **Option B (Correct):** Both the notes and `video_summary.md` describe the raw LLM response as a complex object containing the generated text plus additional metadata, which `StrOutputParser` strips down to just the text content.
- **Option C (Incorrect):** LLMs return AI message objects, not DataFrames.
- **Option D (Incorrect):** No file handle is returned by `ChatOpenAI`.

</details>

---

### 34. Question

Which techniques are mentioned in the lesson notes for printing each sentence of a multi-sentence summary on its own line in Python? Select every correct statement.

- [ ] **A.** Using the newline character `\n`
- [ ] **B.** Using the `end` parameter of `print()`
- [ ] **C.** Using regular expressions (regex)
- [ ] **D.** Wrapping `summary` inside `PydanticOutputParser`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The notes explicitly list `\n` as a way to put each sentence on its own line.
- **Option B (Correct):** Cell 16 uses `print(summary, end="")`, and the notes explicitly mention the `end` parameter of `print`.
- **Option C (Correct):** The notes mention regular expressions as an option for splitting/formatting sentences onto separate lines.
- **Option D (Incorrect):** `PydanticOutputParser` parses structured schemas, not line-by-line printing of free-text summaries.

</details>

---

### 35. Question

Why might a grounded CloudNote FAQ chain built with `gpt-4o-mini` occasionally return `"I don't know"` for a question whose answer IS present in `faq_knowledge` (such as the Windows desktop app question)?

- [ ] **A.** Because `.partial()` deletes the `knowledge` string after the first `.invoke()` call
- [ ] **B.** Because LLM outputs can vary across runs, and `gpt-4o-mini` is an older/smaller model that may occasionally miss or misread a fact in the prompt
- [ ] **C.** Because `StrOutputParser` replaces every sentence containing `"Windows"` with `"I don't know"`
- [ ] **D.** Because `faq_knowledge` must be sorted alphabetically for `ChatOpenAI` to read it

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.partial()` persists on the template across any number of `.invoke()` calls.
- **Option B (Correct):** The notes explicitly warn: on some runs the Windows question got `"I don't know"` while other runs answered correctly, noting `gpt-4o-mini` is an older model and identical answers every run shouldn't be assumed.
- **Option C (Incorrect):** `StrOutputParser` passes through whatever text the LLM generated without censoring keywords.
- **Option D (Incorrect):** Prompt bullet points do not need alphabetical sorting.

</details>

---

### 36. Question

A developer runs `ticket = extraction_chain.invoke({"message": "My order A1092 arrived broken. I want my money back, please."})` and then calls `ticket.upper()`. What happens and why?

- [ ] **A.** It returns `"ORDER_ID='A1092'..."` in uppercase
- [ ] **B.** It raises an `AttributeError` because `ticket` is a `SupportTicket` Pydantic object, not a Python `str`, and `SupportTicket` defines no `.upper()` method
- [ ] **C.** It converts `category` from `"product_defect"` to `"PRODUCT_DEFECT"`
- [ ] **D.** It retries the OpenAI call with uppercase system instructions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ticket` is not a string, so `.upper()` cannot run on it.
- **Option B (Correct):** As warned in the notes ("Watch out for: treating the parsed ticket like text"), `ticket` is an instance of `SupportTicket` (`BaseModel`) and only supports its class fields/methods (`ticket.order_id`, `ticket.category`, `ticket.wants_refund`), not string methods like `.upper()`.
- **Option C (Incorrect):** Calling `.upper()` on the `SupportTicket` instance itself fails rather than mutating `category`.
- **Option D (Incorrect):** Method calls on a returned Pydantic object never trigger new LLM requests.

</details>

---

### 37. Question

A customer writes: `"I am just checking when my package will arrive, no order number handy."` Which field values should `extraction_chain` extract into `SupportTicket`?

- [ ] **A.** `order_id="handy"`, `category="other"`, `wants_refund=True`
- [ ] **B.** `order_id=None`, `category="shipping"`, `wants_refund=False`
- [ ] **C.** `order_id=""`, `category="refund"`, `wants_refund=True`
- [ ] **D.** `order_id=None`, `category="billing"`, `wants_refund=False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"handy"` is not an order ID, and the customer did not ask for a refund.
- **Option B (Correct):** Both the notes table and Cell 10 output show `order_id=None`, `category='shipping'`, and `wants_refund=False` because no order ID was given, the inquiry is about package arrival, and no refund was requested.
- **Option C (Incorrect):** `order_id` is `None` (not `""`), and the message is about shipping, not a refund.
- **Option D (Incorrect):** Package arrival relates to `"shipping"`, not `"billing"`.

</details>

---

### 38. Question

A customer sends the message: `"My order #A1092 arrived broken, but please just send a replacement—no refund needed."` Using the `Field` descriptions in `SupportTicket`, what should `wants_refund` evaluate to?

- [ ] **A.** `True`, because any broken item implies a refund
- [ ] **B.** `False`, because `wants_refund` is `True` only if the customer explicitly asks for a refund
- [ ] **C.** `None`, because `wants_refund` is `Optional[bool]`
- [ ] **D.** `"no"`, because `wants_refund` is a `Literal` string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A broken item alone does not mean a refund was requested when the customer asks for a replacement instead.
- **Option B (Correct):** The schema explicitly defines `wants_refund: bool = Field(description="True if the customer explicitly asks for a refund")`; explicitly declining a refund yields `False`.
- **Option C (Incorrect):** `wants_refund` is typed as `bool`, not `Optional[bool]`.
- **Option D (Incorrect):** `wants_refund` is a Boolean (`True`/`False`), not a string.

</details>

---

### 39. Question

Suppose a `SupportTicket` class uses `category: Literal["shipping", "refund", "product_defect", "billing", "other"]`, and an LLM returns JSON with `"category": "warranty"`. What occurs when `PydanticOutputParser` parses that output?

- [ ] **A.** `PydanticOutputParser` raises a parsing/validation error because `"warranty"` is not one of the five `Literal` values
- [ ] **B.** Pydantic creates a sixth `Literal` option `"warranty"` dynamically
- [ ] **C.** `PydanticOutputParser` silently drops the `category` attribute from the returned object
- [ ] **D.** `category` is automatically coerced to `None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Literal` acts as strict validation; any value outside the five permitted literals triggers a validation error during parsing.
- **Option B (Incorrect):** Python `Literal` types are fixed at class definition time and never expand dynamically at runtime.
- **Option C (Incorrect):** Required fields cannot be silently dropped.
- **Option D (Incorrect):** `category` is not `Optional` and is never coerced to `None`.

</details>

---

### 40. Question

In a ticketing pipeline, why does `extraction_template` bind `format_instructions` via `.partial(...)` instead of requiring callers to pass `format_instructions` on every `.invoke()` call? Select every correct statement.

- [ ] **A.** Because `format_instructions` depends only on the static `SupportTicket` schema and remains identical across all customer messages
- [ ] **B.** So application code only has to supply `{"message": ...}` at `.invoke()` time
- [ ] **C.** Because callers might accidentally omit or alter schema instructions if passed manually each time
- [ ] **D.** Because `.partial()` encrypts `format_instructions` so the LLM cannot read them

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `parser.get_format_instructions()` is derived once from `SupportTicket` and does not change per customer message.
- **Option B (Correct):** Pre-filling `{format_instructions}` leaves `{message}` as the only runtime parameter needed in `.invoke({"message": ...})`.
- **Option C (Correct):** Keeping static schema instructions inside `.partial()` simplifies call sites and avoids repetitive boilerplate or accidental mismatches.
- **Option D (Incorrect):** The LLM must read `format_instructions` in plaintext inside the system prompt in order to follow the JSON schema.

</details>

---

### 41. Question

An engineering team currently calls `summary_chain.invoke({"text": article, "max_sentences": 1})` and now wants 5-sentence summaries instead. What is the cleanest change required?

- [ ] **A.** Rewrite `summary_template`'s system prompt string and rebuild `summary_chain`
- [ ] **B.** Pass `{"text": article, "max_sentences": 5}` to `summary_chain.invoke(...)` without modifying `summary_template`
- [ ] **C.** Swap `StrOutputParser()` for `PydanticOutputParser`
- [ ] **D.** Change `ChatOpenAI(temperature=0.7)` to `temperature=5.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Rewriting the template defeats the purpose of having `{max_sentences}` as a placeholder.
- **Option B (Correct):** As explained in the notes, you do not edit the system prompt—you simply pass a different `max_sentences` value at invoke time.
- **Option C (Incorrect):** Swapping parsers changes the output type, not the sentence limit.
- **Option D (Incorrect):** Temperature controls sampling randomness (and 5.0 is invalid/unrelated), not sentence count.

</details>

---

### 42. Question

A teammate builds `summary_chain` using `summary_template` (which has `{max_sentences}` and `{text}` placeholders without `.partial()`) and runs `summary_chain.invoke({"text": long_text})`. What happens?

- [ ] **A.** LangChain automatically defaults `max_sentences` to `1`
- [ ] **B.** LangChain raises a `KeyError` (missing input variable error) because `max_sentences` was neither pre-filled with `.partial()` nor passed to `.invoke()`
- [ ] **C.** The LLM returns an empty string `""`
- [ ] **D.** `StrOutputParser` fills `{max_sentences}` with `len(long_text)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ChatPromptTemplate` does not invent default values for unbound placeholders.
- **Option B (Correct):** Every unbound placeholder in `summary_template` (`max_sentences` and `text`) must be supplied in the `.invoke()` input dictionary; omitting `max_sentences` raises a missing-variable `KeyError`.
- **Option C (Incorrect):** Template formatting fails before any LLM call is made.
- **Option D (Incorrect):** `StrOutputParser` only runs after the LLM and never populates prompt placeholders.

</details>

---

### 43. Question

Which user questions asked to the grounded CloudNote `faq_chain` should result in `"I don't know"` and a suggestion to contact human support, given the five facts in `faq_knowledge`? Select every correct statement.

- [ ] **A.** `"Do you support exporting to Microsoft Word?"`
- [ ] **B.** `"What is the CEO's personal phone number?"`
- [ ] **C.** `"How much is the Pro plan?"`
- [ ] **D.** `"Does CloudNote offer an enterprise SLA with 99.99% uptime?"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `faq_knowledge` mentions exporting to PDF only, not Microsoft Word; Cell 21 confirms this triggers `"I don't know. Please contact human support for assistance."`
- **Option B (Correct):** No executive contact information exists in `faq_knowledge`, so the grounded bot must decline and direct to human support.
- **Option C (Incorrect):** The first bullet of `faq_knowledge` explicitly states the Pro plan costs 499 rupees per month, billed monthly or annually.
- **Option D (Incorrect):** Uptime SLAs are not covered anywhere in the five `faq_knowledge` facts, triggering the fallback.

</details>

---

### 44. Question

A company wants an AI assistant to answer employee questions about a confidential, never-published merger contract between Company A and Company B. Which approach from the lesson prevents the LLM from guessing based on unrelated public contracts?

- [ ] **A.** Rely on a 1-trillion-parameter model with an empty system prompt
- [ ] **B.** Ground the prompt by injecting the confidential contract text via a `{knowledge}` placeholder (or `.partial()`) and instructing the LLM to answer ONLY from those supplied facts
- [ ] **C.** Ask the LLM to generate Pandas code and run `eval()` on the contract PDF
- [ ] **D.** Use `StrOutputParser()` without a prompt template

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Even 1T-parameter models have never seen private contracts in pretraining and will hallucinate or answer from generic examples.
- **Option B (Correct):** The notes explicitly use the Company A / Company B confidential contract example to motivate grounding: handing the private data directly to the LLM in the prompt and restricting answers to those facts.
- **Option C (Incorrect):** `eval()` executes Pandas expressions on DataFrames, not prose contracts.
- **Option D (Incorrect):** `StrOutputParser()` only extracts response text; it does not supply private knowledge.

</details>

---

### 45. Question

A developer runs the CloudNote notebook and receives an OpenAI/OpenRouter authentication error (e.g., expired API key or missing `OPENROUTER_API_KEY`). Which actions resolve this according to the lesson? Select every correct statement.

- [ ] **A.** Generate a new valid API key and configure it in the environment or Colab `userdata` secrets
- [ ] **B.** Verify `OPENROUTER_API_KEY` is present and non-empty before constructing `ChatOpenAI`
- [ ] **C.** Replace `PydanticOutputParser` with `StrOutputParser` to bypass authentication
- [ ] **D.** Set `max_sentences=0` in `summary_chain`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Both the notes ("an OpenAI authentication error from an expired API key is fixed by generating and using a new key") and `video_summary.md` ("Verify API keys and handle authentication errors") highlight replacing expired/invalid keys.
- **Option B (Correct):** Cell 2 explicitly checks Colab `userdata` / `os.environ.get("OPENROUTER_API_KEY")` and raises `ValueError` if missing.
- **Option C (Incorrect):** Output parsers operate locally after the API call and cannot bypass API authentication.
- **Option D (Incorrect):** Prompt placeholders have nothing to do with API key authentication.

</details>

---

### 46. Question

In `ask_csv_copilot(orders, "What is the total sum of revenue if revenue is quantity times price_each?")`, the LLM generates `df['quantity'] * df['price_each'].sum()`. Why does this produce a completely wrong result?

- [ ] **A.** Because `orders` uses string data types for `quantity` and `price_each`
- [ ] **B.** Because `.sum()` has higher operator precedence than `*`, so Python sums `df['price_each']` first into a scalar and multiplies every row's `quantity` by that total, returning a Series instead of summing row-wise revenues
- [ ] **C.** Because `eval()` cannot multiply two Pandas Series together
- [ ] **D.** Because `df` is undefined inside `eval(code, {"df": df, "pd": pd})`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The notes explicitly confirm the columns were NOT strings (`quantity` is int and `price_each` is int/float).
- **Option B (Correct):** Without parentheses around `(df['quantity'] * df['price_each'])`, Python evaluates `df['price_each'].sum()` first (`128574.0` in the notebook) and multiplies `df['quantity']` by that scalar, yielding a 12-row Series instead of scalar revenue `142400.0`.
- **Option C (Incorrect):** `eval()` evaluates `(df['quantity'] * df['price_each']).sum()` properly once parenthesized.
- **Option D (Incorrect):** `"df": df` is explicitly passed in the globals dictionary to `eval()`.

</details>

---

### 47. Question

Suppose the LLM ignores the instruction `"no markdown code fences"` in `code_gen_template` and returns the string:

```python
"```python\n(df['quantity'] * df['price_each']).sum()\n```"
```

What happens when `ask_csv_copilot` runs `eval(code, {"df": df, "pd": pd})`?

- [ ] **A.** Python's `eval()` strips markdown backticks automatically and returns `142400.0`
- [ ] **B.** `eval()` raises a `SyntaxError` because triple backticks are invalid Python expression syntax
- [ ] **C.** `StrOutputParser` executes the code inside the fence before returning
- [ ] **D.** Pandas evaluates only the second line and ignores the backticks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.strip()` only removes leading/trailing whitespace, not markdown backtick fences (` ```python `).
- **Option B (Correct):** Passing markdown code fences directly to `eval()` causes a Python `SyntaxError`, which is precisely why `code_gen_template` forbids markdown fences, prose explanations, and variable assignments.
- **Option C (Incorrect):** `StrOutputParser` never executes code.
- **Option D (Incorrect):** Python parses the entire string passed to `eval()`, failing on the opening backticks.

</details>

---

### 48. Question

Suppose the LLM returns `total = (df['quantity'] * df['price_each']).sum()` instead of `(df['quantity'] * df['price_each']).sum()` to `ask_csv_copilot`. What happens at the `eval(code, {"df": df, "pd": pd})` step?

- [ ] **A.** It returns `142400.0` and binds `total` in `df`
- [ ] **B.** It raises a `SyntaxError` because assignment (`=`) is a Python statement, whereas `eval()` only evaluates expressions
- [ ] **C.** It returns `None` without error
- [ ] **D.** It modifies `orders.csv` on disk

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `eval()` cannot execute assignment statements.
- **Option B (Correct):** Python's `eval()` rejects statements such as `total = ...` with a `SyntaxError`, which is why the system prompt explicitly states `"no variable assignment"`.
- **Option C (Incorrect):** `eval()` raises `SyntaxError` rather than returning `None`.
- **Option D (Incorrect):** No file on disk is modified.

</details>

---

### 49. Question

When the zero-shot `code_gen_chain` generates buggy Pandas code (like `df['quantity'] * df['price_each'].sum()` or an unexpected `0`), which remedies are discussed across the lesson notes and video summary? Select every correct statement.

- [ ] **A.** Add few-shot question-and-answer examples to the system prompt showing exact single-line Pandas expressions
- [ ] **B.** Adjust `temperature` (e.g., trying `0.7`) and re-run, or note that an older model like `gpt-4o-mini` can make syntax/logic mistakes
- [ ] **C.** Verify and inspect the printed generated code before trusting the `eval()` result
- [ ] **D.** Replace `eval()` with `PydanticOutputParser` so Pandas expressions run without Python

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both the notes and `video_summary.md` explicitly prescribe adding few-shot Q&A examples when zero-shot code generation fails.
- **Option B (Correct):** The notes mention trying `temperature=0.7` and re-running, as well as recognizing `gpt-4o-mini`'s limitations as an older model.
- **Option C (Correct):** `ask_csv_copilot` prints `"Generated code:"` specifically so the developer can inspect the expression (and Cell 33 verifies `(orders['quantity'] * orders['price_each']).sum()` manually).
- **Option D (Incorrect):** `PydanticOutputParser` validates structured JSON objects and cannot execute Pandas expressions.

</details>

---

### 50. Question

Which few-shot example pair would directly fix the operator-precedence mistake observed in the CSV copilot when computing total revenue across rows?

- [ ] **A.** Question: `"What is the total revenue?"` -> Answer: `df['quantity'] * df['price_each'].sum()`
- [ ] **B.** Question: `"What is the total revenue?"` -> Answer: `(df['quantity'] * df['price_each']).sum()`
- [ ] **C.** Question: `"What is the total revenue?"` -> Answer: `df['product'].value_counts()`
- [ ] **D.** Question: `"What is the total revenue?"` -> Answer: `rev = df['quantity'].sum()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This reproduces the exact operator-precedence bug from Cell 30.
- **Option B (Correct):** Parenthesizing `(df['quantity'] * df['price_each']).sum()` computes row-wise products first and then sums the resulting Series into the scalar total revenue.
- **Option C (Incorrect):** `value_counts()` counts product occurrences, not revenue.
- **Option D (Incorrect):** Using `rev = ...` violates the `"no variable assignment"` rule and ignores `price_each`.

</details>

### 51. Question

A CloudNote user asks the grounded `faq_chain`: `"How do I export my notes to PDF and where do I delete my account?"` Based strictly on `faq_knowledge`, which details should the grounded assistant include? Select every correct statement.

- [ ] **A.** Exporting to PDF is available from `Settings > Export`
- [ ] **B.** Account deletion is requested from `Settings > Account > Delete Account`
- [ ] **C.** Account deletion takes up to 7 days to fully process
- [ ] **D.** Account deletion takes 24 hours and exports automatically to Microsoft Word

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Fact 2 in `faq_knowledge` states: "CloudNote supports exporting notes to PDF from the Settings > Export menu."
- **Option B (Correct):** Fact 5 states: "Account deletion can be requested from Settings > Account > Delete Account..."
- **Option C (Correct):** Fact 5 specifies "...and takes up to 7 days to fully process."
- **Option D (Incorrect):** Neither 24-hour deletion nor Microsoft Word export appears in `faq_knowledge`.

</details>

---

### 52. Question

A user asks the grounded CloudNote FAQ assistant: `"How do I reset my forgotten password?"` Which response adheres strictly to `faq_knowledge`?

- [ ] **A.** `"Click the 'Forgot password' link on the login screen, which sends a reset email."`
- [ ] **B.** `"Contact human support immediately because password resets are not supported."`
- [ ] **C.** `"Go to Settings > Export > Reset Password and wait 7 days."`
- [ ] **D.** `"Use your Pro plan 499 rupees billing ID on the Windows desktop app."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Fact 4 of `faq_knowledge` states: "Password resets are done via the 'Forgot password' link on the login screen, which sends a reset email."
- **Option B (Incorrect):** Password reset IS documented in `faq_knowledge`, so it should be answered rather than deferred.
- **Option C (Incorrect):** `Settings > Export` is for PDF export, and 7 days applies to account deletion.
- **Option D (Incorrect):** CloudNote has no native Windows desktop app yet, and password reset does not use a billing ID.

</details>

---

### 53. Question

Suppose a product team updates CloudNote's Pro plan price from `499 rupees per month` to `599 rupees per month` in `faq_knowledge` AFTER `faq_template` was already constructed with `.partial(knowledge=faq_knowledge)`. What happens if they invoke `faq_chain` without rebuilding `faq_template`?

- [ ] **A.** `faq_template` automatically detects changes to the Python variable `faq_knowledge` and uses `599`
- [ ] **B.** `faq_chain` continues using the previously bound `499` string because `.partial(knowledge=faq_knowledge)` captured the string object at template creation time
- [ ] **C.** LangChain raises a `RuntimeError` complaining about stale strings
- [ ] **D.** `StrOutputParser` rewrites `499` to `599` dynamically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python strings are immutable, and `.partial(knowledge=...)` stores the string value passed when `.partial()` was called, not a live reference to the global variable name `faq_knowledge`.
- **Option B (Correct):** Reassigning `faq_knowledge = "..."` creates a new string object; `faq_template` (and `faq_chain`) still holds the old string unless `faq_template` and `faq_chain` are recreated.
- **Option C (Incorrect):** No `RuntimeError` is raised; the chain simply uses the older text.
- **Option D (Incorrect):** `StrOutputParser` has no awareness of updated FAQ strings.

</details>

---

### 54. Question

Why does `summary_template` explicitly tell the LLM: `"Do not add information not present in the original text."`?

- [ ] **A.** To prevent the model from hallucinating or extrapolating policy details (such as extra benefits or deadlines) not stated in `{text}`
- [ ] **B.** To force `StrOutputParser` to return a `SupportTicket` object
- [ ] **C.** To make `print(summary, end="")` append a newline automatically
- [ ] **D.** To allow `max_sentences` to exceed the number of sentences in `{text}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Just like grounding in `faq_template`, this constraint instructs the summarization assistant to stay faithful to `{text}` (e.g., CloudNote's 90-day probation, 5-day manager approval, 10-day equipment return) without inventing outside facts.
- **Option B (Incorrect):** `summary_chain` uses `StrOutputParser()`, not `PydanticOutputParser`.
- **Option C (Incorrect):** `end=""` is a Python `print()` argument unrelated to prompt wording.
- **Option D (Incorrect):** `{max_sentences}` sets an upper bound ("at most {max_sentences} sentences"), not a requirement to invent content.

</details>

---

### 55. Question

A developer inspects the output of `ask_csv_copilot(orders, "How many uniwue products are there?")` (containing the typo `"uniwue"`) in Cell 34 and sees `Generated code: df['product'].nunique()` and `Answer: 5`. Why did the chain still succeed despite the typo?

- [ ] **A.** Python's `eval()` includes a built-in English spellchecker
- [ ] **B.** The LLM inferred the intended meaning (`"unique"`) from the prompt context and column schema `{columns}`, generating valid Pandas code `df['product'].nunique()`
- [ ] **C.** `df.head(2).to_dict(orient="records")` automatically corrected the user's string before calling `code_gen_chain`
- [ ] **D.** `StrOutputParser` runs regex spell-correction on `{question}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `eval()` executes Python expressions strictly and performs no spellchecking.
- **Option B (Correct):** LLMs handle minor user typos like `"uniwue"` naturally in `{question}`, producing the exact `df['product'].nunique()` expression evaluated to `5`.
- **Option C (Incorrect):** `sample_rows` only supplies DataFrame rows, not spellchecking for `{question}`.
- **Option D (Incorrect):** `StrOutputParser` only runs on the LLM's response, not on `{question}`.

</details>

---

### 56. Question

In `ask_csv_copilot(df, question)`, why does the function send `df.head(2).to_dict(orient="records")` (`sample_rows`) in addition to `columns` instead of sending only column names? Select every correct statement.

- [ ] **A.** Sample rows show the LLM concrete data types and formatting (e.g., integers/floats for `quantity` and `price_each`, product names like `"Notebook"` and `"Pen"`)
- [ ] **B.** Seeing 2 records helps the LLM write accurate column references and filtering/aggregation logic without needing the entire CSV in the prompt
- [ ] **C.** Sending only 2 rows keeps prompt token usage bounded even if `df` grows to thousands of rows
- [ ] **D.** `df.head(2)` is required because `eval()` can only process two rows at a time

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Example rows clarify whether prices are numeric (`50.0`, `8.0`) or formatted currency strings (`"$50"`), and how product labels are capitalized.
- **Option B (Correct):** Combining schema (`{columns}`) with 2 sample dictionaries (`{sample_rows}`) gives enough context for accurate Pandas code generation.
- **Option C (Correct):** Sending 2 sample rows avoids blowing up the LLM context window on large tables while `eval()` runs on the full `df`.
- **Option D (Incorrect):** `eval()` executes against the full `df` (all 12 rows in the notebook, or all 5 rows in the notes), not just 2 rows.

</details>

---

### 57. Question

A developer notices a difference between `SupportTicket` in the lesson notes and `SupportTicket` in the notebook (`Cell 4`): the notes use `category: Literal["shipping", "refund", "product_defect", "billing", "other"]`, while Cell 4 uses `category: str = Field(description="One of: shipping, refund, product_defect, billing, other")`. What is the practical edge-case difference between the two?

- [ ] **A.** With `Literal[...]`, Pydantic strictly rejects any category outside the 5 listed strings; with `category: str`, Pydantic accepts any string (even `"warranty"` or `"Shipping"`), relying solely on the LLM obeying the description
- [ ] **B.** `category: str` makes `SupportTicket.model_fields.keys()` return an empty list
- [ ] **C.** `Literal[...]` converts `wants_refund` into a string automatically
- [ ] **D.** `category: str` disables `PydanticOutputParser.get_format_instructions()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Literal[...]` enforces hard schema validation at parse time, whereas `str` with a `Field(description=...)` only provides prompt guidance and will validate any arbitrary string returned by the LLM.
- **Option B (Incorrect):** Cell 4 prints `dict_keys(['order_id', 'category', 'wants_refund'])`, showing all 3 fields are registered.
- **Option C (Incorrect):** `Literal` on `category` does not change `wants_refund`'s `bool` type.
- **Option D (Incorrect):** `get_format_instructions()` still works normally with `str` fields and includes the `Field` description.

</details>

---

### 58. Question

In Cell 9, the customer wrote `"Hi, my order #A1092 arrived broken. I want my money back, please."`, and the model extracted `order_id='A1092'` (stripping the `#` symbol). Suppose a downstream database lookup strictly requires no `#` prefix, but on another run the LLM outputs `order_id='#A1092'`. Why is this possible with `order_id: Optional[str]`?

- [ ] **A.** Because `Optional[str]` accepts any string format (`"A1092"` or `"#A1092"`) unless further constrained by the `Field` description, examples, or a custom Pydantic validator
- [ ] **B.** Because `PydanticOutputParser` always strips `#` characters from every Python string
- [ ] **C.** Because `ChatOpenAI` with `temperature=0.7` converts strings to integers
- [ ] **D.** Because `StrOutputParser` removes punctuation before `PydanticOutputParser` runs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `Optional[str]` only validates that the value is a `str` or `None`; formatting conventions like omitting `#` depend on LLM behavior unless explicitly specified or validated.
- **Option B (Incorrect):** `PydanticOutputParser` does not strip `#` automatically.
- **Option C (Incorrect):** `temperature=0.7` introduces sampling variation (making formatting differences across runs more likely), not integer conversion.
- **Option D (Incorrect):** `extraction_chain` pipes `llm` straight into `PydanticOutputParser`, not `StrOutputParser`.

</details>

---

### 59. Question

If an engineer changes `ReviewInsight` in Cell 35 from `sentiment: str = Field(description="One of: positive, negative, mixed")` to `sentiment: Literal["positive", "negative", "mixed"]`, what improvement does the workflow gain?

- [ ] **A.** `PydanticOutputParser` guarantees via schema validation that no review can silently return an unexpected label like `"neutral"` or `"very happy"`
- [ ] **B.** `analyze_reviews` stops looping over `sample_reviews` and runs in zero LLM calls
- [ ] **C.** `review_chain` no longer needs `ChatPromptTemplate`
- [ ] **D.** `ReviewInsight` automatically generates Pandas code for `orders.csv`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Replacing `str` with `Literal["positive", "negative", "mixed"]` turns a soft prompt suggestion into strict Pydantic enum validation, catching out-of-vocabulary sentiments at parse time.
- **Option B (Incorrect):** `analyze_reviews` still iterates over every review and calls `review_chain.invoke(...)`.
- **Option C (Incorrect):** `review_template` is still required in `review_chain`.
- **Option D (Incorrect):** `ReviewInsight` parses review sentiments and summaries, unrelated to `orders.csv`.

</details>

---

### 60. Question

Consider a production deployment of `ask_csv_copilot(df, question)` where untrusted end users can type arbitrary `{question}` strings. Why does calling `eval(code, {"df": df, "pd": pd})` pose an operational risk if the LLM is tricked into outputting arbitrary Python expressions?

- [ ] **A.** `eval()` executes the generated string as live Python code in the application process, so an adversarial prompt could cause unwanted code execution or unexpected errors unless expression execution is sandboxed or validated
- [ ] **B.** `eval()` deletes the `ChatOpenAI` API key after one execution
- [ ] **C.** `eval()` converts every DataFrame column to `Literal` types
- [ ] **D.** `eval()` sends the entire `orders.csv` file to OpenRouter's `base_url`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `eval()` runs arbitrary Python expressions returned by the LLM (and Python builtins remain accessible unless `__builtins__` is restricted), prompt injection or malformed output can trigger errors (`SyntaxError`, `NameError`) or unsafe expression evaluation.
- **Option B (Incorrect):** `eval()` has no effect on stored API keys.
- **Option C (Incorrect):** `eval()` does not convert DataFrame dtypes to `Literal`.
- **Option D (Incorrect):** `eval()` runs locally after the LLM call completes.

</details>

---

### 61. Question

A developer runs `code_gen_chain.invoke(...)` for `"What is the total revenue?"` and `ask_csv_copilot` prints `Generated code: df['quantity'] * df['price_each'].sum()`, followed by a multi-row Pandas Series instead of a single number. Without changing the prompt yet, what quick check in the notebook confirms the true total revenue?

- [ ] **A.** Evaluating `(orders['quantity'] * orders['price_each']).sum()` directly in Python, as shown in Cell 33
- [ ] **B.** Calling `orders['product'].nunique()`
- [ ] **C.** Calling `orders.head(2).to_dict(orient="records")`
- [ ] **D.** Passing `orders` into `PydanticOutputParser`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 33 explicitly runs `(orders['quantity'] * orders['price_each']).sum()` to verify the true total revenue (`np.float64(142400.0)` in the notebook; `14240` in the 5-row notes table).
- **Option B (Incorrect):** `nunique()` counts unique products (`5`), not total revenue.
- **Option C (Incorrect):** `head(2).to_dict(orient="records")` only inspects the first two rows.
- **Option D (Incorrect):** `PydanticOutputParser` parses LLM text outputs, not DataFrames.

</details>

---

### 62. Question

A student tries to run `print(", ".join(df.columns))` in a standalone notebook cell right after `orders = pd.read_csv("orders.csv")`, and Python raises `NameError: name 'df' is not defined`. Why did this happen?

- [ ] **A.** `pd.read_csv` failed to load `orders.csv`
- [ ] **B.** The DataFrame variable in the notebook scope is named `orders`, while `df` only exists inside `ask_csv_copilot`'s parameter scope and `eval`'s globals dictionary
- [ ] **C.** `.columns` cannot be passed to `", ".join(...)` in Pandas
- [ ] **D.** `StrOutputParser` deleted `df` from memory

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `orders` was loaded successfully; `df` was simply never assigned in global notebook scope.
- **Option B (Correct):** The notes explicitly warn about this catch: standalone test lines must use `orders` (e.g., `", ".join(orders.columns)`), because `df` is only used inside `ask_csv_copilot(df, question)`.
- **Option C (Incorrect):** `orders.columns` yields string column names that `", ".join(...)` joins cleanly into `"order_id, product, quantity, price_each"`.
- **Option D (Incorrect):** `StrOutputParser` does not delete variables from Python's namespace.

</details>

---

### 63. Question

Suppose a teammate builds a healthcare extraction workflow (inspired by the notes' practice suggestion) with a Pydantic model `PatientNote` containing `patient_id: str`, `follow_up_required: bool`, and `department: Literal["cardiology", "neurology", "general"]`. Which pipeline setup mirrors the lesson's structured extraction pattern? Select every correct statement.

- [ ] **A.** Create `parser = PydanticOutputParser(pydantic_object=PatientNote)`
- [ ] **B.** Build `ChatPromptTemplate.from_messages([...]).partial(format_instructions=parser.get_format_instructions())`
- [ ] **C.** Compose `patient_chain = template | llm | parser` and access attributes like `result.patient_id`
- [ ] **D.** Use `StrOutputParser()` and run `eval()` on the clinical note text

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `PydanticOutputParser` wraps the domain `BaseModel` (`PatientNote`).
- **Option B (Correct):** `.partial(format_instructions=parser.get_format_instructions())` pre-binds schema instructions in the prompt template.
- **Option C (Correct):** The chain follows `template | llm | parser` and yields a typed `PatientNote` object whose fields are accessed directly.
- **Option D (Incorrect):** Clinical text extraction requires structured parsing, not `eval()` code execution.

</details>

---

### 64. Question

When `summary_chain.invoke({"text": long_text, "max_sentences": 2})` executes in Cell 16, `print(summary, end="")` outputs text ending with two periods (`"...employment termination.."`). Which explanation accurately accounts for this behavior?

- [ ] **A.** `print(..., end="")` suppressed Python's trailing newline `\n`, and the LLM's generated string itself ended with two periods
- [ ] **B.** `StrOutputParser` always appends an extra period to every two-sentence summary
- [ ] **C.** `end=""` tells Python `print()` to append `"."` instead of `"\n"`
- [ ] **D.** `max_sentences=2` instructs `ChatPromptTemplate` to double every punctuation mark

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 16, `print(summary, end="")` simply prevents `print()` from adding a trailing newline; the `..` came from the raw text returned by the LLM.
- **Option B (Incorrect):** `StrOutputParser` extracts the LLM's content verbatim without appending punctuation.
- **Option C (Incorrect):** `end=""` appends an empty string, not a period.
- **Option D (Incorrect):** `{max_sentences}` only fills the system prompt's sentence-count instruction.

</details>

---

### 65. Question

A developer runs `ask_csv_copilot(orders, "What is the total revenue?")` with `temperature=0.0` versus `temperature=0.7`. According to the lesson notes, why might someone test `temperature=0.7` when the copilot produces a wrong answer (like `0`) on the first run?

- [ ] **A.** Higher temperature introduces randomness so re-running can sample a different, potentially valid Pandas expression instead of repeating the same deterministic mistake
- [ ] **B.** `temperature=0.7` automatically enables few-shot examples inside `ChatOpenAI`
- [ ] **C.** `temperature=0.7` forces `eval()` to ignore operator precedence
- [ ] **D.** `temperature=0.7` upgrades `gpt-4o-mini` to a 1-trillion-parameter model

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes mention that when the first revenue run produced a wrong answer, one attempt was changing `temperature` to `0.7` and re-running the chain—though adding few-shot examples is highlighted as the more reliable first fix.
- **Option B (Incorrect):** Temperature does not inject few-shot examples into prompts.
- **Option C (Incorrect):** Python operator precedence inside `eval()` is fixed by language rules.
- **Option D (Incorrect):** Temperature does not change the underlying model architecture or parameter count.

</details>

---

### 66. Question

In Cell 35's `analyze_reviews(reviews)` loop, what happens if `sample_reviews` contains 100 reviews and the 42nd review causes `PydanticOutputParser` to raise an `OutputParserException` because the LLM returned malformed JSON?

- [ ] **A.** The unhandled exception aborts `analyze_reviews` on the 42nd iteration before reviews 43–100 are processed or `results` is returned
- [ ] **B.** `PydanticOutputParser` silently skips review 42 and appends `None` to `results`
- [ ] **C.** `review_chain` automatically switches to `StrOutputParser()` for the remaining 58 reviews
- [ ] **D.** `analyze_reviews` returns the first 41 items without raising an error

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `analyze_reviews` in Cell 35 has no `try`/`except` block around `review_chain.invoke({"review": r})`, so an exception on item 42 propagates out and stops the `for` loop immediately.
- **Option B (Incorrect):** `PydanticOutputParser` raises an error on invalid JSON/schema rather than returning `None`.
- **Option C (Incorrect):** Chains do not mutate their parser at runtime upon exception.
- **Option D (Incorrect):** Without exception handling, the function terminates abruptly and never reaches `return results`.

</details>

---

### 67. Question

Which characteristics describe a well-designed grounded FAQ system based on the CloudNote example? Select every correct statement.

- [ ] **A.** Explicit role definition in the system message (`"support FAQ assistant for the CloudNote app"`)
- [ ] **B.** Strict constraint to answer using ONLY supplied facts (`{knowledge}`)
- [ ] **C.** Explicit fallback behavior (`"say you don't know and suggest contacting human support"`) when the facts do not contain the answer
- [ ] **D.** Allowing the LLM to answer unverified pricing questions from general internet training data

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Defining the assistant's role focuses responses on the CloudNote support domain.
- **Option B (Correct):** Restricting answers strictly to `{knowledge}` is the essence of grounding.
- **Option C (Correct):** An explicit fallback prevents guessing when a user asks about unsupported features like Microsoft Word export.
- **Option D (Incorrect):** Relying on general training data violates grounding and risks inventing wrong prices or features.

</details>

---

### 68. Question

Suppose you want `summary_chain` to summarize a policy document in at most 3 sentences AND print each sentence on a separate line. Which pipeline adjustment directly addresses the line-by-line formatting goal discussed in the notes?

- [ ] **A.** Pass `{"text": long_text, "max_sentences": 3}` to `summary_chain.invoke(...)`, then post-process the returned string using `\n`, `print(..., end=...)`, or regular expressions to split/place sentences on separate lines
- [ ] **B.** Replace `StrOutputParser()` with `eval(summary, {"df": df, "pd": pd})`
- [ ] **C.** Pass `max_sentences="\n"` to `summary_chain.invoke(...)`
- [ ] **D.** Wrap `long_text` inside `SupportTicket`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pass `max_sentences: 3` at invoke time and format the resulting string with `\n`, `print`'s `end` parameter, or regex as noted in the lesson.
- **Option B (Incorrect):** `eval()` executes Python code, not English summary prose.
- **Option C (Incorrect):** `max_sentences` expects a sentence count (e.g., `3`), not a newline character.
- **Option D (Incorrect):** `SupportTicket` is for customer support ticket extraction, not sentence-by-sentence summary printing.

</details>

---

### 69. Question

A student passes `{"columns": orders.columns, "sample_rows": orders.head(2).to_dict(orient="records"), "question": q}` directly to `code_gen_chain.invoke(...)` instead of calling `ask_csv_copilot`. Why might `", ".join(df.columns)` inside `ask_csv_copilot` be preferable to passing `orders.columns` directly as a Pandas `Index` object?

- [ ] **A.** `", ".join(df.columns)` produces a clean, readable comma-separated string (`"order_id, product, quantity, price_each"`) rather than a Pandas `Index([...], dtype='object')` representation
- [ ] **B.** `orders.columns` removes the last column automatically
- [ ] **C.** `", ".join(df.columns)` executes `eval()` inside the prompt template
- [ ] **D.** `ChatPromptTemplate` crashes if any dictionary value is not created by `", ".join(...)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Formatting column names with `", ".join(df.columns)` gives the LLM clean column names without extra `Index(..., dtype='object')` wrapper clutter.
- **Option B (Incorrect):** `orders.columns` includes all columns.
- **Option C (Incorrect):** `", ".join(...)` is simply string formatting before invoking the chain.
- **Option D (Incorrect):** `ChatPromptTemplate` converts values via `str(...)` (which is why `sample_rows`, a `list` of `dict`s, works directly).

</details>

---

### 70. Question

Which statements correctly distinguish the four workflows covered in the lesson? Select every correct statement.

- [ ] **A.** `extraction_chain` is the only one of the first three workflows (`extraction`, `summary`, `faq`) that uses `PydanticOutputParser` instead of `StrOutputParser`
- [ ] **B.** `summary_chain` and `code_gen_chain` both omit `.partial()` on their `ChatPromptTemplate`
- [ ] **C.** `faq_chain` and `extraction_chain` both use `.partial()` to pre-fill system-prompt placeholders
- [ ] **D.** `code_gen_chain` is the only workflow whose output string is passed to Python's `eval()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `extraction_chain` ends with `PydanticOutputParser(pydantic_object=SupportTicket)`, while `summary_chain`, `faq_chain`, and `code_gen_chain` end with `StrOutputParser()`.
- **Option B (Correct):** `summary_template` (`{max_sentences}`, `{text}`) and `code_gen_template` (`{columns}`, `{sample_rows}`, `{question}`) supply all variables at `.invoke()` time without `.partial()`.
- **Option C (Correct):** `extraction_template` calls `.partial(format_instructions=...)` and `faq_template` calls `.partial(knowledge=...)`.
- **Option D (Correct):** Only `ask_csv_copilot` calls `eval(code, {"df": df, "pd": pd})` on the `code_gen_chain` output.

</details>

---

### 71. Question

Inspect the environment setup code from Cell 2 of `Building AI Workflows in LangChain.ipynb`:

```python
import os
from langchain_openai import ChatOpenAI
try:
    from google.colab import userdata
    OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
except Exception:
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
  raise ValueError("OPENROUTER_API_KEY not found in environment.")
```

What happens when this cell is executed on a local Windows/Linux Python environment (not Google Colab) where `OPENROUTER_API_KEY` is NOT set in `os.environ`?

- [ ] **A.** `ImportError` terminates the cell immediately on `from google.colab import userdata`
- [ ] **B.** The `except Exception:` block catches the `ModuleNotFoundError`, sets `OPENROUTER_API_KEY = None`, and then `if not OPENROUTER_API_KEY:` raises `ValueError("OPENROUTER_API_KEY not found in environment.")`
- [ ] **C.** `OPENROUTER_API_KEY` defaults to `"openai/gpt-4o-mini"`
- [ ] **D.** `ChatOpenAI` prompts the user interactively via `input()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `from google.colab import userdata` is inside `try:`, the `ModuleNotFoundError` (subclass of `Exception`) is caught cleanly.
- **Option B (Correct):** On a non-Colab machine, the `except Exception:` fallback runs `os.environ.get("OPENROUTER_API_KEY")`, which returns `None` when unset, triggering `raise ValueError("OPENROUTER_API_KEY not found in environment.")`.
- **Option C (Incorrect):** No fallback model string is assigned to `OPENROUTER_API_KEY`.
- **Option D (Incorrect):** No `input()` call exists in Cell 2.

</details>

---

### 72. Question

Examine Cell 3 of `Building AI Workflows in LangChain.ipynb`:

```python
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7,
)

print("LLM Object Created: ", llm.model_name)
```

Which statements accurately describe Cell 3's configuration and printed output? Select every correct statement.

- [ ] **A.** It routes requests through OpenRouter (`https://openrouter.ai/api/v1`) using the `ChatOpenAI` client class
- [ ] **B.** It sets sampling randomness `temperature=0.7`
- [ ] **C.** Its exact printed output is `LLM Object Created:  openai/gpt-4o-mini`
- [ ] **D.** It immediately makes a live network API call during `ChatOpenAI(...)` instantiation

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `base_url="https://openrouter.ai/api/v1"` configures the OpenAI-compatible `ChatOpenAI` wrapper to hit OpenRouter's API endpoint.
- **Option B (Correct):** `temperature=0.7` is explicitly configured in Cell 3.
- **Option C (Correct):** Cell 3's recorded output is `LLM Object Created:  openai/gpt-4o-mini` (with a space inside the string literal plus `print`'s separator space).
- **Option D (Incorrect):** Instantiating `ChatOpenAI(...)` and printing `llm.model_name` only constructs the client object locally; API calls happen later on `.invoke(...)`.

</details>

---

### 73. Question

Look at Cell 4 of `Building AI Workflows in LangChain.ipynb`:

```python
class SupportTicket(BaseModel):
    order_id: Optional[str] = Field(description="The order number mentioned, if any, otherwise null")
    category: str = Field(description="One of: shipping, refund, product_defect, billing, other")
    wants_refund: bool = Field(description="True if the customer explicitly asks for a refund")

print(SupportTicket.model_fields.keys())
```

What exact output does Cell 4 print?

- [ ] **A.** `['order_id', 'category', 'wants_refund']`
- [ ] **B.** `dict_keys(['order_id', 'category', 'wants_refund'])`
- [ ] **C.** `('order_id', 'category', 'wants_refund')`
- [ ] **D.** `{'order_id': str, 'category': str, 'wants_refund': bool}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `.keys()` on a Pydantic v2 `model_fields` dictionary returns a `dict_keys` view object, not a plain `list`.
- **Option B (Correct):** Cell 4's exact recorded output is `dict_keys(['order_id', 'category', 'wants_refund'])`.
- **Option C (Incorrect):** `.keys()` does not return a `tuple`.
- **Option D (Incorrect):** `.keys()` returns only keys, not a key-to-type mapping.

</details>

---

### 74. Question

Based on Cell 1's `pip install langchain_openai` output in `Building AI Workflows in LangChain.ipynb`, which package versions were installed or satisfied in the notebook runtime? Select every correct statement.

- [ ] **A.** `langchain_openai` `1.7.3`
- [ ] **B.** `langchain-core` `1.7.0`
- [ ] **C.** `openai` `2.54.0`
- [ ] **D.** `pydantic` `0.9.1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 1 output explicitly prints `Downloading langchain_openai-1.7.3-py3-none-any.whl.metadata`.
- **Option B (Correct):** Cell 1 prints `Requirement already satisfied: langchain-core<2.0.0,>=1.7.0 ... (1.7.0)`.
- **Option C (Correct):** Cell 1 prints `Requirement already satisfied: openai>=2.45.0 ... (2.54.0)`.
- **Option D (Incorrect):** Pydantic v2 (`model_fields`, `BaseModel`) is used in the notebook, and `0.9.1` never appears in Cell 1's output.

</details>

---

### 75. Question

In Cell 6–8 of the notebook:

```python
parser = PydanticOutputParser(pydantic_object=SupportTicket)
extraction_template = ChatPromptTemplate.from_messages([
    ("system", "You extract structured support ticket data from customer messages. {format_instructions}"),
    ("user", "{message}"),
]).partial(format_instructions=parser.get_format_instructions())
extraction_chain = extraction_template | llm | parser
```

What happens if you inspect `extraction_template.input_variables` and `extraction_template.partial_variables`?

- [ ] **A.** `input_variables` contains `['message']` and `partial_variables` contains `'format_instructions'`
- [ ] **B.** `input_variables` contains `['format_instructions', 'message']` and `partial_variables` is empty
- [ ] **C.** `input_variables` is empty because `ChatPromptTemplate` has no user variables
- [ ] **D.** `partial_variables` contains `'message'` and `input_variables` contains `['format_instructions']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `.partial(format_instructions=...)` moves `format_instructions` into `partial_variables`, leaving only `['message']` in `input_variables` to be supplied at `.invoke()` time.
- **Option B (Incorrect):** Before `.partial()`, `input_variables` had both keys; after `.partial()`, `format_instructions` is no longer in `input_variables`.
- **Option C (Incorrect):** `"{message}"` remains an unbound input variable.
- **Option D (Incorrect):** This swaps `message` and `format_instructions`.

</details>

### 76. Question

Examine Cell 9 of `Building AI Workflows in LangChain.ipynb`:

```python
ticket = extraction_chain.invoke({
    "message": "Hi, my order #A1092 arrived broken. I want my money back, please."
})
print(type(ticket))
print(ticket)
```

What exact output is recorded in the notebook for Cell 9?

- [ ] **A.** `<class 'dict'>` followed by `{'order_id': 'A1092', 'category': 'product_defect', 'wants_refund': True}`
- [ ] **B.** `<class '__main__.SupportTicket'>` followed by `order_id='A1092' category='product_defect' wants_refund=True`
- [ ] **C.** `<class 'str'>` followed by `{"order_id": "#A1092", "category": "refund", "wants_refund": true}`
- [ ] **D.** `<class 'langchain_core.messages.AIMessage'>` followed by `content='A1092'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `PydanticOutputParser` returns a `SupportTicket` class instance, not a plain `dict`.
- **Option B (Correct):** Cell 9's exact recorded output is `<class '__main__.SupportTicket'>` on the first line and `order_id='A1092' category='product_defect' wants_refund=True` on the second line.
- **Option C (Incorrect):** `StrOutputParser` returns `str`; `PydanticOutputParser` parses into `SupportTicket`, and `category` here is `'product_defect'`.
- **Option D (Incorrect):** `AIMessage` is produced by `llm` before the parser runs, not after `parser`.

</details>

---

### 77. Question

Inspect Cell 10 of the notebook:

```python
ticket2 = extraction_chain.invoke({
    "message": "I'm just checking when my package will arrive, no order number handy."
})
print(ticket2)
```

Which expressions evaluate to `True` in Python right after Cell 10 executes? Select every correct statement.

- [ ] **A.** `ticket2.order_id is None`
- [ ] **B.** `ticket2.category == "shipping"`
- [ ] **C.** `ticket2.wants_refund is False`
- [ ] **D.** `isinstance(ticket2, str)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 10 prints `order_id=None category='shipping' wants_refund=False`, so `ticket2.order_id is None` is `True`.
- **Option B (Correct):** `ticket2.category` equals `'shipping'`.
- **Option C (Correct):** `ticket2.wants_refund` is `False` (a Python `bool`).
- **Option D (Incorrect):** `ticket2` is an instance of `SupportTicket`, not `str`.

</details>

---

### 78. Question

Look at Cells 12–15 of the notebook:

```python
summary_template = ChatPromptTemplate.from_messages([
    ("system", "You are a precise summarization assistant. Summarize the user's text in at most {max_sentences} sentences. Do not add information not present in the original text."),
    ("user", "{text}"),
])
summary_chain = summary_template | llm | StrOutputParser()
summary = summary_chain.invoke({"text": long_text, "max_sentences": 1})
print(summary)
```

Which statements accurately describe what Cell 15 produces? Select every correct statement.

- [ ] **A.** `summary` is a Python `str` because `summary_chain` ends with `StrOutputParser()`
- [ ] **B.** The formatted system prompt instructs the model to summarize in at most `1` sentence without adding external facts
- [ ] **C.** `summary` is returned as a `PydanticOutputParser` model instance with a `max_sentences` field
- [ ] **D.** `summary_chain.invoke` passes both `text` and `max_sentences` because neither was bound with `.partial()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `StrOutputParser()` extracts the text content from the LLM response as a `str`.
- **Option B (Correct):** `{max_sentences}` is interpolated with `1`, producing `"Summarize the user's text in at most 1 sentences..."`.
- **Option C (Incorrect):** No Pydantic model is used in `summary_chain`.
- **Option D (Correct):** Both `max_sentences` and `text` are required runtime keys in `.invoke(...)`.

</details>

---

### 79. Question

Compare Cell 15 (`print(summary)`) and Cell 16 (`print(summary, end="")`) in the notebook. What difference does `end=""` cause when printing in Python?

- [ ] **A.** It suppresses the trailing newline character `"\n"` that `print()` normally appends after printing `summary`
- [ ] **B.** It truncates `summary` to 0 characters
- [ ] **C.** It forces `summary_chain` to use `max_sentences=0`
- [ ] **D.** It strips all periods from `summary`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By default `print()` uses `end="\n"`; setting `end=""` prints `summary` without appending an extra newline (visible in Cell 16's recorded output lacking a trailing `\n`).
- **Option B (Incorrect):** The full string `summary` is still printed.
- **Option C (Incorrect):** `end=""` is an argument to Python's `print()`, not to `summary_chain.invoke()`.
- **Option D (Incorrect):** Cell 16's output still ends with `..`, proving periods are untouched.

</details>

---

### 80. Question

Look at Cell 21 of `Building AI Workflows in LangChain.ipynb`:

```python
print(faq_chain.invoke({"question": "How much is the Pro plan?"}))
print("---")
print(faq_chain.invoke({"question": "Can I use CloudNote on a Windows desktop app?"}))
print("---")
print(faq_chain.invoke({"question": "Do you support exporting to Microsoft Word?"}))
```

What did Cell 21 output in the recorded notebook execution?

- [ ] **A.** All three questions returned detailed pricing and feature paragraphs
- [ ] **B.** The first returned `"CloudNote's Pro plan costs 499 rupees per month, billed monthly or annually."`, while both the second and third returned `"I don't know. Please contact human support for assistance."`
- [ ] **C.** All three questions returned `"I don't know. Please contact human support for assistance."`
- [ ] **D.** The second returned `"CloudNote supports Windows 11 natively"` and the third returned `"Yes, export to .docx"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Microsoft Word export is not in `faq_knowledge`, and in this recorded run the Windows question also produced `"I don't know..."`.
- **Option B (Correct):** Cell 21's exact recorded output answered the Pro plan price (`499 rupees per month, billed monthly or annually`) and returned `"I don't know. Please contact human support for assistance."` for both the Windows desktop and Microsoft Word questions (which is why the notes warn about occasional `"I don't know"` variability on the Windows question across runs).
- **Option C (Incorrect):** The first question was answered accurately from `faq_knowledge`.
- **Option D (Incorrect):** Neither claim appears in `faq_knowledge` or the recorded output.

</details>

---

### 81. Question

Inspect Cell 23 of `Building AI Workflows in LangChain.ipynb` and its output:

```python
import pandas as pd
orders = pd.read_csv("orders.csv")
print(orders.head())
```

```rust
   order_id     product  quantity  price_each
0      1001    Notebook         3        50.0
1      1002         Pen        10         8.0
2      1003      Laptop         1     55000.0
3      1004    Notebook         2        50.0
4      1005  Headphones         4      1200.0
```

Which statements accurately describe the DataFrame `orders` shown in Cell 23? Select every correct statement.

- [ ] **A.** It has four columns: `order_id`, `product`, `quantity`, and `price_each`
- [ ] **B.** Row 2 (`order_id=1003`) has `product='Laptop'`, `quantity=1`, and `price_each=55000.0`
- [ ] **C.** `price_each` is stored as floating-point values (`float64`)
- [ ] **D.** `orders.head()` shows all rows in `orders.csv` because `orders.csv` only has 5 rows in the notebook

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The printed header shows `order_id`, `product`, `quantity`, and `price_each`.
- **Option B (Correct):** Index `2` clearly prints `1003  Laptop  1  55000.0`.
- **Option C (Correct):** Values `50.0`, `8.0`, `55000.0`, `1200.0` are floats (`float64`).
- **Option D (Incorrect):** Cell 30 proves the notebook's `orders.csv` actually has 12 rows (indices `0` through `11`), and `orders.head()` merely displays the default first 5 rows (`0`–`4`).

</details>

---

### 82. Question

Trace `ask_csv_copilot(df, question)` in Cell 28 of the notebook:

```python
def ask_csv_copilot(df, question):
    columns = ", ".join(df.columns)
    sample_rows = df.head(2).to_dict(orient="records")
    code = code_gen_chain.invoke({
        "columns": columns,
        "sample_rows": sample_rows,
        "question": question,
    }).strip()
    print("Generated code:", code)
    result = eval(code, {"df": df, "pd": pd})
    return result
```

What exact list is assigned to `sample_rows` when `ask_csv_copilot(orders, ...)` runs on the notebook's `orders` DataFrame?

- [ ] **A.** `[{'order_id': 1001, 'product': 'Notebook', 'quantity': 3, 'price_each': 50.0}, {'order_id': 1002, 'product': 'Pen', 'quantity': 10, 'price_each': 8.0}]`
- [ ] **B.** `{'order_id': [1001, 1002], 'product': ['Notebook', 'Pen'], 'quantity': [3, 10], 'price_each': [50.0, 8.0]}`
- [ ] **C.** `[(1001, 'Notebook', 3, 50.0), (1002, 'Pen', 10, 8.0)]`
- [ ] **D.** `['order_id', 'product', 'quantity', 'price_each']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `to_dict(orient="records")` converts each of the first 2 rows (`orders.head(2)`) into a dictionary `{col: val}` inside a list.
- **Option B (Incorrect):** Column-oriented dict (`orient="dict"` or `orient="list"`) is not used; `orient="records"` produces row dicts.
- **Option C (Incorrect):** `orient="records"` produces dicts, not tuples.
- **Option D (Incorrect):** That is `list(orders.columns)`, not `orders.head(2).to_dict(orient="records")`.

</details>

---

### 83. Question

In Cell 30 of `Building AI Workflows in LangChain.ipynb`, running:

```python
answer = ask_csv_copilot(orders, "What is the total sum of revenue if revenue is quantity times price_each?")
print("Answer:", answer)
```

produced:

```rust
Generated code: df['quantity'] * df['price_each'].sum()
Answer: 0      385722.0
1     1285740.0
2      128574.0
...
11    1928610.0
Name: quantity, dtype: float64
```

Why is the Series named `Name: quantity` with `dtype: float64`?

- [ ] **A.** Because `df['quantity']` (a Pandas `Series` named `'quantity'`) is on the left side of `*` and is multiplied elementwise by the `float64` scalar `df['price_each'].sum()`, preserving the left Series's `Name` while upcasting `int64 * float64` to `float64`
- [ ] **B.** Because `eval()` always renames every output Series to `'quantity'`
- [ ] **C.** Because `df['price_each'].sum()` returned a `DataFrame` instead of a scalar
- [ ] **D.** Because `orders.csv` had a column named `Name`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Pandas, multiplying a `Series` (`df['quantity']`, `Name: quantity`, `int64`) by a scalar float (`df['price_each'].sum() = 128574.0`, `float64`) returns a `Series` that inherits the left operand's name (`quantity`) and promotes the dtype to `float64`.
- **Option B (Incorrect):** `eval()` simply evaluates the Pandas expression; it does not force Series names.
- **Option C (Incorrect):** Calling `.sum()` on a single column Series returns a scalar (`128574.0`), not a `DataFrame`.
- **Option D (Incorrect):** `Name: quantity` is Pandas's metadata footer displaying `Series.name`.

</details>

---

### 84. Question

Look at Cell 33 and Cell 34 of `Building AI Workflows in LangChain.ipynb`:

```python
# Cell 33
(orders['quantity'] * orders['price_each']).sum()

# Cell 34
answer2 = ask_csv_copilot(orders, "How many uniwue products are there?")
print("Answer:", answer2)
```

Which outputs were recorded in the notebook for Cell 33 and Cell 34? Select every correct statement.

- [ ] **A.** Cell 33 returned `np.float64(142400.0)`
- [ ] **B.** Cell 34 printed `Generated code: df['product'].nunique()`
- [ ] **C.** Cell 34 printed `Answer: 5`
- [ ] **D.** Cell 33 returned `np.float64(9000180.0)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 33's exact recorded output is `np.float64(142400.0)`.
- **Option B (Correct):** Cell 34's first output line is `Generated code: df['product'].nunique()`.
- **Option C (Correct):** Cell 34's second output line is `Answer: 5`.
- **Option D (Incorrect):** `9000180.0` would be the sum of the buggy Series in Cell 30, not the true revenue `142400.0` in Cell 33.

</details>

---

### 85. Question

Compare the `orders` DataFrame in the lesson notes against the `orders` DataFrame in `Building AI Workflows in LangChain.ipynb`. Which differences exist between the two? Select every correct statement.

- [ ] **A.** The notes create a 5-row DataFrame (`order_id` `1`–`5`), whereas the notebook loads a 12-row `orders.csv` (`order_id` starting at `1001`)
- [ ] **B.** Total revenue is `14240` in the notes (`Keyboard`, `Mouse`, `Monitor`, `Laptop`, `Headphones`) versus `142400.0` in the notebook (`Notebook`, `Pen`, `Laptop`, `Headphones`, etc.)
- [ ] **C.** Both datasets yield `5` when evaluating `nunique()` on the `product` column
- [ ] **D.** The notebook's `orders` DataFrame has 6 columns, whereas the notes' DataFrame has 4 columns

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The notes build a 5-row inline DataFrame (`1`–`5`), while Cell 23 & Cell 30 show 12 rows (`0`–`11`) starting with `order_id` `1001`.
- **Option B (Correct):** True total revenue is `14240` in the notes and `142400.0` in the notebook.
- **Option C (Correct):** Both have `5` unique products (`orders["product"].nunique() == 5`).
- **Option D (Incorrect):** Both DataFrames have the exact same 4 columns: `order_id`, `product`, `quantity`, and `price_each`.

</details>

---

### 86. Question

Look at the fill-in-the-blank practice exercise in Cell 35 of `Building AI Workflows in LangChain.ipynb`:

```python
class ReviewInsight(BaseModel):
    sentiment: str = Field(description="One of: positive, negative, mixed")
    one_line_summary: str = Field(description="A single sentence summarizing the review")

parser = ___(pydantic_object=___)
```

Which completion correctly fills the two blanks on the `parser = ...` line?

- [ ] **A.** `PydanticOutputParser(pydantic_object=ReviewInsight)`
- [ ] **B.** `StrOutputParser(pydantic_object=ReviewInsight)`
- [ ] **C.** `ChatPromptTemplate(pydantic_object=BaseModel)`
- [ ] **D.** `PydanticOutputParser(pydantic_object=SupportTicket)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `PydanticOutputParser` takes `pydantic_object=ReviewInsight` to parse LLM output into `ReviewInsight` objects.
- **Option B (Incorrect):** `StrOutputParser` does not accept a `pydantic_object` argument.
- **Option C (Incorrect):** `ChatPromptTemplate` is a prompt builder, not an output parser.
- **Option D (Incorrect):** Cell 35 defines `ReviewInsight`, not `SupportTicket`.

</details>

---

### 87. Question

Look at the next two incomplete lines in Cell 35 of `Building AI Workflows in LangChain.ipynb`:

```python
review_template = ChatPromptTemplate.from_messages([
    ("system", "You analyze product reviews. {format_instructions}"),
    ("user", "{review}"),
]).partial(format_instructions=___)

review_chain = ___ | ___ | ___
```

Which replacements correctly complete `review_template` and `review_chain`?

- [ ] **A.** `parser.get_format_instructions()` for `.partial(...)`, and `review_template | llm | parser` for `review_chain`
- [ ] **B.** `ReviewInsight.model_fields` for `.partial(...)`, and `llm | review_template | parser` for `review_chain`
- [ ] **C.** `parser.parse()` for `.partial(...)`, and `review_template | parser | llm` for `review_chain`
- [ ] **D.** `"json"` for `.partial(...)`, and `StrOutputParser | llm | review_template` for `review_chain`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `parser.get_format_instructions()` generates the schema instructions for `{format_instructions}`, and the LCEL chain pipes `review_template | llm | parser`.
- **Option B (Incorrect):** `model_fields` is a dict of field definitions rather than formatted prompt instructions, and `llm` cannot precede `review_template`.
- **Option C (Incorrect):** `parser.parse()` expects an LLM output string at runtime, and `parser` cannot precede `llm`.
- **Option D (Incorrect):** Passing `"json"` fails to describe `ReviewInsight`'s fields, and the chain order is backwards.

</details>

---

### 88. Question

Complete the `analyze_reviews` function in Cell 35 of the notebook:

```python
def analyze_reviews(reviews):
    results = []
    for r in reviews:
        insight = ___.invoke({"review": ___})
        results.append(insight)
    return results
```

Which option fills the two blanks accurately?

- [ ] **A.** `review_chain.invoke({"review": r})`
- [ ] **B.** `review_template.invoke({"review": reviews})`
- [ ] **C.** `parser.invoke({"review": r})`
- [ ] **D.** `llm.invoke({"review": r})`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Inside `for r in reviews:`, invoking `review_chain` with `{"review": r}` runs template -> LLM -> Pydantic parser for each review string `r` and returns a `ReviewInsight` instance.
- **Option B (Incorrect):** Invoking `review_template` only returns a formatted `ChatPromptValue` without calling `llm` or `parser`, and passes the full `reviews` list instead of `r`.
- **Option C (Incorrect):** `parser.invoke` expects LLM output, not the input dictionary `{"review": r}`.
- **Option D (Incorrect):** `llm.invoke` does not format `review_template` with `format_instructions` or parse into `ReviewInsight`.

</details>

---

### 89. Question

Given the three `sample_reviews` in Cell 35:
1. `"This laptop is amazing, fast, and the battery lasts all day. Best purchase this year."`
2. `"Arrived with a cracked screen and customer support never responded. Very disappointed."`
3. `"Good sound quality but the battery life is way shorter than advertised."`

What `sentiment` values should `ReviewInsight` extract for items 1, 2, and 3 respectively?

- [ ] **A.** `"positive"`, `"negative"`, `"mixed"`
- [ ] **B.** `"mixed"`, `"positive"`, `"negative"`
- [ ] **C.** `"positive"`, `"positive"`, `"negative"`
- [ ] **D.** `"negative"`, `"mixed"`, `"positive"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Review 1 is purely praise (`"positive"`), Review 2 reports a cracked screen and unresponsive support (`"negative"`), and Review 3 praises sound quality while criticizing battery life (`"mixed"`).
- **Option B (Incorrect):** Review 1 is not mixed, and Review 2 is negative rather than positive.
- **Option C (Incorrect):** Review 2 is clearly negative, not positive.
- **Option D (Incorrect):** All three sentiments are mismatched.

</details>

---

### 90. Question

In Cell 28's `ask_csv_copilot`:

```python
code = code_gen_chain.invoke({
    "columns": columns,
    "sample_rows": sample_rows,
    "question": question,
}).strip()
```

Why does the function chain `.strip()` onto `code_gen_chain.invoke(...)` before printing and calling `eval(code, {"df": df, "pd": pd})`?

- [ ] **A.** To remove any leading or trailing spaces/newlines returned by the LLM so `code` prints cleanly and has no extraneous outer whitespace before `eval()`
- [ ] **B.** To remove all spaces inside the Pandas expression like `df['quantity']*df['price_each']`
- [ ] **C.** To strip markdown ` ```python ` fences automatically
- [ ] **D.** To convert `code` from a `str` to a `SupportTicket` object

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `str.strip()` removes leading/trailing whitespace and newline characters (`\n`, spaces) returned around the LLM expression.
- **Option B (Incorrect):** `.strip()` only affects the start and end of the string, not interior spaces.
- **Option C (Incorrect):** `.strip()` without arguments only strips whitespace, not backticks or `"python"`.
- **Option D (Incorrect):** `.strip()` returns a `str`.

</details>

---

### 91. Question

Suppose a developer modifies Line 10 of Cell 28 from `result = eval(code, {"df": df, "pd": pd})` to `result = eval(code, {"df": df})`, omitting `"pd": pd`. Which generated expression would immediately fail with a `NameError`?

- [ ] **A.** `pd.Series(df['quantity'] * df['price_each']).sum()`
- [ ] **B.** `(df['quantity'] * df['price_each']).sum()`
- [ ] **C.** `df['product'].nunique()`
- [ ] **D.** `len(df)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `pd` is omitted from the globals dictionary passed to `eval()`, any expression referencing `pd` (like `pd.Series(...)`) raises `NameError: name 'pd' is not defined`.
- **Option B (Incorrect):** This expression only references `df`, which is still present in `{"df": df}`.
- **Option C (Incorrect):** This expression only uses `df`, not `pd`.
- **Option D (Incorrect):** `len` is a Python builtin and `df` is provided in `{"df": df}`.

</details>

---

### 92. Question

Inspect the imports across the notebook (`Cells 0, 2, 5, 11, 23, 35`). Which module-to-symbol pairings match the exact imports used in `Building AI Workflows in LangChain.ipynb`? Select every correct statement.

- [ ] **A.** `from pydantic import BaseModel, Field`
- [ ] **B.** `from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser`
- [ ] **C.** `from langchain_core.prompts import ChatPromptTemplate`
- [ ] **D.** `from langchain_openai import ChatOpenAI`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Cells 0 and 35 import `BaseModel` and `Field` from `pydantic`.
- **Option B (Correct):** Cell 5 imports `PydanticOutputParser` and Cell 11 imports `StrOutputParser` from `langchain_core.output_parsers`.
- **Option C (Correct):** Cells 5 and 35 import `ChatPromptTemplate` from `langchain_core.prompts`.
- **Option D (Correct):** Cell 2 imports `ChatOpenAI` from `langchain_openai`.

</details>

---

### 93. Question

What happens if someone mistakenly builds the extraction chain in reverse order:

```python
broken_chain = parser | llm | extraction_template
```

and calls `broken_chain.invoke({"message": "My order arrived broken"})`?

- [ ] **A.** It raises an error immediately at the `parser` stage because `PydanticOutputParser` expects a string or `AIMessage` from an LLM, not a prompt input dictionary `{"message": ...}`
- [ ] **B.** LangChain automatically reorders the components to `extraction_template | llm | parser`
- [ ] **C.** It returns a `SupportTicket` with all fields set to `None`
- [ ] **D.** It runs `extraction_template` first anyway

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** LCEL executes left-to-right; passing `{"message": ...}` directly into `PydanticOutputParser` fails immediately because the parser cannot validate a raw input dict as an LLM output.
- **Option B (Incorrect):** LangChain never silently reorders piped runnables.
- **Option C (Incorrect):** Parsing fails with an exception rather than returning an empty `SupportTicket`.
- **Option D (Incorrect):** Left-to-right execution invokes `parser` first.

</details>

---

### 94. Question

Look closely at `faq_knowledge` in Cell 17 of the notebook:

```python
faq_knowledge = """
- CloudNote's Pro plan costs 499 rupees per month, billed monthly or annually.
- CloudNote supports exporting notes to PDF from the Settings > Export menu.
- CloudNote is available on Android, iOS, and the web; there is no native Windows or Mac desktop app yet.
- Password resets are done via the 'Forgot password' link on the login screen, which sends a reset email.
- Account deletion can be requested from Settings > Account > Delete Account, and takes up to 7 days to fully process.
"""
```

Which facts are explicitly present in `faq_knowledge`? Select every correct statement.

- [ ] **A.** Pro plan pricing is `499 rupees per month` (billed monthly or annually)
- [ ] **B.** CloudNote supports exporting notes to PDF via `Settings > Export`
- [ ] **C.** CloudNote runs on Android, iOS, and the web, with no native Windows or Mac desktop app yet
- [ ] **D.** CloudNote offers a native Linux desktop app

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Bullet 1 states `499 rupees per month, billed monthly or annually`.
- **Option B (Correct):** Bullet 2 states exporting notes to PDF from `Settings > Export`.
- **Option C (Correct):** Bullet 3 states Android, iOS, and the web, with no native Windows or Mac desktop app yet.
- **Option D (Incorrect):** Linux is never mentioned anywhere in `faq_knowledge`.

</details>

---

### 95. Question

Suppose a developer runs Cell 19 and Cell 20 (`faq_template` and `faq_chain`) and then calls `faq_chain.invoke({"question": "Can I export to PDF?", "knowledge": "Custom facts"})`. What happens to `{knowledge}`?

- [ ] **A.** Passing `"knowledge"` explicitly in `.invoke(...)` overrides the `.partial(knowledge=faq_knowledge)` value for that invocation
- [ ] **B.** LangChain concatenates `"Custom facts"` and `faq_knowledge` together
- [ ] **C.** `ChatPromptTemplate` raises a `TypeError` forbidding overrides of partial variables
- [ ] **D.** `StrOutputParser` ignores `"Custom facts"` and deletes `"question"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In LangChain's `ChatPromptTemplate`, `.partial(...)` provides pre-filled values that serve as defaults and are removed from required `input_variables`, while passing that key explicitly in `.invoke(...)` overrides the partial value for that single call.
- **Option B (Incorrect):** Overriding replaces rather than concatenates.
- **Option C (Incorrect):** No `TypeError` is raised when overriding a partial variable.
- **Option D (Incorrect):** `StrOutputParser` runs after the LLM and does not alter prompt dictionary keys.

</details>

---

### 96. Question

Look at Cell 25 of the notebook:

```python
code_gen_template = ChatPromptTemplate.from_messages([
    ("system",
     "You write a single line of pandas code to answer a question about a DataFrame named `df`. "
     "The DataFrame has these columns: {columns}. Here are 2 sample rows: {sample_rows}. "
     "Reply with ONLY the exact Python expression, no explanation, no markdown code fences, no variable assignment."),
    ("user", "{question}"),
])
```

Which placeholder names must be present in the dictionary passed to `code_gen_chain.invoke(...)`?

- [ ] **A.** `columns`, `sample_rows`, and `question`
- [ ] **B.** `df`, `pd`, and `question`
- [ ] **C.** `columns`, `sample_rows`, `question`, and `format_instructions`
- [ ] **D.** `orders`, `columns`, and `max_sentences`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `code_gen_template` defines exactly three placeholders—`{columns}`, `{sample_rows}`, and `{question}`—and does not use `.partial()`.
- **Option B (Incorrect):** `df` and `pd` are passed to `eval(...)`, not to `code_gen_chain.invoke(...)`.
- **Option C (Incorrect):** `code_gen_template` uses `StrOutputParser()` and has no `{format_instructions}` placeholder.
- **Option D (Incorrect):** `orders` is the notebook DataFrame variable and `max_sentences` belongs to `summary_template`.

</details>

---

### 97. Question

Inspect the tuple structure passed to `ChatPromptTemplate.from_messages([...])` across Cells 7, 12, 19, 25, and 35. Which role names are used in every prompt template in the notebook?

- [ ] **A.** `"system"` and `"user"`
- [ ] **B.** `"developer"` and `"assistant"`
- [ ] **C.** `"admin"` and `"client"`
- [ ] **D.** `"model"` and `"tool"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Every `ChatPromptTemplate.from_messages([...])` call in the notebook uses a two-message list of `("system", ...)` followed by `("user", ...)`.
- **Option B (Incorrect):** Neither `"developer"` nor `"assistant"` is used in the notebook templates.
- **Option C (Incorrect):** `"admin"` and `"client"` are not valid LangChain chat roles here.
- **Option D (Incorrect):** `"model"` and `"tool"` are not used in the notebook.

</details>

---

### 98. Question

In Cell 35, if `analyze_reviews(sample_reviews)` completes successfully on the three `sample_reviews`, what does `for insight in analyze_reviews(sample_reviews): print(insight)` print?

- [ ] **A.** Three lines, each printing the `ReviewInsight` representation (`sentiment='...' one_line_summary='...'`), one for each review in `sample_reviews`
- [ ] **B.** A single JSON string combining all three reviews
- [ ] **C.** Three Pandas DataFrames
- [ ] **D.** Only the first review's `sentiment` string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `analyze_reviews` collects one `ReviewInsight` Pydantic object per review in `results`, and looping `for insight in ...: print(insight)` prints each `ReviewInsight` object (`sentiment=... one_line_summary=...`).
- **Option B (Incorrect):** `results` is a Python `list` of `ReviewInsight` instances, not a combined JSON string.
- **Option C (Incorrect):** No Pandas DataFrames are involved in Cell 35.
- **Option D (Incorrect):** The loop prints every `insight` in `results` (all 3), and prints the full object rather than only `.sentiment`.

</details>

---

### 99. Question

Suppose a developer runs Cell 26 (`code_gen_chain = code_gen_template | llm | StrOutputParser()`) without having executed Cell 3 (`llm = ChatOpenAI(...)`) first. What happens immediately when Cell 26 executes?

- [ ] **A.** Python raises `NameError: name 'llm' is not defined` on the `|` expression
- [ ] **B.** LangChain lazily creates a default `ChatOpenAI` instance
- [ ] **C.** `code_gen_chain` builds cleanly and fails only when `.invoke()` is called
- [ ] **D.** `StrOutputParser()` supplies a mock LLM automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Python evaluates `code_gen_template | llm | StrOutputParser()` eagerly at assignment time; if `llm` has not been defined in the kernel, Python raises `NameError` immediately.
- **Option B (Incorrect):** LangChain does not instantiate `ChatOpenAI` automatically when `llm` is undefined.
- **Option C (Incorrect):** Variable lookup happens during chain construction, not lazily at `.invoke()`.
- **Option D (Incorrect):** `StrOutputParser()` never mocks an LLM.

</details>

---

### 100. Question

In Cell 14 of `Building AI Workflows in LangChain.ipynb`:

```python
long_text = (
    "The CloudNote remote work policy allows full-time employees to request remote "
    "work after a 90-day probationary period. Requests go through the HR portal and "
    "require manager approval within five business days, followed by an HR compliance "
    "check. Approved employees receive a one-time home office stipend and monthly "
    "internet reimbursement, but must return company equipment within ten days of "
    "employment ending."
)
```

Why is `long_text` a single `str` object rather than a `tuple` of six strings?

- [ ] **A.** Because the parenthesized string literals have no commas between them, so Python performs implicit string literal concatenation into one `str`
- [ ] **B.** Because `ChatPromptTemplate` converts tuples into strings automatically
- [ ] **C.** Because Python tuples cannot hold more than five strings
- [ ] **D.** Because `StrOutputParser` joins tuples before Cell 14 runs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Python, adjacent string literals inside parentheses without commas are concatenated at compile time into a single `str` (`len(long_text) == 410`).
- **Option B (Incorrect):** The type of `long_text` is already `str` right after Cell 14 executes, before `ChatPromptTemplate` is even invoked.
- **Option C (Incorrect):** Python tuples have no five-element limit.
- **Option D (Incorrect):** `StrOutputParser` plays no role in defining `long_text`.

</details>

### 101. Question

Consider all five LangChain chains defined across `Building AI Workflows in LangChain.ipynb` (`extraction_chain`, `summary_chain`, `faq_chain`, `code_gen_chain`, and Cell 35's `review_chain`). Which counts accurately summarize their architecture? Select every correct statement.

- [ ] **A.** Exactly `2` chains (`extraction_chain` and `review_chain`) use `PydanticOutputParser`
- [ ] **B.** Exactly `3` chains (`summary_chain`, `faq_chain`, and `code_gen_chain`) use `StrOutputParser`
- [ ] **C.** Exactly `3` prompt templates (`extraction_template`, `faq_template`, and `review_template`) call `.partial(...)`
- [ ] **D.** Every single one of the `5` chains requires at least `4` runtime input keys in `.invoke(...)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `extraction_chain` (`SupportTicket`) and `review_chain` (`ReviewInsight`) use `PydanticOutputParser`.
- **Option B (Correct):** `summary_chain`, `faq_chain`, and `code_gen_chain` end with `StrOutputParser()`.
- **Option C (Correct):** `extraction_template` (`.partial(format_instructions=...)`), `faq_template` (`.partial(knowledge=...)`), and `review_template` (`.partial(format_instructions=...)`) use `.partial()`.
- **Option D (Incorrect):** None of the five chains require 4 runtime keys; `extraction_chain`, `faq_chain`, and `review_chain` require only `1` key, `summary_chain` requires `2`, and `code_gen_chain` requires `3`.

</details>

---

### 102. Question

Using the 5-row `orders` DataFrame defined in the lesson notes:

```python
orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5],
    "product": ["Keyboard", "Mouse", "Monitor", "Laptop", "Headphones"],
    "quantity": [2, 5, 3, 1, 4],
    "price_each": [1200, 400, 800, 6000, 360],
})
```

What exact value does `(orders["quantity"] * orders["price_each"]).sum()` evaluate to? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `14240`

#### Explanations:
1. Row 0 (`Keyboard`): `2 × 1200 = 2400`
2. Row 1 (`Mouse`): `5 × 400 = 2000`
3. Row 2 (`Monitor`): `3 × 800 = 2400`
4. Row 3 (`Laptop`): `1 × 6000 = 6000`
5. Row 4 (`Headphones`): `4 × 360 = 1440`
6. Total revenue = `2400 + 2000 + 2400 + 6000 + 1440 = 14240`.

</details>

---

### 103. Question

Using the same 5-row `orders` DataFrame from the lesson notes (`quantity = [2, 5, 3, 1, 4]`, `price_each = [1200, 400, 800, 6000, 360]`), what value does the buggy generated expression `orders["quantity"] * orders["price_each"].sum()` produce at row index `1` (`Mouse`)?

- [ ] **A.** `2000`
- [ ] **B.** `43800`
- [ ] **C.** `14240`
- [ ] **D.** `8760`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `2000` is the true row revenue `5 × 400`, not what the buggy expression evaluates to.
- **Option B (Correct):** `orders["price_each"].sum()` evaluates first to `1200 + 400 + 800 + 6000 + 360 = 8760`. Multiplying `quantity[1] = 5` by `8760` yields `5 × 8760 = 43800`.
- **Option C (Incorrect):** `14240` is the true total revenue across all 5 rows.
- **Option D (Incorrect):** `8760` is `price_each.sum()` (which equals index `3`'s value `1 × 8760`), not index `1`'s value.

</details>

---

### 104. Question

Examine the recorded output of Cell 30 in `Building AI Workflows in LangChain.ipynb`:

```rust
Generated code: df['quantity'] * df['price_each'].sum()
Answer: 0      385722.0
1     1285740.0
2      128574.0
3      257148.0
4      514296.0
5     3214350.0
6      257148.0
7      642870.0
8      128574.0
9      128574.0
10     128574.0
11    1928610.0
Name: quantity, dtype: float64
```

Given from Cell 23 that row index `2` (`Laptop`) has `quantity = 1`, which deductions about the notebook's `orders.csv` are mathematically guaranteed? Select every correct statement.

- [ ] **A.** `df['price_each'].sum()` across all 12 rows equals `128574.0`
- [ ] **B.** The DataFrame has `12` rows (indices `0` through `11`)
- [ ] **C.** The sum of `df['quantity']` across all 12 rows equals `70`
- [ ] **D.** Row index `11` has `quantity = 12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** At index `2`, `quantity = 1`, so `1 × df['price_each'].sum() = 128574.0`.
- **Option B (Correct):** Indices run sequentially from `0` to `11`, giving `12` rows.
- **Option C (Correct):** Dividing each row value by `128574.0` recovers `quantity = [3, 10, 1, 2, 4, 25, 2, 5, 1, 1, 1, 15]`, whose sum is `3 + 10 + 1 + 2 + 4 + 25 + 2 + 5 + 1 + 1 + 1 + 15 = 70`.
- **Option D (Incorrect):** At index `11`, `1928610.0 ÷ 128574.0 = 15`, so `quantity` is `15`, not `12`.

</details>

---

### 105. Question

In Cell 30 of `Building AI Workflows in LangChain.ipynb`, `df['price_each'].sum()` equals `128574.0`, and row index `5` of `df['quantity'] * df['price_each'].sum()` prints `3214350.0`. What is the exact integer `quantity` for row index `5`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `25`

#### Explanations:
1. Cell 30 computed `df['quantity'] * df['price_each'].sum()`.
2. Since `df['price_each'].sum() = 128574.0` (verified from row index `2` where `quantity = 1` and output = `128574.0`), row index `5` satisfies `quantity[5] × 128574.0 = 3214350.0`.
3. `quantity[5] = 3214350.0 ÷ 128574.0 = 25`.

</details>

---

### 106. Question

In `Building AI Workflows in LangChain.ipynb`, Cell 23 prints `orders.head()` (indices `0`–`4`):
- Row 0: `Notebook`, `quantity=3`, `price_each=50.0`
- Row 1: `Pen`, `quantity=10`, `price_each=8.0`
- Row 2: `Laptop`, `quantity=1`, `price_each=55000.0`
- Row 3: `Notebook`, `quantity=2`, `price_each=50.0`
- Row 4: `Headphones`, `quantity=4`, `price_each=1200.0`

What is the revenue `(quantity × price_each)` summed across these first 5 rows (`orders.head()`), and what percentage of Cell 33's total revenue (`142400.0`) do they represent?

- [ ] **A.** `60130.0`, which is approximately `42.23%` of `142400.0`
- [ ] **B.** `56308.0`, which is approximately `39.54%` of `142400.0`
- [ ] **C.** `14240.0`, which is exactly `10.00%` of `142400.0`
- [ ] **D.** `82270.0`, which is approximately `57.77%` of `142400.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(3×50.0) + (10×8.0) + (1×55000.0) + (2×50.0) + (4×1200.0) = 150 + 80 + 55000 + 100 + 4800 = 60130.0`. Percentage = `(60130.0 / 142400.0) × 100 ≈ 42.226% ≈ 42.23%`.
- **Option B (Incorrect):** `56308.0` is the sum of `price_each` (`50 + 8 + 55000 + 50 + 1200`), ignoring `quantity`.
- **Option C (Incorrect):** `14240.0` is the total revenue of the 5-row dataset in the notes, not `orders.head()` in the notebook.
- **Option D (Incorrect):** `82270.0` is the revenue of the remaining 7 rows (`142400.0 - 60130.0`).

</details>

---

### 107. Question

Compare the required `.invoke(...)` dictionary keys across the prompt templates defined in the notebook (after any `.partial()` calls). Which statements are accurate? Select every correct statement.

- [ ] **A.** `extraction_template` requires `1` key (`message`)
- [ ] **B.** `summary_template` requires `2` keys (`max_sentences`, `text`)
- [ ] **C.** `faq_template` requires `1` key (`question`)
- [ ] **D.** `code_gen_template` requires `3` keys (`columns`, `sample_rows`, `question`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `{format_instructions}` was pre-bound via `.partial(...)`, leaving only `message`.
- **Option B (Correct):** `summary_template` does not call `.partial()`, so both `max_sentences` and `text` are required.
- **Option C (Correct):** `{knowledge}` was pre-bound via `.partial(knowledge=faq_knowledge)`, leaving only `question`.
- **Option D (Correct):** `code_gen_template` defines `{columns}`, `{sample_rows}`, and `{question}` with no `.partial()`.

</details>

---

### 108. Question

Suppose Cell 35's `analyze_reviews(reviews)` function runs sequentially on a batch of `40` customer reviews, and each `review_chain.invoke({"review": r})` call takes `0.65` seconds. What is the total execution time in seconds for `analyze_reviews` to finish? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `26`

#### Explanations:
1. `analyze_reviews` iterates through `reviews` one by one (`for r in reviews:`), invoking `review_chain.invoke(...)` once per review.
2. Total invocations = `40`.
3. Total sequential execution time = `40 × 0.65 seconds = 26 seconds`.

</details>

---

### 109. Question

A support team runs `extraction_chain` (`ChatOpenAI` with `gpt-4o-mini`) on `1,000` incoming customer messages. Suppose each invocation consumes `180` input tokens (system prompt + schema format instructions + customer message) and produces `40` output tokens (`SupportTicket` JSON). Using a rate of `$0.15` per `1,000,000` input tokens and `$0.60` per `1,000,000` output tokens, what is the total API cost for the `1,000` messages?

- [ ] **A.** `$0.027`
- [ ] **B.** `$0.051`
- [ ] **C.** `$0.510`
- [ ] **D.** `$0.024`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$0.027` accounts only for input tokens (`180,000 × $0.15 / 1,000,000 = $0.027`) and omits output tokens.
- **Option B (Correct):** Total input tokens = `1,000 × 180 = 180,000` (`$0.027`). Total output tokens = `1,000 × 40 = 40,000` (`40,000 × $0.60 / 1,000,000 = $0.024`). Total cost = `$0.027 + $0.024 = $0.051`.
- **Option C (Incorrect):** `$0.510` is off by a factor of `10` (corresponding to `10,000` messages).
- **Option D (Incorrect):** `$0.024` accounts only for output tokens and omits input tokens.

</details>

---

### 110. Question

Inspect the text constants defined in Cells 14 and 17 of `Building AI Workflows in LangChain.ipynb` (`long_text` and `faq_knowledge`). Which quantitative counts accurately describe them? Select every correct statement.

- [ ] **A.** `faq_knowledge` contains `5` bulleted fact lines
- [ ] **B.** `long_text` consists of `3` sentences
- [ ] **C.** `long_text` contains `60` whitespace-separated words and `410` characters
- [ ] **D.** `faq_knowledge` contains `12` bulleted fact lines

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `faq_knowledge` has 5 bullets covering Pro plan pricing, PDF export, supported platforms, password resets, and account deletion.
- **Option B (Correct):** `long_text` has 3 sentences (probationary period; HR portal/approval/compliance; stipend/reimbursement/equipment return).
- **Option C (Correct):** `len(long_text.split()) == 60` and `len(long_text) == 410`.
- **Option D (Incorrect):** `faq_knowledge` has `5` lines, not `12`.

</details>

---

### 111. Question

Using the 5-row `orders` DataFrame from the lesson notes (`quantity = [2, 5, 3, 1, 4]`, `price_each = [1200, 400, 800, 6000, 360]`), what is the sum of all `5` elements in the buggy Series produced by `orders["quantity"] * orders["price_each"].sum()`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `131400`

#### Explanations:
1. `orders["price_each"].sum() = 1200 + 400 + 800 + 6000 + 360 = 8760`.
2. `orders["quantity"].sum() = 2 + 5 + 3 + 1 + 4 = 15`.
3. Summing all elements of `orders["quantity"] * 8760` equals `15 × 8760 = 131400` (equivalently `17520 + 43800 + 26280 + 8760 + 35040 = 131400`).

</details>

---

### 112. Question

In `Building AI Workflows in LangChain.ipynb`, the buggy Cell 30 Series `df['quantity'] * df['price_each'].sum()` sums to `9000180.0` across its 12 rows, whereas Cell 33's true total revenue `(orders['quantity'] * orders['price_each']).sum()` is `142400.0`. Approximately how many times larger is the sum of the buggy Series than the true total revenue?

- [ ] **A.** `6.32` times larger
- [ ] **B.** `63.20` times larger
- [ ] **C.** `12.00` times larger
- [ ] **D.** `9.00` times larger

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `6.32` is off by a factor of `10`.
- **Option B (Correct):** `9000180.0 / 142400.0 ≈ 63.2035 ≈ 63.20`.
- **Option C (Incorrect):** `12.00` is merely the row count, not the revenue inflation ratio.
- **Option D (Incorrect):** `9.00` does not match `9000180.0 / 142400.0`.

</details>

---

### 113. Question

Which schema counts accurately describe `SupportTicket` (from the notes) and `ReviewInsight` (from Cell 35)? Select every correct statement.

- [ ] **A.** `SupportTicket` defines `3` fields (`order_id`, `category`, `wants_refund`)
- [ ] **B.** `SupportTicket.category` restricts values to `5` `Literal` choices in the lesson notes
- [ ] **C.** `ReviewInsight` defines `2` fields (`sentiment`, `one_line_summary`)
- [ ] **D.** `ReviewInsight.sentiment` describes `4` target sentiment labels

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `SupportTicket` has exactly 3 fields (`order_id`, `category`, `wants_refund`).
- **Option B (Correct):** The 5 `Literal` options in the notes are `"shipping"`, `"refund"`, `"product_defect"`, `"billing"`, and `"other"`.
- **Option C (Correct):** `ReviewInsight` has 2 fields (`sentiment` and `one_line_summary`).
- **Option D (Incorrect):** `ReviewInsight.sentiment` lists 3 labels (`"One of: positive, negative, mixed"`), not 4.

</details>

---

### 114. Question

Inside `ask_csv_copilot(df, question)`, `sample_rows = df.head(2).to_dict(orient="records")` is constructed for the 4-column `orders` DataFrame (`order_id`, `product`, `quantity`, `price_each`). How many total key-value pairs exist across all dictionaries inside the `sample_rows` list? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
1. `df.head(2)` selects `2` rows.
2. `to_dict(orient="records")` creates `1` dictionary per row, with `1` key-value pair per column (`4` columns).
3. Total key-value entries = `2 dictionaries × 4 keys per dictionary = 8`.

</details>

---

### 115. Question

In `ask_csv_copilot(orders, question)`, the function executes `columns = ", ".join(df.columns)` where `df.columns` contains `['order_id', 'product', 'quantity', 'price_each']`. What is the exact character length `len(columns)` of the resulting string?

- [ ] **A.** `33`
- [ ] **B.** `36`
- [ ] **C.** `39`
- [ ] **D.** `42`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `33` is just the sum of the 4 column name lengths (`8 + 7 + 8 + 10 = 33`), forgetting the three `", "` separators.
- **Option B (Incorrect):** `36` counts only 1 character per separator instead of 2 (`", "`).
- **Option C (Correct):** `"order_id, product, quantity, price_each"` has `8 + 2 + 7 + 2 + 8 + 2 + 10 = 39` characters.
- **Option D (Incorrect):** `42` overcounts by 3 characters.

</details>

---

### 116. Question

An analytics team upgrades `code_gen_template` from a zero-shot prompt (`110` input tokens per query) to a 3-example few-shot prompt (`290` input tokens per query) to prevent operator-precedence errors in `ask_csv_copilot`. Across `500` user queries (assuming output tokens remain `15` tokens/query in both cases), which quantitative statements are true? Select every correct statement.

- [ ] **A.** Total input tokens increase by `90,000` tokens (`180` extra tokens per query × `500`)
- [ ] **B.** Zero-shot uses `55,000` input tokens total, whereas few-shot uses `145,000` input tokens total
- [ ] **C.** Total output tokens across the `500` queries remain `7,500` tokens in both setups
- [ ] **D.** Few-shot prompting reduces `eval()` execution time in Python by `50%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(290 - 110) × 500 = 180 × 500 = 90,000` extra input tokens.
- **Option B (Correct):** Zero-shot input = `110 × 500 = 55,000`; few-shot input = `290 × 500 = 145,000`.
- **Option C (Correct):** `15 × 500 = 7,500` output tokens in both configurations.
- **Option D (Incorrect):** Few-shot examples improve generated code accuracy; they do not speed up local Pandas `eval()` execution.

</details>

---

### 117. Question

In Cell 35, `analyze_reviews` invokes `review_chain` once per review in a list. If each `review_chain.invoke(...)` call costs `$0.0002`, what is the maximum number of reviews that can be analyzed within a strict budget of `$0.08`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `400`

#### Explanations:
1. Each review requires `1` invocation of `review_chain` at `$0.0002` per call.
2. Maximum reviews = `$0.08 ÷ $0.0002 = 400`.

</details>

---

### 118. Question

A customer operations pipeline processes `200` customer messages using the lesson's chains:
1. Every message is first passed through `extraction_chain` (`SupportTicket`).
2. Only tickets with `wants_refund == True` (`35%` of the `200` tickets) are then passed through `summary_chain` (`1` call each).
3. Independently, tickets with `category == "other"` (`15%` of the `200` tickets) are passed through `faq_chain` (`1` call each).

How many total LLM invocations occur across all `200` messages?

- [ ] **A.** `200`
- [ ] **B.** `270`
- [ ] **C.** `300`
- [ ] **D.** `335`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `200` only counts the initial `extraction_chain` stage.
- **Option B (Incorrect):** `270` omits the `faq_chain` calls (`200 + 70 = 270`).
- **Option C (Correct):** `200` (`extraction_chain`) + `0.35 × 200 = 70` (`summary_chain`) + `0.15 × 200 = 30` (`faq_chain`) = `300` total LLM calls.
- **Option D (Incorrect):** `335` miscalculates `15%` or adds `35` instead of `30`.

</details>

---

### 119. Question

Which modifications across the four LangChain workflows preserve valid, error-free chain execution? Select every correct statement.

- [ ] **A.** Passing `max_sentences=5` in `summary_chain.invoke({"text": long_text, "max_sentences": 5})`
- [ ] **B.** Replacing `category: str` with `category: Literal["shipping", "refund", "product_defect", "billing", "other"]` in `SupportTicket` when the LLM outputs `"shipping"`
- [ ] **C.** Moving `format_instructions` from `.partial(...)` into the `.invoke({"message": ..., "format_instructions": parser.get_format_instructions()})` dictionary
- [ ] **D.** Removing `"df": df` from `eval(code, {"pd": pd})` in `ask_csv_copilot`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `{max_sentences}` is explicitly designed to accept different integers at `.invoke()` time.
- **Option B (Correct):** `"shipping"` is a valid member of the `Literal` set, so validation succeeds.
- **Option C (Correct):** Without `.partial()`, passing `format_instructions` explicitly in `.invoke(...)` satisfies the template's placeholders identically.
- **Option D (Incorrect):** Removing `"df": df` causes `NameError: name 'df' is not defined` whenever the generated Pandas code references `df`.

</details>

---

### 120. Question

In `Building AI Workflows in LangChain.ipynb`, the 12-row `orders` DataFrame has `orders['quantity'].sum() == 70` and `orders['price_each'].sum() == 128574`. What is the exact whole-number sum of all 12 elements in the buggy Cell 30 Series `df['quantity'] * df['price_each'].sum()`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9000180`

#### Explanations:
1. In `df['quantity'] * df['price_each'].sum()`, every row `i` produces `quantity[i] × 128574`.
2. Summing across all 12 rows factors out the constant `128574`: `(∑ quantity[i]) × 128574 = 70 × 128574 = 9000180`.

</details>

---

### 121. Question

Starting from the 5-row `orders` DataFrame in the lesson notes (`total_revenue = 14240`, `unique_products = 5`, with `"Keyboard"` priced at `1200`), suppose one new row is appended: `order_id=6, product="Keyboard", quantity=3, price_each=1200`. What are `(orders["quantity"] * orders["price_each"]).sum()` and `orders["product"].nunique()` after appending this row?

- [ ] **A.** Total revenue = `17840`, unique products = `5`
- [ ] **B.** Total revenue = `17840`, unique products = `6`
- [ ] **C.** Total revenue = `15440`, unique products = `5`
- [ ] **D.** Total revenue = `15440`, unique products = `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** New row revenue = `3 × 1200 = 3600`, so total revenue becomes `14240 + 3600 = 17840`. Because `"Keyboard"` already exists in row 0, `orders["product"].nunique()` remains `5`.
- **Option B (Incorrect):** Appending a duplicate product (`"Keyboard"`) does not increase `nunique()`.
- **Option C (Incorrect):** `15440` adds only `1 × 1200` instead of `3 × 1200`.
- **Option D (Incorrect):** Both total revenue (`15440`) and unique product count (`6`) are wrong.

</details>

---

### 122. Question

Cell 14's `long_text` contains `60` words across `3` sentences. If `summary_chain.invoke({"text": long_text, "max_sentences": 2})` returns a 2-sentence summary containing `36` words, by what percentage was the word count reduced? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `40`

#### Explanations:
1. Original word count = `60`; summarized word count = `36`.
2. Word reduction = `60 - 36 = 24` words.
3. Percentage reduction = `(24 ÷ 60) × 100 = 40%`.

</details>

---

### 123. Question

Which statements accurately describe the execution scope and immutability behavior of `ask_csv_copilot(orders, question)` in Cell 28? Select every correct statement.

- [ ] **A.** Calling `df.head(2).to_dict(orient="records")` reads only the top 2 rows without modifying `orders`
- [ ] **B.** Binding `{"df": df, "pd": pd}` in `eval()` lets generated expressions reference `df` even though the caller's variable is named `orders`
- [ ] **C.** Read-only expressions like `(df['quantity'] * df['price_each']).sum()` and `df['product'].nunique()` return computed results without mutating `orders`
- [ ] **D.** Calling `ask_csv_copilot(orders, ...)` permanently drops all columns from `orders` except `product`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.head(2)` creates a non-mutating view/slice of the first 2 rows.
- **Option B (Correct):** The globals mapping `"df": df` bridges the caller's `orders` DataFrame to the name `df` expected by the LLM prompt.
- **Option C (Correct):** Aggregation expressions evaluate to scalars without altering the underlying DataFrame.
- **Option D (Incorrect):** `orders` retains all 4 columns (`order_id`, `product`, `quantity`, `price_each`).

</details>

---

### 124. Question

A support automation service processes `120` incoming customer messages per hour. Every message runs through `extraction_chain` (`1.2` seconds per call), and `25%` of those messages subsequently run through `faq_chain` (`0.8` seconds per call). What is the total cumulative LLM wait time in seconds across one hour of messages? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `168`

#### Explanations:
1. `extraction_chain` time = `120 calls × 1.2 s = 144 s`.
2. `faq_chain` calls = `25% of 120 = 30 calls`.
3. `faq_chain` time = `30 calls × 0.8 s = 24 s`.
4. Total cumulative wait time = `144 + 24 = 168 seconds`.

</details>

---

### 125. Question

In `Building AI Workflows in LangChain.ipynb`, the 12-row `orders` DataFrame has total revenue `(orders['quantity'] * orders['price_each']).sum() = 142400.0` (Cell 33), and the first 5 rows (`orders.head()` in Cell 23) contribute `60130.0` in revenue. How much revenue do the remaining 7 rows (indices `5` through `11`) contribute? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `82270`

#### Explanations:
1. Total revenue across all 12 rows (indices `0`–`11`) = `142400`.
2. First 5 rows revenue (indices `0`–`4`): `(3×50) + (10×8) + (1×55000) + (2×50) + (4×1200) = 150 + 80 + 55000 + 100 + 4800 = 60130`.
3. Remaining 7 rows revenue (indices `5`–`11`) = `142400 - 60130 = 82270`.

</details>
