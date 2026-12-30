# Motion Canvas

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 21637 |
| 评估时间 / Evaluated at | 2026-12-25T07:28:00Z |

## 中文

Motion Canvas 是开源的 TypeScript 2D 矢量程序化动画库与实时预览编辑器，采用生成器（generator）语法编排动画，专为信息讲解类动态图形与配音同步场景设计。

它适合 Codex、Gemini 等编程智能体用于免费本地 2D 动态图形与讲解动画工程：智能体通过 `npm init @motion-canvas@latest` 创建工程并用 TypeScript/JSX（`@motion-canvas/2d`、`@motion-canvas/core`）编写场景与时间轴，再在本地 Vite 编辑器或浏览器渲染流程（如 `Renderer.render(settings)`）中导出图像序列或 FFmpeg 视频。

### 主要功能

- 生成器驱动的 TypeScript 动画：通过 `makeScene2D` 与 `function*` 生成器配合 `yield*`、`all`、`createRef` 等原语声明式编排 2D 矢量节点与补间动画。
- 实时可视化编辑器：基于 Vite（`@motion-canvas/vite-plugin` 与 `@motion-canvas/ui`）在本地提供即时热更新预览，并支持直接在时间轴上微调配音对齐等细节。
- 多导出方式：内置图像序列（Image sequence）导出器，亦可在脚手架或已有项目中添加 Video（FFmpeg）导出器直接产出成品视频。
- 模块化 Monorepo：包含 `@motion-canvas/core`（核心调度与渲染）、`@motion-canvas/2d`（2D 渲染器）、`@motion-canvas/player`（浏览器自定义播放器组件）、`@motion-canvas/create`（项目初始化）等独立包。

### 环境要求

- Node.js 16 及以上版本与 npm（据官方 Quickstart 文档）。
- 需要现代浏览器环境运行编辑器预览与画布渲染；直接导出成品视频时需安装 Video（FFmpeg）导出器及相关 FFmpeg 环境。
- 本地开发源码仓库时使用 `npm install`、`npx lerna run build` 与 `npm run template:dev`。

### 使用限制

- 不提供单一独立的无浏览器 CLI 渲染命令：自动化无头渲染需依托浏览器上下文调用核心渲染接口（如 `Renderer.render(settings)`）或配合无头浏览器驱动本地编辑器页面完成，而非单条离线 CLI 二进制命令。
- 面向 2D 矢量动态图形与讲解动画，不覆盖复杂 3D 建模或物理仿真渲染管线。
- 本次为文档复核，未安装或运行上游项目，不构成实机验证。

### 开始使用

1. 运行 `npm init @motion-canvas@latest` 初始化工程，按提示选择 TypeScript/JavaScript 及导出器（图像序列或 FFmpeg 视频）。
2. 进入工程目录执行 `npm install` 与 `npm start`，在浏览器打开 `http://localhost:9000/` 预览编辑器。
3. 编辑 `src/scenes/example.tsx` 与 `src/project.ts` 编写动画场景，通过编辑器导出或在自动化流程中借助浏览器上下文触发 `Renderer.render(settings)` 渲染输出。

### 收录与来源

