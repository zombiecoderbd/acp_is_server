# Agent Metadata Structure

Every agent in our system must follow this metadata structure for consistency and interoperability.

## Standard Metadata Fields
- **id**: Unique identifier for the agent (e.g., `bengali-nlp-001`).
- **name**: Display name of the agent.
- **version**: Current version of the agent logic.
- **capabilities**: List of specialized tasks the agent can perform.
- **owner**: Organization or individual responsible for the agent.
- **contact**: Support contact information.
- **location**: Where the agent is running (e.g., `localhost:8002`).
- **services**: Collection of services that the agent provides or depends on.
- **mcp_config**: Configuration for MCP (Model Context Protocol) integration.

## Example Metadata
```json
{
  "agent_id": "bengali-nlp-001",
  "name": "Bengali NLP Specialist",
  "version": "1.0.0",
  "capabilities": ["translation", "sentiment-analysis"],
  "owner": "ZombieCoder",
  "location": "http://127.0.0.1:8002",
  "services": {
    "service_name": {
      "name": "Service Display Name",
      "port": 8000,
      "endpoint": "http://localhost:8000/sse",
      "capabilities": ["capability1", "capability2"]
    }
  },
  "mcp_config": {
    "component_name": {
      "path": "./path/to/component",
      "port": 8002,
      "capabilities": ["capability1", "capability2"]
    }
  }
}
```

## System Identity Configuration

For the Qoder-Cursor MCP Integration system, the identity is defined in [identity.json](identity.json). This file contains all the necessary information about the services, their endpoints, and capabilities.
