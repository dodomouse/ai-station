# Konva.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[konvajs/konva](https://github.com/konvajs/konva)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 15598 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:29.319521Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:22.601299Z |

## 中文

Konva.js 是面向 Web 交互图形、设计编辑器、白板、流程图与标注工具的开源 HTML5 2D Canvas JavaScript/TypeScript 框架（README 声明采用 MIT 许可，无需许可密钥）。

它以场景图（`Stage` → `Layer` → 图形节点）组织 2D 画面，为每个图形赋予独立事件、拖拽、缩放旋转变换、动画、缓存与导出控制，便于开发者与编程智能体用结构化 JS/TS 代码生成可交互画布应用或通过 Node 后端导出图像。

### 主要功能

- 2D 场景图与交互控制：通过 `Konva.Stage`、`Konva.Layer` 与各类图形节点提供逐图形事件监听、拖拽（`draggable: true`）、变换控制框（Transformer）、图层缓存与动画能力。
- 多前端框架生态：除原生 ESM/UMD 调用外，官方生态提供 React（`react-konva`）、Vue（`vue-konva`）、Svelte（`svelte-konva`）与 Angular（`ng2-konva`）集成包。
- 服务端/无头后端入口：`package.json` 导出 `./canvas-backend`、`./skia-backend` 与 `./napi-backend` 子路径及完整 TypeScript 类型定义（`./lib/index.d.ts`）。

### 环境要求

- 浏览器端需要支持 ES2018 的现代桌面或移动浏览器。
- 模块化工程或服务端渲染场景需要 Node.js / npm 环境；使用 Node 画布后端时需配置对应的 canvas/skia/napi 运行依赖。

### 使用限制

- 浏览器原生开发者工具仅显示单个 `<canvas>` DOM 元素；如需检查内部节点树，需配合官方 `konva-devtool` 扩展或序列化场景检查。
- Konva 提供底层 2D 画布场景图引擎，不包含现成商用模板库与完整排版套件（README 说明完整商业编辑器 SDK Polotno 为独立商业产品）。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在前端或 TypeScript 工程中安装 `konva`（例如通过 npm 安装包 `konva`），并通过 `import Konva from 'konva'` 引入。
2. 创建挂载至 DOM 容器的 `new Konva.Stage({ container, width, height })` 与 `new Konva.Layer()`。
3. 向图层添加可拖拽或绑定事件的图形节点（如 `new Konva.Rect(...)`），并将图层加入 Stage 完成交互渲染或图像导出。

### 收录与来源

