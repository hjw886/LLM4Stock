<template>
  <div class="home-page">
    <!-- 欢迎横幅 -->
    <section class="hero-section">
      <div class="hero-content">
        <h1 class="hero-title">LLM4Stock</h1>
        <p class="hero-subtitle">智能量化投资驾驶舱 - 让投资更简单</p>
        <div class="hero-actions">
          <button class="btn btn-primary" @click="$router.push('/prediction')">
            开始预测
          </button>
          <button class="btn btn-success" @click="$router.push('/search')">
            搜索股票
          </button>
        </div>
      </div>
    </section>

    <!-- 功能卡片 -->
    <section class="features-section">
      <div class="features-grid">
        <div class="feature-card" @click="$router.push('/market')">
          <div class="feature-icon">M</div>
          <h3>市场概览</h3>
          <p>实时查看大盘指数、板块行情、资金流向</p>
        </div>
        <div class="feature-card" @click="$router.push('/search')">
          <div class="feature-icon">S</div>
          <h3>股票搜索</h3>
          <p>快速搜索股票代码、名称，查看基本信息</p>
        </div>
        <div class="feature-card" @click="$router.push('/prediction')">
          <div class="feature-icon">P</div>
          <h3>趋势预测</h3>
          <p>AI 驱动的股票趋势预测，智能分析买卖点</p>
        </div>
      </div>
    </section>

    <!-- 健康状态 -->
    <section class="status-section">
      <div class="card">
        <div class="card-title">系统状态</div>
        <div class="status-content">
          <div class="status-item">
            <span class="status-label">API 服务</span>
            <span :class="['status-value', healthStatus ? 'online' : 'offline']">
              {{ healthStatus ? '在线' : '离线' }}
            </span>
          </div>
          <div class="status-item">
            <span class="status-label">版本</span>
            <span class="status-value">1.0.0</span>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { healthCheck } from '@/api'

const healthStatus = ref(false)

onMounted(async () => {
  try {
    const res = await healthCheck()
    healthStatus.value = res.status === 'healthy'
  } catch (e) {
    healthStatus.value = false
  }
})
</script>

<style lang="scss" scoped>
.home-page {
  .hero-section {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 16px;
    padding: 60px 40px;
    text-align: center;
    color: white;
    margin-bottom: 24px;

    .hero-title {
      font-size: 48px;
      font-weight: 700;
      margin-bottom: 16px;
    }

    .hero-subtitle {
      font-size: 18px;
      opacity: 0.9;
      margin-bottom: 32px;
    }

    .hero-actions {
      display: flex;
      gap: 16px;
      justify-content: center;

      .btn {
        padding: 14px 32px;
        font-size: 16px;
        border-radius: 8px;
      }
    }
  }

  .features-section {
    margin-bottom: 24px;

    .features-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 20px;

      @media (max-width: 768px) {
        grid-template-columns: 1fr;
      }
    }

    .feature-card {
      background: var(--card-bg);
      border-radius: 12px;
      padding: 24px;
      text-align: center;
      cursor: pointer;
      transition: all 0.3s;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);

      &:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
      }

      .feature-icon {
        width: 64px;
        height: 64px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 28px;
        font-weight: bold;
        margin: 0 auto 16px;
      }

      h3 {
        font-size: 18px;
        margin-bottom: 8px;
      }

      p {
        color: var(--text-secondary);
        font-size: 14px;
      }
    }
  }

  .status-section {
    .status-content {
      display: flex;
      gap: 40px;
    }

    .status-item {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .status-label {
      color: var(--text-secondary);
      font-size: 14px;
    }

    .status-value {
      font-weight: 600;

      &.online {
        color: var(--success-color);
      }

      &.offline {
        color: var(--danger-color);
      }
    }
  }
}
</style>
