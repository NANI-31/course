# Calculation & Tracing Test 50 — Chunking, Vector Stores & Retrieval

### 1. Question

A fixed sliding-window text splitter is configured with `chunk_size=500` characters and `chunk_overlap=100` characters. Starting chunk 0 at character index `0`, at what character index does chunk 2 (the third chunk) begin?

- [ ] **A.** `600`
- [ ] **B.** `800`
- [ ] **C.** `1000`
- [ ] **D.** `1200`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `600` corresponds to `chunk_size + chunk_overlap` rather than `2 × stride`.
- **Option B (Correct):** The stride is `stride = chunk_size - chunk_overlap = 500 - 100 = 400`. Chunk 0 starts at `0`, chunk 1 at `400`, and chunk 2 at `2 × 400 = 800`.
- **Option C (Incorrect):** `1000` corresponds to `chunk_overlap=0` (`2 × 500`).
- **Option D (Incorrect):** `1200` is the start index of chunk 3 (`3 × 400`), not chunk 2.

</details>

---

### 2. Question

Applying the 20 percent overlap guideline from the session notes, if `chunk_size` is set to `750` characters, what value should be assigned to `chunk_overlap`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `150`

#### Explanations:
- The 20 percent guideline computes `chunk_overlap = 0.20 × chunk_size`.
- `0.20 × 750 = 150` characters.

</details>

---

### 3. Question

A document is exactly `1,000` characters long and is split using a strict fixed sliding window with `chunk_size=300` and `chunk_overlap=50` (`stride = 250`). How many chunks are produced before the end of the `1,000`-character document is reached?

- [ ] **A.** `3`
- [ ] **B.** `4`
- [ ] **C.** `5`
- [ ] **D.** `6`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Three chunks (`[0, 300)`, `[250, 550)`, `[500, 800)`) only cover up to index `800`, missing the last `200` characters.
- **Option B (Correct):** With `stride = 300 - 50 = 250`: chunk 0 covers `[0, 300)`, chunk 1 covers `[250, 550)`, chunk 2 covers `[500, 800)`, and chunk 3 covers `[750, 1000)`, reaching `1,000` in exactly `4` chunks.
- **Option C (Incorrect):** Five chunks would require advancing to `[1000, 1300)` past the end of the string.
- **Option D (Incorrect):** `6` overcounts by two chunks.

</details>

---

### 4. Question

Assume `1` LLM token averages `4` characters. If `RecursiveCharacterTextSplitter` creates a chunk of length `1,200` characters, approximately how many tokens does that chunk contain? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `300`

#### Explanations:
- `RecursiveCharacterTextSplitter` counts characters, not tokens.
- Dividing character length by `4` chars/token: `1200 / 4 = 300` tokens.

</details>

---

### 5. Question

You want each chunk to contain roughly `250` tokens with `50` tokens of overlap, assuming `1` token averages `4` characters. What `(chunk_size, chunk_overlap)` character parameters should you pass to `RecursiveCharacterTextSplitter`?

- [ ] **A.** `chunk_size=62, chunk_overlap=12`
- [ ] **B.** `chunk_size=250, chunk_overlap=50`
- [ ] **C.** `chunk_size=1000, chunk_overlap=200`
- [ ] **D.** `chunk_size=1250, chunk_overlap=250`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Dividing by `4` instead of multiplying converts tokens in the wrong direction.
- **Option B (Incorrect):** Passing `250` and `50` creates `250`-character (`~62.5`-token) chunks because `RecursiveCharacterTextSplitter` measures characters, not tokens.
- **Option C (Correct):** `250 tokens × 4 chars/token = 1,000` characters, and `50 tokens × 4 chars/token = 200` characters.
- **Option D (Incorrect):** `1,250` characters equals `~312.5` tokens, not `250`.

</details>

---

### 6. Question

Compute the Euclidean (L2) norm `‖v‖` of the 2-dimensional vector `v = (6, 8)`.

- [ ] **A.** `7.0`
- [ ] **B.** `10.0`
- [ ] **C.** `14.0`
- [ ] **D.** `100.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `7.0` is the arithmetic mean `(6 + 8) / 2`, not the L2 norm.
- **Option B (Correct):** `‖v‖ = √(6² + 8²) = √(36 + 64) = √100 = 10.0`.
- **Option C (Incorrect):** `14.0` is the L1 norm (`6 + 8`), not the L2 norm.
- **Option D (Incorrect):** `100.0` is the squared norm `‖v‖²`, forgetting the square root.

</details>

---

### 7. Question

Given `vector_c = np.array([2, 3, 6])`, what exact whole number does `round(np.linalg.norm(vector_c) ** 2)` evaluate to? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `49`

#### Explanations:
- Squaring the L2 norm cancels the square root: `‖vector_c‖² = 2² + 3² + 6²`.
- `4 + 9 + 36 = 49`.

</details>

---

### 8. Question

When `v = np.array([3.0, 4.0])` is divided by its L2 norm (`v / np.linalg.norm(v)`), what unit vector is produced?

- [ ] **A.** `(0.4286, 0.5714)`
- [ ] **B.** `(0.6000, 0.8000)`
- [ ] **C.** `(0.7500, 1.0000)`
- [ ] **D.** `(0.1200, 0.1600)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(3/7, 4/7)` divides by the sum `3 + 4 = 7` instead of `√(3² + 4²) = 5`.
- **Option B (Correct):** `‖v‖ = √(9 + 16) = 5`, so `v / 5 = (3/5, 4/5) = (0.6000, 0.8000)`.
- **Option C (Incorrect):** Dividing by `4` leaves a vector with norm `1.25 ≠ 1`.
- **Option D (Incorrect):** `(3/25, 4/25)` divides by `‖v‖² = 25` instead of `‖v‖ = 5`.

</details>

---

### 9. Question

Two L2-normalized unit vectors are `u = (0.8, 0.6)` and `v = (0.6, 0.8)`. Using `IndexFlatIP` (dot product on unit vectors), what cosine similarity score is returned?

- [ ] **A.** `0.48`
- [ ] **B.** `0.80`
- [ ] **C.** `0.96`
- [ ] **D.** `1.00`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.48` includes only one product term (`0.8 × 0.6`), omitting the second term (`0.6 × 0.8`).
- **Option B (Incorrect):** `0.80` is not `u · v`.
- **Option C (Correct):** Since `‖u‖ = 1` and `‖v‖ = 1`, `cosine_similarity = u · v = (0.8 × 0.6) + (0.6 × 0.8) = 0.48 + 0.48 = 0.96`.
- **Option D (Incorrect):** `1.00` only occurs when `u` and `v` are identical unit vectors.

</details>

---

### 10. Question

