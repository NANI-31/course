# Mock Test 125 — Chunking, Vector Stores & Retrieval

### 1. Question

Why does converting an entire multi-paragraph document or policy manual into a single embedding vector typically perform poorly for question answering?

- [ ] **A.** Embedding models automatically truncate any input longer than 10 characters to zero vectors
- [ ] **B.** A single vector compresses multiple distinct situations, sections, or topics together, diluting specific details needed to match a targeted query
- [ ] **C.** Vector databases reject documents unless they are split into at least 100 separate files on disk
- [ ] **D.** Large language models can only read numerical vectors and cannot process raw text strings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Embedding models do not truncate inputs to 10-character zero vectors; the issue is semantic dilution when one vector represents too many topics.
- **Option B (Correct):** As explained in the Notes and Pre-Read, a single embedding cannot capture distinct paragraphs or situations clearly—just like handing someone an entire policy manual to answer one specific question forces everything to blend into one representation.
- **Option C (Incorrect):** Vector databases do not enforce a 100-file minimum on disk; chunking is done to preserve fine-grained semantic meaning per passage.
- **Option D (Incorrect):** LLMs generate answers from the retrieved original chunk text, not from numerical embedding vectors.

</details>

---

### 2. Question

In the three-step fix for single-embedding context loss described in the session notes, what is the correct sequence of operations before online querying begins?

- [ ] **A.** Generate an LLM summary -> tokenize stop words -> train a random forest classifier
- [ ] **B.** Embed the whole document -> query the LLM -> split the LLM response into chunks
- [ ] **C.** Split the document into small chunks -> create an embedding for each chunk -> store those embeddings in a vector database
- [ ] **D.** Normalize raw characters -> delete metadata -> save chunks only in RAM without indexing

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Stop-word tokenization and random forest classifiers belong to classical text processing/ML, not the chunk-and-embed vector indexing workflow.
- **Option B (Incorrect):** Chunking and embedding happen before querying, not after an LLM generates a response.
- **Option C (Correct):** The Notes explicitly state the three-step fix: (1) split the document into small chunks, (2) create an embedding for each chunk, and (3) store those embeddings in a vector database for later search.
- **Option D (Incorrect):** Characters are not normalized directly, metadata is preserved to track context/origin, and indexing is specifically performed for retrieval.

</details>

---

### 3. Question

Which of the following statements accurately describe the role of `chunk_overlap` when splitting documents? Select every correct statement.

- [ ] **A.** Overlap repeats characters from the end of one chunk at the start of the next chunk to maintain continuity across boundaries
- [ ] **B.** Without overlap, a sentence cut in half or referencing an entity from the previous sentence can lose critical context in the next chunk
- [ ] **C.** Setting `chunk_overlap` equal to `chunk_size` guarantees zero duplicate tokens across chunks
- [ ] **D.** A common rule of thumb is setting overlap to roughly 20 percent of the chunk size

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `chunk_overlap` repeats trailing characters of chunk i at the beginning of chunk i+1 so context carries across the split.
- **Option B (Correct):** The Notes illustrate this with a king and enemy example (and the Pre-Read with a cut sentence): without overlap, the second chunk may lose who or what is being referenced.
- **Option C (Incorrect):** Overlap intentionally duplicates text between consecutive chunks rather than guaranteeing zero duplicates, and overlap must be smaller than `chunk_size` to advance through the text.
- **Option D (Correct):** The Notes explicitly mention ~20 percent of the chunk size (e.g., 80 characters for `chunk_size=400`) as a common guideline.

</details>

---

### 4. Question

In what order does `RecursiveCharacterTextSplitter` attempt to find split boundaries before resorting to a hard cut?

- [ ] **A.** Hard character cut -> words -> sentences -> paragraph breaks
- [ ] **B.** Sentences -> hard character cut -> paragraph breaks -> words
- [ ] **C.** Paragraph breaks -> sentences -> words -> hard character cut
- [ ] **D.** Words -> paragraph breaks -> stop words -> sentence length

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** This reverses the recursive hierarchy; hard character cuts are the last resort, not the first choice.
- **Option B (Incorrect):** `RecursiveCharacterTextSplitter` tries larger structural separators before smaller ones.
- **Option C (Correct):** As stated in the Pre-Read, it tries paragraph breaks first, then sentences, then words, and only falls back to a hard character cut as a last resort—which is why it is called "recursive."
- **Option D (Incorrect):** Stop words are used in keyword-based text processing, not as split separators in `RecursiveCharacterTextSplitter`.

</details>

---

### 5. Question

What unit does `RecursiveCharacterTextSplitter` measure when you pass `chunk_size=400` and `chunk_overlap=60`?

- [ ] **A.** Subword LLM tokens from a BPE tokenizer
- [ ] **B.** Whole English words separated by whitespace
- [ ] **C.** Individual characters
- [ ] **D.** Embedding vector dimensions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The Notes specifically warn: "these sizes count characters, not tokens, because this is a character text splitter."
- **Option B (Incorrect):** It counts characters (`len(chunk)`), not word counts.
- **Option C (Correct):** Both `chunk_size` and `chunk_overlap` in `RecursiveCharacterTextSplitter` are measured in characters.
- **Option D (Incorrect):** Vector dimensions (such as 384 in `all-MiniLM-L6-v2`) are properties of the embedding model, not the text splitter.

</details>

---

### 6. Question

A developer sets `chunk_size=20` with the intention of getting hyper-precise retrieval matches. What major failure mode does the Pre-Read warn this creates?

- [ ] **A.** ChromaDB raises a dimension mismatch error because 20 characters cannot form a 384-D vector
- [ ] **B.** Tiny chunks strip away surrounding context, leaving isolated fragments like "within 30 days" that are nearly useless on their own
- [ ] **C.** `RecursiveCharacterTextSplitter` refuses to run unless `chunk_size` is at least 100
- [ ] **D.** Embedding computation becomes faster, so cosine similarity automatically turns negative

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Embedding models map variable-length text into fixed-dimension vectors (e.g., 384-D) regardless of whether the text is 20 or 200 characters.
- **Option B (Correct):** The Pre-Read highlights this exact common trap: a 20-character chunk such as "within 30 days" lacks any mention of what happens within 30 days, making it unhelpful once retrieved.
- **Option C (Incorrect):** `RecursiveCharacterTextSplitter` happily runs with `chunk_size=20` (as demonstrated in the Notes, producing 204 chunks on the full handbook and 51 on the excerpt).
- **Option D (Incorrect):** Shortening chunks increases the total number of chunks/embeddings and does not make cosine similarity negative.

</details>

---

### 7. Question

Following the guideline in the session notes, if you configure `RecursiveCharacterTextSplitter` with `chunk_size=400`, what `chunk_overlap` matches the common 20 percent guideline?

- [ ] **A.** 20 characters
- [ ] **B.** 40 characters
- [ ] **C.** 80 characters
- [ ] **D.** 160 characters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 20 is 5 percent of 400, not 20 percent.
- **Option B (Incorrect):** 40 is 10 percent of 400.
- **Option C (Correct):** The Notes explicitly state: "A common guideline is an overlap of about 20 percent of the chunk size, which is 80 characters for a chunk size of 400."
- **Option D (Incorrect):** 160 is 40 percent of 400.

</details>

---

### 8. Question

Which statements about `chunk_size`, `chunk_overlap`, and chunk counts are true? Select every correct statement.

- [ ] **A.** Developers choose `chunk_size` and `chunk_overlap`, not the exact number of output chunks directly
- [ ] **B.** `chunk_size` and `chunk_overlap` function as hyperparameters set by the developer, similar to the number of trees in a random forest
- [ ] **C.** Every chunk emitted by `RecursiveCharacterTextSplitter` is guaranteed to have the exact same character length equal to `chunk_size`
- [ ] **D.** The splitter stops automatically when it reaches the end of the document, often leaving a shorter trailing chunk

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** As stated in the Notes, you never set the number of chunks directly; the splitter determines the count from `chunk_size`, `chunk_overlap`, and the document's structure.
- **Option B (Correct):** The Notes explicitly compare `chunk_size` and `chunk_overlap` as hyperparameters to the number of trees in a random forest.
- **Option C (Incorrect):** Chunk lengths vary (e.g., 379, 397, and 91 on the CloudNote handbook) because the splitter respects section/paragraph boundaries and leaves remaining text as a shorter chunk.
- **Option D (Correct):** When a section or the document ends, whatever text remains becomes its own shorter chunk (such as chunk 2 of length 91 or chunk 9 of length 71).

</details>

---

### 9. Question

How should a developer decide between smaller and larger chunks when building a retrieval system?

- [ ] **A.** Smaller chunks are always better for every document type, including novels and news stories
- [ ] **B.** Larger chunks always yield higher precision because they dilute irrelevant details
- [ ] **C.** Optimal chunk size depends on the document structure and application objective—smaller chunks keep context sharp for structured documents like resumes, whereas larger chunks better preserve broader narrative context in stories
- [ ] **D.** Chunk size only matters for FAISS and is ignored by ChromaDB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Both the Notes and `video_summary.md` stress that no single method or size fits every document type.
- **Option B (Incorrect):** Larger chunks retain broader context but dilute specific details, lowering precision.
- **Option C (Correct):** The Notes explain that smaller chunks are sharper and suit structured documents like resumes, while larger chunks suit stories/narratives at the cost of diluted context—requiring experimentation per application.
- **Option D (Incorrect):** Chunking happens before indexing in either ChromaDB or FAISS and affects retrieval quality in both.

</details>

---

### 10. Question

What specific downside occurs when splitting a document purely by fixed character slices (such as `text[:400]`) instead of using `RecursiveCharacterTextSplitter`?

- [ ] **A.** It cannot split strings shorter than 1,000 characters
- [ ] **B.** It can slice abruptly in the middle of a word, such as ending on `"approval p"`
- [ ] **C.** It automatically removes all newline characters and stop words
- [ ] **D.** It forces every paragraph to be stored in a separate SQL database

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python slicing like `text[:400]` works on strings of any length without error.
- **Option B (Correct):** The Notes demonstrate `first_400 = text[:400]` and show `first_400[-20:]` ends mid-word (`"approval p"`), illustrating how naive fixed-size slicing breaks words abruptly.
- **Option C (Incorrect):** Character slicing preserves characters verbatim and does not remove newlines or stop words.
- **Option D (Incorrect):** Slicing operates purely on the Python string in memory.

</details>

---

### 11. Question

In the three-stage RAG architecture presented in the session notes, which stage converts internal documents into vectors and stores them in the vector database ahead of user traffic?

- [ ] **A.** Online retrieval stage
- [ ] **B.** Generation stage
- [ ] **C.** Offline pipeline stage
- [ ] **D.** Maximal marginal relevance stage

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The online retrieval stage runs when a user query arrives to embed the query and compare it against stored chunk vectors.
- **Option B (Incorrect):** The generation stage passes the query and retrieved chunk text to the LLM.
- **Option C (Correct):** The offline pipeline prepares static/slowly changing internal documents ahead of time by chunking, embedding, and storing them once for reuse across many queries.
- **Option D (Incorrect):** MMR is a retrieval-time diversity filter, not the offline indexing stage.

</details>

---

### 12. Question

When the offline pipeline indexes chunks into a vector database like ChromaDB, which three components are stored for each chunk? Select every correct component.

- [ ] **A.** The numerical embedding vector representing the chunk
- [ ] **B.** Metadata such as document ID, chunk ID, and creation date
- [ ] **C.** The original chunk text verbatim
- [ ] **D.** A pre-generated LLM answer for every possible user question

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Each chunk is stored with its numerical embedding vector so similarity search can compare it with incoming query vectors.
- **Option B (Correct):** Metadata (e.g., document ID, chunk ID, creation date) is stored alongside the embedding to track origin and support filtering.
- **Option C (Correct):** The original chunk text must be stored verbatim because the LLM needs the readable text—not the vector—at generation time.
- **Option D (Incorrect):** Answers are generated dynamically at query time by the LLM from retrieved chunks, not pre-generated for every possible question offline.

</details>

---

### 13. Question

Which statement accurately contrasts a chunk with its embedding vector?

- [ ] **A.** A chunk is human-readable text kept unchanged in storage, whereas its embedding is a fixed-length numerical vector (e.g., 384 numbers) whose individual entries are not human-interpretable
- [ ] **B.** A chunk is stored as a 384-dimensional float array, whereas its embedding is stored as a markdown string
- [ ] **C.** A chunk and its embedding are identical Python objects returned by `split_text()`
- [ ] **D.** An embedding replaces the chunk text completely so the text can be discarded before prompting the LLM

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes emphasize that a chunk like Section 2 remains unchanged text while its embedding is a 384-dimensional numerical vector whose individual numbers mean nothing to a human reader.
- **Option B (Incorrect):** This swaps the definitions of chunk text and embedding vector.
- **Option C (Incorrect):** `split_text()` returns a list of text strings (`chunks`), not embedding vectors.
- **Option D (Incorrect):** Discarding chunk text would make generation impossible because the LLM receives the chunk text, not the vector.

</details>

---

### 14. Question

During the generation stage of a RAG pipeline, what is passed into the LLM prompt?

- [ ] **A.** Only the 384-dimensional query embedding vector
- [ ] **B.** The user's query combined with the retrieved chunk texts and an instruction to answer solely from the provided context
- [ ] **C.** The entire unchunked internal document corpus plus all chunk embeddings
- [ ] **D.** Only the cosine similarity scores of the top-k chunks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The Notes explicitly warn: "you send the chunk text to the LLM, not the embeddings."
- **Option B (Correct):** The prompt combines an instruction ("Answer the query using only the information provided below. Do not create your own answer."), the user's query, and the retrieved chunk texts (`<chunk 1> + <chunk 2> + ...`).
- **Option C (Incorrect):** Sending the entire unchunked corpus defeats the purpose of chunking and retrieval and wastes context window capacity.
- **Option D (Incorrect):** Similarity scores alone contain none of the factual content needed to answer the query.

</details>

---

### 15. Question

Which statements reflect practical design rules for multi-document vector stores according to the session notes? Select every correct statement.

- [ ] **A.** Each document is chunked and embedded separately, and similarity is computed per chunk
- [ ] **B.** A single query's retrieved top-k results can combine chunks originating from different documents (e.g., chunk 1 of document 1 and chunk 3 of document 10)
- [ ] **C.** Chunks require descriptive human-written titles rather than simple unique IDs
- [ ] **D.** Different source types, such as text explanations and image descriptions, can coexist as documents in the same vector store

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Each document is split into chunks and embedded individually, with chunk-level similarity search across the collection.
- **Option B (Correct):** The Notes' FAQ table explicitly confirms that retrieved chunks can come from different documents and are passed together to the LLM.
- **Option C (Incorrect):** The Notes explicitly state: "Chunks have no meaningful names, and each one only needs a unique ID."
- **Option D (Correct):** Mixed sources such as text explanations and image explanations can each be stored as documents/chunks in the vector store.

</details>

---

### 16. Question

In ChromaDB, what is a "collection" analogous to in a relational SQL database?

- [ ] **A.** A single floating-point coordinate inside an embedding vector
- [ ] **B.** A table that holds multiple rows of chunks, where each row contains text, metadata, ID, and embedding
- [ ] **C.** A stop-word list used to strip common prepositions before tokenization
- [ ] **D.** An LLM context window limit

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Coordinates are scalar elements of a vector, not a collection.
- **Option B (Correct):** The Notes compare a ChromaDB collection directly to a table in a relational database, where creating a collection resembles creating a table and adding chunks resembles inserting rows.
- **Option C (Incorrect):** Stop-word lists belong to keyword search, not ChromaDB collections.
- **Option D (Incorrect):** Context window limits belong to the generative LLM, not ChromaDB's collection abstraction.

</details>

---

### 17. Question

What happens if you index a ChromaDB collection using Embedding Model X, and then query that collection using vectors produced by a different Embedding Model Y?

- [ ] **A.** ChromaDB automatically translates Model Y's vectors into Model X's vector space
- [ ] **B.** The resulting distances are meaningless because vectors from two different embedding models live in incompatible spaces
- [ ] **C.** Cosine similarity still ranks chunks accurately as long as both models use English text
- [ ] **D.** ChromaDB switches to keyword search automatically without raising any issue

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** ChromaDB does not translate between distinct embedding spaces; the collection's embedding function is fixed at creation time.
- **Option B (Correct):** The Pre-Read warns as a common trap that querying with a different embedding function produces incomparable vectors whose distances are meaningless, not merely slightly off.
- **Option C (Incorrect):** Even on the same English language, different embedding models assign unrelated coordinate axes and semantic geometries.
- **Option D (Incorrect):** ChromaDB does not fall back to keyword search when embedding functions mismatch.

</details>

---

### 18. Question

Which statements accurately describe FAISS as covered in the Pre-Read, Notes, and video summary? Select every correct statement.

- [ ] **A.** FAISS was created by Meta and operates as a pure vector-similarity search index
- [ ] **B.** FAISS automatically stores original document text and supports native SQL-like `where` metadata filtering
- [ ] **C.** FAISS requires you to compute and supply the embedding vectors yourself before calling `index.add()`
- [ ] **D.** By default in this workflow, FAISS acts as an in-memory search index rather than a persistent database

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, C, D**

#### Explanations:
- **Option A (Correct):** Both the Notes and `video_summary.md` note that FAISS (Facebook AI Similarity Search) was built by Meta for high-speed similarity search.
- **Option B (Incorrect):** FAISS has no built-in concept of document text or metadata filtering; you must track vector-to-document mappings and filter manually.
- **Option C (Correct):** Unlike ChromaDB, FAISS does not run an embedding model for you—you compute embeddings (e.g., with `SentenceTransformer` or `spaCy`) and pass the array to `index.add()`.
- **Option D (Correct):** The Notes contrast ChromaDB (which can be persisted) with FAISS (an in-memory search index, not a persistent database out of the box).

</details>

---

### 19. Question

Why does running `pip install faiss` fail with a "no distribution found" error, and what package name should be installed instead for CPU environments?

