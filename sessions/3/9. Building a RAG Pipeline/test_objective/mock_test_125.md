### 1. Question

During a live test of an ungrounded LLM helper `ask_llm`, the same question — "What is CloudNest's per-file upload size limit on the Pro plan?" — is sent twice. On the first run, the model apologizes and suggests checking the official website. On a later run, it confidently states a limit of 5 GB, even though CloudNest is an imaginary company. Which phenomenon does the second run demonstrate?

- [ ] **A.** Prompt variable mismatch
- [ ] **B.** LLM hallucination
- [ ] **C.** Context overload
- [ ] **D.** Semantic search drift

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Prompt variable mismatch (P5) occurs when a chain template expects a key like `{input}` but receives `{question}`, raising a KeyError rather than producing a confident fabricated number.
- **Option B (Correct):** Hallucination is the behavior of an LLM giving a confident, plausible-sounding answer when it lacks the actual knowledge (bluffing like an unprepared student in an exam).
- **Option C (Incorrect):** Context overload (P4) occurs when too many retrieved chunks (e.g., `k=25`) are stuffed into a prompt, burying the relevant answer and increasing latency.
- **Option D (Incorrect):** Semantic search drift is not the cause here because no retrieval or vector search was performed in the ungrounded call.

</details>

---

### 2. Question

Why is retraining or fine-tuning a model such as GPT-4o mini considered an impractical primary strategy for answering questions from a company's internal support documentation? (Select all that apply.)

- [ ] **A.** A company may have hundreds of internal documents that would all need to be fed into the training process.
- [ ] **B.** Retraining a model like GPT-4o mini costs thousands of dollars in compute and infrastructure.
- [ ] **C.** Retraining permanently deletes the model's general language understanding and math capabilities.
- [ ] **D.** It requires costly GPUs that are often unavailable, making the expense hard to justify just to query a document set.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Companies often maintain hundreds of documents, and retraining requires preparing and putting all of them into training (and repeating when documents change).
- **Option B (Correct):** Retraining a large model such as GPT-4o mini incurs thousands of dollars in infrastructure costs.
- **Option C (Incorrect):** Retraining does not inherently wipe out all general language capabilities; the primary objections in the curriculum are cost, GPU availability, and re-indexing effort whenever policies change.
- **Option D (Correct):** Training requires expensive GPU infrastructure that is frequently scarce, whereas RAG leaves the model unchanged and re-indexes updated documents in minutes.

</details>

---

### 3. Question

Which statement best captures the core mental shift of Retrieval-Augmented Generation (RAG) compared to standard LLM prompting?

- [ ] **A.** Replace the LLM's weights dynamically at runtime using gradient descent on retrieved chunks.
- [ ] **B.** Stop asking the model to remember private facts from training; instead, retrieve the relevant page and instruct it to answer only from that page.
- [ ] **C.** Convert all user answers into 384-dimensional vectors so the user reads similarity scores instead of text.
- [ ] **D.** Force the LLM to output JSON schemas via Pydantic without accessing any external storage.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** RAG leaves the LLM weights completely untouched and supplies external knowledge at query time inside the prompt.
- **Option B (Correct):** The Pre-Read explicitly frames the RAG mental shift as: "Stop asking the model to remember; hand it the page to read," turning a closed-book guess into an open-book exam.
- **Option C (Incorrect):** Embeddings are internal representations used for semantic retrieval; the LLM still generates natural-language answers for the user.
- **Option D (Incorrect):** Pydantic helps structure external JSON communication, but it does not supply private knowledge or ground answers in external documents.

</details>

---

### 4. Question

In the open-book exam analogy for a RAG system, how do the four components of the analogy map to technical components of the pipeline?

- [ ] **A.** Librarian = LLM; Shelf = Prompt; Exam paper = Vector store; Student = Retriever
- [ ] **B.** Librarian = Embedding model; Shelf = LLM; Exam paper = Vector store; Student = ChromaDB
- [ ] **C.** Librarian = Retriever; Shelf = Vector store; Exam paper = Grounded prompt; Student = LLM
- [ ] **D.** Librarian = Vector store; Shelf = Retriever; Exam paper = Metadata; Student = Embedding function

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** The LLM is the student writing the answer, not the librarian fetching pages.
- **Option B (Incorrect):** The shelf holds the documents (vector store), and the exam paper carries the grounding instructions (prompt).
- **Option C (Correct):** In the Pre-Read analogy, the librarian (retriever) fetches the top pages from the shelf (vector store), the exam paper (prompt) instructs the student to answer only from those pages and cite them, and the student (LLM) writes the answer.
- **Option D (Incorrect):** The vector store is the shelf holding indexed chunks, while the retriever is the librarian searching it.

</details>

---

### 5. Question

Which of the following are primary business and engineering reasons for adopting RAG over relying solely on a base LLM? (Select all that apply.)

- [ ] **A.** Supplying private company knowledge (policies, contracts, manuals) at question time without retraining
- [ ] **B.** Reducing hallucinations by constraining the model to supplied context and providing an "I don't know" fallback
- [ ] **C.** Enabling traceability by returning source documents and metadata alongside each answer
- [ ] **D.** Lowering update cost and latency by re-indexing changed documents in minutes instead of fine-tuning over days

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Base LLMs have zero knowledge of private internal documents; RAG injects them at query time.
- **Option B (Correct):** Grounding instructions combined with a refusal fallback sharply cut confident fabrications.
- **Option C (Correct):** Returning source chunks and metadata lets auditors, lawyers, and users verify every factual claim.
- **Option D (Correct):** When a policy changes, re-indexing the updated document takes minutes and avoids costly model fine-tuning.

</details>

---

### 6. Question

In a standard RAG architecture, which three distinct pipelines work together to serve user queries?

- [ ] **A.** Offline indexing pipeline, online retrieval pipeline, and online generation pipeline
- [ ] **B.** Offline fine-tuning pipeline, online compilation pipeline, and offline evaluation pipeline
- [ ] **C.** Online chunking pipeline, offline prompting pipeline, and offline caching pipeline
- [ ] **D.** Offline SQL migration pipeline, online tokenization pipeline, and online gradient pipeline

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A basic RAG system consists of one offline pipeline (which chunks, embeds, and stores documents in the vector DB ahead of time) and two online pipelines per query (retrieval and generation).
- **Option B (Incorrect):** RAG does not perform offline fine-tuning or code compilation.
- **Option C (Incorrect):** Chunking occurs offline during setup, while prompting occurs online during generation.
- **Option D (Incorrect):** Standard RAG pipelines do not run SQL migrations or online gradient updates.

</details>

---

### 7. Question

What is the correct sequence of operations in the offline pipeline of a RAG system?

- [ ] **A.** Store raw PDFs in the LLM → compute cosine similarity → divide into chunks → generate embeddings
- [ ] **B.** Divide documents into chunks → convert each chunk into an embedding → attach text and metadata → store in vector database
- [ ] **C.** Embed the user query → retrieve top K chunks → build grounded prompt → save prompt to ChromaDB
- [ ] **D.** Fine-tune the embedding model on user queries → discard chunk text → store only numeric IDs in ChromaDB

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cosine similarity happens online at query time, and documents are chunked and embedded before storage, not stored in the LLM.
- **Option B (Correct):** The offline pipeline processes source documents once ahead of time by chunking them, generating vector embeddings, pairing each embedding with its chunk text and metadata, and storing them in a vector DB.
- **Option C (Incorrect):** Embedding the user query and retrieving top K chunks belong to the online retrieval pipeline.
- **Option D (Incorrect):** Both the chunk text and metadata must be stored alongside the embedding vector so the retrieved text can later be injected into the prompt.

</details>

---

### 8. Question

Which statements accurately describe the online retrieval pipeline when a user submits a query? (Select all that apply.)

- [ ] **A.** The user query is converted into a vector using the exact same embedding model used during offline indexing.
- [ ] **B.** Cosine similarity is computed between the query embedding and stored document embeddings in the vector database.
- [ ] **C.** Results are ranked by similarity score so the top K most relevant chunks are selected.
- [ ] **D.** The vector database directly generates a fluent paragraph summarizing the answer before calling the LLM.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Using the exact same embedding model guarantees that the query and stored chunks live in the same vector space.
- **Option B (Correct):** Semantic search measures closeness (such as cosine similarity) between the query vector and stored chunk vectors.
- **Option C (Correct):** Relevant chunks exhibit higher similarity scores and are ranked to return the top K candidates.
- **Option D (Incorrect):** A vector database only retrieves matching chunks and distances; it cannot generate a synthesized natural-language answer without an LLM.

</details>

---

### 9. Question

How do a vector database, semantic search, and a RAG system differ from one another? (Select all that apply.)

