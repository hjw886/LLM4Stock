// 页面预加载机制
class PagePreloader {
    constructor() {
        this.preloadedPages = new Set();
        this.isPreloading = false;
        this.hoverTimeout = null;
        this.setupEventListeners();
    }

    setupEventListeners() {
        // 监听导航链接的鼠标悬停事件
        document.addEventListener('mouseover', (e) => {
            const link = e.target.closest('a');
            if (link && link.href && link.host === window.location.host) {
                this.handleLinkHover(link);
            }
        });

        // 监听导航链接的鼠标离开事件
        document.addEventListener('mouseout', (e) => {
            const link = e.target.closest('a');
            if (link && link.href && link.host === window.location.host) {
                this.clearHoverTimeout();
            }
        });

        // 监听页面加载完成事件
        window.addEventListener('load', () => {
            this.preloadNearbyPages();
        });
    }

    handleLinkHover(link) {
        this.clearHoverTimeout();
        this.hoverTimeout = setTimeout(() => {
            this.preloadPage(link.href);
        }, 100); // 100ms延迟，避免误触发
    }

    clearHoverTimeout() {
        if (this.hoverTimeout) {
            clearTimeout(this.hoverTimeout);
            this.hoverTimeout = null;
        }
    }

    preloadPage(url) {
        if (this.preloadedPages.has(url) || this.isPreloading) {
            return;
        }

        this.isPreloading = true;
        this.preloadedPages.add(url);

        // 使用fetch预加载页面
        fetch(url, {
            method: 'GET',
            headers: {
                'X-Purpose': 'preload'
            }
        })
        .then(response => {
            if (response.ok) {
                return response.text();
            }
        })
        .catch(error => {
            console.log('预加载页面失败:', error);
        })
        .finally(() => {
            this.isPreloading = false;
        });
    }

    preloadNearbyPages() {
        // 预加载导航菜单中的页面
        const navLinks = document.querySelectorAll('.sidebar-nav a');
        navLinks.forEach((link, index) => {
            if (link.href && link.host === window.location.host) {
                // 立即预加载所有页面，使用不同延迟避免阻塞
                setTimeout(() => {
                    this.preloadPage(link.href);
                }, index * 50); // 减少延迟到50ms，加快预加载速度
            }
        });
    }
}

// 初始化预加载器
document.addEventListener('DOMContentLoaded', () => {
    window.pagePreloader = new PagePreloader();
});