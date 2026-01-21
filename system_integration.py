#!/usr/bin/env python3.10
"""
Master Integration Script for ACP-MCP Hybrid System
Integrates all MCP components with the existing ACP workflow
"""

import os
import sys
import subprocess
import asyncio
import json
from pathlib import Path
from typing import Dict, List, Any

# Use Python 3.10 specifically for compatibility
PYTHON_EXECUTABLE = r"C:\\Users\\sahon\\acp-code\\venv310\\Scripts\\python.exe"

class SystemIntegrator:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.mcp_components = {
            "cursor_linkup": self.project_root / "cursor_linkup_mcp",
            "chat_with_code": self.project_root / "chat-with-code",
            "agent_memory": self.project_root / "agent-with-mcp-memory"
        }
        self.acp_servers = {
            "crew_server": self.project_root / "crew_acp_server.py",
            "smolagents_server": self.project_root / "smolagents_acp_server.py"
        }
        
        # Load system identity configuration
        self.identity_config = self.load_identity_config()
        self.mcp_config = self.load_mcp_config()
    
    def load_identity_config(self) -> Dict[str, Any]:
        """Load the system identity configuration from identity.json"""
        identity_file = self.project_root / "identity.json"
        if identity_file.exists():
            with open(identity_file, 'r') as f:
                return json.load(f)
        else:
            print(f"Warning: {identity_file} not found")
            return {}
    
    def load_mcp_config(self) -> Dict[str, Any]:
        """Load the MCP configuration from mcp_config.toml"""
        mcp_config_file = self.project_root / "mcp_config.toml"
        try:
            import tomllib
            if mcp_config_file.exists():
                with open(mcp_config_file, 'rb') as f:
                    return tomllib.load(f)
            else:
                print(f"Warning: {mcp_config_file} not found")
                return {}
        except ImportError:
            try:
                import toml
                if mcp_config_file.exists():
                    with open(mcp_config_file, 'r') as f:
                        return toml.load(f)
                else:
                    print(f"Warning: {mcp_config_file} not found")
                    return {}
            except ImportError:
                print("Warning: Neither tomllib nor toml package available")
                return {}
    
    def get_service_status(self) -> Dict[str, Any]:
        """Get the status of all configured services"""
        status = {}
        
        # Check ACP services from identity config
        if "services" in self.identity_config:
            for service_name, service_info in self.identity_config["services"].items():
                status[service_name] = {
                    "name": service_info.get("name", "Unknown"),
                    "port": service_info.get("port", "Unknown"),
                    "endpoint": service_info.get("endpoint", "Unknown"),
                    "status": "configured"
                }
        
        # Check MCP services from mcp config
        for section_name, config in self.mcp_config.items():
            if isinstance(config, dict) and "enabled" in config and config["enabled"]:
                status[section_name] = {
                    "name": config.get("name", section_name),
                    "port": config.get("port", "Unknown"),
                    "path": config.get("path", "Unknown"),
                    "status": "configured"
                }
        
        return status
    
    def validate_system_setup(self) -> Dict[str, Any]:
        """Validate the entire system setup"""
        validation_report = {
            "identity_config_exists": bool(self.identity_config),
            "mcp_config_exists": bool(self.mcp_config),
            "dependency_status": self.check_dependencies(),
            "service_status": self.get_service_status(),
            "components_exist": {},
        }
        
        # Check if component directories/files exist
        for name, path in self.mcp_components.items():
            validation_report["components_exist"][name] = path.exists()
        
        for name, path in self.acp_servers.items():
            validation_report["components_exist"][name] = path.exists()
        
        return validation_report
        
    def install_missing_dependencies(self) -> Dict[str, Any]:
        """Install missing dependencies using pip"""
        import subprocess
        import sys
            
        deps_status = self.check_dependencies()
        missing_deps = [pkg for pkg, installed in deps_status.items() if not installed]
            
        if not missing_deps:
            print("All dependencies are already installed.")
            return {"success": True, "installed": [], "errors": []}
            
        print(f"Installing missing dependencies: {missing_deps}")
        installed = []
        errors = []
            
        for dep in missing_deps:
            try:
                result = subprocess.run([PYTHON_EXECUTABLE, "-m", "pip", "install", dep], 
                                       capture_output=True, text=True, check=True)
                print(f"Successfully installed {dep}")
                installed.append(dep)
            except subprocess.CalledProcessError as e:
                print(f"Failed to install {dep}: {e.stderr}")
                errors.append({"package": dep, "error": e.stderr})
            
        return {
            "success": len(errors) == 0,
            "installed": installed,
            "errors": errors
        }
         
    def check_dependencies(self) -> Dict[str, bool]:
        """Check if all required dependencies are installed"""
        required_packages = [
            "acp", "crewai", "smolagents", "mcp", "linkup",
            "llama_index", "duckduckgo_search", "ddgs", "pydantic"
        ]
        
        results = {}
        for package in required_packages:
            try:
                __import__(package.replace("-", "_"))
                results[package] = True
            except ImportError:
                results[package] = False
        
        # Check for additional required packages
        additional_packages = ["toml", "aiohttp", "linkup"]
        for package in additional_packages:
            try:
                __import__(package)
                results[package] = True
            except ImportError:
                results[package] = False
        
        return results
                
        return results
    
    def install_missing_dependencies(self):
        """Install missing dependencies for all components"""
        print("🔄 Installing missing dependencies...")
        
        # Install ACP system dependencies
        deps_commands = [
            [PYTHON_EXECUTABLE, "-m", "pip", "install", "acp-sdk"],
            [PYTHON_EXECUTABLE, "-m", "pip", "install", "crewai"],
            [PYTHON_EXECUTABLE, "-m", "pip", "install", "smolagents"],
            [PYTHON_EXECUTABLE, "-m", "pip", "install", "mcp[cli]"],
            [PYTHON_EXECUTABLE, "-m", "pip", "install", "linkup-sdk"],
            [PYTHON_EXECUTABLE, "-m", "pip", "install", "llama-index"],
            [PYTHON_EXECUTABLE, "-m", "pip", "install", "duckduckgo-search"],
            [PYTHON_EXECUTABLE, "-m", "pip", "install", "ddgs"]
        ]
        
        for cmd in deps_commands:
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, cwd=self.project_root)
                if result.returncode == 0:
                    print(f"✅ Installed: {' '.join(cmd[3:])}")
                else:
                    print(f"❌ Failed to install: {' '.join(cmd[3:])}")
            except Exception as e:
                print(f"❌ Error installing {' '.join(cmd[3:])}: {e}")
    
    def setup_environment_variables(self):
        """Setup environment variables for all components"""
        print("🔧 Setting up environment variables...")
        
        # Create .env file if it doesn't exist
        env_file = self.project_root / ".env"
        if not env_file.exists():
            with open(env_file, "w") as f:
                f.write("# MCP System Environment Variables\n")
                f.write("LINKUP_API_KEY=your_linkup_api_key_here\n")
                f.write("OPENAI_API_KEY=your_openai_api_key_here\n")
                f.write("OLLAMA_BASE_URL=http://localhost:11434\n")
            print("📝 Created .env file - please update with your actual API keys")
    
    def start_mcp_servers(self) -> List[subprocess.Popen]:
        """Start all MCP servers"""
        print("🚀 Starting MCP servers...")
        processes = []
        
        # Start Linkup MCP server
        try:
            linkup_process = subprocess.Popen([
                PYTHON_EXECUTABLE, "server.py"
            ], cwd=self.mcp_components["cursor_linkup"], stdout=subprocess.PIPE)
            processes.append(("Linkup MCP Server", linkup_process))
            print("✅ Started Linkup MCP Server")
        except Exception as e:
            print(f"❌ Failed to start Linkup MCP Server: {e}")
            
        # Start Agent with Memory MCP server
        try:
            memory_process = subprocess.Popen([
                PYTHON_EXECUTABLE, "server.py"
            ], cwd=self.mcp_components["agent_memory"], stdout=subprocess.PIPE)
            processes.append(("Agent Memory MCP Server", memory_process))
            print("✅ Started Agent Memory MCP Server")
        except Exception as e:
            print(f"❌ Failed to start Agent Memory MCP Server: {e}")
            
        return processes
    
    def start_acp_servers(self) -> List[subprocess.Popen]:
        """Start ACP servers"""
        print("🚀 Starting ACP servers...")
        processes = []
        
        try:
            crew_process = subprocess.Popen([
                PYTHON_EXECUTABLE, str(self.acp_servers["crew_server"]), "--sse"
            ], stdout=subprocess.PIPE)
            processes.append(("CrewAI ACP Server", crew_process))
            print("✅ Started CrewAI ACP Server (port 8000)")
        except Exception as e:
            print(f"❌ Failed to start CrewAI ACP Server: {e}")
            
        try:
            smolagents_process = subprocess.Popen([
                PYTHON_EXECUTABLE, str(self.acp_servers["smolagents_server"]), "--sse"
            ], stdout=subprocess.PIPE)
            processes.append(("Smolagents ACP Server", smolagents_process))
            print("✅ Started Smolagents ACP Server (port 8001)")
        except Exception as e:
            print(f"❌ Failed to start Smolagents ACP Server: {e}")
            
        return processes
    
    def create_system_report(self, processes: List[tuple], dependencies: Dict[str, bool]):
        """Create a comprehensive system report"""
        report = {
            "system_status": "ACTIVE",
            "timestamp": str(asyncio.get_event_loop().time()),
            "components": {
                "acp_servers": [],
                "mcp_servers": [],
                "dependencies": dependencies
            },
            "running_processes": []
        }
        
        # Add ACP servers info
        for name, process in processes:
            if "ACP Server" in name:
                report["components"]["acp_servers"].append({
                    "name": name,
                    "status": "RUNNING" if process.poll() is None else "STOPPED",
                    "pid": process.pid
                })
            elif "MCP Server" in name:
                report["components"]["mcp_servers"].append({
                    "name": name,
                    "status": "RUNNING" if process.poll() is None else "STOPPED",
                    "pid": process.pid
                })
            
            report["running_processes"].append({
                "name": name,
                "pid": process.pid,
                "status": "RUNNING" if process.poll() is None else "STOPPED"
            })
        
        # Save report
        doc_dir = self.project_root / "documentation"
        doc_dir.mkdir(parents=True, exist_ok=True)
        report_file = doc_dir / "system_status.json"
        with open(report_file, "w") as f:
            json.dump(report, f, indent=2)
            
        print(f"📋 System report saved to: {report_file}")
        return report
    
    def run_comprehensive_test(self):
        """Run comprehensive system test"""
        print("🧪 Running comprehensive system test...")
        
        # Test ACP client connection
        try:
            test_process = subprocess.run([
                PYTHON_EXECUTABLE, "acp_client.py"
            ], capture_output=True, text=True, timeout=60)
            
            if test_process.returncode == 0:
                print("✅ ACP workflow test PASSED")
                return True
            else:
                print("❌ ACP workflow test FAILED")
                print(f"Error output: {test_process.stderr}")
                return False
        except subprocess.TimeoutExpired:
            print("⏰ ACP workflow test TIMED OUT")
            return False
        except Exception as e:
            print(f"❌ ACP workflow test ERROR: {e}")
            return False
    
    def cleanup_processes(self, processes: List[tuple]):
        """Clean up all running processes"""
        print("🧹 Cleaning up processes...")
        for name, process in processes:
            try:
                process.terminate()
                process.wait(timeout=5)
                print(f"✅ Stopped {name}")
            except subprocess.TimeoutExpired:
                process.kill()
                print(f"⚠️ Force killed {name}")
            except Exception as e:
                print(f"❌ Error stopping {name}: {e}")

