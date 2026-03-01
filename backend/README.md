# Launch Stack Backend API

基于 FastAPI 的 Python 后端服务（分层架构 + RBAC 权限控制 + AI智能体服务）

## 技术栈

| 技术 | 版本 | 说明 |
|------|------|------|
| Python | 3.12+ | 编程语言 |
| FastAPI | 0.109.0 | 高性能 Web 框架 |
| SQLAlchemy | 2.0.25 | ORM 框架 |
| Pydantic | 2.5.3 | 数据验证 |
| python-jose | 3.3.0 | JWT 认证 |
| bcrypt | 4.1.2 | 密码加密 |
| SQLite | - | 轻量级数据库 |
| LangChain | 0.3.14 | LLM 应用框架 |
| LangGraph | 0.2.64 | 智能体工作流 |
| PaddleSpeech | - | 语音识别 |
| FAISS | - | 向量检索 |

## 目录结构

```
backend/
├── app/                          # 主应用包
│   ├── api/                      # 接口层（Controller）
│   │   ├── v1/                   # API 版本控制
│   │   │   ├── __init__.py       # 路由聚合
│   │   │   ├── ai.py             # AI智能体接口
│   │   │   ├── auth.py           # 认证接口
│   │   │   ├── menu.py           # 菜单接口
│   │   │   ├── product.py        # 产品接口（示例模块）
│   │   │   ├── role.py           # 角色接口
│   │   │   └── user.py           # 用户接口
│   │   ├── __init__.py
│   │   └── deps.py               # 公共依赖（如获取当前用户）
│   │
│   ├── aiservice/                # AI智能体服务模块
│   │   ├── agents/               # 智能体
│   │   │   ├── __init__.py
│   │   │   └── multi_agent.py    # 统一LangGraph智能体
│   │   ├── llm/                  # 大语言模型
│   │   │   ├── __init__.py
│   │   │   └── custom_model.py   # 自定义API模型封装
│   │   ├── mcp/                  # MCP工具服务
│   │   │   ├── __init__.py
│   │   │   └── mcp_server_time.py
│   │   ├── ocr/                  # OCR服务
│   │   │   ├── __init__.py
│   │   │   └── paddle_ocr.py     # PaddleOCR封装
│   │   ├── rag/                  # RAG检索增强生成
│   │   │   ├── __init__.py
│   │   │   ├── rag.py            # RAG核心逻辑
│   │   │   └── models/           # 嵌入模型
│   │   │       └── all-MiniLM-L6-v2/
│   │   ├── speech/               # 语音服务
│   │   │   ├── __init__.py
│   │   │   └── speech_to_text.py # 语音转文字
│   │   ├── utils/                # 工具函数
│   │   │   ├── __init__.py
│   │   │   └── agent_driver.py   # Agent流式输出
│   │   └── __init__.py
│   │
│   ├── services/                 # 业务逻辑层（Service）
│   │   ├── __init__.py
│   │   ├── auth_service.py       # 认证业务逻辑
│   │   ├── menu_service.py       # 菜单业务逻辑
│   │   ├── product_service.py    # 产品业务逻辑
│   │   ├── role_service.py       # 角色业务逻辑
│   │   └── user_service.py       # 用户业务逻辑
│   │
│   ├── repositories/             # 数据访问层（Repository/DAO）
│   │   ├── __init__.py
│   │   ├── product_repo.py       # 产品数据库操作
│   │   └── user_repo.py          # 用户/角色/菜单数据库操作
│   │
│   ├── models/                   # 数据库模型（Entity）
│   │   ├── __init__.py
│   │   ├── user.py               # 用户实体
│   │   ├── role.py               # 角色实体
│   │   ├── menu.py               # 菜单实体
│   │   ├── product.py            # 产品实体（示例模块）
│   │   ├── user_role.py          # 用户-角色关联表
│   │   └── role_menu.py          # 角色-菜单关联表
│   │
│   ├── schemas/                  # 数据传输对象（DTO/VO）
│   │   ├── __init__.py
│   │   ├── auth.py               # 认证相关 DTO
│   │   ├── product.py            # 产品相关 DTO
│   │   ├── role.py               # 角色相关 DTO
│   │   └── user.py               # 用户相关 DTO
│   │
│   ├── core/                     # 核心配置
│   │   ├── __init__.py
│   │   ├── config.py             # 应用配置
│   │   ├── security.py           # JWT 认证
│   │   ├── captcha.py            # 验证码服务
│   │   └── exceptions.py         # 自定义异常
│   │
│   ├── utils/                    # 工具函数
│   │   ├── __init__.py
│   │   └── helpers.py            # 通用工具
│   │
│   ├── __init__.py
│   ├── database.py               # 数据库连接
│   └── main.py                   # 应用入口
│
├── tests/                        # 测试目录
│   ├── __init__.py
│   ├── conftest.py
│   └── test_user.py
│
├── .env                          # 环境变量配置
├── .env.example                  # 环境变量示例
├── .gitignore                    # Git 忽略文件
├── database.sqlite               # SQLite 数据库文件
├── mcp_config.json               # MCP服务配置
├── requirements.txt              # 依赖管理
└── README.md
```