In Pre-Read Section C, FAISS `IndexFlatIP` on normalized vectors returns a cosine similarity of `0.6426` for `doc3` (`"Our mobile app is available for both iOS and Android devices."`). What exact cosine distance does ChromaDB (`"hnsw:space": "cosine"`) report for `doc3`? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.3574`

#### Explanations:
- Cosine distance equals `1 - cosine_similarity`.
- `1 - 0.6426 = 0.3574`, matching Pre-Read Section B's reported distance `0.3574`.

</details>

---

### 11. Question

ChromaDB (`"hnsw:space": "cosine"`) reports a cosine distance of `0.2535` for the top-ranked chunk (`doc0`). What is the corresponding cosine similarity reported by FAISS `IndexFlatIP` on L2-normalized vectors?

- [ ] **A.** `0.2535`
- [ ] **B.** `0.5070`
- [ ] **C.** `0.7465`
- [ ] **D.** `1.2535`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.2535` is the cosine distance, not similarity.
- **Option B (Incorrect):** `0.5070` is `2 × 0.2535`.
- **Option C (Correct):** `cosine_similarity = 1 - cosine_distance = 1 - 0.2535 = 0.7465`, matching Pre-Read Section C.
- **Option D (Incorrect):** Cosine similarity of unit vectors cannot exceed `1.0`.

</details>

---

### 12. Question

Compute the exact cosine similarity between two unnormalized vectors `A = (1, 2, 2)` and `B = (4, 4, 2)` using `A · B / (‖A‖ × ‖B‖)`.

- [ ] **A.** `0.6667`
- [ ] **B.** `0.7778`
- [ ] **C.** `0.8889`
- [ ] **D.** `16.0000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `12 / 18 = 0.6667` miscomputes the dot product `A · B`.
- **Option B (Incorrect):** `14 / 18 = 0.7778` miscomputes `A · B`.
- **Option C (Correct):** `A · B = (1×4) + (2×4) + (2×2) = 4 + 8 + 4 = 16`. `‖A‖ = √(1 + 4 + 4) = 3`, and `‖B‖ = √(16 + 16 + 4) = √36 = 6`. Thus `cosine_similarity = 16 / (3 × 6) = 16 / 18 = 8 / 9 ≈ 0.8889`.
- **Option D (Incorrect):** `16.0000` is the unnormalized dot product `A · B`, forgetting to divide by `‖A‖ × ‖B‖ = 18`.

</details>

---

### 13. Question

Consider the 4-dimensional vector `v = np.array([1.0, 2.0, 2.0, 4.0])` and its L2-normalized form `u = v / np.linalg.norm(v)`. Which statements are numerically true? Select every correct statement.

- [ ] **A.** `‖v‖²` equals `25.0`
- [ ] **B.** `np.linalg.norm(v)` equals `5.0`
- [ ] **C.** `u` equals `[0.2, 0.4, 0.4, 0.8]`
- [ ] **D.** `u · u` equals `5.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1² + 2² + 2² + 4² = 1 + 4 + 4 + 16 = 25.0`.
- **Option B (Correct):** `√25.0 = 5.0`.
- **Option C (Correct):** Dividing `[1, 2, 2, 4]` by `5.0` gives `[0.2, 0.4, 0.4, 0.8]`.
- **Option D (Incorrect):** `u` is a unit vector, so `u · u = ‖u‖² = 0.04 + 0.16 + 0.16 + 0.64 = 1.0`, not `5.0`.

</details>

---

### 14. Question

In Cell 6 of the notebook, `RecursiveCharacterTextSplitter(chunk_size=120, chunk_overlap=0)` produces `24` chunks. If all `24` chunks are embedded with `all-MiniLM-L6-v2` (`384` dimensions), how many total scalar floating-point values are in the resulting `chunk_embeddings` matrix?

- [ ] **A.** `3,840`
- [ ] **B.** `9,216`
- [ ] **C.** `15,360`
- [ ] **D.** `36,864`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3,840` corresponds to `10` chunks (`10 × 384`), not `24` chunks.
- **Option B (Correct):** `chunk_embeddings` has shape `(24, 384)`, holding `24 × 384 = 9,216` scalar values.
- **Option C (Incorrect):** `15,360` is the byte count for `10` `float32` vectors (`10 × 384 × 4`).
- **Option D (Incorrect):** `36,864` is the byte count (`9,216 × 4`) for `24` `float32` vectors, not the count of float elements.

</details>

---

### 15. Question

Using `float32` (`4` bytes per scalar value), how many total bytes of raw vector data are stored in a FAISS `IndexFlatIP(384)` index containing the `24` chunks from Cell 6 (`shape = (24, 384)`)? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `36864`

#### Explanations:
- Total `float32` values = `24 × 384 = 9,216`.
- Bytes per `float32` value = `4`.
- Total bytes = `9,216 × 4 = 36,864` bytes.

</details>

---

### 16. Question

In Cell 11 of the notebook, `query_embedding.shape` is `(1, 384)` stored as `dtype=float32` (`4` bytes per scalar). How many bytes does `query_embedding` occupy in memory?

- [ ] **A.** `384` bytes
- [ ] **B.** `768` bytes
- [ ] **C.** `1,536` bytes
- [ ] **D.** `3,072` bytes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `384` is the number of floats, ignoring `4` bytes per `float32`.
- **Option B (Incorrect):** `768` corresponds to `2` bytes per value (`float16`), not `float32`.
- **Option C (Correct):** `1 × 384 × 4 = 1,536` bytes.
- **Option D (Incorrect):** `3,072` corresponds to `float64` (`8` bytes per float).

</details>

---

### 17. Question

In Pre-Read Section A, the `236`-character return-policy string is split using `RecursiveCharacterTextSplitter` with `(chunk_size=150, chunk_overlap=30)` and `(chunk_size=150, chunk_overlap=0)`. Which numerical facts about the resulting chunks are exact? Select every correct statement.

- [ ] **A.** Both splitters produce `2` chunks
- [ ] **B.** With `chunk_overlap=30`, chunk 1 has length `142` and chunk 2 has length `122`
- [ ] **C.** With `chunk_overlap=0`, chunk 1 has length `142` and chunk 2 has length `93`
- [ ] **D.** The repeated substring `"unused and in their original"` is `35` characters long

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `(150, 30)` and `(150, 0)` split the `236`-character paragraph into `2` chunks.
- **Option B (Correct):** Exact lengths are `142` and `122` (`142 + 122 - 28 = 236` after accounting for the `28`-character overlap).
- **Option C (Correct):** Without overlap, chunk 1 is `142` chars and chunk 2 is `93` chars (`142 + 1 (space separator) + 93 = 236`).
- **Option D (Incorrect):** `"unused and in their original"` has `len = 28` characters (including spaces), not `35`.

</details>

---

### 18. Question

A ChromaDB collection contains `50` policy chunks, of which `18` carry metadata `{"dept": "hr"}`. First, a query runs with `n_results=10, where={"dept": "hr"}`. Next, a second query runs with `n_results=25, where={"dept": "hr"}`. How many chunks are returned by the first and second queries respectively?

