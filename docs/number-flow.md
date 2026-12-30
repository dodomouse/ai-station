# NumberFlow

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[barvian/number-flow](https://github.com/barvian/number-flow)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 8224 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198384Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

NumberFlow 是面向 React、Vue、Svelte 以及原生 TypeScript/JavaScript 的 MIT 开源数字滚动过渡动画组件库，用于在仪表盘、统计看板、计费卡片和实时状态界面中平滑呈现数值变化。

在 AI 编码智能体生成数据可视化仪表盘、金融/指标看板或实时计费与 Token 统计界面时，可直接按目标框架引入核心包 `number-flow` 或对应的 `@number-flow/react`、Vue（`packages/vue`）、`@number-flow/svelte` 封装包，而无需手写复杂的逐位数字滚动 DOM 与动画同步逻辑。

### 主要功能

- **多前端框架支持**：在单一 Monorepo（`packages/`）中提供原生 TypeScript/JavaScript 核心库（`number-flow`）以及 React（`@number-flow/react`）、Vue 与 Svelte（`@number-flow/svelte`）组件适配。
- **平滑数字过渡与分组插件**：核心包包含插件扩展模块（`packages/number-flow/src/plugins/index.ts`）与分组同步支持（如 `packages/vue/src/group.ts`），适合多指标联动更新。
- **类型完备的现代模块构建**：全仓基于 TypeScript 编写，便于智能体与 IDE 进行属性类型推断与静态检查。

### 环境要求

- 运行于支持现代 Web 标准的前端浏览器环境，按项目所用技术栈（React、Vue、Svelte 或原生 TS/JS）通过 npm/pnpm/Yarn 安装对应包。
- 若在本地构建或运行上游 Monorepo 测试套件，仓库配置要求 `pnpm ^9.0.0`（`packageManager: pnpm@9.12.1`）。

### 使用限制

- 专注于数值与计数器过渡动效展示；若需要通用文本过渡动画，上游 README 指向独立项目 `Torph`。
- 依赖现代浏览器 DOM 与动画能力，不适用于纯终端或无 DOM 渲染环境。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 访问 [NumberFlow 官方文档站点](https://number-flow.barvian.me) 查看对应框架（React、Vue、Svelte 或原生 TS/JS）的安装包名与格式化参数说明。
2. 在前端工程中安装 `number-flow`（或 `@number-flow/react`、`@number-flow/svelte` 等框架适配包），将动态数值传入组件以实现数字平滑过渡。
3. 如需从源码构建全部子包，克隆仓库后使用 `pnpm` 运行 `pnpm run build:packages` 与 `pnpm test`。

### 收录与来源

AI 任务用途已依据官方文档与仓库包结构核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（8224），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/barvian/number-flow/commit/857e194f4d49a1818e0fe68748ebe8860473c58a)（`sliding indicators`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/README.md)
- [核心包入口 / Core package (`packages/number-flow/src/index.ts`)](https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/packages/number-flow/src/index.ts)
- [React 包入口 / React package (`packages/react/src/index.tsx`)](https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/packages/react/src/index.tsx)
- [官方文档 / Official documentation](https://number-flow.barvian.me)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/barvian/number-flow)

## English

NumberFlow is an MIT-licensed animated number component library for React, Vue, Svelte, and vanilla TypeScript/JavaScript, built to render smooth numeric transitions in dashboards, counters, pricing views, and live telemetry UIs.

AI coding agents building analytics dashboards, billing pages, or live metric displays can drop in `number-flow` or its framework wrappers (`@number-flow/react`, Vue, `@number-flow/svelte`) instead of hand-coding digit-rolling DOM synchronization.

### Features

- **Cross-framework packages**: Ships a vanilla TypeScript/JavaScript core (`packages/number-flow`) alongside dedicated React (`@number-flow/react`), Vue (`packages/vue`), and Svelte (`@number-flow/svelte`) components.
- **Plugin and group coordination**: Includes plugin entrypoints (`packages/number-flow/src/plugins/index.ts`) and grouping support (such as `packages/vue/src/group.ts`) for coordinated numeric indicators.
- **Typed TypeScript packages**: Built with TypeScript for straightforward prop completion and type checking in coding-agent workflows.

### Requirements

- A modern browser DOM environment and a frontend project using React, Vue, Svelte, or TypeScript/JavaScript.
- Building or testing the upstream monorepo locally requires `pnpm ^9.0.0`.

### Limitations

- Scoped specifically to animated numeric displays; for general animated text transitions, upstream documentation points to `Torph`.
- Requires a browser DOM runtime and is not intended for non-DOM rendering targets.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Check the [official NumberFlow documentation](https://number-flow.barvian.me) for framework-specific package installation and number-formatting props.
2. Install `number-flow` (or `@number-flow/react` / `@number-flow/svelte` for your framework) and bind reactive numeric state to render animated transitions.
3. To build packages from source, clone the repository and run `pnpm run build:packages` with `pnpm` 9+.

### Review and sources

The documented AI task use was reviewed against the official README, package structure, and repository metadata. The Star snapshot at 2026-12-30T04:00:05.029816Z records 8224 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/barvian/number-flow/commit/857e194f4d49a1818e0fe68748ebe8860473c58a) (`sliding indicators`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/README.md)
- [核心包入口 / Core package (`packages/number-flow/src/index.ts`)](https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/packages/number-flow/src/index.ts)
- [React 包入口 / React package (`packages/react/src/index.tsx`)](https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/packages/react/src/index.tsx)
- [官方文档 / Official documentation](https://number-flow.barvian.me)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/barvian/number-flow)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198384Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "number-flow",
    "name": "NumberFlow",
    "repository": "barvian/number-flow",
    "repo_node_id": "R_kgDOMWv4VQ",
    "category": "development",
    "summary": {
      "zh-CN": "面向 React、Vue、Svelte 与原生 TS/JS 的 MIT 开源数字滚动过渡动画组件，适合仪表盘指标、实时计数与定价看板开发。",
      "en": "MIT-licensed animated number transition component for React, Vue, Svelte, and vanilla TypeScript/JavaScript dashboards, live counters, and metric displays."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198384Z",
        "en": "2026-12-30T04:00:11.198384Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为前端与 AI 编码智能体构建数据看板、计费页面和实时指标界面提供即插即用的 React/Vue/Svelte/TS 数值滚动动画组件。",
        "en": "Provides drop-in animated numeric components across React, Vue, Svelte, and TS/JS so developers and AI coding agents can build polished dashboards, counters, and pricing UIs."
      },
      "source_url": "https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/barvian/number-flow/commit/857e194f4d49a1818e0fe68748ebe8860473c58a",
        "occurred_at": "2026-12-29T19:44:59Z",
        "reviewed_at": "2026-12-30T04:00:11.198384Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的代码提交（sliding indicators），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub commit (sliding indicators) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/README.md"
      },
      {
        "title": "核心包入口 / Core package (packages/number-flow/src/index.ts)",
        "url": "https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/packages/number-flow/src/index.ts"
      },
      {
        "title": "React 包入口 / React package (packages/react/src/index.tsx)",
        "url": "https://github.com/barvian/number-flow/blob/857e194f4d49a1818e0fe68748ebe8860473c58a/packages/react/src/index.tsx"
      },
      {
        "title": "官方文档 / Official documentation",
        "url": "https://number-flow.barvian.me"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/barvian/number-flow"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "animated-number-transition-component",
        "multi-framework-react-vue-svelte-counters",
        "sliding-digit-indicator-formatting"
      ],
      "inputs": [
        "source-code",
        "html-css"
      ],
      "outputs": [
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import NumberFlow from '@number-flow/react'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "barvian/number-flow",
    "repo_node_id": "R_kgDOMWv4VQ",
    "stargazers_count": 8224,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/barvian/number-flow"
  }
}
```

</details>
