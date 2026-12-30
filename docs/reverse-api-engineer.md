# Reverse API Engineer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[kalil0321/reverse-api-engineer](https://github.com/kalil0321/reverse-api-engineer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 10262 |
| 评估时间 / Evaluated at | 2026-12-25T04:00:13.923223Z |

## 中文

Reverse API Engineer 将网站转为带类型的 API 客户端。用户或 AI 代理在浏览器中访问目标站点并捕获网络流量为 HAR，再由配置的模型读取流量并生成可直接使用的客户端代码。

它既可供开发者交互式使用，也可作为编码助手（Claude Code、Codex、Cursor、OpenCode 等）的命令行工具与技能，帮助 AI 发现站点实际调用的接口并产出客户端。

### 主要功能

- 支持手动浏览与默认开启的 AI 代理浏览（agent 模式），捕获请求并生成 Python、JavaScript、TypeScript、Go、Java、C#、PHP、Ruby、C 或 PowerShell 客户端。
- 提供 `manual`、`agent`、`engineer` 三种模式；`engineer` 可基于已有 HAR 重新生成，另有 `--json` 及 `agent`、`list`、`show`、`run`、`batch` 等脚本化子命令。
- 可选生成 CLI 与 MCP 服务器（Python/JS/TS 运行），按操作生成子命令或 stdio 工具；MCP 服务器默认只读，设置 `<PREFIX>_MCP_ALLOW_WRITES=1` 才允许写入。
- 可选隔离模式：先脱敏 HAR 中的凭据与取值，仅由本地 Ollama 模型生成客户端，并写入独立的 `isolated` 目录。
- 提供可安装的 Agent Skill（`npx skills add kalil0321/reverse-api-engineer`），指导编码助手驱动 CLI。

### 环境要求

- 必需：Python 3.11+，通过 `uv tool install reverse-api-engineer` 或 `pip install reverse-api-engineer` 安装。受加密依赖变化限制，支持 Linux（含 Intel）、Apple Silicon macOS 与 64 位 Windows；不支持 Intel macOS 与 32 位 Windows。
- 按捕获方式：默认 agent 模式通过 Node.js 浏览器工具捕获（Playwright/Chrome DevTools 浏览器 MCP 服务，按固定版本安装到 `~/.reverse-api/node`，或 Vercel `agent-browser` CLI），无需额外 Python 包；`chrome-mcp` 需 Node.js 20.19+，有头运行还需 Chrome 146+ 并手动允许远程调试连接；`auto` 使用 Playwright MCP，无需 Chrome 配置。
- 按输出语言：C 客户端需要 POSIX 工具链（`cc`、libcurl 头文件）；PowerShell 客户端需要 `pwsh` 7+。
- 按所选模型/SDK 配置凭据：默认 `claude` SDK 按所选 Claude 模型与登录状态运行，并默认隔离 Claude Code 设置文件；其他可选 SDK 包括 `opencode`（OpenCode 2，自带模型目录，可配 Ollama 本地模型）、`codex`（需 `[codex]` extra 与 `codex login`）、`cursor`、`copilot`、`hermes`（需另装 Hermes Agent v2026.9.21+）、`agy`（使用用户自己的 agy 登录）、`antigravity`（需 `[antigravity]` extra 与 `GEMINI_API_KEY`）。凭据按实际选择的一项配置，并非全部必需。

### 使用限制

- 手动模式需要本机已安装 Google Chrome；无 Chrome 时需安装可选 `[manual]` extra 并执行 `playwright install chromium`。
- `chrome-mcp` 不保存 HAR，因此无法通过 `engineer <run_id>` 重生成该次捕获；`agent-browser` 首次运行可能安装固定版本 CLI 或下载 Chromium。
- 捕获记录包含该窗口所访问站点的 Cookie 与令牌；含账号或个人数据的站点可使用隔离模式，但隔离模式目前拒绝 agent/手动捕获、恢复会话、交互会话与 `rae run`，且仅允许本机 Ollama（拒绝云端模型与远端 `ollama_base_url`）。
- 隔离脱敏保留看起来像结构的名称（如路径中的小写用户名或 JSON 字段名），仍可能送达本地模型，生成客户端前应人工审查。
- Claude 会话默认不加载 `CLAUDE.md`、hooks、插件与 MCP 服务器，组织级策略仍适用；命令行参数被标注为未维护。
- 本次为文档复核，未安装或运行上游工具，未验证生成客户端的正确性。

### 开始使用

