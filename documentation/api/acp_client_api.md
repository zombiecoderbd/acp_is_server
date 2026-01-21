# ACP Client API Documentation

API documentation for the Advanced Computer Programming (ACP) clients.

## Overview

The ACP Client API provides interfaces for interacting with ACP agents and managing workflows. This API works in conjunction with the MCP server APIs to provide comprehensive AI capabilities.

## CrewAI Server API

### Endpoints

#### `/workflow/run`
- **Method**: POST
- **Description**: Executes a crew workflow with given tasks
- **Request Body**:
```json
{
  "tasks": ["task1", "task2", "task3"],
  "agents": ["agent1", "agent2"],
  "configuration": {}
}
```
- **Response**:
```json
{
  "result": "execution result",
  "status": "completed/pending/error",
  "execution_time": "duration in seconds"
}
```

#### `/agents/status`
- **Method**: GET
- **Description**: Gets status of all available agents
- **Response**:
```json
{
  "agents": [
    {
      "name": "string",
      "status": "active/inactive/busy",
      "capabilities": ["capability1", "capability2"]
    }
  ]
}
```

## SmolAgents Server API

### Endpoints

#### `/agent/process`
- **Method**: POST
- **Description**: Processes a request with lightweight agents
- **Request Body**:
```json
{
  "input": "string",
  "agent_type": "string",
  "parameters": {}
}
```
- **Response**:
```json
{
  "output": "processed result",
  "agent_used": "string",
  "processing_time": "duration"
}
```

## Integration API

### Endpoints

#### `/integration/mcp-tools`
- **Method**: GET
- **Description**: Lists available MCP tools from connected servers
- **Response**:
```json
{
  "tools": [
    {
      "name": "tool name",
      "description": "tool description",
      "parameters": {},
      "server": "source server"
    }
  ]
}
```

#### `/integration/execute`
- **Method**: POST
- **Description**: Executes a tool from an MCP server
- **Request Body**:
```json
{
  "tool_name": "string",
  "parameters": {},
  "server": "string"
}
```
- **Response**:
```json
{
  "result": "execution result",
  "server": "executing server",
  "execution_time": "duration"
}
```

## Configuration Options

### Environment Variables
- `CREW_SERVER_PORT`: Port for CrewAI server (default: 8000)
- `SMOLAGENTS_SERVER_PORT`: Port for SmolAgents server (default: 8001)
- `ACP_TIMEOUT`: Request timeout (default: 60 seconds)

### Authentication
- Basic authentication for production environments
- Token-based authentication available

## Error Handling

### Common Error Responses

#### 400 Bad Request
```json
{
  "error": "invalid_input",
  "message": "string",
  "details": "object (optional)"
}
```

#### 500 Internal Server Error
```json
{
  "error": "internal_error",
  "message": "string",
  "traceback": "string (production hidden)"
}
```

#### 503 Service Unavailable
```json
{
  "error": "service_unavailable",
  "message": "Service temporarily unavailable",
  "retry_after": "seconds to wait"
}
```