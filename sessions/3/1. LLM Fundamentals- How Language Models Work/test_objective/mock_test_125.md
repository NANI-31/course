# Mock Test (125 Questions) — LLM Fundamentals: How Language Models Work

---

### 1. Question

In the acronym GPT (Generative Pre-trained Transformer), what does "Generative" specifically mean in the context of how an LLM responds to a prompt?

- [ ] **A.** The model queries a hidden database and retrieves the closest pre-written document.
- [ ] **B.** The model creates net-new output text based on learned probabilistic patterns rather than retrieving stored answers.
- [ ] **C.** The model generates its own labeled training dataset before answering each user query.
- [ ] **D.** The model compiles user prompts into executable classical ML models at runtime.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** An LLM does not search a database or lookup table for pre-written snippets during standard inference.
- **Option B (Correct):** "Generative" means the model synthesizes brand-new content (such as an email that did not exist before) one token at a time using probabilistic patterns learned during pre-training.
- **Option C (Incorrect):** Pre-training happens once before deployment; the model does not generate a new labeled training dataset per prompt.
- **Option D (Incorrect):** LLMs are already pre-trained neural architectures and do not compile classical ML models at runtime.

</details>

---

### 2. Question

What is the single core mechanical operation an LLM performs repeatedly to produce an entire paragraph of text?

- [ ] **A.** Classifying the entire prompt into one fixed category from Module 2.
- [ ] **B.** Predicting a probability distribution over the next token, picking one token, appending it to the sequence, and repeating.
- [ ] **C.** Translating the prompt into SQL and fetching matching facts from an internal warehouse.
- [ ] **D.** Predicting the entire output paragraph in a single non-sequential forward pass.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Classical ML classifiers output a single label or class; LLMs generate a sequence of tokens.
- **Option B (Correct):** An LLM is fundamentally an autoregressive next-token predictor: it predicts a distribution over the vocabulary, selects a token, appends it to the input sequence, and loops until done.
- **Option C (Incorrect):** Base LLMs store knowledge in parameters rather than querying a SQL data warehouse.
- **Option D (Incorrect):** While input tokens are processed in parallel, output tokens are generated sequentially one at a time.

</details>

---

### 3. Question

Which of the following statements accurately explain why models like Llama 2 7B or frontier models are called "Large" Language Models? (Select all that apply.)

- [ ] **A.** They contain billions to over a trillion learnable parameters (weights and biases), compared to just 3 parameters in a simple 2-feature linear regression.
- [ ] **B.** They are pre-trained on massive corpora of text spanning web pages, books, and code.
- [ ] **C.** They require users to upload at least 7 billion labeled rows before calling the API.
- [ ] **D.** Their billions of parameters encode grammar, factual patterns, and reasoning heuristics learned during pre-training.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** "7B" stands for 7 billion parameters (7 × 10⁹), and frontier models reach ~1.5 trillion parameters, vastly exceeding classical models like `Y = β₀ + β₁X₁ + β₂X₂` (3 parameters).
- **Option B (Correct):** "Large" refers to both parameter count and the enormous scale of pre-training data.
- **Option C (Incorrect):** LLMs arrive pre-trained; users do not upload billions of labeled rows to use them.
- **Option D (Correct):** Knowledge and linguistic capabilities are encoded across those billions of trained parameters.

</details>

---

### 4. Question

How does a classical ML model from Module 2 (e.g., Logistic Regression or Random Forest) fundamentally differ from an LLM? (Select all that apply.)

- [ ] **A.** You train a classical ML model yourself on your own labeled `(X, y)` dataset for one specific task, whereas an LLM arrives already pre-trained and is steered mainly via prompts.
- [ ] **B.** Classical ML models output a single label, number, or probability per input, whereas an LLM outputs a sequence of tokens generated one at a time.
- [ ] **C.** Classical ML models generally offer higher interpretability (coefficients, feature importances), whereas LLMs behave largely as black boxes.
- [ ] **D.** An LLM is strictly superior to classical ML on every structured, labeled prediction task regardless of cost or latency.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Classical ML requires training on your task-specific labeled dataset; LLMs are pre-trained generalist models redirected via prompting.
- **Option B (Correct):** Classical ML produces a direct prediction (e.g., `predict_proba()`), while LLMs autoregressively generate token sequences.
- **Option C (Correct):** Coefficients and tree splits make classical models much more interpretable than multi-billion-parameter LLMs.
- **Option D (Incorrect):** For clean, structured, labeled tasks, classical ML is often cheaper, faster, deterministic, and more accurate than an LLM.

</details>

---

### 5. Question

Which statement best describes the relationship between words and tokens in modern LLMs?

- [ ] **A.** One token always equals exactly one English word.
- [ ] **B.** Every individual character is always treated as its own separate token regardless of frequency.
- [ ] **C.** Tokenizers split text into subword units from a fixed vocabulary, so common short words may be 1 token while long, rare, or misspelled words split into multiple subword tokens.
- [ ] **D.** Tokens are assigned only to nouns and verbs, while punctuation marks are discarded before input.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A single long word like `"accountability"` can split into multiple tokens (`"account"` + `"ability"`), and `"tokenization"` splits into subwords.
- **Option B (Incorrect):** Subword tokenizers like BPE merge frequent character pairs into multi-character chunks, falling back to individual characters only for unfamiliar parts.
- **Option C (Correct):** Subword tokenization uses a fixed vocabulary of frequent words and subword pieces, enabling models to process rare, technical, or unseen words without failing.
- **Option D (Incorrect):** Punctuation (like `.` or `?`) and whitespace are also tokenized and assigned token IDs.

</details>

---

### 6. Question

What is the role of a token ID inside an LLM's vocabulary?

- [ ] **A.** It stores the semantic meaning and grammatical part-of-speech of the word in numerical form.
- [ ] **B.** It acts purely as a unique integer index (like a student roll number) pointing to a row in the vocabulary and embedding table.
- [ ] **C.** It measures the exact probability of that token appearing next in the sentence.
- [ ] **D.** It represents the position index (1st, 2nd, 3rd) of the token inside the current prompt.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Token IDs are arbitrary lookup indexes, not semantic vectors; meaning is captured by embeddings.
- **Option B (Correct):** Just like a student's roll number, a token ID carries no intrinsic meaning—it uniquely identifies the token in the vocabulary so its embedding vector can be looked up.
- **Option C (Incorrect):** Probabilities are produced later via dot products and softmax over the context-aware representation.
- **Option D (Incorrect):** Sequence position is added separately via positional embeddings, not via the vocabulary token ID.

</details>

---

### 7. Question

Why does Byte-Pair Encoding (BPE) enable an LLM to handle words it has never seen during training (such as `"slowest"` or `"tokenization"`)?

- [ ] **A.** It replaces any unseen word with a single generic `<UNKNOWN>` symbol and skips it.
- [ ] **B.** It dynamically downloads an external dictionary from the internet at inference time.
- [ ] **C.** It decomposes the unseen word into previously learned subword chunks (e.g., `'token'`, `'lo'`, `'we'`, `'st</w>'`) and falls back to individual characters for unfamiliar remainders.
- [ ] **D.** It hashes the unseen word's ASCII bytes directly into the model's output softmax layer.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Subword BPE avoids collapsing unseen words into a single unknown symbol by splitting them into smaller known units.
- **Option B (Incorrect):** Tokenization uses a fixed pre-trained vocabulary and merge rules; it does not query the internet.
- **Option C (Correct):** As demonstrated in the Pre-Reads, BPE reuses learned frequent subwords and falls back to single characters for any unmerged remainder.
- **Option D (Incorrect):** Token IDs map to learned embedding vectors, not directly hashed into the softmax output layer.

</details>

---

### 8. Question

Which of the following statements about token embeddings and vector arithmetic are true? (Select all that apply.)

- [ ] **A.** Token embeddings map each discrete token ID into a continuous multi-dimensional vector of numbers.
- [ ] **B.** Words with related or analogous meanings occupy structured geometric relationships, famously illustrated by `king - man + woman ≈ queen`.
- [ ] **C.** You typically need at least ~50 dimensions (and 4,096+ in frontier LLMs) to represent word semantics effectively; higher dimensions improve accuracy at higher compute cost.
- [ ] **D.** A 2-dimensional embedding space is sufficient for frontier LLMs because it eliminates computational complexity.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Embeddings convert arbitrary integer token IDs into meaningful numerical vectors.
- **Option B (Correct):** Semantic relationships appear as vector directions and offsets, such as `king - man + woman ≈ queen`.
- **Option C (Correct):** The Notes explain that educational embeddings use ~50–300 dimensions (minimum ~50 for good representation) while production LLMs use 4,096+, trading higher compute for better accuracy.
- **Option D (Incorrect):** 2D embeddings are only for visual intuition; real language nuance requires dozens to thousands of dimensions.

</details>

---

### 9. Question

Why must positional embeddings be added to token embeddings before self-attention?

- [ ] **A.** Because token embeddings alone contain no information about where each token appears in the sequence, even though word order changes meaning (e.g., `"Dog bites man"` vs `"Man bites dog"`).
- [ ] **B.** Because positional embeddings convert probabilities back into readable text strings.
- [ ] **C.** Because positional embeddings compress conversation history once the context window overflows.
- [ ] **D.** Because without positional embeddings, softmax probabilities would sum to more than 1.0.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Natural language is sequential; without positional embeddings, `"What is the capital of India"` and `"India capital of what is"` would have the same bag of token embeddings without order awareness.
- **Option B (Incorrect):** Decoding converts token IDs back into text strings; positional embeddings encode sequence order.
- **Option C (Incorrect):** Context overflow drops old tokens rather than compressing them via positional embeddings.
- **Option D (Incorrect):** Softmax always normalizes probabilities to sum to 1.0 regardless of positional embeddings.

</details>

---

### 10. Question

What is the primary function of the self-attention mechanism (introduced in *"Attention Is All You Need"*, 2017) in the LLM next-token prediction pipeline?

- [ ] **A.** It splits raw strings into subword token IDs based on pair frequencies.
- [ ] **B.** It analyzes relationships across all position-aware token embeddings in the sequence to produce a single context-aware embedding capturing the whole prompt's meaning.
- [ ] **C.** It enforces a hard cutoff on cumulative token probabilities using a threshold `p`.
- [ ] **D.** It resets the model's weights after every user turn so no previous context leaks.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Splitting raw strings into subwords is the job of the tokenizer (Step 1).
- **Option B (Correct):** Self-attention mixes the position-aware embeddings across the sequence—for example linking `"capital"` and `"India"`—to produce a context-aware vector of the same embedding dimension.
- **Option C (Incorrect):** Cumulative probability truncation is Top-P (nucleus) sampling during decoding.
- **Option D (Incorrect):** Model weights are static during inference; statelessness comes from not retaining prior turns unless resent in the prompt.

</details>

---

### 11. Question

In Step 5 of the LLM pipeline (from context-aware embedding to predicted token), what is the exact sequence of operations?

- [ ] **A.** Decode token IDs → compute positional embeddings → run BPE merges → apply softmax.
- [ ] **B.** Compute dot products between the context-aware embedding and every vocabulary token's embedding → apply softmax to get probabilities → select a token → decode the token ID to text.
- [ ] **C.** Apply softmax to token IDs → add positional embeddings → compute dot products → run self-attention.
- [ ] **D.** Multiply logits by `top_p` → compute dot products → train parameters via gradient descent → output text.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decoding happens at the end of the step, and BPE/positional embeddings occur at the start.
- **Option B (Correct):** As shown in the Notes pipeline diagram, the context-aware embedding is projected via dot product against every vocabulary embedding, normalized with softmax, sampled/selected, and decoded back to text.
- **Option C (Incorrect):** Applying softmax directly to arbitrary integer token IDs is meaningless.
- **Option D (Incorrect):** Inference does not run gradient descent to update parameters.

</details>

---

### 12. Question

Which statements accurately compare Proprietary (Frontier) models and Open-Weight models? (Select all that apply.)

