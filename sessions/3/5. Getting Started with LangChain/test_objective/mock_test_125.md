# Mock Test — Getting Started with LangChain (125 Questions)

### 1. Question

A Bengaluru ed-tech team initially writes a raw Python script that reads a lecture transcript, calls an LLM for a summary, and then passes that summary into a second LLM call to generate quiz questions. Later, they decide to adopt LangChain.

**Which core problem does introducing LangChain directly eliminate in this workflow?**

- [ ] **A.** The underlying LLM producing inaccurate quiz questions when the transcript contains technical jargon
- [ ] **B.** Repeated boilerplate plumbing such as scattered configuration settings, hand-built message lists, and manual hand-offs between calls
- [ ] **C.** The financial cost per token charged by the model provider on OpenRouter
- [ ] **D.** The inability of a base LLM to answer questions about private company documents without external retrieval

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangChain standardizes the plumbing and orchestration around LLM calls, but it does not change the underlying model's reasoning or make answers inherently more accurate.
- **Option B (Correct):** LangChain removes repeated boilerplate—centralizing model configuration (`ChatOpenAI`), turning prompts into reusable templates (`PromptTemplate`, `ChatPromptTemplate`), and structuring multi-step hand-offs through chains.
- **Option C (Incorrect):** LangChain still invokes the same underlying model API via OpenRouter and does not eliminate per-token provider billing.
- **Option D (Incorrect):** Accessing private external data (such as internal HR portals or company documents) requires Retrieval-Augmented Generation (RAG), which is a separate architecture rather than something solved merely by wrapping API calls in LangChain.

</details>

---

### 2. Question

Consider the statement from the session notes: *"LangChain is not just an adapter."*

**Which statements accurately explain why LangChain is more than a simple API adapter? (Select all that apply)**

- [ ] **A.** It wraps repeated application patterns—such as prompt templates and output parsers—into reusable object-oriented abstractions
- [ ] **B.** It replaces the external LLM by running a proprietary transformer model locally inside `langchain_core`
- [ ] **C.** It provides orchestration primitives (like the `|` pipe operator and chains) to compose multiple steps into a pipeline
- [ ] **D.** It automatically rewrites poorly worded user prompts to guarantee higher factual accuracy regardless of the chosen model

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** Beyond connecting to providers, LangChain adds reusable abstractions such as `PromptTemplate`, `ChatPromptTemplate`, and `StrOutputParser` built using object-oriented design patterns.
- **Option B (Incorrect):** LangChain is a framework, not an LLM; behind the scenes it still calls an external model (for example, GPT-4o mini via OpenRouter).
- **Option C (Correct):** LangChain orchestrates multi-step workflows—linking prompt formatting, model invocation, and output parsing into ordered pipelines.
- **Option D (Incorrect):** Output quality still depends on the model and how well the prompt is written; LangChain does not magically rewrite bad prompts into accurate ones.

</details>

---

### 3. Question

In the Pre-Read, LangChain is compared to **railway coach couplings** and a **restaurant kitchen pass**.

**What architectural property do both analogies illustrate?**

- [ ] **A.** Standardized interfaces (`input_variables`, `output_key`, and pipeable components) allow modular steps to connect cleanly without custom glue code
- [ ] **B.** Every LLM call must execute asynchronously in parallel rather than in sequential order
- [ ] **C.** A single LLM prompt must contain all instructions so that multi-step pipelines are never needed
- [ ] **D.** Model providers automatically share conversation memory across independent users

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Like standard railway coach couplings or numbered tickets at a kitchen pass, LangChain's standardized building blocks and matching variable/output names let prompts, models, and chains connect seamlessly without bespoke hand-off glue code.
- **Option B (Incorrect):** Sequential chaining executes steps in an ordered sequence where one step's output feeds the next step's input.
- **Option C (Incorrect):** Real applications frequently require multiple steps (e.g., summarize, then generate quiz questions, then translate), which chains are designed to structure.
- **Option D (Incorrect):** Plain LLM calls are stateless and independent across users; `ChatOpenAI` does not retain memory across turns or share context across sessions.

</details>

---

### 4. Question

When comparing raw OpenRouter API calls (`ask_llm` using `requests.post`) against LangChain (`template | llm | parser`), why do the session notes emphasize learning the raw API approach first?

**Choose the best explanation.**

- [ ] **A.** Raw `requests.post` calls are faster at runtime because LangChain adds an extra local LLM verification step
- [ ] **B.** Understanding headers, request payloads, HTTP status codes (like `200`, `401`, `429`), and nested JSON response parsing (`choices[0].message.content`) prevents treating LangChain like a mysterious black box
- [ ] **C.** LangChain cannot handle HTTP errors or authentication failures, so production code must fall back to `requests.post`
- [ ] **D.** `ChatOpenAI` only works after you manually construct an `Authorization` header dictionary and pass it to `invoke()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangChain does not run a local LLM verification step; it sends the same underlying API request to the provider.
- **Option B (Correct):** The notes compare using LangChain without knowing raw API mechanics to watching a magic show—engineers should understand the HTTP call, JSON payload, status codes, and response structure before relying on framework shortcuts.
- **Option C (Incorrect):** API errors such as `401`, `403`, invalid keys, and timeouts still surface through LangChain because they originate from the underlying API.
- **Option D (Incorrect):** `ChatOpenAI` hides header and payload construction internally using the `api_key` and `base_url` parameters.

</details>

---

### 5. Question

The LangChain ecosystem is split into distinct packages.

**Which statements correctly map each LangChain package to its role in the introductory workflow? (Select all that apply)**

- [ ] **A.** `langchain_core` provides foundational abstractions including prompts, output parsers, and the pipe operator (`|`)
- [ ] **B.** `langchain_openai` acts as the integration bridge connecting LangChain to OpenAI-compatible chat endpoints such as OpenRouter
- [ ] **C.** `langchain` is the umbrella package providing higher-level abstractions and helpers used when building complex workflows and agents
- [ ] **D.** `langchain_openai` is the core package required to define `PromptTemplate` and `StrOutputParser`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `langchain_core` houses the base building blocks (`PromptTemplate`, `ChatPromptTemplate`, `StrOutputParser`, and the LCEL pipe operator `|`).
- **Option B (Correct):** `langchain_openai` provides `ChatOpenAI`, the integration layer that communicates with OpenAI models and OpenAI-compatible endpoints like OpenRouter.
- **Option C (Correct):** `langchain` is the main umbrella package built on top of `langchain_core` and integration packages for higher-level helpers and agents.
- **Option D (Incorrect):** `PromptTemplate` and `StrOutputParser` are imported from `langchain_core.prompts` and `langchain_core.output_parsers`, not `langchain_openai`.

</details>

---

### 6. Question

A developer wants to switch a working LangChain application from an OpenAI model on OpenRouter to an Anthropic Claude model.

**Which class change is explicitly recommended in the session notes for Anthropic models?**

- [ ] **A.** Keep `ChatOpenAI` and import `PromptTemplate` from `langchain_anthropic`
- [ ] **B.** Replace `ChatOpenAI` with `ChatAnthropic` (from the `langchain_anthropic` integration package) and pass the Claude model name
- [ ] **C.** Replace `StrOutputParser` with `AnthropicResponseParser` because `StrOutputParser` only works with OpenAI JSON schemas
- [ ] **D.** Rewrite every `ChatPromptTemplate` into raw `requests.post` payloads because Anthropic does not support prompt templates

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `PromptTemplate` lives in `langchain_core.prompts` regardless of provider; provider integrations supply the chat model class.
- **Option B (Correct):** Because LangChain separates provider integrations from core abstractions, switching to Anthropic involves swapping `ChatOpenAI` for `ChatAnthropic` (via `langchain_anthropic`) with a Claude model name.
- **Option C (Incorrect):** `StrOutputParser` abstracts away provider-specific response JSON differences and works across chat models.
- **Option D (Incorrect):** `ChatPromptTemplate` is provider-agnostic and lives in `langchain_core.prompts`.

</details>

---

### 7. Question

A student notices that after changing `model="openai/gpt-4o-mini"` to a different model inside `ChatOpenAI`, the tone and phrasing of every answer changes noticeably, even though the prompt templates and chain did not change.

**How should this behavior be diagnosed according to the Pre-Read?**

- [ ] **A.** LangChain's `StrOutputParser` randomly alters the tone of responses when the model string changes
- [ ] **B.** `ChatOpenAI` automatically increases `temperature` to `1.0` whenever a non-default model is selected
- [ ] **C.** This is expected: LangChain standardizes the plumbing, while the underlying model still decides what text it generates
- [ ] **D.** The pipe operator (`|`) reorders system and human messages for certain model names

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `StrOutputParser` only extracts the string content from the model's response message without rewriting tone.
- **Option B (Incorrect):** `ChatOpenAI` uses the explicit `temperature` configured by the developer (or the class default) rather than overriding it to `1.0` based on model name.
- **Option C (Correct):** As noted in Problem #7 of the Pre-Read ("Expecting the framework to change the model"), LangChain standardizes the wiring, while the chosen model determines the actual output style and content.
- **Option D (Incorrect):** The pipe operator passes the formatted prompt directly to the model without reordering roles.

</details>

---

### 8. Question

Why does `ChatOpenAI` work seamlessly with OpenRouter (`base_url="https://openrouter.ai/api/v1"`) even though OpenRouter is not OpenAI itself?

**Select the single best reason.**

- [ ] **A.** `ChatOpenAI` automatically translates OpenAI payloads into OpenRouter's proprietary XML protocol
- [ ] **B.** OpenRouter exposes an OpenAI-compatible API endpoint, so overriding `base_url` routes `ChatOpenAI` requests to OpenRouter using the same API format
- [ ] **C.** `langchain_openai` bundles a local proxy server that converts all URLs into `api.openai.com`
- [ ] **D.** OpenRouter ignores the `model` parameter and always runs `gpt-4o-mini` regardless of configuration

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** OpenRouter uses JSON over an OpenAI-compatible HTTP REST interface, not proprietary XML.
- **Option B (Correct):** As stated in the Pre-Read, OpenRouter exposes an OpenAI-compatible endpoint, which is why `ChatOpenAI` works simply by pointing `base_url` to `https://openrouter.ai/api/v1` and supplying an OpenRouter API key.
- **Option C (Incorrect):** `langchain_openai` sends requests directly to the configured `base_url` rather than rewriting it back to `api.openai.com`.
- **Option D (Incorrect):** OpenRouter routes requests to the specific model requested via the `model` parameter (e.g., `"openai/gpt-4o-mini"`).

</details>

---

### 9. Question

Compare `PromptTemplate` and `ChatPromptTemplate` based on the Notes and Pre-Read.

**Which statements accurately describe when and how to use each class? (Select all that apply)**

- [ ] **A.** `PromptTemplate` builds a single block of text and is ideal when you have a simple prompt without a system persona
- [ ] **B.** `ChatPromptTemplate` builds a list of role-tagged messages (such as `system` and `human`/`user`) and is the right choice when defining a persona plus a user message
- [ ] **C.** Both classes support reusable named placeholders inside curly braces `{...}`
- [ ] **D.** `ChatPromptTemplate` cannot be used with the `|` pipe operator and must only be run inside `SequentialChain`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The rule of thumb in the Notes states: if your prompt needs a persona, reach for `ChatPromptTemplate`; otherwise, start with `PromptTemplate`.
- **Option B (Correct):** `ChatPromptTemplate.from_messages(...)` constructs a list of role-tagged messages (e.g., `SystemMessage` and `HumanMessage`), separating system instructions/personas from user queries.
- **Option C (Correct):** Both `PromptTemplate.from_template(...)` and `ChatPromptTemplate.from_messages(...)` use `{variable_name}` placeholders that are dynamically filled at runtime.
- **Option D (Incorrect):** `ChatPromptTemplate` plugs directly into LCEL chains with the pipe operator (`chat_template | llm | parser`), as shown repeatedly in both the Notes and the notebook.

</details>

---

### 10. Question

In `ChatPromptTemplate.from_messages(...)`, a system message is defined to assign a **persona** to the LLM (for example, `"patient elementary school teacher"` vs. `"Aggressive sarcastic trainer"`).

**Why does changing only the system persona alter the model's answer to the exact same question?**

- [ ] **A.** Each persona invokes a completely separate neural network stored inside `ChatPromptTemplate`
- [ ] **B.** The system message sets behavioral and tonal instructions that condition how the model frames its explanation, similar to role-play
- [ ] **C.** Changing the persona automatically lowers `temperature` to `0.0` for technical roles and raises it to `1.0` for creative roles
- [ ] **D.** The parser rewrites the human message before sending it to the LLM whenever a system message is present

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The same underlying LLM handles both requests; `ChatPromptTemplate` does not store separate neural networks.
- **Option B (Correct):** Like a student in a role-play exercise or a team lead vs. senior engineer answering the same question, the system persona guides the model's tone, vocabulary, and framing.
- **Option C (Incorrect):** Temperature is configured on the `ChatOpenAI` model instance and is not modified by prompt text.
- **Option D (Incorrect):** The output parser runs *after* the LLM responds, not before.

</details>

---

### 11. Question

Review the raw response object returned by `llm.invoke("...")` without an output parser versus using `StrOutputParser`.

**Which statements accurately describe the raw LLM response and `StrOutputParser`? (Select all that apply)**

- [ ] **A.** Calling `llm.invoke(...)` directly returns an `AIMessage` response object whose text must be accessed via `.content`
- [ ] **B.** Underlying raw LLM responses carry metadata beyond the text, such as `finish_reason` (`"stop"` for normal completion vs. a max-tokens indicator when cut off)
- [ ] **C.** `StrOutputParser` extracts only the text content as a plain Python `str`, eliminating manual `.content` or nested JSON indexing
- [ ] **D.** `StrOutputParser` automatically retries failed HTTP 429 rate-limit responses up to five times

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In the Notes and notebook, `response = llm.invoke(...)` returns a message object whose text is printed with `print(response.content)`.
- **Option B (Correct):** The Notes explain that raw LLM responses contain additional metadata fields such as `finish_reason` (indicating normal completion via `stop` or truncation due to max tokens).
- **Option C (Correct):** `StrOutputParser` abstracts away provider-specific response structures and returns just the plain text string.
- **Option D (Incorrect):** `StrOutputParser` only parses the model's output message into a string; it does not implement HTTP 429 retry loops.

</details>

---

### 12. Question

Examine the `temperature` parameter discussed in the Notes and `video_summary.md`.

**Which configuration is best suited when you want highly consistent, deterministic responses versus more varied, creative responses?**

- [ ] **A.** Use `temperature=0.0` for deterministic consistency, `temperature=0.7` as a balanced default, and `temperature=1.0` for higher creativity
- [ ] **B.** Use `temperature=1.0` for deterministic consistency and `temperature=0.0` for maximum randomness
- [ ] **C.** Use `temperature=0.7` exclusively for `PromptTemplate` and `temperature=0.0` exclusively for `ChatPromptTemplate`
- [ ] **D.** Set `temperature` on `StrOutputParser()` rather than `ChatOpenAI()` so the parser controls creativity

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Lower values (e.g., `0.0`) yield more deterministic, consistent responses; `0.7` balances consistency and creativity; higher values (e.g., `1.0`) produce more varied, creative outputs.
- **Option B (Incorrect):** This reverses the scale of `temperature`.
- **Option C (Incorrect):** `temperature` is a model parameter on `ChatOpenAI`, independent of whether `PromptTemplate` or `ChatPromptTemplate` is used.
- **Option D (Incorrect):** `temperature` is passed to `ChatOpenAI(...)`, not `StrOutputParser()`.

</details>

---

### 13. Question

Consider how LangChain handles multiple users and private organizational data in the introductory setup (`ChatOpenAI` + `ChatPromptTemplate` + `StrOutputParser`).

**Which statements are true about the limitations of a plain LLM chain? (Select all that apply)**

- [ ] **A.** `ChatOpenAI` on its own has no built-in memory of earlier conversation turns
- [ ] **B.** Different users calling the same LLM service get independent sessions, so one user's conversation is invisible to another
- [ ] **C.** A plain LLM chain cannot answer questions about private company data it has never seen (such as internal HR policies); solving that requires RAG
- [ ] **D.** Using `ChatPromptTemplate` automatically connects the LLM to your company's internal HR database

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** As noted in the Notes ("No memory"), `ChatOpenAI` alone does not remember prior turns unless conversation history is explicitly managed and passed in.
- **Option B (Correct):** Each invocation/session is independent; separate users do not see each other's prompts or responses.
- **Option C (Correct):** An LLM lacks access to unseen private data such as internal HR portals; Retrieval-Augmented Generation (RAG) is required for that.
- **Option D (Incorrect):** `ChatPromptTemplate` only formats role-tagged messages; it does not perform retrieval or database connections.

</details>

---

### 14. Question

In `5. Getting Started with LangChain_Notes.md`, the author explains the relationship between **LCEL (the pipe operator `|`)** and older classes like **`LLMChain`** and **`SequentialChain`** shown in `Pre-Read.md`.

**Which statement accurately describes their relationship?**

- [ ] **A.** `LLMChain` and `SequentialChain` are legacy chain classes (moved to `langchain-classic` in LangChain 1.x), whereas `template | llm | parser` and sequential `.invoke()` calls achieve the same goal in modern LangChain
- [ ] **B.** `LLMChain` is required inside `template | llm | parser` because `PromptTemplate` cannot connect directly to `ChatOpenAI`
- [ ] **C.** `SequentialChain` is faster than calling `.invoke()` on two LCEL chains because it merges both prompts into a single LLM API call
- [ ] **D.** `LLMChain` replaces `StrOutputParser` by returning an unparsed HTTP JSON object

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Pre-Read footer and the Notes clarify that `LLMChain` and `SequentialChain` are older/legacy classes (moved to `langchain-classic` in LangChain 1.x), while LCEL (`template | llm | parser`) and chained `.invoke()` calls represent the modern recommended approach.
- **Option B (Incorrect):** `PromptTemplate`, `ChatOpenAI`, and `StrOutputParser` are directly composable via `|` without wrapping them in `LLMChain`.
- **Option C (Incorrect):** A two-step `SequentialChain` still executes two sequential LLM calls, just like invoking two LCEL chains in sequence.
- **Option D (Incorrect):** `LLMChain` is a legacy chain wrapper, not a replacement for `StrOutputParser` that returns raw HTTP JSON.

</details>

---

### 15. Question

Look closely at the **Pre-Read** practice problem where `summary_chain` has `output_key="summary"`, and the next prompt in a `SequentialChain` expects `{text}`.

**What happens when `SequentialChain` is constructed or executed with this mismatch?**

