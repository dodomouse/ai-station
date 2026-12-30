# Magic UI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[magicuidesign/magicui](https://github.com/magicuidesign/magicui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 24853 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198472Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

Magic UI 是面向设计工程师（Design Engineers）与 AI 编码智能体的 MIT 开源前端动效 UI 组件库，提供可直接复制粘贴或通过组件注册表（`registry.json`）集成到应用中的动画组件与视觉特效。

项目内置完整的 AI 与 MCP 支持：提供连接 Cursor、Claude Code、Codex、Gemini CLI、VS Code 与 Windsurf 的官方 MCP Server、仓库内可安装智能体技能（`skills/magic-ui/SKILL.md`，含组件选型启发式规则与集成检查清单）以及 `magicui.design/llms.txt` 文档索引。

### 主要功能

- **开源可复制动效组件与区块**：提供面向现代 Web 应用与产品展示页的动画组件和视觉效果源码，维护结构化 `registry.json` 组件注册表。
- **官方 MCP Server 接入**：通过 `https://magicui.design/docs/mcp` 将主流 AI IDE 与命令行编码智能体直接接入 Magic UI 组件注册表。
- **内置 Agent Skill 与 `llms.txt`**：仓库包含 `skills/magic-ui/SKILL.md`，指导编码智能体完成组件选型与工程集成校验，并配套 `https://magicui.design/llms.txt` 方便大模型按需检索文档与示例。

### 环境要求

- 在目标 React / Web 前端工程中使用组件时，按官方文档（`magicui.design/docs`）准备对应的前端与样式依赖。
- 若从源码构建或开发本仓库（Monorepo），`package.json` 要求 `Node.js >= 22.14.0` 与 `pnpm >= 11`（通过 `preinstall` 强制使用 `pnpm`）。

### 使用限制

