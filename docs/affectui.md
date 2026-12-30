# affectUI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[flohoeller/affectui](https://github.com/flohoeller/affectui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3056 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198457Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

affectUI 是专为 AI 智能体应用打造的 MIT 开源 React 19 UI 组件库，围绕智能体运行时行为（运行状态、工具调用卡片、链路追踪、多智能体交接与人工审批确认）以及配套通用界面元素（输入框、菜单、图表、插画与动效）提供可独立安装的源码组件。

仓库中每个组件均为内联样式的单一 `.tsx` 文件，无需配置 Tailwind、外部 CSS 构建或额外动画库；开发者既可通过 `shadcn` CLI 安装，也可通过 MCP Server 或仓库内置的 `skills/affectui/SKILL.md` 让 Claude Code、Cursor 与 Codex 直接按需写入项目源码。

### 主要功能

- **面向 AI 智能体执行态的专用组件**：覆盖智能体工具调用折叠卡片（如实时计时、状态摘要、高亮参数与返回值复制、错误重试）及智能体运行、交接、审批与上下文展示组件，并兼顾常规应用控件（`components/`、`blocks/`、`illustrations/`、`motion/`）。
- **零外部样式依赖的单文件架构**：每个免费组件（上游徽标标注 75 项免费条目）均为自带样式的单文件 `.tsx`，放入项目即可直接拥有并修改完整源码。
- **支持 `shadcn` 注册表、MCP 与 Agent Skill**：兼容 `shadcn` CLI 注册表安装，同时提供 MCP 服务接入与仓库内 `skills/affectui/SKILL.md` 智能体技能。

### 环境要求

- React 前端应用环境（上游 README 徽标标注 `React 19`）。
- 通过 `shadcn` CLI 或兼容 MCP 的编码智能体（Claude Code、Cursor、Codex 等）拉取组件时需要 Node.js 环境与网络连接，也可以直接从本仓库复制单个 `.tsx` 文件。

### 使用限制