- [ ] **A.** The package name differs from the import name; install `faiss-cpu` instead, then `import faiss`
- [ ] **B.** FAISS is built into Python's standard library and requires no installation
- [ ] **C.** You must install `chromadb-faiss` and import it as `chroma_index`
- [ ] **D.** You must install `faiss-meta-rag` because `faiss` is deprecated in Python 3

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explicitly point out that FAISS's PyPI package name differs from its module name: use `pip install faiss-cpu` and then `import faiss` in Python.
- **Option B (Incorrect):** FAISS is an external library by Meta, not part of Python's standard library.
- **Option C (Incorrect):** `chromadb-faiss` is not a real package used here.
- **Option D (Incorrect):** `faiss-meta-rag` is not the package name; `faiss-cpu` is used in both the Notes and the notebook.

</details>

---

### 20. Question

What defines a "unit vector" after normalizing an embedding vector `v` by `v / ‖v‖`?

- [ ] **A.** Every element of the vector becomes equal to 1
- [ ] **B.** The sum of its elements equals 0
- [ ] **C.** Its Euclidean (L2) norm equals 1
- [ ] **D.** Its dimensionality shrinks from 384 to 1

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Dividing `(2, 3)` by `√13` yields `(2/√13, 3/√13)`, where individual elements are less than 1.
- **Option B (Incorrect):** Unit normalization scales length (L2 norm) to 1; it does not mean-center elements to sum to 0.
- **Option C (Correct):** As shown in the Notes (`round(np.linalg.norm(unit_vector), 6) -> 1.0`), dividing a non-zero vector by its L2 norm produces a unit vector with norm equal to 1.
- **Option D (Incorrect):** Normalization preserves the vector's dimensionality (e.g., 384 stays 384).

</details>

---

### 21. Question

Why does normalizing both chunk embeddings and query embeddings to unit length make cosine similarity search faster in `faiss.IndexFlatIP`?

- [ ] **A.** Normalization removes all negative numbers so subtraction can be used instead of multiplication
- [ ] **B.** Because `‖A‖ = 1` and `‖B‖ = 1`, the cosine similarity formula `A · B / (‖A‖ × ‖B‖)` simplifies to the plain dot product `A · B`
- [ ] **C.** Normalization compresses 384 dimensions down to 2 dimensions
- [ ] **D.** `IndexFlatIP` automatically skips comparing vectors whose norm is 1

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Negative coordinate values remain negative after dividing by a positive norm.
- **Option B (Correct):** When both vectors have norm 1, the denominator `‖A‖ × ‖B‖ = 1 × 1 = 1` disappears, so cosine similarity equals the inner (dot) product `A · B`, which `IndexFlatIP` computes directly.
- **Option C (Incorrect):** Vector dimensionality is unchanged by normalization.
- **Option D (Incorrect):** `IndexFlatIP` computes the inner product against all indexed unit vectors to rank them.

</details>

---

### 22. Question

What happens if you build a FAISS `IndexFlatIP` index and forget to L2-normalize the vectors beforehand?

- [ ] **A.** FAISS raises a `ValueError` during `index.add()` rejecting unnormalized vectors
- [ ] **B.** `IndexFlatIP` computes raw inner products, which are magnitude-sensitive, allowing a longer or larger-magnitude vector to outrank a semantically closer vector
- [ ] **C.** `IndexFlatIP` automatically converts inner product into cosine distance `1 - cos(θ)`
- [ ] **D.** Every similarity score returned by `index.search()` becomes exactly `0.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `IndexFlatIP` accepts any `float32` vectors of the matching dimension without checking whether their norms equal 1.
- **Option B (Correct):** The Pre-Read highlights this common trap: without normalization, inner product depends on vector magnitude (`‖A‖ × ‖B‖ × cos(θ)`), so a high-magnitude chunk can outrank a more relevant chunk.
- **Option C (Incorrect):** `IndexFlatIP` strictly computes raw inner products; it does not normalize or subtract from 1.
- **Option D (Incorrect):** Scores will be non-zero raw dot products, not `0.0`.

</details>

---

### 23. Question

When comparing ChromaDB configured with cosine distance (`"hnsw:space": "cosine"`) and FAISS `IndexFlatIP` using L2-normalized vectors, what mathematical relationship connects their outputs for the same query and chunk?

- [ ] **A.** `cosine_distance = cosine_similarity + 1`
- [ ] **B.** `cosine_distance = 1 - cosine_similarity`
- [ ] **C.** `cosine_distance = 1 / cosine_similarity`
- [ ] **D.** `cosine_distance = √(cosine_similarity)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding 1 would make more similar vectors have larger distances around 2, whereas lower distance means more similar.
- **Option B (Correct):** As verified in the Pre-Read (`1 - 0.7465 = 0.2535`), ChromaDB reports cosine distance (`1 - cosine_similarity`, lower = more similar) while normalized `IndexFlatIP` reports cosine similarity (higher = more similar).
- **Option C (Incorrect):** Cosine distance is `1 - similarity`, not the reciprocal.
- **Option D (Incorrect):** No square root relates cosine distance and cosine similarity.

</details>

---

### 24. Question

Which statements accurately compare keyword search (token-based search) and semantic search as demonstrated on the CloudNote handbook? Select every correct statement.

- [ ] **A.** Keyword search builds a document-term matrix of word counts after cleaning, stop-word removal, and tokenization
- [ ] **B.** Keyword search ranked Chunk 7 (about performance reviews) first for the internet reimbursement query because of shared surface words like "remote" and "employees"
- [ ] **C.** Semantic search ranked Section 3 (equipment and expenses) first even though the exact phrase "internet reimbursement" did not match Chunk 7's wording
- [ ] **D.** Keyword search always outperforms semantic search when synonyms or paraphrases are used in the query

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both the Notes and Cell 13 of the notebook show stop-word removal, lowercase regex tokenization, vocabulary building, and word-count vectorization (document-term matrix).
- **Option B (Correct):** In the Notes table and notebook Cell 13, keyword search ranked Chunk 7 (Section 5 - Performance Review) first with score 0.3311 while Section 3 landed third (0.2747).
- **Option C (Correct):** Semantic search in both ChromaDB and FAISS ranked Section 3 first because embeddings capture meaning beyond exact keyword overlap.
- **Option D (Incorrect):** Synonyms and paraphrases are where keyword search struggles and semantic search excels.

</details>

---

### 25. Question

Which statements accurately describe Maximal Marginal Relevance (MMR) retrieval? Select every correct statement.

- [ ] **A.** MMR balances relevance to the query against diversity among the already selected chunks
- [ ] **B.** Plain similarity search can waste top-k slots on near-duplicate chunks that say almost the same thing
- [ ] **C.** If a corpus has zero redundancy among top candidates, MMR and plain similarity search will return the same results
- [ ] **D.** MMR always ignores query relevance completely and selects random chunks from the vector store

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** MMR selects the best initial match and then scores subsequent candidates by rewarding query relevance while penalizing similarity to already selected chunks.
- **Option B (Correct):** Both the Pre-Read (two near-identical 30-day return statements) and Notes (three chunks scoring 0.49, 0.489, 0.487) illustrate how plain similarity search wastes slots on redundant matches.
- **Option C (Correct):** The Pre-Read warns as a common trap that when no near-duplicates exist, MMR's diversity penalty does not alter the ranking and yields the same output as similarity search.
- **Option D (Incorrect):** MMR explicitly balances relevance and diversity (controlled by `lambda_mult`), rather than picking random chunks.

</details>

---
### 26. Question

Which scenarios favor choosing ChromaDB over FAISS according to the Pre-Read and Notes comparison tables? Select every correct scenario.

- [ ] **A.** You need to filter by metadata (such as `tier="premium"` or department) and run semantic search in a single query call
- [ ] **B.** You want the original chunk text and metadata returned automatically alongside similarity results without maintaining a separate index-to-text mapping
- [ ] **C.** You are prototyping quickly and want persistence and built-in embedding generation handled out of the box
- [ ] **D.** You strictly need maximum raw nearest-neighbor search speed at massive scale with zero metadata or text storage overhead

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** ChromaDB natively combines `where` metadata filtering with vector similarity search in one call, whereas FAISS has no concept of metadata.
- **Option B (Correct):** ChromaDB stores documents, metadata, and embeddings together like a database table, eliminating manual `documents[idx]` bookkeeping.
- **Option C (Correct):** ChromaDB provides persistence and automatic embedding calculation out of the box, making it ideal for rapid prototyping and general RAG applications.
- **Option D (Incorrect):** That is the exact use case where FAISS is preferred over ChromaDB.

</details>

---

### 27. Question

In LangChain's `vectorstore.as_retriever(search_type="mmr", search_kwargs={"k": 3, "fetch_k": 8})`, what does `fetch_k=8` control?

- [ ] **A.** The maximum number of characters allowed in each returned chunk
- [ ] **B.** The initial pool size of top similarity candidates fetched before MMR selects `k=3` diverse chunks from that pool
- [ ] **C.** The number of embedding dimensions dropped during normalization
- [ ] **D.** The number of times the LLM rewrites the user query before searching

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Character length is controlled by `chunk_size` during splitting, not `fetch_k`.
- **Option B (Correct):** `fetch_k` specifies how many initial top-similarity candidates are retrieved (8 in Cell 14) so MMR can re-rank them for diversity and return the final `k` (3) chunks.
- **Option C (Incorrect):** `fetch_k` has nothing to do with embedding vector dimensionality.
- **Option D (Incorrect):** MMR operates on retrieved vector candidates, not query rewriting by an LLM.

</details>

---

### 28. Question

In Cell 14 of the notebook, the MMR retriever configures `search_kwargs={"k": 3, "fetch_k": 8, "lambda_mult": 0.5}`. What does `lambda_mult` govern in MMR?

- [ ] **A.** The learning rate used to fine-tune `all-MiniLM-L6-v2` during retrieval
- [ ] **B.** The trade-off weight balancing query relevance against diversity among selected chunks
- [ ] **C.** The number of stop words removed from each retrieved chunk
- [ ] **D.** The multiplier converting cosine similarity to Euclidean distance

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Embedding models are not fine-tuned during retrieval.
- **Option B (Correct):** In Maximal Marginal Relevance, `lambda_mult` (set to `0.5` here) controls the balance between maximizing similarity to the query (relevance) and minimizing similarity to already selected chunks (diversity).
- **Option C (Incorrect):** MMR works on dense embeddings rather than stop-word removal.
- **Option D (Incorrect):** `lambda_mult` is a diversity weighting parameter in [0, 1], not a distance conversion factor.

</details>

---

### 29. Question

According to the practical Q&A table in the session notes, how should a RAG system handle a follow-up question that depends on a user's previous query?

- [ ] **A.** Store every previous user query as a permanent policy chunk inside the FAISS index
- [ ] **B.** Include the previous query inside the generative LLM's context window alongside the current query and retrieved context
- [ ] **C.** Average the previous query's 384-D vector with the document's metadata timestamps
- [ ] **D.** Increase `chunk_overlap` to 100 percent during the offline stage

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Ephemeral user queries should not pollute the permanent internal document index.
- **Option B (Correct):** The Notes' FAQ table explicitly answers "What about previous queries?": "The generative model has a context window. Include a previous query by placing it in that context window."
- **Option C (Incorrect):** Averaging embeddings with metadata timestamps is mathematically invalid.
- **Option D (Incorrect):** `chunk_overlap` is an offline document-splitting hyperparameter and cannot track conversational history.

</details>

---

### 30. Question

What trade-off does storing metadata (such as document ID, chunk ID, and creation date) alongside each chunk vector introduce?

- [ ] **A.** It lowers cosine similarity scores by 50 percent across all queries
- [ ] **B.** It adds modest storage and processing overhead, while enabling provenance tracking and context/category identification
- [ ] **C.** It prevents ChromaDB from using its built-in embedding model
- [ ] **D.** It forces the LLM to output JSON instead of natural language answers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Metadata is stored alongside vectors and does not alter cosine similarity values between embeddings.
- **Option B (Correct):** The Notes explain that metadata adds some storage and processing overhead, but helps identify which context or category (e.g., accounts or employee benefits) a chunk belongs to and tracks chunk origin.
- **Option C (Incorrect):** ChromaDB's built-in embedding model works seamlessly when `metadatas` are supplied to `collection.add()`.
- **Option D (Incorrect):** Metadata does not restrict the LLM's output format.

</details>

---

### 31. Question

Which statements about embedding consistency in a RAG pipeline are true? Select every correct statement.

- [ ] **A.** The exact same embedding model must encode both the stored document chunks (offline) and incoming user queries (online)
- [ ] **B.** In ChromaDB, the embedding function attached at `create_collection()` time automatically embeds both `collection.add()` documents and `collection.query()` query texts
- [ ] **C.** In FAISS, you can index chunks using `all-MiniLM-L6-v2` and safely query with `en_core_web_lg` as long as you normalize both vectors
- [ ] **D.** Using mismatched embedding models between indexing and querying renders similarity scores incomparable

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Both `video_summary.md` and the Notes emphasize using the exact same embedding model for documents and queries.
- **Option B (Correct):** ChromaDB stores/uses the collection's embedding function for both `add()` and `query()`, keeping spaces aligned automatically.
- **Option C (Incorrect):** `all-MiniLM-L6-v2` produces 384-D vectors while `en_core_web_lg` produces 300-D vectors—and even if dimensions matched, different models occupy incompatible semantic spaces regardless of normalization.
- **Option D (Correct):** The Pre-Read explicitly notes that querying with a different embedding model produces meaningless distances.

</details>

---

### 32. Question

A ChromaDB collection contains 2 documents: one with metadata `{"tier": "standard"}` and one with `{"tier": "premium"}`. If you run `collection.query(query_texts=["refund"], n_results=2, where={"tier": "premium"})`, how many documents are returned?

- [ ] **A.** 0 documents, because `n_results=2` cannot be satisfied
- [ ] **B.** 1 document, because ChromaDB applies the metadata filter and returns only the matching document despite `n_results=2`
- [ ] **C.** 2 documents, because `n_results=2` overrides the `where` clause by padding with the `"standard"` document
- [ ] **D.** ChromaDB raises a `RuntimeError` whenever `n_results` exceeds the filtered subset size

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** ChromaDB returns up to `n_results` matching documents—here 1 match exists, so it returns 1 rather than 0.
- **Option B (Correct):** Section E of the Pre-Read demonstrates this exact behavior: `(returned 1 of 2 total documents, despite asking for n_results=2)`.
- **Option C (Incorrect):** ChromaDB strictly enforces the `where` filter and never pads results with non-matching metadata documents.
- **Option D (Incorrect):** Requesting `n_results=2` when only 1 document matches the filter succeeds cleanly and returns 1 document.

</details>

---

### 33. Question

In Cell 10 of the notebook and the Notes FAISS snippet, why is `keepdims=True` passed in `chunk_embeddings / np.linalg.norm(chunk_embeddings, axis=1, keepdims=True)`?

- [ ] **A.** It keeps the norm array shaped as `(N, 1)` instead of `(N,)` so NumPy broadcasts row-wise division cleanly across all 384 columns of `(N, 384)`
- [ ] **B.** It prevents `np.linalg.norm` from taking the square root of the squared elements
- [ ] **C.** It forces FAISS to persist the index to disk automatically
- [ ] **D.** It sorts the chunk embeddings in descending order of vector length

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Without `keepdims=True`, `np.linalg.norm(..., axis=1)` returns a 1D array of shape `(10,)`, which fails to broadcast along axis 1 against `(10, 384)`. Keeping `(10, 1)` divides each row by its own L2 norm.
- **Option B (Incorrect):** `keepdims=True` affects array dimensions, not the L2 norm mathematical formula.
- **Option C (Incorrect):** `np.linalg.norm` is a pure NumPy operation unrelated to disk persistence.
- **Option D (Incorrect):** Normalization does not reorder rows.

</details>

---

### 34. Question

What is the practical "rule of thumb" recommended at the end of the session notes for building a new retrieval workflow?

- [ ] **A.** Always start with keyword search, then replace the LLM with a document-term matrix
- [ ] **B.** Always build a custom FAISS index from scratch with `chunk_size=20` before trying ChromaDB
- [ ] **C.** Start with ChromaDB and top-k semantic search, and turn on MMR when top results begin repeating each other
- [ ] **D.** Embed the entire document as one vector first and only chunk if the file exceeds 1 GB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The Notes show semantic search outperforms keyword search on meaning-based queries like internet reimbursement.
- **Option B (Incorrect):** The Notes state ChromaDB is generally preferred to start with, and `chunk_size=20` destroys context.
- **Option C (Correct):** The Key Takeaways section explicitly states: "Rule of thumb: start with ChromaDB and top-k semantic search, and turn on MMR when your top results start repeating each other."
- **Option D (Incorrect):** Even a 2,426-character document (far below 1 GB) makes a poor single embedding and must be chunked.

</details>

---

### 35. Question

Why does retrieval quality directly determine the quality of the final generated answer in a RAG pipeline (`video_summary.md`)?

- [ ] **A.** Because the LLM uses the cosine similarity float value as its temperature hyperparameter
- [ ] **B.** Because the LLM is instructed to answer solely from the retrieved chunks without inventing outside facts; if the right chunk is missed, the LLM lacks the evidence to answer accurately
- [ ] **C.** Because the LLM converts retrieved chunks back into embeddings before outputting text
- [ ] **D.** Because retrieval automatically retrains the LLM's weights on every user query

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Similarity scores are used for ranking chunks during retrieval, not as LLM temperature.
- **Option B (Correct):** As noted in `video_summary.md` and the Notes, the LLM is prompted to answer only using the retrieved context; missing or irrelevant chunks directly degrade the final response.
- **Option C (Incorrect):** The LLM reads the chunk text directly and generates natural language text.
- **Option D (Incorrect):** RAG keeps LLM weights frozen and supplies context dynamically in the prompt.

</details>

---

### 36. Question