- 仓库源码管理与本地构建脚本限定使用 `pnpm`（`npx only-allow pnpm`），使用 npm 或 Yarn 直接在仓库根目录安装依赖会被拦截。
- 组件主要面向现代 React Web 浏览器环境，需按官方文档核对各组件的动画或样式前置依赖。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 查阅 [Magic UI 官方文档](https://magicui.design/docs) 浏览可用动画组件、视觉特效及安装方式。
2. 按 [MCP Server 文档](https://magicui.design/docs/mcp) 将 Cursor、Claude Code、Codex 或 Gemini CLI 连接至 Magic UI 注册表，或加载仓库内的 [`skills/magic-ui/SKILL.md`](https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/skills/magic-ui/SKILL.md) 智能体技能。
3. 如需在本地开发文档站或校验注册表，准备 Node.js 22.14+ 与 pnpm 11+，安装依赖后执行 `pnpm run dev` 或 `pnpm run build:registry`。

### 收录与来源

AI 任务用途已依据官方文档与仓库技能文件核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（24853），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-30 · commit](https://github.com/magicuidesign/magicui/commit/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c)（`docs: fix stale import paths and pnpm version (#1223)`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/README.md)
- [智能体技能 / Agent Skill (`skills/magic-ui/SKILL.md`)](https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/skills/magic-ui/SKILL.md)
- [包清单 / package.json](https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/package.json)
- [官方文档 / Documentation](https://magicui.design/docs)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/magicuidesign/magicui)

## English

Magic UI is an MIT-licensed UI component library for design engineers and AI coding agents, offering copy-and-paste animated React components and visual effects backed by a structured component registry (`registry.json`).

It ships dedicated AI integrations including an MCP Server for Cursor, Claude Code, Codex, Gemini CLI, VS Code, and Windsurf, an installable Agent Skill (`skills/magic-ui/SKILL.md`) with component selection heuristics and integration checks, and an LLM-friendly index at `magicui.design/llms.txt`.

### Features

- **Animated components and visual effects**: Provides open-source animated UI components and landing-page effects that developers or agents can copy and customize directly inside web applications.
- **MCP Server registry bridge**: Connects coding agents and AI IDEs to the Magic UI component registry via `https://magicui.design/docs/mcp`.
- **In-repo Agent Skill and `llms.txt`**: Includes `skills/magic-ui/SKILL.md` for guided component selection and integration verification, plus `https://magicui.design/llms.txt` indexing documentation and examples.

### Requirements

- Target web applications require a compatible React frontend setup as documented at `magicui.design/docs`.
- Developing or building the upstream monorepo from source requires `Node.js >= 22.14.0` and `pnpm >= 11` (enforced via `npx only-allow pnpm`).

### Limitations

- Working directly in the upstream monorepo requires `pnpm >= 11`; running `npm install` or `yarn` at the root is blocked by `preinstall`.
- Components target browser-based React UIs and rely on their respective styling and animation peer dependencies documented per component.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Visit the [Magic UI documentation](https://magicui.design/docs) to browse components, live previews, and installation instructions.
2. Configure the [Magic UI MCP Server](https://magicui.design/docs/mcp) in your AI IDE/CLI or install the [`skills/magic-ui/SKILL.md`](https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/skills/magic-ui/SKILL.md) skill for automated component selection.
3. For local monorepo development, use Node.js 22.14+ and pnpm 11+ to run `pnpm run dev` or `pnpm run build:registry`.

### Review and sources

The documented AI task use was reviewed against the official README, `skills/magic-ui/SKILL.md`, and `package.json`. The Star snapshot at 2026-12-30T04:00:05.029816Z records 24853 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-30 · commit](https://github.com/magicuidesign/magicui/commit/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c) (`docs: fix stale import paths and pnpm version (#1223)`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/README.md)
- [智能体技能 / Agent Skill (`skills/magic-ui/SKILL.md`)](https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/skills/magic-ui/SKILL.md)
- [包清单 / package.json](https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/package.json)
- [官方文档 / Documentation](https://magicui.design/docs)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/magicuidesign/magicui)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198472Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "magicui",
    "name": "Magic UI",
    "repository": "magicuidesign/magicui",
    "repo_node_id": "R_kgDOJ0ZZNA",
    "category": "development",
    "summary": {
      "zh-CN": "MIT 开源前端动效 UI 组件库，提供可复制的动画组件与视觉特效注册表（registry.json），内置 MCP Server、skills/magic-ui 选型技能与 llms.txt。",
      "en": "MIT-licensed animated React UI component library and registry offering copy-and-paste visual effects, an MCP server for coding agents, an installable skills/magic-ui Agent Skill, and llms.txt."
    },
    "alternatives": [
      "react-bits",
      "animate-ui"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198472Z",
        "en": "2026-12-30T04:00:11.198472Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供官方 MCP Server、skills/magic-ui 智能体选型与集成校验技能以及 llms.txt 索引，帮助 Cursor、Claude Code、Codex 与 Gemini CLI 自动检索并接入动效 UI 组件。",
        "en": "Provides an official MCP server, an installable skills/magic-ui Agent Skill with selection heuristics and integration checks, and llms.txt so coding agents can discover and integrate animated UI components."
      },
      "source_url": "https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/magicuidesign/magicui/commit/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c",
        "occurred_at": "2026-12-30T01:30:43Z",
        "reviewed_at": "2026-12-30T04:00:11.198472Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的文档与配置修正提交（#1223），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub commit (#1223) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/README.md"
      },
      {
        "title": "智能体技能 / Agent Skill (skills/magic-ui/SKILL.md)",
        "url": "https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/skills/magic-ui/SKILL.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/magicuidesign/magicui/blob/70aaf69dbd6ac8216a3afd14d1c8cbe92bbd057c/package.json"
      },
      {
        "title": "官方文档 / Documentation",
        "url": "https://magicui.design/docs"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/magicuidesign/magicui"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk",
        "web-ui",
        "mcp-server",
        "agent-skill"
      ],
      "capabilities": [
        "copy-paste-animated-ui-components",
        "design-engineering-landing-effects",
        "mcp-component-registry-integration",
        "coding-agent-selection-skill"
      ],
      "inputs": [
        "source-code",
        "html-css"
      ],
      "outputs": [
        "source-code",
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": null,
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "magicuidesign/magicui",
    "repo_node_id": "R_kgDOJ0ZZNA",
    "stargazers_count": 24853,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/magicuidesign/magicui"
  }
}
```

</details>
