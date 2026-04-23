<template>
  <div class="prediction-page">
    <h2 class="page-title">股票趋势预测</h2>

    <!-- 预测表单 -->
    <div class="card">
      <div class="card-title">参数设置</div>
      <el-form :model="form" label-width="120px">
        <el-form-item label="股票代码">
          <el-input
            v-model="form.stockCode"
            placeholder="请输入6位股票代码"
            maxlength="6"
            style="max-width: 300px"
          />
        </el-form-item>
        <el-form-item label="历史天数">
          <el-select v-model="form.historyDays" style="max-width: 200px">
            <el-option :value="30" label="30天" />
            <el-option :value="60" label="60天" />
            <el-option :value="90" label="90天" />
            <el-option :value="180" label="180天" />
          </el-select>
        </el-form-item>
        <el-form-item label="预测周期">
          <el-select v-model="form.timeWindow" style="max-width: 200px">
            <el-option :value="5" label="5天" />
            <el-option :value="10" label="10天" />
            <el-option :value="20" label="20天" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handlePredict" :loading="predicting">
            开始预测
          </el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 预测结果 -->
    <div v-if="predictionResult" class="card">
      <div class="card-title">预测结果</div>
      <div class="prediction-content">
        <div class="prediction-summary">
          <div class="summary-item">
            <span class="summary-label">股票代码</span>
            <span class="summary-value">{{ predictionResult.stock_code }}</span>
          </div>
          <div class="summary-item">
            <span class="summary-label">预测方向</span>
            <span :class="['summary-value', predictionResult.direction >= 0 ? 'up' : 'down']">
              {{ predictionResult.direction >= 0 ? '上涨' : '下跌' }}
            </span>
          </div>
          <div class="summary-item">
            <span class="summary-label">置信度</span>
            <span class="summary-value">{{ (predictionResult.confidence * 100).toFixed(1) }}%</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 历史走势图表 -->
    <div v-if="historyData.length > 0" class="card">
      <div class="card-title">历史走势</div>
      <div ref="chartRef" class="chart-container"></div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, watch, nextTick } from 'vue'
import { useRoute } from 'vue-router'
import { predictStock, getStockHistory } from '@/api'
import * as echarts from 'echarts'
import { ElMessage } from 'element-plus'

const route = useRoute()
const chartRef = ref(null)
let chartInstance = null

const form = reactive({
  stockCode: '',
  historyDays: 90,
  timeWindow: 20
})

const predicting = ref(false)
const predictionResult = ref(null)
const historyData = ref([])

onMounted(() => {
  // 从路由参数获取股票代码
  if (route.query.code) {
    form.stockCode = route.query.code
    loadHistory()
  }
})

watch(() => route.query.code, (newCode) => {
  if (newCode) {
    form.stockCode = newCode
    loadHistory()
  }
})

const loadHistory = async () => {
  if (!form.stockCode || form.stockCode.length !== 6) return

  try {
    const res = await getStockHistory(form.stockCode, form.historyDays)
    if (res.success && res.data) {
      historyData.value = res.data
      nextTick(() => {
        renderChart()
      })
    }
  } catch (e) {
    console.error('加载历史数据失败:', e)
  }
}

const handlePredict = async () => {
  if (!form.stockCode || form.stockCode.length !== 6) {
    ElMessage.warning('请输入有效的6位股票代码')
    return
  }

  predicting.value = true

  try {
    // 先加载历史数据
    await loadHistory()

    // 执行预测
    const res = await predictStock({
      stock_code: form.stockCode,
      history_days: form.historyDays,
      time_window: form.timeWindow,
      factors: []
    })

    predictionResult.value = res.data
    ElMessage.success('预测完成')
  } catch (e) {
    console.error('预测失败:', e)
    ElMessage.error('预测失败，请稍后重试')
  } finally {
    predicting.value = false
  }
}

const renderChart = () => {
  if (!chartRef.value || historyData.value.length === 0) return

  if (chartInstance) {
    chartInstance.dispose()
  }

  chartInstance = echarts.init(chartRef.value)

  const dates = historyData.value.map(item => item.date)
  const prices = historyData.value.map(item => item.close)

  const option = {
    tooltip: {
      trigger: 'axis'
    },
    xAxis: {
      type: 'category',
      data: dates,
      boundaryGap: false
    },
    yAxis: {
      type: 'value'
    },
    series: [{
      name: '收盘价',
      type: 'line',
      data: prices,
      smooth: true,
      lineStyle: {
        width: 2
      },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(26, 115, 232, 0.3)' },
          { offset: 1, color: 'rgba(26, 115, 232, 0.05)' }
        ])
      }
    }],
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    }
  }

  chartInstance.setOption(option)
}
</script>

<style lang="scss" scoped>
.prediction-page {
  .page-title {
    font-size: 24px;
    margin-bottom: 24px;
  }

  .prediction-summary {
    display: flex;
    gap: 40px;
    flex-wrap: wrap;
  }

  .summary-item {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }

  .summary-label {
    color: var(--text-secondary);
    font-size: 14px;
  }

  .summary-value {
    font-size: 20px;
    font-weight: 600;

    &.up {
      color: var(--danger-color);
    }

    &.down {
      color: var(--success-color);
    }
  }

  .chart-container {
    width: 100%;
    height: 400px;
  }
}
</style>
