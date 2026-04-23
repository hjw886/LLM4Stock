<template>
  <div class="search-page">
    <h2 class="page-title">股票搜索</h2>

    <!-- 搜索框 -->
    <div class="search-box">
      <el-input
        v-model="searchQuery"
        placeholder="输入股票代码或名称搜索"
        size="large"
        clearable
        @keyup.enter="handleSearch"
      >
        <template #append>
          <el-button :icon="Search" @click="handleSearch" />
        </template>
      </el-input>
    </div>

    <!-- 搜索结果 -->
    <div v-if="loading" class="loading">
      <el-icon class="is-loading"><Loading /></el-icon>
      <span>搜索中...</span>
    </div>

    <div v-else-if="searchResults.length > 0" class="search-results">
      <div class="card">
        <div class="card-title">搜索结果</div>
        <el-table :data="searchResults" stripe style="width: 100%">
          <el-table-column prop="code" label="代码" width="100" />
          <el-table-column prop="name" label="名称" width="150" />
          <el-table-column prop="market" label="市场" width="100" />
          <el-table-column label="操作" width="120">
            <template #default="{ row }">
              <el-button
                type="primary"
                size="small"
                @click="goToPrediction(row.code)"
              >
                预测
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <div v-else-if="searched" class="empty-state">
      <div class="empty-icon">N</div>
      <div class="empty-text">未找到相关股票</div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { searchStocks } from '@/api'
import { Search, Loading } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const router = useRouter()
const searchQuery = ref('')
const searchResults = ref([])
const loading = ref(false)
const searched = ref(false)

const handleSearch = async () => {
  if (!searchQuery.value.trim()) {
    ElMessage.warning('请输入搜索关键词')
    return
  }

  loading.value = true
  searched.value = false

  try {
    const results = await searchStocks(searchQuery.value)
    searchResults.value = results || []
    searched.value = true
  } catch (e) {
    console.error('搜索失败:', e)
    searchResults.value = []
  } finally {
    loading.value = false
  }
}

const goToPrediction = (code) => {
  router.push({ name: 'StockPrediction', query: { code } })
}
</script>

<style lang="scss" scoped>
.search-page {
  .page-title {
    font-size: 24px;
    margin-bottom: 24px;
  }

  .search-box {
    margin-bottom: 24px;

    .el-input {
      max-width: 600px;
    }
  }
}
</style>
