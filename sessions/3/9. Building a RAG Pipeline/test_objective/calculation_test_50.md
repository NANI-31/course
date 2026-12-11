### 1. Question

An engineering team prepares an offline RAG knowledge base from 120 company policy PDFs. Each PDF is split into exactly 8 chunks, and every chunk is embedded once using `sentence-transformers/all-MiniLM-L6-v2` before being stored in ChromaDB. How many chunk embeddings are computed during this offline pipeline run?

- [ ] **A.** 128
- [ ] **B.** 480
- [ ] **C.** 960
- [ ] **D.** 1,920

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 128 adds 120 + 8 instead of multiplying the number of documents by the chunks per document.
- **Option B (Incorrect):** 480 corresponds to 4 chunks per document (120 × 4), which undercounts by half.
- **Option C (Correct):** The offline pipeline computes one embedding per chunk: 120 documents × 8 chunks/document = 960 chunk embeddings.
- **Option D (Incorrect):** 1,920 doubles the actual count (120 × 16), which would only occur if every chunk were embedded twice.

</details>

---

### 2. Question

A persisted ChromaDB collection (`./chroma_policies`) stores 312 chunk embeddings built during the offline indexing pipeline. Over the first week in production, the RAG system processes 1,450 user questions (one query embedding per question, with no re-indexing). How many total embeddings have been computed across the offline and online pipelines combined? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1762`

#### Explanations:
1. Offline pipeline embeddings = 312 (one embedding per stored chunk).
2. Online retrieval pipeline embeddings = 1,450 (one query embedding per user question using the same `all-MiniLM-L6-v2` model).
3. Lifetime embedding computations = 312 + 1,450 = `1762`.

</details>

---

### 3. Question

In `all-MiniLM-L6-v2`, each embedding vector has 384 dimensions stored as 32-bit floats (4 bytes per float). If a ChromaDB collection stores 500 chunk vectors, how much raw vector memory do the embeddings alone occupy?

- [ ] **A.** 192,000 bytes (187.5 KiB)
- [ ] **B.** 384,000 bytes (375.0 KiB)
- [ ] **C.** 768,000 bytes (750.0 KiB)
- [ ] **D.** 1,536,000 bytes (1,500.0 KiB)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 192,000 bytes equals 500 × 384 × 1 byte (8-bit integers), not 4-byte `float32` values.
- **Option B (Incorrect):** 384,000 bytes equals 500 × 384 × 2 bytes (`float16`), half of `float32` storage.
- **Option C (Correct):** Total bytes = 500 chunks × 384 floats/chunk × 4 bytes/float = 768,000 bytes, and 768,000 ÷ 1,024 = 750.0 KiB.
- **Option D (Incorrect):** 1,536,000 bytes assumes 8 bytes per float (`float64`) instead of 4 bytes (`float32`).

</details>

---

### 4. Question

An LLM deployed via OpenRouter has an 8,192-token context window. A single grounded RAG request uses 180 tokens for the system prompt, 45 tokens for the user question, `k = 4` retrieved chunks of 350 tokens each, and reserves `max_tokens = 512` for the generated answer. How many unused tokens remain in the context window? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6055`

#### Explanations:
1. Retrieved context tokens = 4 × 350 = 1,400 tokens.
2. Total allocated tokens = 180 (system) + 45 (question) + 1,400 (retrieved chunks) + 512 (`max_tokens`) = 2,137 tokens.
3. Remaining unused tokens = 8,192 − 2,137 = `6055`.

</details>

---

### 5. Question

In `chroma1.py`, a ChromaDB collection is configured with `metadata={"hnsw:space": "cosine"}`, where ChromaDB returns cosine distance defined as `1 − cosine_similarity`. If a query embedding and a chunk embedding have a cosine similarity of 0.8008, what cosine distance does ChromaDB report for that pair?

- [ ] **A.** 0.1992
- [ ] **B.** 0.2891
- [ ] **C.** 0.8008
- [ ] **D.** 1.8008

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In ChromaDB's cosine distance space, `distance = 1 − cosine_similarity = 1 − 0.8008 = 0.1992`.
- **Option B (Incorrect):** 0.2891 corresponds to a cosine similarity of 0.7109 (`1 − 0.7109`), not 0.8008.
- **Option C (Incorrect):** 0.8008 is the raw cosine similarity, whereas ChromaDB reports cosine distance (`1 − similarity`).
- **Option D (Incorrect):** 1.8008 adds 1 to the similarity (`1 + 0.8008`) instead of subtracting it from 1.

</details>

---

### 6. Question

In Cell 9 of `Building a RAG Pipeline.ipynb`, querying `collection` with `n_results=2` prints:

```rust
[[0.19921469688415527, 0.28906112909317017]]
```

Using ChromaDB's cosine distance relationship (`cosine_similarity = 1 − distance`), which statements about the two retrieved CloudNest documents are correct? (Select all that apply.)

- [ ] **A.** The first retrieved document has a cosine similarity of approximately 0.8008 to the query.
- [ ] **B.** The second retrieved document has a cosine similarity of approximately 0.7109 to the query.
- [ ] **C.** The second document is ranked closer to the query than the first because 0.2891 > 0.1992.
- [ ] **D.** The similarity gap between the first and second retrieved documents is approximately 0.0898.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `1 − 0.19921469688415527 = 0.8007853... ≈ 0.8008`.
- **Option B (Correct):** `1 − 0.28906112909317017 = 0.7109388... ≈ 0.7109`.
- **Option C (Incorrect):** Smaller cosine distance means higher similarity; 0.1992 is closer to 0 (higher similarity) than 0.2891, so the first document is more relevant.
- **Option D (Correct):** `0.8007853 − 0.7109388 = 0.0898464... ≈ 0.0898` (equivalently `0.2890611 − 0.1992147 = 0.0898464`).

</details>

---

### 7. Question

In `chroma1.py`, `mmr_search` computes the Maximal Marginal Relevance score of an unselected candidate chunk using:

```python
mmr_score = lambda_mult * relevance - (1 - lambda_mult) * diversity
```

If `lambda_mult = 0.5`, a candidate chunk has `relevance = 0.84` to the query, and its maximum similarity (`diversity`) to already-selected chunks is `0.72`, what is its `mmr_score`?

- [ ] **A.** 0.06
- [ ] **B.** 0.12
- [ ] **C.** 0.42
- [ ] **D.** 0.78

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `mmr_score = 0.5 × 0.84 − (1 − 0.5) × 0.72 = 0.42 − 0.36 = 0.06`.
- **Option B (Incorrect):** 0.12 is the unscaled difference `0.84 − 0.72`, forgetting to multiply by `0.5`.
- **Option C (Incorrect):** 0.42 is only the relevance term `0.5 × 0.84`, omitting the diversity penalty `0.5 × 0.72`.
- **Option D (Incorrect):** 0.78 adds the two terms (`0.5 × 0.84 + 0.5 × 0.72`) instead of subtracting the redundancy penalty.

</details>

---

### 8. Question

A single RAG query takes 18 ms to embed the user question locally with `all-MiniLM-L6-v2`, 12 ms to search ChromaDB for the top `k = 3` chunks, and 640 ms for `gpt-4o-mini` on OpenRouter to generate the grounded answer. What is the total end-to-end query latency?

- [ ] **A.** 0.652 seconds
- [ ] **B.** 0.658 seconds
- [ ] **C.** 0.670 seconds
- [ ] **D.** 0.700 seconds

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 0.652 seconds (652 ms) omits the 18 ms embedding step (12 + 640).
- **Option B (Incorrect):** 0.658 seconds (658 ms) omits the 12 ms vector search step (18 + 640).
- **Option C (Correct):** Total latency = 18 ms + 12 ms + 640 ms = 670 ms = 0.670 seconds.
- **Option D (Incorrect):** 0.700 seconds (700 ms) overestimates the pipeline sum by 30 ms.

</details>

---

### 9. Question

Using `openai/gpt-4o-mini` via OpenRouter priced at $0.15 per 1,000,000 input tokens and $0.60 per 1,000,000 output tokens, a production RAG pipeline averages 1,250 input tokens (system prompt + retrieved chunks + question) and 180 output tokens per request. What is the total LLM inference cost for 10,000 queries?

