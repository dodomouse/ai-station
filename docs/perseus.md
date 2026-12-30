# Perseus

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Khan/perseus](https://github.com/Khan/perseus)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1609 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343527Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

`Perseus` 是可汗学院（Khan Academy）采用 MIT 许可开源的交互式练习题编辑器、渲染器与自动判分系统（TypeScript / React Monorepo），用于加载 Perseus 结构化题目格式、向学习者呈现交互式答题控件，并对作答结果进行即时判分。

在 AI 编码智能体构建在线教育测评应用、交互式数理练习题库前端或将大模型生成的结构化练习题渲染为可作答与可自动批改界面时，可基于其发布的 `@khanacademy/perseus`、`@khanacademy/perseus-editor` 与 `@khanacademy/perseus-linter` 等 npm 子包，或参考其 Storybook 组件工作台进行集成开发。

### 主要功能

- **交互式题目渲染与自动判分（`@khanacademy/perseus`）**：接收 Perseus 格式的结构化练习题数据，渲染交互式题干与答题组件（Widgets），处理用户输入并计算作答评分结果。
- **题目可视化编辑与内容校验（`@khanacademy/perseus-editor` / `@khanacademy/perseus-linter`）**：通过 `pnpm` + `changesets` 管理的 Monorepo（`packages/`）同步发布题目编辑器与内容规范静态检查包，底层基于 React 与 Khan Academy Wonder Blocks 设计系统（`@khanacademy/wonder-blocks-*`）。
- **Storybook 交互演练场与浏览器级测试**：内置 Storybook 10 组件画廊（`pnpm storybook`，含无障碍 `@storybook/addon-a11y`、文档与 `@storybook/addon-mcp` 插件）以及 Playwright 真实浏览器组件测试（`pnpm pw` / `pnpm pw:ci`），覆盖样式、焦点顺序与拖拽交互验证。

### 环境要求

- **作为 npm 包集成**：需要支持现代浏览器与 React 的前端应用构建环境（安装 `@khanacademy/perseus` 等公开包）。
- **本地开发上游 Monorepo**：需要 `pnpm` 与 Node.js（注：仓库 README “Prerequisites” 章节仍写有 Node.js v20，而根目录 `package.json` 的 `engines.node` 已声明为 `^24.18.0`，本地开发时应以 `package.json` 引擎约束为准）；运行浏览器测试前需执行 `pnpm exec playwright install chromium`。

### 使用限制

- 专注于前端 Perseus 题目格式的渲染、编辑、内容校验与作答判分，本身不包含用户账号认证、学习进度持久化或完整 LMS 后端服务。
- 上游 README 中部分协作与发版说明指向 Khan Academy 内部工具或文档（如 Confluence 链接、`ka-clone`、`git pr` / `git land` 扩展），外部开发者在本地应使用标准 `git clone`、`pnpm install`、`pnpm storybook` 与 `pnpm test` 工作流。
- 本次为文档复核，未安装或运行上游项目。所引提交与发行版仅证明复核窗口内仓库存在维护活动，不代表运行验证。许可不作为本次准入条件。

### 开始使用

1. 在已有 React 教育前端项目中按需安装 `@khanacademy/perseus`（以及编辑端 `@khanacademy/perseus-editor`、校验端 `@khanacademy/perseus-linter`），或克隆 `Khan/perseus` 仓库并运行 `pnpm install`。
2. 在克隆的仓库根目录执行 `pnpm storybook` 启动交互式组件与题型演练场，或在线访问官方演示页 `https://khan.github.io/perseus/`。
3. 开发或修改题型组件时，可使用 `pnpm tsc -w`、`pnpm test`、`pnpm lint` 以及安装 Chromium 后的 `pnpm pw:ci` 进行类型与浏览器交互检查。

### 收录与来源

AI 任务用途已依据官方 README、根目录 `package.json` 与已发布的 npm 包版本标签核对。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（1609），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/Khan/perseus/commit/c2eb4e26fec5f4936d266d25a32660af49767521)（`Leave // comments out of the core Perseus item types (#4667)`）及 [`@khanacademy/perseus@96.0.1` Release](https://github.com/Khan/perseus/releases/tag/%40khanacademy/perseus%4096.0.1)（2026-12-09）。

本次为文档复核，未安装或运行上游项目。所引提交与发行版仅作为窗口内活动证据，不代表实机运行验证。许可不作为本次准入条件（仓库采用 MIT 许可）。

- [官方 README / Official README](https://github.com/Khan/perseus/blob/c2eb4e26fec5f4936d266d25a32660af49767521/README.md)
- [包清单 / package.json](https://github.com/Khan/perseus/blob/c2eb4e26fec5f4936d266d25a32660af49767521/package.json)
- [最新核心包发行版 / `@khanacademy/perseus@96.0.1`](https://github.com/Khan/perseus/releases/tag/%40khanacademy/perseus%4096.0.1)
- [在线演示站点 / Online demo](https://khan.github.io/perseus/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Khan/perseus)

## English

`Perseus` is Khan Academy's MIT-licensed TypeScript/React exercise question editor, interactive problem renderer, and learner-response grading system, maintained as a multi-package `pnpm` monorepo publishing `@khanacademy/perseus`, `@khanacademy/perseus-editor`, and `@khanacademy/perseus-linter`.

AI coding agents and educational platform developers building interactive STEM assessments, AI-generated quiz frontends, or rich client-side grading experiences can consume the `@khanacademy/perseus` package family to author, lint, render, and score structured Perseus exercise items.

### Features

- **Interactive exercise rendering and grading (`@khanacademy/perseus`)**: Loads structured Perseus problem definitions, presents interactive widgets to learners, captures manipulation and input state, and grades learner work.
- **Authoring editor and content linter (`@khanacademy/perseus-editor` / `@khanacademy/perseus-linter`)**: Ships modular authoring and content-validation npm packages from `packages/` using `changesets`, built on React and Khan Academy's Wonder Blocks component library (`@khanacademy/wonder-blocks-*`).
- **Storybook component playground and browser testing**: Provides a Storybook 10 interactive widget gallery (`pnpm storybook`, including `@storybook/addon-a11y`, docs, and `@storybook/addon-mcp`) alongside Playwright real-browser component tests (`pnpm pw` / `pnpm pw:ci`) covering CSS layout, focus order, and drag-and-drop widgets.

### Requirements

- **Consuming via npm**: A React web application environment installing `@khanacademy/perseus` (and optionally `@khanacademy/perseus-editor` or `@khanacademy/perseus-linter`).
- **Developing the monorepo from source**: Requires `pnpm` and Node.js (note: while the README "Prerequisites" bullet still lists Node.js v20, the root `package.json` `engines.node` field specifies `^24.18.0`); running browser specs requires `pnpm exec playwright install chromium`.

### Limitations

- Scoped to frontend React rendering, authoring, linting, and grading of Perseus-format items; it does not include backend LMS persistence, user authentication, or course scheduling.
- Parts of the upstream developer README reference Khan Academy-internal Confluence pages and Git helper aliases (`ka-clone`, `git pr`, `git land`), whereas external contributors use standard `git clone`, `pnpm install`, `pnpm storybook`, and `pnpm test`.
- This is a documentation review; the upstream software was not installed or run. Cited commits and releases establish activity within the review window, not runtime validation. Licensing is not an admission criterion.

### Getting started

1. Add `@khanacademy/perseus` (plus `@khanacademy/perseus-editor` or `@khanacademy/perseus-linter` as needed) to a React application, or clone `Khan/perseus` and run `pnpm install`.
2. Explore interactive widgets locally by running `pnpm storybook` or visit the hosted showcase at `https://khan.github.io/perseus/`.
3. Validate changes in the monorepo with `pnpm tsc -w`, `pnpm test`, `pnpm lint`, and `pnpm pw:ci` (after installing Playwright Chromium).

### Review and sources

The documented AI task use was reviewed against the official README, root `package.json`, and published npm release tags. The Star snapshot at 2026-12-30T05:34:14.618574Z records 1609 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/Khan/perseus/commit/c2eb4e26fec5f4936d266d25a32660af49767521) (`Leave // comments out of the core Perseus item types (#4667)`) and [`@khanacademy/perseus@96.0.1`](https://github.com/Khan/perseus/releases/tag/%40khanacademy/perseus%4096.0.1) (2026-12-09).

This is a documentation review; the upstream software was not installed or run. The cited commit and release establish activity within the review window, not runtime validation. Licensing is not an admission criterion (MIT licensed).

- [官方 README / Official README](https://github.com/Khan/perseus/blob/c2eb4e26fec5f4936d266d25a32660af49767521/README.md)
- [包清单 / package.json](https://github.com/Khan/perseus/blob/c2eb4e26fec5f4936d266d25a32660af49767521/package.json)
- [最新核心包发行版 / `@khanacademy/perseus@96.0.1`](https://github.com/Khan/perseus/releases/tag/%40khanacademy/perseus%4096.0.1)
- [在线演示站点 / Online demo](https://khan.github.io/perseus/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/Khan/perseus)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343527Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "perseus",
    "name": "Perseus",
    "aliases": {
      "zh-CN": [
        "可汗学院练习渲染器"
      ],
      "en": [
        "@khanacademy/perseus",
        "Khan Academy Perseus"
      ]
    },
    "repository": "Khan/perseus",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3ODI3MzEw",
    "category": "development",
    "summary": {
      "zh-CN": "Khan Academy 采用 MIT 许可开源的 TypeScript/React 交互式练习题编辑器、渲染器与自动判分套件（`@khanacademy/perseus` Monorepo），支持结构化题型交互作答、内容校验与即时评分。",
      "en": "Khan Academy's MIT-licensed TypeScript/React exercise question editor, interactive widget renderer, content linter, and client-side grading monorepo (`@khanacademy/perseus`)."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343527Z",
        "en": "2026-12-30T05:34:22.343527Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体与智能辅导系统渲染结构化交互式练习题、校验题目规范及执行前端即时自动判分提供成熟的 TypeScript/React 组件库（`@khanacademy/perseus` 系列包）。",
        "en": "Provides production TypeScript/React packages (`@khanacademy/perseus`, `@khanacademy/perseus-editor`, `@khanacademy/perseus-linter`) for AI coding agents and tutoring platforms to author, validate, render, and grade interactive exercises."
      },
      "source_url": "https://github.com/Khan/perseus/blob/c2eb4e26fec5f4936d266d25a32660af49767521/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Khan/perseus/commit/c2eb4e26fec5f4936d266d25a32660af49767521",
        "occurred_at": "2026-12-29T23:53:18Z",
        "reviewed_at": "2026-12-30T05:34:22.343527Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的仓库提交，证明近 3 个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub commit establishes repository activity within the three-calendar-month review window; it does not constitute runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/Khan/perseus/blob/c2eb4e26fec5f4936d266d25a32660af49767521/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/Khan/perseus/blob/c2eb4e26fec5f4936d266d25a32660af49767521/package.json"
      },
      {
        "title": "最新核心包发行版 / @khanacademy/perseus@96.0.1",
        "url": "https://github.com/Khan/perseus/releases/tag/%40khanacademy/perseus%4096.0.1"
      },
      {
        "title": "在线演示站点 / Online demo",
        "url": "https://khan.github.io/perseus/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/Khan/perseus"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk",
        "web-ui"
      ],
      "capabilities": [
        "interactive-exercise-question-rendering",
        "learner-response-grading-and-feedback",
        "perseus-item-authoring-editor",
        "exercise-content-linting-and-validation"
      ],
      "inputs": [
        "json-yaml",
        "source-code"
      ],
      "outputs": [
        "html-css",
        "browser-dom",
        "json-yaml"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import * as Perseus from '@khanacademy/perseus'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "Khan/perseus",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3ODI3MzEw",
    "stargazers_count": 1609,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/Khan/perseus"
  }
}
```

</details>
