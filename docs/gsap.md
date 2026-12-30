# GSAP

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[greensock/GSAP](https://github.com/greensock/GSAP)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 33385 |
| 评估时间 / Evaluated at | 2026-12-30T04:01:20.247971Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:12.505634Z |

## 中文

GSAP（GreenSock Animation Platform）是零依赖、框架无关的高性能 JavaScript 动画引擎与时间轴编排工具集，能够精确插值与驱动 CSS、SVG、Canvas、WebGL、React、Vue、运动路径、颜色及任意 JavaScript 对象属性。

依托高精度时间轴控制、`gsap.matchMedia()` 响应式与无障碍适配以及完整免费开放的插件生态（`ScrollTrigger`、`Flip`、`SplitText`、`MorphSVGPlugin`、`MotionPathPlugin`、`Draggable`、`Observer` 等），AI 编码智能体可以直接编写自包含 HTML/SVG/JS 模块生成交互动效演示，或结合无头浏览器抓帧渲染程序化视频。

### 主要功能

- **全目标属性插值与精确时间轴**：零外部依赖，统一驱动 DOM/CSS、SVG 图形、Canvas/WebGL 场景与通用 JS 对象，内置 `interpolate()`、`mapRange()` 等实用数学方法与丰富缓动曲线。
- **完整插件矩阵**：通过 `gsap.registerPlugin(...)` 按需注册滚动驱动（`ScrollTrigger`）、布局过渡（`Flip`）、文本拆分（`SplitText`）、SVG 变形（`MorphSVGPlugin`）、路径运动（`MotionPathPlugin`）、拖拽（`Draggable`）与跨设备事件归一化（`Observer`）。
- **多构建格式与 TypeScript 类型**：同时提供 ES 模块（`esm/`，如 `import { gsap, ScrollTrigger } from "gsap/all"`）、UMD 兼容包（`dist/`）、CDN 脚本及完整 TypeScript 声明文件（`types/index.d.ts`）。

### 环境要求

- 任意现代 Web 浏览器（可直接通过 CDN `<script>` 引入）或带 npm/打包器的 Node.js 前端开发环境（`npm install gsap`）。

### 使用限制

- 客户端 JavaScript 动画引擎本身不内置原生视频文件（MP4）编码器；若用于离线视频产出，需搭配无头浏览器与 FFmpeg 逐帧合成。
- 上游 README 声明包括原 Club GSAP 插件在内的整套工具集现已免费用于商业及非商业项目，但 GitHub API 的 `license_spdx` 字段为 `null`（采用 GreenSock 自有免费条款而非标准 OSI SPDX 标识），分发前应查阅官方许可说明。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在工程中运行 `npm install gsap`，或在独立 HTML 页面中引入 `https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js`。
2. 在代码中导入核心与所需插件，例如 `import gsap from "gsap"; import ScrollTrigger from "gsap/ScrollTrigger";`，并调用 `gsap.registerPlugin(ScrollTrigger);`。
3. 使用 `gsap.to()`、`gsap.fromTo()` 或 `gsap.timeline()` 编排多阶段动画，并通过 `gsap.matchMedia()` 适配响应式断点与减少动态效果偏好。

### 收录与来源

AI 任务用途已依据官方文档与包导出清单核对。Star 为 2026-12-30T04:01:12.505634Z 的 GitHub API 快照（33385），达到总量 ≥ 1,000 条件。

近期活动：[2026-11-04 · commit](https://github.com/greensock/GSAP/commit/5e6c35ff8eedea12d4f229129def635277d8b0f2)（`3.15.1` 版本提交）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/README.md)
- [全量 ESM 导出 / All exports (`esm/all.js`)](https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/esm/all.js)
- [包清单 / package.json](https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/package.json)
- [官方文档 / Official documentation](https://gsap.com/docs)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/greensock/GSAP)

## English

GSAP (GreenSock Animation Platform) is a zero-dependency, framework-agnostic JavaScript animation library and timeline sequencing engine capable of animating CSS, SVG, Canvas, WebGL, React, Vue, motion paths, and arbitrary JavaScript objects across major browsers.

With `gsap.matchMedia()` responsive/accessibility controls and its full suite of plugins (`ScrollTrigger`, `Flip`, `SplitText`, `MorphSVGPlugin`, `MotionPathPlugin`, `Draggable`, and `Observer`), GSAP gives developers and AI coding agents fine-grained timeline orchestration for interactive web motion and programmatic HTML5 animation scenes.

### Features

- **High-precision timeline and property engine**: Zero-dependency core with timelines, easings, snapping, modifiers, and utility helpers (`interpolate()`, `mapRange()`).
- **Bundled plugin ecosystem**: Includes `ScrollTrigger`, `Flip`, `SplitText`, `MorphSVGPlugin`, `MotionPathPlugin`, `Draggable`, and `Observer`, registered on demand via `gsap.registerPlugin(...)`.
- **ESM, UMD, CDN, and TypeScript support**: Ships ES modules (`esm/`), UMD bundles (`dist/`), JSDelivr CDN builds, and TypeScript definitions (`types/index.d.ts`).

### Requirements

- Any modern web browser (via CDN script tag or bundler) or a Node.js frontend build toolchain (`npm install gsap`).

### Limitations

- Runs as a client-side JavaScript animation engine without a built-in CLI video encoder; exporting offline MP4 files requires pairing with headless browser frame capture and FFmpeg.
- Upstream states that the entire GSAP toolset (including formerly paid bonus plugins) is free for commercial and non-commercial use, while GitHub API metadata reports `license_spdx: null` under GreenSock's custom terms; review upstream terms on `gsap.com` before redistributing.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Install via `npm install gsap` or load `https://cdn.jsdelivr.net/npm/gsap@3.15/dist/gsap.min.js` in an HTML page.
2. Import core and plugins (for example `import { gsap, ScrollTrigger, Flip } from "gsap/all";`) and register plugins with `gsap.registerPlugin(ScrollTrigger, Flip);`.
3. Author sequenced animations with `gsap.to()` or `gsap.timeline()` and wrap breakpoint or reduced-motion rules in `gsap.matchMedia()`.

### Review and sources

The documented AI task use was reviewed against the official README and `package.json`. The Star snapshot at 2026-12-30T04:01:12.505634Z records 33385 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-11-04 · commit](https://github.com/greensock/GSAP/commit/5e6c35ff8eedea12d4f229129def635277d8b0f2) (`3.15.1`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/README.md)
- [全量 ESM 导出 / All exports (`esm/all.js`)](https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/esm/all.js)
- [包清单 / package.json](https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/package.json)
- [官方文档 / Official documentation](https://gsap.com/docs)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/greensock/GSAP)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:01:20.247971Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "gsap",
    "name": "GSAP",
    "repository": "greensock/GSAP",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTA1MzMw",
    "category": "media",
    "summary": {
      "zh-CN": "零依赖框架无关的 JavaScript 动画与时间轴编排引擎，支持 CSS、SVG、Canvas 与 WebGL，内置 ScrollTrigger、Flip、SplitText 与 MorphSVG 等插件。",
      "en": "Zero-dependency framework-agnostic JavaScript animation and timeline engine for CSS, SVG, Canvas, and WebGL bundling ScrollTrigger, Flip, SplitText, MorphSVG, MotionPath, and TypeScript definitions."
    },
    "alternatives": [
      "anime",
      "motion"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:01:20.247971Z",
        "en": "2026-12-30T04:01:20.247971Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为开发者与 AI 编码智能体生成复杂网页交互动画、滚动叙事、SVG 变形与程序化 HTML5 动效场景提供零依赖、带完整 TypeScript 类型的时间轴与插件 API。",
        "en": "Provides a zero-dependency, typed timeline and plugin API (ScrollTrigger, Flip, SplitText, MorphSVG) that AI coding agents use to generate interactive web animations, scroll storytelling, and HTML5 motion graphics."
      },
      "source_url": "https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/greensock/GSAP/commit/5e6c35ff8eedea12d4f229129def635277d8b0f2",
        "occurred_at": "2026-11-04T00:56:17Z",
        "reviewed_at": "2026-12-30T04:01:20.247971Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的 3.15.1 版本代码提交，证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub 3.15.1 release commit establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/README.md"
      },
      {
        "title": "全量 ESM 导出 / All exports (esm/all.js)",
        "url": "https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/esm/all.js"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/greensock/GSAP/blob/5e6c35ff8eedea12d4f229129def635277d8b0f2/package.json"
      },
      {
        "title": "官方文档 / Official documentation",
        "url": "https://gsap.com/docs"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/greensock/GSAP"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "timeline-sequenced-js-animation",
        "scrolltrigger-scroll-driven-motion",
        "svg-morphing-and-motion-paths",
        "flip-layout-and-text-splitting"
      ],
      "inputs": [
        "source-code",
        "html-css",
        "svg-diagram"
      ],
      "outputs": [
        "html-css",
        "svg-diagram",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import gsap from \"gsap\"",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "greensock/GSAP",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1OTA1MzMw",
    "stargazers_count": 33385,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:12.505634Z",
    "source_url": "https://api.github.com/repos/greensock/GSAP"
  }
}
```

</details>
