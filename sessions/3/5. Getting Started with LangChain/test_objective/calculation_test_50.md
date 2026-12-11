# Calculation & Execution Trace Test — Getting Started with LangChain (50 Questions)

### 1. Question

Examine the `ChatPromptTemplate` from Cell 16 of `Getting Started with LangChain.ipynb`:
```python
multi_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {persona}."),
    ("user", "Explain {topic} in one sentence."),
])
```

**How many message templates (`len(multi_template.messages)`) and how many input placeholders (`len(multi_template.input_variables)`) does `multi_template` contain?**

- [ ] **A.** 2 messages and 2 input variables (`'persona'`, `'topic'`)
- [ ] **B.** 1 message and 2 input variables
- [ ] **C.** 2 messages and 1 input variable
- [ ] **D.** 4 messages and 2 input variables

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `from_messages` takes a list of 2 tuples (`system` and `user`), and there are 2 distinct placeholders (`{persona}` and `{topic}`).
- **Option B (Incorrect):** There are 2 message tuples (`system` and `user`), not 1.
- **Option C (Incorrect):** There are 2 placeholders (`persona` and `topic`), not 1.
- **Option D (Incorrect):** Each `(role, template)` tuple corresponds to 1 message template, totaling 2, not 4.

</details>

---

### 2. Question

Inspect the `PromptTemplate` from Cell 7 of `Getting Started with LangChain.ipynb`:
```python
template = PromptTemplate.from_template(
    "Write a one-sentence summary of the following topic for a beginner: {topic}"
)
filled = template.format(topic="photosynthesis")
```

**What is the exact character length `len(filled)` of the formatted prompt string?**

- [ ] **A.** 68
- [ ] **B.** 75
- [ ] **C.** 82
- [ ] **D.** 84

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 68 is only the static prefix `"Write a one-sentence summary of the following topic for a beginner: "` (before `{topic}`).
- **Option B (Incorrect):** 75 is the length of the unformatted template string containing the 7-character placeholder `"{topic}"` (68 + 7 = 75).
- **Option C (Correct):** Substituting `"photosynthesis"` (14 characters) after the 68-character prefix yields 68 + 14 = `82` characters.
- **Option D (Incorrect):** 84 is the length if `"machine learning"` (16 characters) were substituted instead of `"photosynthesis"`.

</details>

---

### 3. Question

Look at the `ChatPromptTemplate` from Cell 12 and Cell 13 of `Getting Started with LangChain.ipynb`:
```python
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a concise assistant. Always answer in one short sentence."),
    ("user", "{question}"),
])
filled_message = chat_template.format_messages(question="What causes seasons on Earth?")
```

**Which quantitative statements about `filled_message` are true? (Select all that apply)**

- [ ] **A.** `len(filled_message) == 2`
- [ ] **B.** `len(chat_template.input_variables) == 1`
- [ ] **C.** `len(filled_message[0].content) == 65`
- [ ] **D.** `len(filled_message[1].content) == 35`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `filled_message` contains `[SystemMessage(...), HumanMessage(...)]`, so its length is `2`.
- **Option B (Correct):** Only `{question}` is parameterized, so `len(chat_template.input_variables) == 1`.
- **Option C (Correct):** `"You are a concise assistant. Always answer in one short sentence."` has `65` characters.
- **Option D (Incorrect):** `"What causes seasons on Earth?"` has `29` characters, not 35.

</details>

---

### 4. Question

Consider the LCEL chain in Cell 9 of `Getting Started with LangChain.ipynb`:
```python
chain = template | llm | parser
```
Suppose a developer calls `chain.invoke({"topic": t})` inside a loop over **18** distinct topics.

**How many total step executions occur across all 3 LCEL stages combined (`template`, `llm`, `parser`), and how many HTTP calls reach OpenRouter?**

- [ ] **A.** 54 step executions total; 18 HTTP calls to OpenRouter
- [ ] **B.** 18 step executions total; 18 HTTP calls to OpenRouter
- [ ] **C.** 54 step executions total; 54 HTTP calls to OpenRouter
- [ ] **D.** 36 step executions total; 18 HTTP calls to OpenRouter

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each of the 18 runs passes through 3 LCEL components (`template`, `llm`, `parser`), giving 18 × 3 = `54` component executions, while only the `llm` stage makes an HTTP call (`18` OpenRouter calls).
- **Option B (Incorrect):** `18` counts only 1 component per run instead of all 3 piped stages.
- **Option C (Incorrect):** `template` and `parser` execute locally and do not send HTTP requests.
- **Option D (Incorrect):** The chain has 3 components, not 2 (18 × 3 = 54, not 36).

</details>

---

### 5. Question

In `Pre-Read.md`, a team initially duplicated 3 configuration settings (`model`, `base_url`, `api_key`) across **6** separate script places, and then consolidated them into **1** centralized `ChatOpenAI` instance.

**By how many individual configuration entries (key-value settings) was the codebase reduced? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15`

#### Explanations:
- Before consolidation: 6 places × 3 settings = 18 configuration entries.
- After consolidation: 1 `ChatOpenAI` instance × 3 settings = 3 configuration entries.
- Reduction: 18 − 3 = `15` configuration entries eliminated.

</details>

---

### 6. Question

In Cell 5 of `Getting Started with LangChain.ipynb`, `print(response.content)` produced:
```rust
Hello! How are you today?
```

**What are the exact character length (`len(response.content)`) and word count (`len(response.content.split())`) of this output?**

- [ ] **A.** 25 characters and 5 words
- [ ] **B.** 24 characters and 5 words
- [ ] **C.** 25 characters and 6 words
- [ ] **D.** 21 characters and 5 words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"Hello! How are you today?"` contains `25` characters (including spaces and punctuation) and `5` whitespace-separated words (`Hello!`, `How`, `are`, `you`, `today?`), matching Cell 4's instruction `"Say hello exactly in five words"`.
- **Option B (Incorrect):** Counting all characters including `?` and `!` gives 25, not 24.
- **Option C (Incorrect):** There are 5 words, not 6.
- **Option D (Incorrect):** 21 omits the 4 spaces (25 − 4 = 21).

</details>

---

### 7. Question

A single call to `openai/gpt-4o-mini` on OpenRouter uses **180 input tokens** and **60 output tokens**. Assume OpenRouter pricing of `$0.15` per 1,000,000 input tokens and `$0.60` per 1,000,000 output tokens.

**What is the total USD cost for 200 independent invocations of this chain?**

- [ ] **A.** `$0.0126`
- [ ] **B.** `$0.0054`
- [ ] **C.** `$0.0072`
- [ ] **D.** `$0.0252`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Input tokens = 200 × 180 = 36,000 (0.036M); output tokens = 200 × 60 = 12,000 (0.012M). Cost = (0.036 × `$0.15`) + (0.012 × `$0.60`) = `$0.0054` + `$0.0072` = `$0.0126`.
- **Option B (Incorrect):** `$0.0054` is only the input token cost.
- **Option C (Incorrect):** `$0.0072` is only the output token cost.
- **Option D (Incorrect):** `$0.0252` doubles the actual cost.

</details>

---

### 8. Question

Examine the `SequentialChain` definition from `Pre-Read.md`:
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

**Which counts accurately describe `pipeline`? (Select all that apply)**

