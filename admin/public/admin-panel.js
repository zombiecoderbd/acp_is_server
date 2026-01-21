/**
 * Admin Panel JavaScript for ACP-MCP Hybrid System
 * Handles dynamic endpoint information and system status updates
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Sidebar Active State Logic (from original script.js)
    const currentPath = window.location.pathname.split('/').pop() || 'index.html';
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        const href = link.getAttribute('href');
        if (href === currentPath) {
            link.classList.add('active');
        } else {
            link.classList.remove('active');
        }
    });

    // 2. Mobile Menu Toggle (from original script.js)
    const menuBtn = document.getElementById('menu-toggle');
    const sidebar = document.querySelector('aside');
    
    if (menuBtn && sidebar) {
        menuBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });
    }

    // 3. Dynamic UI interactions (from original script.js)
    const uptimeEl = document.getElementById('uptime-val');
    if (uptimeEl) {
        // Just for visual effect on the overview page
        setInterval(() => {
            const now = new Date();
            uptimeEl.innerText = `99.${Math.floor(Math.random() * 100)}%`;
        }, 5000);
    }

    // 4. Dynamic endpoint and status loading
    loadSystemEndpoints();
    loadSystemStatus();
    
    // Refresh status every 30 seconds
    setInterval(loadSystemStatus, 30000);
});

/**
 * Load system endpoints dynamically from the API
 */
async function loadSystemEndpoints() {
    try {
        const response = await fetch('/api/endpoints');
        if (response.ok) {
            const endpoints = await response.json();
            
            // Display endpoints information on the connections page
            const connectionsPage = document.querySelector('[data-page="connections"]');
            if (connectionsPage) {
                displayEndpointsInfo(endpoints);
            }
            
            console.log('Loaded endpoints:', endpoints);
        }
    } catch (error) {
        console.error('Error loading endpoints:', error);
    }
}

/**
 * Load system status dynamically from the API
 */
async function loadSystemStatus() {
    try {
        const response = await fetch('/api/status');
        if (response.ok) {
            const status = await response.json();
            
            // Update status indicators
            updateStatusIndicators(status);
            
            // Update metrics on the overview page
            updateMetrics(status);
            
            console.log('Loaded system status:', status);
        }
    } catch (error) {
        console.error('Error loading system status:', error);
    }
}

/**
 * Update status indicators based on system status
 */
function updateStatusIndicators(status) {
    // Update the main status dot
    const statusDot = document.querySelector('.status-dot.bg-green-500');
    if (statusDot) {
        // Check if all services are healthy
        const allHealthy = Object.values(status.services).every(service => 
            service.status === 'healthy' || service.status === 'running'
        );
        
        if (allHealthy) {
            statusDot.className = 'status-dot bg-green-500 shadow-[0_0_8px_#22c55e]';
        } else {
            statusDot.className = 'status-dot bg-yellow-500 shadow-[0_0_8px_#eab308]';
        }
    }
    
    // Update bridge status indicator
    const bridgeStatus = document.querySelector('.text-gray-400');
    if (bridgeStatus && bridgeStatus.textContent.includes('Bridge Active')) {
        const bridgeIndicator = bridgeStatus.parentElement.querySelector('.status-dot');
        if (bridgeIndicator) {
            const allHealthy = Object.values(status.services).every(service => 
                service.status === 'healthy' || service.status === 'running'
            );
            
            if (allHealthy) {
                bridgeIndicator.className = 'status-dot bg-green-500';
            } else {
                bridgeIndicator.className = 'status-dot bg-yellow-500';
            }
        }
    }
}

/**
 * Update metrics on the overview page
 */
function updateMetrics(status) {
    // Update active agents count
    const activeAgentsEl = document.querySelector('.card .metric-value.text-3xl:nth-child(3)');
    if (activeAgentsEl) {
        const activeCount = Object.values(status.services).filter(service => 
            service.status === 'healthy' || service.status === 'running'
        ).length;
        activeAgentsEl.textContent = activeCount.toString();
    }
    
    // Update health status
    const healthEl = document.querySelector('.card .metric-value.text-green-500');
    if (healthEl) {
        const healthyCount = Object.values(status.services).filter(service => 
            service.status === 'healthy'
        ).length;
        const totalCount = Object.keys(status.services).length;
        
        if (healthyCount === totalCount && totalCount > 0) {
            healthEl.textContent = 'OPTIMAL';
            healthEl.className = 'metric-value text-3xl text-green-500';
        } else if (healthyCount > 0) {
            healthEl.textContent = 'PARTIAL';
            healthEl.className = 'metric-value text-3xl text-yellow-500';
        } else {
            healthEl.textContent = 'CRITICAL';
            healthEl.className = 'metric-value text-3xl text-red-500';
        }
    }
}

/**
 * Display endpoints information on the connections page
 */
function displayEndpointsInfo(endpoints) {
    // This would populate the connections page with dynamic endpoint information
    console.log('Displaying endpoints:', endpoints);
    
    // For now, just log the endpoints to console
    // In a real implementation, this would populate the UI with actual endpoint data
}