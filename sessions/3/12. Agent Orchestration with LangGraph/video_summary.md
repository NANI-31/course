### ### Agent Orchestration Using LangGraph

## Overview

This lecture covers advanced agent orchestration using LangGraph, which provides structured workflow control beyond basic ReAct framework patterns. While traditional LLM agents rely on thought-action-observation loops, LangGraph enables explicit workflow management with state tracking, conditional routing, and retry mechanisms.

## Key Concepts

### Why LangGraph is Needed

**Limitations of Basic Agents:**

- Agents using ReAct framework (thought → action → observation) lack explicit state management
- No visibility into how state changes across workflow stages
- Difficult to implement complex decision flows and conditional routing
- No built-in retry or error recovery mechanisms

**LangGraph Advantages:**

- Maintains explicit state throughout the workflow
- Enables visual workflow design with clear entry and exit points
- Supports conditional routing between nodes
- Tracks state changes at each stage
- Facilitates debugging and workflow inspection

### Core Components of LangGraph

**1. State**

- A structured data container (similar to a notebook) that flows through the entire workflow
- Defined using Pydantic models with TypedDict
- Contains fields that get updated as the workflow progresses
- Example fields: `request_text`, `category`, `response`, `attempts`
- State is immutable between node executions but updated after each node completion

**2. Nodes**

- Represent discrete work units or actions in the workflow
- Execute functions that process and update the state
- Include starting node (entry point) and ending node (mandatory)
- Each node receives state as input and returns updated state as output
- Example nodes: classify_request, respond_refund, respond_technical, respond_general

**3. Edges**

- Connections between nodes that define workflow paths
- **Normal Edges**: Direct connections from one node to another
- **Conditional Edges**: Routing logic determined by functions that examine state
- Edges guide the flow of execution through the workflow

## Workflow Structure Example: Ticket Classification Agent

**Initial State:**

```
- request_text: "I was charged twice for my subscription"
- category: (empty)
- response: (empty)
- attempts: 0
```

**Workflow Stages:**

1. **Classification Node**: LLM categorizes the ticket (refund, technical, or general)
   - Updates: `category` field

2. **Conditional Routing**: Route by category function decides next node
   - If category = "refund" → respond_refund node
   - If category = "technical" → respond_technical node
   - If category = "general" → respond_general node

3. **Response Nodes**: Generate appropriate response based on category
   - Updates: `response` field

4. **End State**: Workflow terminates with complete state information
   - Final state includes all updates from each stage

## Retry Mechanism with State Tracking

**Purpose**: Handle cases where LLM misclassifies or generates invalid categories

**Implementation:**

- Track `attempts` counter in state
- Classify with tracking function validates category against valid list
- Conditional routing logic:
  - If category is valid → proceed to appropriate response node
  - If category is invalid AND attempts < 3 → retry classification node
  - If category is invalid AND attempts ≥ 3 → go to give_up node

**Benefit**: LLM gets multiple chances to correct itself, with chain-of-thought reasoning improving on subsequent attempts

## Building a LangGraph Workflow

**Step 1: Define State**

```
- Create Pydantic model with TypedDict
- Define all fields needed throughout workflow
- Mark fields as optional or required
```

**Step 2: Create Nodes (Worker Functions)**

```
- Each node is a function receiving state
- Returns updated dictionary with state modifications
- Functions perform actual work (LLM calls, logic, etc.)
```

**Step 3: Initialize Graph**

```
- Create StateGraph instance with state class
- Add nodes using graph.add_node()
- Set entry point with graph.set_entry_point()
```

**Step 4: Add Edges**

```
- Normal edges: graph.add_edge(from_node, to_node)
- Conditional edges: graph.add_conditional_edges() with routing function
- Connect response nodes to end node
```

**Step 5: Compile and Execute**

```
- Compile graph: graph.compile()
- Execute with initial state: graph.invoke(initial_state)
- Access results from final state
```

## LangGraph vs LangChain Agents

| Aspect               | LangChain                    | LangGraph                      |
| -------------------- | ---------------------------- | ------------------------------ |
| **Decision Making**  | LLM decides workflow path    | Explicit logic via edges       |
| **Workflow Control** | Implicit (loop until done)   | Explicit (nodes and edges)     |
| **State Management** | Minimal state tracking       | Full state tracking            |
| **Debugging**        | Difficult to trace decisions | Easy workflow inspection       |
| **Use Cases**        | Simple agent loops           | Complex orchestrated workflows |

**Key Insight**: LangGraph doesn't replace LLM decisions—LLM still performs content tasks, but orchestration logic is controlled by edges, not LLM.

## Practical Application: Customer Support Ticket System

**Workflow Example:**

1. Email arrives with customer complaint
2. Classifier node determines category (billing, technical, general)
3. Conditional routing sends to appropriate handler
4. Response node generates ticket or acknowledgment
5. Status update node records final ticket state

**State Evolution:**

- **Initial**: Empty category, response, ticket status
- **After Classification**: Category populated
- **After Routing**: Response generated
- **After Status Update**: Ticket status recorded
- **Final**: Complete ticket record with all updates

## Important Design Principles

- **Nodes perform work, edges control flow**: Large language models handle content generation; edges determine workflow paths
- **State is explicit**: Every change is tracked and visible
- **Mandatory end node**: Workflow must have defined exit point
- **Conditional logic outside LLM**: Complex business rules implemented as edge functions, not LLM requests
- **Retry loops enable improvement**: Multiple attempts allow LLM to correct mistakes through chain-of-thought reasoning

## Real-World Considerations

- Complex workflows can have multiple retry loops and conditional branches
- Subnodes within nodes are not recommended; use separate nodes instead
- Validation of LLM outputs (via Pydantic) prevents invalid categories
- Workflow paths are flexible but bounded by explicit edge definitions
- Each node execution is independently traceable for debugging