## 功能模块

### 1. 认证模块 (Auth)
- 用户登录（支持用户名/GID登录）
- 用户注册
- 用户登出
- 图形验证码

### 2. 用户管理 (User)
- 用户列表查询（分页、筛选）
- 用户详情查询
- 新增用户
- 编辑用户
- 删除用户（软删除）
- 重置密码
- 修改用户状态
- 个人中心
- 修改个人信息
- 修改个人密码

### 3. 角色管理 (Role)
- 角色列表查询（分页、筛选）
- 角色详情查询
- 新增角色
- 编辑角色
- 删除角色（软删除）
- 修改角色状态
- 获取角色选项列表
- 分配菜单权限

### 4. 菜单管理 (Menu)
- 获取当前用户路由菜单（动态路由）
- 菜单列表查询
- 菜单详情查询
- 新增菜单
- 编辑菜单
- 删除菜单

### 5. 产品管理 (Product) - 示例模块
- 产品列表查询（分页、筛选）
- 产品详情查询
- 新增产品
- 编辑产品
- 批量删除产品
- 修改产品状态
- 获取产品分类列表

### 6. AI智能体服务 (AIService)
- **多模态输入**: 支持文本和语音输入
- **智能对话**: WebSocket实时聊天
- **语音转文字**: PaddleSpeech语音识别
- **RAG检索增强**: 基于FAISS的文档检索
- **意图识别**: 自动分析用户问题类型
- **智能路由**: 根据意图选择RAG或直接生成
- **MCP工具**: 支持扩展工具调用

## RBAC 权限模型

本项目采用标准的 **RBAC（基于角色的访问控制）** 模型：

```
┌─────────────┐       ┌─────────────────┐       ┌─────────────┐
│   用户表     │       │  用户角色关联表  │       │   角色表    │
│  sys_user   │───────│  sys_user_role  │───────│  sys_role   │
└─────────────┘       └─────────────────┘       └─────────────┘
                                                        │
                                                        │
                                              ┌─────────────────┐
                                              │  角色菜单关联表  │
                                              │  sys_role_menu  │
                                              └─────────────────┘
                                                        │
                                                        │
                                              ┌─────────────┐
                                              │   菜单表    │
                                              │  sys_menu   │
                                              └─────────────┘
```

### 数据表说明

| 表名 | 说明 | 关系 |
|------|------|------|
| `sys_user` | 用户信息表 | - |
| `sys_role` | 角色信息表 | - |
| `sys_menu` | 菜单/权限表 | - |
| `sys_product` | 产品信息表 | 示例模块 |
| `sys_user_role` | 用户-角色关联表 | 多对多（一个用户可有多个角色） |
| `sys_role_menu` | 角色-菜单关联表 | 多对多（一个角色可有多个菜单权限） |

### 权限流转

```
1. 用户登录 → 查询用户关联的角色
2. 根据角色 → 查询关联的菜单权限
3. 返回前端 → 动态渲染菜单/按钮权限
```

## 三层架构对照 Java/Spring Boot

| 层级 | Java/Spring Boot | Python/FastAPI | 职责 |
|------|------------------|----------------|------|
| **接口层** | `@RestController` | `api/v1/*.py` | 接收请求、返回响应 |
| **业务层** | `@Service` | `services/*.py` | 业务逻辑处理 |
| **数据层** | `@Repository` | `repositories/*.py` | 数据库操作 |
| **实体** | `@Entity` | `models/*.py` | 数据库表映射 |
| **DTO** | `class UserDTO` | `schemas/*.py` | 数据传输对象 |
| **配置** | `application.yml` | `core/config.py` | 配置管理 |
| **安全** | `Spring Security` | `core/security.py` | 认证授权 |
| **ORM** | `JPA/Hibernate` | `SQLAlchemy` | 对象关系映射 |

## 快速开始

### 环境要求
- Python 3.12+
- pip

### 安装依赖
```bash
pip install -r requirements.txt
```

### 配置环境变量
复制 `.env.example` 为 `.env` 并修改配置：
```bash
cp .env.example .env
```