- [ ] **A.** `SequentialChain` automatically renames `summary` to `text` using semantic similarity
- [ ] **B.** The wiring breaks because `output_key` of step 1 (`"summary"`) does not match the input variable expected by step 2 (`"text"`)
- [ ] **C.** Step 2 runs with an empty string `""` for `{text}` and silently succeeds
- [ ] **D.** Step 1 fails before any LLM call because `output_key` must always be `"text"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangChain requires exact string name matching between `output_key` and downstream template placeholders; it does not infer semantic synonyms.
- **Option B (Correct):** As highlighted in Pre-Read Problem #6 ("Chain wiring mismatch") and Step 4 ("Watch out"), the `output_key` of one chain must exactly match the placeholder variable name expected by the next prompt, or the chain wiring fails.
- **Option C (Incorrect):** Missing required input variables raise an error rather than silently substituting an empty string.
- **Option D (Incorrect):** `output_key` can be any valid name (such as `"summary"` or `"quiz"`), provided downstream consumers use that exact name.

</details>

---

### 16. Question

In `Pre-Read.md`, a developer writes a two-step raw OpenAI script where the first call sets `summary = r1.choices[0].message.content`, and the second call's f-string references `{sumary}` (misspelled).

**Why is this bug particularly costly in the raw API script?**

- [ ] **A.** It corrupts the `OPENROUTER_API_KEY` environment variable permanently
- [ ] **B.** The typo is only encountered at runtime *after* the first paid LLM API call (`r1`) has already completed
- [ ] **C.** OpenRouter charges a double penalty fee whenever an f-string fails in Python
- [ ] **D.** Python silently sends the literal string `"{sumary}"` to the second LLM call instead of raising an error

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A Python `NameError` on `{sumary}` has no effect on environment variables.
- **Option B (Correct):** Because the f-string for the second call is evaluated only after `r1` completes, the `NameError` crashes the script *after* you have already paid for and waited on the first LLM call.
- **Option C (Incorrect):** Python crashes locally before the second HTTP request is even sent; there is no OpenRouter penalty fee.
- **Option D (Incorrect):** In an f-string `f"... {sumary}"`, Python evaluates `sumary` as a variable and raises `NameError` when it does not exist.

</details>

---

### 17. Question

**Which best practices are included in the End-State Standard checklist in `Pre-Read.md`? (Select all that apply)**

- [ ] **A.** Configure the model, `base_url`, and environment-backed API key in a single place rather than repeating them across scripts
- [ ] **B.** Represent every prompt as a reusable template with named variables instead of scattered f-strings
- [ ] **C.** Keep template variable names, `output_key` values, and chain input keys consistent across steps
- [ ] **D.** Hard-code the OpenRouter API key directly inside `ChatOpenAI(api_key="sk-or-...")` so the script runs without environment variables

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Centralizing model configuration (`model`, `base_url`, and `os.environ[...]`) in one `ChatOpenAI` instance makes swapping models or rotating keys a one-line change.
- **Option B (Correct):** Prompts should be reusable `PromptTemplate` or `ChatPromptTemplate` objects with named blanks.
- **Option C (Correct):** Matching names across template placeholders, `output_key`s, and chain inputs prevents wiring mismatches.
- **Option D (Incorrect):** Hard-coding API keys in source code is explicitly flagged as a bad practice; keys must be read from environment variables or notebook secrets (`os.environ["OPENROUTER_API_KEY"]` or `userdata.get(...)`).

</details>

---

### 18. Question

In `5. Getting Started with LangChain_Notes.md`, the author writes:
`chain = template | llm | parser`
`result = chain.invoke({"topic": "photosynthesis"})`

**In what exact order do data and control flow through this LCEL chain?**

- [ ] **A.** `parser` parses the dictionary -> `llm` fills placeholders -> `template` sends the HTTP request
- [ ] **B.** `template` formats `{"topic": "photosynthesis"}` into a prompt -> `llm` calls the model and returns a message object -> `parser` extracts the plain string content
- [ ] **C.** `llm` generates text -> `template` injects `{topic}` into the LLM's reply -> `parser` sends the reply to OpenRouter
- [ ] **D.** All three components run in parallel on `{"topic": "photosynthesis"}` and merge their strings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Data flows left-to-right across the pipe operator (`|`), not right-to-left.
- **Option B (Correct):** First, `template` substitutes `"photosynthesis"` for `{topic}`; second, `llm` sends that formatted prompt to the model and produces an `AIMessage`; third, `parser` (`StrOutputParser`) extracts and returns the string content.
- **Option C (Incorrect):** The template formats the *input* before calling the LLM, not the LLM's output.
- **Option D (Incorrect):** A pipe chain (`|`) is sequential, not parallel.

</details>

---

### 19. Question

Consider a `PromptTemplate` defined as:
`template = PromptTemplate.from_template("Write a one-sentence summary of the following topic for a beginner: {topic}")`

**What happens if a developer calls `template.format(Topic="photosynthesis")` (with a capital `T`)?**

- [ ] **A.** LangChain normalizes placeholder keys to lowercase, so it succeeds and fills `"photosynthesis"`
- [ ] **B.** It raises a `KeyError` because placeholder names in LangChain templates are case-sensitive (`"topic"` != `"Topic"`)
- [ ] **C.** It returns the literal template string with `{topic}` left unreplaced
- [ ] **D.** It calls the LLM to ask what `"Topic"` means

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Placeholder names are strictly case-sensitive in LangChain.
- **Option B (Correct):** As warned in the Notes ("Watch out for: placeholder names are case sensitive"), `"Topic"` does not match `{topic}`, causing a `KeyError` for the missing `"topic"` variable.
- **Option C (Incorrect):** Calling `.format(...)` without supplying the required `{topic}` key raises an exception rather than silently returning `{topic}`.
- **Option D (Incorrect):** `.format(...)` is purely local string/prompt formatting and never makes an LLM API call.

</details>

---

### 20. Question

In `5. Getting Started with LangChain_Notes.md`, the phrase **"orchestration"** is introduced.

**What does orchestration mean in the context of a LangChain chain?**

- [ ] **A.** Coordinating multiple ordered steps—such as formatting a prompt, invoking an LLM, parsing its output, and passing results to subsequent calls—into a unified pipeline
- [ ] **B.** Fine-tuning the weights of GPT-4o mini on a GPU cluster before inference
- [ ] **C.** Compressing JSON payloads using gzip before sending them over HTTPS
- [ ] **D.** Balancing HTTP traffic across multiple OpenRouter API keys using round-robin DNS

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes draw an analogy to an ML pipeline: coordinating ordered steps (prompt -> model -> parser, or chain 1 -> chain 2) is orchestration.
- **Option B (Incorrect):** LangChain does not train or fine-tune model weights in these chains.
- **Option C (Incorrect):** HTTP compression is transport-level, not application-level step orchestration.
- **Option D (Incorrect):** DNS load balancing is unrelated to chaining prompts, models, and parsers.

</details>

---

### 21. Question

A developer wants to feed a **photograph of kitchen ingredients** directly into the ingredient-to-dish pipeline described at the end of `5. Getting Started with LangChain_Notes.md`.

**What limitation do the Notes highlight regarding this idea?**

- [ ] **A.** `StrOutputParser` strips out image captions, making photo inputs impossible in Python
- [ ] **B.** The introductory setup uses text prompts with GPT-4o mini as a text pipeline; accepting a photo directly requires a multimodal input workflow rather than plain text `{ingredients}`
- [ ] **C.** `ChatPromptTemplate` automatically converts `.jpg` files into base64 text strings when passed to `{dish}`
- [ ] **D.** LangChain only supports audio inputs and cannot work with images under any integration

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `StrOutputParser` parses the *output* of the model, not the input photo.
- **Option B (Correct):** The Notes explicitly point out that feeding a photo of ingredients instead of text requires a multimodal model/input setup, whereas the exercise uses text.
- **Option C (Incorrect):** `ChatPromptTemplate` does not automatically encode image files from plain string placeholders.
- **Option D (Incorrect):** Multimodal models can process images when configured with multimodal inputs; it is just outside the text-only exercise shown in the Notes.

</details>

---

### 22. Question

Examine the `SequentialChain` example in `Pre-Read.md`:
```python
pipeline = SequentialChain(
    chains=[summary_chain, quiz_chain],
    input_variables=["transcript"],
    output_variables=["summary", "quiz"],
)
```

**Which statements about `SequentialChain` and its constituent `LLMChain` objects are true? (Select all that apply)**

- [ ] **A.** `summary_chain` must define `output_key="summary"` so `quiz_chain`'s prompt (`{summary}`) and `output_variables` can reference `"summary"`
- [ ] **B.** Because `output_variables=["summary", "quiz"]`, invoking `pipeline` returns both the intermediate `"summary"` and the final `"quiz"`
- [ ] **C.** `input_variables=["transcript"]` declares the initial dictionary key required when calling `pipeline.invoke(...)`
- [ ] **D.** `SequentialChain` executes `quiz_chain` before `summary_chain` because `"quiz"` comes last alphabetically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `output_key="summary"` labels the output of `summary_chain` so `quiz_chain` can consume `{summary}` and `SequentialChain` can expose `"summary"`.
- **Option B (Correct):** Listing both `"summary"` and `"quiz"` in `output_variables` ensures both keys appear in the output dictionary returned by `pipeline.invoke(...)`.
- **Option C (Correct):** `input_variables=["transcript"]` specifies the top-level input key passed to `pipeline.invoke({"transcript": ...})`.
- **Option D (Incorrect):** `SequentialChain` executes the chains in the exact list order given by `chains=[summary_chain, quiz_chain]`, not alphabetically.

</details>

---

### 23. Question

In `video_summary.md`, the manual approach before LangChain is summarized as taking approximately **12+ lines of code**, whereas the LangChain approach reduces the core execution flow to approximately **2–3 lines** once components are defined.

**Which manual tasks disappear from the developer's per-call code when moving to LangChain? (Select all that apply)**

- [ ] **A.** Manually constructing `Authorization` HTTP headers per request
- [ ] **B.** Manually assembling the JSON request payload dictionary of system and user role dictionaries
- [ ] **C.** Manually indexing nested JSON response keys such as `response.json()["choices"][0]["message"]["content"]`
- [ ] **D.** Obtaining an API key from OpenRouter in the first place

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ChatOpenAI` handles authorization headers automatically using `api_key`.
- **Option B (Correct):** `ChatPromptTemplate` constructs the structured role-tagged messages instead of hand-crafted dictionaries.
- **Option C (Correct):** `StrOutputParser` extracts the string content without manual nested JSON indexing.
- **Option D (Incorrect):** You still need a valid `OPENROUTER_API_KEY` for authentication even when using LangChain.

</details>

---

### 24. Question

A student reads `ChatPromptTemplate.from_messages([("system", "..."), ("human", "{question}")])` in `5. Getting Started with LangChain_Notes.md` and `("user", "{question}")` in `Getting Started with LangChain.ipynb`.

**When `chat_template.format_messages(question="...")` runs in the notebook, what message types are produced?**

- [ ] **A.** `[SystemMessage(...), UserMessage(...)]`
- [ ] **B.** `[SystemMessage(...), HumanMessage(...)]`
- [ ] **C.** `[DeveloperMessage(...), PromptMessage(...)]`
- [ ] **D.** Two plain Python strings inside a tuple

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangChain represents user turns with `HumanMessage` (whose `.type` is `"human"`), not `UserMessage`.
- **Option B (Correct):** Even when `"user"` is passed as the role tuple in `from_messages`, LangChain maps it to `HumanMessage` (`m.type == "human"`), as directly observed in Cell 13 and Cell 14 of the notebook.
- **Option C (Incorrect):** Neither `DeveloperMessage` nor `PromptMessage` is produced by that call.
- **Option D (Incorrect):** `format_messages` returns a Python `list` of LangChain message objects (`SystemMessage`, `HumanMessage`), not a tuple of raw strings.

</details>

---

### 25. Question

A team plans to scale their LangChain workflow to reuse prompts across three different projects and rotate their OpenRouter API key monthly.

**Which two design choices directly support both goals?**

- [ ] **A.** Store the key in an environment variable read once into `ChatOpenAI`, and define prompts as standalone `PromptTemplate` / `ChatPromptTemplate` objects
- [ ] **B.** Copy the raw `requests.post` helper into each project folder and hard-code the key as a global constant
- [ ] **C.** Replace `StrOutputParser` with `json.loads` inside every caller function
- [ ] **D.** Merge all three projects' prompts into one massive f-string passed directly to `llm.invoke()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Reading the key from an environment variable in one `ChatOpenAI` setup makes key rotation effortless, and defining prompts as `PromptTemplate` / `ChatPromptTemplate` instances makes them modular, reusable assets across projects.
- **Option B (Incorrect):** Copying boilerplate and hard-coding secrets directly reintroduces the exact maintenance and security problems LangChain is meant to remove.
- **Option C (Incorrect):** `StrOutputParser` already removes manual JSON digging; replacing it with `json.loads` adds brittle boilerplate.
- **Option D (Incorrect):** Combining unrelated prompts into one huge f-string destroys modularity and reusability.

</details>

---

### 26. Question

A developer inspects the three-package split of LangChain described in the Notes (`langchain_core`, `langchain_openai`, `langchain`).

**Which imports belong strictly to `langchain_core` in the introductory notebook? (Select all that apply)**

- [ ] **A.** `PromptTemplate`
- [ ] **B.** `ChatPromptTemplate`
- [ ] **C.** `StrOutputParser`
- [ ] **D.** `ChatOpenAI`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `PromptTemplate` is imported from `langchain_core.prompts`.
- **Option B (Correct):** `ChatPromptTemplate` is imported from `langchain_core.prompts`.
- **Option C (Correct):** `StrOutputParser` is imported from `langchain_core.output_parsers`.
- **Option D (Incorrect):** `ChatOpenAI` is a provider integration class imported from `langchain_openai`, not `langchain_core`.

</details>

---

### 27. Question

Suppose a teammate claims: *"Since we installed `langchain`, we no longer need `langchain_openai` or an OpenRouter API key to run GPT-4o mini."*

**Why is this claim incorrect?**

