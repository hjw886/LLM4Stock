import { createRouter, createWebHistory } from 'vue-router'
import Home from '@/pages/Home.vue'
import StockSearch from '@/pages/StockSearch.vue'
import StockPrediction from '@/pages/StockPrediction.vue'
import MarketOverview from '@/pages/MarketOverview.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home,
    meta: { title: '首页' }
  },
  {
    path: '/search',
    name: 'StockSearch',
    component: StockSearch,
    meta: { title: '股票搜索' }
  },
  {
    path: '/prediction',
    name: 'StockPrediction',
    component: StockPrediction,
    meta: { title: '股票预测' }
  },
  {
    path: '/market',
    name: 'MarketOverview',
    component: MarketOverview,
    meta: { title: '市场概览' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 路由守卫 - 设置页面标题
router.beforeEach((to, from, next) => {
  document.title = to.meta.title ? `${to.meta.title} - LLM4Stock` : 'LLM4Stock'
  next()
})

export default router
