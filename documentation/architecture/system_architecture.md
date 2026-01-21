# System Architecture

The ACP-MCP Hybrid System combines Advanced Computer Programming (ACP) agents with Model Context Protocol (MCP) servers to create a powerful AI integration platform.

## High-Level Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   IDE/Editor    │    │   MCP Servers    │    │   ACP Agents    │
│                 │◄──►│                  │◄──►│                 │
│  - Cursor IDE   │    │  - Linkup Server │    │  - CrewAI       │
│  - Qoder Editor │    │  - Memory Server│    │  - SmolAgents   │
│                 │    │                  │    │                 │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Components

### MCP Servers
- **Linkup Server**: Provides web search capabilities and information retrieval
- **Memory Server**: Manages persistent memory and context for AI agents
- **Transport**: Uses SSE (Server-Sent Events) for real-time communication

### ACP Agents
- **CrewAI**: Multi-agent collaboration framework
- **SmolAgents**: Lightweight agent framework
- **Integration Layer**: Bridges MCP capabilities with ACP workflows

### Integration Points
- **MCP Protocol**: Standardized communication protocol
- **Tool Discovery**: Automatic tool registration and discovery
- **Context Management**: Shared context between components

## Data Flow

1. Editor requests information or processing
2. MCP servers provide tools and context
3. ACP agents process and generate responses
4. Results are returned to the editor