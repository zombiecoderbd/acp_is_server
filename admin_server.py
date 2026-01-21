#!/usr/bin/env python3
"""
Admin Panel Server for ACP-MCP Hybrid System
Serves the admin panel UI and provides dynamic endpoint information
"""

import asyncio
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
import uvicorn
import json
from pathlib import Path
import os

app = FastAPI(title="ACP-MCP Admin Panel", version="1.0.0")

# Mount the admin directory as static files
app.mount("/admin", StaticFiles(directory="admin", html=True), name="admin")

# Define known endpoints for the system
SYSTEM_ENDPOINTS = {
    "linkup_server": {
        "name": "Linkup MCP Server",
        "health_url": "http://localhost:8080/health",
        "web_search_url": "http://localhost:8080/tools/web_search",
        "port": 8080
    },
    "memory_server": {
        "name": "Agent Memory Server",
        "health_url": "http://localhost:8081/health",
        "web_search_url": "http://localhost:8081/tools/web_search",
        "port": 8081
    },
    "crew_server": {
        "name": "CrewAI Research Drafter",
        "health_url": "http://localhost:8000/sse",
        "port": 8000
    },
    "smolagents_server": {
        "name": "Smolagents Research Verifier",
        "health_url": "http://localhost:8001/sse",
        "port": 8001
    }
}

@app.get("/")
async def root():
    """Redirect to admin panel"""
    return HTMLResponse(content=f'<html><head><meta http-equiv="refresh" content="0; url=/admin/" /></head><body>Redirecting to admin panel...</body></html>')

@app.get("/api/endpoints")
async def get_endpoints():
    """Return dynamic endpoint information"""
    return JSONResponse(content=SYSTEM_ENDPOINTS)

@app.get("/api/status")
async def get_system_status():
    """Get overall system status"""
    import requests
    from datetime import datetime
    
    status_report = {
        "timestamp": datetime.now().isoformat(),
        "services": {}
    }
    
    # Check each service status
    for service_id, config in SYSTEM_ENDPOINTS.items():
        try:
            if "health_url" in config:
                # Attempt to reach the health endpoint
                response = requests.get(config["health_url"], timeout=30)
                status_report["services"][service_id] = {
                    "status": "healthy" if response.status_code == 200 else "unhealthy",
                    "status_code": response.status_code,
                    "response_time": response.elapsed.total_seconds() if hasattr(response, 'elapsed') else None
                }
            else:
                status_report["services"][service_id] = {
                    "status": "running",  # For SSE endpoints we assume running
                    "status_code": "N/A",
                    "response_time": None
                }
        except Exception as e:
            status_report["services"][service_id] = {
                "status": "unreachable",
                "error": str(e),
                "status_code": None,
                "response_time": None
            }
    
    return JSONResponse(content=status_report)

if __name__ == "__main__":
    # Start the admin server
    print("Starting ACP-MCP Admin Panel Server...")
    print("Admin panel available at: http://localhost:8090/admin/")
    print("API endpoints available at: http://localhost:8090/api/")
    uvicorn.run(app, host="0.0.0.0", port=8090)