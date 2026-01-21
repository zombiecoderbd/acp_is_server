#!/usr/bin/env python3
"""
Quick Start Script for ACP-MCP Hybrid System
This script provides a simple way to start the entire system.
"""

import subprocess
import sys
import os
import time
import signal
from pathlib import Path

def check_ollama_running():
    """Check if Ollama is running"""
    try:
        import ollama
        # Try to list models to verify Ollama is running
        ollama.list()
        return True
    except:
        return False

def start_crew_server():
    """Start the CrewAI server"""
    print("Starting CrewAI Research Drafter (Port 8000)...")
    cmd = [sys.executable, "crew_acp_server.py", "--sse"]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    
    # Print output in a separate thread
    import threading
    def print_output():
        for line in process.stdout:
            print(f"[CrewAI] {line.strip()}")
    
    output_thread = threading.Thread(target=print_output, daemon=True)
    output_thread.start()
    
    return process

def start_smolagents_server():
    """Start the Smolagents server"""
    print("Starting Smolagents Research Verifier (Port 8001)...")
    cmd = [sys.executable, "smolagents_acp_server.py", "--sse"]
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    
    # Print output in a separate thread
    import threading
    def print_output():
        for line in process.stdout:
            print(f"[Smolagents] {line.strip()}")
    
    output_thread = threading.Thread(target=print_output, daemon=True)
    output_thread.start()
    
    return process

def main():
    print("Qoder-Cursor MCP Integration System - Quick Start")
    print("=" * 50)
    
    # Check if Ollama is running
    print("Checking Ollama status...")
    if not check_ollama_running():
        print("⚠️  Warning: Ollama doesn't appear to be running!")
        print("Please start Ollama before proceeding:")
        print("  - Run 'ollama serve' in a separate terminal")
        print("  - Make sure required models are pulled (e.g., 'ollama pull qwen2.5-coder:1.5b')")
        response = input("Continue anyway? (y/n): ")
        if response.lower() != 'y':
            print("Exiting...")
            return
    
    print("\nStarting system services...")
    
    # Start servers
    processes = []
    
    try:
        crew_process = start_crew_server()
        processes.append(crew_process)
        time.sleep(2)  # Give it time to start
        
        smolagents_process = start_smolagents_server()
        processes.append(smolagents_process)
        time.sleep(2)  # Give it time to start
        
        print("\n✅ All services started successfully!")
        print("\nService Status:")
        print("- CrewAI Research Drafter: Running on port 8000")
        print("- Smolagents Research Verifier: Running on port 8001")
        print("\nTo test the system, run: python acp_client.py")
        print("To stop all services, press Ctrl+C")
        
        # Keep the script running
        def signal_handler(sig, frame):
            print("\n\nShutting down services...")
            for proc in processes:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
            print("All services stopped. Goodbye!")
            sys.exit(0)
        
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)
        
        # Wait indefinitely
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\nShutting down services...")
        for proc in processes:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
        print("All services stopped. Goodbye!")

if __name__ == "__main__":
    main()