- [ ] **A.** `len(pipeline.chains) == 2`
- [ ] **B.** `len(pipeline.input_variables) == 1`
- [ ] **C.** `len(pipeline.output_variables) == 2`
- [ ] **D.** `len(summary_prompt.template) == 47`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `chains` contains 2 `LLMChain` objects (`summary_chain`, `quiz_chain`).
- **Option B (Correct):** `input_variables` contains 1 entry (`"transcript"`).
- **Option C (Correct):** `output_variables` contains 2 entries (`"summary"`, `"quiz"`).
- **Option D (Correct):** `"Summarise this lecture in 5 lines:\n{transcript}"` has 34 chars before `\n`, 1 `\n` char, and 12 chars in `"{transcript}"`: 34 + 1 + 12 = `47` characters.

</details>

---

### 9. Question

In Cell 15 of `Getting Started with LangChain.ipynb`, `chat_chain.invoke({"question": "What causes seasons on Earth?"})` returned:
```rust
Seasons on Earth are caused by the tilt of its axis as it orbits the Sun.
```

**What is the exact character length and word count of this string?**

- [ ] **A.** 73 characters and 16 words
- [ ] **B.** 72 characters and 15 words
- [ ] **C.** 73 characters and 15 words
- [ ] **D.** 75 characters and 16 words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Counting `"Seasons on Earth are caused by the tilt of its axis as it orbits the Sun."` gives `73` characters (including the trailing period) and `16` words (`Seasons`, `on`, `Earth`, `are`, `caused`, `by`, `the`, `tilt`, `of`, `its`, `axis`, `as`, `it`, `orbits`, `the`, `Sun.`).
- **Option B (Incorrect):** Both character count and word count are undercounted by 1.
- **Option C (Incorrect):** There are 16 words, not 15.
- **Option D (Incorrect):** 75 overcounts by 2 characters.

</details>

---

### 10. Question

Consider a `PromptTemplate` with 3 placeholders:
`p = PromptTemplate.from_template("Compare {item_a} and {item_b} for {audience} in {item_a} terms.")`
Notice `{item_a}` appears **twice** in the template string.

**What is `len(p.input_variables)`?**

- [ ] **A.** 3
- [ ] **B.** 4
- [ ] **C.** 2
- [ ] **D.** 1

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `PromptTemplate.from_template` extracts the *unique* variable names (`item_a`, `item_b`, `audience`), so `len(p.input_variables)` is `3` even though `{item_a}` is referenced twice.
- **Option B (Incorrect):** Repeated occurrences of `{item_a}` are deduplicated in `input_variables`.
- **Option C (Incorrect):** `{audience}` and `{item_b}` are distinct, giving 3 total.
- **Option D (Incorrect):** There are 3 unique placeholders, not 1.

</details>

---

### 11. Question

Look at Cell 16 of `Getting Started with LangChain.ipynb`:
```python
multi_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {persona}."),
    ("user", "Explain {topic} in one sentence."),
])
msgs = multi_template.format_messages(
    persona="patient elementary school teacher",
    topic="gravity",
)
```

**What is the sum of character lengths `len(msgs[0].content) + len(msgs[1].content)`?**

- [ ] **A.** 76
- [ ] **B.** 74
- [ ] **C.** 65
- [ ] **D.** 82

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `msgs[0].content` is `"You are a patient elementary school teacher."` (10 + 33 + 1 = 44 characters). `msgs[1].content` is `"Explain gravity in one sentence."` (8 + 7 + 17 = 32 characters). Total = 44 + 32 = `76`.
- **Option B (Incorrect):** 74 omits the two trailing periods (`44 + 32 - 2 = 74`).
- **Option C (Incorrect):** 65 is the system message length from Cell 12, not Cell 16.
- **Option D (Incorrect):** 82 is the length of Cell 7's formatted string.

</details>

---

### 12. Question

In Cell 26 of `Getting Started with LangChain.ipynb`, the `dish_fact_pipeline(dish)` function performs 2 sequential `.invoke(...)` calls (`ingredient_chain` then `fact_chain`). Suppose a test suite calls `dish_fact_pipeline` on a list of **15** dishes, and **every** dish runs cleanly without errors.

**How many total `ChatPromptTemplate` message objects are formatted across all 15 dishes? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `60`

#### Explanations:
- Each dish invokes 2 chains (`ingredient_chain` and `fact_chain`).
- Each chain's `ChatPromptTemplate` has 2 messages (`system` and `user`), so 1 dish formats 2 × 2 = 4 message objects.
- Across 15 dishes: 15 × 4 = `60` formatted message objects.

</details>

---

### 13. Question

Examine Cell 10 of `Getting Started with LangChain.ipynb`:
```rust
Photosynthesis is the process by which green plants, algae, and some bacteria convert sunlight, carbon dioxide, and water into glucose and oxygen, providing energy for themselves and oxygen for other living organisms.
```

**Which quantitative measurements of this output string are exact? (Select all that apply)**

- [ ] **A.** Total character length is 217 characters
- [ ] **B.** Total whitespace-separated word count is 32 words
- [ ] **C.** Number of commas (`,`) is 5
- [ ] **D.** Number of sentences (ending with `.`) is 2

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The string has exactly `217` characters.
- **Option B (Correct):** Splitting on whitespace yields `32` words.
- **Option C (Correct):** The commas appear after `plants`, `algae`, `sunlight`, `dioxide`, and `oxygen`—exactly `5` commas.
- **Option D (Incorrect):** It is a single sentence ending with 1 period, matching the prompt `"Write a one-sentence summary..."`.

</details>

---

### 14. Question

In `video_summary.md`, the manual `requests.post` approach requires approximately **12** lines of code per call site, whereas LangChain reduces each call flow to **3** lines after a shared **5**-line setup (`ChatOpenAI` + `StrOutputParser`).

**For an application containing 6 distinct LLM call sites, how many total lines are saved by switching from the raw `12`-line-per-site pattern (`72` lines) to the `5`-line setup + `6 × 3`-line LangChain pattern (`23` lines)?**

- [ ] **A.** 49 lines
- [ ] **B.** 54 lines
- [ ] **C.** 23 lines
- [ ] **D.** 44 lines

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Raw approach = 6 × 12 = 72 lines. LangChain approach = 5 + (6 × 3) = 23 lines. Savings = 72 − 23 = `49` lines.
- **Option B (Incorrect):** 54 omits the 5-line shared setup (`72 - 18 = 54`).
- **Option C (Incorrect):** 23 is the LangChain line count, not the savings.
- **Option D (Incorrect):** 44 miscalculates `72 - 23`.

</details>

---

### 15. Question

Suppose a `PromptTemplate` takes 2 variables (`{topic}` and `{level}`), and a developer tests **4** topics across **3** difficulty levels (every topic-level combination).

**How many distinct prompt strings are produced by calling `template.format(topic=t, level=l)` across all combinations?**

- [ ] **A.** 12
- [ ] **B.** 7
- [ ] **C.** 24
- [ ] **D.** 4

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cartesian product of 4 topics × 3 difficulty levels = `12` unique formatted prompt strings.
- **Option B (Incorrect):** `4 + 3 = 7` adds rather than multiplies combinations.
- **Option C (Incorrect):** `24` multiplies by 2 unnecessarily.
- **Option D (Incorrect):** `4` ignores the 3 difficulty levels.

