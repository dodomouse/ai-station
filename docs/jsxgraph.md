# JSXGraph

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[jsxgraph/jsxgraph](https://github.com/jsxgraph/jsxgraph)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1540 |
| 评估时间 / Evaluated at | 2026-12-30T05:34:22.343524Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T05:34:14.618574Z |

## 中文

`JSXGraph` 是由德国拜罗伊特大学（University of Bayreuth）数学及其教学法教席与数字技术移动学习中心开发的跨浏览器交互式数学可视化 JavaScript 库（采用 `MIT OR LGPL-3.0-or-later` 双重许可），用于在网页中构建动态平面几何、函数图像绘制、统计图表与数据可视化。

AI 编码智能体在生成可交互的 HTML 数学/物理教学课件、在线几何探究画板或 STEM 题库可视化组件时，无需依赖任何重型前端运行时库或浏览器插件，即可直接引入 `jsxgraph`（或单文件 CDN `jsxgraphcore.js` + `jsxgraph.css`），通过 `JXG.JSXGraph.initBoard` 与 `board.create` 编写可拖拽、支持多点触控的动态数学图板。

### 主要功能

- **零外部依赖的跨浏览器几何与函数绘图引擎**：完全使用原生 JavaScript 实现，无第三方运行时依赖，支持 SVG 与 HTML5 Canvas（以及旧版 VML）渲染后端，并原生支持移动端与平板多点触控（Multi-touch）事件。
- **简洁的声明式图元与画板 API**：通过 `JXG.JSXGraph.initBoard('jxgbox', {boundingbox: [-8, 8, 8, -8]})` 初始化坐标画板，使用 `board.create('point', [1, 3], {name: 'point'})` 等接口创建联动几何对象、函数曲线与数据图表。
- **ES Module / TypeScript 类型支持与教学平台集成**：`package.json` 同时导出 ES Module（`./src/index.js`）、TypeScript 类型声明（`./src/index.d.ts`）与预构建脚本（`./distrib/jsxgraphcore.js` 与调试版 `jsxgraphsrc.js`），仓库顶层包含 `llms.txt`、`JSXCompressor`、`extensions/`，并在生态中提供 Moodle 滤镜插件（`moodle-filter_jsxgraph`）。

### 环境要求

- **前端运行环境**：支持 SVG 或 HTML5 Canvas 的现代桌面与移动端 Web 浏览器；可通过 `npm install jsxgraph` 引入模块，或通过 jsDelivr / cdnjs 加载 `distrib/jsxgraphcore.js` 与 `distrib/jsxgraph.css`。
- **源码构建环境**：克隆仓库后在根目录执行 `npm install` 与 `npm run buildCore` 可在 `distrib/` 下生成 `jsxgraphsrc.js` 与压缩版 `jsxgraphcore.js`（开发校验依赖包含 `eslint >= 10.15.0` 等开发工具）。

### 使用限制

- 面向浏览器 DOM、SVG 与 Canvas 的交互式前端可视化库，需在浏览器宿主环境中渲染画板，并非服务端命令行静态图片渲染工具。
- 若需导入或解析外部专用几何文件格式，官方 README 指出需在核心库之外按需加载对应的文件读取器（file readers）。
- 仓库提供 `MIT OR LGPL-3.0-or-later` 双许可（GitHub 元数据记录 `LGPL-3.0`，仓库根目录同时附有 `LICENSE.MIT` 与 `LICENSE.LGPL`），二次分发时需按所选许可证保留相应声明。
- 本次为文档复核，未安装或运行上游项目。所引提交与发行版仅证明复核窗口内仓库存在维护活动，不代表运行验证。许可不作为本次准入条件。

### 开始使用

1. 在 Web 工程中安装 `npm install jsxgraph` 并通过 `import JXG from 'jsxgraph'` 引入，或在 HTML 页面头部通过 CDN 引入 `jsxgraph.css` 与 `jsxgraphcore.js`。
2. 在页面中放置容器 `<div id="jxgbox" class="jxgbox" style="max-width:800px; aspect-ratio: 1/1;"></div>`。
3. 调用 `JXG.JSXGraph.initBoard('jxgbox', {boundingbox: [-8, 8, 8, -8]})` 初始化画板，并使用 `board.create(...)` 添加点、线、函数曲线等交互图元；更多示例可参考 [JSXGraph API 文档](https://jsxgraph.org/docs/) 与示例库。

### 收录与来源

AI 任务用途已依据官方 README、`package.json` 与仓库目录结构核对。Star 为 2026-12-30T05:34:14.618574Z 的 GitHub API 快照（1540），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/jsxgraph/jsxgraph/commit/9cc70cd0554aace8a1b188aec424f23ca39d2348)（`Merge pull request #1022 from ibrahimmahafza/fix/remove-object-view3d…`）及 [v1.14.4 Release](https://github.com/jsxgraph/jsxgraph/releases/tag/v1.14.4)（2026-12-04）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/README.md)
- [包清单 / package.json](https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/package.json)
- [构建脚本 / Makefile](https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/Makefile)
- [官方网站 / Official website](https://jsxgraph.org/)
- [API 参考文档 / API reference](https://jsxgraph.org/docs/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/jsxgraph/jsxgraph)

## English

`JSXGraph` (`jsxgraph`) is a zero-dependency, cross-browser JavaScript library—dual-licensed under `MIT OR LGPL-3.0-or-later` and developed at the University of Bayreuth—for interactive dynamic geometry, function plotting, charting, and math data visualization on the web.

AI coding agents and developers creating interactive HTML math lessons, dynamic geometry worksheets, or browser-based STEM widgets can embed `jsxgraph` via ES modules (`import JXG from 'jsxgraph'`) or a single CDN script (`jsxgraphcore.js` + `jsxgraph.css`) and construct multi-touch interactive boards with `JXG.JSXGraph.initBoard` and `board.create`.

### Features

- **Zero-dependency SVG and Canvas math engine**: Implemented purely in JavaScript with no external runtime library or browser plugin dependencies, rendering via SVG or HTML5 Canvas (plus legacy VML) with native multi-touch support across desktop and mobile browsers.
- **Declarative board and geometric construction API**: Initialize coordinate boards with `JXG.JSXGraph.initBoard('jxgbox', {boundingbox: [-8, 8, 8, -8]})` and construct interactive points, geometric constraints, function curves, and charts via `board.create(...)`.
- **ESM, TypeScript declarations, and LMS integration**: `package.json` exports ES modules (`./src/index.js`), TypeScript typings (`./src/index.d.ts`), and prebuilt bundles (`./distrib/jsxgraphcore.js` and unminified `jsxgraphsrc.js`), alongside `llms.txt`, `JSXCompressor`, `extensions/`, and an official Moodle filter (`moodle-filter_jsxgraph`).

### Requirements

- **Runtime**: Any modern web browser supporting SVG or HTML5 Canvas, consuming `jsxgraph` via npm or CDN (`distrib/jsxgraphcore.js` and `distrib/jsxgraph.css`).
- **Building from source**: Node.js and npm (`npm install` followed by `npm run buildCore` outputs `jsxgraphsrc.js` and `jsxgraphcore.js` into `distrib/`).

### Limitations

- Designed for in-browser DOM/SVG/Canvas interactive rendering rather than standalone headless CLI image plotting.
- Parsing external third-party geometry file formats requires including the corresponding optional file-reader scripts alongside `jsxgraphcore.js`.
- Distributed under `(MIT OR LGPL-3.0-or-later)` (`LICENSE.MIT` and `LICENSE.LGPL` in the repository root; GitHub metadata lists `LGPL-3.0`), so redistributions should comply with the chosen license option.
- This is a documentation review; the upstream software was not installed or run. Cited commits and releases establish activity within the review window, not runtime validation. Licensing is not an admission criterion.

### Getting started

1. Install the package via `npm install jsxgraph` (`import JXG from 'jsxgraph'`) or link `jsxgraph.css` and `jsxgraphcore.js` from jsDelivr in an HTML file.
2. Add a board container element such as `<div id="jxgbox" class="jxgbox" style="max-width:800px; aspect-ratio: 1/1;"></div>`.
3. Initialize the board with `JXG.JSXGraph.initBoard('jxgbox', {boundingbox: [-8, 8, 8, -8]})` and add interactive elements using `board.create('point', [1, 3], {name: 'point'})`; see the [API reference](https://jsxgraph.org/docs/) and wiki tutorials for advanced constructions.

### Review and sources

The documented AI task use was reviewed against the official README, `package.json`, and repository layout. The Star snapshot at 2026-12-30T05:34:14.618574Z records 1540 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/jsxgraph/jsxgraph/commit/9cc70cd0554aace8a1b188aec424f23ca39d2348) (`Merge pull request #1022 from ibrahimmahafza/fix/remove-object-view3d…`) and [release v1.14.4](https://github.com/jsxgraph/jsxgraph/releases/tag/v1.14.4) (2026-12-04).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/README.md)
- [包清单 / package.json](https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/package.json)
- [构建脚本 / Makefile](https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/Makefile)
- [官方网站 / Official website](https://jsxgraph.org/)
- [API 参考文档 / API reference](https://jsxgraph.org/docs/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/jsxgraph/jsxgraph)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T05:34:22.343524Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "jsxgraph",
    "name": "JSXGraph",
    "repository": "jsxgraph/jsxgraph",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NTI4Nzcw",
    "category": "development",
    "summary": {
      "zh-CN": "零外部依赖的跨浏览器交互式几何、函数绘图与数学数据可视化 JavaScript/TypeScript 库（MIT/LGPL-3.0 双许可），支持 SVG/Canvas 渲染与多点触控交互画板。",
      "en": "Zero-dependency cross-browser JavaScript/TypeScript library (`jsxgraph`, MIT/LGPL-3.0) for interactive dynamic geometry, function plotting, charting, and multi-touch SVG/Canvas math visualizations."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T05:34:22.343524Z",
        "en": "2026-12-30T05:34:22.343524Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体生成单页 HTML 互动数学课件、动态平面几何探究画板及函数图像可视化提供零外部依赖的 JavaScript/TypeScript 模块与 CDN 入口（仓库自带 `llms.txt`）。",
        "en": "Gives AI coding agents a zero-dependency JavaScript/TypeScript SDK and single-script CDN bundle (with an upstream `llms.txt`) to generate interactive HTML geometry boards, function plots, and STEM visualizations."
      },
      "source_url": "https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/jsxgraph/jsxgraph/commit/9cc70cd0554aace8a1b188aec424f23ca39d2348",
        "occurred_at": "2026-12-29T21:43:01Z",
        "reviewed_at": "2026-12-30T05:34:22.343524Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的仓库合并提交，证明近 3 个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub merge commit establishes repository activity within the three-calendar-month review window; it does not constitute runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/jsxgraph/jsxgraph/blob/9cc70cd0554aace8a1b188aec424f23ca39d2348/package.json"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://jsxgraph.org/"
      },
      {
        "title": "API 参考文档 / API reference",
        "url": "https://jsxgraph.org/docs/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/jsxgraph/jsxgraph"
      }
    ],
    "ai_profile": {
      "subdomain": "diagrams-visualization",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "interactive-dynamic-geometry-board",
        "browser-function-plotting-and-charting",
        "svg-and-canvas-math-visualization",
        "multi-touch-embeddable-stem-diagrams"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "svg-diagram",
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import JXG from 'jsxgraph'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "jsxgraph/jsxgraph",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0NTI4Nzcw",
    "stargazers_count": 1540,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T05:34:14.618574Z",
    "source_url": "https://api.github.com/repos/jsxgraph/jsxgraph"
  }
}
```

</details>