- [ ] **A.** `10` and `25`
- [ ] **B.** `10` and `18`
- [ ] **C.** `18` and `25`
- [ ] **D.** `10` and `10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Only `18` chunks satisfy `where={"dept": "hr"}`, so the second query cannot return `25`.
- **Option B (Correct):** ChromaDB returns `min(n_results, matching_count)`: `min(10, 18) = 10` on the first call, and `min(25, 18) = 18` on the second call.
- **Option C (Incorrect):** When `n_results=10` and `18` match, ChromaDB caps results at `n_results = 10`.
- **Option D (Incorrect):** The second call requests `n_results=25` and returns all `18` matching documents.

</details>

---

### 19. Question

An MMR retriever is configured on a `100`-chunk Chroma store with `search_kwargs={"k": 4, "fetch_k": 12, "lambda_mult": 0.5}`. How many initial similarity candidates are fetched from the vector store, and how many of those candidates are excluded after MMR diversity selection?

- [ ] **A.** `4` fetched, `8` excluded
- [ ] **B.** `12` fetched, `4` excluded
- [ ] **C.** `12` fetched, `8` excluded
- [ ] **D.** `100` fetched, `88` excluded

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `k=4` is the final output size, not the fetched pool size.
- **Option B (Incorrect):** `4` are *kept* (returned), leaving `12 - 4 = 8` excluded.
- **Option C (Correct):** `fetch_k=12` fetches `12` top similarity candidates; MMR selects `k=4` diverse chunks, excluding `12 - 4 = 8` candidates.
- **Option D (Incorrect):** `fetch_k=12` limits the initial candidate pool to `12`, not all `100`.

</details>

---

### 20. Question

An internal knowledge base of `40` documents splits into `8` chunks per document during the offline stage and serves `150` user queries online. Which counts are exact? Select every correct statement.

- [ ] **A.** Offline stage computes `320` chunk embeddings
- [ ] **B.** Online stage computes `150` query embeddings
- [ ] **C.** Total embeddings computed across both stages equals `470`
- [ ] **D.** Total embeddings computed equals `48,000` (`320 × 150`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `40 × 8 = 320` chunk embeddings are computed once offline.
- **Option B (Correct):** Each of the `150` online queries is embedded once (`150` embeddings).
- **Option C (Correct):** `320 + 150 = 470` total embeddings.
- **Option D (Incorrect):** Offline vectors are stored and reused, so chunk embeddings are not recomputed `150` times.

</details>

---

### 21. Question

A document of length `1,850` characters is split using a strict fixed sliding window with `chunk_size=350` and `chunk_overlap=50`. How many total chunks are produced to cover the entire `1,850`-character document? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
- The stride is `350 - 50 = 300` characters.
- Tracing each `[start, end)` interval:
  - Chunk 0: `[0, 350)`
  - Chunk 1: `[300, 650)`
  - Chunk 2: `[600, 950)`
  - Chunk 3: `[900, 1250)`
  - Chunk 4: `[1200, 1550)`
  - Chunk 5: `[1500, 1850)` (reaches `1,850` exactly)
- Total chunks = `6`.

</details>

---

### 22. Question

On a `2,426`-character string (the exact length of the CloudNote handbook), compare how many chunks a fixed sliding window produces under two settings: Setting 1 uses `chunk_size=400, chunk_overlap=80` (20 percent overlap) and Setting 2 uses `chunk_size=400, chunk_overlap=0`. What are the exact chunk counts for Setting 1 and Setting 2?

- [ ] **A.** Setting 1: `7` chunks; Setting 2: `6` chunks
- [ ] **B.** Setting 1: `8` chunks; Setting 2: `7` chunks
- [ ] **C.** Setting 1: `10` chunks; Setting 2: `10` chunks
- [ ] **D.** Setting 1: `9` chunks; Setting 2: `7` chunks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Setting 2 with `stride=400` leaves `2426 - 6×400 = 26` characters remaining after 6 chunks, requiring a 7th chunk `[2400, 2426)`.
- **Option B (Correct):**
  - Setting 1 (`stride = 400 - 80 = 320`): starts at `0, 320, 640, 960, 1280, 1600, 1920, 2240` -> `[2240, 2426)` covers the end in `8` chunks.
  - Setting 2 (`stride = 400`): starts at `0, 400, 800, 1200, 1600, 2000, 2400` -> `[2400, 2426)` covers the end in `7` chunks.
- **Option C (Incorrect):** `10` chunks is the output of `RecursiveCharacterTextSplitter` (which stops early at `\n\n` section boundaries), not a fixed sliding window.
- **Option D (Incorrect):** Setting 1 needs `8` chunks, not `9` (since `2240 + 400 = 2640 ≥ 2426`).

</details>

---

### 23. Question

A production RAG system begins by indexing `20` documents (`12` chunks each) offline. A month later, `5` brand-new documents (`10` chunks each) are added, and `2` existing documents (`12` chunks each) are edited and re-indexed. Over the quarter, `400` user queries are served online. Which statements about total embedding computations are true? Select every correct statement.

- [ ] **A.** Initial offline indexing requires `240` chunk embeddings
- [ ] **B.** Additions and re-indexing of edited documents require `74` chunk embeddings
- [ ] **C.** Total embedding model calls across the entire quarter equal `714`
- [ ] **D.** Re-indexing the `2` edited documents requires re-embedding all `20` original documents (`240` embeddings) again

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `20 × 12 = 240` initial chunk embeddings.
- **Option B (Correct):** `5 × 10 = 50` (new docs) + `2 × 12 = 24` (re-indexed edited docs) = `74` chunk embeddings.
- **Option C (Correct):** `240 + 74 + 400 = 714` total embeddings.
- **Option D (Incorrect):** Unchanged documents stay indexed; only the `2` edited documents need re-chunking and re-embedding.

</details>

---

### 24. Question

Two unnormalized document vectors are `A = (3.0, 0.0)` and `B = (1.0, 1.0)`, and the query vector is `Q = (1.0, 1.0)`. Compare the ranking returned by an **unnormalized** `faiss.IndexFlatIP` against a **unit-normalized** `faiss.IndexFlatIP` (cosine similarity). What happens?

- [ ] **A.** Both unnormalized and normalized `IndexFlatIP` rank `B` first with score `2.0`
- [ ] **B.** Unnormalized `IndexFlatIP` ranks `A` first (`3.0 > 2.0`) due to magnitude, whereas normalized `IndexFlatIP` ranks `B` first (`1.0000 > 0.7071`) because `B` has identical direction to `Q`
- [ ] **C.** Unnormalized `IndexFlatIP` ranks `B` first (`2.0 > 1.0`), whereas normalized `IndexFlatIP` ranks `A` first (`0.8944 > 0.7071`)
- [ ] **D.** Normalized `IndexFlatIP` scores both `A` and `B` at `0.7071`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unnormalized dot products are `Q · A = 3.0` and `Q · B = 2.0`, so `A` wins without normalization.
- **Option B (Correct):**
  - Unnormalized: `Q · A = (1)(3) + (1)(0) = 3.0`, `Q · B = (1)(1) + (1)(1) = 2.0` -> `A` falsely beats `B`.
  - Normalized: `cos(Q, A) = 3 / (√2 × 3) = 1/√2 ≈ 0.7071`; `cos(Q, B) = 2 / (√2 × √2) = 1.0000` -> `B` correctly beats `A`.
- **Option C (Incorrect):** This reverses both the unnormalized and normalized values.
- **Option D (Incorrect):** `Q` and `B` point in the exact same direction `(1, 1)`, so `cos(Q, B) = 1.0`, not `0.7071`.

</details>

---

### 25. Question

In Cell 13's bag-of-words keyword representation over a 3-word vocabulary, a query vector is `q = [1, 0, 1]` and three chunk vectors are `d1 = [3, 0, 0]`, `d2 = [1, 1, 1]`, and `d3 = [2, 0, 2]`. Which statements about their `cosine_similarity` scores are true? Select every correct statement.

- [ ] **A.** `cosine_similarity(q, d1)` equals `0.7071`
- [ ] **B.** `cosine_similarity(q, d2)` equals `0.8165`
- [ ] **C.** `cosine_similarity(q, d3)` equals `1.0000`
- [ ] **D.** `d1` ranks ahead of `d2` because `d1` has the largest dot product `q · d1 = 3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `q · d1 = 3`, `‖q‖ = √2`, `‖d1‖ = 3`, so `3 / (3√2) = 1/√2 ≈ 0.7071`.
- **Option B (Correct):** `q · d2 = 2`, `‖q‖ = √2`, `‖d2‖ = √3`, so `2 / √6 ≈ 0.8165`.
- **Option C (Correct):** `q · d3 = 4`, `‖q‖ = √2`, `‖d3‖ = √8 = 2√2`, so `4 / (√2 × 2√2) = 4 / 4 = 1.0000`.
- **Option D (Incorrect):** Cosine similarity divides by `‖d‖`, so `d2` (`0.8165`) outranks `d1` (`0.7071`) despite `q · d1 = 3 > q · d2 = 2`.

