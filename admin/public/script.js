
document.addEventListener('DOMContentLoaded', () => {
    // 1. Sidebar Active State Logic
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

    // 2. Mobile Menu Toggle
    const menuBtn = document.getElementById('menu-toggle');
    const sidebar = document.querySelector('aside');
    
    if (menuBtn && sidebar) {
        menuBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });
    }

    // 3. Dynamic UI interactions (Simulated metrics)
    const uptimeEl = document.getElementById('uptime-val');
    if (uptimeEl) {
        // Just for visual effect on the overview page
        setInterval(() => {
            const now = new Date();
            uptimeEl.innerText = `99.${Math.floor(Math.random() * 100)}%`;
        }, 5000);
    }
});
