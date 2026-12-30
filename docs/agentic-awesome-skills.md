# Agentic Awesome Skills

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 54274 |
| 评估时间 / Evaluated at | 2026-12-23T04:00:21.734707Z |

## 中文

Agentic Awesome Skills（AAS，原名 Antigravity Awesome Skills）是面向 AI 编码代理的技能库，提供 3,913 余个可安装的 `SKILL.md` 文件，每个技能给出执行特定任务的重复流程，例如审查拉取请求或规划数据库迁移。

它通过可复用的技能文件与 AAS Core 发现/校验工具，帮助 AI 代理为编码、设计与工作流任务选择并加载合适的操作规范。

### 主要功能

- 技能目录：按主题浏览或查看 [CATALOG.md](https://github.com/sickn33/agentic-awesome-skills/blob/main/CATALOG.md)，可用 GitHub CLI 的 `gh skill preview` 与 `gh skill install` 按发布标签预览和安装单个技能。
- AAS Core：提供托管插件（Codex/ChatGPT）与本地 Codex、Claude Code  setups；只读 `compose_stack` 工具在内存中校验所选技能 ID 与结构，`aas stack validate`、`aas stack plan`、`aas stack install-preview` 用于清单校验与变更预览，单个清单技术上限为 128 个技能。
- 远程 MCP 客户端可在 Cursor、VS Code、Claude Code 或 Codex 中只读访问完整目录；Workbench 可在浏览器内存中查看组合与计划。
- 兼容 Codex、Claude Code、Cursor、Gemini CLI、GitHub Copilot、Antigravity、Kiro、OpenCode 等工具，并提供面向特定任务的插件包。

### 环境要求

- 基础必需（直接使用技能）：具备支持技能目录的 AI 编码代理，以及支持 `gh skill` 的 GitHub CLI（用于预览与安装单个技能）；也可下载 GitHub Release 归档准备本地检出。
- 仅 AAS Core 本地运行需要：从 [GitHub Releases](https://github.com/sickn33/agentic-awesome-skills/releases/latest) 准备发布检出，并按 [Core 指南](https://aaskills.tech/aas-core/) 配合 Codex 或 Claude Code 运行；`node "$AAS_SOURCE/tools/bin/aas.js" stack install-preview` 需要 Node.js。
- 可选：托管 AAS Core 插件无需本地设置；远程 MCP 客户端按所用编辑器配置；不需要同时安装所有兼容代理或客户端。

### 使用限制

- 结构与身份校验不保证语义匹配、兼容性、配置正确性、运行安全或可安全应用；Apply 与 recovery 属于实验性选择性功能，不在受支持的预览范围内。
- AAS Core 不排名或推荐技能；托管插件中部分条目仅供发现，远程服务无法读取本地文件或安装技能。
- README 跟踪 `main` 分支，Unreleased 下特性需等待后续版本；`aas_core` 的 npm 发布已永久停用；单个清单技术上限 128 个技能。
- 原始代码为 MIT、原创文字为 CC BY 4.0，导入技能适用第三方条款。本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 若已知所需技能，按[官方 README](https://github.com/sickn33/agentic-awesome-skills/blob/main/README.md) 使用 GitHub CLI 预览并安装，例如 `gh skill preview sickn33/agentic-awesome-skills skills/brainstorming/SKILL.md@v23.1.0`，再用 `gh skill install ... --agent codex --scope user --pin v23.1.0`；无专用 `--agent` 标志的宿主可改用 `--dir <directory>`。
2. 若需代理协助选择一组技能，按[入门指南](https://aaskills.tech/docs/getting-started/)准备发布检出，使用 AAS Core 的本地 MCP 或 Codex/Claude Code 组合流程，并运行 `aas stack validate` 与 `aas stack plan`。
3. 安装前用 `node "$AAS_SOURCE/tools/bin/aas.js" stack install-preview` 查看清单将改动的文件，并在 [Workbench](https://aaskills.tech/workbench/) 中复核。

### 收录与来源

Star 快照 54274（2026-12-23T04:00:21.734707Z），满足总量 ≥1,000 条件；近期活动：[2026-12-22 · commit](https://github.com/sickn33/agentic-awesome-skills/commit/6cf6489aed742ba0a0e42d15b2ebdc35a0af5cc7)（修正 Web 中简短技能与插件摘要并校验发现元数据 #3508）。许可不作为准入条件。

- [Official README](https://github.com/sickn33/agentic-awesome-skills/blob/main/README.md)
- [Catalog](https://github.com/sickn33/agentic-awesome-skills/blob/main/CATALOG.md)
- [AAS Core](https://aaskills.tech/aas-core/)

## English

Agentic Awesome Skills (AAS), formerly Antigravity Awesome Skills, is a library of 3,913+ installable `SKILL.md` skills for AI coding agents. Each skill gives an agent a repeatable way to tackle a task, from reviewing a pull request to planning a database migration.

Through reusable skill files and AAS Core discovery and validation, it helps AI agents select and load the right operating procedures for coding, design, and workflow tasks.

### Features

- Skill catalog browsable by topic or via [CATALOG.md](https://github.com/sickn33/agentic-awesome-skills/blob/main/CATALOG.md), with `gh skill preview` and `gh skill install` for pinned single-skill installs from the current release.
- AAS Core offers a hosted plugin for Codex/ChatGPT and local setups with Codex or Claude Code. The read-only `compose_stack` tool validates selected IDs and structure in memory; `aas stack validate`, `aas stack plan`, and `aas stack install-preview` support manifest checks and change previews, with a technical maximum of 128 skills per manifest.
- Remote MCP clients get read-only access to the full catalog from Cursor, VS Code, Claude Code, or Codex; the Workbench lets you review a stack and its plan in browser memory.
- Compatible with Codex, Claude Code, Cursor, Gemini CLI, GitHub Copilot, Antigravity, Kiro, OpenCode, and others, with focused specialized plugin packs.

### Requirements

- Base requirement for direct skill use: an AI coding agent that consumes skill folders plus GitHub CLI with `gh skill` available for preview and install; alternatively prepare a release checkout from GitHub Releases.
- AAS Core local setup only: prepare a release checkout from [GitHub Releases](https://github.com/sickn33/agentic-awesome-skills/releases/latest) and follow the [Core guide](https://aaskills.tech/aas-core/) with Codex or Claude Code; `node "$AAS_SOURCE/tools/bin/aas.js" stack install-preview` requires Node.js.
- Optional: the hosted AAS Core plugin needs no local setup; remote MCP clients depend on your editor. You do not need every compatible agent or client installed.

### Limitations

- Structural and identity validity does not certify semantic fit, compatibility, setup correctness, operational safety, or safety to apply. Apply and recovery require experimental opt-in and remain outside the supported preview.
- AAS Core does not rank or recommend skills. Some hosted plugin entries are discovery-only, and the remote service cannot read local files or install skills.
- README tracks `main`; features listed under Unreleased require a later release. npm publication of `aas_core` is permanently disabled, and each manifest has a 128-skill technical maximum.
- Original code is MIT and original writing CC BY 4.0; imported skills keep third-party terms. This is a documentation review; the upstream software was not installed or run.

### Getting started

1. If you already know the skill you need, follow the [Official README](https://github.com/sickn33/agentic-awesome-skills/blob/main/README.md) to run `gh skill preview sickn33/agentic-awesome-skills skills/brainstorming/SKILL.md@v23.1.0` and `gh skill install sickn33/agentic-awesome-skills skills/brainstorming/SKILL.md --agent codex --scope user --pin v23.1.0`; use `--dir <directory>` for hosts without a dedicated flag.
2. To have an agent compare skills, prepare a release checkout per the [getting-started guide](https://aaskills.tech/docs/getting-started/) and use AAS Core's local MCP or Codex/Claude Code flow, then run `aas stack validate` and `aas stack plan`.
3. Preview file changes with `node "$AAS_SOURCE/tools/bin/aas.js" stack install-preview` and review the stack in the [Workbench](https://aaskills.tech/workbench/) before installation.

### Review and sources

Star snapshot 54274 at 2026-12-23T04:00:21.734707Z, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-22 · commit](https://github.com/sickn33/agentic-awesome-skills/commit/6cf6489aed742ba0a0e42d15b2ebdc35a0af5cc7), clarifying short skill and plugin summaries and verifying discovery metadata (#3508). Licensing is not an admission criterion.

- [Official README](https://github.com/sickn33/agentic-awesome-skills/blob/main/README.md)
- [Catalog](https://github.com/sickn33/agentic-awesome-skills/blob/main/CATALOG.md)
- [AAS Core](https://aaskills.tech/aas-core/)

## Review evidence

本次从 GitHub Trending 日榜发现项目，并依据 GitHub 官方文档复核，未安装或运行上游项目。榜单显示的今日新增 Star 仅用于挑选复核对象，不作为近一个月净增证据。

Discovered on GitHub Trending daily and reviewed against official GitHub documentation; upstream software was not installed or run. Today's stars select review candidates, not evidence of net growth over a calendar month.

- [GitHub activity](https://github.com/sickn33/agentic-awesome-skills/commit/6cf6489aed742ba0a0e42d15b2ebdc35a0af5cc7) (2026-12-22T23:18:26Z)
- [GitHub Trending daily](https://github.com/trending?since=daily)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-23T04:00:21.734707Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-activity-stars-2026-11-17",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "agentic-awesome-skills",
    "name": "Agentic Awesome Skills",
    "repository": "sickn33/agentic-awesome-skills",
    "repo_node_id": "R_kgDOQ536sA",
    "category": "development",
    "summary": {
      "zh-CN": "面向 AI 编码代理的可安装技能库，包含 3,913 余个 SKILL.md 技能及 AAS Core 本地目录发现、技能组合校验与安装预览。",
      "en": "An installable library of 3,913+ SKILL.md skills for AI coding agents, with AAS Core for local catalog discovery, stack validation, and installation preview."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-23T04:00:21.734707Z",
        "en": "2026-12-23T04:00:21.734707Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "面向 AI 编码代理的可安装技能库，包含 3,913 余个 SKILL.md 技能及 AAS Core 本地目录发现、技能组合校验与安装预览。",
        "en": "An installable library of 3,913+ SKILL.md skills for AI coding agents, with AAS Core for local catalog discovery, stack validation, and installation preview."
      },
      "source_url": "https://github.com/sickn33/agentic-awesome-skills/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/sickn33/agentic-awesome-skills/commit/6cf6489aed742ba0a0e42d15b2ebdc35a0af5cc7",
        "occurred_at": "2026-12-22T23:18:26Z",
        "reviewed_at": "2026-12-23T04:00:21.734707Z",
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
        "url": "https://github.com/sickn33/agentic-awesome-skills/blob/main/README.md"
      },
      {
        "title": "GitHub Trending daily",
        "url": "https://github.com/trending?since=daily"
      }
    ],
    "ai_profile": {
      "subdomain": "agent-skills-prompts",
      "interfaces": [
        "agent-skill",
        "cli",
        "mcp-server",
        "web-ui"
      ],
      "capabilities": [
        "coding-agent-skill-catalog",
        "skill-stack-manifest-validation",
        "skill-installation-preview",
        "readonly-mcp-skill-discovery"
      ],
      "inputs": [
        "markdown",
        "json-yaml",
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown",
        "json-yaml"
      ],
      "platforms": [
        "cross-platform",
        "browser"
      ],
      "callable_entrypoint": "aas stack validate",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "sickn33/agentic-awesome-skills",
    "repo_node_id": "R_kgDOQ536sA",
    "stargazers_count": 54274,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-23T04:00:21.734707Z",
    "source_url": "https://api.github.com/repos/sickn33/agentic-awesome-skills"
  }
}
```

</details>