- [ ] **A.** Proprietary models (such as OpenAI's GPT series, Anthropic's Claude, and Google's Gemini) are closed-source and accessed via vendor APIs or hosted interfaces.
- [ ] **B.** Open-weight models (such as Meta's Llama series, DeepSeek, and Mistral) make their pre-trained weights publicly available for local execution, self-hosting, or fine-tuning.
- [ ] **C.** Open-weight models must be retrained from scratch on internet text by each user before they can generate a single token.
- [ ] **D.** Both proprietary and open-weight LLMs rely on the same fundamental next-token prediction paradigm.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Proprietary/frontier models are closed-weight commercial services accessed via API or web chat.
- **Option B (Correct):** Open-weight models publish pre-trained weights so developers can self-host or fine-tune them.
- **Option C (Incorrect):** Open-weight models already have pre-trained weights; users do not need to retrain them from scratch.
- **Option D (Correct):** Both model families are Transformer-based LLMs operating via tokenization, embeddings, attention, and next-token prediction.

</details>

---

### 13. Question

Which best explains how an LLM "knows" that the capital of France is Paris without querying Wikipedia at inference time?

- [ ] **A.** It stores an unencrypted JSON lookup table of countries and capitals inside the tokenizer.
- [ ] **B.** During pre-training on massive text corpora, billions of parameters were tuned via gradient descent so that input contexts like `"The capital of France is"` assign the highest probability to `"Paris"`.
- [ ] **C.** Every API call triggers a live Google Search behind the scenes in the base Transformer forward pass.
- [ ] **D.** The tokenizer assigns `"Paris"` and `"France"` identical integer token IDs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Tokenizers only map subwords to integer IDs; they store no factual lookup tables.
- **Option B (Correct):** Base LLM knowledge is parametric memory: billions of weights were adjusted during self-supervised next-token prediction training so factual continuations score highest.
- **Option C (Incorrect):** Base LLMs do not search the internet unless explicitly integrated with external tools or RAG.
- **Option D (Incorrect):** Distinct words receive distinct token IDs.

</details>

---

### 14. Question

What does a model's "knowledge cut-off date" imply, and how can developers address facts that changed after that date? (Select all that apply.)

- [ ] **A.** The base model has no knowledge of events or facts that occurred after its pre-training dataset ended.
- [ ] **B.** Base knowledge can only be updated permanently by retraining, fine-tuning, or continuous pre-training.
- [ ] **C.** At query time, up-to-date facts can be supplied externally in the prompt context (e.g., via RAG or search tools).
- [ ] **D.** Raising `temperature` to `2.0` allows the base model to accurately recall news from after its cut-off date.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Knowledge cut-off is the boundary of the model's training data; later events (like a new president) cannot be known by the base weights.
- **Option B (Correct):** Changing the parametric weights requires retraining/fine-tuning/continuous pre-training.
- **Option C (Correct):** Providing fresh information in the input prompt (such as Retrieval-Augmented Generation or tool calling) bridges the cut-off gap at runtime.
- **Option D (Incorrect):** High temperature only flattens the probability distribution over what the model already outputs; it cannot invent accurate post-cutoff facts.

</details>

---

### 15. Question

Which statements accurately describe an LLM's context window? (Select all that apply.)

- [ ] **A.** It is the maximum number of tokens (input plus output combined) the model can process in a single request.
- [ ] **B.** Once a conversation exceeds the context window limit, the earliest tokens silently drop out and are completely invisible to the model.
- [ ] **C.** Tokens pushed outside the context window are automatically compressed into a persistent internal summary inside the model's weights.
- [ ] **D.** Typical context windows span from ~4,000–8,000 tokens in small models up to 128,000–1,000,000+ tokens in medium and large-context models.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** The context window bounds total visible tokens (prompt + generated output) per call.
- **Option B (Correct):** Like a whiteboard running out of space, the oldest content is erased/dropped once the limit is exceeded.
- **Option C (Incorrect):** The model itself performs no automatic internal compression or weight update; external application code must summarize or retrieve old turns if needed.
- **Option D (Correct):** Both the Notes and Lecture Summary categorize small (4K–8K), medium (25K–128K), and large-context (128K–1M+) models.

</details>

---

### 16. Question

Why is LLM inference described as "stateless"?

- [ ] **A.** The model loses all its pre-trained weights after answering each prompt.
- [ ] **B.** The model retains no persistent memory between separate API calls; every response is computed solely from the tokens included in the current request's context window.
- [ ] **C.** The model refuses to answer questions about countries or states after its knowledge cut-off.
- [ ] **D.** The model cannot output more than one token per API call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pre-trained weights remain intact across all requests.
- **Option B (Correct):** An LLM has no built-in session memory; multi-turn chat apps must resend the conversation history in each new request payload.
- **Option C (Incorrect):** "Stateless" is a computer science term meaning no stored session state between requests.
- **Option D (Incorrect):** An API call loops internally to generate an entire sequence of output tokens.

</details>

---

### 17. Question

How does changing the `temperature` parameter (typically `0.0` to `2.0`) affect the softmax probability distribution?

- [ ] **A.** Lowering temperature below 1.0 flattens the distribution, making low-probability tokens more likely.
- [ ] **B.** Temperature divides the raw logits before exponentiation: low temperature (`→ 0`) sharpens the distribution toward greedy decoding, while high temperature (`> 1`) flattens it toward uniform randomness.
- [ ] **C.** Temperature deletes low-probability tokens from the vocabulary before softmax is computed.
- [ ] **D.** Temperature changes the model's context window limit dynamically per request.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Lowering temperature sharpens the distribution, concentrating probability mass on the top token(s).
- **Option B (Correct):** Dividing logits by a small `T` magnifies differences between logits (sharpening softmax); dividing by a large `T` shrinks differences (flattening softmax).
- **Option C (Incorrect):** Hard exclusion of tail tokens is Top-P sampling, not temperature.
- **Option D (Incorrect):** Temperature affects token sampling probabilities, not context window length.

</details>

---

### 18. Question

What is the key mechanistic difference between `temperature` and `top_p` (nucleus sampling)?

- [ ] **A.** `temperature` restricts the candidate set to the top `k` words, whereas `top_p` multiplies all probabilities by `p`.
- [ ] **B.** `temperature` reshapes probabilities across the entire vocabulary (every token remains non-zero), whereas `top_p` sorts tokens by descending probability and cuts off the tail once cumulative probability reaches `p`.
- [ ] **C.** `temperature` only affects input tokens, whereas `top_p` only affects output tokens.
- [ ] **D.** `temperature` and `top_p` are mathematically identical aliases for the same hyperparameter.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither description matches the definitions; `top_p` uses a cumulative probability threshold, not a fixed count `k`.
- **Option B (Correct):** Temperature rescales all logits globally; `top_p` draws a hard boundary after the smallest top set summing to at least `p`, completely excluding tail tokens.
- **Option C (Incorrect):** Both are decoding hyperparameters applied when sampling output tokens.
- **Option D (Incorrect):** Treating them as interchangeable is explicitly flagged as a common trap in the Pre-Reads.

</details>

---

### 19. Question

When using `top_p` sampling, why is sorting tokens in descending order of probability mandatory before computing the cumulative sum?

- [ ] **A.** Because unsorted cumulative sums could include low-probability noise tokens before reaching threshold `p` and exclude the most probable tokens.
- [ ] **B.** Because Python's `np.cumsum()` throws a `ValueError` on unsorted arrays.
- [ ] **C.** Because sorting converts negative logits into positive probabilities without needing softmax.
- [ ] **D.** Because BPE merges require alphabetical sorting of token IDs.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As warned in the Notes ("Watch out for: skipping the sort"), nucleus sampling aims to keep the *most likely* nucleus of tokens; summing in arbitrary order selects the wrong subset.
- **Option B (Incorrect):** `np.cumsum()` runs on any numeric array without error.
- **Option C (Incorrect):** Softmax is still required to turn logits into probabilities before `top_p`.
- **Option D (Incorrect):** BPE merges are unrelated to `top_p` probability sorting.

</details>

---

### 20. Question

Why do LLM APIs typically charge more per output token than per input token, and why does latency scale primarily with output length?

- [ ] **A.** Input tokens are ignored by the Transformer, whereas output tokens require internet lookup.
- [ ] **B.** Input tokens can be processed together in parallel, whereas output tokens must be generated autoregressively one at a time, requiring a sequential forward pass for every generated token.
- [ ] **C.** Output tokens always contain 5× as many characters as input tokens.
- [ ] **D.** Input tokens are stored in classical linear regression weights, whereas output tokens use Random Forests.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Input tokens are embedded and attended over; output tokens do not use internet lookup.
- **Option B (Correct):** Because each output token depends on all preceding tokens, generation cannot be parallelized across output steps—making output tokens both slower (latency) and more expensive per token.
- **Option C (Incorrect):** Input and output tokens use the same subword vocabulary; character length per token is not fixed at 5×.
- **Option D (Incorrect):** Both input and output tokens pass through the same Transformer model.

</details>

---

### 21. Question

Which of the following statements about `tiktoken` and its `cl100k_base` encoding are true? (Select all that apply.)

- [ ] **A.** `cl100k_base` is the tokenizer encoding used by GPT-3.5 and GPT-4.
- [ ] **B.** Token IDs in `cl100k_base` are case-sensitive (e.g., `"Language"` and `"language"` receive different token IDs).
- [ ] **C.** Leading spaces change the token ID (e.g., `"language"` at the start of a string vs `" language"` after a space get different IDs).
- [ ] **D.** Calling `encoding.encode(text)` converts integer token IDs back into a Python string.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both the Notes and Notebook use `tiktoken.get_encoding("cl100k_base")`, noted as the GPT-3.5 / GPT-4 tokenizer.
- **Option B (Correct):** In the Notebook, `"Language"` maps to `14126` while `"language"` maps to `11789`.
- **Option C (Correct):** In the Notebook, `"language"` at index 0 maps to `11789`, while `" language"` (with leading space) maps to `4221`.
- **Option D (Incorrect):** `encode` converts text to token IDs; `decode` converts token IDs back into text.

</details>

---

### 22. Question

In the Notes' side-topic refresher on impurity and loss metrics, how do Gini impurity and Entropy behave for a binary (two-class) distribution?

- [ ] **A.** Both Gini and Entropy reach 0 when one class has probability 1.0 and the other has probability 0.0; Gini peaks at 0.5 and Entropy peaks at 1.0 for a 50/50 split.
- [ ] **B.** Gini peaks at 1.0 and Entropy peaks at 0.5 for a 50/50 split.
- [ ] **C.** Both Gini and Entropy become negative when the split is 50/50.
- [ ] **D.** Gini and Entropy are always equal to each other for every probability distribution.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** For two classes (`k = 2`), `Gini = 1 - (0.5² + 0.5²) = 0.5` max, while `Entropy = -(0.5 log₂ 0.5 + 0.5 log₂ 0.5) = 1.0` max; both equal `0` for pure nodes (100%/0%).
- **Option B (Incorrect):** The peak values are swapped here.
- **Option C (Incorrect):** Both impurity metrics are non-negative (`≥ 0`).
- **Option D (Incorrect):** They follow different formulas (`1 - ∑ pᵢ²` vs `-∑ pᵢ log₂ pᵢ`) and differ at 50/50 (`0.5` vs `1.0`).

</details>

---

### 23. Question

When both `temperature` and `top_p` are enabled during LLM decoding, in what order are they conceptually applied?

- [ ] **A.** `top_p` truncates the raw integer token IDs first, then `temperature` divides the token IDs.
- [ ] **B.** `temperature` rescales the logits before softmax to reshape the full probability distribution first, and then `top_p` cuts off the low-probability tail from those reshaped probabilities.
- [ ] **C.** Softmax is skipped entirely whenever both `temperature` and `top_p` are set.
- [ ] **D.** `top_p` runs before self-attention, and `temperature` runs before tokenization.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither parameter operates on integer token IDs directly.
- **Option B (Correct):** As noted in Pre-Read 1, using both together means logits are first scaled by temperature and turned into probabilities via softmax, and then `top_p` cuts off the tail before sampling.
- **Option C (Incorrect):** Softmax is essential to convert logits into probabilities so `top_p` can compute cumulative probabilities.
- **Option D (Incorrect):** Both operate at the final decoding stage after self-attention and vocabulary dot products.

</details>

---

### 24. Question

Why does a model trained on both English and French require a larger tokenizer vocabulary (or produce more tokens per sentence for non-English text) compared to an English-only model?

- [ ] **A.** French characters cannot be represented in UTF-8 or BPE.
- [ ] **B.** Additional languages introduce many distinct words, accents, and subword patterns that must either expand the vocabulary or split into smaller subword pieces.
- [ ] **C.** Bilingual models must duplicate every English token ID at twice its numerical value.
- [ ] **D.** Self-attention requires an even number of languages to compute dot products.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** BPE and UTF-8 tokenizers support French and many other languages.
- **Option B (Correct):** As noted in the Notes ("A model trained on English plus French needs more tokens than one trained on English alone"), covering multiple languages requires representing more lexical/subword units across the vocabulary.
- **Option C (Incorrect):** Token IDs are not duplicated at 2× values for bilingual support.
- **Option D (Incorrect):** Self-attention operates on embedding vectors regardless of how many languages were in the training data.

</details>

---

### 25. Question

Which of the following statements accurately capture how training shapes an LLM's next-token predictions? (Select all that apply.)

- [ ] **A.** Training is self-supervised: a sentence is split into input tokens and a target next token, so unlabeled text corpora provide billions of training examples automatically.
- [ ] **B.** Parameters are adjusted via backpropagation and gradient descent until the dot product + softmax assigns the highest score to the target token.
- [ ] **C.** Complex abilities like translation, coding, and summarization emerge from scaling up next-token prediction across massive, diverse datasets.
- [ ] **D.** Training optimizes a single 3-parameter linear equation `Y = B0 + B1*x1 + B2*x2` on manually labeled CSV files.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Self-supervised next-token prediction turns raw text (web pages, books, code) into `(input prefix → next token)` pairs without manual labeling.
- **Option B (Correct):** Gradient descent and backpropagation tune billions of weights so target tokens win high softmax probability.
- **Option C (Correct):** As highlighted in the Lecture Summary, cognitive capabilities emerge naturally from massive-scale next-token prediction.
- **Option D (Incorrect):** That describes a tiny classical linear regression model, not an LLM.

</details>

---

### 26. Question

Why does an LLM produce two different continuations for the exact same starting prompt `"the"` across two runs (e.g., `seed=1` vs `seed=7` in Pre-Read 2)?

- [ ] **A.** Because the model retrains its weights on a different corpus between calls.
- [ ] **B.** Because generation involves sampling from a next-token probability distribution rather than looking up one fixed stored answer.
- [ ] **C.** Because the tokenizer randomly assigns different token IDs to `"the"` on every run.
- [ ] **D.** Because self-attention deletes half the vocabulary on odd-numbered seeds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Model weights are frozen during inference; no retraining occurs between calls.
- **Option B (Correct):** When temperature > 0 (or sampling is enabled), the model draws from the next-token probability distribution, so repeated runs can sample different valid tokens and diverge thereafter.
- **Option C (Incorrect):** Tokenizers are deterministic mappings; `"the"` always maps to the same token ID.
- **Option D (Incorrect):** Random seeds govern sampling draws, not deleting vocabulary entries in self-attention.

</details>

---

### 27. Question

Which of the following are valid descriptions of the difference between `encoding` and `decoding` in an LLM pipeline?

- [ ] **A.** Encoding turns raw text into token IDs (via the tokenizer), whereas decoding turns predicted token IDs back into human-readable text.
- [ ] **B.** Encoding updates model weights via gradient descent, whereas decoding computes dot products.
- [ ] **C.** Encoding applies softmax to logits, whereas decoding computes positional embeddings.
- [ ] **D.** Encoding and decoding are both performed by `np.argsort` on cumulative probabilities.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As emphasized in the Notes ("Remember the pairing: encoding turns words into token IDs, and decoding turns token IDs back into words"), `encode()` and `decode()` are inverse text-to-ID operations.
- **Option B (Incorrect):** Weight updates occur only during training, and dot products project embeddings onto vocabulary logits.
- **Option C (Incorrect):** Softmax and positional embeddings are distinct pipeline stages, not encoding/decoding.
- **Option D (Incorrect):** `np.argsort` is used for `top_p` sorting, not token ID encoding/decoding.

</details>

---

### 28. Question

Why is `"What is the capital of India"` sensitive to word order inside a Transformer, whereas a simple bag-of-words count would fail?

- [ ] **A.** Because the tokenizer strips all vowels when words are reordered.
- [ ] **B.** Because positional embeddings inject each token's position (1, 2, 3, ...) into its embedding vector, allowing self-attention to distinguish `"Dog bites man"` from `"Man bites dog"` and `"What is the capital of India"` from `"India capital of what is"`.
- [ ] **C.** Because `softmax` sorts tokens alphabetically before computing dot products.
- [ ] **D.** Because BPE merges only work on the first word of a sentence.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Tokenizers preserve characters/subwords regardless of word order.
- **Option B (Correct):** Language is sequential; adding positional embeddings to token embeddings gives self-attention access to exact word positions so order-dependent meaning is preserved.
- **Option C (Incorrect):** Softmax operates on vocabulary logits and has nothing to do with alphabetical ordering.
- **Option D (Incorrect):** BPE applies across every word in the input text.

</details>

---

### 29. Question

In the BPE subword algorithm shown in the Pre-Reads, what does the special end-of-word marker `</w>` signify?

- [ ] **A.** That the model has reached its maximum context window and must truncate.
- [ ] **B.** That a symbol or merged subword sits at the end of a word boundary, preventing merges across separate words and distinguishing word-final subwords from word-internal ones.
- [ ] **C.** That the token has a temperature of 0 and must be selected greedily.
- [ ] **D.** That the word is an out-of-vocabulary error that cannot be tokenized.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Context window limits are enforced by token count, not by `</w>`.
- **Option B (Correct):** Appending `</w>` to each word during BPE training marks word boundaries so pairs like `('r', '</w>')` or `('st', '</w>')` learn word-ending subwords cleanly without merging letters across word spaces.
- **Option C (Incorrect):** `</w>` is a tokenization boundary symbol, unrelated to temperature.
- **Option D (Incorrect):** BPE uses `</w>` on all words in the corpus, not as an error token.

</details>

---

### 30. Question

Which of the following statements about "common traps" highlighted across Pre-Read 1 and Pre-Read 2 are true? (Select all that apply.)

- [ ] **A.** Assuming an LLM has genuine human-like persistent memory across turns is a trap; it re-processes only the tokens inside the current context window.
- [ ] **B.** Assuming one word always equals one token is a trap; rare or long words split into multiple subwords, impacting both context budget and cost.
- [ ] **C.** Assuming a longer input prompt is the primary cause of slow generation latency is a trap; input tokens are processed largely in parallel, whereas long outputs scale latency linearly because each output token is sequential.
- [ ] **D.** Assuming a larger context window makes the model remember everything forever without ever dropping old content is a trap; once exceeded, oldest tokens are still dropped.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Pre-Read 1 Section A explicitly warns against assuming human-like memory or understanding.
- **Option B (Correct):** Pre-Read 1 Section B warns that rare/long words split into multiple tokens, silently increasing cost and context usage.
- **Option C (Correct):** Pre-Read 2 Section D warns that long output, not long input, drives sequential generation latency.
- **Option D (Correct):** Pre-Read 2 Section B warns that larger windows only mean a bigger whiteboard—content past the limit still drops out.

</details>

---

### 31. Question

What does `predict_proba()` in Module 2 Logistic Regression have in common with an LLM's output layer, and how do they differ?

- [ ] **A.** Both output a probability distribution over candidate targets, but Logistic Regression predicts a fixed task label once, whereas an LLM predicts a probability distribution over its entire token vocabulary repeatedly in a self-feeding loop.
- [ ] **B.** Both require BPE subword merges on numeric columns before fitting.
- [ ] **C.** Logistic Regression uses `top_p` nucleus sampling, whereas an LLM always returns `0` or `1` deterministically.
- [ ] **D.** Both require a 100,000-class vocabulary to make binary predictions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read 1 Section A explicitly connects `predict_proba()` (a probability distribution over classes) to an LLM predicting a probability distribution over the next token and feeding its pick back into the loop.
- **Option B (Incorrect):** Numeric tabular features in Module 2 do not undergo BPE tokenization.
- **Option C (Incorrect):** That is reversed—classical `predict()` is deterministic, whereas LLMs sample with temperature/`top_p`.
- **Option D (Incorrect):** Binary Logistic Regression outputs probabilities for 2 classes, not 100,000 tokens.

</details>

---

### 32. Question

Which mathematical prerequisites are explicitly identified in the Notes and Lecture Summary as underpinning LLM embeddings, attention, optimization, and probability sampling? (Select all that apply.)

- [ ] **A.** Linear algebra (vectors, dot products, matrix transformations, cosine similarity)
- [ ] **B.** Calculus & optimization (gradient descent, partial derivatives, loss functions)
- [ ] **C.** Probability & statistics (softmax distributions, sampling, cross-entropy loss)
- [ ] **D.** Quantum circuit synthesis and relational database B-tree indexing

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Linear algebra governs embeddings (`king - man + woman ≈ queen`) and vocabulary dot products.
- **Option B (Correct):** Gradient descent and derivatives tune billions of parameters during training.
- **Option C (Correct):** Softmax, sampling (`temperature`, `top_p`), and cross-entropy loss power next-token prediction.
- **Option D (Incorrect):** Neither quantum circuits nor B-tree indexing is part of the LLM mathematical prerequisites in the course materials.

</details>

---

### 33. Question

In the Transformer pipeline, what is the dimensionality of the single context-aware embedding produced by self-attention compared to the input token embeddings?

- [ ] **A.** It shrinks to a 1-dimensional scalar before dot products.
- [ ] **B.** It retains the same embedding dimension (e.g., 50 in an illustrative model, or 4,096+ in frontier LLMs) so it can be compared via dot product against every token embedding in the vocabulary.
- [ ] **C.** It expands to `vocabulary_size × context_window_size` dimensions before softmax.
- [ ] **D.** It becomes an integer token ID directly without needing dot products or softmax.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A 1D scalar cannot capture rich contextual semantics or take dot products with 50D/4096D vocabulary vectors.
- **Option B (Correct):** As stated in the Notes ("The output is a single context-aware embedding with the same dimension as before, say 50"), matching the vocabulary embedding dimension is required to compute dot products with every vocabulary vector.
- **Option C (Incorrect):** The projection across vocabulary size produces logits *after* taking dot products with the context-aware embedding.
- **Option D (Incorrect):** Dot products + softmax + selection + decoding are needed to obtain the predicted token ID.

</details>

---

### 34. Question

Which of the following best describes why `temperature = 0` is called "greedy decoding"?

- [ ] **A.** It consumes the maximum possible API budget on every request.
- [ ] **B.** As `T → 0`, the softmax probability of the highest-logit token approaches `1.0` (100%), so the model deterministically picks the single highest-probability token at every step.
- [ ] **C.** It forces the model to keep all tokens in the vocabulary regardless of `top_p`.
- [ ] **D.** It doubles the context window size by dropping spaces between words.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** "Greedy" refers to always choosing the locally highest-probability next token, not billing greed.
- **Option B (Correct):** Both Pre-Read 2 (`T=0.01 -> max prob = 1.0`) and the Lecture Summary equate `T = 0` with greedy search—always selecting the top-scoring token.
- **Option C (Incorrect):** `T = 0` collapses choice to 1 token rather than preserving diversity across the vocabulary.
- **Option D (Incorrect):** Temperature has no effect on context window size or spacing.

</details>

---

### 35. Question

What distinguishes the two main categories of LLM deployments when a company must choose between GPT-4o / Claude 3.5 Sonnet and Llama 3 / DeepSeek?

- [ ] **A.** GPT-4o and Claude 3.5 Sonnet are proprietary (frontier) closed-weight models accessed via vendor APIs, whereas Llama 3 and DeepSeek are open-weight models whose weights can be downloaded for self-hosting or fine-tuning.
- [ ] **B.** Open-weight models do not use tokenization or self-attention.
- [ ] **C.** Proprietary models have zero parameters, whereas open-weight models have 7 billion parameters.
- [ ] **D.** Open-weight models cannot generate text; they only output numeric regression scores.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This accurately reflects the Proprietary vs. Open-Weight table in the Notes and Lecture Summary.
- **Option B (Incorrect):** All modern Transformer LLMs—open-weight or proprietary—use tokenization and self-attention.
- **Option C (Incorrect):** Frontier proprietary models have hundreds of billions to 1.5+ trillion parameters.
- **Option D (Incorrect):** Open-weight LLMs like Llama and DeepSeek are full generative text models.

</details>

---

### 36. Question

A fintech team wants to predict whether credit card transactions are fraudulent using 250,000 cleanly labeled historical rows `(X, y)` and must explain exact feature contributions to auditors. Based on the course comparison, what should they choose?

- [ ] **A.** An LLM prompted at `temperature = 1.5`, because LLMs are always better than Module 2 models.
- [ ] **B.** A traditional Module 2 ML model (such as Logistic Regression or Random Forest), because they have clean labeled data, need a single structured prediction, and benefit from lower cost, deterministic inference, and interpretability.
- [ ] **C.** An LLM with `top_p = 0.99`, because `top_p` reveals exact regression coefficients.
- [ ] **D.** A BPE tokenizer alone without any classifier.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Using a high-temperature LLM for structured tabular fraud classification is slower, costlier, inconsistent, and non-interpretable.
- **Option B (Correct):** Pre-Read 1 and Pre-Read 2 explicitly advise using classical ML when you have a clean labeled dataset, one clear structured target, and a need for low cost, determinism, and interpretability.
- **Option C (Incorrect):** `top_p` only filters token probabilities; it does not provide tabular feature explanations.
- **Option D (Incorrect):** A tokenizer only splits text into token IDs and performs no fraud classification.

</details>

---

### 37. Question

An e-commerce developer builds a pipeline to extract structured JSON product category tags from 100,000 product descriptions per day. Which model tier and decoding configuration best matches the course guidelines? (Select all that apply.)

- [ ] **A.** A low temperature (`0.0`–`0.2` or `0.0`–`0.3`) so outputs remain consistent, repeatable, and structured.
- [ ] **B.** A smaller, cheaper model tier (such as `gpt-4o-mini` rather than `gpt-4o`) because high-volume classification/extraction does not require top-end reasoning and saves ~16–17× in token cost.
- [ ] **C.** High temperature (`1.8`) and `top_p = 1.0` so each JSON tag varies creatively across runs.
- [ ] **D.** A large frontier model at maximum temperature to minimize daily API cost.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Both Pre-Read 2 Quick Reference and Lecture Summary Best Practices recommend low temperature (`0.0–0.2` / `0.0–0.3`) for consistent extraction and structured output.
- **Option B (Correct):** Pre-Read 2 Section D and Quick Reference highlight using a smaller/cheaper model like `gpt-4o-mini` (~16.7× cheaper per input token than `gpt-4o`) for high-volume simple tasks.
- **Option C (Incorrect):** High temperature introduces randomness and breaks schema consistency in JSON extraction.
- **Option D (Incorrect):** Larger models cost significantly more, and temperature has no direct discount on per-token pricing.

</details>

---

### 38. Question

A customer reports that an airline support chatbot asked for their booking reference `"AB123XYZ"` in turn 4, acknowledged it, and then completely forgot `"AB123XYZ"` by turn 20. What is the exact technical cause?

- [ ] **A.** The model experienced random weight corruption during inference.
- [ ] **B.** The conversation history exceeded the model's context window limit, causing the earliest turns containing `"AB123XYZ"` to be dropped from the input sent to the model.
- [ ] **C.** The chatbot's `top_p` setting deleted alphanumeric strings from the vocabulary.
- [ ] **D.** The model's knowledge cut-off date prevented it from reading booking codes.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Weights do not mutate or corrupt during standard API inference.
- **Option B (Correct):** Directly mirroring the airline chatbot example in Pre-Read 2 Section B, once total tokens exceed the context window, the oldest messages (containing `"AB123XYZ"`) fall out of the visible input.
- **Option C (Incorrect):** `top_p` filters output sampling candidates, not user-provided alphanumeric input tokens.
- **Option D (Incorrect):** Knowledge cut-off applies to pre-trained world facts, not information supplied in the current conversation.

</details>

---

### 39. Question

A marketing team uses an LLM to brainstorm diverse, punchy social media captions for a new product launch, but every API call returns the exact same cliché headline. Which hyperparameter adjustments should they make? (Select all that apply.)

- [ ] **A.** Increase `temperature` to a moderate-to-high value (e.g., `0.7`–`1.2`) to flatten the probability distribution.
- [ ] **B.** Set `top_p` around `0.9` so plausible secondary candidates remain eligible while absurd long-tail tokens are filtered out.
- [ ] **C.** Lower `temperature` to `0.0` to maximize diversity.
- [ ] **D.** Shrink the context window to `8` tokens so the model forgets the prompt.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Both Pre-Read 2 and Lecture Summary recommend `temperature` around `0.7–1.2` for brainstorming and creative marketing copy.
- **Option B (Correct):** Pre-Read 2 Quick Reference recommends `top_p` around `0.9` for creative variation without incoherent tail noise.
- **Option C (Incorrect):** `temperature = 0.0` causes greedy deterministic decoding, worsening repetition.
- **Option D (Incorrect):** Dropping the prompt from context destroys relevance rather than creating helpful copy diversity.

</details>

---

### 40. Question

A legal-tech startup needs to analyze a 200,000-token merger contract in a single API call without splitting the document. Which context window tier must they select?

- [ ] **A.** A small model with a 4,000–8,000 token context window.
- [ ] **B.** A medium model capped at 128,000 tokens.
- [ ] **C.** A very large context window model (above 128,000 tokens, such as 200K–1M+ tokens).
- [ ] **D.** Any model, as long as `temperature` is set to `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** A 4K–8K window can hold at most 4% of a 200K-token document.
- **Option B (Incorrect):** A 128K window cannot fit 200,000 input tokens plus output tokens in a single call.
- **Option C (Correct):** Per the Notes and Lecture Summary, handling >128,000 tokens in one go requires the very large / large-context tier (128K–1M+ tokens).
- **Option D (Incorrect):** Temperature does not change context window capacity.

</details>

---

### 41. Question

A user asks a base LLM (with a 2024 knowledge cut-off and no internet tools) who won a major sports championship yesterday. Which two remedies are architecturally valid to make the LLM answer accurately?

- [ ] **A.** Lower `temperature` to `0.01` and set `top_p = 0.5`.
- [ ] **B.** Supply the up-to-date championship result in the prompt context at query time (e.g., via RAG or external search tools), or retrain/continuously pre-train the model on newer data.
- [ ] **C.** Increase the context window size without adding any new text to the prompt.
- [ ] **D.** Switch the tokenizer from `cl100k_base` to BPE character splitting.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Decoding settings cannot conjure post-cutoff facts not present in the weights or prompt.
- **Option B (Correct):** As stated in the Notes and Lecture Summary, you either update parametric weights (retraining/fine-tuning) or inject fresh external context at query time (RAG / tool calling).
- **Option C (Incorrect):** A larger empty window provides no new facts unless external information is placed inside it.
- **Option D (Incorrect):** Changing tokenization does not add post-cutoff factual knowledge.

</details>

---

### 42. Question

A developer notices that their English chatbot processes standard emails cheaply, but when users paste DNA sequences, minified JSON, or rare medical jargon, token counts—and API bills—spike unexpectedly. Why?

- [ ] **A.** Providers charge a 10× surcharge on uppercase letters.
- [ ] **B.** Subword tokenizers split unfamiliar, technical, or non-standard strings into many small subword chunks or individual characters, generating far more tokens per word than common English prose.
- [ ] **C.** Medical jargon automatically switches the model from `gpt-4o-mini` to `gpt-4o`.
- [ ] **D.** Rare words trigger extra hidden retraining iterations during the API call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pricing is strictly per token, not per uppercase letter.
- **Option B (Correct):** As explained in Pre-Read 1 Section B and Quick Reference, rare, technical, or unfamiliar strings fall back to smaller subword pieces or single characters, inflating token counts and costs.
- **Option C (Incorrect):** Model selection is fixed by the API call parameter, not inferred from jargon.
- **Option D (Incorrect):** No retraining occurs during inference.

</details>

---

### 43. Question

An engineering team notices that Prompt A (3,000 input tokens, generating a 30-token classification summary) finishes in ~0.6 seconds, whereas Prompt B (200 input tokens, generating a 1,200-token essay) takes ~15 seconds on the same model. Why?

- [ ] **A.** Because input tokens are processed sequentially one by one while output tokens are generated in parallel.
- [ ] **B.** Because input tokens are processed largely in parallel, whereas each output token requires its own sequential autoregressive forward pass—making latency scale primarily with output token count.
- [ ] **C.** Because essays always use `temperature = 2.0`, which slows down softmax by 25×.
- [ ] **D.** Because Prompt B exceeds the 128,000-token context window.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That is the exact reverse of how Transformer inference works.
- **Option B (Correct):** Pre-Read 2 Section D explains that input prompts are processed in parallel, whereas output tokens are generated sequentially (predict → append → repeat), so output length dominates latency.
- **Option C (Incorrect):** Temperature scaling is trivial element-wise division and does not cause a 25× slowdown.
- **Option D (Incorrect):** 200 + 1,200 = 1,400 tokens, well inside even a small 4K context window.

</details>

---

### 44. Question

During code generation with an LLM, a developer sets `temperature = 1.9` and `top_p = 1.0`. What failure mode is most likely to occur?

- [ ] **A.** The model becomes completely deterministic and repeats the exact same token forever.
- [ ] **B.** The probability distribution flattens heavily and no tail cutoff is applied, causing the model to sample low-probability tokens and produce buggy, syntax-breaking, or incoherent code.
- [ ] **C.** The model refuses to generate more than 1 token because `temperature > 1` disables the autoregressive loop.
- [ ] **D.** The API automatically converts Python code into SQL.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Determinism occurs near `temperature = 0.0`, not `1.9`.
- **Option B (Correct):** High temperature (`1.9`) flattens the distribution toward uniform randomness, and `top_p = 1.0` keeps the entire tail—causing erratic, error-prone code generation.
- **Option C (Incorrect):** High temperature does not stop the generation loop.
- **Option D (Incorrect):** Temperature affects token sampling probabilities, not programming language conversion.

</details>

---

### 45. Question

In a multi-turn enterprise chatbot built on a stateless LLM API, what must the backend application do on Turn 5 so the model can answer a follow-up question referring to Turn 1?

- [ ] **A.** Send only Turn 5's user message, because the LLM server automatically stores Turn 1–4 inside its pre-trained weights.
- [ ] **B.** Re-send the system prompt and Turns 1–4 alongside Turn 5 in the request payload (up to the context window limit).
- [ ] **C.** Set `temperature = 0` so the model guesses Turn 1 from its parametric memory.
- [ ] **D.** Call `tiktoken.decode()` on Turn 5 without sending prior turns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** LLM inference is stateless; weights do not store user session history.
- **Option B (Correct):** Because inference is stateless, all relevant conversation history must be explicitly sent in the request payload each time, bounded by the context window.
- **Option C (Incorrect):** Parametric memory only contains pre-training knowledge, not private user chat turns.
- **Option D (Incorrect):** Decoding Turn 5 locally does not supply Turns 1–4 to the model.

</details>

---

### 46. Question

Which of the following use cases are better suited to an LLM than a traditional Module 2 ML model? (Select all that apply.)

- [ ] **A.** Drafting a personalized sales outreach email from a short bulleted brief, with no labeled training dataset.
- [ ] **B.** Summarizing a 10-page customer complaint thread into 3 executive bullet points.
- [ ] **C.** Translating support tickets between French and English out of the box.
- [ ] **D.** Predicting house prices from 50,000 clean tabular rows of square footage, bedrooms, and zip code with strict auditability and sub-millisecond inference.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Open-ended text generation without labeled training data is a core strength of LLMs.
- **Option B (Correct):** Summarization of unstructured natural language is a standard LLM capability.
- **Option C (Correct):** Multilingual translation out of the box without task-specific retraining favors LLMs.
- **Option D (Incorrect):** Structured numeric regression on clean labeled tabular data is cheaper, faster, deterministic, and more interpretable with Module 2 classical ML.

</details>

---

### 47. Question

A data scientist notices that changing `"Language"` to `"language"` or adding a leading space (`" language"`) changes the token IDs returned by `tiktoken`. Why does this matter in practical prompt engineering and token counting?

- [ ] **A.** It means prompt formatting (whitespace, capitalization, punctuation) changes the exact token sequence and token count seen by the model.
- [ ] **B.** It means `tiktoken` corrupts strings whenever spaces are present.
- [ ] **C.** It proves that lowercase words have higher softmax temperature than capitalized words.
- [ ] **D.** It causes `cl100k_base` to discard leading spaces before computing context window limits.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As demonstrated in the Notebook and Notes, leading spaces and capitalization map to distinct token IDs (e.g., `'language'` = `11789`, `' language'` = `4221`, `'Language'` = `14126`), affecting exact token counts and model inputs.
- **Option B (Incorrect):** `tiktoken` preserves spaces accurately by folding leading spaces into subword tokens.
- **Option C (Incorrect):** Case sensitivity in tokenization is unrelated to temperature.
- **Option D (Incorrect):** Spaces are encoded into tokens (like `220` for trailing `' '` or `' language'` = `4221`), not discarded.

</details>

---

### 48. Question

A product team evaluates two deployments of an open-weight model like Llama 3 70B versus a proprietary API like GPT-4o. Which factor uniquely distinguishes choosing an open-weight model?

- [ ] **A.** Open-weight weights can be downloaded for local execution, private self-hosting, or custom fine-tuning without relying strictly on a closed vendor API.
- [ ] **B.** Open-weight models never require a context window or tokenizer.
- [ ] **C.** Open-weight models do not use embeddings or self-attention.
- [ ] **D.** Open-weight models automatically update their knowledge cut-off every midnight without retraining.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Per the Notes and Lecture Summary, open-weight models publish their weights so teams can self-host, run locally, or fine-tune them.
- **Option B (Incorrect):** Open-weight models still use tokenizers and have fixed context window limits.
- **Option C (Incorrect):** They are Transformer architectures using embeddings and self-attention.
- **Option D (Incorrect):** Open-weight models also have static knowledge cut-off dates from pre-training.

</details>

---

### 49. Question

In a document Q&A system, a team sets `top_p = 0.5` at `temperature = 1.0`. Compared to `top_p = 0.99`, what happens to rare but valid candidate tokens in the tail of the distribution?

- [ ] **A.** They are amplified so they have equal probability with the top token.
- [ ] **B.** They are completely excluded from the eligible sampling pool once the top tokens reach a cumulative probability of `0.5` or higher.
- [ ] **C.** They are moved into the system prompt as positional embeddings.
- [ ] **D.** They are converted into `</w>` end-of-word tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Raising tail probabilities is what high `temperature` does, not low `top_p`.
- **Option B (Correct):** As shown in Pre-Read 1 and Pre-Read 2, low `top_p` (e.g., `0.5`) keeps only the minimal top set reaching cumulative probability `0.5` and drops all remaining tail tokens completely.
- **Option C (Incorrect):** `top_p` does not modify the system prompt or positional embeddings.
- **Option D (Incorrect):** Excluded tokens are simply masked out before sampling, not converted to `</w>`.

</details>

---

### 50. Question

An educational platform builds a tiny embedding demo where `"king"` is placed near `(1, 1)` and its semantic opposite sits near `(-1, -1)`. What key insight from the Notes does this 2D geometry illustrate? (Select all that apply.)

- [ ] **A.** Word meanings are encoded as directional vectors in space, not arbitrary scalar roll numbers.
- [ ] **B.** Opposite concepts can point in opposite directions (~180° apart), and vector arithmetic like `king - man + woman ≈ queen` captures semantic analogies.
- [ ] **C.** While 2D is useful for intuition, production models use 50 to 4,096+ dimensions because higher dimensionality captures richer relationships at greater compute cost.
- [ ] **D.** Embedding vectors are computed using Gini impurity `1 - ∑ pᵢ²`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Embeddings replace meaningless integer token IDs with structured spatial vectors.
- **Option B (Correct):** The Notes explicitly give `(1, 1)` vs `(-1, -1)` (180° apart) and `king - man + woman ≈ queen` as the geometric intuition behind embeddings.
- **Option C (Correct):** Both the Notes and Lecture Summary explain that 50–300 dimensions (educational) and 4,096+ (production) replace 2D illustrations for accuracy.
- **Option D (Incorrect):** Gini impurity is a decision-tree split metric covered in the Notes' side-topic refresher, not how embeddings are computed.

</details>

---

### 51. Question

A software engineer asks an LLM `"I like to code in"` and receives `"Python"` with probability `0.52`, `"Java"` with `0.31`, and `"VS Code"` with `0.17`. Why is `"The capital of France is"` far less sensitive to moderate temperature changes than `"I like to code in"`?

- [ ] **A.** Because `"The capital of France is"` has one dominant factual continuation (`"Paris"` at ~0.90 probability), whereas `"I like to code in"` has multiple plausible continuations with closer logits.
- [ ] **B.** Because geographical prompts bypass softmax and use Linear Regression instead.
- [ ] **C.** Because `"France"` is a single token while `"code"` splits into 10 character tokens.
- [ ] **D.** Because `temperature` only activates when the prompt contains a programming language name.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As illustrated in the Notes ("Controlling output: softmax, temperature and top-p"), factual prompts like `"The capital of France is"` have a heavily peaked probability on `"Paris"` (`0.90`), whereas open-ended prompts like `"I like to code in"` spread probability across multiple reasonable candidates (`0.52, 0.31, 0.17`).
- **Option B (Incorrect):** All next-token predictions pass through dot products and softmax.
- **Option C (Incorrect):** Tokenization length does not determine prompt determinism.
- **Option D (Incorrect):** Temperature scales logits on every prompt regardless of topic.

</details>

---

### 52. Question

A user pastes an entire 1,000,000-token PDF into a medium-tier model whose context window is 128,000 tokens. What happens mechanically if the client naively truncates from the oldest tokens or sends more than 128,000 tokens?

- [ ] **A.** The model automatically expands its context window to 1,000,000 tokens without extra cost.
- [ ] **B.** Either the API rejects the oversized request, or if truncated to fit the 128,000-token window from the end, ~872,000 tokens fall outside the window and cannot be seen by the model at all.
- [ ] **C.** The model reads the first 128,000 tokens, saves them in its weights permanently, and reads the rest on the next call.
- [ ] **D.** `tiktoken` compresses 1,000,000 tokens into 128,000 tokens by dropping all nouns.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Context windows are hard architectural limits per model tier.
- **Option B (Correct):** As emphasized in the Notes ("a whole PDF pasted in might be 1 million tokens, which a typical model can't analyze in one go") and Pre-Read 2, tokens beyond the window are completely invisible unless handled by chunking/RAG or a larger-context model.
- **Option C (Incorrect):** Models do not update weights during inference to store document chunks.
- **Option D (Incorrect):** Tokenizers perform lossless text-to-ID encoding; they do not drop nouns.

</details>

---

### 53. Question

A team deploys a high-throughput email spam classifier using an LLM API and notices huge monthly bills and inconsistent labels. Looking at the course comparison table, which advantages would switching to a Module 2 Random Forest or Logistic Regression provide? (Select all that apply.)

- [ ] **A.** Deterministic, repeatable predictions (`predict()` gives the same output every time for the same input).
- [ ] **B.** Much lower per-prediction inference cost once trained, with no per-token API fees.
- [ ] **C.** Ability to inspect feature importances or coefficients for interpretability.
- [ ] **D.** Ability to answer arbitrary open-ended poetry prompts without retraining.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Classical ML models are deterministic at inference, avoiding LLM sampling inconsistency.
- **Option B (Correct):** Running a trained Module 2 model locally costs almost nothing per prediction compared to per-token LLM API billing.
- **Option C (Correct):** Classical models offer high interpretability via feature importances or regression coefficients.
- **Option D (Incorrect):** A trained spam classifier does only that one specific task and cannot generate open-ended poetry.

</details>

---

### 54. Question

Suppose an LLM generates a 4-word answer `"New Delhi is India's"` one token at a time, and each word is 1 token. Which statements accurately describe what happens inside the generation loop? (Select all that apply.)

- [ ] **A.** To generate `"Delhi"`, `"New"` must first be appended to the input sequence and fed back into the model.
- [ ] **B.** At each step, the model computes a probability distribution over its entire vocabulary, not just over Indian city names.
- [ ] **C.** If two candidate tokens tie in probability, the decoding mechanism can pick one at random.
- [ ] **D.** All four tokens are selected simultaneously in a single softmax evaluation before the first token is decoded.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** As shown in the Notes ("For 'What is the capital of India', the top token decodes to 'New'. The model then feeds the longer sequence back in, and the next round produces 'Delhi'"), generation is strictly autoregressive.
- **Option B (Correct):** Step 5 takes dot products against every embedding in the vocabulary and applies softmax over the full vocabulary.
- **Option C (Correct):** The Notes explicitly state: "If two tokens tie, one can be picked at random."
- **Option D (Incorrect):** Only one next token is chosen per iteration of the loop.

</details>

---

### 55. Question

A developer forgets to sort probabilities in descending order inside a custom `top_p` sampler. Given `vocab = ['a', 'b', 'c', 'd']` and unsorted `probs = [0.05, 0.50, 0.35, 0.10]` with `p = 0.50`, what bug occurs?

- [ ] **A.** The sampler selects `['a', 'b']` (cumulative `0.55`) instead of `['b']` alone (`0.50`), mistakenly including the rarest token `'a'`.
- [ ] **B.** The sampler returns an empty list because `0.05 < 0.50`.
- [ ] **C.** Python raises a `ZeroDivisionError` inside `np.cumsum()`.
- [ ] **D.** The sampler switches `top_p` into `temperature = 2.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without descending sort, cumulative sum starts at `'a'` (`0.05`), then adds `'b'` (`0.55 >= 0.50`), keeping `['a', 'b']`—including the lowest-probability token `'a'` (`0.05`) while excluding `'c'` (`0.35`)!
- **Option B (Incorrect):** `np.searchsorted` finds the first cumulative sum `>= p`, which is index `1` (`0.55`).
- **Option C (Incorrect):** `np.cumsum()` performs addition, not division.
- **Option D (Incorrect):** Skipping sort corrupts the nucleus subset; it does not alter temperature.

</details>

---

### 56. Question

In a RAG-enhanced customer support pipeline, a developer wonders why the LLM can still answer questions about yesterday's product recall even though the base model's knowledge cut-off is 2024. Why does this work?

- [ ] **A.** Because RAG supplies yesterday's recall text directly inside the request's input prompt (context window), so the model reads it as input tokens without needing it in pre-trained parameters.
- [ ] **B.** Because RAG automatically runs backpropagation on the provider's GPU cluster during the prompt.
- [ ] **C.** Because `cl100k_base` encodes timestamps from the user's computer into the vocabulary.
- [ ] **D.** Because setting `temperature = 0` unlocks post-cutoff parametric memory.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As stated in the Notes and Lecture Summary, supplying external up-to-date information at query time (RAG / tool calling) bridges the knowledge cut-off without retraining.
- **Option B (Incorrect):** RAG injects retrieved text into the prompt; it does not retrain weights via backpropagation at inference.
- **Option C (Incorrect):** Tokenizers only encode text; they do not inject live world events.
- **Option D (Incorrect):** Parametric memory is frozen at pre-training regardless of temperature.

</details>

---

### 57. Question

Which edge case explains why `"What is the capital of India"` might take 6 tokens while a slightly more complex 6-word sentence might take 7 or 8 tokens in a subword tokenizer?

- [ ] **A.** Common words usually map 1-to-1 to tokens, whereas less common or longer words (like `"capital"` or `"accountability"`) can split into multiple subword pieces.
- [ ] **B.** Subword tokenizers duplicate every sixth word to maintain self-attention parity.
- [ ] **C.** Spaces are only tokenized when a sentence has more than 6 words.
- [ ] **D.** Question marks are counted as 3 separate tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes specifically point out that `"What is the capital of India"` can become 6 tokens, while a more complex 6-word sentence becomes 6–8 tokens when longer/less common words split into subwords.
- **Option B (Incorrect):** Tokenizers never duplicate words for attention parity.
- **Option C (Incorrect):** Leading spaces are folded into token representations regardless of sentence length.
- **Option D (Incorrect):** Punctuation like `?` or `.` is typically 1 token (e.g., `.` is token ID `13` in `cl100k_base`).

</details>

---

### 58. Question

A team wants an LLM to behave as close to a deterministic `RandomForestClassifier.predict()` call as possible for automated invoice field extraction. Which settings and caveats apply? (Select all that apply.)

- [ ] **A.** Set `temperature` to `0.0` (or very close to `0`, e.g., `0.0–0.2`) so greedy decoding picks the highest-probability token reliably.
- [ ] **B.** Keep prompts clearly structured and concise to control both input token cost and output consistency.
- [ ] **C.** Recognize that even at low temperature, an LLM remains a probabilistic text generator and may still occasionally vary formatting compared to a classical classifier.
- [ ] **D.** Set `temperature = 2.0` and `top_p = 1.0` to force identical JSON keys on every call.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Low temperature (`0.0–0.2`) sharpens the distribution for repeatable extraction.
- **Option B (Correct):** Clear prompts reduce ambiguity and token overhead.
- **Option C (Correct):** Pre-Read 1 Section E notes that an LLM's flexibility is also its inconsistency, whereas `RandomForestClassifier.predict()` is strictly deterministic by design.
- **Option D (Incorrect):** High temperature (`2.0`) maximizes randomness and breaks repeatable formatting.

</details>

---

### 59. Question

An AI engineer observes that `gpt-4o` costs 16.7× more per input token than `gpt-4o-mini` (`$2.50` vs `$0.15` per 1M input tokens), and also 16.7× more per output token (`$10.00` vs `$0.60` per 1M output tokens). If a customer-support classifier achieves identical accuracy on both models, what is the practical takeaway?

- [ ] **A.** Deploy `gpt-4o-mini`, because smaller/cheaper model tiers deliver massive cost savings (~16–17×) on simpler high-volume tasks without needing frontier reasoning.
- [ ] **B.** Deploy `gpt-4o` anyway because expensive models always have zero latency.
- [ ] **C.** Raise `top_p` on `gpt-4o` to reduce its per-million token rate.
- [ ] **D.** Remove the tokenizer so neither model charges for input tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read 2 Section D and Quick Reference explicitly teach using smaller, cheaper model tiers like `gpt-4o-mini` when tasks do not require top-end reasoning.
- **Option B (Incorrect):** Larger models do not have zero latency and are typically slower as well as costlier.
- **Option C (Incorrect):** `top_p` has zero effect on per-token billing rates.
- **Option D (Incorrect):** Every LLM API requires tokenization and bills per input/output token.

</details>

---

### 60. Question

Why does a BPE tokenizer trained on `"the language model generates text token by token the model predicts the next token"` split the unseen word `"tokenization"` into `['token', 'i', 'z', 'a', 't', 'i', 'o', 'n', '</w>']` instead of `['token', 'ization', '</w>']`?

- [ ] **A.** Because `'token'` appeared in the training corpus and was learned as a merge, whereas `'ization'` never appeared in that tiny corpus so no merges existed for it, forcing fallback to individual characters.
- [ ] **B.** Because BPE refuses to merge suffixes longer than 3 letters.
- [ ] **C.** Because `'ization'` is a reserved keyword in Python's `tiktoken`.
- [ ] **D.** Because BPE drops all vowels when encountering unseen words.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Directly grounded in Pre-Read 1 Section B: BPE only learns merges for pairs frequently observed during training; `'token'` was learned, while `'ization'` fell back to single characters.
- **Option B (Incorrect):** BPE has no 3-letter suffix restriction (note `'token'` itself is 5 letters).
- **Option C (Incorrect):** `'ization'` is actually a single token (`2065`) in `cl100k_base` because `cl100k_base` was trained on massive text, unlike the tiny toy corpus.
- **Option D (Incorrect):** The vowels `'i'`, `'a'`, `'i'`, `'o'` are all preserved as individual character tokens.

</details>

---

### 61. Question

When building a chatbot with a 4,000-token context window, a developer keeps a 500-token system prompt at index 0 and drops old middle/earlier user turns when history grows. Why is preserving the system prompt separately often necessary compared to naive tail-only slicing?

- [ ] **A.** Because naive tail-only slicing (like `fit_to_context()` walking backward from the newest message) drops the oldest messages first—which includes the system prompt at index 0!
- [ ] **B.** Because system prompts have negative token IDs that crash `tiktoken`.
- [ ] **C.** Because system prompts must exceed 4,000 tokens to activate self-attention.
- [ ] **D.** Because user messages cannot be decoded without the system prompt.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Pre-Read 2 Section B, `fit_to_context()` walks backward from the most recent message and drops the oldest turns—including `("system", ...)`—once `CONTEXT_LIMIT` (25) is reached!
- **Option B (Incorrect):** System prompt text uses standard non-negative vocabulary token IDs.
- **Option C (Incorrect):** System prompts are normally short; exceeding 4,000 tokens would fill the entire 4K window.
- **Option D (Incorrect):** Decoding token IDs depends only on the vocabulary, not the system prompt.

</details>

---

### 62. Question

Which of the following statements about LLM throughput and latency are accurate according to Pre-Read 2? (Select all that apply.)

- [ ] **A.** Generating 500 output tokens takes roughly proportionally longer than generating 50 output tokens because each token depends sequentially on all prior tokens.
- [ ] **B.** Published tokens/second throughput figures vary across benchmarks, providers, and server load, so they should be treated as rough guides rather than hard guarantees.
- [ ] **C.** Doubling the input prompt length doubles output latency even when the output is only 10 tokens, because input tokens are generated one by one.
- [ ] **D.** Latency is tied directly to the autoregressive `predict → sample → append → repeat` loop for output tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Pre-Read 2 Section D states that 500 output tokens take roughly proportionally longer than 50 output tokens.
- **Option B (Correct):** Pre-Read 2 Section D explicitly cautions that published tokens/second numbers vary across providers and load conditions.
- **Option C (Incorrect):** Input tokens are processed largely in parallel; it is output length that drives sequential latency.
- **Option D (Correct):** Each generated output token requires one full iteration of the autoregressive loop.

</details>

---

### 63. Question

Why does a model with `vocab_size = 50,000` need to compute 50,000 dot products at Step 5 for every single generated token?

- [ ] **A.** Because it must score how closely the current context-aware embedding aligns with every possible token in the vocabulary before softmax turns those 50,000 scores into a normalized probability distribution.
- [ ] **B.** Because BPE merges run 50,000 times per output word.
- [ ] **C.** Because each input token is multiplied by 50,000 positional embeddings.
- [ ] **D.** Because `top_p` requires 50,000 separate random seeds.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Per Step 5 in the Notes and Lecture Summary, the context-aware embedding is projected across every token embedding in the vocabulary via dot products, producing logits that softmax converts into a vocabulary-wide probability distribution.
- **Option B (Incorrect):** BPE tokenization runs once on input text, not 50,000 merges per output token.
- **Option C (Incorrect):** Each input token gets one positional embedding matching its position.
- **Option D (Incorrect):** `top_p` filters an already-computed probability distribution.

</details>

---

### 64. Question

Consider two hypothetical LLMs: Model X has a 4,000-token context window and Model Y has a 500,000-token context window. Which architectural or operational trade-offs are true? (Select all that apply.)

- [ ] **A.** Model Y can inspect much larger single inputs (such as full codebases or lengthy financial reports) in one request without truncation.
- [ ] **B.** Model Y will generally be far more expensive per full-context call because API pricing scales with token count and very large context models cost more.
- [ ] **C.** Model Y eliminates the need for tokenization because 500,000 characters fit directly without IDs.
- [ ] **D.** Even Model Y still drops earliest content if an input + output sequence exceeds 500,000 tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Large-context models (128K–1M+) handle books, full codebases, and long reports in one pass.
- **Option B (Correct):** The Notes highlight that large-context-window models are very expensive and billing is per token.
- **Option C (Incorrect):** All LLMs tokenize text into token IDs; context windows are measured in tokens, not characters.
- **Option D (Correct):** Pre-Read 2 warns that a bigger window is just a bigger whiteboard—exceeding the limit still drops old tokens.

</details>

---

### 65. Question

In a bilingual English-French customer support deployment, why might a French prompt consume more tokens than an English prompt of the same word count on an English-heavy tokenizer?

- [ ] **A.** Because French words and accented characters appear less frequently in English-centric training merges, causing the subword tokenizer to break them into more subword pieces.
- [ ] **B.** Because English words have `temperature = 0` while French words have `temperature = 2`.
- [ ] **C.** Because French text bypasses `cl100k_base` and uses linear regression.
- [ ] **D.** Because French sentences always trigger `top_p = 1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Notes and Pre-Read 1 explain that less common/non-standard tokens split into smaller subword pieces, and bilingual coverage requires more tokens/vocabulary capacity.
- **Option B (Incorrect):** Temperature is a decoding parameter unrelated to input language.
- **Option C (Incorrect):** All input text goes through the model's tokenizer.
- **Option D (Incorrect):** `top_p` is set by the developer, not triggered by language.

</details>

---

### 66. Question

A developer sets `temperature = 0.01` on a factual Q&A prompt (`"What is the capital of India?"`). What happens mathematically to the softmax probabilities compared to `temperature = 1.0`?

- [ ] **A.** Dividing logits by `0.01` multiplies every logit by `100`, exponentially amplifying the gap between the top logit and all others so the top token's probability approaches `1.0` (100%).
- [ ] **B.** Dividing logits by `0.01` shrinks all logits toward `0`, making every vocabulary token equally likely.
- [ ] **C.** Softmax outputs negative probabilities for non-winning tokens.
- [ ] **D.** The model stops predicting `"New"` and outputs `"Paris"` instead.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As demonstrated in Pre-Read 2 Section C (`T=0.01: max prob = 1.0`), dividing by `0.01` scales logits by `100×`, causing `exp(x)` of the maximum logit to completely dominate the softmax sum.
- **Option B (Incorrect):** Shrinking logits toward `0` happens when dividing by a *large* `T` (e.g., `T = 2.0`), not `0.01`.
- **Option C (Incorrect):** Softmax outputs are always strictly in `[0, 1]`.
- **Option D (Incorrect):** Low temperature preserves the argmax token (`"New"`), only increasing its probability toward `1.0`.

</details>

---

### 67. Question

An educational app displays word analogies using 300-dimensional embeddings versus 50-dimensional embeddings. According to the Notes, what trade-off does increasing from 50 to 300 dimensions create?

- [ ] **A.** Higher representation accuracy for word relationships, at the cost of higher computational complexity.
- [ ] **B.** Lower accuracy and lower computational complexity.
- [ ] **C.** Exact 1-token-per-word encoding with zero subword splits.
- [ ] **D.** Elimination of positional embeddings from the Transformer pipeline.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes' dimension trade-off table explicitly states: Higher dimensions → Better accuracy, Higher computational complexity; Lower dimensions → Less accurate, Cheaper.
- **Option B (Incorrect):** Decreasing dimensions lowers accuracy and compute, not increasing them.
- **Option C (Incorrect):** Embedding dimension is independent of tokenizer subword splitting.
- **Option D (Incorrect):** Positional embeddings are still added regardless of embedding dimension (e.g., 50 or 300).

</details>

---

### 68. Question

Which of the following are valid statements about why `"Dog bites man"` and `"Man bites dog"` produce different context-aware embeddings in a Transformer? (Select all that apply.)

- [ ] **A.** Even though both sentences contain the same words, their tokens appear at different sequence positions (1, 2, 3), so different positional embeddings are added to `"Dog"` and `"Man"`.
- [ ] **B.** Self-attention operates on those position-aware embeddings, capturing pairwise order-dependent relationships across the sentence.
- [ ] **C.** Positional embeddings are appended only at the final softmax layer after decoding.
- [ ] **D.** Without positional embeddings, `"What is the capital of India"` and `"India capital of what is"` would look order-identical to attention.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Lecture Summary Step 3 specifically uses `"Dog bites man"` vs `"Man bites dog"` to illustrate why positional encodings are added to token embeddings.
- **Option B (Correct):** Self-attention mixes the position-aware embeddings to produce distinct context-aware representations.
- **Option C (Incorrect):** Positional embeddings are added right after token embeddings, *before* self-attention.
- **Option D (Correct):** The Notes explain that reordering `"What is the capital of India"` muddles meaning, requiring positional embeddings before attention.

</details>

---

### 69. Question

A data engineer needs to choose between training a custom model from scratch vs. prompting an existing LLM vs. fine-tuning an open-weight LLM. Based on the course materials, which statements hold true? (Select all that apply.)

- [ ] **A.** Prompting a pre-trained LLM requires zero labeled training examples for your task—just a natural-language prompt.
- [ ] **B.** Fine-tuning an LLM is less common for everyday tasks and more expensive than prompting, whereas classical ML is routinely trained from scratch on your `(X, y)` dataset.
- [ ] **C.** Pre-training a frontier LLM from scratch requires massive internet-scale data and billions of parameter updates, which end users typically do not perform themselves.
- [ ] **D.** Prompting an LLM permanently rewrites the provider's base weights for all other users.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read 2 Section E states "Data needed to start: None for your specific task — just a prompt."
- **Option B (Correct):** Pre-Read 1 Section E notes customization is mostly prompting, or fine-tuning less commonly/more expensively.
- **Option C (Correct):** Notes & Lecture Summary emphasize that providers pre-train LLMs on massive datasets; users consume them pre-trained.
- **Option D (Incorrect):** Prompting is stateless inference and never alters base model weights.

</details>

---

### 70. Question

Why does a model like `Llama 2 7B` encode far more general linguistic and world knowledge than a Module 2 linear model `Y = B0 + B1*x1 + B2*x2`?

- [ ] **A.** Because `Llama 2 7B` has 7 billion learnable weights tuned across massive text corpora to capture grammar, semantics, and facts, whereas the linear equation has only 3 parameters fit to two numeric features.
- [ ] **B.** Because `Llama 2 7B` connects to an external SQL database on every dot product.
- [ ] **C.** Because `7B` stands for 7 bytes of context window memory.
- [ ] **D.** Because `Llama 2 7B` uses Gini impurity instead of softmax.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explicitly contrast `Y = B0 + B1*x1 + B2*x2` (3 parameters) against `Llama 2 7B` (7 billion = 7 × 10⁹ parameters) to explain why LLMs are called "large" and how they store knowledge.
- **Option B (Incorrect):** Base LLMs store knowledge parametrically without querying external SQL databases.
- **Option C (Incorrect):** `7B` stands for 7 billion parameters, not 7 bytes.
- **Option D (Incorrect):** Transformer LLMs use softmax for next-token probabilities.

</details>

---

### 71. Question

Look at the notebook code and exact stdout from `LLM Fundamentals How Language Models Work.ipynb`:

```python
import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
text = "Language models predict the next token."
tokens = encoding.encode(text)
for token_id in tokens:
    piece = encoding.decode([token_id])
    print(f"  {token_id:>6} -> {piece!r}")
```

Output:
```rust
   14126 -> 'Language'
    4211 -> ' models'
    7168 -> ' predict'
     279 -> ' the'
    1828 -> ' next'
    4037 -> ' token'
      13 -> '.'
```

Why does `' models'` start with a leading space in the decoded piece, whereas `'Language'` and `'.'` do not?

- [ ] **A.** Because `cl100k_base` attaches leading spaces to the following word token (`' models'`, `' predict'`, `' the'`), while `'Language'` is at the start of the string with no preceding space and `'.'` immediately follows `'token'` with no space.
- [ ] **B.** Because `encoding.decode([token_id])` automatically prepends a space to every token except nouns and punctuation.
- [ ] **C.** Because `tiktoken` strips the space after `'Language'` and duplicates it onto every subsequent token randomly.
- [ ] **D.** Because `4211` is an invalid token ID that Python pads with `' '`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In BPE tokenizers like `cl100k_base`, spaces between words are typically merged as leading prefixes on the following word token (`' models'`), whereas index-0 `'Language'` and adjacent punctuation `'.'` have no leading space.
- **Option B (Incorrect):** `decode()` returns the exact substring represented by that token ID; it does not artificially insert spaces.
- **Option C (Incorrect):** Tokenization is deterministic and lossless; `'Language'` + `' models'` + ... reconstructs `"Language models predict the next token."` verbatim.
- **Option D (Incorrect):** `4211` is a valid vocabulary token ID representing `' models'`.

</details>

---

### 72. Question

Examine Cells 5–7 from `LLM Fundamentals How Language Models Work.ipynb`:

```python
text2 = "language is the mode of communication and language."
tokens2 = encoding.encode(text2)
for token_id in tokens2:
    piece = encoding.decode([token_id])
    print(f"  {token_id:>6} -> {piece!r}")
```

Output:
```rust
   11789 -> 'language'
     374 -> ' is'
     279 -> ' the'
    3941 -> ' mode'
     315 -> ' of'
   10758 -> ' communication'
     323 -> ' and'
    4221 -> ' language'
      13 -> '.'
```

Which statements are directly confirmed by comparing Cells 2–4 and Cells 5–7? (Select all that apply.)

- [ ] **A.** The token `' the'` (`279`) and `'.'` (`13`) keep the exact same token IDs across both sentences.
- [ ] **B.** `'Language'` (`14126`), `'language'` (`11789`), and `' language'` (`4221`) all map to three distinct token IDs due to case sensitivity and leading whitespace.
- [ ] **C.** `len(tokens2)` is `9`, meaning every word plus the trailing period became one token in `text2`.
- [ ] **D.** Changing `"Language"` to `"language"` keeps the same token ID `14126`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both outputs show `279 -> ' the'` and `13 -> '.'`.
- **Option B (Correct):** Capitalization (`14126` vs `11789`) and leading space (`11789` vs `4221`) produce completely different vocabulary IDs.
- **Option C (Correct):** There are 9 lines in the output (`len(tokens2) == 9`), 8 words + 1 period.
- **Option D (Incorrect):** `'Language'` is `14126` while `'language'` is `11789`.

</details>

---

### 73. Question

Look closely at Cell 8 of `LLM Fundamentals How Language Models Work.ipynb`:

```python
my_sentence = "I like to program in "  # write your own sentence, at least 8 words
tokens = encoding.encode(my_sentence)
print("Number of tokens:", tokens)
```

Actual output in the notebook:
```rust
Number of tokens: [40, 1093, 311, 2068, 304, 220]
      40 -> 'I'
    1093 -> ' like'
     311 -> ' to'
    2068 -> ' program'
     304 -> ' in'
     220 -> ' '
```

What two subtle behaviors does this cell output reveal?

- [ ] **A.** First, `print("Number of tokens:", tokens)` actually prints the list of token IDs rather than `len(tokens)` (which is `6`); second, the trailing space at the end of `"I like to program in "` is tokenized as its own token `220 -> ' '`.
- [ ] **B.** `encoding.encode()` strips trailing spaces automatically and returns the length integer `6`.
- [ ] **C.** `220` is an end-of-sentence error token thrown when a sentence has fewer than 8 words.
- [ ] **D.** `encoding.decode([220])` raises a `KeyError` because spaces have no token ID.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 8, `tokens` is a Python `list` of 6 integers (`[40, 1093, 311, 2068, 304, 220]`), not `len(tokens)`, and the trailing space `' '` maps explicitly to token ID `220`!
- **Option B (Incorrect):** `encode()` preserves the trailing space as `220` and returns a list of token IDs.
- **Option C (Incorrect):** `tiktoken` does not enforce word-count comments; `220` is simply the token ID for `' '`.
- **Option D (Incorrect):** `encoding.decode([220])` succeeds and prints `' '` as shown in the notebook output.

</details>

---

### 74. Question

Consider the `softmax` implementation from Pre-Read 1 and Pre-Read 2:

```python
def softmax(x, temperature=1.0):
    x = x / temperature
    exp_x = np.exp(x - np.max(x))
    return exp_x / exp_x.sum()
```

Why is `- np.max(x)` subtracted inside `np.exp(x - np.max(x))`, and what happens if `temperature = 0` is passed directly to this Python function?

- [ ] **A.** Subtracting `np.max(x)` prevents numerical overflow in `exp()` without changing the resulting probabilities; passing `temperature = 0` causes division by zero (`ZeroDivisionError` or `inf`/`nan` in NumPy).
- [ ] **B.** Subtracting `np.max(x)` sets the highest-logit token's probability to `0.0`; passing `temperature = 0` returns `[1.0, 0.0, ...]`.
- [ ] **C.** Subtracting `np.max(x)` sorts the array in descending order for `top_p`; passing `temperature = 0` converts `x` to integers.
- [ ] **D.** Subtracting `np.max(x)` turns softmax into Gini impurity; passing `temperature = 0` disables `np.exp`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Subtracting a constant `c = max(x)` shifts all exponents to `≤ 0` (preventing `exp()` overflow while cancelling out in numerator/denominator); however, literal `temperature = 0` triggers `x / 0` (`ZeroDivisionError` for Python floats or `inf`/`nan` warnings in NumPy), which is why production APIs treat `T = 0` as a special case (argmax / greedy) or small epsilon like `0.01`.
- **Option B (Incorrect):** `exp(0) = 1`, which gives the *largest* value, not `0.0`, and literal `x / 0` does not cleanly yield `[1.0, 0.0, ...]`.
- **Option C (Incorrect):** Subtraction does not sort array elements.
- **Option D (Incorrect):** `softmax` does not compute Gini impurity.

</details>

---

### 75. Question

Inspect the `top_p_filter` function from Pre-Read 2:

```python
def top_p_filter(vocab, probs, p):
    order = np.argsort(-probs)
    sorted_words = [vocab[i] for i in order]
    sorted_probs = probs[order]
    cumulative = np.cumsum(sorted_probs)
    cutoff = min(int(np.searchsorted(cumulative, p)) + 1, len(vocab))
    kept_probs = sorted_probs[:cutoff]
    renormalized = kept_probs / kept_probs.sum()
    return sorted_words[:cutoff], renormalized, float(cumulative[cutoff-1])
```

Which statements accurately explain how each line of `top_p_filter` works? (Select all that apply.)

- [ ] **A.** `np.argsort(-probs)` produces indices that sort `probs` in descending order (highest probability first).
- [ ] **B.** `np.searchsorted(cumulative, p) + 1` finds how many leading tokens are needed so that the slice `[:cutoff]` includes the token that first reaches or crosses `p`.
- [ ] **C.** `kept_probs / kept_probs.sum()` renormalizes the surviving probabilities so they sum back to `1.0` before sampling.
- [ ] **D.** `min(..., len(vocab))` prevents an index-out-of-bounds slice when `p = 1.0` and floating-point rounding causes `cumulative[-1]` to be `0.9999999999999999` (slightly `< 1.0`).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Negating `probs` before `argsort` yields descending index order.
- **Option B (Correct):** `searchsorted` returns the 0-based index where `p` would be inserted (the first element `>= p`), so `+ 1` makes the Python slice `[:cutoff]` inclusive of that token.
- **Option C (Correct):** After dropping tail tokens, dividing by `kept_probs.sum()` ensures a valid probability distribution summing to `1.0`.
- **Option D (Correct):** When `p = 1.0` and float sums end slightly below `1.0`, `searchsorted` returns `len(vocab)`, so `+ 1` would be `len(vocab) + 1` and `cumulative[cutoff - 1]` would raise `IndexError` without `min(..., len(vocab))`!

</details>

---

### 76. Question

Trace the `fit_to_context` function from Pre-Read 2:

```python
conversation = [
    ("system", "You are a helpful customer support assistant for an airline."),
    ("user", "Hi, I need to change my flight booking for next week."),
    ("assistant", "Sure, could you share your booking reference number?"),
    ("user", "It's AB123XYZ, flying from Delhi to Mumbai on the 14th."),
    ("assistant", "Thanks! I see that booking. What date would you like to move it to?"),
    ("user", "Can we move it to the 20th instead, same route please."),
]

def count_tokens(text):
    return len(text.split())

def fit_to_context(messages, limit):
    kept, total = [], 0
    for role, text in reversed(messages):
        t = count_tokens(text)
        if total + t > limit:
            break
        kept.append((role, text))
        total += t
    kept.reverse()
    return kept, total
```

Why is `kept.reverse()` called at the end of `fit_to_context`?

- [ ] **A.** Because iterating over `reversed(messages)` appends the newest messages first (reverse chronological order), so `kept.reverse()` restores the surviving messages to chronological order.
- [ ] **B.** Because `count_tokens` counts words backward from right to left.
- [ ] **C.** Because LLM APIs require the `user` role to always appear before the `system` role.
- [ ] **D.** Because `kept.reverse()` sorts messages alphabetically by `role`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Walking backward picks the most recent messages first (`user`, then `assistant`), so `kept` is initially newest-to-oldest; `kept.reverse()` restores proper conversational sequence.
- **Option B (Incorrect):** `len(text.split())` simply counts whitespace-delimited words regardless of order.
- **Option C (Incorrect):** Chronological order (and `system` first if retained) is standard, not `user` before `system`.
- **Option D (Incorrect):** `list.reverse()` reverses list order in-place, not alphabetically.

</details>

---

### 77. Question

Look at the `break` statement inside `fit_to_context(messages, limit)` from Question 76:

```python
for role, text in reversed(messages):
    t = count_tokens(text)
    if total + t > limit:
        break
    kept.append((role, text))
    total += t
```

Suppose `limit = 20`, and the last 3 messages from newest to oldest have token counts `[11, 14, 5]`. What does `fit_to_context` return for `(len(kept), total)`?

- [ ] **A.** `(2, 16)` because it skips the 14-token message and keeps the 5-token one.
- [ ] **B.** `(1, 11)` because `11 + 14 = 25 > 20` triggers `break`, stopping the loop immediately instead of skipping over the middle message.
- [ ] **C.** `(2, 25)` because it checks the limit after appending.
- [ ] **D.** `(0, 0)` because `11 > 20` is false, causing an early break.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Using `break` (rather than `continue`) stops immediately—which prevents creating a disjointed conversation with a missing middle turn!
- **Option B (Correct):** Message 1 (newest, 11 tokens): `0 + 11 <= 20` → kept (`total = 11`). Message 2 (14 tokens): `11 + 14 = 25 > 20` → `break`. Result: `len(kept) = 1`, `total = 11`.
- **Option C (Incorrect):** The `if total + t > limit: break` check runs *before* `kept.append(...)`.
- **Option D (Incorrect):** `0 + 11 > 20` is `False`, so the newest message is kept.

</details>

---

### 78. Question

Examine the BPE `merge_pair` function in Pre-Read 2:

```python
def merge_pair(pair, word_freqs):
    bigram, replacement = ' '.join(pair), ''.join(pair)
    return {w.replace(bigram, replacement): f for w, f in word_freqs.items()}
```

If `word_freqs` is `{'l o w </w>': 1, 'l o w e r </w>': 1}` and `pair` is `('l', 'o')`, what does `merge_pair(pair, word_freqs)` return?

- [ ] **A.** `{'lo w </w>': 1, 'lo w e r </w>': 1}`
- [ ] **B.** `{'low </w>': 1, 'lower </w>': 1}`
- [ ] **C.** `{'l o w </w>': 2, 'l o w e r </w>': 2}`
- [ ] **D.** `{'lo w</w>': 1, 'lo w e r</w>': 1}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `bigram` is `'l o'` and `replacement` is `'lo'`, so `w.replace('l o', 'lo')` merges `'l'` and `'o'` into `'lo'` while keeping spaces between remaining symbols (`'lo w </w>'` and `'lo w e r </w>'`).
- **Option B (Incorrect):** Only `'l o'` is replaced, not `'w e r'`.
- **Option C (Incorrect):** Frequencies `f` remain `1` and `1`, unchanged.
- **Option D (Incorrect):** `</w>` still has a leading space until a merge involving `</w>` occurs.

</details>

---

### 79. Question

Inspect the `tokenize_word` function from Pre-Read 2:

```python
def tokenize_word(word, merges):
    tokens = list(word) + ['</w>']
    for pair in merges:
        i, new_tokens = 0, []
        while i < len(tokens):
            if i < len(tokens)-1 and (tokens[i], tokens[i+1]) == pair:
                new_tokens.append(tokens[i]+tokens[i+1])
                i += 2
            else:
                new_tokens.append(tokens[i])
                i += 1
        tokens = new_tokens
    return tokens
```

Why does the `if` branch advance `i += 2` whereas the `else` branch advances `i += 1`?

- [ ] **A.** When `(tokens[i], tokens[i+1])` matches the current merge `pair`, two adjacent tokens are combined into one merged token, so both positions `i` and `i+1` are consumed (`i += 2`); otherwise only `tokens[i]` is copied (`i += 1`).
- [ ] **B.** Advancing `i += 2` skips every vowel in `word`.
- [ ] **C.** Advancing `i += 2` deletes `</w>` from the end of `tokens`.
- [ ] **D.** Advancing `i += 2` reverses the merge order in `merges`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Merging consumes two consecutive symbols `tokens[i]` and `tokens[i+1]` into `tokens[i] + tokens[i+1]`, so the cursor jumps ahead by 2; non-matching tokens are copied singly with `i += 1`.
- **Option B (Incorrect):** `i += 2` is triggered strictly by `(tokens[i], tokens[i+1]) == pair`, not vowels.
- **Option C (Incorrect):** `</w>` is preserved (and merged if `pair` ends in `'</w>'`).
- **Option D (Incorrect):** `merges` is iterated in learned priority order from start to end.

</details>

---

### 80. Question

Given the 8 BPE merges learned in Pre-Read 2:
```rust
1: ('w', 'e') -> 'we'
2: ('l', 'o') -> 'lo'
3: ('r', '</w>') -> 'r</w>'
4: ('s', 't') -> 'st'
5: ('st', '</w>') -> 'st</w>'
6: ('n', 'e') -> 'ne'
7: ('w', 'i') -> 'wi'
8: ('wi', 'd') -> 'wid'
```

What exact token list does `tokenize_word("widest", merges)` return?

- [ ] **A.** `['w', 'i', 'd', 'e', 's', 't', '</w>']`
- [ ] **B.** `['wid', 'e', 'st</w>']`
- [ ] **C.** `['wi', 'd', 'e', 'st', '</w>']`
- [ ] **D.** `['wid', 'est</w>']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Merges 4, 5, 7, and 8 all match substrings in `"widest"`.
- **Option B (Correct):** Starting from `['w','i','d','e','s','t','</w>']`: Merge 4 (`('s','t')`) → `'st'`; Merge 5 (`('st','</w>')`) → `'st</w>'`; Merge 7 (`('w','i')`) → `'wi'`; Merge 8 (`('wi','d')`) → `'wid'`. Final tokens: `['wid', 'e', 'st</w>']`.
- **Option C (Incorrect):** Merges 5 (`'st'+'</w>'`) and 8 (`'wi'+'d'`) are also in `merges` and apply here.
- **Option D (Incorrect):** There is no merge rule for `('e', 'st</w>')` in the 8 merges.

</details>

---

### 81. Question

Using the same 8 BPE merges from Question 80, what does `tokenize_word("stew", merges)` return?

- [ ] **A.** `['st', 'e', 'w', '</w>']`
- [ ] **B.** `['s', 't', 'e', 'w</w>']`
- [ ] **C.** `['st', 'we', '</w>']`
- [ ] **D.** `['st</w>', 'e', 'w']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Starting from `['s', 't', 'e', 'w', '</w>']`: Merge 1 `('w', 'e')` does not match (`'e', 'w'` is reversed); Merge 4 `('s', 't')` merges `'s'` and `'t'` into `'st'`; Merge 5 `('st', '</w>')` does not match because `'st'` is followed by `'e'`. Output: `['st', 'e', 'w', '</w>']`.
- **Option B (Incorrect):** `('s', 't')` is Merge 4 so it merges to `'st'`, and there is no `('w', '</w>')` merge.
- **Option C (Incorrect):** BPE respects exact left-to-right pair order: `('w', 'e')` does not match `('e', 'w')`.
- **Option D (Incorrect):** `</w>` stays at the end of the word, not attached to `'st'`.

</details>

---

### 82. Question

Look at the bigram next-token generator from Pre-Read 2:

```python
training_text = """
the cat sat on the mat the dog sat on the floor
the cat ran to the door the dog ran to the park
the cat sat on the chair the dog sat on the mat
""".split()

bigram_counts = defaultdict(Counter)
for i in range(len(training_text) - 1):
    bigram_counts[training_text[i]][training_text[i+1]] += 1
```

Why does the loop run up to `len(training_text) - 1` rather than `len(training_text)`?

- [ ] **A.** Because the last word in `training_text` (`training_text[-1]`) has no `training_text[i+1]` following it, so accessing `i+1` at the final index would raise an `IndexError`.
- [ ] **B.** Because `defaultdict(Counter)` ignores the first word `"the"` unless `- 1` is included.
- [ ] **C.** Because Python's `range(n)` is inclusive of `n`.
- [ ] **D.** Because `.split()` appends a trailing `</w>` token that must be skipped.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At `i = len(training_text) - 1`, `training_text[i+1]` would be out of bounds and raise `IndexError`.
- **Option B (Incorrect):** `i` starts at `0`, so the first word `"the"` is included; `- 1` protects the upper bound.
- **Option C (Incorrect):** `range(n)` stops at `n - 1`.
- **Option D (Incorrect):** `str.split()` splits on whitespace and never appends `</w>`.

</details>

---

### 83. Question

Inspect the `generate` function from Pre-Read 2:

```python
def generate(start_word, num_steps, seed):
    random.seed(seed)
    tokens = [start_word]
    for _ in range(num_steps):
        dist = bigram_counts[tokens[-1]]
        words, weights = zip(*dist.items())
        next_word = random.choices(words, weights=weights, k=1)[0]
        tokens.append(next_word)
    return tokens
```

Which statements about `generate("the", 6, seed=1)` are true? (Select all that apply.)

- [ ] **A.** The returned list `tokens` has length `7` (1 start word + 6 newly generated words).
- [ ] **B.** At each step, the function looks up `bigram_counts[tokens[-1]]`, meaning this toy bigram model only conditions on the single most recent token rather than the entire conversation.
- [ ] **C.** `random.choices(..., k=1)` returns a 1-element list, so `[0]` extracts the string token before appending it.
- [ ] **D.** Calling `generate("the", 6, seed=1)` twice with the same `seed=1` produces two completely different lists.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `tokens` starts with `[start_word]` (length 1) and appends 6 times (`num_steps = 6`), matching the observed length-7 output `['the', 'cat', 'ran', 'to', 'the', 'dog', 'sat']`.
- **Option B (Correct):** `tokens[-1]` looks only at the last word (a bigram limitation), whereas a real Transformer attends over all tokens in the context window.
- **Option C (Correct):** `random.choices` always returns a list of length `k`, hence `[0]` unpacks the chosen word.
- **Option D (Incorrect):** Setting `random.seed(1)` makes the pseudo-random sequence reproducible across calls.

</details>

---

### 84. Question

Look at the `tiktoken` behavior in `LLM Fundamentals How Language Models Work.ipynb` (Cells 0–4):

```python
import tiktoken
encoding = tiktoken.get_encoding("cl100k_base")
text = "Language models predict the next token."
tokens = encoding.encode(text)
```

What are the return types of `encoding.encode(text)` and `encoding.decode([token_id])` respectively?

- [ ] **A.** `encode` returns a `list` of `int`s (token IDs), and `decode` returns a `str`.
- [ ] **B.** `encode` returns a `dict` mapping words to probabilities, and `decode` returns a `numpy.ndarray`.
- [ ] **C.** `encode` returns a `str` of space-separated subwords, and `decode` returns a `list` of `int`s.
- [ ] **D.** Both `encode` and `decode` return `tuple`s of `(word, count)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the notebook, `tokens` is `[14126, 4211, ...]` (`list[int]`), and `encoding.decode([token_id])` returns a string such as `'Language'` or `' models'`.
- **Option B (Incorrect):** `tiktoken` handles tokenization IDs and text strings, not probability dicts or NumPy arrays.
- **Option C (Incorrect):** That swaps/misstates the types.
- **Option D (Incorrect):** Neither function returns `(word, count)` tuples.

</details>

---

### 85. Question

In Cell 4 of `LLM Fundamentals How Language Models Work.ipynb`:

```python
for token_id in tokens:
    piece = encoding.decode([token_id])
    print(f"  {token_id:>6} -> {piece!r}")
```

Why is `[token_id]` wrapped in square brackets inside `encoding.decode([token_id])`, and what does `{piece!r}` do in the f-string?

- [ ] **A.** `encoding.decode()` expects a sequence/list of integers rather than a bare `int`; `{piece!r}` formats `piece` using `repr()` so quotes and leading spaces (e.g., `' models'`) are visibly displayed.
- [ ] **B.** `[token_id]` converts `token_id` to a `set` to remove duplicates; `{piece!r}` reverses the string.
- [ ] **C.** `[token_id]` runs softmax over 1 token; `{piece!r}` rounds floating-point values.
- [ ] **D.** `[token_id]` tells `tiktoken` to ignore punctuation; `{piece!r}` converts lowercase to uppercase.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `tiktoken`'s `decode` takes a `Sequence[int]` (so passing a bare `int` raises `TypeError`), and `!r` invokes `repr(piece)` so leading/trailing spaces like `' '` and `' models'` are clearly visible in quotes.
- **Option B (Incorrect):** Square brackets create a `list`, not a `set`, and `!r` calls `repr()`, not string reversal.
- **Option C (Incorrect):** `decode` does not run softmax, and `piece` is a `str`, not a float.
- **Option D (Incorrect):** Punctuation like `'.'` (`13`) is decoded normally, and `!r` preserves case.

</details>

---

### 86. Question

Look at the `estimate_cost` snippet from Pre-Read 2:

```python
PRICING = {
    "gpt-4o-mini": {"input": 0.15, "output": 0.60},   # USD per 1M tokens
    "gpt-4o":      {"input": 2.50, "output": 10.00},  # USD per 1M tokens
}

def estimate_cost(model, input_tokens, output_tokens):
    rates = PRICING[model]
    cost = (input_tokens / 1_000_000) * rates["input"] + (output_tokens / 1_000_000) * rates["output"]
    return round(cost, 6)
```

What happens if you call `estimate_cost("claude-3-5-sonnet", 500, 200)` with this dictionary, and why does the function divide by `1_000_000`?

- [ ] **A.** It raises a `KeyError` because `"claude-3-5-sonnet"` is not in `PRICING`; dividing by `1_000_000` converts token counts into millions of tokens since rates are quoted per 1M tokens.
- [ ] **B.** It returns `0.0` by default; dividing by `1_000_000` converts USD into cents.
- [ ] **C.** It falls back to `"gpt-4o-mini"`; dividing by `1_000_000` accounts for `temperature = 1.0`.
- [ ] **D.** It raises a `ValueError` because `500` is less than `1_000_000`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `PRICING[model]` uses direct dict indexing, raising `KeyError` on unknown keys; `1_000_000` (underscore numeric literal for 1 million) scales token counts to match per-million-token rates.
- **Option B (Incorrect):** Direct indexing `PRICING[model]` does not return `0.0` on missing keys, and the unit remains USD.
- **Option C (Incorrect):** There is no `.get()` fallback to `"gpt-4o-mini"`.
- **Option D (Incorrect):** Standard float division `(500 / 1_000_000)` works cleanly for any token count.

</details>

---

### 87. Question

Examine the `tiktoken` script from the Notes:

```python
import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
text = "Language models predict the next token."
tokens = encoding.encode(text)
print(tokens)
```

Which statements about `tiktoken.get_encoding("cl100k_base")` are true? (Select all that apply.)

- [ ] **A.** Loading `"cl100k_base"` downloads/loads the vocabulary into local memory, after which `encode()` and `decode()` run locally without calling an LLM API.
- [ ] **B.** Calling `encoding.decode(tokens)` on the full `tokens` list reconstructs `"Language models predict the next token."`.
- [ ] **C.** Repeated identical occurrences of `" the"` inside a longer string receive the exact same token ID (`279`).
- [ ] **D.** Running `encoding.encode(text)` makes a billed OpenAI API call and charges `$0.15` per million tokens.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** As stated in the Notes ("Loading the encoding downloads the vocabulary. The entire vocabulary lands in local memory"), `tiktoken` runs locally.
- **Option B (Correct):** `encode` and `decode` are lossless inverses.
- **Option C (Correct):** The Notes emphasize: "Repeated words reuse the same ID" (given identical casing and leading whitespace).
- **Option D (Incorrect):** Local tokenization with `tiktoken` is free and makes no LLM inference API call.

</details>

---

### 88. Question

Look at the `softmax` loop in Pre-Read 2:

```python
vocab = ["practice", "immerse", "study", "travel", "memorize", "give up"]
logits = np.array([4.2, 3.9, 3.1, 2.8, 1.5, -2.0])

for T in [0.3, 1.0, 2.0]:
    probs = softmax(logits / T)
    print(f"T={T}: max prob = {round(float(probs.max()), 4)}, entropy = {round(float(-(probs*np.log(probs)).sum()), 4)}")
```

What happens to `probs.max()` and `entropy` as `T` increases from `0.3` to `1.0` to `2.0`?

- [ ] **A.** `probs.max()` increases and `entropy` decreases, making output more deterministic.
- [ ] **B.** `probs.max()` decreases (`0.7128 → 0.4185 → 0.3088`) and `entropy` increases (`0.6997 → 1.343 → 1.5715`), reflecting a flatter, more uncertain/varied distribution.
- [ ] **C.** Both `probs.max()` and `entropy` remain constant because `softmax` ignores scalar division.
- [ ] **D.** `entropy` becomes negative at `T = 2.0` because `probs` exceed `1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That describes *decreasing* temperature, not increasing it.
- **Option B (Correct):** Directly observed in Pre-Read 2 Section C output: raising `T` flattens probabilities (peak drops from `0.7128` to `0.3088`) and increases Shannon entropy (`0.6997` to `1.5715`).
- **Option C (Incorrect):** Dividing logits by `T` before exponentiating directly reshapes softmax outputs.
- **Option D (Incorrect):** Probabilities are always in `(0, 1]` and `-∑ p log(p)` is always `≥ 0`.

</details>

---

### 89. Question

Compare the two `top_p_filter` implementations in Pre-Read 1 and Pre-Read 2:

```python
# Pre-Read 1
def top_p_filter(vocab, probs, p=0.9):
    sorted_idx = np.argsort(probs)[::-1]
    cumulative = np.cumsum(probs[sorted_idx])
    cutoff = np.searchsorted(cumulative, p) + 1
    return [vocab[i] for i in sorted_idx[:cutoff]]
```

If `vocab = ['cat', 'dog', 'car', 'house', 'tree']` and at `T = 1.0` the probabilities are `[0.4212, 0.3449, 0.094, 0.0769, 0.063]`, why does `top_p_filter(vocab, probs, p=0.5)` return `['cat', 'dog']` instead of just `['cat']`?

- [ ] **A.** Because `'cat'` alone has cumulative probability `0.4212 < 0.5`, so `'dog'` (`0.4212 + 0.3449 = 0.7661 >= 0.5`) must also be included to reach at least `p = 0.5`.
- [ ] **B.** Because `top_p_filter` always requires a minimum of 2 tokens regardless of `p`.
- [ ] **C.** Because `np.argsort(probs)[::-1]` sorts in ascending order, putting `'tree'` first.
- [ ] **D.** Because `+ 1` always adds one extra random token beyond the threshold.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `cumulative` is `[0.4212, 0.7661, ...]`. `np.searchsorted(cumulative, 0.5)` returns index `1` (the first cumulative value `>= 0.5`), so `cutoff = 1 + 1 = 2`, returning `['cat', 'dog']`.
- **Option B (Incorrect):** If `p = 0.3`, `searchsorted` returns `0` and `cutoff = 1`, returning just `['cat']`.
- **Option C (Incorrect):** `[::-1]` reverses `argsort`, producing descending order.
- **Option D (Incorrect):** `+ 1` is needed solely to convert the 0-based `searchsorted` index into an exclusive Python slice end index.

</details>

---

### 90. Question

Look at the context window simulation in Pre-Read 1:

```python
context_window_limit = 8
full_sequence = list(range(1, 15))  # 14 tokens

visible = full_sequence[-context_window_limit:]
invisible = full_sequence[:-context_window_limit]
```

What exact lists do `visible` and `invisible` evaluate to?

- [ ] **A.** `visible = [1, 2, 3, 4, 5, 6, 7, 8]`, `invisible = [9, 10, 11, 12, 13, 14]`
- [ ] **B.** `visible = [7, 8, 9, 10, 11, 12, 13, 14]`, `invisible = [1, 2, 3, 4, 5, 6]`
- [ ] **C.** `visible = [6, 7, 8, 9, 10, 11, 12, 13]`, `invisible = [1, 2, 3, 4, 5, 14]`
- [ ] **D.** `visible = [8, 9, 10, 11, 12, 13, 14]`, `invisible = [1, 2, 3, 4, 5, 6, 7]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** That keeps the *oldest* 8 tokens instead of the *most recent* 8 tokens (`[-8:]`).
- **Option B (Correct):** `full_sequence` has 14 elements (`1` to `14`). `[-8:]` takes the last 8 (`7..14`), and `[:-8]` takes the first 6 (`1..6`), matching Pre-Read 1's actual output.
- **Option C (Incorrect):** Token `14` is the newest token and belongs in `visible`.
- **Option D (Incorrect):** `[8..14]` has only 7 elements, not 8.

</details>

---

### 91. Question

A student writes a buggy version of `top_p_filter`:

```python
def buggy_top_p(vocab, probs, p=0.6):
    cumulative = np.cumsum(probs)  # forgot to sort descending!
    cutoff = np.searchsorted(cumulative, p) + 1
    return [vocab[i] for i in range(cutoff)]
```

Given `vocab = ['rare', 'medium', 'common']` and `probs = np.array([0.1, 0.3, 0.6])`, what does `buggy_top_p` return versus a correct descending `top_p` filter?

- [ ] **A.** `buggy_top_p` returns `['rare', 'medium', 'common']`, whereas a correct descending filter returns `['common']`.
- [ ] **B.** `buggy_top_p` returns `['common']`, whereas a correct descending filter returns `['rare', 'medium']`.
- [ ] **C.** Both return `['common', 'medium']`.
- [ ] **D.** `buggy_top_p` returns `['rare']` only.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without sorting, `np.cumsum([0.1, 0.3, 0.6])` is `[0.1, 0.4, 1.0]`. `searchsorted([0.1, 0.4, 1.0], 0.6)` is `2`, so `cutoff = 3`, returning all 3 words! With descending sort (`[0.6, 0.3, 0.1]`), the first token `'common'` already equals `0.6 >= 0.6`, so only `['common']` is kept.
- **Option B (Incorrect):** `buggy_top_p` keeps all 3 tokens, not `['common']`.
- **Option C (Incorrect):** Neither returns `['common', 'medium']`.
- **Option D (Incorrect):** `0.1 < 0.6`, so `searchsorted` advances past index 0.

</details>

---

### 92. Question

Inspect the BPE `get_word_freqs` and `get_pair_counts` functions from Pre-Read 2:

```python
def get_word_freqs(corpus):
    freqs = Counter()
    for word in corpus.split():
        freqs[' '.join(list(word)) + ' </w>'] += 1
    return freqs
```

If `corpus = "new new newer"`, what exact dictionary does `get_word_freqs(corpus)` return?

- [ ] **A.** `Counter({'n e w </w>': 2, 'n e w e r </w>': 1})`
- [ ] **B.** `Counter({'new</w>': 2, 'newer</w>': 1})`
- [ ] **C.** `Counter({'n e w': 2, 'n e w e r': 1})`
- [ ] **D.** `Counter({'n': 3, 'e': 4, 'w': 3, 'r': 1})`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `' '.join(list("new")) + ' </w>'` produces `'n e w </w>'` (seen twice), and `"newer"` produces `'n e w e r </w>'` (seen once).
- **Option B (Incorrect):** `list(word)` splits into characters joined by `' '` before merges run.
- **Option C (Incorrect):** The function explicitly appends `' </w>'`.
- **Option D (Incorrect):** `get_word_freqs` counts character-spaced *words*, not unigram character totals.

</details>

---

### 93. Question

Using the `word_freqs = {'n e w </w>': 2, 'n e w e r </w>': 1}` from Question 92, what count does `get_pair_counts(word_freqs)` assign to `('n', 'e')` and `('e', 'w')`?

- [ ] **A.** `('n', 'e'): 2`, `('e', 'w'): 2`
- [ ] **B.** `('n', 'e'): 3`, `('e', 'w'): 3`
- [ ] **C.** `('n', 'e'): 1`, `('e', 'w'): 2`
- [ ] **D.** `('n', 'e'): 3`, `('e', 'w'): 1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `get_pair_counts` adds `freq` (`+= freq`), not `+= 1`, so `'n e w </w>'` contributes `2` and `'n e w e r </w>'` contributes `1`, totaling `3`.
- **Option B (Correct):** Both `('n', 'e')` and `('e', 'w')` appear once in `'n e w </w>'` (weight 2) and once in `'n e w e r </w>'` (weight 1), giving `2 + 1 = 3` each.
- **Option C (Incorrect):** Frequencies are multiplied/weighted by `freq`.
- **Option D (Incorrect):** `('e', 'w')` appears in both words just like `('n', 'e')`.

</details>

---

### 94. Question

In Pre-Read 2's `softmax(logits / T)` demo:

```python
vocab = ["practice", "immerse", "study", "travel", "memorize", "give up"]
logits = np.array([4.2, 3.9, 3.1, 2.8, 1.5, -2.0])
```

Why does `-(probs * np.log(probs)).sum()` run without `NaN` at `T = 0.3` even though `'give up'` prints as `0.0` in the rounded dictionary?

- [ ] **A.** Because `'give up'` is only rounded to `0.0` at 4 decimal places (`round(..., 4)` for display); the actual unrounded float in `probs` is strictly positive (`> 0`), so `np.log(probs)` is finite.
- [ ] **B.** Because `np.log(0.0)` returns `0.0` in NumPy.
- [ ] **C.** Because `softmax` replaces negative logits like `-2.0` with `+2.0`.
- [ ] **D.** Because `float()` casts `NaN` to `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `exp(x)` is mathematically strictly positive (`> 0`) for any finite input; `-2.0 / 0.3 = -6.67` gives a tiny positive probability (`~1.2e-5`) that rounds to `0.0` in `round(..., 4)`, while `np.log` stays finite.
- **Option B (Incorrect):** `np.log(0.0)` returns `-inf`, and `0.0 * -inf` produces `nan`!
- **Option C (Incorrect):** Softmax never flips the sign of logits.
- **Option D (Incorrect):** `float(np.nan)` remains `nan`.

</details>

---

### 95. Question

In `LLM Fundamentals How Language Models Work.ipynb` (Cell 8), a student writes:

```python
my_sentence = "I like to program in "
tokens = encoding.encode(my_sentence)
print("Number of tokens:", tokens)
```

Which edit fixes the `print` statement so it actually prints the integer count `6` instead of the list of token IDs, and what happens if the trailing space is removed (`"I like to program in"`)?

- [ ] **A.** Change `tokens` in `print` to `len(tokens)`; removing the trailing space drops token `220` (`' '`), reducing the count from `6` to `5`.
- [ ] **B.** Change `tokens` in `print` to `sum(tokens)`; removing the trailing space keeps the count at `6`.
- [ ] **C.** Change `encode` to `decode`; removing the trailing space turns `'in'` into `220`.
- [ ] **D.** Change `tokens` in `print` to `tokens[0]`; removing the trailing space adds 1 extra token.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `len(tokens)` returns the number of tokens (`6`), and as shown in Cell 8's output (`220 -> ' '`), the trailing space is the 6th token—removing it yields 5 tokens (`[40, 1093, 311, 2068, 304]`).
- **Option B (Incorrect):** `sum(tokens)` sums arbitrary vocabulary roll-number IDs, which is meaningless.
- **Option C (Incorrect):** `decode` takes token IDs, not raw strings.
- **Option D (Incorrect):** `tokens[0]` is `40` (the token ID for `'I'`), not the count.

</details>

---

### 96. Question

Consider the `next_token_distribution` function in Pre-Read 2:

```python
training_text = """
the cat sat on the mat the dog sat on the floor
the cat ran to the door the dog ran to the park
the cat sat on the chair the dog sat on the mat
""".split()

bigram_counts = defaultdict(Counter)
for i in range(len(training_text) - 1):
    bigram_counts[training_text[i]][training_text[i+1]] += 1

def next_token_distribution(word):
    counts = bigram_counts[word]
    total = sum(counts.values())
    return {w: round(c/total, 3) for w, c in counts.items()}
```

What happens if you call `next_token_distribution("bird")` where `"bird"` never appeared in `training_text`?

- [ ] **A.** `counts` is an empty `Counter()`, `total` is `0`, and `{w: round(c/total, 3) ...}` returns an empty dict `{}` without error (since the dict comprehension iterates 0 times).
- [ ] **B.** Python raises `ZeroDivisionError` immediately at `total = sum(counts.values())`.
- [ ] **C.** `defaultdict(Counter)` raises a `KeyError` for `"bird"`.
- [ ] **D.** `generate("bird", 3, seed=1)` returns `['bird', 'the', 'cat', 'sat']`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `bigram_counts["bird"]` creates an empty `Counter()`, `total = 0`, and iterating over `counts.items()` yields 0 items, returning `{}`. (By contrast, `generate("bird", ...)` *would* raise `ValueError: not enough values to unpack` on `zip(*dist.items())`!)
- **Option B (Incorrect):** `c/total` is never executed when `counts.items()` is empty.
- **Option C (Incorrect):** `defaultdict` creates a default `Counter()` instead of raising `KeyError`.
- **Option D (Incorrect):** `zip(*dist.items())` on an empty dict fails to unpack into `words, weights`.

</details>

---

### 97. Question

Look at the `fit_to_context` code from Pre-Read 2 again:

```python
def count_tokens(text):
    return len(text.split())
```

Why does Pre-Read 2 describe `len(text.split())` as "a simplified stand-in for real tokenization" when counting context tokens?

- [ ] **A.** Because `text.split()` counts whitespace-separated words (assuming 1 word = 1 token), whereas real tokenizers like `tiktoken` (`cl100k_base`) split long/rare words and punctuation (such as `"AB123XYZ,"` or `"."`) into multiple subword tokens.
- [ ] **B.** Because `text.split()` always returns double the number of tokens that `tiktoken` returns.
- [ ] **C.** Because `tiktoken` ignores spaces and only counts words.
- [ ] **D.** Because `text.split()` converts strings into 50-dimensional embedding vectors.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `text.split()` gives word count (10 for the system message, 10 for `"It's AB123XYZ, flying from Delhi to Mumbai on the 14th."`), whereas a real BPE tokenizer splits `"AB123XYZ"`, `","`, `"14th"`, `"."`, and rare words into extra tokens.
- **Option B (Incorrect):** Real subword token counts are generally *equal to or higher* than whitespace word counts, not half.
- **Option C (Incorrect):** `tiktoken` encodes spaces (leading spaces or `' '`) and punctuation into tokens.
- **Option D (Incorrect):** `text.split()` returns a list of strings, not embeddings.

</details>

---

### 98. Question

Which of the following statements about `top_p_filter` output in Pre-Read 2 are true when `logits = np.array([4.2, 3.9, 3.1, 2.8, 1.5, -2.0])` and `T = 1.0`? (Select all that apply.)

Actual output from Pre-Read 2:
```rust
top_p=0.5: kept 2 token(s) ['practice', 'immerse'], cumulative reached 0.7285
   renormalized: [0.5744, 0.4256]
top_p=0.9: kept 4 token(s) ['practice', 'immerse', 'study', 'travel'], cumulative reached 0.971
   renormalized: [0.431, 0.3193, 0.1435, 0.1063]
top_p=1.0: kept 6 token(s) ['practice', 'immerse', 'study', 'travel', 'memorize', 'give up'], cumulative reached 1.0
   renormalized: [0.4185, 0.31, 0.1393, 0.1032, 0.0281, 0.0008]
```

- [ ] **A.** At `top_p = 0.5`, `'practice'`'s renormalized sampling probability jumps from `0.4185` to `0.5744` (`0.4185 / 0.7285`).
- [ ] **B.** At `top_p = 0.5`, the cumulative probability actually reached (`0.7285`) exceeds `0.5` because the nucleus must include the first token that crosses the threshold.
- [ ] **C.** At `top_p = 0.9`, `'memorize'` and `'give up'` are completely excluded from sampling.
- [ ] **D.** At `top_p = 1.0`, the renormalized probabilities differ significantly from the original `T = 1.0` softmax probabilities.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dividing `'practice'`'s original probability `0.4185` by the kept cumulative mass `0.7285` gives `0.5744`.
- **Option B (Correct):** `'practice'` alone is `0.4185 < 0.5`, so `'immerse'` (`0.31`) is added, pushing cumulative probability to `0.7285`.
- **Option C (Correct):** Only 4 tokens survive `top_p = 0.9`, dropping `'memorize'` and `'give up'`.
- **Option D (Incorrect):** At `top_p = 1.0`, all 6 tokens are kept (`sum ≈ 1.0`), so renormalizing leaves the `T = 1.0` softmax distribution unchanged (`[0.4185, 0.31, ...]`).

</details>

---

### 99. Question

Suppose a developer modifies the `softmax` function in Pre-Read 1 to test `T = 1.0` vs `T = 1.6` on the Notes example (`logits = [2.0, 1.5, 0.9]` for `['Python', 'Java', 'VS Code']`). Which outcomes are guaranteed mathematically? (Select all that apply.)

- [ ] **A.** At `T = 1.0`, `P(Python) > P(Java) > P(VS Code)` (`≈ 0.52, 0.31, 0.17`).
- [ ] **B.** Raising `T` from `1.0` to `1.6` decreases `P(Python)` (from `~0.52` to `~0.45`) and increases `P(VS Code)` (from `~0.17` to `~0.23`), while preserving the rank order `Python > Java > VS Code`.
- [ ] **C.** Raising `T` to `1.6` reverses the rank order so `VS Code` becomes more probable than `Python`.
- [ ] **D.** At both `T = 1.0` and `T = 1.6`, the three probabilities sum to `1.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Exact values for `[2.0, 1.5, 0.9]` at `T = 1.0` are `[0.5156, 0.3127, 0.1716]`, matching the Notes' `~0.52, 0.31, 0.17`.
- **Option B (Correct):** At `T = 1.6`, exact values are `[0.4475, 0.3274, 0.2250]` (matching the Notes' `~0.45, 0.33, 0.22`), flattening the curve while strictly preserving monotonic rank order for positive `T`.
- **Option C (Incorrect):** Positive temperature scaling `x / T` is strictly monotonic and can never invert the ranking of logits.
- **Option D (Correct):** Softmax outputs always form a valid probability distribution summing to `1.0`.

</details>

---

### 100. Question

Look at the full LLM pipeline diagram in the Notes:

```mermaid
flowchart TD
    InputText["Input text"] --> Tokens["Tokenize into token IDs"]
    Tokens --> Embeds["Map each token to an embedding"]
    Embeds --> Positional["Add positional embeddings"]
    Positional --> Attention["Self-attention: one context-aware embedding"]
    Attention --> DotProducts["Dot product with every vocabulary embedding"]
    DotProducts --> Softmax["Softmax: probability distribution"]
    Softmax --> Decode["Pick top token and decode to text"]
    Decode -->|"Append token and repeat"| Tokens
```

Which statements accurately trace data shapes and transformations across this loop? (Select all that apply.)

- [ ] **A.** `InputText` (`str`) → `Tokens` (`list` of integer IDs) → `Embeds` (`N` vectors of dimension `d`, e.g., `50` or `4,096`).
- [ ] **B.** `Positional` adds a position vector of dimension `d` to each token embedding, keeping dimension `d`.
- [ ] **C.** `DotProducts` produces `V` scalar logits (where `V` is the vocabulary size, e.g., `50,000`–`100,000+`), which `Softmax` converts into `V` probabilities summing to `1.0`.
- [ ] **D.** The feedback arrow `"Append token and repeat"` permanently appends the new token to the model's pre-training dataset on disk.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Text becomes `N` token IDs, each mapped to a `d`-dimensional embedding vector.
- **Option B (Correct):** Positional embeddings have the same dimension `d` so they can be added element-wise to token embeddings.
- **Option C (Correct):** Dot product between the `d`-dimensional context-aware embedding and each of `V` vocabulary embeddings yields `V` scores normalized by softmax.
- **Option D (Incorrect):** The newly picked token is appended to the current sequence in the context window for the next generation step, not written to a training dataset.

</details>

---

### 101. Question

Using the illustrative pricing model from Pre-Read 1 (`$3.00` per 1M input tokens and `$15.00` per 1M output tokens), a batch job sends `5,000` requests, where each request uses `2,400` input tokens and generates `800` output tokens.

What is the total batch cost in USD? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `96`

#### Explanations:
- **Step 1 (Input cost per request):** `(2,400 / 1,000,000) × $3.00 = 0.0024 × 3.00 = $0.0072`
- **Step 2 (Output cost per request):** `(800 / 1,000,000) × $15.00 = 0.0008 × 15.00 = $0.0120`
- **Step 3 (Total per request):** `$0.0072 + $0.0120 = $0.0192`
- **Step 4 (Total for 5,000 requests):** `5,000 × $0.0192 = $96.00` (`96`)

</details>

---

### 102. Question

Using the `gpt-4o-mini` pricing from Pre-Read 2 (`$0.15` per 1M input tokens and `$0.60` per 1M output tokens), a production system handles `50,000` requests/day for `30` days, averaging `800` input tokens and `400` output tokens per request.

What is the 30-day monthly cost in USD? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `540`

#### Explanations:
- **Step 1 (Input cost per request):** `(800 / 1,000,000) × $0.15 = $0.00012`
- **Step 2 (Output cost per request):** `(400 / 1,000,000) × $0.60 = $0.00024`
- **Step 3 (Cost per request):** `$0.00012 + $0.00024 = $0.00036`
- **Step 4 (Daily cost):** `50,000 × $0.00036 = $18.00/day`
- **Step 5 (30-day monthly cost):** `30 × $18.00 = $540.00` (`540`)

</details>

---

### 103. Question

For the exact same 30-day workload in Question 102 (`50,000` requests/day, `800` input tokens, `400` output tokens per request), suppose the team switches to `gpt-4o` (`$2.50` per 1M input tokens and `$10.00` per 1M output tokens).

What is the new 30-day monthly cost in USD? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `9000`

#### Explanations:
- **Step 1 (Input cost per request):** `(800 / 1,000,000) × $2.50 = $0.0020`
- **Step 2 (Output cost per request):** `(400 / 1,000,000) × $10.00 = $0.0040`
- **Step 3 (Cost per request):** `$0.0020 + $0.0040 = $0.0060`
- **Step 4 (Daily cost):** `50,000 × $0.0060 = $300.00/day`
- **Step 5 (30-day monthly cost):** `30 × $300.00 = $9,000.00` (`9000`)

</details>

---

### 104. Question

A small LLM has a strict context window limit of `8,192` tokens (covering input + output combined). A single API request includes a `320`-token system prompt, `4,850` tokens of conversation history, and a `222`-token user query.

What is the maximum number of output tokens the model can generate in this request without exceeding its context window? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2800`

#### Explanations:
- **Step 1 (Total input tokens):** `320 + 4,850 + 222 = 5,392` tokens
- **Step 2 (Remaining output budget):** `8,192 − 5,392 = 2,800` tokens

</details>

---

### 105. Question

Using the Pre-Read 2 airline conversation with per-message token counts `[10, 11, 8, 10, 14, 11]` (from oldest `system` to newest `user`), you run `fit_to_context(conversation, limit=40)`.

How many total tokens are used by the kept messages? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `35`

#### Explanations:
- **Step 1 (Walk backward from newest message):**
  - Message 6 (`user`): `11` tokens → `total = 11 ≤ 40` (keep)
  - Message 5 (`assistant`): `14` tokens → `11 + 14 = 25 ≤ 40` (keep)
  - Message 4 (`user`): `10` tokens → `25 + 10 = 35 ≤ 40` (keep)
  - Message 3 (`assistant`): `8` tokens → `35 + 8 = 43 > 40` → `break`!
- **Step 2 (Result):** 3 messages survive, using `35` tokens out of `40`.

</details>

---

### 106. Question

A toy vocabulary has `50,000` tokens, and each token embedding vector uses `300` dimensions.

How many total numbers (parameters) are stored in the token embedding lookup table? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `15000000`

#### Explanations:
- **Step 1:** Each of the `50,000` vocabulary tokens maps to a `300`-dimensional vector.
- **Step 2:** Total entries = `50,000 × 300 = 15,000,000`.

</details>

---

### 107. Question

Suppose a next-token softmax distribution over 5 sorted candidate tokens is `[0.35, 0.25, 0.20, 0.12, 0.08]`, and you apply Top-P (nucleus) sampling with `p = 0.75`.

How many candidate tokens survive the Top-P cutoff? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
- **Step 1 (Compute cumulative sum in descending order):**
  - Token 1: `0.35` (`< 0.75`)
  - Token 2: `0.35 + 0.25 = 0.60` (`< 0.75`)
  - Token 3: `0.60 + 0.20 = 0.80` (`≥ 0.75` — threshold reached!)
- **Step 2:** Exactly `3` tokens are kept.

</details>

---

### 108. Question

Given sorted candidate probabilities `[0.40, 0.35, 0.15, 0.05, 0.05]`, you apply Top-P filtering with `p = 0.60` and then renormalize the surviving tokens so their probabilities sum to `1.0`.

What is the renormalized probability of the top token (`0.40` before filtering)? (Round to 2 decimal places, e.g., 0.53)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.53`

#### Explanations:
- **Step 1 (Find surviving nucleus for `p = 0.60`):** `0.40 < 0.60`, so add the second token: `0.40 + 0.35 = 0.75 ≥ 0.60`. Thus the first 2 tokens survive.
- **Step 2 (Renormalize):** `0.40 / 0.75 = 8 / 15 = 0.5333...`, which rounds to `0.53`.

</details>

---

### 109. Question

Using the Notes' binary Gini impurity formula `Gini = 1 - ∑ (pᵢ)²`, suppose a 2-class node has class probabilities `0.80` and `0.20`.

What is the Gini impurity of this distribution? (Round to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.32`

#### Explanations:
- **Step 1:** `Gini = 1 − (0.80² + 0.20²)`
- **Step 2:** `0.80² + 0.20² = 0.64 + 0.04 = 0.68`
- **Step 3:** `1 − 0.68 = 0.32`

</details>

---

### 110. Question

Using the Notes' Shannon entropy formula `Entropy = - ∑ pᵢ × log₂(pᵢ)`, a next-token distribution over 3 tokens has probabilities `[0.50, 0.25, 0.25]`.

What is the exact entropy in bits? (Round to 1 decimal place)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1.5`

#### Explanations:
- **Step 1:** `log₂(0.50) = −1`, and `log₂(0.25) = −2`.
- **Step 2:** `Entropy = −[ 0.50×(−1) + 0.25×(−2) + 0.25×(−2) ] = −[ −0.50 − 0.50 − 0.50 ] = 1.5` bits.

</details>

---

### 111. Question

In the Notes, a classical multiple linear regression model `Y = B0 + B1*x1 + B2*x2` has 3 parameters, Llama 2 7B has 7 billion parameters, and a large frontier model has 1.5 trillion parameters. Approximately how many times more parameters does the 1.5-trillion-parameter frontier model have than Llama 2 7B?

- [ ] **A.** ~21.4×
- [ ] **B.** ~214.3×
- [ ] **C.** ~2,143×
- [ ] **D.** ~1,500×

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1.5 trillion = 1,500 billion`, not `150 billion`.
- **Option B (Correct):** `1,500,000,000,000 / 7,000,000,000 = 1,500 / 7 ≈ 214.29×`.
- **Option C (Incorrect):** Off by a factor of 10.
- **Option D (Incorrect):** Dividing by 7B, not 1B, yields ~214.3×.

</details>

---

### 112. Question

Given raw logits `[2.0, 1.0, 0.0]` for tokens `['A', 'B', 'C']` at `temperature = 0.5`, what are the approximate softmax probabilities `[P(A), P(B), P(C)]`?

- [ ] **A.** `[0.6652, 0.2447, 0.0900]`
- [ ] **B.** `[0.8668, 0.1173, 0.0159]`
- [ ] **C.** `[0.5065, 0.3072, 0.1863]`
- [ ] **D.** `[0.3333, 0.3333, 0.3333]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `[0.6652, 0.2447, 0.0900]` is the softmax at `T = 1.0`, before dividing by `0.5`.
- **Option B (Correct):** Dividing by `T = 0.5` yields scaled logits `[4.0, 2.0, 0.0]`. Computing `e⁴ / (e⁴ + e² + e⁰) = 54.598 / (54.598 + 7.389 + 1) = 54.598 / 62.987 ≈ 0.8668`, `7.389 / 62.987 ≈ 0.1173`, `1 / 62.987 ≈ 0.0159`.
- **Option C (Incorrect):** `[0.5065, 0.3072, 0.1863]` is the softmax at `T = 2.0`.
- **Option D (Incorrect):** Uniform probabilities occur only when all logits are equal or `T → ∞`.

</details>

---

### 113. Question

An LLM receives a 15-token input prompt and generates a 25-token response one token at a time. Which quantitative statements are true? (Select all that apply.)

- [ ] **A.** The autoregressive generation loop performs 25 sequential output-token prediction steps.
- [ ] **B.** On the 25th (final) generation step, the input sequence fed into the model has `15 + 24 = 39` tokens, and after appending the 25th output token, the total sequence length is `40` tokens.
- [ ] **C.** If vocabulary size `V = 100,000`, each step computes 100,000 vocabulary dot products before softmax.
- [ ] **D.** All 25 output tokens are produced in 1 single forward pass without looping.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** One sequential forward pass is needed per generated output token (25 steps).
- **Option B (Correct):** Step 1 sees 15 tokens; Step 25 sees `15 + 24 = 39` tokens and appends the 25th output token for 40 total tokens.
- **Option C (Correct):** Step 5 takes dot products between the context-aware embedding and all `V` vocabulary embeddings at every generation step.
- **Option D (Incorrect):** Autoregressive LLMs cannot generate 25 output tokens in a single pass.

</details>

---

### 114. Question

In Pre-Read 2's `tokenize_word("widening", merges)` example with the 8 learned merges (`'we'`, `'lo'`, `'r</w>'`, `'st'`, `'st</w>'`, `'ne'`, `'wi'`, `'wid'`), why does `"widening"` produce `7` tokens whereas `"widest"` produces only `3` tokens?

- [ ] **A.** `"widest"` matches both `'wid'` (3 chars) and `'st</w>'` (3 chars), collapsing 7 initial symbols into `['wid', 'e', 'st</w>']` (3 tokens), whereas `"widening"` matches only `'wid'` and leaves `'e'`, `'n'`, `'i'`, `'n'`, `'g'`, `'</w>'` unmerged (7 tokens).
- [ ] **B.** `"widening"` has 14 characters, double the length of `"widest"`.
- [ ] **C.** BPE merges stop after the 3rd character of any word longer than 6 letters.
- [ ] **D.** `"widening"` contains uppercase letters that reset the merge counter.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"widening"` starts with 9 symbols (`w, i, d, e, n, i, n, g, </w>`), applies merges 7 (`wi`) and 8 (`wid`) to reduce 3 symbols to 1 (`wid`), leaving `7` tokens total. `"widest"` reduces `w, i, d` → `'wid'` and `s, t, </w>` → `'st</w>'`, leaving `3` tokens.
- **Option B (Incorrect):** `"widening"` has 8 letters vs 6 letters in `"widest"`.
- **Option C (Incorrect):** Merge rules scan the entire length of every word (`while i < len(tokens)`).
- **Option D (Incorrect):** `"widening"` is entirely lowercase.

</details>

---

### 115. Question

A customer prompt has `1,200` words, and due to technical terms and punctuation it tokenizes at an average ratio of `1.4` tokens per word. If the model's context window is `4,096` tokens and the output requires `800` tokens, does the full request fit?

- [ ] **A.** Yes; `1,680` input tokens + `800` output tokens = `2,480` total tokens, leaving `1,616` tokens of spare capacity.
- [ ] **B.** No; `1,200 + 800 = 2,000` tokens already exceeds `4,096`.
- [ ] **C.** No; `1,680 × 800 = 1,344,000` tokens exceeds `4,096`.
- [ ] **D.** Yes; input tokens do not count toward the context window, so only `800` tokens are used.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Input tokens = `1,200 × 1.4 = 1,680`. Total context used = `1,680 + 800 = 2,480 ≤ 4,096`, with `4,096 − 2,480 = 1,616` tokens remaining.
- **Option B (Incorrect):** `2,000` is less than `4,096`, and input tokens here are `1,680`, not `1,200`.
- **Option C (Incorrect):** Context usage adds input and output tokens (`+`), rather than multiplying (`×`).
- **Option D (Incorrect):** Context windows bound input + output tokens combined.

</details>

---

### 116. Question

Consider the following `tiktoken` observations from `LLM Fundamentals How Language Models Work.ipynb`:
- `"Language models predict the next token."` → `7` tokens
- `"language is the mode of communication and language."` → `9` tokens
- `"I like to program in "` → `6` tokens

Suppose a prompt concatenates all three strings on separate lines (adding two `"\n"` newline tokens, assuming each `"\n"` is 1 token and no cross-line merges occur). How many tokens does that combined sequence contain, and which individual token IDs appear in both Sentence 1 and Sentence 2? (Select all that apply.)

- [ ] **A.** The combined token count is `7 + 9 + 6 + 2 = 24` tokens.
- [ ] **B.** Token ID `279` (`' the'`) appears in both Sentence 1 and Sentence 2.
- [ ] **C.** Token ID `13` (`'.'`) appears in both Sentence 1 and Sentence 2.
- [ ] **D.** Token ID `14126` (`'Language'`) appears in all three strings.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `7 + 9 + 6 + 2 = 24` tokens under the stated condition.
- **Option B (Correct):** Both Sentence 1 and Sentence 2 outputs show `279 -> ' the'`.
- **Option C (Correct):** Both Sentence 1 and Sentence 2 outputs show `13 -> '.'`.
- **Option D (Incorrect):** `14126` only appears in Sentence 1 (`'Language'`); Sentence 2 has `11789` (`'language'`) and `4221` (`' language'`).

</details>

---

### 117. Question

A team compares two pricing plans for a chatbot averaging `1,000` input tokens and `500` output tokens per request over `20,000` requests/day:
- Model A (`gpt-4o-mini`): `$0.15` / 1M input, `$0.60` / 1M output
- Model B (`gpt-4o`): `$2.50` / 1M input, `$10.00` / 1M output

Which quantitative comparisons are accurate? (Select all that apply.)

- [ ] **A.** Daily cost for Model A is `$9.00/day`, whereas daily cost for Model B is `$150.00/day`.
- [ ] **B.** Output tokens account for `66.7%` (`2/3`) of total cost on both models in this workload.
- [ ] **C.** Switching from Model B to Model A saves `$141.00/day` (`$4,230.00` over 30 days).
- [ ] **D.** Input tokens cost more than output tokens on Model A because `1,000 > 500`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Model A per-req: `0.001×0.15 + 0.0005×0.60 = $0.00015 + $0.00030 = $0.00045` × `20,000` = `$9.00/day`. Model B per-req: `0.001×2.50 + 0.0005×10.00 = $0.0025 + $0.0050 = $0.0075` × `20,000` = `$150.00/day`.
- **Option B (Correct):** On both models, output rate is 4× input rate while output volume is 0.5× input volume, so output cost is `2×` input cost (`2/3 = 66.7%` of total cost).
- **Option C (Correct):** `$150 − $9 = $141/day`, and `30 × $141 = $4,230`.
- **Option D (Incorrect):** Even though `1,000` input tokens > `500` output tokens, the 4× higher output rate makes output cost double the input cost.

</details>

---

### 118. Question

In Pre-Read 1, logits `[2.0, 1.8, 0.5, 0.3, 0.1]` for `['cat', 'dog', 'car', 'house', 'tree']` produce `T = 1.0` softmax probabilities `[0.4212, 0.3449, 0.0940, 0.0769, 0.0630]`. How many tokens are kept by `top_p_filter` at `p = 0.5`, `p = 0.85`, and `p = 0.90` respectively?

- [ ] **A.** `2`, `3`, and `4` tokens
- [ ] **B.** `1`, `2`, and `3` tokens
- [ ] **C.** `2`, `4`, and `5` tokens
- [ ] **D.** `3`, `4`, and `5` tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cumulative sums are: `0.4212` (1 token), `0.7661` (2 tokens), `0.8601` (3 tokens), `0.9370` (4 tokens), `1.0000` (5 tokens). Thus `p = 0.50` stops at 2 (`0.7661`), `p = 0.85` stops at 3 (`0.8601`), and `p = 0.90` stops at 4 (`0.9370`).
- **Option B (Incorrect):** 1 token only reaches `0.4212 < 0.50`.
- **Option C (Incorrect):** `0.8601 >= 0.85`, so 3 tokens suffice for `p = 0.85`.
- **Option D (Incorrect):** Only 2 tokens are needed to cross `0.50`.

</details>

---

### 119. Question

Suppose you have a context-aware embedding of dimension `d = 4,096` and a vocabulary of `V = 100,277` tokens (the size of `cl100k_base`). Which dimensional statements about Step 5 (before softmax) are accurate? (Select all that apply.)

- [ ] **A.** Every token embedding vector in the vocabulary matrix also has dimension `4,096` so dot products are valid.
- [ ] **B.** Computing the dot product against every vocabulary token produces `100,277` scalar logits.
- [ ] **C.** Softmax transforms that `100,277`-element logit vector into `100,277` probabilities whose sum equals `1.0`.
- [ ] **D.** After softmax, the output vector shrinks to dimension `4,096`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dot product `u · v` requires both vectors to have identical length `d = 4,096`.
- **Option B (Correct):** One dot product per vocabulary entry yields `V = 100,277` scalar logits.
- **Option C (Correct):** Softmax maps the `V`-length logit vector to a `V`-length probability distribution summing to `1.0`.
- **Option D (Incorrect):** Softmax outputs one probability per vocabulary token (`100,277`), not `4,096`.

</details>

---

### 120. Question

Look at the Pre-Read 2 `training_text` bigram distribution after `"the"`:
```rust
Next-token distribution after 'the': {'cat': 0.25, 'mat': 0.167, 'dog': 0.25, 'floor': 0.083, 'door': 0.083, 'park': 0.083, 'chair': 0.083}
```

Notice there are 12 occurrences of `"the"` followed by a next word (`3` `'cat'`, `3` `'dog'`, `2` `'mat'`, and `1` each of `'floor'`, `'door'`, `'park'`, `'chair'`). If we apply `top_p = 0.60` directly to this probability distribution, which words survive?

- [ ] **A.** `['cat', 'dog', 'mat']` (cumulative `0.25 + 0.25 + 0.167 = 0.667`)
- [ ] **B.** `['cat', 'dog']` (cumulative `0.25 + 0.25 = 0.50`)
- [ ] **C.** `['cat', 'mat', 'dog', 'floor']`
- [ ] **D.** All 7 words survive because `'cat'` is `0.25`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sorted descending: `'cat'` (`0.25`), `'dog'` (`0.25`, cum `0.50 < 0.60`), `'mat'` (`0.167`, cum `0.667 >= 0.60`). Thus 3 words survive!
- **Option B (Incorrect):** `0.50` has not yet reached `0.60`, so `'mat'` must also be included.
- **Option C (Incorrect):** `'mat'` (`0.167`) is larger than `'floor'` (`0.083`), and `'cat' + 'dog' + 'mat'` already crosses `0.60`.
- **Option D (Incorrect):** Once cumulative reaches `0.667 >= 0.60`, the remaining 4 words (`0.083` each) are cut off.

</details>

---

### 121. Question

A developer runs `top_p` with `p = 0.85` on a sorted distribution `[0.45, 0.25, 0.15, 0.10, 0.05]`, and then accidentally divides each surviving probability by `4` instead of `0.85` during renormalization. What happens?

- [ ] **A.** The surviving 3 probabilities sum to `0.2125` instead of `1.0`, violating a valid probability distribution.
- [ ] **B.** The surviving 3 probabilities still sum to `1.0`.
- [ ] **C.** `0.45 + 0.25 + 0.15` equals `0.95`, so 4 tokens survive.
- [ ] **D.** All 5 tokens survive because `0.85 / 4 < 0.45`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `0.45 + 0.25 + 0.15 = 0.85`, so 3 tokens survive. Dividing `0.85` by `4` yields `0.85 / 4 = 0.2125 ≠ 1.0`. Proper renormalization divides by `kept_probs.sum()` (`0.85`).
- **Option B (Incorrect):** Only dividing by `0.85` makes them sum to `1.0`.
- **Option C (Incorrect):** `0.45 + 0.25 + 0.15 = 0.85`, not `0.95`.
- **Option D (Incorrect):** Filtering happens before renormalization.

</details>

---

### 122. Question

In a BPE run on `corpus = "low low low lower lowest"`, how many times does the pair `('l', 'o')` get counted by `get_pair_counts` in the very first iteration?

- [ ] **A.** `3`
- [ ] **B.** `5`
- [ ] **C.** `2`
- [ ] **D.** `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `'l o w </w>'` has frequency `3`, and `'l o w e r </w>'` + `'l o w e s t </w>'` each add `1`.
- **Option B (Correct):** Every one of the 5 word occurrences in `"low low low lower lowest"` contains `('l', 'o')`, so `get_pair_counts` sums `3 + 1 + 1 = 5`.
- **Option C (Incorrect):** `get_pair_counts` weights pairs by word frequency `freq`, not unique word types.
- **Option D (Incorrect):** That ignores 4 of the 5 occurrences.

</details>

---

### 123. Question

Which combinations of `temperature` and `top_p` settings and model choices correctly align with the course Quick Reference table? (Select all that apply.)

- [ ] **A.** Code generation / structured data extraction → `temperature = 0.0–0.3` and low `top_p` for repeatable, high-confidence tokens.
- [ ] **B.** Creative brainstorming / marketing copy → `temperature = 0.7–1.0+` and `top_p ≈ 0.9` for varied yet plausible outputs.
- [ ] **C.** High-volume simple classification → smaller/cheaper model tier (e.g., `gpt-4o-mini`) to cut token costs by ~16–17×.
- [ ] **D.** Clean labeled tabular dataset with one clear target → always replace Logistic Regression with `gpt-4o` at `temperature = 1.5`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Directly matches Row 1 of Pre-Read 2's Quick Reference and Section 7 of Lecture Summary.
- **Option B (Correct):** Directly matches Row 2 of Pre-Read 2's Quick Reference.
- **Option C (Correct):** Directly matches Row 3 of Pre-Read 2's Quick Reference.
- **Option D (Incorrect):** Row 4 explicitly recommends Traditional ML (Logistic Regression / Random Forest) when you have clean labeled tabular data and one clear target.

</details>

---

### 124. Question

Compare two API calls to `gpt-4o` (`$2.50` / 1M input, `$10.00` / 1M output):
- Call 1: `4,000` input tokens, `100` output tokens
- Call 2: `100` input tokens, `4,000` output tokens

Which statements accurately compare Call 1 and Call 2? (Select all that apply.)

- [ ] **A.** Call 1 costs `$0.0110`, whereas Call 2 costs `$0.04025` (~3.66× more expensive despite having the exact same `4,100` total tokens).
- [ ] **B.** Call 2 has dramatically higher generation latency because generating `4,000` output tokens requires `4,000` sequential autoregressive steps versus `100` steps for Call 1.
- [ ] **C.** Both calls cost the exact same amount because both process `4,100` total tokens.
- [ ] **D.** Call 1 is slower than Call 2 because `4,000` input tokens must be generated one by one.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Call 1 = `0.004×2.50 + 0.0001×10.00 = $0.0100 + $0.0010 = $0.0110`. Call 2 = `0.0001×2.50 + 0.004×10.00 = $0.00025 + $0.0400 = $0.04025`. Ratio = `0.04025 / 0.0110 ≈ 3.66×`.
- **Option B (Correct):** Output generation is sequential (one token per forward pass), so 4,000 output tokens take roughly 40× as many sequential decoding steps as 100 output tokens.
- **Option C (Incorrect):** Output tokens cost 4× as much per token as input tokens (`$10.00` vs `$2.50`).
- **Option D (Incorrect):** Input tokens are processed in parallel; output tokens drive sequential latency.

</details>

---

### 125. Question

Synthesizing all five stages of the LLM next-token prediction pipeline, which statement is completely true from start to finish?

- [ ] **A.** Raw text is encoded into subword token IDs by a tokenizer → mapped to `d`-dimensional embeddings + positional embeddings → mixed via self-attention into a `d`-dimensional context-aware embedding → dot-producted against all `V` vocabulary embeddings → normalized via temperature-scaled softmax (and optionally filtered via `top_p`) → sampled, decoded back to text, and appended for the next step (bounded by the context window).
- [ ] **B.** Raw text is converted directly to ASCII floats → sorted by `top_p` → trained via linear regression `Y = B0 + B1*x1 + B2*x2` → decoded into `</w>` symbols without embeddings or softmax.
- [ ] **C.** Raw text is searched in an internal SQL database → filtered by Gini impurity → converted into 2D coordinates `(1, 1)` → returned in a single pass with zero looping.
- [ ] **D.** Raw text is compressed by deleting the oldest 50% of words → multiplied by API pricing → decoded via `tiktoken.encode()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Every stage—tokenization, embeddings + positional encoding, self-attention, vocabulary dot products, temperature/top-p softmax decoding, autoregressive looping, and context window bounds—is accurately ordered and connected.
- **Option B (Incorrect):** LLMs do not use ASCII regression or skip embeddings/softmax.
- **Option C (Incorrect):** Base LLMs do not query SQL databases, filter with Gini impurity, or stop at 2D vectors.
- **Option D (Incorrect):** Tokenization does not delete 50% of words, and `encode()` converts text to IDs rather than decoding.

</details>
