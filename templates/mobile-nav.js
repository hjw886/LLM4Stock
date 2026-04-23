// 移动端导航菜单

// 页面加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 添加汉堡菜单按钮
    const sidebar = document.querySelector('.sidebar');
    if (sidebar) {
        // 创建汉堡菜单按钮
        const menuToggle = document.createElement('button');
        menuToggle.className = 'menu-toggle';
        menuToggle.innerHTML = '☰';
        menuToggle.setAttribute('aria-label', '切换菜单');
        menuToggle.setAttribute('aria-expanded', 'false');
        
        // 将按钮添加到侧边栏
        sidebar.insertBefore(menuToggle, sidebar.firstChild.nextSibling);
        
        // 获取导航菜单
        const sidebarNav = document.querySelector('.sidebar-nav');
        
        // 切换菜单显示/隐藏
        menuToggle.addEventListener('click', function() {
            const isActive = sidebarNav.classList.toggle('active');
            menuToggle.setAttribute('aria-expanded', isActive);
            // 切换图标
            menuToggle.innerHTML = isActive ? '✕' : '☰';
        });
        
        // 点击导航链接后关闭菜单
        const navLinks = sidebarNav.querySelectorAll('a');
        navLinks.forEach(link => {
            link.addEventListener('click', function() {
                if (window.innerWidth <= 768) {
                    sidebarNav.classList.remove('active');
                    menuToggle.setAttribute('aria-expanded', 'false');
                    menuToggle.innerHTML = '☰';
                }
            });
        });
        
        // 点击页面其他地方关闭菜单
        document.addEventListener('click', function(e) {
            if (window.innerWidth <= 768 && 
                !sidebar.contains(e.target) && 
                sidebarNav.classList.contains('active')) {
                sidebarNav.classList.remove('active');
                menuToggle.setAttribute('aria-expanded', 'false');
                menuToggle.innerHTML = '☰';
            }
        });
    }
    
    // 窗口大小变化时处理
    window.addEventListener('resize', function() {
        const sidebarNav = document.querySelector('.sidebar-nav');
        const menuToggle = document.querySelector('.menu-toggle');
        if (window.innerWidth > 768 && sidebarNav) {
            sidebarNav.classList.remove('active');
            if (menuToggle) {
                menuToggle.setAttribute('aria-expanded', 'false');
                menuToggle.innerHTML = '☰';
            }
        }
    });
    
    // 图表响应式调整
    function resizeCharts() {
        const charts = document.querySelectorAll('.chart-container');
        charts.forEach(container => {
            const width = container.offsetWidth;
            // 调整图表高度
            const height = width * 0.6;
            const chartElements = container.querySelectorAll('div[id$="-chart"]');
            chartElements.forEach(chart => {
                chart.style.height = height + 'px';
            });
        });
    }
    
    // 初始调整
    resizeCharts();
    
    // 窗口大小变化时调整
    window.addEventListener('resize', resizeCharts);
    
    // 触摸事件优化
    let touchStartX = 0;
    let touchStartY = 0;
    let touchEndX = 0;
    let touchEndY = 0;
    
    document.addEventListener('touchstart', function(e) {
        touchStartX = e.changedTouches[0].screenX;
        touchStartY = e.changedTouches[0].screenY;
    });
    
    document.addEventListener('touchend', function(e) {
        touchEndX = e.changedTouches[0].screenX;
        touchEndY = e.changedTouches[0].screenY;
        handleSwipe();
    });
    
    function handleSwipe() {
        const swipeThreshold = 50;
        const verticalThreshold = 30;
        
        // 计算水平和垂直滑动距离
        const horizontalDiff = touchEndX - touchStartX;
        const verticalDiff = Math.abs(touchEndY - touchStartY);
        
        // 只处理水平滑动
        if (Math.abs(horizontalDiff) > swipeThreshold && verticalDiff < verticalThreshold) {
            const sidebarNav = document.querySelector('.sidebar-nav');
            const menuToggle = document.querySelector('.menu-toggle');
            
            if (sidebarNav && window.innerWidth <= 768) {
                if (horizontalDiff > 0) {
                    // 右滑 - 关闭菜单
                    sidebarNav.classList.remove('active');
                    if (menuToggle) {
                        menuToggle.setAttribute('aria-expanded', 'false');
                        menuToggle.innerHTML = '☰';
                    }
                } else if (horizontalDiff < 0) {
                    // 左滑 - 打开菜单
                    sidebarNav.classList.add('active');
                    if (menuToggle) {
                        menuToggle.setAttribute('aria-expanded', 'true');
                        menuToggle.innerHTML = '✕';
                    }
                }
            }
        }
    }
    
    // 触摸反馈优化
    const touchableElements = document.querySelectorAll('button, a, input, select');
    touchableElements.forEach(element => {
        element.addEventListener('touchstart', function() {
            this.style.transform = 'scale(0.95)';
            this.style.transition = 'transform 0.1s ease';
        });
        
        element.addEventListener('touchend', function() {
            this.style.transform = 'scale(1)';
        });
        
        element.addEventListener('touchcancel', function() {
            this.style.transform = 'scale(1)';
        });
    });
    
    // 平滑滚动
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const targetId = this.getAttribute('href');
            const targetElement = document.querySelector(targetId);
            if (targetElement) {
                targetElement.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // 加载动画
    function addLoadingAnimation() {
        const loadingElements = document.querySelectorAll('.loading');
        loadingElements.forEach(element => {
            if (!element.querySelector('.loading-spinner')) {
                const spinner = document.createElement('div');
                spinner.className = 'loading-spinner';
                spinner.innerHTML = '<div class="spinner"></div>';
                element.appendChild(spinner);
            }
        });
    }
    
    // 添加加载样式
    const style = document.createElement('style');
    style.textContent = `
        .loading-spinner {
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 20px 0;
        }
        
        .spinner {
            width: 40px;
            height: 40px;
            border: 4px solid rgba(102, 126, 234, 0.2);
            border-left-color: #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            to {
                transform: rotate(360deg);
            }
        }
    `;
    document.head.appendChild(style);
    
    // 初始化加载动画
    addLoadingAnimation();
});