- [ ] **A.** `langchain` only contains `StrOutputParser`, while `ChatOpenAI` is inside `langchain_core`
- [ ] **B.** LangChain is an orchestration framework rather than an LLM host; `langchain_openai` provides the OpenAI-compatible connector, and OpenRouter still requires a valid API key to run models
- [ ] **C.** GPT-4o mini weights are bundled inside `langchain_core` and do not use OpenRouter at all
- [ ] **D.** `langchain` only supports Hugging Face models and cannot call GPT-4o mini

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `StrOutputParser` is in `langchain_core`, and `ChatOpenAI` is in `langchain_openai`.
- **Option B (Correct):** LangChain is not a model itself; it needs the integration package (`langchain_openai`) to talk to the OpenAI-compatible OpenRouter endpoint and an `OPENROUTER_API_KEY` for authentication.
- **Option C (Incorrect):** No LLM model weights are bundled in `langchain_core`.
- **Option D (Incorrect):** OpenAI models are supported through `langchain_openai` (and via OpenRouter's OpenAI-compatible `base_url`), whereas Hugging Face models use `langchain_huggingface`.

</details>

---

### 28. Question

Examine the `ChatOpenAI` initialization in `5. Getting Started with LangChain_Notes.md`:
```python
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=userdata.get("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7,
)
```

**Which statements about this `llm` object are accurate? (Select all that apply)**

- [ ] **A.** Calling `llm.invoke("Say hello in exactly five words")` sends an API request to OpenRouter rather than running locally
- [ ] **B.** `llm` automatically remembers the previous call's prompt when you call `llm.invoke(...)` a second time
- [ ] **C.** Swapping `"openai/gpt-4o-mini"` for a larger model like GPT-4 Turbo increases per-call cost
- [ ] **D.** An invalid `OPENROUTER_API_KEY` still triggers an authentication error (such as HTTP 401/403) from the API

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `ChatOpenAI` points at OpenRouter via `base_url` and calls the live remote model on `.invoke(...)`.
- **Option B (Incorrect):** The Notes explicitly state under practical notes: "No memory. `ChatOpenAI` on its own does not remember earlier turns."
- **Option C (Correct):** Larger models (e.g., GPT-4 Turbo or GPT-5) cost more per request, which is why GPT-4o mini is used for practice.
- **Option D (Correct):** API authentication errors (`401`, `403`, invalid key) and timeouts still come directly from the API.

</details>

---

### 29. Question

In `5. Getting Started with LangChain_Notes.md`, the `finish_reason` field on a raw LLM response object is discussed.

**What does `finish_reason` tell an engineer?**

- [ ] **A.** Whether the model stopped generating normally (`stop`) or was cut off because it hit a max-tokens limit
- [ ] **B.** Which Python version executed `StrOutputParser`
- [ ] **C.** How many times `ChatPromptTemplate` formatted `{topic}`
- [ ] **D.** The exact dollar balance remaining on the OpenRouter account

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the Notes, `finish_reason` indicates why generation ended—`"stop"` means normal completion, while a max-tokens indicator means the response was truncated.
- **Option B (Incorrect):** `finish_reason` is model-API response metadata, unrelated to Python version.
- **Option C (Incorrect):** Prompt formatting happens locally before the API call and is not tracked by `finish_reason`.
- **Option D (Incorrect):** Account billing balance is not reported via `finish_reason`.

</details>

---

### 30. Question

Consider a prompt template written as:
`PromptTemplate.from_template("Explain {topic} to a {audience}")`

**Which of the following calls will succeed cleanly without raising a missing-variable error? (Select all that apply)**

- [ ] **A.** `template.format(topic="joins", audience="beginner")`
- [ ] **B.** `template.invoke({"topic": "joins", "audience": "senior engineer"})`
- [ ] **C.** `template.format(topic="joins")`
- [ ] **D.** `template.format(Topic="joins", Audience="beginner")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Both required placeholders (`topic` and `audience`) are provided with matching lowercase names.
- **Option B (Correct):** Passing a dictionary with both `"topic"` and `"audience"` to `.invoke(...)` supplies every required variable.
- **Option C (Incorrect):** `audience` is missing, matching Pre-Read Practice Exercise 1 (missing variable error).
- **Option D (Incorrect):** Placeholder names are case-sensitive (`Topic` and `Audience` do not match `topic` and `audience`).

</details>

---

### 31. Question

Why does `video_summary.md` highlight **reusability** and **modularity** as two of LangChain's key advantages?

**Select the statement that best captures both terms as demonstrated in the lesson.**

- [ ] **A.** Reusability means prompts/chains can be invoked across different inputs and projects without rewriting boilerplate, while modularity means components like models or parsers can be swapped cleanly
- [ ] **B.** Reusability means caching all past LLM answers forever, while modularity means splitting one prompt string into separate `.txt` files
- [ ] **C.** Reusability means sharing one user's chat history across all users, while modularity means disabling `temperature`
- [ ] **D.** Reusability and modularity only apply to legacy `LLMChain` objects and do not exist in LCEL pipe chains

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `video_summary.md`, reusability refers to reusing prompt templates and chains across inputs/projects, and modularity refers to swapping models (e.g., GPT-4o mini -> GPT-4 Turbo or `ChatAnthropic`), prompts, or parsers independently.
- **Option B (Incorrect):** LangChain templates do not cache LLM responses forever, and modularity refers to component interfaces rather than `.txt` file splitting.
- **Option C (Incorrect):** Sessions are independent across users, and `temperature` remains active.
- **Option D (Incorrect):** LCEL pipe chains (`template | llm | parser`) are specifically modular and reusable.

</details>

---

### 32. Question

Compare `story_pipeline(genre)` in `Getting Started with LangChain.ipynb` with `SequentialChain` in `Pre-Read.md`.

**Which statements accurately compare the two implementations? (Select all that apply)**

- [ ] **A.** Both execute two sequential LLM calls where the first call's output (`premise` / `summary`) feeds into the second call's input
- [ ] **B.** `story_pipeline` uses modern LCEL pipe chains (`template | llm | parser`) invoked inside a Python function, whereas `SequentialChain` wraps legacy `LLMChain` instances
- [ ] **C.** Both return a structured result containing both the intermediate output and the final output
- [ ] **D.** `story_pipeline` requires importing `SequentialChain` from `langchain.chains` to run

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In both patterns, step 1 generates an intermediate text (`premise` or `summary`) and step 2 uses it to generate the final text (`opening_line` or `quiz`).
- **Option B (Correct):** The Notes explain that invoking two LCEL chains in sequence inside a helper function is the modern equivalent of `SequentialChain`.
- **Option C (Correct):** `story_pipeline` returns `{"genre": genre, "premise": premise, "opening_line": opening_line}`, and `SequentialChain` with `output_variables=["summary", "quiz"]` returns both intermediate and final outputs.
- **Option D (Incorrect):** `story_pipeline` is a pure Python function calling `.invoke()` on LCEL chains and does not import `SequentialChain`.

</details>

---

### 33. Question

In `Pre-Read.md`, a developer updates a project from an older LangChain release to **LangChain 1.x**, and their import `from langchain.chains import LLMChain, SequentialChain` breaks.

**What explains this failure according to the Pre-Read note?**

- [ ] **A.** `LLMChain` and `SequentialChain` were renamed to `PromptTemplate` and `ChatPromptTemplate`
- [ ] **B.** Recent LangChain versions mark `LLMChain` and `SequentialChain` as legacy, moving them to `langchain-classic` in LangChain 1.x
- [ ] **C.** `LLMChain` only exists inside `langchain_openai` in LangChain 1.x
- [ ] **D.** LangChain 1.x forbids multi-step pipelines entirely

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `PromptTemplate` and `ChatPromptTemplate` are prompt classes in `langchain_core.prompts`, not renamed chain classes.
- **Option B (Correct):** The bottom note of `Pre-Read.md` explicitly warns that `LLMChain` and `SequentialChain` are legacy classes imported from `langchain-classic` in LangChain 1.x rather than `langchain.chains`.
- **Option C (Incorrect):** `langchain_openai` contains OpenAI model integrations like `ChatOpenAI`, not `LLMChain`.
- **Option D (Incorrect):** Multi-step pipelines are supported natively in LangChain 1.x via LCEL (`|`) and sequential `.invoke()` orchestration.

</details>

---

### 34. Question

Look at the two prompt templates in `5. Getting Started with LangChain_Notes.md`:
1. `"Write a one-sentence summary of the following topic for a beginner: {topic}"` (`PromptTemplate`)
2. `[("system", "You are a concise assistant. Always answer in one short sentence."), ("human", "{question}")]` (`ChatPromptTemplate`)

**Why is `ChatPromptTemplate` preferred over `PromptTemplate` for the second case?**

- [ ] **A.** `PromptTemplate` cannot accept any placeholder variables like `{question}`
- [ ] **B.** `ChatPromptTemplate` separates the system persona/behavior instruction from the user's message using explicit message roles
- [ ] **C.** `ChatPromptTemplate` automatically calls `StrOutputParser` without needing `|`
- [ ] **D.** `PromptTemplate` only works with Anthropic models, whereas `ChatPromptTemplate` works with OpenAI

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `PromptTemplate` supports placeholders such as `{topic}`.
- **Option B (Correct):** As stated in the Notes' rule of thumb, `ChatPromptTemplate` is the right tool when you need a role-tagged `system` message (persona/rules) alongside a `human` (`user`) message.
- **Option C (Incorrect):** `ChatPromptTemplate` outputs formatted messages (`ChatPromptValue` / list of messages); you still chain `| llm | parser` to invoke the model and extract a string.
- **Option D (Incorrect):** Both templates are provider-agnostic classes in `langchain_core.prompts`.

</details>

---

### 35. Question

During a live demonstration, two students run `premise_chain.invoke({"genre": "horror"})` at `temperature=0.7` with the exact same `OPENROUTER_API_KEY` configuration and get two different horror story premises.

**What is the accurate explanation?**

- [ ] **A.** One student accidentally called `PromptTemplate` instead of `ChatPromptTemplate`
- [ ] **B.** `ChatOpenAI` caches the first student's response and intentionally scrambles it for the second student
- [ ] **C.** With `temperature=0.7` on a creative generation task, model sampling introduces variation across runs
- [ ] **D.** `StrOutputParser` rewrites sentences dynamically on each call

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Both students ran the exact same `premise_chain`.
- **Option B (Incorrect):** Independent calls do not cache-and-scramble another user's response.
- **Option C (Correct):** The Notes explicitly reassure learners that creative tasks with `temperature=0.7` (or `1.0`) naturally produce different outputs on each run.
- **Option D (Incorrect):** `StrOutputParser` only extracts the returned message content verbatim.

</details>

---

### 36. Question

**Scenario:** A Hyderabad real-estate company wants to automate property marketing in three sequential steps:
1. Turn raw property details (`raw_details`) into a polished listing description (`listing`).
2. Translate `listing` into Hindi (`hindi_listing`).
3. Write a short social media post (`social_post`) from `hindi_listing` (or the listing).

**Which LCEL pipeline design follows every rule from the Pre-Read and Notes? (Select all that apply)**

- [ ] **A.** Define one shared `llm = ChatOpenAI(...)` configured via `os.environ["OPENROUTER_API_KEY"]` and one `parser = StrOutputParser()`
- [ ] **B.** Create three reusable `ChatPromptTemplate` objects whose placeholders (`{raw_details}`, `{listing}`, `{hindi_listing}`) match the Python variables passed between `.invoke()` calls
- [ ] **C.** Hard-code the raw property details inside the system message of step 1 and duplicate `ChatOpenAI(...)` three times
- [ ] **D.** Wrap the three `chain.invoke(...)` calls in a reusable Python function `real_estate_pipeline(raw_details)` returning a dictionary of outputs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Centralizing `llm` and `parser` avoids repeating model settings across steps.
- **Option B (Correct):** Named placeholders matching the intermediate outputs (`listing`, `hindi_listing`) cleanly connect the three chains without wiring mismatches (Pre-Read Practice Exercise 3).
- **Option C (Incorrect):** Hard-coding input details defeats template reusability, and duplicating `ChatOpenAI` settings violates the one-connector standard.
- **Option D (Correct):** Wrapping the three sequential `.invoke()` calls in a Python function mirrors `story_pipeline` and `dish_fact_pipeline` from the Notes and notebook.

</details>

---

### 37. Question

**Scenario:** A developer copies the initialization snippet from `video_summary.md` into a Python script:
```python
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(
    model_name="gpt-4o-mini",
    api_key=os.getenv("OPEN_ROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
    temperature=0.7
)
```

**Which real issues must be fixed before this snippet runs reliably against OpenRouter as configured in the notebook? (Select all that apply)**

- [ ] **A.** There is a missing comma after `base_url="https://openrouter.ai/api/v1"`, which causes a Python `SyntaxError`
- [ ] **B.** The environment variable name in the notebook and Pre-Read is `"OPENROUTER_API_KEY"` (no underscore between `OPEN` and `ROUTER`), so `os.getenv("OPEN_ROUTER_API_KEY")` may return `None` if only `OPENROUTER_API_KEY` is set
- [ ] **C.** On OpenRouter, OpenAI models use the `"openai/gpt-4o-mini"` provider-prefixed model identifier as shown in the notebook and Notes
- [ ] **D.** `ChatOpenAI` cannot accept a `temperature` argument in Python

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** In `video_summary.md` lines 53–54, the comma after `base_url="https://openrouter.ai/api/v1"` is missing before `temperature=0.7`, which is a `SyntaxError`.
- **Option B (Correct):** Both `Pre-Read.md` and `Getting Started with LangChain.ipynb` store the key under `"OPENROUTER_API_KEY"`; mismatching the env var name to `"OPEN_ROUTER_API_KEY"` causes `os.getenv(...)` to return `None`.
- **Option C (Correct):** OpenRouter routes `"openai/gpt-4o-mini"` as the model string in both the Pre-Read, Notes, and notebook (`llm.model_name` prints `openai/gpt-4o-mini`).
- **Option D (Incorrect):** `temperature=0.7` is a valid keyword argument for `ChatOpenAI`.

</details>

---

### 38. Question

**Scenario:** An internal IT team deploys a LangChain chatbot built only with `ChatPromptTemplate`, `ChatOpenAI`, and `StrOutputParser`. Employees ask it: *"How many days of paternity leave does our company policy grant?"*, and the bot either hallucinates or says it does not know.

**Why does this happen, and what does the lesson identify as the solution?**

- [ ] **A.** `temperature` is set to `0.7`; lowering it to `0.0` lets GPT-4o mini read internal company PDFs
- [ ] **B.** Plain LLM calls cannot access private organizational data the model was never trained on; solving this requires **RAG (Retrieval-Augmented Generation)**
- [ ] **C.** `StrOutputParser` removes confidential HR figures from the LLM output
- [ ] **D.** Replacing `ChatPromptTemplate` with `PromptTemplate` grants access to internal HR portals

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Changing `temperature` only affects sampling randomness, not access to private data.
- **Option B (Correct):** Both the Notes and `video_summary.md` explicitly note that an LLM cannot answer questions about private data like company HR policies without RAG (Retrieval-Augmented Generation).
- **Option C (Incorrect):** `StrOutputParser` does not filter or redact HR policies.
- **Option D (Incorrect):** Switching prompt template classes does not connect the LLM to private databases.

</details>

---

### 39. Question

**Scenario:** In Google Colab, a student runs Cell 1 of `Getting Started with LangChain.ipynb`:
```python
try:
    from google.colab import userdata
    OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
except Exception:
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
  raise ValueError("OPENROUTER_API_KEY not found in environment.")
```
They forgot to enable Colab Secrets access for `OPENROUTER_API_KEY` AND did not set `os.environ["OPENROUTER_API_KEY"]`.

**What happens when this cell executes?**

- [ ] **A.** `ChatOpenAI` silently falls back to a free local model
- [ ] **B.** `userdata.get(...)` raises an exception, the `except` block falls back to `os.environ.get(...)` which returns `None`, and `ValueError("OPENROUTER_API_KEY not found in environment.")` is raised
- [ ] **C.** OpenRouter prompts the user via a web popup inside `StrOutputParser`
- [ ] **D.** The cell succeeds and sets `OPENROUTER_API_KEY` to `"default"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** There is no silent fallback to a local model in Cell 1.
- **Option B (Correct):** When `userdata.get(...)` fails, control enters `except Exception:`, checks `os.environ.get("OPENROUTER_API_KEY")` (which returns `None`), and triggers the explicit `ValueError` guard.
- **Option C (Incorrect):** `StrOutputParser` has nothing to do with API key loading.
- **Option D (Incorrect):** No default key string is assigned.

</details>

---

### 40. Question

**Scenario:** An application serves two concurrent users, Priya and Arjun, using the same deployed `chat_chain = chat_template | llm | parser`. Priya asks about gravity, and immediately afterward Arjun asks *"Can you repeat what I just asked?"*

**What happens on Arjun's call, assuming no external memory wrapper was added?**

- [ ] **A.** The LLM repeats Priya's question about gravity because both share the `llm` object
- [ ] **B.** The LLM cannot recall Priya's or any prior turn because `ChatOpenAI` has no built-in memory and each user's invocation is independent
- [ ] **C.** `StrOutputParser` throws a `SessionCollisionError`
- [ ] **D.** `ChatPromptTemplate` stores Priya's `{question}` inside `{persona}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The Notes explicitly state that different users calling the same LLM get separate, isolated calls; one user's conversation is not visible to another.
- **Option B (Correct):** Plain `ChatOpenAI` invocations are stateless with no memory across turns and isolated across users.
- **Option C (Incorrect):** `StrOutputParser` has no session state or `SessionCollisionError`.
- **Option D (Incorrect):** `ChatPromptTemplate` formats each `.invoke(...)` input dictionary independently without mutating itself.

</details>

---

### 41. Question

**Scenario:** A student writes:
```python
chat_template = ChatPromptTemplate.from_message([
    ("system", "You are a concise assistant."),
    ("human", "{question}"),
])
```

**What error occurs when Python executes this code, and why?**

- [ ] **A.** `KeyError: 'question'` because `{question}` was not filled immediately
- [ ] **B.** `AttributeError` because the method name is plural `from_messages`, not singular `from_message`
- [ ] **C.** `TypeError` because `"human"` must be spelled `"user"`
- [ ] **D.** `ValueError` because `ChatPromptTemplate` requires at least three messages

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Placeholders are filled later via `.format_messages(...)` or `.invoke(...)`, not at definition time.
- **Option B (Correct):** The Notes specifically call out this common typo: calling `from_message` instead of `from_messages` raises an `AttributeError`.
- **Option C (Incorrect):** Both `"human"` (used in Notes) and `"user"` (used in notebook Cell 12) are valid role aliases in `ChatPromptTemplate.from_messages`.
- **Option D (Incorrect):** Two messages (`system` and `human`)—or even one—are completely valid.

</details>

---

### 42. Question

**Scenario:** A customer support team needs an AI helper that *never* improvises facts and gives nearly identical, concise answers every time the same FAQ question is asked, while another team is building a creative tagline generator that should brainstorm wildly varied ideas.

**How should `temperature` be configured for these two `ChatOpenAI` instances?**

- [ ] **A.** FAQ helper: `temperature=0.0`; Tagline generator: `temperature=1.0`
- [ ] **B.** FAQ helper: `temperature=1.0`; Tagline generator: `temperature=0.0`
- [ ] **C.** Both should use `temperature=0.7` because `ChatOpenAI` ignores values outside `0.7`
- [ ] **D.** Set `temperature=0.0` on `StrOutputParser` for the FAQ helper

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Lower temperature (`0.0`) maximizes determinism and consistency for repeatable tasks like FAQs, whereas higher temperature (`1.0`) increases creativity and variety for brainstorming.
- **Option B (Incorrect):** This swaps the deterministic and creative settings.
- **Option C (Incorrect):** `ChatOpenAI` honors `0.0`, `0.7`, `1.0`, etc.; `0.7` is simply a balanced default.
- **Option D (Incorrect):** `StrOutputParser` has no `temperature` parameter.

</details>

---

### 43. Question

**Scenario:** A developer builds a chain:
```python
chain = template | llm
result = chain.invoke({"topic": "photosynthesis"})
```
Notice that `StrOutputParser()` was left off the end.

**What happens if the developer tries `print(result.upper())` expecting a plain string?**

- [ ] **A.** It prints the summary in uppercase because `ChatOpenAI` always returns a `str`
- [ ] **B.** It raises an `AttributeError` because `result` is an `AIMessage` response object rather than a plain `str`; without `StrOutputParser`, you must access `result.content` first
- [ ] **C.** `llm` refuses to run unless `StrOutputParser` is piped after it
- [ ] **D.** `template` automatically strips the `AIMessage` wrapper before returning

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ChatOpenAI.invoke` returns a message object (`AIMessage`), not a raw `str`.
- **Option B (Correct):** Without `StrOutputParser`, the chain outputs the message object returned by `llm` (requiring `result.content` to get the string), so calling string methods like `.upper()` directly on `result` fails with `AttributeError`.
- **Option C (Incorrect):** `template | llm` is a valid two-step chain; `StrOutputParser` is optional if you want the full message object.
- **Option D (Incorrect):** `template` runs before `llm`, not after `llm`.

</details>

---

### 44. Question

**Scenario:** An engineering lead is auditing a team's codebase for compliance with the Pre-Read's **End-State Standard**.

**Which code smells indicate the team has NOT yet reached the End-State Standard? (Select all that apply)**

- [ ] **A.** Base URL, model name, and API key are duplicated across six separate Python scripts
- [ ] **B.** Prompts are written as long inline f-strings copied into three files
- [ ] **C.** Step 1 outputs `"summary"`, while step 2's prompt expects `{text}`, requiring manual glue code between calls
- [ ] **D.** One `ChatOpenAI` instance reads `os.environ["OPENROUTER_API_KEY"]` and feeds two chained `ChatPromptTemplate` pipelines

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Repeated settings across six files violates the "One model connector" standard (Problem #2 in Pre-Read Table 2b).
- **Option B (Correct):** Scattered f-strings violate "Prompts as templates" (Problem #1 in Table 2b).
- **Option C (Correct):** Mismatched key names and manual glue code violate "Names match" and "Steps chained" (Problems #3 and #6 in Table 2b).
- **Option D (Incorrect):** Centralized environment-backed model setup plus chained templates conforms to the End-State Standard.

</details>

---

### 45. Question

**Scenario:** A developer wants to make a single `ChatPromptTemplate` reusable across multiple personas (e.g., `"kindergarten teacher"`, `"data architect"`) AND multiple topics (e.g., `"SQL joins"`, `"recursion"`).

**Which template definition supports this cleanly?**

- [ ] **A.** `ChatPromptTemplate.from_messages([("system", "You are a {persona}."), ("user", "Explain {topic} in one sentence.")])`
- [ ] **B.** `PromptTemplate.from_template("You are a fixed assistant. Explain gravity.")`
- [ ] **C.** `ChatPromptTemplate.from_messages([("system", "You are a teacher.")])` with no user message or placeholders
- [ ] **D.** Creating two separate `ChatOpenAI` instances—one named `teacher_llm` and one named `architect_llm`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Making both `{persona}` (in the system message) and `{topic}` (in the user message) placeholders—exactly like `multi_template` in Cell 16 of the notebook—lets one template handle any persona/topic pair via `.invoke({"persona": ..., "topic": ...})`.
- **Option B (Incorrect):** Fixed strings with zero placeholders cannot vary persona or topic dynamically.
- **Option C (Incorrect):** Missing placeholders and user message prevents dynamic topic/persona injection.
- **Option D (Incorrect):** Personas belong in prompt templates, not duplicated model instances.

</details>

---

### 46. Question

**Scenario:** A student sees `video_summary.md` mention `SimpleStringOutputParser` in prose, followed immediately by `from langchain_core.output_parsers import StrOutputParser`.

**Which class name is the actual LangChain class imported and used in `langchain_core.output_parsers`?**

- [ ] **A.** `SimpleStringOutputParser`
- [ ] **B.** `StrOutputParser`
- [ ] **C.** `StringContentExtractor`
- [ ] **D.** `RawJSONOutputParser`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `SimpleStringOutputParser` is only a descriptive/erroneous prose phrasing in `video_summary.md`; the actual code block right below it imports `StrOutputParser`.
- **Option B (Correct):** Both `5. Getting Started with LangChain_Notes.md`, `Getting Started with LangChain.ipynb`, and the code snippet in `video_summary.md` import `StrOutputParser` from `langchain_core.output_parsers`.
- **Option C (Incorrect):** No such class exists in the course materials.
- **Option D (Incorrect):** No such class exists in the course materials.

</details>

---

### 47. Question

**Scenario:** During a code review, a junior developer writes:
```python
raw_output = llm.invoke("Summarize photosynthesis.")
```
and complains that `raw_output` failed when passed directly to `json.loads(raw_output)` or treated like a dictionary `raw_output["choices"][0]["message"]["content"]`.

**Which statements accurately explain why this happened? (Select all that apply)**

- [ ] **A.** `ChatOpenAI.invoke(...)` does not return a raw OpenRouter HTTP JSON dictionary; it returns a LangChain message object (`AIMessage`)
- [ ] **B.** With `ChatOpenAI`, text is accessed via `raw_output.content` (or extracted automatically by piping `| StrOutputParser()`)
- [ ] **C.** `response.json()["choices"][0]["message"]["content"]` was the manual parsing pattern needed when calling OpenRouter directly with `requests.post`
- [ ] **D.** `ChatOpenAI.invoke(...)` returns an HTTP integer status code such as `200`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ChatOpenAI` wraps the raw HTTP call and returns an `AIMessage` object, not the raw `requests.post` JSON dictionary.
- **Option B (Correct):** Either read `.content` on the `AIMessage` or pipe the model into `StrOutputParser()`.
- **Option C (Correct):** Indexing `response.json()["choices"][0]["message"]["content"]` is explicitly shown in the Notes as the pre-LangChain `requests.post` parsing step.
- **Option D (Incorrect):** `ChatOpenAI.invoke` returns a message object, not an integer HTTP status code.

</details>

---

### 48. Question

**Scenario:** An engineer wraps a two-step sequential workflow inside a function:
```python
def dish_fact_pipeline(dish):
    ingredient = ingredient_chain.invoke({"dish": dish})
    fact = fact_chain.invoke({"ingredient": ingredient})
    return {"dish": dish, "ingredient": ingredient, "fact": fact}
```

**What design flaws would happen if `fact_template` used `{item}` instead of `{ingredient}`?**

- [ ] **A.** `ingredient_chain` would fail to connect to OpenRouter
- [ ] **B.** `fact_chain.invoke({"ingredient": ingredient})` would fail with a missing variable error for `item`, *after* `ingredient_chain` already spent time and tokens on an LLM call
- [ ] **C.** `dish_fact_pipeline` would silently translate `{item}` into `{ingredient}`
- [ ] **D.** Python would skip `fact_chain` and return `None` for `"fact"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ingredient_chain` uses `ingredient_template` (`{dish}`), so step 1 runs normally.
- **Option B (Correct):** Because `fact_chain` runs second, passing `{"ingredient": ingredient}` when `fact_template` expects `{item}` causes step 2 to fail *after* step 1's paid LLM call has already completed.
- **Option C (Incorrect):** LangChain requires exact placeholder key matching and does not infer variable synonyms.
- **Option D (Incorrect):** Missing required template variables raise an error rather than returning `None`.

</details>

---

### 49. Question

**Scenario:** A team uses `LLMChain` and `SequentialChain` in an older service and wants to migrate to the modern LCEL style taught in `5. Getting Started with LangChain_Notes.md`.

**Which transformations accurately convert the legacy pattern into the modern pattern? (Select all that apply)**

- [ ] **A.** Replace `LLMChain(llm=llm, prompt=prompt)` with `prompt | llm | StrOutputParser()` when plain string output is desired
- [ ] **B.** Replace `SequentialChain(chains=[c1, c2], ...)` with sequential `.invoke()` calls (e.g., passing the output of `c1.invoke(...)` into the input dict of `c2.invoke(...)`) wrapped in a reusable Python function
- [ ] **C.** Replace `ChatOpenAI` with `requests.post` because LCEL does not support `ChatOpenAI`
- [ ] **D.** Replace `PromptTemplate` with f-strings because LCEL cannot format variables

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `prompt | llm | StrOutputParser()` is the modern LCEL replacement for a single `LLMChain` returning text.
- **Option B (Correct):** As noted in the Notes, invoking two LCEL chains sequentially inside a helper function accomplishes the same goal as `SequentialChain` in modern style.
- **Option C (Incorrect):** `ChatOpenAI` is a core Runnable component of LCEL chains.
- **Option D (Incorrect):** `PromptTemplate` and `ChatPromptTemplate` are specifically designed to sit at the start of LCEL pipe chains.

</details>

---

### 50. Question

**Scenario:** A student receives an HTTP `429` error while running a loop of LangChain `.invoke()` calls against OpenRouter.

**What does HTTP `429` indicate according to the Notes, and why does it still appear when using LangChain?**

- [ ] **A.** HTTP `429` means invalid prompt template syntax generated by `PromptTemplate`
- [ ] **B.** HTTP `429` means rate limiting from the API provider; LangChain forwards the underlying API errors because it still calls OpenRouter over HTTP
- [ ] **C.** HTTP `429` means `StrOutputParser` received a `finish_reason` of `"stop"`
- [ ] **D.** HTTP `429` means `langchain_core` is not installed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Prompt syntax errors raise Python exceptions locally, not HTTP `429`.
- **Option B (Correct):** The Notes explicitly list status code `429` as rate limiting and explain that API errors (`401`, `403`, `429`, timeouts) still surface from the underlying API through LangChain.
- **Option C (Incorrect):** `finish_reason="stop"` is a successful completion (`200`), not `429`.
- **Option D (Incorrect):** Missing packages raise `ModuleNotFoundError` / `ImportError`, not HTTP `429`.

</details>

---

### 51. Question

**Scenario:** A developer creates a `PromptTemplate`:
```python
template = PromptTemplate.from_template(
    "Write a one-sentence summary of the following topic for a beginner: {topic}"
)
```
They want to test what exact prompt text will be sent to the model *without* spending money on an OpenRouter API call.

**Which approach achieves this cleanly?**

- [ ] **A.** Call `template.format(topic="photosynthesis")` and print the returned string locally
- [ ] **B.** Call `(template | llm).invoke({"topic": "photosynthesis"})`
- [ ] **C.** Call `StrOutputParser().invoke({"topic": "photosynthesis"})`
- [ ] **D.** Set `temperature=0.0` on `ChatOpenAI`, which makes OpenRouter calls free

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `template.format(topic=...)` performs local string substitution and returns the exact formatted prompt without invoking `llm` or making any network request (as shown in notebook Cell 7).
- **Option B (Incorrect):** Piping into `llm` and calling `.invoke(...)` sends a live API call to OpenRouter.
- **Option C (Incorrect):** `StrOutputParser` parses model responses, not prompt templates.
- **Option D (Incorrect):** `temperature=0.0` does not make API calls free.

</details>

---

### 52. Question

**Scenario:** Similarly, a developer has a `ChatPromptTemplate` with a system message and a human placeholder:
```python
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a concise assistant. Always answer in one short sentence."),
    ("user", "{question}"),
])
```
They want to inspect the exact role-tagged message objects locally before invoking the LLM.

**Which method call returns the list of formatted message objects without calling the model?**

- [ ] **A.** `chat_template.format_messages(question="What causes seasons on Earth?")`
- [ ] **B.** `chat_template.invoke_llm(question="What causes seasons on Earth?")`
- [ ] **C.** `(chat_template | llm | parser).invoke({"question": "What causes seasons on Earth?"})`
- [ ] **D.** `parser.format_messages(question="What causes seasons on Earth?")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As demonstrated in notebook Cell 13 and Cell 14, `chat_template.format_messages(...)` formats the roles and placeholders locally into `[SystemMessage(...), HumanMessage(...)]` with zero API calls.
- **Option B (Incorrect):** `ChatPromptTemplate` has no `invoke_llm` method.
- **Option C (Incorrect):** Including `llm` and calling `.invoke(...)` triggers a live OpenRouter API call.
- **Option D (Incorrect):** `StrOutputParser` has no `format_messages` method.

</details>

---

### 53. Question

**Scenario:** A developer wants to build an automated lecture-processing pipeline using the Pre-Read's `SequentialChain` design:
- Step 1: Summarize `transcript` -> `summary`
- Step 2: Generate quiz from `summary` -> `quiz`
- Step 3: Translate `quiz` into Hindi -> `hindi_quiz`

**Which statements must be true for this 3-step `SequentialChain` to run without wiring errors? (Select all that apply)**

- [ ] **A.** `summary_chain` has `output_key="summary"`, `quiz_chain` has `output_key="quiz"`, and `translate_chain` has `output_key="hindi_quiz"`
- [ ] **B.** `translate_chain`'s prompt must contain `{quiz}` (matching step 2's `output_key`)
- [ ] **C.** `SequentialChain` specifies `chains=[summary_chain, quiz_chain, translate_chain]` and `input_variables=["transcript"]`
- [ ] **D.** `SequentialChain` must set `input_variables=["transcript", "summary", "quiz"]` because all three variables appear across the three steps

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Each `LLMChain` defines a unique `output_key` so downstream chains and `output_variables` can reference it.
- **Option B (Correct):** Step 3 consumes `{quiz}` produced by `quiz_chain`.
- **Option C (Correct):** `chains` lists the three steps in execution order, and `input_variables` lists only the external input (`"transcript"`) supplied at `pipeline.invoke(...)`.
- **Option D (Incorrect):** `"summary"` and `"quiz"` are generated internally by earlier chains in the sequence, so they should NOT be required as external `input_variables`.

</details>

---

### 54. Question

**Scenario:** A team is building a 10-line ingredient-to-dish pipeline (as in the Notes' "Try it yourself" exercise):
1. `ingredient_chain` takes `{dish}` and outputs a single key ingredient.
2. `fact_chain` takes `{ingredient}` and outputs one short fun fact.

**Which mistakes would break this pipeline at runtime? (Select all that apply)**

- [ ] **A.** Calling `ingredient_chain.invoke({"Dish": "margherita pizza"})` when the template uses `{dish}`
- [ ] **B.** Defining `fact_chain = fact_template | llm | parser` but calling `fact.invoke({"ingredient": ingredient})` instead of `fact_chain.invoke(...)`
- [ ] **C.** Defining `ingredient_chain = parser | llm | ingredient_template` (reversing the pipe order)
- [ ] **D.** Reusing the same `llm` and `parser` objects in both `ingredient_chain` and `fact_chain`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Template variables are case-sensitive; `"Dish"` fails when `{dish}` is expected.
- **Option B (Correct):** Mismatched variable name (`fact` vs `fact_chain`) causes a `NameError` (the exact bug warned about in the Notes and seen in Cell 24).
- **Option C (Correct):** Reversing the pipe order feeds the input dict into `StrOutputParser` first and `ChatOpenAI` before prompt formatting, breaking the pipeline.
- **Option D (Incorrect):** Reusing the same `llm` and `parser` across multiple chains is standard best practice (as seen in `premise_chain` and `opening_line_chain`).

</details>

---

### 55. Question

**Scenario:** An educator wants a chain that outputs a `str` directly, with no `.content` attribute lookup needed, using OpenRouter's `openai/gpt-4o-mini`.

**Which chain definition is valid and returns a `str` on `.invoke(...)`?**

- [ ] **A.** `chain = template | llm | StrOutputParser()`
- [ ] **B.** `chain = template | StrOutputParser() | llm`
- [ ] **C.** `chain = llm | template | StrOutputParser()`
- [ ] **D.** `chain = template | llm`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `template` formats the input into a prompt/messages, `llm` produces an `AIMessage`, and `StrOutputParser()` extracts the `str` content.
- **Option B (Incorrect):** Placing `StrOutputParser()` before `llm` tries to parse the formatted prompt before calling the model, and leaves the final output as `AIMessage`.
- **Option C (Incorrect):** `llm` cannot precede `template` because `template` is what formats the user's input dictionary into a prompt for `llm`.
- **Option D (Incorrect):** Without `StrOutputParser()`, `template | llm` returns an `AIMessage` object rather than a `str`.

</details>

---

### 56. Question

**Scenario:** A student reads two code snippets:
Snippet 1 (Notes): `api_key=userdata.get("OPENROUTER_API_KEY")`
Snippet 2 (Pre-Read): `api_key=os.environ["OPENROUTER_API_KEY"]`

**Why does `Getting Started with LangChain.ipynb` (Cell 1) wrap `userdata.get(...)` inside a `try / except` block with `os.environ.get(...)`?**

- [ ] **A.** Because `google.colab.userdata` only exists inside Google Colab, so falling back to `os.environ.get("OPENROUTER_API_KEY")` lets the notebook also run locally outside Colab
- [ ] **B.** Because `userdata.get` returns an expired key every second run
- [ ] **C.** Because OpenRouter requires both a Colab key and an AWS key simultaneously
- [ ] **D.** Because `os.environ.get` automatically installs `langchain_openai`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `from google.colab import userdata` fails with `ModuleNotFoundError` (caught by `except Exception:`) when running in local Jupyter/VS Code, so falling back to `os.environ.get("OPENROUTER_API_KEY")` makes the code portable across Colab and local environments.
- **Option B (Incorrect):** `userdata.get` reads Colab secrets consistently without expiring keys.
- **Option C (Incorrect):** Only one `OPENROUTER_API_KEY` is needed.
- **Option D (Incorrect):** `os.environ.get` only reads environment variables; it does not install packages.

</details>

---

### 57. Question

**Scenario:** A developer wants to enforce that an LLM responds in one short sentence as a concise assistant, rather than writing three paragraphs.

**Which approach aligns with the Notes' recommendation?**

- [ ] **A.** Use `ChatPromptTemplate.from_messages` with a `"system"` message like `"You are a concise assistant. Always answer in one short sentence."` and a `"human"` message `"{question}"`
- [ ] **B.** Wrap `StrOutputParser` in a `while` loop until the output is short
- [ ] **C.** Set `base_url="https://openrouter.ai/api/v1/short"`
- [ ] **D.** Change `PromptTemplate` to `LLMChain`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Putting behavioral instructions/persona in the `"system"` message of `ChatPromptTemplate` directly guides response style and length, as shown in notebook Cell 12–15.
- **Option B (Incorrect):** Looping arbitrarily wastes paid API calls instead of instructing the model via the system prompt.
- **Option C (Incorrect):** Changing `base_url` to a nonexistent `/short` path breaks the endpoint URL.
- **Option D (Incorrect):** `LLMChain` does not make responses shorter on its own.

</details>

---

### 58. Question

**Scenario:** A company wants to replace GPT-4o mini with **GPT-4 Turbo** for a specific high-stakes summarization pipeline, and later experiment with an open-source Hugging Face model.

**Which statements about making these model swaps in LangChain are correct? (Select all that apply)**

- [ ] **A.** Switching from `"openai/gpt-4o-mini"` to GPT-4 Turbo on OpenRouter is a single `model` string change inside `ChatOpenAI(...)`
- [ ] **B.** Switching to a larger model like GPT-4 Turbo increases per-call financial cost compared to `"openai/gpt-4o-mini"`
- [ ] **C.** Open-source models can be integrated through provider packages such as `langchain_huggingface`
- [ ] **D.** Every `PromptTemplate` and `StrOutputParser` must be rewritten when changing from `"openai/gpt-4o-mini"` to GPT-4 Turbo

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Centralizing `ChatOpenAI` means swapping the OpenRouter model is a one-line edit to the `model` parameter.
- **Option B (Correct):** The Notes explicitly state that bigger models (GPT-4 Turbo, GPT-5) cost more than GPT-4o mini.
- **Option C (Correct):** The Notes explicitly mention `langchain_huggingface` for reaching open-source models.
- **Option D (Incorrect):** Prompt templates and `StrOutputParser` are modular and remain unchanged across model swaps.

</details>

---

### 59. Question

**Scenario:** Look at this `ChatPromptTemplate` definition:
```python
multi_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {persona}."),
    ("user", "Explain {topic} in one sentence."),
])
```
A caller runs:
`multi_chain.invoke({"topic": "gravity"})` (omitting `"persona"`).

**What is the outcome?**

- [ ] **A.** LangChain fills `{persona}` with `"helpful assistant"` by default
- [ ] **B.** It raises a `KeyError` because `"persona"` is a required input variable that was omitted from the dictionary
- [ ] **C.** The system message is skipped and only the user message is sent to OpenRouter
- [ ] **D.** The LLM answers with `finish_reason="persona_missing"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LangChain does not invent default values for unspecified placeholders.
- **Option B (Correct):** Every placeholder across all messages in `ChatPromptTemplate` (`persona` and `topic`) must be supplied in one dictionary (as noted in the Notes: `{"persona": ..., "question": ...}`), otherwise formatting raises `KeyError`.
- **Option C (Incorrect):** Messages with unfilled placeholders are not silently skipped.
- **Option D (Incorrect):** Formatting fails locally before any request reaches the LLM.

