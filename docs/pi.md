# Pi

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[earendil-works/pi](https://github.com/earendil-works/pi)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 129474 |
| 评估时间 / Evaluated at | 2026-12-25T04:00:25.008371Z |

## 中文

Pi 是极简、可扩展的 AI 智能体框架与编码助手 CLI，提供统一多提供方 LLM API、带工具调用的智能体运行时、终端 UI 与 TypeScript SDK。它默认保持轻量，把子智能体、计划模式等能力留给扩展或自定义包。

### 主要功能

- 可通过 extensions、skills、prompt templates 与 themes 定制，并可打包为 Pi packages 经 npm 或 git 分享。
- 支持交互式使用、print/JSON 模式自动化、RPC 控制，以及用 Pi TypeScript SDK 构建应用（例如 OpenClaw 集成）。
- Monorepo 包含 `pi-coding-agent`（交互编码助手 CLI）、`pi-agent-core`（工具调用与状态管理）、`pi-ai`（OpenAI、Anthropic、Google 等统一 API）、`pi-tui`（差分渲染终端 UI）、`pi-durable`（持久化会话、任务与文档运行时）、`pi-telemetry` 与 `chord`（跨进程对象运行时）。
- 提供 Gondolin 扩展、普通 Docker 与 OpenShell 三种隔离/容器化模式供需要更强边界的用户选用。

### 环境要求

- 必需：Node.js 22.19 或更新版本；macOS、Linux 与 Windows 安装脚本可在需要时安装 Node.js。
- 凭据：在 Pi 中执行 `/login` 连接所选内置提供方的订阅或 API 密钥，按实际选用的提供方完成一次授权即可，无需同时配置所有提供方密钥。
- 可选：Nix 用户可用 `nix run github:earendil-works/pi/stable`（Linux/macOS 的 ARM64 与 x86-64），离线构建使用 `nix/model-catalog.json` 中固定的模型目录版本；更强隔离需自行准备 Docker、OpenShell 或 Gondolin 微虚拟机环境。

### 使用限制

- 默认不提供子智能体与计划模式；也不内置限制文件系统、进程、网络或凭据访问的权限系统，默认以启动用户的权限运行。
- 新贡献者的 issue 与 PR 默认自动关闭，由维护者每日复查。
- npm 直接安装不固定传递依赖，安装脚本与 `pi update` 会固定依赖；Nix 离线构建的目录版本在运行时仍会叠加来自 pi.dev 的较新数据。
- Google AI Ultra 订阅登录使用仅批准给 Pi 的 Google OAuth 客户端；Fork 必须注册自己的 OAuth 客户端并替换。
- 未配置 API 密钥时，本地测试会跳过依赖 LLM 的用例。本次为文档复核，未安装或运行上游软件。

### 开始使用

1. 安装 CLI：`curl -fsSL https://pi.dev/install.sh | sh`（macOS/Linux/Windows），或 Windows PowerShell `powershell -c "irm https://pi.dev/install.ps1 | iex"`；也可 `npm install -g --ignore-scripts @earendil-works/pi-coding-agent`（需 Node.js 22.19+）。
2. 在项目目录运行 `pi`，执行 `/login` 连接所选模型提供方的订阅或 API 密钥，然后给出任务。
3. 如需定制，按文档添加 extensions、skills、提示模板或主题并打包为 Pi package；如需隔离，参考容器化文档选择 Gondolin、Docker 或 OpenShell。

### 收录与来源

Star 快照 129474（2026-12-25T04:00:25.008371Z），达到总量 ≥1,000 条件。近期活动：[2026-12-25 · commit](https://github.com/earendil-works/pi/commit/cd9c7cd4bcb93a318d99a7d6e2ccc9cea3aac6c7)（修复 pi-roam 中 Back 对 transcript 的处理）。AI 任务用途依据官方 README 核对。许可不作为本次准入条件。

- [Official README](https://github.com/earendil-works/pi/blob/main/README.md)
- [Extensions](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/extensions.md)
- [Containerization](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/containerization.md)
- [Pi docs](https://pi.dev/docs/latest)

## English

Pi is a minimal, extensible AI agent harness and coding-agent CLI offering a unified multi-provider LLM API, an agent runtime with tool calling, a terminal UI, and a TypeScript SDK. It stays lightweight by default and leaves features like sub-agents and plan mode to extensions or custom packages.

### Features

- Customize with extensions, skills, prompt templates, and themes, then bundle them as Pi packages shared via npm or git.
- Use it interactively, automate it in print or JSON mode, control it over RPC, or build apps with the Pi TypeScript SDK (OpenClaw is a real-world integration).
- The monorepo includes `pi-coding-agent` (interactive coding CLI), `pi-agent-core` (tool calling and state management), `pi-ai` (unified API for OpenAI, Anthropic, Google, and others), `pi-tui` (differential-rendering terminal UI), `pi-durable` (durable conversation, task, and document runtime), `pi-telemetry`, and `chord` (cross-process object runtime).
- Documents three optional isolation patterns: the Gondolin extension (local Linux micro-VM), plain Docker, and OpenShell.

### Requirements

- Required: Node.js 22.19 or newer. The macOS, Linux, and Windows installers can install Node.js if needed.
- Credentials: run `/login` inside Pi to connect a subscription or API key for one built-in provider. Authenticate only the provider you choose, not every provider.
- Optional: Nix users can run `nix run github:earendil-works/pi/stable` (ARM64 and x86-64 on Linux and macOS) with offline builds using the pinned model catalog in `nix/model-catalog.json`. Stronger isolation requires preparing Docker, OpenShell, or a Gondolin micro-VM yourself.

### Limitations

- Sub-agents and plan mode are not included by default. Pi also has no built-in permission system restricting filesystem, process, network, or credential access; it runs with the permissions of the launching user and process.
- New issues and PRs from new contributors are auto-closed by default and reviewed daily by maintainers.
- Direct npm installation does not pin transitive dependencies, while the installer and `pi update` do. Nix offline builds use a pinned catalog that Pi still overlays with newer pi.dev data at runtime.
- The Google AI Ultra plan sign-in uses a Google OAuth client approved for Pi only; forks and apps built on Pi's packages must register their own OAuth client and replace it.
- Local tests skip LLM-dependent cases without API keys. This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install the CLI: `curl -fsSL https://pi.dev/install.sh | sh`, or on Windows PowerShell `powershell -c "irm https://pi.dev/install.ps1 | iex"`. Alternatively, `npm install -g --ignore-scripts @earendil-works/pi-coding-agent` (requires Node.js 22.19+).
2. Run `pi` in the directory where you want to work, run `/login` to connect a subscription or API key for your chosen provider, then give Pi a task.
3. To customize, add extensions, skills, prompt templates, or themes and bundle them as a Pi package. For stronger boundaries, follow the containerization guide to choose Gondolin, Docker, or OpenShell.

### Review and sources

Star snapshot 129474 at 2026-12-25T04:00:25.008371Z meets the total-Star threshold of 1,000. Recent activity: [2026-12-25 · commit](https://github.com/earendil-works/pi/commit/cd9c7cd4bcb93a318d99a7d6e2ccc9cea3aac6c7) (fix(pi-roam): Back puts a transcript standing on its end at its new end). The documented AI task use was reviewed against the official README. Licensing is not an admission criterion.

- [Official README](https://github.com/earendil-works/pi/blob/main/README.md)
- [Extensions](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/extensions.md)
- [Containerization](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/containerization.md)
- [Pi docs](https://pi.dev/docs/latest)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/earendil-works/pi/commit/cd9c7cd4bcb93a318d99a7d6e2ccc9cea3aac6c7) (2026-12-25T02:31:18Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T04:00:25.008371Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pi",
    "name": "Pi",
    "repository": "earendil-works/pi",
    "repo_node_id": "R_kgDOPbFNkw",
    "category": "ai",
    "summary": {
      "zh-CN": "极简可扩展的 AI 智能体框架与编码助手 CLI（pi），提供统一多模型 API、工具调用运行时、终端 TUI 与 TypeScript SDK。",
      "en": "A minimal, extensible AI agent harness and coding-agent CLI (pi) with a unified multi-provider LLM API, tool-calling runtime, TUI, and TypeScript SDK."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T04:00:25.008371Z",
        "en": "2026-12-25T04:00:25.008371Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "极简可扩展的 AI 智能体框架与编码助手 CLI，提供统一多模型 API、工具调用运行时、TUI 与 TypeScript SDK。",
        "en": "A minimal, extensible AI agent harness and coding-agent CLI with a unified LLM API, agent runtime, TUI, and TypeScript SDK."
      },
      "source_url": "https://github.com/earendil-works/pi/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/earendil-works/pi/commit/cd9c7cd4bcb93a318d99a7d6e2ccc9cea3aac6c7",
        "occurred_at": "2026-12-25T02:31:18Z",
        "reviewed_at": "2026-12-25T04:00:25.008371Z",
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
        "url": "https://github.com/earendil-works/pi/blob/main/README.md"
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
        "js-ts-sdk"
      ],
      "capabilities": [
        "extensible-terminal-coding-agent",
        "unified-multi-provider-llm-sdk",
        "headless-json-rpc-agent-automation",
        "skill-extension-package-system"
      ],
      "inputs": [
        "natural-language-prompt",
        "source-code",
        "git-diff"
      ],
      "outputs": [
        "source-code",
        "git-diff",
        "json-yaml",
        "text"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows",
        "docker"
      ],
      "callable_entrypoint": "pi",
      "constraints": [
        "requires-api-key"
      ]
    }
  },
  "snapshot": {
    "full_name": "earendil-works/pi",
    "repo_node_id": "R_kgDOPbFNkw",
    "stargazers_count": 129474,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T04:00:25.008371Z",
    "source_url": "https://api.github.com/repos/earendil-works/pi"
  }
}
```

</details>
