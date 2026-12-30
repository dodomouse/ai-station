# OpenWorker

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[andrewyng/openworker](https://github.com/andrewyng/openworker)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 22258 |
| 评估时间 / Evaluated at | 2026-12-09T04:04:30.705022Z |

## 中文

OpenWorker 包含一个用于日常工作的桌面应用和一个用于构建智能体应用的 Harness SDK。桌面应用在本机运行，可连接云端模型或本地 Ollama，并自主决定哪些操作需要人工批准，支持调研、写作、代码审查、跨工具协作与定时任务。

它帮助 AI 完成任务的方式是提供代理循环、工具调用、审批流、流式会话与持久会话；用户可配置权限，命令可在 NVIDIA OpenShell 沙箱中运行。

### 主要功能

- 桌面应用把笔记等资料整理成简报、文档、表格与报告，并可审查代码依赖与云配置。
- 通过 MCP 接入 GitHub、Slack、邮件、日历等工具；可在 Slack 中委派任务。
- 治理设计：不可降低的人工底线、逐级获得的自主权、带审批来源的审计记录、命令与文件工具沙箱。
- 自带模型支持 OpenAI、Anthropic、Gemini、OpenRouter，以及 Ollama、LM Studio、llama.cpp、vLLM 等本地服务。
- Harness SDK 提供 TypeScript npm 包与 Rust 引擎，可从单个代理扩展到子代理、团队、沙箱与可观测性。
- 本地优先：代理循环、会话、连接器令牌与模型密钥保存在本机，仅 OAuth 握手由小服务代理。

### 环境要求

- 必需：桌面应用需下载 macOS（Apple Silicon，macOS 12+）或 Windows 10/11 x64 安装包；并配置一个模型提供方密钥或可用的本地模型（如 Ollama）。
- 可选：MCP 连接器（GitHub、Slack、邮件、日历）；NVIDIA OpenShell、macOS 内置沙箱或 Windows 本地账户提供命令沙箱；从源码运行需 Python 3.10+、Node 20+ 与 rustup 安装的 Rust 工具链；Harness SDK 用 `npm install @openworkerai/harness-sdk`。
- 凭据：在 Settings → Models & Keys 中按所选提供方配置；本地 Ollama 不需要云端密钥；连接器可用 OAuth 或手动 API 密钥。

### 使用限制

- Windows 构建尚未代码签名，SmartScreen 会提示警告；桌面应用为公开测试版并自动更新。
- 治理底线为人工专属，即使全自动批准模式也不会降低；无人值守运行的请求会进入收件箱等待人工答复。
- 命令与文件工具的沙箱为可选，且按平台不同：Linux OpenShell 容器、macOS 内置沙箱、Windows 隐藏本地账户。
- Harness SDK 的 Rust 引擎与桌面应用的 Python 引擎是两套实现。
- 本地优先，但连接器 OAuth 握手仍依赖一个小服务。

### 开始使用

1. 下载 macOS（Apple Silicon）或 Windows 10/11（x64）安装包并安装。
2. 打开 Settings → Models & Keys，连接提供方或将地址指向 Ollama。
3. 选择包含若干笔记的工作目录，提出任务请求（如根据会议纪要生成简报）。
4. 查看审批请求并完成操作，打开 `brief.md` 检查结果。
5. 可选：添加 MCP 连接器、启用沙箱；开发应用可运行 `npm install @openworkerai/harness-sdk`。

### 来源

近三个月活动：[2026-12-04 · commit](https://github.com/andrewyng/openworker/commit/83dc779b6e6f36316b4886a7ba460b687d5ae183)（合并 builder memory guide 文档 PR #992）。Star 快照 22258，评估时间 2026-12-09T04:04:30Z。本次为文档复核，未安装或运行上游项目。

- [Official README](https://github.com/andrewyng/openworker/blob/main/README.md)
- [Website](https://openworker.com)

## English

OpenWorker provides a desktop app for everyday work and a Harness SDK for building agentic applications. The desktop app runs locally, connects cloud or local models such as Ollama, and lets you decide which actions need approval. It supports research, writing, code review, cross-tool work, and scheduled tasks.

It supports AI tasks by supplying the agent loop, tool calls, approvals, streaming, and durable sessions, with optional command execution inside an NVIDIA OpenShell sandbox.

### Features

- Turns notes into briefs, documents, spreadsheets, and reports; reviews code dependencies and cloud configuration.
- Works across GitHub, Slack, email, and calendars via MCP, and accepts tasks delegated from Slack.
- Governance by design: human-only hard floors, earned autonomy, audit trail with approval provenance, and sandboxed commands/file tools.
- Bring-your-own model support for OpenAI, Anthropic, Gemini, OpenRouter, and local Ollama, LM Studio, llama.cpp, or vLLM.
- Harness SDK offers a TypeScript npm package and Rust engine, scaling from one agent to sub-agents, teams, sandboxing, and observability.
- Local-first: agent loop, conversations, connector tokens, and model keys stay on the machine; only a small OAuth broker service is cloud-side.

### Requirements

- Required: a downloaded macOS (Apple Silicon, macOS 12+) or Windows 10/11 x64 desktop build, plus a provider key or a usable local model such as Ollama.
- Optional: MCP connectors; sandboxing via NVIDIA OpenShell, the macOS built-in sandbox, or a Windows local account; running from source needs Python 3.10+, Node 20+, and a Rust toolchain via rustup; the SDK is installed with `npm install @openworkerai/harness-sdk`.
- Credentials: configured per provider in Settings → Models & Keys; local Ollama needs no cloud key; connectors use OAuth or manual API keys.

### Limitations

- Windows builds are not yet code-signed, so SmartScreen warns; the desktop app is in open beta with automatic updates.
- Governance floors are human-only and cannot be lowered; unattended runs park asks in an inbox until a human answers.
- Sandboxing for commands and file tools is optional and platform-specific: Linux OpenShell container, macOS built-in sandbox, Windows hidden local account.
- The Harness SDK Rust engine and the desktop app's Python engine are separate implementations.
- Local-first, but connector OAuth handshakes still rely on a small service.

### Getting started

1. Download and install the macOS (Apple Silicon) or Windows 10/11 (x64) build.
2. Open Settings → Models & Keys and connect a provider or point it at Ollama.
3. Choose a working folder with a few notes and paste a task request such as creating a brief from meeting notes.
4. Review approval requests and open `brief.md` to check the result.
5. Optional: add MCP connectors, enable sandboxing; for app development run `npm install @openworkerai/harness-sdk`.

### Sources

Recent activity: [2026-12-04 · commit](https://github.com/andrewyng/openworker/commit/83dc779b6e6f36316b4886a7ba460b687d5ae183) (builder memory guide docs PR #992 merge). Star snapshot 22258, evaluated at 2026-12-09T04:04:30Z. Documentation review; the upstream project was not installed or run.

- [Official README](https://github.com/andrewyng/openworker/blob/main/README.md)
- [Website](https://openworker.com)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/andrewyng/openworker/commit/83dc779b6e6f36316b4886a7ba460b687d5ae183) (2026-12-04T03:00:39Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-09T04:04:30.705022Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openworker",
    "name": "OpenWorker",
    "repository": "andrewyng/openworker",
    "repo_node_id": "R_kgDOTdnv7w",
    "category": "ai",
    "summary": {
      "zh-CN": "本地优先的桌面 AI 办公助手与 TypeScript/Rust 智能体 SDK，支持本地或云模型、MCP 连接器、分级人工审批治理与命令沙箱。",
      "en": "Local-first desktop AI coworker app and TypeScript/Rust Harness SDK combining Ollama/cloud models, MCP connectors, approval governance, and command sandboxing."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-09T04:04:30.705022Z",
        "en": "2026-12-09T04:04:30.705022Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "本地运行的桌面 AI 助手，附带用于构建智能体应用的 Harness SDK 与审批/沙箱治理。",
        "en": "A local-first desktop AI coworker with a harness SDK and approval/sandbox governance."
      },
      "source_url": "https://github.com/andrewyng/openworker/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/andrewyng/openworker/commit/83dc779b6e6f36316b4886a7ba460b687d5ae183",
        "occurred_at": "2026-12-04T03:00:39Z",
        "reviewed_at": "2026-12-09T04:04:30.705022Z",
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
        "url": "https://github.com/andrewyng/openworker/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "ai-chat-workspaces",
      "interfaces": [
        "desktop-app",
        "js-ts-sdk"
      ],
      "capabilities": [
        "local-first-desktop-ai-coworker",
        "progressive-approval-governance",
        "sandboxed-file-command-execution",
        "mcp-workspace-connectors",
        "typescript-rust-agent-harness-sdk"
      ],
      "inputs": [
        "natural-language-prompt",
        "markdown",
        "source-code",
        "office-doc-ppt-xlsx"
      ],
      "outputs": [
        "markdown",
        "office-doc-ppt-xlsx",
        "text"
      ],
      "platforms": [
        "macos",
        "apple-silicon",
        "windows",
        "linux"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "andrewyng/openworker",
    "repo_node_id": "R_kgDOTdnv7w",
    "stargazers_count": 22258,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-09T04:04:30.705022Z",
    "source_url": "https://api.github.com/repos/andrewyng/openworker"
  }
}
```

</details>
