from dotenv import load_dotenv
from linkup import LinkupClient
from mcp.server.fastmcp import FastMCP
from fastapi import FastAPI
import uvicorn
import json
from typing import Dict, Any

load_dotenv()

mcp = FastMCP('agent-memory-server', port=8081)
client = LinkupClient()

# Create FastAPI app for HTTP endpoints
app = FastAPI(title="Agent Memory MCP Server", version="1.0.0")

@app.get("/health")
async def health_check():
    return {"status": "ok", "server": "agent-memory-server", "timestamp": "timestamp"}

@app.post("/tools/web_search")
async def web_search_api(request: Dict[str, Any]):
    query = request.get("query", "")
    depth = request.get("depth", "standard")
    output_type = request.get("output_type", "sourcedAnswer")
    
    search_response = client.search(
        query=query,
        depth=depth,
        output_type=output_type,
        structured_output_schema=None,
    )
    return {"results": search_response, "query": query}

@mcp.tool()
def web_search(query: str = "") -> str:
    """Search the web for the given query."""
    search_response = client.search(
        query=query,
        depth="standard",  # "standard" or "deep"
        output_type="sourcedAnswer",  # "searchResults" or "sourcedAnswer" or "structured"
        structured_output_schema=None,  # must be filled if output_type is "structured"
    )
    return str(search_response)

if __name__ == "__main__":
    import sys
    # Check if running in HTTP mode or MCP mode
    if len(sys.argv) > 1 and sys.argv[1] == "--http":
        # Run as HTTP server for browser testing
        uvicorn.run(app, host="0.0.0.0", port=8081)
    else:
        # Run as MCP server
        mcp.run(transport="sse")