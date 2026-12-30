# MiniMax Code

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[MiniMax-AI/minimax-code](https://github.com/MiniMax-AI/minimax-code)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3376 |
| 评估时间 / Evaluated at | 2026-12-12T04:03:58.612886Z |

## 中文

MiniMax Code（`mcode`，v0.8.5）是开源的智能体式编码工具与本地运行时，提供终端 TUI、无头 CLI、TypeScript 与 Python SDK、ACP 服务，以及 Bunny 多工作流协调器。它让编码智能体在终端、CI、应用和编辑器中执行任务。

它帮助 AI 完成编码任务：读取与修改代码、批量调用工具、审查改动、管理长会话上下文，并可由 MiniMax 账号或自带的 OpenAI/Anthropic/Gemini 协议密钥驱动。

### 主要功能

- 智能体式编码运行时：交互式 TUI（`mcode`）、无头执行（`mcode exec`、`mcode exec review`）、TypeScript SDK、Python SDK 与 ACP 编辑器服务，共用本地运行时与会话存储。
- 默认开启的 PTC（程序化工具调用）：在嵌入式 QuickJS WebAssembly 工作线程中编写脚本，批量执行 `read`、`grep`、`glob`、`web_fetch` 并在本地过滤输出；可用 `--no-ptc` 关闭。
- 上下文工程：基于 token 预算的自动压缩、独立 `compaction.model`、BYOK 提示缓存前缀复用；通过 `/context`、`/compact`、`/fork`、`/rewind` 检查与改写历史。
- 多智能体与后台任务：内置 `explore`、`worker`、`verifier` 子智能体及插件/自定义子智能体；后台 shell 命令最长 24 小时，可用 `/tasks` 查看进度；`/btw` 支持并发侧问。
- 计划、审查与目标模式：Plan Mode（`Shift+Tab` / `/plan`）、`/review` 或 `mcode exec review`、`/goal` token 预算、可选 `/advisor` 第二模型。
- Bunny 协调器（预览）：持久化 SQLite 工作状态账本、分段压缩、`/space` 工作流、委派 Assignments、`/library` 产物浏览。
- 开放模型与扩展：MiniMax 账号或多密钥轮换的 BYOK（OpenAI、Anthropic、Gemini 协议）；多模态图片/PDF/音频/视频输入与媒体预算；远程 MCP OAuth 与按需工具披露（`tool_search`）；Plugin V1、Hooks、无头 Chrome `run_script`、原生 OS 沙箱。

### 环境要求

- 必需：按平台官方安装脚本安装（macOS/Linux/WSL 用 curl，Windows 用 PowerShell），脚本会在需要时准备兼容的 Node.js 运行时，无需 sudo/管理员权限；或手动安装 npm 包，此时需 Node.js 22.19+（22.x）、24.2+（24.x）、25 或 26。Alpine / musl Linux 不受一键安装脚本支持。
- 必需凭据（二选一）：MiniMax 账号（中国大陆用 `mcode login`，Global 用 `mcode login --region global`，Token Plan 需账户有可用额度），或自带 API 密钥（BYOK，设置 `MCODE_PROVIDER_API_KEY` 并用 `mcode provider add` 添加 OpenAI/Anthropic/Gemini 协议提供方）。
- 可选：桌面应用需另行下载（macOS/Windows）；Python SDK 需 Python 3.10+；无头 Chrome `run_script` 需要 Chrome；原生 OS 沙箱依赖仓库内的 `third_party/sandbox-runtime`；托管服务与远程 MCP OAuth 需要网络访问与账号授权。示例环境变量名与自定义提供方设置取决于所选模型，并非全部必填，基础安装不包含上述可选层级。

### 使用限制

- Bunny 协调器处于预览阶段；技术报告中“比 Claude Code 少 57% token”为项目自报基准，本次未独立验证。
- 无头执行、媒体处理与远程 MCP 的具体能力取决于所用模型是否声明支持相应协议与模态；超大请求会触发 HTTP 413 回退。
- BYOK 自定义模型需按提供方填写正确的 `--api-format`、`--base-url`、`--model` 与上下文/输出限制；连接测试失败不会保存配置。
- 本次为文档复核，未安装或运行上游软件；安装脚本与沙箱的实际行为未经实机验证。

### 开始使用

1. 按官方安装脚本安装（macOS/Linux/WSL：`curl -fsSL https://filecdn.minimax.chat/public/install.sh | bash`；Windows PowerShell：`irm https://filecdn.minimax.chat/public/install.ps1 | iex`），或已有合规 Node.js 时用 npm 全局安装 `@minimax-ai/code`。重开终端后运行 `mcode --version`、`mcode --help` 验证。
2. 配置凭据：用 `mcode login`（或 `--region global`）登录 MiniMax 账号；或设置 `MCODE_PROVIDER_API_KEY` 后用 `mcode provider add --name <name> --base-url <url> --api-format <format> --model <model> --api-key-env MCODE_PROVIDER_API_KEY --use` 添加自带提供方。
3. 进入项目目录运行 `mcode "Find a failing test, fix the implementation, and run the relevant tests."`；按需用 `/model` 切换模型、`/context` 查看上下文；可用 `mcode init .` 生成 `AGENTS.md` 项目指引。

### 收录与来源

AI 任务用途已依据官方 README 核对：该工具让编码智能体在终端/CI/编辑器中执行代码任务。Star 为 2026-12-12T04:03:58.612886Z 的快照，3376 达到总量 ≥1,000 条件，无需核对月净增。近期活动：[2026-12-10 · commit](https://github.com/MiniMax-AI/minimax-code/commit/eccd4e06eef3dac11878fecdc33c034ef215b9f3)，位于复核窗口内。本次为文档复核，未安装或运行上游项目；该提交仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/MiniMax-AI/minimax-code/blob/main/README.md)
- [Technical Report (arXiv:2612.13801)](https://arxiv.org/abs/2612.13801)
- [Quick start](https://agent.minimax.io/docs/cli/quick-start)

## English

MiniMax Code (`mcode`, v0.8.5) is an open-source agentic coding harness and local runtime with a terminal TUI, headless CLI, TypeScript and Python SDKs, an ACP server, and the Bunny multi-workline coordinator. It lets coding agents carry out tasks from the terminal, CI, applications, and editors.

It helps AI complete coding tasks: reading and changing code, batching tool calls, reviewing diffs, managing long-session context, and running on a MiniMax account or bring-your-own keys over OpenAI/Anthropic/Gemini protocols.

### Features

- Agentic coding runtime: interactive TUI (`mcode`), headless execution (`mcode exec`, `mcode exec review`), TypeScript SDK, Python SDK, and ACP editor server, all sharing one local runtime and persisted session store.
- Default-on PTC (Programmatic Tool Calling): write scripts in an embedded QuickJS WebAssembly worker to batch `read`, `grep`, `glob`, and `web_fetch` calls, filter output locally, and return compact results to context; disable with `--no-ptc`.
- Context engineering: token-budgeted auto-compaction, dedicated `compaction.model`, BYOK prompt-cache prefix reuse; inspect and reshape history with `/context`, `/compact`, `/fork`, `/rewind`.
- Multi-agent execution and background work: built-in `explore`, `worker`, and `verifier` subagents plus custom/Plugin subagents; background shell commands up to 24 hours (`/tasks` for progress); concurrent side questions with `/btw`.
- Plan, Review, and Goal modes: Plan Mode (`Shift+Tab` / `/plan`), `/review` or `mcode exec review`, `/goal` token budgets, and an optional `/advisor` second model.
- Bunny coordinator (Preview): persistent SQLite working-state ledger, segment compaction, `/space` worklines, delegated Assignments, and a `/library` artifact browser.
- Open models and extensibility: MiniMax account or multi-key BYOK (OpenAI, Anthropic, Gemini protocols); multimodal images/PDFs/audio/video with media budgeting; remote MCP OAuth and progressive tool disclosure (`tool_search`); Plugin V1, Hooks, headless Chrome `run_script`, and native OS sandboxing.

### Requirements

- Required: a platform installer (curl for macOS/Linux/WSL, PowerShell for Windows) that prepares a compatible Node.js runtime when needed and needs no sudo/admin; or manual npm installation, which requires Node.js 22.19+ (22.x), 24.2+ (24.x), 25, or 26. Alpine/musl Linux is not supported by the one-command installer.
- Required credentials (one of): a MiniMax account (`mcode login`, or `mcode login --region global` for Global; Token Plan needs available credits), or a bring-your-own API key (set `MCODE_PROVIDER_API_KEY` and add an OpenAI/Anthropic/Gemini-protocol provider with `mcode provider add`).
- Optional: the desktop app is a separate download (macOS/Windows); the Python SDK needs Python 3.10+; headless Chrome `run_script` needs Chrome; native OS sandboxing relies on `third_party/sandbox-runtime` in the repo; managed services and remote MCP OAuth need network access and account authorization. Example env names and custom provider settings depend on the chosen model, are not all mandatory, and are not included in the basic install.

### Limitations

- The Bunny coordinator is in preview. The technical report's "57% fewer tokens than Claude Code" is a self-reported benchmark and was not independently verified here.
- Headless execution, media handling, and remote MCP capabilities depend on whether the chosen model declares support for the relevant protocol and modality; oversized requests fall back on HTTP 413.
- BYOK custom models require correct `--api-format`, `--base-url`, `--model`, and context/output limits per provider; a failed connection test saves nothing.
- This is a documentation review; the upstream software was not installed or run. Installer and sandbox behavior was not validated on a live machine.

### Getting started

1. Install with the official script (macOS/Linux/WSL: `curl -fsSL https://filecdn.minimax.chat/public/install.sh | bash`; Windows PowerShell: `irm https://filecdn.minimax.chat/public/install.ps1 | iex`), or install `@minimax-ai/code` globally with npm if you already have a compatible Node.js. Reopen the terminal and verify with `mcode --version` and `mcode --help`.
2. Configure credentials: sign in with `mcode login` (or `--region global`), or set `MCODE_PROVIDER_API_KEY` and add a BYOK provider with `mcode provider add --name <name> --base-url <url> --api-format <format> --model <model> --api-key-env MCODE_PROVIDER_API_KEY --use`.
3. Enter a project and run `mcode "Find a failing test, fix the implementation, and run the relevant tests."`; switch models with `/model`, inspect context with `/context`; optionally run `mcode init .` to generate `AGENTS.md` guidance.

### Review and sources

The documented AI task use was reviewed against the official README: the tool lets coding agents carry out code tasks from the terminal, CI, and editors. The Star snapshot at 2026-12-12T04:03:58.612886Z is 3376, meeting the total-Star threshold of 1,000; no monthly growth check is needed. Recent activity: [2026-12-10 · commit](https://github.com/MiniMax-AI/minimax-code/commit/eccd4e06eef3dac11878fecdc33c034ef215b9f3). This is a documentation review; the upstream project was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/MiniMax-AI/minimax-code/blob/main/README.md)
- [Technical Report (arXiv:2612.13801)](https://arxiv.org/abs/2612.13801)
- [Quick start](https://agent.minimax.io/docs/cli/quick-start)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/MiniMax-AI/minimax-code/commit/eccd4e06eef3dac11878fecdc33c034ef215b9f3) (2026-12-10T10:05:54Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-12T04:03:58.612886Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "minimax-code",
    "name": "MiniMax Code",
    "repository": "MiniMax-AI/minimax-code",
    "repo_node_id": "R_kgDOSt4eIQ",
    "category": "ai",
    "summary": {
      "zh-CN": "开源编码智能体运行时，提供 mcode 终端 TUI、无头 CLI、TS/Python SDK 与 ACP 服务，支持程序化工具调用与多工作流协调。",
      "en": "Open-source agentic coding runtime (mcode TUI, headless CLI, TS/Python SDKs, and ACP server) featuring WASM programmatic tool calling and multi-workline coordination."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-12T04:03:58.612886Z",
        "en": "2026-12-12T04:03:58.612886Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "开源编码智能体运行时，提供终端 TUI、无头 CLI、TypeScript/Python SDK、ACP 服务与 Bunny 多工作流协调器，帮助 AI 在终端、CI 和编辑器中完成编码任务。",
        "en": "Open-source agentic coding runtime with terminal TUI, headless CLI, TypeScript/Python SDKs, an ACP server, and the Bunny multi-workline coordinator for coding tasks in terminals, CI, and editors."
      },
      "source_url": "https://github.com/MiniMax-AI/minimax-code/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/MiniMax-AI/minimax-code/commit/eccd4e06eef3dac11878fecdc33c034ef215b9f3",
        "occurred_at": "2026-12-10T10:05:54Z",
        "reviewed_at": "2026-12-12T04:03:58.612886Z",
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
        "url": "https://github.com/MiniMax-AI/minimax-code/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "cli",
        "js-ts-sdk",
        "python-sdk",
        "desktop-app"
      ],
      "capabilities": [
        "terminal-and-headless-coding-agent",
        "quickjs-programmatic-tool-calling",
        "automated-diff-code-review",
        "multi-workline-task-coordination",
        "token-budget-context-compaction"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code",
        "git-diff",
        "image"
      ],
      "outputs": [
        "source-code",
        "git-diff",
        "text",
        "markdown"
      ],
      "platforms": [
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "mcode exec",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "MiniMax-AI/minimax-code",
    "repo_node_id": "R_kgDOSt4eIQ",
    "stargazers_count": 3376,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-12T04:03:58.612886Z",
    "source_url": "https://api.github.com/repos/MiniMax-AI/minimax-code"
  }
}
```

</details>
