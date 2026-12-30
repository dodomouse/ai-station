# Anime.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[juliangarnier/anime](https://github.com/juliangarnier/anime)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 76477 |
| 评估时间 / Evaluated at | 2026-12-25T07:38:00Z |

## 中文

Anime.js（v5）是一款免费开源（MIT 许可）的 JavaScript/TypeScript 动画引擎，可统一驱动 CSS 属性、SVG 路径与图形、HTML DOM、Canvas2D、WebGL 与 WebGPU 动画。

它帮助开发者与编程智能体（如 Codex、Gemini）完成程序化动效与讲解动画生成任务：智能体可直接编写独立的 HTML/SVG/JS/TS 模块调用 `animate`、`stagger` 与时间轴 API，在浏览器中交互预览，或结合无头浏览器（如 Playwright/Chromium）与 FFmpeg 逐帧捕获导出 MP4/GIF/PNG。

### 主要功能

- 多渲染目标：支持对 CSS 属性、SVG、HTML DOM、Canvas2D、WebGL 及 WebGPU 对象进行程序化插值与动画编排。
- 声明式动画 API：通过 `import { animate, stagger } from 'animejs'` 编写简洁的 JS/TS 动画、交错延迟与时间轴控制，便于编程智能体直接生成与迭代。
- 模块化与零锁定：支持通过 npm（`animejs`）或浏览器 ESM/UMD 方式引入，无需付费云服务或专有编辑器。
- 离线导出工作流：可在无头 Chromium 中按时间推进页面动画，配合 FFmpeg 编码为 MP4、GIF 或 PNG 帧序列。

### 环境要求

- Node.js / npm 或支持 ESM 的现代浏览器运行环境。
- 如需离线渲染导出 MP4 或 GIF，需额外配合无头浏览器（如 Playwright / Chromium）与 FFmpeg。

### 使用限制

- Anime.js 是客户端浏览器动画引擎，不内置 MP4 命令行编码器或原生视频渲染 CLI；离线输出视频文件必须搭配无头浏览器抓帧脚本与 FFmpeg。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 在项目中运行 `npm install animejs`，或在独立 HTML 文件中通过 ESM 引入 `animejs`。
2. 使用 `import { animate, stagger } from 'animejs'` 编写 SVG、DOM 或 Canvas 动画脚本并在浏览器预览。
3. 如需导出视频，使用无头 Chromium 按帧捕获动画画面，再通过 FFmpeg 合成 MP4 或 GIF。

### 收录与来源