An engineering team is building a prototype internal HR chatbot that must let employees search company policies while filtering strictly by `department` (e.g., `"engineering"` vs `"sales"`), and they want minimal setup with persistent storage. Which vector store should they choose?

- [ ] **A.** FAISS `IndexFlatIP`, because it stores SQL-like metadata tables natively
- [ ] **B.** ChromaDB, because it combines persistent storage, automatic embeddings, and native `where` metadata filtering in one call
- [ ] **C.** A raw Python list of `(chunk, embedding)` tuples with no search library
- [ ] **D.** Keyword search with `STOP` words only, because metadata filtering requires stop-word removal

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** FAISS has no concept of metadata or built-in persistence.
- **Option B (Correct):** Directly matching the Pre-Read Quick Reference table and Exercise 5, ChromaDB is ideal for rapid prototyping with persistence and combined metadata + semantic search (`where={"department": ...}`).
- **Option C (Incorrect):** A raw Python list lacks vector indexing, persistence, and native metadata filtering.
- **Option D (Incorrect):** Keyword search misses semantic matches and is not a vector store for metadata filtering.

</details>

---

### 37. Question

A search infrastructure team needs the fastest possible raw nearest-neighbor vector search across tens of millions of precomputed embeddings, has zero requirement for metadata filtering, and already manages document IDs and text lookup in an external store. Which tool fits best?

- [ ] **A.** FAISS, because it is a dedicated similarity-search library without database or metadata overhead
- [ ] **B.** ChromaDB's `where` filter, because filtering slows down pure vector search
- [ ] **C.** `RecursiveCharacterTextSplitter`, because it computes nearest neighbors directly
- [ ] **D.** A 20-word document-term matrix, because it avoids floating-point vectors

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Pre-Read Quick Reference and common trap note that when pure nearest-neighbor speed at very large scale is needed with no metadata requirements, FAISS's lack of extra bookkeeping makes it the right choice.
- **Option B (Incorrect):** ChromaDB is optimized as a developer-friendly vector database with metadata and text storage, not minimal-overhead raw index speed when metadata isn't needed.
- **Option C (Incorrect):** `RecursiveCharacterTextSplitter` splits text into chunks; it does not search vectors.
- **Option D (Incorrect):** A sparse document-term matrix lacks semantic embedding retrieval.

</details>

---

### 38. Question

A customer support RAG bot retrieves `k=3` chunks for `"how do I cancel my subscription?"`, and all three retrieved chunks are slightly reworded versions of the exact same cancellation sentence from three FAQ pages, crowding out a crucial chunk about refund timelines. What change directly addresses this?

- [ ] **A.** Set `chunk_overlap=0` and switch to `faiss.IndexFlatIP` without normalization
- [ ] **B.** Switch the retriever from `search_type="similarity"` to `search_type="mmr"` with an appropriate `fetch_k`
- [ ] **C.** Lower `chunk_size` to 15 characters
- [ ] **D.** Remove all metadata from the ChromaDB collection

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Removing normalization breaks cosine similarity in `IndexFlatIP`, and FAISS similarity search will still return the same 3 near-duplicates.
- **Option B (Correct):** When top-k similarity search wastes slots on near-duplicate chunks, switching to `search_type="mmr"` keeps the top match and swaps redundant matches for diverse relevant chunks (like refund timelines).
- **Option C (Incorrect):** `chunk_size=15` destroys sentence context entirely.
- **Option D (Incorrect):** Metadata removal does not deduplicate near-identical semantic chunks.

</details>

---

### 39. Question

Which statements reflect sound chunking trade-offs across different document types? Select every correct statement.

- [ ] **A.** Highly structured documents with distinct short sections, such as resumes, generally benefit from smaller chunks to keep context sharp
- [ ] **B.** Narrative documents such as stories often work better with larger chunks, though very large chunks risk diluting specific details
- [ ] **C.** Testing multiple `(chunk_size, chunk_overlap)` settings against representative queries is necessary because no single setting works for every corpus
- [ ] **D.** Once you pick `chunk_size=400`, changing `chunk_overlap` from `60` to `0` is guaranteed to double the number of chunks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both the Notes and `video_summary.md` contrast resumes (benefiting from smaller, sharper chunks) with stories.
- **Option B (Correct):** Larger chunks retain broader narrative flow in stories while diluting fine-grained detail.
- **Option C (Correct):** `video_summary.md` explicitly states that testing different chunk sizes is necessary because no single chunking method works universally.
- **Option D (Incorrect):** Reducing overlap reduces or leaves chunk count unchanged—it never doubles the count (on the CloudNote handbook, `(400, 60)` and `(400, 0)` both produced 10 chunks).

</details>

---

### 40. Question

A knowledge base contains both written policy paragraphs and textual descriptions explaining architecture diagrams. How does the session's RAG architecture handle mixing these sources?

- [ ] **A.** They cannot be stored in the same vector database because image descriptions have a different embedding dimension
- [ ] **B.** Both text passages and image descriptions can be treated as documents, chunked, embedded with the same model, and stored in the same collection
- [ ] **C.** Image descriptions must use keyword search while policy text uses FAISS
- [ ] **D.** Mixed sources require separate LLMs for each chunk during a single generation call

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The embedding model maps any text string—whether policy prose or an image explanation—into the same fixed dimension (e.g., 384-D).
- **Option B (Correct):** The Notes' FAQ table explicitly answers "Can sources be mixed?": "Yes. Text explanations, image explanations and other material can each be treated as documents in the store."
- **Option C (Incorrect):** There is no restriction requiring separate retrieval engines per text source.
- **Option D (Incorrect):** Retrieved chunks from mixed sources are combined into the context of a single LLM prompt.

</details>

---

### 41. Question

A user asks a policy chatbot: "How much is the internet reimbursement for remote employees?" The relevant handbook passage discusses "Equipment and Expenses", "one-time home office stipend", and "Internet reimbursement is capped at one thousand five hundred rupees per month". Why did keyword search rank Section 5 ("Performance Review for Remote Staff") ahead of Section 3 in the notebook?

- [ ] **A.** Section 5 contained the words "internet" and "reimbursement" ten times each
- [ ] **B.** Keyword search relied purely on shared surface tokens like "remote" and "employees", giving Section 5 a higher bag-of-words cosine score (0.3311 vs 0.2747) despite being off-topic
- [ ] **C.** Stop-word filtering accidentally deleted the word "internet" from the query vector
- [ ] **D.** The notebook's `tokenize()` function ignored Section 3 because of the hyphen in `Section 3 -`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Section 5 is about performance reviews and video check-ins, not internet reimbursement.
- **Option B (Correct):** As shown in the Notes and Cell 13 of the notebook, shared frequent words ("remote", "employees") caused Chunk 7 (Section 5) to score 0.3311 vs Chunk 3 (Section 3) at 0.2747.
- **Option C (Incorrect):** `"internet"` is not in `STOP`; `STOP` contains common function words like `"a"`, `"the"`, `"is"`, `"for"`, etc.
- **Option D (Incorrect):** `re.findall(r"[a-z]+", s.lower())` cleanly extracts alphabetic tokens around hyphens and spaces.

</details>

---

### 42. Question

In Cell 13's bag-of-words keyword retriever, why does `cosine_similarity(u, v)` explicitly include the check `if np.linalg.norm(u) == 0 or np.linalg.norm(v) == 0: return 0.0`?

- [ ] **A.** To automatically normalize `u` and `v` to unit length before calling FAISS
- [ ] **B.** To prevent division by zero (`ZeroDivisionError` / `nan`) when a query shares zero vocabulary words with the indexed chunks, yielding an all-zero query vector
- [ ] **C.** To remove stop words from the vocabulary dictionary dynamically
- [ ] **D.** To convert cosine distance into cosine similarity

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The guard returns `0.0` early; it does not normalize vectors for FAISS.
- **Option B (Correct):** Because `vocab` is built solely from words present in `chunks`, a query whose non-stop words never appear in `chunks` produces `qvec = np.zeros(len(vocab))` with `np.linalg.norm(qvec) == 0`. Without the guard, `0 / 0` would produce `nan`.
- **Option C (Incorrect):** Stop words are filtered earlier inside `tokenize()`.
- **Option D (Incorrect):** It prevents division by zero, not distance-to-similarity conversion.

</details>

---

### 43. Question

Suppose a user sends the query `"What is the parking fee?"` to Cell 13's keyword retriever built on the CloudNote remote work handbook, and none of the non-stop words (`"what"`, `"parking"`, `"fee"`) appear in `vocab`. What score does `cosine_similarity(qvec, cv)` return for every chunk?

- [ ] **A.** `1.0`
- [ ] **B.** `0.5`
- [ ] **C.** `0.0`
- [ ] **D.** `-1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `1.0` indicates identical direction, which is impossible for a zero vector.
- **Option B (Incorrect):** No terms overlap, so the similarity cannot be `0.5`.
- **Option C (Correct):** `vectorize(query)` counts occurrences of words in `vocab`. With zero matches, `qvec` is all zeros (`norm == 0`), triggering `if np.linalg.norm(u) == 0 ...: return 0.0` for every chunk.
- **Option D (Incorrect):** Bag-of-words count vectors are non-negative and the zero-norm guard returns `0.0`, never `-1.0`.

</details>

---

### 44. Question

While iterating in a Jupyter notebook, a developer runs Cell 7 (`client.create_collection(name="cloudnote_handbook")`) once, edits nothing, and immediately re-runs Cell 7 in the same Python process. What happens according to the session notes?

- [ ] **A.** ChromaDB silently deletes the existing collection and recreates an empty one
- [ ] **B.** Creating a collection with a name that already exists in `client` fails with an error; to re-run a search, only the `collection.query(...)` step should be executed
- [ ] **C.** ChromaDB doubles the number of chunks by appending duplicates with identical IDs
- [ ] **D.** Python automatically resets the Jupyter kernel before calling `create_collection`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `create_collection()` does not overwrite an existing collection silently (that would require `get_or_create_collection()` or deleting first).
- **Option B (Correct):** The Notes' "Watch out for" explicitly warns: "Creating a collection that already exists also fails, and in that case you only need to re-run the query step." (Which is why Cell 8 in the notebook runs `collection.query(...)` on its own!)
- **Option C (Incorrect):** `create_collection()` fails before `collection.add()` is even reached.
- **Option D (Incorrect):** Python never auto-resets the kernel on a duplicate collection name.

</details>

---

### 45. Question

A student restarts their Colab/Jupyter notebook runtime, skips Cells 2 and 3, and tries to run Cell 7 (`collection.add(documents=chunks, ...)`). What error does the session notes warn will appear?

- [ ] **A.** `ValueError: empty collection`
- [ ] **B.** `NameError: name 'chunks' is not defined`, because the chunking cell must be run first after a session restart
- [ ] **C.** `ModuleNotFoundError: No module named 'faiss'`
- [ ] **D.** `IndexError: list index out of range` inside `collection.query()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python fails evaluating `documents=chunks` before `collection.add()` is called.
- **Option B (Correct):** The Notes explicitly warn: "Restarting the session gives a 'chunks not defined' error until you run the chunking cell again."
- **Option C (Incorrect):** Cell 7 uses `chromadb`, not `faiss`.
- **Option D (Incorrect):** Execution stops at `documents=chunks` before reaching `collection.query()`.

</details>

---

### 46. Question

In a FAISS-based RAG pipeline, why must you maintain an external mapping (such as the Python list `chunks`) alongside `faiss.IndexFlatIP`? Select every correct reason.

- [ ] **A.** `index.search()` only returns similarity scores and integer vector indices, not the original text strings
- [ ] **B.** FAISS never receives or stores document text or metadata when `index.add(normalized)` is called
- [ ] **C.** The LLM requires the retrieved chunk text—not the embedding vectors—to generate a grounded answer
- [ ] **D.** FAISS requires you to pass the raw text strings into `index.search()` alongside `query_normalized`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `index.search(query_normalized, k=3)` returns `(distances/scores, indices)` such as `[[3, 0, 7]]`, requiring `chunks[idx]` to fetch the text.
- **Option B (Correct):** FAISS indexes only raw `float32` numerical vectors; it has no knowledge of text or metadata.
- **Option C (Correct):** Generation needs the readable text `chunks[3]`, `chunks[0]`, `chunks[7]` to inject into the LLM prompt.
- **Option D (Incorrect):** `index.search()` takes only the query vector(s) and `k`, never raw text strings.

</details>

---

### 47. Question

Which statements accurately distinguish the offline pipeline from the online pipeline in a RAG deployment? Select every correct statement.

- [ ] **A.** The offline pipeline splits documents, computes chunk embeddings, and stores them once ahead of time for reuse across many user queries
- [ ] **B.** The online pipeline runs per user request, embedding the query with the same model and searching stored chunk vectors
- [ ] **C.** Re-splitting and re-embedding the entire static company handbook from scratch on every single user query is necessary to get cosine similarity scores
- [ ] **D.** In the online pipeline, only the top-k retrieved chunk texts (not the entire corpus) are sent to the LLM with the query

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `video_summary.md` and the Notes explain that the offline stage prepares static documents once and reuses the stored index across multiple queries.
- **Option B (Correct):** When a query arrives online, it is embedded with the same model and compared against the pre-indexed chunk vectors.
- **Option C (Incorrect):** Re-chunking and re-embedding static documents on every query would defeat the entire purpose of the offline vector database.
- **Option D (Correct):** Only the top-k relevant chunks (e.g., top 3) are placed into the LLM context window.

</details>

---

### 48. Question

Why does the generation-stage prompt in the session notes include the explicit instruction `"Answer the query using only the information provided below. Do not create your own answer."`?

- [ ] **A.** To force the LLM to re-rank the FAISS indices before reading the text
- [ ] **B.** To ground the LLM strictly in the retrieved private document chunks rather than relying on its pretraining knowledge or fabricating unsupported facts
- [ ] **C.** To make the LLM output 384-dimensional float vectors instead of sentences
- [ ] **D.** To disable MMR diversity filtering inside ChromaDB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Chunk ranking happens during retrieval before the LLM is called.
- **Option B (Correct):** Since the LLM has never seen the company's private internal documents, this instruction constrains it to generate answers strictly from the supplied chunks without inventing outside answers.
- **Option C (Incorrect):** LLMs generate text responses, not embedding vectors, during the generation stage.
- **Option D (Incorrect):** Retrieval settings like MMR are configured on the retriever, not via LLM prompt text.

</details>

---

### 49. Question

Compare `RecursiveCharacterTextSplitter(chunk_size=150, chunk_overlap=30)` and `RecursiveCharacterTextSplitter(chunk_size=150, chunk_overlap=0)` on the 236-character return-policy paragraph from the Pre-Read. Which statements are true? Select every correct statement.