</details>

---

### 16. Question

Look at Cell 17 of `Getting Started with LangChain.ipynb`:
```python
multi_template = ChatPromptTemplate.from_messages([
    ("system", "You are a {persona}."),
    ("user", "Explain {topic} in one sentence."),
])
result = multi_chain.invoke({
    "persona": "Aggressive sarcastic trainer",
    "topic": "class in object oriented programming "
})
```
Notice the trailing space inside `"class in object oriented programming "`.

**What is the exact character length of the formatted `HumanMessage.content` sent to the LLM in Cell 17?**

- [ ] **A.** 62
- [ ] **B.** 61
- [ ] **C.** 39
- [ ] **D.** 101

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"Explain "` (8) + `"class in object oriented programming "` (37, including the trailing space) + `" in one sentence."` (17) = 8 + 37 + 17 = `62` characters.
- **Option B (Incorrect):** 61 drops the trailing space inside `{topic}`.
- **Option C (Incorrect):** 39 is the length of the formatted system message `"You are a Aggressive sarcastic trainer."`.
- **Option D (Incorrect):** 101 is the combined sum of both messages (`39 + 62 = 101`).

</details>

---

### 17. Question

A developer executes a `story_pipeline` run where:
- `premise_chain` uses 95 input tokens and 45 output tokens
- `opening_line_chain` uses 155 input tokens and 50 output tokens

**What are the exact per-run token totals? (Select all that apply)**

- [ ] **A.** Total input tokens per run = 250
- [ ] **B.** Total output tokens per run = 95
- [ ] **C.** Total tokens (input + output) per run = 345
- [ ] **D.** Output tokens exceed input tokens because step 2 reads step 1's output

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Input tokens = 95 + 155 = `250`.
- **Option B (Correct):** Output tokens = 45 + 50 = `95`.
- **Option C (Correct):** Combined total = 250 + 95 = `345` tokens.
- **Option D (Incorrect):** 95 output tokens is smaller than 250 input tokens; reading step 1's output adds to step 2's *input* tokens, not output tokens.

</details>

---

### 18. Question

Inspect the Cell 0 package dependency tree in `Getting Started with LangChain.ipynb`:
- `langchain-core` version `1.6.12`
- `langchain-openai` version `1.7.2`
- `langchain` version `1.4.6`

**In a notebook with 27 total cells (1 markdown cell and 26 code cells), what percentage of the 26 code cells actually contain recorded `outputs` in the saved `.ipynb` file (where 13 code cells have outputs)?**

- [ ] **A.** 50.0%
- [ ] **B.** 48.15%
- [ ] **C.** 26.0%
- [ ] **D.** 53.85%

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Among the 26 code cells, 13 have recorded outputs: 13 / 26 = `50.0%`.
- **Option B (Incorrect):** 13 / 27 ≈ 48.15% divides by total cells (including the empty markdown cell) instead of the 26 code cells asked.
- **Option C (Incorrect):** 26% is unrelated to 13 / 26.
- **Option D (Incorrect):** 14 / 26 ≈ 53.85%.

</details>

---

### 19. Question

A Bengaluru ed-tech script processes **250** lecture transcripts through a 2-step `SequentialChain` (`summary_chain` -> `quiz_chain`). In 12% of the transcripts, `summary_chain` fails with an HTTP `429` rate limit on its *first* attempt and must be retried once (succeeding on the retry, with `quiz_chain` succeeding on its first attempt every time).

**How many total LLM API calls (initial attempts + retries) are made across all 250 transcripts? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `530`

#### Explanations:
- Base calls without retries: 250 transcripts × 2 chains = 500 calls.
- Number of transcripts requiring 1 retry on `summary_chain`: 12% of 250 = 0.12 × 250 = 30 retries.
- Total API calls: 500 + 30 = `530`.

</details>

---

### 20. Question

In Cell 23 of `Getting Started with LangChain.ipynb`, `premise_chain.invoke({"genre": "horror"})` returned:
```rust
A group of friends unwittingly awakens an ancient curse during a weekend retreat in a remote cabin, forcing them to confront their darkest secrets as they are hunted by a malevolent entity that feeds on their guilt.
```
This string has **215** characters. Next, Cell 21's `opening_line_template` injects `{premise}` into:
`"Given this story premise: \"{premise}\", write one compelling opening line for the story."`

**What is the exact character length of the formatted `HumanMessage.content` in Cell 24 (`len(filled_user_msg)`)?**

- [ ] **A.** 293
- [ ] **B.** 291
- [ ] **C.** 215
- [ ] **D.** 328

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"Given this story premise: \""` has 27 characters; `{premise}` has 215 characters; `'", write one compelling opening line for the story.'` has 51 characters. Total = 27 + 215 + 51 = `293` characters.
- **Option B (Incorrect):** 291 omits the 2 quotation marks `\"...\"` around `{premise}`.
- **Option C (Incorrect):** 215 is only the length of `premise` itself.
- **Option D (Incorrect):** 328 adds the 35-character system message (`"You are a creative writing assistant."`).

</details>

---

### 21. Question

A Hyderabad real-estate company implements the 3-step pipeline from `Pre-Read.md` Exercise 3:
1. `listing_chain`: raw property details -> polished English listing (300 input tokens, 80 output tokens)
2. `hindi_chain`: English listing -> Hindi translation (220 input tokens, 90 output tokens)
3. `social_chain`: translated listing -> social post (250 input tokens, 110 output tokens)

Assume OpenRouter pricing of `$0.15` per 1M input tokens and `$0.60` per 1M output tokens (`openai/gpt-4o-mini`).

**For 5,000 properties processed through all 3 steps, what is the total input token count, total output token count, and total USD cost? (Select all that apply)**

- [ ] **A.** Total input tokens = 3,850,000
- [ ] **B.** Total output tokens = 1,400,000
- [ ] **C.** Total cost = `$1.4175`
- [ ] **D.** Total cost = `$0.5775`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Input per property = 300 + 220 + 250 = 770 tokens. Across 5,000 properties: 5,000 × 770 = `3,850,000` input tokens.
- **Option B (Correct):** Output per property = 80 + 90 + 110 = 280 tokens. Across 5,000 properties: 5,000 × 280 = `1,400,000` output tokens.
- **Option C (Correct):** Cost = (3.85 × `$0.15`) + (1.40 × `$0.60`) = `$0.5775` + `$0.8400` = `$1.4175`.
- **Option D (Incorrect):** `$0.5775` is only the input token cost before adding `$0.84` for output tokens.

</details>

---

### 22. Question

Compare running 2,000 invocations of a 2-step `story_pipeline` (totaling 400 input tokens and 100 output tokens per pipeline run) on two models:
- **Model A (`openai/gpt-4o-mini`)**: `$0.15` / 1M input tokens, `$0.60` / 1M output tokens
- **Model B (larger flagship model)**: `$2.50` / 1M input tokens, `$10.00` / 1M output tokens

**What are the exact costs for Model A vs. Model B across all 2,000 runs, and what is the cost ratio (`Cost_B / Cost_A`)?**

