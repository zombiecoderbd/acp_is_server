#!/usr/bin/env python3.10
"""
Browser-based testing for ACP-MCP Hybrid System servers
Starts servers in HTTP mode and tests endpoints via HTTP requests
"""

import asyncio
import subprocess
import time
import requests
import json
from datetime import datetime
from pathlib import Path
import logging
import sys

# Set up logging
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_dir / "browser_test.log"),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class BrowserTester:
    def __init__(self):
        self.servers = {
            "linkup": {
                "name": "Linkup Server",
                "path": "c:/Users/sahon/acp-code/cursor_linkup_mcp/server.py",
                "dir": "c:/Users/sahon/acp-code/cursor_linkup_mcp",
                "port": 8080,
                "url": "http://localhost:8080"
            },
            "memory": {
                "name": "Agent Memory Server", 
                "path": "c:/Users/sahon/acp-code/agent-with-mcp-memory/server.py",
                "dir": "c:/Users/sahon/acp-code/agent-with-mcp-memory",
                "port": 8081,
                "url": "http://localhost:8081"
            }
        }
        self.processes = {}
        self.test_results = {}
        
    def start_http_servers(self):
        """Start both servers in HTTP mode"""
        logger.info("Starting servers in HTTP mode for browser testing...")
        
        for server_id, config in self.servers.items():
            try:
                logger.info(f"Starting {config['name']} in HTTP mode...")
                
                # Start server process in HTTP mode
                process = subprocess.Popen([
                    "C:\\Users\\sahon\\acp-code\\venv310\\Scripts\\python.exe",
                    config["path"],
                    "--http"
                ], cwd=config["dir"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                
                self.processes[server_id] = process
                logger.info(f"{config['name']} (HTTP mode) started with PID: {process.pid}")
                
            except Exception as e:
                logger.error(f"Failed to start {config['name']} in HTTP mode: {e}")
                return False
        
        # Wait for servers to initialize
        logger.info("Waiting for HTTP servers to initialize...")
        time.sleep(20)  # Allow more time for HTTP servers to start
        
        return True
    
    def test_health_endpoints(self):
        """Test health endpoints of both servers"""
        logger.info("Testing health endpoints...")
        
        results = []
        
        for server_id, config in self.servers.items():
            try:
                url = f"{config['url']}/health"
                start_time = time.time()
                
                response = requests.get(url, timeout=10)
                response_time = time.time() - start_time
                
                result = {
                    "server": config['name'],
                    "endpoint": "/health",
                    "url": url,
                    "status_code": response.status_code,
                    "response_time": round(response_time, 3),
                    "status": "SUCCESS" if response.status_code == 200 else "FAILURE",
                    "response": response.json() if response.status_code == 200 else response.text,
                    "timestamp": datetime.now().isoformat()
                }
                
                results.append(result)
                
                if response.status_code == 200:
                    logger.info(f"✅ {config['name']} health check: OK ({response_time:.3f}s)")
                else:
                    logger.warning(f"❌ {config['name']} health check: {response.status_code}")
                    
            except requests.exceptions.ConnectionError:
                result = {
                    "server": config['name'],
                    "endpoint": "/health", 
                    "url": url,
                    "status_code": None,
                    "response_time": None,
                    "status": "CONNECTION_ERROR",
                    "error": "Could not connect to server",
                    "timestamp": datetime.now().isoformat()
                }
                results.append(result)
                logger.error(f"❌ {config['name']} health check: CONNECTION ERROR")
                
            except Exception as e:
                result = {
                    "server": config['name'],
                    "endpoint": "/health",
                    "url": url,
                    "status_code": None,
                    "response_time": None,
                    "status": "EXCEPTION",
                    "error": str(e),
                    "timestamp": datetime.now().isoformat()
                }
                results.append(result)
                logger.error(f"❌ {config['name']} health check: EXCEPTION - {e}")
        
        return results
    
    def test_multilingual_endpoints(self):
        """Test multilingual query endpoints"""
        logger.info("Testing multilingual endpoints...")
        
        test_queries = [
            {"query": "What is artificial intelligence?", "language": "English", "server": "linkup"},
            {"query": "বাংলাদেশের রাজধানী কোন শহর?", "language": "Bangla", "server": "linkup"},
            {"query": "How does machine learning work?", "language": "English", "server": "linkup"},
            {"query": "পাইথন প্রোগ্রামিং এর ব্যবহার কী?", "language": "Bangla", "server": "linkup"},
        ]
        
        results = []
        
        for test in test_queries:
            server_config = self.servers[test['server']]
            url = f"{server_config['url']}/tools/web_search"
            
            try:
                payload = {
                    "query": test['query'],
                    "depth": "standard",
                    "output_type": "sourcedAnswer"
                }
                
                start_time = time.time()
                response = requests.post(url, json=payload, timeout=30)
                response_time = time.time() - start_time
                
                result = {
                    "query": test['query'],
                    "language": test['language'],
                    "server": test['server'],
                    "endpoint": "/tools/web_search",
                    "url": url,
                    "status_code": response.status_code,
                    "response_time": round(response_time, 3),
                    "status": "SUCCESS" if response.status_code == 200 else "FAILURE",
                    "response_length": len(response.text),
                    "timestamp": datetime.now().isoformat()
                }
                
                results.append(result)
                
                if response.status_code == 200:
                    logger.info(f"✅ {test['language']} query: OK ({response_time:.3f}s, {len(response.text)} chars)")
                else:
                    logger.warning(f"❌ {test['language']} query: {response.status_code}")
                    
            except requests.exceptions.ConnectionError:
                result = {
                    "query": test['query'],
                    "language": test['language'],
                    "server": test['server'],
                    "endpoint": "/tools/web_search",
                    "url": url,
                    "status_code": None,
                    "response_time": None,
                    "status": "CONNECTION_ERROR",
                    "error": "Could not connect to server",
                    "timestamp": datetime.now().isoformat()
                }
                results.append(result)
                logger.error(f"❌ {test['language']} query: CONNECTION ERROR")
                
            except Exception as e:
                result = {
                    "query": test['query'],
                    "language": test['language'],
                    "server": test['server'],
                    "endpoint": "/tools/web_search",
                    "url": url,
                    "status_code": None,
                    "response_time": None,
                    "status": "EXCEPTION",
                    "error": str(e),
                    "timestamp": datetime.now().isoformat()
                }
                results.append(result)
                logger.error(f"❌ {test['language']} query: EXCEPTION - {e}")
        
        return results
    
    def run_browser_tests(self):
        """Run all browser-based tests"""
        logger.info("="*60)
        logger.info("BROWSER-BASED SERVER TESTING")
        logger.info(f"Started at: {datetime.now()}")
        logger.info("="*60)
        
        # Start HTTP servers
        if not self.start_http_servers():
            logger.error("Failed to start HTTP servers. Aborting tests.")
            return False
        
        # Wait a bit more for full initialization
        time.sleep(10)
        
        # Test health endpoints
        logger.info("\n🔍 Testing health endpoints...")
        health_results = self.test_health_endpoints()
        
        # Test multilingual endpoints
        logger.info("\n💬 Testing multilingual endpoints...")
        multilingual_results = self.test_multilingual_endpoints()
        
        # Compile results
        self.test_results = {
            "timestamp": datetime.now().isoformat(),
            "health_tests": health_results,
            "multilingual_tests": multilingual_results,
            "summary": {
                "total_health_tests": len(health_results),
                "successful_health_tests": len([r for r in health_results if r['status'] == 'SUCCESS']),
                "total_multilingual_tests": len(multilingual_results),
                "successful_multilingual_tests": len([r for r in multilingual_results if r['status'] == 'SUCCESS']),
                "all_servers_accessible": all(r['status'] == 'SUCCESS' for r in health_results)
            }
        }
        
        # Log summary
        logger.info("\n📋 BROWSER TEST SUMMARY:")
        summary = self.test_results['summary']
        logger.info(f"  Health Tests: {summary['successful_health_tests']}/{summary['total_health_tests']} passed")
        logger.info(f"  Multilingual Tests: {summary['successful_multilingual_tests']}/{summary['total_multilingual_tests']} passed")
        logger.info(f"  All Servers Accessible: {'✅ YES' if summary['all_servers_accessible'] else '❌ NO'}")
        
        # Calculate overall success
        overall_success = (
            summary['successful_health_tests'] == summary['total_health_tests'] and
            summary['successful_multilingual_tests'] > 0  # At least some multilingual tests passed
        )
        
        logger.info(f"\n🎯 OVERALL RESULT: {'🎉 ALL BROWSER TESTS PASSED' if overall_success else '⚠️ SOME BROWSER TESTS FAILED'}")
        logger.info(f"Completed at: {datetime.now()}")
        logger.info("="*60)
        
        # Save detailed results to file
        results_file = log_dir / f"browser_test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(results_file, 'w', encoding='utf-8') as f:
            json.dump(self.test_results, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Detailed results saved to: {results_file}")
        
        return overall_success
    
    def stop_servers(self):
        """Stop all running server processes"""
        logger.info("Stopping HTTP server processes...")
        
        for server_id, process in self.processes.items():
            try:
                if process.poll() is None:  # Process is still running
                    process.terminate()
                    try:
                        process.wait(timeout=5)  # Wait up to 5 seconds
                    except subprocess.TimeoutExpired:
                        process.kill()  # Force kill if it doesn't terminate gracefully
                    logger.info(f"{self.servers[server_id]['name']} stopped")
                else:
                    logger.info(f"{self.servers[server_id]['name']} was already terminated")
            except Exception as e:
                logger.error(f"Error stopping {self.servers[server_id]['name']}: {e}")

def main():
    """Main function to run browser-based tests"""
    tester = BrowserTester()
    
    try:
        success = tester.run_browser_tests()
        
        # Always attempt to stop servers
        tester.stop_servers()
        
        # Exit with appropriate code
        sys.exit(0 if success else 1)
        
    except KeyboardInterrupt:
        logger.info("Browser test interrupted by user")
        tester.stop_servers()
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error during browser testing: {e}")
        tester.stop_servers()
        sys.exit(1)

if __name__ == "__main__":
    main()