</details>

---
### 26. Question

In Pre-Read Sections B and C, the four documents receive cosine similarities `[0.7465, 0.7374, 0.7257, 0.6426]` in FAISS and cosine distances `[0.2535, 0.2626, 0.2743, 0.3574]` in ChromaDB. What is the exact spread (`max - min`) across these 4 scores in both FAISS and ChromaDB?

- [ ] **A.** `0.0091`
- [ ] **B.** `0.1039`
- [ ] **C.** `0.2148`
- [ ] **D.** `0.3931`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.0091` is only the gap between rank 1 and rank 2 (`0.7465 - 0.7374`).
- **Option B (Correct):** In FAISS: `0.7465 - 0.6426 = 0.1039`. In ChromaDB: `0.3574 - 0.2535 = 0.1039`. Because `distance = 1 - similarity`, the spread `max - min` is identical in both libraries.
- **Option C (Incorrect):** `0.2148` is roughly double the true spread.
- **Option D (Incorrect):** `0.3931` is `0.6426 - 0.2495` (mixing similarity and distance scales).

</details>

---

### 27. Question

When `RecursiveCharacterTextSplitter` is applied to the `761`-character CloudNote excerpt from the session notes using `(chunk_size=200, chunk_overlap=40)` versus `(chunk_size=250, chunk_overlap=50)`, the resulting chunk length lists are `[47, 194, 187, 131, 193]` and `[243, 187, 247, 77]` respectively. Which statements are numerically accurate? Select every correct statement.

- [ ] **A.** Setting `(200, 40)` produces `5` chunks with total character sum `752`
- [ ] **B.** Setting `(250, 50)` produces `4` chunks with total character sum `754`
- [ ] **C.** Both settings satisfy `chunk_overlap = 0.20 × chunk_size`
- [ ] **D.** Both settings produce the exact same number of chunks (`3`) as `(400, 60)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `47 + 194 + 187 + 131 + 193 = 752` across `5` chunks.
- **Option B (Correct):** `243 + 187 + 247 + 77 = 754` across `4` chunks.
- **Option C (Correct):** `40 / 200 = 0.20` and `50 / 250 = 0.20`.
- **Option D (Incorrect):** `(400, 60)` yields `3` chunks (`[243, 320, 193]`), whereas `(200, 40)` yields `5` and `(250, 50)` yields `4`.

</details>

---

### 28. Question

Suppose each embedding model call costs `$0.0001`. A static knowledge base splits into `2,500` chunks and handles `10,000` online user queries. How much embedding compute cost is saved by indexing the `2,500` chunks once offline and embedding only queries online, compared to a naive pipeline that re-embeds all `2,500` chunks plus the `1` query on every request?

