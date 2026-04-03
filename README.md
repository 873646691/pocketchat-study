# PocketChat API

PocketChat API 是一个基于 FastAPI 构建的简单聊天 API 示例项目，用于学习 AI Agent 后端架构 与 API 开发。

该项目通过实现一个轻量级 AI Agent，展示了如何在后端构建：
* LLM 推理
* Tool 调用
* 多步 Agent 推理流程
* API 与前端交互

项目的核心目标是 理解 AI Agent 的工作原理，而不是依赖复杂框架。

技术栈

* FastAPI —— 构建高性能 API 服务
* OpenAI API —— 提供大语言模型能力
* Python —— 后端逻辑实现
* pocketflow —— 轻量级流程编排框架，用于构建 Agent 执行流程

# 核心模块
本项目实现了一个简化的 Agent 架构，主要包含三个核心组件：

### LLMNode
负责调用大语言模型进行推理，并判断是否需要调用工具。主要职责：
* 调用 LLM
* 解析 tool call
* 生成下一步推理

### ToolNode
负责执行工具调用，例如：
* 天气查询
* 用户数据库查询
* 用户手册检索（RAG）

### Flow
负责管理整个 Agent 的执行流程，实现 ReAct 推理循环：
* LLM 推理
* Tool 调用
* Observation
* 再次推理


# agent流程
```
User Question
      ↓
LLM 推理
      ↓
是否需要工具？
   ↓        ↓
  否        是
  ↓         ↓
回答     调用Tool ← 设定工具提供方式 本地 or MCP
           ↓
      Tool Result
           ↓
      写回 Context
           ↓
       LLM 再推理
```
---

# 项目结构（示例）
```
pocketchat
│
├─ ai/                  AI能力模块：集中管理所有AI相关功能
│   ├─ agent/           Agent逻辑：PocketFlow流程与智能决策
│   └─ tool_provider/   Agent工具提供方式，本地 or MCP
│   └─ tools/           Agent工具：可调用的外部能力或功能模块
│
├─ api/                 API接口层：FastAPI路由和HTTP请求处理
│
├─ core/                核心逻辑：聊天调度与系统核心流程（如ChatEngine）
│
├─ mcp_server/          MCP服务（Model Context Protocol）用于 AI Agent与外部数据或工具进行交互的一种通用开放标准协议
│
├─ model/               数据模型：Pydantic数据结构与请求响应模型
│
├─ web/                 前端应用：聊天页面及静态资源
│
├─ venv/                Python虚拟环境：项目依赖运行环境
│
└─ requirements.txt     项目依赖列表
```
---

# 运行环境

需要安装：

* Python 3.9+
* pip

推荐使用虚拟环境运行项目。

---

# 创建并激活虚拟环境

在项目根目录执行：

Windows

```
python -m venv venv

venv\Scripts\activate
```

关闭虚拟环境

```
deactivate
```

macOS / Linux

```
python3 -m venv venv
source venv/Scripts/activate
```

关闭虚拟环境

```
deactivate
```

---

# 安装项目依赖

在项目根目录执行：

```
pip install -r requirements.txt
```

---

# 启动服务

在项目根目录下执行：

chat API服务
```
uvicorn api.main:app --reload --port 8000
```

MCP服务 （如果使用 MCPToolProvider 的话）
```
uvicorn mcp_server.server:app --reload --port 8001
```
参数说明

* pocketchat.api.main:app  FastAPI 应用入口
* --reload  修改代码后自动重启
* --port 8000  服务端口

启动成功后终端会显示：

```
Uvicorn running on http://127.0.0.1:8000
```

---

# 关闭服务

方法一（推荐）

在启动服务的终端按：

```
Ctrl + C
```

即可关闭服务。

方法二（端口被占用）

Windows 查看端口：

```
netstat -ano | findstr 8000
```

结束进程：

```
taskkill /PID 进程ID /F
```

---

# API 文档

浏览器访问：

```
http://127.0.0.1:8000/docs
```

可以通过该页面直接测试 API。

---

# API 示例

接口

```
POST /api/chat
```

完整地址

```
http://127.0.0.1:8000/api/chat
```

请求参数

```
{
  "message": "你好"
}
```

Curl 测试

```
curl -X 'POST' \
  'http://127.0.0.1:8000/api/chat' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "message": "string"
}'


```

成功返回示例

```
{
  "reply": "这是一个学习用的规则对话系统。您可以继续尝试其他关键词。"
}
```

---

# 常用访问地址

首页

```
http://127.0.0.1:8000
```

API 文档

```
http://127.0.0.1:8000/docs
```

OpenAPI

```
http://127.0.0.1:8000/openapi.json
```

Chat API

```
http://127.0.0.1:8000/api/chat
```

---

# 未来扩展

项目未来可以扩展以下功能：

* RAG 文档检索系统
* AI 对话模型接入
* Agent 工具调用
* 多Agent系统
* 多轮对话记忆
* Web 前端聊天界面
