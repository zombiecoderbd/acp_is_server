# Troubleshooting

Common issues and solutions for the ACP-MCP Hybrid System.

## Common Installation Issues

### Dependency Installation Failures

**Issue**: Some packages fail to install during setup
**Solution**: 
1. Verify Python 3.10 is being used
2. Update pip: `python -m pip install --upgrade pip`
3. Install packages individually if needed
4. Check for conflicting packages

**Issue**: acp-sdk installation fails
**Solution**: Ensure using Python 3.10 and install the compatible version (0.0.6)

### Environment Configuration

**Issue**: MCP servers not appearing in editor
**Solution**:
1. Verify MCP configuration files exist in correct locations:
   - `C:\Users\<username>\.cursor\mcp.json`
   - `C:\Users\<username>\AppData\Roaming\Qoder\SharedClientCache\mcp.json`
2. Restart the editor completely
3. Check that servers are running
4. Verify configuration file syntax

## Server Issues

### Server Startup Problems

**Issue**: Linkup server fails to start
**Solution**:
1. Check that Linkup API key is configured in `.env`
2. Verify network connectivity
3. Check that required dependencies are installed
4. Review server logs in `logs/` directory

**Issue**: Agent Memory server fails to start
**Solution**:
1. Verify the server file syntax
2. Check for port conflicts (default: 8081)
3. Ensure required dependencies are available
4. Look for error messages in console output

### Port Conflicts

**Issue**: Server won't start due to port being in use
**Solution**:
1. Check what's using the port:
   ```bash
   netstat -an | findstr ":8080\|:8081\|:11434"  # Windows
   ```
2. Terminate the conflicting process or change server port
3. Update MCP configuration files if changing ports

## API and Tool Issues

### Tool Execution Problems

**Issue**: Web search tool returns errors
**Solution**:
1. Verify Linkup API key is set in environment
2. Check internet connectivity
3. Ensure the API key has proper permissions
4. Review rate limits for the API

**Issue**: RAG tool not responding
**Solution**:
1. Check that documents are properly placed in `data/` directory
2. Verify the RAG workflow initializes correctly
3. Check that embedding model is available
4. Review the logs for specific error messages

### HTTP Endpoint Issues

**Issue**: Health check endpoints not responding
**Solution**:
1. Ensure servers are running in HTTP mode (`--http` flag)
2. Check firewall settings allow local connections
3. Verify correct port numbers (8080 for Linkup, 8081 for Memory)
4. Check that FastAPI dependencies are installed

## Performance Issues

### Slow Response Times

**Issue**: Tools taking too long to respond
**Solution**:
1. Check Ollama server performance
2. Verify network connectivity for external APIs
3. Monitor system resources (CPU, memory)
4. Consider optimizing document sizes for RAG

### High Resource Usage

**Issue**: High memory or CPU usage
**Solution**:
1. Monitor which processes are consuming resources
2. Check for memory leaks in long-running operations
3. Optimize document processing for RAG workflows
4. Consider adjusting batch sizes for operations

## Editor Integration Issues

### MCP Tools Not Appearing

**Issue**: Tools don't show up in editor MCP panel
**Solution**:
1. Restart the editor completely
2. Verify MCP server is running
3. Check editor MCP extension is installed and enabled
4. Review MCP configuration file for syntax errors

### Tool Execution Failures

**Issue**: Tools appear but fail when executed
**Solution**:
1. Check server logs for error details
2. Verify tool parameters are correctly formatted
3. Ensure proper authentication for external services
4. Test tools directly via API if possible

## Network and Connectivity

### API Connection Issues

**Issue**: Cannot connect to external APIs
**Solution**:
1. Verify API keys are correctly configured
2. Check firewall and proxy settings
3. Ensure internet connectivity
4. Test API access independently

### Localhost Connection Problems

**Issue**: Cannot connect to local servers
**Solution**:
1. Check that servers are running
2. Verify correct host and port settings
3. Check firewall settings for localhost access
4. Ensure no other processes are using the same ports

## Log Analysis

### Reading Logs

Log files are located in the `logs/` directory:
- `mcp_server.log` - MCP server activity
- `system_integration.log` - Integration process logs
- `system_test.log` - System test execution
- `browser_test.log` - Browser test execution

### Common Log Messages

**Error**: "Could not connect to server"
- Usually indicates server not running or port issue

**Error**: "Authentication failed"
- Typically API key or credentials issue

**Error**: "Timeout exceeded"
- Often network connectivity or performance issue

## Diagnostic Commands

### Server Health Check
```bash
# Check if servers are running
python -c "import psutil; [print(p.info) for p in psutil.process_iter(['pid', 'name', 'cmdline']) if 'server.py' in str(p.info.get('cmdline', ''))]"
```

### Dependency Verification
```bash
# Verify key dependencies
python -c "import crewai, smolagents, mcp, linkup; print('Core dependencies OK')"
python -c "from llama_index.llms.ollama import Ollama; print('Llama Index OK')"
```

### Network Connectivity
```bash
# Test external API access (requires requests)
python -c "import requests; print('Internet access:', requests.get('https://httpbin.org/ip', timeout=5).status_code == 200)"
```

## When to Seek Help

Contact support or community if you encounter:
- Persistent installation failures
- Recurring crashes or instability
- Security-related concerns
- Issues not covered in this guide

Provide the following when seeking help:
1. Exact error messages
2. System configuration details
3. Steps to reproduce the issue
4. Relevant log file entries
5. Any recent changes made to the system

## Prevention Tips

- Regularly backup configuration files
- Keep system dependencies updated
- Monitor resource usage during heavy operations
- Test system functionality periodically
- Maintain secure API key practices