</details>

---

### 60. Question

**Scenario:** A raw `requests.post` call to OpenRouter returned an HTTP `200` response, and the engineer noticed `finish_reason` was `"length"` (indicating max tokens cut-off) instead of `"stop"`.

**What does this tell the engineer, and how does `StrOutputParser` behave in this situation?**

- [ ] **A.** The generation was cut off at the token limit rather than finishing naturally, and `StrOutputParser` will still return the truncated string content (hiding `finish_reason`)
- [ ] **B.** The API key was invalid (`401`) and `StrOutputParser` raises a `TokenLimitError`
- [ ] **C.** `"length"` means `ChatOpenAI` used `temperature=0.0`
- [ ] **D.** `StrOutputParser` automatically calls the LLM a second time to finish the cut-off sentence

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the Notes, `finish_reason` indicates whether the model stopped normally (`stop`) or was cut off by max tokens, while `StrOutputParser` extracts only the text content and discards metadata like `finish_reason`.
- **Option B (Incorrect):** HTTP `200` succeeded; `401` is an authentication failure, and `StrOutputParser` does not inspect `finish_reason` to raise `TokenLimitError`.
- **Option C (Incorrect):** `finish_reason` is unrelated to `temperature=0.0`.
- **Option D (Incorrect):** `StrOutputParser` does not trigger continuation API calls.

</details>

---

### 61. Question

**Scenario:** A student asks: *"Why did Pre-Read.md show `LLMChain` and `SequentialChain`, while `5. Getting Started with LangChain_Notes.md` and `Getting Started with LangChain.ipynb` use `|` (pipe operator)?"*

**Which explanation is completely accurate based on the course materials?**

- [ ] **A.** `LLMChain` and `SequentialChain` are legacy classes (moved to `langchain-classic` in LangChain 1.x), while the `|` pipe operator (LCEL) plus sequential `.invoke()` calls are the modern LangChain standard taught in the notebook
- [ ] **B.** `LLMChain` only works with Python 2, whereas `|` only works with Python 3.13
- [ ] **C.** `|` (pipe operator) only works with `PromptTemplate`, while `LLMChain` is mandatory for `ChatPromptTemplate`
- [ ] **D.** `SequentialChain` is used for single LLM calls, while `|` is used exclusively for RAG vector databases

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Pre-Read footer and the Notes' terminology callout explicitly explain that `LLMChain` / `SequentialChain` are older legacy classes (from `langchain-classic` in LangChain 1.x), and `template | llm | parser` (LCEL) with chained `.invoke()` calls is the modern equivalent used throughout the course.
- **Option B (Incorrect):** Both are Python 3 APIs from different eras of LangChain.
- **Option C (Incorrect):** `|` works seamlessly with both `PromptTemplate` and `ChatPromptTemplate`.
- **Option D (Incorrect):** `SequentialChain` chains multiple steps, and `|` is general LCEL composition used for basic chains too.

</details>

---

### 62. Question

**Scenario:** A team uses `dish_fact_pipeline(dish)` from Cell 26 of the notebook:
1. `ingredient_chain` asks for one key ingredient for `{dish}`.
2. `fact_chain` asks for one short fun fact about `{ingredient}`.

**Which statements accurately characterize this pipeline's behavior? (Select all that apply)**

- [ ] **A.** Each call to `dish_fact_pipeline("margherita pizza")` performs 2 sequential LLM invocations
- [ ] **B.** If `ingredient_chain` returns `"mozzarella cheese"` instead of `"tomatoes"` on a second run (`temperature=0.7`), `fact_chain` automatically adapts and gives a fun fact about `"mozzarella cheese"`
- [ ] **C.** Both `ingredient_template` and `fact_template` use `ChatPromptTemplate` with a `"system"` role and a `"user"` role
- [ ] **D.** `dish_fact_pipeline` returns only the final `"fact"` string rather than a dictionary

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `ingredient_chain.invoke(...)` is call #1, and `fact_chain.invoke(...)` is call #2.
- **Option B (Correct):** Because `ingredient` (the string output of `ingredient_chain`) is passed dynamically as `{"ingredient": ingredient}` to `fact_chain`, step 2 always builds on whatever ingredient step 1 returned.
- **Option C (Correct):** In Cell 26, both `ingredient_template` and `fact_template` define `"system"` and `"user"` tuples inside `ChatPromptTemplate.from_messages([...])`.
- **Option D (Incorrect):** Cell 26 explicitly returns `{"dish": dish, "ingredient": ingredient, "fact": fact}` (a 3-key dictionary).

</details>

---

### 63. Question

