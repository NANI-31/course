### Introduction to LangChain Framework for Building LLM Applications

## [](https://students.masaischool.com/lectures/169609?tab=summary#overview)Overview

LangChain is a framework designed to simplify building applications that use Large Language Models (LLMs). It abstracts away the complexity of directly interacting with LLM APIs by providing reusable components, prompt templates, and output parsers that make development cleaner and more maintainable.

## [](https://students.masaischool.com/lectures/169609?tab=summary#core-concepts-and-components)Core Concepts and Components

### [](https://students.masaischool.com/lectures/169609?tab=summary#what-is-langchain)What is LangChain?

- LangChain is a framework (not an LLM itself) that helps build LLM-based applications
- It functions like a pipeline in machine learning, where data flows through sequential steps
- It provides abstractions that simplify the process of building with LLMs, reducing complexity from multiple lines of code to just a few

### [](https://students.masaischool.com/lectures/169609?tab=summary#key-problems-langchain-solves)Key Problems LangChain Solves

- **Before LangChain**: Building LLM applications required manual handling of:
  - Authorization headers
  - Request payloads with system and user messages
  - Complex response parsing from nested JSON structures
  - Repeated code for similar tasks

- **With LangChain**: All these operations are abstracted into simple, reusable components

## [](https://students.masaischool.com/lectures/169609?tab=summary#langchain-packages-and-structure)LangChain Packages and Structure

### [](https://students.masaischool.com/lectures/169609?tab=summary#three-main-components)Three Main Components

1. **LangChain Core** (`langchain_core`)
   - Contains basic abstractions like prompts and output parsers
   - Foundation for other packages

2. **LangChain OpenAI** (`langchain_openai`)
   - Integration layer to communicate with OpenAI models through OpenRouter
   - Not the LLM itself, but the connector/adapter
   - Requires OpenRouter API key for authentication

3. **LangChain** (Main Package)
   - Provides higher-level abstractions and helper functions
   - Built on top of core and integration packages

## [](https://students.masaischool.com/lectures/169609?tab=summary#core-components-in-action)Core Components in Action

### [](https://students.masaischool.com/lectures/169609?tab=summary#1-chat-model-initialization)1. Chat Model Initialization

```python
from langchain_openai import ChatOpenAI
import os

llm = ChatOpenAI(
    model_name="gpt-4o-mini",
    api_key=os.getenv("OPEN_ROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
    temperature=0.7
)
```

- This creates an instance of the ChatOpenAI class
- Models can be swapped (gpt-4o-mini, gpt-4-turbo, etc.)
- For Anthropic models, use `ChatAnthropic` instead

### [](https://students.masaischool.com/lectures/169609?tab=summary#2-prompt-templates)2. Prompt Templates

- **Purpose**: Create reusable, dynamic prompts with placeholders
- **Benefits**: Replace manual string formatting and dictionary-based approaches
- **Types**:
  - **PromptTemplate**: For simple prompts with single messages
  - **ChatPromptTemplate**: For conversation-like prompts with system and human messages

**Example - Simple Prompt Template:**

```python
from langchain_core.prompts import PromptTemplate

template = PromptTemplate.from_template(
    "Write a one sentence summary of the following topic for a beginner and the topic is {topic}"
)
prompt = template.format(topic="photosynthesis")
```

**Example - Chat Prompt Template:**

```python
from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a concise assistant. Always answer in one short sentence."),
    ("human", "{question}")
])
```

### [](https://students.masaischool.com/lectures/169609?tab=summary#3-output-parsers)3. Output Parsers

- **Purpose**: Extract and structure the response from the LLM
- **Function**: Parse raw LLM output (like extracting content from nested JSON)
- **SimpleStringOutputParser**: Extracts just the content from the response message

```python
from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()
```

## [](https://students.masaischool.com/lectures/169609?tab=summary#chaining-components-with-the-pipe-operator)Chaining Components with the Pipe Operator

The pipe operator (`|`) connects components in a sequential pipeline:

```python
chain = template | llm | parser
```

