#!/usr/bin/env python3.10
"""
Setup script for ACP-MCP Hybrid System
Installs all required dependencies for the system to function properly.
"""

import subprocess
import sys
import os
from pathlib import Path

# Use Python 3.10 specifically for compatibility
PYTHON_EXECUTABLE = r"C:\\Users\\sahon\\acp-code\\venv310\\Scripts\\python.exe"

def install_package(package):
    """Install a single package using pip"""
    try:
        # Use Python 3.10 executable for installation
        result = subprocess.run([PYTHON_EXECUTABLE, "-m", "pip", "install", package], 
                               capture_output=True, text=True, check=True)
        print(f"✓ Successfully installed {package}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install {package}: {e.stderr}")
        return False

def main():
    print("Setting up ACP-MCP Hybrid System...")
    print("=" * 40)
    
    # Required packages for the system - adjusted for Python 3.10 compatibility
    required_packages = [
        "acp-sdk==0.0.6",  # Latest version compatible with Python 3.10
        "crewai",
        "smolagents", 
        "mcp",  # Changed from mcp-sdk to mcp
        "linkup-sdk",
        "llama-index",
        "duckduckgo-search",
        "ddgs",  # Added ddgs as alternative
        "pydantic>=2.0",
        "aiohttp",
        "toml",
        "ollama",
        "httpx",
        "anyio",
        "uvicorn",
        "fastapi",
        "llama-index-llms-ollama",  # Added for Ollama integration
        "llama-index-embeddings-fastembed",  # Added for embeddings
        "fastembed",  # Added for embedding support
        "neo4j"  # Added for agent memory database support
    ]
    
    print(f"Installing {len(required_packages)} required packages...\n")
    
    successful_installs = []
    failed_installs = []
    
    for package in required_packages:
        print(f"Installing {package}...")
        if install_package(package):
            successful_installs.append(package)
        else:
            failed_installs.append(package)
    
    print("\n" + "=" * 40)
    print("Installation Summary:")
    print(f"✓ Successful: {len(successful_installs)}")
    print(f"✗ Failed: {len(failed_installs)}")
    
    if successful_installs:
        print("\nSuccessfully installed packages:")
        for pkg in successful_installs:
            print(f"  - {pkg}")
    
    if failed_installs:
        print("\nFailed to install packages:")
        for pkg in failed_installs:
            print(f"  - {pkg}")
        print("\nPlease install these packages manually or check your environment.")
        return 1
    
    print("\n🎉 All dependencies installed successfully!")
    print("\nNext steps:")
    print("1. Make sure Ollama is running and required models are pulled")
    print("2. Set up your environment variables in .env file")
    print("3. Run 'python run_all_services.py' to start all services")
    print("4. Run 'python acp_client.py' to test the system")
    
    return 0

if __name__ == "__main__":
    exit(main())