**Scenario:** A developer accidentally writes a `ChatOpenAI` call without specifying `base_url`:
```python
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.environ["OPENROUTER_API_KEY"],
    temperature=0.7,
)
```

**What goes wrong when `llm.invoke("Hello")` runs?**

- [ ] **A.** `ChatOpenAI` defaults to OpenAI's official API endpoint (`api.openai.com`) instead of OpenRouter (`https://openrouter.ai/api/v1`), causing an authentication/endpoint failure with an OpenRouter key
- [ ] **B.** `ChatOpenAI` runs the model locally on the CPU instead of calling any API
- [ ] **C.** `StrOutputParser` automatically fills in `https://openrouter.ai/api/v1`
- [ ] **D.** Python raises a `SyntaxError` because `base_url` is a mandatory positional argument

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without `base_url="https://openrouter.ai/api/v1"`, `ChatOpenAI` targets OpenAI's default endpoint, where an `OPENROUTER_API_KEY` and `"openai/gpt-4o-mini"` OpenRouter model slug are rejected.
- **Option B (Incorrect):** `ChatOpenAI` never executes transformer weights locally on CPU.
- **Option C (Incorrect):** `StrOutputParser` has no knowledge of `base_url`.
- **Option D (Incorrect):** `base_url` is an optional keyword argument, so omitting it is valid Python syntax and fails at API request time.

</details>

---

### 64. Question

**Scenario:** In `5. Getting Started with LangChain_Notes.md`, the author shows a two-step story generator (`premise_chain` -> `opening_line_chain`) and then wraps it in `def story_pipeline(genre):`.

**Why wrap the two `.invoke()` calls in a Python function instead of leaving them as top-level notebook statements?**

- [ ] **A.** So the entire two-step flow can be reused cleanly for any new genre (e.g., `"horror"`, `"mystery"`, `"sci-fi"`) via a single function call
- [ ] **B.** Because `ChatPromptTemplate` only works inside Python `def` blocks
- [ ] **C.** Because wrapping two chains in a Python function cuts the OpenRouter API cost in half
- [ ] **D.** Because `StrOutputParser` refuses to parse strings returned at the module top level

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Wrapping sequential `.invoke()` calls into `story_pipeline(genre)` turns a one-off script into a parameterized, reusable pipeline function for any genre.
- **Option B (Incorrect):** `ChatPromptTemplate` works both at top level (Cells 12–17) and inside functions (Cell 25).
- **Option C (Incorrect):** Calling `story_pipeline(genre)` still executes 2 LLM calls and incurs the same token cost.
- **Option D (Incorrect):** `StrOutputParser` works identically inside and outside functions.

</details>

---

### 65. Question

**Scenario:** A student reads the 5-point planning checklist prompt in `Pre-Read.md` Exercise 5 and writes checks to run before submitting any LangChain pipeline.

**Which checks belong in a valid 2-minute pre-submission checklist grounded in this session? (Select all that apply)**

- [ ] **A.** Is the API key loaded from `os.environ` or Colab `userdata` rather than hard-coded in the script?
- [ ] **B.** Are model settings (`model`, `base_url`, `api_key`, `temperature`) configured once in a single `ChatOpenAI` instance?
- [ ] **C.** Do all template placeholder names (`{...}`) exactly match (including case sensitivity) the keys passed to `.invoke(...)` / `output_key`?
- [ ] **D.** Are all prompts hard-coded as multi-line f-strings inside `requests.post` calls?

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Protecting API keys via environment variables/secrets is a core End-State Standard rule.
- **Option B (Correct):** Centralizing the model connector prevents configuration drift.
- **Option C (Correct):** Case-sensitive placeholder and key matching prevents runtime `KeyError` and wiring mismatches.
- **Option D (Incorrect):** Hard-coded f-strings inside `requests.post` is the pre-LangChain anti-pattern to eliminate.

</details>

---

### 66. Question

**Scenario:** A developer sees `response = llm.invoke("Say hello exactly in five words")` in Cell 4 and `print(response.content)` in Cell 5, producing `"Hello! How are you today?"`.

**Why did the developer need `.content` in Cell 5, whereas in Cell 10 `print(result)` worked directly without `.content`?**

- [ ] **A.** Cell 4–5 called `llm.invoke(...)` directly (returning an `AIMessage`), whereas Cell 9–10 used `chain = template | llm | parser` where `StrOutputParser` already extracted `.content` into a `str`
- [ ] **B.** Cell 5 used `PromptTemplate`, which strips `.content` automatically
- [ ] **C.** Cell 10 called `OpenAI().chat.completions.create(...)`
- [ ] **D.** Cell 4 returned a Python `dict` and Cell 5 accessed a dictionary key named `content`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `llm.invoke(...)` returns a message object requiring `.content`, while adding `| parser` (`StrOutputParser()`) at the end of the chain converts that message object directly into a plain string.
- **Option B (Incorrect):** `PromptTemplate` runs *before* `llm`, not after.
- **Option C (Incorrect):** Cell 9–10 used an LCEL chain (`template | llm | parser`).
- **Option D (Incorrect):** `response` is an `AIMessage` object accessed via attribute `.content`, not `response["content"]`.

</details>

---

### 67. Question

**Scenario:** A student changes `ChatPromptTemplate.from_messages(...)` from `"human"` (as written in Notes) to `"user"` (as written in Cell 12 of the notebook).

**What effect does this change have on the output of `chat_template.format_messages(...)`?**

- [ ] **A.** No functional difference: LangChain converts both `"human"` and `"user"` tuples into `HumanMessage` objects whose `.type` is `"human"`
- [ ] **B.** Using `"user"` creates a `SystemMessage` instead of a `HumanMessage`
- [ ] **C.** Using `"user"` raises a `ValueError` in `langchain_core` 1.6.12
- [ ] **D.** Using `"user"` removes the `{question}` placeholder from `input_variables`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 12, `("user", "{question}")` is used, and Cell 13–14 prints `human - What causes seasons on Earth?` and `HumanMessage(content='What causes seasons on Earth?', ...)`, confirming `"user"` and `"human"` map identically to `HumanMessage`.
- **Option B (Incorrect):** Only `"system"` creates `SystemMessage`.
- **Option C (Incorrect):** Cell 12 runs cleanly in `langchain-core 1.6.12`.
- **Option D (Incorrect):** `{question}` remains an input variable regardless of `"user"` vs `"human"`.

</details>

---

### 68. Question

**Scenario:** An application requires sending **two distinct prompts** in sequence for every user request: first generating a summary, then generating 3 quiz questions. A junior engineer asks whether `PromptTemplate` or `ChatPromptTemplate` must be used identically in both steps.

**Based on `Pre-Read.md`, which answer is accurate?**

- [ ] **A.** They can be mixed freely: for example, `Pre-Read.md` uses `PromptTemplate.from_template` for `summary_prompt` and `ChatPromptTemplate.from_messages` for `quiz_prompt`
- [ ] **B.** Both steps must use `PromptTemplate`, because `ChatPromptTemplate` cannot be used inside multi-step chains
- [ ] **C.** Both steps must use `ChatPromptTemplate`, because `PromptTemplate` is deprecated in `langchain_core`
- [ ] **D.** Step 1 must use `ChatOpenAI` and step 2 must use `ChatAnthropic`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `Pre-Read.md` (Step 2 & Section 2e), `summary_prompt` is a `PromptTemplate` while `quiz_prompt` is a `ChatPromptTemplate`, and both plug into the same pipeline smoothly.
- **Option B (Incorrect):** `ChatPromptTemplate` works in both single and multi-step chains.
- **Option C (Incorrect):** `PromptTemplate` is actively supported in `langchain_core.prompts` for simple single-block prompts.
- **Option D (Incorrect):** The same `llm` (`ChatOpenAI`) can be reused across all steps.

</details>

---

### 69. Question

**Scenario:** A developer builds a pipeline where step 1 generates a `premise` and step 2 generates an `opening_line`. The developer notices that sometimes step 1 outputs a 3-sentence paragraph instead of 1 sentence, which makes step 2's prompt overly long.

**Which fix directly addresses this behavior within the concepts covered in this session?**

- [ ] **A.** Tighten the prompt instructions in `premise_template` (e.g., system and user wording specifying `"In one sentence..."`) and/or lower `temperature` from `1.0` toward `0.0–0.7` for more adherence
- [ ] **B.** Replace `ChatOpenAI` with `StrOutputParser` in step 1
- [ ] **C.** Rename `premise_chain` to `summary_chain`
- [ ] **D.** Remove `{premise}` from `opening_line_template`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As emphasized in the Pre-Read ("Watch out: output quality still depends on the model and on how well the prompt is written") and Notes (`temperature` controls consistency vs randomness), refining prompt instructions and lowering temperature improves constraint adherence.
- **Option B (Incorrect):** `StrOutputParser` is not an LLM and cannot generate a premise.
- **Option C (Incorrect):** Variable renaming does not alter LLM output length.
- **Option D (Incorrect):** Removing `{premise}` disconnects step 2 from step 1's output.

</details>

---

### 70. Question

**Scenario:** A developer wants to run `Getting Started with LangChain.ipynb` outside Google Colab on a Windows laptop using a `.env` or shell environment variable.

**Which configuration steps are required for Cell 1 and Cell 3 to succeed without modifying the notebook code? (Select all that apply)**

- [ ] **A.** Install `langchain-core`, `langchain-openai`, and `langchain`
- [ ] **B.** Set the environment variable `OPENROUTER_API_KEY` to a valid OpenRouter key before launching Jupyter
- [ ] **C.** Install `google-colab` separately, because Cell 1 crashes if `from google.colab import userdata` fails
- [ ] **D.** Ensure network access to `https://openrouter.ai/api/v1` when invoking `llm` or chains

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Cell 0 installs `langchain-core langchain-openai langchain`.
- **Option B (Correct):** When `google.colab` is absent, Cell 1's `except Exception:` block reads `os.environ.get("OPENROUTER_API_KEY")` and raises `ValueError` if it is missing.
- **Option C (Incorrect):** Cell 1 explicitly catches the import failure with `try / except Exception:` and falls back to `os.environ.get(...)`, so `google-colab` is NOT required locally.
- **Option D (Correct):** Live `.invoke(...)` calls require internet access to `https://openrouter.ai/api/v1`.

</details>

---

### 71. Question

Inspect Cell 0's pip output in `Getting Started with LangChain.ipynb`:
```rust
Requirement already satisfied: langchain-core in /usr/local/lib/python3.13/dist-packages (1.6.12)
Collecting langchain-openai
  Downloading langchain_openai-1.7.2-py3-none-any.whl.metadata (3.6 kB)
Requirement already satisfied: langchain in /usr/local/lib/python3.13/dist-packages (1.4.6)
```

**Which statements are confirmed directly by Cell 0's output? (Select all that apply)**

- [ ] **A.** The notebook executed on Python 3.13 with `langchain-core` 1.6.12 and `langchain` 1.4.6 already installed
- [ ] **B.** `langchain-openai` 1.7.2 was downloaded and installed during Cell 0 execution
- [ ] **C.** `tiktoken`, `openai`, and `pydantic` are transitive dependencies visible in the environment
- [ ] **D.** `langchain-classic` was installed by Cell 0

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The paths show `/usr/local/lib/python3.13/dist-packages` with `langchain-core` (1.6.12) and `langchain` (1.4.6).
- **Option B (Correct):** `Downloading langchain_openai-1.7.2...` and `Successfully installed langchain-openai-1.7.2` appear in Cell 0's output.
- **Option C (Correct):** The dependency lines explicitly show `openai`, `tiktoken`, and `pydantic` satisfied for `langchain-core` / `langchain-openai`.
- **Option D (Incorrect):** `langchain-classic` is not installed or listed anywhere in Cell 0.

</details>

---

### 72. Question

Examine Cells 3–5 of `Getting Started with LangChain.ipynb`:
```python
# Cell 3
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    temperature=0.7,
)
print("LLM object created:", llm.model_name)

# Cell 4
response = llm.invoke("Say hello exactly in five words")

# Cell 5
print(response.content)
```

**What exact outputs were recorded in Cell 3 and Cell 5?**

- [ ] **A.** Cell 3 printed `LLM object created: openai/gpt-4o-mini`, and Cell 5 printed `Hello! How are you today?`
- [ ] **B.** Cell 3 printed `gpt-4o-mini`, and Cell 5 printed `AIMessage(content='Hello! How are you today?')`
- [ ] **C.** Cell 3 printed `LLM object created: openrouter`, and Cell 5 printed `5`
- [ ] **D.** Cell 3 printed nothing, and Cell 5 printed a JSON dictionary with `choices[0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 3's output is `LLM object created: openai/gpt-4o-mini`, and Cell 5's `print(response.content)` output is `Hello! How are you today?`.
- **Option B (Incorrect):** `llm.model_name` includes the `"openai/"` prefix, and `.content` extracts the string rather than printing the `AIMessage` repr.
- **Option C (Incorrect):** Neither `openrouter` nor `5` is printed.
- **Option D (Incorrect):** Cell 3 has a `print` statement, and `response.content` is a string, not a JSON dictionary.

</details>

---

### 73. Question

Examine Cells 7–10 of `Getting Started with LangChain.ipynb`:
```python
# Cell 7
template = PromptTemplate.from_template(
    "Write a one-sentence summary of the following topic for a beginner: {topic}"
)
filled = template.format(topic="photosynthesis")
print(filled)

# Cell 9
parser = StrOutputParser()
chain = template | llm | parser
result = chain.invoke({"topic": "photosynthesis"})

# Cell 10
print(result)
```

**Which statements accurately compare `filled` (Cell 7) and `result` (Cell 10)? (Select all that apply)**

- [ ] **A.** `filled` is the formatted prompt string `"Write a one-sentence summary of the following topic for a beginner: photosynthesis"`
- [ ] **B.** `result` is a plain `str` containing the model's one-sentence summary of photosynthesis
- [ ] **C.** Cell 7 makes zero API calls, whereas Cell 9 makes one API call to OpenRouter
- [ ] **D.** Calling `chain.invoke({"topic": "photosynthesis"})` requires passing `filled` instead of a dictionary

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 7's output is literally `Write a one-sentence summary of the following topic for a beginner: photosynthesis`.
- **Option B (Correct):** Because `parser = StrOutputParser()` is at the end of `chain`, `result` is a plain `str` printed in Cell 10.
- **Option C (Correct):** `template.format(...)` runs locally; `chain.invoke(...)` calls `llm`.
- **Option D (Incorrect):** `chain` starts with `template`, which expects a dict `{"topic": "photosynthesis"}`, not the already-formatted `filled` string.

</details>

---

### 74. Question

Look at Cells 12–14 of `Getting Started with LangChain.ipynb`:
```python
# Cell 12
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a concise assistant. Always answer in one short sentence."),
    ("user", "{question}"),
])

# Cell 13
filled_message = chat_template.format_messages(question="What causes seasons on Earth?")
for m in filled_message:
    print(m.type, "-", m.content)

# Cell 14
filled_message
```

**What exact output does Cell 13 produce?**

- [ ] **A.**
```rust
system - You are a concise assistant. Always answer in one short sentence.
user - What causes seasons on Earth?
```
- [ ] **B.**
```rust
system - You are a concise assistant. Always answer in one short sentence.
human - What causes seasons on Earth?
```
- [ ] **C.**
```rust
SystemMessage - You are a concise assistant. Always answer in one short sentence.
HumanMessage - What causes seasons on Earth?
```
- [ ] **D.**
```rust
0 - You are a concise assistant. Always answer in one short sentence.
1 - What causes seasons on Earth?
```

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Even though `("user", "{question}")` was passed in Cell 12, `HumanMessage.type` is `"human"`, not `"user"`.
- **Option B (Correct):** Cell 13's recorded output is `system - You are a concise assistant. Always answer in one short sentence.` followed by `human - What causes seasons on Earth?`.
- **Option C (Incorrect):** `m.type` returns lowercase strings `"system"` and `"human"`, not class names `SystemMessage` and `HumanMessage`.
- **Option D (Incorrect):** `m.type` is a role string, not a numeric list index.

</details>

---

### 75. Question

Inspect Cell 14's raw representation of `filled_message` in `Getting Started with LangChain.ipynb`:
```rust
[SystemMessage(content='You are a concise assistant. Always answer in one short sentence.', additional_kwargs={}, response_metadata={}),
 HumanMessage(content='What causes seasons on Earth?', additional_kwargs={}, response_metadata={})]
```

**Which attributes are visible on each message object in Cell 14's output? (Select all that apply)**

- [ ] **A.** `content`
- [ ] **B.** `additional_kwargs`
- [ ] **C.** `response_metadata`
- [ ] **D.** `temperature`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `SystemMessage` and `HumanMessage` display `content='...'`.
- **Option B (Correct):** Both display `additional_kwargs={}`.
- **Option C (Correct):** Both display `response_metadata={}`.
- **Option D (Incorrect):** `temperature` is an attribute of `ChatOpenAI`, not of `SystemMessage` or `HumanMessage`.

</details>

---

### 76. Question

Examine Cells 16–17 of `Getting Started with LangChain.ipynb`:
```python
# Cell 16
multi_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {persona}."),
    ("user", "Explain {topic} in one sentence."),
])

multi_chain = multi_template | llm | parser
result = multi_chain.invoke({"persona": "patient elementary school teacher", "topic": "gravity"})
print(result)

# Cell 17
result = multi_chain.invoke({"persona": "Aggressive sarcastic trainer", "topic": "class in object oriented programming "})
print(result)
```

**Which statements about Cells 16 and 17 are true? (Select all that apply)**

- [ ] **A.** Both Cell 16 and Cell 17 reuse the exact same `multi_template` and `multi_chain` objects without modifying the chain definition
- [ ] **B.** `multi_template` requires two input keys (`persona` and `topic`) on every `.invoke(...)` call
- [ ] **C.** Cell 17's trailing space in `"class in object oriented programming "` raises a `ValueError` in `ChatPromptTemplate`
- [ ] **D.** The difference in tone between Cell 16's output and Cell 17's output is driven by changing the `{persona}` value injected into the `"system"` message

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `multi_chain` is created once in Cell 16 and invoked twice with different input dictionaries in Cells 16 and 17.
- **Option B (Correct):** `multi_template` defines `{persona}` in the system message and `{topic}` in the user message, so both keys must be supplied.
- **Option C (Incorrect):** `"class in object oriented programming "` is a valid string value for `{topic}` and executes cleanly in Cell 17.
- **Option D (Correct):** The system message `"You are a {persona}."` conditions the tone—patient and simple in Cell 16 vs. sarcastic in Cell 17.

</details>

---

### 77. Question

Inspect Cells 21–24 of `Getting Started with LangChain.ipynb`:
```python
# Cell 21
opening_line_template = ChatPromptTemplate.from_messages([
    ("system", "You are a creative writing assistant."),
    ("user", "Given this story premise: \"{premise}\", write one compelling opening line for the story."),
])

# Cell 22
opening_line_chain = opening_line_template | llm | parser

# Cell 23
premise = premise_chain.invoke({"genre": "horror"})
print(premise)

