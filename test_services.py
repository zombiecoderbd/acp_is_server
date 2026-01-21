#!/usr/bin/env python3
"""
Service Testing Script for ACP-MCP Hybrid System
This script tests each service individually to ensure they're working properly.
"""

import asyncio
import aiohttp
import subprocess
import sys
import time
from pathlib import Path
import json

async def test_endpoint(endpoint_url, timeout=10):
    """Test if an endpoint is responding"""
    try:
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout)) as session:
            async with session.get(endpoint_url) as response:
                return response.status
    except Exception as e:
        print(f"Error connecting to {endpoint_url}: {str(e)}")
        return None

def test_service_startup(service_name, script_path, port, transport="sse"):
    """Test if a service starts without errors"""
    print(f"\nTesting {service_name} startup...")
    
    try:
        # Start the service in a subprocess
        cmd = [sys.executable, script_path, f"--{transport}"] if transport == "sse" else [sys.executable, script_path]
        
        print(f"Running command: {' '.join(cmd)}")
        
        # Run for a short period to check if it starts successfully
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait a bit to see if there are immediate errors
        time.sleep(3)
        
        # Check if process is still running (good sign)
        if process.poll() is None:
            print(f"✓ {service_name} started successfully on port {port}")
            process.terminate()  # Terminate the process
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
            return True
        else:
            # Process has exited, check the error
            _, stderr = process.communicate()
            print(f"✗ {service_name} failed to start: {stderr}")
            return False
            
    except Exception as e:
        print(f"✗ Error testing {service_name}: {str(e)}")
        return False

async def run_comprehensive_tests():
    """Run comprehensive tests on all services"""
    print("Starting comprehensive service tests...")
    
    # Test endpoints if they're running
    endpoints_to_test = [
        ("CrewAI Server", "http://localhost:8000/health"),
        ("Smolagents Server", "http://localhost:8001/health"),
        ("CrewAI SSE Endpoint", "http://localhost:8000/sse"),
        ("Smolagents SSE Endpoint", "http://localhost:8001/sse"),
    ]
    
    print("\nTesting endpoints (make sure services are running):")
    for name, url in endpoints_to_test:
        status = await test_endpoint(url, timeout=5)
        if status:
            print(f"✓ {name} responded with status {status}")
        else:
            print(f"- {name} not accessible (expected if services aren't running)")
    
    # Test service startups
    services_to_test = [
        ("CrewAI Server", "crew_acp_server.py", 8000, "sse"),
        ("Smolagents Server", "smolagents_acp_server.py", 8001, "sse"),
        ("Cursor Linkup MCP", "cursor_linkup_mcp/server.py", 8080, "stdio"),
        ("Agent Memory MCP", "agent-with-mcp-memory/server.py", 8080, "sse"),
    ]
    
    print("\nTesting service startups:")
    results = {}
    for service_name, script_path, port, transport in services_to_test:
        results[service_name] = test_service_startup(
            service_name, 
            script_path, 
            port, 
            transport
        )
    
    print("\nTest Results Summary:")
    for service, result in results.items():
        status = "PASS" if result else "FAIL"
        print(f"- {service}: {status}")
    
    # Load and validate identity.json
    print("\nValidating identity.json...")
    try:
        with open("identity.json", "r") as f:
            identity_data = json.load(f)
        
        required_fields = ["agent_id", "name", "version", "capabilities", "owner", "location"]
        missing_fields = [field for field in required_fields if field not in identity_data]
        
        if not missing_fields:
            print("✓ identity.json is valid and contains all required fields")
        else:
            print(f"✗ identity.json missing fields: {missing_fields}")
            
        # Validate services section
        if "services" in identity_data:
            print(f"✓ identity.json contains {len(identity_data['services'])} services")
        else:
            print("✗ identity.json missing services section")
            
    except FileNotFoundError:
        print("✗ identity.json file not found")
    except json.JSONDecodeError:
        print("✗ identity.json is not valid JSON")
    except Exception as e:
        print(f"✗ Error validating identity.json: {str(e)}")
    
    # Validate mcp_config.toml
    print("\nValidating mcp_config.toml...")
    try:
        import tomllib  # Python 3.11+
    except ImportError:
        try:
            import toml  # External toml package
        except ImportError:
            print("? Cannot validate TOML file - toml package not available")
            return
    
    try:
        with open("mcp_config.toml", "rb") as f:
            if 'tomllib' in sys.modules:
                config_data = tomllib.load(f)
            else:
                config_data = toml.load(f)
        
        print("✓ mcp_config.toml is valid")
        
        # Check for required sections
        required_sections = ["cursor_linkup_mcp", "chat_with_code", "agent_memory", 
                           "crew_acp_server", "smolagents_acp_server", "global"]
        present_sections = [section for section in required_sections if section in config_data]
        
        print(f"✓ mcp_config.toml contains {len(present_sections)}/{len(required_sections)} required sections")
        
    except FileNotFoundError:
        print("✗ mcp_config.toml file not found")
    except Exception as e:
        print(f"✗ Error validating mcp_config.toml: {str(e)}")

if __name__ == "__main__":
    print("ACP-MCP Hybrid System Service Tester")
    print("=" * 40)
    
    asyncio.run(run_comprehensive_tests())
    
    print("\nService testing completed!")