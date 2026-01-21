# Getting Started

This guide will help you get started with the ACP-MCP Hybrid System quickly.

## Initial Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd acp-code
```

### 2. Install Dependencies
```bash
# Use the setup script to install all dependencies
python setup.py
```

### 3. Configure Environment Variables
Create a `.env` file in the project root:
```env
LINKUP_API_KEY=your_linkup_api_key_here
OPENAI_API_KEY=your_openai_api_key_here  # if using OpenAI models
OLLAMA_BASE_URL=http://localhost:11434
```

### 4. Start Ollama Server
```bash
# Make sure Ollama is running
ollama serve
```

In a separate terminal, pull the required model:
```bash
ollama pull llama3.2
```

## Starting the System

### Method 1: Start All Services
```bash
python run_all_services.py
```

### Method 2: Start Individual Servers
```bash
# Start Linkup MCP Server
cd cursor_linkup_mcp
python server.py

# Start Agent Memory MCP Server  
cd ../agent-with-mcp-memory
python server.py
```

### Method 3: Using the System Integration Script
```bash
python system_integration.py
```

## Editor Integration

### Cursor IDE Setup
1. Ensure the MCP configuration file is in the correct location:
   - `C:\Users\<username>\.cursor\mcp.json`

2. Restart Cursor IDE to pick up the configuration

3. MCP servers should appear in the sidebar under "Tools"

### Qoder Editor Setup
1. MCP configuration file should be at:
   - `C:\Users\<username>\AppData\Roaming\Qoder\SharedClientCache\mcp.json`

2. Restart Qoder Editor to load the configuration

## Basic Usage

### Using MCP Tools in Editor

#### Web Search
1. In your editor, access the MCP tools panel
2. Look for "web_search" tool
3. Enter your query and execute
4. Results will appear in the editor

#### Memory Operations
1. Access "memory_manage" tool
2. Specify operation (store, retrieve, delete)
3. Provide key/value as needed
4. Execute the operation

### Example Queries
- "Search for the latest developments in AI"
- "Find information about Python best practices"
- "Retrieve stored information about project X"

## Testing the System

### Run System Tests
```bash
python -m pytest test/system_tests.py
```

### Manual Testing
Try these example queries to test functionality:
- English: "What is artificial intelligence?"
- Bengali: "বাংলাদেশের রাজধানী কোন শহর?"
- Mixed: "Explain Python প্রোগ্রামিং"

## Browser-Based Testing

### Accessing Server Endpoints
- Linkup Server: http://localhost:8080 (when running in HTTP mode)
- Memory Server: http://localhost:8081 (when running in HTTP mode)

### Health Check
Visit the health endpoint to verify server status:
```
http://localhost:8080/health
```

## Troubleshooting

### Common Issues

#### Server Won't Start
- Check that required ports (8080, 8081) are not in use
- Verify Python 3.10 is being used
- Check that all dependencies are installed

#### Tools Not Appearing in Editor
- Verify MCP configuration files are in correct locations
- Restart the editor completely
- Check that MCP servers are running

#### Ollama Connection Issues
- Ensure Ollama server is running (`ollama serve`)
- Check that the model is downloaded (`ollama pull llama3.2`)
- Verify OLLAMA_HOST setting matches your Ollama server

### Log Files
Check log files in the `logs/` directory for detailed error information:
- `mcp_server.log` - MCP server logs
- `system_integration.log` - Integration process logs
- `error.log` - General error logs

## Next Steps

1. Explore advanced features in the [Advanced Usage](./advanced_usage.md) guide
2. Learn about available tools in the [API Documentation](../api/mcp_server_api.md)
3. Review troubleshooting tips in the [Troubleshooting](./troubleshooting.md) guide