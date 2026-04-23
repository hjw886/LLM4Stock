(function() {
    // 页面加载过渡动画
    var mainContent = document.querySelector('.main-content');
    if (mainContent) {
        mainContent.classList.add('loading');
        setTimeout(function() {
            mainContent.classList.remove('loading');
        }, 100);
    }
    
    // 导航链接点击时的过渡效果
    var navLinks = document.querySelectorAll('.sidebar-nav a');
    navLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            if (mainContent) {
                mainContent.classList.add('loading');
                // 给浏览器一点时间来应用动画
                setTimeout(function() {
                    // 继续导航
                }, 300);
            }
        });
    });
})();