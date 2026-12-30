# React Three Fiber

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 34649 |
| 评估时间 / Evaluated at | 2026-12-25T08:35:00Z |

## 中文

React Three Fiber（`@react-three/fiber`）是面向 Three.js 的开源声明式 React 渲染器（MIT 许可），支持以可复用的 JSX 组件构建响应式 3D 场景、材质光照、粒子与镜头运动。

它直接服务于编程智能体的 3D 动效与程序化视频工作流：Claude Code、Codex 或 Gemini 等智能体可在 React 应用或 Remotion 视频工程中使用 `<Canvas>`、`useFrame` 以及与 Three.js 原生对象动态对应的 JSX 标签（如 `<mesh>`、`<spotLight>`），生成帧级确定性的 3D 产品展示动画、交互演示及离线渲染短片。

### 主要功能

- 声明式 Three.js JSX 映射：将 `<mesh />` 等 JSX 元素动态映射为 `new THREE.Mesh()`，无需额外封装即可直接使用 Three.js 的全部特性与版本更新。
- 独立于 React 开销的渲染循环：通过 `useFrame` 钩子在 React 状态调度之外驱动帧渲染，兼顾组件化状态响应与原生 Three.js 性能。
- 适配智能体 3D 视频与组件编排：组件自包含且可组合，适合编码智能体在 React 或 Remotion 时间轴中编排 3D 产品模型、粒子、灯光与相机路径。
- 跨端与生态协同：支持 Web（`@react-three/fiber`）与 React Native（`@react-three/fiber/native`），并可搭配 `@react-three/drei`、`@react-three/postprocessing`、`gltfjsx` 与 `@react-three/rapier` 等生态库。

### 环境要求

- Node.js、前端构建工具，以及 `three`（TypeScript 项目另需 `@types/three`）。
- 必须与对应的 React 主版本严格配对：官方 README 注明 `@react-three/fiber@8` 对应 `react@18`，`@react-three/fiber@9` 对应 `react@19`。
- 浏览器环境需支持 WebGL 或 WebGPU；如需导出离线 MP4 视频，需结合 Remotion 或无头 Chromium 与 FFmpeg。

### 使用限制

- 作为 React 渲染器对 React 主版本敏感，跨版本混用会导致运行时兼容问题；React Native 环境加载 `.glb` 或贴图资产时需额外配置 Metro `resolver`。
- 本身不内置离线视频编码器或 CLI，渲染 MP4 需配合 Remotion 或无头浏览器抓帧管线。
- 本次为文档复核，未在本地安装或运行上游项目，不构成实机验证。

### 开始使用

1. 在 React 项目中执行 `npm install three @types/three @react-three/fiber` 安装依赖。
2. 从 `@react-three/fiber` 导入 `Canvas` 与 `useFrame`，使用 `<ambientLight />`、`<spotLight />`、`<mesh />` 等 JSX 元素声明 3D 场景与逐帧动画逻辑。
3. 在浏览器中直接交互预览，或嵌入 Remotion / 无头浏览器渲染管线按帧导出 3D 产品动画视频。

### 收录与来源