- [ ] **A.** Both splitters produce 2 chunks on that 236-character paragraph
- [ ] **B.** With `chunk_overlap=30`, chunk 2 begins with `"unused and in their original"`, carrying shared context from the end of chunk 1
- [ ] **C.** With `chunk_overlap=0`, chunk 2 starts abruptly at `"packaging."` with zero characters repeated from chunk 1
- [ ] **D.** With `chunk_overlap=30`, chunk 1 is 30 characters shorter than with `chunk_overlap=0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both configurations split the 236-character paragraph into 2 chunks.
- **Option B (Correct):** As printed in the Pre-Read output, chunk 2 with overlap starts with `"unused and in their original"`, matching the tail of chunk 1.
- **Option C (Correct):** Without overlap, chunk 2 begins at `"packaging. Refunds are processed..."` with no shared context from chunk 1.
- **Option D (Incorrect):** Chunk 1 is identical in both runs (142 characters ending at `"...unused and in their original"`); overlap affects where chunk 2 begins, not chunk 1's length.

</details>

---

### 50. Question

Which edge-case behaviors of `RecursiveCharacterTextSplitter` are true based on the CloudNote handbook experiments? Select every correct statement.

- [ ] **A.** Changing `(chunk_size=400, chunk_overlap=60)` to `(chunk_size=400, chunk_overlap=0)` produced the exact same number of chunks (3) on the 761-character excerpt and nearly identical count (~10) on the full handbook
- [ ] **B.** When a document is split at a major boundary such as a section break, the remaining text before the boundary becomes its own shorter chunk (e.g., 91 or 71 characters)
- [ ] **C.** Dropping `chunk_size` sharply from `400` to `20` causes the chunk count to explode (from 10 to 204 on the full handbook, and from 3 to 51 on the excerpt)
- [ ] **D.** Setting `chunk_overlap=60` guarantees that every single consecutive chunk pair overlaps by 60 characters even across major `\n\n` paragraph breaks that already fit below `chunk_size`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Verified in both the Notes and notebook Cells 3 & 5: `(400, 60)` and `(400, 0)` both produce 10 chunks on the full handbook and 3 chunks on the excerpt because section splits keep chunks under `chunk_size`.
- **Option B (Correct):** The Notes explain that when a section ends, leftover text becomes its own shorter chunk (e.g., chunk 2 has 91 chars, chunk 9 has 71 chars).
- **Option C (Correct):** The Notes table and loop demonstrate this exact explosion: 10 -> 204 (full handbook) and 3 -> 51 (excerpt).
- **Option D (Incorrect):** `chunk_overlap` is an upper bound when merging/splitting segments; when chunks split cleanly at natural paragraph boundaries below `chunk_size`, no overlap is forced across independent sections (which is why `(400, 60)` and `(400, 0)` gave the same 3 chunk lengths `[243, 320, 193]` on the excerpt).

</details>

---
### 51. Question

Comparing the Pre-Read's Section B (`chromadb` native `EmbeddingFunction`) and Section D (`langchain_chroma` `Embeddings`), how do the custom spaCy wrapper classes differ in their required method signatures?

- [ ] **A.** ChromaDB's `EmbeddingFunction` implements `__call__(self, input)` returning a list of vectors, whereas LangChain's `Embeddings` implements `embed_documents(self, texts)` and `embed_query(self, text)`
- [ ] **B.** Both interfaces require a single method named `encode_vectors(self, docs)`
- [ ] **C.** LangChain's `Embeddings` implements `__call__(self, input)`, whereas ChromaDB requires `fit_transform(self, texts)`
- [ ] **D.** ChromaDB requires separate `embed_documents` and `embed_query` methods, whereas LangChain does not support custom embedding classes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Pre-Read Section B, `SpacyEmbeddingFunction(EmbeddingFunction)` defines `def __call__(self, input):`. In Section D, `SpacyEmbeddings(Embeddings)` defines `embed_documents(self, texts)` and `embed_query(self, text)`.
- **Option B (Incorrect):** Neither class uses an `encode_vectors` method.
- **Option C (Incorrect):** This reverses `__call__` and invents `fit_transform` (which is a scikit-learn transformer method).
- **Option D (Incorrect):** LangChain explicitly supports custom `Embeddings` subclasses as shown in Section D.

</details>

---

### 52. Question

Which statements accurately describe vector preparation for `faiss.IndexFlatIP` across the Pre-Read and notebook implementations? Select every correct statement.

- [ ] **A.** In the Pre-Read, `faiss.normalize_L2(vectors)` normalizes the `float32` matrix in-place so each row has unit L2 norm
- [ ] **B.** In the notebook (Cell 10), `chunk_embeddings / np.linalg.norm(chunk_embeddings, axis=1, keepdims=True)` achieves the same row-wise unit normalization
- [ ] **C.** Both `vectors` in the Pre-Read and `query_vec` must be normalized before calling `index.add()` and `index.search()` respectively
- [ ] **D.** Calling `faiss.normalize_L2(vectors)` changes `vectors.shape[1]` from 300 to 1

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Section C calls `faiss.normalize_L2(vectors)` on the `float32` array in-place to normalize each vector to unit length.
- **Option B (Correct):** Notebook Cell 10 computes normalized vectors via NumPy broadcasting with `np.linalg.norm(..., axis=1, keepdims=True)`.
- **Option C (Correct):** Both database vectors and the query vector must have norm 1 for inner product (`IndexFlatIP`) to equal cosine similarity.
- **Option D (Incorrect):** L2 normalization scales vector values without changing dimensionality.

</details>

---

### 53. Question

In Pre-Read Section C, why does the code explicitly convert `vectors` and `query_vec` with `.astype("float32")` before passing them to FAISS?

- [ ] **A.** FAISS expects 32-bit floating-point arrays (`float32`), whereas NumPy or Python lists can default to 64-bit floats (`float64`)
- [ ] **B.** `float32` automatically converts raw English strings into 384-dimensional embeddings
- [ ] **C.** Casting to `float32` automatically runs `faiss.normalize_L2()` under the hood
- [ ] **D.** `IndexFlatIP` only accepts integer indices unless cast to `float32`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** FAISS C++/Python bindings operate on `float32` contiguous arrays; casting `.astype("float32")` avoids type mismatches if source arrays are `float64`.
- **Option B (Incorrect):** `.astype("float32")` only changes numerical precision of an already-computed embedding array.
- **Option C (Incorrect):** Type casting does not normalize vectors; `faiss.normalize_L2()` is still called explicitly on the next line.
- **Option D (Incorrect):** `IndexFlatIP` stores floating-point embedding vectors, not integer indices.

</details>

---

### 54. Question

In Pre-Read Section C, why is `nlp(query).vector` reshaped using `.reshape(1, -1)` before calling `index.search(query_vec, 4)`?

- [ ] **A.** `nlp(query).vector` is 1D with shape `(300,)`, while `index.search()` expects a 2D batch matrix of shape `(n_queries, dimension)` such as `(1, 300)`
- [ ] **B.** `.reshape(1, -1)` transposes a 300-document corpus into a 1-dimensional scalar
- [ ] **C.** FAISS only supports single-character strings unless reshaped
- [ ] **D.** `.reshape(1, -1)` removes stop words from the vector

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `nlp(query).vector` returns a 1D vector `(300,)`. FAISS `index.search()` requires a 2D array `(n_queries, d)` (just like `model.encode([query])` in Cell 11 has shape `(1, 384)`), so `.reshape(1, -1)` converts `(300,)` into `(1, 300)`.
- **Option B (Incorrect):** `.reshape(1, -1)` preserves all 300 elements in a 1-row, 300-column 2D matrix, not a scalar.
- **Option C (Incorrect):** Reshaping applies to numeric arrays, not string lengths.
- **Option D (Incorrect):** Stop words are unrelated to NumPy `.reshape()`.

</details>

---

### 55. Question

Which statements accurately describe how ChromaDB handles `n_results` and ranking in Pre-Read Sections B and E? Select every correct statement.

- [ ] **A.** In Section B (`n_results=4` on 4 documents), ChromaDB returns all 4 documents ranked from lowest cosine distance (most similar) to highest cosine distance (least similar)
- [ ] **B.** In Section E (`n_results=2` with `where={"tier": "premium"}` on a 2-doc collection where only 1 doc is `"premium"`), ChromaDB returns 1 document
- [ ] **C.** In ChromaDB with `"hnsw:space": "cosine"`, a smaller distance value indicates higher semantic similarity
- [ ] **D.** Passing `n_results=4` forces ChromaDB to run `mmr` diversity filtering automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Section B outputs all 4 chunks ranked by cosine distance: `0.2535, 0.2626, 0.2743, 0.3574`.
- **Option B (Correct):** Section E demonstrates that metadata filtering restricts the candidate pool before returning up to `n_results`, returning 1 of 2 docs.
- **Option C (Correct):** As printed in Section B (`cosine distance, lower = more similar`), `0.2535` ranks first and `0.3574` ranks last.
- **Option D (Incorrect):** Native `collection.query()` performs nearest-neighbor similarity search, not MMR.

</details>

---

### 56. Question

If you run `RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=0).split_text(doc)` on the 236-character return policy paragraph from Pre-Read Practice Exercise 1, what is the result?

- [ ] **A.** It splits the text into 2 chunks of 150 and 86 characters
- [ ] **B.** It returns 1 single chunk containing the entire 236-character paragraph because `236 ≤ 300`
- [ ] **C.** It pads the paragraph with spaces until it reaches 300 characters
- [ ] **D.** It raises a `ValueError` because `chunk_size` exceeds `len(doc)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Because `chunk_size=300` is larger than the 236-character document, no split is needed.
- **Option B (Correct):** When the document length (236) is less than or equal to `chunk_size` (300), `RecursiveCharacterTextSplitter` returns a single chunk of length 236.
- **Option C (Incorrect):** Text splitters never pad strings to reach `chunk_size`.
- **Option D (Incorrect):** Having `chunk_size > len(doc)` is completely valid and simply produces 1 chunk.

</details>

---

### 57. Question

When testing `RecursiveCharacterTextSplitter(chunk_size=50, chunk_overlap=0)` on the 236-character Pre-Read return-policy document (`"...after we receive the returned item."`), the sixth and final chunk is just `"item."` (5 characters). What practical lesson from the session does this illustrate?

- [ ] **A.** Smaller `chunk_size` values always improve RAG answer accuracy by isolating single words
- [ ] **B.** Overly small `chunk_size` values produce tiny orphaned trailing fragments like `"item."` that carry no actionable meaning when embedded or retrieved
- [ ] **C.** `chunk_overlap=0` deletes the last word of every sentence
- [ ] **D.** `RecursiveCharacterTextSplitter` refuses to split on periods when `chunk_size=50`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Single-word or 5-character fragments destroy semantic context rather than improving accuracy.
- **Option B (Correct):** This directly matches Pre-Read Practice Exercise 1 and Section A's common trap: shrinking `chunk_size` too far creates contextless fragments (`"item."` or `"within 30 days"`) that are useless alone.
- **Option C (Incorrect):** No words are deleted; `"item."` is preserved in its own tiny 6th chunk.
- **Option D (Incorrect):** Splitting respects word boundaries (`" "`) and reaches `"item."` at the end.

</details>

---

### 58. Question

A RAG chatbot user asks `"What is the stipend?"` and then immediately asks a follow-up `"Does that cover a monitor?"`. According to the session notes, how should `"What is the stipend?"` be handled?

- [ ] **A.** Append `"What is the stipend?"` to the FAISS index as a new document chunk
- [ ] **B.** Place the previous query inside the LLM's context window along with the current query and retrieved chunks
- [ ] **C.** Increase `fetch_k` to `100` so FAISS searches user chat history automatically
- [ ] **D.** Disable stop-word filtering in ChromaDB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Adding transient user queries into the policy index corrupts the knowledge base.
- **Option B (Correct):** As stated in the Notes FAQ table ("What about previous queries?"), conversational context is maintained by placing previous queries inside the generative model's context window.
- **Option C (Incorrect):** `fetch_k` controls MMR candidate retrieval from the vector store, not conversational history.
- **Option D (Incorrect):** ChromaDB does not use bag-of-words stop-word filtering for dense embeddings.

</details>

---

### 59. Question

In Cell 14 of the notebook, running MMR (`k=3, fetch_k=8, lambda_mult=0.5`) on the query `"How much is the internet reimbursement for remote employees?"` returns Result 1 (Section 3 - Equipment and Expenses), Result 2 (Section 5 - Performance Review for Remote Staff), and Result 3 (`"of serious policy violations, which may result in immediate revocation."`). Why are these results so varied compared to plain similarity search? Select every accurate reason.

- [ ] **A.** MMR fetches `fetch_k=8` initial similarity candidates out of the 10 chunks and then actively penalizes selecting chunks too similar to Result 1
- [ ] **B.** Result 1 already captures the equipment/reimbursement topic, so MMR promotes diverse sections (performance review and revocation) into slots 2 and 3
- [ ] **C.** `lambda_mult=0.5` weights both query relevance and inter-chunk diversity rather than optimizing purely for query similarity
- [ ] **D.** MMR ignored the query completely and returned chunks in reverse alphabetical order

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `fetch_k=8` pulls the top 8 similarity matches and MMR iteratively chooses chunks that add new information relative to already selected results.
- **Option B (Correct):** As noted in the Notes ("On the handbook, the results include Section 3 and Section 5, rather than repeating similar content"), MMR surfaces distinct policy sections.
- **Option C (Correct):** `lambda_mult=0.5` enforces an equal balance between relevance and diversity.
- **Option D (Incorrect):** Result 1 is still the single most relevant chunk (Section 3, which directly states the 1,500-rupee internet reimbursement cap).

</details>

---

### 60. Question

In Pre-Read Practice Exercise 4, you add a third near-duplicate refund sentence (e.g., `"Full refunds are issued on returned purchases within 30 days."`) to Section D's corpus and set `k=3`. What contrast will you observe between `search_type="similarity"` and `search_type="mmr"`?

- [ ] **A.** Both modes will return the exact same 3 near-duplicate refund sentences
- [ ] **B.** Plain similarity search will fill all 3 slots with the 3 near-duplicate refund sentences, whereas MMR will select 1 refund sentence and replace the redundant slots with distinct topics like exchanges and return shipping
- [ ] **C.** MMR will return only 1 document even though `k=3`
- [ ] **D.** Plain similarity search will crash whenever more than 2 near-duplicates exist

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** With 3 near-duplicates and `k=3`, similarity and MMR diverge strongly.
- **Option B (Correct):** That is the exact goal of Pre-Read Exercise 4: similarity search wastes all `k=3` slots on near-identical refund statements, while MMR preserves diversity by including exchange and shipping chunks.
- **Option C (Incorrect):** MMR still returns `k=3` documents (since `fetch_k >= k` and the corpus has 5 documents).
- **Option D (Incorrect):** Similarity search never crashes on near-duplicates; it simply returns them all.

</details>

---

### 61. Question

Following Pre-Read Practice Exercise 2, you add a 5th document `"Our headquarters cafeteria serves lunch from 12 PM to 2 PM."` to Section B's ChromaDB collection (`n_results=5`) and query `"how do I get my money back for something I bought?"`. Where should you expect this cafeteria chunk to appear?

- [ ] **A.** Rank 1 with the lowest cosine distance, because lunch costs money
- [ ] **B.** Near the bottom (highest cosine distance), just like the mobile-app chunk, because it is semantically unrelated to returns and refunds
- [ ] **C.** Excluded entirely unless `where={"topic": "cafeteria"}` is passed
- [ ] **D.** Merged automatically with the 30-day return chunk into a single string

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Semantically, a cafeteria schedule is unrelated to customer purchase refunds.
- **Option B (Correct):** Just as the iOS/Android mobile app chunk landed dead last at distance `0.3574` in Section B, an unrelated cafeteria chunk receives a higher cosine distance and ranks at the bottom.
- **Option C (Incorrect):** Without a `where` filter, `n_results=5` returns all 5 chunks ranked by distance.
- **Option D (Incorrect):** ChromaDB never merges distinct documents into one string.

</details>

---

### 62. Question

When running Cell 14 of the notebook, Colab prints deprecation warnings for `langchain_community.vectorstores.Chroma` and `HuggingFaceEmbeddings`, recommending `langchain_huggingface` (and `langchain_chroma` as used in the Pre-Read). Does this deprecation warning stop Cell 14 from returning MMR results?

- [ ] **A.** Yes; Python raises a `DeprecationError` and aborts execution before `retriever.invoke()` runs
- [ ] **B.** No; warnings are informational only, so Cell 14 still loads `all-MiniLM-L6-v2`, indexes the chunks, and prints Results 1, 2, and 3
- [ ] **C.** Yes; deprecation warnings force `vectorstore.as_retriever` to fall back to keyword search
- [ ] **D.** No, because `HuggingFaceEmbeddings` automatically switches to `spacy` silently

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python `LangChainDeprecationWarning` prints to stderr without halting execution.
- **Option B (Correct):** As seen in Cell 14's actual outputs, the warnings appear first, followed by model weight loading and all three MMR retrieved chunks (`Result 1`, `Result 2`, `Result 3`).
- **Option C (Incorrect):** MMR retrieval still executes normally using `all-MiniLM-L6-v2` embeddings.
- **Option D (Incorrect):** `HuggingFaceEmbeddings` still loads `sentence-transformers/all-MiniLM-L6-v2`.

</details>

---

### 63. Question

Why must `chunk_overlap` be strictly smaller than `chunk_size` in a sliding-window or character text splitter?

