### [](https://students.masaischool.com/lectures/169452?tab=summary#retrieval-augmented-generation-rag---comprehensive-overview)Retrieval Augmented Generation (RAG) - Comprehensive Overview

This lecture covers the fundamental concepts and implementation of Retrieval Augmented Generation (RAG), a technique that enhances Large Language Model (LLM) capabilities by grounding responses in external documents.

## [](https://students.masaischool.com/lectures/169452?tab=summary#problem-with-large-language-models)Problem with Large Language Models

**Hallucination in LLMs**

- LLMs tend to fabricate answers when they don't have reliable information
- They generate confident but incorrect responses rather than admitting lack of knowledge
- Example: When asked about CloudNest pro plan file upload limits, an ungrounded LLM provided "5GB" (incorrect) instead of the actual "2GB"
- Retraining LLMs on new documents is cost-prohibitive (thousands of dollars in infrastructure costs)

## [](https://students.masaischool.com/lectures/169452?tab=summary#what-is-retrieval-augmented-generation)What is Retrieval Augmented Generation?

**Core Concept**

- RAG combines retrieval of relevant documents with LLM generation capabilities
- Functions like an "open book exam" where the model answers questions using provided reference materials
- Name breakdown: **Retrieval** (finding relevant documents) + **Augmented** (enhancing LLM capabilities) + **Generation** (creating answers)
- Grounding: Constraining LLM responses to only use provided context

## [](https://students.masaischool.com/lectures/169452?tab=summary#rag-architecture---three-main-pipelines)RAG Architecture - Three Main Pipelines

### [](https://students.masaischool.com/lectures/169452?tab=summary#1-offline-pipeline-vector-database-creation)1. Offline Pipeline (Vector Database Creation)

**Process:**

- Take source documents and divide them into chunks
- Convert each chunk into embeddings (numerical vector representations) using an embedding model
- Store embeddings along with metadata in a Vector Database (ChromaDB)
- This pipeline runs once during setup

**Key Components:**

- Embedding Model: Converts text to high-dimensional vectors (typically 384 dimensions)
- Vector Database: Stores embeddings persistently or in-memory
- ChromaDB: Popular vector database with built-in embedding support

### [](https://students.masaischool.com/lectures/169452?tab=summary#2-online-pipeline---retrieval)2. Online Pipeline - Retrieval

**Process:**

- Convert user query into embeddings using the same embedding model
- Perform semantic search by calculating cosine similarity between query embedding and all stored embeddings
- Rank results by similarity score
- Retrieve top-K relevant document chunks (typically 2-3 results)

**Key Concepts:**

- Semantic Search: Finding contextually similar documents based on meaning
- Cosine Similarity: Measures similarity between vectors (0-1 range)
- Vector Database retrieval is fast and efficient

### [](https://students.masaischool.com/lectures/169452?tab=summary#3-online-pipeline---generation)3. Online Pipeline - Generation

**Process:**

- Create a prompt template with placeholders for context and question
- Inject retrieved documents into the prompt
- Send to LLM with instruction to answer only using provided context
- LLM generates grounded response based on available information

**Prompt Structure:**

```
"Answer the question using only the context below.
If the answer is not contained in the context, say 'I don't have enough information.'
Context: [retrieved documents]
Question: [user query]"
```

## [](https://students.masaischool.com/lectures/169452?tab=summary#implementation-with-chromadb)Implementation with ChromaDB

**Setup Steps:**

1. **Install Dependencies**
   - LangChain for prompt management and LLM orchestration
   - ChromaDB for vector database
   - Embedding functions from ChromaDB utilities

2. **Create Embedding Model**
   - Use sentence-transformer models (e.g., "all-MiniLM-L6-v2")
   - Pass embedding function to ChromaDB client

3. **Initialize Vector Database**

   ```
   - Create ChromaDB client (in-memory or persistent)
   - Create collection with embedding function
   - Add documents with their IDs and text content
   ```

4. **Query and Retrieve**
   - Define retrieve_context function with configurable result count
   - Query collection with user question
   - Returns most similar document chunks with similarity scores

5. **Generate Grounded Answer**
   - Build prompt template using LangChain
   - Format prompt with retrieved context
   - Invoke LLM to generate response
   - Extract and display final answer

## [](https://students.masaischool.com/lectures/169452?tab=summary#practical-example-results)Practical Example Results

**Grounded vs Ungrounded Responses:**

- **Question:** "What is CloudNest pro plan file upload size limit?"
  - Grounded Answer: "2GB" (correct, from documents)
  - Ungrounded Answer: "5GB" (hallucinated)

- **Question:** "Does CloudNest support SMS-based two-factor authentication?"
  - Grounded Answer: "No, authentication is app-based only" (from documents)
  - Ungrounded Answer: Confident but potentially incorrect assertion

- **Question:** "Does CloudNest integrate with Slack?"
  - Grounded Answer: "I don't have enough information to answer that" (appropriate response when data missing)

## [](https://students.masaischool.com/lectures/169452?tab=summary#important-distinctions)Important Distinctions

**RAG vs AI-Assisted Coding (Wipe Coding)**

- RAG focuses on information retrieval and grounding responses in data
- AI-assisted coding uses tools to write code faster but developers still understand architecture and design patterns
- Professional developers must consider security, performance, multi-threading, backups, and scalability

**Vector Databases vs Semantic Search**

- Semantic search is part of retrieval pipeline only
- RAG is broader concept encompassing retrieval + generation

**ChromaDB Persistence**

- In-memory: Data lost when session closes (suitable for testing)
- Persistent: Data stored on server and survives application restarts (production use)

**Embedding Models**

- Converting text to vectors is mathematically complex process
- 384-dimensional vectors capture semantic meaning that humans cannot fully visualize
- Same embedding model must be used for both offline (storing) and online (querying) stages

## [](https://students.masaischool.com/lectures/169452?tab=summary#advanced-considerations)Advanced Considerations

**Complex RAG Architectures**

- Multiple retrieval pipelines for different document types
- Re-ranking systems to improve result quality
- Handling different document sources (databases, websites, multiple formats)

**Deployment and MLOps**

- Deployment requires MLOps (Machine Learning Operations) expertise
- MLOps builds on DevOps principles but addresses ML-specific challenges
- Separate from traditional software deployment due to model management complexity

**Website Content as Source Documents**

- Can scrape website content to build RAG system
- Converts online documentation into grounded knowledge base

## [](https://students.masaischool.com/lectures/169452?tab=summary#key-takeaways)Key Takeaways

- RAG solves LLM hallucination problem through document grounding
- Three-pipeline architecture enables efficient and accurate responses
- ChromaDB with embeddings enables semantic search capabilities
- Implementation is straightforward (approximately 15 lines of code for basic version)
- Complex architectures exist for enterprise applications but require advanced knowledge
- Learning time varies by individual; consistent practice leads to mastery