This creates a chain where:

1. Template formats the input
2. LLM processes the formatted prompt
3. Parser extracts the useful output

**Usage:**

```python
result = chain.invoke({"topic": "photosynthesis"})
print(result)  # Direct content, no JSON parsing needed
```

## [](https://students.masaischool.com/lectures/169609?tab=summary#comparison-before-and-after-langchain)Comparison: Before and After LangChain

### [](https://students.masaischool.com/lectures/169609?tab=summary#before-langchain-manual-approach)Before LangChain (Manual Approach)

- Create authorization headers
- Build request payload with system and user messages
- Make API call to OpenRouter
- Parse nested JSON response (`response.choices[0].message.content`)
- Handle errors and status codes
- Approximately 12+ lines of code

### [](https://students.masaischool.com/lectures/169609?tab=summary#with-langchain)With LangChain

- Create model instance
- Define prompt template
- Chain template → LLM → parser
- Call `invoke()` with input parameters
- Approximately 2-3 lines of code

## [](https://students.masaischool.com/lectures/169609?tab=summary#persona-based-prompts)Persona-Based Prompts

LangChain allows you to define different roles/personas for the LLM:

```python
chat_template = ChatPromptTemplate.from_messages([
    ("system", "You are a patient elementary school teacher. Explain complex topics simply."),
    ("human", "{topic}")
])

chain = chat_template | llm | parser
result = chain.invoke({"topic": "gravity"})
```

The same question can generate different responses based on the persona defined in the system message.

## [](https://students.masaischool.com/lectures/169609?tab=summary#sequential-chaining-multi-step-pipelines)Sequential Chaining: Multi-Step Pipelines

For complex workflows, you can chain multiple LLM calls where each output becomes the input for the next step:

**Example - Story Generation Pipeline:**

**Step 1: Generate Story Premise**

```python
premise_template = ChatPromptTemplate.from_messages([
    ("system", "You are a creative writing assistant."),
    ("human", "In one sentence, invent a story premise in this genre: {genre}")
])

premise_chain = premise_template | llm | parser
```

**Step 2: Generate Opening Line (using premise as input)**

```python
opening_line_template = ChatPromptTemplate.from_messages([
    ("system", "You are a creative writing assistant."),
    ("human", "Given this story premise: {premise}, write one compelling opening line for the story.")
])

opening_line_chain = opening_line_template | llm | parser
```

**Step 3: Combine into a Pipeline**

```python
def story_pipeline(genre):
    premise = premise_chain.invoke({"genre": genre})
    opening_line = opening_line_chain.invoke({"premise": premise})
    return premise, opening_line

result_premise, result_opening = story_pipeline("mystery")
```

## [](https://students.masaischool.com/lectures/169609?tab=summary#key-advantages-of-langchain)Key Advantages of LangChain

1. **Abstraction**: Hides complex implementation details
2. **Reusability**: Prompt templates and chains can be reused across projects
3. **Modularity**: Easy to swap components (different models, parsers, etc.)
4. **Readability**: Code is cleaner and easier to understand
5. **Maintainability**: Changes to prompts or logic are centralized
6. **Flexibility**: Easy to build sequential pipelines for complex workflows

## [](https://students.masaischool.com/lectures/169609?tab=summary#temperature-parameter)Temperature Parameter

The `temperature` parameter controls randomness:

- **Lower values (0.0)**: More deterministic, consistent responses
- **Higher values (1.0)**: More creative, varied responses
- Default: 0.7 (balanced between consistency and creativity)

## [](https://students.masaischool.com/lectures/169609?tab=summary#important-notes)Important Notes

- LangChain works with multiple LLM providers (OpenAI, Anthropic, Hugging Face, etc.)
- The integration packages (like `langchain_openai`) handle the connection logic
- API keys and authentication are managed through environment variables
- Multiple users can interact with the same LLM instance simultaneously (each session is independent)
- LangChain cannot directly access external data sources (like HR portals) - this requires RAG (Retrieval-Augmented Generation), which will be covered in future classes