AI 任务用途已依据官方 README、Quickstart 文档与 `packages/core/src/app/Renderer.ts` 核对。Star 为 2026-12-25T07:23:20Z 的快照，数值 21637，达到总量 ≥1,000 条件。近期活动：[2026-11-04 · issue](https://github.com/motion-canvas/motion-canvas/issues/1244)。本次为文档复核，未安装或运行上游项目；该 issue 仅证明窗口内活动，不代表运行验证。许可不作为准入条件。

- [Official README](https://github.com/motion-canvas/motion-canvas/blob/main/README.md)
- [Quickstart Guide](https://motion-canvas.io/docs/quickstart)
- [Core Renderer Source](https://github.com/motion-canvas/motion-canvas/blob/main/packages/core/src/app/Renderer.ts)

## English

Motion Canvas is a free, open-source TypeScript library and real-time editor for programmatic 2D vector animations and voice-over-synced motion graphics powered by generator functions.

It fits Codex, Gemini, and other coding agents building local programmatic motion-graphics projects: an agent scaffolds a project with `npm init @motion-canvas@latest`, writes TypeScript/TSX scenes with `@motion-canvas/2d` and `@motion-canvas/core`, and exports image sequences or FFmpeg video through the local Vite editor or browser-driven rendering via `Renderer.render(settings)`.

### Features

- Generator-based TypeScript animations: author 2D vector scenes using `makeScene2D`, `function*` generators, `yield*`, `all`, and `createRef`.
- Real-time Vite editor: live preview (`@motion-canvas/vite-plugin` and `@motion-canvas/ui`) with visual timeline adjustments for audio synchronization and timing tweaks.
- Flexible exporters: ships with a built-in Image Sequence exporter and supports adding the Video (FFmpeg) exporter for direct video output.
- Modular monorepo packages: includes `@motion-canvas/core`, `@motion-canvas/2d`, `@motion-canvas/player` (embeddable browser custom element), `@motion-canvas/create`, and `@motion-canvas/vite-plugin`.

### Requirements

- Node.js 16 or greater and npm (per the official Quickstart guide).
- A browser environment for the Vite preview editor and canvas rendering; direct video export additionally uses the Video (FFmpeg) exporter.
- Developing the monorepo locally uses `npm install`, `npx lerna run build`, and `npm run template:dev`.

### Limitations

- No single standalone headless CLI renderer: automated headless rendering relies on a browser environment invoking `Renderer.render(settings)` (or driving the local editor in a headless browser) rather than a standalone CLI binary.
- Focused on 2D vector motion graphics and explainers rather than full 3D modeling or simulation pipelines.
- This is a documentation review; the upstream software was not installed or run, so it is not runtime validation.

### Getting started

1. Run `npm init @motion-canvas@latest` to scaffold a project and choose TypeScript/JavaScript plus your preferred exporters.
2. Run `cd <project-path>`, `npm install`, and `npm start`, then open `http://localhost:9000/` in a browser.
3. Edit `src/scenes/example.tsx` and `src/project.ts` to program scenes, and export via the editor UI or browser-automated `Renderer.render(settings)`.

### Review and sources

The documented AI task use was reviewed against the official README, Quickstart guide, and `packages/core/src/app/Renderer.ts`. The Star snapshot at 2026-12-25T07:23:20Z is 21637, meeting the total-Star threshold of 1,000. Recent activity: [2026-11-04 · issue](https://github.com/motion-canvas/motion-canvas/issues/1244). This is a documentation review; the upstream software was not installed or run. The cited issue establishes activity within the review window, not runtime validation. Licensing is not an admission criterion.

- [Official README](https://github.com/motion-canvas/motion-canvas/blob/main/README.md)
- [Quickstart Guide](https://motion-canvas.io/docs/quickstart)
- [Core Renderer Source](https://github.com/motion-canvas/motion-canvas/blob/main/packages/core/src/app/Renderer.ts)

## Review evidence

本次依据 GitHub 官方文档与仓库源码核对，未安装或运行上游项目。

Reviewed against official GitHub documentation and repository source; upstream software was not installed or run.

- [GitHub activity](https://github.com/motion-canvas/motion-canvas/issues/1244) (2026-11-04T02:27:32Z)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T07:28:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "motion-canvas",
    "name": "Motion Canvas",
    "repository": "motion-canvas/motion-canvas",
    "repo_node_id": "R_kgDOHw0mqg",
    "category": "media",
    "summary": {
      "zh-CN": "开源 TypeScript 生成器驱动的 2D 矢量程序化动画库与实时可视化编辑器，支持配音同步动态图形制作与视频导出。",
      "en": "Open-source TypeScript generator-based 2D vector programmatic animation library and real-time Vite editor for audio-synced motion graphics and explainer videos."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T07:28:00Z",
        "en": "2026-12-25T07:28:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "免费开源的 TypeScript 程序化 2D 动画与动态图形工程，Codex/Gemini 可通过 `npm init @motion-canvas@latest` 与 TSX 场景代码编写动画，并经本地编辑器或浏览器侧 `Renderer.render(settings)` 导出图像序列与视频。",
        "en": "Free open-source TypeScript programmatic 2D animation framework that Codex and Gemini can scaffold with `npm init @motion-canvas@latest`, author in TSX scenes, and export via the local editor or browser-side `Renderer.render(settings)`."
      },
      "source_url": "https://github.com/motion-canvas/motion-canvas/blob/main/README.md"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/motion-canvas/motion-canvas/issues/1244",
        "occurred_at": "2026-11-04T02:27:32Z",
        "reviewed_at": "2026-12-25T07:28:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的具体 issue，证明近三个日历月评估窗口内有活动；不代表运行验证。",
          "en": "A specific GitHub API issue establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/motion-canvas/motion-canvas/blob/main/README.md"
      },
      {
        "title": "Quickstart Guide",
        "url": "https://motion-canvas.io/docs/quickstart"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk",
        "web-ui",
        "cli"
      ],
      "capabilities": [
        "typescript-generator-2d-animation",
        "audio-synced-timeline-editing",
        "vite-live-preview-studio",
        "image-sequence-ffmpeg-export"
      ],
      "inputs": [
        "source-code",
        "audio",
        "image"
      ],
      "outputs": [
        "video",
        "image"
      ],
      "platforms": [
        "cross-platform",
        "browser",
        "macos",
        "linux",
        "windows"
      ],
      "callable_entrypoint": "npm init @motion-canvas@latest",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "motion-canvas/motion-canvas",
    "repo_node_id": "R_kgDOHw0mqg",
    "stargazers_count": 21637,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:23:20Z",
    "source_url": "https://api.github.com/repos/motion-canvas/motion-canvas"
  }
}
```

</details>