- [ ] **A.** $1.88
- [ ] **B.** $2.96
- [ ] **C.** $3.55
- [ ] **D.** $10.80

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** $1.875 ($1.88) accounts only for the input tokens (`10,000 × 1,250 ÷ 1,000,000 × $0.15`) and ignores output token cost.
- **Option B (Correct):** Input tokens = 10,000 × 1,250 = 12.5M → 12.5 × $0.15 = $1.875. Output tokens = 10,000 × 180 = 1.8M → 1.8 × $0.60 = $1.080. Total cost = $1.875 + $1.080 = $2.955 ≈ $2.96.
- **Option C (Incorrect):** $3.55 miscalculates the input or output rate.
- **Option D (Incorrect):** $10.80 reflects ten times the output cost alone (`18M × $0.60`).

</details>

---

### 10. Question

In `Building a RAG Pipeline.ipynb` (Cell 21), `context` is constructed from `chunks` using:

```python
context = "\n\n".join(chunks)
```

If `n_results = 3` returns 3 chunks that are each exactly 210 characters long, how many characters long is the resulting `context` string? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `634`

#### Explanations:
1. Total characters from the 3 chunks = 3 × 210 = 630 characters.
2. Joining 3 strings with `"\n\n"` inserts 2 separators between the 3 chunks, and each `"\n\n"` separator has length 2 characters → 2 × 2 = 4 separator characters.
3. Total length of `context` = 630 + 4 = `634` characters.

</details>

---

### 11. Question

A support team indexes 250 CloudNest documents (4 chunks per document) into a persisted ChromaDB collection using deterministic chunk IDs. One month later, 35 documents are updated and re-indexed via `collection.upsert(...)` using their original IDs (still 4 chunks per document). Which statements are accurate after the update? (Select all that apply.)

- [ ] **A.** The collection currently stores 1,000 unique chunks (`collection.count() == 1000`).
- [ ] **B.** The collection currently stores 1,140 unique chunks (`collection.count() == 1140`).
- [ ] **C.** A total of 1,140 chunk embeddings have been computed across the initial load and the refresh combined.
- [ ] **D.** During the refresh step alone, 140 chunk embeddings were computed.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `upsert` updates existing IDs in place rather than duplicating them, so the collection still holds 250 × 4 = 1,000 chunks.
- **Option B (Incorrect):** 1,140 would only be the collection count if new unique IDs were used instead of overwriting the original IDs.
- **Option C (Correct):** Initial indexing computed 250 × 4 = 1,000 embeddings, and the refresh computed 35 × 4 = 140 embeddings, totaling 1,140 chunk embeddings computed over time.
- **Option D (Correct):** Re-embedding 35 updated documents of 4 chunks each requires 35 × 4 = 140 embedding computations.

</details>

---

### 12. Question

In `Building a RAG Pipeline.ipynb` (Cell 8), `collection.count()` prints `6` after indexing `docs_df` with `all-MiniLM-L6-v2` (384 dimensions per vector). How many individual scalar floating-point numbers make up the 6 stored document vectors in that collection?

- [ ] **A.** 384
- [ ] **B.** 768
- [ ] **C.** 2,304
- [ ] **D.** 4,608

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 384 is the number of scalar floats in a single chunk vector, not all 6 vectors.
- **Option B (Incorrect):** 768 is the dimension count of a larger model (such as `all-mpnet-base-v2`) or 2 chunks of 384 dimensions.
- **Option C (Correct):** 6 documents × 384 dimensions/document = 2,304 scalar floats.
- **Option D (Incorrect):** 4,608 doubles the actual count (12 × 384).

</details>

---

### 13. Question

In the Pre-Read's failure table, P4 (Context overload) warns that setting `k = 25` instead of `k = 4` causes prompt size, latency, and cost to jump. Assume every retrieved chunk averages 300 tokens and the prompt template plus user question add 150 fixed tokens. How many additional input tokens per query does `k = 25` send to the LLM compared to `k = 4`?

- [ ] **A.** 1,350 tokens
- [ ] **B.** 6,300 tokens
- [ ] **C.** 7,500 tokens
- [ ] **D.** 7,650 tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** 1,350 is the total input tokens for `k = 4` (`150 + 4 × 300`).
- **Option B (Correct):** At `k = 4`, input = `150 + 4 × 300 = 1,350` tokens. At `k = 25`, input = `150 + 25 × 300 = 7,650` tokens. The difference is `7,650 − 1,350 = 6,300` tokens (equivalently `21 extra chunks × 300 tokens/chunk`).
- **Option C (Incorrect):** 7,500 is the chunk-only tokens for `k = 25` (`25 × 300`), not the difference over `k = 4`.
- **Option D (Incorrect):** 7,650 is the total input tokens for `k = 25`, not the increase over `k = 4`.

</details>

---

### 14. Question

An LLM has a hard context limit of 4,096 tokens. Your grounded prompt reserves 500 tokens for `max_tokens` (completion), 220 tokens for the system prompt, and 80 tokens for the user question. If each retrieved document chunk consumes exactly 420 tokens, what is the largest integer value of `k` (number of chunks) that fits without exceeding the 4,096-token limit? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
1. Fixed overhead = 500 (`max_tokens`) + 220 (system prompt) + 80 (question) = 800 tokens.
2. Token budget available for retrieved chunks = 4,096 − 800 = 3,296 tokens.
3. Maximum whole chunks = `floor(3,296 ÷ 420) = floor(7.847...) = 7` chunks (which uses 7 × 420 = 2,940 chunk tokens and 3,740 total tokens; `k = 8` would require 4,160 tokens, exceeding 4,096).

</details>

---

### 15. Question

In Cell 18 of `Building a RAG Pipeline.ipynb`, `test_questions` contains 3 questions, and the loop executes:

```python
for q in test_questions:
    print(f"QUESTION: {q}")
    print(f"  UNGROUNDED: {answer_ungrounded(q)}")
    print(f"  GROUNDED:   {answer_grounded(q)}")
```

Given `answer_grounded` uses the default `n_results=2`, which counts accurately describe one complete execution of this loop? (Select all that apply.)

- [ ] **A.** 6 LLM `invoke` calls are sent to OpenRouter in total.
- [ ] **B.** 3 query embeddings are computed by ChromaDB in total.
- [ ] **C.** 6 query embeddings are computed because `answer_ungrounded` also queries ChromaDB.
- [ ] **D.** 6 document-chunk references are returned across the 3 `retrieve_context` calls.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Each of the 3 iterations calls `answer_ungrounded(q)` (1 `llm.invoke`) and `answer_grounded(q)` (1 `llm.invoke`), giving `3 × 2 = 6` LLM calls.
- **Option B (Correct):** Only `answer_grounded` calls `retrieve_context` → `collection.query`, so 3 query embeddings are computed.
- **Option C (Incorrect):** `answer_ungrounded(q)` calls `llm.invoke(question)` directly without touching ChromaDB.
- **Option D (Correct):** Each of the 3 `retrieve_context(q, n_results=2)` calls returns 2 chunks, yielding `3 × 2 = 6` chunks across the loop.

</details>

---

### 16. Question

A RAG pipeline queries ChromaDB (configured with cosine distance `1 − cosine_similarity`) with `n_results=5` and receives distances `[0.18, 0.24, 0.31, 0.42, 0.55]`. If a post-retrieval filter drops every chunk whose cosine similarity falls below 0.65, how many chunks remain in the context passed to the LLM?

- [ ] **A.** 2
- [ ] **B.** 3
- [ ] **C.** 4
- [ ] **D.** 5

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** 2 would only remain if the threshold were cosine similarity ≥ 0.75 (distance ≤ 0.25).
- **Option B (Correct):** Cosine similarity ≥ 0.65 corresponds to cosine distance `≤ 1 − 0.65 = 0.35`. Among `[0.18, 0.24, 0.31, 0.42, 0.55]`, the 3 distances `0.18`, `0.24`, and `0.31` satisfy `≤ 0.35` (similarities `0.82`, `0.76`, `0.69`).
- **Option C (Incorrect):** 4 would keep distance `0.42`, whose cosine similarity is `0.58 < 0.65`.
- **Option D (Incorrect):** 5 would keep both `0.42` and `0.55`, whose similarities (`0.58` and `0.45`) are below 0.65.

