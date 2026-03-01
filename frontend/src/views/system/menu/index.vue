<template>
  <div class="menu-container">
    <el-card class="search-card">
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="菜单名称">
          <el-input v-model="searchForm.menuName" placeholder="请输入菜单名称" clearable />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择状态" clearable>
            <el-option label="正常" value="0" />
            <el-option label="停用" value="1" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">
            <el-icon><Search /></el-icon>搜索
          </el-button>
          <el-button @click="handleReset">
            <el-icon><Refresh /></el-icon>重置
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-card class="table-card">
      <template #header>
        <div class="card-header">
          <span>菜单列表</span>
        </div>
      </template>
      
      <el-table
        :data="tableData"
        v-loading="loading"
        row-key="menuId"
        :tree-props="{ children: 'children', hasChildren: 'hasChildren' }"
        stripe
      >
        <el-table-column prop="menuName" label="菜单名称" />
        <el-table-column prop="icon" label="图标" width="100">
          <template #default="{ row }">
            <el-icon v-if="row.icon"><component :is="row.icon" /></el-icon>
          </template>
        </el-table-column>
        <el-table-column prop="orderNum" label="排序" width="80" />
        <el-table-column prop="path" label="路由地址" />
        <el-table-column prop="component" label="组件路径" />
        <el-table-column prop="menuType" label="类型" width="80">
          <template #default="{ row }">
            <el-tag v-if="row.menuType === 'M'" type="warning">目录</el-tag>
            <el-tag v-else-if="row.menuType === 'C'" type="success">菜单</el-tag>
            <el-tag v-else type="info">按钮</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === '0' ? 'success' : 'danger'">
              {{ row.status === '0' ? '正常' : '停用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="createTime" label="创建时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.createTime) }}
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { Search, Refresh } from '@element-plus/icons-vue'
import { getMenuList } from '@/api/menu'
import { formatDate } from '@/utils/date'

const loading = ref(false)
const tableData = ref([])

const searchForm = reactive({
  menuName: '',
  status: ''
})

const fetchData = async () => {
  loading.value = true
  try {
    const res = await getMenuList(searchForm)
    tableData.value = buildTree(res.data || res || [])
  } catch (e) {
    console.error('获取菜单列表失败:', e)
  } finally {
    loading.value = false
  }
}

const buildTree = (list) => {
  const map = {}
  const roots = []
  
  list.forEach(item => {
    map[item.menuId] = { ...item, children: [] }
  })
  
  list.forEach(item => {
    if (item.parentId === 0) {
      roots.push(map[item.menuId])
    } else if (map[item.parentId]) {
      map[item.parentId].children.push(map[item.menuId])
    }
  })
  
  return roots
}

const handleSearch = () => {
  fetchData()
}

const handleReset = () => {
  searchForm.menuName = ''
  searchForm.status = ''
  handleSearch()
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped lang="scss">
.menu-container {
  .search-card {
    margin-bottom: 16px;
  }
  
  .table-card {
    .card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
  }
}
</style>
