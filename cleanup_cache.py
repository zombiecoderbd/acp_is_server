#!/usr/bin/env python3.10
"""
Cleanup script for ACP-MCP Hybrid System
Removes Python cache files and prepares clean environment
"""

import os
import shutil
import subprocess
from pathlib import Path

def clean_python_cache():
    """Remove all Python cache files (.pyc, __pycache__, etc.)"""
    print("🧹 Cleaning Python cache files...")
    
    for root, dirs, files in os.walk("."):
        # Remove __pycache__ directories
        for d in dirs:
            if d == "__pycache__":
                pycache_path = os.path.join(root, d)
                try:
                    shutil.rmtree(pycache_path)
                    print(f"  ✅ Removed {pycache_path}")
                except Exception as e:
                    print(f"  ❌ Could not remove {pycache_path}: {e}")
        
        # Remove .pyc files
        for f in files:
            if f.endswith(".pyc"):
                pyc_path = os.path.join(root, f)
                try:
                    os.remove(pyc_path)
                    print(f"  ✅ Removed {pyc_path}")
                except Exception as e:
                    print(f"  ❌ Could not remove {pyc_path}: {e}")
    
    print("✅ Cache cleanup completed")

def clean_documentation_folder():
    """Remove the documentation folder if it exists"""
    doc_path = Path("documentation")
    if doc_path.exists():
        try:
            shutil.rmtree(doc_path)
            print(f"✅ Removed {doc_path}")
        except Exception as e:
            print(f"❌ Could not remove {doc_path}: {e}")

def main():
    print("🧽 Starting system cleanup...")
    clean_documentation_folder()
    clean_python_cache()
    print("🎉 Cleanup completed!")

if __name__ == "__main__":
    main()