- [ ] **A.** `$1.25` saved (`$2,501.00` vs `$2,502.25`)
- [ ] **B.** `$249.75` saved (`$1.25` vs `$251.00`)
- [ ] **C.** `$2,499.75` saved (`$1.25` vs `$2,501.00`)
- [ ] **D.** `$2,500.00` saved (`$1.00` vs `$2,501.00`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `$1.25` is the total cost of the offline + online pipeline, not the savings.
- **Option B (Incorrect):** `$251.00` miscalculates `10,000 × 2,501 × 0.0001` by a factor of `10`.
- **Option C (Correct):**
  - Offline + online pipeline: `(2,500 + 10,000) × $0.0001 = 12,500 × $0.0001 = $1.25`.
  - Naive per-query re-embedding: `10,000 × (2,500 + 1) × $0.0001 = $2,501.00`.
  - Savings: `$2,501.00 - $1.25 = $2,499.75`.
- **Option D (Incorrect):** The offline + online pipeline still pays `$0.25` for the initial `2,500` chunks plus `$1.00` for `10,000` queries (`$1.25` total).

</details>

---

### 29. Question

An LLM prompt has a strict `2,000`-character budget for its input context. The grounding instruction (`"Answer the query using only..."`) consumes `300` characters, a previous query placed in the context window takes `120` characters, and the current user query takes `80` characters. If every retrieved chunk is `375` characters long, what is the maximum whole number of chunks (`k`) that can fit simultaneously within the remaining budget? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- Non-chunk prompt overhead = `300 + 120 + 80 = 500` characters.
- Remaining character budget for chunks = `2,000 - 500 = 1,500` characters.
- Maximum whole chunks of `375` chars each = `1,500 // 375 = 4` chunks (`4 × 375 = 1,500`).

</details>

---

### 30. Question

For the query `"How much is the internet reimbursement for remote employees?"` on the CloudNote handbook, Cell 10 (FAISS with `all-MiniLM-L6-v2`) scores Chunk 3 (`Section 3 - Equipment and Expenses`) at `0.4906`, whereas Cell 13 (bag-of-words keyword search) scores Chunk 3 at `0.2747`. By how much does Chunk 3's FAISS semantic similarity exceed its keyword cosine similarity?

- [ ] **A.** `0.1584`
- [ ] **B.** `0.2159`
- [ ] **C.** `0.3311`
- [ ] **D.** `0.7653`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.1584` is `0.4906 - 0.3322` (the gap between FAISS Rank 1 and Rank 3).
- **Option B (Correct):** `0.4906 - 0.2747 = 0.2159`.
- **Option C (Incorrect):** `0.3311` is Chunk 7's keyword similarity score, not the difference for Chunk 3.
- **Option D (Incorrect):** `0.7653` is the sum `0.4906 + 0.2747`, not the difference.

</details>

---

### 31. Question

A ChromaDB collection stores `400` chunks, of which `35%` match the metadata filter `where={"region": "APAC", "active": True}`. A LangChain MMR retriever queries that filtered subset with `search_kwargs={"k": 5, "fetch_k": 16}`, and each retrieved chunk averages `380` characters. Which numbers accurately describe this retrieval funnel? Select every correct statement.

- [ ] **A.** `140` chunks pass the metadata filter
- [ ] **B.** `16` similarity candidates are fetched before MMR diversity selection
- [ ] **C.** `5` chunks are returned by the retriever, totaling approximately `1,900` characters passed to the LLM
- [ ] **D.** `260` chunks are passed into the LLM prompt

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `0.35 × 400 = 140` chunks match the metadata filter.
- **Option B (Correct):** `fetch_k=16` pulls `16` top similarity candidates from those `140` filtered chunks.
- **Option C (Correct):** `k=5` diverse chunks are returned, totaling `5 × 380 = 1,900` characters.
- **Option D (Incorrect):** `260` (`400 - 140`) is the count of non-matching chunks excluded by the filter, never sent to the LLM.

</details>

---

### 32. Question

Compare storing `50,000` chunk vectors in `faiss.IndexFlatIP(384)` (from `all-MiniLM-L6-v2`) versus `faiss.IndexFlatIP(300)` (from `en_core_web_lg`), both using `float32` (`4` bytes per element). How much more raw vector memory does the `384`-dimensional index require?

- [ ] **A.** `4,200,000` bytes
- [ ] **B.** `16,800,000` bytes (`76,800,000` vs `60,000,000` bytes)
- [ ] **C.** `33,600,000` bytes
- [ ] **D.** `60,000,000` bytes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `4,200,000` (`50,000 × 84`) counts the extra float elements, forgetting to multiply by `4` bytes per `float32`.
- **Option B (Correct):**
  - `384`-D index: `50,000 × 384 × 4 = 76,800,000` bytes.
  - `300`-D index: `50,000 × 300 × 4 = 60,000,000` bytes.
  - Difference: `50,000 × (384 - 300) × 4 = 50,000 × 84 × 4 = 16,800,000` bytes.
- **Option C (Incorrect):** `33,600,000` corresponds to `float64` (`8` bytes), not `float32` (`4` bytes).
- **Option D (Incorrect):** `60,000,000` is the total size of the `300`-D index, not the difference.

</details>

---

### 33. Question

On the `236`-character return-policy string from Pre-Read Section A, `RecursiveCharacterTextSplitter` produces `[99, 94, 74]` chunk lengths for `(chunk_size=100, chunk_overlap=20)` and `[80, 72, 72, 60]` chunk lengths for `(chunk_size=80, chunk_overlap=20)`. Which comparisons are numerically exact? Select every correct statement.

- [ ] **A.** `(100, 20)` produces `3` chunks whose lengths sum to `267` characters
- [ ] **B.** `(80, 20)` produces `4` chunks whose lengths sum to `284` characters
- [ ] **C.** Every chunk under `(80, 20)` satisfies `len(chunk) ≤ 80`
- [ ] **D.** Decreasing `chunk_size` from `100` to `80` with `chunk_overlap=20` reduced the number of chunks from `4` to `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `99 + 94 + 74 = 267` across `3` chunks.
- **Option B (Correct):** `80 + 72 + 72 + 60 = 284` across `4` chunks.
- **Option C (Correct):** `max([80, 72, 72, 60]) = 80 ≤ 80`.
- **Option D (Incorrect):** Shrinking `chunk_size` from `100` to `80` *increased* the chunk count from `3` to `4`.

</details>

---

### 34. Question

Consider the 3-D vector `v = (1, 1, √2)` and another unit vector `w = (0.5, -0.5, √2 / 2)`. After normalizing `v` to unit vector `u = v / ‖v‖`, what is the cosine distance `1 - (u · w)` between `u` and `w`?

- [ ] **A.** `0.00`
- [ ] **B.** `0.25`
- [ ] **C.** `0.50`
- [ ] **D.** `0.75`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `u` and `w` differ in the second coordinate (`+0.5` vs `-0.5`), so their distance is not `0.00`.
- **Option B (Incorrect):** `0.25` ignores the cancellation between `+0.5×0.5` and `+0.5×(-0.5)`.
- **Option C (Correct):** `‖v‖ = √(1² + 1² + (√2)²) = √4 = 2`, so `u = (0.5, 0.5, √2 / 2)`. Then `u · w = (0.5)(0.5) + (0.5)(-0.5) + (√2/2)(√2/2) = 0.25 - 0.25 + 0.5 = 0.50`. Therefore `cosine_distance = 1 - 0.50 = 0.50`.
- **Option D (Incorrect):** `0.75` miscomputes `(√2/2)² = 0.25` instead of `0.50`.

</details>

---

### 35. Question

On the full `2,426`-character CloudNote handbook, the session notes show that `(chunk_size=400, chunk_overlap=60)` yields `10` chunks, whereas shrinking `chunk_size` to `~20` yields `204` chunks. Which quantitative impacts result from switching from `10` chunks to `204` chunks (using `384`-D `float32` embeddings)? Select every correct statement.

- [ ] **A.** Vector storage and number of stored chunks increase by a factor of `20.4×`
- [ ] **B.** Every online similarity search must compare the query vector against `204` chunk vectors instead of `10` (`194` extra vector comparisons per query)
- [ ] **C.** Raw embedding memory increases from `15,360` bytes to `313,344` bytes
- [ ] **D.** The total number of dimensions per individual embedding vector increases from `384` to `7,833`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `204 / 10 = 20.4×`.
- **Option B (Correct):** `204 - 10 = 194` additional chunk vectors per query.
- **Option C (Correct):** `10 × 384 × 4 = 15,360` bytes; `204 × 384 × 4 = 313,344` bytes.
- **Option D (Incorrect):** `all-MiniLM-L6-v2` always outputs `384`-D vectors regardless of how many chunks exist.

</details>

---

### 36. Question

Trace Cells 2 and 3 of `Chunking, Vector Stores & Retrieval.ipynb`, where the `10` chunk lengths are `[379, 397, 91, 391, 81, 399, 78, 366, 389, 71]`. What is the exact total character count across the four chunks at even indices `0, 3, 5, 7` (`len(chunks[0]) + len(chunks[3]) + len(chunks[5]) + len(chunks[7])`)?

- [ ] **A.** `1,425`
- [ ] **B.** `1,535`
- [ ] **C.** `1,556`
- [ ] **D.** `2,642`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1,425` mis-adds one of the four lengths.
- **Option B (Correct):** `len(chunks[0]) = 379`, `len(chunks[3]) = 391`, `len(chunks[5]) = 399`, `len(chunks[7]) = 366`. Sum = `379 + 391 + 399 + 366 = 1,535`.
- **Option C (Incorrect):** `1,556` replaces `chunks[0]` (`379`) with `chunks[1]` (`397`) or mis-adds.
- **Option D (Incorrect):** `2,642` is the sum across all `10` chunks, not just indices `0, 3, 5, 7`.

</details>

---

### 37. Question

Trace all `RecursiveCharacterTextSplitter` chunk counts recorded in the notebook (Cells 3, 5, 6) and the session notes (`761`-char excerpt). Which exact counts are observed? Select every correct statement.

- [ ] **A.** Full handbook (`2,426` chars) with `(400, 60)` in Cell 3 prints `10`
- [ ] **B.** Full handbook (`2,426` chars) with `(400, 0)` in Cell 5 prints `10`
- [ ] **C.** Full handbook (`2,426` chars) with `(120, 0)` in Cell 6 prints `24`
- [ ] **D.** Notes excerpt (`761` chars) with `(20, 5)` prints `204`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 3 outputs `Number of chunks: 10`.
- **Option B (Correct):** Cell 5 outputs `Number of chunks (no overlap): 10`.
- **Option C (Correct):** Cell 6 outputs `Number of chunks (no overlap): 24`.
- **Option D (Incorrect):** On the `761`-char excerpt, `(20, 5)` prints `51` (whereas `204` is for the full `2,426`-char handbook).

</details>

---

### 38. Question

Examine Cell 7 of the notebook:

```python
collection.add(
    documents=chunks,
    ids=[f"chunk_{i}" for i in range(len(chunks))],
)
results = collection.query(
    query_texts=["How much is the internet reimbursement for remote employees?"],
    n_results=3,
)
```

With `len(chunks) == 10`, what are the exact values of `ids[0]`, `ids[-1]`, `len(results["documents"])`, and `len(results["documents"][0])`?

- [ ] **A.** `"chunk_1"`, `"chunk_10"`, `3`, `1`
- [ ] **B.** `"chunk_0"`, `"chunk_9"`, `1`, `3`
- [ ] **C.** `"chunk_0"`, `"chunk_9"`, `3`, `10`
- [ ] **D.** `"0"`, `"9"`, `1`, `3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `range(10)` runs `0..9`, not `1..10`, and `results["documents"]` has outer length `1` (`1` query) and inner length `3` (`n_results=3`).
- **Option B (Correct):** `ids[0]` is `"chunk_0"`, `ids[-1]` is `"chunk_9"`, `results["documents"]` has `1` outer list (for `1` query text) containing `3` retrieved chunk strings (`n_results=3`).
- **Option C (Incorrect):** `n_results=3` returns `3` documents, not `10`.
- **Option D (Incorrect):** The f-string prefixes `"chunk_"`.

</details>

---

### 39. Question

In Cell 10 of the notebook, `distances, indices = index.search(query_normalized, k=3)` prints:

```rust
Top chunk indices: [[3 0 7]]
Scores: [[0.49059582 0.3967026  0.33224264]]
```

Using the exact Cell 3 chunk lengths (`chunk 0: 379`, `chunk 3: 391`, `chunk 7: 366`), if these top-3 retrieved chunks are concatenated into the LLM prompt context (`<chunk 1> + <chunk 2> + <chunk 3>` without extra separators), how many characters do the three retrieved chunks contribute?

- [ ] **A.** `1,046` characters
- [ ] **B.** `1,136` characters
- [ ] **C.** `1,175` characters
- [ ] **D.** `2,426` characters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `1,046` miscalculates the sum by `90`.
- **Option B (Correct):** `chunks[3]` has `391` chars, `chunks[0]` has `379` chars, and `chunks[7]` has `366` chars. Total = `391 + 379 + 366 = 1,136` characters.
- **Option C (Incorrect):** `1,175` overcounts by `39`.
- **Option D (Incorrect):** `2,426` is the length of the entire unchunked handbook.

</details>

---

### 40. Question

Trace the NumPy array shapes across Cells 10, 11, and 12 of `Chunking, Vector Stores & Retrieval.ipynb`:

```python
chunk_embeddings = model.encode(chunks)
normalized = chunk_embeddings / np.linalg.norm(chunk_embeddings, axis=1, keepdims=True)
query_embedding = model.encode(["How much is the internet reimbursement for remote employees?"])
distances, indices = index.search(query_normalized, k=3)
```

Which shape assertions evaluate to `True`? Select every correct statement.

- [ ] **A.** `chunk_embeddings.shape == (10, 384)`
- [ ] **B.** `query_embedding.shape == (1, 384)`
- [ ] **C.** `query_embedding[:5].shape == (1, 384)`
- [ ] **D.** `distances.shape == (3,)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `10` chunks × `384` embedding dimensions gives `(10, 384)`.
- **Option B (Correct):** Cell 11 prints `(1, 384)` because `[query]` is a 1-element list.
- **Option C (Correct):** Cell 12 slices axis 0 (`[:5]`) on a 1-row array, returning shape `(1, 384)` (all 384 elements of row 0).
- **Option D (Incorrect):** `index.search()` returns 2D `(n_queries, k)` arrays, so `distances.shape == (1, 3)` (`[[0.49059582, 0.3967026, 0.33224264]]`).

</details>

---

### 41. Question

Trace `tokenize(s)` from Cell 13 of the notebook:

```python
STOP = {"a","the","on","in","s","of","is","to","and","for","or","an","this","that",
        "are","be","as","with","their","they"}

def tokenize(s):
    toks = re.findall(r"[a-z]+", s.lower())
    return [t for t in toks if t not in STOP]
```

What exact list length `len(tokenize(s))` is returned for `s = "CloudNote provides a one-time home office stipend of 20,000 rupees!"`?

- [ ] **A.** `7`
- [ ] **B.** `8`
- [ ] **C.** `10`
- [ ] **D.** `12`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `"one-time"` splits on the hyphen into two alphabetic tokens `'one'` and `'time'`, giving `8` tokens, not `7`.
- **Option B (Correct):** `re.findall(r"[a-z]+", s.lower())` extracts `['cloudnote', 'provides', 'a', 'one', 'time', 'home', 'office', 'stipend', 'of', 'rupees']` (10 tokens; digits `20,000` are skipped). Removing `'a'` and `'of'` (`in STOP`) leaves `['cloudnote', 'provides', 'one', 'time', 'home', 'office', 'stipend', 'rupees']` -> length `8`.
- **Option C (Incorrect):** `10` is the count *before* removing `'a'` and `'of'` in `STOP`.
- **Option D (Incorrect):** `12` includes digits `'20'` and `'000'`, which `[a-z]+` does not match.

</details>

---

### 42. Question

Execute Cell 13's `tokenize`, `vocab`, `vectorize`, and `cosine_similarity` functions on the following 2-chunk mini corpus and query:

```python
mini_chunks = [
    "Remote employees get a home office stipend.",
    "Home office internet reimbursement is capped."
]
query = "home office stipend"
```

Which traced values are exact? Select every correct statement.

- [ ] **A.** `len(vocab)` equals `9` (`['capped', 'employees', 'get', 'home', 'internet', 'office', 'reimbursement', 'remote', 'stipend']`)
- [ ] **B.** `vectorize(query)` has `3` ones (`norm = √3`)
- [ ] **C.** `round(cosine_similarity(vectorize(query), vectorize(mini_chunks[0])), 4)` equals `0.7071`
- [ ] **D.** `round(cosine_similarity(vectorize(query), vectorize(mini_chunks[1])), 4)` equals `0.6667`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Removing `'a'` and `'is'` (`in STOP`) leaves 9 sorted unique alphabetic words across the two chunks.
- **Option B (Correct):** `'home'`, `'office'`, and `'stipend'` are each in `vocab` once -> `3` ones, `‖qvec‖ = √3`.
- **Option C (Correct):** `mini_chunks[0]` has `6` non-stop words (`‖c0‖ = √6`) and shares all `3` query words (`dot = 3`). `3 / (√3 × √6) = 3 / √18 = 1 / √2 ≈ 0.7071`.
- **Option D (Incorrect):** `mini_chunks[1]` has `5` non-stop words (`‖c1‖ = √5`) and shares `2` query words (`'home'`, `'office'`), giving `2 / (√3 × √5) = 2 / √15 ≈ 0.5164`, not `0.6667`.

</details>

---

### 43. Question

Look at the exact Cell 13 output from `Chunking, Vector Stores & Retrieval.ipynb`:

```rust
7 0.3311 Section 5 - Performance Review for Remote Staff. Remote empl
0 0.2849 CloudNote Employee Handbook: Remote Work Policy  Section 1 -
3 0.2747 Section 3 - Equipment and Expenses. CloudNote provides a one
5 0.2425 Section 4 - Working Hours and Availability. Remote employees
8 0.2041 Section 6 - Revoking Remote Status. CloudNote reserves the r
```

What is the score difference (`rank 1 score - rank 5 score`) across the printed top-5 keyword results?

- [ ] **A.** `0.0462`
- [ ] **B.** `0.0564`
- [ ] **C.** `0.1270`
- [ ] **D.** `0.5352`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `0.0462` is `0.3311 - 0.2849` (rank 1 minus rank 2).
- **Option B (Incorrect):** `0.0564` is `0.3311 - 0.2747` (rank 1 minus rank 3).
- **Option C (Correct):** Rank 1 (`chunk 7`) scored `0.3311`, and Rank 5 (`chunk 8`) scored `0.2041`. Difference = `0.3311 - 0.2041 = 0.1270`.
- **Option D (Incorrect):** `0.5352` is the sum `0.3311 + 0.2041`.

</details>

---

### 44. Question

In Cell 13 of the notebook, suppose someone queries `q = "a the in on for"` (every single word belongs to `STOP`). Tracing `tokenize(q)`, `vectorize(q)`, and `cosine_similarity(qvec, cv)` across all `10` chunks, what is produced in `scores`?

- [ ] **A.** Every chunk receives `(i, 1.0)`
- [ ] **B.** `tokenize(q)` returns `[]`, `np.linalg.norm(qvec)` is `0.0`, and every chunk receives `(i, 0.0)`
- [ ] **C.** `cosine_similarity` raises `ZeroDivisionError`
- [ ] **D.** `vectorize(q)` raises `ValueError: empty list`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Zero shared words yields `0.0`, not `1.0`.
- **Option B (Correct):** All 5 words are in `STOP`, so `tokenize(q)` returns `[]`. `vectorize(q)` returns an array of `0.0`s (`norm == 0`), triggering `if np.linalg.norm(u) == 0 ...: return 0.0` for all `10` chunks.
- **Option C (Incorrect):** Cell 13 explicitly includes the zero-norm guard returning `0.0` before dividing.
- **Option D (Incorrect):** `[].count(w)` simply returns `0` for every word `w` in `vocab`.

</details>

---

### 45. Question

Trace Cell 14 of `Chunking, Vector Stores & Retrieval.ipynb`:

```python
retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3, "fetch_k": 8, "lambda_mult": 0.5},
)
relevant_chunks = retriever.invoke("How much is the internet reimbursement for remote employees?")
```

```rust
Result 1:
Section 3 - Equipment and Expenses. CloudNote provides a one-time home office stipend...
Result 2:
Section 5 - Performance Review for Remote Staff. Remote employees are evaluated...
Result 3:
of serious policy violations, which may result in immediate revocation.
```

Which statements accurately trace Cell 14's execution against Cell 3's `chunks`? Select every correct statement.

- [ ] **A.** `len(relevant_chunks)` equals `3` (`k=3`) selected out of an initial `8`-chunk candidate pool (`fetch_k=8`)
- [ ] **B.** `Result 1` corresponds to `chunks[3]` (Section 3, length `391`)
- [ ] **C.** `Result 3` corresponds to `chunks[9]` (the final trailing chunk of length `71`)
- [ ] **D.** `Result 2` was selected solely because Section 5 had a higher cosine similarity to `"internet reimbursement"` than Section 1 (`chunks[0]`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `fetch_k=8` pulls 8 top similarity candidates and MMR returns `k=3` diverse `Document`s.
- **Option B (Correct):** Comparing the text prefix with Cell 3/Cell 7 confirms `Result 1` is `chunks[3]` (Section 3, 391 chars).
- **Option C (Correct):** `len("of serious policy violations, which may result in immediate revocation.") == 71`, matching Cell 3's `--- chunk 9 (length 71) ---`.
- **Option D (Incorrect):** In FAISS (Cell 10), `chunks[0]` (Section 1, `0.3967`) actually had higher similarity to the query than `chunks[7]` (Section 5, `0.3322`), so MMR promoted Section 5 for diversity relative to Section 3.

</details>

---

### 46. Question

Trace the Pre-Read's Section B and Section C loops:

```python
# Section B (ChromaDB)
for doc, dist in zip(results["documents"][0], results["distances"][0]):
    print(f"  {round(dist,4)}: {doc}")