# Cell 24
opening = opening_line.invoke({"premise": premise})
print(opening)
```

**Why would Cell 24 fail with a `NameError` in a fresh run of the notebook (restart kernel and run cells in order)?**

- [ ] **A.** Because `opening_line_template` uses escaped double quotes `\"{premise}\"`
- [ ] **B.** Because Cell 22 named the chain `opening_line_chain`, whereas Cell 24 calls `opening_line.invoke(...)` (a variable name mismatch)
- [ ] **C.** Because `premise` returned by `premise_chain.invoke(...)` is an `AIMessage` instead of a string
- [ ] **D.** Because `premise_chain` uses `{genre}` instead of `{premise}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Escaped double quotes `\"` are valid Python string syntax and work cleanly with `{premise}`.
- **Option B (Correct):** Cell 22 defines `opening_line_chain`, not `opening_line`—the exact bug highlighted in the Notes ("Watch out for: a name error when a chain variable name does not match its definition"). In a fresh run, `opening_line` is undefined and raises `NameError` (whereas in the original interactive run it only worked if `opening_line` had been defined earlier before Cell 22 was renamed to `opening_line_chain`).
- **Option C (Incorrect):** `premise_chain` includes `| parser` (`StrOutputParser`), so `premise` is already a `str`.
- **Option D (Incorrect):** `premise_chain` takes `{genre}` and produces `premise`, which `opening_line_chain` consumes as `{premise}`.

</details>

---

### 78. Question

Examine Cell 25 of `Getting Started with LangChain.ipynb`:
```python
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    opening_line = opening_line_chain.invoke({"premise": premise})
    return {"genre": genre, "premise": premise, "opening_line": opening_line}

result = story_pipeline("mystery")
print(result)
```

**Which statements accurately describe `result` returned by `story_pipeline("mystery")`? (Select all that apply)**

- [ ] **A.** `type(result)` is `dict` with exactly 3 keys: `"genre"`, `"premise"`, and `"opening_line"`
- [ ] **B.** `result["genre"]` equals `"mystery"`
- [ ] **C.** Both `result["premise"]` and `result["opening_line"]` are plain `str` values because both chains end with `StrOutputParser()`
- [ ] **D.** `story_pipeline("mystery")` invokes the LLM only once by combining `premise_chain` and `opening_line_chain` into one HTTP request

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The `return` statement creates a 3-key dictionary `{"genre": genre, "premise": premise, "opening_line": opening_line}`.
- **Option B (Correct):** Cell 25's recorded output starts with `{'genre': 'mystery', ...}`.
- **Option C (Correct):** Both `premise_chain` and `opening_line_chain` end with `| parser`, returning `str` outputs.
- **Option D (Incorrect):** Calling `premise_chain.invoke(...)` and then `opening_line_chain.invoke(...)` performs two separate sequential LLM API requests.

</details>

---

### 79. Question

Look at Cell 26 (the fill-in-the-blanks exercise) in `Getting Started with LangChain.ipynb`:
```python
ingredient_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful cooking assistant."),
    ("user", "Name exactly one key ingredient needed to cook {dish}. Reply with only the ingredient name."),
])
ingredient_chain = ___ | ___ | ___

fact_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful cooking assistant."),
    ("user", "Give one short, fun fact about {ingredient}."),
])
fact_chain = ___ | ___ | ___

def dish_fact_pipeline(dish):
    ingredient = ___.invoke({"dish": ___})
    fact = ___.invoke({"ingredient": ___})
    return {"dish": dish, "ingredient": ingredient, "fact": fact}
```

**Which ordered set of expressions correctly fills the blanks in `dish_fact_pipeline` (`ingredient = ...`, `fact = ...`)?**

- [ ] **A.** `ingredient_chain.invoke({"dish": dish})` and `fact_chain.invoke({"ingredient": ingredient})`
- [ ] **B.** `ingredient_template.invoke({"dish": dish})` and `fact_template.invoke({"ingredient": ingredient})`
- [ ] **C.** `fact_chain.invoke({"dish": dish})` and `ingredient_chain.invoke({"ingredient": ingredient})`
- [ ] **D.** `llm.invoke({"dish": dish})` and `parser.invoke({"ingredient": ingredient})`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ingredient_chain` takes `{"dish": dish}` and returns the `ingredient` string; `fact_chain` then takes `{"ingredient": ingredient}` and returns the `fact` string.
- **Option B (Incorrect):** Invoking the templates directly returns `ChatPromptValue` objects without calling `llm` or `parser`.
- **Option C (Incorrect):** Swapping `fact_chain` and `ingredient_chain` passes `{"dish": dish}` to `fact_chain` (which expects `{ingredient}`) and `{"ingredient": ...}` to `ingredient_chain` (which expects `{dish}`).
- **Option D (Incorrect):** `llm.invoke` does not accept a template dictionary `{"dish": dish}`, and `parser` cannot generate facts.

</details>

---

### 80. Question

Still referring to Cell 26 of `Getting Started with LangChain.ipynb`:
```python
llm = ChatOpenAI(
    model=___,
    api_key=___,
    base_url=___,
    temperature=0.7,
)
```

**Which values correctly complete the three blanks for `ChatOpenAI` using the notebook's setup? (Select all that apply)**

- [ ] **A.** `model="openai/gpt-4o-mini"`
- [ ] **B.** `api_key=OPENROUTER_API_KEY`
- [ ] **C.** `base_url="https://openrouter.ai/api/v1"`
- [ ] **D.** `base_url="https://openrouter.ai/api/v1/chat/completions"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 3 uses `model="openai/gpt-4o-mini"`.
- **Option B (Correct):** Cell 26 defines `OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")` just above `llm = ChatOpenAI(...)`.
- **Option C (Correct):** Cell 3 uses `base_url="https://openrouter.ai/api/v1"`.
- **Option D (Incorrect):** `ChatOpenAI` appends `/chat/completions` internally to `base_url`; passing `/chat/completions` inside `base_url` creates a broken double path.

</details>

---

### 81. Question

Consider the difference between Cell 15 and Cell 25 of `Getting Started with LangChain.ipynb`:
```python
# Cell 15
chat_chain = chat_template | llm | parser
answer = chat_chain.invoke({"question": "What causes seasons on Earth?"})
```
vs.
```python
# Cell 25
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    opening_line = opening_line_chain.invoke({"premise": premise})
    return {"genre": genre, "premise": premise, "opening_line": opening_line}
```

**What happens if a caller runs `chat_chain.invoke("What causes seasons on Earth?")` (passing a raw string instead of a dict) on Cell 15's `chat_chain`?**

- [ ] **A.** `ChatPromptTemplate` fails with a `TypeError` because it expects a mapping/dict of input variables (e.g., `{"question": ...}`), unlike `llm.invoke("...")` which accepts a plain string
- [ ] **B.** `ChatPromptTemplate` automatically wraps the raw string into `{"question": "..."}`
- [ ] **C.** `StrOutputParser` raises an `IndexError`
- [ ] **D.** `ChatOpenAI` treats the string as the system prompt instead of the user prompt

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** While `llm.invoke("...")` accepts a raw string (as in Cell 4), a chain starting with `PromptTemplate` or `ChatPromptTemplate` expects a dictionary mapping placeholder names to values (e.g., `{"question": "..."}`), raising a `TypeError` if given a bare string.
- **Option B (Incorrect):** `ChatPromptTemplate` does not auto-infer which placeholder key a bare string belongs to.
- **Option C (Incorrect):** Execution fails at the `chat_template` formatting step before `llm` or `parser` ever runs.
- **Option D (Incorrect):** `ChatOpenAI` is never reached because `chat_template` rejects the non-dict input.

</details>

---

### 82. Question

Look at the Pre-Read's "Before (broken)" code vs. "After (fixed)" code in Section 2e:
```python
# Before (broken)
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

**Which defects were explicitly diagnosed in this "Before" snippet? (Select all that apply)**

- [ ] **A.** Hard-coded API key (`"sk-or-xxxx"`) and duplicated `model` settings across calls
- [ ] **B.** Hand-built f-string prompts instead of reusable prompt templates
- [ ] **C.** Misspelled variable `{sumary}` in the second call that fails only after the first paid call (`r1`) completes
- [ ] **D.** Manual extraction and hand-off of `r1.choices[0].message.content` into the second prompt

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Listed under "Problems Found" in Pre-Read Section 2e (settings repeated everywhere + hardcoded key).
- **Option B (Correct):** Listed under "Problems Found" (prompts as scattered f-strings).
- **Option C (Correct):** Listed under "Problems Found" (`sumary` typo failing after paid call `r1`).
- **Option D (Correct):** Listed under "Problems Found" (manual hand-off between calls).

</details>

---

### 83. Question

Inspect the `SequentialChain` setup in Pre-Read Section 2e:
```python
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

**What keys exist in `output` after `pipeline.invoke(...)` finishes?**

- [ ] **A.** Only `"quiz"`
- [ ] **B.** `"transcript"`, `"summary"`, and `"quiz"`
- [ ] **C.** Only `"summary"`
- [ ] **D.** `"choices"` and `"finish_reason"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `output_variables` explicitly requests both `"summary"` and `"quiz"`, and `SequentialChain` preserves the input variable `"transcript"` in the state dictionary as well.
- **Option B (Correct):** `SequentialChain.invoke(...)` returns a dictionary containing its input key (`"transcript"`) plus all requested `output_variables` (`"summary"` and `"quiz"`).
- **Option C (Incorrect):** `"quiz"` is also in `output_variables`.
- **Option D (Incorrect):** `"choices"` and `"finish_reason"` are raw OpenAI JSON response fields, not `SequentialChain` output keys.

</details>

---

### 84. Question

Look at Cell 26 of `Getting Started with LangChain.ipynb`:
```python
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
```
Unlike Cell 1, Cell 26 does NOT include `if not OPENROUTER_API_KEY: raise ValueError(...)`.

**What happens if a student runs Cell 26 in an environment where `OPENROUTER_API_KEY` is NOT set?**

- [ ] **A.** `OPENROUTER_API_KEY` becomes `None`, so `ChatOpenAI` either fails during initialization/validation for a missing API key or fails on `.invoke(...)` with an authentication error
- [ ] **B.** `os.environ.get` automatically fetches the key from Google Colab Secrets
- [ ] **C.** `ingredient_chain` returns `"salt"` offline without calling OpenRouter
- [ ] **D.** Python converts `None` into a valid guest OpenRouter key

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `os.environ.get("OPENROUTER_API_KEY")` returns `None` when missing, causing `ChatOpenAI(api_key=None, ...)` to fail when attempting to authenticate or initialize without a key.
- **Option B (Incorrect):** `os.environ.get` does not read `google.colab.userdata`.
- **Option C (Incorrect):** `ingredient_chain` cannot generate ingredients offline.
- **Option D (Incorrect):** OpenRouter does not offer a guest key for `None`.

</details>

---

### 85. Question

Examine this snippet from `Getting Started with LangChain.ipynb` (Cells 19–22):
```python
premise_template = ChatPromptTemplate.from_messages([
    ("system", "You are a creative writing assistant."),
    ("user", "In one sentence, invent a story premise in the {genre} genre."),
])
premise_chain = premise_template | llm | parser

opening_line_template = ChatPromptTemplate.from_messages([
    ("system", "You are a creative writing assistant."),
    ("user", "Given this story premise: \"{premise}\", write one compelling opening line for the story."),
])
opening_line_chain = opening_line_template | llm | parser
```

**Which statements about the `input_variables` of these two templates are true? (Select all that apply)**

- [ ] **A.** `premise_template.input_variables` is `['genre']`
- [ ] **B.** `opening_line_template.input_variables` is `['premise']`
- [ ] **C.** Both templates contain 2 messages (`system` and `user`)
- [ ] **D.** `opening_line_template.input_variables` is `['genre', 'premise']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Only `{genre}` appears in `premise_template`.
- **Option B (Correct):** Only `{premise}` appears in `opening_line_template`.
- **Option C (Correct):** Each `from_messages([...])` call receives a 2-tuple list: one `"system"` and one `"user"`.
- **Option D (Incorrect):** `{genre}` does not appear anywhere inside `opening_line_template`.

</details>

---

### 86. Question

A student checks `type(result)` after running Cell 10 (`result = chain.invoke({"topic": "photosynthesis"})`) versus `type(response)` after running Cell 4 (`response = llm.invoke("Say hello exactly in five words")`).

**What are the two types?**

- [ ] **A.** `type(result)` is `str`; `type(response)` is `AIMessage`
- [ ] **B.** `type(result)` is `AIMessage`; `type(response)` is `str`
- [ ] **C.** Both `result` and `response` are `dict`
- [ ] **D.** Both `result` and `response` are `str`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `chain` ends with `StrOutputParser()`, producing a `str` (`result`), whereas `llm.invoke(...)` without a parser returns an `AIMessage` (`response`).
- **Option B (Incorrect):** This reverses the two return types.
- **Option C (Incorrect):** Neither returns a `dict`.
- **Option D (Incorrect):** `llm.invoke(...)` returns an `AIMessage`, which is why Cell 5 uses `print(response.content)`.

</details>

---

### 87. Question

Suppose a developer inserts a debugging print inside `story_pipeline(genre)` (Cell 25):
```python
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    print("DEBUG 1:", type(premise).__name__)
    opening_line = opening_line_chain.invoke({"premise": premise})
    print("DEBUG 2:", type(opening_line).__name__)
    return {"genre": genre, "premise": premise, "opening_line": opening_line}
```

**What does this print when `story_pipeline("mystery")` executes?**

- [ ] **A.** `DEBUG 1: str` and `DEBUG 2: str`
- [ ] **B.** `DEBUG 1: AIMessage` and `DEBUG 2: AIMessage`
- [ ] **C.** `DEBUG 1: dict` and `DEBUG 2: str`
- [ ] **D.** `DEBUG 1: HumanMessage` and `DEBUG 2: SystemMessage`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both `premise_chain` and `opening_line_chain` end with `| parser` (`StrOutputParser()`), so both variables are `str`.
- **Option B (Incorrect):** `AIMessage` would only appear if `| parser` were omitted from the chains.
- **Option C (Incorrect):** `premise_chain.invoke` returns a `str`, not a `dict`; only `story_pipeline` itself returns a `dict`.
- **Option D (Incorrect):** `HumanMessage` and `SystemMessage` are input message types, not chain outputs here.

</details>

---

### 88. Question

A student tries to inspect `template` from Cell 7:
```python
template = PromptTemplate.from_template(
    "Write a one-sentence summary of the following topic for a beginner: {topic}"
)
```
and calls `template.format()` with **no arguments**.

**What happens?**

- [ ] **A.** It raises a `KeyError` for `'topic'` because `{topic}` was not provided
- [ ] **B.** It returns `"Write a one-sentence summary of the following topic for a beginner: "`
- [ ] **C.** It calls `llm` to guess a topic
- [ ] **D.** It returns `None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `PromptTemplate.format` uses Python string formatting over the required `input_variables` (`['topic']`); omitting `topic` raises `KeyError: 'topic'`.
- **Option B (Incorrect):** It does not substitute an empty string for missing variables.
- **Option C (Incorrect):** `PromptTemplate` has no connection to `llm`.
- **Option D (Incorrect):** An exception is raised rather than returning `None`.

</details>

---

### 89. Question

Consider a modification to Cell 12 of `Getting Started with LangChain.ipynb`:
```python
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a concise assistant. Always answer in one short sentence."),
    ("user", "{question}"),
])
```
A developer passes an **extra, unused key** to `format_messages`:
`chat_template.format_messages(question="What causes seasons on Earth?", extra="ignored")`

**How does `ChatPromptTemplate.format_messages` behave when an extra keyword argument is passed alongside all required variables?**

- [ ] **A.** It succeeds and formats the two messages using `question`, ignoring the extra unused key
- [ ] **B.** It raises a `ValueError` because `extra` is not in the template
- [ ] **C.** It appends a third `HumanMessage(content="ignored")`
- [ ] **D.** It overwrites the `"system"` message with `"ignored"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** LangChain prompt templates extract only the keys listed in `input_variables` (`['question']`) from the passed inputs and safely ignore unused extra keys.
- **Option B (Incorrect):** Missing required keys raise `KeyError`, whereas extra keys do not raise an error.
- **Option C (Incorrect):** Extra keys never create additional message objects.
- **Option D (Incorrect):** The `"system"` message has no `{extra}` placeholder and remains unchanged.

</details>

---

### 90. Question

Look closely at the two versions of `opening_line_template`:
- In `5. Getting Started with LangChain_Notes.md`:
  `("human", "Given this story premise, write one compelling opening line for the story: {premise}")`
- In `Getting Started with LangChain.ipynb` (Cell 21):
  `("user", "Given this story premise: \"{premise}\", write one compelling opening line for the story.")`

**Which statements accurately compare these two definitions? (Select all that apply)**

- [ ] **A.** Both have `input_variables == ['premise']`
- [ ] **B.** Both produce a `SystemMessage` followed by a `HumanMessage` when formatted
- [ ] **C.** In the notebook version, the formatted `HumanMessage.content` wraps the premise text inside double quotation marks `"..."`
- [ ] **D.** The Notes version fails in `langchain_core` because `"human"` is invalid

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both contain only `{premise}` as a placeholder.
- **Option B (Correct):** Both `"human"` and `"user"` produce `HumanMessage` after `SystemMessage`.
- **Option C (Correct):** Notice `\"{premise}\"` in Cell 21 surrounds the substituted premise with double quotes.
- **Option D (Incorrect):** `"human"` is completely valid in `ChatPromptTemplate.from_messages`.

</details>

---

### 91. Question

A student writes an `LLMChain` from `Pre-Read.md`:
```python
summary_chain = LLMChain(llm=llm, prompt=summary_prompt, output_key="summary")
result = summary_chain.invoke({"transcript": transcript})
```

**Why does `Pre-Read.md` use `print(result["summary"])` on line 120 instead of `print(result)`?**

- [ ] **A.** Because `LLMChain.invoke(...)` returns a dictionary containing inputs and the named `output_key` (`"summary"`), not just a raw string
- [ ] **B.** Because `LLMChain` returns a list of `SystemMessage` objects
- [ ] **C.** Because `result` is an `AIMessage` whose `.summary` dictionary key holds the text
- [ ] **D.** Because `LLMChain` raises an error if you print `result` directly

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Legacy `LLMChain.invoke(...)` returns a `dict` mapping input keys (`"transcript"`) and `output_key` (`"summary"`) to their values, so `result["summary"]` extracts the generated summary text.
- **Option B (Incorrect):** `LLMChain.invoke` returns a `dict`, not a list of `SystemMessage` objects.
- **Option C (Incorrect):** `AIMessage` is returned by `ChatOpenAI.invoke`, not `LLMChain.invoke`.
- **Option D (Incorrect):** `print(result)` works, but prints the entire input+output dictionary rather than only the summary string.

</details>

---

### 92. Question

Look at the `try / except` block in Cell 1 of `Getting Started with LangChain.ipynb`:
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

**Suppose `google.colab` IS importable (running inside Colab), and `userdata.get("OPENROUTER_API_KEY")` returns `""` (empty string) without throwing an exception, while `os.environ["OPENROUTER_API_KEY"]` IS set to `"sk-or-valid"`. What happens?**

- [ ] **A.** `except Exception:` does NOT execute because `userdata.get` did not raise; `OPENROUTER_API_KEY` is `""` (falsy), so `if not OPENROUTER_API_KEY:` raises `ValueError("OPENROUTER_API_KEY not found in environment.")`
- [ ] **B.** Python automatically enters the `except` block whenever a variable is an empty string
- [ ] **C.** `ChatOpenAI` reads `os.environ["OPENROUTER_API_KEY"]` automatically anyway
- [ ] **D.** `if not OPENROUTER_API_KEY:` evaluates to `False` for `""` and the cell finishes cleanly

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A `try` block only jumps to `except` when an exception is raised. If `userdata.get(...)` returns `""` cleanly, `OPENROUTER_API_KEY` stays `""`, `not ""` is `True`, and `ValueError` is raised without checking `os.environ.get(...)`.
- **Option B (Incorrect):** Empty strings do not trigger `except Exception:`.
- **Option C (Incorrect):** `ValueError` crashes Cell 1 before Cell 3 (`ChatOpenAI`) ever runs, and Cell 3 passes `api_key=OPENROUTER_API_KEY` explicitly.
- **Option D (Incorrect):** In Python, `not ""` is `True`.

