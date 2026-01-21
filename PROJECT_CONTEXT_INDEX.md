# ACP-MCP Hybrid System - Project Context Index

## Overview
This document serves as an index and contextual reference for the ACP-MCP Hybrid System, detailing the architecture, components, and integration points.

## System Architecture

### Core Components
1. **ACP Servers (Agent Communication Protocol)**
   - crew_acp_server.py (Port 8000): Research Drafter Agent
   - smolagents_acp_server.py (Port 8001): Research Verifier Agent

2. **MCP Servers (Model Context Protocol)**
   - cursor_linkup_mcp/server.py (Port 8002): Linkup MCP Server with web search and RAG capabilities
   - agent-with-mcp-memory/server.py (Port 8004): Agent Memory Server with persistent storage
   - chat-with-code/app.py (Port 8003): Code assistance server

### Agent Types
1. **CrewAI Agent**: Used in crew_acp_server.py for research drafting
2. **Smolagents Agent**: Used in smolagents_acp_server.py for research verification
3. **Memory Agent**: Used in agent-with-mcp-memory for persistent data storage

## Communication Protocols

### ACP (Agent Communication Protocol)
- Uses SSE (Server-Sent Events) transport
- Enables communication between client and ACP servers
- Port range: 8000-8001

### MCP (Model Context Protocol)
- Enables integration with AI models and external tools
- Supports stdio and HTTP transports
- Port range: 8002-8004

## Key Dependencies
- acp-sdk: Agent Communication Protocol SDK
- mcp: Model Context Protocol framework
- crewai: Multi-agent framework
- smolagents: Lightweight agent framework
- linkup-sdk: Web search and RAG capabilities
- llama-index: Retrieval-Augmented Generation
- neo4j: Graph database for agent memory

## Environment Configuration
- Main .env file contains API keys and base URLs
- MCP configuration in mcp_config.toml
- Per-service .env.example files in respective directories

## Data Flow
1. Client sends request to crew_acp_server (research_drafter)
2. Response sent to smolagents_acp_server (research_verifier) for verification
3. MCP tools (web_search, rag) accessed as needed
4. Persistent data stored via agent memory server

## Ports and Services
- Port 8000: CrewAI Research Drafter (ACP SSE)
- Port 8001: Smolagents Research Verifier (ACP SSE)
- Port 8002: Cursor Linkup MCP Server
- Port 8003: Chat with Code Server
- Port 8004: Agent Memory MCP Server

## Tool Capabilities
- Web Search: Access to live web data
- RAG (Retrieval Augmented Generation): Document-based Q&A
- Memory Storage: Persistent agent memory
- Code Assistance: Code analysis and generation