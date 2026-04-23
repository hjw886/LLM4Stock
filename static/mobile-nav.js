// 移动端导航菜单

// 页面加载完成后执行
document.addEventListener('DOMContentLoaded', function() {
    // 获取侧边栏和主内容区域
    const sidebar = document.querySelector('.sidebar');
    const mainContent = document.querySelector('.main-content');
    
    if (sidebar) {
        // 创建汉堡菜单按钮
        const menuToggle = document.createElement('button');
        menuToggle.className = 'menu-toggle';
        menuToggle.innerHTML = '☰';
        menuToggle.setAttribute('aria-label', '切换菜单');
        menuToggle.setAttribute('aria-expanded', 'false');
        
        // 将按钮添加到页面
        document.body.appendChild(menuToggle);
        
        // 创建遮罩层
        const overlay = document.createElement('div');
        overlay.className = 'sidebar-overlay';
        document.body.appendChild(overlay);
        
        // 切换菜单显示/隐藏
        menuToggle.addEventListener('click', function() {
            const isActive = sidebar.classList.toggle('active');
            overlay.classList.toggle('active', isActive);
            if (mainContent) {
                mainContent.classList.toggle('active', isActive);
            }
            menuToggle.classList.toggle('active', isActive);
            menuToggle.setAttribute('aria-expanded', isActive);
            // 切换图标
            menuToggle.innerHTML = isActive ? '✕' : '☰';
            // 防止背景滚动
            document.body.style.overflow = isActive ? 'hidden' : 'auto';
        });
        
        // 点击遮罩层关闭菜单
        overlay.addEventListener('click', function() {
            sidebar.classList.remove('active');
            overlay.classList.remove('active');
            if (mainContent) {
                mainContent.classList.remove('active');
            }
            menuToggle.classList.remove('active');
            menuToggle.setAttribute('aria-expanded', 'false');
            menuToggle.innerHTML = '☰';
            document.body.style.overflow = 'auto';
        });
        
        // 点击导航链接后关闭菜单
        const navLinks = sidebar.querySelectorAll('.sidebar-nav a');
        navLinks.forEach(link => {
            link.addEventListener('click', function() {
                if (window.innerWidth <= 768) {
                    setTimeout(function() {
                        sidebar.classList.remove('active');
                        overlay.classList.remove('active');
                        if (mainContent) {
                            mainContent.classList.remove('active');
                        }
                        menuToggle.classList.remove('active');
                        menuToggle.setAttribute('aria-expanded', 'false');
                        menuToggle.innerHTML = '☰';
                        document.body.style.overflow = 'auto';
                    }, 150);
                }
            });
        });
        
        // 窗口大小变化时处理
        window.addEventListener('resize', function() {
            if (window.innerWidth > 768) {
                sidebar.classList.remove('active');
                overlay.classList.remove('active');
                if (mainContent) {
                    mainContent.classList.remove('active');
                }
                menuToggle.classList.remove('active');
                menuToggle.setAttribute('aria-expanded', 'false');
                menuToggle.innerHTML = '☰';
                document.body.style.overflow = 'auto';
            }
        });
    }
    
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
            const sidebar = document.querySelector('.sidebar');
            const overlay = document.querySelector('.sidebar-overlay');
            const mainContent = document.querySelector('.main-content');
            const menuToggle = document.querySelector('.menu-toggle');
            
            if (sidebar && window.innerWidth <= 768) {
                if (horizontalDiff > 0) {
                    // 右滑 - 打开菜单
                    sidebar.classList.add('active');
                    if (overlay) overlay.classList.add('active');
                    if (mainContent) mainContent.classList.add('active');
                    if (menuToggle) {
                        menuToggle.classList.add('active');
                        menuToggle.setAttribute('aria-expanded', 'true');
                        menuToggle.innerHTML = '✕';
                    }
                    document.body.style.overflow = 'hidden';
                } else if (horizontalDiff < 0) {
                    // 左滑 - 关闭菜单
                    sidebar.classList.remove('active');
                    if (overlay) overlay.classList.remove('active');
                    if (mainContent) mainContent.classList.remove('active');
                    if (menuToggle) {
                        menuToggle.classList.remove('active');
                        menuToggle.setAttribute('aria-expanded', 'false');
                        menuToggle.innerHTML = '☰';
                    }
                    document.body.style.overflow = 'auto';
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