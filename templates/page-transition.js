// 页面过渡动画效果
class PageTransition {
    constructor() {
        this.setupEventListeners();
    }

    setupEventListeners() {
        // 监听页面加载完成事件
        window.addEventListener('load', () => {
            this.handlePageLoad();
        });

        // 监听导航链接点击事件
        document.addEventListener('click', (e) => {
            const link = e.target.closest('a');
            if (link && link.href && link.host === window.location.host && !link.target) {
                e.preventDefault();
                this.handleNavigation(link.href);
            }
        });
    }

    handlePageLoad() {
        // 页面加载时的淡入效果
        const mainContent = document.querySelector('.main-content');
        if (mainContent) {
            mainContent.style.opacity = '0';
            mainContent.style.transform = 'translateY(20px)';
            mainContent.style.transition = 'all 0.5s ease';

            setTimeout(() => {
                mainContent.style.opacity = '1';
                mainContent.style.transform = 'translateY(0)';
            }, 100);
        }
    }

    handleNavigation(url) {
        // 导航时的淡出效果，进一步减少延迟时间
        const mainContent = document.querySelector('.main-content');
        if (mainContent) {
            mainContent.style.opacity = '0';
            mainContent.style.transform = 'translateY(10px)';
            mainContent.style.transition = 'all 0.05s ease'; // 进一步加快过渡速度

            setTimeout(() => {
                window.location.href = url;
            }, 50); // 减少延迟到50ms
        } else {
            window.location.href = url;
        }
    }
}

// 初始化页面过渡效果
document.addEventListener('DOMContentLoaded', () => {
    window.pageTransition = new PageTransition();
});