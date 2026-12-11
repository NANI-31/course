# Mock Test — Prompt Engineering & Reasoning (125 Questions)

> **Topic:** Prompt Engineering & Reasoning | **Format:** MCQ, MSQ & Numeric Input | **Total Questions:** 125

---

### 1. Question

What is the single core training objective of a Large Language Model (LLM) that explains why the prompt is the developer's sole steering wheel during standard inference?

- [ ] **A.** Retrieving and ranking pre-indexed web pages from a live search index
- [ ] **B.** Predicting the next token sequentially given the preceding token sequence
- [ ] **C.** Compiling natural language instructions into deterministic Python bytecode
- [ ] **D.** Minimizing mean squared error over structured numerical time-series tables

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both the Notes and Pre-Read warn against treating an LLM like a Google search engine; it does not retrieve ranked web pages.
- **Option B (Correct):** LLMs are trained for one core goal: predicting the next token, so shaping the input prompt is the only way to steer the model's continuation.
- **Option C (Incorrect):** LLMs generate token probabilities rather than compiling instructions into deterministic bytecode.
- **Option D (Incorrect):** Minimizing squared error on structured numerical tables describes classical regression models, not LLM next-token pretraining.

</details>

---

### 2. Question

Which statements accurately contrast the System Prompt and the User Prompt in modern chat-based LLM APIs?

- [ ] **A.** The system prompt defines the model's global persona, behavioral rules, and constraints
- [ ] **B.** The user prompt contains the immediate query, instruction, or data payload to process
- [ ] **C.** The system prompt automatically updates the model's neural weights after each API request
- [ ] **D.** Both prompts are optional and a chat completion request requires neither when temperature is zero

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** As defined in the Notes and lecture summary, the system prompt sets the assistant's persona, domain authority, and global behavioral rules.
- **Option B (Correct):** The user prompt carries the immediate question, task, or input payload for which the model generates a response.
- **Option C (Incorrect):** Standard inference never modifies model weights; prompt conditioning operates purely inside the context window.
- **Option D (Incorrect):** A user query or prompt input is required to initiate generation, even when `temperature = 0`.

</details>

---

### 3. Question

Why is assuming "You are a world-class oncologist" will make an LLM more factually accurate on obscure medical diagnoses considered a common trap?

- [ ] **A.** Role prompting increases the model's temperature to 1.8 and causes random token sampling
- [ ] **B.** Role prompting only shifts vocabulary, confidence, and register without adding new factual knowledge the model lacked
- [ ] **C.** System prompts are ignored by transformer architectures unless paired with at least five few-shot examples
- [ ] **D.** Assigning an expert persona forces the model to switch from next-token prediction to classical regression

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Role prompting is text framing and does not alter sampling hyperparameters like temperature.
- **Option B (Correct):** The Pre-Read explicitly warns that role prompting does not inject new knowledge; it changes framing, tone, and register around what the model already knows (or does not know).
- **Option C (Incorrect):** System prompts work in zero-shot settings as well and do not require five few-shot examples to take effect.
- **Option D (Incorrect):** An LLM always performs next-token generation regardless of persona wording.

</details>

---

### 4. Question

