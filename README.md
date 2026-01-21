# Qoder-Cursor MCP Integration System

This is a comprehensive hybrid system that integrates ACP (Agent Communication Protocol) and MCP (Model Context Protocol) to create a powerful multi-agent workflow environment.

## System Overview

The system consists of multiple interconnected services:

- **CrewAI Research Drafter** (Port 8000): Creates initial research summaries
- **Smolagents Research Verifier** (Port 8001): Fact-checks and verifies summaries
- **Cursor Linkup MCP** (Port 8002): Provides editor integration and web search
- **Chat with Code** (Port 8003): Offers code assistance and document retrieval
- **Agent Memory MCP** (Port 8004): Handles persistent storage and memory management

## Identity Configuration

The system identity is defined in [identity.json](identity.json) which contains all service configurations and capabilities.

## MCP Configuration

The MCP integration is configured in [mcp_config.toml](mcp_config.toml) which defines all MCP components and their capabilities.

## Setup Instructions

1. **Install Dependencies:**
   ```bash
   pip install acp crewai smolagents mcp linkup llama-index duckduckgo-search
   ```

2. **Environment Setup:**
   Make sure to set up your environment variables in a `.env` file:
   ```bash
   LINKUP_API_KEY=your_linkup_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   OLLAMA_BASE_URL=http://localhost:11434
   ```

3. **Start Services Individually:**
   ```bash
   # Terminal 1: Start CrewAI server
   python crew_acp_server.py --sse
   
   # Terminal 2: Start Smolagents server
   python smolagents_acp_server.py --sse
   
   # Terminal 3: Start Cursor Linkup MCP
   python cursor_linkup_mcp/server.py
   
   # Terminal 4: Start Agent Memory MCP
   python agent-with-mcp-memory/server.py --sse
   ```

4. **Or Run All Services:**
   ```bash
   python run_all_services.py
   ```

5. **Run the Client:**
   ```bash
   python acp_client.py
   ```

## Testing

Run the system tests to verify everything is working:
```bash
python test_services.py
```

## Architecture

The system follows a microservices architecture where each component serves a specific purpose:

- **ACP Services**: Handle agent communication and workflows
- **MCP Components**: Provide context and tools for AI models
- **Identity Management**: Centralized service discovery and configuration
- **Integration Layer**: Connects all components seamlessly

## Features

- Multi-framework agent support (CrewAI, Smolagents)
- Real-time web search and fact-checking
- Persistent memory and context management
- Editor integration via MCP
- Scalable microservices architecture
- Comprehensive configuration management

## Troubleshooting

- Ensure Ollama is running and the required models are downloaded
- Check that all required ports (8000-8004) are available
- Verify environment variables are properly set
- Confirm all dependencies are installed# acp_is_server
