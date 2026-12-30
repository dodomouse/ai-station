# Liquid Glass React

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[rdev/liquid-glass-react](https://github.com/rdev/liquid-glass-react)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 7204 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198518Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

`liquid-glass-react` 是 MIT 开源的 React 视觉特效容器组件库，用于在 Web 界面中复现 Apple 风格的“液态玻璃”（Liquid Glass）边缘折射、磨砂模糊、色差（Chromatic aberration）与鼠标弹性交互效果。

开发者与 AI 编码智能体在构建高质感卡片、悬浮导航栏或按钮时，可通过 `import LiquidGlass from 'liquid-glass-react'` 包裹任意 React 子元素，并通过结构化 Props 精细控制折射模式、位移强度、模糊度、饱和度与弹性跟随容器。

### 主要功能

- **多模式边缘弯曲与折射**：内置 `"standard"`、`"polar"`、`"prominent"` 与 `"shader"` 四种折射模式（`mode` 属性），呈现边缘高光对底层光线的折射效果。
- **丰富的光学与物理可调参数**：支持配置位移缩放（`displacementScale`）、磨砂模糊量（`blurAmount`）、色彩饱和度（`saturation`）、色差强度（`aberrationIntensity`）、圆角（`cornerRadius`）及浅色背景适配（`overLight`）。
- **弹性指针跟随与悬停点击反馈**：通过 `elasticity`、`mouseContainer`、`globalMousePos` 与 `mouseOffset` 控制组件在局部或父级容器内随鼠标移动的液态弹性形变。

### 环境要求

- React 前端运行环境，`package.json` 声明 `peerDependencies` 为 `react >= 18` 与 `react-dom >= 18`。
- 完整位移折射效果需要支持对应 SVG/Shader 位移滤镜特性的现代浏览器（如基于 Chromium 的浏览器）。

### 使用限制

- 上游 README 明确提示：**Safari 与 Firefox 仅部分支持该效果**（位移折射 `displacement` 在这两类浏览器中不可见）。
- `mode="shader"` 虽折射精度最高，但上游文档指出其稳定性不及默认的 `"standard"` 模式。
- 本次为文档复核，未安装或运行上游项目。PR 仅作为窗口内活动证据，不代表变更已合并。许可不作为本次准入条件。

### 开始使用

1. 在 React 18+ 工程中运行 `npm install liquid-glass-react` 安装组件包。
2. 导入 `import LiquidGlass from 'liquid-glass-react'` 并包裹目标按钮或卡片内容，按需传入 `displacementScale`、`blurAmount`、`aberrationIntensity` 与 `elasticity`。
3. 如需让玻璃组件响应更大区域的鼠标移动，将父级容器 `ref` 传给 `mouseContainer` 属性。

### 收录与来源

AI 任务用途已依据官方文档与包清单核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（7204），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-01 · PR #35](https://github.com/rdev/liquid-glass-react/pull/35)（窗口内仓库 PR 活动更新）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/README.md)
- [组件源码 / Component source (`src/index.tsx`)](https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/src/index.tsx)
- [包清单 / package.json](https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/package.json)
- [在线演示 / Live demo](https://liquid-glass.maxrovensky.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/rdev/liquid-glass-react)

## English

`liquid-glass-react` is an MIT-licensed React component library that brings Apple-inspired Liquid Glass refraction, frosted blur, chromatic aberration, and mouse-reactive elasticity to arbitrary React elements.

Developers and AI coding agents building cards, floating toolbars, or interactive buttons can wrap children in `<LiquidGlass>` (`import LiquidGlass from 'liquid-glass-react'`) and tune refraction modes, displacement, saturation, and pointer tracking via typed props.

### Features

- **Multiple refraction modes**: Supports `"standard"`, `"polar"`, `"prominent"`, and `"shader"` modes (`mode` prop) with edge bending and underlying light highlights.
- **Configurable optical parameters**: Exposes `displacementScale`, `blurAmount`, `saturation`, `aberrationIntensity`, `cornerRadius`, `padding`, and `overLight` props.
- **Elastic mouse tracking and interaction**: Supports hover/click feedback plus `elasticity`, `mouseContainer` refs, `globalMousePos`, and `mouseOffset` for container-wide pointer responsiveness.

### Requirements

- A React web application meeting `peerDependencies` of `react >= 18` and `react-dom >= 18`.
- Full displacement refraction requires a browser engine supporting the underlying displacement filter pipeline (such as Chromium-based browsers).

### Limitations

- Upstream explicitly notes that **Safari and Firefox only partially support the effect** (the displacement refraction will not be visible).
- Upstream documents `mode="shader"` as the most accurate refraction mode but notes it is less stable than `"standard"`.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

### Getting started

1. Install the package in a React 18+ project via `npm install liquid-glass-react`.
2. Import `import LiquidGlass from 'liquid-glass-react'` and wrap your card or button content with props such as `displacementScale`, `blurAmount`, `aberrationIntensity`, and `elasticity`.
3. Pass a parent `useRef` container to `mouseContainer` when the glass surface should react to cursor movement across a larger area.

### Review and sources

The documented AI task use was reviewed against the official README, `package.json`, and component source paths. The Star snapshot at 2026-12-30T04:00:05.029816Z records 7204 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-01 · PR #35](https://github.com/rdev/liquid-glass-react/pull/35).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/README.md)
- [组件源码 / Component source (`src/index.tsx`)](https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/src/index.tsx)
- [包清单 / package.json](https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/package.json)
- [在线演示 / Live demo](https://liquid-glass.maxrovensky.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/rdev/liquid-glass-react)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198518Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "liquid-glass-react",
    "name": "Liquid Glass React",
    "repository": "rdev/liquid-glass-react",
    "repo_node_id": "R_kgDOO5imeg",
    "category": "development",
    "summary": {
      "zh-CN": "MIT 开源 React 液态玻璃视觉组件（liquid-glass-react），提供多模式边缘折射、磨砂模糊、色差强度与鼠标弹性跟随容器配置。",
      "en": "MIT-licensed React component (`liquid-glass-react`) implementing Apple-style Liquid Glass refraction, chromatic aberration, frosted blur, and mouse-reactive elastic UI containers."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198518Z",
        "en": "2026-12-30T04:00:11.198518Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供开箱即用且带 TypeScript 类型声明的 LiquidGlass React 组件，便于 AI 编码智能体为卡片、导航栏与按钮快速添加可调参数的液态玻璃折射动效。",
        "en": "Provides a typed `<LiquidGlass>` React component enabling AI coding agents to wrap arbitrary UI elements in configurable liquid-glass refraction and pointer-reactive effects."
      },
      "source_url": "https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/rdev/liquid-glass-react/pull/35",
        "occurred_at": "2026-12-01T02:04:30Z",
        "reviewed_at": "2026-12-30T04:00:11.198518Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的 PR #35 更新活动，仅用于证明近 3 个日历月复核窗口内仓库存在活动，不代表变更已合并或实机运行验证。",
          "en": "The recorded GitHub PR #35 update establishes repository activity within the three-calendar-month review window; it does not prove a merged change or runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/README.md"
      },
      {
        "title": "组件源码 / Component source (src/index.tsx)",
        "url": "https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/src/index.tsx"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/rdev/liquid-glass-react/blob/ac48eab18d1f7f444ae30002d240cae29c863a21/package.json"
      },
      {
        "title": "在线演示 / Live demo",
        "url": "https://liquid-glass.maxrovensky.com"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/rdev/liquid-glass-react"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "apple-liquid-glass-refraction-effect",
        "chromatic-aberration-displacement-ui",
        "mouse-reactive-elastic-glass-containers"
      ],
      "inputs": [
        "source-code",
        "html-css"
      ],
      "outputs": [
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import LiquidGlass from 'liquid-glass-react'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "rdev/liquid-glass-react",
    "repo_node_id": "R_kgDOO5imeg",
    "stargazers_count": 7204,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/rdev/liquid-glass-react"
  }
}
```

</details>