In the six-part generic prompt template (Role, Task, Audience, Context, Output Format, Don'ts), which two components belong in every prompt?

- [ ] **A.** Audience and Context
- [ ] **B.** Role and Task
- [ ] **C.** Output Format and Don'ts
- [ ] **D.** Context and Don'ts

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Audience and Context are added when the situation calls for them rather than being mandatory in every minimal prompt.
- **Option B (Correct):** The Notes state directly that Role and Task belong in every prompt, while Audience, Context, Output Format, and Don'ts are added as needed.
- **Option C (Incorrect):** Output Format and Don'ts are optional constraints applied when formatting or negative boundaries are required.
- **Option D (Incorrect):** Neither Context nor Don'ts replaces the foundational Role and Task pair.

</details>

---

### 5. Question

What do the four letters in the RACE prompt engineering framework stand for according to the session Notes?

- [ ] **A.** Role, Action/Ask, Context, Style
- [ ] **B.** Reasoning, Accuracy, Constraints, Evaluation
- [ ] **C.** Retrieve, Augment, Classify, Execute
- [ ] **D.** Role, Audience, Cost, Examples

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes introduce RACE as Role, Action/Ask, Context, and Style (note that the final letter stands for Style / Expectations as mentioned alongside the six-part template).
- **Option B (Incorrect):** Reasoning, Accuracy, Constraints, and Evaluation are prompt concepts discussed in the module, not the RACE acronym.
- **Option C (Incorrect):** Retrieve and Augment refer to RAG workflows in later sessions, not RACE.
- **Option D (Incorrect):** Cost and Examples are not components of the RACE acronym.

</details>

---

### 6. Question

```rust
Classify the sentiment of this movie review as positive or negative.
Do not create new labels.
```

Which component of the generic prompt template is represented by `"Do not create new labels."`, and what failure does it prevent?

- [ ] **A.** Context; it prevents the model from forgetting the movie title
- [ ] **B.** Audience; it adapts the vocabulary for beginner readers
- [ ] **C.** Don'ts (negative prompting); it stops the model from inventing extra labels like "neutral" in binary classification
- [ ] **D.** Chain-of-Thought; it forces the model to explain its reasoning step by step before answering

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Context provides background information, whereas forbidding label creation is a constraint.
- **Option B (Incorrect):** Audience specifies who will read the response, not output label restrictions.
- **Option C (Correct):** The Notes highlight `"Do not create new labels"` as negative prompting (Don'ts) to prevent a binary classifier from inventing a third label such as `"neutral"`.
- **Option D (Incorrect):** Chain-of-Thought elicits intermediate reasoning steps, which is the opposite of constraining output to predefined binary labels.

</details>

---

### 7. Question

```rust
Weak:   "Is this email spam?"
Strong: "You are a spam detection assistant for an email client. Classify the following email as spam or not spam. Respond with only the label."
```

Which statements explain why the strong prompt outperforms the weak prompt for software integration?

- [ ] **A.** It assigns a clear Role (`spam detection assistant for an email client`)
- [ ] **B.** It specifies an explicit Task (`Classify the following email as spam or not spam`)
- [ ] **C.** It enforces an Output Format (`Respond with only the label`) so downstream code receives a single clean token instead of a multi-point essay
- [ ] **D.** It embeds five worked few-shot examples inside the prompt string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Defining the role frames the model as an email spam classifier rather than a conversational advisor.
- **Option B (Correct):** Explicitly stating the binary classification task removes ambiguity about what action to take.
- **Option C (Correct):** Requiring only the label prevents verbose explanations and makes the output immediately parseable by an application.
- **Option D (Incorrect):** This strong prompt is still zero-shot; it contains zero worked input-output examples.

</details>

---

### 8. Question

Which scenario best illustrates why treating an LLM like a traditional search engine produces poor results?

- [ ] **A.** Providing a two-word keyword query like `"inflation meaning"` without specifying audience or format, resulting in a generic response pitched at nobody
- [ ] **B.** Setting `temperature = 0` when evaluating a deterministic classification prompt across a test suite
- [ ] **C.** Using `userdata.get("OPENROUTER_API_KEY")` to retrieve credentials securely in Google Colab
- [ ] **D.** Wrapping ticket input inside consistent `###` or XML `<input>` delimiters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because LLMs continue text via next-token prediction rather than searching links, vague search-box queries yield generic, unfocused answers.
- **Option B (Incorrect):** Using `temperature = 0` during batch evaluation is a recommended best practice, not a search-engine misconception.
- **Option C (Incorrect):** Reading secrets via `userdata.get` is proper API key hygiene.
- **Option D (Incorrect):** Standardizing delimiters improves template reliability rather than reflecting search-engine misuse.

</details>

---

### 9. Question

When the prompt `"Explain how a hash table works"` is changed to `"You are a senior backend engineer explaining to a teammate debugging a hash-collision bug in production"`, what changes in the output?

- [ ] **A.** The underlying computer science facts about hashing become fundamentally different
- [ ] **B.** The response assumes programming fluency and jumps directly to collision handling and performance trade-offs
- [ ] **C.** The model switches from a first-year array analogy to a simple story without technical jargon
- [ ] **D.** The API returns an HTTP 401 error because the role exceeds the system prompt token limit

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** As shown in the Pre-Read table, the underlying facts stay the same; only framing, depth, and assumptions change.
- **Option B (Correct):** The Pre-Read specifically notes that the senior backend engineer persona assumes fluency and focuses directly on collision handling and performance trade-offs.
- **Option C (Incorrect):** Building from arrays with minimal jargon describes the CS professor explaining to a first-year student, not the backend teammate debugging production.
- **Option D (Incorrect):** HTTP 401 indicates an invalid or missing authentication key, not prompt length or role framing.

</details>

---

### 10. Question

Which statements accurately describe Zero-Shot Prompting?

- [ ] **A.** It instructs the model to perform a task directly with zero worked examples in the prompt
- [ ] **B.** It has lower token consumption and zero example-curation overhead compared to few-shot prompting
- [ ] **C.** It is well suited for creative generation, general summaries, and simple well-defined tasks
- [ ] **D.** It guarantees identical, drift-free category labels across all ambiguous edge cases

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** By definition, zero-shot prompting provides only the task instruction with 0 demonstrations.
- **Option B (Correct):** Omitting worked input-output pairs keeps the prompt shorter, faster, and cheaper in input tokens.
- **Option C (Correct):** The Notes and lecture summary highlight zero-shot as strong for creative tasks (like poems), simple queries, and generalized summaries.
- **Option D (Incorrect):** A major disadvantage of zero-shot prompting is inconsistent formatting and misclassified boundary cases.

</details>

---

### 11. Question

How does "one-shot prompting" relate to few-shot prompting according to the session Notes?

- [ ] **A.** One-shot prompting is zero-shot prompting with `temperature = 1`
- [ ] **B.** One-shot prompting gives exactly one worked example and is a specific form of few-shot prompting
- [ ] **C.** One-shot prompting trains a classical ML classifier on one epoch of gradient descent
- [ ] **D.** One-shot prompting means sending only one message without a system prompt

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** "Shot" refers to the number of input-output demonstrations in the prompt, not the temperature setting.
- **Option B (Correct):** The Notes explicitly state that giving exactly one example is called one-shot prompting, which is a form of few-shot prompting (roughly 1 to 10 examples).
- **Option C (Incorrect):** Few-shot and one-shot prompting perform no gradient updates or algorithm training.
- **Option D (Incorrect):** System messages can be used with zero-shot, one-shot, or few-shot prompts alike.

</details>

---

### 12. Question

Why does few-shot prompting resemble classical ML training data while remaining fundamentally different under the hood?

- [ ] **A.** Both supply input-output pairs, but few-shot prompting adapts the LLM in-context without training an algorithm or updating weights
- [ ] **B.** Few-shot prompting updates the transformer's weights temporarily for 24 hours on OpenRouter servers
- [ ] **C.** Classical ML requires at most 5 examples, whereas few-shot prompting requires hundreds of labeled rows
- [ ] **D.** Few-shot prompting converts the LLM into a decision tree inside the context window

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the Notes, few-shot examples look like `(input, output)` training pairs, but no algorithm is trained; the LLM adapts its next-token continuation via in-context learning.
- **Option B (Incorrect):** Inference calls are stateless and never modify weights on OpenRouter.
- **Option C (Incorrect):** The relationship is the exact reverse: classical ML typically needs hundreds of examples, while few-shot uses roughly 1 to 10 (mostly 3 to 5).
- **Option D (Incorrect):** LLMs remain transformer next-token predictors and do not convert into decision trees.

</details>

---

### 13. Question

Which best practices apply when selecting demonstrations for a few-shot classification prompt?

- [ ] **A.** Aim for roughly 3 to 5 high-quality examples as the typical sweet spot
- [ ] **B.** Avoid exceeding 10 examples unless strictly necessary, because returns diminish while token cost rises
- [ ] **C.** Balance examples across all target categories so every label is represented
- [ ] **D.** Ensure every example of the `High` class contains the exact same trigger keyword so the model memorizes it

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both the Notes and lecture summary identify roughly 3 to 5 examples (within the 1–10 range) as ideal for most tasks.
- **Option B (Correct):** Beyond 10 examples, accuracy gains plateau while input token cost and latency climb.
- **Option C (Correct):** The Notes and summary emphasize including balanced examples across every category to avoid frequency bias.
- **Option D (Incorrect):** Sharing a surface keyword across all examples of one class causes surface-pattern overfitting, causing the model to fail when urgent inputs omit that word.

</details>

---

### 14. Question

If every `High` urgency example in a few-shot prompt happens to contain the word `"down"`, what failure mode is likely to occur in production?

- [ ] **A.** The model latches onto the surface word `"down"` instead of the underlying urgency judgment, misclassifying urgent tickets that lack `"down"`
- [ ] **B.** The model automatically switches to Chain-of-Thought reasoning and increases output tokens
- [ ] **C.** The API raises an HTTP 429 rate-limit error due to repeated substrings
- [ ] **D.** The model refuses to output `High` for any ticket containing `"down"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Pre-Read specifically warns about this trap: models latch onto spurious shared surface cues in homogeneous examples rather than learning the intended judgment boundary.
- **Option B (Incorrect):** Repeated words in few-shot examples do not trigger Chain-of-Thought explanations.
- **Option C (Incorrect):** HTTP 429 is triggered by request/token rate limits, not repeated words inside a prompt.
- **Option D (Incorrect):** The model over-associates `"down"` with `High` rather than rejecting it.

</details>

---

### 15. Question

What is the `"missing categories"` trap highlighted in the Notes when building a few-shot prompt for `low`, `medium`, and `high` ticket urgency?

- [ ] **A.** Forgetting to include a `medium` example leaves the model with no concrete anchor for the middle class
- [ ] **B.** Using uppercase labels in examples causes Python's `.strip()` to delete the output
- [ ] **C.** Including `low` and `high` examples makes the LLM invent a fourth `"critical"` label
- [ ] **D.** Omitting a system prompt causes the API to drop the `medium` class from the JSON response

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes point out in "Watch out for: missing categories" that when labels are `low`, `medium`, and `high`, a stronger few-shot prompt includes at least one example of `medium` too.
- **Option B (Incorrect):** `.strip()` only removes leading and trailing whitespace, not uppercase letters.
- **Option C (Incorrect):** Missing an example for an existing class makes that class poorly anchored; inventing extra labels comes from omitting negative constraints or format rules.
- **Option D (Incorrect):** The API does not filter class labels based on whether a system prompt is present.

</details>

---

### 16. Question

What is the primary purpose of Chain-of-Thought (CoT) prompting?

- [ ] **A.** Compressing the output into a single token to minimize API billing
- [ ] **B.** Asking the model to generate intermediate reasoning steps before stating a final answer on multi-step tasks
- [ ] **C.** Replacing the user prompt with a system prompt so the model remembers previous turns
- [ ] **D.** Disabling next-token prediction so the model evaluates Python expressions natively

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** CoT substantially increases output tokens rather than compressing them.
- **Option B (Correct):** CoT instructs the model to "show its working" step by step, preventing errors caused by jumping straight to a final answer on multi-step math or logic tasks.
- **Option C (Incorrect):** Multi-turn memory requires appending prior messages to the `messages` list, not CoT.
- **Option D (Incorrect):** Standard LLMs still predict next tokens; CoT just guides those tokens through intermediate reasoning steps.

</details>

---

### 17. Question

Which trigger phrases explicitly encourage Chain-of-Thought (CoT) reasoning in a prompt?

- [ ] **A.** `"Think step by step"`
- [ ] **B.** `"Respond strictly with only the label"`
- [ ] **C.** `"Show your work"`
- [ ] **D.** `"Explain your reasoning before answering"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Both the Notes and lecture summary cite `"Think step by step"` (and `"Let's think step by step"`) as classic CoT triggers.
- **Option B (Incorrect):** `"Respond strictly with only the label"` suppresses intermediate reasoning and forces a direct single-label answer.
- **Option C (Correct):** `"Show your work"` is listed in the lecture summary as an explicit CoT trigger phrase.
- **Option D (Correct):** `"Explain your reasoning before answering"` directs the model to lay out intermediate steps prior to the final answer.

</details>

---

### 18. Question

Why is adding `"think step by step"` to every prompt—including simple lookups like `"What is the capital of France?"`—an anti-pattern?

- [ ] **A.** It lowers accuracy on factual lookups by forcing random hallucination
- [ ] **B.** It adds unnecessary output tokens, API cost, and latency for zero accuracy gain
- [ ] **C.** OpenRouter rejects requests containing `"step by step"` when `temperature = 0`
- [ ] **D.** It prevents the model from reading the `system` message

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The problem is wasted tokens and latency, not forced factual failure on Paris.
- **Option B (Correct):** Both the Pre-Read and Notes warn that LLM providers bill for output tokens, so using verbose CoT on simple single-fact lookups or binary classification wastes money and time.
- **Option C (Incorrect):** OpenRouter has no restriction against combining CoT triggers with `temperature = 0`.
- **Option D (Incorrect):** CoT phrasing in the user prompt does not block the system prompt.

</details>

---

### 19. Question

When GPT-4o mini answered `45` (incorrect) to a direct multi-step apple arithmetic prompt, why did lowering `temperature` to `0.1` or `0` fail to reliably solve the problem?

- [ ] **A.** Lowering temperature only makes token sampling more deterministic; the real flaw was forcing the model to skip intermediate steps and output only the final number
- [ ] **B.** `temperature = 0` disables arithmetic operations inside transformer attention layers
- [ ] **C.** The model needed a `"helpful assistant"` system prompt rather than a direct question
- [ ] **D.** OpenRouter caches wrong answers whenever `temperature < 0.5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the Notes ("neither is the real issue"), `temperature = 0` only removes sampling randomness; without intermediate reasoning steps (CoT), the model still guesses the final number in a single leap and gets it wrong.
- **Option B (Incorrect):** Temperature affects output distribution sampling, not internal layer arithmetic capabilities.
- **Option C (Incorrect):** A generic `"helpful assistant"` persona does not decompose multi-step math.
- **Option D (Incorrect):** OpenRouter does not cache incorrect completions based on low temperature.

</details>

---

### 20. Question

How does evaluating LLM outputs differ across task types according to the Notes?

- [ ] **A.** Classification outputs can be compared directly against expected labels using accuracy, precision, recall, and F1
- [ ] **B.** Math problem outputs can be compared directly against the exact ground-truth number
- [ ] **C.** Open-ended generation tasks (like drafting an email) have no single straightforward error metric
- [ ] **D.** Open-ended email generation is evaluated using exact `prediction == expected` string equality

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The Notes explain that classification allows direct label comparison and standard metrics (accuracy, precision, recall, F1).
- **Option B (Correct):** Math problems have an exact canonical answer (e.g., `38`), so anything else is unambiguously an error.
- **Option C (Correct):** Open-ended text outputs have many valid phrasings, making straightforward automated error measurement difficult.
- **Option D (Incorrect):** Exact string equality is brittle and meaningless for open-ended prose generation.

</details>

---

### 21. Question

Which statement accurately clarifies the relationship between LLM evaluation and fine-tuning in the Notes?

- [ ] **A.** Evaluating a prompt on a test set automatically fine-tunes the LLM on the failing examples
- [ ] **B.** Evaluation and fine-tuning are separate concepts: evaluation measures prompt accuracy without modifying model weights
- [ ] **C.** Fine-tuning must be run before any zero-shot prompt can be evaluated
- [ ] **D.** Fine-tuning is another name for setting `temperature = 0` in a test loop

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Running an evaluation loop never updates model weights.
- **Option B (Correct):** The Notes explicitly remind learners that evaluation and fine-tuning are separate concepts.
- **Option C (Incorrect):** Zero-shot and few-shot prompts are evaluated directly on base/instruct models without fine-tuning.
- **Option D (Incorrect):** Temperature is a decoding parameter, unrelated to fine-tuning.

</details>

---

### 22. Question

Why is building an evaluation test set exclusively out of clear, "easy" examples considered a major trap?

- [ ] **A.** Easy examples exceed OpenRouter's token limit faster than hard examples
- [ ] **B.** A test set that cannot fail hides real edge-case weaknesses and tells you almost nothing about production reliability
- [ ] **C.** Easy examples cause the LLM to return `finish_reason: "length"`
- [ ] **D.** Easy test sets force `evaluate()` to return a `KeyError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Example difficulty has no intrinsic link to exceeding token limits.
- **Option B (Correct):** The Pre-Read emphasizes that a test set must include varied, ambiguous, borderline, or adversarial inputs—because a test set that only confirms easy cases fails to expose real failure modes.
- **Option C (Incorrect):** `finish_reason: "length"` occurs when `max_tokens` is reached, not because examples are easy.
- **Option D (Incorrect):** `KeyError` comes from missing dictionary keys, not example difficulty.

</details>

---

### 23. Question

What is the golden rule of iterative prompt refinement after diagnosing a batch of test-set failures?

- [ ] **A.** Rewrite the entire prompt from scratch and simultaneously change the model, temperature, and delimiters
- [ ] **B.** Make one targeted change for a diagnosed failure pattern, then re-run the full test set
- [ ] **C.** Delete the failing test cases from the suite so accuracy reaches 100%
- [ ] **D.** Double the temperature on every iteration until all cases pass once

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Changing multiple things at once prevents knowing which edit helped or which edit caused a regression.
- **Option B (Correct):** The Pre-Read stresses: diagnose the failure pattern, make one targeted change, and re-test everything to isolate effects and catch regressions.
- **Option C (Incorrect):** Removing failing cases hides bugs instead of fixing the prompt.
- **Option D (Incorrect):** Higher temperature adds randomness rather than fixing systematic prompt flaws.

</details>

---

### 24. Question

When re-running the full test set after making a targeted refinement from prompt `v1` to `v2`, what two checks must be performed?

- [ ] **A.** Verify whether the previously failing cases are now fixed
- [ ] **B.** Verify that previously passing cases did not break (regression check)
- [ ] **C.** Verify that the prompt now uses at least 15 few-shot examples
- [ ] **D.** Verify that `temperature` is set to `1.8` during the regression pass

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** You must confirm the targeted edit resolved the diagnosed failure pattern.
- **Option B (Correct):** Pre-Read Section E explicitly checks `regressions`—cases that passed in `v1` and failed in `v2`.
- **Option C (Incorrect):** More than 10 examples leads to diminishing returns and higher token cost.
- **Option D (Incorrect):** Evaluation runs should use low/deterministic temperature (`0`), not high creativity (`1.8`).

</details>

---

### 25. Question

For which problem is Classical Machine Learning clearly preferred over an LLM according to the Notes and lecture summary?

- [ ] **A.** Forecasting a company's quarterly revenue or predicting rain 2–3 months ahead from decades of structured historical data
- [ ] **B.** Classifying free-form customer support complaint emails into urgency tiers
- [ ] **C.** Drafting personalized support responses for user inquiries
- [ ] **D.** Extracting unstructured company and product names into JSON from customer complaints

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Notes and lecture summary specifically cite weather forecasting and company revenue forecasting on structured historical tabular data as jobs for Classical ML or specialized forecasting models, not LLMs.
- **Option B (Incorrect):** Unstructured text classification of support emails is a prime LLM use case.
- **Option C (Incorrect):** Generating natural language support replies is a core LLM strength.
- **Option D (Incorrect):** Extracting structured fields from unstructured complaint text is an ideal LLM structured-output task.

</details>

---
### 26. Question

How do the session Notes address the misconception that LLMs commit plagiarism when generating text?

- [ ] **A.** LLMs copy and paste full paragraphs verbatim from Google Search results
- [ ] **B.** Learning patterns from a wide variety of sources is not plagiarism; plagiarism detection is a separate task requiring a specifically trained model
- [ ] **C.** LLMs cannot commit plagiarism as long as `temperature` is set above `0.7`
- [ ] **D.** Role prompting prevents plagiarism by switching the model from transformer attention to decision trees

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LLMs generate continuations via next-token prediction rather than copying live search results.
- **Option B (Correct):** The Notes explain that learning the same information across many sources in different formats is not plagiarism, and detecting plagiarism is a distinct modeling problem.
- **Option C (Incorrect):** Temperature controls sampling randomness and does not define plagiarism.
- **Option D (Incorrect):** Role prompting alters tone/register and does not change the underlying transformer architecture.

</details>

---

### 27. Question

Why is requesting structured output such as JSON critical when integrating an LLM into a customer complaint tracking system?

- [ ] **A.** JSON forces the LLM to run Chain-of-Thought reasoning automatically
- [ ] **B.** Downstream application code can reliably parse extracted fields (`company`, `customer_id`, `product_name`, `urgency`) and store them in a database
- [ ] **C.** JSON responses consume zero output tokens on OpenRouter
- [ ] **D.** JSON prevents HTTP 401 authentication failures

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** JSON specifies output structure, not Chain-of-Thought reasoning.
- **Option B (Correct):** The Notes explain that applications need predictable structured formats like JSON so extracted details (company, customer ID, product name, urgency tag) can be read programmatically by ticket tracking software.
- **Option C (Incorrect):** JSON keys, braces, and values all count toward billed output tokens.
- **Option D (Incorrect):** HTTP 401 relates to API key authentication, unrelated to output format.

</details>

---

### 28. Question

If you ask an LLM `"Can you explain machine learning?"`, how does specifying the Audience (`"for a student"` vs `"for a layman"`) change the response?

- [ ] **A.** `"for a student"` assumes some coding familiarity, whereas `"for a layman"` uses simple, non-coding terms
- [ ] **B.** Both prompts produce identical word-for-word explanations because Audience is ignored
- [ ] **C.** `"for a layman"` switches the model from zero-shot to few-shot prompting
- [ ] **D.** `"for a student"` restricts the output to valid JSON only

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes contrast `"for a student"` (assumes some coding knowledge) with `"for a layman"` (requires simple terms because a layman does not code).
- **Option B (Incorrect):** Audience specification noticeably shapes vocabulary, analogies, and assumed prior knowledge.
- **Option C (Incorrect):** Specifying an audience does not add worked input-output examples.
- **Option D (Incorrect):** Audience governs reader level, whereas Output Format governs JSON constraints.

</details>

---

### 29. Question

According to the Technique Selection Matrix in the lecture summary, which task-to-technique pairings are recommended?

- [ ] **A.** Creative writing and poetry -> Zero-Shot
- [ ] **B.** Support ticket categorization -> Few-Shot
- [ ] **C.** Multi-hop logical deduction and math -> Chain-of-Thought
- [ ] **D.** Multi-class complex routing -> Zero-Shot without examples or constraints

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Zero-shot maximizes diversity and avoids locking creative writing into rigid examples.
- **Option B (Correct):** Few-shot ensures adherence to predefined ticket category names and edge-case judgment boundaries.
- **Option C (Correct):** Chain-of-thought enforces explicit step-by-step deduction before the final answer on math and multi-hop logic.
- **Option D (Incorrect):** The Technique Selection Matrix explicitly recommends Few-Shot with Balanced Examples for multi-class complex routing.

</details>

---

### 30. Question

Why does `video_summary.md` advise standardizing delimiters such as `###`, XML tags `<input>`, or markdown quotes across prompt templates?

- [ ] **A.** Consistent delimiters clearly separate instructions from dynamic user input data, preventing structural confusion
- [ ] **B.** Delimiters encrypt the user payload so OpenRouter cannot log `prompt_tokens`
- [ ] **C.** XML tags automatically convert a zero-shot prompt into a fine-tuned model
- [ ] **D.** Using `###` disables rate limiting (HTTP 429) on OpenRouter

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The lecture summary emphasizes maintaining template consistency with clear delimiters (`###`, `<input>`, markdown quotes) so the model reliably distinguishes instructions from input text.
- **Option B (Incorrect):** Delimiters are plain text formatting and do not encrypt or hide tokens from billing.
- **Option C (Incorrect):** Delimiters do not perform fine-tuning.
- **Option D (Incorrect):** Rate limits depend on API traffic quotas, not prompt delimiters.

</details>

---

### 31. Question

Which prompt instruction directly mitigates hallucination when answering questions from reference documentation?

- [ ] **A.** `"Think creatively and extrapolate any plausible details missing from the text."`
- [ ] **B.** `"If the answer is not contained in the text, state 'Information unavailable'."`
- [ ] **C.** `"Set temperature to 1.8 to explore diverse possibilities."`
- [ ] **D.** `"Respond with at least five paragraphs regardless of text length."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Encouraging extrapolation actively increases hallucination beyond source facts.
- **Option B (Correct):** `video_summary.md` Section 8 explicitly recommends grounding answers in provided text and instructing: `"If the answer is not contained in the text, state 'Information unavailable'."`
- **Option C (Incorrect):** High temperature (`1.8`) increases randomness and hallucination risk.
- **Option D (Incorrect):** Forcing excessive length pressures the model to invent filler facts.

</details>

---

### 32. Question

Which statements accurately distinguish binary classification from multi-class classification in the session Notes?

- [ ] **A.** Movie review sentiment with only `positive` and `negative` labels is binary classification (exactly two possible labels)
- [ ] **B.** Support ticket urgency with `low`, `medium`, and `high` labels is multi-class classification
- [ ] **C.** Binary classification requires at least 10 few-shot examples, whereas multi-class requires zero examples
- [ ] **D.** Negative prompting (`"Do not create new labels"`) helps stop a binary classifier from inventing a third label like `neutral`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** The Notes define binary classification as having exactly two possible labels (e.g., `positive` and `negative`).
- **Option B (Correct):** Ticket urgency has three labels (`low`, `medium`, `high`), making it a multi-class classification problem.
- **Option C (Incorrect):** Simple binary classification often succeeds with zero-shot or a couple of examples, while multi-class routing benefits from balanced few-shot examples.
- **Option D (Correct):** The Notes specifically illustrate adding `"Do not create new labels"` to keep a binary sentiment task from drifting into three classes.

</details>

---

### 33. Question

When the same question `"Why does my code throw a KeyError when I access a dictionary?"` was sent with a casual coding-buddy role versus a terse senior backend engineer role, what happened?

- [ ] **A.** Both produced accurate technical facts about missing dictionary keys and `.get()`, but differed sharply in warmth, examples, and length
- [ ] **B.** Only the senior backend engineer knew about `dict.get()`, while the casual buddy gave wrong Python syntax
- [ ] **C.** The casual buddy returned a single word `"KeyError"`, while the senior engineer wrote a beginner tutorial
- [ ] **D.** The senior engineer refused to answer because no pleasantries were allowed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As shown in the Notes and Notebook Cell 22, both roles delivered the same core facts (missing key lookup raises `KeyError`; use `.get()` or `in`), while the casual role gave a warm, beginner-friendly walkthrough and the expert role gave terse, direct guidance.
- **Option B (Incorrect):** Both responses explained `.get()` accurately.
- **Option C (Incorrect):** The length and style were the exact opposite: casual was detailed and friendly; expert was short and direct.
- **Option D (Incorrect):** Removing pleasantries makes the answer concise, not a refusal.

</details>

---

### 34. Question

Why does the Notes section advise replacing `"You are a helpful assistant"` with `"You are a financial markets analyst"` for stock market analysis?

- [ ] **A.** A specific persona anchors industry terminology, structured risk framing, and domain-appropriate depth better than a generic default
- [ ] **B.** `"You are a helpful assistant"` is deprecated and raises a 400 Bad Request error on OpenRouter
- [ ] **C.** `"financial markets analyst"` grants the LLM real-time live brokerage trade execution permissions
- [ ] **D.** Specific personas reduce `prompt_tokens` to zero

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Notes and `video_summary.md` highlight that a domain-specific role (e.g., `"financial markets analyst"` rather than generic assistant or `"trader"`) yields industry terminology, quantitative framing, and structured risk disclosures.
- **Option B (Incorrect):** `"You are a helpful assistant"` is valid syntax, just overly generic.
- **Option C (Incorrect):** A text persona does not grant external API or brokerage tool execution access.
- **Option D (Incorrect):** More descriptive system roles actually use slightly more input tokens, not zero.

</details>

---

### 35. Question

How does the data requirement of classical supervised ML compare to few-shot prompting?

- [ ] **A.** Classical ML typically requires hundreds (or more) of labeled training examples, whereas few-shot prompting works with roughly 1 to 10 (mostly 3 to 5) examples
- [ ] **B.** Few-shot prompting requires at least 500 examples per class to fit inside the context window
- [ ] **C.** Classical ML requires zero labeled examples for supervised classification
- [ ] **D.** Both require the exact same dataset size of 100 examples

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explicitly contrast classical ML needing hundreds of examples with few-shot prompting needing only a handful (roughly 1 to 10, mostly up to 5).
- **Option B (Incorrect):** Including 500 examples per class wastes context tokens and triggers diminishing returns.
- **Option C (Incorrect):** Supervised classical ML requires substantial labeled training data.
- **Option D (Incorrect):** Their sample-size regimes differ by orders of magnitude.

</details>

---

### 36. Question

```rust
Ticket: "Just a heads up, we are evaluating a couple of other vendors for next quarter, no rush on this."
```

Why is classifying this ticket as `LOW` urgency a critical business error, as illustrated by the BMW showroom analogy in the Notes?

- [ ] **A.** Because polite, unhurried language masks high churn risk—just as a customer mentioning Audi at a BMW showroom requires immediate salesperson action
- [ ] **B.** Because `"next quarter"` always means a production server outage is currently occurring
- [ ] **C.** Because any ticket mentioning time must be routed to `LOW` so support engineers are not interrupted
- [ ] **D.** Because polite customers always pay less than angry customers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes use the BMW/Audi showroom analogy to show that a calm customer evaluating competitors represents an imminent lost-account risk and demands `HIGH` priority.
- **Option B (Incorrect):** It is a commercial churn risk, not a live server outage.
- **Option C (Incorrect):** Treating it as `LOW` is the exact mistake the zero-shot model made.
- **Option D (Incorrect):** Customer politeness has nothing to do with contract value; churn risk drives the `HIGH` label.

</details>

---

### 37. Question

Why did the zero-shot urgency classifier fail on `"Just a heads up, we are evaluating a couple of other vendors for next quarter. No rush on this."`?

- [ ] **A.** The zero-shot model lacked an explicit business rule or worked precedent and anchored on relaxed surface phrasing like `"No rush on this"`
- [ ] **B.** The prompt forgot to include the `HIGH` label in the list of valid categories
- [ ] **C.** The model could not read strings longer than 50 characters
- [ ] **D.** Zero-shot prompts always output `LOW` for every input regardless of content

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without business rules or few-shot precedents, the model interpreted `"no rush"` literally and predicted `LOW` instead of recognizing competitor evaluation as `HIGH`.
- **Option B (Incorrect):** The zero-shot prompt explicitly listed `LOW, MEDIUM, or HIGH`.
- **Option C (Incorrect):** The ticket easily fits well inside the LLM context window.
- **Option D (Incorrect):** Zero-shot correctly predicted `HIGH` for the payment-blocking outage ticket in Cell 29.

</details>

---

### 38. Question

A support team fixes the vendor-evaluation failure by switching to a few-shot prompt. Which additions in the Notes and Notebook drove the jump from `80%` (`4/5`) to `100%` (`5/5`), and what improvement is still recommended?

- [ ] **A.** Adding the explicit business rule that any mention of considering a competitor or vendor switch is automatically `HIGH` regardless of tone
- [ ] **B.** Providing worked `Ticket` / `Urgency` input-output demonstrations that pin down both the label format and judgment boundary
- [ ] **C.** Adding at least one `MEDIUM` example so all three target categories (`LOW`, `MEDIUM`, `HIGH`) are balanced in the demonstrations
- [ ] **D.** Asking the model to `"think step by step"` and write a 200-word justification before outputting the label

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both the Notes and Cell 30 include the `IMPORTANT` rule about competitor/vendor switch mentions.
- **Option B (Correct):** The worked ticket-urgency pairs lock in exact formatting (`LOW`/`HIGH`) and judgment boundaries.
- **Option C (Correct):** The Notes explicitly point out under "Watch out for: missing categories" that adding a `MEDIUM` example ensures all three labels are represented.
- **Option D (Incorrect):** Adding verbose CoT to a single-label ticket classifier wastes output tokens and complicates label parsing.

</details>

---

### 39. Question

```rust
Prompt: "Classify the sentiment of this review as positive, negative, or neutral. Respond with only the label."
Review: "The battery life is decent, but the screen scratches way too easily."
```

What did GPT-4o mini output for this zero-shot smartphone review prompt in both the Notes and Notebook Cell 19?

- [ ] **A.** `POSITIVE`
- [ ] **B.** `NEGATIVE`
- [ ] **C.** `NEUTRAL`
- [ ] **D.** `MIXED`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The complaint about the screen scratching way too easily outweighs the lukewarm `"decent"` battery comment.
- **Option B (Correct):** Both the Notes (line 116) and Notebook Cell 19 show GPT-4o mini outputting `NEGATIVE`.
- **Option C (Incorrect):** While neutral was an allowed option, the model judged the overall review `NEGATIVE`.
- **Option D (Incorrect):** `MIXED` was not one of the three labels (`POSITIVE`, `NEGATIVE`, `NEUTRAL`) in Cell 19.

</details>

---

### 40. Question

```rust
Classify the urgency of this customer message as High, Medium, or Low.

Message: "My order is 3 days late and I need it for an event tomorrow."
```

According to Pre-Read Section B, what two ambiguities does this zero-shot prompt leave unresolved?

- [ ] **A.** Whether `"3 days late"` alone suffices for `High`, or whether `"event tomorrow"` time pressure + real consequence defines the `High` boundary
- [ ] **B.** Whether the output string will be exactly `"High"` versus variants like `"high"`, `"High priority"`, or `"Urgent"`
- [ ] **C.** Whether the API key should be passed in the URL query string or the request body
- [ ] **D.** Whether Python's `.format()` supports strings containing digits like `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Pre-Read Section B specifically notes that zero-shot leaves judgment boundaries ambiguous across runs and models.
- **Option B (Correct):** Without few-shot examples pinning down the output pattern, exact casing and phrasing (`"High"`, `"high"`, `"High priority"`, `"Urgent"`) are not guaranteed.
- **Option C (Incorrect):** API key placement is an OpenRouter HTTP header detail, not a zero-shot prompt ambiguity.
- **Option D (Incorrect):** `.format()` handles digits inside formatted strings normally.

</details>

---

### 41. Question

In Pre-Read Section D, `mock_llm_v1` achieved only `50.00%` (`4/8`) accuracy. Why did all four failing test cases receive the exact same wrong prediction `"Medium"`?

- [ ] **A.** `mock_llm_v1` returned `"Medium"` as its fallback default whenever none of its narrow `High` (`"refund"`, `"urgent"`, `"down"`) or `Low` (`"question"`, `"how do i"`) substrings matched
- [ ] **B.** `mock_llm_v1` hardcoded `"Medium"` for every even-indexed tuple in `test_set`
- [ ] **C.** The `evaluate()` function overwrote `"High"` and `"Low"` predictions with `"Medium"` when `passed` was `False`
- [ ] **D.** The test cases lacked ground-truth labels, forcing `mock_llm_v1` to guess `"Medium"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Pre-Read Section D, the 4 failures (`"nice work!"`, `"3 days late"`, `"clarify how the loyalty points expire"`, `"keeps freezing"`) contained none of the `v1` keywords, so execution fell through both `if` blocks to `return "Medium"`.
- **Option B (Incorrect):** Indexing had nothing to do with predictions; `mock_llm_v1` inspected substring membership.
- **Option C (Incorrect):** `evaluate()` only recorded `model_fn(m)` without altering the returned string.
- **Option D (Incorrect):** Every tuple in `test_set` had an explicit ground-truth label (`"High"`, `"Low"`, or `"Medium"`).

</details>

---

### 42. Question

How did `mock_llm_v2` in Pre-Read Section E raise accuracy from `50%` to `100%` without causing any regressions?

- [ ] **A.** Added delivery/outage urgency signals (`"late"`, `"freez"`, `"broken"`, `"crash"`, `"charged twice"`) to `high_signals`
- [ ] **B.** Added praise and clarification signals (`"clarify"`, `"great"`, `"nice work"`, `"thanks"`, `"thank you"`) to `low_signals`
- [ ] **C.** Kept all original `v1` high and low keywords intact so previously passing cases stayed passing
- [ ] **D.** Removed the `Medium` test case from `test_set` so only binary cases remained

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Broadening `high_signals` fixed the two missed `High` cases (`"3 days late"` and `"keeps freezing"`).
- **Option B (Correct):** Broadening `low_signals` fixed the two missed `Low` cases (`"nice work!"` and `"clarify"`).
- **Option C (Correct):** Preserving the existing `v1` rules ensured zero regressions (`Regressions from v1 to v2: None`).
- **Option D (Incorrect):** All 8 test cases—including the `Medium` shipping address update—remained in `test_set`.

</details>

---

### 43. Question

```rust
Review: "Oh WONDERFUL, another product that stopped working after a week. Just what I needed."
Expected: NEGATIVE
```

In Notebook Cell 31's failure-analysis exercise, what is the most accurate hypothesis if a baseline zero-shot prompt misclassifies this review?

- [ ] **A.** Sarcasm uses positive surface words (`"WONDERFUL"`, `"Just what I needed"`) to express frustration, tricking a zero-shot classifier into predicting `POSITIVE` or `MIXED`
- [ ] **B.** All-caps words like `"WONDERFUL"` always force OpenRouter to return `MIXED`
- [ ] **C.** The review contains two sentences, and zero-shot prompts only read the first sentence
- [ ] **D.** `NEGATIVE` is not a valid label in `zero_shot_template`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sarcastic praise paired with product failure (`"stopped working after a week"`) is a classic adversarial edge case where surface positive cues mislead zero-shot models.
- **Option B (Incorrect):** Capitalization alone does not force `MIXED`.
- **Option C (Incorrect):** The LLM reads the entire prompt, not just the first sentence.
- **Option D (Incorrect):** `zero_shot_template` in Cell 31 explicitly lists `POSITIVE, NEGATIVE, or MIXED`.

</details>

---

### 44. Question

In Notebook Cell 31, why are both `"Great screen, but the battery life is disappointing."` and `"It's fine, does what it says, nothing special either way."` labeled `MIXED`?

- [ ] **A.** In a 3-class taxonomy (`POSITIVE`, `NEGATIVE`, `MIXED`), both explicit pros-and-cons reviews and lukewarm/neutral `"nothing special"` reviews fall into `MIXED` rather than clear praise or failure
- [ ] **B.** Because neither review contains exclamation marks
- [ ] **C.** Because `"battery life"` is always mapped to `MIXED` regardless of sentiment
- [ ] **D.** Because `test_cases` in Cell 31 contains a syntax error where `NEUTRAL` was misspelled as `MIXED`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 31 defines only three target labels (`POSITIVE`, `NEGATIVE`, `MIXED`), so both mixed pros/cons and lukewarm non-committal reviews must map to `MIXED`—making a few-shot example for lukewarm reviews especially helpful.
- **Option B (Incorrect):** Punctuation does not determine the expected label.
- **Option C (Incorrect):** In Cell 19, a battery/screen review was labeled `NEGATIVE` when the taxonomy was `POSITIVE/NEGATIVE/NEUTRAL`.
- **Option D (Incorrect):** `MIXED` is intentionally defined in both `test_cases` and `zero_shot_template` in Cell 31.

</details>

---

### 45. Question

A startup is building a complaint-routing bot (described in the Notes under Structured Output) that reads incoming emails, tags urgency (`LOW`, `MEDIUM`, `HIGH`), and extracts `company`, `customer_id`, and `product_name` into a tracking system. Which prompt design choices are appropriate?

- [ ] **A.** Specify an explicit JSON output format listing the exact required keys
- [ ] **B.** Add negative constraints (`"Do not invent new urgency labels; use only LOW, MEDIUM, or HIGH"`)
- [ ] **C.** Include balanced few-shot examples demonstrating tricky urgency boundaries and valid JSON formatting
- [ ] **D.** Add `"Let's think step by step in five paragraphs before any JSON"` without delimiters so the JSON parser receives prose + JSON

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Defining the exact JSON schema keys ensures the ticket tracking system can parse `company`, `customer_id`, `product_name`, and `urgency` cleanly.
- **Option B (Correct):** Negative constraints prevent hallucinated urgency labels outside the allowed enum.
- **Option C (Correct):** Balanced few-shot examples lock in both the JSON syntax and domain urgency rules.
- **Option D (Incorrect):** Mixing five paragraphs of un-delimited prose before JSON breaks `json.loads()` and wastes output tokens.

</details>

---

### 46. Question

In an enterprise email filter, a developer uses `"Is this email spam?"` and runs `if response == "spam": move_to_junk()`. What happens in practice based on Notebook Cell 18?

- [ ] **A.** The condition almost always evaluates to `False` because the weak prompt returns a multi-sentence explanation (`"Yes, that email is likely spam. It contains common characteristics..."`) instead of `"spam"`
- [ ] **B.** The model automatically returns `"spam"` because `"spam"` is the last word of the question
- [ ] **C.** OpenRouter strips explanations automatically when `requests.post` is used
- [ ] **D.** The API converts `"Yes, that email is likely spam"` to lowercase `"spam"` in `response.json()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 18 and the Notes show that the weak prompt triggers a long bulleted explanation, which fails exact string matching (`== "spam"`).
- **Option B (Incorrect):** LLMs do not restrict output to one word unless explicitly instructed (as in the strong prompt).
- **Option C (Incorrect):** OpenRouter returns the model's full generated text verbatim.
- **Option D (Incorrect):** `response.json()` parses the JSON payload; it does not summarize or lowercase the assistant's content.

</details>

---

### 47. Question

```rust
A shirt costs USD 80. It's on sale for 25% off, with an additional 10% off the sale price
for loyalty members at checkout, and then 8% sales tax is added. What's the final price?
```

Why does a direct non-CoT prompt frequently output `USD 56.16` instead of the correct `USD 58.32` on this Pre-Read Section C problem?

- [ ] **A.** It takes the naive shortcut of adding the discount percentages (`25% + 10% = 35%` off -> `52.00 * 1.08 = 56.16`) instead of applying them sequentially (`60.00 -> 54.00 -> 58.32`)
- [ ] **B.** It applies `8%` tax before the discounts, which yields `56.16`
- [ ] **C.** It ignores the `10%` loyalty discount completely
- [ ] **D.** It rounds `58.32` down to `56.16` due to `temperature = 0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section C explicitly demonstrates this exact shortcut error: `80 * (1 - 0.35) * 1.08 = 56.16`, differing by `-2.16` from the sequential calculation `80 * 0.75 * 0.90 * 1.08 = 58.32`.
- **Option B (Incorrect):** Applying tax first (`80 * 1.08 * 0.75 * 0.90`) still equals `58.32` because multiplication is commutative!
- **Option C (Incorrect):** Ignoring the `10%` discount would give `60 * 1.08 = 64.80`, not `56.16`.
- **Option D (Incorrect):** `temperature = 0` does not round numbers down by `2.16`.

</details>

---

### 48. Question

```rust
Prompt A (Direct): "A store had 120 apples. They sold 35% in the morning and then 40 more in the afternoon. How many apples are left? Respond with only the final number."
Prompt B (CoT):    "A store had 120 apples. They sold 35% in the morning and then 40 more in the afternoon. How many apples are left? Think through this step by step, showing each calculation, then give your final answer on a new line starting with 'Final answer:'."
```

Comparing Notebook Cells 23 and 26, which statements are true?

- [ ] **A.** Prompt A returned `45` (incorrect) even with `temperature=0.1`
- [ ] **B.** Prompt B computed `120 * 0.35 = 42`, `120 - 42 = 78`, and `78 - 40 = 38`, ending with `Final answer: 38`
- [ ] **C.** Prompt B used `temperature=0.7` yet still arrived at the exact right answer `38` because step-by-step decomposition prevented mental shortcuts
- [ ] **D.** Prompt A failed solely because `120 * 0.35` is not an integer in Python

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 23 shows `ask_llm(direct_prompt, temperature=0.1)` literally printed `45`.
- **Option B (Correct):** Cell 26 shows the three exact steps leading to `Final answer: 38`.
- **Option C (Correct):** Cell 26 passed `temperature=0.7` (default/explicit) and succeeded because CoT structured the intermediate arithmetic.
- **Option D (Incorrect):** `120 * 0.35 = 42.0` is an exact whole number; Prompt A failed because it had to guess the final number in one token step without showing work.

</details>

---

### 49. Question

In the train speed CoT example (Notes & Notebook Cell 27: `60 km` in the first hour, then increases speed by `20 km/h` for the next `2` hours), what intermediate value must the model compute before multiplying by `2` hours?

- [ ] **A.** The new speed of `80 km/h` (`60 + 20`), yielding `160 km` for the next two hours and `220 km` total
- [ ] **B.** The average speed of `40 km/h`, yielding `140 km` total
- [ ] **C.** Dividing `60` by `20` to get `3` hours
- [ ] **D.** Multiplying `20 km/h` alone by `2` hours to get `40 km` and adding `60 km` for `100 km` total

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 27 shows the four CoT steps: `60 km` first hour -> new speed `60 + 20 = 80 km/h` -> next 2 hours `80 * 2 = 160 km` -> total `60 + 160 = 220 km`.
- **Option B (Incorrect):** Speed increased *by* `20 km/h` to `80 km/h`, not `40 km/h`.
- **Option C (Incorrect):** Dividing speed by acceleration/increment makes no physical sense here.
- **Option D (Incorrect):** `100 km` is the exact shortcut mistake (forgetting to add the base `60 km/h` to the `20 km/h` increase) that CoT helps avoid.

</details>

---

### 50. Question

A student stores `OPENROUTER_API_KEY` in Google Colab's Secrets panel (left-hand key icon), enables notebook access, and runs `api_key = os.environ.get("OPENROUTER_API_KEY")`. Every OpenRouter call returns HTTP `401`. What caused this?

- [ ] **A.** Colab Secrets are stored in `google.colab.userdata`, not `os.environ`, so `api_key` evaluated to `None` and failed authentication
- [ ] **B.** OpenRouter blocks all requests coming from Google Colab IP addresses with HTTP `401`
- [ ] **C.** `OPENROUTER_API_KEY` only works for zero-shot prompts and raises `401` on few-shot prompts
- [ ] **D.** `temperature = 0.7` triggers a `401` Unauthorized response on `gpt-4o-mini`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explicitly warn under "Watch out for: a 'request failed 401' error in Google Colab" that storing the key in Colab Secrets and reading it via `os.environ.get()` fails; you must use `from google.colab import userdata; userdata.get("OPENROUTER_API_KEY")`.
- **Option B (Incorrect):** Colab works seamlessly with OpenRouter once the key is loaded from `userdata`.
- **Option C (Incorrect):** Authentication headers are independent of prompting technique.
- **Option D (Incorrect):** Temperature does not cause HTTP 401 errors.

</details>

---
### 51. Question

A data science team must choose between an LLM and Classical Machine Learning across four business tasks. Which pairings match the guidance in the Notes and lecture summary?

- [ ] **A.** Forecasting rainfall and wind direction 3 months ahead from decades of sensor readings -> Classical ML / specialized forecasting model
- [ ] **B.** Predicting next quarter's company revenue from structured historical ledger tables -> Classical ML
- [ ] **C.** Classifying unstructured customer complaint emails and drafting support responses -> LLM
- [ ] **D.** Predicting millisecond-latency numerical credit-card risk scores on tabular features -> LLM with Chain-of-Thought

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both the Notes and `video_summary.md` explicitly state that multi-month weather forecasting from decades of historical data belongs to classical ML / specialized forecasting, not LLMs.
- **Option B (Correct):** Company revenue forecasting on structured historical numerical data is cited in the Notes as a Classical ML task.
- **Option C (Correct):** Unstructured language interpretation, complaint classification, and support response drafting are ideal LLM tasks.
- **Option D (Incorrect):** `video_summary.md` Section 9 specifies that real-time millisecond-latency tabular scoring and quantitative regression remain Classical ML strengths.

</details>

---

### 52. Question

An automated moderation pipeline classifies 500,000 incoming comments per day as `SPAM` or `NOT_SPAM`. Currently, the prompt ends with `"Explain your reasoning step by step before stating SPAM or NOT_SPAM."` What is the best engineering recommendation?

- [ ] **A.** Remove the CoT instruction and instruct `"Respond with only the label"` (adding 2–4 concise few-shot examples if edge cases need anchoring) to slash output token cost and latency
- [ ] **B.** Increase `temperature` to `1.8` so the explanations are shorter
- [ ] **C.** Add 20 few-shot examples on top of the CoT steps to make the prompt even longer
- [ ] **D.** Switch the task from an LLM to a weather-forecasting linear regression without text features

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Notes and `video_summary.md` warn against using verbose CoT for simple classification because output tokens drive billing and latency; switching to label-only output (plus concise few-shot examples if needed) directly optimizes cost.
- **Option B (Incorrect):** Raising temperature to `1.8` increases randomness and risks gibberish or verbose rambling, not shorter outputs.
- **Option C (Incorrect):** Adding 20 examples plus CoT blows up both input and output token costs with diminishing returns past 10 examples.
- **Option D (Incorrect):** Unstructured text classification of comments is an LLM task, not a numerical time-series forecast.

</details>

---

### 53. Question

A healthcare startup deploys a prototype symptom-checker using `"You are a world-class board-certified diagnostician"` in the system prompt, assuming this guarantees clinical factual accuracy. What flaw does Pre-Read Section A expose in this assumption?

- [ ] **A.** Persona framing alters tone, confidence, and terminology, but cannot inject medical knowledge the underlying model did not learn during pretraining
- [ ] **B.** System prompts are ignored whenever the model name is `"openai/gpt-4o-mini"`
- [ ] **C.** Adding `"world-class"` forces the model to output JSON instead of plain text
- [ ] **D.** Expert personas disable Chain-of-Thought reasoning

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section A warns directly against this trap: `"You are a world-class oncologist"` does not give the model new medical knowledge; it only changes how confidently and in what register it presents what it already knows (or guesses).
- **Option B (Incorrect):** `gpt-4o-mini` respects system messages (as shown in Notebook Cell 6 and Cell 22).
- **Option C (Incorrect):** Role framing does not enforce JSON formatting unless Output Format is specified.
- **Option D (Incorrect):** Personas do not disable CoT reasoning.

</details>

---

### 54. Question

Following Pre-Read Practice Exercise 5, a legal-tech engineer needs a prompt that summarizes multi-paragraph legal contracts into one consistent 3-bullet executive format. Which combination of techniques fits best?

- [ ] **A.** Role prompting (`"You are a corporate legal analyst summarizing for non-lawyer executives"`) to set audience depth and register
- [ ] **B.** Few-shot prompting (2–3 worked examples of contract -> 3-bullet summary) to lock in exact 3-bullet formatting and judgment on what to include
- [ ] **C.** Explicit Output Format & Don'ts (`"Output exactly 3 bullet points; do not add legal advice beyond the contract text"`)
- [ ] **D.** Setting `max_tokens: 15` so the contract truncates mid-sentence with `finish_reason: "length"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Role + Audience framing aligns tone and vocabulary for executives rather than producing dense legalese.
- **Option B (Correct):** Few-shot demonstrations guarantee the exact 3-bullet structure and level of detail.
- **Option C (Correct):** Explicit Output Format and negative constraints prevent stray introductory paragraphs or hallucinated advice.
- **Option D (Incorrect):** Setting `max_tokens: 15` artificially truncates responses mid-sentence, as demonstrated in Notebook Cell 12.

</details>

---

### 55. Question

A developer builds a 3-shot prompt for `HIGH` urgency tickets where every single `HIGH` example mentions the word `"down"` (`"app is down"`, `"database down"`, `"login down"`). When a production ticket arrives saying `"Payment gateway returning HTTP 500 on every checkout"`, what is the risk?

- [ ] **A.** The model may latch onto `"down"` as a spurious surface signal for `HIGH` and misclassify `"HTTP 500 on every checkout"` as `MEDIUM` or `LOW`
- [ ] **B.** The model will always classify any message containing numbers like `500` as `HIGH`
- [ ] **C.** OpenRouter will return HTTP 500 because the prompt contains `"500"`
- [ ] **D.** The prompt will exceed the 10-example threshold

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section B warns explicitly against homogeneous examples sharing a surface word (`"down"`), causing the model to rely on keyword matching instead of the underlying severity judgment.
- **Option B (Incorrect):** Digits like `500` do not inherently trigger `HIGH` urgency.
- **Option C (Incorrect):** Text inside a JSON prompt string does not trigger an HTTP 500 server error.
- **Option D (Incorrect):** Three examples are well below the 10-example upper range.

</details>

---

### 56. Question

In a movie-review binary classifier (`positive` vs `negative`), the developer omits `"Do not create new labels"` from the prompt. On a lukewarm review (`"The cinematography was nice, though the plot dragged"`), what failure described in the Notes occurs?

- [ ] **A.** The model invents an unauthorized third label like `"neutral"` (or `"mixed"`), breaking downstream binary validation
- [ ] **B.** The model refuses to respond and returns `None`
- [ ] **C.** The model switches to French translation mode
- [ ] **D.** The model appends `"positive"` and `"negative"` together into a Python list

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explain under **Don'ts** that without `"Do not create new labels"`, a binary sentiment classifier may tag ambiguous reviews as `"neutral"`, violating the two-label contract.
- **Option B (Incorrect):** The API does not return `None` simply because a review is lukewarm.
- **Option C (Incorrect):** Language does not spontaneously change without instruction.
- **Option D (Incorrect):** Standard prompts return strings, not Python list objects, unless JSON is requested.

</details>

---

### 57. Question

According to the Prompt Evaluation and Testing Framework in `video_summary.md` Section 6, which steps belong in the automated evaluation protocol?

- [ ] **A.** Curate a representative test suite including edge cases and real-world inputs
- [ ] **B.** Define canonical ground-truth expected outputs for each test case
- [ ] **C.** Execute batch runs under standardized low temperature (`temperature = 0`)
- [ ] **D.** Compute metrics such as Accuracy, Precision, Recall, and F1 Score to guide prompt refinement

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Step 1 of the Evaluation Protocol is curating representative edge cases and real-world inputs.
- **Option B (Correct):** Step 2 defines ground-truth labels for objective comparison.
- **Option C (Correct):** Step 3 runs batch inference under standardized `temperature = 0` to reduce variance.
- **Option D (Correct):** Step 4 computes classification metrics (Accuracy, Precision, Recall, F1) before iterating.

</details>

---

### 58. Question

Why does `video_summary.md` specify executing batch evaluation runs at `temperature = 0`?

- [ ] **A.** To make outputs as deterministic and reproducible as possible so score changes reflect prompt edits rather than random sampling noise
- [ ] **B.** Because `temperature = 0` makes OpenRouter API calls free of charge
- [ ] **C.** Because `temperature = 0` enables Chain-of-Thought reasoning without trigger phrases
- [ ] **D.** Because `temperature > 0` raises an HTTP 429 rate-limit error on every call

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Standardized `temperature = 0` minimizes stochastic variation between `v1` and `v2` evaluation runs, isolating the effect of the prompt change.
- **Option B (Incorrect):** Token pricing does not change with temperature.
- **Option C (Incorrect):** Temperature does not inject CoT reasoning steps.
- **Option D (Incorrect):** Higher temperatures (e.g., `0.7` or `1.8`) are valid in the API and do not directly trigger HTTP 429.

</details>

---

### 59. Question

How can developers apply role prompting as a daily engineering habit before merging code, as recommended in the Notes?

- [ ] **A.** Assign the LLM a persona such as `"You are my code reviewer"` and ask it to check against clean-code standards like SOLID principles before merging
- [ ] **B.** Run `ask_llm` with `temperature = 1.8` and `max_tokens = 15` to auto-rewrite production repositories
- [ ] **C.** Ask the LLM `"Is this code good?"` with no role or standards so it writes general praise
- [ ] **D.** Store repository source code inside `OPENROUTER_API_KEY`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes specifically recommend giving an LLM a `"You are my code reviewer"` role before merging code—highlighting SOLID principles and clean-code feedback to sharpen programming skills for production and interviews.
- **Option B (Incorrect):** `temperature = 1.8` and `max_tokens = 15` produce chaotic, truncated output.
- **Option C (Incorrect):** A weak prompt without role or criteria produces vague commentary rather than actionable review feedback.
- **Option D (Incorrect):** `OPENROUTER_API_KEY` is strictly for authentication credentials.

</details>

---

### 60. Question

In a customer urgency classifier, missing a `HIGH` churn/outage ticket (predicting `LOW` instead of `HIGH`) counts as what type of error for the `HIGH` class, and which metric directly penalizes it?

- [ ] **A.** False Negative for `HIGH`; directly lowers Recall for `HIGH`
- [ ] **B.** False Positive for `HIGH`; directly lowers Precision for `HIGH`
- [ ] **C.** True Negative for `HIGH`; improves F1 Score
- [ ] **D.** Truncation error; lowers `completion_tokens`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When the ground truth is `HIGH` and the model predicts `LOW` (as happened on the vendor-evaluation ticket in Cell 29), that is a False Negative for `HIGH`, reducing `HIGH` Recall (`TP / (TP + FN)`).
- **Option B (Incorrect):** A False Positive for `HIGH` would be predicting `HIGH` when the true label is `LOW` or `MEDIUM`.
- **Option C (Incorrect):** A missed `HIGH` ticket is an error, not a True Negative.
- **Option D (Incorrect):** The model output `"LOW"`, which is a valid label, not a `max_tokens` truncation.

</details>

---

### 61. Question

A customer support Q&A bot answers policy questions from a provided refund-policy snippet, but occasionally invents a `"90-day free return"` rule that isn't in the snippet. Which prompt adjustments from `video_summary.md` directly mitigate this hallucination?

- [ ] **A.** Anchor the prompt by explicitly supplying the reference policy text inside clear delimiters (e.g., `<context>...</context>`)
- [ ] **B.** Add a negative constraint: `"Do not extrapolate beyond the provided context."`
- [ ] **C.** Instruct the model: `"If the answer is not contained in the text, state 'Information unavailable'."`
- [ ] **D.** Raise `temperature` to `1.8` so the model invents more creative policies

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Providing bounded reference context inside consistent delimiters grounds the generation.
- **Option B (Correct):** Negative constraints against extrapolation (`video_summary.md` Section 2) curb invented facts.
- **Option C (Correct):** `video_summary.md` Section 8 explicitly recommends commanding `"If the answer is not contained in the text, state 'Information unavailable'."`
- **Option D (Incorrect):** Increasing temperature amplifies hallucination rather than preventing it.

</details>

---

### 62. Question

A team keeps adding examples to a ticket-routing prompt—from 5, to 12, to 25 examples—hoping for continuous accuracy gains. What does `video_summary.md` Section 3 warn happens beyond roughly 10 examples?

- [ ] **A.** Returns diminish sharply while prompt token costs and latency continue rising
- [ ] **B.** Accuracy always scales linearly to 100% at 25 examples
- [ ] **C.** The model stops predicting the next token and switches to fine-tuning
- [ ] **D.** OpenRouter automatically drops the system prompt after 10 examples

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The lecture summary states that 3 to 5 examples are typically ideal, and beyond 10 examples returns diminish while token cost rises.
- **Option B (Incorrect):** Accuracy plateaus rather than scaling linearly, and bloated prompts can even add distracting surface patterns.
- **Option C (Incorrect):** LLMs never fine-tune themselves during inference regardless of example count.
- **Option D (Incorrect):** OpenRouter sends the full `messages` array up to the model's context limit.

</details>

---

### 63. Question

Why does asking `"Explain how a hash table works"` without a role produce a generic textbook answer instead of production-ready collision-debugging guidance?

- [ ] **A.** Without a role or audience, the model optimizes for a generic middle-ground reader rather than assuming production engineering fluency
- [ ] **B.** Hash tables cannot be explained without few-shot JSON examples
- [ ] **C.** OpenRouter reserves technical answers exclusively for `temperature = 0`
- [ ] **D.** The prompt lacks `"Think step by step"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section A explains that an unframed prompt yields a generic textbook explanation; adding `"You are a senior backend engineer explaining to a teammate debugging a hash-collision bug in production"` shifts what the response assumes the reader already knows.
- **Option B (Incorrect):** Explanatory prose does not require few-shot JSON examples.
- **Option C (Incorrect):** Temperature does not gate technical depth.
- **Option D (Incorrect):** This is a persona/audience framing need, not a multi-step arithmetic problem requiring CoT.

</details>

---

### 64. Question

```rust
Ticket: "Loving the product so far, just curious if you support SSO login."
```

Why is this ticket labeled `LOW` urgency in both the Notes and Notebook Cell 28–30?

- [ ] **A.** It is a positive compliment paired with a non-blocking feature inquiry (SSO = single sign-on), so no workflow is broken or blocked
- [ ] **B.** Any ticket containing the acronym `SSO` is automatically classified as `LOW`
- [ ] **C.** Because it is shorter than 15 words
- [ ] **D.** Because it does not mention `"refund"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explain that `"Loving the product so far, just curious if you support SSO login"` is simply praise plus a general curiosity question about single sign-on—nothing is blocked, so urgency is `LOW`.
- **Option B (Incorrect):** An urgent `"SSO login is completely broken for all 500 employees"` ticket would be `HIGH`, not `LOW`.
- **Option C (Incorrect):** Word count does not define urgency (`"Site is down"` is 3 words and `HIGH`).
- **Option D (Incorrect):** Urgency depends on business/operational impact, not a single keyword.

</details>

---

### 65. Question

Which items are explicitly listed under "Common Mistakes to Avoid" in `video_summary.md` Section 8?

- [ ] **A.** Omitting explicit output formatting instructions
- [ ] **B.** Allowing the model to invent new categorical labels outside the predefined set
- [ ] **C.** Using verbose Chain-of-Thought for simple lookups or single-token classifications
- [ ] **D.** Standardizing delimiters such as `###` or `<input>` XML tags

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Listed explicitly in Section 8 (`Omitting explicit output formatting instructions`).
- **Option B (Correct):** Listed explicitly (`Allowing the model to invent new categorical labels outside the predefined set`).
- **Option C (Correct):** Listed explicitly (`Using verbose Chain-of-Thought for simple lookups or single-token classifications`).
- **Option D (Incorrect):** Standardizing delimiters is a *Critical Guideline* (best practice), not a mistake to avoid.

</details>

---

### 66. Question

After noticing 4 failures on an 8-case test set, an engineer simultaneously rewrites the system role, adds 6 few-shot examples, changes `temperature` from `0.7` to `0.0`, and appends CoT instructions. Accuracy moves from `50%` to `75%`. What problem does Pre-Read Section E identify with this workflow?

- [ ] **A.** You cannot isolate which change actually drove the improvement or which change may be hurting the remaining `25%`
- [ ] **B.** Python raises an `IndentationError` when four prompt variables are edited in one cell
- [ ] **C.** OpenRouter locks the prompt template after four simultaneous modifications
- [ ] **D.** Accuracy cannot be computed when more than one prompt component changes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section E warns: `"Changing several things in the prompt at once... If accuracy improves, you won't know which change actually helped; if it doesn't improve, you won't know which change to revert — one change, one re-test, every time."`
- **Option B (Incorrect):** Editing strings does not cause `IndentationError` unless Python whitespace syntax is broken.
- **Option C (Incorrect):** OpenRouter has no prompt-locking mechanism.
- **Option D (Incorrect):** Accuracy can still be computed, just not cleanly attributed to a single cause.

</details>

---

### 67. Question

```rust
Ticket: "Getting occasional timeout errors during our busiest hour, happening a few times a day."
```

In Notebook Cell 28–30, why is this ticket assigned an expected urgency of `MEDIUM` rather than `HIGH` or `LOW`?

- [ ] **A.** It represents a recurring degraded performance issue during peak load rather than a total team blockage (`HIGH`) or minor curiosity/slowness (`LOW`)
- [ ] **B.** Because `"timeout"` is always defined as `LOW` unless `"payment"` appears
- [ ] **C.** Because it was the 5th item in `test_cases` and the 5th item is always `MEDIUM`
- [ ] **D.** Because `zero_shot_template` failed on it and turned it into `MEDIUM`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 28 sets `expected="MEDIUM"` for intermittent peak-hour timeouts (more severe than minor dashboard slowness or SSO curiosity, less severe than total payment blockage or churn risk).
- **Option B (Incorrect):** Timeouts blocking all checkouts could be `HIGH`; occasional peak timeouts are `MEDIUM`.
- **Option C (Incorrect):** List position does not dictate label meaning.
- **Option D (Incorrect):** In Cell 29, `zero_shot_template` actually *passed* this case (`[PASS] expected=MEDIUM got=MEDIUM`).

</details>

---

### 68. Question

In the `evaluate(model_fn, test_set)` harness from Pre-Read Section D, what makes a test set genuinely diagnostic rather than misleading?

- [ ] **A.** Including diverse, representative, borderline, and edge-case inputs alongside clear baselines
- [ ] **B.** Ensuring every test case has a known canonical expected label
- [ ] **C.** Auditing all failing predictions explicitly (`if not passed: print(...)`) to spot systematic error patterns
- [ ] **D.** Including only 1 obvious happy-path outage ticket so the score stays at `100%`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Section D highlights deliberately including varied, edge-case-y examples so failures are surfaced early.
- **Option B (Correct):** Each `(message, expected)` tuple requires a known expected label to compute pass/fail objectively.
- **Option C (Correct):** Printing failure cases reveals shared patterns (e.g., all 4 failures falling back to `"Medium"`).
- **Option D (Incorrect):** Testing only 1 lucky/easy example creates false confidence.

</details>

---

### 69. Question

Before running a 100-case prompt evaluation loop against OpenRouter, what quick sanity check do the Notes recommend?

- [ ] **A.** Send a single simple test prompt like `"Hello, how are you today?"` to confirm the API key is valid and avoid wasting time debugging 100 failed loop calls
- [ ] **B.** Print the entire `OPENROUTER_API_KEY` string to the Colab cell output for inspection
- [ ] **C.** Run `requests.post` with `bad_headers` to intentionally trigger a 401 first
- [ ] **D.** Set `max_tokens = 1` on every sanity check

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explicitly advise: `"Before running real prompts, send a quick sanity check like 'Hello, how are you today?' to confirm the key works."`
- **Option B (Incorrect):** Notebook Cell 0 warns `# never print the full key`, slicing only `OPENROUTER_API_KEY[:8] + "..."`.
- **Option C (Incorrect):** `bad_headers` in Cell 14 was only a demonstration of what a 401 looks like, not a sanity check workflow.
- **Option D (Incorrect):** Setting `max_tokens = 1` truncates normal replies unnecessarily.

</details>

---

### 70. Question

Why does `video_summary.md` advise using `Few-Shot with Balanced Examples` specifically for `"Multi-Class Complex Routing"`?

- [ ] **A.** Ambiguous multi-category routing requires concrete anchor examples across every class so the model neither confuses boundaries nor biases toward an over-represented class
- [ ] **B.** Multi-class routing is forbidden in zero-shot mode by the OpenRouter API
- [ ] **C.** Balanced few-shot examples eliminate the need to define the task instruction
- [ ] **D.** Balanced examples guarantee `0` input tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section 3 and Section 7 of `video_summary.md` explain that balanced demonstrations across all categories anchor ambiguous boundaries and prevent frequency bias.
- **Option B (Incorrect):** Zero-shot works syntactically on multi-class tasks (as in Cell 29), just less accurately on edge cases.
- **Option C (Incorrect):** Task instructions remain essential alongside examples.
- **Option D (Incorrect):** Few-shot examples increase input tokens rather than reducing them to zero.

</details>

---

### 71. Question

```python
try:
    from google.colab import userdata
    OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
except Exception:
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found...")

print("Key loaded:", OPENROUTER_API_KEY[:8] + "...")
```

What is the exact behavior of Notebook Cell 0 when executed on a local Jupyter machine (outside Google Colab) where `OPENROUTER_API_KEY` is set in the OS environment as `"sk-or-v1-abcdef123456"`?

- [ ] **A.** Importing `google.colab` raises an exception caught by `except Exception`, falls back to `os.environ.get(...)`, and prints `Key loaded: sk-or-v1...`
- [ ] **B.** It immediately crashes with `ModuleNotFoundError: No module named 'google'`
- [ ] **C.** It raises `ValueError("OPENROUTER_API_KEY not found...")` even though the environment variable is set
- [ ] **D.** It prints the entire key `"sk-or-v1-abcdef123456..."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The `try/except Exception` block catches the `ModuleNotFoundError` for `google.colab`, reads the key via `os.environ.get("OPENROUTER_API_KEY")`, passes the truthiness check, and prints the first 8 characters (`sk-or-v1`) followed by `...`.
- **Option B (Incorrect):** The `except Exception:` clause handles the import failure gracefully.
- **Option C (Incorrect):** Because `os.environ.get` returns the non-empty string, `not OPENROUTER_API_KEY` is `False`.
- **Option D (Incorrect):** `[:8]` slices strictly the first 8 characters so the secret is never exposed in full.

</details>

---

### 72. Question

```python
url = "https://openrouter.ai/api/v1/chat/completions"
headers = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json",
}
payload = {
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Say hello in exactly five words."}],
    "temperature": 1.8,
}
```

Which statements accurately describe the OpenRouter request in Notebook Cells 1–4?

- [ ] **A.** It sends an HTTP `POST` request with JSON body to `https://openrouter.ai/api/v1/chat/completions`
- [ ] **B.** The `Authorization` header uses the `Bearer <key>` scheme
- [ ] **C.** In Cell 4's recorded output, `data["choices"][0]["message"]["content"]` was `'Hello! How are you today?'` (5 words)
- [ ] **D.** `temperature: 1.8` forces deterministic, zero-variance output

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 4 executes `requests.post(url, headers=headers, json=payload)`.
- **Option B (Correct):** Cell 2 sets `"Authorization": f"Bearer {OPENROUTER_API_KEY}"`.
- **Option C (Correct):** Cell 4 and Cell 5 show `reply_text` is `'Hello! How are you today?'`.
- **Option D (Incorrect):** `temperature = 1.8` is very high randomness; `temperature = 0` is near-deterministic.

</details>

---

### 73. Question

```python
response = requests.post(url, headers=headers, json={
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Name one moon of Jupiter."}],
})
data = response.json()
```

Based on Notebook Cell 11's recorded JSON output, which keys exist in the returned OpenRouter `data` dictionary?

- [ ] **A.** `"choices"` — a list containing dictionaries with `"finish_reason"` and `"message"` (`{"role": "assistant", "content": "One moon of Jupiter is Europa."}`)
- [ ] **B.** `"usage"` — a dictionary containing `"prompt_tokens"`, `"completion_tokens"`, `"total_tokens"`, and `"cost"`
- [ ] **C.** `"model"` — set to `"openai/gpt-4o-mini"`
- [ ] **D.** `"reply_text"` — a top-level string directly holding `"One moon of Jupiter is Europa."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 11's JSON output shows `"choices": [{"index": 0, ..., "finish_reason": "stop", "message": {"role": "assistant", "content": "One moon of Jupiter is Europa.", ...}}]`.
- **Option B (Correct):** `"usage"` includes `"prompt_tokens": 13`, `"completion_tokens": 7`, `"total_tokens": 20`, and `"cost": 6.15e-06`.
- **Option C (Correct):** `"model": "openai/gpt-4o-mini"` is present at the top level.
- **Option D (Incorrect):** `"reply_text"` is only a Python variable name created in Cell 5 (`reply_text = data["choices"][0]["message"]["content"]`), not an API JSON key.

</details>

---

### 74. Question

```python
# Cell 6
payload = {
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "system", "content": "You are a concise assistant. Always answer in one short sentence."},
        {"role": "user", "content": "What causes seasons on Earth?"}
    ],
    "temperature": 0.3,
}
# Cell 7
payload = {
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "system", "content": "You are a concise assistant. Always answer in one short sentence."},
        {"role": "user", "content": " explain the previous response?"}
    ],
    "temperature": 0.3,
}
```

Why did Cell 7 output `"I provide brief and direct answers to your questions."` instead of elaborating on Earth's axial tilt and orbit from Cell 6?

- [ ] **A.** LLM chat APIs are stateless; Cell 7 overwrote `payload` without including Cell 6's user question or assistant reply in `messages`
- [ ] **B.** Setting `temperature: 0.3` clears the model's conversation memory
- [ ] **C.** The leading space in `" explain the previous response?"` disables multi-turn history
- [ ] **D.** OpenRouter deletes prior turns whenever the system prompt mentions `"concise"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cells 6–8 demonstrate statelessness: because Cell 7 did not append the Cell 6 turn to `messages`, the model had no idea what `"the previous response"` referred to and simply described its system prompt behavior.
- **Option B (Incorrect):** Temperature does not control conversation history; the `messages` list does.
- **Option C (Incorrect):** Whitespace has no effect on statelessness.
- **Option D (Incorrect):** OpenRouter does not store server-side session state automatically regardless of system prompt text.

