# Two.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[jonobr1/two.js](https://github.com/jonobr1/two.js)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 9251 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:29.319449Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:22.601299Z |

## 中文

Two.js 是面向现代浏览器的渲染后端无关（renderer-agnostic）2D 矢量绘图与动画库（MIT 许可），允许开发者用同一套场景图 API 在 **WebGL**、**Canvas2D** 与 **SVG** 三种上下文中绘制和驱动动画。

官方 README 专门提供面向编程智能体的提示规范（`Using two.js with AI agents`），仓库亦包含 TypeScript 类型定义（`src/two.d.ts`）、`AGENTS.md` 与 `skills` 目录，使智能体能够可靠地用 `two.make*` 构建图形分组并在 `update` 帧循环中更新位移、旋转、缩放或顶点属性。

### 主要功能

- 统一多渲染器 API：同一套 `Two` 实例与场景图对象可跨 SVG、Canvas2D 和 WebGL 渲染，并支持自定义裁剪构建以减小单渲染器包体积。
- 面向 AI 智能体的声明式场景图：通过 `two.makeCircle`、`two.makeRectangle`、`two.makeGroup` 与 `two.bind('update', ...)` 驱动逐帧动画，无需每帧销毁重建图形；支持 `two.dispose()` 清理资源（React 19+ 应用官方推荐搭配 `react-two.js`）。
- 安全净化 SVG 导入：`two.load()` 默认净化导入的 SVG（移除样式表与可执行内容，外部图片需显式开启选项），同时保留 `two.interpret()` 处理受信任的 DOM 节点。

### 环境要求

- 支持 SVG、Canvas2D 或 WebGL 的现代浏览器环境（可直接通过 `<script>` / CDN 加载 `two.min.js`）。
- 通过 npm（`npm install --save two.js`）集成或执行自定义构建（`node ./utils/build`）时需安装 Node.js。

### 使用限制

- Two.js 是浏览器 2D 矢量与帧循环绘图引擎，不直接内置离线 MP4 视频编码器；如需导出视频需配合无头浏览器抓帧工具。
- `two.load()` 会出于安全原因剥离 SVG 中的样式表与动态内容，复杂外部样式 SVG 需按上游导入契约调整。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在工程中运行 `npm install --save two.js`，或在单文件 HTML 中直接引入 CDN 构建 `https://cdn.jsdelivr.net/npm/two.js@0.8/build/two.min.js`。
2. 创建并挂载实例 `const two = new Two({ fullscreen: true, autostart: true }).appendTo(document.body)`，使用 `two.make*` 与 `two.makeGroup` 组织几何图形。
3. 通过 `two.bind('update', (frameCount, timeDelta) => { ... })` 修改 `translation`、`rotation`、`scale` 或顶点实现平滑动画，并在卸载时调用 `two.dispose()`。

### 收录与来源

