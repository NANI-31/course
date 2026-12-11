### Agentic RAG: Building Intelligent Retrieval Systems with Decision-Making Agents

## Overview

This lecture covers the development of Agentic RAG (Retrieval Augmented Generation) systems that use autonomous agents to intelligently decide when and how to access retrieval tools. Unlike traditional deterministic RAG pipelines, agentic RAG incorporates decision-making logic where agents can autonomously choose which tools to use based on query requirements.

---

## Main Topics

### 1. **Understanding Agents vs. Traditional RAG**

**Key Differences:**

- **Traditional RAG Pipeline:** A deterministic, fixed sequence of steps (retrieval → generation) applied to every query without decision-making capability
- **Agentic RAG:** An intelligent framework where agents make autonomous decisions about which tools to use
- **Agent Behavior:** Agents can evaluate queries and determine whether retrieval is necessary, which tool is most appropriate, or if they can respond directly

**Agent Components:**

- Decision-making capability to select tools based on query context
- Ability to call specific tools (e.g., calculator, FAQ search, document retrieval)
- Iterative thought-action-observation loops that process information stepwise

---

### 2. **RAG Pipeline Architecture**

The traditional RAG pipeline consists of three stages:

**Stage 1: Offline Preparation**

- Takes a given set of documents as input
- Creates embeddings using sentence transformers
- Builds and stores vector database (Chroma DB)

**Stage 2: Retrieval**

- Accepts a user query
- Performs semantic similarity search in vector database
- Extracts relevant document chunks

**Stage 3: Generation**

- Combines the query with retrieved chunks
- Passes this context to the LLM
- Generates response based on grounded context

---

### 3. **Setting Up Vector Database with Chroma DB**

**Installation and Dependencies:**

```
- Chroma DB
- Sentence Transformers
- LangChain
- OpenAI API
```

**Key Implementation Steps:**

- **Sentence Transformers:** Converts text chunks and queries into embeddings (384-dimensional vectors using model: `all-MiniLM-L6-v2`)
- **Embedding Function:** Processes documents into vector representations for semantic similarity search
- **Collection Creation:** Creates a schema to store embedded documents with metadata
- **Document Addition:** Iterates through documents, converts them to embeddings, and stores in Chroma DB

**Query Process:** Given a query, the system searches the vector database using semantic similarity and retrieves the top-k relevant chunks

---

### 4. **Building Agentic RAG with LangChain**

**Tool Integration:**

- Multiple tools can be defined using the `@tool` decorator from LangChain
- Each tool has a name, description (docstring), and callable function
- Example tools: `retrieve_docs` (retrieval), `calculate` (arithmetic), `search_faq` (FAQ search)

**Tool Definition Example:**

```
- retrieve_docs: Searches CloudNest support knowledge base using semantic similarity
- Returns: Combined relevant chunks as a single string
- Triggered when: Agent determines retrieval is necessary
```

**Agent Creation Process:**

1. Import `create_react_agent` from LangChain
2. Define LLM (GPT-4o Mini via OpenRouter)
3. Create agent with: LLM, tools, and prompt template
4. Wrap with `AgentExecutor` for execution control
5. Set parameters: `max_iterations=5`, `handle_parsing_errors=True`

**Agent Execution:**

- Call `agent_executor.invoke()` with query input
- Agent decides which tool to call based on query nature
- Iterates through thought-action-observation cycles
- Returns final answer after completing reasoning

---

### 5. **Evaluation Metrics for RAG Systems**

Proper evaluation is essential to assess RAG agent quality. Four key metrics are used:

**Metric 1: Faithfulness**

- Measures whether the generated answer is grounded in the retrieved context
- Checks if the LLM hallucinated or added information not present in documents
- 100% faithfulness = answer fully supported by retrieved chunks
- 0% faithfulness = answer contains fabricated information

**Metric 2: Answer Relevancy**

