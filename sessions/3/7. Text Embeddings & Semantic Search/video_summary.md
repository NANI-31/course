### Embeddings and Semantic Search in Large Language Models

## [](https://students.masaischool.com/lectures/169612?tab=summary#overview)Overview

This lecture covers the fundamental concepts of embeddings and their role in building intelligent retrieval systems for large language models (LLMs). The discussion focuses on how embeddings enable semantic search, which is essential for grounding LLMs with external knowledge and retrieving relevant information from multiple documents.

## [](https://students.masaischool.com/lectures/169612?tab=summary#key-topics)Key Topics

### [](https://students.masaischool.com/lectures/169612?tab=summary#1-introduction-to-superintelligence-and-llm-grounding)1. **Introduction to Superintelligence and LLM Grounding**

- Superintelligence refers to AI systems that match or exceed human-level intelligence
- Currently, we have not reached true superintelligence, but AI models are becoming increasingly capable
- **Grounding LLMs** involves connecting language models to external documents or knowledge bases to fetch accurate answers
- When dealing with multiple documents (e.g., 100 documents), the system must identify which documents are relevant to a given query

### [](https://students.masaischool.com/lectures/169612?tab=summary#2-information-retrieval-methods)2. **Information Retrieval Methods**

Information retrieval is the process of searching and fetching relevant information. There are two primary approaches:

- **Keyword-Based Search**: Matches exact keywords between query and documents
  - Simple and effective for specific searches (product IDs, order IDs, customer IDs)
  - Fails when synonyms or related terms are used
  - Example: "cat" and "feline" have the same meaning but different keywords

- **Semantic Search**: Focuses on meaning rather than exact word matches
  - Captures the intent and context of queries and documents
  - Works when documents discuss the same topic using different words
  - More robust for natural language understanding

### [](https://students.masaischool.com/lectures/169612?tab=summary#3-embeddings-fundamentals)3. **Embeddings Fundamentals**

An **embedding** is a vector representation of text that captures semantic meaning:

- **Definition**: A vector of numerical values (typically 300-384 dimensions) that represents the meaning of a word, sentence, or paragraph
- **Vector Space**: Each word or sentence is represented as a point in a multi-dimensional space
- **Mathematical Relationship**: In embedding space, semantically related words have mathematical relationships
  - Example: King - Queen + Man ≈ Woman (demonstrates how embeddings capture conceptual relationships)

### [](https://students.masaischool.com/lectures/169612?tab=summary#4-types-of-embeddings)4. **Types of Embeddings**

- **Word Embeddings**: Individual word representations
- **Sentence Embeddings**: Complete sentence representations
- **Paragraph Embeddings**: Larger text block representations

### [](https://students.masaischool.com/lectures/169612?tab=summary#5-cosine-similarity)5. **Cosine Similarity**

Cosine similarity measures how similar two vectors are:

- **Formula**: cos(θ) = (A · B) / (||A|| × ||B||)
  - A · B is the dot product of vectors A and B
  - ||A|| and ||B|| are the norms (magnitudes) of the vectors

- **Interpretation**:
  - Cosine similarity = 1: Vectors are identical (perfect similarity)
  - Cosine similarity = 0: Vectors are perpendicular (no relation)
  - Cosine similarity = -1: Vectors are opposite (dissimilar)

### [](https://students.masaischool.com/lectures/169612?tab=summary#6-sentence-transformers-library)6. **Sentence Transformers Library**

- **Model Used**: all-MiniLM-L6-v2 (384-dimensional embeddings)
- **Installation**: `pip install sentence-transformers`
- **Usage**: Convert sentences to embeddings using the sentence transformer model
- **Advantages**: Pre-trained model that captures semantic meaning without requiring API keys or external services

### [](https://students.masaischool.com/lectures/169612?tab=summary#7-embedding-models-and-vocabulary)7. **Embedding Models and Vocabulary**

