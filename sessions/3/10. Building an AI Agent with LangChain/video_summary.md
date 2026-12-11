### Building AI Agents with LangChain and ReAct Framework

## Overview

This lecture covers the fundamentals of building AI agents using LangChain that can make autonomous decisions rather than following fixed pipelines. The main focus is on implementing the ReAct (Reasoning + Action) framework, which enables agents to think through problems, decide which tools to use, and observe results in an iterative loop.

## Key Concepts

### Moving Beyond Fixed Pipelines

- **Traditional Approach (Fixed Pipeline)**: Query → Retrieval → Generation → Output
- **Agent Approach**: Agents make dynamic decisions about which tools to use and when to use them
- Agents can access multiple data sources and APIs (cricket information, weather data, stock prices, etc.) based on their own reasoning

### ReAct Framework (Reasoning + Action)

The ReAct loop consists of three main steps that repeat iteratively:

1. **Thought**: The agent analyzes what information is needed and which tool to use
2. **Action**: The agent calls the appropriate tool with specific arguments
3. **Observation**: The agent receives the tool's output and analyzes the result

The loop continues until the agent determines it has a final answer.

## Tools in LangChain

### What are Tools?

- Tools are Python functions wrapped with LangChain's `@tool` decorator
- They provide agents with external capabilities to interact with data or perform computations
- Each tool should have a clear docstring explaining its purpose, as the large language model uses these descriptions to decide when to invoke each tool

### Creating Tools with Decorators

A **decorator** is a Python concept that alters the behavior of a function:

```python
from langchain.core.tools import tool

@tool
def calculate(expression: str) -> str:
    """Evaluates basic arithmetic expressions.

    Example: '15 * 0.3' returns '4.5'
    """
    try:
        result = eval(expression)
        return str(result)
    except:
        return "Error evaluating the expression"
```

- The `@tool` decorator converts a regular Python function into a LangChain tool object
- Tools must be invoked using the `.invoke()` method, not called directly like regular functions
- The docstring is critical—it helps the LLM understand when and how to use the tool

### Example Tools Built in Lecture

**Calculate Tool**: Evaluates mathematical expressions

- Takes a string expression as input
- Returns the computed result
- Used for arithmetic operations and percentage calculations

**Search FAQ Tool**: Searches a company's FAQ database

- Takes a query string as input
- Returns matching FAQ answers about refund policies, shipping times, warranties, etc.
- Demonstrates tool usage without LLM generation—directly retrieves stored information

## Building an Agent

### Required Components

To create an agent using the ReAct framework, you need:

1. **Large Language Model (LLM)**: The reasoning engine (e.g., GPT-4, Claude)
2. **Tools**: A list of available functions the agent can call
3. **Prompt Template**: Instructions for how the agent should behave (the ReAct prompt)

### Creating a ReAct Agent

```python
from langchain_classic_agents import create_react_agent
from langchain.agents import AgentExecutor

# Create the agent
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=react_prompt
)

# Create executor with safety limits
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=10,
    max_execution_time=30
)

# Run the agent
response = agent_executor.invoke({"input": "your question here"})
```

## Agent Execution Flow

### Example: Multi-Step Agent Query

**Question**: "My order was \$150. What's 20% of that as a refund, and what is your refund policy?"

**Execution Steps**:

1. **Thought**: Need to calculate 20% of \$150 and look up refund policy
2. **Action**: Call calculate tool with "150 \* 0.2"
3. **Observation**: Receives result "30"
4. **Thought**: Now need refund policy information
5. **Action**: Call search_faq tool with "refund policy"
6. **Observation**: Gets "Refunds available within 30 days of purchase"
7. **Final Answer**: "20% of 150is150is30. Our refund policy allows refunds within 30 days of purchase with valid receipt"

## Important Considerations

### Verbose Mode

- `verbose=True`: Displays all agent reasoning steps, showing the thought-action-observation loop
- `verbose=False`: Only returns the final answer
- Verbose mode is useful for debugging and understanding agent behavior

### Safety Limits

- **max_iterations**: Prevents infinite loops (default: 15)
- **max_execution_time**: Sets time limit for execution (default: 30 seconds)
- These safeguards prevent excessive API calls and costs

### Docstring Importance

- Docstrings are critical for agent performance
- Clear, specific descriptions help the LLM decide which tool to use
- Ambiguous docstrings can cause the agent to make incorrect tool selections

### Handling Edge Cases

- Dollar symbols and special characters can confuse the LLM
- Solutions include:
  - Improving the tool description
  - Adding examples in the prompt (few-shot prompting)
  - Filtering input to remove problematic characters

## Limitations and Constraints

### What Agents Cannot Do

- Agents can only answer questions using available tools
- If a tool doesn't exist for a query, the agent will indicate it cannot find the information
- Agent responses depend on LLM behavior, which can sometimes be unpredictable

### Temperature and Consistency

- Agent behavior is influenced by the temperature setting of the LLM
- Different runs may produce slightly different results
- Few-shot examples in prompts improve consistency

## Practical Implementation

### Decorators in Python

Decorators are advanced Python concepts that:

- Modify function behavior without changing the original function code
- Are prefixed with `@` symbol
- Enable frameworks like LangChain to wrap functions with additional functionality
- Also related concepts: generators, iterators, map/filter/reduce functions

### Version Compatibility

- LangChain has moved from version 1 to version 2
- Legacy code using `create_react_agent` requires `langchain_classic` imports
- Deprecation warnings may appear when using older patterns
- Deserialization of prompt templates may be necessary: `loads(prompt_string)`

## Summary of Key Takeaways

1. **Agents differ from chains**: They make dynamic decisions rather than following fixed sequences
2. **ReAct framework is powerful**: Thought-Action-Observation loops enable complex multi-step reasoning
3. **Tools are essential**: Well-documented tools with clear docstrings are critical for agent success
4. **Safety is important**: Always implement iteration and time limits to prevent runaway executions
5. **Debugging is a key skill**: Understanding agent reasoning through verbose output helps optimize performance
6. **LLM quality matters**: The underlying language model's capabilities directly impact agent effectiveness