- [ ] **A.** Because the step/stride between consecutive chunk starts is `chunk_size - chunk_overlap`; if `chunk_overlap ≥ chunk_size`, the window makes zero or negative forward progress
- [ ] **B.** Because `RecursiveCharacterTextSplitter` requires `chunk_size` to be a prime number
- [ ] **C.** Because ChromaDB rejects documents if `chunk_overlap` is positive
- [ ] **D.** Because cosine similarity becomes undefined whenever `chunk_overlap > 0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As shown in `video_summary.md` (`400 - 60 = 340` stride), the window advances by `chunk_size - chunk_overlap`. If overlap ≥ size, the stride is `≤ 0` and the splitter cannot progress through the document (`RecursiveCharacterTextSplitter` raises a `ValueError` when `chunk_overlap > chunk_size`).
- **Option B (Incorrect):** `chunk_size` can be any positive integer (e.g., 400, 150, 120).
- **Option C (Incorrect):** ChromaDB accepts overlapping chunks normally.
- **Option D (Incorrect):** Cosine similarity works identically on vectors derived from overlapping chunks.

</details>

---

### 64. Question

A team encodes documents with an embedding model whose output vectors vary widely in Euclidean length (`‖v‖` ranges from `0.4` to `5.2`). Which statements about comparing these vectors are true? Select every correct statement.

- [ ] **A.** Computing raw dot products (`A · B` or unnormalized `IndexFlatIP`) will bias rankings toward documents with larger vector norms
- [ ] **B.** Dividing every vector by its L2 norm (`v / ‖v‖`) ensures every vector has norm `1`, making dot product equal to cosine similarity
- [ ] **C.** Computing full cosine similarity `A · B / (‖A‖ × ‖B‖)` directly produces the exact same ranking as `IndexFlatIP` on L2-normalized vectors
- [ ] **D.** Unnormalized inner product and cosine similarity always produce identical top-k rankings regardless of vector norms

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Section C warns that without normalization, inner product is magnitude-sensitive and lets larger-magnitude vectors outrank more relevant ones.
- **Option B (Correct):** Unit normalization removes magnitude differences so `A · B / (1 × 1) = A · B`.
- **Option C (Correct):** Dividing by norms either inside the formula or beforehand via unit normalization yields the exact same cosine similarity values and ranking.
- **Option D (Incorrect):** Varying norms can easily invert rankings between raw dot product and cosine similarity.

</details>

---

### 65. Question

For the query `"How much is the internet reimbursement for remote employees?"`, why did ChromaDB (Cell 7) and FAISS (Cell 10) both rank Section 3 first and Section 1 second, whereas the keyword search in Cell 13 ranked Section 5 (chunk 7) first?

- [ ] **A.** Dense neural embeddings (`all-MiniLM-L6-v2` / ChromaDB's built-in embeddings) encode semantic similarity between "internet reimbursement" and Section 3's expenses/stipend text, while Cell 13's bag-of-words counts only exact shared tokens like `"remote"` and `"employees"`
- [ ] **B.** ChromaDB and FAISS automatically deleted Section 5 from the index before querying
- [ ] **C.** Cell 13 only searched the first 50 characters of each chunk
- [ ] **D.** ChromaDB uses `STOP` word removal without vectors, whereas Cell 13 used neural networks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Notes and `video_summary.md` explain this exact contrast: keyword search relies on exact term-frequency overlap (favoring Section 5 due to repeated `"remote"` and `"employees"`), whereas semantic embeddings recognize that Section 3 directly answers internet reimbursement.
- **Option B (Incorrect):** All 10 chunks were indexed in both ChromaDB and FAISS (in fact, chunk 7 ranked 3rd in FAISS with `0.3322`).
- **Option C (Incorrect):** Cell 13 vectorized the full text of every chunk (only the `print` statement truncated display to `[:60]`).
- **Option D (Incorrect):** Cell 13 used bag-of-words term counts + `STOP` words, while ChromaDB/FAISS used dense embeddings.

</details>

---

### 66. Question

Suppose a legal contract is formatted as a single 2,000-character paragraph containing zero blank lines (`"\n\n"`). What happens if you attempt to chunk it solely via `text.split("\n\n")`?

- [ ] **A.** It splits cleanly into five 400-character chunks automatically
- [ ] **B.** It returns a list containing 1 single 2,000-character chunk, failing to break the large block into smaller pieces
- [ ] **C.** It falls back recursively to sentence and word boundaries
- [ ] **D.** It removes all punctuation marks and returns 2,000 single-character chunks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python's `str.split("\n\n")` has no `chunk_size` limit and only splits where `"\n\n"` appears.
- **Option B (Correct):** Without any `"\n\n"` separator in the string, `text.split("\n\n")` returns `[text]`, a single 2,000-character chunk. (By contrast, `RecursiveCharacterTextSplitter` falls back to `"\n"`, `" "`, and characters.)
- **Option C (Incorrect):** Recursive fallback is a feature of `RecursiveCharacterTextSplitter`, not plain `str.split("\n\n")`.
- **Option D (Incorrect):** `str.split("\n\n")` does not strip punctuation or split every character.

</details>

---

### 67. Question

In the Notes' 761-character CloudNote excerpt, `text.split("\n")` produced 19 pieces while `text.split("\n\n")` produced 6 pieces. Why is splitting solely by `"\n"` often undesirable for multi-line documents?

- [ ] **A.** Single newlines often separate individual lines or headings from their body sentences, creating tiny isolated lines (including empty strings `""` between blank lines) instead of cohesive chunks
- [ ] **B.** `text.split("\n")` raises an error whenever a document contains more than 10 lines
- [ ] **C.** `text.split("\n")` converts all text to uppercase
- [ ] **D.** Splitting on `"\n"` removes all numbers such as `20,000`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the 761-character excerpt, splitting on `"\n"` produces 19 fragments including standalone headings like `"Section 1: Eligibility"` and empty strings `""` where double newlines `\n\n` occur.
- **Option B (Incorrect):** `str.split("\n")` handles arbitrary numbers of lines without error.
- **Option C (Incorrect):** `str.split()` does not alter character casing.
- **Option D (Incorrect):** Numeric characters are unaffected by splitting on `"\n"`.

</details>

---

### 68. Question

CloudNote updates its HR policy file `cloudnote_remote_work_policy.txt` to raise the home office stipend from 20,000 rupees to 25,000 rupees. If the company forgets to re-run the offline pipeline, what will its live RAG chatbot answer when asked about the stipend?

- [ ] **A.** It will automatically answer 25,000 rupees because ChromaDB reads the `.txt` file on every query
- [ ] **B.** It will still retrieve the old stored chunk stating 20,000 rupees until the updated document is re-chunked, re-embedded, and updated in the vector store
- [ ] **C.** FAISS will automatically detect the file edit on disk and re-normalize the vectors
- [ ] **D.** The LLM will reject the prompt with a stale-file exception

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Vector databases store a snapshot of the chunk texts and embeddings added during the offline stage; they do not watch raw `.txt` files dynamically.
- **Option B (Correct):** Because the offline stage runs ahead of time and stores original chunk text inside the vector store, edits to source files require re-running chunking, embedding, and indexing.
- **Option C (Incorrect):** FAISS operates strictly on in-memory vectors supplied by your code and has no awareness of `.txt` files on disk.
- **Option D (Incorrect):** The LLM has no access to the filesystem and simply reads whatever stale chunk text is retrieved.

</details>

---

### 69. Question

Which statements accurately describe sorting retrieval results across the notebook's three search implementations? Select every correct statement.

- [ ] **A.** In Cell 13's keyword retriever, `scores.sort(key=lambda x: -x[1])` sorts descending so higher cosine similarity ranks first
- [ ] **B.** In Cell 10's FAISS `IndexFlatIP` search on unit vectors, `Scores: [[0.49059582, 0.3967026, 0.33224264]]` are ordered highest-to-lowest similarity
- [ ] **C.** In Pre-Read Section B's ChromaDB cosine distance output (`0.2535, 0.2626, 0.2743, 0.3574`), results are ordered lowest-to-highest distance
- [ ] **D.** In ChromaDB cosine distance, a score of `0.95` represents a stronger semantic match than a score of `0.15`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Negating `x[1]` in `scores.sort(key=lambda x: -x[1])` places the highest cosine similarity (`0.3311`) at index 0.
- **Option B (Correct):** `IndexFlatIP` maximizes inner product (cosine similarity for unit vectors), returning `0.4906`, `0.3967`, `0.3322` in descending order.
- **Option C (Correct):** ChromaDB minimizes cosine distance (`1 - cosine_similarity`), returning `0.2535` first and `0.3574` last.
- **Option D (Incorrect):** Under cosine distance, `0.15` (`similarity = 0.85`) is far closer/more similar than `0.95` (`similarity = 0.05`).

</details>

---

### 70. Question

In Pre-Read Section E, suppose a third document is added with `{"tier": "standard"}`, and a query specifies `where={"tier": "enterprise"}` when zero documents carry `"enterprise"`. What happens?

- [ ] **A.** ChromaDB ignores the `where` filter and returns `"standard"` and `"premium"` documents instead
- [ ] **B.** No documents satisfy the `where` filter, so zero matching documents are returned for `"enterprise"`
- [ ] **C.** ChromaDB mutates `"premium"` metadata to `"enterprise"` automatically
- [ ] **D.** ChromaDB switches to `IndexFlatIP` in FAISS

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** ChromaDB never bypasses a `where` filter when no records match.
- **Option B (Correct):** As demonstrated in Section E, ChromaDB filters strictly by metadata before/alongside semantic ranking; with 0 matching documents, 0 documents match `"enterprise"`.
- **Option C (Incorrect):** Queries are read-only and never mutate stored metadata.
- **Option D (Incorrect):** ChromaDB never switches to FAISS.

</details>

---

### 71. Question

Consider Cell 2 of `Chunking, Vector Stores & Retrieval.ipynb`:

```python
with open("cloudnote_remote_work_policy.txt") as f:
    text = f.read()

print("Total characters:", len(text))
print(text[:120])
```

What exact total character count is printed by `len(text)`?

- [ ] **A.** `761`
- [ ] **B.** `10`
- [ ] **C.** `2426`
- [ ] **D.** `384`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `761` is the character length of the shortened excerpt in the Notes, not the full `.txt` file in Cell 2.
- **Option B (Incorrect):** `10` is the number of chunks produced in Cell 3, not the character length of `text`.
- **Option C (Correct):** Cell 2's recorded output prints `Total characters: 2426`.
- **Option D (Incorrect):** `384` is the embedding vector dimension of `all-MiniLM-L6-v2`.

</details>

---

### 72. Question

Inspect Cell 3 of the notebook and its recorded output:

```python
splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=60)
chunks = splitter.split_text(text)

print("Number of chunks:", len(chunks))
for i, c in enumerate(chunks):
    print(f"--- chunk {i} (length {len(c)}) ---")
```

```rust
Number of chunks: 10
--- chunk 0 (length 379) ---
--- chunk 1 (length 397) ---
--- chunk 2 (length 91) ---
--- chunk 3 (length 391) ---
--- chunk 4 (length 81) ---
--- chunk 5 (length 399) ---
--- chunk 6 (length 78) ---
--- chunk 7 (length 366) ---
--- chunk 8 (length 389) ---
--- chunk 9 (length 71) ---
```

Which statements accurately explain this output? Select every correct statement.

- [ ] **A.** Every chunk has length `≤ 400` characters (`chunk_size=400`)
- [ ] **B.** Shorter chunks such as `chunk 2` (`91`), `chunk 4` (`81`), `chunk 6` (`78`), and `chunk 9` (`71`) represent leftover text at the end of sections or the document
- [ ] **C.** `chunks` is a Python `list` indexed from `0` through `9`
- [ ] **D.** `chunk 5` has length `399` because `RecursiveCharacterTextSplitter` dropped the `chunk_overlap=60` parameter silently

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Looking at all 10 lengths (`379, 397, 91, 391, 81, 399, 78, 366, 389, 71`), the maximum is `399 ≤ 400`.
- **Option B (Correct):** As explained in the Notes, when a section ends (or at the end of the file), the remaining characters become a shorter trailing chunk rather than merging across distinct sections.
- **Option C (Correct):** `enumerate(chunks)` runs from `i = 0` to `i = 9`, confirming 10 zero-indexed elements.
- **Option D (Incorrect):** `chunk_overlap=60` was applied when splitting long sections (such as splitting Section 4 into chunk 5 and chunk 6), while keeping each chunk `≤ chunk_size=400`.

</details>

---

### 73. Question

In Cells 5 and 6 of the notebook, `text` (the 2,426-character handbook) is split twice with `chunk_overlap=0`: first with `chunk_size=400`, and second with `chunk_size=120`. What exact chunk counts are printed by Cell 5 and Cell 6 respectively?

- [ ] **A.** `3` and `24`
- [ ] **B.** `10` and `24`
- [ ] **C.** `10` and `204`
- [ ] **D.** `6` and `10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `3` is the chunk count on the 761-character Notes excerpt at `chunk_size=400`, not on the full 2,426-character handbook in Cell 5.
- **Option B (Correct):** Cell 5 outputs `Number of chunks (no overlap): 10`, and Cell 6 (`chunk_size=120, chunk_overlap=0`) outputs `Number of chunks (no overlap): 24`.
- **Option C (Incorrect):** `204` comes from `chunk_size ≈ 20` in the Notes table, not `chunk_size=120`.
- **Option D (Incorrect):** Neither Cell 5 nor Cell 6 prints `6`.

</details>

---

### 74. Question

Examine Cell 7 of the notebook:

```python
client = chromadb.Client()
collection = client.create_collection(name="cloudnote_handbook")

collection.add(
    documents=chunks,
    ids=[f"chunk_{i}" for i in range(len(chunks))],
)

results = collection.query(
    query_texts=["How much is the internet reimbursement for remote employees?"],
    n_results=3,
)
print(results["documents"])
```

Which statements about this code and its output are true? Select every correct statement.

- [ ] **A.** The assigned IDs are `"chunk_0"` through `"chunk_9"`, giving each chunk a unique string identifier as required by ChromaDB
- [ ] **B.** `results["documents"]` is a nested list of shape `1 × 3` (a list containing 1 list of 3 document strings) because `query_texts` contains 1 query string
- [ ] **C.** The first string in `results["documents"][0]` starts with `"Section 3 - Equipment and Expenses."`
- [ ] **D.** `collection.add()` fails unless you manually pass `embeddings=model.encode(chunks)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `len(chunks)` is 10, so `[f"chunk_{i}" for i in range(10)]` generates `"chunk_0"` through `"chunk_9"`.
- **Option B (Correct):** Cell 7's output is `[['Section 3 - ...', 'CloudNote Employee Handbook: ...', 'Section 5 - ...']]`, a outer list of length 1 (one per query in `query_texts`) holding 3 strings (`n_results=3`).
- **Option C (Correct):** The top returned chunk is Section 3, which describes the 20,000-rupee stipend and 1,500-rupee monthly internet reimbursement.
- **Option D (Incorrect):** When no custom `embedding_function` is provided, ChromaDB uses its built-in embedding model automatically during `add()` and `query()`.

</details>

---

### 75. Question

In Cell 10, `query_embedding = model.encode(["How much is the internet reimbursement for remote employees?"])` produces an array whose shape (Cell 11) is `(1, 384)`. In Cell 12, the author runs `query_embedding[:5]`. What does `query_embedding[:5]` actually return?

- [ ] **A.** Only the first 5 floating-point dimensions of the embedding vector
- [ ] **B.** The entire `(1, 384)` 2D array (all 384 values), because slicing `[:5]` slices axis 0 (which only has 1 row), rather than `query_embedding[0, :5]`
- [ ] **C.** An `IndexError` because `5` exceeds the number of rows `1`
- [ ] **D.** A 1D NumPy array of shape `(5,)` containing the top 5 chunk indices

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** To slice the first 5 dimensions of row 0, one must write `query_embedding[0, :5]` or `query_embedding[0][:5]`.
- **Option B (Correct):** As shown in Cell 12's actual output, `query_embedding[:5]` slices along axis 0 (rows). Since `query_embedding` has shape `(1, 384)`, `[:5]` safely returns the entire `(1, 384)` array of all 384 floats!
- **Option C (Incorrect):** Python/NumPy slicing `[:5]` on a length-1 axis never raises `IndexError`; it simply stops at the end of axis 0.
- **Option D (Incorrect):** `query_embedding` holds float embedding values, not integer chunk indices.

</details>

---
### 76. Question

Examine the FAISS indexing block from Cell 10 of the notebook:

```python
chunk_embeddings = model.encode(chunks)  # 10 chunks, all-MiniLM-L6-v2
dimension = chunk_embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)

normalized = chunk_embeddings / np.linalg.norm(chunk_embeddings, axis=1, keepdims=True)
index.add(normalized)
```

Which statements about the state of the objects after this block finishes are true? Select every correct statement.

- [ ] **A.** `dimension` equals `384`
- [ ] **B.** `normalized.shape` equals `(10, 384)`
- [ ] **C.** `index.ntotal` equals `10`
- [ ] **D.** Every row vector in `normalized` has an L2 norm equal to `384.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `all-MiniLM-L6-v2` outputs 384-dimensional embeddings, so `chunk_embeddings.shape` is `(10, 384)` and `dimension = 384`.
- **Option B (Correct):** Dividing by `(10, 1)` norms preserves the `(10, 384)` shape.
- **Option C (Correct):** `index.add(normalized)` inserts all 10 normalized chunk vectors into `index`, so `index.ntotal` is `10`.
- **Option D (Incorrect):** Normalizing divides each row by its L2 norm, making each row's L2 norm equal `1.0`, not `384.0`.

</details>

---

### 77. Question

In Cell 10 of the notebook, running the FAISS query block prints:

```rust
Top chunk indices: [[3 0 7]]
Scores: [[0.49059582 0.3967026  0.33224264]]
```

Even though the code unpacked the first return value into a variable named `distances` (`distances, indices = index.search(query_normalized, k=3)`), what do those three numbers (`0.4906`, `0.3967`, `0.3322`) actually represent?

- [ ] **A.** Cosine distances (`1 - cosine_similarity`), where smaller values indicate better matches
- [ ] **B.** Cosine similarities (via normalized inner product in `IndexFlatIP`), where higher values indicate stronger matches
- [ ] **C.** Character counts of chunks 3, 0, and 7 divided by 1,000
- [ ] **D.** Raw unnormalized Euclidean L2 distances

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cosine distance would be `1 - 0.4906 = 0.5094` and sorted ascending; here `0.4906 > 0.3967 > 0.3322` is sorted descending.
- **Option B (Correct):** `faiss.IndexFlatIP` returns inner products; because both `normalized` and `query_normalized` are unit vectors, the inner products equal cosine similarities (`higher = more similar`). Calling the variable `distances` is just a naming carryover from generic FAISS examples (`Pre-Read` names it `similarities`).
- **Option C (Incorrect):** Chunk 3 has 391 chars, chunk 0 has 379, and chunk 7 has 366—none match `0.4906, 0.3967, 0.3322`.
- **Option D (Incorrect):** `IndexFlatIP` computes inner product (`IP`), not Euclidean distance (`IndexFlatL2`).

</details>

---

### 78. Question

In Cell 10 of the notebook, `query_embedding = model.encode(["How much is the internet reimbursement for remote employees?"])` wraps the query string in a list `[...]` before calling `np.linalg.norm(query_embedding, axis=1, keepdims=True)`. What happens if you accidentally pass the bare string `model.encode("How much is the internet reimbursement...")` without brackets and keep `axis=1`?

- [ ] **A.** `model.encode(str)` returns a 1D array of shape `(384,)`, causing `np.linalg.norm(..., axis=1)` to fail with `AxisError: axis 1 is out of bounds for array of dimension 1`
- [ ] **B.** `model.encode(str)` automatically pads the array to shape `(10, 384)`
- [ ] **C.** `faiss.IndexFlatIP` accepts the 1D `(384,)` array directly in `index.search()` without error
- [ ] **D.** `np.linalg.norm` switches `axis=1` to `axis=0` silently

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `SentenceTransformer.encode("a single string")` returns a 1D `(384,)` array, whereas passing a list `["..."]` returns a 2D `(1, 384)` array. Calling `np.linalg.norm(..., axis=1)` on a 1D array raises `AxisError` because only axis 0 exists.
- **Option B (Incorrect):** `encode()` returns `(384,)` for a single string, never `(10, 384)`.
- **Option C (Incorrect):** Even before `index.search()` (which also requires a 2D `(n_queries, d)` array), `np.linalg.norm(..., axis=1)` fails.
- **Option D (Incorrect):** NumPy never silently substitutes `axis=0` when `axis=1` is out of bounds.

</details>

---

### 79. Question

Inspect the `tokenize` function from Cell 13 of the notebook:

```python
STOP = {"a","the","on","in","s","of","is","to","and","for","or","an","this","that",
        "are","be","as","with","their","they"}

def tokenize(s):
    toks = re.findall(r"[a-z]+", s.lower())
    return [t for t in toks if t not in STOP]
```

What exact list is returned by `tokenize("Section 3 - Equipment and Expenses: 20,000")`?

- [ ] **A.** `['section', '3', 'equipment', 'and', 'expenses', '20', '000']`
- [ ] **B.** `['section', 'equipment', 'expenses']`
- [ ] **C.** `['Section', 'Equipment', 'Expenses']`
- [ ] **D.** `['section', 'equipment', 'and', 'expenses']`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The regex `r"[a-z]+"` matches only lowercase ASCII letters, excluding digits `'3'`, `'20'`, `'000'`, and `'and'` is removed by `STOP`.
- **Option B (Correct):** `.lower()` turns the text to `"section 3 - equipment and expenses: 20,000"`; `re.findall(r"[a-z]+", ...)` extracts `['section', 'equipment', 'and', 'expenses']`; filtering `t not in STOP` removes `'and'`, returning `['section', 'equipment', 'expenses']`.
- **Option C (Incorrect):** `s.lower()` converts all tokens to lowercase.
- **Option D (Incorrect):** `'and'` is present in `STOP`, so it is filtered out.

