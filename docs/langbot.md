# LangBot

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[langbot-app/LangBot](https://github.com/langbot-app/LangBot)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 20764 |
| 评估时间 / Evaluated at | 2026-12-10T04:00:18.684025Z |

## 中文

LangBot 是生产级的智能体 IM 机器人平台，把大语言模型接入 Slack、Discord、Telegram、微信、企业微信、飞书、钉钉、QQ 等聊天平台，并可编排工作流、Agent 与知识库。

它帮助 AI 在多平台对话、调用工具、按计划触发任务并接入现有业务流程；同时提供 MCP 端点与 CLI，让编码智能体也能管理和扩展机器人。

### 主要功能

- AI 对话与 Agent：多轮对话、工具调用、多模态与流式输出；内置 RAG 知识库，并可与 Dify、Coze、n8n、Langflow、Deerflow、Weknora 深度集成。
- 工作流（Beta）：在可视化画布上从消息、命令、定时、平台事件或 webhook 开始，进行分类、调用模型/Agent/API、存数据与回复；工作区助手可用一句话搭建、测试并启用工作流。
- 多平台：单一代码库支持 Discord、Telegram、Slack、LINE、QQ、微信、企业微信、飞书、钉钉、KOOK；另支持 Satori、Email、Matrix（含 Signal、WhatsApp、Messenger、iMessage 等桥接平台）。
- 生产特性：访问控制、速率限制、敏感词过滤、监控与异常处理；多流水线架构可让不同机器人服务不同场景。
- 插件与生态：数百个插件、事件驱动架构、组件扩展与 MCP 协议支持；Web 管理面板可在浏览器中配置、管理与监控，无需编辑 YAML。
- 面向智能体：内置 `/mcp` 端点镜像 HTTP API，可用同一 API 密钥认证；另有 `lbctl` CLI、仓库内 `skills/` 目录、`AGENTS.md` 与 `llms.txt`，供编码智能体操作与扩展。

### 环境要求

- 三种部署方式：LangBot Cloud 免部署；自托管可用一行安装脚本或 Docker Compose；也可通过 Zeabur、Railway 等一键云部署。
- 一行安装：macOS/Linux 运行 `curl -fsSL https://langbot.app/install.sh | bash`，Windows PowerShell 运行 `irm https://langbot.app/install.ps1 | iex`；脚本安装 `lbctl` 并默认原生部署（自动配置 Python），也可选 Docker，完成后访问 http://localhost:5300，用 `lbctl upgrade` 升级。README 徽章标注 Python 3.11–3.14。
- Docker Compose：克隆仓库后进入 docker 目录运行 `docker compose --profile all up -d`。
- 凭据按所选模型或数据源配置：README 列出 OpenAI、Anthropic、DeepSeek、Gemini、xAI、Moonshot、智谱等托管提供方，以及 Ollama、LM Studio 等本地方案和 Dify、MCP、SiliconFlow 等网关；使用本地模型时无需托管 API 密钥。

### 使用限制

- 工作流功能标注为 Beta。
- 各 IM 平台的可用状态以 README 的平台表为准；部分平台（如 QQ、微信）同时列出个人与官方 API 等方式。
- 自托管需要本机 Python 环境或 Docker；云部署依赖外部平台。
- 通过 MCP/CLI 操作机器人需要在 Web 面板的 API & MCP 中配置 API 密钥或用户密钥。

### 开始使用

1. 选择 LangBot Cloud 免部署，或按系统运行一行安装脚本；自托管完成后打开 http://localhost:5300。
2. 在 Web 面板中配置一个模型提供方（填入所选托管服务的凭据，或选用 Ollama/LM Studio 等本地模型），再接入一个 IM 平台。
3. 用可视化工作流与插件编排对话或任务；如需让编码智能体接管，启用 `/mcp` 端点并使用 `lbctl` 或仓库内 skills。
4. 升级自托管实例可使用 `lbctl upgrade`，或按官方文档在 Docker、Kubernetes 等环境部署。

### 收录与来源

AI 任务用途、功能、环境与限制依据官方 README 核对。Star 为 2026-12-10T04:00:18Z 的 GitHub API 快照（20764），达到总量 ≥1,000 条件；近 1 个日历月 Star 净增缺少基线，未作为依据。

近期活动：[2026-12-10 · commit](https://github.com/langbot-app/LangBot/commit/5d1a9a2baee535fc65c12ca58a51425591ad9927)。

本次为文档复核，未安装或运行上游项目；上述提交只证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/langbot-app/LangBot/blob/master/README.md)
- [Features](https://langbot.app/docs/en/insight/features)
- [Installation docs](https://langbot.app/docs/en/deploy/langbot/docker)

## English

LangBot is a production-grade platform for building agentic IM bots. It connects large language models to chat platforms such as Slack, Discord, Telegram, WeChat, WeCom, Lark, DingTalk, and QQ, and orchestrates workflows, agents, and knowledge bases.

It helps AI hold conversations across platforms, call tools, trigger scheduled jobs, and plug into existing processes; a built-in MCP endpoint and CLI also let coding agents manage and extend bots.

### Features

- AI conversations and agents: multi-turn dialogue, tool calling, multimodal input, and streaming output. Built-in RAG with deep integration to Dify, Coze, n8n, Langflow, Deerflow, and Weknora.
- Workflows (beta): start from a message, command, schedule, platform event, or webhook on a visual canvas, then classify, call a model/agent/API, store data, and reply. A workspace assistant builds, tests, and enables a workflow from one sentence.
- Universal IM support: one codebase for Discord, Telegram, Slack, LINE, QQ, WeChat, WeCom, Lark, DingTalk, and KOOK, plus Satori, Email, and Matrix (including bridged Signal, WhatsApp, Messenger, iMessage, and others).
- Production features: access control, rate limiting, sensitive-word filtering, monitoring, and exception handling; a multi-pipeline architecture serves different scenarios with different bots.
- Plugins and ecosystem: hundreds of plugins, event-driven architecture, component extensions, and MCP support. A Web management panel configures, manages, and monitors bots without YAML editing.
- Agent-friendly: a built-in `/mcp` endpoint mirrors the HTTP API using the same API key, alongside an `lbctl` CLI, in-repo `skills/`, `AGENTS.md`, and `llms.txt` for coding agents.

### Requirements

- Three deployment paths: LangBot Cloud with no deployment; self-hosting via a one-line installer or Docker Compose; or one-click cloud deploy through Zeabur or Railway.
- One-line install: on macOS/Linux run `curl -fsSL https://langbot.app/install.sh | bash`; on Windows PowerShell run `irm https://langbot.app/install.ps1 | iex`. The script installs `lbctl` and deploys natively by default with Python set up automatically, or with Docker; then open http://localhost:5300 and upgrade with `lbctl upgrade`. The README badge states Python 3.11–3.14.
- Docker Compose: clone the repo, enter the docker directory, and run `docker compose --profile all up -d`.
- Credentials depend on the chosen model or data source: the README lists hosted providers such as OpenAI, Anthropic, DeepSeek, Gemini, xAI, Moonshot, and Zhipu, local options such as Ollama and LM Studio, and gateways such as Dify, MCP, and SiliconFlow. Local models need no hosted API key.

### Limitations

- Workflows are marked beta.
- Platform availability follows the README platform table; some platforms such as QQ and WeChat list both personal and official API options.
- Self-hosting needs a local Python environment or Docker; cloud deployment depends on external platforms.
- MCP/CLI operation requires configuring an API key or per-user key in the Web panel's API & MCP tab.

### Getting started

1. Choose LangBot Cloud for zero deployment, or run the one-line installer for your OS; for self-hosting, open http://localhost:5300 after it finishes.
2. In the Web panel, configure a model provider (enter credentials for the chosen hosted service, or select Ollama/LM Studio for local models), then connect an IM platform.
3. Orchestrate conversations or jobs with visual workflows and plugins; to let a coding agent take over, enable the `/mcp` endpoint and use `lbctl` or the in-repo skills.
4. Upgrade a self-hosted instance with `lbctl upgrade`, or follow the official docs for Docker, Kubernetes, and other environments.

### Review and sources

The documented AI task use, features, requirements, and limitations were reviewed. The Star figure is a GitHub API snapshot at 2026-12-10T04:00:18Z (20764), meeting the total-Star threshold of 1,000; the one-calendar-month net-Star baseline is unavailable and was not used.

Recent activity: [2026-12-10 · commit](https://github.com/langbot-app/LangBot/commit/5d1a9a2baee535fc65c12ca58a51425591ad9927).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/langbot-app/LangBot/blob/master/README.md)
- [Features](https://langbot.app/docs/en/insight/features)
- [Installation docs](https://langbot.app/docs/en/deploy/langbot/docker)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/langbot-app/LangBot/commit/5d1a9a2baee535fc65c12ca58a51425591ad9927) (2026-12-10T03:49:59Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-10T04:00:18.684025Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "langbot",
    "name": "LangBot",
    "repository": "langbot-app/LangBot",
    "repo_node_id": "R_kgDOIkq04Q",
    "category": "ai",
    "summary": {
      "zh-CN": "把大模型接入飞书、企微、钉钉、微信、Slack 等平台的智能体 IM 机器人平台，内置 RAG、工作流、Web 面板、lbctl CLI 与 /mcp 接口。",
      "en": "Agentic IM bot platform with Web UI, lbctl CLI, Docker, and /mcp endpoint connecting LLMs, RAG, and workflows to Slack, Discord, Telegram, WeChat, Feishu, and QQ."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-10T04:00:18.684025Z",
        "en": "2026-12-10T04:00:18.684025Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把大语言模型接入多种 IM 平台的生产级智能体机器人平台，支持 RAG、工作流与 MCP。",
        "en": "A production-grade agentic IM bot platform connecting LLMs to chat platforms, with RAG, workflows, and MCP."
      },
      "source_url": "https://github.com/langbot-app/LangBot/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/langbot-app/LangBot/commit/5d1a9a2baee535fc65c12ca58a51425591ad9927",
        "occurred_at": "2026-12-10T03:49:59Z",
        "reviewed_at": "2026-12-10T04:00:18.684025Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体活动，证明复核窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API activity establishes activity in the review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/langbot-app/LangBot/blob/master/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "web-ui",
        "cli",
        "mcp-server",
        "http-api",
        "docker-service",
        "agent-skill"
      ],
      "capabilities": [
        "multi-platform-im-bot-gateway",
        "rag-knowledge-base-chat",
        "visual-event-workflow-builder",
        "plugin-and-mcp-tool-ecosystem",
        "agent-managed-lbctl-mcp-admin"
      ],
      "inputs": [
        "text",
        "natural-language-prompt",
        "image",
        "json-yaml"
      ],
      "outputs": [
        "text",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "docker"
      ],
      "callable_entrypoint": "lbctl",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "langbot-app/LangBot",
    "repo_node_id": "R_kgDOIkq04Q",
    "stargazers_count": 20764,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-10T04:00:18.684025Z",
    "source_url": "https://api.github.com/repos/langbot-app/LangBot"
  }
}
```

</details>
