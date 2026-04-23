<template>
  <div id="app">
    <!-- 顶部导航栏 -->
    <header class="app-header">
      <div class="header-content">
        <div class="logo">
          <span class="logo-icon">S</span>
          <span class="logo-text">LLM4Stock</span>
        </div>
        <nav class="nav-menu">
          <router-link to="/" class="nav-item">首页</router-link>
          <router-link to="/market" class="nav-item">市场概览</router-link>
          <router-link to="/search" class="nav-item">股票搜索</router-link>
          <router-link to="/prediction" class="nav-item">股票预测</router-link>
        </nav>
      </div>
    </header>

    <!-- 主内容区 -->
    <main class="app-main">
      <router-view />
    </main>

    <!-- 底部 -->
    <footer class="app-footer">
      <p>LLM4Stock - 量化投资驾驶舱</p>
    </footer>
  </div>
</template>

<script setup>
// 组件逻辑
</script>

<style lang="scss">
// 全局样式在 main.scss 中定义
</style>