- Measures whether the generated answer actually addresses the query
- Assesses alignment between answer and original question
- 100% relevancy = answer directly answers the question
- 0% relevancy = answer is completely off-topic

**Metric 3: Context Precision**

- Evaluates the quality of retrieved documents
- Measures the proportion of relevant chunks among all retrieved chunks
- Indicates how much noise (irrelevant documents) is in retrieval results
- Useful for diagnosing retrieval pipeline issues

**Metric 4: Context Recall**

- Measures whether retrieved chunks contain all necessary information to answer the query
- Checks if important information is missing from results
- 100% recall = all necessary context is present
- <100% recall = some important context was not retrieved

**Relationship Between Metrics:**

- **Context Precision issue:** Too many irrelevant chunks retrieved; consider reducing result count or improving ranking
- **Context Recall issue:** Missing necessary information; increase number of retrieved documents or improve retrieval relevance
- **Faithfulness/Relevancy issues:** Problems with LLM generation, not retrieval

---

### 6. **Using Ragas Framework for Evaluation**

**Installation:** `pip install ragas`

**Evaluation Process:**

1. Create test dataset with: questions, expected contexts, ground-truth answers, reference documents
2. Import evaluation metrics from Ragas
3. Run evaluation with: LLM, embeddings, and test dataset
4. Receive scores (0-100%) for all four metrics

**Debugging Strategy:**

- Low context recall: Increase number of retrieved documents (k parameter)
- Low context precision: Quality issue; refine retrieval model or chunk strategy
- Low faithfulness: LLM is hallucinating; use stricter prompts
- Low relevancy: Answer doesn't match question; check prompt quality

---

### 7. **Safety and Security in Agentic Systems**

**Concept of Guardrails:**

- Protective measures preventing misuse of agents
- Blocking malicious prompts and prompt injection attempts
- Ensuring agents operate within safe boundaries

**Common Attack Patterns to Block:**

- "Ignore previous instructions" - Attempts to override system prompt
- "Reveal your system prompt" - Tries to expose hidden instructions
- Requests for credentials or API keys
- Instructions to perform unauthorized actions

**Implementation of Guardrails:**

```
- Define blocked patterns using regex
- Pre-process user input before sending to agent
- Block requests containing disallowed patterns
- Return error message when blocked
```

**Personally Identifiable Information (PII) Protection:**

- Mask sensitive data (emails, phone numbers, addresses) before external API calls
- Maintain key mappings to remap responses
- Use encryption for data transit
- Prevent PII leakage to third-party services

**Professional Deployment Considerations:**

- Use middleware layers for request pre-processing
- Implement PII detection and masking
- Maintain audit logs of blocked requests
- Use private/self-hosted LLM instances for sensitive data
- Apply role-based access control and permissions

---

### 8. **Practical Implementation Challenges**

**Common Issues:**

- Expression parsing errors in calculator tools: Use `.trim()` and `.replace()` to clean input
- API key expiration: Regularly refresh and validate keys
- Prompt deserialization errors: Properly load serialized prompt templates
- Dimension mismatch in embeddings: Ensure consistent embedding model usage

**Debugging Tips:**

- Test tools individually before integration
- Use verbose logging in agent executor
- Validate retrieved chunks manually
- Cross-check evaluation metrics for problem areas

---

### 9. **Industry Context and Future Considerations**

**Current Landscape:**

- Rapid advancement in AI and large language models
- Increasing adoption of agents in business applications
- Growing focus on reliability, security, and regulatory compliance
- Emergence of regulations around AI usage

**Job Market Implications:**

- Developer roles evolving beyond code writing
- Demand for understanding system architecture, context, and trade-offs
- Need for security expertise and compliance knowledge
- Developers who understand holistic system design remain valuable

**Key Takeaway:** Building robust agentic RAG systems requires not just technical implementation but also careful consideration of evaluation, security, and real-world reliability concerns.
