# Component Diagram

Detailed breakdown of system components and their interactions.

## Core Components

### MCP Server Components
```
MCP Server Base
├── FastMCP Framework
├── Tool Registry
├── Session Manager
└── Transport Layer (SSE/HTTP)

Linkup Server
├── Web Search Tool
├── Linkup Client
├── RAG Workflow
└── Ollama Integration

Memory Server
├── Memory Management Tool
├── Context Storage
└── State Persistence
```

### ACP Agent Components
```
CrewAI Server
├── Crew Orchestration
├── Agent Management
├── Task Processing
└── Result Aggregation

SmolAgents Server
├── Lightweight Agents
├── Task Distribution
└── Response Handling
```

## Integration Layer
```
Integration Bridge
├── MCP Protocol Handler
├── Tool Discovery Service
├── Context Propagation
└── Error Handling
```

## Communication Flow

### Request Flow
1. Editor makes request → MCP Client → Tool Discovery
2. Tool selection → Parameter validation → Tool execution
3. Response formatting → Return to Editor

### Response Flow
1. Tool execution → Result processing → Context enrichment
2. Response packaging → Protocol formatting → Editor delivery
3. UI update → State synchronization

## Dependencies

### External Services
- Ollama (LLM backend)
- Linkup API (web search)
- Local storage (memory persistence)

### Internal Dependencies
- FastMCP framework
- LlamaIndex (RAG capabilities)
- Pydantic (data validation)