</details>

---

### 75. Question

```python
messages = [
    {"role": "system", "content": "You are a helpful trivia assistant."},
    {"role": "user", "content": "What is the tallest mountain on Earth?"},
]
response = requests.post(url, headers=headers, json={"model": "openai/gpt-4o-mini", "messages": messages})
first_reply = response.json()["choices"][0]["message"]["content"]

messages.append({"role": "assistant", "content": first_reply})
messages.append({"role": "user", "content": "How tall is it, in meters?"})

response = requests.post(url, headers=headers, json={"model": "openai/gpt-4o-mini", "messages": messages})
second_reply = response.json()["choices"][0]["message"]["content"]
```

In Notebook Cell 9, how does Turn 2 correctly answer `"Mount Everest is 8,848.86 meters tall."` to the ambiguous pronoun `"it"`?

- [ ] **A.** Because `messages` was updated to contain 4 dictionaries (`system`, `user` Turn 1, `assistant` Turn 1 reply, and `user` Turn 2) sent together in the second `POST` request
- [ ] **B.** Because OpenRouter automatically tracks `messages` by IP address across separate `requests.post` calls
- [ ] **C.** Because `first_reply` is stored inside the HTTP `headers` dictionary
- [ ] **D.** Because `"trivia assistant"` models hardcode `"it"` to mean Mount Everest

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Multi-turn context works by manually appending `{"role": "assistant", "content": first_reply}` and the follow-up `user` message to `messages`, then resending the full 4-message conversation history.
- **Option B (Incorrect):** OpenRouter is stateless across requests; the client must resend conversation history.
- **Option C (Incorrect):** `headers` holds only `Authorization` and `Content-Type`.
- **Option D (Incorrect):** The model resolves `"it"` solely from the prior turn included in `messages`.