AI 时代任务可用性已依据官方 README、发布记录与 GitHub 仓库信息核对。Star 为 2026-12-25T07:37:00Z 的 GitHub API 快照，数值 76477，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-12-16 · commit](https://github.com/juliangarnier/anime/commit/271ec6788976305647d63cb4d406a8b3ca4fe447)（v5.1.0，同期发布 [v5.1.0 release](https://github.com/juliangarnier/anime/releases/tag/v5.1.0)）。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明窗口内活动，不代表实机验证。许可不作为准入条件（上游采用 MIT 许可）。

- [Official README](https://github.com/juliangarnier/anime/blob/master/README.md)
- [Official website](https://animejs.com)
- [Release v5.1.0](https://github.com/juliangarnier/anime/releases/tag/v5.1.0)

## English

Anime.js (v5) is a free, open-source (MIT-licensed) JavaScript and TypeScript animation engine that animates CSS properties, SVG paths and elements, HTML DOM, Canvas2D, WebGL, and WebGPU targets.

It helps developers and coding agents (such as Codex and Gemini) build programmatic motion graphics and web animations: agents can generate self-contained HTML/SVG/JS/TS modules using `animate`, `stagger`, and timeline APIs for interactive browser playback, or capture frames into MP4/GIF/PNG via a headless browser (Playwright/Chromium) and FFmpeg.

### Features

- Multi-target animation: animates CSS properties, SVG, HTML DOM, Canvas2D, WebGL, and WebGPU scenes from a unified engine.
- Clean JS/TS API: supports `import { animate, stagger } from 'animejs'` for timelines, easing, and staggered motion that coding agents can generate and iterate on cleanly.
- Flexible integration: installs via `npm install animejs` or runs as ESM/UMD in single-file HTML/SVG animations with no proprietary editor or paid API required.
- Offline capture compatibility: animations can be previewed directly in the browser or captured frame-by-frame via headless Chromium and FFmpeg into MP4, GIF, or PNG sequences.

### Requirements

- Node.js/npm or a modern browser supporting ESM imports.
- Headless Chromium (e.g., via Playwright) and FFmpeg are required only if exporting animations to offline MP4 or GIF files.

### Limitations

- Client-side web animation engine with no built-in MP4 CLI encoder; producing offline video files requires pairing with a headless browser capture harness and FFmpeg.
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Install with `npm install animejs`, or load the ESM bundle in a standalone HTML file.
2. Import `animate` and `stagger` (`import { animate, stagger } from 'animejs'`) to script DOM, SVG, Canvas2D, WebGL, or WebGPU animations and preview in a browser.
3. For MP4/GIF output, drive frame capture in headless Chromium and encode the frames with FFmpeg.

### Review and sources

The documented AI-era task usability was reviewed against the official README, release history, and GitHub repository metadata. The Star snapshot at 2026-12-25T07:37:00Z is 76477, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-16 · commit](https://github.com/juliangarnier/anime/commit/271ec6788976305647d63cb4d406a8b3ca4fe447) (`5.1.0`, alongside [release v5.1.0](https://github.com/juliangarnier/anime/releases/tag/v5.1.0)). This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [Official README](https://github.com/juliangarnier/anime/blob/master/README.md)
- [Official website](https://animejs.com)
- [Release v5.1.0](https://github.com/juliangarnier/anime/releases/tag/v5.1.0)

## Review evidence

本次依据 GitHub 官方仓库文档与 API 快照复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation and API snapshot; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/juliangarnier/anime/commit/271ec6788976305647d63cb4d406a8b3ca4fe447) (2026-12-16T08:51:44Z)
- [Official README](https://github.com/juliangarnier/anime/blob/master/README.md)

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
    "id": "anime",
    "name": "Anime.js",
    "repository": "juliangarnier/anime",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MzgwOTA5MA==",
    "category": "media",
    "summary": {
      "zh-CN": "MIT 开源 JS/TS 动画引擎（v5），统一驱动 CSS、SVG、DOM、Canvas2D、WebGL 与 WebGPU 动画，可结合无头浏览器导出视频。",
      "en": "MIT-licensed JavaScript/TypeScript animation engine (v5) driving CSS, SVG, DOM, Canvas2D, WebGL, and WebGPU timelines for programmatic web motion and headless video capture."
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
        "zh-CN": "Codex、Gemini 等编程智能体可直接编写调用 animejs（animate、stagger 与时间轴 API）的 HTML/SVG/JS/TS 动效脚本，交互预览或结合无头浏览器与 FFmpeg 导出 MP4/GIF。",
        "en": "Coding agents such as Codex and Gemini can directly write HTML/SVG/JS/TS animation scripts using animejs APIs (animate, stagger, timelines) for browser preview or MP4/GIF capture via headless browser and FFmpeg."
      },
      "source_url": "https://github.com/juliangarnier/anime/blob/master/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/juliangarnier/anime/commit/271ec6788976305647d63cb4d406a8b3ca4fe447",
        "occurred_at": "2026-12-16T08:51:44Z",
        "reviewed_at": "2026-12-25T07:38:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的 5.1.0 版本提交，证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "A specific GitHub commit (5.1.0) establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/juliangarnier/anime/blob/master/README.md"
      },
      {
        "title": "Official website",
        "url": "https://animejs.com"
      },
      {
        "title": "Release v5.1.0",
        "url": "https://github.com/juliangarnier/anime/releases/tag/v5.1.0"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "declarative-timeline-and-stagger-animation",
        "svg-dom-css-property-interpolation",
        "canvas2d-webgl-webgpu-motion-control",
        "headless-frame-capture-compatibility"
      ],
      "inputs": [
        "source-code",
        "html-css",
        "svg-diagram"
      ],
      "outputs": [
        "html-css",
        "svg-diagram"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import { animate, stagger } from 'animejs'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "juliangarnier/anime",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MzgwOTA5MA==",
    "stargazers_count": 76477,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:37:00Z",
    "source_url": "https://api.github.com/repos/juliangarnier/anime"
  }
}
```

</details>
