# Three.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[mrdoob/three.js](https://github.com/mrdoob/three.js)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 122594 |
| 评估时间 / Evaluated at | 2026-12-25T07:38:00Z |

## 中文

Three.js 是免费开源（MIT 许可）的 JavaScript 3D 图形库，基于 WebGL 与 WebGPU 提供程序化 3D 场景构建、相机动画、材质光照与着色器渲染能力。

它帮助开发者与编程智能体（如 Codex、Gemini）完成交互式 3D 演示与程序化 3D 讲解动画制作：智能体可直接生成独立的 HTML/JS/TS 场景代码（`import * as THREE from 'three'`），编排网格、光照、GLTF 模型、自定义着色器与关键帧动画，在浏览器中交互展示，或通过无头浏览器与 FFmpeg 离线抓帧渲染为 MP4 视频。

### 主要功能

- 程序化 3D 场景图：提供几何体、网格、材质、灯光、相机与关键帧动画系统，便于编程智能体以纯代码构建与修改 3D 场景。
- WebGL 与 WebGPU 渲染：支持现代浏览器硬件加速渲染及自定义着色器，适合科学可视化、架构演示与产品展示。
- 资产与扩展生态：支持加载 GLTF 等常见 3D 模型格式及丰富的官方示例模块，无需依赖闭源引擎或云端付费渲染服务。
- 交互与离线输出：既可直接部署为交互式网页，也可结合无头 Chromium 逐帧渲染与 FFmpeg 合成 MP4 或 PNG 序列。

### 环境要求

- 支持 WebGL 或 WebGPU 的现代浏览器，或 Node.js 与前端打包工具环境。
- 如需离线渲染导出 MP4 视频，需额外配合无头浏览器（如 Playwright / Chromium）与 FFmpeg。

### 使用限制

- 定位为通用 3D 渲染库，不内置视频编码器或离线视频渲染 CLI；生成 MP4 必须配合无头浏览器抓帧脚本与 FFmpeg。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 运行 `npm install three` 安装包，或在浏览器 ESM 环境中直接引入 `three`。
2. 使用 `import * as THREE from 'three'` 创建 `Scene`、`PerspectiveCamera`、渲染器、网格与相机动画循环，在浏览器中预览。
3. 如需导出 3D 讲解视频，使用无头 Chromium 按固定帧率步进渲染画面，并通过 FFmpeg 编码为 MP4。

### 收录与来源