AI 时代任务可用性已依据官方 README（含 AI 智能体调用章节）与 `package.json` 核对。Star 为 2026-12-30T04:01:22.601299Z 的 GitHub API 快照（9251），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/jonobr1/two.js/commit/453776897ccc4514f4da5f0add186cd19f8dcc33)（`Measure headless text with its canvas renderer (#1051)`，近期亦发布 [v0.8.26 release](https://github.com/jonobr1/two.js/releases/tag/v0.8.26)）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/jonobr1/two.js/blob/453776897ccc4514f4da5f0add186cd19f8dcc33/README.md)
- [包配置清单 / package.json](https://github.com/jonobr1/two.js/blob/453776897ccc4514f4da5f0add186cd19f8dcc33/package.json)
- [官方文档 / Official documentation](https://two.js.org/docs/two/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/jonobr1/two.js)

## English

Two.js is an MIT-licensed, renderer-agnostic 2D drawing and motion-graphics API for modern browsers that renders a unified scenegraph across **WebGL**, **Canvas2D**, and **SVG** contexts.

Its README includes dedicated instructions for coding agents (`Using two.js with AI agents`), alongside TypeScript declarations (`src/two.d.ts`), `AGENTS.md`, and a `skills` directory, enabling AI agents to generate self-contained 2D vector scenes and frame-loop animations via `two.make*` and `two.bind('update', ...)`.

### Features

- Renderer-agnostic 2D scenegraph: renders the same shapes, groups, and transforms across WebGL, Canvas2D, and SVG, with optional custom builds (`node ./utils/build`) to strip unused renderers.
- Coding-agent-friendly animation loop: mutates `translation`, `rotation`, `scale`, or vertices inside `two.bind('update', (frameCount, timeDelta) => ...)` without recreating shapes every frame, with `two.dispose()` lifecycle cleanup and a companion `react-two.js` package for React 19+.
- Sanitized SVG loading: `two.load()` imports sanitized SVG assets (removing stylesheets and active content, gating external images behind an explicit option), while `two.interpret()` accepts trusted DOM nodes.

### Requirements

- A modern browser supporting SVG, Canvas2D, or WebGL (usable directly via a `<script>` tag or CDN bundle).
- Node.js / npm when installing `two.js` as a module (`npm install --save two.js`) or building custom renderer bundles.

### Limitations

- Operates as a browser 2D rendering library rather than a standalone offline MP4 CLI encoder.
- `two.load()` strips `<style>` stylesheets and active content by design for security; external SVG styling must follow the upstream SVG import contract.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install via `npm install --save two.js` or include `https://cdn.jsdelivr.net/npm/two.js@0.8/build/two.min.js` in an HTML file.
2. Create an instance with `const two = new Two({ fullscreen: true, autostart: true }).appendTo(document.body)` and construct shapes/groups using `two.makeCircle`, `two.makeRectangle`, and `two.makeGroup`.
3. Drive animation in `two.bind('update', (frameCount, timeDelta) => { ... })` and call `two.dispose()` when unmounting.

### Review and sources

The documented AI-era task usability was reviewed against the official README (including its AI-agent prompt section) and `package.json`. The Star snapshot at 2026-12-30T04:01:22.601299Z is 9251, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/jonobr1/two.js/commit/453776897ccc4514f4da5f0add186cd19f8dcc33) (`Measure headless text with its canvas renderer (#1051)`, following [release v0.8.26](https://github.com/jonobr1/two.js/releases/tag/v0.8.26)).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/jonobr1/two.js/blob/453776897ccc4514f4da5f0add186cd19f8dcc33/README.md)
- [包配置清单 / package.json](https://github.com/jonobr1/two.js/blob/453776897ccc4514f4da5f0add186cd19f8dcc33/package.json)
- [官方文档 / Official documentation](https://two.js.org/docs/two/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/jonobr1/two.js)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:29.319449Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "two-js",
    "name": "Two.js",
    "repository": "jonobr1/two.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1Njk0OTM3",
    "category": "media",
    "summary": {
      "zh-CN": "渲染器无关的浏览器 2D 矢量绘图与帧循环动画 JS/TS 库，统一支持 WebGL、Canvas2D 与 SVG 场景图渲染、安全 SVG 导入及面向编程智能体的动画生成工作流。",
      "en": "Renderer-agnostic 2D vector drawing and animation JavaScript/TypeScript library unifying WebGL, Canvas2D, and SVG scenegraph rendering with sanitized SVG import and coding-agent prompt guidance."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:29.319449Z",
        "en": "2026-12-30T04:01:29.319449Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "官方内置编程智能体提示模板与 TypeScript 类型定义，供智能体直接编写跨 WebGL/Canvas2D/SVG 的单文件或模块化 2D 矢量动画与数据可视化页面。",
        "en": "Ships official coding-agent prompt instructions and TypeScript definitions so AI agents can generate standalone or modular 2D vector graphics and animations across WebGL, Canvas2D, and SVG."
      },
      "source_url": "https://github.com/jonobr1/two.js/blob/453776897ccc4514f4da5f0add186cd19f8dcc33/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/jonobr1/two.js/commit/453776897ccc4514f4da5f0add186cd19f8dcc33",
        "occurred_at": "2026-12-29T06:21:49Z",
        "reviewed_at": "2026-12-30T04:01:29.319449Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "支持无头环境下通过 Canvas 渲染器测量文本的提交（#1051），证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "Commit #1051 adding headless text measurement via the canvas renderer establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/jonobr1/two.js/blob/453776897ccc4514f4da5f0add186cd19f8dcc33/README.md"
      },
      {
        "title": "包配置清单 / package.json",
        "url": "https://github.com/jonobr1/two.js/blob/453776897ccc4514f4da5f0add186cd19f8dcc33/package.json"
      },
      {
        "title": "官方文档 / Official documentation",
        "url": "https://two.js.org/docs/two/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/jonobr1/two.js"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "renderer-agnostic-2d-vector-drawing",
        "webgl-canvas2d-and-svg-scenegraph-rendering",
        "frame-loop-2d-motion-graphics",
        "sanitized-svg-import-and-dom-interpretation"
      ],
      "inputs": [
        "source-code",
        "svg-diagram",
        "html-css"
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
      "callable_entrypoint": "new Two({ fullscreen: true, autostart: true })",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "jonobr1/two.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1Njk0OTM3",
    "stargazers_count": 9251,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:22.601299Z",
    "source_url": "https://api.github.com/repos/jonobr1/two.js"
  }
}
```

</details>