- [ ] **A.** A vector database stores embeddings and retrieves similar chunks, but cannot synthesize an answer on its own.
- [ ] **B.** Semantic search represents only the retrieval phase of RAG, returning relevant documents rather than a direct generated answer.
- [ ] **C.** RAG combines semantic retrieval with LLM generation to produce a direct, grounded response from the retrieved text.
- [ ] **D.** Semantic search and RAG are identical terms because ChromaDB automatically calls GPT-4o mini during `collection.query()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A vector database is a retrieval store; generating text requires passing retrieved content to an LLM.
- **Option B (Correct):** Semantic search finds meaning-similar documents, which covers only the retrieval stage of RAG.
- **Option C (Correct):** RAG augments the LLM's generation step with the retrieved documents to answer the user's question directly.
- **Option D (Incorrect):** ChromaDB's `collection.query()` performs vector retrieval only and never invokes an LLM.

</details>

---

### 10. Question

In the lesson notes, an embedding vector from `all-MiniLM-L6-v2` (384 dimensions) is contrasted with a student roll number or employee ID. What is the key distinction between an ID and an embedding?

- [ ] **A.** An ID is a unique label that says nothing about who the person is, whereas an embedding encodes semantic characteristics in vector space.
- [ ] **B.** An ID always has 384 digits, whereas an embedding is a single integer index.
- [ ] **C.** An ID is generated by cosine similarity, whereas an embedding is assigned sequentially by pandas.
- [ ] **D.** An ID allows semantic search by meaning, whereas an embedding only supports exact string equality checks.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As explained in the notes, a roll number or `doc_id` merely identifies an item as a unique alternative to its name, whereas a 384-dimensional embedding represents the semantic characteristics of the text.
- **Option B (Incorrect):** The reverse is closer to reality: `doc_id` is a short identifier (e.g., `"1"`), while the `all-MiniLM-L6-v2` embedding is a 384-element floating-point vector.
- **Option C (Incorrect):** Embeddings are produced by neural embedding models, not sequentially by pandas.
- **Option D (Incorrect):** Embeddings enable semantic search by meaning; IDs only identify specific records.

</details>

---

### 11. Question

Why does ChromaDB NOT automatically split long documents into chunks when you call `collection.add(...)`?

- [ ] **A.** ChromaDB only accepts integer arrays and rejects strings longer than 100 characters.
- [ ] **B.** ChromaDB cannot know which chunking strategy you want (such as chunk size or overlap-based chunking), so it embeds whatever text items you pass to it.
- [ ] **C.** Chunking is strictly performed by `ChatOpenAI` inside the OpenRouter API.
- [ ] **D.** ChromaDB deletes overlapping text automatically, making chunking impossible.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** ChromaDB accepts document strings of varying lengths (for example, entire short support docs in the CloudNest exercise).
- **Option B (Correct):** As noted in the lesson, ChromaDB leaves chunking to your offline pipeline because it cannot guess your preferred chunking technique (e.g., overlap size or splitting rules); if you pass chunks, it embeds each chunk.
- **Option C (Incorrect):** `ChatOpenAI` handles LLM generation, not document chunking for vector indexing.
- **Option D (Incorrect):** ChromaDB does not delete overlapping text; overlap is preserved when you supply pre-chunked strings.

</details>

---

### 12. Question

In the Pre-Read's eight-failure diagnostic table (P1–P8), which failures are classified as retrieval failures rather than generation failures? (Select all that apply.)

- [ ] **A.** P1: Embedding mismatch (different models used for indexing and querying)
- [ ] **B.** P2: Empty or stale index (wrong `persist_directory` or `collection_name`)
- [ ] **C.** P4: Context overload (stuffing too many chunks, e.g., `k=25`)
- [ ] **D.** P6: Unconstrained prompt (allowing the model to blend context with training-data guesses)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** P1 is a retrieval failure because mismatched vector spaces cause the retriever to pull random-looking irrelevant chunks.
- **Option B (Correct):** P2 is a retrieval failure because the retriever queries an empty or outdated collection and returns `[]` or stale text.
- **Option C (Correct):** P4 is a retrieval failure in the P1–P4 group, where retrieving far too many chunks (`k=25`) buries the relevant passage and bloats latency/cost.
- **Option D (Incorrect):** P6 (along with P5, P7, and P8) is a generation failure: the right chunks arrive, but the prompt allows the LLM to ignore grounding rules.

</details>

---

### 13. Question

Why are failure modes P1 (embedding mismatch) and P2 (empty or stale index) described as especially dangerous silent failures in a RAG pipeline?

- [ ] **A.** They raise a `KeyError` only after 24 hours of uptime.
- [ ] **B.** They automatically overwrite your `.env` file with blank API keys.
- [ ] **C.** No exception is raised; the chain still runs and produces a fluent, confident answer from irrelevant or empty context.
- [ ] **D.** They force `temperature` to reset from `0` to `1.0` inside OpenRouter.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** Neither P1 nor P2 raises a `KeyError` (that is P5, prompt variable mismatch).
- **Option B (Incorrect):** Vector store configuration issues do not modify `.env` files.
- **Option C (Correct):** As warned in the Pre-Read, P1 and P2 fail silently: the pipeline returns no error and the LLM still outputs fluent text, making the bug invisible unless you inspect `count()` and test the retriever standalone first.
- **Option D (Incorrect):** Retrieval issues do not alter the LLM's temperature parameter.

</details>

---

### 14. Question

Compare LangChain's current `create_retrieval_chain` API with the legacy `RetrievalQA` API regarding prompt variables and input/output dictionary keys. Which statements are true? (Select all that apply.)

- [ ] **A.** `create_retrieval_chain` passes the user's query under the key `"input"` and returns `"answer"` and `"context"`.
- [ ] **B.** Using `{question}` in a prompt wired into `create_retrieval_chain` causes a missing-variable `KeyError` (P5).
- [ ] **C.** Legacy `RetrievalQA` expects `{question}` in its prompt, is invoked with `{"query": ...}`, and returns `"result"`.
- [ ] **D.** Both `create_retrieval_chain` and `RetrievalQA` require the prompt placeholder to be named `{user_query_text}`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `create_retrieval_chain` is invoked with `{"input": q}` and outputs a dictionary containing `"input"`, `"context"`, and `"answer"`.
- **Option B (Correct):** Because `create_retrieval_chain` sends `"input"`, a template expecting `{question}` triggers P5 (`KeyError: missing variable 'question'`).
- **Option C (Correct):** Legacy `RetrievalQA.from_chain_type(...)` uses `{question}`, takes `{"query": ...}`, and outputs `"result"` (and `"source_documents"` when `return_source_documents=True`).
- **Option D (Incorrect):** Neither API uses `{user_query_text}` as its built-in key.

</details>

---

### 15. Question

What is the specific difference between failure mode P6 (unconstrained prompt) and failure mode P7 (no "I don't know" escape)?

- [ ] **A.** P6 lets the model blend retrieved context with training-data guesses even when context is present; P7 lacks an explicit refusal instruction when the answer is absent from the documents.
- [ ] **B.** P6 happens during offline chunking; P7 happens when saving ChromaDB to disk.
- [ ] **C.** P6 is caused by `k=1`; P7 is caused by `k=25`.
- [ ] **D.** P6 omits `source` metadata; P7 omits `persist_directory`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** P6 uses weak phrasing like "Use the context to help answer," allowing training-data hallucinations to override policy facts; P7 fails to provide an explicit escape phrase (such as "I don't know based on the provided documents"), causing the LLM to invent answers for out-of-scope questions like EMI plans or Slack integration.
- **Option B (Incorrect):** Both P6 and P7 are prompt/generation failures during the online generation pipeline.
- **Option C (Incorrect):** `k=1` relates to P3 (retrieval miss) and `k=25` relates to P4 (context overload).
- **Option D (Incorrect):** Omitting `source` metadata causes P8 (no source trace), and omitting `persist_directory` relates to in-memory vs persistent storage (P2).

</details>

---

### 16. Question

In the Pre-Read's comparison between FAISS and ChromaDB, why was ChromaDB preferred for the CloudNest lesson? (Select all that apply.)

- [ ] **A.** ChromaDB can generate embeddings automatically via its passed `embedding_function`, whereas with FAISS you compute embeddings externally and pass them in.
- [ ] **B.** ChromaDB supports persistent storage (either on disk via `PersistentClient` or on a server), whereas FAISS is used here as an in-memory search library rather than a database server.
- [ ] **C.** ChromaDB contains a built-in proprietary LLM that replaces OpenRouter and GPT-4o mini.
- [ ] **D.** ChromaDB automatically scrapes external websites whenever a query misses.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** ChromaDB accepts an `embedding_function` (or uses its default) to embed documents and queries automatically; FAISS typically takes precomputed vectors or an embedding wrapper.
- **Option B (Correct):** The Notes highlight these exact two advantages: built-in embedding-function support and persistence options beyond ephemeral in-memory search.
- **Option C (Incorrect):** ChromaDB is strictly a vector database and has no LLM for text generation.
- **Option D (Incorrect):** Website scraping must be built separately during data ingestion before adding documents to the vector store.

</details>

---

### 17. Question

What happens to data stored via `chromadb.Client()` (with no persistence path or server configuration) when a Colab runtime disconnects or a laptop shuts down?

- [ ] **A.** It is automatically backed up to OpenRouter's cloud servers.
- [ ] **B.** It is permanently saved in `./chroma_db` by default.
- [ ] **C.** It is lost completely because `chromadb.Client()` stores the collection only in RAM for the active session.
- [ ] **D.** It is converted into a CSV file named `support_docs.csv`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** OpenRouter is an LLM API gateway and does not store ChromaDB vector collections.
- **Option B (Incorrect):** Disk persistence requires `chromadb.PersistentClient(path=...)` or LangChain's `Chroma(..., persist_directory=...)`, not plain `chromadb.Client()`.
- **Option C (Correct):** As stated in the Notes, `chromadb.Client()` creates an in-memory client whose data lives only in RAM for the current session and disappears when the session ends.
- **Option D (Incorrect):** ChromaDB does not export collections to CSV automatically on shutdown.

</details>

---

### 18. Question

Which statement accurately explains what "grounding" means in a RAG pipeline?

- [ ] **A.** Connecting the GPU server chassis to an electrical earth wire before training.
- [ ] **B.** Instructing the LLM in the prompt to answer using only the retrieved text supplied with the query, rather than relying on parametric memory.
- [ ] **C.** Normalizing all embedding vectors to unit length (`L2 = 1`) before calling `collection.upsert()`.
- [ ] **D.** Truncating every user question to 10 characters so it matches chunk lengths.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Grounding in NLP/RAG is a prompting and architecture concept, not hardware electrical grounding.
- **Option B (Correct):** Both the Notes and video summary define grounding as constraining the LLM to answer strictly from the retrieved context provided alongside the query.
- **Option C (Incorrect):** Vector normalization (`normalize_embeddings=True`) makes dot products equal cosine similarity, which is a retrieval optimization rather than LLM grounding.
- **Option D (Incorrect):** Truncating user questions would destroy query semantics and worsen retrieval.

</details>

---

### 19. Question

Why does setting `temperature=0` on `ChatOpenAI` help when building a production RAG pipeline?

- [ ] **A.** It forces the embedding model to output 768 dimensions instead of 384.
- [ ] **B.** It makes LLM generation deterministic and repeatable, reducing creative drift away from the retrieved context.
- [ ] **C.** It disables rate limiting (HTTP 429) on the OpenRouter API.
- [ ] **D.** It automatically sets `k=4` in the ChromaDB retriever.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `temperature` controls LLM token sampling randomness and has zero effect on embedding dimensions.
- **Option B (Correct):** As stated in Pre-Read Step 4, setting `temperature=0` ensures answers are repeatable and faithfully stick to the retrieved context.
- **Option C (Incorrect):** HTTP 429 rate limits depend on API traffic quotas, not model temperature.
- **Option D (Incorrect):** Retrieval `k` is configured in `as_retriever(search_kwargs=...)` or `collection.query(n_results=...)`.

</details>

---

### 20. Question

Which components are described in the Notes as upgrades that move a system from "naive RAG" toward more complex enterprise RAG architectures? (Select all that apply.)

- [ ] **A.** Using different types of retrievers (such as MMR or hybrid retrievers)
- [ ] **B.** Adding re-ranking systems after initial retrieval to improve chunk ordering
- [ ] **C.** Building multiple retrieval pipelines for separate document domains (such as finance vs employee benefits)
- [ ] **D.** Removing the embedding model entirely and relying on ungrounded prompts

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Exploring alternative retrievers is one of the first steps beyond naive single-query similarity retrieval.
- **Option B (Correct):** Re-ranking systems re-score initial candidates to surface the strongest evidence at the top.
- **Option C (Correct):** Enterprise systems often route queries across multiple domain-specific retrieval pipelines and varied document databases.
- **Option D (Incorrect):** Removing retrieval eliminates RAG and reverts to ungrounded LLM calls prone to hallucination.

</details>

---

### 21. Question

How does the CloudNest example demonstrate that a grounded RAG pipeline handles out-of-scope questions properly?

- [ ] **A.** When asked "Does CloudNest integrate with Slack?", the grounded pipeline invents a Slack webhook URL.
- [ ] **B.** When asked "Does CloudNest integrate with Slack?", the grounded pipeline replies "I don't have enough information to answer that."
- [ ] **C.** When asked about Slack, ChromaDB deletes all 6 support documents and returns an empty list.
- [ ] **D.** When asked about Slack, the LLM lowers its temperature to `-1` and refuses to execute.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Inventing a webhook would be a hallucination (failure P7), which grounding is designed to prevent.
- **Option B (Correct):** Because Slack integration is absent from `support_docs.csv`, the grounded prompt's fallback rule causes the LLM to honestly reply: "I don't have enough information to answer that."
- **Option C (Incorrect):** ChromaDB still returns the `n_results=2` closest chunks (even if irrelevant), and the LLM declines based on the prompt instruction.
- **Option D (Incorrect):** Temperature is fixed at `0` and is never adjusted dynamically to `-1`.

</details>

---

### 22. Question

In LangChain's `create_stuff_documents_chain(llm, prompt, document_prompt=doc_prompt)`, what role does `document_prompt` play?

- [ ] **A.** It splits PDFs into overlapping 500-character chunks before embedding.
- [ ] **B.** It formats each retrieved `Document` (for example, stamping `[{source}]` before `{page_content}`) so the LLM can cite the origin of every fact and prevent failure P8.
- [ ] **C.** It downloads `all-MiniLM-L6-v2` from Hugging Face Hub without authentication.
- [ ] **D.** It replaces the `{input}` variable with `{query}` for legacy `RetrievalQA` chains.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Chunking is handled by text splitters in the offline pipeline, not `document_prompt`.
- **Option B (Correct):** `document_prompt = PromptTemplate.from_template("[{source}]\n{page_content}")` stamps each chunk with its metadata source before joining them into `{context}`, enabling accurate source citations (mitigating P8).
- **Option C (Incorrect):** `HuggingFaceEmbeddings` handles downloading/loading the embedding model.
- **Option D (Incorrect):** `document_prompt` formats individual `Document` objects, not the user query key.

</details>

---

### 23. Question

What is the purpose of testing the standalone retriever (Step 2 of the Pre-Read) before connecting an LLM?

- [ ] **A.** If retrieval returns irrelevant chunks (P1, P2, P3), no prompt engineering or LLM upgrade can rescue the final answer.
- [ ] **B.** ChromaDB locks the database permanently if an LLM is imported in the same Python script.
- [ ] **C.** Testing the retriever alone automatically trains a custom LoRA adapter inside `SentenceTransformer`.
- [ ] **D.** Standalone retriever testing converts FAISS indexes into ChromaDB collections automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As the Pre-Read warns, retrieval failures (P1–P3) often fail silently without raising errors; verifying `count() > 0` and inspecting `retriever.invoke(...)` output confirms the right chunks are actually found before paying for LLM calls.
- **Option B (Incorrect):** ChromaDB and LLM clients coexist routinely in the same script.
- **Option C (Incorrect):** Retrieval testing performs inference/search only and trains no model adapters.
- **Option D (Incorrect):** FAISS and ChromaDB use separate storage formats and are not auto-converted by `invoke()`.

</details>

---

### 24. Question

According to the Course Journey Map in the Pre-Read, how will the RAG retriever built in Session 33 be reused in upcoming Module 3 sessions (17.2, 18.1, and 18.2)? (Select all that apply.)

- [ ] **A.** Wrapped as a callable tool (`create_retrieval_tool`) used by a LangChain AI agent
- [ ] **B.** Evaluated quantitatively with RAGAS metrics such as faithfulness and context recall
- [ ] **C.** Embedded as a node inside a stateful `LangGraph` orchestration flow (`StateGraph`)
- [ ] **D.** Compiled into a C++ kernel driver replacing scikit-learn's `Pipeline`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Sessions 17.2 and 18.1 turn the retriever into an agent tool (`create_retrieval_tool`) inside ReAct/agentic RAG workflows.
- **Option B (Correct):** Session 18.1 evaluates RAG quality using RAGAS metrics including faithfulness, context recall, and answer correctness.
- **Option C (Correct):** Session 18.2 places the RAG retriever as a node within a `LangGraph` `StateGraph` with conditional edges and retries.
- **Option D (Incorrect):** The curriculum never compiles the retriever into a C++ kernel driver.

</details>

---

### 25. Question

What happens if `document_prompt = PromptTemplate.from_template("[{source}]\n{page_content}")` is used in `create_stuff_documents_chain`, and one of the indexed documents in ChromaDB was stored without a `"source"` key in its metadata?

- [ ] **A.** ChromaDB silently inserts `"source": "unknown"` during similarity search.
- [ ] **B.** The chain fails when that specific chunk is retrieved because `document_prompt` cannot resolve `{source}` from the chunk's metadata.
- [ ] **C.** `ChatOpenAI` automatically guesses the PDF filename from the chunk's text.
- [ ] **D.** `create_retrieval_chain` drops that chunk and increases `k` by 1 to compensate.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Neither ChromaDB nor LangChain injects a default `"unknown"` `"source"` key automatically.
- **Option B (Correct):** As warned at the end of the Pre-Read, `document_prompt` reads `{source}` from every retrieved chunk's metadata, so missing metadata keys cause failures specifically on questions that retrieve those chunks.
- **Option C (Incorrect):** Formatting `document_prompt` happens inside Python before the LLM is ever called.
- **Option D (Incorrect):** The chain does not silently skip chunks with missing template variables or mutate `k`.

</details>

---
### 26. Question

At ShopEase, an electronics retailer in Pune, a customer asks the AI support chatbot if an opened laptop can be returned after 41 days. The chatbot confidently replies "60 days for a full refund," even though the company's PDF states "30 days, unopened items only, 15% restocking fee otherwise." The engineering team discovers the bot was wired directly to an LLM with a friendly system prompt and no vector store. Which architectural mistake caused this incident?

- [ ] **A.** Using `temperature=0` instead of `temperature=1`
- [ ] **B.** Connecting the user directly to an ungrounded LLM that had never seen the company policy, forcing it to guess a "typical" policy from training data
- [ ] **C.** Setting `search_type="mmr"` with `fetch_k=20`
- [ ] **D.** Calling `collection.upsert()` instead of `collection.add()`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Lowering temperature reduces randomness, but without retrieved policy text the model still has no knowledge of ShopEase's rules.
- **Option B (Correct):** As illustrated in the Pre-Read's ShopEase hook, an ungrounded LLM fills the knowledge gap with what a typical return policy sounds like ("60 days"), whereas retrieving the top policy chunks and instructing the model to answer only from them yields "30 days, unopened items only."
- **Option C (Incorrect):** MMR retrieval increases chunk diversity and is part of a working RAG pipeline, not the cause of missing policy context.
- **Option D (Incorrect):** Both `upsert()` and `add()` store vectors in ChromaDB; the failure here was having no retrieval step at all.

</details>

---

### 27. Question

A RAG engineer indexes 500 HR policy chunks into ChromaDB using `sentence-transformers/all-MiniLM-L6-v2` (384 dimensions). Two weeks later, another teammate builds the query service using `all-mpnet-base-v2`. Now every user query retrieves seemingly random, unrelated paragraphs, even though no Python exception is thrown. Which failure mode is occurring and how should it be fixed?

- [ ] **A.** P5 (Prompt variable mismatch); rename `{input}` to `{question}`
- [ ] **B.** P1 (Embedding mismatch); reconfigure the query service to use the exact same `all-MiniLM-L6-v2` embedding model used during indexing
- [ ] **C.** P4 (Context overload); lower `k` from 25 to 3
- [ ] **D.** P7 (No "I don't know" escape); add a fallback sentence to the system prompt

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Prompt variable mismatch raises a `KeyError`, whereas here no exception is thrown and random chunks are returned.
- **Option B (Correct):** Mixing two different embedding models places indexed chunks and incoming queries into incompatible vector spaces (P1), causing meaningless similarity rankings; both offline and online stages must use the identical model.
- **Option C (Incorrect):** Lowering `k` will not fix incompatible vector representations.
- **Option D (Incorrect):** Adding a fallback rule helps when context is absent, but does not fix broken vector retrieval.

</details>

---

### 28. Question

After deploying a RAG service, an engineer runs the startup diagnostic check `print(vectordb._collection.count())` and sees `0`, even though 312 policy chunks were indexed yesterday in a setup script. What is the most likely cause, and what happens if queries are sent without fixing it?

- [ ] **A.** ChromaDB received a typo in `persist_directory` or `collection_name`, silently creating a new empty collection (P2); queries will return `[]` and the LLM will still generate ungrounded answers without raising an error.
- [ ] **B.** ChromaDB automatically deletes all embeddings every 24 hours unless `temperature=0` is set.
- [ ] **C.** `all-MiniLM-L6-v2` compressed 312 chunks into 0 dimensions during normalization.
- [ ] **D.** LangChain will immediately raise a `ZeroDivisionError` inside `create_retrieval_chain`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A mismatched `persist_directory` or `collection_name` causes ChromaDB to silently initialize a fresh, empty collection (`count() == 0`), resulting in failure P2 where retrieval returns `[]` and the chain silently runs with empty context.
- **Option B (Incorrect):** Persisted ChromaDB collections do not expire after 24 hours.
- **Option C (Incorrect):** Normalization preserves all 384 dimensions and does not delete chunks.
- **Option D (Incorrect):** `create_retrieval_chain` passes the empty context string to the prompt without raising `ZeroDivisionError`.

</details>

---

### 29. Question

A customer types "Refund window?" into a support bot configured with `k=1` and large 3,000-character chunks. The retriever pulls a Shipping FAQ chunk mentioning delivery timelines instead of the Returns Policy chunk, so the bot fails to answer accurately. How do you diagnose and resolve this issue? (Select all that apply.)

- [ ] **A.** This is failure mode P3 (Retrieval miss), where too-small `k` and oversized chunks prevent the right passage from reaching the LLM.
- [ ] **B.** Increase `k` into a practical range (such as `3` to `5`) and test the standalone retriever before invoking the LLM.
- [ ] **C.** Consider `search_type="mmr"` (e.g., `k=4, fetch_k=20`) and finer chunking so distinct policy sections are surfaced cleanly.
- [ ] **D.** Remove `{context}` from the `ChatPromptTemplate` so the LLM relies on memory instead.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Retrieving the wrong document because `k=1` and chunks are overly coarse is the exact definition of P3 (Retrieval miss) in the Pre-Read.
- **Option B (Correct):** Starting with `k` between 3 and 5 and verifying retriever outputs independently ensures the Returns Policy chunk actually appears in the retrieved set.
- **Option C (Correct):** MMR with `fetch_k=20` and `k=4` helps diversify candidates when one topic dominates top similarity hits, alongside appropriate chunk sizes.
- **Option D (Incorrect):** Removing `{context}` breaks RAG grounding completely and encourages hallucination.

</details>

---

### 30. Question

To avoid missing relevant facts, a developer sets `search_kwargs={"k": 25}` in the retriever. Soon after, API bills spike, response times slow down, and the LLM overlooks a crucial clause sitting in chunk #14. Which failure mode is this, and what is the recommended fix?

- [ ] **A.** P2 (Empty index); switch from `Chroma` to `chromadb.Client()`
- [ ] **B.** P4 (Context overload); reduce `k` to a focused range (such as 3–5) and use MMR or re-ranking so the most relevant chunks fit cleanly without burying the answer
- [ ] **C.** P8 (No source trace); remove `document_prompt` from `create_stuff_documents_chain`
- [ ] **D.** P1 (Embedding mismatch); set `normalize_embeddings=False`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Switching to in-memory `chromadb.Client()` loses persistence and does not solve stuffing 25 chunks into the prompt.
- **Option B (Correct):** Stuffing `k=25` chunks causes P4 (Context overload), inflating token cost and latency while burying the true answer in the middle of a massive prompt; keeping `k` around 3–5 (with MMR or re-ranking) prevents overload.
- **Option C (Incorrect):** Removing `document_prompt` removes source citations (creating P8) and does not shrink `k=25`.
- **Option D (Incorrect):** Turning off normalization does not reduce the number of stuffed chunks.

</details>

---

### 31. Question

An engineer wires a `ChatPromptTemplate` whose human message is `"{question}"` into `create_retrieval_chain(retriever, combine_docs_chain)` and runs `rag_chain.invoke({"input": "Can I return an opened laptop?"})`. What happens at runtime?

- [ ] **A.** The chain succeeds and prints the grounded answer automatically.
- [ ] **B.** The chain raises a missing-variable error (`KeyError: missing variable 'question'`) — failure mode P5 — because `create_retrieval_chain` passes the user query under the key `"input"`, not `"question"`.
- [ ] **C.** ChromaDB converts `{question}` into a 384-dimensional vector and returns 25 chunks.
- [ ] **D.** `ChatOpenAI` automatically rewrites the template from `{question}` to `{input}`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** A variable-name mismatch causes prompt formatting to fail before the LLM call.
- **Option B (Correct):** This is failure mode P5 (Prompt variable mismatch): `create_retrieval_chain` supplies `input` and `context`, whereas legacy `RetrievalQA` uses `question`/`query`. Changing the human message placeholder to `"{input}"` fixes the error.
- **Option C (Incorrect):** Prompt template formatting happens in LangChain before or outside ChromaDB query embedding.
- **Option D (Incorrect):** `ChatOpenAI` receives already-formatted messages and does not rewrite LangChain template placeholders.

</details>

---

### 32. Question

A RAG prompt reads: `"You are a helpful assistant. Use the context below if it is useful to help answer the user's question."` When tested on a ShopEase laptop return after 40 days, the retrieved chunk says `"30 days"`, yet the model still replies `"You can likely return it within 60 days."` Which failure occurred and how must the prompt be rewritten?

- [ ] **A.** P6 (Unconstrained prompt); rewrite the instruction to `"Answer ONLY using the context below"` so the model cannot blend policy text with training-data guesses.
- [ ] **B.** P3 (Retrieval miss); increase `fetch_k` from 20 to 200.
- [ ] **C.** P2 (Empty index); pass `allow_dangerous_deserialization=True` to Chroma.
- [ ] **D.** P5 (Prompt variable mismatch); replace `{context}` with `{docs}`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Weak instructions like "Use the context if useful" invite the LLM to merge retrieved facts with prior beliefs (P6); strict grounding ("Answer ONLY using the context below") enforces adherence to the retrieved page.
- **Option B (Incorrect):** The `"30 days"` chunk was already retrieved here, so retrieval succeeded.
- **Option C (Incorrect):** `allow_dangerous_deserialization=True` is a FAISS `load_local` flag, not a Chroma parameter, and the index is not empty.
- **Option D (Incorrect):** `create_stuff_documents_chain` specifically expects `{context}`, not `{docs}`.

</details>

---

### 33. Question

A customer asks the ShopEase RAG chatbot: `"Do you offer 0% EMI options on laptops?"` None of the indexed PDFs mention EMI financing. Because the system prompt states `"Answer ONLY from the context"` but omits any instruction for missing facts, the bot invents a `"0% EMI for 6 months"` plan. Which failure mode is this and how do you fix it?

- [ ] **A.** P7 (No "I don't know" escape); add an explicit fallback instruction such as `"If the answer is not in the context, reply exactly: 'I don't know based on the provided documents.'"`
- [ ] **B.** P1 (Embedding mismatch); re-index with `all-MiniLM-L6-v2`
- [ ] **C.** P8 (No source trace); set `return_source_documents=False`
- [ ] **D.** P4 (Context overload); set `k=1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Even with `"Answer ONLY from context"`, failing to tell the model what to say when the context lacks the answer (P7) often causes it to invent plausible details; adding an explicit `"I don't know..."` fallback resolves this.
- **Option B (Incorrect):** The information does not exist anywhere in the indexed PDFs, so changing embeddings cannot retrieve it.
- **Option C (Incorrect):** Disabling source documents worsens traceability (P8) and does not stop fabrication.
- **Option D (Incorrect):** Setting `k=1` does not instruct the LLM how to handle missing facts.

</details>

---

### 34. Question

An auditor reviews a RAG bot's answer (`"30 days, unopened items only"`), but the API returns only a plain string with no chunk text, filenames, or page numbers. Nobody can verify where the policy claim originated. Which failure mode is occurring, and which two techniques from the Pre-Read resolve it? (Select all that apply.)

