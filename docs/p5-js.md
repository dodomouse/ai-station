# p5.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[processing/p5.js](https://github.com/processing/p5.js)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 24609 |
| 评估时间 / Evaluated at | 2026-12-25T07:38:00Z |

## 中文

p5.js 是基于 Processing 理念的免费开源（LGPL-2.1 许可）客户端 JavaScript 创意编程库，支持在浏览器中编写 2D、WebGL 与 WebGPU 程序化草图及生成式动画。

它帮助开发者与编程智能体（如 Codex、Gemini）完成生成式图形、物理与算法模拟、数据动态可视化及音视觉作品创作：智能体可直接输出包含 `setup()` 与 `draw()` 生命周期的独立 HTML/JS 草图，使用内置 `saveGif()` 导出 GIF，或结合无头浏览器与 FFmpeg 捕获确定性帧序列并渲染为 MP4。

### 主要功能

- 简洁草图模型：通过 `setup()` 与 `draw()` 循环编写 2D、WebGL 与 WebGPU 画布动画，易于编程智能体生成、调试与修改。
- 生成式与交互视觉：内置几何绘制、变换、噪声、像素操作、颜色及交互事件 API，适合程序化艺术、模拟演示与数据动画。
- 灵活接入方式：支持 `npm install p5` 或在单文件 HTML 中直接引入 p5.js，无需付费 API 或云端依赖。
- 多格式导出路径：浏览器内可直接预览交互动画或调用 `saveGif()` 导出 GIF，离线 MP4/PNG 序列可通过无头 Chromium 抓帧配合 FFmpeg 合成。

### 环境要求

- 现代浏览器运行环境或 Node.js 前端打包工具（如 Vite）。
- 如需离线导出 MP4 视频，需配合无头浏览器（如 Playwright / Chromium）与 FFmpeg。

### 使用限制

- 定位为浏览器端创意编程画布库，而非时间轴非编软件或命令行视频编码器；离线导出确定性 MP4 需要自行驱动帧步进并使用 `saveGif()` 或无头浏览器 + FFmpeg 抓帧编码。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 运行 `npm install p5` 安装依赖，或在独立 HTML 页面中通过脚本/CDN 引入 p5.js。
2. 编写包含 `setup()`（画布初始化）与 `draw()`（逐帧绘制）的草图代码，在浏览器中打开查看实时动画。
3. 如需导出动图或视频，调用 `saveGif()` 生成 GIF，或在无头 Chromium 中按帧捕获并通过 FFmpeg 编码为 MP4。

### 收录与来源

