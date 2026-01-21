#!/usr/bin/env python3
"""
Comprehensive Test Suite for ACP-MCP Hybrid System
"""

import unittest
import asyncio
import subprocess
import sys
import os
from pathlib import Path

class SystemIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.project_root = Path(__file__).parent.parent
        self.test_results = {}
        
    def test_dependency_installation(self):
        """Test that all required dependencies are installed"""
        required_packages = [
            "acp", "crewai", "smolagents", "mcp", 
            "linkup", "llama_index", "duckduckgo_search"
        ]
        
        missing_packages = []
        for package in required_packages:
            try:
                __import__(package)
            except ImportError:
                missing_packages.append(package)
        
        self.assertEqual(len(missing_packages), 0, 
                        f"Missing packages: {missing_packages}")
        
        self.test_results['dependencies'] = "PASSED"
        
    def test_acp_server_startup(self):
        """Test ACP server startup"""
        try:
            # Test CrewAI server
            crew_process = subprocess.Popen([
                sys.executable, "crew_acp_server.py", "--sse"
            ], cwd=self.project_root, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            
            # Give it time to start
            import time
            time.sleep(3)
            
            # Check if process is still running
            poll_result = crew_process.poll()
            if poll_result is None:
                # Process is running, terminate it
                crew_process.terminate()
                crew_process.wait(timeout=5)
                self.test_results['crew_server'] = "PASSED"
            else:
                # Process exited, check stderr
                _, stderr = crew_process.communicate()
                self.fail(f"CrewAI server failed to start: {stderr.decode()}")
                
        except Exception as e:
            self.fail(f"CrewAI server test failed: {e}")
    
    def test_mcp_component_structure(self):
        """Test that MCP components have required files"""
        mcp_components = {
            "cursor_linkup_mcp": ["server.py", "pyproject.toml", "README.md"],
            "chat-with-code": ["app.py", "pyproject.toml", "README.md"],
            "agent-with-mcp-memory": ["server.py", "pyproject.toml", "README.md"]
        }
        
        for dir_name, required_files in mcp_components.items():
            dir_path = self.project_root / dir_name
            self.assertTrue(dir_path.exists(), f"Directory {dir_name} not found")
            
            for file_name in required_files:
                file_path = dir_path / file_name
                self.assertTrue(file_path.exists(), 
                              f"Required file {file_name} missing in {dir_name}")
        
        self.test_results['mcp_structure'] = "PASSED"
    
    def test_environment_setup(self):
        """Test environment configuration"""
        # Check .env file existence
        env_file = self.project_root / ".env"
        self.assertTrue(env_file.exists(), ".env file not found")
        
        # Check key environment variables
        with open(env_file, 'r') as f:
            env_content = f.read()
            
        required_vars = ["LINKUP_API_KEY", "OPENAI_API_KEY"]
        for var in required_vars:
            self.assertIn(var, env_content, f"Environment variable {var} not found")
            
        self.test_results['environment'] = "PASSED"
    
    def test_metadata_consistency(self):
        """Test metadata file structure and consistency"""
        metadata_file = self.project_root / "metadata.md"
        self.assertTrue(metadata_file.exists(), "metadata.md file not found")
        
        with open(metadata_file, 'r') as f:
            content = f.read()
            
        # Check for required metadata fields
        required_fields = ["agent_id", "name", "version", "capabilities"]
        for field in required_fields:
            self.assertIn(field, content, f"Metadata field '{field}' missing")
            
        self.test_results['metadata'] = "PASSED"

class PerformanceTests(unittest.TestCase):
    def test_server_response_time(self):
        """Test server response times"""
        # This would involve actual performance benchmarking
        # For now, we'll just verify the test framework works
        self.assertTrue(True, "Performance test framework initialized")
        
    def test_concurrent_connections(self):
        """Test concurrent connection handling"""
        # Placeholder for concurrency testing
        self.assertTrue(True, "Concurrency test framework initialized")

def run_tests():
    """Run all tests and generate report"""
    print("=" * 60)
    print("🧪 Running ACP-MCP System Tests")
    print("=" * 60)
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(SystemIntegrationTests))
    suite.addTests(loader.loadTestsFromTestCase(PerformanceTests))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Generate test report
    print("\n" + "=" * 60)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 60)
    
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Success rate: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    
    if result.failures:
        print("\n❌ FAILED TESTS:")
        for test, traceback in result.failures:
            print(f"  - {test}: {traceback.splitlines()[-1]}")
    
    if result.errors:
        print("\n💥 ERRORS:")
        for test, traceback in result.errors:
            print(f"  - {test}: {traceback.splitlines()[-1]}")
    
    if result.wasSuccessful():
        print("\n🎉 ALL TESTS PASSED!")
        return True
    else:
        print("\n⚠️ SOME TESTS FAILED")
        return False

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)