</details>

---

### 80. Question

Consider how `vocab` is constructed in Cell 13 of the notebook:

```python
vocab = sorted(set(w for c in chunks for w in tokenize(c)))
```

Which statements accurately describe `vocab`? Select every correct statement.

- [ ] **A.** `vocab` contains every unique non-stop-word alphabetic token appearing across the 10 `chunks`, sorted alphabetically
- [ ] **B.** None of the words in `STOP` (such as `"the"`, `"for"`, `"and"`) appear in `vocab`
- [ ] **C.** Every word in `vocab` is lowercase and contains only letters `a–z`
- [ ] **D.** `vocab` includes words that appear only in `query` and never appear in any chunk

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The comprehension iterates over every chunk `c` in `chunks`, extracts `tokenize(c)`, deduplicates with `set(...)`, and sorts alphabetically with `sorted(...)`.
- **Option B (Correct):** `tokenize(c)` filters out every token in `STOP` before building `vocab`.
- **Option C (Correct):** `re.findall(r"[a-z]+", s.lower())` guarantees lowercase alphabetic tokens only.
- **Option D (Incorrect):** `vocab` is built exclusively from `chunks`, not from `query`.

</details>

---

### 81. Question

Look at `vectorize(s)` in Cell 13 of the notebook:

```python
def vectorize(s):
    toks = tokenize(s)
    return np.array([toks.count(w) for w in vocab], dtype=float)
```

If `vocab` is `['approved', 'home', 'office', 'remote', 'stipend']` and a chunk `c` after `tokenize(c)` yields `['remote', 'approved', 'remote', 'stipend']`, what array does `vectorize(c)` return?

- [ ] **A.** `array([1., 0., 0., 1., 1.])`
- [ ] **B.** `array([1., 0., 0., 2., 1.])`
- [ ] **C.** `array([2., 1., 1., 0., 1.])`
- [ ] **D.** `array([0.25, 0., 0., 0.5, 0.25])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `toks.count('remote')` is `2`, not binary `1`—this is term-frequency (count) vectorization, not binary one-hot encoding.
- **Option B (Correct):** Iterating over `vocab`: `'approved'` -> 1, `'home'` -> 0, `'office'` -> 0, `'remote'` -> 2, `'stipend'` -> 1, cast as `float`.
- **Option C (Incorrect):** The counts do not align with the order of words in `vocab`.
- **Option D (Incorrect):** `vectorize(s)` returns raw counts, not normalized term frequencies.

</details>

---

### 82. Question

Inspect the output recorded in Cell 13 of the notebook for the bag-of-words keyword search on `query = "How much is the internet reimbursement for remote employees?"`:

```rust
7 0.3311 Section 5 - Performance Review for Remote Staff. Remote empl
0 0.2849 CloudNote Employee Handbook: Remote Work Policy  Section 1 -
3 0.2747 Section 3 - Equipment and Expenses. CloudNote provides a one
5 0.2425 Section 4 - Working Hours and Availability. Remote employees
8 0.2041 Section 6 - Revoking Remote Status. CloudNote reserves the r
```

Which statements accurately describe what Cell 13 produced? Select every correct statement.

- [ ] **A.** Only the top 5 of the 10 chunks were printed because the loop sliced `scores[:5]`
- [ ] **B.** Chunk `7` (Section 5) ranked first with cosine similarity `0.3311`, outranking Chunk `3` (Section 3, `0.2747`)
- [ ] **C.** The string preview for each chunk was truncated to at most 60 characters with newline characters replaced by spaces
- [ ] **D.** Chunk `3` ranked first in Cell 13 just as it did in ChromaDB and FAISS

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `for i, s in scores[:5]:` prints the top 5 tuples from the 10-element `scores` list.
- **Option B (Correct):** As shown in the output and discussed in the Notes, Chunk 7 scored `0.3311` (rank 1) while Chunk 3 scored `0.2747` (rank 3).
- **Option C (Correct):** `chunks[i][:60].replace(chr(10), " ")` slices the first 60 characters and turns `\n` (`chr(10)`) into `" "`.
- **Option D (Incorrect):** Chunk 3 ranked first in semantic search (ChromaDB and FAISS), whereas it ranked third (`0.2747`) in Cell 13's keyword search.

</details>

---

### 83. Question

In Cell 13 and Cell 15, the print statement formats each chunk preview using `chunks[i][:60].replace(chr(10), " ")`. Why is `.replace(chr(10), " ")` applied here?

- [ ] **A.** `chr(10)` is the newline character `'\n'`; replacing it with a space keeps each chunk's preview on a single clean output line
- [ ] **B.** `chr(10)` deletes the 10th character of every chunk to match `len(chunks) == 10`
- [ ] **C.** `chr(10)` converts uppercase letters to lowercase before cosine similarity is computed
- [ ] **D.** `chr(10)` removes stop words from the printed preview

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** ASCII/Unicode code point `10` is `'\n'`. For example, Chunk 0 contains `"\n\n"` after the title, so replacing `chr(10)` with `" "` produces `"CloudNote Employee Handbook: Remote Work Policy  Section 1 -"`.
- **Option B (Incorrect):** `chr(10)` is a character value (`'\n'`), not a string index.
- **Option C (Incorrect):** Case conversion is handled inside `tokenize()`, not `replace(chr(10), " ")`.
- **Option D (Incorrect):** Stop words are unaffected by `replace(chr(10), " ")`.

</details>

---

### 84. Question

Examine Cell 14 of the notebook:

```python
vectorstore = Chroma.from_texts(chunks, embeddings)
retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3, "fetch_k": 8, "lambda_mult": 0.5},
)
relevant_chunks = retriever.invoke("How much is the internet reimbursement for remote employees?")
for i, doc in enumerate(relevant_chunks):
    print(f"Result {i+1}:\n{doc.page_content}\n")
```

What type of object is each element `doc` in `relevant_chunks`, and how is its text accessed?

- [ ] **A.** Each `doc` is a plain Python string accessed directly as `doc[0]`
- [ ] **B.** Each `doc` is a LangChain `Document` object whose text is accessed via the `.page_content` attribute
- [ ] **C.** Each `doc` is a NumPy array of shape `(384,)` decoded via `doc.tolist()`
- [ ] **D.** Each `doc` is a ChromaDB dictionary accessed via `doc["documents"][0]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Plain Python strings do not have a `.page_content` attribute.
- **Option B (Correct):** LangChain's `VectorStoreRetriever.invoke()` returns a `list` of `Document` objects, where `doc.page_content` holds the chunk text (as also seen in Pre-Read Section D).
- **Option C (Incorrect):** `retriever.invoke()` returns retrieved documents, not raw embedding arrays.
- **Option D (Incorrect):** Native `chromadb` `collection.query()` returns a dict with `"documents"`, whereas LangChain's `Chroma` retriever returns `Document` objects.

</details>

---

### 85. Question

In Cell 14, `chunks` contains 10 chunks, and the MMR retriever is configured with `search_kwargs={"k": 3, "fetch_k": 8, "lambda_mult": 0.5}`. What happens during `retriever.invoke(...)`?

- [ ] **A.** It fetches the top 8 chunks most similar to the query, runs MMR re-ranking with `lambda_mult=0.5`, and returns 3 diverse chunks
- [ ] **B.** It fetches 3 chunks first and then expands the output to 8 chunks
- [ ] **C.** It skips 2 chunks at random and returns 8 chunks
- [ ] **D.** It raises an error because `fetch_k=8` is smaller than `len(chunks)=10`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `fetch_k=8` selects the top 8 similarity candidates from the 10-chunk store, and MMR iteratively selects `k=3` chunks balancing relevance and diversity (`lambda_mult=0.5`).
- **Option B (Incorrect):** `k=3` is the final output count; `fetch_k=8` is the larger initial candidate pool.
- **Option C (Incorrect):** Candidate fetching is similarity-based, not random skipping.
- **Option D (Incorrect):** `fetch_k` is supposed to be `≤` the corpus size (and `≥ k`); `8 ≤ 10` is completely valid.

</details>

---

### 86. Question

Look at the fill-in-the-blank starter block from Cell 15 of the notebook:

```python
with open("cloudnote_remote_work_policy.txt") as f:
    text = f.read()

splitter = RecursiveCharacterTextSplitter(chunk_size=___, chunk_overlap=___)
chunks = splitter.split_text(___)
print("Number of chunks:", ___)
```

To reproduce the 10-chunk split from Cell 3, which replacements belong in the four blanks in order? Select every correct statement about filling those blanks.

- [ ] **A.** The first two blanks take integer hyperparameters such as `400` and `60`
- [ ] **B.** The third blank inside `splitter.split_text(___)` must be `text`
- [ ] **C.** The fourth blank inside `print("Number of chunks:", ___)` must be `len(chunks)`
- [ ] **D.** The third blank must be `f` (the closed file handle) rather than `text`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Passing `chunk_size=400, chunk_overlap=60` reproduces Cell 3's 10 chunks.
- **Option B (Correct):** `split_text()` accepts the string variable `text` read from the file.
- **Option C (Correct):** `len(chunks)` prints the integer count of chunks (`10`).
- **Option D (Incorrect):** Outside the `with` block, `f` is a closed `TextIOWrapper`, not a string; `split_text(f)` would raise a `TypeError`.

</details>

---

### 87. Question

Look at the second half of the fill-in-the-blank exercise in Cell 15 of the notebook:

```python
chunk_vectors = [vectorize(c) for c in ___]

def retrieve(query, top_k=3):
    qvec = ___
    scores = [(i, round(cosine_similarity(___, ___), 4)) for i in range(len(chunks))]
    scores.sort(key=lambda x: -x[1])
    return scores[:___]
```

Which blank completions correctly implement the keyword retriever matching Cell 13? Select every correct statement.

- [ ] **A.** `chunk_vectors = [vectorize(c) for c in chunks]`
- [ ] **B.** `qvec = vectorize(query)`
- [ ] **C.** Inside `cosine_similarity(___, ___)`, passing `qvec` and `chunk_vectors[i]` computes each chunk's similarity to the query
- [ ] **D.** `return scores[:3]` hardcoded instead of `return scores[:top_k]` works correctly even if a caller passes `top_k=5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Iterating `for c in chunks` vectorizes every chunk in the list.
- **Option B (Correct):** `vectorize(query)` converts the incoming `query` string into the same `vocab`-aligned bag-of-words vector.
- **Option C (Correct):** `cosine_similarity(qvec, chunk_vectors[i])` compares the query vector against the `i`-th chunk vector.
- **Option D (Incorrect):** Hardcoding `scores[:3]` ignores the `top_k` parameter whenever a caller requests a different value such as `top_k=5`.

</details>

---

### 88. Question

In Cell 15, suppose a student completes `retrieve(query, top_k=3)` accurately except they forget to replace `scores[:___]` with `scores[:top_k]` and write `scores[:1]`. What happens when they call `retrieve("What happens if my performance declines while working remotely?", top_k=4)`?

- [ ] **A.** Python raises a `SyntaxError` because `top_k` is unused
- [ ] **B.** `retrieve` silently ignores `top_k=4` and returns only 1 tuple instead of 4
- [ ] **C.** `retrieve` returns 4 tuples anyway because `top_k=4` overrides list slicing
- [ ] **D.** `scores.sort()` reverses into ascending order

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Unused function parameters do not raise a `SyntaxError` in Python.
- **Option B (Correct):** Slicing `scores[:1]` hardcodes a length-1 slice regardless of the argument passed to `top_k`.
- **Option C (Incorrect):** Python does not override explicit slice bounds with an unused parameter.
- **Option D (Incorrect):** The sort key `-x[1]` is unaffected by the final slice.

</details>

---

### 89. Question

Consider the Pre-Read Section A code and its exact printed output:

```python
document = """Our return policy allows customers to return any item within 30 days of purchase for a full refund. Items must be unused and in their original packaging. Refunds are processed within 5-7 business days after we receive the returned item."""

splitter_with_overlap = RecursiveCharacterTextSplitter(chunk_size=150, chunk_overlap=30)
chunks_overlap = splitter_with_overlap.split_text(document)
```

```rust
WITH overlap=30:
  [Our return policy allows customers to return any item within 30 days of purchase for a full refund. Items must be unused and in their original]
  [unused and in their original packaging. Refunds are processed within 5-7 business days after we receive the returned item.]
```

Why is the repeated substring `"unused and in their original"` 28 characters long rather than exactly 30 characters?

- [ ] **A.** `RecursiveCharacterTextSplitter` respects word boundaries when backing up for overlap so it does not slice the word `"be"` or `"in"` in half
- [ ] **B.** Python's `len()` subtracts 2 characters for the brackets `[` and `]`
- [ ] **C.** `chunk_overlap=30` actually subtracts 2 internally as a fixed bug in LangChain
- [ ] **D.** The string `"unused and in their original"` contains two invisible tabs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The splitter splits on spaces (`" "`) first. Including the preceding `"be "` would make the overlap 31 characters (`> chunk_overlap=30`), so the largest clean word-aligned overlap `≤ 30` is `"unused and in their original"` (28 characters).
- **Option B (Incorrect):** Brackets `[` and `]` are only added by the `print(f"  [{c}]")` statement, not stored in `c`.
- **Option C (Incorrect):** There is no `-2` subtraction; it simply enforces `≤ 30` on word boundaries.
- **Option D (Incorrect):** There are no hidden tabs in that substring.

</details>

---

### 90. Question

In Pre-Read Section B, examine how ChromaDB query results are unpacked:

```python
results = collection.query(query_texts=["how do I get my money back for something I bought?"], n_results=4)
for doc, dist in zip(results["documents"][0], results["distances"][0]):
    print(f"  {round(dist,4)}: {doc}")
```

Why is `[0]` required after both `results["documents"]` and `results["distances"]`?

- [ ] **A.** Because `collection.query()` accepts a list of queries (`query_texts=[...]`) and returns a 2D outer list with one inner list per query; `[0]` selects the results for the first (and only) query
- [ ] **B.** Because `[0]` converts cosine distance into cosine similarity
- [ ] **C.** Because ChromaDB always duplicates every document twice at index `0` and index `1`
- [ ] **D.** Because `zip()` only accepts integers, not lists

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Passing 1 query inside `query_texts=[...]` yields `results["documents"]` as `[[doc0, doc1, doc2, doc3]]` and `results["distances"]` as `[[d0, d1, d2, d3]]`. Indexing `[0]` unwraps the inner list for query 0.
- **Option B (Incorrect):** Indexing `[0]` does not alter distance values.
- **Option C (Incorrect):** Index `0` corresponds to query 0 in the batch, not duplicate documents.
- **Option D (Incorrect):** `zip()` iterates over sequences/lists, not integers.

</details>

---

### 91. Question

In Pre-Read Section B, `client.create_collection(...)` includes the argument `metadata={"hnsw:space": "cosine"}`. What does this configuration specify?

- [ ] **A.** It tells ChromaDB's HNSW vector index to measure distance using cosine distance rather than the default squared L2 distance
- [ ] **B.** It restricts metadata queries to documents containing the word `"cosine"`
- [ ] **C.** It switches ChromaDB from dense embeddings to `STOP`-word bag-of-words vectors
- [ ] **D.** It sets `chunk_overlap` to `0` automatically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"hnsw:space": "cosine"` configures ChromaDB's HNSW index space to cosine distance (`1 - cosine_similarity`), which directly matches `1 - IndexFlatIP(normalized)` in Section C.
- **Option B (Incorrect):** `metadata` on `create_collection` sets collection-level index settings, not document filter keywords.
- **Option C (Incorrect):** The collection still uses `SpacyEmbeddingFunction`.
- **Option D (Incorrect):** Collection creation has no knowledge of text chunking overlap.

</details>

---

### 92. Question

Examine the FAISS query code in Pre-Read Section C:

```python
query_vec = nlp(query).vector.reshape(1, -1).astype("float32")
faiss.normalize_L2(query_vec)

similarities, indices = index.search(query_vec, 4)
for sim, idx in zip(similarities[0], indices[0]):
    print(f"  {round(float(sim),4)}: {documents[idx]}")
```

Which statements accurately describe this snippet? Select every correct statement.

- [ ] **A.** Both `similarities` and `indices` have shape `(1, 4)` because 1 query searched for top `k=4` matches
- [ ] **B.** `similarities[0]` and `indices[0]` extract the 4 scores and 4 integer positions for query 0
- [ ] **C.** `documents[idx]` is needed because FAISS returns integer positions (`idx`) rather than document text
- [ ] **D.** `round(float(sim), 4)` converts cosine distance into cosine similarity

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `query_vec` has 1 row and `k=4`, so `index.search` returns `(1, 4)` arrays for `similarities` and `indices`.
- **Option B (Correct):** Indexing `[0]` gives the 1D length-4 arrays for the first query.
- **Option C (Correct):** FAISS stores no strings; `documents[idx]` looks up the original text by integer index.
- **Option D (Incorrect):** `sim` is already a cosine similarity (from normalized `IndexFlatIP`); `round(float(sim), 4)` merely casts NumPy `float32` to Python `float` and rounds to 4 decimals.

</details>

---

### 93. Question

In Pre-Read Section D, both `similarity_retriever` (`search_type="similarity", k=2`) and `mmr_retriever` (`search_type="mmr", k=2, fetch_k=4`) query the same 4-document Chroma store for `"how do I get my money back for something I bought?"`. Look at the output:

```rust
VectorStoreRetriever, search_type='similarity':
  You may return a purchased item for a full refund within 30 days.
  Customers can return any item within 30 days of purchase for a full refund.

VectorStoreRetriever, search_type='mmr':
  You may return a purchased item for a full refund within 30 days.
  Exchanges for a different size or color are allowed within 14 days of purchase.
```

