# OpenAI Codex Plugins

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[openai/plugins](https://github.com/openai/plugins)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 9299 |
| 评估时间 / Evaluated at | 2026-12-16T04:00:25.405452Z |

## 中文

OpenAI Plugins 是 Codex 插件示例的精选合集。每个插件位于 `plugins/<name>/` 下，带有必需的 `.codex-plugin/plugin.json` 清单，以及可选的 `skills/`、`agents/`、`commands/`、`hooks.json`、`.mcp.json` 与 `.app.json` 等配套文件。

它为编码智能体提供可复用的技能与 MCP 工作流，帮助完成设计转代码、规划调研、iOS/macOS/Web 应用构建与调试等具体任务。

### 主要功能

- 以 `plugins/<name>/` 组织插件，必需清单为 `.codex-plugin/plugin.json`，其余配套文件按插件需要选用。
- 提供默认 marketplace（`.agents/plugins/marketplace.json`，指向标准 `plugins/` 目录）；API key 登录用户使用单独的 `.agents/plugins/api_marketplace.json`。
- 收录较完整的示例：`plugins/figma`（use_figma、Code to Canvas、Code Connect 与设计系统规则）、`plugins/notion`（规划、调研、会议与知识整理）、`plugins/build-ios-apps`、`plugins/build-macos-apps`、`plugins/build-web-apps`、`plugins/expo`，以及 `plugins/netlify`、`plugins/remotion`、`plugins/google-slides` 等基于技能与 MCP 的插件包。

### 环境要求

- 基本使用需要支持插件的 Codex，以及本仓库的插件目录或 marketplace 文件；仓库本身主要是示例与清单文件。
- 每个插件必需的是 `.codex-plugin/plugin.json` 清单；`skills/`、`.mcp.json`、`commands/`、`hooks.json`、`agents/`、`.app.json`、`assets/` 均为可选配套，按所选插件决定是否启用。
- 凭据取决于登录方式：默认 marketplace 与 API key 专用 marketplace 分开，API key 登录用户应使用后者；并非所有提供方密钥都是必需项。单个插件的完整功能可能依赖其自带的 MCP 服务或技能，基础浏览示例不需要这些。

### 使用限制

- 这些是精选示例而非开箱即用的成品；具体行为由各插件清单、技能与 MCP 配置决定。
- README 说明 API key 登录使用独立 marketplace，不应假定默认 marketplace 适用于所有登录方式。
- 文档复核未安装或运行上游插件；本次提交仅证明窗口内有活动，不代表功能经过实机验证。

### 开始使用

1. 打开仓库并浏览 `plugins/<name>/`，确认每个插件的 `.codex-plugin/plugin.json` 清单。
2. 在 Codex 中指向随仓库提供的 marketplace：默认使用 `.agents/plugins/marketplace.json`；若以 API key 登录，改用 `.agents/plugins/api_marketplace.json`。
3. 以 `plugins/figma`、`plugins/notion` 或 `plugins/build-web-apps` 等为例，按其 `skills/` 与 `.mcp.json` 体验具体工作流。

### 收录与来源

AI 任务用途依据官方 README 核对。Star 为 2026-12-16T04:00:25Z 的 GitHub API 快照，总数 9,299，达到总量 ≥1,000 条件。

近期活动：[2026-12-14 · commit](https://github.com/openai/plugins/commit/b81fd9eb0c96f5cfa06cab4479560bdec4c52592)，向 Codex API-key 目录添加 Daybreak 本地安全技能。

文档复核不等于安装或实机测试。许可不作为本次准入条件。

- [Official README](https://github.com/openai/plugins/blob/main/README.md)

## English

OpenAI Plugins is a curated collection of Codex plugin examples. Each plugin lives under `plugins/<name>/` with a required `.codex-plugin/plugin.json` manifest and optional companion surfaces such as `skills/`, `agents/`, `commands/`, `hooks.json`, `.mcp.json` and `.app.json`.

It gives coding agents reusable skills and MCP-backed workflows for concrete tasks such as design-to-code, planning and research, and building and debugging iOS, macOS and web apps.

### Features

- Organizes plugins under `plugins/<name>/`; the required manifest is `.codex-plugin/plugin.json`, while other companion files are used as each plugin needs.
- Provides a default marketplace at `.agents/plugins/marketplace.json` (pointing at the standard `plugins/` directory); API-key login users get a separate `.agents/plugins/api_marketplace.json`.
- Includes richer examples: `plugins/figma` (use_figma, Code to Canvas, Code Connect and design system rules), `plugins/notion` (planning, research, meetings and knowledge capture), `plugins/build-ios-apps`, `plugins/build-macos-apps`, `plugins/build-web-apps`, `plugins/expo`, plus skill- and MCP-backed bundles like `plugins/netlify`, `plugins/remotion` and `plugins/google-slides`.

### Requirements

- Basic use needs Codex with plugin support plus this repository's plugin directory or marketplace file; the repo itself is largely examples and manifests.
- The only required file per plugin is `.codex-plugin/plugin.json`; `skills/`, `.mcp.json`, `commands/`, `hooks.json`, `agents/`, `.app.json` and `assets/` are optional companions chosen per plugin.
- Credentials depend on login mode: the default marketplace and the API-key marketplace are separate, and API-key login users should use the latter; not every provider key is required. A given plugin's full functionality may depend on its own MCP servers or skills, which basic example browsing does not need.

### Limitations

- These are curated examples rather than turnkey products; behavior is determined by each plugin's manifest, skills and MCP configuration.
- The README states API-key login uses a separate marketplace, so the default marketplace should not be assumed to apply to every login mode.
- This was a documentation review; upstream plugins were not installed or run. The cited commit only establishes activity within the review window, not runtime validation.

### Getting started

1. Open the repository and browse `plugins/<name>/`, checking each plugin's `.codex-plugin/plugin.json` manifest.
2. In Codex, point at the bundled marketplace: use `.agents/plugins/marketplace.json` by default, or `.agents/plugins/api_marketplace.json` if you log in with an API key.
3. Try an example such as `plugins/figma`, `plugins/notion` or `plugins/build-web-apps`, following its `skills/` and `.mcp.json` workflows.

### Review and sources

The documented AI task use was reviewed against the official README. The Star snapshot at 2026-12-16T04:00:25Z from the GitHub API shows 9,299 stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-14 · commit](https://github.com/openai/plugins/commit/b81fd9eb0c96f5cfa06cab4479560bdec4c52592), adding Daybreak local security skills to the Codex API-key catalog.

This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

- [Official README](https://github.com/openai/plugins/blob/main/README.md)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/openai/plugins/commit/b81fd9eb0c96f5cfa06cab4479560bdec4c52592) (2026-12-14T22:05:03Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-16T04:00:25.405452Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "openai-plugins",
    "name": "OpenAI Codex Plugins",
    "repository": "openai/plugins",
    "repo_node_id": "R_kgDOReoB_w",
    "category": "development",
    "summary": {
      "zh-CN": "OpenAI Codex 插件示例合集，打包可复用技能、MCP 配置、命令与钩子，辅助编码智能体完成设计转代码、规划调研与跨端应用构建。",
      "en": "Curated OpenAI Codex plugin collection bundling skills, MCP configs, commands, and hooks for Figma design-to-code, Notion research, and iOS/macOS/Web app building."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-16T04:00:25.405452Z",
        "en": "2026-12-16T04:00:25.405452Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Codex 插件示例合集，提供带技能、MCP 配置、命令与钩子的可复用插件，帮助编码智能体完成设计转代码、规划调研与应用构建调试等具体任务。",
        "en": "A curated collection of Codex plugin examples with skills, MCP configs, commands and hooks that help coding agents with design-to-code, planning, research and app building tasks."
      },
      "source_url": "https://github.com/openai/plugins/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/openai/plugins/commit/b81fd9eb0c96f5cfa06cab4479560bdec4c52592",
        "occurred_at": "2026-12-14T22:05:03Z",
        "reviewed_at": "2026-12-16T04:00:25.405452Z",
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
        "url": "https://github.com/openai/plugins/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill"
      ],
      "capabilities": [
        "codex-plugin-manifest-templates",
        "figma-design-to-code-workflows",
        "ios-macos-web-app-scaffolding",
        "mcp-and-hook-bundle-configs"
      ],
      "inputs": [
        "natural-language-prompt",
        "json-yaml",
        "markdown"
      ],
      "outputs": [
        "source-code",
        "markdown",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "openai/plugins",
    "repo_node_id": "R_kgDOReoB_w",
    "stargazers_count": 9299,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-16T04:00:25.405452Z",
    "source_url": "https://api.github.com/repos/openai/plugins"
  }
}
```

</details>