AI 时代任务可用性已依据官方 README、发布记录与 GitHub 仓库信息核对。Star 为 2026-12-25T07:37:00Z 的 GitHub API 快照，数值 24609，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-12-21 · commit](https://github.com/processing/p5.js/commit/05375dd40876692195b4dbf3fe2f6eea6508b733)（合并 PR #9489，近期版本 [v2.4.0 release](https://github.com/processing/p5.js/releases/tag/v2.4.0)）。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明窗口内活动，不代表实机验证。许可不作为准入条件（上游采用 LGPL-2.1 许可）。

- [Official README](https://github.com/processing/p5.js/blob/main/README.md)
- [Official website](http://p5js.org/)
- [Release v2.4.0](https://github.com/processing/p5.js/releases/tag/v2.4.0)

## English

p5.js is a free, open-source (LGPL-2.1-licensed) client-side JavaScript creative-coding library built on the principles of Processing for programmatic 2D, WebGL, and WebGPU sketches and generative animations.

It helps developers and coding agents (such as Codex and Gemini) author generative graphics, algorithmic simulations, data animations, and audio-visual pieces: agents can generate self-contained HTML/JS sketches using `setup()` and `draw()`, export GIFs with `saveGif()`, or capture deterministic frame sequences to MP4 via a headless browser and FFmpeg.

### Features

- Sketch lifecycle API: `setup()` and `draw()` provide a concise, idiomatic structure for 2D, WebGL, and WebGPU canvas animations that coding agents can easily generate and iterate on.
- Generative and procedural graphics: includes drawing primitives, transformations, noise, pixel manipulation, typography, and interactive input handling.
- Lightweight integration: usable via `npm install p5` or standalone HTML sketches without paid cloud APIs.
- Export options: runs interactively in the browser, supports `saveGif()` for GIF output, and pairs with headless Chromium and FFmpeg for PNG frame sequences or MP4 video export.

### Requirements

- A modern web browser or a Node.js bundler environment.
- Headless Chromium (e.g., via Playwright) and FFmpeg are required only for offline MP4 export.

### Limitations

- Designed as a browser creative-coding canvas library rather than a timeline NLE or CLI video encoder; offline deterministic MP4 rendering requires driving frames via `saveGif()` or a headless browser capture script plus FFmpeg.
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Install with `npm install p5`, or include p5.js in a standalone HTML file.
2. Implement `setup()` to initialize the 2D/WebGL/WebGPU canvas and `draw()` to render each frame, then preview in a browser.
3. Export short loops with `saveGif()`, or capture deterministic frames in headless Chromium and encode to MP4 with FFmpeg.

### Review and sources

The documented AI-era task usability was reviewed against the official README, release history, and GitHub repository metadata. The Star snapshot at 2026-12-25T07:37:00Z is 24609, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-21 · commit](https://github.com/processing/p5.js/commit/05375dd40876692195b4dbf3fe2f6eea6508b733) (PR #9489 merge; recent release [v2.4.0](https://github.com/processing/p5.js/releases/tag/v2.4.0)). This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses LGPL-2.1).

- [Official README](https://github.com/processing/p5.js/blob/main/README.md)
- [Official website](http://p5js.org/)
- [Release v2.4.0](https://github.com/processing/p5.js/releases/tag/v2.4.0)

## Review evidence

本次依据 GitHub 官方仓库文档与 API 快照复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation and API snapshot; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/processing/p5.js/commit/05375dd40876692195b4dbf3fe2f6eea6508b733) (2026-12-21T14:12:45Z)
- [Official README](https://github.com/processing/p5.js/blob/main/README.md)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:38:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "p5-js",
    "name": "p5.js",
    "repository": "processing/p5.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NDI0MDQw",
    "category": "media",
    "summary": {
      "zh-CN": "开源 JavaScript 创意编程库，通过 setup()/draw() 编写 2D、WebGL 与 WebGPU 生成式动画，支持导出 GIF 与视频。",
      "en": "Open-source JavaScript creative-coding library for 2D, WebGL, and WebGPU generative sketches via setup()/draw(), with saveGif() and headless browser video export."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:38:00Z",
        "en": "2026-12-25T07:38:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "Codex、Gemini 等编程智能体可直接编写基于 setup()/draw() 的 HTML/JS 生成式图形与模拟动画草图，使用 saveGif() 或无头浏览器配合 FFmpeg 导出动图与 MP4。",
        "en": "Coding agents such as Codex and Gemini can generate self-contained setup()/draw() HTML/JS sketches for generative art, simulations, and data animations, exporting via saveGif() or headless browser plus FFmpeg."
      },
      "source_url": "https://github.com/processing/p5.js/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/processing/p5.js/commit/05375dd40876692195b4dbf3fe2f6eea6508b733",
        "occurred_at": "2026-12-21T14:12:45Z",
        "reviewed_at": "2026-12-25T07:38:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的具体提交（合并 PR #9489），证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "A specific GitHub commit (PR #9489 merge) establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/processing/p5.js/blob/main/README.md"
      },
      {
        "title": "Official website",
        "url": "http://p5js.org/"
      },
      {
        "title": "Release v2.4.0",
        "url": "https://github.com/processing/p5.js/releases/tag/v2.4.0"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "2d-webgl-webgpu-creative-coding",
        "setup-draw-generative-animation",
        "builtin-gif-sketch-export",
        "interactive-canvas-visualization"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "html-css",
        "image",
        "video"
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
    "full_name": "processing/p5.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NDI0MDQw",
    "stargazers_count": 24609,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:37:00Z",
    "source_url": "https://api.github.com/repos/processing/p5.js"
  }
}
```

</details>
