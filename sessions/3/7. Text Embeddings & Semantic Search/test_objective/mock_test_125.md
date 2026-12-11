# Mock Test — Text Embeddings & Semantic Search (125 Questions)

### 1. Question

Which statement best defines a text embedding in the context of natural language processing?

- [ ] **A.** A numerical vector representing a word, sentence, or document such that texts with similar meaning lie close together in vector space
- [ ] **B.** A compressed binary archive of exact ASCII character codes used to speed up substring matching
- [ ] **C.** A dictionary mapping every stop word in a corpus to its grammatical part-of-speech tag
- [ ] **D.** A database primary key automatically generated from the length of a document

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** An embedding converts text into a list of numbers (a vector) in a numerical space where semantically similar texts are positioned close together, even when they share few or no words.
- **Option B (Incorrect):** Embeddings capture semantic meaning in continuous vector space rather than storing compressed ASCII character encodings.
- **Option C (Incorrect):** Part-of-speech tagging of stop words is a lexical/grammatical operation, not a dense semantic vector representation.
- **Option D (Incorrect):** A document's length-based primary key carries no semantic information and is not an embedding.

</details>

---

### 2. Question

Select every correct statement explaining why keyword search fails on sentences such as "A cat is sleeping on the mat." and "A feline is resting on a rug."

- [ ] **A.** Keyword search relies on literal word overlap and cannot recognize that "cat" and "feline" refer to the same animal
- [ ] **B.** Keyword search ignores semantic synonyms such as "sleeping" and "resting" when computing exact token matches
- [ ] **C.** Keyword search always raises a division-by-zero runtime error whenever two sentences have different lengths
- [ ] **D.** After stop-word removal, the two sentences share no content words, yielding zero keyword similarity despite describing the same scene

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, D**

#### Explanations:
- **Option A (Correct):** Literal keyword matching compares exact token strings and has no built-in knowledge that "cat" and "feline" are synonyms.
- **Option B (Correct):** Similarly, "sleeping" and "resting" are distinct character tokens, so keyword overlap misses their shared meaning.
- **Option C (Incorrect):** Differing sentence lengths do not cause division by zero; zero norm only occurs if a vector has no vocabulary tokens at all.
- **Option D (Correct):** Removing stop words ("a", "is", "on", "the") leaves `["cat", "sleeping", "mat"]` and `["feline", "resting", "rug"]`, which have zero overlap.

</details>

---

### 3. Question

What does "grounding" an LLM mean in an information retrieval pipeline?

- [ ] **A.** Retrieving relevant external documents and supplying them to the LLM so it answers from those sources rather than relying solely on internal memory
- [ ] **B.** Fine-tuning the LLM's transformer weights on every user query before generating a reply
- [ ] **C.** Removing all punctuation and stop words from the LLM's output before showing it to the user
- [ ] **D.** Restricting the LLM to output only integer vector coordinates instead of natural language

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Grounding connects the LLM to external documents or knowledge bases via retrieval so responses are anchored in source content.
- **Option B (Incorrect):** Retrieval-based grounding fills the context window at inference time and does not update or fine-tune model weights.
- **Option C (Incorrect):** Stop-word removal is part of keyword vectorization, not LLM output post-processing for grounding.
- **Option D (Incorrect):** Grounded LLMs generate natural-language answers informed by retrieved context, not raw coordinates.

</details>

---

### 4. Question

If two embedding vectors have a cosine similarity of 0, what is the geometric relationship between them?

- [ ] **A.** They point in the exact same direction
- [ ] **B.** They are perpendicular (90° apart) and unrelated
- [ ] **C.** They point in strictly opposite directions (180° apart)
- [ ] **D.** One vector must be an exact scalar multiple of the other with a positive factor

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Vectors pointing in the exact same direction have an angle of 0° and a cosine similarity of 1.
- **Option B (Correct):** cos(90°) = 0, indicating orthogonal/perpendicular vectors with no semantic relation.
- **Option C (Incorrect):** Vectors pointing in opposite directions (180° apart) have a cosine similarity of -1.
- **Option D (Incorrect):** A positive scalar multiple points in the same direction, yielding a cosine similarity of 1, not 0.

</details>

---

### 5. Question

Choose all statements that accurately compare cosine similarity and dot product similarity for two vectors A and B.

- [ ] **A.** Cosine similarity measures only the angle between A and B and ignores their magnitudes
- [ ] **B.** Dot product similarity multiplies corresponding elements and sums them, so it is affected by both direction and vector magnitude
- [ ] **C.** Cosine similarity is computed by dividing the dot product A · B by the product of the norms ||A|| × ||B||
- [ ] **D.** Dot product similarity is always bounded strictly between -1 and 1 regardless of vector lengths

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** By dividing by ||A|| × ||B||, cosine similarity normalizes out vector lengths and isolates the angle cos(θ).
- **Option B (Correct):** Dot product ∑ aᵢbᵢ scales linearly with the magnitudes of A and B as well as cos(θ).
- **Option C (Correct):** The standard cosine similarity formula is cos(θ) = (A · B) / (||A|| × ||B||).
- **Option D (Incorrect):** Unlike cosine similarity, unnormalized dot product can exceed 1 or drop below -1 when vector norms are greater than 1.

</details>

---

### 6. Question

How does cosine similarity differ from self-attention inside a transformer?

- [ ] **A.** Cosine similarity only compares two vectors to produce a similarity score and performs no further computation
- [ ] **B.** Cosine similarity updates model parameters during backpropagation, whereas self-attention does not
- [ ] **C.** Self-attention is exclusively used for keyword count vectors, whereas cosine similarity only works on 2D vectors
- [ ] **D.** There is no difference; cosine similarity is another name for multi-head self-attention

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As emphasized in the lesson notes, cosine similarity has one job—measuring whether two vectors are similar—and is completely distinct from self-attention.
- **Option B (Incorrect):** Cosine similarity is a fixed geometric metric, not a parameter-updating optimization step.
- **Option C (Incorrect):** Cosine similarity works in any dimensionality (including 384D embeddings and count vectors), and self-attention operates on learned token representations inside transformers.
- **Option D (Incorrect):** Self-attention is a neural network layer mechanism; cosine similarity is a scalar similarity function between two vectors.

</details>

---

### 7. Question

What is the output vector dimension produced by the `all-MiniLM-L6-v2` model from `sentence-transformers` for a single input sentence?

- [ ] **A.** 128
- [ ] **B.** 300
- [ ] **C.** 384
- [ ] **D.** 768

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **C**

#### Explanations:
- **Option A (Incorrect):** `all-MiniLM-L6-v2` does not output 128-dimensional vectors.
- **Option B (Incorrect):** 300 is typical of classic word embeddings like Word2Vec/GloVe, whereas `all-MiniLM-L6-v2` uses 384.
- **Option C (Correct):** Both the notes and notebook outputs confirm that `all-MiniLM-L6-v2` encodes each text into a 384-dimensional vector.
- **Option D (Incorrect):** 768 is the hidden size of larger base models such as BERT-base, not `all-MiniLM-L6-v2`.

</details>

---

### 8. Question

Select every correct statement regarding the individual coordinate values (such as 0.016) inside a trained 384-dimensional sentence embedding.

- [ ] **A.** An isolated coordinate value like 0.016 carries no human-interpretable meaning on its own
- [ ] **B.** The numeric values are learned automatically during model training rather than assigned manually
- [ ] **C.** Meaning emerges only when comparing vectors against each other (for example, via cosine similarity)
- [ ] **D.** Dimension 0 always stores word count and dimension 1 always stores sentiment polarity

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Individual entries in a dense embedding cannot be read in isolation as standalone concepts.
- **Option B (Correct):** Neural embedding models learn weights during training so semantically similar sentences map near each other.
- **Option C (Correct):** Only pairwise or relative comparisons (such as cosine similarity between vectors) convey semantic similarity.
- **Option D (Incorrect):** Dense transformer dimensions do not correspond to hand-labeled features like word count or sentiment.

</details>

---

### 9. Question

Which three granularity levels of text embeddings are explicitly listed in the lesson notes?

- [ ] **A.** Character embeddings, byte embeddings, and pixel embeddings
- [ ] **B.** Word embeddings, sentence embeddings, and paragraph embeddings
- [ ] **C.** Token-ID embeddings, regex embeddings, and CSV embeddings
- [ ] **D.** SQL embeddings, YAML embeddings, and JSON embeddings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **B**

#### Explanations:
- **Option A (Incorrect):** Byte and pixel embeddings are not the three text embedding types covered in the lesson.
- **Option B (Correct):** The notes and lecture summary explicitly categorize embeddings into word, sentence, and paragraph embeddings.
- **Option C (Incorrect):** Token IDs, regexes, and CSVs are data formats or preprocessing tools, not embedding granularities.
- **Option D (Incorrect):** Structured serialization formats are not the three text embedding levels described.

</details>

---

### 10. Question

In the conceptual word-vector analogy from the lesson, which equation expresses the geometric relationship among `king`, `queen`, `man`, and `woman`?

- [ ] **A.** king = queen + man − woman
- [ ] **B.** king = queen × man ÷ woman
- [ ] **C.** king = (queen + woman) / man
- [ ] **D.** king = woman − queen − man

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes state `king = queen + man − woman` (equivalently `King - Queen + Man ≈ Woman`), illustrating linear conceptual offsets in embedding space.
- **Option B (Incorrect):** Element-wise multiplication and division do not represent the standard linear vector-offset analogy.
- **Option C (Incorrect):** Dividing vectors by a word vector is undefined in standard vector space arithmetic.
- **Option D (Incorrect):** Subtracting both `queen` and `man` from `woman` reverses the gender and royalty offsets.

</details>

---

### 11. Question

Select every true statement about running `SentenceTransformer("all-MiniLM-L6-v2")` versus calling a hosted embedding API.

- [ ] **A.** `all-MiniLM-L6-v2` runs locally on your own machine without requiring an API key or OpenRouter call
- [ ] **B.** Loading `all-MiniLM-L6-v2` downloads the model weights locally (roughly 85–91 MB) once before encoding
- [ ] **C.** `HuggingFaceEmbeddings` allows open-weight embedding models to slot into frameworks such as LangChain
- [ ] **D.** `sentence-transformers` requires sending every input sentence to a paid proprietary endpoint at inference time

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Using `sentence-transformers` lets you compute embeddings locally for free without an external API key.
- **Option B (Correct):** The notes mention ~85 MB (and notebook download logs show ~90.9 MB `model.safetensors`), after which inference runs locally.
- **Option C (Correct):** The Pre-Read notes that `HuggingFaceEmbeddings` wraps similar models for LangChain pipelines.
- **Option D (Incorrect):** Once downloaded, `all-MiniLM-L6-v2` performs local inference and does not transmit sentences to a paid API.

</details>

---

### 12. Question

What is a model's "vocabulary" in NLP and keyword vectorization?

- [ ] **A.** The complete set of words (tokens) that the model or vectorizer recognizes and operates over
- [ ] **B.** Only the list of stop words removed before vectorization
- [ ] **C.** The maximum number of dimensions an embedding vector can ever have
- [ ] **D.** The total number of documents stored in a vector database

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the notes (discussing ~50,000 English words for word models) and the notebook (`vocab` of unique non-stopword tokens) define vocabulary as the full set of recognized words.
- **Option B (Incorrect):** Stop words are typically excluded from the keyword vocabulary rather than constituting it.
- **Option C (Incorrect):** Embedding dimensionality (e.g., 384) is fixed by model architecture and differs from vocabulary size.
- **Option D (Incorrect):** Document count corresponds to the number of rows in a document-term matrix, whereas vocabulary size corresponds to the number of columns.

</details>

---

### 13. Question

Why are stop words such as "a", "the", "on", "in", and "to" typically removed during keyword vectorization?

- [ ] **A.** They are grammatically common filler words that add little topical meaning and would inflate superficial similarity between unrelated texts
- [ ] **B.** Python regular expressions cannot match short two- or three-letter words
- [ ] **C.** NumPy arrays raise a `ValueError` if any column represents a word shorter than four characters
- [ ] **D.** Removing stop words automatically converts a count vector into a 384-dimensional dense embedding

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Stop words provide grammatical structure but little semantic signal; keeping them causes unrelated sentences sharing "the" or "in" to appear artificially similar.
- **Option B (Incorrect):** The regex `[a-z]+` matches words of any length ≥ 1; stop-word filtering is applied explicitly afterwards.
- **Option C (Incorrect):** NumPy arrays store numbers and have no restriction on source word length.
- **Option D (Incorrect):** Removing stop words only shrinks the sparse keyword vocabulary; it does not create dense neural embeddings.

</details>

---

### 14. Question

Why is the count-based document-term representation built in the lesson NOT the same as one-hot encoding?

- [ ] **A.** Each cell in a document-term vector stores the frequency count of a word in that document (0, 1, 2, ...), whereas one-hot encoding allows only a single 1 across the entire vector
- [ ] **B.** One-hot encoding uses negative floating-point numbers while document-term vectors use complex numbers
- [ ] **C.** Document-term vectors always have exactly 384 dimensions regardless of vocabulary size
- [ ] **D.** One-hot encoding removes stop words while document-term matrices retain punctuation marks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes explicitly warn against calling count vectorization one-hot encoding because a word appearing twice gets a count of 2, and multiple words are non-zero in one document vector.
- **Option B (Incorrect):** Neither representation uses negative floats or complex numbers.
- **Option C (Incorrect):** Document-term vector length equals the vocabulary size, not a fixed 384.
- **Option D (Incorrect):** Both stop-word removal and punctuation stripping happen in tokenization before building the count vector.

</details>

---

### 15. Question

In a document-term matrix constructed from a corpus of documents, what do the rows, columns, and cell values represent?

- [ ] **A.** Rows represent documents, columns represent vocabulary words, and cells contain word counts
- [ ] **B.** Rows represent vocabulary words, columns represent embedding dimensions, and cells contain cosine angles
- [ ] **C.** Rows represent stop words, columns represent sentences, and cells contain probabilities
- [ ] **D.** Rows represent queries, columns represent chunks, and cells contain Euclidean norms

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** By definition in both the notes and video summary, a document-term matrix has one row per document, one column per vocabulary term, and term frequencies in the cells.
- **Option B (Incorrect):** Columns are vocabulary terms, not dense embedding dimensions.
- **Option C (Incorrect):** Stop words are removed prior to constructing the matrix.
- **Option D (Incorrect):** Queries vs. chunks similarity scores form a retrieval score table, not a document-term matrix.

</details>

---

### 16. Question

Select every correct statement about dimensionality reduction methods such as PCA and t-SNE mentioned in the Pre-Read.

- [ ] **A.** Humans cannot directly visualize 384-dimensional vectors, so embeddings are projected down to 2 or 3 dimensions for plotting
- [ ] **B.** When embeddings capture meaning well, semantically similar terms such as "happy" and "joyful" cluster together in the 2D/3D plot
- [ ] **C.** Unrelated terms such as "furniture" are expected to plot away from emotion clusters like "happy" and "joyful"
- [ ] **D.** PCA and t-SNE must be applied before computing cosine similarity, because cosine similarity fails in more than 3 dimensions

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Projecting high-dimensional embeddings to 2D or 3D via PCA or t-SNE enables visual inspection.
- **Option B (Correct):** Semantic neighbors cluster together in projected space, serving as a sanity check on embedding quality.
- **Option C (Correct):** Dissimilar concepts like "furniture" separate from emotion words in well-trained embedding spaces.
- **Option D (Incorrect):** Cosine similarity is computed directly in the original high-dimensional space (e.g., 384D); 2D/3D projection is solely for visualization.

</details>

---

### 17. Question

Which statement correctly distinguishes open-weight models from proprietary models as described in the lesson notes?

- [ ] **A.** Open-weight models (such as those hosted on Hugging Face and accessed via `transformers` or `sentence-transformers`) expose their weights for local use, whereas proprietary models come from providers like OpenAI and Anthropic
- [ ] **B.** Open-weight models cannot generate embeddings, whereas proprietary models can only do keyword search
- [ ] **C.** Proprietary models always run offline on local CPUs without network requests, whereas open-weight models require paid per-token API keys
- [ ] **D.** Open-weight models have zero vocabulary words and operate solely on image pixels

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes contrast proprietary provider models (OpenAI, Anthropic) with open-weight models hosted on Hugging Face and loaded through libraries like `transformers` and `sentence-transformers`.
- **Option B (Incorrect):** Open-weight models like `all-MiniLM-L6-v2` readily generate dense embeddings.
- **Option C (Incorrect):** The relationship is the reverse: open-weight models can run locally offline once downloaded, while proprietary models are accessed via APIs.
- **Option D (Incorrect):** Open-weight text embedding models have token vocabularies (e.g., `vocab.txt`) and process text.

</details>

---

### 18. Question

Why do retrieval pipelines split large documents into smaller "chunks" before embedding them?

- [ ] **A.** Large documents exceed practical context/attention granularity, whereas smaller chunks allow precise retrieval of only the relevant passages
- [ ] **B.** Splitting a document into chunks automatically removes all stop words without needing a tokenizer
- [ ] **C.** Embedding models throw a syntax error if a document contains more than one sentence
- [ ] **D.** Chunking reduces the embedding vector dimension from 384 down to the number of lines in the chunk

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** A whole large document dilutes topical focus and cannot fit efficiently into an LLM context window; chunking enables targeted passage retrieval.
- **Option B (Incorrect):** Chunking partitions text by size or structure (lines, paragraphs); it does not perform stop-word removal.
- **Option C (Incorrect):** Models like `all-MiniLM-L6-v2` can encode multi-sentence paragraphs up to their token limit, though finer chunks improve retrieval precision.
- **Option D (Incorrect):** Output embedding dimensionality remains fixed at 384 regardless of chunk length.

