```mermaid

flowchart TB
    U[User] -->|Query| LC["LangChain Router<br/>LCEL + bind_tools"]
    LC -->|Structured routing decision| LG["LangGraph Orchestrator<br/>StateGraph + checkpointing"]

    LG -.->|"Traces and evaluations"| LS["LangSmith<br/>Observability + evaluation"]

    LG -->|MCP client request| MCP["MCP Server<br/>Streamable HTTP"]
    MCP -->|Authorized read-only query| DB[(Read-only DB)]

    LG -->|Delegate task| A2A["A2A Client"]
    A2A -->|Agent Card discovery and task| VA["Vendor Agent<br/>A2A-compatible"]
    VA -->|Task updates| A2A

    LG -->|Human approval interrupt| HITL["Human Review<br/>Approval / Resume"]

    CREW["CrewAI Flow<br/>Alternative orchestration"] -.->|Comparative evaluation| LG
```
