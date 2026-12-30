# Hermes Agent

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 270331 |
| 评估时间 / Evaluated at | 2026-12-11T04:00:20.554027Z |

## 中文

Hermes Agent 是 Nous Research 构建的自改进 AI 智能体，内置学习闭环：它能从经验中创建技能、在使用中改进技能、主动持久化知识、检索自己的历史对话，并跨会话建立用户模型。它支持自带模型，也可运行在廉价 VPS、GPU 集群或空闲时几乎不计费的 serverless 环境，并通过单一网关进程在 Telegram、Discord、Slack、WhatsApp、Signal 和 CLI 上工作。

### 主要功能

- 闭环学习：智能体整理记忆、复杂任务后自主生成技能、技能在使用中自改进、用 FTS5 会话搜索加 LLM 摘要做跨会话召回，并兼容 agentskills.io 开放标准。
- 真实终端界面：多行编辑、斜杠命令自动补全、会话历史、中断与改向、流式工具输出。
- 消息网关：一个进程覆盖 Telegram、Discord、Slack、WhatsApp、Signal 与 CLI，支持语音备忘录转写和跨平台对话延续。
- 调度与并行：内置 cron 调度器可自然语言设置日报、备份、审计并投递到任意平台；可派生隔离子智能体并行工作，并用 Python 脚本经 RPC 调用工具压缩多步流水线。
- 多运行后端：本地、Docker、SSH、Modal、Daytona、Vercel Sandbox 六种内置终端后端，另有 Singularity/Apptainer 等插件后端。
- 研究用途：批量轨迹生成与轨迹压缩，用于训练工具调用模型。

### 环境要求

- 必需：安装脚本负责 Python 3.14、Node.js、npm、pnpm、ripgrep、FFmpeg 与 Python 依赖；Linux、macOS、WSL2 用一行脚本，原生 Windows 用 PowerShell 命令。
- 模型凭据按所选提供方配置：Nous Portal 订阅、OpenRouter、OpenAI 或自有端点，用 `hermes model` 切换；不锁定单一提供方。
- 消息平台按实际使用的平台配置相应凭据与配对，通过 `hermes gateway setup` 与 `hermes gateway start` 启用。
- 可选：Nous Portal 是统一订阅，覆盖 300 多个模型及网页搜索、图像生成、TTS、云端浏览器等工具网关；也可按工具自带密钥。Modal、Daytona 等 serverless 后端与 Termux 的 APT 源属于可选部署方式。
- Android/Termux 为 aarch64 设备提供签名 APT 源，应使用专门的 Termux 指南而非桌面安装脚本。

### 使用限制

- 原生 Windows 不走 WSL，CLI、网关、TUI 与工具均原生运行，但可能存在特定问题；也可改用 WSL2。
- 杀毒软件可能误报 `uv.exe`，README 说明这是 Astral 的 uv 被误判，需按指引验证或加白目录。
- Nous Portal 为可选订阅；开源分支与再分发需要自己的 Google Cloud OAuth 客户端，不能复用官方 Client ID。
- 从 OpenClaw 等智能体迁移密钥需显式使用 `--migrate-secrets`，默认不迁移。
- 本次为文档复核，未安装或实机运行，能力描述仅来自官方 README。

### 开始使用

1. Linux、macOS、WSL2 执行 `curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash`；原生 Windows 在 PowerShell 执行 `iex (irm https://hermes-agent.nousresearch.com/install.ps1)`。
2. 执行 `source ~/.bashrc` 后运行 `hermes` 开始对话；用 `hermes model` 选择提供方与模型。
3. 运行 `hermes setup` 完成完整向导，或用 `hermes gateway setup` 与 `hermes gateway start` 接入消息平台。
4. 用 `hermes doctor` 诊断问题，用 `hermes update` 更新。

### 收录与来源