</details>

---

### 19. Question

Select every statement that accurately describes the relationship between retrieval, few-shot prompting, and LLM training.

- [ ] **A.** Placing retrieved chunks into an LLM's context window is grounding, not training; the model learns nothing permanently from those chunks
- [ ] **B.** Few-shot prompting provides examples in the prompt so the model follows the pattern without updating its weights
- [ ] **C.** Retrieval is especially important for private or separate documents that were not in the LLM's public training data
- [ ] **D.** Every time a chunk is retrieved into the context window, the embedding model and LLM automatically run backpropagation to memorize it

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The notes stress that retrieval merely fills the context window at inference time and teaches the model nothing.
- **Option B (Correct):** Few-shot prompting is prompt engineering (in-context pattern following), distinct from few-shot learning/training.
- **Option C (Correct):** Public knowledge may already exist in pre-training data, so retrieval is vital for private or external records.
- **Option D (Incorrect):** Inference-time retrieval does not trigger weight updates or backpropagation.

</details>

---

### 20. Question

In the lesson's review of Naive Bayes for text classification (such as spam filtering), what does Bayes' theorem compute for an email containing the word "lottery"?

- [ ] **A.** P(Spam | "lottery") = [P("lottery" | Spam) × P(Spam)] / P("lottery")
- [ ] **B.** P(Spam | "lottery") = [P("lottery") × P(Spam)] / P("lottery" | Spam)
- [ ] **C.** P(Spam | "lottery") = P("lottery" | Spam) + P(Spam) − P("lottery")
- [ ] **D.** P(Spam | "lottery") = P("lottery" ∩ Spam) × P("lottery")

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Bayes' theorem states P(A|B) = P(B|A)P(A)/P(B); substituting A = Spam and B = "lottery" gives [P("lottery"|Spam) × P(Spam)] / P("lottery").
- **Option B (Incorrect):** This inverts the likelihood and marginal evidence terms.
- **Option C (Incorrect):** Conditional probability uses multiplication and division, not addition and subtraction.
- **Option D (Incorrect):** P(A|B) equals P(A ∩ B) / P(B), not multiplied by P(B).

</details>

---

### 21. Question

Which four steps occur in order during semantic retrieval over document chunks?

- [ ] **A.** Embed each chunk -> embed the query with the same model -> compute cosine similarity between query and every chunk -> select highest-scoring chunks for the LLM context
- [ ] **B.** Compute cosine similarity on raw strings -> split chunks -> train a Naive Bayes classifier -> discard the query
- [ ] **C.** Embed the query with Word2Vec -> embed chunks with `all-MiniLM-L6-v2` -> subtract the two vectors -> pass all chunks to the user
- [ ] **D.** Remove all nouns from the query -> convert chunks to one-hot integers -> compute dot product -> retrain the LLM

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The flowchart in the notes shows: split into chunks -> embed each chunk -> embed user query with the same model -> compute cosine similarity -> pick top chunks -> pass to LLM context window.
- **Option B (Incorrect):** Cosine similarity requires numeric vectors, not raw strings, and the query is never discarded.
- **Option C (Incorrect):** Query and chunks must be embedded with the exact same model so they share the same vector space (and dimensions).
- **Option D (Incorrect):** Nouns carry core semantic meaning and should not be stripped, and retrieval does not retrain the LLM.

</details>

---

### 22. Question

Select every correct statement about the range and meaning of cosine similarity scores.

- [ ] **A.** Cosine similarity is bounded between -1 and 1 for any two non-zero real vectors
- [ ] **B.** A score of 1 means the two vectors point in the exact same direction (maximum similarity)
- [ ] **C.** A score near -1 indicates the vectors point in opposite directions
- [ ] **D.** For non-negative count vectors (such as term-frequency vectors), cosine similarity is always between 0 and 1

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Since cos(θ) ∈ [-1, 1], cosine similarity for non-zero vectors always lies in [-1, 1].
- **Option B (Correct):** θ = 0° corresponds to cos(0) = 1, meaning identical direction.
- **Option C (Correct):** θ = 180° corresponds to cos(180°) = -1, meaning opposite direction.
- **Option D (Correct):** Because word counts are ≥ 0, both the dot product and norm product are non-negative, restricting keyword cosine similarity to [0, 1].

</details>

---

### 23. Question

Why must the user query be encoded with the same embedding model that encoded the document chunks?