Why did Result 1 remain identical in both outputs while Result 2 changed?

- [ ] **A.** MMR always selects the highest-relevance candidate first (`Result 1`), and then penalizes the second 30-day refund sentence for being nearly identical to Result 1, promoting the diverse exchange-policy chunk into slot 2
- [ ] **B.** `fetch_k=4` excluded the second 30-day refund sentence before MMR ran
- [ ] **C.** `similarity_retriever` sorted alphabetically while `mmr_retriever` sorted by string length
- [ ] **D.** Chroma deleted the second document after `similarity_retriever.invoke()` finished

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** On the first pick, there are no previously selected documents, so MMR picks the single most relevant document (matching similarity search). On the second pick, MMR balances query relevance against similarity to Result 1, swapping out the near-duplicate refund sentence for the exchange chunk.
- **Option B (Incorrect):** With 4 total documents and `fetch_k=4`, all 4 candidates were in the pool.
- **Option C (Incorrect):** Both use vector embeddings and semantic similarity (with MMR adding diversity).
- **Option D (Incorrect):** Retrievers perform read-only queries and do not delete stored documents.

</details>

---

### 94. Question

Inspect the metadata indexing code in Pre-Read Section E:

```python
documents = [
    "Customers can return any item within 30 days of purchase for a full refund.",
    "Premium members can return any item within 60 days of purchase for a full refund.",
]
collection.add(
    documents=documents,
    metadatas=[{"tier": "standard"}, {"tier": "premium"}],
    ids=["doc0", "doc1"],
)
```

Which statements about `collection.add()` here are true? Select every correct statement.

- [ ] **A.** `documents`, `metadatas`, and `ids` are aligned positionally (`doc0` gets `"standard"`, `doc1` gets `"premium"`)
- [ ] **B.** All three lists (`documents`, `metadatas`, `ids`) have length 2
- [ ] **C.** Querying with `where={"tier": "premium"}` filters directly on the `"tier"` key stored inside `metadatas`
- [ ] **D.** Passing `metadatas` disables ChromaDB from computing embeddings for `documents`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Positional alignment binds `documents[i]`, `metadatas[i]`, and `ids[i]` into a single record.
- **Option B (Correct):** Each list has 2 entries matching the 2 documents.
- **Option C (Correct):** `where={"tier": "premium"}` matches against the `"tier"` metadata field.
- **Option D (Incorrect):** ChromaDB still calls `SpacyEmbeddingFunction` to embed all documents even when `metadatas` are provided.

</details>

---

### 95. Question

In the Notes excerpt snippet, the following code runs on the 761-character handbook excerpt:

```python
lines = text.split("\n")
paragraphs = text.split("\n\n")
print(len(lines), len(paragraphs))  # 19 6
```

What is the exact value of `len(lines) + len(paragraphs)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `25`

#### Explanations:
- From the Notes code comment and verified execution on the 761-character excerpt:
  - `len(lines) = 19`
  - `len(paragraphs) = 6`
- Summing them: `19 + 6 = 25`.

</details>

---

### 96. Question

In the Notes excerpt snippet, splitting the 761-character CloudNote excerpt with `RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=60)` produces `chunks` with `[len(chunk) for chunk in chunks]` equal to `[243, 320, 193]`. What is the exact total character count returned by `sum(len(c) for c in chunks)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `756`

#### Explanations:
- The three chunk lengths are `243`, `320`, and `193`.
- Adding them together: `243 + 320 + 193 = 756`.
- Note why `756` is slightly less than `761`: `RecursiveCharacterTextSplitter` splits at `"\n\n"` boundaries (which are stripped as separators between the 3 chunks; e.g., two `"\n\n"` breaks plus trailing newline adjustment account for the 5 characters).

</details>

---

### 97. Question

Inspect the NumPy norm and normalization verification code from the session notes:

```python
import numpy as np

vector_a = np.array([2, 3])
vector_b = np.array([1, 2, 3])

print(np.linalg.norm(vector_a) ** 2)  # 13, up to rounding
print(np.linalg.norm(vector_b) ** 2)  # 14, up to rounding

unit_vector = vector_a / np.linalg.norm(vector_a)
print(round(np.linalg.norm(unit_vector), 6))  # 1.0
```

Which statements accurately explain the printed outputs? Select every correct statement.

- [ ] **A.** `np.linalg.norm(vector_a)` equals `√(2² + 3²) = √13`, so squaring it yields `13` (up to floating-point rounding)
- [ ] **B.** `np.linalg.norm(vector_b)` equals `√(1² + 2² + 3²) = √14`, so squaring it yields `14` (up to floating-point rounding)
- [ ] **C.** `unit_vector` has components `(2/√13, 3/√13)` and L2 norm `1.0`
- [ ] **D.** `unit_vector` has `np.sum(unit_vector) == 1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `2² + 3² = 4 + 9 = 13`, so `‖vector_a‖² = 13`.
- **Option B (Correct):** `1² + 2² + 3² = 1 + 4 + 9 = 14`, so `‖vector_b‖² = 14`.
- **Option C (Correct):** Dividing `vector_a` by `√13` scales its Euclidean norm to `(2/√13)² + (3/√13)² = (4 + 9)/13 = 1.0`.
- **Option D (Incorrect):** `2/√13 + 3/√13 = 5/√13 ≈ 1.3868 ≠ 1.0`; L2 normalization scales the sum of *squares* to 1, not the sum of elements.

</details>

---

### 98. Question

In the Notes hyperparameter loop on the 761-character excerpt:

```python
for size, overlap in [(400, 60), (400, 0), (20, 5)]:
    small_splitter = RecursiveCharacterTextSplitter(chunk_size=size, chunk_overlap=overlap)
    pieces = small_splitter.split_text(text)
    print(size, overlap, len(pieces))
```

What three lines are printed?

- [ ] **A.** `400 60 10`, `400 0 10`, `20 5 204`
- [ ] **B.** `400 60 3`, `400 0 3`, `20 5 51`
- [ ] **C.** `400 60 6`, `400 0 3`, `20 5 19`
- [ ] **D.** `400 60 3`, `400 0 1`, `20 5 38`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `10` and `204` are the chunk counts for the full 2,426-character handbook, not the 761-character excerpt.
- **Option B (Correct):** The Notes explicitly show the comments `# 400 60 3`, `# 400 0 3`, `# 20 5 51` for this loop on the excerpt.
- **Option C (Incorrect):** `6` and `19` are `len(paragraphs)` and `len(lines)`, not `RecursiveCharacterTextSplitter` counts here.
- **Option D (Incorrect):** `400 0` still produces 3 chunks (not 1), and `20 5` produces 51 chunks (not 38).

</details>

---

### 99. Question

In Cell 7 of the notebook, `collection.add(documents=chunks, ids=[f"chunk_{i}" for i in range(len(chunks))])` assigns IDs `"chunk_0"` through `"chunk_9"`. What mistake would break `collection.add()` if a student replaced the `ids` comprehension with `ids=["chunk" for _ in chunks]`?

- [ ] **A.** ChromaDB rejects the call because every document added to a collection must have a unique ID, not repeated identical IDs
- [ ] **B.** ChromaDB converts `"chunk"` into 384-D vectors automatically and succeeds
- [ ] **C.** `ids` must be integers `0..9`, never strings
- [ ] **D.** ChromaDB stores only `"chunk_0"` and silently deletes the `documents` list

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both Cell 7's comment (`# a unique ID per chunk, required by Chroma`) and the Notes (`each one only needs a unique ID`) emphasize that IDs must be unique per chunk. Duplicate IDs raise a `DuplicateIDError` in ChromaDB.
- **Option B (Incorrect):** `ids` are identifiers, not embedded text, and duplicate IDs fail validation.
- **Option C (Incorrect):** ChromaDB actually requires `ids` to be strings (such as `"chunk_0"`), not raw Python integers.
- **Option D (Incorrect):** Passing duplicate IDs inside a single `add()` call errors rather than silently dropping items.

</details>

---

### 100. Question

Look at Cells 7 and 8 in `Chunking, Vector Stores & Retrieval.ipynb`: Cell 7 calls `client.create_collection(name="cloudnote_handbook")`, `collection.add(...)`, and `collection.query(...)`, while Cell 8 calls ONLY `collection.query(...)`. Why did the notebook author put `collection.query(...)` in Cell 8 without repeating `client.create_collection(...)`?

- [ ] **A.** Because `client.create_collection(name="cloudnote_handbook")` raises an error if run a second time when `"cloudnote_handbook"` already exists; querying again only requires `collection.query(...)`
- [ ] **B.** Because `collection.add()` automatically deletes the collection right after Cell 7 finishes
- [ ] **C.** Because ChromaDB allows `create_collection()` only once per computer reboot
- [ ] **D.** Because Cell 8 queries FAISS instead of ChromaDB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Directly explained in the Notes ("Creating a collection that already exists also fails, and in that case you only need to re-run the query step"), Cell 8 re-runs only `collection.query(...)` against the already-populated collection.
- **Option B (Incorrect):** `collection.add()` persists the data in `collection` for subsequent queries.
- **Option C (Incorrect):** `create_collection` fails only for a duplicate collection name in the same `client` instance, not once per reboot.
- **Option D (Incorrect):** Cell 8 calls `collection.query(...)` on the ChromaDB collection.

</details>

---
### 101. Question

As illustrated in the video summary, using a fixed sliding window with `chunk_size=400` and `chunk_overlap=60` starts the second chunk (index 1) at character position `340` (`stride = 400 - 60 = 340`). Under this same fixed sliding-window schedule, at what character position does the fourth chunk (0-indexed chunk 3) begin? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1020`

#### Explanations:
- The window stride is `stride = chunk_size - chunk_overlap = 400 - 60 = 340` characters.
- Chunk 0 starts at `0 × 340 = 0`.
- Chunk 1 starts at `1 × 340 = 340`.
- Chunk 2 starts at `2 × 340 = 680`.
- Chunk 3 (the fourth chunk) starts at `3 × 340 = 1020`.

</details>

---

### 102. Question

Applying the session notes' 20 percent overlap guideline, if a developer sets `chunk_size=650` characters, how many characters should `chunk_overlap` be set to? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `130`

#### Explanations:
- The Notes specify a common guideline of 20 percent of `chunk_size`.
- `chunk_overlap = 0.20 × 650 = 130` characters.

</details>

---

### 103. Question

The full CloudNote handbook has `2,426` characters. Unlike `RecursiveCharacterTextSplitter` (which stops early at section boundaries and produces 10 chunks), suppose a naive fixed-size sliding-window splitter cuts strictly every `chunk_size=400` characters with `chunk_overlap=60` (`stride = 340`) until the end of the `2,426`-character string is covered. How many total chunks does this fixed sliding window produce? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7`

#### Explanations:
- With `chunk_size = 400` and `stride = 400 - 60 = 340`, each chunk covers `[start, min(start + 400, 2426))`:
  - Chunk 0: `[0, 400)`
  - Chunk 1: `[340, 740)`
  - Chunk 2: `[680, 1080)`
  - Chunk 3: `[1020, 1420)`
  - Chunk 4: `[1360, 1760)`
  - Chunk 5: `[1700, 2100)`
  - Chunk 6: `[2040, 2426)` (reaches the end `2426`, so splitting stops)
- Total fixed sliding-window chunks = `7`.

</details>

---

### 104. Question