- [ ] **A.** Model A = `$0.24`; Model B = `$4.00`; ratio = `16.67×`
- [ ] **B.** Model A = `$0.12`; Model B = `$2.00`; ratio = `16.67×`
- [ ] **C.** Model A = `$0.24`; Model B = `$4.00`; ratio = `10.00×`
- [ ] **D.** Model A = `$0.40`; Model B = `$6.00`; ratio = `15.00×`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total tokens across 2,000 runs = 800,000 input (0.8M) and 200,000 output (0.2M). Model A cost = (0.8 × `$0.15`) + (0.2 × `$0.60`) = `$0.12` + `$0.12` = `$0.24`. Model B cost = (0.8 × `$2.50`) + (0.2 × `$10.00`) = `$2.00` + `$2.00` = `$4.00`. Ratio = 4.00 / 0.24 = `16.67×`.
- **Option B (Incorrect):** `$0.12` and `$2.00` count only half the cost (input-only or output-only).
- **Option C (Incorrect):** 4.00 / 0.24 equals 16.67, not 10.00.
- **Option D (Incorrect):** Miscomputes token multipliers.

</details>

---

### 23. Question

Examine the two sequential pipelines from `Getting Started with LangChain.ipynb` and `Pre-Read.md`:
1. `story_pipeline` (Cell 25): 2 `ChatPromptTemplate` chains (`premise_chain`, `opening_line_chain`), returning a 3-key `dict` (`genre`, `premise`, `opening_line`).
2. `Pre-Read` `pipeline` (`SequentialChain` of `summary_chain` and `quiz_chain`): `summary_prompt` is a `PromptTemplate` (1 prompt block), `quiz_prompt` is a `ChatPromptTemplate` (2 messages), returning `transcript`, `summary`, and `quiz`.

Suppose each pipeline runs **10** times.

**Which quantitative comparisons across these 10 runs of each pipeline are accurate? (Select all that apply)**

- [ ] **A.** Both pipelines execute 20 LLM API calls across 10 runs
- [ ] **B.** `story_pipeline` formats 40 message objects across 10 runs (`2 messages × 2 chains × 10 runs`), whereas `Pre-Read` `pipeline` formats 10 plain string prompts + 20 message objects
- [ ] **C.** Both pipelines return dictionaries with 3 keys per run (30 key-value pairs across 10 runs)
- [ ] **D.** `Pre-Read` `pipeline` requires 40 LLM API calls across 10 runs because `SequentialChain` calls each `LLMChain` twice

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both pipelines have 2 sequential LLM steps, so 10 runs × 2 steps = 20 LLM API calls each.
- **Option B (Correct):** `story_pipeline` uses two 2-message `ChatPromptTemplate`s (4 messages/run × 10 = 40), while `Pre-Read` uses one `PromptTemplate` (1 string/run × 10 = 10) and one 2-message `ChatPromptTemplate` (2 messages/run × 10 = 20).
- **Option C (Correct):** `story_pipeline` returns `genre`, `premise`, `opening_line` (3 keys); `SequentialChain` returns `transcript`, `summary`, `quiz` (3 keys).
- **Option D (Incorrect):** `SequentialChain` executes each constituent `LLMChain` once per invocation, not twice.

</details>

---

### 24. Question

A developer builds a `dish_fact_pipeline` (Cell 26) and wraps it inside an outer loop that runs **8** dishes, where each dish generates an `ingredient` (averaging **2** words) and a `fact` (averaging **14** words). On **1** of the 8 dishes, the developer mistakenly puts `{item}` instead of `{ingredient}` in a second custom variant, causing Step 2 to crash *after* Step 1 succeeded, while the other **7** dishes use the valid pipeline.

**How many total words of LLM output (`ingredient` + `fact`) were generated across all 8 dish attempts before the script exited? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `114`

#### Explanations:
- Each of the 7 valid dishes completes both steps: 2 words (`ingredient`) + 14 words (`fact`) = 16 words per dish -> 7 × 16 = 112 words.
- The 8th dish completes Step 1 (`2` words for `ingredient`) before crashing at Step 2 (`{item}` mismatch).
- Total generated words: 112 + 2 = `114` words.

</details>

---

### 25. Question

Compare two implementations of a multi-topic explainer using `multi_chain = multi_template | llm | parser` (Cell 16):
- **Design X**: One shared `llm` and `parser`, invoking `multi_chain.invoke({"persona": p, "topic": t})` for **6** personas × **5** topics.
- **Design Y**: Raw `requests.post` script where `OPENROUTER_API_KEY`, `base_url`, and `model` (3 config lines) plus 9 request/parse lines are copied into **5** separate topic scripts, each running **6** personas sequentially.

**How many total LLM HTTP calls are made by Design X vs. Design Y?**

- [ ] **A.** Both Design X and Design Y make 30 HTTP calls
- [ ] **B.** Design X makes 11 HTTP calls; Design Y makes 30 HTTP calls
- [ ] **C.** Design X makes 30 HTTP calls; Design Y makes 60 HTTP calls
- [ ] **D.** Design X makes 1 HTTP call; Design Y makes 30 HTTP calls

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** LangChain removes code duplication (boilerplate), NOT the number of LLM API calls required for 6 personas × 5 topics = `30` completions; both designs send 30 HTTP requests to OpenRouter.
- **Option B (Incorrect):** `6 + 5 = 11` adds instead of multiplying combinations.
- **Option C (Incorrect):** Design Y sends 1 request per persona-topic pair (30), not 60.
- **Option D (Incorrect):** Calling `multi_chain.invoke(...)` for 30 pairs triggers 30 separate LLM calls.

</details>

---

### 26. Question

A 4-step sequential LangChain pipeline (`c1 -> c2 -> c3 -> c4`) runs **1,000** times using `openai/gpt-4o-mini` (`$0.15` per 1M input tokens, `$0.60` per 1M output tokens). Per run, the steps consume:
- `c1`: 180 input, 30 output tokens
- `c2`: 240 input, 50 output tokens
- `c3`: 290 input, 60 output tokens
- `c4`: 350 input, 80 output tokens

**What are the exact token totals and combined cost across all 1,000 runs?**

- [ ] **A.** 1,060,000 input tokens; 220,000 output tokens; `$0.2910` total cost
- [ ] **B.** 1,060,000 input tokens; 220,000 output tokens; `$0.1590` total cost
- [ ] **C.** 1,280,000 input tokens; 220,000 output tokens; `$0.3240` total cost
- [ ] **D.** 1,060,000 input tokens; 220,000 output tokens; `$0.1320` total cost

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Input per run = 180 + 240 + 290 + 350 = 1,060 -> × 1,000 = `1,060,000` (1.06M). Output per run = 30 + 50 + 60 + 80 = 220 -> × 1,000 = `220,000` (0.22M). Cost = (1.06 × `$0.15`) + (0.22 × `$0.60`) = `$0.159` + `$0.132` = `$0.2910`.
- **Option B (Incorrect):** `$0.1590` is only the input token cost.
- **Option C (Incorrect):** 1,280,000 adds output tokens to input tokens (1,060 + 220 = 1,280).
- **Option D (Incorrect):** `$0.1320` is only the output token cost.

</details>

---

### 27. Question

