# Launch Stack Frontend

基于 Vue 3 + Vite + Element Plus 的现代化前端管理系统

## 技术栈

| 技术 | 版本 | 说明 |
|------|------|------|
| Vue | 3.4.0 | 渐进式 JavaScript 框架 |
| Vite | 5.0.0 | 下一代前端构建工具 |
| Vue Router | 4.2.0 | Vue.js 官方路由 |
| Pinia | 2.1.0 | Vue 3 状态管理库 |
| Axios | 1.6.0 | HTTP 客户端 |
| Element Plus | 2.5.0 | Vue 3 UI 组件库 |
| ECharts | 5.5.0 | 数据可视化图表库 |
| NProgress | 0.2.0 | 页面加载进度条 |
| Day.js | 1.11.0 | 轻量级日期处理库 |

## 目录结构

```
frontend/
├── public/                       # 静态资源
│   └── vite.svg
├── src/
│   ├── api/                      # API 接口封装
│   │   ├── index.js              # Axios 实例配置
│   │   ├── auth.js               # 认证接口
│   │   ├── user.js               # 用户接口
│   │   ├── role.js               # 角色接口
│   │   ├── menu.js               # 菜单接口
│   │   ├── product.js            # 产品接口
│   │   └── ai.js                # AI 接口
│   ├── assets/                   # 资源文件
│   │   └── vue.svg
│   ├── components/               # 公共组件
│   │   └── HelloWorld.vue
│   ├── composables/              # 组合式函数
│   │   └── useResponsive.js     # 响应式处理
│   ├── layouts/                  # 布局组件
│   │   └── DefaultLayout.vue     # 默认布局
│   ├── router/                   # 路由配置
│   │   └── index.js             # 路由定义
│   ├── stores/                   # Pinia 状态管理
│   │   ├── index.js             # Store 入口
│   │   ├── auth.js              # 认证状态
│   │   └── app.js               # 应用状态
│   ├── utils/                    # 工具函数
│   │   ├── auth.js              # Token 管理
│   │   └── date.js              # 日期处理
│   ├── views/                    # 页面组件
│   │   ├── login/               # 登录页
│   │   │   └── index.vue
│   │   ├── dashboard/           # 首页
│   │   │   └── index.vue
│   │   ├── system/              # 系统管理
│   │   │   ├── user/           # 用户管理
│   │   │   ├── role/           # 角色管理
│   │   │   └── menu/           # 菜单管理
│   │   ├── production/          # 生产管理
│   │   │   └── product/        # 产品管理
│   │   ├── ai/                 # AI 助手
│   │   │   └── chat/           # 智能对话
│   │   └── error/              # 错误页
│   │       └── 404.vue
│   ├── App.vue                  # 根组件
│   ├── main.js                  # 应用入口
│   └── style.css               # 全局样式
├── .env.development            # 开发环境变量
├── .env.production             # 生产环境变量
├── .gitignore                 # Git 忽略文件
├── index.html                 # HTML 模板
├── package.json               # 项目配置
├── vite.config.js            # Vite 配置
└── README.md                # 说明文档
```

## 功能模块

### 1. 认证模块
- 用户登录（支持验证码）
- 用户登出
- Token 自动刷新
- 路由守卫

### 2. 系统管理
- **用户管理**: 用户列表、新增、编辑、删除、重置密码、状态管理
- **角色管理**: 角色列表、新增、编辑、删除、权限分配
- **菜单管理**: 菜单列表、新增、编辑、删除、动态路由

### 3. 生产管理
- **产品管理**: 产品列表、新增、编辑、删除、状态管理、分类筛选

### 4. AI 助手
- **智能对话**: 实时聊天界面
- **语音输入**: 支持语音转文字
- **流式输出**: 实时显示 AI 回复

## 快速开始

### 环境要求
- Node.js 16+
- npm 或 yarn 或 pnpm

### 安装依赖
```bash
npm install
```

### 配置环境变量

开发环境配置 (`.env.development`):
```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

生产环境配置 (`.env.production`):
```env
VITE_API_BASE_URL=/api/v1
```

### 启动开发服务器
```bash
npm run dev
```
访问: http://localhost:3000

### 构建生产版本
```bash
npm run build
```

### 预览生产构建
```bash
npm run preview
```

## 默认账户

| 用户名 | 密码 | 角色 |
|--------|------|------|
| admin | admin123 | 超级管理员 |

## API 请求封装

### Axios 配置
- 基础 URL: 通过环境变量配置
- 超时时间: 30 秒
- 请求拦截器: 自动添加 Token
- 响应拦截器: 统一错误处理

### 认证流程
```
1. 用户登录 → 获取 Token
2. Token 存储到 localStorage
3. Axios 拦截器自动添加 Authorization 头
4. 请求后端 API
5. 401 错误 → 自动跳转登录页
```

## 路由配置

### 路由模式
- 使用 `createWebHistory` 模式
- 支持动态路由加载

### 路由守卫
```javascript
- 未登录 → 跳转登录页
- 已登录 → 获取用户信息和路由
- Token 失效 → 清除状态并跳转登录页
```

### 白名单路由
- `/login` - 登录页
- `/404` - 404 页面

## 状态管理

### Pinia Stores

#### auth.js - 认证状态
```javascript
{
  token: '',           // 登录令牌
  userInfo: null,      // 用户信息
  routers: [],         // 路由菜单
  captcha: {},         // 验证码
  isLoggedIn,          // 是否登录
  permissions,         // 权限列表
  roles,              // 角色列表
  roleIds             // 角色ID列表
}
```

#### app.js - 应用状态
```javascript
{
  // 应用级状态
}
```

## UI 组件库

### Element Plus
- 完整的 Vue 3 组件库
- 按需引入
- 自定义主题

### 常用组件
- `el-table` - 表格
- `el-form` - 表单
- `el-dialog` - 对话框
- `el-message` - 消息提示
- `el-pagination` - 分页
- `el-menu` - 菜单

## 样式规范

### CSS 预处理器
- 使用 Sass/SCSS

### 命名规范
- BEM 命名法（可选）
- 组件样式使用 `scoped`

### 响应式设计
- 使用 `useResponsive` composable
- 支持移动端适配

## 开发指南

### 添加新页面
1. 在 `src/views/` 创建页面组件
2. 在 `src/router/index.js` 添加路由
3. 在 `src/api/` 创建 API 接口（如需要）
4. 在 `src/stores/` 创建状态（如需要）

### 添加新 API
1. 在 `src/api/` 创建对应的 API 文件
2. 使用 `service` 实例发起请求
3. 在组件中调用 API 方法

### 环境变量
- 所有环境变量以 `VITE_` 开头
- 通过 `import.meta.env.VITE_XXX` 访问

## 浏览器支持

| Chrome | Edge | Firefox | Safari |
|--------|------|---------|---------|
| 最新版 | 最新版 | 最新版 | 最新版 |

## 性能优化

### 构建优化
- Vite 快速冷启动
- 按需加载路由
- 代码分割

### 运行时优化
- 虚拟滚动（大数据列表）
- 防抖节流
- 图片懒加载

## License

MIT