# Section C (FAISS)
for sim, idx in zip(similarities[0], indices[0]):
    print(f"  {round(float(sim),4)}: {documents[idx]}")
```

How many lines does each loop print (`len(documents) = 4`, `n_results = 4`, `k = 4`), and what exact `(sim, dist)` pair corresponds to `documents[2]` (`"Shipping costs for returns..."`)?

- [ ] **A.** `3` lines each; `sim = 0.7374, dist = 0.2626`
- [ ] **B.** `4` lines each; `sim = 0.7257, dist = 0.2743`
- [ ] **C.** `4` lines each; `sim = 0.6426, dist = 0.3574`
- [ ] **D.** `1` line each; `sim = 0.7465, dist = 0.2535`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both `n_results=4` and `k=4` iterate `4` times, and `0.7374 / 0.2626` belongs to `documents[1]` (Exchanges).
- **Option B (Correct):** Each loop prints `4` lines. On the third ranked item (`documents[2]`, shipping costs), FAISS prints `0.7257` and ChromaDB prints `0.2743` (`1 - 0.7257 = 0.2743`).
- **Option C (Incorrect):** `0.6426 / 0.3574` belongs to `documents[3]` (mobile app).
- **Option D (Incorrect):** `[0]` selects the single query's `4`-element list, so `zip()` runs `4` iterations, not `1`.

</details>

---

### 47. Question

Trace Pre-Read Section E:

```python
collection.add(
    documents=documents,  # 2 documents
    metadatas=[{"tier": "standard"}, {"tier": "premium"}],
    ids=["doc0", "doc1"],
)
results = collection.query(
    query_texts=["how do I get my money back?"],
    n_results=2,
    where={"tier": "premium"},
)
```

What are `len(results["documents"])` and `len(results["documents"][0])` after `collection.query()` returns?

- [ ] **A.** `2` and `2`
- [ ] **B.** `1` and `2`
- [ ] **C.** `1` and `1`
- [ ] **D.** `0` and `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `query_texts` has length `1`, so `len(results["documents"])` is `1`, and only `1` document has `"tier": "premium"`.
- **Option B (Incorrect):** Even though `n_results=2` was requested, only `1` document matches `where={"tier": "premium"}`.
- **Option C (Correct):** Outer list length is `1` (one query), and inner list length is `1` (`len(results["documents"][0]) == 1`, as printed: `(returned 1 of 2 total documents, despite asking for n_results=2)`).
- **Option D (Incorrect):** `doc1` matches `"tier": "premium"`, so it is returned.

