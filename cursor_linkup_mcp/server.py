import asyncio
from dotenv import load_dotenv
from linkup import LinkupClient
from rag import RAGWorkflow
from mcp.server.fastmcp import FastMCP
from fastapi import FastAPI, HTTPException
import uvicorn
import json
from typing import Dict, Any
import os

load_dotenv()

mcp = FastMCP('linkup-server')
client = LinkupClient()
rag_workflow = RAGWorkflow()

# Create FastAPI app for HTTP endpoints
app = FastAPI(title="Linkup MCP Server", version="1.0.0")

@app.get("/health")
async def health_check():
    return {"status": "ok", "server": "linkup-server", "timestamp": asyncio.get_event_loop().time()}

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

@app.post("/tools/rag")
async def rag_api(request: Dict[str, Any]):
    query = request.get("query", "")
    response = await rag_workflow.query(query)
    return {"response": str(response), "query": query}

@mcp.tool()
def web_search(query: str) -> str:
    """Search the web for the given query."""
    search_response = client.search(
        query=query,
        depth="standard",  # "standard" or "deep"
        output_type="sourcedAnswer",  # "searchResults" or "sourcedAnswer" or "structured"
        structured_output_schema=None,  # must be filled if output_type is "structured"
    )
    return search_response

@mcp.tool()
async def rag(query: str) -> str:
    """Use a simple RAG workflow to answer queries using documents from data directory about Deep Seek"""
    response = await rag_workflow.query(query)
    return str(response)

if __name__ == "__main__":
    import sys
    # Check if running in HTTP mode or MCP mode
    if len(sys.argv) > 1 and sys.argv[1] == "--http":
        # Run as HTTP server for browser testing
        uvicorn.run(app, host="0.0.0.0", port=8080)
    else:
        # Run as MCP server
        asyncio.run(rag_workflow.ingest_documents("data"))
        mcp.run(transport="stdio")










