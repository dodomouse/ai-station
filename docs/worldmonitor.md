# World Monitor

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[koala73/worldmonitor](https://github.com/koala73/worldmonitor)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 92392 |
| 评估时间 / Evaluated at | 2026-12-11T04:00:22.604547Z |

## 中文

World Monitor 是实时信息聚合仪表盘，把新闻摘要、市场、能源、气候、航空等多源数据汇总到统一界面，并对外提供 MCP 服务器、REST API、CLI 和多语言 SDK。它让智能体和脚本可以查询持续更新的数据，终端仪表盘无需 API 密钥即可运行，也可用本地 Ollama 工作。

### 主要功能

- 策展新闻源并由 AI 合成为简报；双地图引擎使用 globe.gl 与 deck.gl，共享图层目录。
- 跨数据流关联，提供国家不稳定指数、金融雷达，以及涵盖新闻、市场、能源、气候、航空、网络与基础设施的来源目录。
- 单一代码库派生 web、tech、finance、commodity、happy、energy 等多个站点变体，并有 Tauri 2 桌面应用和多语言界面。
- 面向智能体与脚本：MCP 服务器为 Streamable HTTP，`tools/list` 公开，`tools/call` 用 X-WorldMonitor-Key 请求头或 OAuth 鉴权；还提供 Agent Skills、REST API、OpenAPI 描述、CLI 与 Python、Ruby、Go、Rust、Node SDK。
- 终端仪表盘在 shell 中显示实时数据并支持鼠标与配色；`npx worldmonitor` 无需 API 密钥。

### 环境要求

- 使用托管 web 应用或 `npx worldmonitor` 终端仪表盘无需安装，终端模式不需要 API 密钥。
- 本地开发必需 Node.js 24（由 `.nvmrc` 固定）；发行版自带较旧 Node 时 `npm install` 会失败，需用 nvm 或官网安装 Node 24。应用本身可在无环境变量下运行。
- 自托管一键脚本需要 Docker，会生成所需密钥、启动服务并播种数据，之后打开 localhost:3000。
- 凭据按功能选择配置：基础界面与本地 Ollama 模式不需要密钥；特定数据源可能需要凭据（见 `.env.example`）；MCP `tools/call` 需要 X-WorldMonitor-Key 或 OAuth，REST API 密钥在项目 pro 页面获取。不要把示例环境变量或所有提供方凭据一概视为必需。
- 可选层级包括桌面 Tauri 客户端、各站点变体、多语言 SDK，以及由 Wingbits 提供的航班数据。

### 使用限制

- 这是数据仪表盘与接入层，不是通用运行时；具体数据能力受上游来源与凭据约束。
- 源码为 AGPL-3.0-only，商业使用需遵守 copyleft 与源码可得条款，或另取商业许可。
- World Monitor 名称与标识指向官方站点，分叉不应以官方名义呈现。
- 本地开发需 Node.js 24，旧发行版 Node 18 会导致安装失败；特定数据源需要额外凭据。
- 本次为文档复核，未安装或运行上游项目，数据内容不在本次评估范围内。

### 开始使用

1. 直接用 web 应用，或在终端运行 `npx worldmonitor` 查看实时仪表盘，均无需 API 密钥。
2. 自托管执行 `curl -fsSL https://www.worldmonitor.app/install.sh | bash`，完成后打开 localhost:3000。
3. 本地开发安装 Node.js 24，克隆仓库后运行 `npm install` 与 `npm run dev`；变体用 `npm run dev:tech` 等命令。
4. 智能体把 MCP 客户端指向 `https://worldmonitor.app/mcp`，先调用公开的 `tools/list`，再用密钥或 OAuth 调用 `tools/call`。

### 收录与来源

AI 任务用途已依据官方 README 核对：MCP 服务器、Agent Skills、REST API 与 SDK 让智能体能够查询实时数据，属于帮助 AI 完成任务的具体功能。Star 为 2026-12-11T04:00:22Z 的快照，达到总量 ≥1,000 条件。

近期活动：[2026-12-11 · commit](https://github.com/koala73/worldmonitor/commit/9c010efef93229aa91ba00e3f4911321ec04e2da)。修复 energy 模块中整条管线副本的消费者过滤。

本次为文档复核，未安装或运行上游项目。上述提交证明窗口内活动，不代表软件运行验证。许可不作为准入条件；AGPL-3.0-only 事实按 README 记录。

- [Official README](https://github.com/koala73/worldmonitor/blob/main/README.md)
- [Documentation](https://www.worldmonitor.app/docs/documentation)
- [MCP overview](https://www.worldmonitor.app/docs/mcp-overview)

## English

World Monitor is a real-time data aggregation dashboard that brings news briefs, markets, energy, climate, aviation, and other feeds into one interface and exposes an MCP server, REST API, CLI, and multi-language SDKs. It lets agents and scripts query continuously updated data; the terminal dashboard runs without an API key and can use local Ollama.

### Features

- Curated news feeds synthesized into briefs; a dual map engine using globe.gl and deck.gl with a shared layer catalog.
- Cross-stream correlation, a country instability index, a finance radar, and a source catalog spanning news, markets, energy, climate, aviation, cyber, and infrastructure.
- One codebase produces web, tech, finance, commodity, happy, and energy variants, plus a Tauri 2 desktop app and a multilingual UI.
- Built for agents and scripts: a Streamable HTTP MCP server at `https://worldmonitor.app/mcp` with public `tools/list` and key or OAuth authenticated `tools/call`, plus Agent Skills, REST API with OpenAPI spec, CLI, and Python, Ruby, Go, Rust, and Node SDKs.
- A terminal dashboard showing live data in the shell with mouse support and color themes; `npx worldmonitor` needs no API key.

### Requirements

- Using the hosted web app or the `npx worldmonitor` terminal dashboard requires no install, and the terminal mode needs no API key.
- Local development requires Node.js 24 pinned in `.nvmrc`; older distro Node versions make `npm install` fail. The app otherwise runs with no environment variables.
- The one-line self-hosting script requires Docker; it generates secrets, starts the stack, and seeds data before opening localhost:3000.
- Credentials are per feature: the base UI and local Ollama need none; specific data sources may require credentials (see `.env.example`); MCP `tools/call` needs an X-WorldMonitor-Key or OAuth, and REST API keys come from the project pro page. Do not treat example variables or every provider key as required.
- Optional layers include desktop Tauri clients, site variants, multi-language SDKs, and flight data provided by Wingbits.

### Limitations

- This is a data dashboard and access layer, not a general runtime; concrete data capabilities depend on upstream sources and credentials.
- Source code is AGPL-3.0-only; commercial use must comply with copyleft and source-availability terms or use a separate commercial license.
- The World Monitor name and wordmark identify the official site; forks should not be presented as official.
- Local development needs Node.js 24; distro Node 18 breaks installation, and some data sources need extra credentials.
- This is a documentation review; the upstream software was not installed or run, and data content is outside this evaluation.

### Getting started

1. Use the web app, or run `npx worldmonitor` in a terminal for the live dashboard; neither needs an API key.
2. Self-host with `curl -fsSL https://www.worldmonitor.app/install.sh | bash`, then open localhost:3000.
3. For local development, install Node.js 24, clone the repo, and run `npm install` and `npm run dev`; variants use commands such as `npm run dev:tech`.
4. For agents, point an MCP client at `https://worldmonitor.app/mcp`, call the public `tools/list` first, then use `tools/call` with a key or OAuth.

### Review and sources

The documented AI task use was reviewed: the MCP server, Agent Skills, REST API, and SDKs give agents concrete ways to query live data. The Star snapshot at 2026-12-11T04:00:22Z meets the total-Star threshold of 1,000.

Recent activity: [2026-12-11 · commit](https://github.com/koala73/worldmonitor/commit/9c010efef93229aa91ba00e3f4911321ec04e2da), fixing consumer filtering of whole-pipeline copies in the energy module.

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion; the AGPL-3.0-only fact is recorded from the README.

- [Official README](https://github.com/koala73/worldmonitor/blob/main/README.md)
- [Documentation](https://www.worldmonitor.app/docs/documentation)
- [MCP overview](https://www.worldmonitor.app/docs/mcp-overview)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/koala73/worldmonitor/commit/9c010efef93229aa91ba00e3f4911321ec04e2da) (2026-12-11T03:52:58Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-11T04:00:22.604547Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "worldmonitor",
    "name": "World Monitor",
    "repository": "koala73/worldmonitor",
    "repo_node_id": "R_kgDOQ2MNCA",
    "category": "data",
    "summary": {
      "zh-CN": "实时信息与数据聚合仪表盘，提供 MCP 服务器、REST API、CLI 和多语言 SDK，供智能体与脚本查询持续更新的多源数据流。",
      "en": "A real-time data aggregation dashboard that exposes an MCP server, REST API, CLI, and multi-language SDKs so agents and scripts can query continuously updated feeds."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-11T04:00:22.604547Z",
        "en": "2026-12-11T04:00:22.604547Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "实时信息与数据聚合仪表盘，提供 MCP 服务器、REST API、CLI 和多语言 SDK，供智能体与脚本查询持续更新的多源数据流。",
        "en": "A real-time data aggregation dashboard that exposes an MCP server, REST API, CLI, and multi-language SDKs so agents and scripts can query continuously updated feeds."
      },
      "source_url": "https://github.com/koala73/worldmonitor/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/koala73/worldmonitor/commit/9c010efef93229aa91ba00e3f4911321ec04e2da",
        "occurred_at": "2026-12-11T03:52:58Z",
        "reviewed_at": "2026-12-11T04:00:22.604547Z",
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
        "url": "https://github.com/koala73/worldmonitor/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "web-ui",
        "cli",
        "mcp-server",
        "http-api",
        "desktop-app",
        "agent-skill",
        "python-sdk",
        "js-ts-sdk",
        "go-sdk",
        "rust-crate"
      ],
      "capabilities": [
        "realtime-multi-feed-aggregation",
        "geospatial-globe-deckgl-dashboard",
        "mcp-and-rest-live-feed-queries",
        "terminal-live-monitor-tui",
        "ai-synthesized-news-briefings"
      ],
      "inputs": [
        "url-webpage",
        "json-yaml",
        "natural-language-prompt"
      ],
      "outputs": [
        "json-yaml",
        "markdown",
        "text"
      ],
      "platforms": [
        "cross-platform",
        "browser",
        "docker"
      ],
      "callable_entrypoint": "npx worldmonitor",
      "constraints": [
        "online-service-dependent"
      ]
    }
  },
  "snapshot": {
    "full_name": "koala73/worldmonitor",
    "repo_node_id": "R_kgDOQ2MNCA",
    "stargazers_count": 92392,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-11T04:00:22.604547Z",
    "source_url": "https://api.github.com/repos/koala73/worldmonitor"
  }
}
```

</details>