Suppose a `PromptTemplate` has **3** placeholders (`{a}`, `{b}`, `{c}`) and a `ChatPromptTemplate` has **4** messages (`system`, `human`, `ai`, `human`) with **5** unique placeholders (`{persona}`, `{history}`, `{topic}`, `{audience}`, `{tone}`).

**Compare the two templates quantitatively. (Select all that apply)**

- [ ] **A.** `PromptTemplate.format(...)` produces 1 `str`, while `ChatPromptTemplate.format_messages(...)` produces a `list` of 4 message objects
- [ ] **B.** The minimum dictionary passed to `ChatPromptTemplate.invoke(...)` has 2 more keys than the minimum dictionary passed to `PromptTemplate.invoke(...)` (`5 - 3 = 2`)
- [ ] **C.** Both templates make 1 LLM API call inside `.format(...)` / `.format_messages(...)`
- [ ] **D.** Piped into `| llm | parser`, each template results in 1 `str` returned by `.invoke(...)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `PromptTemplate.format` returns 1 string; `ChatPromptTemplate.format_messages` returns 1 message object per tuple (`4`).
- **Option B (Correct):** 5 required variables minus 3 required variables = `2` additional keys.
- **Option C (Incorrect):** `.format(...)` and `.format_messages(...)` are purely local formatting operations making 0 LLM API calls.
- **Option D (Correct):** When piped through `| llm | StrOutputParser()`, both templates yield 1 `str`.

</details>

---

### 28. Question

An ed-tech team builds a 3-step raw OpenRouter pipeline (`Step 1` costs `$0.001`/call, `Step 2` costs `$0.002`/call, `Step 3` costs `$0.004`/call). Because of a misspelled f-string variable (`{sumary}` instead of `{summary}`) inside Step 3, **20** consecutive runs succeed on Step 1 and Step 2 and crash locally right before sending Step 3.

**How much money was spent on completed Steps 1 and 2 across those 20 crashed runs?**

- [ ] **A.** `$0.06`
- [ ] **B.** `$0.14`
- [ ] **C.** `$0.08`
- [ ] **D.** `$0.02`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each failed run pays for Step 1 (`$0.001`) + Step 2 (`$0.002`) = `$0.003` before Python raises `NameError` prior to Step 3. Across 20 runs: 20 × `$0.003` = `$0.06`.
- **Option B (Incorrect):** `$0.14` assumes Step 3 (`$0.004`) also executed (`20 × $0.007`).
- **Option C (Incorrect):** `$0.08` equals 20 × `$0.004`.
- **Option D (Incorrect):** `$0.02` counts only Step 1.

</details>

---

### 29. Question

Consider two chains:
- `raw_chain = chat_template | llm` (no `StrOutputParser`)
- `str_chain = chat_template | llm | parser` (with `StrOutputParser`)

On a given query, the LLM responds with `"Gravity pulls objects together."` (30 characters, 4 words).

**Which statements accurately compare `r1 = raw_chain.invoke(x)` and `r2 = str_chain.invoke(x)`? (Select all that apply)**

- [ ] **A.** `len(r2) == 30` and `len(r2.split()) == 4`
- [ ] **B.** `len(r1.content) == 30` and `r1.content == r2`
- [ ] **C.** `r1` requires 1 extra attribute lookup (`.content`) to obtain the 30-character string
- [ ] **D.** `raw_chain` makes 0 LLM API calls whereas `str_chain` makes 1 LLM API call

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `StrOutputParser` returns the `str` directly: 30 characters, 4 words.
- **Option B (Correct):** `r1` is an `AIMessage` whose `.content` equals `r2`.
- **Option C (Correct):** Without `StrOutputParser`, callers must access `.content` on `r1`.
- **Option D (Incorrect):** Both chains include `llm` and therefore make 1 LLM API call each.

</details>

---

### 30. Question

Suppose a `ChatOpenAI` model uses `temperature=0.0` for an FAQ endpoint (averaging 120 input tokens, 35 output tokens per call) and `temperature=0.7` for `story_pipeline` (2 sequential calls averaging 150 input + 45 output tokens for step 1, and 200 input + 55 output tokens for step 2).

**If a service handles 1,000 FAQ requests and 1,000 `story_pipeline` requests, what is the ratio of total tokens processed by `story_pipeline` to total tokens processed by FAQ (`story_tokens / faq_tokens`)?**

- [ ] **A.** `2.90` (`450,000 / 155,000`)
- [ ] **B.** `2.00` (`310,000 / 155,000`)
- [ ] **C.** `1.61` (`250,000 / 155,000`)
- [ ] **D.** `3.25` (`503,750 / 155,000`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** FAQ tokens per request = 120 + 35 = 155 -> × 1,000 = 155,000. `story_pipeline` tokens per request = (150 + 45) + (200 + 55) = 195 + 255 = 450 -> × 1,000 = 450,000. Ratio = 450,000 / 155,000 ≈ `2.90`.
- **Option B (Incorrect):** `2.00` assumes both pipelines use identical tokens per call.
- **Option C (Incorrect):** `1.61` counts only Step 2 (`255`) or only input tokens.
- **Option D (Incorrect):** Overstates `story_pipeline` token count.

</details>

---

### 31. Question

A LangChain backend routes **1,200** incoming user requests: **65%** go to a single-step `chat_chain` (1 LLM call per request), and **35%** go to the 2-step `story_pipeline` (2 LLM calls per request).

**How many total LLM API calls are made across all 1,200 user requests? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1620`

#### Explanations:
- Single-step requests: 65% of 1,200 = 780 requests × 1 call = 780 calls.
- Two-step requests: 35% of 1,200 = 420 requests × 2 calls = 840 calls.
- Total LLM API calls: 780 + 840 = `1,620`.

</details>

---

### 32. Question

Look at the `Pre-Read.md` `SequentialChain` setup vs. a 3-step extension (adding `translate_chain` with `output_key="hindi_quiz"` reading `{quiz}`):
- Step 1: `summary_chain` (`{transcript}` -> `output_key="summary"`)
- Step 2: `quiz_chain` (`{summary}` -> `output_key="quiz"`)
- Step 3: `translate_chain` (`{quiz}` -> `output_key="hindi_quiz"`)

Suppose `SequentialChain` sets `input_variables=["transcript"]` and `output_variables=["summary", "quiz", "hindi_quiz"]`.

**How many total keys does the returned dictionary contain, and how many of those keys are newly produced by `LLMChain` steps rather than supplied as input?**

- [ ] **A.** 4 keys total (`transcript`, `summary`, `quiz`, `hindi_quiz`); 3 newly produced keys
- [ ] **B.** 3 keys total (`summary`, `quiz`, `hindi_quiz`); 3 newly produced keys
- [ ] **C.** 4 keys total; 4 newly produced keys
- [ ] **D.** 1 key total (`hindi_quiz`); 1 newly produced key

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `SequentialChain` returns the 1 input key (`"transcript"`) plus all 3 requested `output_variables` (`"summary"`, `"quiz"`, `"hindi_quiz"`), yielding 4 keys total, of which 3 were produced by the 3 `LLMChain`s.
- **Option B (Incorrect):** `SequentialChain` retains the input key `"transcript"` in its returned dict.
- **Option C (Incorrect):** `"transcript"` was supplied by the caller, not generated by an `LLMChain`.
- **Option D (Incorrect):** All 3 `output_variables` plus `"transcript"` are returned.

