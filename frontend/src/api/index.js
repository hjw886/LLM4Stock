/**
 * API 调用封装
 * 基于 Axios 的 HTTP 请求封装
 */
import axios from 'axios'
import { ElMessage } from 'element-plus'

// 创建 Axios 实例
const api = axios.create({
  // 开发环境使用相对路径，Vite 会代理到后端
  baseURL: '/api/v1',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器
api.interceptors.request.use(
  (config) => {
    // 可以在这里添加 token 等认证信息
    return config
  },
  (error) => {
    console.error('请求错误:', error)
    return Promise.reject(error)
  }
)

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    const { data } = response
    // 如果返回 success: false，显示错误信息
    if (data.success === false) {
      ElMessage.error(data.error || '请求失败')
      return Promise.reject(new Error(data.error))
    }
    return data
  },
  (error) => {
    // 处理网络错误
    if (error.code === 'ECONNABORTED') {
      ElMessage.error('请求超时，请稍后重试')
    } else if (error.response) {
      // 服务器返回错误状态码
      const status = error.response.status
      if (status === 400) {
        ElMessage.error(error.response.data?.error || '请求参数错误')
      } else if (status === 404) {
        ElMessage.error('资源不存在')
      } else if (status >= 500) {
        ElMessage.error('服务器错误，请稍后重试')
      }
    } else {
      ElMessage.error('网络连接失败，请检查网络')
    }
    return Promise.reject(error)
  }
)

// ============ API 方法 ============

/**
 * 健康检查
 */
export const healthCheck = () => {
  return api.get('/health')
}

/**
 * 获取市场概览
 */
export const getMarketAll = () => {
  return api.get('/market_all')
}

/**
 * 获取热门股票
 */
export const getHotStocks = () => {
  return api.get('/hot_stocks')
}

/**
 * 获取资金流向
 */
export const getFundFlow = () => {
  return api.get('/fund_flow')
}

/**
 * 搜索股票
 * @param {string} q - 搜索关键词
 */
export const searchStocks = (q) => {
  return api.get('/search_stocks', { params: { q } })
}

/**
 * 获取股票历史数据
 * @param {string} stockCode - 股票代码
 * @param {number} days - 历史天数
 */
export const getStockHistory = (stockCode, days = 90) => {
  return api.get(`/stock_history/${stockCode}`, { params: { days } })
}

/**
 * 股票趋势预测
 * @param {object} data - 预测参数
 */
export const predictStock = (data) => {
  return api.post('/predict', data)
}

/**
 * GLM 策略对话
 * @param {object} data - 对话参数
 */
export const glmStrategyChat = (data) => {
  return api.post('/glm_strategy_chat', data)
}

// 导出默认实例
export default api