AI 时代任务可用性已依据官方 README、发布记录与 GitHub 仓库信息核对。Star 为 2026-12-25T07:37:00Z 的 GitHub API 快照，数值 122594，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-12-24 · commit](https://github.com/mrdoob/three.js/commit/0fe7e6bb91025073059da5e532e569a2e0f377a0)（PR #36141，近期版本 [r188 release](https://github.com/mrdoob/three.js/releases/tag/r188)）。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明窗口内活动，不代表实机验证。许可不作为准入条件（上游采用 MIT 许可）。

- [Official README](https://github.com/mrdoob/three.js/blob/dev/README.md)
- [Official website](https://threejs.org/)
- [Release r188](https://github.com/mrdoob/three.js/releases/tag/r188)

## English

Three.js is a free, open-source (MIT-licensed) JavaScript 3D library powered by WebGL and WebGPU for building programmatic 3D scenes, camera animations, materials, lighting, and custom shaders.

It helps developers and coding agents (such as Codex and Gemini) create interactive 3D visualizations and offline-captured 3D explainer videos: agents can write self-contained HTML/JS/TS scenes (`import * as THREE from 'three'`) with meshes, cameras, lights, GLTF models, shaders, and keyframe animations, previewing them in a browser or capturing frames to MP4 with a headless browser and FFmpeg.

### Features

- Programmatic 3D scene graph: defines geometries, meshes, materials, lighting, cameras, and keyframe animation curves entirely in JS/TS code.
- WebGL and WebGPU rendering: supports hardware-accelerated rendering and custom shaders for technical explainers, simulations, and product demos.
- Asset and module ecosystem: supports GLTF models and official example modules via `npm install three` with no proprietary editor or paid rendering API required.
- Interactive and offline workflows: runs interactively in the browser and exports PNG sequences or MP4 videos when paired with headless Chromium and FFmpeg.

### Requirements

- A browser or Node.js/bundler environment with WebGL or WebGPU support.
- Headless Chromium (e.g., via Playwright) and FFmpeg are required for offline MP4 video rendering.

### Limitations

- General-purpose 3D rendering library without a built-in video encoder or CLI; MP4 rendering requires a headless browser capture harness and FFmpeg.
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Install with `npm install three`, or import `three` via ESM in a standalone web page.
2. Import Three.js (`import * as THREE from 'three'`), construct a scene, camera, lights, meshes, and animation loop, and preview in a browser.
3. To render an offline MP4 video, step frames deterministically in headless Chromium and encode the captured frames with FFmpeg.

### Review and sources

The documented AI-era task usability was reviewed against the official README, release history, and GitHub repository metadata. The Star snapshot at 2026-12-25T07:37:00Z is 122594, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-24 · commit](https://github.com/mrdoob/three.js/commit/0fe7e6bb91025073059da5e532e569a2e0f377a0) (PR #36141; recent release [r188](https://github.com/mrdoob/three.js/releases/tag/r188)). This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [Official README](https://github.com/mrdoob/three.js/blob/dev/README.md)
- [Official website](https://threejs.org/)
- [Release r188](https://github.com/mrdoob/three.js/releases/tag/r188)

## Review evidence

本次依据 GitHub 官方仓库文档与 API 快照复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation and API snapshot; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/mrdoob/three.js/commit/0fe7e6bb91025073059da5e532e569a2e0f377a0) (2026-12-24T10:06:48Z)
- [Official README](https://github.com/mrdoob/three.js/blob/dev/README.md)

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
    "id": "three-js",
    "name": "Three.js",
    "repository": "mrdoob/three.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NzYyMDE=",
    "category": "media",
    "summary": {
      "zh-CN": "基于 WebGL/WebGPU 的 JavaScript 3D 图形库，支持程序化场景、GLTF 模型、相机动画与着色器演示或无头抓帧渲染视频。",
      "en": "JavaScript WebGL/WebGPU 3D graphics library for programmatic scenes, GLTF assets, camera animations, and shaders in interactive web apps or headless MP4 pipelines."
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
        "zh-CN": "Codex、Gemini 等编程智能体可直接编写调用 three（import * as THREE from 'three'）的 3D 场景、相机路径与着色器动画代码，用于交互网页或结合无头浏览器与 FFmpeg 渲染 MP4。",
        "en": "Coding agents such as Codex and Gemini can write self-contained Three.js 3D scenes, camera animations, and shaders for interactive web demos or offline MP4 rendering via headless browser and FFmpeg."
      },
      "source_url": "https://github.com/mrdoob/three.js/blob/dev/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/mrdoob/three.js/commit/0fe7e6bb91025073059da5e532e569a2e0f377a0",
        "occurred_at": "2026-12-24T10:06:48Z",
        "reviewed_at": "2026-12-25T07:38:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的具体提交（PR #36141），证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "A specific GitHub commit (PR #36141) establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/mrdoob/three.js/blob/dev/README.md"
      },
      {
        "title": "Official website",
        "url": "https://threejs.org/"
      },
      {
        "title": "Release r188",
        "url": "https://github.com/mrdoob/three.js/releases/tag/r188"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "webgl-webgpu-3d-rendering",
        "programmatic-3d-scene-graph",
        "gltf-asset-and-shader-pipeline",
        "keyframe-camera-mesh-animation"
      ],
      "inputs": [
        "source-code",
        "3d-mesh-scene",
        "image"
      ],
      "outputs": [
        "3d-mesh-scene",
        "html-css",
        "image"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import * as THREE from 'three'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "mrdoob/three.js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1NzYyMDE=",
    "stargazers_count": 122594,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T07:37:00Z",
    "source_url": "https://api.github.com/repos/mrdoob/three.js"
  }
}
```

</details>