</details>

---

### 33. Question

In `Getting Started with LangChain.ipynb`, compare the length of the `premise` outputs from Cell 23 (`"horror"`) and Cell 25 (`"mystery"`):
- Cell 23 (`horror` premise): **215** characters, **37** words
- Cell 25 (`mystery` premise): **232** characters, **41** words

**What is the exact difference in characters and words between the mystery premise and the horror premise (`mystery - horror`)?**

- [ ] **A.** +17 characters and +4 words
- [ ] **B.** +15 characters and +4 words
- [ ] **C.** +17 characters and +3 words
- [ ] **D.** −17 characters and −4 words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Character difference: 232 − 215 = `+17` characters. Word difference: 41 − 37 = `+4` words.
- **Option B (Incorrect):** 232 − 215 = 17, not 15.
- **Option C (Incorrect):** 41 − 37 = 4, not 3.
- **Option D (Incorrect):** The mystery premise is longer, so `mystery - horror` is positive, not negative.

</details>

---

### 34. Question

Consider a developer refactoring **10** different prompt tasks from raw `requests.post` (12 lines per call + 4 repeated config lines across 4 modules) into LangChain LCEL (1 shared 5-line `ChatOpenAI` + `StrOutputParser` setup + 3 lines per chain definition/invocation).

**Which counts hold true after refactoring? (Select all that apply)**

- [ ] **A.** Raw codebase total = 136 lines (`10 × 12 + 4 × 4`)
- [ ] **B.** Refactored LangChain codebase total = 35 lines (`5 + 10 × 3`)
- [ ] **C.** Net lines removed = 101 lines (`136 - 35`)
- [ ] **D.** Number of `ChatOpenAI` instances increases from 4 to 10

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `(10 × 12) + (4 × 4) = 120 + 16 = 136` lines.
- **Option B (Correct):** `5 + (10 × 3) = 5 + 30 = 35` lines.
- **Option C (Correct):** `136 - 35 = 101` lines saved.
- **Option D (Incorrect):** Refactoring consolidates `ChatOpenAI` down to `1` shared instance, not 10.

</details>

---

### 35. Question

Suppose a `ChatPromptTemplate` has 2 messages (`system`, `user`) and 2 placeholders (`{persona}`, `{topic}`). You invoke `multi_chain = multi_template | llm | parser` across **5** personas and **4** topics, EXCEPT for **3** pairs where you accidentally pass `{"persona": p, "Topic": t}` (capital `T` in `"Topic"`).

**Assuming `llm.invoke` only executes when template formatting succeeds, how many actual OpenRouter API calls are sent before or across those 20 attempted runs (assuming errors are caught in a `try/except` per pair)?**

- [ ] **A.** 17
- [ ] **B.** 20
- [ ] **C.** 3
- [ ] **D.** 0

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Total pairs = 5 × 4 = 20. Template formatting happens *before* calling `llm` inside `multi_template | llm | parser`. Because `"Topic"` does not match case-sensitive `{topic}`, the 3 malformed pairs raise `KeyError` locally at `multi_template` without ever calling OpenRouter, leaving 20 − 3 = `17` API calls.
- **Option B (Incorrect):** The 3 pairs with `"Topic"` fail locally before reaching `llm`.
- **Option C (Incorrect):** 3 is the number of failed pairs, not successful API calls.
- **Option D (Incorrect):** The 17 valid pairs run normally when each pair's error is caught.

</details>

---

### 36. Question

Trace Cells 12–14 of `Getting Started with LangChain.ipynb`:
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
```

**What does `filled_message[1].type` evaluate to, and what is `len(filled_message)`?**

- [ ] **A.** `filled_message[1].type == "human"` and `len(filled_message) == 2`
- [ ] **B.** `filled_message[1].type == "user"` and `len(filled_message) == 2`
- [ ] **C.** `filled_message[1].type == "HumanMessage"` and `len(filled_message) == 2`
- [ ] **D.** `filled_message[1].type == "human"` and `len(filled_message) == 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 13 prints `human - What causes seasons on Earth?` for index 1 (`HumanMessage`), and Cell 14 shows a 2-element list `[SystemMessage(...), HumanMessage(...)]`.
- **Option B (Incorrect):** Even though `("user", ...)` was supplied in Cell 12, LangChain assigns `.type == "human"` on `HumanMessage`.
- **Option C (Incorrect):** `HumanMessage` is the class name; `.type` is `"human"`.
- **Option D (Incorrect):** Index 0 is `SystemMessage` and index 1 is `HumanMessage`, so `len(filled_message)` is `2`.

</details>

---

### 37. Question

Trace Cell 3 through Cell 5 of `Getting Started with LangChain.ipynb`:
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

**Which statements accurately trace these cells' runtime objects and outputs? (Select all that apply)**

- [ ] **A.** `llm.model_name` evaluates to `"openai/gpt-4o-mini"`
- [ ] **B.** `isinstance(response.content, str)` is `True`
- [ ] **C.** `response.content.split()[0]` evaluates to `"Hello!"`
- [ ] **D.** `response` itself is a `str` of length 25

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 3 prints `LLM object created: openai/gpt-4o-mini`.
- **Option B (Correct):** `response` is an `AIMessage`, and `response.content` is a `str` (`"Hello! How are you today?"`).
- **Option C (Correct):** The first whitespace-separated word of `"Hello! How are you today?"` is `"Hello!"`.
- **Option D (Incorrect):** `response` is an `AIMessage` object, whereas `response.content` is the 25-character `str`.

</details>

---

### 38. Question

Trace the execution of `Getting Started with LangChain.ipynb` from Cell 19 to Cell 24 when executed sequentially in a **brand-new Python kernel**:
- Cell 19 defines `premise_template`
- Cell 20 defines `premise_chain = premise_template | llm | parser`
- Cell 21 defines `opening_line_template`
- Cell 22 defines `opening_line_chain = opening_line_template | llm | parser`
- Cell 23 runs `premise = premise_chain.invoke({"genre": "horror"})`
- Cell 24 runs `opening = opening_line.invoke({"premise": premise})`

**At which cell index does execution crash in a fresh kernel, and what is the exact exception type?**

