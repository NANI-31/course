### ### LangChain Workflow and Structured Output Parsing

## [](https://students.masaischool.com/lectures/169611?tab=summary#overview)Overview

This lecture covers building multi-step workflows using LangChain, implementing structured outputs with Pydantic models, and practical applications including support ticket extraction, FAQ systems, and data analysis with code generation.

## [](https://students.masaischool.com/lectures/169611?tab=summary#key-topics)Key Topics

### [](https://students.masaischool.com/lectures/169611?tab=summary#1-introduction-to-langchain-workflows)**1. Introduction to LangChain Workflows**

- **Workflow Definition**: A workflow is a multi-step process that extends beyond simple chains
- **Components of a Workflow**:
  - Prompt Template
  - Large Language Model (LLM)
  - Output Parser
- **Previous Class Review**: Simple chains combine prompt templates with LLMs and string output parsers
- **New Concept**: Structured output parsing using Pydantic models for complex data extraction

### [](https://students.masaischool.com/lectures/169611?tab=summary#2-pydantic-for-structured-outputs)**2. Pydantic for Structured Outputs**

- **Purpose**: Pydantic models define the structure and validation rules for LLM outputs
- **Key Features**:
  - Enforces data types and required fields
  - Validates input values (e.g., using `Literal` for enum-like fields)
  - Provides clear schema for output parsing
- **Pydantic Output Parser**: Converts unstructured LLM responses into Python objects that match the defined model structure

### [](https://students.masaischool.com/lectures/169611?tab=summary#3-support-ticket-extraction-example)**3. Support Ticket Extraction Example**

- **Support Ticket Class Structure**:
  - `order_id`: Optional string field (can be null if not mentioned)
  - `category`: String field restricted to predefined values (shipping, refund, product defect, billing, other)
  - `wants_refund`: Boolean field indicating explicit refund request

- **Workflow Process**:
  1. Create a system prompt instructing the LLM to extract structured data
  2. Use `parser.get_format_instructions()` to embed format instructions in the prompt
  3. Chain: Prompt Template → LLM → Pydantic Output Parser
  4. Invoke the chain with customer messages to extract structured tickets

- **Example Results**:
  - Input: "My order A1092 is broken. I want my money back, please."
  - Output: Support ticket object with order_id='A1092', category='product_defect', wants_refund=True
  - Input: "When will my package arrive? No order number handy."
  - Output: Support ticket object with order_id=None, category='shipping', wants_refund=False

### [](https://students.masaischool.com/lectures/169611?tab=summary#4-string-output-parser-vs-structured-output-parser)**4. String Output Parser vs Structured Output Parser**

- **String Output Parser**:
  - Extracts only the content portion from LLM response
  - LLM responses are complex objects containing metadata
  - Parser isolates just the generated text content
- **Structured Output Parser** (Pydantic):
  - Parses content according to a predefined Pydantic model
  - Validates data types and field constraints
  - Returns typed Python objects instead of strings

### [](https://students.masaischool.com/lectures/169611?tab=summary#5-faq-system-with-knowledge-grounding)**5. FAQ System with Knowledge Grounding**

- **Purpose**: Answer user questions using only provided documentation, not LLM's training knowledge
- **Implementation**:
  - Create a system prompt that instructs the LLM to use only provided facts
  - Include FAQ knowledge/facts in the prompt using the `partial()` method
  - If answer is not in provided facts, LLM should say "I don't know" and suggest contacting support
- **Example**:
  - Question: "How much is the Pro plan?"
  - Answer: Retrieved from FAQ facts if available
  - Question about unsupported topics: Directs to human support

### [](https://students.masaischool.com/lectures/169611?tab=summary#6-code-generation-with-llms)**6. Code Generation with LLMs**

- **Objective**: Generate Python Pandas code from natural language questions about datasets
- **System Prompt Requirements**:
  - Instruct LLM to write single-line Pandas code
  - Provide dataframe structure (column names and sample rows)
  - Request only the exact Python expression without explanation or markdown
  - Prohibit variable assignments
- **Workflow**:
  1. Extract column names from dataframe using `df.columns.join()`
  2. Extract sample rows and convert to dictionary format
  3. Pass columns, sample rows, and question to the chain
  4. LLM generates single-line Pandas code
  5. Execute generated code using `eval()` function
- **Example Applications**:
  - Calculating total revenue: `df['quantity'] * df['price'].sum()`
  - Counting unique products: `df['product'].nunique()`

### [](https://students.masaischool.com/lectures/169611?tab=summary#7-few-shot-learning-for-improved-code-generation)**7. Few-Shot Learning for Improved Code Generation**

- **Challenge**: LLMs may not generate syntactically correct code on first attempt
- **Solution**: Provide examples (few-shot learning) in the system prompt
- **Implementation**: Include sample questions with their corresponding correct Pandas expressions to guide the model

### [](https://students.masaischool.com/lectures/169611?tab=summary#8-practical-implementation-steps)**8. Practical Implementation Steps**

- **Setting Up LLM**: Import OpenAI and set API credentials
- **Creating Templates**: Use `ChatPromptTemplate.from_messages()` to build prompts
- **Building Chains**:

  ```
  chain = template | llm | parser
  ```

- **Invoking Chains**: Use `chain.invoke()` with required input variables
- **Error Handling**: Verify API keys and handle authentication errors

### [](https://students.masaischool.com/lectures/169611?tab=summary#9-key-langchain-components)**9. Key LangChain Components**

- **Partial Method**: Pre-fill certain prompt variables before execution (e.g., `prompt.partial(knowledge=faq_text)`)
- **Chain Composition**: Pipe operator `|` combines prompt, LLM, and parser sequentially
- **Format Instructions**: Automatically generate formatting guidance for LLM outputs based on Pydantic model

## [](https://students.masaischool.com/lectures/169611?tab=summary#summary-of-concepts)Summary of Concepts

LangChain workflows enable sophisticated applications by combining prompts, language models, and structured parsers. Pydantic models enforce data validation and consistency. Real-world applications include extracting structured information from unstructured text, building knowledge-grounded QA systems that reference specific documents, and generating and executing code from natural language instructions. The key to success is careful prompt engineering and appropriate parser selection for each use case.
