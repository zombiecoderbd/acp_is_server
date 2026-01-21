# Setup Guide

Step-by-step installation guide for the ACP-MCP Hybrid System.

## Pre-Installation Checklist

Before starting the installation, verify:

- [ ] Python 3.10.x is installed and accessible
- [ ] Git is installed and accessible
- [ ] Ollama is installed and running
- [ ] Required models are pulled (`ollama pull llama3.2`)
- [ ] Sufficient disk space (at least 5GB available)
- [ ] Administrative privileges (if needed on Windows)
- [ ] Internet connectivity for package downloads

## Installation Steps

### Step 1: Clone the Repository

```bash
# Clone the repository
git clone <repository-url>
cd acp-code
```

### Step 2: Install Dependencies

The system includes a setup script that handles all dependency installations:

```bash
# Run the setup script
python setup.py
```

This will install all required packages including:
- acp-sdk==0.0.6
- crewai
- smolagents
- mcp
- linkup-sdk
- llama-index
- duckduckgo-search
- ddgs
- pydantic>=2.0
- aiohttp
- toml
- ollama
- httpx
- anyio
- uvicorn
- fastapi
- llama-index-llms-ollama
- llama-index-embeddings-fastembed
- fastembed

### Step 3: Configure Environment Variables

Create a `.env` file in the project root with required configurations:

```env
# MCP Server Configuration
LINKUP_API_KEY=your_linkup_api_key_here
OPENAI_API_KEY=your_openai_api_key_here  # if using OpenAI models
OLLAMA_BASE_URL=http://localhost:11434

# Ollama Configuration
OLLAMA_MODEL=llama3.2
OLLAMA_HOST=http://localhost:11434
EMBEDDING_MODEL=BAAI/bge-small-en-v1.5

# Python Path Configuration
PYTHONPATH=C:\Users\<username>\acp-code
```

### Step 4: Configure MCP Servers

The system automatically configures MCP servers in the appropriate locations:

1. **Cursor IDE Configuration**:
   - File: `C:\Users\<username>\.cursor\mcp.json`
   - Contains configurations for both Linkup and Agent Memory servers

2. **Qoder Editor Configuration**:
   - File: `C:\Users\<username>\AppData\Roaming\Qoder\SharedClientCache\mcp.json`
   - Contains configurations for both Linkup and Agent Memory servers

### Step 5: Start Ollama Server

```bash
# Start Ollama server in a separate terminal
ollama serve
```

In another terminal, pull the required model:
```bash
ollama pull llama3.2
```

## Post-Installation Verification

### Verify Installation

Run the system test suite to verify all components are working:

```bash
# Run system tests
python -m pytest test/system/system_test_suite.py

# Or run the comprehensive test
python test/system/system_test_suite.py
```

### Manual Verification

1. **Check Dependencies**:
```bash
python -c "import crewai, smolagents, mcp, linkup; print('Core dependencies OK')"
python -c "from llama_index.llms.ollama import Ollama; print('Llama Index OK')"
python -c "from cursor_linkup_mcp.rag import RAGWorkflow; print('RAG OK')"
```

2. **Check Server Startup**:
```bash
# Test Linkup server startup
cd cursor_linkup_mcp
python server.py --help  # Should show available options
cd ..

# Test Memory server startup
cd agent-with-mcp-memory
python server.py --help  # Should show available options
cd ..
```

## Common Installation Issues

### Python Version Issues
**Issue**: Dependencies not installing correctly
**Solution**: Ensure using Python 3.10 specifically:
```bash
python3.10 setup.py  # On systems with multiple Python versions
```

### Permission Issues
**Issue**: Cannot install packages or create files
**Solution**: Run with elevated privileges:
- Windows: Run Command Prompt as Administrator
- macOS/Linux: Use sudo if necessary

### Network Issues
**Issue**: Package downloads failing
**Solution**: Check firewall/proxy settings and ensure internet access

### Port Conflicts
**Issue**: Servers cannot start due to port conflicts
**Solution**: Check if ports 8080, 8081, or 11434 are in use:
```bash
netstat -an | findstr ":8080\|:8081\|:11434"  # Windows
```

## Starting the System

### Method 1: Run All Services
```bash
python run_all_services.py
```

### Method 2: System Integration Script
```bash
python system_integration.py
```

### Method 3: Individual Servers
```bash
# Linkup Server (in separate terminal)
cd cursor_linkup_mcp
python server.py

# Agent Memory Server (in separate terminal)
cd agent-with-mcp-memory
python server.py
```

## Next Steps

1. **Configure Editor Integration**: Restart your editor to load MCP configurations
2. **Test Functionality**: Try running sample queries to verify system operation
3. **Customize Configuration**: Adjust settings in `.env` file as needed
4. **Review Documentation**: Check the usage guides in the documentation folder