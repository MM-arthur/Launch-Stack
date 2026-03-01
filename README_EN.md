# 🚀 Launch Stack

<div align="center">

**Your Launchpad to Full-Stack Development**

A full-stack project framework designed for learners, featuring AI agent services and RBAC permission management

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.12+-green.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/vue-3.4+-brightgreen.svg)](https://vuejs.org/)

English | [简体中文](README.md)

</div>

---

## 📖 Overview

**Launch Stack** is a modern full-stack application framework designed for developers transitioning from traditional frontend/backend roles to full-stack engineering. The project adopts a frontend-backend separation architecture and integrates trending AI agent services, making it an ideal starting point for learning full-stack development.

### 🎯 Design Philosophy

- **Beginner Friendly**: Clear code structure, comprehensive documentation, easy for learners to get started
- **Cutting Edge**: Latest tech stack, keeping pace with industry trends
- **Practical Oriented**: Contains real business scenarios, not just simple demos
- **AI Powered**: Integrated LangChain/LangGraph for AI application development experience

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| 🔐 **RBAC Permission System** | Complete user-role-menu permission management, enterprise-level permission model |
| 🤖 **AI Agent Service** | LangGraph multi-agent architecture, supporting RAG and speech recognition |
| 🎨 **Modern Frontend** | Vue 3 + Element Plus, responsive design |
| ⚡ **High-Performance Backend** | FastAPI async framework, auto-generated API documentation |
| 📦 **Ready to Use** | Complete default configuration, quick start for development |

---

## 🛠 Tech Stack

### Backend

| Technology | Version | Description |
|------------|---------|-------------|
| Python | 3.12+ | Programming Language |
| FastAPI | 0.109.0 | High-performance Web Framework |
| SQLAlchemy | 2.0.25 | ORM Framework |
| LangChain | 0.3.x | LLM Application Framework |
| LangGraph | 0.2.x | Agent Workflow |
| FAISS | - | Vector Search |

### Frontend

| Technology | Version | Description |
|------------|---------|-------------|
| Vue | 3.4.0 | Progressive Framework |
| Vite | 5.0.0 | Build Tool |
| Pinia | 2.1.0 | State Management |
| Element Plus | 2.5.0 | UI Component Library |
| ECharts | 5.5.0 | Data Visualization |

---

## 📁 Project Structure

```
launch-stack/
├── backend/                      # Backend Project
│   ├── app/
│   │   ├── api/                  # API Layer
│   │   ├── core/                 # Core Configuration
│   │   ├── models/               # Data Models
│   │   ├── schemas/              # Data Transfer Objects
│   │   ├── services/             # Business Logic Layer
│   │   ├── repositories/         # Data Access Layer
│   │   ├── aiservice/            # AI Agent Services
│   │   │   ├── rag/              # RAG Retrieval
│   │   │   ├── speech_recognition/ # Speech Recognition
│   │   │   └── mcp_server/       # MCP Tool Service
│   │   └── utils/                # Utility Functions
│   ├── requirements.txt
│   └── README.md
│
├── frontend/                     # Frontend Project
│   ├── src/
│   │   ├── api/                  # API Encapsulation
│   │   ├── components/           # Common Components
│   │   ├── layouts/              # Layout Components
│   │   ├── router/               # Router Configuration
│   │   ├── stores/               # Pinia State Management
│   │   └── views/                # Page Components
│   ├── package.json
│   └── README.md
│
├── .gitignore
├── LICENSE
├── README.md                     # Chinese Documentation
└── README_EN.md                  # English Documentation
```

---

## 🚀 Quick Start

### Requirements

- Python 3.12+
- Node.js 16+
- SQLite (Built-in)

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env file and configure necessary keys

# Start server
uvicorn app.main:app --reload --port 8000
```

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

### Access URLs

| Service | URL |
|---------|-----|
| Frontend App | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/docs |
| API Docs (ReDoc) | http://localhost:8000/redoc |

### Default Account

| Username | Password | Role |
|----------|----------|------|
| admin | admin123 | Super Admin |

---

## 📚 Features

### System Management
- **User Management**: User CRUD, password reset, status management
- **Role Management**: Role CRUD, permission assignment
- **Menu Management**: Dynamic menu configuration, route management

### Production Management
- **Product Management**: Product CRUD, category management

### AI Assistant
- **Smart Chat**: WebSocket real-time chat
- **Speech Recognition**: Speech to text
- **RAG Retrieval**: Knowledge-based Q&A
- **Intent Recognition**: Automatic question type analysis

---

## 🏗 Architecture

### Backend Three-Layer Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        API Layer                             │
│        Request handling, validation, response formatting     │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      Service Layer                           │
│              Business logic, transaction management          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Repository Layer                          │
│                Database operations, SQL encapsulation        │
└─────────────────────────────────────────────────────────────┘
```

### RBAC Permission Model

```
User ←→ UserRole ←→ Role
                        │
                        ▼
                   RoleMenu
                        │
                        ▼
                      Menu
```

### AI Agent Architecture

```
User Input → Speech to Text → Text Optimization → Intent Recognition → Route Decision
                                                                              │
                                          ┌───────────────────┴───────────────────┐
                                          ▼                                       ▼
                                    RAG Retrieval                            LLM Generation
                                          │                                       │
                                          └───────────────────┬───────────────────┘
                                                              ▼
                                                        AI Response Output
```

---

## ⚙️ Configuration

### Backend Environment Variables

```env
# Application
APP_NAME=Launch Stack API
APP_VERSION=1.0.0
DEBUG=True

# Database
DATABASE_URL=sqlite:///./database.sqlite

# JWT
JWT_SECRET_KEY=your-secret-key-here
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24

# CORS
CORS_ORIGINS=["*"]

# AI Services (Optional)
MOONSHOT_API_KEY=your-api-key
OPENAI_API_KEY=your-api-key
```

### Frontend Environment Variables

```env
# Development
VITE_API_BASE_URL=http://localhost:8000/api/v1

# Production
VITE_API_BASE_URL=/api/v1
```

---

## 📖 Learning Path

### For Backend Developers

1. Start from `backend/app/main.py` entry point
2. Learn FastAPI routing and dependency injection
3. Understand three-layer architecture design
4. Explore AI service integration

### For Frontend Developers

1. Start from `frontend/src/main.js` entry point
2. Learn Vue 3 Composition API
3. Understand Pinia state management
4. Explore route guards and permission control

### For Full-Stack Beginners

1. Start the project and experience complete features
2. Read code comments to understand architecture
3. Try adding new feature modules
4. Learn AI service integration

---

## 🤝 Contributing

Issues and Pull Requests are welcome!

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Create a Pull Request

---

## 📄 License

This project is open-sourced under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern, fast web framework
- [Vue.js](https://vuejs.org/) - Progressive JavaScript framework
- [Element Plus](https://element-plus.org/) - Vue 3 UI component library
- [LangChain](https://langchain.com/) - LLM application development framework
- [LangGraph](https://langchain-ai.github.io/langgraph/) - Agent workflow

---

<div align="center">

**⭐ If this project helps you, please give it a Star!**

Made with ❤️ by Launch Stack Team

</div>
