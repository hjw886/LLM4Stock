<template>
  <div class="market-page">
    <h2 class="page-title">市场概览</h2>

    <!-- 加载状态 -->
    <div v-if="loading" class="loading">
      <el-icon class="is-loading"><Loading /></el-icon>
      <span>加载中...</span>
    </div>

    <template v-else>
      <!-- 市场总览 -->
      <div class="overview-grid">
        <div class="card overview-card">
          <div class="card-title">上涨/下跌</div>
          <div class="overview-stats">
            <div class="stat-item">
              <span class="stat-label">上涨</span>
              <span class="stat-value up">{{ overview.up_count || 0 }}</span>
            </div>
            <div class="stat-item">
              <span class="stat-label">下跌</span>
              <span class="stat-value down">{{ overview.down_count || 0 }}</span>
            </div>
            <div class="stat-item">
              <span class="stat-label">上涨比例</span>
              <span class="stat-value">{{ overview.up_ratio || 0 }}%</span>
            </div>
          </div>
        </div>

        <div class="card overview-card">
          <div class="card-title">市场情绪</div>
          <div class="sentiment-info">
            <div class="sentiment-score">
              <el-progress
                type="circle"
                :percentage="overview.sentiment?.score || 50"
                :color="sentimentColor"
                :width="120"
              />
            </div>
            <div class="sentiment-label">
              {{ overview.sentiment?.label || '中性' }}
            </div>
          </div>
        </div>

        <div class="card overview-card">
          <div class="card-title">热门信息</div>
          <div class="hot-info">
            <div class="hot-item">
              <span class="hot-label">最热板块</span>
              <span class="hot-value">{{ overview.hottest_industry || '--' }}</span>
            </div>
            <div class="hot-item">
              <span class="hot-label">最强股票</span>
              <span class="hot-value">{{ overview.strongest_stock || '--' }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 热门股票列表 -->
      <div class="card">
        <div class="card-title">热门股票</div>
        <div v-if="hotStocks.length === 0" class="empty-state">
          <div class="empty-icon">N</div>
          <div class="empty-text">暂无热门股票数据</div>
        </div>
        <el-table v-else :data="hotStocks" stripe style="width: 100%">
          <el-table-column prop="code" label="代码" width="100" />
          <el-table-column prop="name" label="名称" width="120" />
          <el-table-column prop="change" label="涨跌幅" width="100">
            <template #default="{ row }">
              <span :class="row.change >= 0 ? 'up' : 'down'">
                {{ row.change >= 0 ? '+' : '' }}{{ row.change }}%
              </span>
            </template>
          </el-table-column>
          <el-table-column prop="price" label="现价" width="100" />
          <el-table-column prop="volume" label="成交量" />
        </el-table>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getMarketAll, getHotStocks } from '@/api'
import { Loading } from '@element-plus/icons-vue'

const loading = ref(true)
const overview = ref({})
const hotStocks = ref([])

const sentimentColor = computed(() => {
  const score = overview.value.sentiment?.score || 50
  if (score >= 70) return '#34a853'
  if (score >= 30) return '#fbbc04'
  return '#ea4335'
})

onMounted(async () => {
  try {
    const [marketRes, stocksRes] = await Promise.all([
      getMarketAll(),
      getHotStocks()
    ])
    overview.value = marketRes.overview || {}
    hotStocks.value = stocksRes.data || []
  } catch (e) {
    console.error('加载失败:', e)
  } finally {
    loading.value = false
  }
})
</script>

<style lang="scss" scoped>
.market-page {
  .page-title {
    font-size: 24px;
    margin-bottom: 24px;
  }

  .overview-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin-bottom: 24px;

    @media (max-width: 768px) {
      grid-template-columns: 1fr;
    }
  }

  .overview-stats {
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .stat-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .stat-label {
    color: var(--text-secondary);
  }

  .stat-value {
    font-size: 20px;
    font-weight: 600;

    &.up {
      color: var(--danger-color);
    }

    &.down {
      color: var(--success-color);
    }
  }

  .sentiment-info {
    text-align: center;

    .sentiment-score {
      margin-bottom: 16px;
    }

    .sentiment-label {
      font-size: 18px;
      font-weight: 600;
    }
  }

  .hot-info {
    display: flex;
    flex-direction: column;
    gap: 12px;
  }

  .hot-item {
    display: flex;
    justify-content: space-between;
  }

  .hot-label {
    color: var(--text-secondary);
  }

  .hot-value {
    font-weight: 600;
    color: var(--primary-color);
  }

  .up {
    color: var(--danger-color);
  }

  .down {
    color: var(--success-color);
  }
}
</style>