### 启动服务
```bash
# 开发模式
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 生产模式
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 访问 API 文档
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 默认数据

### 默认账户
| 用户名 | 密码 | 角色 | 权限 |
|--------|------|------|------|
| admin | admin123 | 超级管理员 | 所有菜单权限 |

### 默认角色
| 角色名 | 角色标识 | 说明 |
|--------|----------|------|
| 超级管理员 | admin | 拥有所有权限 |
| 普通用户 | common | 普通用户权限 |
| 访客 | guest | 访客权限 |

### 默认菜单
- 系统管理
  - 用户管理
  - 角色管理
  - 菜单管理
- 生产管理
  - 月度产量
  - 项目管理

### 示例产品数据
系统启动时会自动创建 7 条示例产品数据，包括智能手机、笔记本电脑、无线耳机等。

## API 端点

### 认证模块
| 端点 | 方法 | 描述 | 认证 |
|------|------|------|------|
| `/api/v1/code` | GET | 获取验证码 | 否 |
| `/api/v1/auth/login` | POST | 用户登录 | 否 |
| `/api/v1/auth/register` | POST | 用户注册 | 否 |
| `/api/v1/auth/logout` | DELETE | 用户登出 | 是 |

### 用户管理
| 端点 | 方法 | 描述 | 认证 |
|------|------|------|------|
| `/api/v1/system/user/getInfo` | GET | 获取当前用户信息及权限 | 是 |
| `/api/v1/system/user/list` | GET | 用户列表 | 是 |
| `/api/v1/system/user/{id}` | GET | 用户详情 | 是 |
| `/api/v1/system/user` | POST | 新增用户 | 是 |
| `/api/v1/system/user` | PUT | 编辑用户 | 是 |
| `/api/v1/system/user/{ids}` | DELETE | 删除用户 | 是 |
| `/api/v1/system/user/resetPwd` | PUT | 重置密码 | 是 |
| `/api/v1/system/user/changeStatus` | PUT | 修改用户状态 | 是 |
| `/api/v1/system/user/profile` | GET | 获取个人信息 | 是 |
| `/api/v1/system/user/profile` | PUT | 修改个人信息 | 是 |
| `/api/v1/system/user/profile/updatePwd` | PUT | 修改个人密码 | 是 |

### 角色管理
| 端点 | 方法 | 描述 | 认证 |
|------|------|------|------|
| `/api/v1/system/role/list` | GET | 角色列表 | 是 |
| `/api/v1/system/role/{id}` | GET | 角色详情 | 是 |
| `/api/v1/system/role` | POST | 新增角色 | 是 |
| `/api/v1/system/role` | PUT | 编辑角色 | 是 |
| `/api/v1/system/role/{id}` | DELETE | 删除角色 | 是 |
| `/api/v1/system/role/changeStatus` | PUT | 修改角色状态 | 是 |
| `/api/v1/system/role/optionselect` | GET | 获取角色选项 | 是 |
| `/api/v1/system/role/assignMenus` | PUT | 分配菜单权限 | 是 |

### 菜单管理
| 端点 | 方法 | 描述 | 认证 |
|------|------|------|------|
| `/api/v1/system/menu/getRouters` | GET | 获取当前用户路由菜单 | 是 |
| `/api/v1/system/menu/list` | GET | 菜单列表 | 是 |
| `/api/v1/system/menu/{id}` | GET | 菜单详情 | 是 |
| `/api/v1/system/menu` | POST | 新增菜单 | 是 |
| `/api/v1/system/menu` | PUT | 编辑菜单 | 是 |
| `/api/v1/system/menu/{id}` | DELETE | 删除菜单 | 是 |

### 产品管理（示例模块）
| 端点 | 方法 | 描述 | 认证 |
|------|------|------|------|
| `/api/v1/system/product/list` | GET | 产品列表 | 是 |
| `/api/v1/system/product/{id}` | GET | 产品详情 | 是 |
| `/api/v1/system/product` | POST | 新增产品 | 是 |
| `/api/v1/system/product` | PUT | 编辑产品 | 是 |
| `/api/v1/system/product/{ids}` | DELETE | 删除产品 | 是 |
| `/api/v1/system/product/changeStatus` | PUT | 修改产品状态 | 是 |
| `/api/v1/system/product/categories` | GET | 获取产品分类 | 是 |

### AI智能体服务
| 端点 | 方法 | 描述 | 认证 |
|------|------|------|------|
| `/api/v1/ai/models` | GET | 获取可用模型列表 | 否 |
| `/api/v1/ai/initialize` | POST | 初始化会话 | 否 |
| `/api/v1/ai/ws/chat/{session_id}` | WebSocket | 实时聊天 | 否 |
| `/api/v1/ai/config` | GET | 获取MCP配置 | 否 |
| `/api/v1/ai/session/{session_id}` | GET | 获取会话信息 | 否 |
| `/api/v1/ai/process_audio` | POST | 处理音频(语音转文字+AI回复) | 否 |
| `/api/v1/ai/speech_to_text` | POST | 仅语音转文字 | 否 |
| `/api/v1/ai/reset_conversation` | POST | 重置对话历史 | 否 |
| `/api/v1/ai/health` | GET | 健康检查 | 否 |

## 安全配置

### JWT 认证
- 使用 Bearer Token 认证方式
- Token 有效期默认 24 小时
- Token 存储在请求头 `Authorization: Bearer <token>`

### 密码加密
- 使用 bcrypt 算法加密密码
- 自动生成盐值

### CORS 配置
- 默认允许所有来源访问
- 生产环境建议配置具体域名

## 开发指南

### 添加新模块
1. 在 `models/` 创建数据模型
2. 在 `schemas/` 创建 DTO
3. 在 `repositories/` 创建数据访问层
4. 在 `services/` 创建业务逻辑层
5. 在 `api/v1/` 创建接口层
6. 在 `api/v1/__init__.py` 注册路由

### 运行测试
```bash
pytest
```

## License

MIT