</details>

---

### 93. Question

Inspect Cell 13 and Cell 14 of `Getting Started with LangChain.ipynb`:
```python
# Cell 13
filled_message = chat_template.format_messages(question="What causes seasons on Earth?")
for m in filled_message:
    print(m.type, "-", m.content)

# Cell 14
filled_message
```

**Which Python expressions evaluate to `True` immediately after Cell 13 runs? (Select all that apply)**

- [ ] **A.** `len(filled_message) == 2`
- [ ] **B.** `filled_message[0].type == "system"`
- [ ] **C.** `filled_message[1].content == "What causes seasons on Earth?"`
- [ ] **D.** `filled_message[1].type == "user"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `filled_message` contains `[SystemMessage(...), HumanMessage(...)]`, which has length 2.
- **Option B (Correct):** Element 0 is `SystemMessage`, whose `.type` is `"system"`.
- **Option C (Correct):** Element 1 is `HumanMessage`, whose `.content` is `"What causes seasons on Earth?"`.
- **Option D (Incorrect):** Even though `("user", ...)` was used in Cell 12, `HumanMessage.type` is `"human"`, as printed in Cell 13.

</details>

---

### 94. Question

A developer runs Cell 26 after filling in all blanks correctly:
```python
print(dish_fact_pipeline("margherita pizza"))
```
Assume step 1 returns `"tomatoes"` and step 2 returns `"Tomatoes were once thought to be poisonous in Europe."`.

**What exact Python object is printed?**

- [ ] **A.** `{'dish': 'margherita pizza', 'ingredient': 'tomatoes', 'fact': 'Tomatoes were once thought to be poisonous in Europe.'}`
- [ ] **B.** `'Tomatoes were once thought to be poisonous in Europe.'`
- [ ] **C.** `['margherita pizza', 'tomatoes', 'Tomatoes were once thought to be poisonous in Europe.']`
- [ ] **D.** `{'dish': 'margherita pizza', 'fact': 'Tomatoes were once thought to be poisonous in Europe.'}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 26's `return` statement explicitly constructs `{"dish": dish, "ingredient": ingredient, "fact": fact}`.
- **Option B (Incorrect):** It returns the 3-key dictionary, not only the fact string.
- **Option C (Incorrect):** It returns a `dict`, not a `list`.
- **Option D (Incorrect):** `"ingredient"` is also included in the returned `dict`.

</details>

---

### 95. Question

Suppose a student defines `chain = template | llm | parser` (Cell 9), and later updates `llm = ChatOpenAI(model="openai/gpt-4o-mini", ..., temperature=0.0)` in a new cell **without** re-running `chain = template | llm | parser`.

**What happens when `chain.invoke({"topic": "photosynthesis"})` runs?**

- [ ] **A.** `chain` still holds a reference to the *old* `llm` object (`temperature=0.7`) captured when `template | llm | parser` was constructed
- [ ] **B.** Python automatically updates `chain` in place to use the new `llm` (`temperature=0.0`)
- [ ] **C.** `chain` raises a `RuntimeError` because `llm` was reassigned
- [ ] **D.** `StrOutputParser` resets `temperature` to `0.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Evaluating `template | llm | parser` constructs a `RunnableSequence` storing a reference to the `ChatOpenAI` instance bound to `llm` at that moment; reassigning the variable `llm` later does not mutate the already-built `chain` until `chain = template | llm | parser` is re-executed.
- **Option B (Incorrect):** Python variables bind objects by reference; reassigning `llm` does not retroactively update references stored inside `RunnableSequence`.
- **Option C (Incorrect):** Reassigning `llm` is normal Python and does not raise an error.
- **Option D (Incorrect):** `StrOutputParser` never touches `temperature`.

</details>

---

### 96. Question

Examine the `video_summary.md` step-by-step LCEL trace:
```python
chain = template | llm | parser
result = chain.invoke({"topic": "photosynthesis"})
```

**Which statement correctly matches each component in `template | llm | parser` to its input and output types in this execution?**

- [ ] **A.** `template`: `dict` -> `PromptValue`; `llm`: `PromptValue` -> `AIMessage`; `parser`: `AIMessage` -> `str`
- [ ] **B.** `template`: `str` -> `dict`; `llm`: `dict` -> `str`; `parser`: `str` -> `AIMessage`
- [ ] **C.** `template`: `AIMessage` -> `str`; `llm`: `str` -> `PromptValue`; `parser`: `PromptValue` -> `dict`
- [ ] **D.** `template`: `dict` -> `str`; `llm`: `str` -> `dict`; `parser`: `dict` -> `list`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `template` accepts the input `dict` and produces a formatted `PromptValue` (`StringPromptValue` or `ChatPromptValue`); `llm` accepts that `PromptValue` and returns an `AIMessage`; `StrOutputParser` accepts the `AIMessage` and returns a plain `str`.
- **Option B (Incorrect):** Inputs/outputs are scrambled (`template` takes a `dict`, and `parser` outputs `str`, not `AIMessage`).
- **Option C (Incorrect):** `template` does not take `AIMessage`.
- **Option D (Incorrect):** `llm` returns an `AIMessage`, not a `dict`, and `StrOutputParser` returns a `str`, not a `list`.

</details>

---

### 97. Question

A developer accidentally creates a pipe chain with `parser` in the middle:
```python
broken_chain = template | parser | llm
```

**Why does `broken_chain.invoke({"topic": "photosynthesis"})` fail or behave wrongly?**

- [ ] **A.** `parser` (`StrOutputParser`) runs *before* `llm`, consuming the formatted prompt instead of parsing the model's `AIMessage` output, and leaves `llm` as the last step so the chain does not end with string parsing
- [ ] **B.** `template` refuses to pipe into `StrOutputParser` because `|` only accepts two components total
- [ ] **C.** `llm` automatically swaps itself before `parser` at runtime
- [ ] **D.** `StrOutputParser` deletes `{topic}` from `template`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pipe execution is strictly left-to-right (`template` -> `parser` -> `llm`). Placing `parser` before `llm` parses the prompt prematurely and leaves the final output as an `AIMessage` from `llm` (if it even reaches `llm` cleanly).
- **Option B (Incorrect):** `|` supports chaining arbitrarily many runnables, not just two.
- **Option C (Incorrect):** LCEL never reorders components automatically.
- **Option D (Incorrect):** `StrOutputParser` does not modify `template`.

</details>

---

### 98. Question

Look at `ChatPromptTemplate.from_messages` in Cell 12 vs. `PromptTemplate.from_template` in Cell 7 of `Getting Started with LangChain.ipynb`:
- Cell 7: `template = PromptTemplate.from_template("Write a one-sentence summary of the following topic for a beginner: {topic}")`
- Cell 12: `chat_template = ChatPromptTemplate.from_messages([("system", "You are a concise assistant. Always answer in one short sentence."), ("user", "{question}")])`

**Which statements accurately contrast calling `.format(...)` on `template` vs. `.format_messages(...)` on `chat_template`? (Select all that apply)**

- [ ] **A.** `template.format(topic="photosynthesis")` returns a single plain Python `str`
- [ ] **B.** `chat_template.format_messages(question="What causes seasons on Earth?")` returns a Python `list` of `BaseMessage` subclasses (`SystemMessage`, `HumanMessage`)
- [ ] **C.** `template.format(...)` creates a `[SystemMessage, HumanMessage]` list automatically
- [ ] **D.** `chat_template.format_messages(...)` includes the static `"system"` message even though only `question` was passed as an argument

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Cell 7 prints a plain formatted string.
- **Option B (Correct):** Cell 14 displays `[SystemMessage(...), HumanMessage(...)]`.
- **Option C (Incorrect):** `PromptTemplate.format(...)` returns a plain `str`, not message objects.
- **Option D (Correct):** The system message has no placeholders, so it is preserved verbatim in `filled_message[0]`.

</details>

---

### 99. Question

In Cell 25 of `Getting Started with LangChain.ipynb`, `story_pipeline("mystery")` invokes `premise_chain` and `opening_line_chain`. In the recorded output:
- `premise` begins: `'When a reclusive author is found dead in her locked study, ...'`
- `opening_line` begins: `'The moment the door creaked open to reveal the lifeless body of the reclusive author, ...'`

**Why does `opening_line` specifically reference `"the reclusive author"` and `"the dimly lit study"`?**

- [ ] **A.** Because `opening_line_template` hardcoded `"reclusive author"` in its system message
- [ ] **B.** Because `story_pipeline` passed the `premise` output from `premise_chain.invoke({"genre": "mystery"})` directly into `opening_line_chain.invoke({"premise": premise})`
- [ ] **C.** Because `ChatOpenAI` remembers the previous horror run from Cell 23
- [ ] **D.** Because `"mystery"` is automatically mapped to `"reclusive author"` inside `StrOutputParser`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `opening_line_template` only says `"You are a creative writing assistant."` and `"{premise}"`—nothing about an author or study.
- **Option B (Correct):** This illustrates sequential chaining: step 1's output (`premise`) was fed as the `{premise}` input to step 2 (`opening_line_chain`), which conditioned the opening line on the exact characters and setting invented in step 1.
- **Option C (Incorrect):** `ChatOpenAI` has no memory across independent invocations.
- **Option D (Incorrect):** `StrOutputParser` performs no semantic mapping.

</details>

---

### 100. Question

A student compares the two lines in `5. Getting Started with LangChain_Notes.md` (Section 2, `story_pipeline`):
```python
# Notes version
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    opening_line = opening_line_chain.invoke({"premise": premise})
    print("Genre:", genre)
    print("Premise:", premise)
    print("Opening line:", opening_line)

result = story_pipeline("mystery")
```
with Cell 25 of `Getting Started with LangChain.ipynb`:
```python
# Notebook version
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    opening_line = opening_line_chain.invoke({"premise": premise})
    return {"genre": genre, "premise": premise, "opening_line": opening_line}

result = story_pipeline("mystery")
print(result)
```

**What is the key difference in what `result` holds between the Notes version and the Notebook version?**

- [ ] **A.** In the Notes version, `story_pipeline` prints the values and implicitly returns `None` (`result is None`); in the Notebook version, `story_pipeline` returns a 3-key `dict` (`result` is a `dict`)
- [ ] **B.** In the Notes version, `result` is a `tuple` of 3 strings; in the Notebook version, `result` is `None`
- [ ] **C.** Both versions return an `AIMessage` object stored in `result`
- [ ] **D.** The Notes version makes 3 LLM calls, whereas the Notebook version makes 2 LLM calls

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because the Notes snippet uses `print(...)` with no `return` statement, `result` evaluates to `None`, whereas Cell 25 explicitly executes `return {"genre": genre, "premise": premise, "opening_line": opening_line}`, storing a 3-key `dict` in `result`.
- **Option B (Incorrect):** Neither returns a `tuple`, and it is the Notes version that returns `None`.
- **Option C (Incorrect):** Neither returns an `AIMessage` because both chains include `StrOutputParser`.
- **Option D (Incorrect):** Both versions execute exactly 2 LLM calls (`premise_chain` and `opening_line_chain`).

</details>

---

### 101. Question

Examine this `ChatPromptTemplate` from Cell 16 of `Getting Started with LangChain.ipynb`:
```python
multi_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {persona}."),
    ("user", "Explain {topic} in one sentence."),
])
```

**What are the exact `len(multi_template.messages)` and `len(multi_template.input_variables)` values?**

- [ ] **A.** `len(messages) == 2` and `len(input_variables) == 2`
- [ ] **B.** `len(messages) == 2` and `len(input_variables) == 1`
- [ ] **C.** `len(messages) == 1` and `len(input_variables) == 2`
- [ ] **D.** `len(messages) == 4` and `len(input_variables) == 2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `from_messages` receives 2 message templates (`system` and `user`), and there are 2 unique placeholders (`persona` and `topic`), so both lengths equal `2`.
- **Option B (Incorrect):** There are two placeholders (`persona` and `topic`), not one.
- **Option C (Incorrect):** There are two messages (`system` and `user`), not one.
- **Option D (Incorrect):** Tuples `(role, content)` represent single messages, not 4 messages.

</details>

---

### 102. Question

Consider a 3-step `SequentialChain` built following the Hyderabad real-estate exercise in `Pre-Read.md` (Step 1: raw details -> polished listing; Step 2: listing -> Hindi translation; Step 3: Hindi translation -> social media post). Suppose a company runs this 3-step pipeline for **40 properties**.

**How many total LLM API calls are sent to OpenRouter across all 40 properties? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `120`

#### Explanations:
- Each property runs through 3 sequential `LLMChain` / LCEL chain steps, making 3 LLM calls per property.
- Across 40 properties: 40 × 3 = `120` LLM API calls.

</details>

---

### 103. Question

Look at the complete `Getting Started with LangChain.ipynb` notebook statistics:
- Total cells: 27 (indices 0 through 26)
- Markdown cells: 1 (Cell 2, empty)
- Code cells: 26

**Which statements about the notebook's execution cells and live LLM invocations are accurate? (Select all that apply)**

- [ ] **A.** In Cell 7, `template.format(topic="photosynthesis")` prints a string of length 82 characters (`"Write a one-sentence summary of the following topic for a beginner: photosynthesis"`)
- [ ] **B.** In Cell 5, `response.content` (`"Hello! How are you today?"`) has exactly 5 words and 25 characters
- [ ] **C.** In Cell 14, `filled_message` is a list of length 2 (`[SystemMessage(...), HumanMessage(...)]`)
- [ ] **D.** Cell 26 (the blank-filling exercise) contains recorded execution outputs in the saved `.ipynb` file

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Counting `"Write a one-sentence summary of the following topic for a beginner: photosynthesis"` gives 82 characters (68 prefix chars including space + 14 chars in `"photosynthesis"` = 82).
- **Option B (Correct):** `"Hello! How are you today?"` contains 5 space-separated words (`Hello!`, `How`, `are`, `you`, `today?`) and 25 characters.
- **Option C (Correct):** Cell 14 outputs a 2-element list containing one `SystemMessage` and one `HumanMessage`.
- **Option D (Incorrect):** Cell 26 is an unexecuted exercise template with `___` blanks and has no recorded output.

</details>

---

### 104. Question

Examine the Pre-Read Section 2e "After (fixed)" pipeline:
```python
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
```

**If `pipeline.invoke({"transcript": text})` is executed once, how many messages are formatted for Step 1 (`summary_prompt`) vs. Step 2 (`quiz_prompt`), and how many keys are in the returned dictionary?**

- [ ] **A.** Step 1 formats 1 string prompt (`PromptTemplate`); Step 2 formats 2 messages (`system` and `human`); returned dict has 3 keys (`"transcript"`, `"summary"`, `"quiz"`)
- [ ] **B.** Step 1 formats 2 messages; Step 2 formats 1 string prompt; returned dict has 2 keys
- [ ] **C.** Both steps format 2 messages; returned dict has 1 key (`"quiz"`)
- [ ] **D.** Step 1 formats 1 string prompt; Step 2 formats 1 message; returned dict has 4 keys

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `summary_prompt` is a single-block `PromptTemplate`, `quiz_prompt` is a 2-message `ChatPromptTemplate`, and `SequentialChain` returns the input key `"transcript"` alongside both `output_variables` (`"summary"`, `"quiz"`), totaling 3 keys.
- **Option B (Incorrect):** Step 1 uses `PromptTemplate` (not 2 messages) and Step 2 uses `ChatPromptTemplate` (2 messages).
- **Option C (Incorrect):** `output_variables` has 2 keys plus `"transcript"`, not 1 key.
- **Option D (Incorrect):** Step 2 has 2 messages (`system` and `human`), and the returned dict has 3 keys.

</details>

---

### 105. Question

Suppose a Bengaluru ed-tech script runs a 2-step `SequentialChain` (Summary -> Quiz) on 15 lecture transcripts. In the old raw-API script, a `sumary` typo occurs on every run right *after* the first paid API call completes. Assume each Step 1 call costs `$0.002` and Step 2 costs `$0.003`.

**How much money (in USD) is wasted across 15 failed runs of the buggy script before Step 2 crashes every time? (Enter a decimal rounded to 2 decimal places)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.03`

#### Explanations:
- Each buggy run executes Step 1 (`$0.002`) before crashing on `{sumary}` prior to sending Step 2.
- Across 15 failed runs: 15 × `$0.002` = `$0.03` wasted.

</details>

---

### 106. Question

In Cell 15 of `Getting Started with LangChain.ipynb`, `chat_chain` produces the following output string:
```rust
Seasons on Earth are caused by the tilt of its axis as it orbits the Sun.
```
Meanwhile, Cell 13 formatted:
```python
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a concise assistant. Always answer in one short sentence."),
    ("user", "{question}"),
])
```

**What is the total character count of the two message `content` strings in `filled_message` (`len(filled_message[0].content) + len(filled_message[1].content)`) when `question="What causes seasons on Earth?"`?**

- [ ] **A.** 94
- [ ] **B.** 73
- [ ] **C.** 65
- [ ] **D.** 102

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"You are a concise assistant. Always answer in one short sentence."` has 65 characters, and `"What causes seasons on Earth?"` has 29 characters; 65 + 29 = `94`.
- **Option B (Incorrect):** 73 is the character length of Cell 15's *answer* (`"Seasons on Earth are caused by the tilt of its axis as it orbits the Sun."`).
- **Option C (Incorrect):** 65 is only the system message length.
- **Option D (Incorrect):** 102 overcounts by 8 characters.

</details>

---

### 107. Question

A developer runs `story_pipeline(genre)` (Cell 25) for 8 different genres, and then runs `dish_fact_pipeline(dish)` (Cell 26) for 12 different dishes.

**What is the total number of LLM `.invoke(...)` calls made across all 20 pipeline executions? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `40`

#### Explanations:
- Each `story_pipeline` call executes 2 chains (`premise_chain` + `opening_line_chain`), so 8 × 2 = 16 LLM calls.
- Each `dish_fact_pipeline` call executes 2 chains (`ingredient_chain` + `fact_chain`), so 12 × 2 = 24 LLM calls.
- Total LLM calls: 16 + 24 = `40`.

</details>

---

### 108. Question

Suppose you build a chain `c = chat_template | llm | parser` where `chat_template` has **3 messages** (`system`, `human`, `assistant` or 3 role tuples) and **4 unique placeholders** (`{role}`, `{tone}`, `{topic}`, `{length}`).

**Which statements about `c.invoke(inputs)` are true? (Select all that apply)**

- [ ] **A.** `inputs` must be a `dict` containing at least the 4 keys `"role"`, `"tone"`, `"topic"`, and `"length"`
- [ ] **B.** `chat_template.format_messages(**inputs)` returns a list of length 3
- [ ] **C.** Calling `c.invoke(inputs)` triggers 1 call to `llm` (assuming `llm` is a single `ChatOpenAI` instance)
- [ ] **D.** `c.invoke(inputs)` returns a list of 3 `AIMessage` objects

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** All 4 unique placeholders in `input_variables` must be supplied in the input dictionary.
- **Option B (Correct):** `from_messages` with 3 message tuples produces a 3-element list of message objects.
- **Option C (Correct):** `chat_template | llm | parser` sends the 3 formatted messages in a single chat-completion API call to `llm`.
- **Option D (Incorrect):** `StrOutputParser` parses the single `AIMessage` returned by `llm` into one plain `str`.

</details>

---

### 109. Question

Suppose a `story_pipeline` run with `openai/gpt-4o-mini` on OpenRouter uses:
- Step 1 (`premise_chain`): 120 input tokens, 40 output tokens
- Step 2 (`opening_line_chain`): 160 input tokens, 45 output tokens