</details>

---

### 17. Question

A CloudNest product manual section is 2,300 characters long. You split it using a sliding-window chunker with `chunk_size = 500` characters and `chunk_overlap = 100` characters (stride = `500 − 100 = 400` characters), keeping any trailing remainder as a final chunk. How many chunks are produced from this section?

- [ ] **A.** 4
- [ ] **B.** 5
- [ ] **C.** 6
- [ ] **D.** 7

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 4 chunks cover only up to character 1,700 (`[0:500], [400:900], [800:1300], [1200:1700]`).
- **Option B (Incorrect):** 5 chunks cover only up to character 2,100 (`[1600:2100]`), leaving the final 200 characters uncovered.
- **Option C (Correct):** Using `1 + ceil((2,300 − 500) ÷ 400) = 1 + ceil(1,800 ÷ 400) = 1 + 5 = 6` chunks: `[0:500]`, `[400:900]`, `[800:1300]`, `[1200:1700]`, `[1600:2100]`, and `[2000:2300]`.
- **Option D (Incorrect):** 7 chunks would apply if the text exceeded 2,500 characters (`2,400 + 100` or similar).

</details>

---

### 18. Question

In Cell 1 of `Building a RAG Pipeline.ipynb`, `ask_llm` handles HTTP status `429` (rate limited) by printing a message, calling `time.sleep(2)`, and retrying the POST request once. Suppose the initial request takes 350 ms and returns `429`, and the retry request takes 410 ms and returns `200`. What is the total elapsed time of this `ask_llm` call in milliseconds? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2760`

#### Explanations:
1. Initial HTTP POST request returning `429`: 350 ms.
2. `time.sleep(2)` backoff delay: 2 × 1,000 = 2,000 ms.
3. Retry HTTP POST request returning `200`: 410 ms.
4. Total elapsed time = 350 + 2,000 + 410 = `2760` ms.

</details>

---

### 19. Question

A persisted ChromaDB collection contains 400 chunks tagged with `topic` and `plan` metadata: 120 chunks have `topic="billing"`, 150 chunks have `topic="security"`, and 130 chunks have `topic="general"`. Exactly 60% of the `"security"` chunks also have `plan="Pro"`. If a retriever queries with `where={"$and": [{"topic": "security"}, {"plan": "Pro"}]}`, how many chunks are eligible to be searched?

- [ ] **A.** 60
- [ ] **B.** 90
- [ ] **C.** 150
- [ ] **D.** 240

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** 60 is the percentage value (60%) or the number of `"security"` chunks that do *not* have `plan="Pro"` (`150 − 90`).
- **Option B (Correct):** Eligible chunks = 60% of 150 `"security"` chunks = `0.60 × 150 = 90` chunks.
- **Option C (Incorrect):** 150 is all `"security"` chunks regardless of `plan`.
- **Option D (Incorrect):** 240 equals 60% of all 400 chunks, ignoring the `topic="security"` condition.

</details>

---

### 20. Question

Look closely at lines 123–135 of `chroma1.py`:

```python
if len(selected_indices) == 0:
    diversity = 0
else:
    selected_embeddings = document_embeddings[selected_indices]
    diversity = np.max(np.dot(selected_embeddings, document_embeddings[idx]))

mmr_score = lambda_mult * relevance - (1 - lambda_mult) * diversity
```

During the very first `while` loop iteration (`len(selected_indices) == 0`), if `lambda_mult = 0.5` and the highest-ranked candidate has `relevance = 0.78`, what is its `mmr_score`?

- [ ] **A.** 0.00
- [ ] **B.** 0.39
- [ ] **C.** 0.50
- [ ] **D.** 0.78

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.00` would only happen if `relevance` were 0 or `lambda_mult` were 0.
- **Option B (Correct):** On the first iteration, `len(selected_indices) == 0`, so `diversity = 0`. Thus `mmr_score = 0.5 × 0.78 − (1 − 0.5) × 0 = 0.39`.
- **Option C (Incorrect):** `0.50` is just `lambda_mult`, not the computed `mmr_score`.
- **Option D (Incorrect):** `0.78` is the raw `relevance` score before multiplying by `lambda_mult = 0.5` (though the same document still wins the argmax).

</details>

---

### 21. Question

An enterprise helpdesk indexes 45 product manuals, averaging 18 pages per manual and 3 chunks per page, into ChromaDB during setup. After launch, the helpdesk handles 2,500 user questions per day for 30 days without re-indexing. Which counts are accurate? (Select all that apply.)

- [ ] **A.** The offline pipeline builds 2,430 chunk embeddings.
- [ ] **B.** The online retrieval pipeline computes 75,000 query embeddings over 30 days.
- [ ] **C.** Lifetime embedding computations across offline and 30-day online usage equal 77,430.
- [ ] **D.** The vector store holds 77,430 chunks at the end of day 30.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Offline chunks = 45 manuals × 18 pages/manual × 3 chunks/page = 2,430 chunks (and 2,430 embeddings).
- **Option B (Correct):** Online query embeddings = 2,500 queries/day × 30 days = 75,000 query embeddings.
- **Option C (Correct):** Total lifetime embeddings computed = 2,430 + 75,000 = 77,430.
- **Option D (Incorrect):** Query embeddings are computed transiently to search the vector store and are not stored as chunks; the collection still holds 2,430 chunks.

</details>

---

### 22. Question

In `chroma1.py`'s `mmr_search` with `lambda_mult = 0.5`, Document A (`relevance = 0.82`) has just been selected first (`selected_indices = [A]`). Three remaining candidates have the following cosine similarities to the query (`relevance`) and to Document A (`sim(A, candidate)`):

| Candidate | `relevance` (to query) | `sim(A, candidate)` |
| --- | --- | --- |
| B | 0.80 | 0.92 |
| C | 0.74 | 0.40 |
| D | 0.68 | 0.20 |

Which candidate is selected second, and with what `mmr_score`?

- [ ] **A.** Candidate B, with `mmr_score = -0.06`
- [ ] **B.** Candidate C, with `mmr_score = 0.17`
- [ ] **C.** Candidate D, with `mmr_score = 0.24`
- [ ] **D.** Candidate B, with `mmr_score = 0.80`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Candidate B has `0.5 × 0.80 − 0.5 × 0.92 = 0.40 − 0.46 = -0.06`, which is heavily penalized for being near-duplicate to A (`0.92`).
- **Option B (Incorrect):** Candidate C has `0.5 × 0.74 − 0.5 × 0.40 = 0.37 − 0.20 = 0.17`, which is lower than D's `0.24`.
- **Option C (Correct):** Candidate D has `0.5 × 0.68 − 0.5 × 0.20 = 0.34 − 0.10 = 0.24`, the highest MMR score among B, C, and D, so D is selected second.
- **Option D (Incorrect):** 0.80 is B's raw relevance without MMR diversity penalization.

</details>

---

### 23. Question

Using the exact same candidate table after Document A is selected (B: `rel=0.80, sim_A=0.92`; C: `rel=0.74, sim_A=0.40`; D: `rel=0.68, sim_A=0.20`), suppose `lambda_mult` is increased from `0.5` to `0.8` to prioritize relevance over diversity. Which candidate is selected second now?