def main():
    """Main integration function"""
    print("=" * 60)
    print("🤖 ACP-MCP Hybrid System Integration")
    print("=" * 60)
    
    integrator = SystemIntegrator()
    
    # Check dependencies
    print("\n1. Checking dependencies...")
    deps_status = integrator.check_dependencies()
    missing_deps = [pkg for pkg, status in deps_status.items() if not status]
    
    if missing_deps:
        print(f"📦 Missing dependencies: {missing_deps}")
        integrator.install_missing_dependencies()
    else:
        print("✅ All dependencies are installed")
    
    # Setup environment
    print("\n2. Setting up environment...")
    integrator.setup_environment_variables()
    
    # Start servers
    print("\n3. Starting servers...")
    all_processes = []
    
    try:
        # Start MCP servers
        mcp_processes = integrator.start_mcp_servers()
        all_processes.extend(mcp_processes)
        
        # Start ACP servers
        acp_processes = integrator.start_acp_servers()
        all_processes.extend(acp_processes)
        
        # Wait a moment for servers to initialize
        print("⏳ Waiting for servers to initialize...")
        import time
        time.sleep(5)
        
        # Create system report
        print("\n4. Generating system report...")
        report = integrator.create_system_report(all_processes, deps_status)
        
        # Run comprehensive test
        print("\n5. Running system test...")
        test_passed = integrator.run_comprehensive_test()
        
        # Final status
        print("\n" + "=" * 60)
        if test_passed:
            print("🎉 SYSTEM INTEGRATION SUCCESSFUL!")
            print("✅ All components are running and communicating")
        else:
            print("⚠️ SYSTEM PARTIALLY OPERATIONAL")
            print("⚠️ Some components may need manual intervention")
        print("=" * 60)
        
    except KeyboardInterrupt:
        print("\n🛑 Integration interrupted by user")
    except Exception as e:
        print(f"\n❌ Integration failed: {e}")
    finally:
        # Cleanup
        integrator.cleanup_processes(all_processes)

if __name__ == "__main__":
    main()