AI 时代任务可用性已依据官方 README 与 `package.json` 核对。Star 为 2026-12-30T04:01:22.601299Z 的 GitHub API 快照（15598），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-25 · commit](https://github.com/konvajs/konva/commit/2e31c02b71ee76f034e808897e91cc85721aeaad)（`update CHANGELOG for the next release`，近期亦发布 [10.14.0 release](https://github.com/konvajs/konva/releases/tag/10.14.0)）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/konvajs/konva/blob/2e31c02b71ee76f034e808897e91cc85721aeaad/README.md)
- [包配置清单 / package.json](https://github.com/konvajs/konva/blob/2e31c02b71ee76f034e808897e91cc85721aeaad/package.json)
- [官方网站与文档 / Official website](https://konvajs.org/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/konvajs/konva)

## English

Konva.js is an open-source HTML5 2D Canvas JavaScript and TypeScript framework for interactive web graphics, design editors, whiteboards, diagrams, annotations, and maps (stated as MIT-licensed in the upstream README with no license key required).

Its object-oriented scene graph (`Stage` → `Layer` → shapes) gives every shape independent event handling, drag-and-drop behavior, transforms, animations, caching, and export controls, allowing developers and coding agents to build interactive canvas editors or render scenes programmatically.

### Features

- Interactive 2D scene graph: manages stages, layers, and vector/image shapes with per-node events, `draggable` interactions, selection transformers, animations, caching, and export APIs.
- Multi-framework bindings: integrates directly as vanilla ESM/UMD or via official framework packages for React (`react-konva`), Vue (`vue-konva`), Svelte (`svelte-konva`), and Angular (`ng2-konva`).
- Typed exports and Node backends: ships TypeScript declarations (`./lib/index.d.ts`) and subpath exports for `./canvas-backend`, `./skia-backend`, and `./napi-backend` in `package.json`.

### Requirements

- Modern desktop or mobile browsers supporting ES2018 for client-side rendering.
- Node.js / npm when bundling as a module or running headless Node canvas/skia/napi backends.

### Limitations

- Standard browser DOM inspectors only show the outer `<canvas>` element; inspecting internal Konva nodes interactively requires the separate `konva-devtool` browser extension.
- Provides the 2D canvas engine and scene graph primitives rather than a turnkey commercial template editor (the maintainers' commercial Polotno SDK is separate).
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Add the `konva` package from npm and import it with `import Konva from 'konva'`.
2. Instantiate `new Konva.Stage({ container, width: 600, height: 400 })` and `new Konva.Layer()`.
3. Create shapes such as `new Konva.Rect({ ..., draggable: true })`, add them to the layer, and attach the layer to the stage.

### Review and sources

The documented AI-era task usability was reviewed against the official README and `package.json`. The Star snapshot at 2026-12-30T04:01:22.601299Z is 15598, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-25 · commit](https://github.com/konvajs/konva/commit/2e31c02b71ee76f034e808897e91cc85721aeaad) (`update CHANGELOG for the next release`, following [release 10.14.0](https://github.com/konvajs/konva/releases/tag/10.14.0)).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/konvajs/konva/blob/2e31c02b71ee76f034e808897e91cc85721aeaad/README.md)
- [包配置清单 / package.json](https://github.com/konvajs/konva/blob/2e31c02b71ee76f034e808897e91cc85721aeaad/package.json)
- [官方网站与文档 / Official website](https://konvajs.org/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/konvajs/konva)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:29.319521Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "konva",
    "name": "Konva.js",
    "aliases": {
      "en": [
        "Konva"
      ],
      "zh-CN": [
        "Konva"
      ]
    },
    "repository": "konvajs/konva",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTAxMTQ3Nw==",
    "category": "development",
    "summary": {
      "zh-CN": "面向在线设计编辑器、交互白板与流程图的 HTML5 2D Canvas JS/TS 场景图框架，提供图形事件、拖拽变换、动画导出、React/Vue/Svelte/Angular 生态绑定及 Node Skia/Canvas 后端。",
      "en": "HTML5 2D Canvas JavaScript/TypeScript scene-graph framework for design editors, whiteboards, and interactive diagrams with per-shape events, drag-and-drop transforms, animations, export controls, React/Vue/Svelte/Angular integrations, and Node canvas/skia backends."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:29.319521Z",
        "en": "2026-12-30T04:01:29.319521Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编程智能体可直接调用 Konva 的 TypeScript 场景图 API（Stage、Layer、图形拖拽与变换）构建可视化设计编辑器、交互白板、图像标注与流程图前端，或使用 Node 后端渲染导出。",
        "en": "Coding agents can script Konva's typed Stage/Layer scene-graph APIs to generate interactive canvas editors, whiteboards, image annotation tools, and diagrams in the browser or render scenes via Node backends."
      },
      "source_url": "https://github.com/konvajs/konva/blob/2e31c02b71ee76f034e808897e91cc85721aeaad/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/konvajs/konva/commit/2e31c02b71ee76f034e808897e91cc85721aeaad",
        "occurred_at": "2026-12-25T02:31:00Z",
        "reviewed_at": "2026-12-30T04:01:29.319521Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "更新下一版本 CHANGELOG 的仓库提交，证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "Commit updating CHANGELOG for the next release establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/konvajs/konva/blob/2e31c02b71ee76f034e808897e91cc85721aeaad/README.md"
      },
      {
        "title": "包配置清单 / package.json",
        "url": "https://github.com/konvajs/konva/blob/2e31c02b71ee76f034e808897e91cc85721aeaad/package.json"
      },
      {
        "title": "官方网站与文档 / Official website",
        "url": "https://konvajs.org/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/konvajs/konva"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "html5-2d-canvas-scene-graph",
        "interactive-whiteboard-and-design-editor",
        "shape-drag-drop-and-transform-controls",
        "canvas-animation-and-layer-caching",
        "node-skia-and-canvas-headless-rendering"
      ],
      "inputs": [
        "source-code",
        "json-yaml",
        "image",
        "browser-dom"
      ],
      "outputs": [
        "image",
        "json-yaml",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import Konva from 'konva'",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "konvajs/konva",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTAxMTQ3Nw==",
    "stargazers_count": 15598,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:22.601299Z",
    "source_url": "https://api.github.com/repos/konvajs/konva"
  }
}
```

</details>
