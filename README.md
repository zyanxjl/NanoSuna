# NanoSuna

NanoSuna 是一个先进的全栈 AI Agent 平台，旨在创建能够执行复杂现实世界任务的自主智能体。它集成了强大的浏览器自动化工具、沙箱代码执行环境以及多模型 LLM 编排能力。

## 功能特性

- **自主浏览器控制**: Agent 可以使用集成的浏览器自动化工具浏览网站、与页面元素交互并提取数据。
- **沙箱执行环境**: 在隔离的环境中（由 E2B 提供支持）安全地执行 Python 代码，用于数据分析、计算等任务。
- **多模型支持**: 编排各种 LLM（OpenAI, Anthropic, DeepSeek 等），为每个子任务利用最合适的模型。
- **可视化工作台**: 一个现代化的交互式前端，用于观察 Agent 的行动、查看截图和管理工作流。
- **可扩展的工具系统**: 通过模块化的工具注册表和 MCP (Model Context Protocol) 支持，轻松添加新能力。

## 架构设计

本项目采用现代化的 monorepo 结构：

- **`backend/`**: 基于 FastAPI 的 Python API 服务器。
  - 处理 Agent 编排、工具执行和状态管理。
  - 由自定义 Agent 框架 (`agentpress`) 驱动。
  - 使用 PostgreSQL (Supabase) 进行数据持久化。
- **`frontend/`**: 使用 TypeScript 的 Next.js 15 应用程序。
  - 提供用于与 Agent 聊天和可视化其工作的响应式 UI。
  - 具有实时更新和富文本/代码编辑器界面。

## 快速开始

### 前置要求

- Docker & Docker Compose
- Python 3.10+
- Node.js 18+
- Supabase 账号 (或本地实例)
- E2B API Key (用于沙箱执行)

### 安装步骤

1.  **克隆仓库**
    ```bash
    git clone https://github.com/yourusername/nano-suna.git
    cd nano-suna
    ```

2.  **后端设置**
    ```bash
    cd backend
    python -m venv venv
    source venv/bin/activate  # Windows 用户请使用: venv\Scripts\activate
    pip install -r requirements.txt
    
    # 复制示例环境配置并填入你的 Key
    cp env.example .env
    # 在 .env 中更新你的 API Key (OpenAI, Supabase, E2B 等)
    
    # 运行数据库迁移
    python scripts/01_setup_database.py
    ```

3.  **前端设置**
    ```bash
    cd frontend
    npm install
    
    # 复制示例环境配置
    cp env.example .env.local
    # 在 .env.local 中更新你的后端 URL 和 Supabase Key
    ```

4.  **运行应用**
    
    启动后端服务：
    ```bash
    # 在 backend 目录下
    python run_agent_background.py
    ```
    
    启动前端服务：
    ```bash
    # 在 frontend 目录下
    npm run dev
    ```

## 贡献指南

欢迎提交 Pull Request！如果您有任何改进建议，请随时提交贡献。

## 许可证

本项目采用 MIT 许可证 - 详情请参阅 [LICENSE](LICENSE) 文件。