- **Embedding Models**: Pre-trained neural networks that convert text into vectors
- **Vocabulary**: The complete list of words the model can process (e.g., 50,000 words in English)
- **Dimension Size**: Modern embedding models use 300-384 dimensions to capture complex relationships between words meaningfully
- **Different Models**: Various embedding models exist (Word2Vec, GloVe, etc.), each with different training approaches

### [](https://students.masaischool.com/lectures/169612?tab=summary#8-vectorization-and-document-term-matrix)8. **Vectorization and Document Term Matrix**

- **Tokenization**: Breaking text into individual words and removing stop words (a, the, and, or, etc.)
- **Stop Words**: Common words that don't contribute to meaning and can be filtered out
- **Document-Term Matrix**: A matrix where rows represent documents, columns represent vocabulary words, and cells contain word counts
  - Example: If "cat" appears twice in document 1, the value is 2; if it doesn't appear, the value is 0

### [](https://students.masaischool.com/lectures/169612?tab=summary#9-practical-comparison-keyword-vs-semantic-search)9. **Practical Comparison: Keyword vs. Semantic Search**

Examples demonstrate the difference:

| Query Pair                                                                           | Keyword Similarity    | Semantic Similarity      |
| ------------------------------------------------------------------------------------ | --------------------- | ------------------------ |
| "How do I reset my password?" vs. "I cannot remember my login credentials"           | 0 (no matching words) | 0.87 (high similarity)   |
| "What is the monthly subscription price?" vs. "How much does the premium tier cost?" | 0 (no matching words) | 0.75 (decent similarity) |
| "Does the app work on Android?" vs. "My notes are not syncing between devices"       | 0 (no relation)       | 0.17 (low similarity)    |

### [](https://students.masaischool.com/lectures/169612?tab=summary#10-document-chunking)10. **Document Chunking**

- **Purpose**: Break large documents into smaller chunks to improve retrieval accuracy
- **Process**:
  - Divide documents into manageable pieces (sentences, paragraphs, or fixed-length chunks)
  - Convert each chunk into an embedding vector
  - Compare query embedding with all chunk embeddings using cosine similarity
  - Retrieve chunks with highest similarity scores
- **Advantages**: Allows precise retrieval of relevant information instead of entire documents

### [](https://students.masaischool.com/lectures/169612?tab=summary#11-semantic-vs-keyword-retrieval-in-rag-systems)11. **Semantic vs. Keyword Retrieval in RAG Systems**

- **Semantic Retrieval**: Uses embedding models to find semantically similar chunks
- **Keyword Retrieval**: Searches for exact keyword matches within documents
- **Hybrid Approach**: Combining both methods often provides better results than using either alone
  - Keyword search excels at specific lookups (IDs, exact phrases)
  - Semantic search excels at understanding intent and meaning

### [](https://students.masaischool.com/lectures/169612?tab=summary#12-vector-database-concept)12. **Vector Database Concept**

- Store embeddings of all document chunks in a vector database
- When a query arrives, convert it to an embedding
- Calculate cosine similarity between query embedding and all stored chunk embeddings
- Return chunks with highest similarity scores as relevant context
- This context is then provided to the LLM to generate an informed answer

### [](https://students.masaischool.com/lectures/169612?tab=summary#13-important-distinctions)13. **Important Distinctions**

- **Training vs. Inference**: The embedding model learns patterns during training. When using pre-trained embeddings, the model is not learning new information—it is only applying learned patterns
- **Few-Shot Learning vs. Few-Shot Prompting**: Few-shot learning involves training a model; few-shot prompting involves providing examples in the prompt without training
- **Grounding**: Using retrieved documents as context for LLM responses ensures accurate, source-based answers

## [](https://students.masaischool.com/lectures/169612?tab=summary#summary-of-key-concepts)Summary of Key Concepts

Embeddings transform text into numerical vectors that capture semantic meaning. By using pre-trained embedding models and calculating cosine similarity between vectors, we can efficiently retrieve semantically similar documents or chunks. This semantic search capability is essential for grounding LLMs with external knowledge and building effective retrieval-augmented generation (RAG) systems. The combination of semantic search with keyword-based approaches provides a robust solution for various information retrieval scenarios.