</details>

---

### 48. Question

Trace the NumPy normalization snippet from the session notes:

```python
vector_a = np.array([2, 3])
vector_b = np.array([1, 2, 3])
a_sq = np.linalg.norm(vector_a) ** 2
b_sq = np.linalg.norm(vector_b) ** 2
unit_vector = vector_a / np.linalg.norm(vector_a)
```

Which statements match the computed values (up to floating-point rounding)? Select every correct statement.

- [ ] **A.** `round(a_sq)` equals `13`
- [ ] **B.** `round(b_sq)` equals `14`
- [ ] **C.** `round(np.linalg.norm(unit_vector), 6)` equals `1.0`
- [ ] **D.** `round(float(np.dot(unit_vector, unit_vector)), 6)` equals `13.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `2² + 3² = 4 + 9 = 13`.
- **Option B (Correct):** `1² + 2² + 3² = 1 + 4 + 9 = 14`.
- **Option C (Correct):** `unit_vector` has unit length (`1.0`).
- **Option D (Incorrect):** `unit_vector · unit_vector = ‖unit_vector‖² = 1.0`, not `13.0`.

</details>

---

### 49. Question

Trace the string-splitting snippet on the `761`-character CloudNote excerpt in the session notes:

```python
lines = text.split("\n")
paragraphs = text.split("\n\n")
first_400 = text[:400]
print(len(lines), len(paragraphs))
print(first_400[-20:])
```

Which tuple of `(len(lines), len(paragraphs), len(first_400), len(first_400[-20:]))` is printed/evaluated?

- [ ] **A.** `(6, 19, 400, 20)`
- [ ] **B.** `(19, 6, 400, 20)`
- [ ] **C.** `(19, 6, 761, 20)`
- [ ] **D.** `(10, 3, 400, 380)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** This swaps `len(lines)` (`19`) and `len(paragraphs)` (`6`).
- **Option B (Correct):** As shown in the Notes output (`# 19 6`), `len(lines) == 19`, `len(paragraphs) == 6`, `text[:400]` has length `400` (since `len(text) = 761 ≥ 400`), and slicing the last 20 characters `first_400[-20:]` has length `20`.
- **Option C (Incorrect):** `text[:400]` takes the first `400` characters, not all `761`.
- **Option D (Incorrect):** `10` and `3` do not match `len(lines)` or `len(paragraphs)`.