</details>

---
### 76. Question

```python
# Notebook Cell 10
messages = [
    {"role": "system", "content": "You are a helpful trivia assistant."},
    {"role": "user", "content": "What is the tallest mountain on Earth?"},
]
messages.append({"role": "assistant", "content": first_reply})
messages.append({"role": "user", "content": "How tall is it, in meters?"})

response = requests.post(url, headers=headers, json={"model": "openai/gpt-4o-mini", "messages": messages})
first_reply = response.json()["choices"][0]["message"]["content"]
print("Turn 1:", first_reply)

response = requests.post(url, headers=headers, json={"model": "openai/gpt-4o-mini", "messages": messages})
second_reply = response.json()["choices"][0]["message"]["content"]
print("Turn 2:", second_reply)
```

Why did both `Turn 1:` and `Turn 2:` print `"Mount Everest is 8,848.86 meters tall."` in Cell 10, and what would happen if Cell 10 were run in a fresh Python kernel without running Cell 9 first?

- [ ] **A.** Both requests sent the exact same 4-message history containing `"How tall is it, in meters?"` at the end; in a fresh kernel, referencing `first_reply` before assignment raises `NameError`
- [ ] **B.** OpenRouter cached Turn 1's response; in a fresh kernel, `first_reply` defaults to `None`
- [ ] **C.** `messages.append` overwrites `"What is the tallest mountain on Earth?"` with `"How tall is it, in meters?"`
- [ ] **D.** The second `requests.post` automatically clears `messages` to length 2

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 10 relied on `first_reply` already existing in memory from Cell 9, appended both the previous assistant turn and `"How tall is it, in meters?"` before the first `requests.post`, and then sent that identical 4-message list twice. In a fresh kernel, `first_reply` is undefined at line 5, causing `NameError`.
- **Option B (Incorrect):** Python raises `NameError` for undefined variables rather than defaulting them to `None`.
- **Option C (Incorrect):** `.append()` adds elements to the end of `messages` without overwriting earlier elements.
- **Option D (Incorrect):** `requests.post` never mutates the caller's Python `messages` list.