In Pre-Read Section C, FAISS `IndexFlatIP` with L2-normalized vectors reports a cosine similarity of `0.7374` for `"Exchanges for a different size or color are allowed within 14 days of purchase."`. What exact cosine distance does ChromaDB (`"hnsw:space": "cosine"`) report for that same chunk and query? (Enter a number rounded to 4 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.2626`

#### Explanations:
- Cosine distance and cosine similarity satisfy `cosine_distance = 1 - cosine_similarity`.
- `1 - 0.7374 = 0.2626`, which matches ChromaDB's reported value `0.2626` in Pre-Read Section B.

</details>

---

### 105. Question

During the initial offline stage, a company indexes `12` policy documents that split into `15` chunks each. Later, `3` new policy documents are added that split into `10` chunks each. Over the following week, the online retrieval stage processes `250` user queries. Assuming every chunk and every query is embedded exactly once using the same embedding model, how many total embedding computations occur across the entire period? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `460`

#### Explanations:
- Initial offline chunk embeddings: `12 × 15 = 180`.
- Incremental document chunk embeddings: `3 × 10 = 30`.
- Online user query embeddings: `250 × 1 = 250`.
- Total embedding computations: `180 + 30 + 250 = 460`.

</details>

---

### 106. Question

Compute the Euclidean (L2) norm `‖v‖` of the 3-dimensional vector `v = (3, 4, 12)`. (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `13`

#### Explanations:
- By the Euclidean norm formula `‖v‖ = √(v₁² + v₂² + v₃²)`:
- `‖v‖ = √(3² + 4² + 12²) = √(9 + 16 + 144) = √169 = 13`.

</details>

---

### 107. Question

Two L2-normalized 3-dimensional unit vectors are `u = (0.6, 0.8, 0.0)` and `v = (0.0, 0.6, 0.8)`. What is the cosine distance `1 - cosine_similarity(u, v)` between `u` and `v`? (Enter a number rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.52`

#### Explanations:
- First verify unit length: `‖u‖ = √(0.6² + 0.8²) = √1.0 = 1.0` and `‖v‖ = √(0.6² + 0.8²) = 1.0`.
- Because both are unit vectors, `cosine_similarity(u, v) = u · v = (0.6 × 0.0) + (0.8 × 0.6) + (0.0 × 0.8) = 0.48`.
- Therefore, `cosine_distance = 1 - 0.48 = 0.52`.

</details>

---

### 108. Question

In Cell 10 of the notebook, `chunk_embeddings = model.encode(chunks)` produces a matrix of shape `(10, 384)`. How many total floating-point scalar values are stored inside `chunk_embeddings`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3840`

#### Explanations:
- The matrix has `10` rows (one per chunk) and `384` columns (one per embedding dimension).
- Total elements = `10 × 384 = 3840`.

</details>

---

### 109. Question

If `all-MiniLM-L6-v2` produces `384`-dimensional `float32` vectors (`4` bytes per float), how much raw vector memory does `faiss.IndexFlatIP(384)` hold for `1,000` chunks compared to the notebook's `10` chunks?

- [ ] **A.** `15,360` bytes for 10 chunks vs `1,536,000` bytes for 1,000 chunks
- [ ] **B.** `3,840` bytes for 10 chunks vs `384,000` bytes for 1,000 chunks
- [ ] **C.** `1,536` bytes for 10 chunks vs `153,600` bytes for 1,000 chunks
- [ ] **D.** `30,720` bytes for 10 chunks vs `3,072,000` bytes for 1,000 chunks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Each 384-D `float32` vector takes `384 × 4 = 1,536` bytes. For 10 chunks: `10 × 1,536 = 15,360` bytes. For 1,000 chunks: `1,000 × 1,536 = 1,536,000` bytes.
- **Option B (Incorrect):** `3,840` and `384,000` count the number of floats, forgetting to multiply by `4` bytes per `float32`.
- **Option C (Incorrect):** `1,536` bytes is the size of 1 chunk vector, not 10.
- **Option D (Incorrect):** `30,720` and `3,072,000` correspond to `float64` (8 bytes per float), whereas FAISS uses `float32` (4 bytes).

</details>

---

### 110. Question

Cross-check the Pre-Read's Section B (ChromaDB cosine distance) and Section C (FAISS normalized `IndexFlatIP` cosine similarity) results on the same 4 documents and query:

```rust
FAISS cosine similarities:
  doc0: 0.7465
  doc1: 0.7374
  doc2: 0.7257
  doc3: 0.6426
```

Which statements are mathematically verified? Select every correct statement.

- [ ] **A.** ChromaDB reports cosine distance `0.2535` for `doc0`, satisfying `0.2535 + 0.7465 = 1.0000`
- [ ] **B.** ChromaDB reports cosine distance `0.2743` for `doc2`, satisfying `1 - 0.7257 = 0.2743`
- [ ] **C.** ChromaDB reports cosine distance `0.3574` for `doc3`, satisfying `1 - 0.6426 = 0.3574`
- [ ] **D.** Both libraries disagree on which document ranks last (`doc3`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - 0.7465 = 0.2535`, matching Section B's top result.
- **Option B (Correct):** `1 - 0.7257 = 0.2743`, matching Section B's third result.
- **Option C (Correct):** `1 - 0.6426 = 0.3574`, matching Section B's fourth result.
- **Option D (Incorrect):** Both ChromaDB and FAISS rank the four documents in the exact same order (`doc0`, `doc1`, `doc2`, `doc3`).

</details>

---

### 111. Question

Using `RecursiveCharacterTextSplitter` on the 236-character Pre-Read return-policy document, which statements accurately describe the chunk counts and lengths across different `(chunk_size, chunk_overlap)` settings? Select every correct statement.

- [ ] **A.** `(150, 30)` yields `2` chunks of lengths `142` and `122`, sharing a 28-character overlap (`"unused and in their original"`)
- [ ] **B.** `(150, 0)` yields `2` chunks of lengths `142` and `93` with zero overlap
- [ ] **C.** `(50, 0)` yields `6` chunks where the final chunk is `"item."` (length `5`)
- [ ] **D.** `(300, 0)` yields `2` chunks of length `150` and `86`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Verified directly on the Pre-Read text: lengths `142` and `122`, with the 28-character phrase `"unused and in their original"` repeated.
- **Option B (Correct):** Without overlap, chunk 1 is `142` chars and chunk 2 starts at `"packaging."` with length `93`.
- **Option C (Correct):** At `chunk_size=50, chunk_overlap=0`, the 6th chunk is `"item."` (5 chars).
- **Option D (Incorrect):** Since `236 ≤ 300`, `(300, 0)` produces `1` single chunk of length `236`.

</details>

---

### 112. Question

Suppose an engineer mistakenly thinks `RecursiveCharacterTextSplitter(chunk_size=400)` creates 400-token chunks, when in reality 1 token averages roughly 4 characters. Roughly how many tokens is a `400`-character chunk, and what `chunk_size` would actually approximate `400` tokens?

- [ ] **A.** About `100` tokens; roughly `chunk_size=1600` characters approximates `400` tokens
- [ ] **B.** About `1,600` tokens; roughly `chunk_size=100` characters approximates `400` tokens
- [ ] **C.** Exactly `400` tokens; characters and tokens are always 1-to-1
- [ ] **D.** About `20` tokens; roughly `chunk_size=80` characters approximates `400` tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** At ~4 characters per token, `400` characters ≈ `400 / 4 = 100` tokens, and `400` tokens ≈ `400 × 4 = 1,600` characters.
- **Option B (Incorrect):** This inverts multiplication and division by 4.
- **Option C (Incorrect):** Characters and tokens are not 1-to-1; the Notes explicitly warn that `RecursiveCharacterTextSplitter` counts characters, not tokens.
- **Option D (Incorrect):** `400 / 4 = 100`, not `20`.

</details>

---

### 113. Question

In Cell 10 of `Chunking, Vector Stores & Retrieval.ipynb` (`10` chunks, `384`-D `all-MiniLM-L6-v2` embeddings, `1` query, `k=3`), which array shapes match the intermediate and output variables? Select every correct statement.

- [ ] **A.** `chunk_embeddings.shape == (10, 384)`
- [ ] **B.** `np.linalg.norm(chunk_embeddings, axis=1, keepdims=True).shape == (10, 1)`
- [ ] **C.** `query_normalized.shape == (1, 384)`
- [ ] **D.** `indices.shape == (3, 1)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 10's comment explicitly confirms `(10, 384)` for the 10 chunks.
- **Option B (Correct):** Reducing axis 1 with `keepdims=True` collapses 384 to 1, giving `(10, 1)`.
- **Option C (Correct):** Cell 11 confirms `query_embedding.shape == (1, 384)`, and row-wise normalization preserves `(1, 384)`.
- **Option D (Incorrect):** `index.search(query_normalized, k=3)` returns shape `(n_queries, k) = (1, 3)`, printed as `[[3 0 7]]`, not `(3, 1)`.

</details>

---

### 114. Question

Using Cell 13's bag-of-words `cosine_similarity(u, v)` function, a query vector is `q = [1, 1, 0, 0]` (`‖q‖ = √2`). Three chunk vectors are `cA = [2, 0, 0, 0]`, `cB = [1, 1, 1, 1]`, and `cC = [1, 1, 0, 1]`. Which chunk achieves the highest cosine similarity with `q`?

- [ ] **A.** `cA`, with cosine similarity `1.0000`
- [ ] **B.** `cB`, with cosine similarity `0.8660`
- [ ] **C.** `cC`, with cosine similarity `0.8165`
- [ ] **D.** All three tie at `0.7071`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `q · cA = 2`, `‖cA‖ = 2`, so `cos(q, cA) = 2 / (√2 × 2) = 1/√2 ≈ 0.7071`.
- **Option B (Incorrect):** `q · cB = 2`, `‖cB‖ = √4 = 2`, so `cos(q, cB) = 2 / (√2 × 2) ≈ 0.7071`.
- **Option C (Correct):** `q · cC = 2`, `‖cC‖ = √3`, so `cos(q, cC) = 2 / (√2 × √3) = 2 / √6 ≈ 0.8165`, which ranks highest.
- **Option D (Incorrect):** `cA` and `cB` tie at `0.7071`, while `cC` beats both at `0.8165`.

</details>

---

### 115. Question

Suppose a static knowledge base has `500` chunks and serves `1,000` user queries. Compare the two-stage offline/online RAG pipeline against a naive design that re-embeds all `500` chunks plus the `1` query on every request. Which statements are true? Select every correct statement.

- [ ] **A.** The offline + online pipeline performs `500` chunk embeddings + `1,000` query embeddings = `1,500` total embeddings
- [ ] **B.** The naive design performs `1,000 × (500 + 1) = 501,000` total embeddings
- [ ] **C.** Precomputing chunk vectors offline eliminates `499,500` redundant chunk embedding calls
- [ ] **D.** Precomputing chunk vectors offline requires `chunk_overlap` to be `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Each of the `500` chunks is embedded once offline, and each of the `1,000` queries is embedded once online (`1,500` total).
- **Option B (Correct):** Re-embedding `500` chunks plus `1` query per request equals `501` embeddings × `1,000` = `501,000`.
- **Option C (Correct):** `501,000 - 1,500 = 499,500` saved chunk embedding computations.
- **Option D (Incorrect):** Offline indexing works with any valid `chunk_overlap` (e.g., `60`).

</details>

---

### 116. Question

In Cell 5 (`chunk_size=400, chunk_overlap=0`), the CloudNote handbook splits into `10` chunks. In Cell 6 (`chunk_size=120, chunk_overlap=0`), it splits into `24` chunks. Assuming each chunk is embedded into a `384`-D `float32` vector, by what factor does the total embedding matrix memory grow from Cell 5 to Cell 6?

- [ ] **A.** `1.2×`
- [ ] **B.** `2.4×`
- [ ] **C.** `3.33×`
- [ ] **D.** `14.0×`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `24 / 10` is `2.4`, not `1.2`.
- **Option B (Correct):** Because every chunk vector has the same fixed size (`384 × 4 = 1,536` bytes), memory scales linearly with chunk count: `24 / 10 = 2.4×` (from `15,360` bytes to `36,864` bytes).
- **Option C (Incorrect):** `400 / 120 ≈ 3.33` is the ratio of `chunk_size`, which differs from the actual chunk count ratio `24 / 10 = 2.4` due to section boundaries.
- **Option D (Incorrect):** `24 - 10 = 14` is the difference in chunk count, not the multiplicative factor.

</details>

---

### 117. Question

Which statements accurately describe candidate-pool sizes in ChromaDB metadata filtering and LangChain MMR retrieval? Select every correct statement.

- [ ] **A.** If a ChromaDB collection holds `100` chunks where `12` match `where={"tier": "premium"}`, calling `collection.query(..., n_results=5, where={"tier": "premium"})` returns `5` chunks
- [ ] **B.** If only `3` chunks match `where={"tier": "premium"}` and `n_results=5` is requested, ChromaDB returns `3` chunks
- [ ] **C.** In LangChain MMR with `search_kwargs={"k": 4, "fetch_k": 15}`, `15` candidates are initially retrieved by similarity before selecting `4` diverse chunks
- [ ] **D.** In LangChain MMR, setting `fetch_k=2` with `k=5` allows MMR to return `5` chunks from a `2`-chunk pool

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `12 ≥ 5`, so up to `n_results=5` matching chunks are returned.
- **Option B (Correct):** As demonstrated in Pre-Read Section E, when fewer than `n_results` match the `where` filter, only the matching subset (`3`) is returned.
- **Option C (Correct):** `fetch_k` sets the initial candidate pool (`15`), and MMR selects `k` (`4`) from it.
- **Option D (Incorrect):** MMR cannot return more chunks (`k=5`) than exist in the fetched candidate pool (`fetch_k=2`).

</details>

---

### 118. Question

In the Notes normalization example, `vector_a = np.array([2, 3])` is converted to `unit_vector = vector_a / np.linalg.norm(vector_a)`. What are the approximate coordinates of `unit_vector` rounded to 4 decimal places?

- [ ] **A.** `(0.4000, 0.6000)`
- [ ] **B.** `(0.5547, 0.8321)`
- [ ] **C.** `(0.1538, 0.2308)`
- [ ] **D.** `(0.6667, 1.0000)`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `(0.4, 0.6)` divides by `5` (`2+3`, the L1 sum), not by the L2 norm `√13 ≈ 3.6056`.
- **Option B (Correct):** `‖vector_a‖ = √(2² + 3²) = √13 ≈ 3.60555`. Dividing gives `2 / √13 ≈ 0.5547` and `3 / √13 ≈ 0.8321`.
- **Option C (Incorrect):** `(0.1538, 0.2308)` divides by `13` (`‖v‖²`) instead of `√13`.
- **Option D (Incorrect):** Dividing by `3` (`max(v)`) gives `(0.6667, 1.0)`, whose L2 norm is `> 1`.

</details>

---

### 119. Question

Consider two unnormalized 2-D vectors `A = [3, 4]` and `B = [6, 8]`. Which mathematical statements are true? Select every correct statement.

- [ ] **A.** The raw dot product `A · B` equals `50`
- [ ] **B.** Normalizing `A` and `B` produces the exact same unit vector `(0.6, 0.8)` for both
- [ ] **C.** The dot product of the normalized unit vectors `Â · B̂` equals `1.0`, matching `cosine_similarity(A, B) = 50 / (5 × 10) = 1.0`
- [ ] **D.** ChromaDB cosine distance between `A` and `B` is `1.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `A · B = (3 × 6) + (4 × 8) = 18 + 32 = 50`.
- **Option B (Correct):** `‖A‖ = 5` gives `(3/5, 4/5) = (0.6, 0.8)`; `‖B‖ = 10` gives `(6/10, 8/10) = (0.6, 0.8)`.
- **Option C (Correct):** `0.6² + 0.8² = 0.36 + 0.64 = 1.0`, identical to `50 / (5 × 10) = 1.0`.
- **Option D (Incorrect):** Cosine distance is `1 - 1.0 = 0.0` (identical direction), not `1.0`.

</details>

---

### 120. Question

In Cell 10 of the notebook, FAISS `IndexFlatIP` on normalized vectors returns top-3 scores `0.4906` (chunk 3), `0.3967` (chunk 0), and `0.3322` (chunk 7). If the exact same `all-MiniLM-L6-v2` vectors were stored in ChromaDB with `"hnsw:space": "cosine"`, what would be the gap between Rank 1 and Rank 2 cosine distances (`dist(rank 2) - dist(rank 1)`)?

- [ ] **A.** `0.0939` (with Rank 1 distance `0.5094` and Rank 2 distance `0.6033`)
- [ ] **B.** `0.1584` (with Rank 1 distance `0.3322` and Rank 2 distance `0.4906`)
- [ ] **C.** `0.4906` (ChromaDB distance equals FAISS similarity directly)
- [ ] **D.** `0.8873` (`0.4906 + 0.3967`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Converting similarity to cosine distance (`1 - sim`): Rank 1 = `1 - 0.4906 = 0.5094`, Rank 2 = `1 - 0.3967 = 0.6033`, Rank 3 = `1 - 0.3322 = 0.6678`. The gap `0.6033 - 0.5094 = 0.0939` (which equals `0.4906 - 0.3967`).
- **Option B (Incorrect):** `0.1584` is `0.4906 - 0.3322` (Rank 1 minus Rank 3), and distances are `1 - sim`.
- **Option C (Incorrect):** ChromaDB cosine distance is `1 - cosine_similarity`, not equal to similarity.
- **Option D (Incorrect):** Adding two similarities does not compute distance or distance gap.

</details>

---

### 121. Question

In Cell 2, the full CloudNote handbook `text` has `2,426` characters. In Cell 3, `RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=60)` splits it into `10` chunks with lengths `[379, 397, 91, 391, 81, 399, 78, 366, 389, 71]`, whose sum is `2,642` characters (`216` more than `2,426`). Which statements explain why the sum of chunk lengths exceeds `2,426`? Select every correct statement.

- [ ] **A.** Four long sections (Sections 1/2, 3, 4, and 6) exceeded `400` characters and had to be split into two chunks each, repeating up to `60` overlap characters per split (`4 × ~54–60` chars)
- [ ] **B.** Stripping `"\n\n"` paragraph separators between non-overlapping section cuts slightly offsets the added overlap characters, yielding a net increase of `+216` characters
- [ ] **C.** Every single one of the `9` consecutive chunk transitions overlapped by `60` characters (`9 × 60 = 540`)
- [ ] **D.** The embedding model appended `216` padding tokens to `chunks` during `split_text()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Look at the paired lengths in Cell 3: `(397, 91)` for Section 2, `(391, 81)` for Section 3, `(399, 78)` for Section 4, and `(389, 71)` for Section 6—four intra-section splits with ~50–60 characters of word-aligned overlap each, adding ~220+ repeated characters.
- **Option B (Correct):** Between distinct sections (`chunk 0 -> 1`, `2 -> 3`, `4 -> 5`, `6 -> 7`, `7 -> 8`), the splitter cut cleanly on `"\n\n"` without overlap (and stripped `"\n\n"`), leaving a net `+216` characters (`2,642 - 2,426`).
- **Option C (Incorrect):** Clean section boundaries that fit below `chunk_size=400` do not add 60-character overlap (which is why `(400, 0)` also gave 10 chunks).
- **Option D (Incorrect):** `split_text()` runs before any embedding model is involved and never adds padding tokens.

</details>

---

### 122. Question

A healthcare compliance team needs to index `100,000` policy chunks (`384`-D embeddings), filter every query by `where={"jurisdiction": "EU"}`, persist the index across server restarts, and avoid returning 3 near-duplicate clauses from different regional addenda. Which architecture from this session best satisfies all four requirements?

- [ ] **A.** ChromaDB (persisted collection + metadata filtering on `"jurisdiction"`) paired with LangChain's `search_type="mmr"` retriever
- [ ] **B.** Raw `faiss.IndexFlatIP` without external metadata tracking and `search_type="similarity"`
- [ ] **C.** Bag-of-words keyword search with `STOP` word removal and no vector database
- [ ] **D.** Embedding each entire multi-page PDF as a single vector without chunking

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** ChromaDB handles persistence and native metadata filtering (`where={"jurisdiction": "EU"}`), while MMR prevents near-duplicate clauses from crowding out distinct relevant clauses.
- **Option B (Incorrect):** FAISS has no built-in persistence or metadata filtering, and plain similarity search returns near-duplicates.
- **Option C (Incorrect):** Bag-of-words keyword search misses paraphrases/synonyms and lacks persistence and MMR vector diversity.
- **Option D (Incorrect):** Single-document embeddings dilute context across long documents.

</details>

---

### 123. Question

Suppose a generative LLM reserves `1,500` tokens (~`6,000` characters at 4 chars/token) for retrieved context + conversation history. Which statements about context-window budgeting during RAG generation are true? Select every correct statement.

- [ ] **A.** Retrieving `k=3` chunks of `~400` characters each uses ~`1,200` characters (~`300` tokens), leaving plenty of room for the current query, previous query, and prompt instruction
- [ ] **B.** Retrieving `k=20` chunks of `~400` characters each requires ~`8,000` characters (~`2,000` tokens), exceeding the `1,500`-token budget
- [ ] **C.** Sending embeddings (`float32` vectors) instead of chunk text saves tokens and lets the LLM answer accurately
- [ ] **D.** Keeping `chunk_size` moderate (e.g., `400` chars) and `k` small (e.g., `3`–`4`) helps ensure the retrieved passages fit cleanly inside the LLM's context window

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** `3 × 400 = 1,200` characters (`~300` tokens), leaving ~`1,200` tokens for the instruction, query, and previous query.
- **Option B (Correct):** `20 × 400 = 8,000` characters (`~2,000` tokens), overflowing a `1,500`-token budget.
- **Option C (Incorrect):** As explicitly warned in the Notes, you send chunk text—never embeddings—to the LLM.
- **Option D (Correct):** Moderate chunk size plus small `k` (top 3 or 4 as noted in the Notes) balances precision and context-window capacity.

</details>

---

### 124. Question

In the Notes' MMR example, four chunks have query similarity scores `0.49`, `0.489`, `0.487`, and `0.40`, where the top three say almost the same thing and the fourth adds genuinely distinct policy details. What happens when `k=3` under plain similarity search versus MMR?

- [ ] **A.** Plain similarity returns the three near-identical chunks (`0.49, 0.489, 0.487`), whereas MMR keeps `0.49` and trades off the redundant `0.489`/`0.487` chunks to include the diverse `0.40` chunk
- [ ] **B.** Both similarity search and MMR return `0.49, 0.489, 0.487` because `0.40` can never outscore `0.487`
- [ ] **C.** MMR discards `0.49` and returns only `0.40`
- [ ] **D.** Plain similarity search automatically merges `0.49, 0.489, 0.487` into one chunk and includes `0.40`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This is the exact scenario in the Notes' "Maximal marginal relevance" section: plain top-k picks the three near-duplicates (`0.49, 0.489, 0.487`), while MMR penalizes redundancy and brings in the distinct `0.40` chunk.
- **Option B (Incorrect):** MMR explicitly penalizes similarity to already-selected chunks, allowing a `0.40` distinct chunk to beat a redundant `0.489` chunk.
- **Option C (Incorrect):** MMR always keeps the top relevant match (`0.49`) on step 1 because nothing has been selected yet.
- **Option D (Incorrect):** Plain similarity search does not merge or deduplicate chunks.

</details>

---

### 125. Question

Synthesizing the full RAG workflow from Pre-Read, Notes, `video_summary.md`, and the notebook, which statements accurately describe end-to-end system invariants? Select every correct statement.

- [ ] **A.** Offline chunking, embedding, and vector storage must be re-run when source documents change, whereas unchanged documents can be queried repeatedly online without re-indexing
- [ ] **B.** Using the same embedding model for offline chunks and online queries is mandatory for meaningful similarity/distance comparisons in both ChromaDB and FAISS
- [ ] **C.** Unit normalization (`v / ‖v‖`) makes `faiss.IndexFlatIP` compute exact cosine similarity (`1 - Chroma cosine distance`)
- [ ] **D.** In the generation stage, the LLM receives only the normalized 384-D vectors rather than the chunk text, saving context-window space

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Static documents are indexed once offline and reused across queries; edits require updating the index.
- **Option B (Correct):** Both `video_summary.md` and the Pre-Read highlight matching embedding models as mandatory.
- **Option C (Correct):** Normalized `IndexFlatIP` computes `A · B = cos(θ) = 1 - cosine_distance`.
- **Option D (Incorrect):** As explicitly warned in the Notes, you send the retrieved chunk text—never the numerical embeddings—to the LLM.

</details>

---
