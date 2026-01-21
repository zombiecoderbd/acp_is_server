# Prerequisites

Before installing the ACP-MCP Hybrid System, ensure your system meets the following requirements.

## System Requirements

### Operating System
- Windows 10/11 (64-bit)
- macOS 10.15 or later
- Linux (Ubuntu 18.04+, CentOS 7+, or equivalent)

### Hardware Requirements
- **CPU**: Minimum 4 cores, recommended 8+ cores
- **RAM**: Minimum 8GB, recommended 16GB+
- **Storage**: Minimum 10GB free space
- **Network**: Stable internet connection for initial setup

## Software Dependencies

### Required Software
1. **Python 3.10.x** (specifically required for compatibility)
   - Python 3.10.10 or similar version
   - Verify with: `python --version`

2. **Git** (for cloning repositories)
   - Version 2.0 or higher
   - Verify with: `git --version`

3. **Ollama** (for LLM capabilities)
   - Install from https://ollama.ai/
   - Verify with: `ollama --version`
   - Required models: `ollama pull llama3.2`

### Optional Software
1. **Docker** (for containerized deployment)
   - Docker Desktop for Windows/Mac
   - Docker Engine for Linux

2. **Visual Studio Code** (recommended IDE)
   - With Python extension pack

## Environment Setup

### Python Virtual Environment
The system requires a dedicated Python 3.10 virtual environment. The installation script will create this automatically.

### Required Ports
- Port 8080: Linkup MCP Server
- Port 8081: Agent Memory MCP Server
- Port 11434: Ollama (if running locally)

## Network Requirements

### Internet Access
- Initial setup requires internet access to download dependencies
- Ollama models require internet access for pulling
- Linkup API requires internet access for web search functionality

### Firewall Configuration
Ensure the following ports are not blocked:
- Outbound HTTPS (port 443) for package downloads
- Localhost access for inter-service communication

## User Permissions
- Administrative rights for initial installation (Windows)
- Sufficient permissions to install Python packages
- Access to create and modify files in the project directory

## Recommended Setup Sequence
1. Install Python 3.10
2. Install Git
3. Install Ollama and pull required models
4. Clone the repository
5. Run the installation script
6. Configure environment variables

## Verification Commands
After installing prerequisites, verify with these commands:

```bash
python --version        # Should show Python 3.10.x
pip --version           # Should show pip compatible with Python 3.10
ollama --version        # Should show Ollama version
ollama list             # Should show available models
git --version          # Should show Git version
```

## Troubleshooting Common Issues

### Python Version Issues
- Ensure Python 3.10 is the default or specifically used
- Check with `python3.10 --version` if multiple Python versions exist

### Permission Issues
- On Windows, run command prompt as administrator for initial setup
- On macOS/Linux, ensure proper ownership of project directory

### Network Issues
- Verify firewall settings allow outbound connections
- Check proxy settings if behind corporate firewall