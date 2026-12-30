# dnd-kit

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[clauderic/dnd-kit](https://github.com/clauderic/dnd-kit)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 18227 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198418Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

`dnd-kit` 是面向现代 Web 应用的轻量、高性能、无障碍且可扩展的 MIT 开源拖拽（Drag and Drop）工具包，采用分层架构：包含框架无关抽象核心（`@dnd-kit/abstract`）、DOM 实现层（`@dnd-kit/dom` 及排序扩展 `@dnd-kit/dom/sortable`）、碰撞检测与几何工具包，以及面向 React、Vue、Svelte、SolidJS 与原生 JavaScript 的轻量适配层。

在 AI 编码智能体生成看板（Kanban）、可视化工作流编排画布、多容器可排序列表、虚拟化网格或 2D 交互界面时，可直接使用其分层包与内置多输入传感器及 ARIA 无障碍支持构建可靠的拖拽交互。

### 主要功能

- **框架无关分层架构**：拆分 `@dnd-kit/abstract`、`@dnd-kit/dom`、`@dnd-kit/collision`、`@dnd-kit/geometry`、`@dnd-kit/helpers` 与各前端框架适配层（如 `@dnd-kit/react` 及 Vue、Svelte、Solid、Vanilla JS 快速入门方案）。
- **广泛场景与可排序列表支持**：覆盖列表、网格、多容器跨区拖拽、嵌套上下文、不定尺寸元素、虚拟列表及 `@dnd-kit/dom/sortable` 排序场景。
- **多输入传感器与内置无障碍（Accessibility）**：原生支持指针（Pointer）、鼠标、触控与键盘传感器，内置默认 ARIA 属性、可定制屏幕阅读器提示与实时播报区域（Live regions）。
- **高度可扩展**：支持自定义碰撞检测算法、传感器、快捷键绑定、过渡动画与样式行为。

### 环境要求

- 支持现代 DOM API 的 Web 浏览器运行环境，以及对应前端框架（Vanilla JS、React、Vue、Svelte 或 SolidJS）与 npm/pnpm/Bun 包管理器。
- 本地开发或构建上游实验工作区仓库使用 `bun`（`packageManager: bun@1.3.11`）与 Turborepo。

### 使用限制

- 面向 Web DOM 拖拽交互设计，不包含后端持久化或跨原生操作系统桌面窗口的文件拖放协议封装。
- 新一代分层包（如 `@dnd-kit/dom`、`@dnd-kit/react` `0.5.x`）与早期版本包名和 API 结构不同，编码智能体集成时应按官方文档对应框架的 Quickstart 导入。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 访问 [dndkit.com](https://dndkit.com) 选择目标框架（[Vanilla](https://dndkit.com/quickstart)、[React](https://dndkit.com/react/quickstart)、[Vue](https://dndkit.com/vue/quickstart)、[Svelte](https://dndkit.com/svelte/quickstart) 或 [Solid](https://dndkit.com/solid/quickstart)）。
2. 按所选框架安装对应适配包（例如原生 DOM 使用 `@dnd-kit/dom`，React 使用 `@dnd-kit/react`），需要列表/网格重排时引入排序扩展（如 `@dnd-kit/dom/sortable`）。
3. 配置拖拽容器、可拖拽项与传感器/碰撞策略，并验证键盘与屏幕阅读器无障碍交互。

### 收录与来源

AI 任务用途已依据官方文档与包结构核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（18227），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-18 · commit](https://github.com/clauderic/dnd-kit/commit/5fb553acf8c1b76812db82f595290903ebd56508)（`Merge pull request #2229`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/clauderic/dnd-kit/blob/5fb553acf8c1b76812db82f595290903ebd56508/README.md)
- [包清单 / package.json](https://github.com/clauderic/dnd-kit/blob/5fb553acf8c1b76812db82f595290903ebd56508/package.json)
- [官方文档 / Official documentation](https://dndkit.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/clauderic/dnd-kit)

## English

`dnd-kit` is an MIT-licensed, lightweight, accessible, and extensible drag-and-drop toolkit for the web built on a layered architecture: a framework-agnostic core (`@dnd-kit/abstract`), a DOM layer (`@dnd-kit/dom` and `@dnd-kit/dom/sortable`), collision and geometry packages, and thin adapters for React, Vue, Svelte, SolidJS, and plain JavaScript.

AI coding agents building Kanban boards, workflow builders, multi-container sortable lists, virtualized grids, or interactive 2D web interfaces can rely on its built-in pointer/touch/keyboard sensors and ARIA accessibility defaults.

### Features

- **Framework-agnostic layered packages**: Separates `@dnd-kit/abstract`, `@dnd-kit/dom`, `@dnd-kit/collision`, `@dnd-kit/geometry`, and `@dnd-kit/helpers` from framework adapters (`@dnd-kit/react`, Vue, Svelte, SolidJS, and Vanilla JS).
- **Rich layout and sortable support**: Handles lists, grids, multiple containers, nested contexts, variable-sized items, virtualized lists, and sortable interfaces (`@dnd-kit/dom/sortable`).
- **Multi-input sensors and accessibility**: Includes pointer, mouse, touch, and keyboard sensors alongside default ARIA attributes, customizable screen-reader instructions, and live regions.
- **Extensible customization**: Allows custom collision detection algorithms, sensors, key bindings, animations, and transitions.

### Requirements

- A modern browser DOM runtime and a frontend project in Vanilla JS, React, Vue, Svelte, or SolidJS.
- Developing the upstream monorepo locally uses `bun` (`bun@1.3.11`) and Turborepo.

### Limitations

- Targets web DOM drag-and-drop interactions rather than native OS desktop window-to-window drag protocols.
- Follow the framework-specific quickstart on `dndkit.com` to match package names and imports across the layered `@dnd-kit/*` architecture.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Open [dndkit.com](https://dndkit.com) and select the quickstart for [Vanilla JS](https://dndkit.com/quickstart), [React](https://dndkit.com/react/quickstart), [Vue](https://dndkit.com/vue/quickstart), [Svelte](https://dndkit.com/svelte/quickstart), or [Solid](https://dndkit.com/solid/quickstart).
2. Install the corresponding package (such as `@dnd-kit/dom` or `@dnd-kit/react`) and use `@dnd-kit/dom/sortable` or framework sortable primitives for reorderable lists and grids.
3. Configure sensors, collision detection, and ARIA announcements as needed for your layout.

### Review and sources

The documented AI task use was reviewed against the official README and `package.json`. The Star snapshot at 2026-12-30T04:00:05.029816Z records 18227 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-18 · commit](https://github.com/clauderic/dnd-kit/commit/5fb553acf8c1b76812db82f595290903ebd56508) (`Merge pull request #2229`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/clauderic/dnd-kit/blob/5fb553acf8c1b76812db82f595290903ebd56508/README.md)
- [包清单 / package.json](https://github.com/clauderic/dnd-kit/blob/5fb553acf8c1b76812db82f595290903ebd56508/package.json)
- [官方文档 / Official documentation](https://dndkit.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/clauderic/dnd-kit)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198418Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "dnd-kit",
    "name": "dnd-kit",
    "repository": "clauderic/dnd-kit",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTYwODY3MDE=",
    "category": "development",
    "summary": {
      "zh-CN": "MIT 开源分层式 Web 拖拽与排序交互工具包，提供框架无关核心、DOM 层及 React/Vue/Svelte/Solid 适配包，内置多输入传感器、碰撞检测与 ARIA 无障碍支持。",
      "en": "MIT-licensed layered web drag-and-drop and sortable UI toolkit with a framework-agnostic core, DOM package, and React/Vue/Svelte/Solid adapters featuring pointer/touch/keyboard sensors and ARIA accessibility."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198418Z",
        "en": "2026-12-30T04:00:11.198418Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体构建看板、可视化工作流编辑器、跨容器排序列表和无障碍拖拽前端界面提供模块化 TypeScript SDK。",
        "en": "Provides a modular TypeScript SDK for AI coding agents building Kanban boards, visual workflow editors, multi-container sortable lists, and accessible drag-and-drop web UIs."
      },
      "source_url": "https://github.com/clauderic/dnd-kit/blob/5fb553acf8c1b76812db82f595290903ebd56508/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/clauderic/dnd-kit/commit/5fb553acf8c1b76812db82f595290903ebd56508",
        "occurred_at": "2026-12-18T23:38:22Z",
        "reviewed_at": "2026-12-30T04:00:11.198418Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的合并提交（Merge pull request #2229），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub merge commit (Merge pull request #2229) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/clauderic/dnd-kit/blob/5fb553acf8c1b76812db82f595290903ebd56508/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/clauderic/dnd-kit/blob/5fb553acf8c1b76812db82f595290903ebd56508/package.json"
      },
      {
        "title": "官方文档 / Official documentation",
        "url": "https://dndkit.com"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/clauderic/dnd-kit"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "accessible-drag-and-drop-toolkit",
        "sortable-lists-grids-multi-container",
        "pointer-touch-keyboard-sensors",
        "custom-collision-detection-algorithms"
      ],
      "inputs": [
        "source-code",
        "html-css",
        "browser-dom"
      ],
      "outputs": [
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import { DragDropProvider } from '@dnd-kit/react'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "clauderic/dnd-kit",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTYwODY3MDE=",
    "stargazers_count": 18227,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/clauderic/dnd-kit"
  }
}
```

</details>
