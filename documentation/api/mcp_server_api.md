# MCP Server API Documentation

API documentation for the Model Context Protocol (MCP) servers.

## Linkup Server API

### Endpoints

#### `/tools/web_search`
- **Method**: POST
- **Description**: Performs web search for the given query
- **Request Body**:
```json
{
  "query": "string",
  "depth": "string (optional, default: 'standard')",
  "output_type": "string (optional, default: 'sourcedAnswer')"
}
```
- **Response**:
```json
{
  "results": "array of search results",
  "sources": "array of source URLs",
  "answer": "string (if output_type is 'sourcedAnswer')"
}
```

#### `/health`
- **Method**: GET
- **Description**: Checks server health status
- **Response**:
```json
{
  "status": "ok",
  "timestamp": "ISO 8601 timestamp",
  "version": "server version"
}
```

## Memory Server API

### Endpoints

#### `/tools/memory_manage`
- **Method**: POST
- **Description**: Manages memory operations (store, retrieve, delete)
- **Request Body**:
```json
{
  "operation": "string ('store', 'retrieve', 'delete')",
  "key": "string (for retrieve/delete)",
  "value": "string (for store)",
  "metadata": "object (optional)"
}
```
- **Response**:
```json
{
  "success": "boolean",
  "data": "stored/retrieved data",
  "message": "string (status message)"
}
```

## Protocol Specifications

### MCP Protocol Version
- Current version: 1.0
- Compatible with MCP specification 1.0

### Authentication
- No authentication required for local development
- For production, configure API keys in environment variables

### Rate Limiting
- No rate limiting in development mode
- Production deployments should implement appropriate limits

## Error Handling

### Common Error Responses

#### 400 Bad Request
```json
{
  "error": "bad_request",
  "message": "string",
  "details": "object (optional)"
}
```

#### 500 Internal Server Error
```json
{
  "error": "internal_error",
  "message": "string"
}
```

## Configuration Options

### Environment Variables
- `OLLAMA_MODEL`: Specifies the Ollama model to use (default: "llama3.2")
- `OLLAMA_HOST`: Ollama server host (default: "http://localhost:11434")
- `EMBEDDING_MODEL`: Embedding model for RAG (default: "BAAI/bge-small-en-v1.5")
- `PYTHONPATH`: Python path configuration

### Server Settings
- Port: 8080 (Linkup Server), 8081 (Memory Server)
- Transport: SSE (Server-Sent Events)
- Timeout: 60 seconds (default)