#!/usr/bin/env python3
"""
Script to start the ACP-MCP Admin Panel
This starts the admin panel server which serves the UI and provides APIs
"""

import subprocess
import sys
import time
import webbrowser
import threading

def start_admin_panel():
    """Start the admin panel server"""
    print("Starting ACP-MCP Admin Panel Server...")
    print("This will serve the admin UI and API endpoints")
    
    # Start the admin server
    admin_proc = subprocess.Popen([
        sys.executable, 
        "admin_server.py"
    ])
    
    print("\nAdmin Panel is now running!")
    print("Access the admin panel at: http://localhost:8090/admin/")
    print("API endpoints available at: http://localhost:8090/api/")
    print("\nPress Ctrl+C to stop the admin server")
    
    try:
        # Open the admin panel in the default browser
        time.sleep(3)  # Wait for server to start
        print("\nOpening admin panel in your default browser...")
        webbrowser.open("http://localhost:8090/admin/")
        
        # Keep the server running
        admin_proc.wait()
    except KeyboardInterrupt:
        print("\nStopping admin server...")
        admin_proc.terminate()
        try:
            admin_proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            admin_proc.kill()
        print("Admin server stopped.")
        
if __name__ == "__main__":
    start_admin_panel()