- [ ] **A.** Failure mode P8 (No source trace)
- [ ] **B.** Supplying `document_prompt=PromptTemplate.from_template("[{source}]\n{page_content}")` to `create_stuff_documents_chain` so inline citations can be generated
- [ ] **C.** Iterating over `result["context"]` from `create_retrieval_chain` (or `out["source_documents"]` in `RetrievalQA`) to return each chunk's `metadata.get("source")` and `page`
- [ ] **D.** Setting `temperature=0.9` so the LLM invents plausible page numbers on its own

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Returning answers without underlying chunks or metadata is failure P8 (No source trace).
- **Option B (Correct):** Formatting each chunk with `[{source}]` via `document_prompt` exposes the document identifier to the LLM for inline citations.
- **Option C (Correct):** Inspecting `result["context"]` (or `source_documents` in legacy `RetrievalQA`) lets the application display exact source filenames and page numbers alongside the answer.
- **Option D (Incorrect):** High temperature encourages fabricated citations rather than true traceability.

</details>

---

### 35. Question

Why do the Notes highlight a difference between running the OpenRouter setup inside Google Colab versus running the Pre-Read scripts locally? (Select all that apply.)

- [ ] **A.** Inside Google Colab, secrets are retrieved via `from google.colab import userdata` and `userdata.get("OPENROUTER_API_KEY")` rather than `os.environ.get(...)` alone.
- [ ] **B.** Locally, keys are typically loaded from a `.env` file using `load_dotenv()` and `os.getenv("OPENROUTER_API_KEY")`.
- [ ] **C.** Google Colab requires converting the OpenRouter API key into a 384-dimensional vector before sending HTTP headers.
- [ ] **D.** Both approaches authenticate requests sent to `base_url="https://openrouter.ai/api/v1"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** The Notes specifically warn that in Colab, reading the secret uses `userdata.get("OPENROUTER_API_KEY")` (with `try/except` fallback to `os.environ.get` in Cell 0 of the notebook).
- **Option B (Correct):** The Pre-Read shows local development loading `OPENROUTER_API_KEY` via `load_dotenv()` and `os.getenv(...)`.
- **Option C (Incorrect):** API keys are passed as plain Bearer token strings in headers, never embedded into vectors.
- **Option D (Correct):** Both Colab and local setups point `ChatOpenAI` to `https://openrouter.ai/api/v1`.

</details>

---

### 36. Question

A healthcare legal firm wants to build a RAG Q&A assistant over highly confidential client contracts. Company compliance prohibits sending contract clauses to external hosted LLM APIs such as OpenRouter or OpenAI. Based on the Notes ("Adapting RAG to your documents"), what is the recommended solution?

- [ ] **A.** Strip every vowel from the contracts before sending them to OpenRouter.
- [ ] **B.** Use an open-source LLM and host it completely on private servers using tools such as Ollama or vLLM, keeping both retrieval and generation inside the private environment.
- [ ] **C.** Switch from ChromaDB to `chromadb.Client()` because in-memory databases encrypt external OpenRouter HTTP payloads.
- [ ] **D.** Set `temperature=0` on `ChatOpenAI` because zero temperature prevents data transmission over HTTPS.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Stripping vowels corrupts text semantics and still transmits confidential content externally.
- **Option B (Correct):** In "Adapting RAG to your documents," the Notes specifically recommend hosting an open-source model on private servers with tools like **Ollama** and **vLLM** when handling confidential documents.
- **Option C (Incorrect):** In-memory ChromaDB only keeps vectors in local RAM; calling an external hosted LLM still sends retrieved chunks over the internet.
- **Option D (Incorrect):** `temperature=0` only adjusts token sampling and still transmits the prompt to the external API.

</details>

---

### 37. Question

A manufacturing team wants their RAG pipeline to answer troubleshooting questions from equipment manuals that contain critical circuit diagrams, photos of error LEDs, and embedded chart images alongside text. According to the Notes, what capability is required?

- [ ] **A.** Simply running `pd.read_csv()` on the PDF file
- [ ] **B.** Using multimodal models (such as GPT-5, Claude Opus, or Gemini Flash) that can accept images as input, because text-only models cannot interpret visual content
- [ ] **C.** Increasing `n_results` to `50` in ChromaDB
- [ ] **D.** Setting `metadata={"hnsw:space": "cosine"}` on the collection

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `pd.read_csv()` reads tabular text files and cannot parse PDFs or images.
- **Option B (Correct):** The Notes state that documents containing images require **multimodal models** capable of taking images as input, citing GPT-5, Claude Opus, and Gemini Flash as examples.
- **Option C (Incorrect):** Retrieving more text chunks cannot extract information locked inside diagrams or photos.
- **Option D (Incorrect):** Configuring HNSW cosine space only sets the distance metric for vector search.

</details>

---

### 38. Question

A startup maintains all its product documentation on public web pages rather than in CSV or PDF files. How do the Notes and `video_summary.md` advise adapting the RAG pipeline for website content?

- [ ] **A.** Point ChromaDB's `persist_directory` directly to `https://...` and skip embedding entirely.
- [ ] **B.** Build a small web scraper to extract the website's content into text documents, then feed those documents through the exact same offline chunking, embedding, and vector DB pipelines.
- [ ] **C.** Pass the homepage URL directly as `{context}` in `ChatPromptTemplate`.
- [ ] **D.** Replace LangChain with `requests.post` directly inside `collection.query()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `persist_directory` is a local filesystem path for ChromaDB storage, not a web URL.
- **Option B (Correct):** Both the Notes and `video_summary.md` explain that for websites as a data source, a small scraper collects the web content into documents, which then go through the identical offline and online RAG pipelines.
- **Option C (Incorrect):** Passing a bare URL string gives the LLM no page text unless the content has been scraped and retrieved.
- **Option D (Incorrect):** `collection.query()` only performs vector similarity search.

</details>

---

### 39. Question

A junior developer builds a recruiter RAG application by giving an AI coding assistant a single broad prompt ("Build me a complete RAG agent for recruiters") and deploying whatever code is generated without inspecting its architecture. According to the Notes, what term describes this practice, and which production concerns are vibe-coded apps most likely to lack? (Select all that apply.)

- [ ] **A.** The practice is called **vibe coding** (in contrast to **AI-assisted development**, where the developer designs the architecture and requests targeted helper pieces).
- [ ] **B.** Security threats and proper handling of sensitive data or credentials
- [ ] **C.** Performance, multithreading, and load balancing under high user traffic
- [ ] **D.** Backups and disaster-recovery design

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** The Notes explicitly distinguish **vibe coding** (relying completely on AI from one prompt) from **AI-assisted development** (using developer design judgment and requesting specific functions piece by piece).
- **Option B (Correct):** Security threats are specifically listed in the Notes as an area vibe coders often overlook.
- **Option C (Correct):** Performance, multithreading, and load balancing under high traffic are explicitly listed as missing in vibe-coded apps.
- **Option D (Correct):** Backups are also explicitly listed among the five production concerns requiring experienced developer design.

</details>

---

### 40. Question

In the Notes' discussion on moving a RAG notebook toward production, how do DevOps and MLOps relate to each other?

- [ ] **A.** MLOps replaces 100% of DevOps and has nothing in common with software deployment.
- [ ] **B.** MLOps builds on DevOps (about 80% of MLOps comes from DevOps) with specialized additions to handle machine learning deployment challenges such as model management.
- [ ] **C.** DevOps is exclusively for fine-tuning embedding models, while MLOps is only for writing HTML pages.
- [ ] **D.** Neither DevOps nor MLOps applies to RAG because OpenRouter runs in a browser.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** MLOps heavily overlaps with software DevOps rather than replacing it completely.
- **Option B (Correct):** The Notes state that about 80% of MLOps comes from DevOps, adapted for the specific lifecycle and model-management challenges of ML/AI applications.
- **Option C (Incorrect):** DevOps manages general software deployment and infrastructure, while MLOps adapts those practices for ML systems.
- **Option D (Incorrect):** Production RAG applications still require deployment, monitoring, security, backups, and scaling.

</details>

---

### 41. Question

Why do the Notes highlight **Pydantic** alongside LangChain when moving a RAG prototype toward production?

- [ ] **A.** Pydantic replaces ChromaDB as a GPU-accelerated vector store.
- [ ] **B.** External system communication relies heavily on JSON, so Pydantic is highly useful for validating and structuring data schemas cleanly.
- [ ] **C.** Pydantic downloads `all-MiniLM-L6-v2` weights faster without Hugging Face warnings.
- [ ] **D.** Pydantic automatically converts Python scripts into Google Colab secrets.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Pydantic is a data validation library, not a vector database.
- **Option B (Correct):** The Notes explicitly state that Pydantic is very useful because communication with external systems mostly happens through JSON.
- **Option C (Incorrect):** Hugging Face downloads are handled by `sentence-transformers` / `huggingface_hub`.
- **Option D (Incorrect):** Google Colab secrets are managed by Colab's `userdata` API.

</details>

---

### 42. Question

When loading a persisted FAISS index in the Pre-Read via `FAISS.load_local("faiss_policies", emb, allow_dangerous_deserialization=True)`, what security caution must an engineer follow?

- [ ] **A.** Never run `FAISS.load_local` with `temperature=0`.
- [ ] **B.** Only set `allow_dangerous_deserialization=True` for FAISS index files you created yourself, because deserializing untrusted pickle files can execute arbitrary code.
- [ ] **C.** Always delete the `.pkl` file before calling `FAISS.load_local`.
- [ ] **D.** Pass `OPENROUTER_API_KEY` as the fourth argument to `FAISS.load_local`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `temperature` is an LLM parameter and has no relation to FAISS deserialization.
- **Option B (Correct):** The Pre-Read explicitly warns: "Only set `allow_dangerous_deserialization=True` for FAISS files you created yourself."
- **Option C (Incorrect):** FAISS relies on the accompanying docstore metadata file during `load_local`; deleting it breaks loading.
- **Option D (Incorrect):** `FAISS.load_local` does not accept an OpenRouter API key.

</details>

---

### 43. Question

A developer indexes 10 sentences where 5 sentences are near-identical paraphrases about Python's ease of use and ML popularity, while others cover NumPy/Pandas libraries and Java. Using normal similarity search (`k=3`) for `"What are the benefits and applications of Python?"` returns three very similar Python ML/AI/data-science sentences. How does switching to MMR (`search_type="mmr"`, `k=3`, `fetch_k=10`, `lambda_mult=0.5`) change retrieval behavior? (Select all that apply.)

- [ ] **A.** MMR first selects a larger candidate pool of `fetch_k` items ranked by query relevance.
- [ ] **B.** At each subsequent pick, MMR balances query relevance against maximum similarity to already-selected documents, penalizing redundancy.
- [ ] **C.** MMR guarantees that every returned chunk has zero cosine similarity to the query.
- [ ] **D.** In `langchroma.ipynb`, MMR diversifies the top-3 results to include `"Python is an easy programming language for beginners."` and `"Java is widely used for enterprise application development."` alongside `"Python is widely used in machine learning."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Both `chroma1.py` and `langchroma.ipynb` show MMR filtering down from a candidate pool of `fetch_k` (e.g., 10 or 20) items.
- **Option B (Correct):** As implemented in `chroma1.py`, `mmr_score = lambda_mult * relevance - (1 - lambda_mult) * diversity`, where `diversity` is the max dot product with already-selected embeddings.
- **Option C (Incorrect):** Relevance remains weighted by `lambda_mult` (`0.5`), so chunks must still be relevant among the top `fetch_k` candidates.
- **Option D (Correct):** Cell 6 of `langchroma.ipynb` outputs those exact three diverse results under MMR with `k=3, fetch_k=10, lambda_mult=0.5`.

</details>

---

### 44. Question

While building a LangChain RAG script in modern LangChain (`langchain 1.4.7` / `langchain-core 1.7.6`), a student writes `from langchain.prompts import ChatPromptTemplate` and encounters an import error. Based on the Notes and `Building a RAG Pipeline.ipynb`, how should this be fixed?

