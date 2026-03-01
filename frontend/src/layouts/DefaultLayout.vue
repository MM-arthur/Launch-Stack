<template>
  <el-container class="layout-container">
    <el-aside :width="sidebarWidth" class="layout-aside">
      <div class="logo">
        <span v-if="appStore.sidebar">FontPlus</span>
        <span v-else>FP</span>
      </div>
      <el-menu
        :default-active="activeMenu"
        :collapse="!appStore.sidebar"
        :router="true"
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409EFF"
        class="sidebar-menu"
      >
        <template v-for="route in filteredMenuRoutes" :key="route.path || route.name">
          <template v-if="route.children && route.children.length > 0">
            <el-sub-menu :index="route.path || route.name">
              <template #title>
                <el-icon v-if="route.meta?.icon">
                  <component :is="getIcon(route.meta.icon)" />
                </el-icon>
                <span>{{ route.meta?.title || route.name }}</span>
              </template>
              <el-menu-item 
                v-for="child in route.children" 
                :key="child.path || child.name"
                :index="resolvePath(route.path, child.path)"
              >
                <el-icon v-if="child.meta?.icon">
                  <component :is="getIcon(child.meta.icon)" />
                </el-icon>
                <span>{{ child.meta?.title || child.name }}</span>
              </el-menu-item>
            </el-sub-menu>
          </template>
          <template v-else>
            <el-menu-item :index="route.path">
              <el-icon v-if="route.meta?.icon">
                <component :is="getIcon(route.meta.icon)" />
              </el-icon>
              <span>{{ route.meta?.title || route.name }}</span>
            </el-menu-item>
          </template>
        </template>
      </el-menu>
    </el-aside>
    
    <el-container class="layout-main">
      <el-header class="layout-header">
        <div class="header-left">
          <el-icon class="toggle-btn" @click="toggleSidebar">
            <Fold v-if="appStore.sidebar" />
            <Expand v-else />
          </el-icon>
          <el-breadcrumb separator="/">
            <el-breadcrumb-item v-for="item in breadcrumbs" :key="item.path">
              {{ item.meta?.title || item.name }}
            </el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        
        <div class="header-right">
          <el-dropdown @command="handleCommand">
            <span class="user-info">
              <el-avatar :size="32" icon="UserFilled" />
              <span class="username">{{ authStore.userInfo?.nickName || authStore.userInfo?.userName || '用户' }}</span>
              <el-icon><ArrowDown /></el-icon>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      
      <el-main class="layout-content">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAppStore } from '@/stores/app'
import { useAuthStore } from '@/stores/auth'
import { routes } from '@/router'
import {
  HomeFilled, Setting, User, UserFilled, Menu, Monitor, Box,
  ChatDotRound, ChatLineRound, Fold, Expand, ArrowDown
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()
const appStore = useAppStore()
const authStore = useAuthStore()

const sidebarWidth = computed(() => appStore.sidebar ? '210px' : '64px')
const activeMenu = computed(() => route.path)
const breadcrumbs = computed(() => {
  const matched = route.matched.filter(item => item.meta?.title)
  return matched
})

const iconMap = {
  'HomeFilled': HomeFilled,
  'Setting': Setting,
  'User': User,
  'UserFilled': UserFilled,
  'Menu': Menu,
  'Monitor': Monitor,
  'Box': Box,
  'ChatDotRound': ChatDotRound,
  'ChatLineRound': ChatLineRound,
  'system': Setting,
  'monitor': Monitor,
  'user': User,
  'menu': Menu,
  'box': Box
}

const getIcon = (iconName) => {
  if (!iconName) return null
  return iconMap[iconName] || iconMap[iconName.toLowerCase()] || null
}

const resolvePath = (basePath, path) => {
  if (!path) return basePath
  if (path.startsWith('/')) return path
  const base = basePath.startsWith('/') ? basePath : '/' + basePath
  return base + '/' + path
}

const staticMenuRoutes = computed(() => {
  const mainRoute = routes.find(r => r.path === '/')
  return mainRoute?.children || []
})

const filteredMenuRoutes = computed(() => {
  const backendMenus = authStore.routers || []
  
  if (backendMenus.length === 0) {
    return staticMenuRoutes.value
  }
  
  const allowedPaths = new Set()
  const allowedNames = new Set()
  
  const collectMenuInfo = (menus, parentPath = '') => {
    menus.forEach(menu => {
      const menuPath = menu.path?.startsWith('/') ? menu.path : (parentPath + '/' + (menu.path || ''))
      if (menu.path) allowedPaths.add(menuPath)
      if (menu.name) allowedNames.add(menu.name)
      if (menu.children) {
        collectMenuInfo(menu.children, menuPath)
      }
    })
  }
  
  collectMenuInfo(backendMenus)
  
  return staticMenuRoutes.value.filter(menuRoute => {
    const routePath = menuRoute.path?.startsWith('/') ? menuRoute.path : '/' + menuRoute.path
    const routeName = menuRoute.name
    
    if (allowedPaths.has(routePath) || allowedNames.has(routeName)) {
      if (menuRoute.children && menuRoute.children.length > 0) {
        menuRoute.children = menuRoute.children.filter(child => {
          const childPath = routePath + '/' + child.path
          return allowedPaths.has(childPath) || allowedNames.has(child.name)
        })
      }
      return true
    }
    return false
  })
})

const toggleSidebar = () => {
  appStore.toggleSidebar()
}

const handleCommand = (command) => {
  if (command === 'logout') {
    authStore.logoutAction()
  } else if (command === 'profile') {
    router.push('/system/user/profile')
  }
}
</script>

<style scoped lang="scss">
.layout-container {
  height: 100vh;
}

.layout-aside {
  background-color: #304156;
  transition: width 0.3s;
  overflow: hidden;
}

.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 20px;
  font-weight: bold;
  background-color: #263445;
}

.sidebar-menu {
  border-right: none;
  height: calc(100vh - 60px);
  overflow-y: auto;
  
  &:not(.el-menu--collapse) {
    width: 210px;
  }
}

.layout-main {
  flex-direction: column;
}

.layout-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: white;
  box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);
  padding: 0 20px;
  height: 60px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 16px;
}

.toggle-btn {
  font-size: 20px;
  cursor: pointer;
  color: #606266;
  
  &:hover {
    color: #409EFF;
  }
}

.header-right {
  display: flex;
  align-items: center;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  
  .username {
    color: #606266;
  }
}

.layout-content {
  background-color: #f0f2f5;
  padding: 20px;
  overflow-y: auto;
}

.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}

@media (max-width: 768px) {
  .layout-aside {
    position: fixed;
    left: 0;
    top: 0;
    z-index: 1000;
    height: 100vh;
  }
  
  .header-left .el-breadcrumb {
    display: none;
  }
}
</style>
