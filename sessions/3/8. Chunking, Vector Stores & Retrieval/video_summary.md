### Understanding Vector Databases and Retrieval-Augmented Generation (RAG)

## [](https://students.masaischool.com/lectures/169447?tab=summary#overview-of-the-lecture)Overview of the Lecture

This lecture covers the concepts of document chunking, vector databases, and retrieval-augmented generation (RAG) systems. The focus is on converting documents into embeddings, storing them in vector databases like Chroma DB and FAISS, and retrieving relevant information to answer user queries.

## [](https://students.masaischool.com/lectures/169447?tab=summary#document-chunking-techniques)Document Chunking Techniques

**Purpose of Chunking**

- Documents cannot be converted into a single embedding effectively as important context may be lost
- Splitting documents into smaller, manageable chunks helps preserve contextual information
- Each chunk is then converted into a vector embedding for storage and retrieval

**Chunking Methods**

- **Recursive Character Text Splitter**: Uses character-based splitting as the primary method
  - Chunk size: Specifies the number of characters per chunk (e.g., 400 characters)
  - Chunk overlap: Defines overlapping characters between consecutive chunks (e.g., 60 characters) to maintain continuity and prevent abrupt context cuts
- **Chunking Strategy Selection**: No single chunking method works universally
  - Different documents require different approaches (news articles vs. resumes)
  - Smaller chunks provide more precise context but may miss broader information
  - Larger chunks retain more context but dilute specific information
  - Testing different chunk sizes is necessary to find the optimal approach

**Example**: With a chunk size of 400 and overlap of 60, the second chunk starts 340 characters into the first chunk, ensuring contextual continuity between chunks.

## [](https://students.masaischool.com/lectures/169447?tab=summary#vector-databases)Vector Databases

**Chroma DB**

- A persistent vector database that stores embeddings and metadata
- Automatically handles embedding generation using built-in embedding models
- Collections act as tables within the database
- Supports metadata storage alongside embeddings
- Embeddings are stored in a structured format for efficient retrieval

**FAISS (Facebook AI Similarity Search)**

- An in-memory vector index created by META
- Does not persist data as a permanent database
- Requires manual embedding calculation using sentence transformers
- More complex setup but powerful for similarity search operations
- Unit vectors are normalized for faster dot product calculations

**Vector Normalization**

- Vectors are normalized to unit vectors (norm = 1) for computational efficiency
- Cosine similarity calculation: A · B / (||A|| × ||B||) simplifies to A · B when vectors are normalized
- Normalized vectors allow for faster similarity computations through simple dot products

## [](https://students.masaischool.com/lectures/169447?tab=summary#retrieval-augmented-generation-rag-pipeline)Retrieval-Augmented Generation (RAG) Pipeline

**Offline Pipeline**

- Documents are split into chunks
- Each chunk is converted into embeddings using an embedding model (e.g., Sentence Transformers: all-MiniLM-L6-v2)
- Embeddings are stored in a vector database (Chroma DB or FAISS) along with metadata and original text
- This process is performed once and reused for multiple queries

**Online Pipeline (Query Processing)**

1. **Query Embedding**: The user query is encoded into an embedding using the same embedding model
2. **Similarity Search**: The query embedding is compared with all stored chunk embeddings using similarity metrics
   - Cosine similarity and dot product are common similarity measures
   - Top-k results (e.g., top 3 chunks) are retrieved based on highest similarity scores
3. **Context Retrieval**: The most relevant chunks are extracted from the vector database

**Generative Pipeline**

- Retrieved chunks are combined with the original query
- This context is passed to a Large Language Model (LLM) with an instruction: "Answer this query only using the information provided below"
- The LLM generates a response based solely on the retrieved context without using its own knowledge

## [](https://students.masaischool.com/lectures/169447?tab=summary#semantic-vs-keyword-based-search)Semantic vs. Keyword-Based Search

**Keyword-Based Search**

- Uses traditional term frequency methods
- Matches words from the query directly with document terms
- Less effective for semantic understanding
- Example: Searching for "internet reimbursement" may miss relevant chunks about "equipment and expenses"

**Semantic Search (Embedding-Based)**

- Uses embeddings to understand meaning and context
- Captures the semantic relationship between query and documents
- More effective for finding contextually relevant information even when exact keywords don't match
- Example: A query about internet reimbursement can retrieve chunks about overall equipment expenses

## [](https://students.masaischool.com/lectures/169447?tab=summary#maximum-marginal-relevance-mmr)Maximum Marginal Relevance (MMR)

**Problem with Similarity-Based Retrieval**

- Top retrieved chunks may be highly similar to each other
- Results lack diversity in information
- User may receive redundant information

**MMR Solution**

- Balances relevance with diversity
- Ensures retrieved chunks are not only similar to the query but also diverse from each other
- Provides varied perspectives and information types in the results

## [](https://students.masaischool.com/lectures/169447?tab=summary#practical-implementation)Practical Implementation

**Using Chroma DB**

- Import the library and create a Chroma DB instance
- Create a collection (table) with a descriptive name
- Add documents/chunks to the collection with unique IDs
- Query the collection with natural language questions
- Retrieve top results automatically

**Using FAISS**

- Install the necessary libraries (sentence-transformers, faiss)
- Create embeddings using a sentence transformer model
- Normalize embeddings to unit vectors
- Create a FAISS index with specified dimensions
- Perform similarity search using normalized query embeddings
- Extract top-k results based on index positions

## [](https://students.masaischool.com/lectures/169447?tab=summary#key-concepts)Key Concepts

- **Embedding Model**: Converts text into numerical vector representations (e.g., 384 dimensions)
- **Metadata**: Additional information stored with chunks (document ID, chunk ID, creation date)
- **Vector Dimension**: The size of the embedding vector (e.g., 384 dimensions means 384 numerical values per embedding)
- **Similarity Metric**: Measures how similar two embeddings are (cosine similarity, dot product)
- **Context Window**: The amount of text that can be passed to an LLM along with the query

## [](https://students.masaischool.com/lectures/169447?tab=summary#important-considerations)Important Considerations

- The same embedding model must be used for both documents and queries to ensure compatibility
- Vector databases can handle multiple documents; each document is split, embedded, and stored separately
- Metadata helps track the origin of retrieved chunks (document ID, chunk ID)
- The quality of retrieval directly impacts the quality of the generated response
