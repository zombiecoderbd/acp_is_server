#!/usr/bin/env python3
"""
System Service Runner for ACP-MCP Hybrid System
This script runs all services in the system and manages their lifecycle.
"""

import asyncio
import subprocess
import sys
import os
import signal
from pathlib import Path
import threading
import time
from typing import Dict, List, Optional

class ServiceManager:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.services = {}
        self.processes = {}
        self.setup_services()
        
    def setup_services(self):
        """Define all services in the system"""
        python_executable = sys.executable
        
        self.services = {
            "crew_server": {
                "name": "CrewAI Research Drafter",
                "cmd": [python_executable, str(self.project_root / "crew_acp_server.py"), "--sse"],
                "port": 8000,
                "endpoint": "http://localhost:8000/sse"
            },
            "smolagents_server": {
                "name": "Smolagents Research Verifier", 
                "cmd": [python_executable, str(self.project_root / "smolagents_acp_server.py"), "--sse"],
                "port": 8001,
                "endpoint": "http://localhost:8001/sse"
            },
            "cursor_linkup": {
                "name": "Cursor Linkup MCP",
                "cmd": [python_executable, str(self.project_root / "cursor_linkup_mcp/server.py")],
                "port": 8002,
                "endpoint": "http://localhost:8002"
            },
            "chat_with_code": {
                "name": "Chat with Code",
                "cmd": [python_executable, str(self.project_root / "chat-with-code/app.py")],
                "port": 8003,
                "endpoint": "http://localhost:8003"
            },
            "agent_memory": {
                "name": "Agent Memory",
                "cmd": [python_executable, str(self.project_root / "agent-with-mcp-memory/server.py")],
                "port": 8004,
                "endpoint": "http://localhost:8004"
            }
        }
        
    def start_service(self, service_name: str) -> Optional[subprocess.Popen]:
        """Start a single service"""
        if service_name not in self.services:
            print(f"Service {service_name} not found")
            return None
            
        service_info = self.services[service_name]
        cmd = service_info["cmd"]
        
        try:
            print(f"Starting {service_info['name']} on port {service_info['port']}...")
            process = subprocess.Popen(
                cmd,
                cwd=self.project_root,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            # Store the process
            self.processes[service_name] = process
            
            # Print output in a separate thread
            def print_output():
                for line in process.stdout:
                    print(f"[{service_name}] {line.strip()}")
                    
            output_thread = threading.Thread(target=print_output, daemon=True)
            output_thread.start()
            
            print(f"{service_info['name']} started successfully")
            return process
            
        except Exception as e:
            print(f"Failed to start {service_info['name']}: {str(e)}")
            return None
    
    def stop_service(self, service_name: str):
        """Stop a single service"""
        if service_name in self.processes:
            process = self.processes[service_name]
            try:
                process.terminate()
                process.wait(timeout=5)  # Wait up to 5 seconds
                print(f"{self.services[service_name]['name']} stopped")
            except subprocess.TimeoutExpired:
                process.kill()
                print(f"{self.services[service_name]['name']} forcefully killed")
            except Exception as e:
                print(f"Error stopping {self.services[service_name]['name']}: {str(e)}")
            finally:
                del self.processes[service_name]
    
    def start_all_services(self):
        """Start all services in sequence"""
        print("Starting all services...")
        for service_name in self.services:
            self.start_service(service_name)
            # Give each service a moment to start
            time.sleep(2)
        
        print("\nAll services started!")
        print("\nService endpoints:")
        for name, info in self.services.items():
            print(f"- {info['name']}: {info['endpoint']}")
    
    def stop_all_services(self):
        """Stop all services"""
        print("Stopping all services...")
        for service_name in list(self.processes.keys()):
            self.stop_service(service_name)
        print("All services stopped.")
    
    def monitor_services(self):
        """Monitor all services and restart if they crash"""
        while True:
            active_services = []
            for service_name, process in self.processes.items():
                if process.poll() is None:  # Process is still running
                    active_services.append(service_name)
                else:
                    print(f"Service {service_name} has crashed. Restarting...")
                    # Restart the service
                    self.start_service(service_name)
            
            if len(active_services) != len(self.processes):
                print(f"Active services: {len(active_services)}/{len(self.processes)}")
            
            time.sleep(5)  # Check every 5 seconds

def main():
    manager = ServiceManager()
    
    def signal_handler(sig, frame):
        print("\nShutting down all services...")
        manager.stop_all_services()
        sys.exit(0)
    
    # Register signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    print("ACP-MCP Hybrid System Service Manager")
    print("=" * 40)
    
    # Start all services
    manager.start_all_services()
    
    print("\nServices are running. Press Ctrl+C to stop.")
    
    try:
        # Monitor services in the main thread
        manager.monitor_services()
    except KeyboardInterrupt:
        signal_handler(None, None)

if __name__ == "__main__":
    main()