Assume pricing of `$0.15` per 1,000,000 input tokens and `$0.60` per 1,000,000 output tokens.

**What is the total cost (in USD) for running `story_pipeline` 10,000 times?**

- [ ] **A.** `$0.93`
- [ ] **B.** `$0.42`
- [ ] **C.** `$0.51`
- [ ] **D.** `$1.86`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Per run: input tokens = 120 + 160 = 280; output tokens = 40 + 45 = 85. Over 10,000 runs: 2,800,000 input tokens and 850,000 output tokens. Cost = (2.8 × `$0.15`) + (0.85 × `$0.60`) = `$0.42` + `$0.51` = `$0.93`.
- **Option B (Incorrect):** `$0.42` is only the input token cost.
- **Option C (Incorrect):** `$0.51` is only the output token cost.
- **Option D (Incorrect):** `$1.86` is double the true cost.

</details>

---

### 110. Question

In Cell 25 of `Getting Started with LangChain.ipynb`, `story_pipeline("mystery")` returns a dictionary `result`. Suppose you extend `story_pipeline` with a third step `title_chain = title_template | llm | parser` that takes `{"premise": premise, "opening_line": opening_line}` and returns a `title`, and the function returns `{"genre": genre, "premise": premise, "opening_line": opening_line, "title": title}`.

**If you invoke this 3-step pipeline for 25 genres, how many total key-value pairs exist across all 25 returned dictionaries combined? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `100`

#### Explanations:
- Each returned dictionary has 4 keys (`"genre"`, `"premise"`, `"opening_line"`, `"title"`).
- Across 25 invocations: 25 × 4 = `100` total key-value pairs.

</details>

---

### 111. Question

Examine the raw API boilerplate comparison in `video_summary.md` and `Pre-Read.md`:
- In `Pre-Read.md`, a team copied model name, `base_url`, and `api_key` into **6** places before refactoring to **1** shared `ChatOpenAI` instance.
- In `video_summary.md`, a single raw `requests.post` call takes roughly **12** lines of code, compared to roughly **3** lines in LangChain after setup.

**If an application has 8 distinct prompt/call sites using the raw approach (12 lines each + 3 config lines per file across 6 files = 114 lines), versus 1 shared 4-line `ChatOpenAI` setup + 8 chains of 3 lines each, how many lines of code are saved?**

- [ ] **A.** 86 lines
- [ ] **B.** 28 lines
- [ ] **C.** 90 lines
- [ ] **D.** 114 lines

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Raw total = (8 × 12) + (6 × 3) = 96 + 18 = 114 lines. LangChain total = 4 + (8 × 3) = 4 + 24 = 28 lines. Lines saved = 114 − 28 = `86` lines.
- **Option B (Incorrect):** 28 is the LangChain total line count, not the savings.
- **Option C (Incorrect):** 90 ignores the 4-line shared `ChatOpenAI` setup.
- **Option D (Incorrect):** 114 is the raw line count before refactoring.

</details>

---

### 112. Question

Look at Cell 7 of `Getting Started with LangChain.ipynb`:
```python
template = PromptTemplate.from_template(
    "Write a one-sentence summary of the following topic for a beginner: {topic}"
)
filled = template.format(topic="photosynthesis")
```
Now suppose instead we call `filled2 = template.format(topic="AI")`.

**What is `len(filled) - len(filled2)` (the exact difference in character length between the two formatted strings)? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
- Both formatted strings share the exact same 68-character prefix `"Write a one-sentence summary of the following topic for a beginner: "`.
- `"photosynthesis"` has 14 characters; `"AI"` has 2 characters.
- Difference: (68 + 14) − (68 + 2) = 14 − 2 = `12` characters.

</details>

---

### 113. Question

Consider a chain `pipe = prompt | llm | parser` versus `no_parser = prompt | llm`, executed on the same input `{"topic": "photosynthesis"}` where the LLM replies `"Photosynthesis converts light into chemical energy."` (49 characters, 6 words).

**Which statements accurately compare `out1 = pipe.invoke(...)` and `out2 = no_parser.invoke(...)`? (Select all that apply)**

- [ ] **A.** `isinstance(out1, str)` is `True` and `len(out1) == 49`
- [ ] **B.** `out2.content == out1` is `True`
- [ ] **C.** `len(out2)` raises a `TypeError` because `AIMessage` does not implement `__len__()` like a `str`
- [ ] **D.** `out1` requires `out1.content` to read the 49-character text

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `StrOutputParser` returns the `str` directly, with length 49.
- **Option B (Correct):** `out2` is an `AIMessage` whose `.content` attribute holds the exact same 49-character string as `out1`.
- **Option C (Correct):** Calling `len(aimessage)` raises `TypeError: object of type 'AIMessage' has no len()`.
- **Option D (Incorrect):** `out1` is already a `str` and has no `.content` attribute.

</details>

---

### 114. Question

A developer builds a 3-step pipeline for a Hyderabad real-estate app (`details_chain` -> `hindi_chain` -> `social_chain`) using `ChatPromptTemplate`.
- `details_template`: 2 messages (`system`, `user`), 3 placeholders (`{bhk}`, `{area}`, `{price}`)
- `hindi_template`: 2 messages (`system`, `user`), 1 placeholder (`{listing}`)
- `social_template`: 2 messages (`system`, `user`), 2 placeholders (`{hindi_listing}`, `{platform}`)

**Across one full run of the pipeline, how many total message objects are formatted across all three steps, and how many distinct input keys must the caller supply initially if `{listing}` and `{hindi_listing}` come from steps 1 and 2?**

- [ ] **A.** 6 formatted messages total; 4 initial caller keys (`bhk`, `area`, `price`, `platform`)
- [ ] **B.** 6 formatted messages total; 6 initial caller keys
- [ ] **C.** 3 formatted messages total; 4 initial caller keys
- [ ] **D.** 4 formatted messages total; 3 initial caller keys

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each of the 3 templates formats 2 messages (3 × 2 = 6 messages total). The caller supplies 3 inputs for step 1 (`bhk`, `area`, `price`) plus `platform` for step 3 = 4 initial keys, since `listing` and `hindi_listing` are produced dynamically by steps 1 and 2.
- **Option B (Incorrect):** `listing` and `hindi_listing` are intermediate outputs, not initial caller inputs.
- **Option C (Incorrect):** Each `ChatPromptTemplate` has 2 messages, so 3 templates produce 6 messages, not 3.
- **Option D (Incorrect):** Total messages is 6, and `platform` is also needed from the caller (making 4 initial keys).

</details>

---

### 115. Question

In `Getting Started with LangChain.ipynb`, 13 of the 26 code cells contain recorded outputs in the saved notebook:
- Cell 0: `pip install` log
- Cell 3: `LLM object created: openai/gpt-4o-mini`
- Cell 7: local `template.format(...)` output
- Cells 13–14: local `chat_template.format_messages(...)` output

**How many code cells in the saved notebook printed an LLM-generated text output (as opposed to installation logs, model metadata, or local prompt formatting)? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `8`

#### Explanations:
- The 5 non-LLM outputs are Cell 0 (pip), Cell 3 (`llm.model_name`), Cell 7 (`template.format`), Cell 13 (`format_messages` loop), and Cell 14 (`filled_message`).
- The remaining 8 output-bearing code cells printed LLM-generated responses: Cell 5 (`response.content`), Cell 10 (`chain.invoke`), Cell 15 (`chat_chain.invoke`), Cell 16 (`multi_chain.invoke`), Cell 17 (`multi_chain.invoke`), Cell 23 (`premise_chain.invoke`), Cell 24 (`opening_line.invoke`), and Cell 25 (`story_pipeline`).
- 13 − 5 = `8` code cells.

</details>

---

### 116. Question

Look closely at the two sequential pipelines in `Getting Started with LangChain.ipynb`:
- `story_pipeline(genre)` (Cell 25): 2 sequential chains (`premise_chain`, `opening_line_chain`)
- `dish_fact_pipeline(dish)` (Cell 26): 2 sequential chains (`ingredient_chain`, `fact_chain`)

Suppose a user runs `story_pipeline("sci-fi")` 3 times and `dish_fact_pipeline("tacos")` 4 times, with `llm` using `openai/gpt-4o-mini` (`temperature=0.7`).

**Which statements about these 7 pipeline runs are true? (Select all that apply)**

- [ ] **A.** Total `ChatOpenAI` API calls executed = 14
- [ ] **B.** Total `StrOutputParser` invocations executed = 14
- [ ] **C.** Because `temperature=0.7`, the 3 `"sci-fi"` runs may yield 3 different premises and opening lines
- [ ] **D.** The 4 `"tacos"` runs reuse the first run's `ingredient` automatically from `ChatOpenAI` memory without calling `ingredient_chain` again

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** (3 + 4) pipeline runs × 2 LLM chains per pipeline = 14 `ChatOpenAI` API calls.
- **Option B (Correct):** Each chain ends with `| parser`, so `StrOutputParser` executes once per LLM call = 14 times.
- **Option C (Correct):** `temperature=0.7` introduces creative sampling variation across identical inputs.
- **Option D (Incorrect):** `ChatOpenAI` has no memory or built-in result caching; every call runs both chains fresh.

</details>

---

### 117. Question

Suppose a `SequentialChain` combines 4 `LLMChain` steps in order (`c1 -> c2 -> c3 -> c4`):
- `c1` takes `{doc}` and has `output_key="clean_doc"`
- `c2` takes `{clean_doc}` and has `output_key="summary"`
- `c3` takes `{summary}` and `{tone}` and has `output_key="draft"`
- `c4` takes `{draft}` and `{clean_doc}` and has `output_key="final"`

**What must `SequentialChain(..., input_variables=..., output_variables=["final"])` specify for `input_variables`?**

- [ ] **A.** `["doc", "tone"]`
- [ ] **B.** `["doc", "clean_doc", "summary", "tone", "draft"]`
- [ ] **C.** `["doc"]`
- [ ] **D.** `["final"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"clean_doc"`, `"summary"`, and `"draft"` are produced internally by `c1`, `c2`, and `c3`, whereas `"doc"` (needed by `c1`) and `"tone"` (needed by `c3`) are external inputs not produced by any chain—so `input_variables` must be `["doc", "tone"]`.
- **Option B (Incorrect):** Intermediate `output_key` values should not be required as external `input_variables`.
- **Option C (Incorrect):** Omitting `"tone"` leaves `c3`'s `{tone}` placeholder unfilled.
- **Option D (Incorrect):** `"final"` is the final output, not an input variable.

</details>

---

### 118. Question

In Cell 10 of `Getting Started with LangChain.ipynb`, `chain.invoke({"topic": "photosynthesis"})` printed:
`Photosynthesis is the process by which green plants, algae, and some bacteria convert sunlight, carbon dioxide, and water into glucose and oxygen, providing energy for themselves and oxygen for other living organisms.`

This string has 217 characters and 32 space-separated words. Suppose you run `chain.invoke({"topic": topic})` on 50 biology topics, and each output averages 32 words (≈ 45 output tokens) while each formatted prompt averages 15 input tokens.

**Across all 50 topics, what is the total number of tokens processed (input + output combined)? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3000`

#### Explanations:
- Tokens per topic = 15 input tokens + 45 output tokens = 60 tokens.
- Across 50 topics: 50 × 60 = `3000` total tokens.

</details>

---

### 119. Question

Compare two ways of checking a prompt locally before calling OpenRouter:
1. `template = PromptTemplate.from_template("Summarize {topic} for {audience}")`
2. `chat_template = ChatPromptTemplate.from_messages([("system", "You are a {persona}."), ("user", "Summarize {topic} for {audience}")])`

**How many placeholders must be passed to `template.format(...)` vs. `chat_template.format_messages(...)`, and what type does each method return?**

- [ ] **A.** `template.format(...)` needs 2 placeholders and returns `str`; `chat_template.format_messages(...)` needs 3 placeholders and returns `list` of message objects
- [ ] **B.** Both need 2 placeholders and return `str`
- [ ] **C.** `template.format(...)` needs 3 placeholders and returns `list`; `chat_template.format_messages(...)` needs 2 placeholders and returns `dict`
- [ ] **D.** Both need 3 placeholders and return `AIMessage`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `template` has `{topic}` and `{audience}` (2 placeholders) and `.format(...)` returns `str`; `chat_template` adds `{persona}` (3 placeholders total) and `.format_messages(...)` returns `[SystemMessage(...), HumanMessage(...)]` (a `list`).
- **Option B (Incorrect):** `chat_template` has 3 placeholders and returns a `list` of messages, not `str`.
- **Option C (Incorrect):** Counts and return types are reversed.
- **Option D (Incorrect):** Neither `.format` nor `.format_messages` calls an LLM or returns `AIMessage`.

</details>

---

### 120. Question

Look at Cell 26 of `Getting Started with LangChain.ipynb`. Count the total number of `___` (triple-underscore) fill-in-the-blank tokens present across the entire code cell:
- `ChatOpenAI(model=___, api_key=___, base_url=___, temperature=0.7)`
- `ingredient_chain = ___ | ___ | ___`
- `fact_chain = ___ | ___ | ___`
- `ingredient = ___.invoke({"dish": ___})`
- `fact = ___.invoke({"ingredient": ___})`

**How many `___` blanks appear in Cell 26 in total? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `13`

#### Explanations:
- `ChatOpenAI(...)`: 3 blanks (`model`, `api_key`, `base_url`)
- `ingredient_chain`: 3 blanks (`ingredient_template | llm | parser`)
- `fact_chain`: 3 blanks (`fact_template | llm | parser`)
- `ingredient = ...`: 2 blanks (`ingredient_chain` and `dish`)
- `fact = ...`: 2 blanks (`fact_chain` and `ingredient`)
- Total: 3 + 3 + 3 + 2 + 2 = `13` blanks.

</details>

---

### 121. Question

A team compares migrating from raw `requests.post` OpenRouter calls to LangChain LCEL across a project with 5 independent single-step prompt tasks and 2 two-step sequential pipelines.

**Which statements accurately characterize the resulting LangChain architecture? (Select all that apply)**

- [ ] **A.** Only 1 `ChatOpenAI` instance and 1 `StrOutputParser` instance are needed for all 9 chains (5 single-step + 4 chains inside the 2 two-step pipelines)
- [ ] **B.** Invoking all 5 single-step tasks once and both 2-step pipelines once triggers 9 total LLM API calls
- [ ] **C.** Swapping `"openai/gpt-4o-mini"` for another OpenRouter model requires changing only the single `ChatOpenAI` definition
- [ ] **D.** Each of the 9 chains must instantiate its own `StrOutputParser()` because a parser cannot be shared across chains

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `llm` and `parser` are stateless, reusable components shared across all chains.
- **Option B (Correct):** 5 single-step calls + (2 pipelines × 2 steps) = 5 + 4 = 9 LLM API calls.
- **Option C (Correct):** Centralizing `ChatOpenAI` makes changing models a one-line update.
- **Option D (Incorrect):** As demonstrated in Cell 9, Cell 15, Cell 16, Cell 20, and Cell 22 of the notebook, a single `parser = StrOutputParser()` instance is reused across all chains.

</details>

---

### 122. Question

Suppose a 2-step `story_pipeline` is upgraded to run on **100 genres**, with OpenRouter pricing of `$0.15` per 1M input tokens and `$0.60` per 1M output tokens. Each Step 1 call uses 250 input tokens and 100 output tokens; each Step 2 call uses 350 input tokens and 150 output tokens.

**What is the total cost in USD for all 100 runs combined? (rounded to 4 decimal places, e.g., 0.0240)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.024`

#### Explanations:
- Input tokens per run: 250 + 350 = 600; across 100 runs = 60,000 = 0.06M input tokens.
- Output tokens per run: 100 + 150 = 250; across 100 runs = 25,000 = 0.025M output tokens.
- Cost = (0.06 × `$0.15`) + (0.025 × `$0.60`) = `$0.009` + `$0.015` = `$0.024` (`0.024`).

</details>

---

### 123. Question

Examine the `dish_fact_pipeline("margherita pizza")` output structure in Cell 26 vs. `story_pipeline("mystery")` in Cell 25 of `Getting Started with LangChain.ipynb`:
- `story_pipeline("mystery")` returns `{"genre": genre, "premise": premise, "opening_line": opening_line}`
- `dish_fact_pipeline("margherita pizza")` returns `{"dish": dish, "ingredient": ingredient, "fact": fact}`

Suppose a student executes `out = story_pipeline("mystery")` followed by `list(out.keys())[1]`.

**What exact string does `list(out.keys())[1]` evaluate to?**

- [ ] **A.** `"premise"`
- [ ] **B.** `"genre"`
- [ ] **C.** `"opening_line"`
- [ ] **D.** `"mystery"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Python dictionaries preserve insertion order: index 0 is `"genre"`, index 1 is `"premise"`, index 2 is `"opening_line"`.
- **Option B (Incorrect):** `"genre"` is at index 0.
- **Option C (Incorrect):** `"opening_line"` is at index 2.
- **Option D (Incorrect):** `"mystery"` is a dictionary *value* (`out["genre"]`), not a key.

</details>

---

### 124. Question

Consider a chain built with `ChatPromptTemplate.from_messages` using 3 messages:
```python
t = ChatPromptTemplate.from_messages([
    ("system", "You are a {persona}."),
    ("human", "Context: {context}"),
    ("user", "Question: {question}"),
])
```

**Which statements about `t.format_messages(...)` are true? (Select all that apply)**

- [ ] **A.** `len(t.input_variables) == 3` (`['persona', 'context', 'question']`)
- [ ] **B.** `len(t.format_messages(persona="tutor", context="SQL", question="What is JOIN?")) == 3`
- [ ] **C.** Both message index `1` (`"human"`) and message index `2` (`"user"`) become `HumanMessage` objects with `.type == "human"`
- [ ] **D.** Mixing `"human"` and `"user"` in the same `from_messages` list raises a `ValueError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** There are 3 unique placeholders: `persona`, `context`, and `question`.
- **Option B (Correct):** Three message tuples produce a 3-element list of formatted messages.
- **Option C (Correct):** Both `"human"` and `"user"` aliases produce `HumanMessage` instances with `.type == "human"`.
- **Option D (Incorrect):** Mixing `"human"` and `"user"` role aliases in `from_messages` is completely valid.

</details>

---

### 125. Question

Look back at Cell 1 through Cell 25 of `Getting Started with LangChain.ipynb` (excluding Cell 26 which is an unfilled template). Count every live `.invoke(...)` call executed against OpenRouter across the saved notebook:
- Cell 4: `llm.invoke(...)` (1 call)
- Cell 9: `chain.invoke(...)` (1 call)
- Cell 15: `chat_chain.invoke(...)` (1 call)
- Cell 16: `multi_chain.invoke(...)` (1 call)
- Cell 17: `multi_chain.invoke(...)` (1 call)
- Cell 23: `premise_chain.invoke(...)` (1 call)
- Cell 24: `opening_line.invoke(...)` (1 call)
- Cell 25: `story_pipeline("mystery")` calling `premise_chain.invoke(...)` and `opening_line_chain.invoke(...)` (2 calls)

**How many total live LLM `.invoke(...)` calls were executed to produce all saved outputs in Cells 0–25? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9`

#### Explanations:
- Cells 4, 9, 15, 16, 17, 23, and 24 each execute 1 LLM `.invoke(...)` call (7 calls).
- Cell 25 executes `story_pipeline("mystery")`, which invokes `premise_chain` and `opening_line_chain` (2 calls).
- Total: 7 + 2 = `9` live LLM calls.

</details>