AI 时代任务可用性已依据官方 README、文档站点与 GitHub 仓库元数据核对。Star 为 2026-12-25T08:33:30Z 的 GitHub API 快照，数值 34649，达到总 Star ≥ 1,000 准入条件。近期活动：[2026-12-03 · commit](https://github.com/pmndrs/react-three-fiber/commit/d23a8b4b6415ba8df3516a37d379c076c5343e28)（PR #4072）。发现渠道包含 X 动效开源工具整理帖（2026-12-20）。本次为文档复核，未在本地安装或运行上游项目；所引提交仅证明复核窗口内有维护活动，不代表实机验证。仓库采用 MIT 许可，许可不作为准入条件。

- [Official README](https://github.com/pmndrs/react-three-fiber/blob/master/readme.md)
- [Official documentation](https://docs.pmnd.rs/react-three-fiber)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

## English

React Three Fiber (`@react-three/fiber`) is an open-source, MIT-licensed declarative React renderer for Three.js that expresses 3D scenes, lighting, materials, particles, and camera motion as reusable JSX components.

It directly supports AI coding-agent 3D animation workflows: agents such as Claude Code, Codex, and Gemini can compose self-contained 3D components with `<Canvas>` and `useFrame` inside React web apps or React-based video pipelines like Remotion to build interactive 3D scenes and frame-deterministic 3D product animations.

### Features

- Dynamic JSX-to-Three.js renderer: JSX tags such as `<mesh />` map dynamically to `new THREE.Mesh()`, exposing the full Three.js API without wrapper lag when Three.js updates.
- Zero-overhead render loop: `useFrame` updates 3D objects outside React reconciliation while keeping scenes reactive to props, state, and pointer events.
- Composable for coding agents and video pipelines: modular JSX components make it straightforward for agents to assemble lights, cameras, particles, and GLTF models for interactive apps or Remotion/headless video rendering.
- Web, React Native, and Poimandres ecosystem: runs on the web and React Native (`@react-three/fiber/native`) and integrates with `@react-three/drei`, `@react-three/postprocessing`, `gltfjsx`, and `@react-three/rapier`.

### Requirements

- Node.js, a bundler, and `three` (plus `@types/three` for TypeScript).
- Must match the corresponding React major version: `@react-three/fiber@8` pairs with `react@18`, and `@react-three/fiber@9` pairs with `react@19`.
- A WebGL/WebGPU browser runtime; offline MP4 rendering requires pairing with Remotion or headless Chromium and FFmpeg.

### Limitations

- Tightly coupled to React major versions (`v8` for React 18, `v9` for React 19), and React Native asset loading (`useGLTF`, `useTexture`) requires custom Metro `resolver` configuration.
- Provides a 3D React renderer rather than a standalone video encoder; exporting MP4 files requires Remotion or a headless browser capture pipeline.
- This is a documentation review; the upstream software was not installed or run locally, so it does not constitute runtime validation.

### Getting started

1. Run `npm install three @types/three @react-three/fiber` in a compatible React project.
2. Import `Canvas` and `useFrame` from `@react-three/fiber`, and declare lights, geometries, materials, and frame animations in JSX/TSX.
3. Preview interactively in the browser, or drive frame progression inside Remotion or headless Chromium to export 3D animations.

### Review and sources

The documented AI-era task utility was reviewed against the official README, documentation portal, and GitHub repository metadata. The Star snapshot at 2026-12-25T08:33:30Z is 34649, meeting the total-Star threshold of 1,000. Recent activity: [2026-12-03 · commit](https://github.com/pmndrs/react-three-fiber/commit/d23a8b4b6415ba8df3516a37d379c076c5343e28) (PR #4072). Discovered via a 2026-12-20 X roundup of open-source motion tools. This is a documentation review; the upstream software was not installed or run locally. The cited commit establishes activity within the review window, not runtime validation. Upstream uses the MIT license; licensing is not an admission criterion.

- [Official README](https://github.com/pmndrs/react-three-fiber/blob/master/readme.md)
- [Official documentation](https://docs.pmnd.rs/react-three-fiber)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

## Review evidence

本次依据 GitHub 官方仓库文档、API 快照与公开线索复核，未在本地安装或运行上游项目。

Reviewed against official GitHub repository documentation, API snapshot, and public discovery post; upstream software was not installed or run locally.

- [GitHub activity](https://github.com/pmndrs/react-three-fiber/commit/d23a8b4b6415ba8df3516a37d379c076c5343e28) (2026-12-03T18:38:47Z)
- [Official README](https://github.com/pmndrs/react-three-fiber/blob/master/readme.md)
- [Discovery post (X)](https://x.com/wuyi_ai/status/2134535268153852140)

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-25T08:35:00Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "react-three-fiber",
    "name": "React Three Fiber",
    "repository": "pmndrs/react-three-fiber",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzI1MjE5MjY=",
    "category": "media",
    "summary": {
      "zh-CN": "Three.js 的声明式 React 渲染器，支持编程智能体在 React 或 Remotion 中以 JSX 构建帧级确定性 3D 场景与动画。",
      "en": "Declarative React renderer for Three.js usable by coding agents inside React and Remotion to build frame-deterministic 3D product animations, particles, and lighting."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-25T08:35:00Z",
        "en": "2026-12-25T08:35:00Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供 @react-three/fiber 的 <Canvas> 与 useFrame 声明式 JSX 接口，供编码智能体在 React 或 Remotion 中直接生成可组合的 3D 场景与确定性产品动画。",
        "en": "Exposes Three.js declaratively via <Canvas>, useFrame, and JSX components so coding agents can generate composable 3D scenes and deterministic animations in React or Remotion."
      },
      "source_url": "https://github.com/pmndrs/react-three-fiber/blob/master/readme.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/pmndrs/react-three-fiber/commit/d23a8b4b6415ba8df3516a37d379c076c5343e28",
        "occurred_at": "2026-12-03T18:38:47Z",
        "reviewed_at": "2026-12-25T08:35:00Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的具体合并提交（PR #4072），证明近三个日历月复核窗口内存在维护活动；不代表实机运行验证。",
          "en": "A specific GitHub merge commit (PR #4072) establishes activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "Official README",
        "url": "https://github.com/pmndrs/react-three-fiber/blob/master/readme.md"
      },
      {
        "title": "Official documentation",
        "url": "https://docs.pmnd.rs/react-three-fiber"
      },
      {
        "title": "Discovery post (X)",
        "url": "https://x.com/wuyi_ai/status/2134535268153852140"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "declarative-react-3d-rendering",
        "frame-loop-3d-animation",
        "remotion-3d-scene-composition",
        "webgl-webgpu-jsx-components"
      ],
      "inputs": [
        "source-code",
        "3d-mesh-scene",
        "image"
      ],
      "outputs": [
        "3d-mesh-scene",
        "html-css",
        "video"
      ],
      "platforms": [
        "browser",
        "cross-platform",
        "ios",
        "android"
      ],
      "callable_entrypoint": "@react-three/fiber",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "pmndrs/react-three-fiber",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzI1MjE5MjY=",
    "stargazers_count": 34649,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-25T08:33:30Z",
    "source_url": "https://api.github.com/repos/pmndrs/react-three-fiber"
  }
}
```

</details>
