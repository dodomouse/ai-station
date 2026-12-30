# bezier-easing

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[gre/bezier-easing](https://github.com/gre/bezier-easing)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1855 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198487Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

`bezier-easing` 是 MIT 开源的轻量级 JavaScript 三次贝塞尔曲线缓动计算库，可在 JavaScript 中精确复现与 CSS Transitions `cubic-bezier(P1.x, P1.y, P2.x, P2.y)` 完全一致的缓动插值函数。

该库参考 Firefox 与 Chrome 浏览器的底层实现，结合采样表、牛顿-拉夫逊迭代（Newton-Raphson）与二分查找实现高精度、高性能的 X→Y 曲线投影计算，被广泛内嵌于 React Native、Motion、lottie-web、Cytoscape.js 等引擎中，适合 AI 编码智能体在编写 Canvas/WebGL/程序化视频帧循环或自定义动画时间轴时调用。

### 主要功能

- **与 CSS `cubic-bezier` 等价的缓动函数生成**：通过 `BezierEasing(x1, y1, x2, y2)` 返回可将 `[0.0, 1.0]` 归一化时间 `x` 映射为缓动进度 `y` 的纯函数（超出 `[0.0, 1.0]` 的输入会自动钳制）。
- **高性能数值求解算法**：结合预采样、Newton-Raphson 迭代与二分搜索启发式策略，在高频逐帧动画循环中兼顾计算速度与精度。
- **零运行时依赖与多模块导出**：无运行时第三方依赖，同时提供 ESM（`./src/index.js`）、CommonJS（`./dist/bezier-easing.cjs`）、浏览器全局变量构建产物与 TypeScript 类型声明（`src/index.d.ts`）。

### 环境要求

- 任意支持 ES 模块或 CommonJS 的 Node.js、前端构建工具或浏览器 JavaScript 运行环境。

### 使用限制

- 仅负责一维三次贝塞尔时间缓动曲线求值（要求控制点横坐标位于有效 CSS 缓动定义范围内），不包含 DOM 属性插值器、渲染器或时间轴调度器。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在项目中运行 `npm install bezier-easing` 安装依赖。
2. 导入并创建缓动函数：`import BezierEasing from "bezier-easing"; const easing = BezierEasing(0.42, 0, 0.58, 1);`。
3. 在动画帧或渲染时间步中传入 `[0.0, 1.0]` 区间进度（如 `easing(0.5)`）获取插值后的缓动系数。

### 收录与来源

AI 任务用途已依据官方文档与 `package.json` 导出清单核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（1855），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-19 · commit](https://github.com/gre/bezier-easing/commit/687cbdfebba7edb2428c4760e035a6944a03f4d9)（`Merge pull request #98`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/README.md)
- [包清单 / package.json](https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/package.json)
- [基准脚本 / benchmark.js](https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/benchmark.js)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/gre/bezier-easing)

## English

`bezier-easing` is an MIT-licensed JavaScript micro-library providing cubic-bezier curve easing functions matching CSS Transitions' `cubic-bezier(P1.x, P1.y, P2.x, P2.y)` timing specification.

Modeled on Firefox and Chrome timing-function implementations, it combines pre-sampling, Newton-Raphson iteration, and dichotomic search for fast, accurate X-to-Y curve projection, making it a zero-dependency building block for developers and AI coding agents writing custom Canvas, WebGL, UI, or frame-by-frame programmatic animations.

### Features

- **CSS-equivalent cubic-bezier evaluation**: `BezierEasing(x1, y1, x2, y2)` returns a pure easing function mapping normalized progress `x` in `[0.0, 1.0]` to interpolated progress `y` (clamping out-of-range inputs).
- **Fast numerical solver**: Uses sampling heuristics with Newton-Raphson and dichotomic fallback for high-frequency animation loops.
- **Zero dependencies with ESM, CJS, and TypeScript types**: Exports native ESM (`./src/index.js`), CommonJS (`./dist/bezier-easing.cjs`), UMD/global builds, and TypeScript definitions (`./src/index.d.ts`).

### Requirements

- Any JavaScript or TypeScript runtime supporting ESM, CommonJS, or browser script bundles (Node.js, bundlers, or web browsers).

### Limitations

- Computes 1D cubic-bezier easing values only; it does not schedule animation frames, mutate DOM elements, or render graphics on its own.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Install the package via `npm install bezier-easing`.
2. Import and instantiate a curve: `import BezierEasing from "bezier-easing"; const easing = BezierEasing(0, 0, 1, 0.5);`.
3. Evaluate `easing(t)` for normalized time `t` in `[0.0, 1.0]` inside your animation or frame-rendering loop.

### Review and sources

The documented AI task use was reviewed against the official README and `package.json`. The Star snapshot at 2026-12-30T04:00:05.029816Z records 1855 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-19 · commit](https://github.com/gre/bezier-easing/commit/687cbdfebba7edb2428c4760e035a6944a03f4d9) (`Merge pull request #98`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/README.md)
- [包清单 / package.json](https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/package.json)
- [基准脚本 / benchmark.js](https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/benchmark.js)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/gre/bezier-easing)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198487Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "bezier-easing",
    "name": "bezier-easing",
    "repository": "gre/bezier-easing",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTI4OTE4Mg==",
    "category": "media",
    "summary": {
      "zh-CN": "零依赖 MIT 开源 JavaScript/TypeScript 三次贝塞尔缓动函数库（BezierEasing），以采样与牛顿迭代法实现与 CSS cubic-bezier 一致的动画插值计算。",
      "en": "Zero-dependency MIT-licensed JavaScript and TypeScript cubic-bezier easing micro-library (`BezierEasing(x1, y1, x2, y2)`) matching CSS transition timing functions for custom animations and render loops."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198487Z",
        "en": "2026-12-30T04:00:11.198487Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体编写程序化视频逐帧渲染、Canvas/WebGL 动效和自定义时间轴提供零依赖、带 TypeScript 类型的精确 cubic-bezier 缓动函数。",
        "en": "Gives AI coding agents a zero-dependency, typed cubic-bezier easing function for frame-accurate programmatic video rendering, Canvas/WebGL motion, and custom animation timelines."
      },
      "source_url": "https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/gre/bezier-easing/commit/687cbdfebba7edb2428c4760e035a6944a03f4d9",
        "occurred_at": "2026-12-19T14:26:22Z",
        "reviewed_at": "2026-12-30T04:00:11.198487Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的合并提交（Merge pull request #98），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub merge commit (Merge pull request #98) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/package.json"
      },
      {
        "title": "基准脚本 / benchmark.js",
        "url": "https://github.com/gre/bezier-easing/blob/687cbdfebba7edb2428c4760e035a6944a03f4d9/benchmark.js"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/gre/bezier-easing"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "cubic-bezier-easing-evaluation",
        "css-timing-function-interpolation",
        "newton-raphson-curve-projection"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform",
        "browser"
      ],
      "callable_entrypoint": "BezierEasing(0.42, 0, 0.58, 1)",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "gre/bezier-easing",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTI4OTE4Mg==",
    "stargazers_count": 1855,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/gre/bezier-easing"
  }
}
```

</details>