- [ ] **A.** Import `ChatPromptTemplate` from `langchain_core.prompts` instead (`from langchain_core.prompts import ChatPromptTemplate`).
- [ ] **B.** Import `ChatPromptTemplate` from `chromadb.utils`.
- [ ] **C.** Downgrade Python to version 2.7.
- [ ] **D.** Replace `ChatPromptTemplate` with `chromadb.PersistentClient`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explicitly warn: "import `ChatPromptTemplate` from `langchain_core.prompts`. Importing it from `langchain.prompts` failed here, and switching to `langchain_core` resolved the problem." (Note Cell 21's fill-in-the-blank still had the old import, whereas Cell 13 uses `langchain_core.prompts`.)
- **Option B (Incorrect):** `chromadb.utils` provides embedding functions, not LangChain prompt templates.
- **Option C (Incorrect):** Modern LangChain requires Python 3.
- **Option D (Incorrect):** `PersistentClient` is a ChromaDB storage client, not a prompt template class.

</details>

---

### 45. Question

A student executes `out = build_grounded_prompt("How do I turn on two-factor authentication?")` and prints `out[0].content`, expecting to see `"Enable 2FA under Settings > Security > Two-Factor Authentication."` Instead, they see the full text containing `"Answer the question using ONLY the context below..."` and `"Context: ... Question: ..."`. Why did this happen?

- [ ] **A.** ChromaDB returned an error instead of chunks.
- [ ] **B.** `build_grounded_prompt` only retrieves chunks and formats the prompt messages; it does not call `llm.invoke(messages)` yet (which happens inside `answer_grounded`).
- [ ] **C.** `temperature=0` causes `ChatOpenAI` to echo the prompt instead of answering.
- [ ] **D.** `n_results=2` disables LLM generation.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The retrieved chunks were successfully inserted into the `Context:` section of the formatted message.
- **Option B (Correct):** As noted in the lesson, `build_grounded_prompt` stops after `rag_prompt.format_messages(...)`, so printing its output displays the assembled prompt before any LLM call occurs.
- **Option C (Incorrect):** `ChatOpenAI` was never invoked in `build_grounded_prompt`.
- **Option D (Incorrect):** `n_results=2` simply controls how many chunks ChromaDB retrieves.

</details>

---

### 46. Question

Why does the CloudNest lesson route `ChatOpenAI` calls to `base_url="https://openrouter.ai/api/v1"` instead of instructing students to deploy open-source models directly on local hardware?

- [ ] **A.** OpenRouter automatically converts Python lists into ChromaDB collections.
- [ ] **B.** OpenRouter provides unified API access to models like `openai/gpt-4o-mini` and `meta-llama/llama-3.3-70b-instruct:free` without requiring you to deploy and manage GPU infrastructure.
- [ ] **C.** OpenRouter is the only library in Python that supports `temperature=0`.
- [ ] **D.** OpenRouter eliminates the need for an embedding model in RAG.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** OpenRouter is an LLM inference API gateway, not a vector database.
- **Option B (Correct):** The Notes explain that running open-source models directly typically requires deploying GPU infrastructure, whereas OpenRouter provides instant API access to hosted models with no infrastructure management.
- **Option C (Incorrect):** `temperature=0` is supported across standard OpenAI-compatible and local LLM servers.
- **Option D (Incorrect):** Embeddings are still generated locally via `all-MiniLM-L6-v2` in ChromaDB.

</details>

---

### 47. Question

An enterprise engineering team builds a company-wide assistant covering both sensitive Finance audit policies and Employee Benefits FAQs, which live in separate document repositories with distinct access rules. Which architectural evolution beyond naive RAG is recommended in the Notes?

- [ ] **A.** Merge all files into a single unchunked row in `support_docs.csv` and set `k=1`.
- [ ] **B.** Design multiple retrieval pipelines serving documents from separate sources or collections rather than relying on one naive single-collection retriever.
- [ ] **C.** Delete the vector store and retrain GPT-4o mini every Friday.
- [ ] **D.** Use `chromadb.Client()` in RAM so employee benefits disappear after each reboot.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Merging distinct domains into one huge row and setting `k=1` causes retrieval misses (P3) and loses domain separation.
- **Option B (Correct):** In "From naive RAG to more complex architectures," the Notes explicitly highlight building multiple retrieval pipelines to serve documents from separate sources such as finance documents and employee benefits documents.
- **Option C (Incorrect):** Weekly retraining is cost-prohibitive and unnecessary when RAG can re-index updated documents in minutes.
- **Option D (Incorrect):** Ephemeral in-memory storage is unsuitable for persistent enterprise repositories.

</details>

---

### 48. Question

CloudNest updates its Pro plan per-file upload limit from `2 GB` to `10 GB` in the company support policy. Compare what must happen to keep the RAG assistant accurate versus an approach based on model fine-tuning.

- [ ] **A.** RAG requires re-indexing the updated support document into ChromaDB (taking minutes at minimal cost), whereas fine-tuning requires retraining the LLM weights on the updated corpus (costing days and thousands of dollars).
- [ ] **B.** RAG requires retraining GPT-4o mini from scratch, whereas fine-tuning updates automatically via `collection.upsert()`.
- [ ] **C.** Both RAG and fine-tuning update automatically without modifying either the vector store or the model.
- [ ] **D.** RAG cannot handle numeric policy changes unless `all-MiniLM-L6-v2` is retrained on GPU clusters.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Freshness and low update cost are key RAG advantages highlighted in both the Pre-Read and Notes: updating a policy only requires re-indexing that document in the vector store while leaving the LLM untouched.
- **Option B (Incorrect):** `collection.upsert()` updates the vector store in RAG, not fine-tuned LLM weights.
- **Option C (Incorrect):** If the vector store is not updated (creating a stale index, P2), RAG will still retrieve the old `2 GB` text.
- **Option D (Incorrect):** `all-MiniLM-L6-v2` embeds text strings directly and does not need retraining when numbers in a policy change.

</details>

---

### 49. Question

Based on the live outputs recorded in `Building a RAG Pipeline.ipynb` (Cell 18) and the Notes, which statements accurately contrast `answer_ungrounded(q)` and `answer_grounded(q)` across the three CloudNest test questions? (Select all that apply.)

- [ ] **A.** For the Pro plan upload limit, the ungrounded call hallucinated `"5 GB"`, while the grounded call correctly answered `"2GB"`.
- [ ] **B.** For SMS-based 2FA, the ungrounded call noted it lacked CloudNest info as of October 2023, while the grounded call directly answered `"No, CloudNest does not support SMS-based two-factor authentication."`
- [ ] **C.** For Linux offline sync, the ungrounded call gave a plausible guess (no native Linux client, focusing on Windows/macOS, possible third-party workarounds), while the grounded call concisely stated `"No, CloudNest offline sync is not available on Linux."`
- [ ] **D.** For all three questions, `answer_grounded(q)` replied `"I don't have enough information to answer that."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 18 output clearly shows ungrounded saying `5 GB` and grounded saying `2GB`.
- **Option B (Correct):** Cell 18 output shows ungrounded falling back to its October 2023 knowledge cutoff disclaimer, whereas grounded directly states SMS-based 2FA is not supported.
- **Option C (Correct):** Cell 18 output shows ungrounded elaborating about Windows/macOS and third-party workarounds (hallucinating details), while grounded states `"No, CloudNest offline sync is not available on Linux."`
- **Option D (Incorrect):** `"I don't have enough information to answer that."` occurred in Cell 20 for `"Does CloudNest integrate with Slack?"`, not for the three documented questions in Cell 18.

</details>

---

### 50. Question

Which statements correctly describe persistence choices in ChromaDB across local scripts, notebooks, and production deployments? (Select all that apply.)

- [ ] **A.** `chromadb.Client()` creates an in-memory instance suited for temporary experimentation where data disappears once the session closes.
- [ ] **B.** `chromadb.PersistentClient(path="./chroma_db")` (used in `chroma1.py`) or LangChain's `Chroma(..., persist_directory="./chroma_db")` persists embeddings and documents to disk across restarts.
- [ ] **C.** Hosting ChromaDB on a dedicated server provides persistent storage accessible as long as the ChromaDB service is running.
- [ ] **D.** `chromadb.Client()` automatically synchronizes in-memory collections to FAISS files on shutdown.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `chroma2.py` and `Building a RAG Pipeline.ipynb` use `chromadb.Client()` explicitly as an in-memory session store.
- **Option B (Correct):** `chroma1.py` uses `chromadb.PersistentClient(path="./chroma_db")` and `langchroma.py` uses `persist_directory="./chroma_db"`.
- **Option C (Correct):** The Notes explain that running ChromaDB on a server keeps data persistently accessible while the server is running.
- **Option D (Incorrect):** ChromaDB never auto-exports to FAISS format.

</details>

---
### 51. Question

In Cell 1 of `Building a RAG Pipeline.ipynb`, the `ask_llm` helper handles HTTP status codes from OpenRouter (`https://openrouter.ai/api/v1/chat/completions`). What happens when the first `requests.post` call returns status code `429`?

- [ ] **A.** It immediately raises a `RuntimeError` without retrying.
- [ ] **B.** It sleeps for 2 seconds, sends the identical POST request one more time, returns the assistant message if status `200` succeeds, or prints `"Retry also failed: <status>"` and returns `None` otherwise.
- [ ] **C.** It switches automatically from `openai/gpt-4o-mini` to `all-MiniLM-L6-v2` and retries 5 times.
- [ ] **D.** It halves `temperature` from `0.7` to `0.35` and lowers `n_results` to `1`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 1 explicitly catches `elif response.status_code == 429:` and performs one delayed retry.
- **Option B (Correct):** The exact code prints `"Rate limited, retrying once after 2s..."`, executes `time.sleep(2)`, repeats `requests.post(url, headers=headers, json=payload)`, returns `response.json()["choices"][0]["message"]["content"]` on `200`, or prints `"Retry also failed: ..."` and returns `None`.
- **Option C (Incorrect):** `all-MiniLM-L6-v2` is an embedding model, not an OpenRouter chat model, and only one retry is attempted.
- **Option D (Incorrect):** The retry reuses the exact same `payload` without altering `temperature` or retrieval parameters.

</details>

---

### 52. Question

Why does `ask_llm` in Cell 1 of `Building a RAG Pipeline.ipynb` default to `temperature=0.7`, whereas `ChatOpenAI` in Cell 12 sets `temperature=0`?

- [ ] **A.** `requests.post` forbids `temperature=0` on HTTP headers.
- [ ] **B.** `ask_llm` is a general-purpose chat helper where moderate variety is fine, whereas the RAG pipeline in Cell 12 sets `temperature=0` so grounded answers stay deterministic, repeatable, and strictly faithful to retrieved context.
- [ ] **C.** `temperature=0` automatically enables ChromaDB persistence on disk.
- [ ] **D.** `ChatOpenAI` raises a `ValueError` for any `temperature` greater than `0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `temperature` is sent inside the JSON payload and `0` is valid in raw HTTP calls too.
- **Option B (Correct):** Pre-Read Step 4 emphasizes setting `temperature=0` for RAG so answers are repeatable and resist creative embellishment beyond the retrieved chunks.
- **Option C (Incorrect):** Persistence is controlled by `PersistentClient` or `persist_directory`, not LLM temperature.
- **Option D (Incorrect):** `ChatOpenAI` accepts temperatures above `0` (such as `0.7` or `1.0`).

</details>

---

### 53. Question

In Cell 0 of `Building a RAG Pipeline.ipynb`, why does the notebook print `print("Key loaded:", OPENROUTER_API_KEY[:8] + "...")` (`Key loaded: sk-or-v1...`) instead of `print(OPENROUTER_API_KEY)`?

- [ ] **A.** Python strings cannot be printed beyond 8 characters in Google Colab.
- [ ] **B.** To confirm the secret loaded correctly while avoiding leaking the full API key in notebook cell outputs or shared repositories.
- [ ] **C.** OpenRouter keys are always exactly 8 characters long.
- [ ] **D.** `userdata.get()` returns only the first 8 characters by default.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python and Colab can print arbitrarily long strings.
- **Option B (Correct):** Cell 0 includes the inline comment `# never print the full key` because `.ipynb` files persist outputs (including stdout) when saved or committed.
- **Option C (Incorrect):** `sk-or-v1` is only the 8-character prefix of a much longer secret token.
- **Option D (Incorrect):** `userdata.get()` returns the complete API key stored in Colab Secrets.

</details>

---

### 54. Question

In Cell 8 of `Building a RAG Pipeline.ipynb` (`collection.add(ids=[str(i) for i in docs_df["doc_id"]], documents=docs_df["text"].tolist())`), why is `doc_id` explicitly cast with `str(i)` (or `.astype(str)` in the Notes)?

- [ ] **A.** ChromaDB requires document `ids` to be strings (`list[str]`), whereas `docs_df["doc_id"]` contains integers (`1, 2, 3, ...`).
- [ ] **B.** Converting IDs to strings doubles their cosine similarity score.
- [ ] **C.** `all-MiniLM-L6-v2` crashes if integers exist in any pandas DataFrame column.
- [ ] **D.** `str(i)` automatically creates metadata keys `"source"` and `"page"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** ChromaDB's `collection.add()` / `upsert()` enforces string IDs; passing raw integer IDs raises a validation error.
- **Option B (Incorrect):** Document IDs are identifiers and do not affect embedding vectors or cosine similarity scores.
- **Option C (Incorrect):** `all-MiniLM-L6-v2` only processes the `documents` text list, not `doc_id`.
- **Option D (Incorrect):** Metadata must be supplied separately via the `metadatas` argument.

</details>

---

### 55. Question

In Cell 10 of `Building a RAG Pipeline.ipynb`, calling `retrieve_context("How do I turn on two-factor authentication?")` with `n_results=2` prints two chunks: `[1]` is the 2FA authenticator-app document, and `[2]` is the password-reset document (`Settings > Security > Reset Password`). Why did the password-reset document appear as chunk `[2]`?

- [ ] **A.** ChromaDB randomly shuffles chunk `[2]` on every query.
- [ ] **B.** `collection.query(..., n_results=2)` always returns the top 2 nearest documents in the 6-document collection regardless of whether chunk `[2]` directly answers 2FA; both chunks share account-security context (`Settings > Security`).
- [ ] **C.** `retrieve_context` automatically runs MMR with `lambda_mult=0.0`.
- [ ] **D.** ChromaDB concatenated the password-reset text because `doc_id` 3 follows `doc_id` 2.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Vector similarity search is deterministic over fixed embeddings and collection contents.
- **Option B (Correct):** Top-K retrieval ranks all stored documents by vector closeness and returns the top `n_results=2`; the password-reset doc is the second-closest semantic match about account security settings (`Settings > Security`).
- **Option C (Incorrect):** `collection.query()` in Cell 10 performs standard similarity search, not MMR.
- **Option D (Incorrect):** Retrieval ranking is determined by embedding distance, not `doc_id` ordering.

</details>

---

### 56. Question

In the Notes ("From naive RAG to more complex architectures"), what does the author observe about enterprises whose source data already lives inside a document database rather than flat CSV/text files?

- [ ] **A.** Storing documents in a document database leads to a completely different RAG architecture compared to simple naive RAG over flat chunks.
- [ ] **B.** Document databases cannot be queried by any Python program.
- [ ] **C.** Document databases automatically run `ChatPromptTemplate` inside MongoDB without an LLM.
- [ ] **D.** Document databases require downgrading `all-MiniLM-L6-v2` to 16 dimensions.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The Notes explicitly point out that "Documents stored in a document database lead to a completely different architecture" as one of the ways production RAG diverges from naive RAG.
- **Option B (Incorrect):** Python interacts seamlessly with document databases via drivers and retrieval adapters.
- **Option C (Incorrect):** Prompt templates and generation still require orchestration (e.g., LangChain) and an LLM.
- **Option D (Incorrect):** Embedding dimensionality is fixed by the chosen embedding model (384 for `all-MiniLM-L6-v2`).

</details>

---

### 57. Question

In Cell 9 of `Building a RAG Pipeline.ipynb`, querying `"What is CloudNest's per-file upload size limit on the Pro plan?"` with `n_results=2` retrieves two documents: one stating `"2GB on Free and Pro plans, 50GB on the Business plan"` (distance `0.199`) and another stating `"CloudNest Pro plan costs $9/month and includes 500GB storage... up to 3 team seats"` (distance `0.289`). Suppose a user instead asks `"What is the Pro plan monthly price AND its per-file upload size limit?"` with `n_results=1`. What failure mode occurs?

- [ ] **A.** P5 (Prompt variable mismatch)
- [ ] **B.** P3 (Retrieval miss), because `n_results=1` retrieves only one of the two separate documents, leaving either the `$9/month` price or the `2GB` upload limit missing from `{context}`
- [ ] **C.** P4 (Context overload)
- [ ] **D.** P1 (Embedding mismatch)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The prompt variable names `{context}` and `{question}` remain valid.
- **Option B (Correct):** Because the Pro plan price (`doc_id` 2) and upload limit (`doc_id` 5) reside in two distinct chunks, `n_results=1` can supply at most one of them, causing a retrieval miss (P3) on the other half of the multi-fact question.
- **Option C (Incorrect):** `n_results=1` is under-retrieval, the opposite of P4 (`k=25`).
- **Option D (Incorrect):** Both indexing and querying still use `all-MiniLM-L6-v2`.

</details>

---

### 58. Question

Suppose a developer copies `rag_prompt` from Cell 13 of `Building a RAG Pipeline.ipynb` but accidentally deletes the sentence `If the answer is not contained in the context, say "I don't have enough information to answer that" — do not guess.` They then call `answer_grounded("Does CloudNest integrate with Slack?")`. Which failure mode from the Pre-Read have they introduced?

- [ ] **A.** P2 (Empty / stale index)
- [ ] **B.** P7 (No "I don't know" escape)
- [ ] **C.** P5 (Prompt variable mismatch)
- [ ] **D.** P3 (Retrieval miss)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The ChromaDB collection still holds all 6 CloudNest documents.
- **Option B (Correct):** Removing the explicit refusal fallback creates failure P7 (No "I don't know" escape), tempting the model to fabricate a Slack integration answer when the context lacks it.
- **Option C (Incorrect):** `{context}` and `{question}` placeholders are still intact.
- **Option D (Incorrect):** No document in the store mentions Slack, so retrieval cannot find a missing fact; the prompt's refusal rule is what handles out-of-scope questions.

</details>

---

### 59. Question

Compare `chroma_client.create_collection(name="cloudnest_support", ...)` (used in `Building a RAG Pipeline.ipynb` Cell 7 and `chroma2.py`) with `client.get_or_create_collection(name="mmr_demo", ...)` (used in `chroma1.py`). Which statements are true? (Select all that apply.)

- [ ] **A.** Calling `create_collection(name="cloudnest_support", ...)` a second time on the same client when `"cloudnest_support"` already exists raises an error.
- [ ] **B.** `get_or_create_collection(name="mmr_demo", ...)` safely opens the existing `"mmr_demo"` collection on disk when re-running `chroma1.py`, or creates it if missing.
- [ ] **C.** In `chroma1.py`, `metadata={"hnsw:space": "cosine"}` configures the HNSW index of `"mmr_demo"` to use cosine distance.
- [ ] **D.** `create_collection` automatically persists data to `./chroma_db` even when called on `chromadb.Client()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `create_collection` fails if a collection with the same name already exists in that client.
- **Option B (Correct):** `get_or_create_collection` is idempotent and works cleanly with `PersistentClient(path="./chroma_db")` across repeated script runs.
- **Option C (Correct):** Line 47 of `chroma1.py` sets `metadata={"hnsw:space": "cosine"}` on the collection.
- **Option D (Incorrect):** `chromadb.Client()` is purely in-memory regardless of whether `create_collection` or `get_or_create_collection` is called.

</details>

---

### 60. Question

Look closely at `chroma2.py` in the topic folder: it creates a collection named `"cloudnest_support"`, populates `documents` with 10 sentences about Python, Java, Machine Learning, and Deep Learning, and then executes `retrieve_context("How do I turn on two-factor authentication?")`. What happens when `chroma2.py` runs?

- [ ] **A.** ChromaDB raises a `TopicMismatchError` because the query mentions CloudNest 2FA while the documents discuss Python and Java.
- [ ] **B.** No error is raised; ChromaDB embeds the 2FA query and returns the 2 closest Python/Java/ML sentences from the 10 stored strings.
- [ ] **C.** ChromaDB automatically downloads CloudNest's `support_docs.csv` from OpenRouter.
- [ ] **D.** `retrieve_context` returns an empty list `[]` because cosine similarity is `0.0`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Vector databases have no concept of topic validation and never raise a `TopicMismatchError`.
- **Option B (Correct):** Just like silent failure modes P1/P2, `collection.query(..., n_results=2)` always returns the top 2 nearest vectors in the collection — here, two Python/Java/ML strings — demonstrating why inspecting retrieved chunks is mandatory.
- **Option C (Incorrect):** ChromaDB never downloads external CSV files automatically.
- **Option D (Incorrect):** Because 10 documents exist in the collection, `n_results=2` always returns 2 documents (even if their distances are large).

</details>

---

### 61. Question

Both the Notes and `video_summary.md` state that a working naive RAG system takes only about 15 lines of core code, yet emphasize that production enterprise RAG is much harder. Which statements reflect the key takeaways from `video_summary.md`? (Select all that apply.)

- [ ] **A.** Basic RAG solves hallucinations through three pipelines: offline vector DB creation, online semantic retrieval, and online grounded generation.
- [ ] **B.** The exact same embedding model must be used in both the offline (storing) and online (querying) stages.
- [ ] **C.** Enterprise RAG extends naive RAG with re-ranking systems, multiple retrieval pipelines, and MLOps deployment practices.
- [ ] **D.** Because naive RAG takes only ~15 lines of code, it automatically handles multithreading, load balancing, and backups in production.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `video_summary.md` summarizes the core three-pipeline architecture and grounding mechanism as the solution to LLM hallucination.
- **Option B (Correct):** `video_summary.md` explicitly states: "Same embedding model must be used for both offline (storing) and online (querying) stages."
- **Option C (Correct):** `video_summary.md` lists multiple retrieval pipelines, re-ranking systems, diverse sources, and MLOps expertise for production/enterprise systems.
- **Option D (Incorrect):** Both the Notes and `video_summary.md` warn that production concerns like security, performance, multithreading, load balancing, and backups require dedicated engineering beyond the ~15-line prototype.

</details>

---

### 62. Question

Why does `chroma1.py` use `collection.upsert(ids=..., documents=..., embeddings=...)` on a `PersistentClient`, whereas `Building a RAG Pipeline.ipynb` uses `collection.add(...)` on an in-memory `chromadb.Client()`?

- [ ] **A.** `upsert` inserts new IDs and updates existing IDs without failing if the script is executed multiple times against the persisted `./chroma_db` folder, whereas `add` on duplicate IDs causes conflicts/warnings across reruns.
- [ ] **B.** `add` only works with `SentenceTransformer` embeddings, while `upsert` only works with OpenAI embeddings.
- [ ] **C.** `upsert` automatically deletes every document older than 30 days.
- [ ] **D.** `PersistentClient` does not support the `add` method in ChromaDB.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** When persisting to `./chroma_db` and using `get_or_create_collection`, rerunning the script encounters existing IDs `"0"`–`"9"`; `upsert` cleanly updates or inserts them idempotently.
- **Option B (Incorrect):** Both `add` and `upsert` accept embeddings from any model.
- **Option C (Incorrect):** `upsert` does not perform time-based expiration.
- **Option D (Incorrect):** `PersistentClient` collections support both `add` and `upsert`.

</details>

---

### 63. Question

Examine Cell 0 of `Building a RAG Pipeline.ipynb`:
```python
try:
    from google.colab import userdata
    OPENROUTER_API_KEY = userdata.get("OPENROUTER_API_KEY")
except Exception:
    OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not OPENROUTER_API_KEY:
    raise ValueError(...)
```
What happens if you run Cell 0 on a local laptop (outside Google Colab) where `OPENROUTER_API_KEY` has NOT been set in the environment variables?

- [ ] **A.** `from google.colab import userdata` fails and crashes the kernel immediately without reaching `os.environ.get`.
- [ ] **B.** The `except Exception:` block catches the `ModuleNotFoundError`, evaluates `os.environ.get("OPENROUTER_API_KEY")` to `None`, and then `if not OPENROUTER_API_KEY:` raises a `ValueError`.
- [ ] **C.** Python silently sets `OPENROUTER_API_KEY = "sk-or-v1"` and continues.
- [ ] **D.** Cell 0 automatically opens a browser window to OpenRouter and creates an API key.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The `try/except Exception` block specifically catches the import failure outside Colab.
- **Option B (Correct):** Outside Colab, `from google.colab import userdata` raises `ModuleNotFoundError` (a subclass of `Exception`), falling back to `os.environ.get("OPENROUTER_API_KEY")`, which returns `None` if unset, triggering `raise ValueError(...)`.
- **Option C (Incorrect):** No fallback dummy key is assigned.
- **Option D (Incorrect):** Cell 0 performs no browser automation.

</details>

---

### 64. Question

In Cell 1 of `Building a RAG Pipeline.ipynb`, trace the `messages` list constructed inside `ask_llm` for its two test calls:
1. `ask_llm("What is 12 * 8?")`
2. `ask_llm("Translate 'good morning' to French.", system_message="You are a translation assistant. Reply with only the translation, nothing else.")`
What is the length and structure of `messages` in Call 1 vs Call 2?

- [ ] **A.** Call 1 sends 1 message (`user` only); Call 2 sends 2 messages (`system` first, `user` second).
- [ ] **B.** Call 1 sends 2 messages (`system: None`, `user`); Call 2 sends 2 messages (`user` first, `system` second).
- [ ] **C.** Both calls send 1 message because `system_message` is concatenated onto `user_message`.
- [ ] **D.** Call 1 sends 0 messages; Call 2 sends 1 message.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `if system_message:` is falsy for `None`, Call 1 builds `[{"role": "user", "content": "What is 12 * 8?"}]` (length 1). Call 2 appends the `system` dict first and then the `user` dict (length 2).
- **Option B (Incorrect):** `None` is skipped by `if system_message:`, and `system` is always appended before `user`.
- **Option C (Incorrect):** OpenRouter's chat completions API uses distinct `"role": "system"` and `"role": "user"` objects in the `messages` array.
- **Option D (Incorrect):** The user message is always appended unconditionally.

</details>

---

### 65. Question

Compare the return dictionary of `rag_chain.invoke({"input": q})` (Pre-Read Step 5, `create_retrieval_chain`) with `qa.invoke({"query": q})` (Pre-Read Step 5, legacy `RetrievalQA` with `return_source_documents=True`). Which statements accurately match the output dictionary keys? (Select all that apply.)

- [ ] **A.** `create_retrieval_chain` returns `"answer"` for the generated LLM response and `"context"` for the list of retrieved `Document` objects.
- [ ] **B.** `create_retrieval_chain` also echoes `"input"` in the output dictionary.
- [ ] **C.** Legacy `RetrievalQA` returns `"result"` for the generated LLM response and `"source_documents"` for the retrieved `Document` objects.
- [ ] **D.** Both `create_retrieval_chain` and `RetrievalQA` store the generated LLM text under the key `"generated_reply"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pre-Read Steps 5 and 6 show `result["answer"]` and `for d in result["context"]:`.
- **Option B (Correct):** Step 5 explicitly notes: `rag_chain.invoke({"input": q}) → {"input", "context", "answer"}`.
- **Option C (Correct):** Pre-Read Step 5 shows `out = qa.invoke({"query": ...})` and `print(out["result"])` with `return_source_documents=True` populating `"source_documents"`.
- **Option D (Incorrect):** Neither API uses `"generated_reply"`.

</details>

---

### 66. Question

In `Building a RAG Pipeline.ipynb` Cell 8, `collection.count()` prints `6`. What happens if someone calls `retrieve_context("What is the Pro plan limit?", n_results=10)` on this 6-document collection?

- [ ] **A.** ChromaDB returns at most the 6 documents that exist in the collection (rather than fabricating 4 extra documents), since only 6 vectors are stored.
- [ ] **B.** ChromaDB duplicates the first 4 documents to force the returned list length to 10.
- [ ] **C.** ChromaDB generates 4 synthetic documents using GPT-4o mini.
- [ ] **D.** Python raises a `MemoryError`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A vector store can never return more unique indexed items than exist in the collection (`6`), so ChromaDB caps results to the available count (emitting a notice if `n_results` exceeds total elements).
- **Option B (Incorrect):** ChromaDB does not duplicate documents to pad `n_results`.
- **Option C (Incorrect):** ChromaDB has no generative LLM capability.
- **Option D (Incorrect):** Querying 6 vectors does not exhaust memory.

</details>

---

### 67. Question

In Cell 6 of `Building a RAG Pipeline.ipynb`, running `SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")` outputs Hugging Face download logs (`model.safetensors: 90.9MB`, `vocab.txt: 232k`) along with an unauthenticated request warning. What does the cell comment explain about why this model is used here?

- [ ] **A.** It is a local, free embedding model via `sentence-transformers`, so no paid API key is needed to generate embeddings.
- [ ] **B.** It uploads all company documents to Hugging Face Hub for public indexing.
- [ ] **C.** It requires an OpenRouter paid Enterprise subscription to load `90.9MB` weights.
- [ ] **D.** It is a multimodal vision model for reading circuit diagrams.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 6 explicitly comments: `# Local, free embedding model via sentence-transformers (Session 8) -- no paid API key needed for embeddings.`
- **Option B (Incorrect):** The model weights are downloaded locally (`90.9MB`) so embeddings are computed locally without sending documents to Hugging Face.
- **Option C (Incorrect):** `all-MiniLM-L6-v2` is open-source and free; only the LLM (`ChatOpenAI`) uses the OpenRouter API key.
- **Option D (Incorrect):** `all-MiniLM-L6-v2` is a text embedding model, not a multimodal vision model.

</details>

---

### 68. Question

Compare how `context` is assembled in the Notes snippet (`context = "\n".join(chunks)`) versus Cell 13 of `Building a RAG Pipeline.ipynb` (`context = "\n\n".join(chunks)`). What is the practical difference in the prompt sent to the LLM?

- [ ] **A.** `"\n".join(chunks)` separates adjacent chunks with a single newline, whereas `"\n\n".join(chunks)` inserts a blank line between each retrieved chunk, making chunk boundaries visually clearer in the prompt.
- [ ] **B.** `"\n\n".join(chunks)` reverses the order of retrieved chunks so the lowest-ranked chunk comes first.
- [ ] **C.** `"\n".join(chunks)` converts the chunks into a JSON array, whereas `"\n\n".join(chunks)` returns a Python tuple.
- [ ] **D.** Using `"\n\n"` doubles the number of vectors stored in ChromaDB.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Joining with `"\n\n"` inserts two newline characters (one blank line) between consecutive chunks, as visible in Cell 13's output between the upload-limit chunk and the Pro-plan pricing chunk.
- **Option B (Incorrect):** `str.join()` preserves list order.
- **Option C (Incorrect):** Both expressions return a single plain Python `str`.
- **Option D (Incorrect):** Prompt string assembly occurs at query time and never modifies ChromaDB storage.

</details>

---

### 69. Question

In `langchroma.py` (lines 81–95) and Cell 7 of `langchroma.ipynb`, the collection contains `10` documents, yet the code configures:
```python
retriever = db.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 4, "fetch_k": 20, "lambda_mult": 0.5}
)
```
What does `retriever.invoke("What are the benefits and applications of Python?")` do when `fetch_k=20` exceeds the `10` stored documents?

- [ ] **A.** It raises an `IndexError` because `20 > 10`.
- [ ] **B.** It fetches all `10` available documents as the candidate pool and applies MMR (`lambda_mult=0.5`) to return `4` diverse `Document` objects.
- [ ] **C.** It skips MMR and returns all `10` documents unranked.
- [ ] **D.** It waits until 10 more documents are added before returning.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Cell 7 of `langchroma.ipynb` executes successfully without raising `IndexError`.
- **Option B (Correct):** `fetch_k=20` acts as a maximum candidate pool size; when only 10 documents exist, MMR evaluates all 10 and selects `k=4` diverse documents (printing 4 lines in Cell 7's output).
- **Option C (Incorrect):** Cell 7 outputs exactly 4 documents selected via MMR, including `"Java is widely used for enterprise application development."` as the 4th item.
- **Option D (Incorrect):** Retrieval executes synchronously and immediately returns 4 documents.

</details>

---

### 70. Question

In `chroma1.py` (lines 32–35 and 99–103), `embedding_model.encode(..., normalize_embeddings=True)` is used for both `document_embeddings` and `query_embedding`, and then `mmr_search` computes `similarity = np.dot(document_embeddings, query_embedding)`. Why is `np.dot` mathematically valid as cosine similarity here?

- [ ] **A.** Because `normalize_embeddings=True` scales every embedding vector to unit L2 norm (`||v|| = 1`), so `a · b / (||a|| ||b||)` simplifies directly to `a · b`.
- [ ] **B.** Because `np.dot` automatically divides by `384` internally.
- [ ] **C.** Because `PersistentClient` converts all floats to `0` or `1`.
- [ ] **D.** Because Euclidean distance and dot product are always identical even for unnormalized vectors.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cosine similarity is `(a · b) / (||a|| ||b||)`. When `normalize_embeddings=True` sets `||a|| = ||b|| = 1`, the dot product `np.dot` equals exact cosine similarity.
- **Option B (Incorrect):** `np.dot` computes the raw sum of elementwise products without dividing by vector dimension.
- **Option C (Incorrect):** Embeddings remain continuous floating-point vectors.
- **Option D (Incorrect):** Unnormalized vectors have norms ≠ 1, making dot product sensitive to vector magnitude rather than pure angle.

</details>

---

### 71. Question

Look at Cells 3 and 4 of `Building a RAG Pipeline.ipynb`:
```python
docs_df = pd.read_csv("support_docs.csv")
print(docs_df.shape)
print(docs_df.head())
```
Which facts about `docs_df` in the executed notebook are directly observed in the cell outputs? (Select all that apply.)

- [ ] **A.** `docs_df.shape` is `(6, 2)` — 6 rows and 2 columns (`doc_id` and `text`).
- [ ] **B.** Note that the Notes prose snippet writes 4 `sample_rows` (`shape == (4, 2)`), whereas the executed Colab notebook's `support_docs.csv` has 6 rows (`doc_id` 1 through 6).
- [ ] **C.** `docs_df.head()` prints indices `0` through `4` (`doc_id` 1 through 5), while the 6th row (`doc_id` 6, Linux offline sync) is also in the collection (`collection.count() == 6`).
- [ ] **D.** `docs_df` has 3 columns: `doc_id`, `text`, and `embedding`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both Cell 3 and Cell 4 output `(6, 2)` with columns `doc_id` and `text`.
- **Option B (Correct):** The Notes show a condensed 4-row `sample_rows` example `(4, 2)`, whereas the actual `support_docs.csv` in `Building a RAG Pipeline.ipynb` has 6 rows (`Free`, `Pro`, `Reset Password`, `2FA`, `Upload Fails`, and `Linux offline sync`).
- **Option C (Correct):** `df.head()` displays the first 5 rows (`0`–`4`), and Cell 8 confirms `collection.count()` is `6`, with row 6 retrieved in Cell 18 for Linux offline sync.
- **Option D (Incorrect):** `embedding` is not a column in `support_docs.csv`; embeddings are computed by ChromaDB when `collection.add(...)` runs.

</details>

---

### 72. Question

Inspect Cell 9 of `Building a RAG Pipeline.ipynb`:
```python
results = collection.query(
    query_texts=["What is CloudNest's per-file upload size limit on the Pro plan?"],
    n_results=2,
)
print(results["documents"])
print(results["distances"])
```
Output:
```rust
[["If a file upload fails...", "CloudNest Pro plan costs $9/month..."]]
[[0.19921469688415527, 0.28906112909317017]]
```
Why are both `results["documents"]` and `results["distances"]` nested inside an outer list of length `1`?

- [ ] **A.** Because `query_texts` accepts a batch (list) of one or more query strings, ChromaDB returns one inner list of top-`n_results` matches per query string; passing 1 query produces a 1-element outer list (`[0]` unwraps it).
- [ ] **B.** Because ChromaDB always duplicates the results into two dimensions even if `n_results=1`.
- [ ] **C.** Because `all-MiniLM-L6-v2` outputs 2-dimensional embeddings.
- [ ] **D.** Because `results["distances"]` represents the two halves of the 384-dimensional vector.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `collection.query(query_texts=[q1, q2, ...])` is batch-oriented: outer index `i` corresponds to `query_texts[i]`, and the inner list holds up to `n_results` retrieved items for that query. That is why Cell 10 writes `return results["documents"][0]  # unwrap the single query's result list`.
- **Option B (Incorrect):** The outer dimension exists for batching multiple queries, not arbitrary duplication.
- **Option C (Incorrect):** `all-MiniLM-L6-v2` outputs 384-dimensional vectors.
- **Option D (Incorrect):** The two floats `0.1992...` and `0.2890...` are the distance scores for the 2 retrieved documents, not vector halves.

</details>

---

### 73. Question

What would happen in Cell 13 of `Building a RAG Pipeline.ipynb` if `retrieve_context` returned `results["documents"]` (without `[0]`) and `build_grounded_prompt` executed `context = "\n\n".join(chunks)`?

- [ ] **A.** It would work identically because `"\n\n".join` recursively flattens nested lists.
- [ ] **B.** Python would raise a `TypeError: sequence item 0: expected str instance, list found` because `results["documents"]` is a `list[list[str]]`, not `list[str]`.
- [ ] **C.** ChromaDB would convert the nested list into a pandas DataFrame.
- [ ] **D.** OpenRouter would return HTTP 429 automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Python's `str.join()` does not flatten nested lists; every element in the iterable must be a `str`.
- **Option B (Correct):** Without `[0]`, `chunks` would be `[["doc1", "doc2"]]`, whose element `0` is a `list`, raising `TypeError: sequence item 0: expected str instance, list found`.
- **Option C (Incorrect):** `str.join()` is a built-in Python method unrelated to ChromaDB or pandas.
- **Option D (Incorrect):** The error occurs locally in Python before any API request is made.

</details>

---

### 74. Question

Inspect Cell 13 of `Building a RAG Pipeline.ipynb`:
```python
rag_prompt = ChatPromptTemplate.from_template(
    """Answer the question using ONLY the context below. \
If the answer is not contained in the context, say \
"I don't have enough information to answer that" — do not guess.

Context:
{context}

Question: {question}

Answer: """
)
```
When `build_grounded_prompt("What is CloudNest's per-file upload size limit on the Pro plan?")` runs and `print(messages[0].content)` executes, which statement accurately describes the printed output?

- [ ] **A.** The first line contains backslash characters `\` because of Python's triple-quoted string.
- [ ] **B.** The instruction sentence appears on one continuous line (because `\` escapes the line breaks), followed by a blank line, `Context:`, the two retrieved chunks separated by `\n\n`, a blank line, `Question: ...`, and `Answer:`.
- [ ] **C.** `messages` is a list of two messages: a `SystemMessage` and a `HumanMessage`.
- [ ] **D.** `messages[0].content` contains only `"The per-file upload size limit on the CloudNest Pro plan is 2GB."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** In Python string literals, a trailing backslash `\` before a newline is a line-continuation escape that removes both the backslash and the newline.
- **Option B (Correct):** Cell 13's exact printed output shows the instruction joined on one line, then `\n\nContext:\n<chunk1>\n\n<chunk2>\n\nQuestion: ...\n\nAnswer:`.
- **Option C (Incorrect):** `ChatPromptTemplate.from_template(...)` creates a single `HumanMessage` template (`len(messages) == 1`), which is why `messages[0].content` prints the entire formatted prompt. (By contrast, Pre-Read Step 3's `from_messages([("system", ...), ("human", ...)])` creates two messages.)
- **Option D (Incorrect):** `build_grounded_prompt` has not called `llm.invoke` yet, so it holds the formatted prompt, not the LLM answer.

</details>

---

### 75. Question

In Cell 21 of `Building a RAG Pipeline.ipynb` (the hands-on fill-in-the-blank exercise), a student completes `rag_answer(question, n_results=2)`:
```python
def rag_answer(question, n_results=2):
    results = collection_v2.query(query_texts=[___1___], n_results=___2___)
    chunks = results["documents"][0]
    context = "\n\n".join(___3___)
    messages = rag_prompt.format_messages(context=___4___, question=___5___)
    response = llm.invoke(___6___)
    return response.content
```
Which replacements correctly fill blanks `___1___` through `___6___`? (Select all that apply.)

- [ ] **A.** `___1___` = `question` and `___2___` = `n_results`
- [ ] **B.** `___3___` = `chunks` and `___4___` = `context`
- [ ] **C.** `___5___` = `question` and `___6___` = `messages`
- [ ] **D.** `___1___` = `"collection_v2"` and `___6___` = `context`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `collection_v2.query(query_texts=[question], n_results=n_results)` passes the user question inside a single-element list and forwards `n_results`.
- **Option B (Correct):** `"\n\n".join(chunks)` joins the unwrapped chunk strings into `context`, which is passed as `context=context`.
- **Option C (Correct):** `question=question` populates `{question}`, and `llm.invoke(messages)` sends the formatted messages to `ChatOpenAI`.
- **Option D (Incorrect):** Passing `"collection_v2"` as the query text would ignore the user's question, and `llm.invoke(context)` would omit the grounding instructions and question.

</details>

---
### 76. Question

Examine Cell 21 (the practice exercise) of `Building a RAG Pipeline.ipynb`:
```python
from langchain.prompts import ChatPromptTemplate
...
chroma_client = chromadb.Client()
collection_v2 = chroma_client.create_collection(
    name=___,
    embedding_function=___,
)
```
Which statements accurately identify potential pitfalls or requirements when completing and running Cell 21 in the same Colab notebook session? (Select all that apply.)

- [ ] **A.** In modern LangChain (`langchain 1.4.7` / `langchain-core 1.7.6`), `from langchain.prompts import ChatPromptTemplate` can fail and should be `from langchain_core.prompts import ChatPromptTemplate` (as noted in the Notes and used in Cell 13).
- [ ] **B.** Re-assigning `chroma_client = chromadb.Client()` creates a fresh in-memory client, so `collection_v2` must still be populated via `collection_v2.add(ids=..., documents=...)` before querying, even if `collection` from Cell 7 already existed.
- [ ] **C.** Cell 21 assumes `llm` from Cell 12 is already defined in notebook memory because `rag_answer` calls `llm.invoke(...)` without re-instantiating `ChatOpenAI`.
- [ ] **D.** `collection_v2` automatically inherits all 6 rows from Cell 8's `collection` without calling `.add()`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The Notes explicitly document that importing `ChatPromptTemplate` from `langchain.prompts` failed in this environment and switching to `langchain_core.prompts` fixed it.
- **Option B (Correct):** Creating a new `chromadb.Client()` and `collection_v2` creates an empty collection that must receive `ids` and `documents` via `.add(...)`.
- **Option C (Correct):** Cell 21 references `llm.invoke(...)`, relying on Cell 12 having initialized `llm`.
- **Option D (Incorrect):** A newly created collection has `count() == 0` until documents are explicitly added.

</details>

---

### 77. Question

In Cell 1 of `Building a RAG Pipeline.ipynb`, what does `ask_llm("Hello")` return if OpenRouter responds with HTTP status code `401` (invalid or expired API key)?

- [ ] **A.** It retries once after sleeping 2 seconds and then returns `"401 Unauthorized"`.
- [ ] **B.** It skips the `200` and `429` branches, enters the `else:` branch, prints `Request failed: 401 - <response.text>`, and returns `None`.
- [ ] **C.** It raises `requests.HTTPError` via `response.raise_for_status()`.
- [ ] **D.** It falls back to `all-MiniLM-L6-v2` to generate text locally.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The 2-second retry branch is triggered exclusively for `response.status_code == 429`.
- **Option B (Correct):** Tracing Cell 1 lines 62–64 shows any status other than `200` or `429` executes `print(f"Request failed: {response.status_code} - {response.text}")` and `return None`.
- **Option C (Incorrect):** `raise_for_status()` is never called in `ask_llm`.
- **Option D (Incorrect):** `all-MiniLM-L6-v2` is an embedding model, not a text-generation fallback.

</details>

---

### 78. Question

Across the topic files, three different ways of loading `all-MiniLM-L6-v2` appear. Which statements accurately match each wrapper to its file and usage? (Select all that apply.)

- [ ] **A.** `embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")` is ChromaDB's built-in wrapper used in `Building a RAG Pipeline.ipynb` and `chroma2.py`.
- [ ] **B.** `SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")` is used directly in `chroma1.py` with `.encode(..., normalize_embeddings=True)` to compute numpy arrays/lists manually.
- [ ] **C.** `HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")` is LangChain's embedding wrapper used in `langchroma.py`, `langchroma.ipynb`, and the Pre-Read.
- [ ] **D.** Each of these three wrappers produces vectors of a different dimension (128, 384, and 768 respectively).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `Building a RAG Pipeline.ipynb` Cell 6 and `chroma2.py` pass `SentenceTransformerEmbeddingFunction` to Chroma's `create_collection`.
- **Option B (Correct):** `chroma1.py` loads `SentenceTransformer` directly and calls `.encode(...)` for both documents and the query.
- **Option C (Correct):** `langchroma.py`, `langchroma.ipynb`, and Pre-Read Step 1 use `langchain_huggingface.HuggingFaceEmbeddings`.
- **Option D (Incorrect):** All three wrap the exact same underlying `all-MiniLM-L6-v2` model, which outputs 384-dimensional vectors.

</details>

---

### 79. Question

In `langchroma.ipynb` (Cells 5 and 6), the 10-document Python/Java/ML collection is queried with `query = "What are the benefits and applications of Python?"` and `k=3`. Compare the actual outputs of `db.similarity_search(query=query, k=3)` (Cell 5) and `db.max_marginal_relevance_search(query=query, k=3, fetch_k=10, lambda_mult=0.5)` (Cell 6).

- [ ] **A.** Similarity search returns 3 Python application sentences (ML, data science/analytics, AI), whereas MMR returns Python ML, Python easy for beginners, and `"Java is widely used for enterprise application development."`
- [ ] **B.** Both similarity search and MMR return the exact same 3 documents in identical order.
- [ ] **C.** Similarity search returns 3 Java sentences, whereas MMR returns 3 Deep Learning sentences.
- [ ] **D.** MMR drops the #1 top similarity hit (`"Python is widely used in machine learning."`) and replaces all 3 results.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 5 prints: (1) ML, (2) data science and analytics, (3) AI development. Cell 6 (MMR) keeps (1) ML, swaps (2) to `"Python is an easy programming language for beginners."` (covering "benefits"), and picks (3) `"Java is widely used for enterprise application development."` for diversity.
- **Option B (Incorrect):** MMR explicitly penalizes redundancy with already-selected Python application chunks, changing picks 2 and 3.
- **Option C (Incorrect):** Java was not in the top 3 of plain similarity search because the query asks about Python.
- **Option D (Incorrect):** The #1 result in both Cell 5 and Cell 6 is `"Python is widely used in machine learning."` because diversity penalty is `0` on the very first pick.

</details>

---

### 80. Question

In Cell 7 of `langchroma.ipynb`, the retriever uses `search_type="mmr"` with `k=4, fetch_k=20, lambda_mult=0.5` for `"What are the benefits and applications of Python?"`. Which 4 documents appear in the executed cell output?

- [ ] **A.** Python ML, Python beginners, Python NumPy/Pandas libraries, Java enterprise
- [ ] **B.** Python ML, Python data science, Python AI, Deep learning subset
- [ ] **C.** Java OOP, Java enterprise, ML algorithms, Deep learning subset
- [ ] **D.** Python syntax, Python beginners, Python data science, Python AI

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 7's exact output is:
  1. `Python is widely used in machine learning.`
  2. `Python is an easy programming language for beginners.`
  3. `Python provides many powerful libraries like NumPy and Pandas.`
  4. `Java is widely used for enterprise application development.`
- **Option B (Incorrect):** With `k=4` and MMR, Python beginners and NumPy/Pandas are prioritized ahead of redundant ML/AI/DS sentences, and Java enterprise appears 4th.
- **Option C (Incorrect):** Python ML is always rank 1 for a Python query.
- **Option D (Incorrect):** Java enterprise appears in the 4th slot due to MMR's diversity penalty.

</details>

---

### 81. Question

Compare the document IDs stored in ChromaDB by `chroma1.py` (`ids=[str(i) for i in range(len(documents))]` for 10 documents) versus `Building a RAG Pipeline.ipynb` Cell 8 (`ids=[str(i) for i in docs_df["doc_id"]]` for 6 documents). What are the exact ID lists?

- [ ] **A.** `chroma1.py` stores `["0", "1", ..., "9"]` (0-indexed), whereas `Building a RAG Pipeline.ipynb` stores `["1", "2", "3", "4", "5", "6"]` (1-indexed from `doc_id`).
- [ ] **B.** Both store `["1", "2", ..., "N"]`.
- [ ] **C.** `chroma1.py` stores integer IDs `[0, 1, ..., 9]`, whereas the notebook stores UUID strings.
- [ ] **D.** `chroma1.py` stores `["doc_0", ..., "doc_9"]`, whereas the notebook stores `["0", ..., "5"]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `range(len(documents))` produces `0` through `9`, while `docs_df["doc_id"]` starts at `1` through `6` (`0: doc_id=1`, `1: doc_id=2`, etc. in Cell 3 output). Both cast each integer with `str(i)`.
- **Option B (Incorrect):** `range(10)` starts at `0`, not `1`.
- **Option C (Incorrect):** Both explicitly convert integers to strings with `str(i)`. (Note: LangChain's `Chroma.from_documents` auto-generates UUIDs when `ids` is omitted.)
- **Option D (Incorrect):** Neither script adds a `"doc_"` prefix.

</details>

---

### 82. Question

Look at lines 76–79 of `chroma1.py`:
```python
similarity_results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)
```
Why does `chroma1.py` pass `query_embeddings=[query_embedding]` instead of `query_texts=[query]` (as done in `chroma2.py` and `Building a RAG Pipeline.ipynb`)?

- [ ] **A.** `chroma1.py` created the collection without an `embedding_function` and pre-computed normalized embeddings externally via `SentenceTransformer.encode()`, so it passes the vector directly via `query_embeddings`.
- [ ] **B.** `PersistentClient` rejects `query_texts` in all versions of ChromaDB.
- [ ] **C.** `query_texts` only works when `n_results=2`.
- [ ] **D.** Passing `query_embeddings` tells ChromaDB to skip cosine distance and return random documents.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `chroma1.py`, `client.get_or_create_collection(name="mmr_demo", metadata={"hnsw:space": "cosine"})` does not attach an `embedding_function`; instead, `SentenceTransformer.encode(..., normalize_embeddings=True)` creates `document_embeddings` (passed to `upsert`) and `query_embedding` (passed to `query_embeddings`).
- **Option B (Incorrect):** `PersistentClient` supports `query_texts` whenever an `embedding_function` is configured (or using Chroma's default embedding function).
- **Option C (Incorrect):** `n_results` can be any positive integer.
- **Option D (Incorrect):** `query_embeddings` uses the exact same HNSW cosine index configured on the collection.

</details>

---

### 83. Question

Trace the custom `mmr_search` function in `chroma1.py` (lines 88–146) during the very first iteration of the `while len(selected_indices) < k` loop (`len(selected_indices) == 0`):
```python
if len(selected_indices) == 0:
    diversity = 0
...
mmr_score = lambda_mult * relevance - (1 - lambda_mult) * diversity
```
Assuming `lambda_mult > 0` (such as `0.5`), which document index is guaranteed to be chosen first?

- [ ] **A.** The document with the lowest cosine similarity to the query
- [ ] **B.** The document with the highest `relevance` (`similarity[idx]`) to the query — identical to rank #1 of normal similarity search
- [ ] **C.** Always `idx = 0` regardless of query
- [ ] **D.** The document longest in character count

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Maximizing `lambda_mult * relevance` with `lambda_mult > 0` selects maximum relevance, not minimum.
- **Option B (Correct):** When `selected_indices` is empty, `diversity = 0`, so `mmr_score = lambda_mult * relevance`. Since `lambda_mult > 0` is a positive constant across all candidates, the highest `relevance` document wins first.
- **Option C (Incorrect):** `idx` iterates over `candidate_indices` sorted by descending similarity, picking whichever index maximizes `similarity[idx]`.
- **Option D (Incorrect):** Character length does not appear in `mmr_score`.

</details>

---

### 84. Question

In `chroma1.py`, on iteration 2 and later (`len(selected_indices) > 0`), `mmr_search` computes:
```python
selected_embeddings = document_embeddings[selected_indices]
diversity = np.max(np.dot(selected_embeddings, document_embeddings[idx]))
mmr_score = lambda_mult * relevance - (1 - lambda_mult) * diversity
```
Which statements accurately describe how `lambda_mult` and `diversity` behave in this formula? (Select all that apply.)

- [ ] **A.** Despite the variable name `diversity`, `np.max(np.dot(...))` actually measures the candidate's maximum redundancy (similarity) to already-selected documents, which is why it is subtracted (`- (1 - lambda_mult) * diversity`).
- [ ] **B.** Setting `lambda_mult = 1.0` eliminates the redundancy penalty completely (`0 * diversity`), reducing MMR to pure relevance ranking (identical to normal similarity search).
- [ ] **C.** Setting `lambda_mult = 0.0` ignores query relevance (`0 * relevance`) and purely minimizes similarity to already-selected documents among the top `fetch_k` candidates.
- [ ] **D.** Lowering `lambda_mult` toward `0.0` increases preference for query relevance and decreases diversity.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `np.max(np.dot(selected_embeddings, document_embeddings[idx]))` is high when `idx` is nearly identical to an already-chosen document; subtracting `(1 - lambda_mult) * diversity` penalizes redundant picks.
- **Option B (Correct):** When `lambda_mult = 1.0`, `(1 - lambda_mult) = 0`, so `mmr_score = 1.0 * relevance`.
- **Option C (Correct):** When `lambda_mult = 0.0`, `mmr_score = -diversity`, purely minimizing overlap with `selected_embeddings` inside `candidate_indices`.
- **Option D (Incorrect):** The opposite is true: smaller `lambda_mult` reduces the weight on `relevance` and increases the weight on `-diversity` (maximizing diversity).

</details>

---

### 85. Question

In `chroma1.py` line 106:
```python
candidate_indices = np.argsort(similarity)[::-1][:fetch_k]
```
What does each operation in this expression accomplish?

- [ ] **A.** `np.argsort(similarity)` returns indices sorted in ascending similarity order; `[::-1]` reverses them to descending order (highest similarity first); `[:fetch_k]` keeps the top `fetch_k` candidate indices.
- [ ] **B.** `np.argsort(similarity)` returns similarity floats sorted descending; `[::-1]` negates them; `[:fetch_k]` deletes the last `fetch_k` items.
- [ ] **C.** `[::-1]` normalizes all vectors to unit length.
- [ ] **D.** `[:fetch_k]` drops the top `fetch_k` documents and keeps only the worst matches.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.argsort` always sorts ascending by index; Python slice `[::-1]` reverses to descending order, and `[:fetch_k]` slices the top `fetch_k` highest-similarity document indices.
- **Option B (Incorrect):** `np.argsort` returns integer indices, not float values, and `[::-1]` reverses order rather than negating signs.
- **Option C (Incorrect):** Vector normalization happens earlier in `encode(..., normalize_embeddings=True)`.
- **Option D (Incorrect):** After reversing to descending order, `[:fetch_k]` selects the best `fetch_k` candidates, not the worst.

</details>

---

### 86. Question

In `chroma1.py` lines 116–119 inside `mmr_search`:
```python
for idx in candidate_indices:
    if idx in selected_indices:
        continue
```
What bug would occur if those two lines (`if idx in selected_indices: continue`) were deleted?

- [ ] **A.** Nothing would change because `np.dot` skips duplicate indices automatically.
- [ ] **B.** An already-selected document could still outscore unchosen candidates (or tie) and get appended to `selected_indices` multiple times, returning duplicate documents in `mmr_results`.
- [ ] **C.** Python would raise a `KeyError` on `documents[i]`.
- [ ] **D.** `PersistentClient` would erase `./chroma_db`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** The `for` loop iterates over all `candidate_indices` on every `while` pass unless already-selected indices are explicitly skipped.
- **Option B (Correct):** Without skipping `idx in selected_indices`, `selected_indices` could select the same high-relevance index repeatedly (especially if `lambda_mult` is high), causing duplicate entries in the returned `k` documents.
- **Option C (Incorrect):** `documents` is a Python list indexed by integer `i`, which never raises `KeyError`.
- **Option D (Incorrect):** `mmr_search` operates purely on in-memory numpy arrays and never touches `./chroma_db`.

</details>

---

### 87. Question

Compare how the embedding model argument is named in Pre-Read Step 1 (`Chroma(...)` constructor) versus `langchroma.py` line 35 (`Chroma.from_documents(...)`):
- Pre-Read: `Chroma(persist_directory="./chroma_policies", collection_name="policies", embedding_function=emb)`
- `langchroma.py`: `Chroma.from_documents(documents=documents, embedding=embedding_model, collection_name="mmr_demo", persist_directory="./chroma_db")`

Which statement is accurate about these two `langchain_chroma.Chroma` APIs?

- [ ] **A.** Both use the exact same keyword argument name `embedding_function`.
- [ ] **B.** Opening an existing persisted store with `Chroma(...)` uses `embedding_function=...`, whereas the `Chroma.from_documents(...)` factory method uses `embedding=...`.
- [ ] **C.** `Chroma.from_documents` does not support `persist_directory`.
- [ ] **D.** `Chroma(...)` constructor rejects `collection_name`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Passing `embedding=` to `Chroma(...)` or `embedding_function=` to `Chroma.from_documents(...)` can cause parameter mismatches because the two signatures name the parameter differently.
- **Option B (Correct):** As directly observed in Pre-Read Step 1 (`embedding_function=emb`) and `langchroma.py` (`embedding=embedding_model`), the constructor and classmethod use different keyword names.
- **Option C (Incorrect):** `langchroma.py` line 39 explicitly passes `persist_directory="./chroma_db"` to `Chroma.from_documents(...)`.
- **Option D (Incorrect):** Pre-Read Step 1 passes `collection_name="policies"` to `Chroma(...)`.

</details>

---

### 88. Question

Compare the two ways `ChatPromptTemplate` is constructed across the source files:
1. Pre-Read Step 3: `ChatPromptTemplate.from_messages([("system", system_msg), ("human", "{input}")])`
2. `Building a RAG Pipeline.ipynb` Cell 13: `ChatPromptTemplate.from_template("Answer the question using ONLY...")`

What is the structural difference in the list returned by `.format_messages(...)`?

- [ ] **A.** `from_messages` produces a list of 2 message objects (`SystemMessage` + `HumanMessage`), whereas `from_template` produces a list of 1 `HumanMessage` object containing instructions, context, and question combined.
- [ ] **B.** `from_template` produces 3 messages (`SystemMessage`, `AIMessage`, `HumanMessage`).
- [ ] **C.** `from_messages` returns a plain string rather than a list.
- [ ] **D.** `from_template` cannot accept `{context}` and `{question}` together.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `from_messages([("system", ...), ("human", ...)])` creates two role-separated messages; `from_template(...)` creates a single `HumanMessage` (`messages[0].content` in Cell 13).
- **Option B (Incorrect):** `from_template` wraps the entire template into one `HumanMessage`.
- **Option C (Incorrect):** Both `format_messages(...)` calls return a Python `list` of LangChain `BaseMessage` objects.
- **Option D (Incorrect):** Cell 13 explicitly uses both `{context}` and `{question}` inside `from_template(...)`.

</details>

---

### 89. Question

In Pre-Read Step 4:
```python
doc_prompt = PromptTemplate.from_template("[{source}]\n{page_content}")
combine_docs_chain = create_stuff_documents_chain(llm, prompt, document_prompt=doc_prompt)
```
Where do the values for `{source}` and `{page_content}` come from for each retrieved LangChain `Document` `d`?

- [ ] **A.** `{source}` is looked up from `d.metadata["source"]`, and `{page_content}` is read from `d.page_content`.
- [ ] **B.** Both `{source}` and `{page_content}` come from `ChatOpenAI`'s system prompt.
- [ ] **C.** `{source}` is the ChromaDB `collection_name`, and `{page_content}` is the `persist_directory`.
- [ ] **D.** `{source}` is generated by `HuggingFaceEmbeddings`, and `{page_content}` is the embedding vector.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** LangChain's `format_document(d, doc_prompt)` merges `d.metadata` and `{"page_content": d.page_content}`, so `{source}` resolves from `d.metadata["source"]` and `{page_content}` from `d.page_content`.
- **Option B (Incorrect):** `doc_prompt` formats the retrieved `Document` objects before passing them into `{context}`.
- **Option C (Incorrect):** Collection name and persist directory are database configuration strings, not per-document metadata/content.
- **Option D (Incorrect):** Embeddings are numerical vectors not inserted into the text prompt.

</details>

---

### 90. Question

In Pre-Read Step 6:
```python
for d in result["context"]:
    print("   source:", d.metadata.get("source"), "page", d.metadata.get("page"))
```
Suppose a retrieved `Document` has `d.metadata = {"source": "returns_policy.pdf"}` (no `"page"` key), and `doc_prompt` only references `{source}` and `{page_content}`. What does the loop print for that document?

- [ ] **A.** It raises `KeyError: 'page'`.
- [ ] **B.** It prints `   source: returns_policy.pdf page None` safely because `dict.get("page")` returns `None` when the key is absent.
- [ ] **C.** It prints `   source: returns_policy.pdf page 1` by guessing page 1.
- [ ] **D.** It skips printing the document completely.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Using `.get("page")` instead of `["page"]` avoids raising `KeyError`.
- **Option B (Correct):** Python's `dict.get("page")` returns `None` when `"page"` is missing from `d.metadata`, and `doc_prompt` does not fail because `{page}` is not referenced inside `doc_prompt`.
- **Option C (Incorrect):** `.get("page")` defaults to `None`, not `1`.
- **Option D (Incorrect):** The loop executes for every `Document` in `result["context"]`.

</details>

---

### 91. Question

Examine Cells 16 and 17 of `Building a RAG Pipeline.ipynb`:
```python
print(answer_grounded("What is CloudNest's per-file upload size limit on the Pro plan?"))
print(answer_grounded("How do I turn on two-factor authentication?"))
```
What exact grounded responses were produced by GPT-4o mini (`temperature=0`) in the executed notebook? (Select all that apply.)

- [ ] **A.** `"The per-file upload size limit on the CloudNest Pro plan is 2GB."`
- [ ] **B.** `"Enable 2FA under Settings > Security > Two-Factor Authentication."`
- [ ] **C.** `"As of my last knowledge update in October 2023, CloudNest's Pro plan had a per-file upload size limit of 5GB."`
- [ ] **D.** `"I don't have enough information to answer that."`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B**

#### Explanations:
- **Option A (Correct):** Cell 16 output is literally `"The per-file upload size limit on the CloudNest Pro plan is 2GB."`.
- **Option B (Correct):** Cell 17 output is literally `"Enable 2FA under Settings > Security > Two-Factor Authentication."`.
- **Option C (Incorrect):** That was the ungrounded hallucinated output in Cell 2, not Cell 16.
- **Option D (Incorrect):** That was the grounded output in Cell 20 for `"Does CloudNest integrate with Slack?"`.

</details>

---

### 92. Question

Look at Cell 12 of `Building a RAG Pipeline.ipynb`:
```python
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=userdata.get("OPENROUTER_API_KEY"),
    temperature=0,
)
```
Why would running Cell 12 directly in a local Jupyter notebook (without first adapting `api_key=...`) fail, even though Cell 0 succeeded?

- [ ] **A.** Because Cell 0 safely caught `from google.colab import userdata` and stored the key in `OPENROUTER_API_KEY`, whereas Cell 12 calls `userdata.get(...)` directly without checking whether `userdata` exists locally.
- [ ] **B.** Because `ChatOpenAI` does not accept `temperature=0`.
- [ ] **C.** Because `openai/gpt-4o-mini` is blocked on local Jupyter servers.
- [ ] **D.** Because `base_url` must use `http://` locally instead of `https://`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 0, `OPENROUTER_API_KEY` was already resolved via `try/except` (`userdata` or `os.environ`). Cell 12 (and Cell 1) bypassed that variable and called `userdata.get("OPENROUTER_API_KEY")` directly, which raises `NameError: name 'userdata' is not defined` outside Colab; passing `api_key=OPENROUTER_API_KEY` fixes it cleanly.
- **Option B (Incorrect):** `temperature=0` is completely valid in `ChatOpenAI`.
- **Option C (Incorrect):** OpenRouter works identically from local machines and Colab.
- **Option D (Incorrect):** `https://openrouter.ai/api/v1` is required everywhere.

</details>

---

### 93. Question

Compare `answer_ungrounded(question)` and `answer_grounded(question)` in Cells 16 and 18 of `Building a RAG Pipeline.ipynb`:
```python
def answer_grounded(question, n_results=2):
    messages = build_grounded_prompt(question, n_results=n_results)
    response = llm.invoke(messages)
    return response.content

def answer_ungrounded(question):
    response = llm.invoke(question)
    return response.content
```
What input type is passed to `llm.invoke(...)` in each function, and why do both work with `ChatOpenAI`?

- [ ] **A.** `answer_grounded` passes a list of LangChain `BaseMessage` objects (`messages`) containing the grounding instruction, retrieved chunks, and question; `answer_ungrounded` passes a bare `str` (`question`), which `ChatOpenAI.invoke()` automatically wraps as a single user message.
- [ ] **B.** Both pass a ChromaDB `Collection` object to `llm.invoke(...)`.
- [ ] **C.** `answer_ungrounded` passes a 384-dimensional numpy vector to `llm.invoke(...)`.
- [ ] **D.** `answer_grounded` passes `response.content` recursively back into `llm.invoke(...)`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `rag_prompt.format_messages(...)` returns `[HumanMessage(...)]`, while `answer_ungrounded` passes the raw string `question`; LangChain's `ChatOpenAI.invoke()` accepts both message lists and plain strings.
- **Option B (Incorrect):** ChromaDB collections are queried inside `retrieve_context`, never passed to `llm.invoke`.
- **Option C (Incorrect):** `ChatOpenAI.invoke` takes text/messages, not embedding vectors.
- **Option D (Incorrect):** `response.content` is returned to the caller as the final string answer.

</details>

---

### 94. Question

Notice that both `chroma1.py` and `langchroma.py` point to `persist_directory="./chroma_db"` (or `path="./chroma_db"`) and `collection_name="mmr_demo"` with the same 10-document Python/Java/ML list. However, `chroma1.py` inserts with explicit IDs `"0"`–`"9"`, whereas `langchroma.py` calls `Chroma.from_documents(documents=documents, ...)` without passing `ids`. If you run `chroma1.py` first and then `langchroma.py` against the same `./chroma_db` directory, what happens to the `"mmr_demo"` collection?

- [ ] **A.** `langchroma.py` overwrites IDs `"0"`–`"9"` cleanly, leaving 10 documents.
- [ ] **B.** `Chroma.from_documents` auto-generates 10 new UUID IDs and adds them alongside `"0"`–`"9"`, resulting in 20 documents (duplicated texts) inside `"mmr_demo"`.
- [ ] **C.** ChromaDB deletes `"mmr_demo"` automatically whenever `langchain_chroma` opens a `chroma1.py` directory.
- [ ] **D.** `langchroma.py` raises `ValueError` because `chroma1.py` used `upsert`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Overwriting only happens when identical IDs are supplied (as `chroma1.py` does with `"0"`–`"9"`).
- **Option B (Correct):** When `ids` is omitted in `Chroma.from_documents`, LangChain generates fresh UUID strings for each `Document`, appending 10 new entries alongside the existing `"0"`–`"9"` entries (resulting in 20 records).
- **Option C (Incorrect):** `Chroma.from_documents` opens and appends to the existing persisted collection rather than wiping it.
- **Option D (Incorrect):** Both scripts use compatible 384-dimensional `all-MiniLM-L6-v2` embeddings in the same cosine collection.

</details>

---

### 95. Question

In Pre-Read Step 1 for FAISS:
```python
vectordb = FAISS.load_local("faiss_policies", emb, allow_dangerous_deserialization=True)
print(vectordb.index.ntotal)  # must be > 0
```
What does `vectordb.index.ntotal` measure, and what is its role compared to `vectordb._collection.count()` in ChromaDB?

- [ ] **A.** Both verify that the loaded vector store actually contains stored embedding vectors (`> 0`) rather than an empty index (guarding against failure P2).
- [ ] **B.** `ntotal` measures the dimensionality (`384`), while `count()` measures the LLM temperature (`0`).
- [ ] **C.** `ntotal` counts the number of characters in the system prompt.
- [ ] **D.** `ntotal` returns the OpenRouter API rate-limit quota remaining.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In FAISS, `index.ntotal` is the total number of indexed vectors, serving the exact same sanity-check purpose as Chroma's `_collection.count()` (catching empty/missing index P2).
- **Option B (Incorrect):** Dimensionality in FAISS is `index.d` (384), while `index.ntotal` is the vector count.
- **Option C (Incorrect):** System prompt length is unrelated to the FAISS index.
- **Option D (Incorrect):** FAISS runs locally and has no connection to OpenRouter quotas.

</details>

---

### 96. Question

In Pre-Read Step 5, a developer uses the legacy `RetrievalQA` chain:
```python
qa = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    return_source_documents=True,
)
```
Instead of `qa.invoke({"query": "Can I return an opened laptop after 40 days?"})`, they mistakenly call `qa.invoke({"input": "Can I return an opened laptop after 40 days?"})`. What happens?

- [ ] **A.** `RetrievalQA` works identically with either `"input"` or `"query"`.
- [ ] **B.** `RetrievalQA` fails with a missing input key error because legacy `RetrievalQA` expects `"query"` (unlike `create_retrieval_chain`, which expects `"input"`).
- [ ] **C.** `RetrievalQA` automatically switches `chain_type` from `"stuff"` to `"mmr"`.
- [ ] **D.** ChromaDB deletes the `"policies"` collection.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Legacy `RetrievalQA` strictly declares `"query"` as its default input key.
- **Option B (Correct):** As warned in Pre-Read Step 3 & Step 5, `create_retrieval_chain` uses `"input"`, whereas legacy `RetrievalQA` expects `"query"`. Passing `"input"` without `"query"` causes a missing-key `ValueError`.
- **Option C (Incorrect):** `"stuff"` is a document-combining method, not a retriever search type, and does not switch on error.
- **Option D (Incorrect):** Input key validation happens in LangChain before querying ChromaDB.

</details>

---

### 97. Question

In Cell 9 of `Building a RAG Pipeline.ipynb`, ChromaDB prints:
```rust
[["If a file upload fails...", "CloudNest Pro plan costs $9/month..."]]
[[0.19921469688415527, 0.28906112909317017]]
```
Why is the upload-failure document (`0.1992`) returned as the #1 match ahead of the Pro plan pricing document (`0.2891`)?

- [ ] **A.** Because `results["distances"]` reports vector distance (smaller = closer), so `0.1992 < 0.2891` means the upload-failure chunk is closer to the query vector than the pricing chunk.
- [ ] **B.** Because ChromaDB sorts `distances` in descending order, placing smaller numbers first by accident.
- [ ] **C.** Because `"If a file upload fails..."` comes alphabetically before `"CloudNest Pro..."`.
- [ ] **D.** Because `0.1992` is the number of tokens in the first chunk.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** ChromaDB returns `distances` sorted ascending from closest (`0.1992`) to farther (`0.2891`), so the smaller distance corresponds to higher semantic similarity.
- **Option B (Incorrect):** Ascending distance order is intentional: distance `0` represents an exact match.
- **Option C (Incorrect):** Alphabetical order (`"I"` vs `"C"`) would have put `"CloudNest"` before `"If"`.
- **Option D (Incorrect):** `0.1992` is a continuous floating-point distance score, not a token count.

</details>

---

### 98. Question

In `langchroma.py` lines 56–78:
```python
similarity_results = db.similarity_search(query=query, k=3)
for i, doc in enumerate(similarity_results, 1):
    print(f"{i}. {doc.page_content}")
```
Which statements accurately describe `similarity_results` and `mmr_results` in `langchroma.py`? (Select all that apply.)

- [ ] **A.** Both return a `list` of LangChain `Document` objects (`len == 3`).
- [ ] **B.** Each `doc` exposes `.page_content` (the text string) and `.metadata` (a dictionary, empty `{}` here since none was supplied in lines 10–21).
- [ ] **C.** `enumerate(..., 1)` starts human-readable numbering at `1` (`1.`, `2.`, `3.`) instead of `0`.
- [ ] **D.** In `langchroma.py`, `similarity_results` is a nested 2D list `[[doc1, doc2, doc3]]` identical to raw `chromadb` `collection.query(...)["documents"]`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** LangChain's `similarity_search` and `max_marginal_relevance_search` take a single string `query` and return a flat `list[Document]` of length `k=3`.
- **Option B (Correct):** Every LangChain `Document` has `.page_content` and `.metadata` attributes.
- **Option C (Correct):** Passing `1` as the second argument to `enumerate` starts `i` at `1`.
- **Option D (Incorrect):** Raw `chromadb` returns a 2D list of strings `[[str, ...]]`, whereas LangChain's `Chroma` wrapper unwraps it into a flat 1D `list[Document]`.

</details>

---

### 99. Question

Examine Cell 15 of `Building a RAG Pipeline.ipynb`:
```python
messages = build_grounded_prompt("How do I turn on two-factor authentication?")
print(messages[0].content)
```
What is the exact sequence of lines inside `messages[0].content` in the executed output?

- [ ] **A.** Instruction line → `Context:` → 2FA chunk → `\n\n` → Password reset chunk → `Question: How do I turn on two-factor authentication?` → `Answer:`
- [ ] **B.** `Question:` → Password reset chunk → 2FA chunk → `Context:` → Instruction line
- [ ] **C.** Only the string `"Enable 2FA under Settings > Security > Two-Factor Authentication."`
- [ ] **D.** Instruction line → `Context:` → All 6 CloudNest documents → `Answer:`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 15's exact output places the grounding instruction first, then `Context:` with the two `n_results=2` chunks from Cell 10 (2FA chunk #1, Password reset chunk #2) separated by a blank line (`\n\n`), followed by `Question:` and `Answer:`.
- **Option B (Incorrect):** The template in Cell 13 places instructions first, then `{context}`, then `{question}`, then `Answer:`.
- **Option C (Incorrect):** `build_grounded_prompt` returns the formatted prompt, not the LLM answer.
- **Option D (Incorrect):** `n_results=2` retrieves only 2 chunks, not all 6 documents.

</details>

---

### 100. Question

Look at line 141 inside `mmr_search` in `chroma1.py`:
```python
while len(selected_indices) < k and len(candidate_indices) > 0:
    ...
    if best_index is None:
        break
    selected_indices.append(best_index)
```
Under what scenario will `if best_index is None: break` execute and terminate the loop early with fewer than `k` results?

- [ ] **A.** When `len(candidate_indices) < k` (for example, `k=5` but the collection only contains `3` documents, so after 3 iterations every `idx` in `candidate_indices` is already in `selected_indices` and `best_index` remains `None`).
- [ ] **B.** When `lambda_mult = 0.5` and `fetch_k = 10` on a 10-document collection.
- [ ] **C.** Whenever `normalize_embeddings=True` is enabled.
- [ ] **D.** Whenever two documents contain the word `"Python"`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Once all available `candidate_indices` are in `selected_indices`, the `for` loop hits `continue` on every element, leaving `best_index = None` and cleanly breaking out of the `while` loop instead of looping infinitely.
- **Option B (Incorrect):** With `10` candidates and `k=3`, 3 distinct indices are easily chosen without exhausting `candidate_indices`.
- **Option C (Incorrect):** Normalized embeddings yield finite dot products in `[-1, 1]`, so `mmr_score > -inf` always triggers for unchosen candidates.
- **Option D (Incorrect):** Shared vocabulary never causes `best_index` to stay `None`.

</details>

---
### 101. Question

An engineering team splits 45 company policy PDFs into 12 chunks per document and indexes all of them into ChromaDB using `all-MiniLM-L6-v2` (384 dimensions). How many total floating-point coordinate values are stored across all document embedding vectors in the collection?

- [ ] **A.** 17,280
- [ ] **B.** 540
- [ ] **C.** 207,360
- [ ] **D.** 414,720

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** 45 × 384 = 17,280 ignores the 12 chunks per document.
- **Option B (Incorrect):** 45 × 12 = 540 is the number of chunks (embedding vectors), not the total floating-point coordinate values.
- **Option C (Correct):** Total chunks = 45 × 12 = 540 vectors. Each vector has 384 dimensions, so total floats = 540 × 384 = 207,360.
- **Option D (Incorrect):** 414,720 corresponds to a 768-dimensional model, not 384-dimensional `all-MiniLM-L6-v2`.

</details>

---

### 102. Question

During offline indexing, 120 support manuals are split into 8 chunks per manual and embedded once into ChromaDB. Over the next week, the online retrieval pipeline processes 340 user queries (each embedded once with the same `all-MiniLM-L6-v2` model). How many total lifetime embeddings (offline chunk embeddings plus online query embeddings) have been computed? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1300`

#### Explanations:
- Offline chunk embeddings = 120 documents × 8 chunks/document = 960 embeddings.
- Online query embeddings = 340 queries × 1 embedding/query = 340 embeddings.
- Total lifetime embeddings = 960 + 340 = 1,300.

</details>

---

### 103. Question

A ChromaDB index holds 10,000 chunk embeddings stored as 32-bit floats (`4 bytes` per coordinate) using `all-MiniLM-L6-v2` (384 dimensions). Which statements accurately compare its raw vector memory footprint against switching to a 768-dimensional model such as `all-mpnet-base-v2`? (Select all that apply.)

- [ ] **A.** With `all-MiniLM-L6-v2` (384 dimensions), the raw vectors occupy 15,360,000 bytes (≈ 15.36 MB decimal / 14.65 MiB).
- [ ] **B.** Switching to a 768-dimensional model doubles the raw vector footprint to 30,720,000 bytes.
- [ ] **C.** With `all-MiniLM-L6-v2`, 10,000 vectors × 384 dimensions contain 3,840,000 floating-point values.
- [ ] **D.** Doubling the embedding dimensions reduces the raw memory footprint by half.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** 10,000 × 384 × 4 bytes = 15,360,000 bytes.
- **Option B (Correct):** 10,000 × 768 × 4 bytes = 30,720,000 bytes, exactly double.
- **Option C (Correct):** Total floats = 10,000 × 384 = 3,840,000 floats.
- **Option D (Incorrect):** Memory scales linearly with vector dimensionality, so doubling dimensions doubles raw vector storage.

</details>

---

### 104. Question

Using the exact MMR score formula from `chroma1.py` (`mmr_score = lambda_mult * relevance - (1 - lambda_mult) * diversity`) with `lambda_mult = 0.5`, suppose two remaining candidates are being evaluated on iteration 2:
- Candidate A: `relevance = 0.82`, `diversity = 0.70`
- Candidate B: `relevance = 0.76`, `diversity = 0.20`
Which candidate wins the MMR selection and by what margin?

- [ ] **A.** Candidate A wins with score `0.06` vs `0.28`.
- [ ] **B.** Candidate B wins with score `0.28` vs Candidate A's `0.06` (margin of `0.22`).
- [ ] **C.** Both candidates tie at `0.41`.
- [ ] **D.** Candidate A wins with score `0.76` vs `0.48`.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `0.28 > 0.06`, so Candidate B has the higher MMR score.
- **Option B (Correct):**
  - Candidate A: `0.5 × 0.82 − 0.5 × 0.70 = 0.41 − 0.35 = 0.06`.
  - Candidate B: `0.5 × 0.76 − 0.5 × 0.20 = 0.38 − 0.10 = 0.28`.
  - Candidate B wins by `0.28 − 0.06 = 0.22`.
- **Option C (Incorrect):** `0.41` omits the subtraction of `(1 - lambda_mult) * diversity` on Candidate A.
- **Option D (Incorrect):** `0.76` and `0.48` sum rather than subtract the weighted terms, or omit `0.5`.

</details>

---

### 105. Question

In Cell 9 of `Building a RAG Pipeline.ipynb`, ChromaDB reports cosine distances `[0.19921469688415527, 0.28906112909317017]` for the top two chunks. Using `cosine_similarity = 1 − cosine_distance`, what is the difference in cosine similarity (`similarity_1 − similarity_2`) between the #1 chunk and #2 chunk? (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.09`

#### Explanations:
- Chunk 1 similarity = `1 − 0.1992147 ≈ 0.8007853`.
- Chunk 2 similarity = `1 − 0.2890611 ≈ 0.7109389`.
- Difference = `0.8007853 − 0.7109389 = 0.0898464` (equivalently `0.2890611 − 0.1992147 = 0.0898464`), which rounds to `0.09`.

</details>

---

### 106. Question

A RAG model has a `4,096`-token context window. The fixed prompt overhead consists of a `250`-token system instruction, a `40`-token user question, and `512` tokens reserved for `max_tokens` (model output). If every retrieved chunk averages `450` tokens, what is the maximum integer `k` (number of chunks) that fits cleanly inside the context window?

- [ ] **A.** 6
- [ ] **B.** 7
- [ ] **C.** 8
- [ ] **D.** 9

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** 6 chunks use `6 × 450 = 2,700` tokens, leaving `594` tokens unused — enough for one more `450`-token chunk.
- **Option B (Correct):** Available chunk budget = `4,096 − 250 − 40 − 512 = 3,294` tokens. `floor(3,294 / 450) = 7` chunks (`7 × 450 = 3,150 ≤ 3,294`).
- **Option C (Incorrect):** 8 chunks require `8 × 450 = 3,600` tokens, exceeding the `3,294`-token budget (`total = 4,402 > 4,096`).
- **Option D (Incorrect):** 9 chunks would require `4,050` tokens for chunks alone.

</details>

---

### 107. Question

To quantify failure mode P4 (Context overload), compare `k=4` versus `k=25` when each retrieved chunk is `350` tokens, fixed system + question tokens equal `150`, and the model window limit is `8,192` tokens. Which statements are true? (Select all that apply.)

- [ ] **A.** With `k=4`, total prompt input tokens are `1,550`, comfortably fitting inside `8,192`.
- [ ] **B.** With `k=25`, total prompt input tokens jump to `8,900`, exceeding the `8,192`-token limit before counting output tokens.
- [ ] **C.** Raising `k` from `4` to `25` adds `7,350` extra input tokens per query.
- [ ] **D.** `k=25` keeps prompt tokens lower than `k=4` because ChromaDB compresses chunks automatically.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `150 + (4 × 350) = 150 + 1,400 = 1,550` tokens.
- **Option B (Correct):** `150 + (25 × 350) = 150 + 8,750 = 8,900 > 8,192` tokens.
- **Option C (Correct):** Extra tokens = `(25 − 4) × 350 = 21 × 350 = 7,350` tokens.
- **Option D (Incorrect):** ChromaDB returns full uncompressed chunk strings; stuffing more chunks strictly increases prompt tokens.

</details>

---

### 108. Question

In Cell 18 of `Building a RAG Pipeline.ipynb`, the `for q in test_questions:` loop iterates over 3 questions (`Pro plan upload limit`, `SMS-based 2FA`, and `Linux offline sync`) and calls both `answer_ungrounded(q)` and `answer_grounded(q)` on each iteration. Assuming no HTTP 429 retries occur, how many total `llm.invoke(...)` API calls execute during Cell 18? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `6`

#### Explanations:
- There are 3 questions in `test_questions`.
- Each iteration calls `answer_ungrounded(q)` (1 `llm.invoke` call) and `answer_grounded(q)` (1 `llm.invoke` call) = 2 LLM calls per question.
- Total `llm.invoke(...)` calls = 3 × 2 = 6.

</details>

---

### 109. Question

In `chroma1.py`, `documents` has 10 strings and `all-MiniLM-L6-v2` outputs 384-dimensional vectors. Inside `mmr_search`, `document_embeddings` has shape `(10, 384)` and `query_embedding` has shape `(384,)`. On iteration 2 of the `while` loop (`len(selected_indices) == 1`), what are the exact numpy array shapes of `similarity` (line 100) and `np.dot(selected_embeddings, document_embeddings[idx])` (line 129)?

- [ ] **A.** `similarity` has shape `(10,)` and `np.dot(selected_embeddings, document_embeddings[idx])` has shape `(1,)`.
- [ ] **B.** `similarity` has shape `(384,)` and `np.dot(...)` has shape `(10, 10)`.
- [ ] **C.** `similarity` has shape `(10, 384)` and `np.dot(...)` has shape `(384,)`.
- [ ] **D.** Both are Python floats rather than 1D numpy arrays.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `(10, 384) @ (384,)` yields a 1D vector of shape `(10,)` (one similarity per document). On iteration 2, `selected_embeddings = document_embeddings[selected_indices]` has shape `(1, 384)`, and `(1, 384) @ (384,)` yields shape `(1,)`, from which `np.max(...)` extracts a scalar.
- **Option B (Incorrect):** Matrix multiplication contracts the inner `384` dimension, leaving `(10,)` and `(1,)`.
- **Option C (Incorrect):** `(10, 384)` is the input `document_embeddings` shape, not the dot-product output.
- **Option D (Incorrect):** Multiplying a 2D array by a 1D vector produces a 1D array, not a scalar float directly (which is why `np.max` is called on line 128).

</details>

---

### 110. Question

In an online RAG pipeline using `all-MiniLM-L6-v2` and ChromaDB, a single query spends `15 ms` computing the query embedding, `8 ms` searching ChromaDB, `2 ms` formatting `ChatPromptTemplate`, and `620 ms` waiting for GPT-4o mini generation over OpenRouter. What is the total end-to-end query latency in milliseconds? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `645`

#### Explanations:
- Total latency = query embedding (`15 ms`) + vector search (`8 ms`) + prompt formatting (`2 ms`) + LLM generation (`620 ms`) = `645 ms`.

</details>

---

### 111. Question

Trace the `ask_llm` retry branch in Cell 1 of `Building a RAG Pipeline.ipynb`: the first `requests.post(...)` takes `180 ms` and returns status `429`. The function logs `"Rate limited, retrying once after 2s..."`, runs `time.sleep(2)`, and sends a second `requests.post(...)` that takes `540 ms` and returns status `200`. What is the total elapsed time for this `ask_llm` call?

- [ ] **A.** `720 ms` (`0.72 s`)
- [ ] **B.** `2,180 ms` (`2.18 s`)
- [ ] **C.** `2,720 ms` (`2.72 s`)
- [ ] **D.** `4,540 ms` (`4.54 s`)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `720 ms` omits the 2-second (`2,000 ms`) `time.sleep(2)` delay.
- **Option B (Incorrect):** `2,180 ms` omits the `540 ms` retry HTTP round-trip.
- **Option C (Correct):** `180 ms` (initial 429 request) + `2,000 ms` (`time.sleep(2)`) + `540 ms` (retry 200 request) = `2,720 ms` (`2.72 s`).
- **Option D (Incorrect):** `ask_llm` retries only once (`2s`), not twice (`4s`).

</details>

---

### 112. Question

A ChromaDB `PersistentClient` collection `"cloudnest_support"` starts with `6` documents (`ids = ["1", "2", "3", "4", "5", "6"]`, matching `Building a RAG Pipeline.ipynb`). Later, an engineer runs `collection.upsert(...)` passing `ids = ["1", "2", "7", "8", "9"]` with updated/new texts. Which statements about the resulting collection state are true? (Select all that apply.)

- [ ] **A.** `collection.count()` becomes `9` (6 original IDs plus 3 newly inserted IDs `"7"`, `"8"`, `"9"`).
- [ ] **B.** Existing documents `"1"` and `"2"` are updated in place without creating duplicate entries for IDs `"1"` and `"2"`.
- [ ] **C.** Total documents stored becomes `11` because `upsert` always appends duplicates.
- [ ] **D.** Documents `"3"`, `"4"`, `"5"`, and `"6"` remain preserved in the persisted collection.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** IDs `"1"` and `"2"` overwrite in place, while `"7"`, `"8"`, `"9"` add 3 new entries, giving `6 + 3 = 9`.
- **Option B (Correct):** By definition, `upsert` updates existing IDs and inserts new IDs.
- **Option C (Incorrect):** `upsert` does not duplicate existing IDs.
- **Option D (Correct):** Untouched IDs `"3"`–`"6"` remain intact in the `PersistentClient` collection.

</details>

---

### 113. Question

In `Building a RAG Pipeline.ipynb` Cell 13, `build_grounded_prompt` builds the context string via `context = "\n\n".join(chunks)` with `n_results=2`. If `chunks[0]` is `185` characters long and `chunks[1]` is `152` characters long, what is the exact character length `len(context)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `339`

#### Explanations:
- `"\n\n"` contains 2 characters (two newline `\n` characters).
- `len(context) = len(chunks[0]) + len("\n\n") + len(chunks[1]) = 185 + 2 + 152 = 339`.

</details>

---

### 114. Question

A production CloudNest bot processes `1,000` grounded RAG queries via OpenRouter at `$0.15` per `1,000,000` input tokens and `$0.60` per `1,000,000` output tokens. Each query averages `650` input tokens (system instruction + 2 retrieved chunks + question) and `80` output tokens. What is the total OpenRouter API cost for the `1,000` queries?

- [ ] **A.** `$0.0975`
- [ ] **B.** `$0.1455`
- [ ] **C.** `$0.4800`
- [ ] **D.** `$1.4550`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** `$0.0975` includes only the input token cost (`650,000 × 0.15 / 1,000,000`), omitting output tokens.
- **Option B (Correct):**
  - Total input tokens = `1,000 × 650 = 650,000` → cost = `0.65 × $0.15 = $0.0975`.
  - Total output tokens = `1,000 × 80 = 80,000` → cost = `0.08 × $0.60 = $0.0480`.
  - Total cost = `$0.0975 + $0.0480 = $0.1455`.
- **Option C (Incorrect):** `$0.4800` miscomputes output tokens by a factor of 10 and omits input cost.
- **Option D (Incorrect):** `$1.4550` is 10× too large (for 10,000 queries, not 1,000).

</details>

---

### 115. Question

A batch call executes `results = collection.query(query_texts=["Q1", "Q2", "Q3", "Q4"], n_results=3)` against a ChromaDB collection containing 10 documents. How many total document strings are contained across all inner lists inside `results["documents"]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `12`

#### Explanations:
- `query_texts` contains `4` queries, so `results["documents"]` has outer length `4`.
- With `10 ≥ 3` documents in the collection, each inner list has `n_results = 3` strings.
- Total document strings returned = `4 × 3 = 12`.

</details>

---

### 116. Question

An engineer builds a RAG chain using Pre-Read Steps 1–5 (`create_retrieval_chain` + `create_stuff_documents_chain` + `doc_prompt = PromptTemplate.from_template("[{source}]\n{page_content}")`), but makes three mistakes simultaneously:
1. Uses `all-MiniLM-L6-v2` at indexing and a different 384-d model at query time.
2. Writes `{question}` in the `ChatPromptTemplate` instead of `{input}`.
3. Forgets to add a `"source"` key in `metadata` for half of the chunks.
Assuming retrieval runs first or prompt validation runs when `rag_chain.invoke({"input": "Refund policy?"})` is called, which failure raises an explicit Python error immediately vs failing silently?

- [ ] **A.** Mistake 1 (embedding mismatch, P1) fails silently without raising an error; Mistake 2 (prompt variable mismatch, P5) raises an explicit missing-variable error; Mistake 3 (missing `{source}`, P8/doc_prompt) raises an error whenever one of those metadata-less chunks is retrieved.
- [ ] **B.** Mistake 1 raises `KeyError`, while Mistake 2 fails silently.
- [ ] **C.** All three mistakes fail silently without ever raising an exception.
- [ ] **D.** Mistake 3 prevents `all-MiniLM-L6-v2` from loading.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As taught in the Pre-Read, P1 (mismatched embedding models of the same dimension) returns wrong chunks silently; P5 (`{question}` instead of `{input}`) immediately fails with `KeyError: missing variable 'question'`; and missing `source` metadata fails `doc_prompt` formatting on any query that retrieves a chunk lacking `"source"`.
- **Option B (Incorrect):** `KeyError` comes from P5 (prompt variables), not P1.
- **Option C (Incorrect):** P5 and missing `doc_prompt` metadata keys raise runtime formatting errors.
- **Option D (Incorrect):** Metadata keys do not affect loading the embedding model.

</details>

---

### 117. Question

Trace `mmr_search` in `chroma1.py` when `len(documents) == 10`, `k = 3`, and `fetch_k = 6`. Which counts accurately describe the execution of the `while len(selected_indices) < k` loop? (Select all that apply.)

- [ ] **A.** `candidate_indices` contains `6` document indices (`[:fetch_k]`).
- [ ] **B.** The outer `while` loop executes `3` iterations (`k = 3`).
- [ ] **C.** Across the 3 outer iterations, `if idx in selected_indices: continue` skips `0 + 1 + 2 = 3` already-selected checks, while evaluating `mmr_score` `6 + 5 + 4 = 15` times.
- [ ] **D.** The outer `while` loop executes `6` iterations (`fetch_k = 6`) and returns `6` documents.

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `candidate_indices = np.argsort(similarity)[::-1][:6]` has length `6`.
- **Option B (Correct):** Each outer iteration appends 1 index to `selected_indices`, stopping when `len(selected_indices) == k == 3`.
- **Option C (Correct):** Iteration 1 has `0` selected (`6` scored, `0` skipped); iteration 2 has `1` selected (`5` scored, `1` skipped); iteration 3 has `2` selected (`4` scored, `2` skipped), totaling `15` scores and `3` skips.
- **Option D (Incorrect):** `mmr_search` stops at `k = 3` returned documents, not `fetch_k = 6`.

</details>

---

### 118. Question

Using the MMR formula in `chroma1.py` (`mmr_score = lambda_mult * relevance - (1 - lambda_mult) * diversity`), calculate `mmr_score` when `lambda_mult = 0.7`, `relevance = 0.80`, and `diversity = 0.50`. (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.41`

#### Explanations:
- `mmr_score = 0.7 × 0.80 − (1 − 0.7) × 0.50`
- `= 0.56 − 0.3 × 0.50`
- `= 0.56 − 0.15 = 0.41`.

</details>

---

### 119. Question

A 4,200-character policy document is chunked offline with `chunk_size = 1,000` characters and `chunk_overlap = 200` characters (giving a sliding-window stride of `1,000 − 200 = 800` characters). Assuming chunks start at index `0` and the final chunk ends cleanly at character `4,200`, how many chunks are created?

- [ ] **A.** 4
- [ ] **B.** 5
- [ ] **C.** 6
- [ ] **D.** 7

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** 4 chunks with stride 800 only reach character `2,400 + 1,000 = 3,400`, missing the last 800 characters.
- **Option B (Correct):** The 5 chunk windows are `[0:1000]`, `[800:1800]`, `[1600:2600]`, `[2400:3400]`, and `[3200:4200]` — exactly 5 chunks covering all 4,200 characters.
- **Option C (Incorrect):** 6 chunks would extend to `5,000` characters.
- **Option D (Incorrect):** 7 chunks would extend to `5,800` characters.

</details>

---

### 120. Question

A ChromaDB collection contains `200` CloudNest support chunks tagged with metadata `"category"`: `80` chunks have `"billing"`, `70` have `"security"`, and `50` have `"sync"`. A query passes `where={"category": "security"}` and `n_results=5`. How many candidate vectors satisfy the metadata filter before top-5 ranking selects the closest 5? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `70`

#### Explanations:
- The metadata filter `where={"category": "security"}` restricts retrieval exclusively to the `70` `"security"` chunks (`80` `"billing"` and `50` `"sync"` chunks are excluded).
- Vector similarity ranking then picks the top `n_results = 5` from those `70` eligible candidates.

</details>

---

### 121. Question

ChromaDB returns `n_results=4` chunks with cosine distances `[0.12, 0.25, 0.48, 0.71]`. To guard against irrelevant chunks on out-of-scope queries, the application applies a post-retrieval threshold keeping only chunks whose cosine similarity (`1 − distance`) is at least `0.70`. How many chunks survive the filter?

- [ ] **A.** 1
- [ ] **B.** 2
- [ ] **C.** 3
- [ ] **D.** 4

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Both `0.12` (`sim = 0.88`) and `0.25` (`sim = 0.75`) exceed `0.70`.
- **Option B (Correct):** Converting distances to cosine similarities via `1 − d` gives `[0.88, 0.75, 0.52, 0.29]`. Only the first `2` chunks (`0.88 ≥ 0.70` and `0.75 ≥ 0.70`) pass the threshold (`d ≤ 0.30`).
- **Option C (Incorrect):** `0.48` corresponds to similarity `0.52 < 0.70`.
- **Option D (Incorrect):** `0.71` corresponds to similarity `0.29 < 0.70`.

</details>

---

### 122. Question

A multi-tenant SaaS RAG deployment indexes policy documents for four clients (`150`, `220`, `80`, and `50` chunks respectively) during offline setup, and then processes `1,250` user questions online over its first month (1 query embedding per question). How many total embeddings (`offline chunks + online queries`) were generated across the month? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1750`

#### Explanations:
- Offline chunk embeddings = `150 + 220 + 80 + 50 = 500`.
- Online query embeddings = `1,250`.
- Total embeddings = `500 + 1,250 = 1,750`.

</details>

---

### 123. Question

Trace the end-to-end execution of Pre-Read Steps 1–6 when `result = rag_chain.invoke({"input": "Can I return an opened laptop after 40 days?"})` runs successfully with `k=4`, `MMR`, `doc_prompt`, and `temperature=0`. Which statements accurately describe what happens inside the chain? (Select all that apply.)

- [ ] **A.** The `"input"` string is embedded with `all-MiniLM-L6-v2` and passed to the ChromaDB MMR retriever (`k=4, fetch_k=20`), returning 4 `Document` objects.
- [ ] **B.** `create_stuff_documents_chain` formats each of the 4 `Document`s via `doc_prompt` (`[{source}]\n{page_content}`) and joins them into `{context}`.
- [ ] **C.** `ChatPromptTemplate` fills `{context}` in the system message and `{input}` in the human message, then invokes `ChatOpenAI` (`temperature=0`) over OpenRouter.
- [ ] **D.** `result` contains `"input"`, `"context"` (the 4 `Document`s for source tracing), and `"answer"` (the grounded reply).

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** `create_retrieval_chain` first sends the `"input"` query to `retriever` (`search_type="mmr"`, `k=4`, `fetch_k=20`).
- **Option B (Correct):** The stuff chain formats each retrieved `Document` with `doc_prompt` and injects the combined string as `{context}`.
- **Option C (Correct):** The formatted system + human messages are sent to `ChatOpenAI(temperature=0)` at `https://openrouter.ai/api/v1`.
- **Option D (Correct):** Pre-Read Steps 5 & 6 verify that `result` returns all three keys: `"input"`, `"context"`, and `"answer"`.

</details>

---

### 124. Question

Compare four implementations seen across the topic files:
1. `ask_llm(prompt)` (Cell 1–2)
2. `answer_ungrounded(q)` (Cell 18)
3. `answer_grounded(q)` (Cell 16)
4. `rag_chain = create_retrieval_chain(retriever, combine_docs_chain)` with `document_prompt` (Pre-Read Steps 4–6)

Which implementation prevents hallucinations via grounding AND returns traceable source metadata alongside the generated answer?

- [ ] **A.** `ask_llm(prompt)`
- [ ] **B.** `answer_ungrounded(q)`
- [ ] **C.** `answer_grounded(q)` (as written in Cell 16)
- [ ] **D.** `rag_chain = create_retrieval_chain(retriever, combine_docs_chain)` with `document_prompt`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **D**

#### Explanations:
- **Option A (Incorrect):** `ask_llm` is ungrounded and performs no retrieval.
- **Option B (Incorrect):** `answer_ungrounded` sends the bare question directly to `llm.invoke(question)`.
- **Option C (Incorrect):** `answer_grounded` in Cell 16 grounds the LLM in retrieved chunks, but returns only `response.content` (a plain string without source documents or metadata — failure P8).
- **Option D (Correct):** `create_retrieval_chain` paired with `document_prompt` grounds the answer, enforces citations, and returns `result["context"]` so every source filename and page can be inspected.

</details>

---

### 125. Question

A production RAG request allocates `180` tokens for the grounded system prompt, `10` tokens per chunk for `document_prompt` citation formatting (`[{source}]\n`), `k = 4` retrieved chunks of `320` tokens each, `30` tokens for the user's question, and `max_tokens = 500` reserved for the LLM's output reply. What is the total token budget (`input prompt + reserved output`) required for this request? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `2030`

#### Explanations:
- Prompt chunks + citation overhead = `4 × (320 + 10) = 4 × 330 = 1,320` tokens.
- Input prompt total = `180` (system) + `1,320` (context) + `30` (question) = `1,530` tokens.
- Total allocation including output = `1,530 + 500 = 2,030` tokens.

</details>

---
