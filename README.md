# 🚀 Launch Stack

<div align="center">

**从前后端到全栈的起飞平台**

一个全栈项目框架，集成 AI 智能体服务与 RBAC 权限管理

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.12+-green.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/vue-3.4+-brightgreen.svg)](https://vuejs.org/)

[English](README_EN.md) | 简体中文

</div>

---

## 📖 项目简介

**Launch Stack** 是一个现代化的全栈应用框架，专为想要从传统前后端开发转型为全栈工程师的开发者设计。项目采用前后端分离架构，集成了当下热门的 AI 智能体服务，是学习全栈开发的理想起点。

### 🎯 设计理念

- **起步友好**: 清晰的代码结构，完善的注释文档，适合学习者快速上手
- **技术前沿**: 采用最新的技术栈，紧跟行业发展趋势
- **实战导向**: 包含真实业务场景，不只是简单的 Demo
- **AI 赋能**: 集成 LangChain/LangGraph，体验 AI 应用开发

---

## ✨ 核心特性

| 特性 | 说明 |
|------|------|
| 🔐 **RBAC 权限系统** | 完整的用户-角色-菜单权限管理，企业级权限模型 |
| 🤖 **AI 智能体服务** | LangGraph 多智能体架构，支持 RAG、语音识别 |
| 🎨 **现代化前端** | Vue 3 + Element Plus，响应式设计 |
| ⚡ **高性能后端** | FastAPI 异步框架，自动生成 API 文档 |
| 📦 **开箱即用** | 完善的默认配置，快速启动开发 |

---

## 🛠 技术栈

### 后端

| 技术 | 版本 | 说明 |
|------|------|------|
| Python | 3.12+ | 编程语言 |
| FastAPI | 0.109.0 | 高性能 Web 框架 |
| SQLAlchemy | 2.0.25 | ORM 框架 |
| LangChain | 0.3.x | LLM 应用框架 |
| LangGraph | 0.2.x | 智能体工作流 |
| FAISS | - | 向量检索 |

### 前端

| 技术 | 版本 | 说明 |
|------|------|------|
| Vue | 3.4.0 | 渐进式框架 |
| Vite | 5.0.0 | 构建工具 |
| Pinia | 2.1.0 | 状态管理 |
| Element Plus | 2.5.0 | UI 组件库 |
| ECharts | 5.5.0 | 数据可视化 |

---

## 📁 项目结构

```
launch-stack/
├── backend/                      # 后端项目
│   ├── app/
│   │   ├── api/                  # API 接口层
│   │   ├── core/                 # 核心配置
│   │   ├── models/               # 数据模型
│   │   ├── schemas/              # 数据传输对象
│   │   ├── services/             # 业务逻辑层
│   │   ├── repositories/         # 数据访问层
│   │   ├── aiservice/            # AI 智能体服务
│   │   │   ├── rag/              # RAG 检索增强
│   │   │   ├── speech_recognition/ # 语音识别
│   │   │   └── mcp_server/       # MCP 工具服务
│   │   └── utils/                # 工具函数
│   ├── requirements.txt
│   └── README.md
│
├── frontend/                     # 前端项目
│   ├── src/
│   │   ├── api/                  # API 接口封装
│   │   ├── components/           # 公共组件
│   │   ├── layouts/              # 布局组件
│   │   ├── router/               # 路由配置
│   │   ├── stores/               # Pinia 状态管理
│   │   └── views/                # 页面组件
│   ├── package.json
│   └── README.md
│
├── .gitignore
├── LICENSE
├── README.md                     # 中文文档
└── README_EN.md                  # 英文文档
```

---

## 🚀 快速开始

### 环境要求

- Python 3.12+
- Node.js 16+
- SQLite（已内置）

### 后端启动

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，配置必要的密钥

# 启动服务
uvicorn app.main:app --reload --port 8000
```

### 前端启动

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 访问地址

| 服务 | 地址 |
|------|------|
| 前端应用 | http://localhost:3000 |
| 后端 API | http://localhost:8000 |
| API 文档 (Swagger) | http://localhost:8000/docs |
| API 文档 (ReDoc) | http://localhost:8000/redoc |

### 默认账户

| 用户名 | 密码 | 角色 |
|--------|------|------|
| admin | admin123 | 超级管理员 |

---

## 📚 功能模块

### 系统管理
- **用户管理**: 用户 CRUD、密码重置、状态管理
- **角色管理**: 角色 CRUD、权限分配
- **菜单管理**: 动态菜单配置、路由管理

### 生产管理
- **产品管理**: 产品 CRUD、分类管理

### AI 助手
- **智能对话**: WebSocket 实时聊天
- **语音识别**: 语音转文字
- **RAG 检索**: 基于知识库的问答
- **意图识别**: 自动分析问题类型

---

## 🏗 架构设计

### 后端三层架构

```
┌─────────────────────────────────────────────────────────────┐
│                        API Layer                             │
│            接收请求、参数验证、返回响应                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      Service Layer                           │
│                  业务逻辑处理、事务管理                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Repository Layer                          │
│                  数据库操作、SQL 封装                          │
└─────────────────────────────────────────────────────────────┘
```

### RBAC 权限模型

```
用户 (User) ←→ 用户角色关联 (UserRole) ←→ 角色 (Role)
                                              │
                                              ▼
                                    角色菜单关联 (RoleMenu)
                                              │
                                              ▼
                                         菜单 (Menu)
```

### AI 智能体架构

```
用户输入 → 语音转文字 → 文本优化 → 意图识别 → 路由决策
                                              │
                              ┌───────────────┴───────────────┐
                              ▼                               ▼
                        RAG 检索                        LLM 生成
                              │                               │
                              └───────────────┬───────────────┘
                                              ▼
                                         AI 回复输出
```

---

## ⚙️ 配置说明

### 后端环境变量

```env
# 应用配置
APP_NAME=Launch Stack API
APP_VERSION=1.0.0
DEBUG=True

# 数据库
DATABASE_URL=sqlite:///./database.sqlite

# JWT 配置
JWT_SECRET_KEY=your-secret-key-here
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24

# CORS
CORS_ORIGINS=["*"]

# AI 服务（可选）
MOONSHOT_API_KEY=your-moonshot-api-key
MOONSHOT_MODEL=moonshot-v1-8k
OPENAI_API_KEY=your-openai-api-key
TAVILY_API_KEY=your-tavily-api-key

# 嵌入模型（可选）
EMBEDDING_MODEL_NAME_PATH=app/aiservice/rag/models/all-MiniLM-L6-v2/all-MiniLM-L6-v2-main
EMBEDDING_MODEL_CACHE_PATH=app/aiservice/rag/models

# 自定义 API 模型（可选）
API_custom_model_url=
API_custom_model_username=
API_custom_model_password=
```

### 前端环境变量

```env
# 开发环境
VITE_API_BASE_URL=http://localhost:8000/api/v1

# 生产环境
VITE_API_BASE_URL=/api/v1
```

---

## 📖 学习路径

### 对于后端开发者

1. 从 `backend/app/main.py` 入口开始
2. 学习 FastAPI 路由和依赖注入
3. 理解三层架构的设计思想
4. 探索 AI 服务集成方式

### 对于前端开发者

1. 从 `frontend/src/main.js` 入口开始
2. 学习 Vue 3 组合式 API
3. 理解 Pinia 状态管理
4. 探索路由守卫和权限控制

### 对于全栈初学者

1. 先启动项目，体验完整功能
2. 阅读代码注释，理解架构设计
3. 尝试添加新功能模块
4. 学习 AI 服务集成

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

---

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源。

---

## 🙏 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代、快速的 Web 框架
- [Vue.js](https://vuejs.org/) - 渐进式 JavaScript 框架
- [Element Plus](https://element-plus.org/) - Vue 3 UI 组件库
- [LangChain](https://langchain.com/) - LLM 应用开发框架
- [LangGraph](https://langchain-ai.github.io/langgraph/) - 智能体工作流

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star！**

Made with ❤️ by Launch Stack Team

</div>
