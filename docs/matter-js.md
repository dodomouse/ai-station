# Matter.js

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[liabru/matter-js](https://github.com/liabru/matter-js)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 18900 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:03.572573Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:31.798481Z |

## 中文

`Matter.js` 是面向 Web 平台的 MIT 开源 JavaScript 2D 刚体物理仿真引擎（`matter-js`），支持多边形/凹凸形体、复合刚体、约束链条、弹性碰撞、摩擦、重力控制、射线检测（Raycasting）与基础软体/布料模拟。

AI 编码智能体在生成 HTML5 Canvas 2D 小游戏、交互式网页动效（如重力球池、物理卡片跌落、弹弓/桥梁机构教学演示）或程序化物理仿真动画时，可直接调用 `Matter.Engine`、`Matter.World`、`Matter.Body`、`Matter.Events` 与 `Matter.Mouse` 模块构建可交互的二维物理世界。

### 主要功能

- **完整的 2D 刚体与约束动力学**：支持混合几何形状、凹多边形与凹 SVG 路径、复合刚体（Compound bodies）、链条与桥梁约束、休眠优化（Sleeping）、时间缩放（Time scaling）及传感器触发区域。
- **丰富的物理属性与碰撞查询**：支持弹性恢复系数（Restitution）、静摩擦/动摩擦/空气阻力、碰撞过滤（Collision filtering）、射线投射（Raycasting）与事件回调（`src/core/Events.js`）。
- **模块化交互与插件扩展**：内置鼠标拖拽控制（`src/core/Mouse.js`）、精灵纹理贴图（Sprites）、视图变换以及插件机制（`src/core/Plugin.js`，生态支持 `matter-wrap`、`poly-decomp` 等）。

### 环境要求

- 支持 HTML5 Canvas / 现代 JavaScript 的浏览器运行环境，或用于无头物理计算与打包的 Node.js 环境（可通过 `matter-js` npm 包引入 `build/matter.js`）。
- 本地参与上游仓库源码构建与测试时，`package.json` 的 `devEngines` 要求 `Node.js >= 22.13.0` 与 `pnpm >= 11.11.0`。

### 使用限制

- 仅针对二维（2D）刚体与基础复合软体物理仿真设计，不提供三维（3D）物理求解器。
- 处理凹多边形或复杂 SVG 路径碰撞体时，通常需按官方示例配合 `poly-decomp` / `pathseg` 等分解辅助库。
- 本次为文档复核，未安装或运行上游项目。PR 仅作为窗口内活动证据，不代表变更已合并。许可不作为本次准入条件。

### 开始使用

1. 在前端或 HTML5 游戏工程中安装 npm 包 `npm install matter-js`，或加载构建产物 `build/matter.js`。
2. 初始化物理引擎与世界（`Engine`、`World`、`Body`），创建刚体、静态地面与约束，并绑定 Canvas 渲染循环与 `Mouse` 指针交互。
3. 参考 [官方演示集合](https://brm.io/matter-js/demo/) 与仓库 `examples/` 目录调优摩擦、弹性、碰撞掩码及时间步长参数。

### 收录与来源

AI 任务用途已依据官方文档、`package.json` 与核心模块源码路径核对。Star 为 2026-12-30T04:01:31.798481Z 的 GitHub API 快照（18900），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-30 · PR #1369](https://github.com/liabru/matter-js/pull/1369)（窗口内仓库 PR 活动更新）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/README.md)
- [核心引擎模块 / Core Engine (`src/core/Engine.js`)](https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/src/core/Engine.js)
- [包清单 / package.json](https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/package.json)
- [官方网站 / Official website](https://brm.io/matter-js/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/liabru/matter-js)

## English

`Matter.js` (`matter-js`) is an MIT-licensed 2D rigid body physics engine for the web written in JavaScript, supporting convex/concave polygons, SVG paths, compound bodies, constraints, collisions, raycasting, gravity control, and composite soft-body/cloth structures.

Developers and AI coding agents building HTML5 2D games, physics-driven UI scenes, interactive educational simulations, or Canvas animations can script worlds directly using its `Engine`, `World`, `Body`, `Events`, `Mouse`, and `Plugin` modules.

### Features

- **2D rigid body and constraint dynamics**: Simulates convex and concave shapes, SVG paths, compound bodies, chains, bridges, catapults, sleeping states, time scaling, and sensor triggers.
- **Physical material properties and queries**: Configurable restitution, static/kinetic/air friction, collision filtering, raycasting, and lifecycle/collision events (`src/core/Events.js`).
- **Interactive Canvas demos and plugin system**: Includes pointer interaction (`src/core/Mouse.js`), sprite rendering support, viewport control, and a plugin API (`src/core/Plugin.js`).

### Requirements

- A modern web browser supporting HTML5 Canvas and JavaScript, or a Node.js bundler/runtime importing `matter-js` (`main: "build/matter.js"`).
- Developing and building the upstream repository from source enforces `Node.js >= 22.13.0` and `pnpm >= 11.11.0` via `devEngines`.

### Limitations

- Strictly a 2D physics engine; 3D rigid-body simulation requires a dedicated 3D physics solver.
- Concave polygon decomposition and SVG path parsing rely on companion utilities such as `poly-decomp` and `pathseg` where used.
- This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

### Getting started

1. Install the library in your web or game project via `npm install matter-js` (or include `build/matter.js`).
2. Create an `Engine` and `World`, add rigid `Body` instances and constraints, and step or render the simulation on an HTML5 Canvas with optional `Mouse` interaction.
3. Explore [brm.io/matter-js/demo](https://brm.io/matter-js/demo/) and the repository's `examples/` folder for reference setups covering collision filtering, raycasting, chains, and sprites.

### Review and sources

The documented AI task use was reviewed against the official README, `package.json`, and core module layout. The Star snapshot at 2026-12-30T04:01:31.798481Z records 18900 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-30 · PR #1369](https://github.com/liabru/matter-js/pull/1369).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes activity only, not a merged change or resolved issue. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/README.md)
- [核心引擎模块 / Core Engine (`src/core/Engine.js`)](https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/src/core/Engine.js)
- [包清单 / package.json](https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/package.json)
- [官方网站 / Official website](https://brm.io/matter-js/)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/liabru/matter-js)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:03.572573Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "matter-js",
    "name": "Matter.js",
    "repository": "liabru/matter-js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjk4NjQwNQ==",
    "category": "development",
    "summary": {
      "zh-CN": "面向 Web 与 HTML5 Canvas 的 MIT 开源 JavaScript 2D 刚体物理引擎，支持凹凸多边形、复合刚体、约束、碰撞过滤、射线检测与软体模拟。",
      "en": "MIT-licensed JavaScript 2D rigid body physics engine (`matter-js`) for HTML5 Canvas games and interactive web simulations supporting compound/concave bodies, constraints, collision filtering, and raycasting."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:03.572573Z",
        "en": "2026-12-30T04:02:03.572573Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体生成 HTML5 2D 物理游戏、交互式物理网页特效和教学仿真动画提供成熟的模块化 JavaScript 刚体动力学引擎。",
        "en": "Provides a modular JavaScript 2D rigid-body dynamics SDK that AI coding agents use to build HTML5 physics games, interactive Canvas toys, and educational mechanics simulations."
      },
      "source_url": "https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/liabru/matter-js/pull/1369",
        "occurred_at": "2026-12-30T01:51:10Z",
        "reviewed_at": "2026-12-30T04:02:03.572573Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub API 记录的 PR #1369 更新活动，仅用于证明近 3 个日历月复核窗口内仓库存在活动，不代表变更已合并或实机运行验证。",
          "en": "The recorded GitHub PR #1369 update establishes repository activity within the three-calendar-month review window; it does not prove a merged change or runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/README.md"
      },
      {
        "title": "核心引擎模块 / Core Engine (src/core/Engine.js)",
        "url": "https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/src/core/Engine.js"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/liabru/matter-js/blob/b8ee71cd7f9b49f53639ddaedd6254f1929bcbe5/package.json"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://brm.io/matter-js/"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/liabru/matter-js"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "2d-rigid-body-physics-simulation",
        "concave-polygon-and-compound-collision",
        "constraints-raycasting-and-gravity-control",
        "html5-canvas-interactive-game-physics"
      ],
      "inputs": [
        "source-code",
        "svg-diagram"
      ],
      "outputs": [
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import Matter from 'matter-js'",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "liabru/matter-js",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNjk4NjQwNQ==",
    "stargazers_count": 18900,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:31.798481Z",
    "source_url": "https://api.github.com/repos/liabru/matter-js"
  }
}
```

</details>