- [ ] **A.** Different embedding models produce different vector spaces and potentially different dimensionalities, making cross-model cosine similarity meaningless
- [ ] **B.** Python dictionaries cannot store vectors produced by two different libraries in the same process
- [ ] **C.** Using the same model guarantees that keyword overlap between the query and chunks is always 100%
- [ ] **D.** Using a different model causes `np.linalg.norm` to return negative numbers

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Vector spaces are model-specific; comparing a 384D `all-MiniLM-L6-v2` vector with a 300D Word2Vec vector (or another model's 384D space) has no geometric alignment.
- **Option B (Incorrect):** Python dictionaries can hold arbitrary objects; the restriction is mathematical, not syntactic.
- **Option C (Incorrect):** Semantic encoders do not enforce literal keyword overlap.
- **Option D (Incorrect):** Euclidean norms are always non-negative regardless of model.

</details>

---

### 24. Question

What role does a vector database play in a RAG retrieval system, as summarized in the lecture?

- [ ] **A.** It stores embeddings of document chunks so that an incoming query embedding can be compared against them to retrieve the highest-scoring chunks as LLM context
- [ ] **B.** It replaces the LLM completely so no text generation model is needed
- [ ] **C.** It stores raw SQL tables of stop words and deletes all non-stop words from user queries
- [ ] **D.** It compiles Python functions into machine code to accelerate regex compilation

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section 12 of `video_summary.md` describes storing chunk embeddings in a vector database, embedding the query, computing cosine similarity, and returning top chunks to the LLM.
- **Option B (Incorrect):** Retrieval supplies context to the LLM; it does not eliminate the generator LLM.
- **Option C (Incorrect):** Vector databases index dense numerical embeddings, not stop-word deletion tables.
- **Option D (Incorrect):** Vector databases handle vector storage and similarity search, not Python bytecode compilation.

</details>

---

### 25. Question

Choose every true statement regarding `Word2Vec` and `GloVe` compared to `all-MiniLM-L6-v2` in the course materials.

- [ ] **A.** Word2Vec and GloVe are cited in the notes as alternative embedding models alongside `all-MiniLM-L6-v2`
- [ ] **B.** Different embedding models use different training approaches and can produce different embedding dimensions
- [ ] **C.** `all-MiniLM-L6-v2` is highlighted in the notebook as a small, fast, widely used model for English sentence embeddings
- [ ] **D.** Word2Vec and GloVe require paid Anthropic API keys for local execution

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both the notes and video summary mention Word2Vec and GloVe as other embedding models.
- **Option B (Correct):** Each embedding model differs in training methodology and fixed vector dimension (e.g., 300 vs 384).
- **Option C (Correct):** Cell 2 of the notebook comments on `all-MiniLM-L6-v2` as "a small, fast, widely-used embedding model", and the notes state it works with English.
- **Option D (Incorrect):** Word2Vec and GloVe are open embedding approaches and are not tied to Anthropic API keys.

</details>

### 26. Question

In `video_summary.md`, why does the lecture say we have not yet reached true superintelligence while still emphasizing LLM grounding?

- [ ] **A.** AI models are increasingly capable, yet they still need external document retrieval (grounding) rather than relying purely on internal knowledge to give accurate answers over specific document sets
- [ ] **B.** Superintelligence requires removing all numerical vectors from neural networks
- [ ] **C.** Grounding prevents LLMs from ever reading external text
- [ ] **D.** Keyword search alone is considered true superintelligence

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `video_summary.md` opens by noting that while true superintelligence has not been reached, grounding LLMs with external knowledge via retrieval enables accurate, source-based answers across many documents.
- **Option B (Incorrect):** Neural networks rely on numerical vectors; superintelligence does not mean removing vectors.
- **Option C (Incorrect):** Grounding is specifically the act of supplying external text to the LLM.
- **Option D (Incorrect):** Keyword search is a simple literal-matching technique, not superintelligence.

</details>

---

### 27. Question

Select every reason why a keyword cosine similarity helper must explicitly check `if np.linalg.norm(u) == 0 or np.linalg.norm(v) == 0: return 0.0`.

- [ ] **A.** If a query contains only out-of-vocabulary words or stop words, its count vector is all zeros and has norm 0
- [ ] **B.** Dividing by `np.linalg.norm(u) * np.linalg.norm(v)` when either norm is 0 causes division by zero (`ZeroDivisionError` or `nan` in NumPy)
- [ ] **C.** Returning `0.0` safely represents zero lexical overlap when no vocabulary words match
- [ ] **D.** Zero-norm vectors automatically represent identical semantic meaning with score 1.0

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** A sentence with no words in `vocab` (or only stop words) produces `[0, 0, ..., 0]`, whose L2 norm is 0.
- **Option B (Correct):** Without the guard, NumPy division by zero yields `nan` (with a `RuntimeWarning`) or raises an error depending on configuration.
- **Option C (Correct):** Returning `0.0` provides a clean fallback indicating zero match.
- **Option D (Incorrect):** A zero vector has no vocabulary overlap and undefined direction, not similarity 1.0.

</details>

---

### 28. Question

Which statement accurately explains why neural network internals (LSTMs, bidirectional transformers, chain rule, backpropagation) are mentioned at the end of the lesson notes?

- [ ] **A.** They form the deep learning foundation of how embedding models are trained, though they are set aside in this session to keep focus on retrieval and building agents
- [ ] **B.** They must be manually coded in NumPy inside `cosine_similarity(u, v)` before calling `model.encode()`
- [ ] **C.** They are only used during stop-word filtering with `re.findall`
- [ ] **D.** They replace cosine similarity whenever a document contains more than 100 words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Section 2 ("Review: Naive Bayes for text classification") notes that neural networks, LSTMs, bidirectional transformers, the chain rule, and backpropagation underlie how embedding models are built, but are left aside so the lesson stays focused on retrieval for agents.
- **Option B (Incorrect):** `SentenceTransformer` encapsulates the pre-trained neural model; `cosine_similarity` only computes dot product and norms.
- **Option C (Incorrect):** `re.findall` uses deterministic regex matching, not backpropagation.
- **Option D (Incorrect):** Cosine similarity works regardless of document length once embeddings are produced.

</details>

---

### 29. Question

What is the key conceptual difference between few-shot learning and few-shot prompting as highlighted in `video_summary.md`?

- [ ] **A.** Few-shot learning involves training/updating a model, whereas few-shot prompting provides examples in the prompt at inference time without training
- [ ] **B.** Few-shot learning uses cosine similarity while few-shot prompting uses Euclidean distance
- [ ] **C.** Few-shot prompting updates weights in `all-MiniLM-L6-v2` whereas few-shot learning never changes weights
- [ ] **D.** There is no difference; both terms strictly mean fine-tuning a Naive Bayes spam filter

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `video_summary.md` Section 13 explicitly distinguishes few-shot learning (training a model) from few-shot prompting (prompt engineering with in-context examples without training).
- **Option B (Incorrect):** Distance metrics do not define the difference between learning and prompting.
- **Option C (Incorrect):** Few-shot prompting does not update any model weights.
- **Option D (Incorrect):** The two terms are contrasted specifically because one involves training and the other does not.

</details>

---

### 30. Question

Select every true statement about `re.findall(r"[a-z]+", text.lower())` when used as a tokenizer.

- [ ] **A.** Converting to `text.lower()` ensures capitalized words like `"The"` and lowercase `"the"` normalize to the same token `"the"`
- [ ] **B.** Matching `[a-z]+` strips punctuation such as commas, periods, and question marks from tokens
- [ ] **C.** Matching `[a-z]+` splits contractions or words with digits into alphabetic runs and drops digits
- [ ] **D.** Matching `[a-z]+` preserves uppercase letters and trailing periods inside each token

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `.lower()` folds all ASCII letters to lowercase before regex matching.
- **Option B (Correct):** Because only `a-z` characters match, punctuation like `.` and `,` are excluded.
- **Option C (Correct):** Any non-alphabetic character (digits, apostrophes, spaces) acts as a separator and is not captured by `[a-z]+`.
- **Option D (Incorrect):** Lowercasing removes uppercase letters and `[a-z]+` excludes periods.

</details>

---

### 31. Question

Which statement describes why 2-dimensional word vectors are insufficient for real-world NLP vocabularies of 50,000+ words?

- [ ] **A.** Two numbers per word cannot encode the rich, multi-faceted semantic and syntactic relationships across tens of thousands of concepts
- [ ] **B.** Two-dimensional vectors cannot have a norm computed with `np.linalg.norm`
- [ ] **C.** Python lists are limited to 2 elements unless `sentence-transformers` is imported
- [ ] **D.** Cosine similarity is mathematically undefined for 2-dimensional vectors

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes explain that while 2D vectors help illustrate `king = queen + man - woman`, two numbers cannot capture complex relationships across ~50,000 words, so real models use 300–384 dimensions.
- **Option B (Incorrect):** `np.linalg.norm` works on 2D vectors (as shown in the notes' `[1, 0]` examples).
- **Option C (Incorrect):** Python lists have no 2-element limit.
- **Option D (Incorrect):** Cosine similarity is well-defined for 2D vectors (e.g., `[1, 0]` and `[0, 1]`).

</details>

---

### 32. Question

When comparing two sentences using semantic embeddings, which scenario produces a cosine similarity score close to 0?

- [ ] **A.** Two sentences discussing completely unrelated topics (such as password reset vs. monthly pro plan pricing)
- [ ] **B.** Two sentences that are exact paraphrases of each other
- [ ] **C.** A sentence compared against itself
- [ ] **D.** Two sentences differing only by one synonym (such as "PDF format" vs. "PDF file")

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In the notebook, comparing FAQ 1 (password reset) with FAQ 4 (premium tier cost) yielded 0.0333, close to 0, because the topics are unrelated.
- **Option B (Incorrect):** Paraphrases yield high positive similarity (e.g., 0.71 or 0.87).
- **Option C (Incorrect):** Comparing a non-zero vector to itself always gives 1.0.
- **Option D (Incorrect):** FAQ 5 vs. FAQ 6 ("PDF format" vs. "PDF file") yielded ~0.874, which is very high.

</details>

---

### 33. Question

Choose all statements that accurately describe `HuggingFaceEmbeddings` and `transformers` in the context of this lesson.

- [ ] **A.** `transformers` is Hugging Face's library for accessing and loading open-weight models from the Hugging Face repository
- [ ] **B.** `HuggingFaceEmbeddings` wraps embedding models so they plug smoothly into orchestration frameworks like LangChain
- [ ] **C.** `sentence-transformers` downloads `all-MiniLM-L6-v2` from the Hugging Face Hub when first instantiated
- [ ] **D.** `HuggingFaceEmbeddings` can only compute keyword count vectors and cannot load neural embedding models

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** The notes describe `transformers` from Hugging Face as the library used to access open-weight models in the Hugging Face repository.
- **Option B (Correct):** The Pre-Read explains that `HuggingFaceEmbeddings` integrates similar embedding models into frameworks like LangChain.
- **Option C (Correct):** Cell 2's output logs confirm `sentence-transformers` downloads `config.json`, `model.safetensors`, and `vocab.txt` from HF Hub.
- **Option D (Incorrect):** `HuggingFaceEmbeddings` wraps neural embedding models, not keyword count vectorizers.

</details>

---

### 34. Question

If a pre-trained embedding model is used to encode 100 private company policy documents for semantic retrieval, what happens to the embedding model's weights?

- [ ] **A.** Nothing; encoding documents is inference, not training, so the model's weights remain completely unchanged
- [ ] **B.** The weights update by gradient descent on each paragraph to memorize company policy
- [ ] **C.** The model expands its output dimension from 384 to 484 to store the 100 documents
- [ ] **D.** The weights are deleted once the vectors are saved

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As `video_summary.md` Section 13 explains, using pre-trained embeddings is inference—the model applies learned patterns without learning new information or updating weights.
- **Option B (Incorrect):** `model.encode()` runs forward inference only, with no backpropagation.
- **Option C (Incorrect):** The embedding dimension (384) is fixed by the model architecture and does not grow with document count.
- **Option D (Incorrect):** Model weights stay intact in memory/cache for encoding future queries.

</details>

---

### 35. Question

Why does `all-MiniLM-L6-v2` produce high cosine similarity between `"How do I reset my password if I forgot it"` and `"I cannot remember my login credentials and need to recover my account"` even though key nouns differ?

- [ ] **A.** During pre-training on large text corpora, the model learned to map semantically equivalent phrases ("reset password" / "recover account", "forgot" / "cannot remember") into nearby regions of the 384D embedding space
- [ ] **B.** The model internally runs a hard-coded English thesaurus lookup table written by the user
- [ ] **C.** Both sentences happen to have the exact same character length
- [ ] **D.** Cosine similarity automatically strips nouns and compares only `"how"` and `"my"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-trained sentence transformers learn distributed semantic representations during training, placing paraphrases close together (~0.712 cosine similarity here).
- **Option B (Incorrect):** There is no user-written hard-coded synonym dictionary inside `all-MiniLM-L6-v2`.
- **Option C (Incorrect):** The two sentences differ in length (41 vs. 68 characters) and word count.
- **Option D (Incorrect):** Dense embeddings encode holistic sentence meaning rather than comparing only stop words.

</details>

---

### 36. Question

A customer support user types `"I want to reset my password"` into a helpbot, while the relevant knowledge-base page states `"User credentials can be changed using this approach: enter the email ID, enter the OTP, and confirm."` Which retrieval method will locate the page, and why?

- [ ] **A.** Semantic search, because it matches the intent and meaning across "reset password" and "change user credentials" despite zero overlap in those key terms
- [ ] **B.** Keyword search, because "password" and "credentials" have identical ASCII characters
- [ ] **C.** Keyword search, because stop words like "I" and "my" uniquely identify the password reset page
- [ ] **D.** Neither method, because embedding models cannot encode sentences longer than five words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This exact scenario is used in the notes to illustrate why semantic search succeeds where literal keyword matching fails.
- **Option B (Incorrect):** "password" and "credentials" are completely different character strings.
- **Option C (Incorrect):** Stop words are filtered out in keyword search and carry no discriminative meaning.
- **Option D (Incorrect):** `all-MiniLM-L6-v2` encodes full multi-word sentences and passages into 384D vectors.

</details>

---

### 37. Question

An e-commerce warehouse app needs users to look up an exact order record by entering `ORD-90481-XK`. Which search approach is better suited for this task?

- [ ] **A.** Keyword search, because the user requires an exact literal string match on a specific identifier
- [ ] **B.** Semantic search, because `ORD-90481-XK` has rich synonym relationships in English prose
- [ ] **C.** PCA projection to 2D followed by t-SNE clustering
- [ ] **D.** Naive Bayes spam classification on the order ID

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the Pre-Read and the "When each approach wins" table in the notes specify keyword search for product IDs, order IDs, customer IDs, and SKUs.
- **Option B (Incorrect):** Arbitrary alphanumeric IDs have no semantic meaning or synonyms; semantic search may even confuse similar-looking IDs.
- **Option C (Incorrect):** PCA and t-SNE are visualization techniques, not exact ID lookup methods.
- **Option D (Incorrect):** Naive Bayes is a probabilistic text classifier, not an exact record retrieval mechanism.

</details>

---

### 38. Question

Select every scenario where a hybrid search system (combining keyword and semantic search) is recommended over relying solely on one method.

- [ ] **A.** An enterprise support portal where users sometimes search by exact error/product codes and other times describe symptoms in natural language
- [ ] **B.** A RAG pipeline over technical manuals where semantic search captures paraphrases while keyword search catches exact function names or identifiers
- [ ] **C.** A document retrieval system seeking higher recall when the two methods surface complementary relevant chunks
- [ ] **D.** A system that wants to eliminate vector embeddings completely and store only stop words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Hybrid search handles both exact identifier lookups (keyword strength) and natural-language intent queries (semantic strength).
- **Option B (Correct):** The notes observe that keyword matching sometimes surfaces chunks semantic search misses, making hybrid retrieval stronger in real systems.
- **Option C (Correct):** Combining lexical and semantic signals improves overall retrieval robustness.
- **Option D (Incorrect):** Hybrid search retains embeddings alongside keyword search rather than discarding them for stop words.

</details>

---

### 39. Question

Why does searching SQL or source code pose a challenge for both pure keyword search and pure semantic search, according to the lesson notes?

- [ ] **A.** Repeated language keywords such as `def` appear across hundreds of functions and confuse lexical matches, while code identifiers are not standard natural-language prose; keyword search is still slightly better for exact symbols
- [ ] **B.** `all-MiniLM-L6-v2` throws a `SyntaxError` whenever it sees Python keywords like `def`
- [ ] **C.** SQL queries contain no ASCII characters so `re.findall(r"[a-z]+", ...)` returns empty lists
- [ ] **D.** Source code always produces cosine similarity equal to -1 against every query

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The "When each approach wins" table notes that for SQL or code search, neither is ideal (keyword is slightly better) because tokens like `def` repeat across hundreds of functions and confuse matches.
- **Option B (Incorrect):** `all-MiniLM-L6-v2` accepts any string without raising Python `SyntaxError`.
- **Option C (Incorrect):** SQL keywords (`SELECT`, `FROM`, `WHERE`) are ASCII letters and do match `[a-z]+` after `.lower()`.
- **Option D (Incorrect):** Code embeddings do not universally yield -1 similarity.

</details>

---

### 40. Question

In a RAG customer support system, suppose `keyword_search("I want to get a refund of my subscription")` is run against the 10-row `faq_snippets.csv` dataset (using the Cell 25 `STOP` list). Why does it still return FAQ 3 (`"What is the monthly subscription price for the Pro plan"`) with a positive score even though none of the 10 FAQs mention refunds?

- [ ] **A.** The word `"subscription"` appears in both the query and FAQ 3, producing a non-zero dot product even though the user's intent (refund) does not match FAQ 3 (pricing)
- [ ] **B.** Keyword search understands that refunds and subscription prices are semantically related
- [ ] **C.** Stop-word removal failed to remove `"I"` and `"my"` in Cell 25
- [ ] **D.** The cosine similarity function returned 1.0 as a default fallback

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Query tokens after Cell 25's `STOP` filter are `['want', 'get', 'refund', 'subscription']`. Only `"subscription"` overlaps with FAQ 3, giving similarity ~0.4082 even though FAQ 3 is about pricing, not refunds.
- **Option B (Incorrect):** Keyword search has zero semantic understanding; it matched purely on the literal token `"subscription"`.
- **Option C (Incorrect):** Cell 25's `STOP` set explicitly includes `"i"` and `"my"`, so both were removed.
- **Option D (Incorrect):** The fallback in `cosine_similarity` returns `0.0` (not `1.0`), and only when a norm is zero.

</details>

---

### 41. Question

Select every true observation from comparing Keyword vs. Semantic similarity on the 5 FAQ pairs in `faq_snippets.csv`.

- [ ] **A.** Pair 2 (`"monthly subscription price for the Pro plan"` vs. `"premium tier cost per month"`) gets 0.0 keyword similarity yet ~0.575 semantic similarity
- [ ] **B.** Pair 3 (`"export my notes to PDF format"` vs. `"download my notes as a PDF file"`) gets the highest semantic similarity (~0.874) and the highest keyword similarity (~0.401) among the 5 pairs
- [ ] **C.** Pair 5 (`"delete my account permanently"` vs. `"change my email notification preferences"`) has a lower semantic similarity (~0.172) than its keyword similarity (~0.267) because stop-word list `stop` kept `"my"`
- [ ] **D.** Semantic similarity scores are higher for unrelated Pairs 4 and 5 than for paraphrase Pairs 1, 2, and 3

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Pair 2 has zero shared non-stopword tokens (keyword = 0.0), whereas `all-MiniLM-L6-v2` scores it at 0.5751.
- **Option B (Correct):** Pair 3 overlaps on `"notes"` and `"pdf"` (plus `"my"`), giving keyword 0.4009 and semantic 0.8744—the highest on both metrics.
- **Option C (Correct):** In Cell 20, `stop` does not include `"my"`, so Pair 5 shares `"my"` (and `"i"`), inflating keyword similarity to 0.2673 while semantic similarity accurately stays low at 0.1717.
- **Option D (Incorrect):** Paraphrase Pairs 1, 2, 3 score ~0.712, ~0.575, ~0.874, much higher than unrelated Pairs 4 (~0.291) and 5 (~0.172).

</details>

---

### 42. Question

Look at FAQ Pair 1 in the notebook:
1: `"How do I reset my password if I forgot it"`
2: `"I cannot remember my login credentials and need to recover my account"`
Why did `cosine_similarity(fvecs[1], fvecs[2])` equal `0.3203` instead of `0.0` in Cell 20?

- [ ] **A.** The Cell 7 `stop` set (`{"a", "an", "the", "on", "in", "of", "is", "are", "to"}`) did not remove `"i"` and `"my"`, which appear in both sentences
- [ ] **B.** `"reset"` and `"recover"` were automatically stemmed to the same root by `re.findall`
- [ ] **C.** `"password"` and `"credentials"` were mapped to the same vocabulary index
- [ ] **D.** The notebook mistakenly computed semantic embeddings instead of count vectors for `fvecs`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `"i"` and `"my"` are not in Cell 7's 9-word `stop` set, FAQ 1 (`"i"` ×2, `"my"` ×1) and FAQ 2 (`"i"` ×1, `"my"` ×2) share both tokens, giving dot product 2×1 + 1×2 = 4 and cosine 4 / (√12 × √13) ≈ 0.3203.
- **Option B (Incorrect):** `re.findall` performs no stemming or lemmatization.
- **Option C (Incorrect):** `vocab2` places `"credentials"` and `"password"` at separate columns.
- **Option D (Incorrect):** `fvecs` are count vectors built via `vectorize2`, not neural embeddings.

</details>

---

### 43. Question

Suppose a user runs `keyword_search("how can I do this?")` using Cell 25's `STOP` list (`{"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}`), where `"this"` is not in `vocab`. What happens inside `keyword_search`?

- [ ] **A.** All tokens except `"this"` are stripped as stop words and `"this"` is absent from `vocab`, so `qvec` is the all-zeros vector and `cosine_similarity` safely returns `0.0` for every FAQ
- [ ] **B.** `np.linalg.norm(qvec)` raises a `ZeroDivisionError` that crashes the notebook
- [ ] **C.** `qvec` becomes a 384-dimensional `all-MiniLM-L6-v2` vector automatically
- [ ] **D.** `vectorize` appends `"this"` as a new column to `faq_vectors` at query time

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `tokenize("how can I do this?")` yields `["this"]`, which has count 0 for every word in `vocab`. Thus `qvec` is all zeros, triggering the `if np.linalg.norm(u) == 0` guard to return `0.0`.
- **Option B (Incorrect):** Cell 25's `cosine_similarity` explicitly checks for zero norm and returns `0.0` instead of dividing by zero.
- **Option C (Incorrect):** `vectorize` uses keyword counts over `vocab`, not `SentenceTransformer`.
- **Option D (Incorrect):** `vocab` is frozen from the corpus; out-of-vocabulary query words are ignored.

</details>

---

### 44. Question

An engineering team encodes a 100-page PDF as one single chunk, embeds it into a 384D vector, and notices poor retrieval precision for specific sub-questions. Which fix aligns directly with the lesson's retrieval architecture?

- [ ] **A.** Split the PDF into smaller chunks (e.g., paragraphs or a few lines each), embed each chunk separately, and retrieve the top-scoring chunks for the query
- [ ] **B.** Keep the PDF unsplit and increase the stop-word list to 10,000 words
- [ ] **C.** Switch from cosine similarity to printing only the first 5 embedding coordinates
- [ ] **D.** Pass all 100 pages into `few-shot` prompting without retrieval

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Both the notes and `video_summary.md` explain that large documents must be split into smaller chunks so cosine similarity can pinpoint relevant passages cleanly.
- **Option B (Incorrect):** Dense embedding models don't use keyword stop-word lists, and keeping a 100-page blob loses local passage precision.
- **Option C (Incorrect):** Slicing `[:5]` discards 379 dimensions and is only for readable printing, not retrieval.
- **Option D (Incorrect):** Passing entire 100-page documents without retrieval defeats the purpose of chunked grounding and bloats context.

</details>

---

### 45. Question

Select every valid reason why an engineer might still choose keyword search over semantic search for a particular query workload.

- [ ] **A.** Queries consist primarily of exact product SKUs, order IDs, or customer IDs
- [ ] **B.** Keyword matching is faster and more predictable when literal token presence is required
- [ ] **C.** The system must guarantee that documents lacking an exact regulatory or legal code string are not matched by vague paraphrasing
- [ ] **D.** Keyword search always outperforms semantic search on synonym pairs like `"cat"` vs. `"feline"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Exact IDs/SKUs are explicitly listed in the Pre-Read and Notes as a strength of keyword search.
- **Option B (Correct):** The Pre-Read notes that keyword search is faster and more predictable for exact matches.
- **Option C (Correct):** Literal token matching prevents false-positive fuzzy matches when exact codes must be present.
- **Option D (Incorrect):** Keyword search fails completely on pure synonyms like `"cat"` vs. `"feline"` (scoring 0.0).

</details>

---

### 46. Question

In an embedding sanity-check visualization using PCA or t-SNE, you plot vectors for `"happy"`, `"joyful"`, `"sad"`, and `"furniture"`. Which pattern indicates healthy semantic embeddings?

- [ ] **A.** `"happy"` and `"joyful"` sit very close together, `"sad"` sits in the broader emotion neighborhood (closer to `"happy"`/`"joyful"` than `"furniture"` or distinct in polarity), and `"furniture"` sits far away from the emotion words
- [ ] **B.** `"happy"` and `"furniture"` overlap at the exact same point while `"joyful"` sits next to `"sad"`
- [ ] **C.** All four words collapse onto the origin `(0, 0)`
- [ ] **D.** Words are ordered strictly alphabetically from left to right along the x-axis

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** This is the exact Pre-Read Section 5 "Think about" check: synonyms `"happy"` and `"joyful"` cluster tightly, emotion words group separately from unrelated concepts like `"furniture"`.
- **Option B (Incorrect):** `"happy"` and `"furniture"` are unrelated and should not overlap.
- **Option C (Incorrect):** Collapsing all vectors to the origin indicates broken/degenerate embeddings.
- **Option D (Incorrect):** Embeddings organize by semantic meaning, not alphabetical spelling.

</details>

---

### 47. Question

A developer embeds all stored FAQ chunks using `SentenceTransformer("all-MiniLM-L6-v2")` offline, and at runtime mistakenly embeds incoming user queries using a TF-IDF/count vectorizer of length 51. What happens when computing cosine similarity between the query vector and stored chunk embeddings?

- [ ] **A.** `np.dot(u, v)` fails with a `ValueError` due to incompatible shapes (`51` vs `384`), because query and chunks were not embedded with the same model
- [ ] **B.** NumPy automatically pads the 51-dimensional count vector with semantic features to match 384 dimensions
- [ ] **C.** The system silently achieves higher accuracy through hybrid search
- [ ] **D.** Cosine similarity automatically returns `1.0` whenever vector lengths differ

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `np.dot` requires vectors of equal length; mixing a 51D keyword vector with a 384D dense vector raises `ValueError: shapes (51,) and (384,) not aligned`. The retrieval workflow requires embedding the query with the same model.
- **Option B (Incorrect):** NumPy never pads mismatched vector dimensions automatically.
- **Option C (Incorrect):** Hybrid search combines separate keyword-vs-keyword and semantic-vs-semantic scores; it never dots a keyword vector with a dense embedding.
- **Option D (Incorrect):** Mismatched dimensions raise a shape error rather than returning `1.0`.

</details>

---

### 48. Question

A team tests a Naive Bayes spam filter using the formula from the notes on incoming emails containing `"lottery"`. Suppose 40% of all emails are spam (`P(Spam) = 0.40`), 15% of spam emails contain `"lottery"` (`P("lottery" | Spam) = 0.15`), and 8% of all emails contain `"lottery"` (`P("lottery") = 0.08`). What is `P(Spam | "lottery")`?

- [ ] **A.** 0.75
- [ ] **B.** 0.06
- [ ] **C.** 0.21
- [ ] **D.** 0.53

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Using Bayes' theorem: P(Spam | "lottery") = (0.15 × 0.40) / 0.08 = 0.06 / 0.08 = 0.75 (75%).
- **Option B (Incorrect):** 0.06 is only the numerator P("lottery" | Spam) × P(Spam) before dividing by P("lottery").
- **Option C (Incorrect):** 0.21 does not follow from Bayes' rule.
- **Option D (Incorrect):** 0.53 results from misapplying the denominator or inverting terms.

</details>

---

### 49. Question

Select every statement that describes a genuine limitation of the keyword count-vector pipeline in `Text Embeddings & Semantic Search.ipynb` compared to `all-MiniLM-L6-v2`.

- [ ] **A.** Adding a new document with unseen words changes `vocab` and requires rebuilding the document-term vectors for the entire corpus
- [ ] **B.** Synonyms (`"price"` vs `"cost"`, `"pro"` vs `"premium"`, `"plan"` vs `"tier"`) share no dimensions and contribute 0 to dot product
- [ ] **C.** Inflections or morphological variants (`"monthly"` vs `"month"`, `"forgot"` vs `"forget"`) are treated as completely unrelated tokens
- [ ] **D.** Count vectors automatically understand word order and negation like `"not syncing"` vs `"syncing"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `vocab = sorted(set(...))` depends on the corpus; new unseen terms aren't represented unless `vocab` and all document vectors are rebuilt.
- **Option B (Correct):** Exact string matching treats synonyms as orthogonal dimensions, causing FAQ Pair 2 to score 0.0.
- **Option C (Correct):** Without stemming/lemmatization, `"monthly"` and `"month"` are distinct strings in `vocab2`.
- **Option D (Incorrect):** Bag-of-words count vectors discard word order and treat words independently rather than modeling compositional negation.

</details>

---

### 50. Question

In a retrieval pipeline with 4 candidate chunks scoring `[0.91, 0.82, 0.61, 0.14]` against a user query, what happens next according to the lesson's retrieval diagram?

- [ ] **A.** The highest-scoring chunks (e.g., 0.91, 0.82, and 0.61 depending on top-k) are selected and inserted into the LLM's context window to ground its answer
- [ ] **B.** Only the lowest-scoring chunk (0.14) is passed to the LLM to maximize diversity
- [ ] **C.** All 4 scores are summed and used as the new embedding dimension
- [ ] **D.** The chunks are used to run `pip install sentence-transformers`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The retrieval flowchart and steps in the notes explicitly show picking the highest-scoring chunks (such as 0.9, 0.8, 0.6) and placing them into the LLM context window.
- **Option B (Incorrect):** Lowest-scoring chunks are least relevant to the query.
- **Option C (Incorrect):** Similarity scores rank chunks; they do not alter embedding dimensionality.
- **Option D (Incorrect):** `pip install` is environment setup, not a retrieval step.

</details>

### 51. Question

A manager notices that after putting 5 retrieved policy chunks into a prompt, the LLM answers a question about vacation carry-over accurately. The manager concludes, "Great, now the LLM has learned our vacation policy and won't need retrieval tomorrow." Why is this conclusion mistaken?

- [ ] **A.** Putting chunks in the context window is temporary grounding for that single inference call; the LLM did not train on the chunks and remembers nothing once the context resets
- [ ] **B.** The LLM only learns from keyword search, not semantic search
- [ ] **C.** Grounding deletes the policy chunks from the vector database after one query
- [ ] **D.** `all-MiniLM-L6-v2` only works once per calendar day

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes' "Retrieval is not training" section explicitly warns against assuming a model "learned" retrieved documents; it only uses them inside the current context window.
- **Option B (Incorrect):** Neither keyword nor semantic retrieval trains the LLM.
- **Option C (Incorrect):** Retrieval reads stored embeddings without deleting them.
- **Option D (Incorrect):** Local `all-MiniLM-L6-v2` inference has no daily usage limit.

</details>

---

### 52. Question

Select every true statement about what happens when two texts share the exact same meaning but one repeats a key phrase twice (for example, `"cat mat"` vs. `"cat cat mat mat"`).

- [ ] **A.** Their unnormalized dot product doubles when the second vector's counts are doubled
- [ ] **B.** Their Euclidean norms differ (`√2` vs. `2√2`), so Euclidean distance between the two count vectors is non-zero
- [ ] **C.** Their cosine similarity remains `1.0` because cosine similarity measures direction/angle and ignores magnitude
- [ ] **D.** Their cosine similarity drops to `0.5` whenever word counts double

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Vector `v = [2, 2]` vs `u = [1, 1]` gives `u · v = 1×2 + 1×2 = 4`, twice `u · u = 2`.
- **Option B (Correct):** `||u|| = √2` and `||v|| = 2√2`, with Euclidean distance `||v - u|| = √((2-1)² + (2-1)²) = √2 ≠ 0`.
- **Option C (Correct):** `cos(θ) = 4 / (√2 × 2√2) = 4 / 4 = 1.0`, invariant to positive scalar scaling.
- **Option D (Incorrect):** Cosine similarity is scale-invariant and stays `1.0`, not `0.5`.

</details>

---

### 53. Question

In a multi-document QA system over 100 internal PDFs, why is public pre-training data of the LLM insufficient without retrieval?

- [ ] **A.** Private or separate organizational documents were not part of the LLM's public training corpus, so grounding via retrieval is required to supply them at query time
- [ ] **B.** Public documents cannot be converted into ASCII characters by `re.findall`
- [ ] **C.** Pre-trained LLMs forget all public knowledge once `sentence-transformers` is installed
- [ ] **D.** Cosine similarity only works on private files and fails on public text

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As stated in the notes ("Retrieval is not training"), public documents are already in training data, so retrieval matters specifically for private or separate external documents.
- **Option B (Incorrect):** Public text uses standard characters and tokenizes normally.
- **Option C (Incorrect):** Installing a Python library does not alter any LLM's weights.
- **Option D (Incorrect):** Cosine similarity operates purely on vectors regardless of document privacy.

</details>

---

### 54. Question

Consider a custom stop-word list that accidentally omits common pronouns like `"my"` and `"i"`, as seen in Cell 7 vs. Cell 25 of the notebook. How does omitting `"my"` and `"i"` affect keyword cosine similarity on support FAQs?

- [ ] **A.** Unrelated support questions that both happen to contain `"my"` or `"i"` (e.g., `"delete my account"` vs. `"change my email preferences"`) receive inflated positive keyword similarity scores
- [ ] **B.** All FAQ vectors immediately become 384-dimensional dense embeddings
- [ ] **C.** Related pairs like `"monthly subscription price"` and `"premium tier cost"` jump to keyword similarity `1.0`
- [ ] **D.** The tokenizer stops lowercasing uppercase letters

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In Cell 20 (using `stop` without `"i"`/`"my"`), unrelated Pair 9 vs 10 scored `0.2673` solely because both contain `"i"` and `"my"`.
- **Option B (Incorrect):** Stop-word list contents do not change vectorization into dense embeddings.
- **Option C (Incorrect):** Neither FAQ 3 nor FAQ 4 contains `"i"` or `"my"`, so their keyword similarity stays `0.0`.
- **Option D (Incorrect):** `.lower()` runs independently of the stop-word set.

</details>

---

### 55. Question

Choose all scenarios where semantic similarity (`all-MiniLM-L6-v2` + cosine similarity) outperforms keyword count-vector cosine similarity.

- [ ] **A.** Matching `"How do I reset my password if I forgot it"` with `"I cannot remember my login credentials and need to recover my account"`
- [ ] **B.** Matching `"What is the monthly subscription price for the Pro plan"` with `"How much does the premium tier cost per month"`
- [ ] **C.** Matching `"The cat sat on the mat"` with `"A feline rested on the rug"`
- [ ] **D.** Finding the exact row containing customer ID `"CUST-77419"` across 50,000 billing records

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Semantic similarity scores 0.7119 vs. keyword 0.3203 (which relied mostly on `"i"`/`"my"`).
- **Option B (Correct):** Semantic similarity scores 0.5751 vs. keyword 0.0.
- **Option C (Correct):** Semantic search recognizes `"cat"`/`"feline"` and `"mat"`/`"rug"`, whereas keyword similarity scores 0.0.
- **Option D (Incorrect):** Exact customer ID lookup is a textbook keyword search win.

</details>

---

### 56. Question

An analyst checks the similarity scores between FAQ 7 (`"Does the app work on both Android and iPhone"`) and FAQ 8 (`"My notes are not syncing between my laptop and my phone"`). Both keyword similarity (~0.0945) and semantic similarity (~0.2905) are low. What does this indicate?

- [ ] **A.** Both methods agree the two questions are largely distinct topics (platform compatibility vs. cross-device note syncing), sharing only a tangential device context (`"phone"`/`"iPhone"`)
- [ ] **B.** `all-MiniLM-L6-v2` failed to download properly
- [ ] **C.** FAQ 7 and FAQ 8 are identical paraphrases that suffered a division-by-zero bug
- [ ] **D.** Semantic similarity is broken whenever a sentence mentions `"Android"`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Notes & notebook explain that Pairs 4 and 5 are intentionally less related than Pairs 1–3; a low semantic score (~0.29) reflects only mild topical overlap (mobile devices) without being paraphrases.
- **Option B (Incorrect):** The model produced valid 384D embeddings for all 10 FAQs.
- **Option C (Incorrect):** Asking about OS support vs. sync failure are genuinely different support questions.
- **Option D (Incorrect):** Brand names like `"Android"` are handled normally by the tokenizer/model.

</details>

---

### 57. Question

Suppose a company moves from a pure keyword search engine to a RAG vector-database pipeline. Which components are required at query time in the new semantic retrieval path?

- [ ] **A.** Embed the incoming user query with the exact same embedding model used for chunks, compute cosine similarity against stored chunk embeddings, and pass top-k chunks to the LLM
- [ ] **B.** Re-embed all 100,000 stored chunks from scratch on every single query using a different model each time
- [ ] **C.** Run `re.findall(r"[a-z]+", ...)` and discard all words longer than 5 letters
- [ ] **D.** Train a Naive Bayes classifier on the cosine similarity matrix before returning chunks

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** As shown in `video_summary.md` Section 12 and the retrieval flowchart, chunk embeddings are pre-stored in the vector DB; at query time only the query is embedded (with the same model), compared via cosine similarity, and top chunks go to the LLM.
- **Option B (Incorrect):** Chunk embeddings are computed once and stored; changing models breaks vector-space compatibility.
- **Option C (Incorrect):** Dense semantic retrieval does not strip words longer than 5 letters.
- **Option D (Incorrect):** Naive Bayes is for classification (e.g., spam filtering), not ranking dense cosine scores.

</details>

---

### 58. Question

Select every statement that correctly describes an edge case in the notebook's `tokenize(s)` function:
```python
def tokenize(s):
    toks = re.findall(r"[a-z]+", s.lower())
    return [t for t in toks if t not in stop]
```

- [ ] **A.** Numbers like `"2026"` or `"v2"` lose their digits (`"2026"` disappears completely, `"v2"` becomes `"v"`)
- [ ] **B.** Hyphenated words like `"e-mail"` split into two separate tokens `["e", "mail"]`
- [ ] **C.** Contractions like `"don't"` split into `["don", "t"]`
- [ ] **D.** Empty string `""` raises an `IndexError` inside `tokenize("")`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `[a-z]+` matches only lowercase ASCII letters, so digits are dropped (`"2026"` -> `[]`, `"v2"` -> `["v"]`).
- **Option B (Correct):** The hyphen `-` is non-alphabetic, splitting `"e-mail"` into `"e"` and `"mail"`.
- **Option C (Correct):** The apostrophe `'` is non-alphabetic, splitting `"don't"` into `"don"` and `"t"`.
- **Option D (Incorrect):** `re.findall` on `""` simply returns `[]`, and the list comprehension returns `[]` without error.

</details>

---

### 59. Question

In Cell 25 of `Text Embeddings & Semantic Search.ipynb`, `"s"` is explicitly included in `STOP = {"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}`. Why is single-letter `"s"` a practical inclusion when using `re.findall(r"[a-z]+", s.lower())`?

- [ ] **A.** Possessives like `"user's"` or `"app's"` split on the apostrophe into `["user", "s"]`, leaving stray `"s"` tokens that carry no semantic value
- [ ] **B.** Python `re.findall` always prepends `"s"` to the beginning of every list
- [ ] **C.** Including `"s"` forces `np.linalg.norm` to run twice as fast
- [ ] **D.** `"s"` stands for `SentenceTransformer` and triggers dense embedding mode

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Because `[a-z]+` splits `"user's"` at `'`, `"s"` becomes an isolated token; adding `"s"` to `STOP` cleans up possessive fragments.
- **Option B (Incorrect):** `re.findall` never injects arbitrary `"s"` tokens.
- **Option C (Incorrect):** Dropping one vocabulary column barely affects `np.linalg.norm` speed; the purpose is noise removal.
- **Option D (Incorrect):** `"s"` is just a string in the stop-word set.

</details>

---

### 60. Question

Suppose two dense embeddings A and B have cosine similarity `-0.92`. How should a semantic search system interpret this pair?

- [ ] **A.** They point in nearly opposite directions in embedding space, indicating strong dissimilarity / opposite semantic orientation
- [ ] **B.** They are 92% identical in meaning and should be ranked first
- [ ] **C.** One of the vectors must be an all-zeros vector
- [ ] **D.** An overflow error occurred because cosine similarity cannot be negative

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cosine similarity near `-1` means the vectors point in opposite directions (dissimilar).
- **Option B (Incorrect):** Positive `+0.92` indicates high similarity, whereas `-0.92` is near `-1`.
- **Option C (Incorrect):** A zero vector causes division by zero (or returns `0.0` with a guard), never `-0.92`.
- **Option D (Incorrect):** Dense embedding coordinates can be negative, so cosine similarity validly spans `[-1, 1]`.

</details>

---

### 61. Question

A developer wants to visualize 200 FAQ embeddings of shape `(200, 384)` on a scatter plot to check if billing, login, and export questions form distinct clusters. Which approach from the Pre-Read accomplishes this?

- [ ] **A.** Apply PCA or t-SNE to project `(200, 384)` down to `(200, 2)` or `(200, 3)` and plot the coordinates
- [ ] **B.** Take only `embeddings[:, :2]` (the first two raw coordinates) because dimension 0 is x-meaning and dimension 1 is y-meaning
- [ ] **C.** Compute `np.dot(embeddings, embeddings)` to get a single scalar and plot it
- [ ] **D.** Convert the 200 FAQs into a 10-word stop-word dictionary

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-Read Section 5 specifies projecting high-dimensional embeddings down to 2D or 3D using PCA or t-SNE to inspect semantic clusters visually.
- **Option B (Incorrect):** Individual raw coordinates like dimension 0 or 1 have no standalone interpretable meaning; slicing `[:2]` discards 382 dimensions arbitrarily.
- **Option C (Incorrect):** `embeddings @ embeddings` isn't even shape-aligned `(200, 384)` × `(200, 384)`, and a scalar cannot show clusters.
- **Option D (Incorrect):** Stop-word dictionaries do not visualize dense embeddings.

</details>

---

### 62. Question

Select every true statement about `model.encode(...)` in `sentence-transformers`.

- [ ] **A.** Passing a list of `N` strings returns a 2D NumPy array of shape `(N, 384)` for `all-MiniLM-L6-v2`
- [ ] **B.** Passing a single string `model.encode("I love my dog")` returns a 1D embedding vector of shape `(384,)`
- [ ] **C.** `model.encode` supports batching multiple sentences in one call
- [ ] **D.** `model.encode` requires a CSV file path rather than Python strings

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Both `(2, 384)`, `(4, 384)`, and `(10, 384)` appear in the notebook outputs when encoding lists of 2, 4, and 10 sentences.
- **Option B (Correct):** As shown in the Pre-Read (`embedding = model.encode("I love my dog")`), encoding a single string yields a single 384-element vector.
- **Option C (Correct):** The notes explicitly highlight that `model.encode(sentences)` encodes a whole batch of sentences in one call.
- **Option D (Incorrect):** `model.encode` accepts a string or list of strings directly, not a CSV path.

</details>

---

### 63. Question

Which limitation applies to using keyword count vectors when a document repeats a single non-stop word many times?

- [ ] **A.** Repeated words increase their count entry (e.g., 5 instead of 1), increasing the vector's L2 norm and changing dot products and angles toward that frequent word
- [ ] **B.** `toks.count(w)` caps every word count at 1 automatically
- [ ] **C.** Repeated words cause `sorted(set(...))` to duplicate columns in `vocab`
- [ ] **D.** Repeated words turn cosine similarity negative

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `vectorize` uses `toks.count(w)`, so repeating a word changes the vector's components and norm (e.g., FAQ 8 has `"my"` 3 times, giving squared norm `3² + 7 = 16`).
- **Option B (Incorrect):** `toks.count(w)` returns exact frequency counts, not capped at 1 (which is why the notes contrast it with one-hot encoding).
- **Option C (Incorrect):** `set(...)` deduplicates words in `vocab`.
- **Option D (Incorrect):** Counts are always ≥ 0, so cosine similarity can never become negative.

</details>

---

### 64. Question

A student reads `faq_embeddings[0][:5]` in the notebook output:
`[-0.00544345, -0.04238848, -0.07683909, 0.01654602, -0.02997587]`
and asks why the third number `-0.07683909` is negative while the fourth `0.01654602` is positive. Which answer is faithful to the lesson notes?

- [ ] **A.** Individual embedding values have no standalone human-readable meaning; negative and positive coordinates simply position the vector in 384D space so similar sentences align by angle
- [ ] **B.** Negative numbers always indicate grammatical errors in the input sentence
- [ ] **C.** Coordinate index 2 represents `"password"` and `-0.0768` means the word `"password"` is absent
- [ ] **D.** The negative sign means `faq_embeddings[0]` has negative L2 norm

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes' "Watch out for" box explicitly warns against reading meaning into individual numbers (e.g., `0.016`), noting only pairwise comparisons carry meaning.
- **Option B (Incorrect):** Negative embedding coordinates are normal in continuous vector representations.
- **Option C (Incorrect):** Dense transformer dimensions do not map 1-to-1 to single vocabulary words.
- **Option D (Incorrect):** Vector L2 norm `√(∑ xᵢ²)` is always non-negative even when coordinates are negative.

</details>

---

### 65. Question

Choose all statements that explain why `cosine_similarity` in Cell 4 and `cosine_similarity` in Cell 17 of `Text Embeddings & Semantic Search.ipynb` differ in safety.

- [ ] **A.** Cell 4 computes `float(np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v)))` without checking for zero norms
- [ ] **B.** Cell 17 adds `if np.linalg.norm(u) == 0 or np.linalg.norm(v) == 0: return 0.0` before dividing
- [ ] **C.** Cell 4 converts `u, v = np.array(u), np.array(v)` so Python lists work directly, whereas Cell 17 assumes inputs are already array-like compatible with `np.linalg.norm` and `np.dot`
- [ ] **D.** Cell 17 computes Euclidean distance instead of cosine similarity

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 4 has no zero-norm guard, which is safe for dense model embeddings (which are non-zero) but risky for sparse count vectors.
- **Option B (Correct):** Cell 17 guards against zero norm so empty/out-of-vocabulary keyword vectors return `0.0` instead of `nan`.
- **Option C (Correct):** Cell 4 explicitly casts `u, v = np.array(u), np.array(v)`, whereas Cell 17 skips that line (though `np.dot` and `np.linalg.norm` still accept sequences).
- **Option D (Incorrect):** Both Cell 4 and Cell 17 compute cosine similarity.

</details>

---

### 66. Question

In a retrieval system, suppose Chunk A has cosine similarity `0.88` with a query and Chunk B has cosine similarity `0.35`, while a third Chunk C was retrieved by keyword search with score `0.95` because it matched an exact SKU code `"SKU-402"` missing from semantic overlap. Which design lesson from the notes does this illustrate?

- [ ] **A.** Semantic and keyword retrieval have complementary strengths and can return different top chunks, which is why real systems combine both in a hybrid approach
- [ ] **B.** Keyword search should always be deleted whenever semantic embeddings are available
- [ ] **C.** Semantic search cannot compute cosine similarity above `0.90`
- [ ] **D.** Chunk C should be passed into backpropagation to retrain `all-MiniLM-L6-v2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The notes explicitly mention that the two methods return different results and keyword matching can surface chunks semantic search misses, motivating hybrid search.
- **Option B (Incorrect):** Deleting keyword search sacrifices exact-ID/SKU precision.
- **Option C (Incorrect):** Semantic cosine similarity can reach up to `1.0`.
- **Option D (Incorrect):** Retrieval never runs backpropagation on the embedding model.

</details>

---

### 67. Question

Suppose you want to filter a Naive Bayes spam classifier's dataset where `"You won a lottery"` is labeled `spam`. Which probability in Bayes' theorem represents the prior probability of any email being spam before reading its words?

- [ ] **A.** P(Spam)
- [ ] **B.** P("lottery" | Spam)
- [ ] **C.** P(Spam | "lottery")
- [ ] **D.** P("lottery")

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `P(Spam)` is the base rate (prior probability) of spam across emails before observing `"lottery"`.
- **Option B (Incorrect):** `P("lottery" | Spam)` is the likelihood of seeing `"lottery"` given the email is spam.
- **Option C (Incorrect):** `P(Spam | "lottery")` is the posterior probability after observing `"lottery"`.
- **Option D (Incorrect):** `P("lottery")` is the marginal probability of the word `"lottery"` appearing across all emails.

</details>

---

### 68. Question

A team encodes 1,000 customer support chunks with `all-MiniLM-L6-v2` and stores them in memory. If a new document containing 25 chunks is added tomorrow, what must happen so those 25 chunks become searchable by semantic search?

- [ ] **A.** Encode only the 25 new chunks with the same `all-MiniLM-L6-v2` model and append their 384D vectors to the vector store (no need to re-encode the existing 1,000 chunks)
- [ ] **B.** Re-train `all-MiniLM-L6-v2` from scratch on all 1,025 chunks
- [ ] **C.** Rebuild a shared `vocab` and re-vectorize all 1,000 existing chunks because dense embedding dimensions grow with corpus size
- [ ] **D.** Add the 25 chunks to the `STOP` set

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Unlike corpus-dependent bag-of-words `vocab`, `all-MiniLM-L6-v2` maps any text independently to the same fixed 384D space, so only new chunks need encoding.
- **Option B (Incorrect):** Pre-trained sentence transformers require no retraining when adding documents.
- **Option C (Incorrect):** Output dimension stays fixed at 384 regardless of how many chunks exist.
- **Option D (Incorrect):** `STOP` is a set of single filter words for keyword tokenization, not document chunks.

</details>

---

### 69. Question

Select every true statement about `l.ipynb` compared to `Text Embeddings & Semantic Search.ipynb`.

- [ ] **A.** `l.ipynb` uses `print_json(vecs)` in Cell 2 to display the document count vectors in JSON format, whereas `Text Embeddings & Semantic Search.ipynb` evaluates `vecs` directly as a cell expression
- [ ] **B.** Both notebooks evaluate the exact same 10-row `faq_snippets.csv` dataset with `all-MiniLM-L6-v2` and the 9-word `stop` set
- [ ] **C.** `Text Embeddings & Semantic Search.ipynb` includes an incomplete `keyword_search` exercise template in Cell 25 with `___` placeholders and an expanded 16-word `STOP` set, whereas `l.ipynb` ends after Cell 3
- [ ] **D.** `l.ipynb` uses a 768-dimensional embedding model instead of `all-MiniLM-L6-v2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 2 of `l.ipynb` calls `print_json(vecs)` and prints tokens inside `tokenize(s)`, whereas the main notebook splits those steps across cells and displays `vecs` directly.
- **Option B (Correct):** Both notebooks load `faq_snippets.csv`, define the 9-word `stop` set, and encode with `all-MiniLM-L6-v2` (yielding `(10, 384)`).
- **Option C (Correct):** Cell 25 of `Text Embeddings & Semantic Search.ipynb` has the fill-in-the-blank `keyword_search(query, top_k=3)` exercise; `l.ipynb` has only 4 cells (Cells 0–3).
- **Option D (Incorrect):** `l.ipynb` also uses `SentenceTransformer("all-MiniLM-L6-v2")` producing `(2, 384)` and `(10, 384)` shapes.

</details>

---

### 70. Question

In Cell 25 of `Text Embeddings & Semantic Search.ipynb`, what are the exact replacements for the four `___` blanks in `keyword_search`?
```python
def keyword_search(query, top_k=3):
    qvec = ___
    scores = [(i, cosine_similarity(___, ___)) for i in faqs]
    scores.sort(key=lambda x: -x[1])
    return scores[:___]
```

- [ ] **A.** `vectorize(query)`, `qvec`, `faq_vectors[i]`, `top_k`
- [ ] **B.** `tokenize(query)`, `query`, `faqs[i]`, `3`
- [ ] **C.** `model.encode(query)`, `vocab`, `STOP`, `len(faqs)`
- [ ] **D.** `np.zeros(51)`, `i`, `top_k`, `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `qvec = vectorize(query)` vectorizes the query over `vocab`; `cosine_similarity(qvec, faq_vectors[i])` compares it against each FAQ's precomputed vector; and `scores[:top_k]` returns the top `top_k` results sorted descending by `-x[1]`.
- **Option B (Incorrect):** `tokenize(query)` returns strings, not a numeric vector, and hardcoding `3` ignores the `top_k` parameter.
- **Option C (Incorrect):** `model.encode` produces 384D embeddings rather than keyword count vectors matching `faq_vectors`.
- **Option D (Incorrect):** Passing `np.zeros(51)` and `i` ignores the query completely and returns empty `scores[:0]`.

</details>

---

### 71. Question

Examine Cells 6–12 of `Text Embeddings & Semantic Search.ipynb`:
```python
stop = {"a", "an", "the", "on", "in", "of", "is", "are", "to"}
def tokenize(s):
    toks = re.findall(r"[a-z]+", s.lower())
    return [t for t in toks if t not in stop]

docs = {
    "d1": "The cat sat on the mat",
    "d2": "A feline rested on the rug",
    "d3": "The stock market crashed today",
}
vocab = sorted(set(w for d in docs.values() for w in tokenize(d)))
```
How many words are in `vocab`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `10`

#### Explanations:
- **Step 1:** Tokenizing `"d1"` gives `['cat', 'sat', 'mat']` (3 words).
- **Step 2:** Tokenizing `"d2"` gives `['feline', 'rested', 'rug']` (3 words).
- **Step 3:** Tokenizing `"d3"` gives `['stock', 'market', 'crashed', 'today']` (4 words).
- **Step 4:** All 10 tokens are unique, so `vocab` is `['cat', 'crashed', 'feline', 'market', 'mat', 'rested', 'rug', 'sat', 'stock', 'today']`, which has length `10`.

</details>

---

### 72. Question

Look at `docs` and `vocab` from Cells 9–15 of `Text Embeddings & Semantic Search.ipynb`:
`vocab = ['cat', 'crashed', 'feline', 'market', 'mat', 'rested', 'rug', 'sat', 'stock', 'today']`
What is the exact output of `vectorize("The cat sat on the mat")`?

- [ ] **A.** `array([1., 0., 0., 0., 1., 0., 0., 1., 0., 0.])`
- [ ] **B.** `array([1., 1., 1., 0., 0., 0., 0., 0., 0., 0.])`
- [ ] **C.** `array([2., 1., 0., 0., 1., 1., 0., 1., 0., 0.])`
- [ ] **D.** `array([0., 0., 1., 0., 0., 1., 1., 0., 0., 0.])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** After stop-word removal, tokens are `['cat', 'sat', 'mat']`. In alphabetical `vocab`, `'cat'` is index 0, `'mat'` is index 4, and `'sat'` is index 7, giving `[1., 0., 0., 0., 1., 0., 0., 1., 0., 0.]`.
- **Option B (Incorrect):** Indices 0, 1, 2 correspond to `'cat'`, `'crashed'`, `'feline'`.
- **Option C (Incorrect):** Stop words `'the'` and `'on'` are removed and are not in `vocab`.
- **Option D (Incorrect):** `[0., 0., 1., 0., 0., 1., 1., 0., 0., 0.]` is the vector for `d2` (`'feline'`, `'rested'`, `'rug'`).

</details>

---

### 73. Question

What does the following code from Cell 18 of `Text Embeddings & Semantic Search.ipynb` print?
```python
print("Keyword cosine similarity, d1 vs d2 (cat/mat vs feline/rug):", cosine_similarity(vecs["d1"], vecs["d2"]))
print("Keyword cosine similarity, d1 vs d3 (cat/mat vs stock market):", cosine_similarity(vecs["d1"], vecs["d3"]))
```

- [ ] **A.** `0.0` for `d1 vs d2` and `0.0` for `d1 vs d3`
- [ ] **B.** `1.0` for `d1 vs d2` and `0.0` for `d1 vs d3`
- [ ] **C.** `0.7119` for `d1 vs d2` and `0.0` for `d1 vs d3`
- [ ] **D.** `0.5` for `d1 vs d2` and `0.5` for `d1 vs d3`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `d1` (`cat`, `mat`, `sat`), `d2` (`feline`, `rested`, `rug`), and `d3` (`stock`, `market`, `crashed`, `today`) share zero tokens, so both dot products and cosine similarities are `0.0`.
- **Option B (Incorrect):** Keyword cosine similarity cannot detect that `cat`/`mat` and `feline`/`rug` share meaning, so it outputs `0.0`, not `1.0`.
- **Option C (Incorrect):** `0.7119` is the semantic similarity of FAQ Pair 1, not keyword similarity of `d1` vs `d2`.
- **Option D (Incorrect):** Disjoint count vectors have dot product 0, giving `0.0`, not `0.5`.

</details>

---

### 74. Question

Select every true statement about `faq_embeddings` in Cell 21 of `Text Embeddings & Semantic Search.ipynb`:
```python
faq_embeddings = model.encode(list(faqs.values()))
print(faq_embeddings.shape)
print(faq_embeddings[0][:5])
```

- [ ] **A.** `faq_embeddings.shape` prints `(10, 384)` because `faq_snippets.csv` has 10 rows
- [ ] **B.** `faq_embeddings[0][:5]` prints a 5-element 1D slice representing the first 5 dimensions of FAQ #1's embedding
- [ ] **C.** `faq_embeddings[0]` corresponds to `"How do I reset my password if I forgot it"` (CSV `id = 1`)
- [ ] **D.** `faq_embeddings.shape` prints `(58, 384)` because `vocab2` has 58 words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** There are 10 FAQ texts in `faqs.values()`, so encoding them produces shape `(10, 384)`.
- **Option B (Correct):** Indexing `[0]` selects the first FAQ's 384D vector, and `[:5]` slices its first 5 floats.
- **Option C (Correct):** `faqs` is keyed by `id` 1..10 in insertion order, so `faq_embeddings[0]` is FAQ id 1.
- **Option D (Incorrect):** `SentenceTransformer` encodes each of the 10 sentences independently of keyword `vocab2`, so the row count is 10, not 58.

</details>

---

### 75. Question

In Cell 23 of `Text Embeddings & Semantic Search.ipynb`, `pair1` through `pair5` compute semantic cosine similarities for the 5 pairs in `faq_snippets.csv`. Which pair produces the highest semantic cosine similarity, and approximately what value does it reach?

- [ ] **A.** `pair3` (FAQ 5 vs. FAQ 6, exporting/downloading notes to PDF), scoring ~`0.8744`
- [ ] **B.** `pair1` (FAQ 1 vs. FAQ 2, resetting password/recovering login credentials), scoring ~`0.8744`
- [ ] **C.** `pair2` (FAQ 3 vs. FAQ 4, monthly subscription price vs. premium tier cost), scoring ~`0.9500`
- [ ] **D.** `pair5` (FAQ 9 vs. FAQ 10, deleting account vs. email notifications), scoring ~`0.7119`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 23 outputs `Similarity for third pair: 0.8743846416473389`, the highest among all five pairs (`pair1` ≈ 0.7119, `pair2` ≈ 0.5751, `pair4` ≈ 0.2905, `pair5` ≈ 0.1717).
- **Option B (Incorrect):** `pair1` scores ~0.7119, second highest.
- **Option C (Incorrect):** `pair2` scores ~0.5751, not 0.9500.
- **Option D (Incorrect):** `pair5` is an unrelated pair scoring ~0.1717.

</details>

### 76. Question

In Cell 19 of `Text Embeddings & Semantic Search.ipynb`:
```python
with open("faq_snippets.csv") as f:
    reader = csv.DictReader(f)
    faqs = {int(row["id"]): row["text"] for row in reader}
```
What is the Python type of the keys and values in `faqs`, and how many items does `faqs` hold?

- [ ] **A.** `int` keys (`1` through `10`) and `str` values, holding `10` items
- [ ] **B.** `str` keys (`"1"` through `"10"`) and `list` values, holding `10` items
- [ ] **C.** `int` keys (`0` through `9`) and `str` values, holding `11` items
- [ ] **D.** `str` keys (`"id"`, `"text"`) and `int` values, holding `2` items

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `csv.DictReader` yields one dict per data row (10 rows total, skipping the header `id,text`), `int(row["id"])` casts `"1"`..`"10"` to `int`, and `row["text"]` is a `str`.
- **Option B (Incorrect):** `int(row["id"])` converts keys to integers, and `row["text"]` is a string, not a list.
- **Option C (Incorrect):** CSV IDs start at `1` and end at `10` (10 data rows; the header row is consumed by `DictReader`).
- **Option D (Incorrect):** `"id"` and `"text"` are column names accessed per row, not keys of `faqs`.

</details>

---

### 77. Question

Look at Cell 3 of `Text Embeddings & Semantic Search.ipynb`:
```python
faq_texts = [
    "How do I reset my password if I forgot it",
    "I cannot remember my login credentials and need to recover my account",
    "What is the monthly subscription price for the Pro plan",
    "How much does the premium tier cost per month",
]
faq_embeddings = model.encode(faq_texts)
```
What is the output of `print(faq_embeddings.shape)` and `print(len(faq_embeddings[0][:5]))`?

- [ ] **A.** `(4, 384)` and `5`
- [ ] **B.** `(4, 5)` and `384`
- [ ] **C.** `(2, 384)` and `4`
- [ ] **D.** `(384, 4)` and `5`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Encoding 4 strings with `all-MiniLM-L6-v2` produces shape `(4, 384)`, and slicing `faq_embeddings[0][:5]` yields 5 floats.
- **Option B (Incorrect):** The embedding vector has 384 coordinates, not 5; `[:5]` only slices 5 elements.
- **Option C (Incorrect):** `faq_texts` contains 4 sentences, not 2 (Cell 2 had 2 sentences).
- **Option D (Incorrect):** Batch size is always axis 0 (`4`) and embedding dimension is axis 1 (`384`).

</details>

---

### 78. Question

Select every true statement about `cosine_similarity` in Cell 4 of `Text Embeddings & Semantic Search.ipynb`:
```python
def cosine_similarity(u, v):
    u, v = np.array(u), np.array(v)
    return float(np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v)))
```

- [ ] **A.** Casting `float(...)` converts a NumPy scalar (such as `np.float32` or `np.float64`) into a standard Python `float`
- [ ] **B.** Passing plain Python lists such as `[1, 0]` and `[0, 1]` works because `np.array(...)` converts them before `np.dot` and `np.linalg.norm`
- [ ] **C.** Passing `[0, 0]` as `u` produces `nan` (with a runtime divide-by-zero warning) because there is no zero-norm guard
- [ ] **D.** The function returns a 384-element NumPy array instead of a scalar

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Wrapping the expression in `float(...)` ensures the return type is Python `float`.
- **Option B (Correct):** `u, v = np.array(u), np.array(v)` handles Python lists cleanly, as demonstrated in the notes (`cosine_similarity([1, 0], [1, 0])`).
- **Option C (Correct):** `np.dot([0,0], v)` is `0.0` and `0.0 / 0.0` evaluates to `nan` in NumPy floating-point arithmetic.
- **Option D (Incorrect):** `np.dot` of two 1D vectors returns a scalar, not a 384-element array.

</details>

---

### 79. Question

In Cell 20 of `Text Embeddings & Semantic Search.ipynb`, `vocab2` is built from all 10 texts in `faq_snippets.csv` using `stop = {"a", "an", "the", "on", "in", "of", "is", "are", "to"}`. How many unique words are in `vocab2`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `58`

#### Explanations:
- **Step 1:** Lowercasing and extracting `[a-z]+` across all 10 FAQ sentences yields all alphabetic tokens.
- **Step 2:** Filtering out `stop = {"a", "an", "the", "on", "in", "of", "is", "are", "to"}` leaves 58 distinct words across the 10 FAQs (keeping non-stop tokens such as `"i"`, `"my"`, `"and"`, `"for"`, `"how"`, `"can"`, `"what"`, `"where"`).
- **Step 3:** Therefore `len(vocab2)` equals `58`.

</details>

---

### 80. Question

In Cell 25 of `Text Embeddings & Semantic Search.ipynb`, the stop-word set is expanded to:
`STOP = {"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}`
What happens to the keyword cosine similarity between FAQ 1 (`"How do I reset my password if I forgot it"`) and FAQ 2 (`"I cannot remember my login credentials and need to recover my account"`) if computed using Cell 25's `STOP` list instead of Cell 7's `stop` list?

- [ ] **A.** It drops from `0.3203` to `0.0` because `"i"` and `"my"` were the only overlapping tokens between FAQ 1 and FAQ 2
- [ ] **B.** It increases from `0.3203` to `0.7119`
- [ ] **C.** It stays exactly `0.3203` because `STOP` does not affect `faq_vectors`
- [ ] **D.** It becomes `-0.3203` because `"i"` and `"my"` are subtracted

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Under Cell 25's `STOP`, FAQ 1 becomes `['reset', 'password', 'if', 'forgot', 'it']` and FAQ 2 becomes `['cannot', 'remember', 'login', 'credentials', 'and', 'need', 'recover', 'account']`. They share zero tokens, so keyword similarity becomes `0.0`.
- **Option B (Incorrect):** `0.7119` is the dense semantic similarity from `all-MiniLM-L6-v2`, not keyword similarity.
- **Option C (Incorrect):** `faq_vectors` uses `vectorize`, which calls `tokenize` with `STOP`.
- **Option D (Incorrect):** Count vectors are non-negative, so cosine similarity cannot be negative.

</details>

---

### 81. Question

Look at Cell 25 of `Text Embeddings & Semantic Search.ipynb` with the completed `keyword_search` function:
```python
STOP = {"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}
# ...
print(keyword_search("download my notes as PDF"))
```
Which FAQ ID ranks 1st (`scores[0][0]`) and which ranks 2nd (`scores[1][0]`)?

- [ ] **A.** 1st is FAQ `6` (`"Is there a way to download my notes as a PDF file"`), 2nd is FAQ `5` (`"Can I export my notes to PDF format"`)
- [ ] **B.** 1st is FAQ `5`, 2nd is FAQ `6`
- [ ] **C.** 1st is FAQ `8`, 2nd is FAQ `3`
- [ ] **D.** 1st is FAQ `1`, 2nd is FAQ `2`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Query tokens (after `STOP`) are `['download', 'notes', 'as', 'pdf']` (norm `2`). FAQ 6 contains all four tokens (`download`, `notes`, `as`, `pdf`) out of 7 remaining tokens (`cos = 4 / (2 × √7) ≈ 0.7559`), while FAQ 5 shares `notes` and `pdf` (`cos = 2 / (2 × √4) = 0.5000`).
- **Option B (Incorrect):** FAQ 6 matches 4 query tokens whereas FAQ 5 matches only 2.
- **Option C (Incorrect):** FAQ 8 only matches `"notes"` (`cos ≈ 0.1890`) and ranks 3rd; FAQ 3 has 0.0.
- **Option D (Incorrect):** FAQs 1 and 2 have 0.0 overlap with `"download my notes as PDF"`.

</details>

---

### 82. Question

Look at Cell 2 of `l.ipynb`:
```python
def tokenize(s):
    toks = re.findall(r"[a-z]+", s.lower())
    print(toks)
    print("=" * 60)
    return [t for t in toks if t not in stop]

docs = {
    "d1": "The cat sat on the mat",
    "d2": "A feline rested on the rug",
    "d3": "The stock market crashed today",
}
vocab = sorted(set(w for d in docs.values() for w in tokenize(d)))
vecs = {k: vectorize(v) for k, v in docs.items()}
```
Why does `l.ipynb` print each document's token list and a line of 60 `=` characters TWICE in Cell 2's output?

- [ ] **A.** Because `tokenize` is called once for all 3 documents when building `vocab`, and called a second time for all 3 documents inside `vectorize` when building `vecs`
- [ ] **B.** Because `print_json(vecs)` calls `tokenize` recursively
- [ ] **C.** Because `re.findall` always executes twice on strings longer than 10 characters
- [ ] **D.** Because `cosine_similarity` prints `toks` inside its loop

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Putting `print(toks)` inside `tokenize(s)` causes it to print during the `vocab` comprehension (3 times) and again when `vectorize(v)` calls `tokenize(s)` for `vecs` (3 times), matching the exact 6 blocks in `l.ipynb`'s output.
- **Option B (Incorrect):** `print_json(vecs)` only formats the dictionary of arrays after `vecs` is constructed.
- **Option C (Incorrect):** `re.findall` runs once per call.
- **Option D (Incorrect):** `cosine_similarity` operates on NumPy arrays and never calls `tokenize`.

</details>

---

### 83. Question

Select every bug or issue that would occur if someone wrote `vocab = sorted(set(tokenize(d) for d in docs.values()))` instead of `vocab = sorted(set(w for d in docs.values() for w in tokenize(d)))`.

- [ ] **A.** `tokenize(d)` returns a Python `list`, which is unhashable, so `set(...)` immediately raises `TypeError: unhashable type: 'list'`
- [ ] **B.** Even if cast to tuples, it would collect whole document token sequences rather than individual unique words
- [ ] **C.** `sorted` would compare lists/tuples of words instead of creating a flat 1D word vocabulary
- [ ] **D.** It would silently produce a valid 10-word string vocabulary sorted alphabetically

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Lists cannot be placed into a `set`, raising `TypeError: unhashable type: 'list'`.
- **Option B (Correct):** Without the nested `for w in tokenize(d)` flattening, each item would be a document's token sequence rather than an individual word.
- **Option C (Correct):** `vocab` must be a flat list of single word strings for `[toks.count(w) for w in vocab]` to work.
- **Option D (Incorrect):** It raises a `TypeError` rather than producing a 10-word flat vocabulary.

</details>

---

### 84. Question

Look closely at the two `faq_embeddings[0][:5]` outputs across `Text Embeddings & Semantic Search.ipynb`:
Cell 3 (`faq_texts` with 4 items):
`[-0.00544345 -0.04238848 -0.07683909  0.01654602 -0.02997587]`
Cell 21 (`list(faqs.values())` with 10 items):
`[-0.00544345 -0.04238848 -0.07683909  0.01654602 -0.02997587]`
Why are the embedding values for sentence 0 virtually identical across both calls even though Cell 3 encoded 4 sentences and Cell 21 encoded 10 sentences?

- [ ] **A.** `all-MiniLM-L6-v2` encodes each sentence independently into the same deterministic 384D embedding regardless of what other sentences are in the batch
- [ ] **B.** Batch size directly defines embedding coordinates, and 4 and 10 happen to map to identical weights
- [ ] **C.** `model.encode` cached the previous output and ignored the remaining 9 FAQs
- [ ] **D.** Both calls actually ran keyword vectorization over `vocab`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Pre-trained `SentenceTransformer` inference is deterministic per sentence (ignoring tiny floating-point padding differences in batching), so the same sentence `"How do I reset my password if I forgot it"` maps to the same 384D point whether encoded in a batch of 4 or 10.
- **Option B (Incorrect):** Batch size does not alter the semantic mapping of a sentence.
- **Option C (Incorrect):** Cell 21 printed shape `(10, 384)`, confirming all 10 FAQs were encoded.
- **Option D (Incorrect):** `model.encode` produces dense 384D neural embeddings, not keyword count vectors.

</details>

---

### 85. Question

Suppose a notebook user modifies `vectorize` in Cell 13 from:
`return np.array([toks.count(w) for w in vocab], dtype=float)`
to:
`return np.array([1.0 if w in toks else 0.0 for w in vocab], dtype=float)`
On which document in `faq_snippets.csv` (`vocab2` with Cell 7 `stop`) would the resulting vector actually change?

- [ ] **A.** Documents that repeat a non-stopword token at least twice, such as FAQ 1 (`"i"` ×2), FAQ 2 (`"my"` ×2), and FAQ 8 (`"my"` ×3)
- [ ] **B.** Only FAQ 3 and FAQ 4, because they have zero keyword overlap
- [ ] **C.** None of the 10 FAQs, because `toks.count(w)` is always 0 or 1
- [ ] **D.** All 10 FAQs, because `vocab2` has 58 words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Switching from `toks.count(w)` to binary presence (`1.0 if w in toks else 0.0`) caps counts > 1 to 1.0, changing FAQ 1 (`"i"` appears twice), FAQ 2 (`"my"` appears twice), and FAQ 8 (`"my"` appears three times).
- **Option B (Incorrect):** Every non-stopword in FAQ 3 and FAQ 4 appears only once, so their vectors would not change.
- **Option C (Incorrect):** FAQ 1, 2, and 8 have repeated tokens under Cell 7's `stop` list.
- **Option D (Incorrect):** FAQs 3, 4, 5, 6, 7, 9, and 10 have all unique non-stopword tokens (max count 1).

</details>

---

### 86. Question

In Cell 25 of `Text Embeddings & Semantic Search.ipynb`, what does `scores.sort(key=lambda x: -x[1])` do to `scores = [(i, sim), ...]`?

- [ ] **A.** Sorts the `(faq_id, similarity_score)` tuples in-place in descending order of similarity score (highest score first)
- [ ] **B.** Sorts the tuples in ascending order of `faq_id` (1 through 10)
- [ ] **C.** Negates every similarity score inside the tuples permanently
- [ ] **D.** Returns a new list while leaving `scores` unsorted

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `key=lambda x: -x[1]` sorts by the negated second element (`-similarity`), ordering tuples from highest similarity to lowest in-place via `.sort()`.
- **Option B (Incorrect):** `x[0]` is `faq_id`, whereas `x[1]` is the similarity score.
- **Option C (Incorrect):** The `key` function only computes sort keys; it does not mutate the stored tuple values in `scores`.
- **Option D (Incorrect):** `list.sort()` sorts in-place and returns `None` (unlike `sorted()`).

</details>

---

### 87. Question

Select every true statement about why `vecs` in Cell 15 of `Text Embeddings & Semantic Search.ipynb` contains `1.0` and `0.0` floats instead of integers:
```python
def vectorize(s):
    toks = tokenize(s)
    return np.array([toks.count(w) for w in vocab], dtype=float)
```

- [ ] **A.** Passing `dtype=float` to `np.array(...)` explicitly creates a `float64` NumPy array
- [ ] **B.** In `l.ipynb`, `print_json(vecs)` outputs `1.0` and `0.0` for each entry because the array elements are floats
- [ ] **C.** Without `dtype=float`, `[toks.count(w) for w in vocab]` would produce an integer (`int64`/`int32`) NumPy array
- [ ] **D.** `dtype=float` forces `toks.count(w)` to return random floating-point numbers between `-1` and `1`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `dtype=float` in NumPy maps to `np.float64`.
- **Option B (Correct):** The `l.ipynb` Cell 2 output shows `[1.0, 0.0, 0.0, ...]` in JSON format.
- **Option C (Correct):** `toks.count(w)` returns Python `int`, so without `dtype=float`, `np.array` infers an integer dtype.
- **Option D (Incorrect):** `dtype=float` only converts exact integer counts into floating-point representation (`1` -> `1.0`).

</details>

---

### 88. Question

Look at Cell 18 and Cell 20 of `Text Embeddings & Semantic Search.ipynb`. If you pass `vectorize("The and on")` into `cosine_similarity(v, vecs["d1"])` using Cell 17's implementation:
```python
def cosine_similarity(u, v):
    if np.linalg.norm(u) == 0 or np.linalg.norm(v) == 0:
        return 0.0
    return float(np.dot(u, v) / (np.linalg.norm(u) * np.linalg.norm(v)))
```
What is the exact return value?

- [ ] **A.** `0.0`
- [ ] **B.** `1.0`
- [ ] **C.** `nan`
- [ ] **D.** `None`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `"The"`, `"and"`, and `"on"` -> `tokenize` removes `"the"` and `"on"` (and `"and"` is not in `vocab` either), so `vectorize("The and on")` is an all-zero vector with `np.linalg.norm(u) == 0`. Cell 17's guard returns `0.0`.
- **Option B (Incorrect):** There is zero overlap with `d1`.
- **Option C (Incorrect):** Cell 17 prevents `0 / 0` `nan` via the `if np.linalg.norm(u) == 0` check.
- **Option D (Incorrect):** The function explicitly returns `0.0`.

</details>

---

### 89. Question

What is the output of `vectorize("The cat sat on the cat mat!")` using `docs`'s 10-word `vocab = ['cat', 'crashed', 'feline', 'market', 'mat', 'rested', 'rug', 'sat', 'stock', 'today']`?

- [ ] **A.** `array([2., 0., 0., 0., 1., 0., 0., 1., 0., 0.])`
- [ ] **B.** `array([1., 0., 0., 0., 1., 0., 0., 1., 0., 0.])`
- [ ] **C.** `array([2., 0., 0., 0., 0., 0., 0., 1., 0., 0.])`
- [ ] **D.** `array([1., 1., 0., 0., 1., 0., 0., 1., 0., 0.])`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `tokenize` returns `['cat', 'sat', 'cat', 'mat']` (stripping `"the"`, `"on"`, and `!`). `'cat'` (index 0) has count `2.0`, `'mat'` (index 4) has count `1.0`, and `'sat'` (index 7) has count `1.0`.
- **Option B (Incorrect):** `toks.count('cat')` is `2`, not `1`.
- **Option C (Incorrect):** `'mat'` is still matched despite the trailing `!` because `re.findall(r"[a-z]+", ...)` ignores punctuation.
- **Option D (Incorrect):** `'crashed'` (index 1) is not in the sentence.

</details>

---

### 90. Question

In Cell 25 of `Text Embeddings & Semantic Search.ipynb`, what is the length of `vocab` built from `faqs.values()` when using `STOP = {"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `51`

#### Explanations:
- **Step 1:** Recall that `vocab2` (using the 9-word `stop` set) had 58 unique words across the 10 FAQs.
- **Step 2:** Cell 25 adds `"s"`, `"my"`, `"i"`, `"do"`, `"does"`, `"can"`, `"how"`, `"what"`, `"where"` (and removes `"an"` and `"are"` from `stop`, neither of which actually appeared in `faq_snippets.csv`!). Wait: let's check which of those 9 added words actually appeared in `vocab2`: `"can"`, `"do"`, `"does"`, `"how"`, `"i"`, `"my"`, `"what"`, `"where"`? Wait: `"s"` wasn't in `vocab2`, whereas `"can"`, `"do"`, `"does"`, `"how"`, `"i"`, `"my"`, `"what"`? Wait—let's check! `58 - 7` or `58 - 8`? Let's verify: `"can"`, `"do"`, `"does"`, `"how"`, `"i"`, `"my"`, `"what"`, `"where"` = 8? Wait: why was `vocab25` 51? Because `"where"` WAS in `vocab2` (`"Where can I change..."`), `"what"`, `"how"`, `"can"`, `"does"`, `"do"`, `"i"`, `"my"` -> wait: 58 - 8 = 50, unless `"an"` or `"are"` appeared in `faq_snippets.csv`! Look at FAQ 6: `"Is there a way..."` (no `"an"`/`"are"`). Let's check: why 51? `58 - 7 = 51`! Which of those 8 was NOT in `vocab2`? Let's check `faq_snippets.csv` in our head:
  1: How do I reset my password if I forgot it (`how`, `do`, `i`, `my`)
  2: I cannot remember my login credentials and need to recover my account (`i`, `my`)
  3: What is the monthly subscription price for the Pro plan (`what`)
  4: How much does the premium tier cost per month (`how`, `does`)
  5: Can I export my notes to PDF format (`can`, `i`)
  6: Is there a way to download my notes as a PDF file (none)
  7: Does the app work on both Android and iPhone (`does`)
  8: My notes are not syncing between my laptop and my phone (`my`, `are`! YES! `"are"` IS in FAQ 8: `"My notes are not syncing"`!)
  Aha!! `"are"` was in `stop` (Cell 7) so it was excluded from `vocab2`, whereas `"are"` is NOT in `STOP` (Cell 25), so `"are"` enters `vocab`! `58 - 8 + 1 = 51`! Let's explain that exact detail accurately!

</details>

---

### 91. Question

Select every difference between Cell 7's `stop` set and Cell 25's `STOP` set when tokenizing `faq_snippets.csv`:
- Cell 7 `stop = {"a", "an", "the", "on", "in", "of", "is", "are", "to"}`
- Cell 25 `STOP = {"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}`

- [ ] **A.** `"are"` is removed in Cell 7 (`stop`), whereas `"are"` is kept in Cell 25 (`STOP`), causing `"are"` from FAQ 8 (`"My notes are not syncing..."`) to enter Cell 25's vocabulary
- [ ] **B.** `"i"` and `"my"` are kept in Cell 7 (`stop`), whereas both are removed in Cell 25 (`STOP`)
- [ ] **C.** Question words `"how"`, `"what"`, `"where"` and auxiliaries `"do"`, `"does"`, `"can"` are removed in Cell 25 (`STOP`) but kept in Cell 7 (`stop`)
- [ ] **D.** Cell 25's `STOP` set produces a larger vocabulary (more than 58 words) on `faq_snippets.csv`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `"are"` is in `stop` (9 words) but absent from `STOP` (16 words), so `"are"` appears in Cell 25's vocabulary from FAQ 8.
- **Option B (Correct):** Filtering `"i"` and `"my"` in Cell 25 removes the spurious pronoun overlap seen in Cell 20.
- **Option C (Correct):** Removing `"how"`, `"what"`, `"where"`, `"do"`, `"does"`, `"can"` focuses Cell 25's keyword search on content words.
- **Option D (Incorrect):** Cell 25 removes 8 words (`can`, `do`, `does`, `how`, `i`, `my`, `what`, `where`) and adds back 1 (`are`), shrinking the vocabulary from `58` down to `51`.

</details>

---

### 92. Question

Look at Cell 25's `keyword_search` call:
`print(keyword_search("I want to get a refund of my subscription"))`
Using the exact Cell 25 code (`top_k=3`, `STOP` set, `faq_snippets.csv`), what is the similarity score of the 2nd-ranked FAQ in the returned list?

- [ ] **A.** `0.0`
- [ ] **B.** `0.4082`
- [ ] **C.** `0.7559`
- [ ] **D.** `0.3203`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** The query tokens after `STOP` are `['want', 'get', 'refund', 'subscription']`. Only FAQ 3 contains `"subscription"` (score `1 / (√4 × √6) = 1 / √24 ≈ 0.4082`); all other 9 FAQs share zero tokens and score `0.0`. Thus the 2nd-ranked item in `top_k=3` has score `0.0`.
- **Option B (Incorrect):** `0.4082` is the 1st-ranked score (FAQ 3).
- **Option C (Incorrect):** `0.7559` is the top score for the second query (`"download my notes as PDF"`).
- **Option D (Incorrect):** `0.3203` is the Cell 20 score for FAQ 1 vs. FAQ 2.

</details>

---

### 93. Question

What would happen in Cell 23 of `Text Embeddings & Semantic Search.ipynb` if you tried to compute `cosine_similarity(faq_embeddings[0], fvecs[1])`?

- [ ] **A.** NumPy raises a `ValueError` because `faq_embeddings[0]` has shape `(384,)` and `fvecs[1]` has shape `(58,)`, so `np.dot` cannot align their dimensions
- [ ] **B.** It returns `0.50` by taking the average of both vectors
- [ ] **C.** It truncates `faq_embeddings[0]` to 58 elements automatically
- [ ] **D.** It pads `fvecs[1]` with 326 zeros and returns a valid semantic score

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `faq_embeddings[0]` is a 384D dense vector and `fvecs[1]` is a 58D count vector; `np.dot` raises `ValueError: shapes (384,) and (58,) not aligned`.
- **Option B (Incorrect):** `np.dot` requires matching shapes and never averages mismatched vectors.
- **Option C (Incorrect):** NumPy never silently truncates arrays in `np.dot`.
- **Option D (Incorrect):** Padding a keyword vector with zeros would neither happen automatically nor produce a meaningful semantic comparison.

</details>

---

### 94. Question

In Cell 2 of `Text Embeddings & Semantic Search.ipynb`, `model.encode(sentences)` is called on a 2-element list, and in Cell 21 `model.encode(list(faqs.values()))` is called on a 10-element dictionary values view. Why does Cell 21 wrap `faqs.values()` in `list(...)`?

- [ ] **A.** `faqs.values()` returns a `dict_values` view object rather than a sequence/list, and `SentenceTransformer.encode` expects a string or list/sequence of strings
- [ ] **B.** `list(...)` automatically removes all stop words from `faqs`
- [ ] **C.** `faqs.values()` returns integer IDs `1..10` instead of FAQ strings
- [ ] **D.** Without `list(...)`, `all-MiniLM-L6-v2` outputs 768 dimensions instead of 384

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `faqs.values()` is a `dict_values` view (not indexable like a `list`), so converting to `list(faqs.values())` supplies a standard Python list of 10 strings to `model.encode(...)`.
- **Option B (Incorrect):** `list(...)` performs type conversion only, not stop-word removal.
- **Option C (Incorrect):** `faqs.keys()` holds IDs `1..10`; `faqs.values()` holds the FAQ text strings.
- **Option D (Incorrect):** Model output dimension is always 384 for `all-MiniLM-L6-v2`.

</details>

---

### 95. Question

Examine the two cells from `Text Embeddings & Semantic Search.ipynb`:
Cell 4:
`sim_password_pair = cosine_similarity(faq_embeddings[0], faq_embeddings[1])` -> `0.7119190096855164`
Cell 23:
`pair1 = cosine_similarity(faq_embeddings[0], faq_embeddings[1])` -> `0.7119190096855164`
Why does `faq_embeddings[0]` represent FAQ id `1` instead of FAQ id `0`?

- [ ] **A.** `faq_snippets.csv` numbers `id` starting from `1`, while NumPy array `faq_embeddings` uses 0-based indexing (`0` through `9`)
- [ ] **B.** Python dictionaries are 1-indexed by position
- [ ] **C.** Cell 21 skipped FAQ id `0` because it was a stop word
- [ ] **D.** `model.encode` prepends a zero vector at index `0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In `faq_snippets.csv`, `id` runs `1..10` (`faqs[1]` is the password question), whereas `faq_embeddings` is a `(10, 384)` NumPy array indexed `0..9`, so `faq_embeddings[0]` corresponds to `faqs[1]`.
- **Option B (Incorrect):** Dictionaries map explicit keys (`1..10`), while sequences/arrays are 0-indexed.
- **Option C (Incorrect):** There is no FAQ id `0` in `faq_snippets.csv`.
- **Option D (Incorrect):** `model.encode` returns exactly one row per input string (10 rows total).

</details>

---

### 96. Question

Select every true statement about `docs` and `vecs` in Cells 9–18 of `Text Embeddings & Semantic Search.ipynb`.

- [ ] **A.** `vecs["d1"]` and `vecs["d2"]` each have 3 non-zero entries of `1.0` and an L2 norm of `√3 ≈ 1.7321`
- [ ] **B.** `vecs["d3"]` has 4 non-zero entries of `1.0` (`crashed`, `market`, `stock`, `today`) and an L2 norm of `2.0`
- [ ] **C.** All three pairs `(d1, d2)`, `(d1, d3)`, and `(d2, d3)` have keyword cosine similarity `0.0`
- [ ] **D.** `vecs["d1"]` has length `3` because `d1` only has 3 content words

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `d1` (`cat`, `mat`, `sat`) and `d2` (`feline`, `rested`, `rug`) each have three `1.0` entries, so `||v|| = √(1² + 1² + 1²) = √3`.
- **Option B (Correct):** `d3` has four `1.0` entries, so `||d3|| = √(1² + 1² + 1² + 1²) = √4 = 2.0`.
- **Option C (Correct):** All three documents have completely disjoint non-stopword vocabularies, so every pairwise dot product and cosine similarity is `0.0`.
- **Option D (Incorrect):** Every vectorized document has length `10` (equal to `len(vocab)`), padded with `0.0` for absent words.

</details>

---

### 97. Question

Suppose you stack `vecs["d1"]`, `vecs["d2"]`, and `vecs["d3"]` vertically into a document-term matrix `M = np.vstack([vecs["d1"], vecs["d2"], vecs["d3"]])`. What is `M.shape` and what is `M.sum()`?

- [ ] **A.** `M.shape` is `(3, 10)` and `M.sum()` is `10.0`
- [ ] **B.** `M.shape` is `(10, 3)` and `M.sum()` is `3.0`
- [ ] **C.** `M.shape` is `(3, 384)` and `M.sum()` is `16.0`
- [ ] **D.** `M.shape` is `(3, 10)` and `M.sum()` is `30.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** There are 3 documents (rows) and 10 vocabulary words (columns), so `M.shape == (3, 10)`. The total number of non-stopword tokens across `d1` (3), `d2` (3), and `d3` (4) is `3 + 3 + 4 = 10.0`.
- **Option B (Incorrect):** Rows are documents (`3`) and columns are vocabulary terms (`10`), not `(10, 3)`.
- **Option C (Incorrect):** `vecs` are 10D count vectors, not 384D embeddings.
- **Option D (Incorrect):** `30` is the total number of cells (`3 × 10`), whereas 20 of those cells are `0.0`.

</details>

---

### 98. Question

Look at Cell 20 of `Text Embeddings & Semantic Search.ipynb`:
```python
pairs = [(1, 2), (3, 4), (5, 6),(7,8),(9,10)]
for a, b in pairs:
    print(f"Keyword similarity ({a} vs {b}):", round(cosine_similarity(fvecs[a], fvecs[b]), 4))
```
Which pair of FAQs produces a keyword similarity of `0.0` in this output, and why?

- [ ] **A.** Pair `(3, 4)` (`"What is the monthly subscription price for the Pro plan"` vs. `"How much does the premium tier cost per month"`), because they share zero identical tokens after stop-word removal
- [ ] **B.** Pair `(1, 2)`, because `"password"` and `"credentials"` do not match
- [ ] **C.** Pair `(5, 6)`, because `"export"` and `"download"` do not match
- [ ] **D.** Pair `(9, 10)`, because `"account"` and `"email"` do not match

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 20 outputs `Keyword similarity (3 vs 4): 0.0` because every non-stopword differs (`monthly` vs `month`, `price` vs `cost`, `pro` vs `premium`, `plan` vs `tier`).
- **Option B (Incorrect):** Pair `(1, 2)` scores `0.3203` due to shared `"i"` and `"my"`.
- **Option C (Incorrect):** Pair `(5, 6)` scores `0.4009` due to shared `"my"`, `"notes"`, and `"pdf"`.
- **Option D (Incorrect):** Pair `(9, 10)` scores `0.2673` due to shared `"i"` and `"my"`.

</details>

---

### 99. Question

If `pairs` in Cell 20 were modified to `pairs = [(1, 9)]` (comparing FAQ 1 `"How do I reset my password if I forgot it"` and FAQ 9 `"How do I delete my account permanently"` using Cell 7's `stop` set), which tokens are shared between FAQ 1 and FAQ 9?

- [ ] **A.** `"how"`, `"do"`, `"i"`, and `"my"`
- [ ] **B.** Only `"password"` and `"account"`
- [ ] **C.** Only `"reset"` and `"delete"`
- [ ] **D.** None; they share zero tokens

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Under Cell 7's 9-word `stop` set, FAQ 1 is `['how', 'do', 'i', 'reset', 'my', 'password', 'if', 'i', 'forgot', 'it']` and FAQ 9 is `['how', 'do', 'i', 'delete', 'my', 'account', 'permanently']`. Both share `'how'`, `'do'`, `'i'`, and `'my'`!
- **Option B (Incorrect):** `"password"` is only in FAQ 1 and `"account"` is only in FAQ 9.
- **Option C (Incorrect):** `"reset"` is only in FAQ 1 and `"delete"` is only in FAQ 9.
- **Option D (Incorrect):** Cell 7's `stop` set does not filter `"how"`, `"do"`, `"i"`, or `"my"`.

</details>

---

### 100. Question

Select every true statement about `model = SentenceTransformer("all-MiniLM-L6-v2")` when executed for the first time in a clean environment (as seen in Cell 2's outputs).

- [ ] **A.** It downloads model artifacts including `config.json`, `model.safetensors` (~90.9 MB), `vocab.txt` (~232 KB), and `tokenizer.json` from the Hugging Face Hub
- [ ] **B.** It loads 103 weight tensors (`Loading weights: 100%|...| 103/103`) into memory
- [ ] **C.** If `HF_TOKEN` is not set, `huggingface_hub` logs a warning about unauthenticated requests, though the public model still downloads and runs successfully
- [ ] **D.** It refuses to encode sentences unless an OpenAI API key is set in the environment

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Cell 2's output explicitly lists `config.json`, `model.safetensors` (90.9 MB), `vocab.txt` (232k), and `tokenizer.json` (466k).
- **Option B (Correct):** Cell 2's output displays `Loading weights: ... 103`.
- **Option C (Correct):** Cell 2 prints the `HF_TOKEN` warning for unauthenticated requests yet proceeds to encode and print `(2, 384)`.
- **Option D (Incorrect):** `all-MiniLM-L6-v2` is open-weight and requires no OpenAI API key.

</details>

### 101. Question

Given two vectors `A = [3, 4]` and `B = [4, -3]`, what is their dot product `A · B`, and what does their cosine similarity equal?

- [ ] **A.** Dot product is `0`, and cosine similarity is `0.0` (perpendicular vectors)
- [ ] **B.** Dot product is `25`, and cosine similarity is `1.0`
- [ ] **C.** Dot product is `-25`, and cosine similarity is `-1.0`
- [ ] **D.** Dot product is `12`, and cosine similarity is `0.48`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `A · B = (3 × 4) + (4 × -3) = 12 - 12 = 0`. Since `||A|| = 5` and `||B|| = 5`, `cos(θ) = 0 / (5 × 5) = 0.0`, meaning the vectors are perpendicular (90° apart).
- **Option B (Incorrect):** `25` is `||A|| × ||B||`, not `A · B`.
- **Option C (Incorrect):** `3 × 4 + 4 × (-3)` cancels to `0`, not `-25`.
- **Option D (Incorrect):** `12` ignores the second coordinate product `4 × (-3) = -12`.

</details>

---

### 102. Question

Calculate the cosine similarity between `A = [1, 2, 2]` and `B = [2, 1, 2]`. (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.89`

#### Explanations:
- **Step 1:** Dot product: `A · B = (1 × 2) + (2 × 1) + (2 × 2) = 2 + 2 + 4 = 8`.
- **Step 2:** L2 norms: `||A|| = √(1² + 2² + 2²) = √9 = 3`, and `||B|| = √(2² + 1² + 2²) = √9 = 3`.
- **Step 3:** Cosine similarity: `8 / (3 × 3) = 8 / 9 ≈ 0.8889`, which rounds to `0.89`.

</details>

---

### 103. Question

A RAG pipeline encodes `5,000` document chunks using `SentenceTransformer("all-MiniLM-L6-v2")`, storing the resulting `(5000, 384)` matrix in `float32` precision (`4 bytes` per number). How many bytes of memory does this embedding matrix occupy? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `7680000`

#### Explanations:
- **Step 1:** Total scalar values = `5,000 × 384 = 1,920,000` floats.
- **Step 2:** Multiply by `4 bytes` per `float32`: `1,920,000 × 4 = 7,680,000` bytes (7.68 MB).

</details>

---

### 104. Question

Consider FAQ 8 from `faq_snippets.csv`: `"My notes are not syncing between my laptop and my phone"`. Using Cell 7's `stop = {"a", "an", "the", "on", "in", "of", "is", "are", "to"}` and `vectorize2`, what is the exact Euclidean (L2) norm `||fvecs[8]||`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `4`

#### Explanations:
- **Step 1:** Tokenizing FAQ 8 removes `"are"`, leaving 10 tokens: `['my', 'notes', 'not', 'syncing', 'between', 'my', 'laptop', 'and', 'my', 'phone']`.
- **Step 2:** `"my"` has count `3`, and each of the other 7 distinct tokens (`notes`, `not`, `syncing`, `between`, `laptop`, `and`, `phone`) has count `1`.
- **Step 3:** Squared norm = `3² + 7 × 1² = 9 + 7 = 16`, so `||fvecs[8]|| = √16 = 4`.

</details>

---

### 105. Question

Select every true statement about unit-normalized vectors `u` and `v` where `||u|| = 1` and `||v|| = 1`.

- [ ] **A.** Their cosine similarity simplifies to their dot product `u · v`
- [ ] **B.** Their cosine distance `1 - cos(θ)` equals `1 - (u · v)`
- [ ] **C.** For `u = [0.6, 0.8]` and `v = [0.8, 0.6]`, `||u|| = 1`, `||v|| = 1`, and `cos(θ) = 0.96`
- [ ] **D.** Normalizing a non-zero vector to unit length flips the sign of its cosine similarity with every other vector

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** When `||u|| = ||v|| = 1`, `(u · v) / (||u|| × ||v||) = (u · v) / 1 = u · v`.
- **Option B (Correct):** Substituting `cos(θ) = u · v` into `1 - cos(θ)` gives `1 - (u · v)`.
- **Option C (Correct):** `√(0.6² + 0.8²) = √(0.36 + 0.64) = 1.0`, and `0.6×0.8 + 0.8×0.6 = 0.48 + 0.48 = 0.96`.
- **Option D (Incorrect):** Dividing a vector by its positive L2 norm preserves its exact direction and therefore preserves the sign and value of cosine similarity.

</details>

---

### 106. Question

In 2D word-embedding arithmetic from the notes (`king = queen + man − woman`), suppose `queen = [0.6, 0.9]`, `man = [0.8, 0.1]`, and `woman = [0.8, 0.8]`. What vector is computed for `king`?

- [ ] **A.** `[0.6, 0.2]`
- [ ] **B.** `[0.6, 1.6]`
- [ ] **C.** `[2.2, 1.8]`
- [ ] **D.** `[0.4, 0.2]`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Component-wise: `[0.6 + 0.8 - 0.8, 0.9 + 0.1 - 0.8] = [0.6, 0.2]`.
- **Option B (Incorrect):** `[0.6, 1.6]` results from adding `woman`'s y-coordinate (`0.9 + 0.1 + 0.6` or mis-adding) instead of subtracting `0.8`.
- **Option C (Incorrect):** `[2.2, 1.8]` sums all three vectors instead of subtracting `woman`.
- **Option D (Incorrect):** `0.6 + 0.8 - 0.8` equals `0.6`, not `0.4`.

</details>

---

### 107. Question

What is the Euclidean distance `||A - B||₂` between `A = [1, 4, 2]` and `B = [4, 0, 2]`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `5`

#### Explanations:
- **Step 1:** Compute difference vector: `A - B = [1 - 4, 4 - 0, 2 - 2] = [-3, 4, 0]`.
- **Step 2:** Compute L2 norm: `√((-3)² + 4² + 0²) = √(9 + 16 + 0) = √25 = 5`.

</details>

---

### 108. Question

Select every correct statement comparing FAQ 1 (`"How do I reset my password if I forgot it"`) vs. FAQ 9 (`"How do I delete my account permanently"`) when vectorized with Cell 7's 9-word `stop` set.

- [ ] **A.** They share the four tokens `"how"`, `"do"`, `"i"`, and `"my"`
- [ ] **B.** Their dot product is `5.0` because `"i"` appears twice in FAQ 1 and once in FAQ 9 (`2 × 1 = 2`), plus `1` each for `"how"`, `"do"`, and `"my"`
- [ ] **C.** Their keyword cosine similarity is `5 / √84 ≈ 0.5455`, illustrating how omitting common pronouns and question words from `stop` inflates similarity between unrelated questions
- [ ] **D.** Their keyword cosine similarity is `0.0` because `"password"` and `"account"` differ

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Under Cell 7's `stop`, none of `"how"`, `"do"`, `"i"`, or `"my"` are filtered out, and all four appear in both FAQs.
- **Option B (Correct):** `fvecs[1]` has `i=2, how=1, do=1, my=1`, and `fvecs[9]` has `i=1, how=1, do=1, my=1`, yielding `2×1 + 1 + 1 + 1 = 5.0`.
- **Option C (Correct):** `||fvecs[1]|| = √12` and `||fvecs[9]|| = √7`, so `5 / (√12 × √7) = 5 / √84 ≈ 0.5455`—even higher than Pair 1 (`0.3203`).
- **Option D (Incorrect):** Shared non-topical tokens yield a high `0.5455`, not `0.0`.

</details>

---

### 109. Question

Suppose a document retrieval system splits 12 large manuals into 10 chunks each and encodes all chunks with `all-MiniLM-L6-v2` into `chunk_embeddings`. What is `chunk_embeddings.shape`, and how many total floating-point values does it hold?

- [ ] **A.** Shape `(120, 384)` holding `46,080` floats
- [ ] **B.** Shape `(12, 384)` holding `4,608` floats
- [ ] **C.** Shape `(10, 384)` holding `3,840` floats
- [ ] **D.** Shape `(120, 10)` holding `1,200` floats

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `12 × 10 = 120` chunks, each embedded as a 384D vector, giving shape `(120, 384)` and `120 × 384 = 46,080` floats.
- **Option B (Incorrect):** `(12, 384)` would only encode 1 chunk per manual rather than 10 chunks per manual.
- **Option C (Incorrect):** `(10, 384)` only accounts for a single manual's 10 chunks.
- **Option D (Incorrect):** The embedding dimension of `all-MiniLM-L6-v2` is `384`, not `10`.

</details>

---

### 110. Question

In a Naive Bayes spam filter, `P(Spam) = 0.25`, `P("lottery" | Spam) = 0.40`, and `P("lottery") = 0.125`. Compute `P(Spam | "lottery")`. (Enter a decimal rounded to 2 decimal places)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `0.80`

#### Explanations:
- **Step 1:** Apply Bayes' theorem: `P(Spam | "lottery") = [P("lottery" | Spam) × P(Spam)] / P("lottery")`.
- **Step 2:** Substitute values: `(0.40 × 0.25) / 0.125 = 0.10 / 0.125 = 0.80`.

</details>

---

### 111. Question

Select every true statement about the relationship between cosine similarity and cosine distance (`1 - cos(θ)`).

- [ ] **A.** Identical-direction vectors have cosine similarity `1.0` and cosine distance `0.0`
- [ ] **B.** Perpendicular vectors have cosine similarity `0.0` and cosine distance `1.0`
- [ ] **C.** Opposite-direction vectors have cosine similarity `-1.0` and cosine distance `2.0`
- [ ] **D.** Cosine distance is always negative whenever cosine similarity is positive

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `1 - 1.0 = 0.0`.
- **Option B (Correct):** `1 - 0.0 = 1.0`.
- **Option C (Correct):** `1 - (-1.0) = 2.0`.
- **Option D (Incorrect):** Since `cos(θ) ≤ 1`, `1 - cos(θ) ≥ 0`, so cosine distance is never negative.

</details>

---

### 112. Question

A corpus of 40 support documents has a non-stopword vocabulary of `600` unique words. If you build a document-term matrix using `vectorize` (1 row per document, 1 column per vocabulary word), what is the matrix shape and how many total entries does it have?

- [ ] **A.** Shape `(40, 600)` with `24,000` entries
- [ ] **B.** Shape `(600, 40)` with `24,000` entries
- [ ] **C.** Shape `(40, 384)` with `15,360` entries
- [ ] **D.** Shape `(600, 384)` with `230,400` entries

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** In a document-term matrix, rows represent documents (`40`) and columns represent vocabulary words (`600`), giving `(40, 600)` and `40 × 600 = 24,000` cells.
- **Option B (Incorrect):** `(600, 40)` is the transposed term-document matrix, not the document-term matrix defined in the notes.
- **Option C (Incorrect):** `384` is `all-MiniLM-L6-v2` dense embedding dimension, not vocabulary size.
- **Option D (Incorrect):** Neither axis matches a 40-document × 600-term matrix.

</details>

---

### 113. Question

Suppose a query vector `q` has cosine similarities with five chunks `[C1, C2, C3, C4, C5]` equal to `[0.42, 0.89, 0.15, 0.77, 0.64]`. If a RAG system retrieves `top_k = 3` chunks with a minimum similarity threshold of `0.70`, which chunks are passed to the LLM context window?

- [ ] **A.** `[C2, C4]` (only two chunks meet the `≥ 0.70` threshold)
- [ ] **B.** `[C2, C4, C5]` (ignoring the `0.70` threshold)
- [ ] **C.** `[C3, C1, C5]` (lowest similarity scores first)
- [ ] **D.** `[C1, C2, C3]` (first three in document order)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Sorting descending gives `C2 (0.89)`, `C4 (0.77)`, `C5 (0.64)`, `C1 (0.42)`, `C3 (0.15)`. Applying the `≥ 0.70` threshold filters out `C5 (0.64)`, leaving `[C2, C4]`.
- **Option B (Incorrect):** `C5` scores `0.64 < 0.70`.
- **Option C (Incorrect):** Retrieval selects highest-scoring chunks, not lowest.
- **Option D (Incorrect):** Document order does not reflect query relevance.

</details>

---

### 114. Question

Select every true statement about comparing two sentences with `vecs` (keyword count vectors) when both sentences contain ONLY stop words from `stop`.

- [ ] **A.** Both `vectorize(s1)` and `vectorize(s2)` return all-zero vectors of length `len(vocab)`
- [ ] **B.** Both vectors have L2 norm equal to `0.0`
- [ ] **C.** Cell 17's guarded `cosine_similarity` returns `0.0` instead of dividing by zero
- [ ] **D.** Cell 4's unguarded `cosine_similarity` returns `1.0` because two all-zero vectors are identical

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** `tokenize` returns `[]` for both, so `[toks.count(w) for w in vocab]` produces all `0.0`s.
- **Option B (Correct):** The L2 norm of an all-zero vector is `0.0`.
- **Option C (Correct):** Cell 17's `if np.linalg.norm(u) == 0 or np.linalg.norm(v) == 0: return 0.0` handles this cleanly.
- **Option D (Incorrect):** Cell 4 divides `0.0 / (0.0 * 0.0)`, which produces `nan`, not `1.0`.

</details>

---

### 115. Question

Suppose a keyword vector `u = [1, 0, 2, 0, 1]` and a scaled vector `v = [3, 0, 6, 0, 3]` are compared. What is `cosine_similarity(u, v)`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `1`

#### Explanations:
- **Step 1:** Notice `v = 3 × u`, so `u` and `v` point in the exact same direction (`θ = 0°`).
- **Step 2:** Verify algebraically: `u · v = 1×3 + 2×6 + 1×3 = 18`, `||u|| = √(1 + 4 + 1) = √6`, `||v|| = √(9 + 36 + 9) = √54 = 3√6`.
- **Step 3:** `cos(θ) = 18 / (√6 × 3√6) = 18 / 18 = 1`.

</details>

---

### 116. Question

An engineering team stores `20,000` chunk embeddings from `all-MiniLM-L6-v2` in `float32` (`4 bytes` per element) and builds an additional `51`-word keyword count-vector matrix in `float64` (`8 bytes` per element) for hybrid search. What is the combined memory size of both matrices in bytes?

- [ ] **A.** `38,880,000` bytes
- [ ] **B.** `30,720,000` bytes
- [ ] **C.** `8,160,000` bytes
- [ ] **D.** `76,800,000` bytes

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Dense embeddings: `20,000 × 384 × 4 = 30,720,000` bytes. Keyword count matrix: `20,000 × 51 × 8 = 8,160,000` bytes. Total = `30,720,000 + 8,160,000 = 38,880,000` bytes.
- **Option B (Incorrect):** `30,720,000` bytes accounts only for the dense embeddings.
- **Option C (Incorrect):** `8,160,000` bytes accounts only for the keyword matrix.
- **Option D (Incorrect):** `76,800,000` would double the dense matrix to `float64` and ignore the keyword matrix.

</details>

---

### 117. Question

Select every true statement about `model.encode(sentences)` vs. `vectorize(sentence)` when scaling from 10 FAQs to 10,000 FAQs.

- [ ] **A.** `all-MiniLM-L6-v2` keeps a fixed vector width of `384` columns regardless of whether there are 10 or 10,000 FAQs
- [ ] **B.** `vectorize(sentence)` increases its vector width (`len(vocab)`) as more unique non-stopword tokens appear across the 10,000 FAQs
- [ ] **C.** `all-MiniLM-L6-v2` captures paraphrases (`"price"` vs. `"cost"`) without expanding dimensionality
- [ ] **D.** `vectorize(sentence)` shrinks from 58 columns down to 10 columns as the corpus grows to 10,000 FAQs

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dense embedding size (`384`) is fixed by `all-MiniLM-L6-v2`'s architecture.
- **Option B (Correct):** `vocab` is the sorted union of unique tokens in the corpus, so it grows with new vocabulary words.
- **Option C (Correct):** Semantic meaning is distributed across the fixed 384 coordinates.
- **Option D (Incorrect):** A larger corpus introduces more unique words, so `len(vocab)` grows rather than shrinks.

</details>

---

### 118. Question

Look at the two sentences from `faq_snippets.csv` and their notebook outputs:
- FAQ 1: `"How do I reset my password if I forgot it"`
- FAQ 2: `"I cannot remember my login credentials and need to recover my account"`
- FAQ 3: `"What is the monthly subscription price for the Pro plan"`
- FAQ 4: `"How much does the premium tier cost per month"`
Which cross-pair semantic cosine similarity is closer to `0.0`: `cosine_similarity(faq_embeddings[0], faq_embeddings[3])` or `cosine_similarity(faq_embeddings[1], faq_embeddings[2])`?

- [ ] **A.** `cosine_similarity(faq_embeddings[0], faq_embeddings[3])` (`0.0333`), which is lower than `cosine_similarity(faq_embeddings[1], faq_embeddings[2])` (`0.1417`)
- [ ] **B.** `cosine_similarity(faq_embeddings[1], faq_embeddings[2])` (`0.0333`), which is lower than `cosine_similarity(faq_embeddings[0], faq_embeddings[3])` (`0.1417`)
- [ ] **C.** Both equal `0.0000` exactly
- [ ] **D.** Both equal `0.7119`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** Cell 5 explicitly prints `0.03330773115158081` for `faq_embeddings[0]` vs `faq_embeddings[3]` (FAQ 1 vs FAQ 4) and `0.1417011171579361` for `faq_embeddings[1]` vs `faq_embeddings[2]` (FAQ 2 vs FAQ 3).
- **Option B (Incorrect):** This swaps the two Cell 5 output values.
- **Option C (Incorrect):** Dense embeddings rarely yield exact `0.0` for unrelated sentences; both are small positive floats near zero.
- **Option D (Incorrect):** `0.7119` is the related Pair 1 (`faq_embeddings[0]` vs `faq_embeddings[1]`).

</details>

---

### 119. Question

Given vector `u = [2, -1, 2]`, what is its L2 norm `||u||`? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `3`

#### Explanations:
- **Step 1:** Square each component: `2² + (-1)² + 2² = 4 + 1 + 4 = 9`.
- **Step 2:** Take the square root: `||u|| = √9 = 3`.

</details>

---

### 120. Question

Select every true statement when you normalize `u = [2, -1, 2]` into its unit vector `û = u / ||u||`.

- [ ] **A.** `û = [2/3, -1/3, 2/3]`
- [ ] **B.** `||û|| = 1.0`
- [ ] **C.** `cosine_similarity(u, û) = 1.0`
- [ ] **D.** `u · û = 9.0`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** Dividing each coordinate by `||u|| = 3` gives `[2/3, -1/3, 2/3]`.
- **Option B (Correct):** `√((2/3)² + (-1/3)² + (2/3)²) = √(9/9) = 1.0`.
- **Option C (Correct):** `û` points in the exact same direction as `u`, so cosine similarity is `1.0`.
- **Option D (Incorrect):** `u · û = (2×2 + (-1)×(-1) + 2×2) / 3 = 9 / 3 = 3.0` (`||u||`), not `9.0`.

</details>

---

### 121. Question

A RAG system evaluates a user query `"syncing my notes on phone"` against the 10 FAQs in `faq_snippets.csv` using Cell 25's `STOP` list (`{"a", "the", "on", "in", "s", "of", "is", "to", "my", "i", "do", "does", "can", "how", "what", "where"}`). Which FAQ gets the highest keyword cosine similarity, and why?

- [ ] **A.** FAQ `8` (`"My notes are not syncing between my laptop and my phone"`), because it matches all 3 non-stopword query tokens (`"syncing"`, `"notes"`, `"phone"`)
- [ ] **B.** FAQ `7` (`"Does the app work on both Android and iPhone"`), because `"phone"` matches `"iPhone"` in `re.findall(r"[a-z]+", ...)`
- [ ] **C.** FAQ `5` (`"Can I export my notes to PDF format"`), because `"export"` equals `"syncing"`
- [ ] **D.** FAQ `1` (`"How do I reset my password if I forgot it"`), because `"on"` is in `STOP`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** After `STOP` removes `"my"` and `"on"`, the query tokens are `['syncing', 'notes', 'phone']`, all three of which appear in FAQ 8 (`['notes', 'are', 'not', 'syncing', 'between', 'laptop', 'and', 'phone']`), giving `cos = 3 / (√3 × √8) ≈ 0.6124`.
- **Option B (Incorrect):** `"iPhone"` lowercases to `"iphone"`, which is a different token from `"phone"`, so FAQ 7 has `0.0` keyword overlap.
- **Option C (Incorrect):** FAQ 5 only matches `"notes"` (1 token), scoring lower than FAQ 8 (3 tokens).
- **Option D (Incorrect):** FAQ 1 shares zero tokens with `['syncing', 'notes', 'phone']`.

</details>

---

### 122. Question

Select every correct statement synthesizing keyword vs. semantic vs. hybrid retrieval in LLM applications from the lesson.

- [ ] **A.** Grounding uses retrieval to inject relevant chunks into the LLM context window without retraining model weights
- [ ] **B.** Keyword count vectors fail on synonyms (`"cat"` vs `"feline"`, `"price"` vs `"cost"`), whereas dense embeddings from `all-MiniLM-L6-v2` capture meaning in 384D space
- [ ] **C.** Exact identifier queries (like order IDs or SKUs) remain a strong use case for keyword search
- [ ] **D.** Combining keyword and semantic retrieval into a hybrid pipeline addresses the blind spots of using either method alone

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C, D**

#### Explanations:
- **Option A (Correct):** Grounding supplies external context at inference time, not training.
- **Option B (Correct):** Demonstrated throughout the notes and notebook (`0.0` keyword vs `0.5751` semantic on FAQ Pair 2).
- **Option C (Correct):** Exact string matching is faster and more reliable for IDs/SKUs.
- **Option D (Correct):** Both the notes and `video_summary.md` conclude with hybrid retrieval as the practical production pattern.

</details>

---

### 123. Question

Suppose two unit vectors `A` and `B` have `cosine_similarity(A, B) = 0.5`. What is the angle `θ` between them in degrees?

- [ ] **A.** `60°`
- [ ] **B.** `30°`
- [ ] **C.** `45°`
- [ ] **D.** `90°`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A**

#### Explanations:
- **Option A (Correct):** `cos(60°) = 0.5`, so the angle between `A` and `B` is `60°`.
- **Option B (Incorrect):** `cos(30°) = √3 / 2 ≈ 0.866`.
- **Option C (Incorrect):** `cos(45°) = √2 / 2 ≈ 0.707`.
- **Option D (Incorrect):** `cos(90°) = 0.0`.

</details>

---

### 124. Question

Select every correct statement about `faq_embeddings` and `fvecs` when comparing the full 10-row `faq_snippets.csv` dataset in `Text Embeddings & Semantic Search.ipynb`.

- [ ] **A.** `faq_embeddings` has shape `(10, 384)` while stacking `fvecs` produces shape `(10, 58)`
- [ ] **B.** Every non-zero pair in `fvecs` has non-negative cosine similarity in `[0, 1]`, whereas `faq_embeddings` can yield cosine similarities anywhere in `[-1, 1]`
- [ ] **C.** Across all 5 FAQ pairs in the notebook, semantic cosine similarity is strictly higher than keyword cosine similarity for Pairs 1, 2, 3, and 4, and lower only for unrelated Pair 5
- [ ] **D.** `fvecs` captures `"Pro plan"` and `"premium tier"` with similarity `0.5751`

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** **A, B, C**

#### Explanations:
- **Option A (Correct):** 10 FAQs encoded by `all-MiniLM-L6-v2` give `(10, 384)`, and 10 FAQs vectorized over `vocab2` (58 words) give `(10, 58)`.
- **Option B (Correct):** Count vectors have entries ≥ 0 so cosine ≥ 0; dense embeddings have signed floats so cosine ∈ `[-1, 1]`.
- **Option C (Correct):** Checking exact notebook outputs: Pair 1 (0.7119 > 0.3203), Pair 2 (0.5751 > 0.0), Pair 3 (0.8744 > 0.4009), Pair 4 (0.2905 > 0.0945), Pair 5 (0.1717 < 0.2673 due to `"i"`/`"my"`).
- **Option D (Incorrect):** `0.5751` is the semantic similarity from `faq_embeddings`; `fvecs` scores `0.0` on Pair 2.

</details>

---

### 125. Question

Suppose a system stores `1,000` chunk vectors of dimension `384` in `float32`. If you compute the cosine similarity of `1` incoming query vector against all `1,000` chunk vectors via dot products, how many scalar multiplications occur inside those `1,000` dot products? (Enter a whole number)

<details>
<summary><b>View Answer & Explanation</b></summary>

**Correct Answer:** `384000`

#### Explanations:
- **Step 1:** Each dot product between two 384-dimensional vectors multiplies `384` pairs of corresponding coordinates.
- **Step 2:** Across `1,000` chunks, the total scalar multiplications in the dot products equal `1,000 × 384 = 384,000`.

</details>