</details>

---

### 77. Question

```python
payload = {
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Explain photosynthesis in detail."}],
    "max_tokens": 15,
}
response = requests.post(url, headers=headers, json=payload)
data = response.json()
print("finish_reason:", data["choices"][0]["finish_reason"])
print("content:", data["choices"][0]["message"]["content"])
```

What does Notebook Cell 12 demonstrate about `max_tokens: 15`?

- [ ] **A.** `finish_reason` becomes `"length"` instead of `"stop"`, signaling the reply was truncated at the token cap
- [ ] **B.** `content` cuts off mid-sentence (`"Photosynthesis is a biochemical process through which green plants, algae, and some"`)
- [ ] **C.** `max_tokens` limits generated completion tokens, not input prompt tokens
- [ ] **D.** OpenRouter throws an HTTP 400 error whenever `finish_reason` is `"length"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 12 explicitly prints `finish_reason: length`, which indicates truncation due to `max_tokens`.
- **Option B (Correct):** The output ends abruptly after `"and some"` at 15 completion tokens.
- **Option C (Correct):** As verified in Cell 16 (`prompt_tokens: 13`, `completion_tokens: 15`), `max_tokens` caps only `completion_tokens`.
- **Option D (Incorrect):** Truncation still returns HTTP 200 with `finish_reason: "length"`.

</details>

---

### 78. Question

```python
def extract_reply(response_json):
    """Safely extract the assistant's reply text from an OpenRouter response."""
    choices = response_json.get("choices")
    if not choices:
        return None
    return choices[0].get("message", {}).get("content")
```

What does `extract_reply(response_json)` in Notebook Cell 13 return when passed an OpenRouter error payload `{'error': {'message': 'Missing Authentication header', 'code': 401}}`?

- [ ] **A.** `None`
- [ ] **B.** `KeyError: 'choices'`
- [ ] **C.** `""` (empty string)
- [ ] **D.** `'Missing Authentication header'`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `response_json.get("choices")` returns `None` when `"choices"` is absent; `if not choices:` triggers and returns `None` safely without raising `KeyError`.
- **Option B (Incorrect):** Using `.get("choices")` prevents `KeyError`.
- **Option C (Incorrect):** It returns `None`, not `""`.
- **Option D (Incorrect):** The function does not inspect the `"error"` dictionary.

</details>

---

### 79. Question

```python
bad_headers = {
    "Authorization": "Bearer sk-this-is-not-a-real-key",
    "Content-Type": "application/json",
}
response = requests.post(url, headers=bad_headers, json={
    "model": "openai/gpt-4o-mini",
    "messages": [{"role": "user", "content": "Hello"}],
})
print("Status code:", response.status_code)
print(response.json())
```

What exact status code and error structure did Notebook Cell 14 print?

- [ ] **A.** Status code `401` and `{'error': {'message': 'Missing Authentication header', 'code': 401}}`
- [ ] **B.** Status code `429` and `{'error': {'message': 'Rate limit exceeded', 'code': 429}}`
- [ ] **C.** Status code `200` with `choices` equal to `[]`
- [ ] **D.** Status code `500` with an empty response body

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 14's recorded output shows `Status code: 401` and `{'error': {'message': 'Missing Authentication header', 'code': 401}}`.
- **Option B (Incorrect):** `429` indicates rate limiting, whereas an invalid key triggers `401`.
- **Option C (Incorrect):** Invalid authentication does not return HTTP `200`.
- **Option D (Incorrect):** OpenRouter returns a structured JSON `401` error payload, not HTTP `500`.

</details>

---

### 80. Question

```python
def call_with_retry(payload, max_retries=3):
    for attempt in range(max_retries):
        response = requests.post(url, headers=headers, json=payload)

        if response.status_code == 200:
            return response.json()

        if response.status_code == 429:
            wait_seconds = 2 ** attempt
            print(f"Rate limited. Waiting {wait_seconds}s before retry {attempt + 1}/{max_retries}...")
            time.sleep(wait_seconds)
            continue

        print(f"Request failed with status {response.status_code}: {response.text}")
        return None

    print("Max retries exceeded.")
    return None
```

Which statements accurately describe `call_with_retry` in Notebook Cell 15?

- [ ] **A.** On HTTP `200`, it returns `response.json()` immediately
- [ ] **B.** On HTTP `429`, it applies exponential backoff (`1s`, `2s`, `4s` for `attempt = 0, 1, 2`) before continuing the loop
- [ ] **C.** On any other non-200 status code (such as `401` or `500`), it logs the error and returns `None` immediately without retrying
- [ ] **D.** It retries HTTP `401` errors up to 3 times using exponential backoff

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `if response.status_code == 200: return response.json()`.
- **Option B (Correct):** `2 ** attempt` yields `2**0 = 1`, `2**1 = 2`, `2**2 = 4` seconds across attempts `0, 1, 2`.
- **Option C (Correct):** Any status other than `200` or `429` falls through to `print(...)` and `return None` (`# Any other error: don't blindly retry, surface it`).
- **Option D (Incorrect):** Only `429` triggers retries; `401` returns `None` on the very first attempt.

</details>

---

### 81. Question

In Notebook Cell 16, calling `call_with_retry(payload)` immediately after Cell 15 used the `payload` variable last assigned in Cell 12. Which field in Cell 16's output confirms this?