- [ ] **A.** Candidate B (`mmr_score = 0.456`)
- [ ] **B.** Candidate C (`mmr_score = 0.512`)
- [ ] **C.** Candidate D (`mmr_score = 0.504`)
- [ ] **D.** Candidate B (`mmr_score = 0.640`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** For B, `0.8 × 0.80 − 0.2 × 0.92 = 0.640 − 0.184 = 0.456`, still the lowest of the three.
- **Option B (Correct):** For C, `0.8 × 0.74 − 0.2 × 0.40 = 0.592 − 0.080 = 0.512`, which beats both D (`0.504`) and B (`0.456`).
- **Option C (Incorrect):** For D, `0.8 × 0.68 − 0.2 × 0.20 = 0.544 − 0.040 = 0.504`, slightly below C (`0.512`).
- **Option D (Incorrect):** `0.640` is only `0.8 × 0.80`, ignoring the `- 0.2 × 0.92` diversity penalty.

</details>

---

### 24. Question

A RAG pipeline uses `gpt-4o-mini` ($0.15 per 1M input tokens, $0.60 per 1M output tokens) to serve 20,000 queries per month. Each request uses 120 tokens for the system prompt + question, averages 140 output tokens, and retrieves chunks averaging 280 tokens each. How many extra US dollars per month does setting `k = 25` (P4 context overload) cost compared to `k = 4`? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `17.64`

#### Explanations:
1. With `k = 4`: input tokens/query = 120 + (4 × 280) = 1,240 tokens. Across 20,000 queries = 24.8M input tokens ($3.72) + 2.8M output tokens ($1.68) = $5.40/month.
2. With `k = 25`: input tokens/query = 120 + (25 × 280) = 7,120 tokens. Across 20,000 queries = 142.4M input tokens ($21.36) + 2.8M output tokens ($1.68) = $23.04/month.
3. Extra cost = $23.04 − $5.40 = `17.64` USD (equivalently, 20,000 queries × 21 extra chunks × 280 tokens × $0.15 ÷ 1,000,000 = `17.64`).

</details>

---

### 25. Question

A `chromadb.PersistentClient` collection (`mmr_demo`) initially holds 180 chunks with string IDs `"0"` through `"179"`. A maintenance script runs `collection.upsert(...)` passing 45 updated chunks with existing IDs `"10"` through `"54"` and 25 brand-new chunks with IDs `"180"` through `"204"`. Which statements are true? (Select all that apply.)

- [ ] **A.** After `upsert`, `collection.count()` returns `205`.
- [ ] **B.** After `upsert`, `collection.count()` returns `250`.
- [ ] **C.** Exactly 70 embeddings were computed (or supplied) for the `upsert` operation.
- [ ] **D.** Had `collection.add(...)` been called with those 70 IDs instead of `upsert`, IDs `"10"`–`"54"` would have been duplicated so `collection.count()` would become `250`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C**

#### Explanations:
- **Option A (Correct):** 180 existing chunks + 25 genuinely new IDs (`"180"`–`"204"`) = 205 total chunks; the 45 existing IDs (`"10"`–`"54"`) are updated in place.
- **Option B (Incorrect):** 250 double-counts the 45 updated IDs (`180 + 70`).
- **Option C (Correct):** All 70 upserted documents (45 modified + 25 new) require embeddings (`45 + 25 = 70`).
- **Option D (Incorrect):** ChromaDB's `collection.add(...)` does not duplicate existing IDs; it skips or rejects duplicate IDs (raising/logging an existing-ID warning without adding duplicates), which is why `upsert` is used when updating existing IDs.

</details>

---
### 26. Question

In Step 4 of the Pre-Read, each retrieved `Document` is formatted with `doc_prompt = PromptTemplate.from_template("[{source}]\n{page_content}")` and then joined with `"\n\n"` before insertion into `{context}`. Suppose `k = 4` chunks are returned, each with `source = "returns_policy.pdf"` (`"[returns_policy.pdf]\n"` = 21 characters) and `page_content` of 1,200 characters. If `system_msg` (excluding `{context}`) is 240 characters and `{input}` is 80 characters, how many total tokens does the rendered prompt contain using the standard 4-characters-per-token rule?

- [ ] **A.** 1,280.0 tokens
- [ ] **B.** 1,295.5 tokens
- [ ] **C.** 1,302.5 tokens
- [ ] **D.** 1,320.0 tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 1,280.0 tokens (`5,120 ÷ 4`) omits both the `doc_prompt` prefixes (`4 × 21 = 84` chars) and the `"\n\n"` separators (`3 × 2 = 6` chars).
- **Option B (Incorrect):** 1,295.5 tokens (`5,182 ÷ 4`) forgets the 6 separator characters (`3 × 2`) and/or miscounts the prefix length.
- **Option C (Correct):** Each formatted chunk is `21 + 1,200 = 1,221` characters. Four chunks plus three `"\n\n"` separators (`6` chars) give `4 × 1,221 + 6 = 4,890` context characters. Adding `240` (system) + `80` (input) gives `5,210` total characters. At 4 characters/token, `5,210 ÷ 4 = 1,302.5` tokens.
- **Option D (Incorrect):** 1,320.0 tokens (`5,280 ÷ 4`) overestimates the character count by 70 characters.

</details>

---

### 27. Question

A large enterprise RAG vector store holds 250,000 chunks embedded into 384 dimensions (`all-MiniLM-L6-v2`). How much raw vector RAM (in MiB, where `1 MiB = 1,024 × 1,024` bytes) is saved by storing quantized `int8` vectors (1 byte per dimension) instead of `float32` vectors (4 bytes per dimension)?

- [ ] **A.** 91.55 MiB
- [ ] **B.** 183.11 MiB
- [ ] **C.** 274.66 MiB
- [ ] **D.** 366.21 MiB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 91.55 MiB is the total size of the `int8` vectors (`250,000 × 384 × 1 ÷ 1,048,576`), not the RAM saved.
- **Option B (Incorrect):** 183.11 MiB is the `float16` size (`250,000 × 384 × 2 ÷ 1,048,576`).
- **Option C (Correct):** `float32` requires `250,000 × 384 × 4 = 384,000,000` bytes (`366.21 MiB`). `int8` requires `250,000 × 384 × 1 = 96,000,000` bytes (`91.55 MiB`). RAM saved = `366.21 − 91.55 = 274.66 MiB`.
- **Option D (Incorrect):** 366.21 MiB is the full `float32` vector memory before subtracting the `int8` footprint.

</details>

---

### 28. Question

In a batch evaluation of 1,000 queries calling `ask_llm` (Cell 1 of `Building a RAG Pipeline.ipynb`), a normal successful call completes in 0.65 seconds. Exactly 4% of requests initially hit HTTP `429`, triggering `time.sleep(2)` followed by a 0.30-second retry that succeeds. What are the effective average latency per query and total batch runtime?

- [ ] **A.** 0.662 seconds per query; 662.0 seconds total
- [ ] **B.** 0.730 seconds per query; 730.0 seconds total
- [ ] **C.** 0.742 seconds per query; 742.0 seconds total
- [ ] **D.** 0.880 seconds per query; 880.0 seconds total

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 0.662 seconds only adds the 0.30-second retry (`0.04 × 0.30 = 0.012 s`), ignoring the 2-second `time.sleep(2)` delay.
- **Option B (Incorrect):** 0.730 seconds only adds the 2-second sleep (`0.04 × 2.0 = 0.080 s`), ignoring the 0.30-second retry request.
- **Option C (Correct):** Each `429` event adds `2.0 + 0.30 = 2.30` seconds over the initial 0.65-second request. Expected average latency = `0.65 + 0.04 × 2.30 = 0.65 + 0.092 = 0.742` seconds. For 1,000 queries, total time = `1,000 × 0.742 = 742.0` seconds.
- **Option D (Incorrect):** 0.880 seconds uses a 10% rate-limit frequency (`0.10 × 2.30`) instead of 4%.

</details>

---

### 29. Question

Compare token consumption for the CloudNest Pro upload-limit question across `answer_ungrounded` vs `answer_grounded` (Cell 18 of `Building a RAG Pipeline.ipynb`):

| Path | Input Breakdown | Output Tokens |
| --- | --- | --- |
| Ungrounded | 20 (question only) | 55 (verbose hedge + 5 GB guess) |
| Grounded | 60 (system) + 95 (2 chunks) + 20 (question) | 15 (concise "2GB" answer) |

Which quantitative comparisons between the two paths are correct? (Select all that apply.)

- [ ] **A.** The grounded path sends 8.75× as many input tokens as the ungrounded path.
- [ ] **B.** The grounded path consumes 190 total tokens (input + output), compared to 75 total tokens for the ungrounded path.
- [ ] **C.** The grounded path reduces output tokens by approximately 72.7% compared to the ungrounded path.
- [ ] **D.** Because output tokens dropped, the grounded path uses fewer total tokens overall than the ungrounded path.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Grounded input tokens = `60 + 95 + 20 = 175`. Ratio = `175 ÷ 20 = 8.75×`.
- **Option B (Correct):** Grounded total = `175 + 15 = 190` tokens. Ungrounded total = `20 + 55 = 75` tokens.
- **Option C (Correct):** Output reduction = `(55 − 15) ÷ 55 = 40 ÷ 55 = 0.7272... ≈ 72.7%`.
- **Option D (Incorrect):** Even though output tokens fell by 40, total tokens rose from 75 to 190 (+115 tokens) because of the grounding instruction and retrieved chunks.

</details>

---

### 30. Question

In a multi-source RAG architecture (discussed in the Notes and `video_summary.md`), documents sit in three separate ChromaDB collections: `HR` (240 chunks), `Finance` (360 chunks), and `Legal` (180 chunks). When a single user question arrives, the pipeline embeds the query once, retrieves `k = 3` chunks from each of the 3 collections, and passes all retrieved candidates to a re-ranker that keeps only the top 4 chunks for the LLM prompt. Which numbers accurately describe this setup? (Select all that apply.)

- [ ] **A.** Total indexed chunks across all three collections equal 780.
- [ ] **B.** The query is embedded 3 times (once per collection).
- [ ] **C.** Exactly 9 candidate chunks are gathered before re-ranking.
- [ ] **D.** Exactly 4 chunks are injected into `{context}` for generation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** `240 + 360 + 180 = 780` total indexed chunks.
- **Option B (Incorrect):** Because all three collections share the same embedding model, the query vector is computed once and reused to query all 3 collections.
- **Option C (Correct):** Retrieving `k = 3` from each of 3 collections yields `3 × 3 = 9` candidate chunks for the re-ranker.
- **Option D (Correct):** After re-ranking the 9 candidates, the top 4 chunks are passed into the LLM prompt's `{context}`.

</details>

---

### 31. Question

Problem P1 in the Pre-Read illustrates an embedding mismatch: the vector index was built with `all-MiniLM-L6-v2` (384 dimensions) while a query is embedded with `all-mpnet-base-v2` (768 dimensions). If you pass those NumPy arrays directly into `chroma1.py`'s `np.dot(document_embeddings, query_embedding)` where `document_embeddings` has shape `(10, 384)` and `query_embedding` has shape `(768,)`, what happens?

- [ ] **A.** NumPy pads the 384-dimensional vectors with 384 zeros and returns 10 scores.
- [ ] **B.** NumPy slices the 768-dimensional query vector to its first 384 elements and returns 10 scores.
- [ ] **C.** NumPy raises a `ValueError` because the inner dimensions 384 and 768 differ by 384 and are not aligned.
- [ ] **D.** NumPy returns a `(10, 2)` matrix by splitting the query vector into two 384-dimensional halves.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** NumPy never implicitly zero-pads mismatched shapes during matrix-vector multiplication.
- **Option B (Incorrect):** NumPy does not silently truncate vectors to match dimensions.
- **Option C (Correct):** `np.dot((10, 384), (768,))` requires the trailing axis of the first array (`384`) to equal the length of the second array (`768`). Since `768 − 384 = 384 ≠ 0`, NumPy raises `ValueError: shapes (10,384) and (768,) not aligned`.
- **Option D (Incorrect):** `np.dot` does not reshape or split vectors into multiple halves.

</details>

---

### 32. Question

In `chroma1.py`, `embedding_model.encode(..., normalize_embeddings=True)` produces unit-length vectors (`||u|| = ||v|| = 1`). For unit vectors, squared Euclidean distance satisfies `||u − v||² = 2 × (1 − cos_sim) = 2 × cosine_distance`. If a query and chunk have `cos_sim = 0.85`, what are their cosine distance and Euclidean (L2) distance?

- [ ] **A.** Cosine distance = 0.15; L2 distance ≈ 0.5477
- [ ] **B.** Cosine distance = 0.15; L2 distance = 0.3000
- [ ] **C.** Cosine distance = 0.30; L2 distance ≈ 0.5477
- [ ] **D.** Cosine distance = 0.85; L2 distance ≈ 0.3873

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `cosine_distance = 1 − 0.85 = 0.15`. Then `||u − v||² = 2 × 0.15 = 0.30`, so `L2 = √0.30 ≈ 0.5477`.
- **Option B (Incorrect):** `0.3000` is the squared L2 distance (`L2²`), not the L2 distance `√0.30`.
- **Option C (Incorrect):** `0.30` is `2 × cosine_distance`, not the cosine distance (`0.15`).
- **Option D (Incorrect):** `0.85` is the cosine similarity, and `√0.15 ≈ 0.3873` omits the factor of 2 in `2 × (1 − cos_sim)`.

</details>

---

### 33. Question

An offline pipeline embeds 12,000 document chunks in batches of `batch_size = 64` (including any final partial batch), where each batch takes 42 ms (`0.042` seconds) on GPU. Afterward, upserting the embeddings into ChromaDB takes 0.8 seconds per 1,000 chunks. What is the total offline indexing time in seconds? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `17.50`

#### Explanations:
1. Number of embedding batches = `ceil(12,000 ÷ 64) = ceil(187.5) = 188` batches (187 full batches of 64 + 1 partial batch of 32).
2. Embedding time = `188 × 0.042 s = 7.896 s`.
3. ChromaDB upsert time = `(12,000 ÷ 1,000) × 0.8 s = 12 × 0.8 s = 9.600 s`.
4. Total offline indexing time = `7.896 + 9.600 = 17.496 s ≈ 17.50` seconds.

</details>

---

### 34. Question

A CloudNest customer-support RAG bot handles 800 queries per day. Exactly 75% of queries succeed on the first pass (`k = 3`, using 1,050 input tokens and 120 output tokens). The remaining 25% receive an insufficient-context fallback and automatically trigger a second pass (`k = 5`, using an additional 1,650 input tokens and 150 output tokens on top of the first pass). How many total tokens (input + output across all passes) does the bot consume per day? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1296000`

#### Explanations:
1. Single-pass queries = `800 × 0.75 = 600` queries. Two-pass queries = `800 × 0.25 = 200` queries.
2. All 800 queries execute pass 1: `800 × 1,050 = 840,000` input tokens and `800 × 120 = 96,000` output tokens.
3. The 200 fallback queries also execute pass 2: `200 × 1,650 = 330,000` input tokens and `200 × 150 = 30,000` output tokens.
4. Daily totals = `840,000 + 330,000 = 1,170,000` input tokens + `96,000 + 30,000 = 126,000` output tokens = `1,296,000` total tokens.

</details>

---

### 35. Question

A retrieval guard trims the ranked chunk list in order so that the request stays within a 4,096-token model limit. Given `max_output = 512`, `system_prompt = 164`, and `user_query = 40`, the ordered top-5 retrieved chunks have token lengths `[650, 710, 680, 740, 700]`. How many top-ranked chunks fit sequentially before the budget overflows, and how many context tokens do those fitted chunks use?

- [ ] **A.** 3 chunks; 2,040 context tokens
- [ ] **B.** 4 chunks; 2,780 context tokens
- [ ] **C.** 4 chunks; 3,380 context tokens
- [ ] **D.** 5 chunks; 3,480 context tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** 3 chunks (`650 + 710 + 680 = 2,040`) leaves `1,340` tokens unused, which is still enough for the 4th chunk (`740`).
- **Option B (Correct):** Available context budget = `4,096 − 512 − 164 − 40 = 3,380` tokens. Cumulative chunk sums: 1 chunk = `650`; 2 chunks = `1,360`; 3 chunks = `2,040`; 4 chunks = `2,780 ≤ 3,380`; adding the 5th (`700`) gives `3,480 > 3,380`. Thus 4 chunks fit, using `2,780` context tokens.
- **Option C (Incorrect):** `3,380` is the maximum available budget, not the actual sum of the 4 fitted chunks (`2,780`).
- **Option D (Incorrect):** 5 chunks total `3,480`, which exceeds the `3,380` available budget by 100 tokens.

</details>

---

### 36. Question

Trace Cells 3, 4, and 8 of `Building a RAG Pipeline.ipynb`:

```python
docs_df = pd.read_csv("support_docs.csv")
# Output of docs_df.shape -> (6, 2)

collection.add(
    ids=[str(i) for i in docs_df["doc_id"]],
    documents=docs_df["text"].tolist(),
)
print(collection.count())
```

Assuming `doc_id` holds integers `1` through `6`, what does `print(collection.count())` output, and what are the exact first and last IDs stored in `collection`?

- [ ] **A.** Prints `2`; IDs `"0"` and `"1"`
- [ ] **B.** Prints `6`; IDs `"0"` and `"5"`
- [ ] **C.** Prints `6`; IDs `"1"` and `"6"`
- [ ] **D.** Prints `12`; IDs `"1"` and `"6"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `2` is the number of columns (`doc_id`, `text`), not the number of rows/documents (`6`).
- **Option B (Incorrect):** `"0"` through `"5"` are DataFrame row index positions (`0..5`), whereas the code iterates over `docs_df["doc_id"]`, which contains `1..6`.
- **Option C (Correct):** `docs_df.shape == (6, 2)` indicates 6 documents, so `collection.count()` prints `6`, and `[str(i) for i in docs_df["doc_id"]]` produces `["1", "2", "3", "4", "5", "6"]`.
- **Option D (Incorrect):** `12` multiplies rows by columns (`6 × 2`), whereas each row is added as one document.

</details>

---

### 37. Question

Trace Cells 9 and 13 of `Building a RAG Pipeline.ipynb` for the query `"What is CloudNest's per-file upload size limit on the Pro plan?"` (length 63 chars), where `results["documents"][0]` returns two strings of lengths 200 and 166 characters:

```python
context = "\n\n".join(chunks)
tmpl = (
    "Answer the question using ONLY the context below. "
    "If the answer is not contained in the context, say "
    "\"I don't have enough information to answer that\" — do not guess.\n\n"
    "Context:\n{context}\n\nQuestion: {question}\n\nAnswer: "
)
```

Given the static template overhead (excluding `{context}` and `{question}`) is 198 characters, what is the exact total character length of `messages[0].content` produced by `rag_prompt.format_messages(context=context, question=question)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `629`

#### Explanations:
1. Length of `context = "\n\n".join(chunks)` = `200 + 2 + 166 = 368` characters (the `"\n\n"` separator adds 2 characters).
2. Length of `question` = `63` characters.
3. Static template text around the placeholders = `198` characters.
4. Total `len(messages[0].content)` = `198 + 368 + 63 = 629` characters.

</details>

---

### 38. Question

Trace Cell 10 of `Building a RAG Pipeline.ipynb`:

```python
def retrieve_context(query, n_results=2):
    results = collection.query(query_texts=[query], n_results=n_results)
    return results["documents"][0]

chunks = retrieve_context("How do I turn on two-factor authentication?")
for i, chunk in enumerate(chunks, start=1):
    print(f"[{i}] {chunk}")
```

What is `len(results["documents"])`, what is `len(chunks)`, and what prefix appears on the last printed line?

- [ ] **A.** `len(results["documents"]) == 2`; `len(chunks) == 1`; last prefix `[1]`
- [ ] **B.** `len(results["documents"]) == 1`; `len(chunks) == 2`; last prefix `[2]`
- [ ] **C.** `len(results["documents"]) == 1`; `len(chunks) == 2`; last prefix `[1]`
- [ ] **D.** `len(results["documents"]) == 2`; `len(chunks) == 2`; last prefix `[2]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `query_texts=[query]` passes a 1-element list of queries, so the outer list `results["documents"]` has length 1, not 2.
- **Option B (Correct):** ChromaDB returns a nested list of shape `(num_queries, n_results) = (1, 2)`. Unwrapping `[0]` gives `chunks` of length `2`, and `enumerate(chunks, start=1)` prints `[1] ...` followed by `[2] ...`.
- **Option C (Incorrect):** With `start=1` and 2 chunks, the second line starts with `[2]`, not `[1]`.
- **Option D (Incorrect):** `len(results["documents"])` equals the number of input queries (`1`), not `n_results` (`2`).

</details>

---

### 39. Question

Trace Cells 0 and 1 of `Building a RAG Pipeline.ipynb`:

```python
print("Key loaded:", OPENROUTER_API_KEY[:8] + "...")

def ask_llm(user_message, system_message=None, model="openai/gpt-4o-mini", temperature=0.7):
    ...
    messages = []
    if system_message:
        messages.append({"role": "system", "content": system_message})
    messages.append({"role": "user", "content": user_message})
```

Which statements accurately describe the runtime execution of Cells 0 and 1? (Select all that apply.)

- [ ] **A.** Assuming `len(OPENROUTER_API_KEY) >= 8`, the masked key string `OPENROUTER_API_KEY[:8] + "..."` has length 11 characters.
- [ ] **B.** Calling `ask_llm("What is 12 * 8?")` builds a `messages` list of length 1 containing only a `"user"` message.
- [ ] **C.** Calling `ask_llm("Translate 'good morning' to French.", system_message="You are a translation assistant...")` builds a `messages` list of length 2 (`"system"` then `"user"`).
- [ ] **D.** If OpenRouter returns HTTP `500`, `ask_llm` sleeps for 2 seconds and retries once before returning `None`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `OPENROUTER_API_KEY[:8]` takes 8 characters and `+ "..."` appends 3 characters, giving 11 characters total (e.g., `"sk-or-v1..."`).
- **Option B (Correct):** When `system_message=None`, the `if system_message:` branch is skipped, so `messages` has 1 dictionary (`role="user"`).
- **Option C (Correct):** When `system_message` is a non-empty string, `"system"` is appended first and `"user"` second, giving length 2.
- **Option D (Incorrect):** `ask_llm` only sleeps 2 seconds and retries on `status_code == 429`; an HTTP `500` enters the `else:` branch and immediately prints the failure and returns `None` without retrying.

</details>

---

### 40. Question

Trace Cell 20 of `Building a RAG Pipeline.ipynb`:

```python
print(answer_grounded("Does CloudNest integrate with Slack?"))
```

Even though none of the 6 documents in `collection` mention Slack, what happens internally when `answer_grounded` executes?

- [ ] **A.** `collection.query(..., n_results=2)` returns an empty list `[]`, so the LLM is never called and Python prints the fallback string directly.
- [ ] **B.** `collection.query(..., n_results=2)` still returns 2 chunks (closest in vector space), builds a prompt with both chunks, invokes `llm`, and the LLM outputs `"I don't have enough information to answer that."`
- [ ] **C.** ChromaDB raises a `KeyError` because no document reaches cosine similarity 0.5.
- [ ] **D.** `llm.invoke` ignores the system instruction and invents a Slack integration guide.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Vector search with `n_results=2` always returns the top 2 nearest vectors from a non-empty collection regardless of topic match; it does not return `[]`.
- **Option B (Correct):** `retrieve_context` fetches the 2 closest CloudNest chunks, `build_grounded_prompt` inserts them into `{context}`, and the grounded prompt instructs `gpt-4o-mini` (`temperature=0`) to reply `"I don't have enough information to answer that."` when the context lacks the answer.
- **Option C (Incorrect):** `collection.query` applies no default similarity cutoff and raises no `KeyError`.
- **Option D (Incorrect):** In Cell 20's observed output, the grounded chain faithfully returns `"I don't have enough information to answer that."` rather than hallucinating.

</details>

---

### 41. Question

Trace Cell 21 of `Building a RAG Pipeline.ipynb` once the blanks are filled correctly:

```python
rag_prompt = ChatPromptTemplate.from_template(
    """Answer the question using ONLY the context below. ...
Context:
{context}

Question: {question}

Answer:"""
)
messages = rag_prompt.format_messages(context=context, question=question)
```

What are `type(messages)`, `len(messages)`, and the class of `messages[0]`?

- [ ] **A.** `list` of length `2`: `[SystemMessage, HumanMessage]`
- [ ] **B.** `list` of length `1`: `[HumanMessage]`
- [ ] **C.** `str` of length equal to the formatted prompt characters
- [ ] **D.** `dict` with keys `{"context", "question"}`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `ChatPromptTemplate.from_messages([("system", ...), ("human", ...)])` produces 2 messages (`SystemMessage`, `HumanMessage`), whereas `from_template(...)` creates a single human message template.
- **Option B (Correct):** `ChatPromptTemplate.from_template(...)` wraps the entire template as one `HumanMessagePromptTemplate`, so `format_messages(...)` returns a `list` of length `1` containing a single `HumanMessage` (`messages[0]`).
- **Option C (Incorrect):** `.format(...)` returns a `str`, whereas `.format_messages(...)` returns a list of LangChain message objects.
- **Option D (Incorrect):** `format_messages` takes keyword arguments `context` and `question` and outputs message objects, not a dictionary.

</details>

---

### 42. Question

Trace the `while` loop in `chroma1.py`'s `mmr_search` when called with `documents` (length 10), `k = 3`, and `fetch_k = 10`:

```python
candidate_indices = np.argsort(similarity)[::-1][:fetch_k]
selected_indices = []
while len(selected_indices) < k and len(candidate_indices) > 0:
    ...
    for idx in candidate_indices:
        if idx in selected_indices:
            continue
        ...
```

Across all iterations of the `while` loop until it terminates, how many total times does the code reach the scoring line (`relevance = similarity[idx]`) after passing `if idx in selected_indices: continue`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `27`

#### Explanations:
1. `candidate_indices` has length `min(fetch_k, len(documents)) = 10`.
2. Iteration 1 (`len(selected_indices) == 0`): 0 indices are skipped, so `10` candidates are scored and 1 is selected.
3. Iteration 2 (`len(selected_indices) == 1`): 1 index is skipped, so `9` candidates are scored and 1 is selected.
4. Iteration 3 (`len(selected_indices) == 2`): 2 indices are skipped, so `8` candidates are scored and 1 is selected; now `len(selected_indices) == 3 == k`, so the `while` loop exits.
5. Total candidate evaluations = `10 + 9 + 8 = 27`.

</details>

---

### 43. Question

Trace lines 32–35, 65–68, and 100–103 of `chroma1.py` using `all-MiniLM-L6-v2` (384 dimensions) and the 10-element `documents` list:

```python
document_embeddings = embedding_model.encode(documents, normalize_embeddings=True).tolist()
query_embedding = embedding_model.encode(query, normalize_embeddings=True).tolist()
...
query_embedding = np.array(query_embedding)
document_embeddings = np.array(document_embeddings)
similarity = np.dot(document_embeddings, query_embedding)
```

What are the exact shapes of `document_embeddings`, `query_embedding`, and `similarity` after `np.dot`, and what is the guaranteed range of values in `similarity`?

- [ ] **A.** `(10, 384)`, `(384,)`, and `(10,)`; values in `[-1.0, 1.0]`
- [ ] **B.** `(384, 10)`, `(1, 384)`, and `(10, 10)`; values in `[0.0, 1.0]`
- [ ] **C.** `(10, 384)`, `(1, 384)`, and `(10, 1)`; values in `[0.0, 2.0]`
- [ ] **D.** `(10, 768)`, `(768,)`, and `(10,)`; values in `[-1.0, 1.0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Encoding a list of 10 strings produces shape `(10, 384)`. Encoding a single query string produces a 1D vector of shape `(384,)`. Their dot product `np.dot((10, 384), (384,))` has shape `(10,)`. Because `normalize_embeddings=True` scales every vector to unit L2 norm, dot products equal cosine similarities, bounded in `[-1.0, 1.0]`.
- **Option B (Incorrect):** `encode(documents)` places samples along axis 0 (`(10, 384)`), not `(384, 10)`, and cosine similarity can mathematically be negative down to `-1.0`.
- **Option C (Incorrect):** Passing a single string `query` (not `[query]`) returns a 1D `(384,)` array, not `(1, 384)`, and dot products of unit vectors cannot exceed `1.0`.
- **Option D (Incorrect):** `all-MiniLM-L6-v2` outputs 384 dimensions, not 768.

</details>

---

### 44. Question

Trace lines 106 and 126–130 of `chroma1.py` during `mmr_search` (`k = 3`, `fetch_k = 10`, `documents` length = 10, embedding dim = 384):

```python
candidate_indices = np.argsort(similarity)[::-1][:fetch_k]
...
selected_embeddings = document_embeddings[selected_indices]
diversity = np.max(np.dot(selected_embeddings, document_embeddings[idx]))
```

Which statements are true about these arrays during execution? (Select all that apply.)

- [ ] **A.** `candidate_indices[0]` is the index of the document with the highest cosine similarity to the query.
- [ ] **B.** On the 2nd `while` iteration (`len(selected_indices) == 1`), `selected_embeddings` has shape `(1, 384)`.
- [ ] **C.** On the 3rd `while` iteration (`len(selected_indices) == 2`), `np.dot(selected_embeddings, document_embeddings[idx])` produces a 1D vector of length `2`.
- [ ] **D.** `np.argsort(similarity)[::-1]` sorts indices in ascending order from lowest similarity to highest similarity.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `np.argsort(similarity)` sorts ascending, and `[::-1]` reverses it to descending, so `candidate_indices[0]` has the highest similarity.
- **Option B (Correct):** Indexing a `(10, 384)` array with a 1-element list `selected_indices` preserves 2D shape `(1, 384)`.
- **Option C (Correct):** `np.dot((2, 384), (384,))` produces a 1D array of shape `(2,)` containing the similarity of candidate `idx` to each of the 2 already-selected documents; `np.max` then takes the maximum of those 2 similarities.
- **Option D (Incorrect):** `np.argsort(similarity)` is ascending, so reversing with `[::-1]` makes it descending (highest similarity first).

</details>

---

### 45. Question

Trace `chroma2.py` from start to finish:

```python
chroma_client = chromadb.Client()
collection = chroma_client.create_collection(name="cloudnest_support", embedding_function=embedding_fn)
documents = [ ... 10 Python/Java/ML strings ... ]
collection.add(ids=[str(i) for i in range(len(documents))], documents=documents)
results = collection.query(query_texts=["What is CloudNest's per-file upload size limit on the Pro plan?"], n_results=2)
def retrieve_context(query, n_results=2):
    results = collection.query(query_texts=[query], n_results=n_results)
    return results["documents"][0]
chunks = retrieve_context("How do I turn on two-factor authentication?")
for i, chunk in enumerate(chunks, start=1):
    print(f"[{i}] {chunk}")
```

What is `collection.count()` after `collection.add(...)`, how many lines are printed at the end, and where is the collection stored?

- [ ] **A.** `collection.count() == 2`; prints 2 lines; persisted on disk in `./chroma_db`
- [ ] **B.** `collection.count() == 10`; prints 2 lines; stored in RAM only (in-memory)
- [ ] **C.** `collection.count() == 10`; prints 10 lines; stored in RAM only (in-memory)
- [ ] **D.** `collection.count() == 12`; prints 4 lines; persisted on disk in `./chroma_db`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `collection.add` inserts all 10 strings from `documents` (`count() == 10`), and `chromadb.Client()` is in-memory rather than persisted to `./chroma_db`.
- **Option B (Correct):** All 10 strings are indexed into the in-memory `chromadb.Client()` (lost when the script exits). `retrieve_context` uses default `n_results=2`, so `chunks` has 2 items and the `for` loop prints 2 lines (`[1] ...` and `[2] ...`).
- **Option C (Incorrect):** `retrieve_context` returns only `n_results=2` chunks, not all 10 documents.
- **Option D (Incorrect):** `collection.query` is read-only and adds no documents to `collection` (count stays `10`), and only 2 lines are printed.

</details>

---

### 46. Question

Trace the actual outputs of Cells 5, 6, and 7 in `langchroma.ipynb` (same code as `langchroma.py`), where `documents` contains 10 `Document` objects (7 about Python, 2 about Java, 1–2 about ML/DL) and `query = "What are the benefits and applications of Python?"`:

```python
similarity_results = db.similarity_search(query=query, k=3)
mmr_results = db.max_marginal_relevance_search(query=query, k=3, fetch_k=10, lambda_mult=0.5)
retriever = db.as_retriever(search_type="mmr", search_kwargs={"k": 4, "fetch_k": 20, "lambda_mult": 0.5})
results = retriever.invoke("What are the benefits and applications of Python?")
```

Which observations match the exact executed notebook outputs? (Select all that apply.)

- [ ] **A.** Cell 5 (`similarity_search`, `k=3`) prints 3 documents, all about Python (machine learning, data science/analytics, and AI development).
- [ ] **B.** Cell 6 (`max_marginal_relevance_search`, `k=3`) replaces two Python documents with diverse picks, printing a Java enterprise development document as result #3.
- [ ] **C.** Cell 7 (`retriever.invoke`, `k=4`, `fetch_k=20`) prints 4 documents because `k=4` overrides `fetch_k`, and Chroma searches across all 10 available documents despite `fetch_k=20 > 10`.
- [ ] **D.** Cell 7 raises a `ValueError` because `fetch_k=20` exceeds the 10 documents stored in `db`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 5 outputs `1. Python is widely used in machine learning.`, `2. Python is commonly used for data science and analytics.`, `3. Python is popular for artificial intelligence development.`
- **Option B (Correct):** Cell 6 outputs `1. Python is widely used in machine learning.`, `2. Python is an easy programming language for beginners.`, `3. Java is widely used for enterprise application development.`
- **Option C (Correct):** Cell 7 prints 4 documents (`k=4`), and setting `fetch_k=20` when only 10 documents exist simply fetches all 10 available candidates without error.
- **Option D (Incorrect):** Cell 7 executes cleanly in `langchroma.ipynb` and prints 4 lines; `fetch_k` acts as an upper cap on candidate count.

</details>

---

### 47. Question

Both `chroma1.py` and `langchroma.py` target `persist_directory="./chroma_db"` and `collection_name="mmr_demo"` with the exact same 10 documents. Suppose you run `langchroma.py` (`Chroma.from_documents(...)`) three times in a row on a fresh `./chroma_db` folder, versus running `chroma1.py` (`collection.upsert(ids=[str(i) for i in range(10)], ...)`) three times in a row on a fresh `./chroma_db` folder. What is the resulting collection count in each case?

- [ ] **A.** `langchroma.py`: `10`; `chroma1.py`: `10`
- [ ] **B.** `langchroma.py`: `30`; `chroma1.py`: `10`
- [ ] **C.** `langchroma.py`: `10`; `chroma1.py`: `30`
- [ ] **D.** `langchroma.py`: `30`; `chroma1.py`: `30`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `Chroma.from_documents` without explicit `ids` generates fresh UUIDs on every call, so running it 3 times appends 10 + 10 + 10 = 30 documents.
- **Option B (Correct):** `Chroma.from_documents` auto-assigns new random UUIDs each run → `3 × 10 = 30` records. In contrast, `chroma1.py` passes deterministic IDs `"0"`–`"9"` to `collection.upsert(...)`, updating the same 10 entries in place so the count remains `10`.
- **Option C (Incorrect):** This reverses the behaviors of `from_documents` (auto-UUID insert) and `upsert` with fixed IDs.
- **Option D (Incorrect):** `upsert` with fixed IDs `"0"`–`"9"` never increases the count beyond `10`.

</details>

---

### 48. Question

Trace Steps 3–5 of the Pre-Read:

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "Answer ONLY using the context below...\n\nContext:\n{context}"),
    ("human", "{input}"),
])
combine_docs_chain = create_stuff_documents_chain(llm, prompt, document_prompt=doc_prompt)
rag_chain = create_retrieval_chain(retriever, combine_docs_chain)
result = rag_chain.invoke({"input": "Can I return an opened laptop after 40 days?"})
```

If `retriever` has `search_kwargs={"k": 4, "fetch_k": 20}`, what are `sorted(result.keys())` and `len(result["context"])`, and what happens if `"human"` uses `"{question}"` instead of `"{input}"`?

- [ ] **A.** Keys `["answer", "context", "input"]`; `len(result["context"]) == 4`; changing to `"{question}"` causes a missing-variable `KeyError` (P5).
- [ ] **B.** Keys `["query", "result", "source_documents"]`; `len(result["context"]) == 20`; changing to `"{question}"` works automatically.
- [ ] **C.** Keys `["answer", "context", "input"]`; `len(result["context"]) == 20`; changing to `"{question}"` causes a `KeyError`.
- [ ] **D.** Keys `["answer", "documents", "question"]`; `len(result["context"]) == 4`; changing to `"{question}"` returns an empty answer.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `create_retrieval_chain` returns a dict with keys `{"input", "context", "answer"}`, where `result["context"]` holds the `k = 4` retrieved `Document` objects (`len == 4`). Because `create_retrieval_chain` passes the query under `"input"`, a prompt expecting `{question}` triggers P5 (`KeyError: missing variable 'question'`).
- **Option B (Incorrect):** `["query", "result", "source_documents"]` are the keys of legacy `RetrievalQA` (with `return_source_documents=True`), not `create_retrieval_chain`, and `fetch_k=20` is the pre-MMR candidate pool size rather than the final returned count `k=4`.
- **Option C (Incorrect):** `len(result["context"])` equals `k = 4`, not `fetch_k = 20`.
- **Option D (Incorrect):** The output dictionary keys of `create_retrieval_chain` are `input`, `context`, and `answer`, not `documents` or `question`.

</details>

---

### 49. Question

In Step 4 of the Pre-Read, `doc_prompt = PromptTemplate.from_template("[{source}]\n{page_content}")` formats each retrieved `Document` before combining them. If a chunk has `metadata={"source": "returns_policy.pdf", "page": 2}` and `len(doc.page_content) == 100`, what is the exact character length of the single formatted chunk produced by `doc_prompt`?

- [ ] **A.** 100 characters
- [ ] **B.** 118 characters
- [ ] **C.** 120 characters
- [ ] **D.** 121 characters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** 100 is `len(doc.page_content)` alone without the `"[{source}]\n"` header.
- **Option B (Incorrect):** 118 equals `100 + len("returns_policy.pdf")` (18 chars), omitting the `[`, `]`, and `\n` characters.
- **Option C (Incorrect):** 120 omits the `\n` newline character (`len("[returns_policy.pdf]") = 20`).
- **Option D (Correct):** `"returns_policy.pdf"` is 18 characters (`7 + 1 + 6 + 4`). Adding `[` (1), `]` (1), and `\n` (1) gives a 21-character prefix `"[returns_policy.pdf]\n"`. Combined with 100 characters of `page_content`, the formatted string is `21 + 100 = 121` characters.

</details>

---

### 50. Question

Trace Steps 1–4 of the Pre-Read when a developer makes a typo in the directory path:

```python
vectordb = Chroma(
    persist_directory="./chroma_polices",   # typo: should be ./chroma_policies
    collection_name="policies",
    embedding_function=emb,
)
print(vectordb._collection.count())
retriever = vectordb.as_retriever(search_type="mmr", search_kwargs={"k": 4, "fetch_k": 20})
docs = retriever.invoke("What is the refund window for an opened laptop?")
```

Which statements accurately describe what this code produces at runtime (Problem P2)? (Select all that apply.)

- [ ] **A.** `vectordb._collection.count()` prints `0` without raising any exception because Chroma silently opens a new empty collection.
- [ ] **B.** `len(docs)` equals `0` (`docs == []`) even though `k=4` was requested.
- [ ] **C.** `create_stuff_documents_chain` injects an empty string `""` into `{context}` when `docs` is `[]`, and the LLM still runs without throwing an error.
- [ ] **D.** Chroma immediately raises `FileNotFoundError: ./chroma_polices does not exist`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** As highlighted in the Pre-Read (P2: Empty/stale index), a wrong `persist_directory` causes Chroma to silently initialize a new empty collection with `count() == 0`.
- **Option B (Correct):** Querying an empty collection returns `[]` (`len(docs) == 0`).
- **Option C (Correct):** Because P2 fails silently, `create_stuff_documents_chain` joins `[]` into `""` for `{context}`, and the LLM either returns its fallback phrase (if grounded) or hallucinates (if unconstrained).
- **Option D (Incorrect):** Chroma does not raise `FileNotFoundError`; it creates the directory/collection silently, which is why Step 1 explicitly checks `assert count() > 0`.

</details>

---