AI 任务用途已依据官方 README 核对：该智能体直接执行任务、生成技能并跨会话维护记忆。Star 为 2026-12-11T04:00:20Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-12-11 · commit](https://github.com/NousResearch/hermes-agent/commit/818cc18b4afd14c98ef3260b5214fb0e74137b47)。修复 gateway 一次调用挂起结果的读取状态。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为准入条件；词条记录 MIT 许可事实。

- [Official README](https://github.com/NousResearch/hermes-agent/blob/main/README.md)
- [Documentation](https://hermes-agent.nousresearch.com/docs/)

## English

Hermes Agent is a self-improving AI agent built by Nous Research with a built-in learning loop: it creates skills from experience, improves them in use, nudges itself to persist knowledge, searches its own past conversations, and builds a user model across sessions. It supports bring-your-own models and runs on a cheap VPS, a GPU cluster, or serverless infrastructure, while a single gateway process serves Telegram, Discord, Slack, WhatsApp, Signal, and the CLI.

### Features

- Closed learning loop: agent-curated memory, autonomous skill creation after complex tasks, skills that self-improve, FTS5 session search with LLM summarization, and compatibility with the agentskills.io open standard.
- A real terminal interface with multiline editing, slash-command autocomplete, conversation history, interrupt and redirect, and streaming tool output.
- A messaging gateway covering Telegram, Discord, Slack, WhatsApp, Signal, and CLI from one process, with voice memo transcription and cross-platform continuity.
- Scheduled automations through a built-in cron scheduler, plus isolated subagents for parallel work and Python scripts that call tools via RPC.
- Six built-in terminal backends: local, Docker, SSH, Modal, Daytona, and Vercel Sandbox, plus plugin backends such as Singularity/Apptainer.
- Research-ready batch trajectory generation and trajectory compression for training tool-calling models.

### Requirements

- Required: the installer delegates Python 3.14, Node.js, npm, pnpm, ripgrep, FFmpeg, and Python dependencies. Use the one-line script on Linux, macOS, or WSL2, and the PowerShell command on native Windows.
- Model credentials depend on the chosen provider: Nous Portal subscription, OpenRouter, OpenAI, or your own endpoint, switched with `hermes model`. There is no provider lock-in.
- Messaging platforms need credentials and pairing for the platforms actually used, enabled via `hermes gateway setup` and `hermes gateway start`.
- Optional: Nous Portal is a subscription covering 300+ models and a tool gateway for web search, image generation, TTS, and cloud browser; per-tool keys are an alternative. Modal and Daytona serverless backends and the Termux APT repository are optional deployment paths.
- Android/Termux uses a signed APT repository for aarch64 devices and has a dedicated guide rather than the desktop installer.

### Limitations

- Native Windows runs without WSL and may have platform-specific issues; WSL2 remains an option.
- Antivirus tools may flag `uv.exe`; the README explains this is a false positive on Astral's uv and gives verification or whitelisting steps.
- Nous Portal is optional; forks and redistributions need their own Google Cloud OAuth client and cannot reuse the official Client ID.
- Migrating secrets from OpenClaw or other agents requires explicit `--migrate-secrets`; it is not done by default.
- This is a documentation review; nothing was installed or executed, and capabilities are described only from the official README.

### Getting started

1. On Linux, macOS, or WSL2 run `curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash`. On native Windows run `iex (irm https://hermes-agent.nousresearch.com/install.ps1)` in PowerShell.
2. Run `source ~/.bashrc`, then `hermes` to start chatting, and `hermes model` to choose a provider and model.
3. Run `hermes setup` for the full wizard, or `hermes gateway setup` and `hermes gateway start` to connect messaging platforms.
4. Use `hermes doctor` to diagnose issues and `hermes update` to update.

### Review and sources

The documented AI task use was reviewed: the agent executes tasks directly, creates skills, and maintains memory across sessions. The Star snapshot at 2026-12-11T04:00:20Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-11 · commit](https://github.com/NousResearch/hermes-agent/commit/818cc18b4afd14c98ef3260b5214fb0e74137b47), fixing a pending-result read state in the gateway.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion; the MIT license is recorded as a fact.

- [Official README](https://github.com/NousResearch/hermes-agent/blob/main/README.md)
- [Documentation](https://hermes-agent.nousresearch.com/docs/)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/NousResearch/hermes-agent/commit/818cc18b4afd14c98ef3260b5214fb0e74137b47) (2026-12-11T03:38:09Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-11T04:00:20.554027Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "hermes-agent",
    "name": "Hermes Agent",
    "repository": "NousResearch/hermes-agent",
    "repo_node_id": "R_kgDOPRF1Gw",
    "category": "ai",
    "summary": {
      "zh-CN": "内置学习闭环的自改进智能体（hermes），支持从经验生成技能、FTS5 跨会话记忆、定时调度、多平台 IM 网关及本地/容器/云沙箱多后端执行。",
      "en": "Self-improving CLI and multi-channel IM agent (hermes) with autonomous skill synthesis, FTS5 memory, cron scheduling, local/Docker/cloud sandboxes, and trace generation."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-11T04:00:20.554027Z",
        "en": "2026-12-11T04:00:20.554027Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "具有内置学习闭环的自改进 AI 智能体，能从经验中生成技能、持久化记忆，并通过消息网关在多种平台与运行后端上工作。",
        "en": "A self-improving AI agent with a built-in learning loop that creates skills from experience, persists memory, and runs across platforms and backends via a messaging gateway."
      },
      "source_url": "https://github.com/NousResearch/hermes-agent/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NousResearch/hermes-agent/commit/818cc18b4afd14c98ef3260b5214fb0e74137b47",
        "occurred_at": "2026-12-11T03:38:09Z",
        "reviewed_at": "2026-12-11T04:00:20.554027Z",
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
        "url": "https://github.com/NousResearch/hermes-agent/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-orchestration-framework",
      "interfaces": [
        "cli",
        "agent-skill",
        "docker-service"
      ],
      "capabilities": [
        "self-improving-skill-synthesis",
        "cross-session-fts5-memory",
        "multi-channel-im-gateway",
        "cron-scheduled-agent-tasks",
        "multi-backend-sandbox-execution",
        "tool-use-trajectory-generation"
      ],
      "inputs": [
        "natural-language-prompt",
        "audio",
        "source-code"
      ],
      "outputs": [
        "text",
        "source-code",
        "markdown",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "linux",
        "macos",
        "windows",
        "android",
        "docker"
      ],
      "callable_entrypoint": "hermes",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "NousResearch/hermes-agent",
    "repo_node_id": "R_kgDOPRF1Gw",
    "stargazers_count": 270331,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-11T04:00:20.554027Z",
    "source_url": "https://api.github.com/repos/NousResearch/hermes-agent"
  }
}
```

</details>