1. 基础安装：`uv tool install reverse-api-engineer`（或 `pip install reverse-api-engineer`），按目标平台确认 Python 3.11+ 与支持的系统架构。
2. 运行 `reverse-api-engineer`，输入目标与需求（例如 `fetch all apple jobs from their careers page`），在浏览器中完成访问后于 `./scripts/` 获得生成的客户端、README 与示例；用 Shift+Tab 切换 `manual`/`agent`/`engineer` 模式。
3. 在编码助手中使用时运行 `npx skills add kalil0321/reverse-api-engineer` 安装技能，再按所选 SDK 完成对应登录或 API 密钥配置；也可运行 `reverse-api-engineer agent --prompt ... --url https://example.com/jobs --json` 以脚本方式捕获。

### 收录与来源

Star 快照 10262（2026-12-25T04:00:13.923223Z），达到总量 ≥1,000 条件。近期活动：[2026-12-24 · commit](https://github.com/kalil0321/reverse-api-engineer/commit/3a4443a404ac90fe197e6cfadc04840a462d7c4c)（将默认 Claude 模型更新为 Claude Sonnet 5.6）。AI 任务用途依据官方 README 核对。许可不作为本次准入条件。

- [Official README](https://github.com/kalil0321/reverse-api-engineer/blob/main/README.md)
- [Agent skill](https://github.com/kalil0321/reverse-api-engineer/blob/main/skills/reverse-api-engineer/SKILL.md)

## English

Reverse API Engineer turns websites into typed API clients. You or an AI agent browse the site while network traffic is captured to a HAR file, and a configured model reads that traffic to write a working client.

It works both as an interactive CLI for developers and as a command-line tool and skill for coding agents such as Claude Code, Codex, Cursor, and OpenCode, helping AI discover the endpoints a site actually uses and generate a client.

### Features

- Supports manual browsing and the default AI-agent browsing (`agent` mode), producing clients in Python, JavaScript, TypeScript, Go, Java, C#, PHP, Ruby, C, or PowerShell.
- Provides `manual`, `agent`, and `engineer` modes; `engineer` regenerates from a saved HAR. Scriptable subcommands include `agent`, `list`, `show`, `run`, and `batch`, with `--json` output.
- Optional CLI and MCP server generation for Python/JS/TS runs, exposing one subcommand or stdio tool per operation. The MCP server is read-only unless `<PREFIX>_MCP_ALLOW_WRITES=1` is set.
- Optional isolated mode redacts credentials and values from the HAR, sends only the structure to a local Ollama model, and writes the client to a separate `isolated` folder.
- Ships an installable Agent Skill (`npx skills add kalil0321/reverse-api-engineer`) that teaches coding agents to drive the CLI.

### Requirements

- Required: Python 3.11+ installed via `uv tool install reverse-api-engineer` or `pip install reverse-api-engineer`. Due to the cryptography dependency, supported platforms are Linux (including Intel), Apple Silicon macOS, and 64-bit Windows; Intel macOS and 32-bit Windows are not supported.
- By capture method: the default `agent` mode uses Node.js browser tooling (Playwright or Chrome DevTools browser MCP servers installed once per pinned version under `~/.reverse-api/node`, or the Vercel `agent-browser` CLI) and needs no extra Python packages. `chrome-mcp` requires Node.js 20.19+; headed runs additionally require Chrome 146+ with auto-connect remote debugging and someone at the machine to accept the connection prompt. `auto` uses Playwright MCP with no Chrome setup.
- By output language: C clients need a POSIX toolchain (`cc`, libcurl headers); PowerShell clients need `pwsh` 7+ (PowerShell Core).
- Credentials depend on the chosen model/SDK: the default `claude` SDK uses your selected Claude model and sign-in, with Claude Code settings isolated by default. Other SDKs are `opencode` (OpenCode 2 with its model catalog, optionally Ollama local models), `codex` (needs the `[codex]` extra and `codex login`), `cursor`, `copilot`, `hermes` (requires Hermes Agent v2026.9.21+ installed separately), `agy` (uses your own agy sign-in), and `antigravity` (requires the `[antigravity]` extra and `GEMINI_API_KEY`). Configure only the one you use, not all providers.

### Limitations

- Manual mode uses Google Chrome already installed on the machine; without Chrome, install the optional `[manual]` extra and run `playwright install chromium`.
- `chrome-mcp` saves no HAR, so `engineer <run_id>` cannot regenerate those runs. `agent-browser` may install a pinned CLI or fetch Chromium on first use.
- A recording holds the cookies and tokens of the sites visited in that window. Isolated mode is available for sites with accounts or personal data, but currently refuses agent/manual capture, resuming, interactive sessions, and `rae run`, and allows only local Ollama (cloud models and remote `ollama_base_url` are refused).
- Isolation redaction keeps names that read as structure, such as a lowercase username in a URL path or a person's name used as a JSON key; those can still reach the local model, so review generated clients before running them.
- Claude sessions do not load `CLAUDE.md`, hooks, plugins, or MCP servers by default; organization-managed policy still applies. CLI arguments are listed as unmaintained.
- This is a documentation review; the upstream tool was not installed or run, and generated clients were not verified.

### Getting started

1. Base install: `uv tool install reverse-api-engineer` (or `pip install reverse-api-engineer`), then confirm Python 3.11+ and a supported platform.
2. Run `reverse-api-engineer` and state your goal, for example `fetch all apple jobs from their careers page`. After browsing, the generated client, README, and example appear under `./scripts/`. Use Shift+Tab to switch between `manual`, `agent`, and `engineer` modes.
3. For coding agents, run `npx skills add kalil0321/reverse-api-engineer` and configure sign-in or API credentials for the chosen SDK. Scripted capture is also available via `reverse-api-engineer agent --prompt ... --url https://example.com/jobs --json`.

### Review and sources

Star snapshot 10262 at 2026-12-25T04:00:13.923223Z meets the total-Star threshold of 1,000. Recent activity: [2026-12-24 · commit](https://github.com/kalil0321/reverse-api-engineer/commit/3a4443a404ac90fe197e6cfadc04840a462d7c4c) (feat: Claude Sonnet 5.6 as the default Claude model). The documented AI task use was reviewed against the official README. Licensing is not an admission criterion.

- [Official README](https://github.com/kalil0321/reverse-api-engineer/blob/main/README.md)
- [Agent skill](https://github.com/kalil0321/reverse-api-engineer/blob/main/skills/reverse-api-engineer/SKILL.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/kalil0321/reverse-api-engineer/commit/3a4443a404ac90fe197e6cfadc04840a462d7c4c) (2026-12-24T21:03:43Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T04:00:13.923223Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "reverse-api-engineer",
    "name": "Reverse API Engineer",
    "repository": "kalil0321/reverse-api-engineer",
    "repo_node_id": "R_kgDOQtyyfg",
    "category": "development",
    "summary": {
      "zh-CN": "通过人工或 AI 浏览器捕获网站 HAR 流量并生成多语言类型化 API 客户端与只读 MCP 服务器的 CLI 工具及编码助手技能。",
      "en": "CLI and coding-agent skill that captures live website HAR traffic via manual or AI browser automation and generates typed multi-language API clients and MCP servers."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T04:00:13.923223Z",
        "en": "2026-12-25T04:00:13.923223Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "捕获网站网络流量并由配置模型生成带类型 API 客户端的工具，支持 AI 代理自动浏览与编码助手集成。",
        "en": "Captures website network traffic and uses a configured model to generate typed API clients, with agent-driven browsing and coding-assistant integration."
      },
      "source_url": "https://github.com/kalil0321/reverse-api-engineer/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/kalil0321/reverse-api-engineer/commit/3a4443a404ac90fe197e6cfadc04840a462d7c4c",
        "occurred_at": "2026-12-24T21:03:43Z",
        "reviewed_at": "2026-12-25T04:00:13.923223Z",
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
        "url": "https://github.com/kalil0321/reverse-api-engineer/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli",
        "agent-skill",
        "mcp-server"
      ],
      "capabilities": [
        "har-traffic-api-discovery",
        "typed-api-client-generation",
        "agent-driven-browser-capture",
        "mcp-server-code-generation",
        "ollama-redacted-har-mode"
      ],
      "inputs": [
        "url-webpage",
        "json-yaml",
        "natural-language-prompt"
      ],
      "outputs": [
        "source-code",
        "json-yaml"
      ],
      "platforms": [
        "linux",
        "macos",
        "apple-silicon",
        "windows"
      ],
      "callable_entrypoint": "reverse-api-engineer",
      "constraints": [
        "requires-browser-runtime",
        "requires-api-key",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "kalil0321/reverse-api-engineer",
    "repo_node_id": "R_kgDOQtyyfg",
    "stargazers_count": 10262,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T04:00:13.923223Z",
    "source_url": "https://api.github.com/repos/kalil0321/reverse-api-engineer"
  }
}
```

</details>
