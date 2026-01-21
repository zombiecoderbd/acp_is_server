# Tool Definitions

Documentation for all available MCP tools in the ACP-MCP Hybrid System.

## Overview

The system provides various tools through MCP servers that can be used by editors and AI agents. This document describes all available tools and their specifications.

## Linkup Server Tools

### web_search
- **Purpose**: Perform web searches and retrieve information
- **Parameters**:
  - `query` (string, required): The search query
  - `depth` (string, optional): Search depth ("standard" or "deep", default: "standard")
  - `output_type` (string, optional): Output format ("searchResults", "sourcedAnswer", or "structured", default: "sourcedAnswer")
  - `structured_output_schema` (object, optional): Schema for structured output
- **Returns**: Search results with sources and/or answers
- **Usage Example**:
```json
{
  "query": "Latest developments in AI",
  "depth": "standard",
  "output_type": "sourcedAnswer"
}
```

### rag (Retrieval Augmented Generation)
- **Purpose**: Use RAG workflow to answer queries using local documents
- **Parameters**:
  - `query` (string, required): The query to answer
- **Returns**: Generated response based on indexed documents
- **Usage Example**:
```json
{
  "query": "How was DeepSeekR1 trained?"
}
```

## Agent Memory Server Tools

### memory_manage
- **Purpose**: Manage persistent memory and context
- **Parameters**:
  - `operation` (string, required): Operation type ("store", "retrieve", "delete")
  - `key` (string, required for retrieve/delete): Identifier for memory entry
  - `value` (string, required for store): Value to store
  - `metadata` (object, optional): Additional metadata
- **Returns**: Operation result and data
- **Usage Example**:
```json
{
  "operation": "store",
  "key": "project-context",
  "value": "Current project involves AI research...",
  "metadata": {"timestamp": "2024-01-21", "type": "context"}
}
```

## Tool Integration

### Editor Integration
Tools are automatically discovered by MCP-compatible editors through the MCP protocol. Editors can access these tools through their integrated tool panels.

### Parameter Validation
All tools perform parameter validation to ensure correct input types and values.

### Error Handling
- Network errors are caught and reported appropriately
- Invalid parameters return descriptive error messages
- Rate limiting is handled automatically

## Performance Characteristics

### Response Times
- `web_search`: Varies based on query complexity and network speed (typically 1-10 seconds)
- `rag`: Depends on document indexing and query complexity (typically 2-15 seconds)
- `memory_manage`: Fast operations (typically < 1 second)

### Resource Usage
- Tools are designed to be memory efficient
- Network usage depends on external API calls
- CPU usage is minimal for processing

## Security Considerations

### API Keys
- External API keys are managed through environment variables
- Keys are not exposed through tool responses
- Secure credential management is implemented

### Data Privacy
- Local document processing keeps sensitive data on premises
- External searches comply with privacy policies
- Memory storage is encrypted at rest

## Troubleshooting

### Common Issues
- **API Key Errors**: Ensure LINKUP_API_KEY is set in environment
- **Network Issues**: Verify internet connectivity for external searches
- **Memory Issues**: Check available disk space for RAG operations

### Logging
Tool operations are logged for debugging and monitoring purposes. Check log files in the `logs/` directory for detailed information.