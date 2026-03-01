<template>
  <div class="dashboard-container">
    <el-row :gutter="20">
      <el-col :xs="24" :sm="12" :lg="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon user-icon">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.userCount }}</div>
              <div class="stat-label">用户总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :xs="24" :sm="12" :lg="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon role-icon">
              <el-icon><UserFilled /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.roleCount }}</div>
              <div class="stat-label">角色总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :xs="24" :sm="12" :lg="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon product-icon">
              <el-icon><Box /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.productCount }}</div>
              <div class="stat-label">产品总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :xs="24" :sm="12" :lg="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon menu-icon">
              <el-icon><Menu /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.menuCount }}</div>
              <div class="stat-label">菜单总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :xs="24" :lg="16">
        <el-card>
          <template #header>
            <span>快捷入口</span>
          </template>
          <div class="quick-links">
            <div class="quick-link-item" @click="$router.push('/system/user')">
              <el-icon class="link-icon"><User /></el-icon>
              <span>用户管理</span>
            </div>
            <div class="quick-link-item" @click="$router.push('/system/role')">
              <el-icon class="link-icon"><UserFilled /></el-icon>
              <span>角色管理</span>
            </div>
            <div class="quick-link-item" @click="$router.push('/production/product')">
              <el-icon class="link-icon"><Box /></el-icon>
              <span>产品管理</span>
            </div>
            <div class="quick-link-item" @click="$router.push('/ai/chat')">
              <el-icon class="link-icon"><ChatDotRound /></el-icon>
              <span>AI助手</span>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :xs="24" :lg="8">
        <el-card>
          <template #header>
            <span>系统信息</span>
          </template>
          <div class="system-info">
            <div class="info-item">
              <span class="info-label">系统名称</span>
              <span class="info-value">FontPlus Admin</span>
            </div>
            <div class="info-item">
              <span class="info-label">系统版本</span>
              <span class="info-value">1.0.0</span>
            </div>
            <div class="info-item">
              <span class="info-label">前端框架</span>
              <span class="info-value">Vue 3 + Element Plus</span>
            </div>
            <div class="info-item">
              <span class="info-label">后端框架</span>
              <span class="info-value">FastAPI</span>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { User, UserFilled, Box, Menu, ChatDotRound } from '@element-plus/icons-vue'
import { getUserList } from '@/api/user'
import { getRoleList } from '@/api/role'
import { getProductList } from '@/api/product'
import { getMenuList } from '@/api/menu'

const stats = reactive({
  userCount: 0,
  roleCount: 0,
  productCount: 0,
  menuCount: 0
})

const fetchStats = async () => {
  try {
    const [userRes, roleRes, productRes, menuRes] = await Promise.all([
      getUserList({ pageNum: 1, pageSize: 1 }),
      getRoleList({ pageNum: 1, pageSize: 1 }),
      getProductList({ pageNum: 1, pageSize: 1 }),
      getMenuList()
    ])
    
    stats.userCount = userRes.total || 0
    stats.roleCount = roleRes.total || 0
    stats.productCount = productRes.total || 0
    stats.menuCount = (menuRes.data || menuRes || []).length
  } catch (e) {
    console.error('获取统计数据失败:', e)
  }
}

onMounted(() => {
  fetchStats()
})
</script>

<style scoped lang="scss">
.dashboard-container {
  .stat-card {
    .stat-content {
      display: flex;
      align-items: center;
      gap: 16px;
    }
    
    .stat-icon {
      width: 60px;
      height: 60px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 28px;
      color: white;
      
      &.user-icon {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      }
      
      &.role-icon {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
      }
      
      &.product-icon {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
      }
      
      &.menu-icon {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
      }
    }
    
    .stat-info {
      .stat-value {
        font-size: 28px;
        font-weight: bold;
        color: #303133;
      }
      
      .stat-label {
        font-size: 14px;
        color: #909399;
        margin-top: 4px;
      }
    }
  }
  
  .quick-links {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 16px;
    
    @media (max-width: 768px) {
      grid-template-columns: repeat(2, 1fr);
    }
    
    .quick-link-item {
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 20px;
      background: #f5f7fa;
      border-radius: 8px;
      cursor: pointer;
      transition: all 0.3s;
      
      &:hover {
        background: #e6e8eb;
        transform: translateY(-2px);
      }
      
      .link-icon {
        font-size: 32px;
        color: #409EFF;
        margin-bottom: 8px;
      }
      
      span {
        font-size: 14px;
        color: #606266;
      }
    }
  }
  
  .system-info {
    .info-item {
      display: flex;
      justify-content: space-between;
      padding: 12px 0;
      border-bottom: 1px solid #f0f0f0;
      
      &:last-child {
        border-bottom: none;
      }
      
      .info-label {
        color: #909399;
      }
      
      .info-value {
        color: #303133;
        font-weight: 500;
      }
    }
  }
}
</style>