</details>

---

### 50. Question

Trace the completed `retrieve(query, top_k=3)` function from Cell 15 of the notebook:

```python
def retrieve(query, top_k=3):
    qvec = vectorize(query)
    scores = [(i, round(cosine_similarity(qvec, chunk_vectors[i]), 4)) for i in range(len(chunks))]
    scores.sort(key=lambda x: -x[1])
    return scores[:top_k]

for i, s in retrieve("What happens if my performance declines while working remotely?"):
    print(i, s, chunks[i][:70].replace(chr(10), " "))
```

Which statements accurately describe the traced execution when `len(chunks) == 10`? Select every correct statement.

- [ ] **A.** Inside `retrieve`, `scores` initially holds `10` `(int, float)` tuples before slicing `scores[:3]`
- [ ] **B.** `scores.sort(key=lambda x: -x[1])` sorts the `10` tuples in descending order of cosine similarity
- [ ] **C.** `retrieve(...)` returns a list of `3` tuples, so the `for i, s in ...` loop executes `3` iterations
- [ ] **D.** Each printed line displays at most `70` characters from `chunks[i]` with newlines preserved as vertical line breaks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The list comprehension iterates `for i in range(10)`, producing `10` `(i, rounded_score)` tuples before returning `scores[:top_k]`.
- **Option B (Correct):** Sorting by `-x[1]` places the highest similarity tuples at the front.
- **Option C (Correct):** With default `top_k=3`, `scores[:3]` has `3` elements, running `3` loop iterations.
- **Option D (Incorrect):** `.replace(chr(10), " ")` replaces newline characters (`'\n'`) with spaces, keeping each printed result on a single horizontal line.

</details>

---