- [ ] **A.** `'finish_reason': 'length'` and `'completion_tokens': 15` (from Cell 12's `"max_tokens": 15` photosynthesis payload)
- [ ] **B.** `'content': 'Hello! How are you today?'` (from Cell 2)
- [ ] **C.** `'content': 'Mount Everest is 8,848.86 meters tall.'` (from Cell 10)
- [ ] **D.** `'status_code': 401` (from Cell 14)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 14 passed an inline dict to `requests.post` without overwriting `payload`, so `payload` still held Cell 12's photosynthesis request with `"max_tokens": 15`, producing `'finish_reason': 'length'` and `'completion_tokens': 15`.
- **Option B (Incorrect):** Cell 2's `payload` was overwritten by Cells 6, 7, 8, and 12.
- **Option C (Incorrect):** Cells 9–10 used `messages` and an inline dict, not `payload`.
- **Option D (Incorrect):** Cell 14 used `bad_headers` and an inline dict, leaving `headers` and `payload` untouched.

</details>

---

### 82. Question

```python
def ask_llm(user_message, system_message=None, model="openai/gpt-4o-mini", temperature=0.7):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }

    messages = []
    if system_message:
        messages.append({"role": "system", "content": system_message})
    messages.append({"role": "user", "content": user_message})
    ...
```

What are the default values of `system_message`, `model`, and `temperature` in Notebook Cell 17's `ask_llm` helper?

- [ ] **A.** `system_message=None`, `model="openai/gpt-4o-mini"`, `temperature=0.7`
- [ ] **B.** `system_message="You are a helpful assistant."`, `model="gpt-4"`, `temperature=0.0`
- [ ] **C.** `system_message=""`, `model="openai/gpt-4o-mini"`, `temperature=1.0`
- [ ] **D.** `system_message=None`, `model="openai/gpt-4o"`, `temperature=0.3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 17's exact signature is `def ask_llm(user_message, system_message=None, model="openai/gpt-4o-mini", temperature=0.7):`.
- **Option B (Incorrect):** `system_message` defaults to `None` (no default persona string), `model` is `"openai/gpt-4o-mini"`, and `temperature` is `0.7`.
- **Option C (Incorrect):** `system_message` is `None` and `temperature` is `0.7`.
- **Option D (Incorrect):** `model` includes `-mini` and `temperature` is `0.7`.

</details>

---

### 83. Question

```python
    if response.status_code == 200:
        data = response.json()
        return data["choices"][0]["message"]["content"]
    elif response.status_code == 429:
        print("Rate limited, retrying once after 2s...")
        time.sleep(2)
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"]
        print(f"Retry also failed: {response.status_code}")
        return None
    else:
        print(f"Request failed: {response.status_code} - {response.text}")
        return None
```

Which statements accurately describe `ask_llm` in Notebook Cell 17?

- [ ] **A.** When `system_message` is `None`, `messages` has length `1` (`[{"role": "user", ...}]`)
- [ ] **B.** When `system_message` is a non-empty string, `messages` has length `2` (`system` followed by `user`)
- [ ] **C.** On HTTP `429`, it sleeps `2` seconds and retries at most once (unlike `call_with_retry` which loops `max_retries` times)
- [ ] **D.** It returns the raw `requests.Response` object rather than the text string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Because `if system_message:` is `False` when `None`, only the `user` dict is appended.
- **Option B (Correct):** When `system_message` is truthy, both `system` and `user` dicts are appended in order.
- **Option C (Correct):** The `elif response.status_code == 429:` branch sleeps `2` seconds and performs one single retry.
- **Option D (Incorrect):** On success (`200`), it returns `data["choices"][0]["message"]["content"]`, a string.

</details>

---

### 84. Question

```python
weak_prompt = "Is this email spam? 'Congratulations! You've won a $1000 gift card, click here now!!!'"
strong_prompt = """You are a spam-detection assistant for an email client.
Classify the following email as SPAM or NOT_SPAM. Respond with only the label.

Email: "Congratulations! You've won a $1000 gift card, click here now!!!"

Label:"""
```

In Notebook Cell 18, what outputs were printed by `ask_llm(weak_prompt)` versus `ask_llm(strong_prompt)`?

- [ ] **A.** `weak_prompt` produced a multi-point explanation (`1. Unsolicited Offer`, `2. Urgency`, `3. Generic Greeting`, `4. Too Good to Be True`); `strong_prompt` produced `SPAM`
- [ ] **B.** Both prompts produced `SPAM`
- [ ] **C.** `weak_prompt` returned `None`; `strong_prompt` returned `{"label": "SPAM"}`
- [ ] **D.** `strong_prompt` returned `spam` in lowercase without underscores

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 18's output shows `weak_prompt` generated a 4-item numbered list explaining spam characteristics, whereas `strong_prompt` returned strictly `SPAM`.
- **Option B (Incorrect):** `weak_prompt` was verbose, not a single token.
- **Option C (Incorrect):** `strong_prompt` returned plain text `SPAM`, not JSON.
- **Option D (Incorrect):** `strong_prompt` instructed `SPAM or NOT_SPAM` in uppercase and returned `SPAM`.

</details>

---

### 85. Question

```python
zero_shot_prompt = """Classify the sentiment of this review as POSITIVE, NEGATIVE, or NEUTRAL.
Respond with only the label.

Review: "The battery life is decent but the screen scratches way too easily."

Label:"""
print(ask_llm(zero_shot_prompt))
```

Notice there is no `system_message` passed in Cell 19. How is `zero_shot_prompt` sent to OpenRouter?

- [ ] **A.** Inside `messages` as a single `{"role": "user", "content": zero_shot_prompt}` entry with `temperature=0.7` and `model="openai/gpt-4o-mini"`
- [ ] **B.** Inside `messages` as `{"role": "system", "content": zero_shot_prompt}`
- [ ] **C.** As a `GET` query parameter `?prompt=...`
- [ ] **D.** With `temperature=0.0` because `zero_shot` disables temperature

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Calling `ask_llm(zero_shot_prompt)` uses default arguments `system_message=None`, `model="openai/gpt-4o-mini"`, and `temperature=0.7`, creating a 1-element `messages` list with `"role": "user"`.
- **Option B (Incorrect):** The first positional argument of `ask_llm` is `user_message`, not `system_message`.
- **Option C (Incorrect):** `ask_llm` always uses `requests.post` with JSON `payload`.
- **Option D (Incorrect):** `temperature` stays at its default `0.7`.

</details>

---

### 86. Question

In Notebook Cells 20 and 21, both cells test the same ticket (`"Just a heads up, we're evaluating a couple of other vendors for next quarter. No rush on this, take your time."`) via `ask_llm(...)`. What exact change in Cell 21 flipped the output from `LOW` to `HIGH`?

- [ ] **A.** Adding the `IMPORTANT:` competitor/vendor-switch rule plus 3 worked `Ticket` / `Urgency` few-shot examples inside the user prompt string
- [ ] **B.** Passing `system_message="You are a BMW salesperson"` to `ask_llm`
- [ ] **C.** Changing `model` from `"openai/gpt-4o-mini"` to `"openai/gpt-4o"`
- [ ] **D.** Lowering `temperature` from `0.7` to `0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 21 kept the exact same `ask_llm(...)` default arguments (`system_message=None`, `gpt-4o-mini`, `temperature=0.7`) and modified only the prompt string (`few_shot`) with the competitor rule and 3 worked demonstrations.
- **Option B (Incorrect):** The BMW salesperson is an analogy in the Notes; Cell 21 did not pass `system_message`.
- **Option C (Incorrect):** Both Cell 20 and Cell 21 used the default `model="openai/gpt-4o-mini"`.
- **Option D (Incorrect):** Neither Cell 20 nor Cell 21 overrode `temperature=0.7`.

</details>

---

### 87. Question

```python
question = "Why does my code throw a KeyError when I access a dictionary?"
casual_role = "You are a friendly, encouraging coding buddy explaining things to a total beginner."
expert_role = "You are a terse senior backend engineer doing a rapid-fire code review. No pleasantries."

casual_reply = ask_llm(question, system_message=casual_role)
expert_reply = ask_llm(question, system_message=expert_role)
```

Which statements about Notebook Cell 22 are true?

- [ ] **A.** Both calls send the identical `question` string as the `"user"` message while varying only the `"system"` message
- [ ] **B.** Both calls build a 2-element `messages` list (`system` then `user`)
- [ ] **C.** The `casual_reply` output in the notebook walked through a dictionary example (`my_dict`), `in`, `.get()`, and `try-except` before getting long
- [ ] **D.** Passing `system_message` automatically sets `temperature=0.1` inside `ask_llm`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `question` is unchanged across both calls; only `system_message` differs.
- **Option B (Correct):** Because `system_message` is non-empty in both calls, `ask_llm` creates `[system_msg, user_msg]`.
- **Option C (Correct):** Cell 22's recorded output shows `Casual role:` explaining dictionaries (`my_dict`), `in`, `.get()`, and `try-except`.
- **Option D (Incorrect):** `temperature` remains at its default `0.7`.

</details>

---

### 88. Question

In Notebook Cells 23–25, why did the author write `120*0.35` (Cell 24) and `120-42-40` (Cell 25) right after `ask_llm(direct_prompt, temperature=0.1)` printed `45`?

- [ ] **A.** To verify in Python that the true answer is `38` (`42.0` sold in morning, `38` left), proving `45` from the direct LLM call was a math error
- [ ] **B.** Because `ask_llm` requires two arithmetic cells to clear `temperature=0.1`
- [ ] **C.** To show that Python evaluates `120 - 42 - 40` as `45`
- [ ] **D.** To calculate the token cost of Cell 23

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 23 outputted `45` even at `temperature=0.1`; Cells 24–25 explicitly checked the arithmetic in Python (`120 * 0.35 = 42.0`, `120 - 42 - 40 = 38`), motivating CoT in Cell 26.
- **Option B (Incorrect):** Python arithmetic cells do not affect `ask_llm` state.
- **Option C (Incorrect):** Cell 25 printed `38`, not `45`.
- **Option D (Incorrect):** `120`, `0.35`, `42`, and `40` are apple quantities from the word problem, not token prices.

</details>

---

### 89. Question

```python
cot_prompt = """A store had 120 apples. They sold 35% in the morning and then 40 more in the afternoon.
How many apples are left?

Think through this step by step, showing each calculation, then give your final answer
on a new line starting with "Final answer:"."""

print(ask_llm(cot_prompt, temperature=0.7))
```

Why does Notebook Cell 26 end the prompt with `then give your final answer on a new line starting with "Final answer:".`?

- [ ] **A.** It allows the model to show intermediate CoT steps while giving downstream code a reliable marker (`"Final answer:"`) to parse out `38`
- [ ] **B.** It forces the model to skip all intermediate calculations and print only `"Final answer: 38"`
- [ ] **C.** OpenRouter requires `"Final answer:"` whenever `temperature=0.7`
- [ ] **D.** It cuts `completion_tokens` down to `2` tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Adding a clean prefix marker (`Final answer:`) on a new line preserves step-by-step CoT accuracy while making final-answer extraction straightforward for scripts or graders.
- **Option B (Incorrect):** Cell 26's output included all three numbered calculation steps before ending with `Final answer: 38`.
- **Option C (Incorrect):** OpenRouter has no special `"Final answer:"` requirement.
- **Option D (Incorrect):** CoT still produces a lengthy step-by-step response (hundreds of tokens), not `2` tokens.

</details>

---

### 90. Question

```python
simple_cot_prompt = """A train travels 60 km in the first hour and then increases its speed
by 20 km/h for the next 2 hours. What is the total distance traveled?

Let's think step by step."""
print(ask_llm(simple_cot_prompt))
```

In Notebook Cell 27, what speed and segment distances did the model output in its CoT reasoning?

- [ ] **A.** `60 km` in hour 1, new speed `80 km/h`, `160 km` in the next 2 hours, total `220 km`
- [ ] **B.** `60 km` in hour 1, new speed `20 km/h`, `40 km` in the next 2 hours, total `100 km`
- [ ] **C.** `80 km` in hour 1, `120 km` in the next 2 hours, total `200 km`
- [ ] **D.** `60 km` in hour 1, `80 km` in the next 2 hours, total `140 km`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 27's recorded output computes `60 km/h + 20 km/h = 80 km/h`, `80 km/h * 2 hours = 160 km`, and `60 km + 160 km = 220 km`.
- **Option B (Incorrect):** Confuses `"increases by 20 km/h"` with `"drops to 20 km/h"`.
- **Option C (Incorrect):** Hour 1 distance was `60 km`, not `80 km`.
- **Option D (Incorrect):** Forgets to multiply `80 km/h` by `2` hours.

</details>

---

### 91. Question

```python
def classify_urgency(ticket_text, prompt_template):
    full_prompt = prompt_template.format(ticket=ticket_text)
    return ask_llm(full_prompt).strip()
```

Which statements accurately describe `classify_urgency` in Notebook Cell 28?

- [ ] **A.** `prompt_template.format(ticket=ticket_text)` substitutes `{ticket}` in the template string with `ticket_text`
- [ ] **B.** `.strip()` removes any leading or trailing whitespace/newlines around the LLM's returned label before exact equality checking (`result == case["expected"]`)
- [ ] **C.** `classify_urgency` sends `full_prompt` as a user message using `ask_llm`'s default `temperature=0.7` and `system_message=None`
- [ ] **D.** `.strip()` converts `"HIGH"` to lowercase `"high"` so it matches `case["expected"]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.format(ticket=ticket_text)` fills the `{ticket}` placeholder defined in `zero_shot_template` and `few_shot_template`.
- **Option B (Correct):** `.strip()` cleans surrounding whitespace/newlines so `"HIGH\n"` equals `"HIGH"`.
- **Option C (Correct):** `ask_llm(full_prompt)` receives only the positional `user_message` argument, keeping defaults `system_message=None`, `model="openai/gpt-4o-mini"`, `temperature=0.7`.
- **Option D (Incorrect):** `.strip()` does not change letter casing (`.lower()` does); Cell 28's `expected` values are uppercase (`"LOW"`, `"HIGH"`, `"MEDIUM"`).

</details>

---

### 92. Question

```python
correct = 0
for case in test_cases:
    result = classify_urgency(case["ticket"], zero_shot_template)
    is_correct = result == case["expected"]
    correct += is_correct
    status = "PASS" if is_correct else "FAIL"
    print(f"[{status}] expected={case['expected']:>6} got={result:>6} | {case['ticket'][:50]}...")

print(f"\nScore: {correct}/{len(test_cases)}")
```

In Notebook Cell 29, which item in `test_cases` printed `[FAIL]` and what was the exact printed score?

- [ ] **A.** `test_cases[3]` (`"Just a heads up, we're evaluating a couple of other vendors..."`, expected `HIGH`, got `LOW`), and `Score: 4/5`
- [ ] **B.** `test_cases[4]` (`"Getting occasional timeout errors..."`, expected `MEDIUM`, got `LOW`), and `Score: 4/5`
- [ ] **C.** `test_cases[0]` (`"The dashboard has been loading a bit slowly..."`, expected `LOW`, got `MEDIUM`), and `Score: 4/5`
- [ ] **D.** `test_cases[1]` (`"We can't process any payments right now..."`, expected `HIGH`, got `MEDIUM`), and `Score: 3/5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 29's recorded output shows `[FAIL] expected=  HIGH got=   LOW | Just a heads up, we're evaluating a couple of othe...` (index `3`) and `Score: 4/5`.
- **Option B (Incorrect):** Index `4` (`MEDIUM`) passed in Cell 29.
- **Option C (Incorrect):** Index `0` (`LOW`) passed in Cell 29.
- **Option D (Incorrect):** Index `1` (`HIGH`) passed in Cell 29, and the score was `4/5`.

</details>

---

### 93. Question

Looking closely at `few_shot_template` in Notebook Cell 30, how many worked examples are inside the template, what are their classes, and what flaw does the Notes warn about regarding this distribution?

- [ ] **A.** 3 examples (`LOW`, `HIGH`, `LOW`), with 0 `MEDIUM` examples; the Notes warn to include at least one `MEDIUM` example so no category is missing
- [ ] **B.** 5 examples (`2 LOW`, `2 HIGH`, `1 MEDIUM`); perfectly balanced across all 3 classes
- [ ] **C.** 4 examples (`2 LOW`, `1 MEDIUM`, `1 HIGH`); missing no categories
- [ ] **D.** 1 example (`HIGH`); classified as one-shot prompting

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 30 has 3 worked examples: dashboard loading slowly (`LOW`), can't process payments (`HIGH`), and curious about SSO (`LOW`). It omits a `MEDIUM` example—which is why the Notes explicitly add under "Watch out for: missing categories" that you should add a `medium` example too.
- **Option B (Incorrect):** There are 3 examples in `few_shot_template`, not 5.
- **Option C (Incorrect):** `MEDIUM` is absent from `few_shot_template`.
- **Option D (Incorrect):** There are 3 examples, not 1.

</details>

---

### 94. Question

```python
def classify_review(review_text, prompt_template):
    full_prompt = ___.format(review=___)
    return ask_llm(full_prompt).strip()

for case in test_cases:
    result = ___
    status = "PASS" if result == case["expected"] else "FAIL"
    print(f"[{status}] expected={case['expected']} got={result} | {case['review'][:40]}...")
```

In Notebook Cell 31's practice exercise, which expressions correctly fill the three `___` blanks in `classify_review` and the baseline `for` loop?

- [ ] **A.** `prompt_template.format(review=review_text)`
- [ ] **B.** `classify_review(case["review"], zero_shot_template)`
- [ ] **C.** `zero_shot_template.format(review=case["expected"])`
- [ ] **D.** `ask_llm(case["expected"]).strip()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** `full_prompt = prompt_template.format(review=review_text)` formats the `{review}` placeholder inside whatever `prompt_template` was passed in.
- **Option B (Correct):** `result = classify_review(case["review"], zero_shot_template)` runs the baseline evaluation on each review string.
- **Option C (Incorrect):** Never pass `case["expected"]` into the prompt—that leaks the answer instead of the review text.
- **Option D (Incorrect):** Calling `ask_llm(case["expected"])` ignores both the template and the review text.

</details>

---

### 95. Question

```python
# Pre-Read Section D
def evaluate(model_fn, test_set):
    results = [(m, e, model_fn(m), model_fn(m) == e) for m, e in test_set]
    accuracy = sum(r[3] for r in results) / len(results)
    return results, accuracy
```

What subtle software/LLM bug exists in the `evaluate` function shown in Pre-Read Section D if `model_fn` wraps a live paid LLM API with non-zero temperature?

- [ ] **A.** It invokes `model_fn(m)` TWICE per test case—doubling API cost and risking a mismatch where the logged prediction `r[2]` differs from the boolean `r[3]`
- [ ] **B.** `sum(r[3] for r in results)` raises `TypeError` because booleans cannot be summed in Python
- [ ] **C.** `len(results)` returns `4` instead of the number of tuples in `test_set`
- [ ] **D.** `r[3]` indexes `model_fn(m)` instead of the boolean comparison

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Inside the list comprehension `(m, e, model_fn(m), model_fn(m) == e)`, Python calls `model_fn(m)` twice for every `(m, e)`. That doubles API cost/latency and, if `temperature > 0`, the first call's prediction (`r[2]`) could even differ from the second call checked against `e` (`r[3]`).
- **Option B (Incorrect):** In Python, `bool` subclasses `int` (`True == 1`, `False == 0`), so `sum()` works cleanly.
- **Option C (Incorrect):** `len(results)` equals `len(test_set)`.
- **Option D (Incorrect):** Index `0` is `m`, `1` is `e`, `2` is `model_fn(m)`, and `3` is `model_fn(m) == e`.

</details>

---

### 96. Question

```python
# Pre-Read Section E
regressions = [
    m for (m, e, p, passed), (m2, e2, p2, passed2)
    in zip(results_v1, results_v2)
    if passed and not passed2
]
```

Which cases are captured by the `regressions` list comprehension in Pre-Read Section E?

- [ ] **A.** Messages that passed under `mock_llm_v1` (`passed == True`) and failed under `mock_llm_v2` (`passed2 == False`)
- [ ] **B.** Messages that failed under both `mock_llm_v1` and `mock_llm_v2`
- [ ] **C.** Messages that failed under `mock_llm_v1` and were fixed in `mock_llm_v2`
- [ ] **D.** Messages that passed under both `mock_llm_v1` and `mock_llm_v2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `if passed and not passed2` strictly selects regressions: cases that used to pass (`passed` is `True`) and broke after the change (`passed2` is `False`).
- **Option B (Incorrect):** Persistent failures have `passed == False`, so `if passed` skips them.
- **Option C (Incorrect):** Fixed failures have `passed == False` and `passed2 == True` (improvements, not regressions).
- **Option D (Incorrect):** Consistent passes have `passed2 == True`, so `not passed2` is `False`.

</details>

---

### 97. Question

```python
# Notes comparison:
if prediction.strip().lower() == case["expected"]:
    correct += 1

# Notebook Cell 29 comparison:
result = ask_llm(full_prompt).strip()
is_correct = result == case["expected"]
```

What happens if a developer copies `expected: "HIGH"` from Notebook Cell 28 into the evaluation loop from the Notes (`prediction.strip().lower() == case["expected"]`)?

- [ ] **A.** Every `HIGH` prediction fails (`"high" == "HIGH"` is `False`), artificially dropping accuracy to `0%`
- [ ] **B.** `.lower()` automatically converts `case["expected"]` to lowercase too
- [ ] **C.** Python treats `"high" == "HIGH"` as `True` inside `if` statements
- [ ] **D.** `.strip()` restores uppercase before `==` runs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `.lower()` only lowercases `prediction`, leaving `case["expected"]` uppercase (`"HIGH"`), so `"high" == "HIGH"` evaluates to `False` on every single case.
- **Option B (Incorrect):** Calling `.lower()` on the left operand does not mutate the right operand.
- **Option C (Incorrect):** Python string comparison `==` is strictly case-sensitive.
- **Option D (Incorrect):** `.strip()` runs before `.lower()` and never changes letter case.

</details>

---

### 98. Question

```python
json_template = """Extract company and urgency as JSON:
{"company": "...", "urgency": "..."}
Ticket: {ticket}"""

full_prompt = json_template.format(ticket="App is down")
```

Why does running `classify_urgency` with `json_template` raise a Python error, and how do you fix it?

- [ ] **A.** `.format()` treats `{"company": "...", "urgency": "..."}` as a format placeholder and raises `KeyError: '"company"'`
- [ ] **B.** Escaping literal braces in the JSON example as `{{"company": "...", "urgency": "..."}}` fixes the `.format()` call
- [ ] **C.** Replacing `.format(ticket=...)` with `.replace("{ticket}", ticket_text)` avoids interpreting JSON braces as placeholders
- [ ] **D.** Passing `temperature=0` to `ask_llm` prevents `.format()` from parsing JSON braces

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Python's `str.format()` parses every `{...}` pair; seeing `{"company": "...", "urgency": "..."}` makes Python look for a keyword argument named `'"company"'` and raise `KeyError`.
- **Option B (Correct):** Doubling literal braces (`{{` and `}}`) escapes them in `.format()` strings.
- **Option C (Correct):** Using `.replace("{ticket}", ticket_text)` substitutes only the `{ticket}` token without touching JSON `{}`.
- **Option D (Incorrect):** `temperature` is an API payload parameter sent after `.format()` has already failed locally.

</details>

---

### 99. Question

```python
def ask_llm(user_message, system_message=None, model="openai/gpt-4o-mini", temperature=0.7):
    messages = []
    if system_message:
        messages.append({"role": "system", "content": system_message})
    messages.append({"role": "user", "content": user_message})
```

If a caller invokes `ask_llm("Hi", system_message="")`, how many items are in `messages`?

- [ ] **A.** `1` item (`{"role": "user", "content": "Hi"}`), because an empty string `""` is falsy in Python
- [ ] **B.** `2` items, because `system_message is not None`
- [ ] **C.** `0` items, because empty `system_message` aborts appending `user_message`
- [ ] **D.** `ValueError` is raised before `messages` is constructed

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `if system_message:` tests truthiness rather than `is not None`, passing `""` evaluates to `False`, so only the `user` dictionary is appended (`len(messages) == 1`).
- **Option B (Incorrect):** `if system_message:` does not check `is not None`.
- **Option C (Incorrect):** `messages.append({"role": "user", ...})` is outside the `if` block and always runs.
- **Option D (Incorrect):** No `ValueError` exists inside `ask_llm`.

</details>

---

### 100. Question

In Notebook Cell 15's `call_with_retry(payload, max_retries=3)`, suppose attempt `0` returns HTTP `500` (Internal Server Error). How many `requests.post` calls execute and what does the function return?

- [ ] **A.** `1` call executes, it prints `Request failed with status 500: ...`, and immediately returns `None` without sleeping
- [ ] **B.** `3` calls execute with `1s`, `2s`, and `4s` sleeps before printing `Max retries exceeded.`
- [ ] **C.** `2` calls execute with a `2s` sleep
- [ ] **D.** It raises an uncaught `RuntimeError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `call_with_retry` only loops/sleeps on `response.status_code == 429`. For `500`, it prints `Request failed with status 500: ...` and executes `return None` on the first iteration (`attempt == 0`).
- **Option B (Incorrect):** Only `429` triggers the `continue` retry path.
- **Option C (Incorrect):** Sleeping `2s` and retrying once is `ask_llm`'s `429` logic, not `call_with_retry`'s `500` logic.
- **Option D (Incorrect):** It handles non-200 codes by returning `None`.

</details>

---
### 101. Question

```python
# Recorded usage dictionary from Notebook Cell 4
usage = {
    "prompt_tokens": 14,
    "completion_tokens": 7,
    "total_tokens": 21,
    "cost": 6.3e-06,
    "cost_details": {
        "upstream_inference_cost": 6.3e-06,
        "upstream_inference_prompt_cost": 2.1e-06,
        "upstream_inference_completions_cost": 4.2e-06,
    },
}
```

Based on Notebook Cell 4's `usage` dictionary above, what is the output token price in USD per 1,000,000 completion tokens? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.60`

#### Explanations:
- **Step 1:** Extract the completion cost and token count from Cell 4: `upstream_inference_completions_cost = 4.2e-06` USD for `completion_tokens = 7`.
- **Step 2:** Compute cost per single completion token: `4.2e-06 / 7 = 6.0e-07` USD/token.
- **Step 3:** Multiply by `1,000,000`: `6.0e-07 × 1,000,000 = 0.60` USD per 1M output tokens.

</details>

---

### 102. Question

```python
# Recorded usage from Notebook Cell 11 ("Name one moon of Jupiter.")
"usage": {
    "prompt_tokens": 13,
    "completion_tokens": 7,
    "total_tokens": 20,
    "cost": 6.15e-06
}
```

If an application makes 1,000,000 identical calls to `"openai/gpt-4o-mini"` with the exact token profile observed in Notebook Cell 11 (`cost = 6.15e-06` USD per call), what is the total API cost in USD? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6.15`

#### Explanations:
- **Step 1:** Cost per call = `6.15e-06` USD (`0.00000615` USD).
- **Step 2:** Multiply by `1,000,000` calls: `6.15e-06 × 1,000,000 = 6.15` USD.

</details>

---

### 103. Question

A jacket costs USD 120. It is discounted by 20%, then receives an additional 15% loyalty discount on the reduced price, and finally 10% sales tax is added. Using the exact sequential step-by-step CoT calculation from Pre-Read Section C, what is the final price in USD? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `89.76`

#### Explanations:
- **Step 1 (after 20% off):** `120.0 × (1 − 0.20) = 120.0 × 0.80 = 96.00` USD.
- **Step 2 (after additional 15% off):** `96.00 × (1 − 0.15) = 96.00 × 0.85 = 81.60` USD.
- **Step 3 (after 10% sales tax):** `81.60 × (1 + 0.10) = 81.60 × 1.10 = 89.76` USD.

</details>

---

### 104. Question

On the USD 120 jacket problem (20% off, then additional 15% off, then 10% sales tax), how much lower is the naive shortcut answer (combining discounts into 35% off before adding 10% tax) compared to the true sequential price of USD 89.76?

- [ ] **A.** `USD 3.96` lower (`USD 85.80` vs `USD 89.76`)
- [ ] **B.** `USD 2.16` lower (`USD 87.60` vs `USD 89.76`)
- [ ] **C.** `USD 4.20` lower (`USD 85.56` vs `USD 89.76`)
- [ ] **D.** `USD 0.00` (both formulas give `USD 89.76`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Naive shortcut: `120 × (1 − 0.35) × 1.10 = 78.00 × 1.10 = 85.80` USD. Difference: `89.76 − 85.80 = 3.96` USD lower.
- **Option B (Incorrect):** `USD 2.16` was the shortcut error for the USD 80 shirt in Pre-Read Section C (`58.32 − 56.16`), not the USD 120 jacket.
- **Option C (Incorrect):** `85.56` is an arithmetic miscalculation of `78.00 × 1.10`.
- **Option D (Incorrect):** Sequential percentages (`0.80 × 0.85 = 0.68`, i.e., `32%` effective discount) differ from additive percentages (`35%` discount).

</details>

---

### 105. Question

A multi-class routing prompt has 4 target classes (`Billing`, `Technical`, `Sales`, `General`) and uses `k = 3` balanced few-shot examples per class. Each example consumes 45 tokens, the base instruction/role consumes 80 tokens, and the incoming user ticket consumes 60 tokens. How many total input prompt tokens are sent per request? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `680`

#### Explanations:
- **Step 1 (total few-shot examples):** `4 classes × 3 examples/class = 12` examples.
- **Step 2 (few-shot token overhead):** `12 × 45 = 540` tokens.
- **Step 3 (total prompt tokens):** `80 (base) + 540 (examples) + 60 (query) = 680` tokens.

</details>

---

### 106. Question

For a classification workflow, a direct prompt outputs `4` completion tokens per ticket, whereas a Chain-of-Thought prompt outputs `180` completion tokens per ticket (with identical input length). By what factor does CoT increase the output-token cost per ticket?

- [ ] **A.** `45×`
- [ ] **B.** `18×`
- [ ] **C.** `4.5×`
- [ ] **D.** `176×`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `180 / 4 = 45`. CoT generates 45 times as many output tokens, scaling output-token cost by `45×`.
- **Option B (Incorrect):** `18` would correspond to `72 / 4`, not `180 / 4`.
- **Option C (Incorrect):** `180 / 40` is `4.5`, off by a factor of 10.
- **Option D (Incorrect):** `180 − 4 = 176` is the additive token difference, not the multiplicative factor.

</details>

---

### 107. Question

```python
def call_with_retry(payload, max_retries=4):
    for attempt in range(max_retries):
        response = requests.post(url, headers=headers, json=payload)
        if response.status_code == 200:
            return response.json()
        if response.status_code == 429:
            wait_seconds = 2 ** attempt
            time.sleep(wait_seconds)
            continue
        return None
    return None
```

Following the exact loop logic of `call_with_retry` from Notebook Cell 15 with `max_retries=4`, if all 4 attempts return HTTP `429`, what is the total number of seconds `time.sleep` waits before the function returns `None`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15`

#### Explanations:
- **Step 1:** The loop executes `attempt = 0, 1, 2, 3`.
- **Step 2:** Because `time.sleep(2 ** attempt)` runs inside `if response.status_code == 429:` on every iteration before `continue`, it sleeps `2⁰ + 2¹ + 2² + 2³ = 1 + 2 + 4 + 8 = 15` seconds total.

</details>

---

### 108. Question

In a 20-ticket prompt evaluation for detecting `HIGH` urgency (`video_summary.md` Section 6 metrics), the model achieves `TP = 6`, `FP = 2`, `FN = 2`, and `TN = 10` for the `HIGH` class. What is the F1 Score for `HIGH` as a percentage? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `75`

#### Explanations:
- **Step 1 (Precision):** `Precision = TP / (TP + FP) = 6 / (6 + 2) = 6 / 8 = 0.75`.
- **Step 2 (Recall):** `Recall = TP / (TP + FN) = 6 / (6 + 2) = 6 / 8 = 0.75`.
- **Step 3 (F1 Score):** `F1 = 2 × (0.75 × 0.75) / (0.75 + 0.75) = 0.75 = 75%`.

</details>

---

### 109. Question

```python
messages = [
    {"role": "system", "content": "You are a helpful trivia assistant."},
    {"role": "user", "content": "What is the tallest mountain on Earth?"},
]
```

Using Notebook Cell 9's manual multi-turn append pattern across 4 total user turns (Turn 1 plus 3 follow-up user questions, appending both `assistant` reply and next `user` question after each reply), which counts are exact?

- [ ] **A.** The 1st `requests.post` sends `2` messages (`system` + Turn 1 `user`)
- [ ] **B.** The 2nd `requests.post` sends `4` messages
- [ ] **C.** The 4th `requests.post` sends `8` messages
- [ ] **D.** After appending the 4th `assistant` reply, `len(messages)` equals `8`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Initially `messages` holds `[system, user_1]`, length `2`.
- **Option B (Correct):** Appending `assistant_1` and `user_2` brings `len(messages)` to `2 + 2 = 4`.
- **Option C (Correct):** By Turn `k`, `len(messages) = 2k`, so Turn 4 sends `2 × 4 = 8` messages.
- **Option D (Incorrect):** Appending `assistant_4` after the 4th response increases `len(messages)` from `8` to `9`, not `8`.

</details>

---

### 110. Question

```python
def evaluate(model_fn, test_set):
    results = [(m, e, model_fn(m), model_fn(m) == e) for m, e in test_set]
    accuracy = sum(r[3] for r in results) / len(results)
    return results, accuracy
```

Because Pre-Read Section D's `evaluate()` calls `model_fn(m)` twice per test case, suppose an engineer runs this buggy function on a 50-case test set across 10 iterative refinement rounds. How many extra wasted LLM calls occur compared to caching `pred = model_fn(m)` once per case? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `500`

#### Explanations:
- **Step 1 (Buggy calls per round):** `50 cases × 2 calls/case = 100` calls per round.
- **Step 2 (Fixed calls per round):** `50 cases × 1 call/case = 50` calls per round.
- **Step 3 (Extra calls over 10 rounds):** `(100 − 50) × 10 = 500` wasted LLM calls.

</details>

---

### 111. Question

A team wants a balanced few-shot prompt across 3 urgency classes (`LOW`, `MEDIUM`, `HIGH`) while staying inside the `"roughly 1 to 10, mostly up to 5"` sweet spot from the Notes and `video_summary.md`. Which total example counts satisfy both class balance across all 3 labels and the `≤ 10` guideline?

- [ ] **A.** `3`, `6`, or `9` examples (`1`, `2`, or `3` per class; with `3` or `6` closest to the 3–5 sweet spot)
- [ ] **B.** `2` or `4` examples (leaving one class unrepresented or imbalanced)
- [ ] **C.** `15` examples (`5` per class, exceeding 10)
- [ ] **D.** `0` examples (zero-shot)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Equal examples across 3 classes requires a positive multiple of 3 (`3k`), and staying within `1–10` allows `3` (`k=1`), `6` (`k=2`), or `9` (`k=3`).
- **Option B (Incorrect):** `2` omits a class; `4` gives uneven class counts (`2, 1, 1`), creating frequency bias.
- **Option C (Incorrect):** `15` exceeds the 10-example threshold where returns diminish and token cost rises.
- **Option D (Incorrect):** `0` examples is zero-shot, not few-shot.

</details>

---

### 112. Question

```python
# Recorded usage from Notebook Cell 16
"usage": {
    "prompt_tokens": 13,
    "completion_tokens": 15,
    "total_tokens": 28,
    "cost": 1.095e-05,
    "cost_details": {
        "upstream_inference_prompt_cost": 1.95e-06,
        "upstream_inference_completions_cost": 9e-06
    }
}
```

From Notebook Cell 16's `usage` record, what is the ratio of the per-token completion price to the per-token prompt price? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- **Step 1 (Prompt cost per token):** `1.95e-06 / 13 = 1.5e-07` USD/token (`0.15` USD per 1M tokens).
- **Step 2 (Completion cost per token):** `9e-06 / 15 = 6.0e-07` USD/token (`0.60` USD per 1M tokens).
- **Step 3 (Ratio):** `6.0e-07 / 1.5e-07 = 4`. Output tokens cost 4 times as much per token as input tokens.

</details>

---

### 113. Question

An engineering team builds a customer-complaint automation system combining all major concepts from the session. Which design elements together satisfy the Notes, Pre-Read, and `video_summary.md` guidelines?

- [ ] **A.** System prompt assigning a specific role (`"You are a customer complaint triage assistant"`) and negative constraint (`"Use only LOW, MEDIUM, or HIGH; never invent labels"`)
- [ ] **B.** Balanced few-shot examples demonstrating edge cases (like polite competitor evaluation -> `HIGH`) and strict JSON output (`company`, `customer_id`, `product_name`, `urgency`)
- [ ] **C.** Automated evaluation at `temperature = 0` against a representative test suite including ambiguous/borderline tickets, measuring accuracy and per-class F1
- [ ] **D.** Iterative single-change refinement with regression checks before deploying to production

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Role + Don'ts are core parts of the six-component template.
- **Option B (Correct):** Balanced few-shot examples + JSON structured output support downstream ticket tracking while enforcing business rules.
- **Option C (Correct):** `video_summary.md` Section 6 prescribes standardized `temperature = 0` batch testing with representative edge cases and classification metrics.
- **Option D (Correct):** Pre-Read Section E specifies one targeted change at a time plus regression checking.

</details>

---

### 114. Question

A warehouse has `200` laptops. On Monday it ships `15%` of them, and on Tuesday it ships `45` more. Using Chain-of-Thought decomposition, how many laptops remain, and what wrong answer arises if someone mistakenly subtracts `15` laptops instead of `15%`?

- [ ] **A.** `125` remaining (`200 − 30 − 45`); subtracting `15` instead of `15%` gives `140`
- [ ] **B.** `140` remaining; subtracting `15` gives `125`
- [ ] **C.** `110` remaining; subtracting `15` gives `135`
- [ ] **D.** `130` remaining; subtracting `15` gives `145`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Step 1: `200 × 0.15 = 30` shipped Monday. Step 2: `200 − 30 = 170` left. Step 3: `170 − 45 = 125` remaining. Mistaking `15%` for `15` units gives `200 − 15 − 45 = 140`.
- **Option B (Incorrect):** Reverses the true answer and the mistake.
- **Option C (Incorrect):** `200 − 30 − 45` equals `125`, not `110`.
- **Option D (Incorrect):** `200 − 30 = 170` before Tuesday's `45` shipment, not `130`.

</details>

---

### 115. Question

A delivery truck travels at `55 km/h` for `2` hours, stops for `0.5` hours at a depot, and then increases its driving speed by `15 km/h` for the next `3` hours. Following the multi-step train CoT pattern from Notebook Cell 27, what is the total distance traveled in km? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `320`

#### Explanations:
- **Step 1 (first 2 hours):** `55 km/h × 2 hours = 110 km`.
- **Step 2 (depot stop):** `0 km/h × 0.5 hours = 0 km`.
- **Step 3 (new speed):** `55 km/h + 15 km/h = 70 km/h`.
- **Step 4 (next 3 hours):** `70 km/h × 3 hours = 210 km`.
- **Step 5 (total distance):** `110 + 0 + 210 = 320 km`.

</details>

---

### 116. Question

In Notebook Cells 29–30, prompt accuracy rose from `4/5` (`80%`) to `5/5` (`100%`). In Pre-Read Sections D–E, prompt accuracy rose from `4/8` (`50%`) to `8/8` (`100%`). Which comparison of their percentage-point improvements and relative accuracy gains is exact?

- [ ] **A.** Notebook gained `20` percentage points (`1.25×` relative accuracy); Pre-Read gained `50` percentage points (`2.0×` relative accuracy)
- [ ] **B.** Notebook gained `25` percentage points; Pre-Read gained `100` percentage points
- [ ] **C.** Both gained `50` percentage points because both reached `100%`
- [ ] **D.** Notebook gained `20` percentage points (`2.0×` relative); Pre-Read gained `50` percentage points (`1.5×` relative)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notebook: `100% − 80% = 20` percentage points, and `100 / 80 = 1.25×`. Pre-Read: `100% − 50% = 50` percentage points, and `100 / 50 = 2.0×`.
- **Option B (Incorrect):** `25%` is the relative percent increase `(100 − 80) / 80`, not the percentage-point difference (`20`).
- **Option C (Incorrect):** Percentage-point gain depends on the starting baseline (`80%` vs `50%`).
- **Option D (Incorrect):** `100 / 80 = 1.25×`, not `2.0×`.

</details>

---

### 117. Question

```rust
25-Ticket Test Run Summary (Zero-Shot Baseline):
- 8 true LOW tickets:    7 predicted LOW, 1 predicted MEDIUM
- 8 true MEDIUM tickets: 7 predicted MEDIUM, 1 predicted LOW
- 9 true HIGH tickets:   5 predicted HIGH, 4 predicted LOW (all 4 politely mention switching vendors)
```

Applying failure analysis from Pre-Read Section E and Notebook Cells 28–30, which conclusions and next action are correct?

- [ ] **A.** Overall baseline accuracy is `19 / 25 = 76.00%`
- [ ] **B.** `HIGH` Recall is `5 / 9 ≈ 55.56%`, with `4` False Negatives caused by polite vendor-switch wording
- [ ] **C.** The single best next refinement is adding the competitor/vendor-switch rule + balanced few-shot examples, then re-running all `25` cases to check for regressions
- [ ] **D.** Add `"Think step by step in detail"` as the first step because `76%` is a multi-step math failure

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Correct predictions = `7 + 7 + 5 = 19` out of `25` (`19 / 25 = 76.00%`).
- **Option B (Correct):** Out of `9` actual `HIGH` tickets, `5` were predicted `HIGH` (`5 / 9 = 55.56%`) and `4` were missed as `LOW`.
- **Option C (Correct):** Diagnosing the dominant failure pattern (polite competitor evaluation) and applying one targeted rule/few-shot refinement followed by a full 25-case re-run matches Pre-Read Section E and Cell 30.
- **Option D (Incorrect):** This is a domain-rule classification gap, not an arithmetic problem; adding CoT wastes output tokens.

</details>

---

### 118. Question

A support pipeline processes `10,000` tickets per day over a `30`-day month (`300,000` tickets total). Both Zero-Shot and CoT prompts use `120` input tokens per ticket, but Zero-Shot outputs `3` tokens per ticket while CoT outputs `200` tokens per ticket. At `USD 0.60` per `1,000,000` output tokens, how much extra money in USD does CoT cost per month compared to Zero-Shot? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `35.46`

#### Explanations:
- **Step 1 (Monthly ticket count):** `10,000 tickets/day × 30 days = 300,000` tickets.
- **Step 2 (Extra output tokens per ticket):** `200 − 3 = 197` extra output tokens.
- **Step 3 (Total extra output tokens):** `300,000 × 197 = 59,100,000` tokens (`59.1M`).
- **Step 4 (Extra monthly cost):** `59.1 × 0.60 = 35.46` USD. (Input tokens are identical at `120` for both, so their difference is `0`).

</details>

---

### 119. Question

In Pre-Read Sections D–E, `test_set` contains 8 labeled tuples (`mock_llm_v1` scored `4/8 = 50%`; `mock_llm_v2` scored `8/8 = 100%`). How are those 8 ground-truth labels distributed across `High`, `Low`, and `Medium`, and how many of each failed in `v1`?

- [ ] **A.** `4 High`, `3 Low`, `1 Medium`; `v1` failed `2 High` and `2 Low` (and passed `0` failures on `Medium`)
- [ ] **B.** `3 High`, `3 Low`, `2 Medium`; `v1` failed `2 High` and `2 Medium`
- [ ] **C.** `4 High`, `2 Low`, `2 Medium`; `v1` failed `4 High`
- [ ] **D.** `2 High`, `4 Low`, `2 Medium`; `v1` failed `1 High` and `3 Low`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Pre-Read Section D, `test_set` has `4` `High` cases (app down, charged twice, 3 days late, checkout freezing), `3` `Low` cases (change email, nice work, clarify loyalty points), and `1` `Medium` case (update shipping address). `v1` failed `2 High` (`3 days late`, `freezing`) and `2 Low` (`nice work`, `clarify`), all defaulting to `"Medium"`.
- **Option B (Incorrect):** Only 1 `Medium` case exists in `test_set`.
- **Option C (Incorrect):** `3` `Low` cases exist, not `2`.
- **Option D (Incorrect):** `4` `High` cases exist, not `2`.

</details>

---

### 120. Question

An engineering team trims an oversized 8-example few-shot prompt (`150` tokens per example) down to a balanced 3-example prompt (`50` tokens per example) without losing accuracy. Across `200,000` API calls at `USD 0.15` per `1,000,000` input tokens, how much input-token cost is saved?

- [ ] **A.** `USD 31.50`
- [ ] **B.** `USD 45.00`
- [ ] **C.** `USD 15.75`
- [ ] **D.** `USD 63.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Old examples = `8 × 150 = 1,200` tokens. New examples = `3 × 50 = 150` tokens. Savings per call = `1,200 − 150 = 1,050` tokens. Total tokens saved = `1,050 × 200,000 = 210,000,000` (`210M`). Cost saved = `210 × 0.15 = 31.50` USD.
- **Option B (Incorrect):** `USD 45.00` would correspond to `1,500` tokens saved per call.
- **Option C (Incorrect):** `USD 15.75` is half of the actual savings (`100,000` calls).
- **Option D (Incorrect):** `USD 63.00` is double the actual savings (`400,000` calls).

</details>

---

### 121. Question

A developer deploys an OpenRouter JSON complaint extractor using Notebook patterns and hits four distinct issues in logs. Which diagnosis-to-fix pairs are correct?

- [ ] **A.** HTTP `401` in Google Colab -> Secret stored in Colab Secrets must be read via `userdata.get("OPENROUTER_API_KEY")`, not `os.environ.get()`
- [ ] **B.** HTTP `429` during batch evaluation -> Use exponential backoff (`2 ** attempt` in `call_with_retry`) up to `max_retries`
- [ ] **C.** Broken truncated JSON with `choices[0]["finish_reason"] == "length"` -> Increase `max_tokens` headroom
- [ ] **D.** `KeyError` when calling `prompt_template.format(ticket=text)` on a JSON-schema prompt -> Escape literal `{` and `}` as `{{` and `}}` (or use `.replace`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Directly addresses the Colab Secrets 401 pitfall in the Notes and Cell 0.
- **Option B (Correct):** Matches Cell 15's `call_with_retry` exponential backoff pattern for `429` rate limits.
- **Option C (Correct):** Matches Cell 12's demonstration that `finish_reason == "length"` means `max_tokens` cut off the response prematurely.
- **Option D (Correct):** Fixes Python `str.format()` attempting to interpolate literal JSON braces.

</details>

---

### 122. Question

A fintech team is deciding whether to use an LLM with Chain-of-Thought prompting or Classical ML for a real-time card transaction fraud regressor that runs in `< 10 milliseconds` on `35` numerical tabular features. Which decision aligns with the Notes and `video_summary.md`?

- [ ] **A.** Use Classical ML, because structured tabular numerical scoring and sub-10ms real-time latency are Classical ML strengths while LLMs + CoT are built for unstructured language and multi-step text reasoning
- [ ] **B.** Use `gpt-4o-mini` with `"Think step by step"` and 10 few-shot examples, because CoT runs faster than Classical ML
- [ ] **C.** Use an LLM with `temperature = 0` and `max_tokens = 15`, because `max_tokens = 15` makes HTTP requests run under 1 millisecond
- [ ] **D.** Use zero-shot role prompting (`"You are a fraud regression tree"`) to convert the transformer into a tabular regressor

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `video_summary.md` Section 9 explicitly assigns structured tabular data, quantitative regression, and millisecond-latency scoring to Classical ML.
- **Option B (Incorrect):** Remote LLM calls plus verbose CoT take hundreds to thousands of milliseconds, far slower than 10ms.
- **Option C (Incorrect):** Network round-trips and LLM inference cannot meet `< 10ms` budgets even at `max_tokens = 15`.
- **Option D (Incorrect):** Role prompting changes text style, not model architecture or latency profile.

</details>

---

### 123. Question

```python
# Notebook Cell 31 test_cases (5 reviews)
# 1. "Absolutely love this product, works perfectly!" -> POSITIVE
# 2. "Terrible quality, broke after one day." -> NEGATIVE
# 3. "Great screen, but the battery life is disappointing." -> MIXED
# 4. "Oh WONDERFUL, another product that stopped working after a week. Just what I needed." -> NEGATIVE
# 5. "It's fine, does what it says, nothing special either way." -> MIXED
```

Evaluating Notebook Cell 31's `test_cases` and workflow, which statements are true?

- [ ] **A.** The 5 test cases consist of `1 POSITIVE`, `2 NEGATIVE`, and `2 MIXED` ground-truth labels
- [ ] **B.** Case #4 tests adversarial sarcasm detection, while Case #5 tests lukewarm neutral-to-`MIXED` boundary mapping
- [ ] **C.** `classify_review` strips whitespace via `.strip()` before comparing `result == case["expected"]`
- [ ] **D.** The `revised_template` step should randomly rewrite the entire prompt without forming a failure hypothesis first

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Counting the 5 items in Cell 31 gives 1 `POSITIVE`, 2 `NEGATIVE`, and 2 `MIXED`.
- **Option B (Correct):** Case #4 is sarcastic (`"Oh WONDERFUL..."`) and Case #5 is lukewarm (`"It's fine... nothing special"`).
- **Option C (Correct):** Cell 31 defines `return ask_llm(full_prompt).strip()` and checks `result == case["expected"]`.
- **Option D (Incorrect):** Line 676 of Cell 31 explicitly has `# TODO: write your hypothesis about the failure as a comment` before crafting `revised_template`.

</details>

---

### 124. Question

Which checklist items belong in a production prompt engineering workflow synthesized from all four session resources?

- [ ] **A.** Start with a structured template (`Role`, `Task`, plus `Audience`, `Context`, `Output Format`, and `Don'ts` where needed)
- [ ] **B.** Choose Zero-Shot for creative/simple tasks, balanced Few-Shot (`~3–5` examples) for classification/formatting, and CoT only for multi-step math/logic
- [ ] **C.** Run a quick API sanity check (`"Hello, how are you today?"`) and handle `401`/`429`/`finish_reason` cleanly in code
- [ ] **D.** Test against a varied ground-truth test suite at `temperature = 0`, refine one failure pattern at a time, and verify zero regressions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Directly reflects the Notes' six-part prompt anatomy.
- **Option B (Correct):** Matches the Technique Selection Matrix across the Pre-Read, Notes, and `video_summary.md`.
- **Option C (Correct):** Combines the Notes' sanity check + `401` Colab Secrets guidance with the Notebook's `429` retry and `finish_reason` checks.
- **Option D (Correct):** Combines `video_summary.md`'s `temperature = 0` evaluation protocol with Pre-Read Sections D–E's single-change refinement and regression verification.

</details>

---

### 125. Question

An evaluation suite contains `30` test cases. Prompt `v1` gets `18` cases correct (`60.00%`). After one targeted refinement, `6` previously failing cases now pass, while `2` previously passing cases regress to fail. What is Prompt `v2`'s new accuracy percentage? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `73.33`

#### Explanations:
- **Step 1 (Net correct count in `v2`):** Start with `18` passing cases, add `6` fixed failures, and subtract `2` regressions: `18 + 6 − 2 = 22` correct cases.
- **Step 2 (Accuracy percentage):** `22 / 30 = 0.73333... = 73.33%`.

</details>

---
