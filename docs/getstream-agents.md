# Stream Agents

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[GetStream/Agents](https://github.com/GetStream/Agents)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 8277 |
| 评估时间 / Evaluated at | 2026-12-30T04:21:03.864653Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:20:58.100035Z |

## 中文

Stream Agents（GetStream Agents）是用于构建文本、实时语音与视频 AI 智能体的高并发 Go 后端运行时及多语言 SDK 平台（Apache-2.0 许可），内置检索、知识索引、技能加载、电话语音（telephony）、执行沙箱、安全护栏、记忆与会话持久化的合理默认组件。

项目采用“目录 + YAML”方式声明智能体（包含 `agent.yaml`、`routing.yaml`、`instructions.md`、`guardrail.md`、`knowledge/` 与 `skills/`），解耦业务用例与底层大模型，便于在前沿商业大模型与开源/自托管模型之间平滑切换（Sovereign AI），并提供覆盖后端与移动端/前端的多语种 SDK 及面向 Claude/Cursor/Lovable 的辅助配置技能。

### 主要功能

- 声明式目录与 CLI 工作流：通过 `getstream agents init my-agent --template text` 与 `getstream agents test my-agent` 初始化并测试智能体目录，统一管理知识库 Markdown/URL、按需技能、护栏与仿真测试。
- 高并发 Go 后端与实时音视频加速：Go 服务（含 `acceleration/cmd/` 下的 `agent`、`router`、`phone`、`say`、`chat`、`usage`、`schema` 及 `tui/cmd/chat`）结合边缘加速与 WARP 音频转发降低实时语音延迟。
- 全栈多语言 SDK 生态：提供 Python、Go、Node、Ruby、PHP、.NET、Rust 服务端 SDK，以及 Swift、Kotlin、React、Flutter、React Native 客户端 SDK（如 `@stream-io/stream-agents`）。
- 模型路由与会话持久化：客户端按业务角色（如 `"support"`）而非具体模型名调用 `sessions.create()` 与 `responses.create()` 流式获取带工具调用的回答，支持随时切换底层模型。

### 环境要求

- 自托管或本地开发 Go 后端需要 Go 工具链（仓库使用 `go.work`）及 Docker Compose（提供 `compose.yaml`、`compose.shards.yaml`）。
- CLI 路线通过 `curl -fsSL https://getstream.io/cli.sh | bash` 安装 `getstream` 命令行工具。
- 接入外部大模型、电话网关或 GetStream 托管加速服务时，需按 `.env.example` 或客户端初始化配置对应的 API Key 与用户鉴权令牌。

### 使用限制

- 客户端 SDK 会话需配合后端签发的用户令牌（`userToken`）与有效 `apiKey` 使用；连接第三方商业模型或云端边缘网络时涉及对应服务费用。
- 多模态电话与低延迟音频转发依赖配套的路由与媒体传输基础设施配置。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 安装 CLI（`curl -fsSL https://getstream.io/cli.sh | bash`），或克隆仓库使用 `compose.yaml` 启动本地 Go 后端服务。
2. 运行 `getstream agents init my-agent --template text` 生成包含 `agent.yaml`、`routing.yaml`、`knowledge/` 与 `skills/` 的智能体目录，并用 `getstream agents test my-agent` 本地验证。
3. 在应用前端或移动端引入对应客户端 SDK（如 `@stream-io/stream-agents`），创建持久化会话并流式读取智能体响应。

### 收录与来源

AI 时代任务可用性已依据官方 README、Go 模块入口与多语言 SDK 目录核对。Star 为 2026-12-30T04:20:58.100035Z 的 GitHub API 快照（8277），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/GetStream/Agents/commit/97b44a750f542f25b857038e7042e04385b8ba0f)（`[AI-5493] feat(router): 24h retention and exit cleanup for unowned pl…`，近期亦发布 [sdk-js-v0.9.1 release](https://github.com/GetStream/Agents/releases/tag/sdk-js-v0.9.1)）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件（上游采用 Apache-2.0 许可）。

- [官方 README / Official README](https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/README.md)
- [Agent 服务入口 / acceleration/cmd/agent/main.go](https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/acceleration/cmd/agent/main.go)
- [Router 服务入口 / acceleration/cmd/router/main.go](https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/acceleration/cmd/router/main.go)
- [终端对话入口 / tui/cmd/chat/main.go](https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/tui/cmd/chat/main.go)
- [官方网站 / Official website](https://getstream.io/agents/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/GetStream/Agents)

## English

Stream Agents (`GetStream/Agents`) is an Apache-2.0 licensed, high-concurrency Go backend and multi-language SDK suite for building text, voice, and video AI agents with integrated defaults for knowledge indexing, search, skills, guardrails, telephony, sandboxes, memory, and session persistence.

Agents are defined cleanly via folder structures and YAML files (`agent.yaml`, `routing.yaml`, `instructions.md`, `guardrail.md`, `knowledge/`, `skills/`), decoupling application clients from specific model providers so teams can switch between frontier commercial LLMs and open or self-hosted models.

### Features

- Folder + YAML agent authoring & CLI: scaffolds and tests agents via `getstream agents init my-agent --template text` and `getstream agents test my-agent`, bundling indexed markdown/URLs, on-demand skills, guardrails, and simulations.
- High-concurrency Go backend & real-time audio routing: includes Go services under `acceleration/cmd/` (`agent`, `router`, `phone`, `say`, `chat`, `usage`, `schema`), a terminal chat client (`tui/cmd/chat`), Docker Compose topologies, and WARP-optimized low-latency audio forwarding.
- Broad server and client SDK coverage: provides server SDKs for Python, Go, Node, Ruby, PHP, .NET, and Rust, plus client SDKs for Swift, Kotlin, React, Flutter, and React Native (`@stream-io/stream-agents`).
- Model-agnostic sessions & streaming responses: clients reference agents by use case (e.g., `"support"`) and stream tool-augmented answers via `session.responses.create(...)`.

### Requirements

- Go toolchain (`go.work`) and/or Docker Compose (`compose.yaml`, `compose.shards.yaml`) for running or developing the Go backend locally.
- The `getstream` CLI (`curl -fsSL https://getstream.io/cli.sh | bash`) for folder scaffolding and CLI testing.
- API keys and backend-minted user tokens when authenticating client SDKs or connecting external LLM, telephony, or GetStream cloud endpoints.

### Limitations

- Client SDK calls require valid API keys and backend-minted user tokens; external LLM providers, telephony carriers, or hosted edge services incur their own usage costs.
- Voice, video, and telephony features require configuring the corresponding router/media transport components.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install the CLI via `curl -fsSL https://getstream.io/cli.sh | bash` (or bring up the local stack from the repository using `compose.yaml`).
2. Initialize an agent folder with `getstream agents init my-agent --template text`, edit `agent.yaml`, `routing.yaml`, and `instructions.md`, and run `getstream agents test my-agent`.
3. Connect web or mobile apps using `@stream-io/stream-agents` (or the Swift/Kotlin/Flutter/React Native SDKs) to create persistent sessions and stream responses.

### Review and sources

The documented AI-era task usability was reviewed against the official README, Go service entrypoints, and multi-language SDK layout. The Star snapshot at 2026-12-30T04:20:58.100035Z is 8277, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/GetStream/Agents/commit/97b44a750f542f25b857038e7042e04385b8ba0f) (`[AI-5493] feat(router): 24h retention and exit cleanup for unowned pl…`, alongside recent SDK releases such as [sdk-js-v0.9.1](https://github.com/GetStream/Agents/releases/tag/sdk-js-v0.9.1)).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses Apache-2.0).

- [官方 README / Official README](https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/README.md)
- [Agent 服务入口 / acceleration/cmd/agent/main.go](https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/acceleration/cmd/agent/main.go)
- [Router 服务入口 / acceleration/cmd/router/main.go](https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/acceleration/cmd/router/main.go)
- [终端对话入口 / tui/cmd/chat/main.go](https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/tui/cmd/chat/main.go)
- [官方网站 / Official website](https://getstream.io/agents/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/GetStream/Agents)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:21:03.864653Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "getstream-agents",
    "name": "Stream Agents",
    "aliases": {
      "en": [
        "GetStream Agents"
      ],
      "zh-CN": [
        "GetStream Agents"
      ]
    },
    "repository": "GetStream/Agents",
    "repo_node_id": "R_kgDOPcM8RA",
    "category": "ai",
    "summary": {
      "zh-CN": "基于 Go 的多模态文本、实时语音与视频 AI 智能体后端与多语言 SDK 平台，采用目录+YAML 编排模型路由、知识库、按需技能、电话语音、沙箱护栏与会话持久化。",
      "en": "Go-based multimodal text, voice, and video AI agent backend with multi-language server/client SDKs and CLI, featuring folder+YAML agent definitions, model routing, knowledge indexing, skills, telephony, sandboxes, guardrails, and session persistence."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:21:03.864653Z",
        "en": "2026-12-30T04:21:03.864653Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供高并发 Go 智能体运行时、CLI 与跨平台服务端/客户端 SDK，用于构建和部署具备知识检索、技能加载、沙箱、护栏与电话音视频交互能力的 AI 智能体应用。",
        "en": "Provides a high-concurrency Go agent runtime, CLI, and server/client SDKs to build and deploy text, voice, telephony, and video AI agents with built-in routing, knowledge, skills, sandboxes, and persistence."
      },
      "source_url": "https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/GetStream/Agents/commit/97b44a750f542f25b857038e7042e04385b8ba0f",
        "occurred_at": "2026-12-29T23:25:15Z",
        "reviewed_at": "2026-12-30T04:21:03.864653Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "为路由器新增 24 小时保留期与退出清理机制的提交，证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "Router commit adding 24h retention and exit cleanup establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/README.md"
      },
      {
        "title": "Agent 服务入口 / acceleration/cmd/agent/main.go",
        "url": "https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/acceleration/cmd/agent/main.go"
      },
      {
        "title": "Router 服务入口 / acceleration/cmd/router/main.go",
        "url": "https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/acceleration/cmd/router/main.go"
      },
      {
        "title": "终端对话入口 / tui/cmd/chat/main.go",
        "url": "https://github.com/GetStream/Agents/blob/97b44a750f542f25b857038e7042e04385b8ba0f/tui/cmd/chat/main.go"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://getstream.io/agents/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/GetStream/Agents"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli",
        "go-sdk",
        "python-sdk",
        "js-ts-sdk",
        "rust-crate",
        "http-api",
        "docker-service",
        "mobile-app",
        "agent-skill"
      ],
      "capabilities": [
        "multimodal-text-voice-and-video-agent-backend",
        "yaml-folder-based-agent-and-guardrail-definition",
        "multi-model-routing-and-session-persistence",
        "telephony-and-low-latency-audio-forwarding",
        "sandbox-knowledge-and-skill-orchestration"
      ],
      "inputs": [
        "text",
        "audio",
        "video",
        "json-yaml",
        "markdown",
        "url-webpage"
      ],
      "outputs": [
        "text",
        "audio",
        "video",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "docker",
        "browser",
        "ios",
        "android"
      ],
      "callable_entrypoint": "getstream agents init my-agent --template text",
      "constraints": [
        "requires-api-key",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "GetStream/Agents",
    "repo_node_id": "R_kgDOPcM8RA",
    "stargazers_count": 8277,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:20:58.100035Z",
    "source_url": "https://api.github.com/repos/GetStream/Agents"
  }
}
```

</details>