- [ ] **A.** Cell 24 raises `NameError` (`name 'opening_line' is not defined`)
- [ ] **B.** Cell 22 raises `AttributeError`
- [ ] **C.** Cell 23 raises `KeyError`
- [ ] **D.** Cell 24 raises `KeyError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 22 binds `opening_line_chain`, not `opening_line`. Therefore Cell 23 succeeds (1 LLM call), and Cell 24 immediately raises `NameError: name 'opening_line' is not defined` before making a second LLM call.
- **Option B (Incorrect):** Cell 22 is valid LCEL pipe syntax.
- **Option C (Incorrect):** Cell 23 passes `{"genre": "horror"}`, matching `{genre}` in `premise_template`.
- **Option D (Incorrect):** The lookup of the undefined variable `opening_line` fails with `NameError` before `.invoke(...)` is ever called.

</details>

---

### 39. Question

Trace Cell 26 of `Getting Started with LangChain.ipynb` once all `___` blanks are filled correctly (`dish="margherita pizza"`), assuming Step 1 (`ingredient_chain`) returns `"tomatoes"`:
- Step 1 (`ingredient_template`):
  - `"system"`: `"You are a helpful cooking assistant."`
  - `"user"`: `"Name exactly one key ingredient needed to cook {dish}. Reply with only the ingredient name."`
- Step 2 (`fact_template`):
  - `"system"`: `"You are a helpful cooking assistant."`
  - `"user"`: `"Give one short, fun fact about {ingredient}."`

**What is the sum of the character lengths of all 4 formatted message `content` strings sent across Step 1 and Step 2 combined? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `213`

#### Explanations:
- Step 1 system (`"You are a helpful cooking assistant."`): 36 characters.
- Step 1 user (`"Name exactly one key ingredient needed to cook margherita pizza. Reply with only the ingredient name."`): 101 characters.
- Step 2 system (`"You are a helpful cooking assistant."`): 36 characters.
- Step 2 user (`"Give one short, fun fact about tomatoes."`): 40 characters.
- Total: 36 + 101 + 36 + 40 = `213` characters.

</details>

---

### 40. Question

Trace Cell 25 of `Getting Started with LangChain.ipynb`:
```python
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    opening_line = opening_line_chain.invoke({"premise": premise})
    return {"genre": genre, "premise": premise, "opening_line": opening_line}

result = story_pipeline("mystery")
```
In the notebook's recorded output:
- `result['premise']` starts with `'When a reclusive author is found dead in her locked study...'` (232 chars, 41 words)
- `result['opening_line']` starts with `'The moment the door creaked open to reveal the lifeless body of the reclusive author...'` (244 chars, 43 words)

**What do `len(result)` and `list(result.keys())[-1]` evaluate to?**

- [ ] **A.** `len(result) == 3` and `list(result.keys())[-1] == "opening_line"`
- [ ] **B.** `len(result) == 2` and `list(result.keys())[-1] == "opening_line"`
- [ ] **C.** `len(result) == 3` and `list(result.keys())[-1] == "premise"`
- [ ] **D.** `len(result) == 483` and `list(result.keys())[-1] == "opening_line"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `result` is a dictionary with 3 keys (`"genre"`, `"premise"`, `"opening_line"`), so `len(result) == 3` and the final key (`[-1]`) is `"opening_line"`.
- **Option B (Incorrect):** `"genre"` is also a key in `result`, making length 3, not 2.
- **Option C (Incorrect):** `"premise"` is at index 1 (`[-2]`), not index `-1`.
- **Option D (Incorrect):** `len(result)` counts dictionary keys (`3`), not character lengths (`483`).

</details>

---

### 41. Question

Trace this slight variation of Cell 1 of `Getting Started with LangChain.ipynb`:
```python
import os
try:
    from google.colab import userdata
    OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
except Exception:
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY not found in environment.")
```
Suppose the code runs on a local Windows machine (where `google.colab` is NOT installed) and `os.environ["OPENROUTER_API_KEY"] = "sk-or-test-123"`.

**Trace which lines execute and what `len(OPENROUTER_API_KEY)` equals at the end of the cell.**

- [ ] **A.** `from google.colab import userdata` raises `ModuleNotFoundError`, `except Exception:` catches it, `OPENROUTER_API_KEY` is assigned `"sk-or-test-123"`, `if not OPENROUTER_API_KEY:` is `False`, and `len(OPENROUTER_API_KEY) == 14`
- [ ] **B.** `from google.colab import userdata` crashes the cell immediately because `ModuleNotFoundError` is not a subclass of `Exception`
- [ ] **C.** `ValueError` is raised even though `os.environ["OPENROUTER_API_KEY"]` is set
- [ ] **D.** `OPENROUTER_API_KEY` becomes `None` and `len(OPENROUTER_API_KEY)` raises `TypeError`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `ModuleNotFoundError` inherits from `ImportError` -> `Exception`, so `except Exception:` catches it and reads `"sk-or-test-123"` (length `14`) from `os.environ.get(...)`.
- **Option B (Incorrect):** `ModuleNotFoundError` IS a subclass of `Exception` in Python.
- **Option C (Incorrect):** Since `"sk-or-test-123"` is non-empty (truthy), `if not OPENROUTER_API_KEY:` is `False`.
- **Option D (Incorrect):** `os.environ.get("OPENROUTER_API_KEY")` returns `"sk-or-test-123"`, not `None`.

</details>

---

### 42. Question

Trace this code snippet from `5. Getting Started with LangChain_Notes.md`:
```python
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    opening_line = opening_line_chain.invoke({"premise": premise})
    print("Genre:", genre)
    print("Premise:", premise)
    print("Opening line:", opening_line)

result = story_pipeline("mystery")
```

**How many lines are printed to stdout, and what is `type(result).__name__`?**

- [ ] **A.** 3 lines printed (assuming single-line outputs); `type(result).__name__ == "NoneType"`
- [ ] **B.** 3 lines printed; `type(result).__name__ == "dict"`
- [ ] **C.** 2 lines printed; `type(result).__name__ == "str"`
- [ ] **D.** 1 line printed; `type(result).__name__ == "tuple"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are 3 `print(...)` calls (`Genre:`, `Premise:`, `Opening line:`), and because the function has no `return` statement, Python returns `None` (`type(None).__name__ == "NoneType"`).
- **Option B (Incorrect):** Only the notebook Cell 25 version returns a `dict`; the Notes version prints and returns `None`.
- **Option C (Incorrect):** There are 3 `print` statements, and `result` is `None`.
- **Option D (Incorrect):** `video_summary.md` returns a 2-tuple (`return premise, opening_line`), whereas the Notes version returns `None`.

</details>

---

### 43. Question

Compare the return values of `story_pipeline("mystery")` across the **three** versions appearing in our source files:
1. `5. Getting Started with LangChain_Notes.md`: prints 3 lines, no `return` statement
2. `video_summary.md`: `return premise, opening_line`
3. `Getting Started with LangChain.ipynb` (Cell 25): `return {"genre": genre, "premise": premise, "opening_line": opening_line}`

**Which statements accurately trace the return types and lengths across these three versions? (Select all that apply)**

- [ ] **A.** Version 1 returns `None`
- [ ] **B.** Version 2 returns a `tuple` of length `2` (`len(res) == 2`)
- [ ] **C.** Version 3 returns a `dict` of length `3` (`len(res) == 3`)
- [ ] **D.** All three versions execute 3 LLM calls per call to `story_pipeline("mystery")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** No `return` statement in Python yields `None`.
- **Option B (Correct):** `return premise, opening_line` packs a 2-element `tuple`.
- **Option C (Correct):** `return {"genre": ..., "premise": ..., "opening_line": ...}` returns a 3-key `dict`.
- **Option D (Incorrect):** All three versions execute `2` LLM calls (`premise_chain` and `opening_line_chain`), not 3.

</details>

---

### 44. Question

Trace Cell 24's recorded output in `Getting Started with LangChain.ipynb`:
```rust
The sun dipped below the horizon, casting long shadows over the cabin as laughter echoed through the trees, blissfully unaware that the ground beneath them was stained with secrets waiting to be unearthed.
```

**What are the exact character length and word count of this recorded opening line?**