- 上游 README 标有 `Pro` 角标的商业高级组件（如 `Agent Tree`、`Trace Waterfall` 等属于 `affectUI Pro`）不包含在本开源仓库中；本仓库仅同步免费开源条目。
- 组件针对 React（`.tsx`）设计，无法直接在非 React 前端框架中原样挂载。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 访问 [affectui.com/components](https://www.affectui.com/components) 与 [官方文档](https://www.affectui.com/docs) 浏览免费智能体组件与常规应用控件。
2. 按文档使用 `shadcn` 注册表命令安装目标组件，或直接从本仓库 `components/`、`blocks/`、`motion/` 目录复制所需的单文件 `.tsx` 到 React 19 工程中。
3. 使用 Claude Code、Cursor 或 Codex 开发智能体控制台时，可接入官方 MCP Server 或加载仓库内的 [`skills/affectui/SKILL.md`](https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/skills/affectui/SKILL.md)。

### 收录与来源

AI 任务用途已依据官方文档与仓库目录核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（3056），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/flohoeller/affectui/commit/a4e167e722a339204e4df293816d6df5c47effdc)（`Sync free items from affectUI (4a662a1)`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/README.md)
- [智能体技能 / Agent Skill (`skills/affectui/SKILL.md`)](https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/skills/affectui/SKILL.md)
- [官方网站 / Official website](https://www.affectui.com)
- [官方文档 / Documentation](https://www.affectui.com/docs)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/flohoeller/affectui)

## English

affectUI is an MIT-licensed React 19 UI component library purpose-built for AI agent interfaces—covering tool calls, runs, traces, handoffs, approvals, and context views alongside general application inputs, dialogs, blocks, illustrations, and motion primitives.

Every free item ships as a self-contained `.tsx` file with inline styles requiring no Tailwind setup, external CSS pipeline, or separate animation library, and can be installed via the `shadcn` registry CLI, an MCP server for Claude Code/Cursor/Codex, or the in-repo `skills/affectui/SKILL.md` skill.

### Features

- **Purpose-built AI agent UI primitives**: Provides components for visualizing agent runs, tool-call cards (live timers, status summaries, expandable arguments/results, retry hooks), handoffs, and approvals alongside standard UI components (`components/`, `blocks/`, `illustrations/`, `motion/`).
- **Single-file zero-CSS `.tsx` architecture**: Each component is packaged as one `.tsx` file with embedded styles so projects own the source directly without extra Tailwind or animation dependencies.
- **`shadcn` registry, MCP, and Agent Skill integration**: Supports installation via `shadcn` CLI or coding-agent MCP workflows, backed by `skills/affectui/SKILL.md`.

### Requirements

- A React 19 frontend application environment.
- Node.js is required when installing via the `shadcn` registry CLI or running MCP tooling, though individual `.tsx` files can also be copied directly from the repository.

### Limitations

- Showcase items marked `Pro` (such as `Agent Tree` and `Trace Waterfall`) belong to the commercial `affectUI Pro` tier and are not included in this open-source repository.
- Components are authored specifically as React `.tsx` modules rather than framework-agnostic web components.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Browse available free components and previews at [affectui.com/components](https://www.affectui.com/components) and review setup details at [affectui.com/docs](https://www.affectui.com/docs).
2. Add components via the `shadcn` registry CLI or copy single-file `.tsx` modules from `components/`, `blocks/`, or `motion/` into your React 19 codebase.
3. Connect Claude Code, Cursor, or Codex via the documented MCP server or install [`skills/affectui/SKILL.md`](https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/skills/affectui/SKILL.md) to let coding agents scaffold agent UI views automatically.

### Review and sources

The documented AI task use was reviewed against the official README and repository structure. The Star snapshot at 2026-12-30T04:00:05.029816Z records 3056 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/flohoeller/affectui/commit/a4e167e722a339204e4df293816d6df5c47effdc) (`Sync free items from affectUI (4a662a1)`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/README.md)
- [智能体技能 / Agent Skill (`skills/affectui/SKILL.md`)](https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/skills/affectui/SKILL.md)
- [官方网站 / Official website](https://www.affectui.com)
- [官方文档 / Documentation](https://www.affectui.com/docs)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/flohoeller/affectui)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198457Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "affectui",
    "name": "affectUI",
    "repository": "flohoeller/affectui",
    "repo_node_id": "R_kgDOU6kX_A",
    "category": "development",
    "summary": {
      "zh-CN": "面向 AI 智能体交互界面的 MIT 开源单文件 React 19 组件库，覆盖工具调用、运行追踪、交接与审批视图，无需 Tailwind/CSS 配置并支持 shadcn、MCP 与 Agent Skill 安装。",
      "en": "MIT-licensed single-file React 19 UI components for AI agents—covering tool calls, runs, traces, handoffs, and approvals with zero external CSS/Tailwind setup—installable via shadcn registry, MCP, or Agent Skill."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198457Z",
        "en": "2026-12-30T04:00:11.198457Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "专为展示 AI 智能体工具调用、执行状态、交接和人工审批设计自包含单文件 React 19 组件，并支持 Claude Code、Cursor 与 Codex 通过 MCP 或 skills/affectui 技能直接安装。",
        "en": "Provides self-contained `.tsx` React 19 components specifically designed to render AI agent tool calls, handoffs, and approval workflows, with MCP and `skills/affectui` support for coding agents."
      },
      "source_url": "https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/flohoeller/affectui/commit/a4e167e722a339204e4df293816d6df5c47effdc",
        "occurred_at": "2026-12-29T13:45:08Z",
        "reviewed_at": "2026-12-30T04:00:11.198457Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的免费组件同步提交（Sync free items from affectUI），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub commit (Sync free items from affectUI) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/README.md"
      },
      {
        "title": "智能体技能 / Agent Skill (skills/affectui/SKILL.md)",
        "url": "https://github.com/flohoeller/affectui/blob/a4e167e722a339204e4df293816d6df5c47effdc/skills/affectui/SKILL.md"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://www.affectui.com"
      },
      {
        "title": "官方文档 / Documentation",
        "url": "https://www.affectui.com/docs"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/flohoeller/affectui"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk",
        "mcp-server",
        "agent-skill"
      ],
      "capabilities": [
        "ai-agent-observability-react-components",
        "tool-call-trace-handoff-approval-ui",
        "zero-css-single-file-tsx-components",
        "shadcn-and-mcp-component-installation"
      ],
      "inputs": [
        "source-code",
        "json-yaml"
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
    "full_name": "flohoeller/affectui",
    "repo_node_id": "R_kgDOU6kX_A",
    "stargazers_count": 3056,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/flohoeller/affectui"
  }
}
```

</details>