- [ ] **A.** 205 characters and 33 words
- [ ] **B.** 215 characters and 37 words
- [ ] **C.** 205 characters and 32 words
- [ ] **D.** 198 characters and 33 words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Counting every character in Cell 24's output gives `205` characters, and splitting on whitespace yields `33` words.
- **Option B (Incorrect):** 215 characters and 37 words belong to Cell 23's *premise*, not Cell 24's opening line.
- **Option C (Incorrect):** There are 33 words, not 32.
- **Option D (Incorrect):** 198 undercounts by 7 characters.

</details>

---

### 45. Question

Trace the `Pre-Read.md` Section 2e "Before (broken)" script:
```python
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

**Which execution trace statements are true when this script runs in a fresh Python session? (Select all that apply)**

- [ ] **A.** Call 1 (`r1`) completes and returns a response over OpenRouter before any error occurs
- [ ] **B.** `summary` is assigned a `str` from `r1.choices[0].message.content`
- [ ] **C.** Before Call 2 (`r2`) is sent, Python evaluates the f-string `{sumary}` and raises `NameError`
- [ ] **D.** Both `r1` and `r2` complete over OpenRouter and `r2` returns an empty quiz

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `r1` has no typos (`transcript` is defined), so the first paid API call executes completely.
- **Option B (Correct):** `summary = r1.choices[0].message.content` succeeds and stores the summary string.
- **Option C (Correct):** Evaluating the argument `messages=[...]` for `r2` triggers `NameError` on `sumary` before `client.chat.completions.create` is invoked a second time.
- **Option D (Incorrect):** `r2` is never sent to OpenRouter because the local `NameError` aborts execution first.

</details>

---

### 46. Question

Trace Cell 16 of `Getting Started with LangChain.ipynb` when `result` is:
```rust
Gravity is the force that pulls objects toward each other, keeping us grounded on Earth and causing things to fall when dropped.
```

**What do `len(result)` and `len(result.split())` evaluate to?**

- [ ] **A.** `len(result) == 128` and `len(result.split()) == 22`
- [ ] **B.** `len(result) == 127` and `len(result.split()) == 21`
- [ ] **C.** `len(result) == 128` and `len(result.split()) == 21`
- [ ] **D.** `len(result) == 76` and `len(result.split()) == 22`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The string has `128` characters (including comma and period) and `22` whitespace-separated words.
- **Option B (Incorrect):** Undercounts both characters and words by 1.
- **Option C (Incorrect):** Word count is 22, not 21.
- **Option D (Incorrect):** 76 is the total length of Cell 16's formatted *prompt* messages (`44 + 32`), not its output.

</details>

---

### 47. Question

In Cell 25 of `Getting Started with LangChain.ipynb`, `result = story_pipeline("mystery")` returns a dictionary containing:
- `len(result["genre"]) == 7` (`"mystery"`)
- `len(result["premise"]) == 232`
- `len(result["opening_line"]) == 244`

**What is the total character count across all three dictionary values (`sum(len(v) for v in result.values())`)? (Enter a whole number)**

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `483`

#### Explanations:
- `len("mystery")` = 7
- `len(result["premise"])` = 232
- `len(result["opening_line"])` = 244
- Total = 7 + 232 + 244 = `483` characters.

</details>

---

### 48. Question

Trace what happens if a developer modifies Cell 9 of `Getting Started with LangChain.ipynb` to omit `parser`:
```python
chain = template | llm
result = chain.invoke({"topic": "photosynthesis"})
```
and then runs `print(type(result).__name__, len(result.content))` assuming `llm` returns the exact 217-character sentence from Cell 10.

**What is printed?**

- [ ] **A.** `AIMessage 217`
- [ ] **B.** `str 217`
- [ ] **C.** `dict 217`
- [ ] **D.** `AttributeError` is raised because `AIMessage` has no `.content`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without `StrOutputParser()`, `template | llm` returns an `AIMessage` instance (`type(result).__name__ == "AIMessage"`) whose `.content` attribute holds the 217-character `str`.
- **Option B (Incorrect):** `str` would only appear if `| parser` were included, in which case `result.content` would fail with `AttributeError`.
- **Option C (Incorrect):** `ChatOpenAI` returns `AIMessage`, not `dict`.
- **Option D (Incorrect):** `AIMessage` specifically exposes `.content` (as used in Cell 5).

</details>

---

### 49. Question

Trace the two sequential `PromptTemplate` / `ChatPromptTemplate` exercises from `Getting Started with LangChain.ipynb`:
- Cell 7: `filled = template.format(topic="photosynthesis")`
- Cell 13: `filled_message = chat_template.format_messages(question="What causes seasons on Earth?")`

**Which expressions evaluate to `True`? (Select all that apply)**

- [ ] **A.** `isinstance(filled, str)` is `True`
- [ ] **B.** `isinstance(filled_message, list)` is `True`
- [ ] **C.** `filled.endswith("photosynthesis")` is `True`
- [ ] **D.** `filled_message[0].content.startswith("What causes")` is `True`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `PromptTemplate.format` returns a `str`.
- **Option B (Correct):** `ChatPromptTemplate.format_messages` returns a `list`.
- **Option C (Correct):** `filled` is `"Write a one-sentence summary of the following topic for a beginner: photosynthesis"`, which ends with `"photosynthesis"`.
- **Option D (Incorrect):** Index `0` is the `SystemMessage` (`"You are a concise assistant..."`), while index `1` (`HumanMessage`) starts with `"What causes"`.

</details>

---

### 50. Question

Trace a full end-to-end run of `Getting Started with LangChain.ipynb` from Cell 0 to Cell 25 (with Cell 24 fixed to `opening_line_chain.invoke(...)`), counting:
- `N_live_calls`: total live LLM API calls executed in Cells 0–25
- `N_saved_out_cells`: total code cells in the saved `.ipynb` (Cells 0–26) that have non-empty `outputs`
- `N_blanks_cell26`: total `___` blanks left in Cell 26

**Which triple `(N_live_calls, N_saved_out_cells, N_blanks_cell26)` is completely exact?**

- [ ] **A.** `(9, 13, 13)`
- [ ] **B.** `(8, 13, 13)`
- [ ] **C.** `(9, 14, 12)`
- [ ] **D.** `(7, 12, 13)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):**
  - `N_live_calls = 9`: Cell 4 (1) + Cell 9 (1) + Cell 15 (1) + Cell 16 (1) + Cell 17 (1) + Cell 23 (1) + Cell 24 (1) + Cell 25 `story_pipeline` (2) = `9`.
  - `N_saved_out_cells = 13`: Cells 0, 3, 5, 7, 10, 13, 14, 15, 16, 17, 23, 24, 25 = `13` cells with recorded outputs.
  - `N_blanks_cell26 = 13`: 3 in `ChatOpenAI` + 3 in `ingredient_chain` + 3 in `fact_chain` + 2 in `ingredient = ...` + 2 in `fact = ...` = `13`.
- **Option B (Incorrect):** `8` forgets that Cell 25 (`story_pipeline`) makes 2 LLM calls, not 1.
- **Option C (Incorrect):** Cell 26 has no output (`13` output cells, not 14) and `13` blanks (not 12).
- **Option D (Incorrect):** Undercounts both live calls and output-bearing cells.

</details>
