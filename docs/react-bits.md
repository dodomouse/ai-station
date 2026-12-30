# React Bits

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[DavidHDev/react-bits](https://github.com/DavidHDev/react-bits)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 55481 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198440Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

React Bits 是面向人类开发者与 AI 编程智能体的开源动态 React 与 Next.js UI 组件及背景库，收录 220 余个带交互调参演示的免费组件，覆盖文本动效、交互动画、界面组件、微交互控件与着色器/粒子背景。

每个组件均提供 JavaScript 与 TypeScript 两种代码版本以及 CSS 与 Tailwind 两种样式实现，仓库同时包含 `jsrepo.config.ts` 组件注册表配置、`skills/` 目录与 `llms.txt` 生成脚本，便于编码智能体在搭建着陆页与 Web 应用时检索、定制与集成动效组件。

### 主要功能

- **五大类 220+ 免费动效组件**：包含文本动画（33 项，如拆字、打字机、旋转词与滚动揭示）、交互动画（39 项，如光标特效、悬停交互与图像特效）、通用组件（48 项，如卡片、导航、轮播与画廊）、微交互（34 项，如按钮、开关与指示器）及整屏背景（67 项，如渐变、粒子、网格与 Shader 背景）。
- **四套代码与样式组合**：所有组件均支持 JavaScript / TypeScript 与原生 CSS / Tailwind CSS 四种源码变体，可按目标前端工程栈直接选用与修改。
- **在线交互调参与本地注册表构建**：文档站点为每个组件提供实时预览与参数控制面板，仓库内置 Vite 文档预览与 `jsrepo build` 注册表构建流程。
- **面向 AI 智能体的检索与接入文档**：官方提供 MCP 接入指南（`reactbits.dev/get-started/mcp`）、仓库内 `skills/` 目录以及 `scripts/generateLlmsText.js` 文档索引脚本。

### 环境要求

- 组件集成需 React 或 Next.js 前端工程环境，并按所选组件变体准备 JavaScript/TypeScript 及 CSS 或 Tailwind CSS 配置。
- 本地运行仓库文档站点与注册表开发服务需 Node.js 与 npm（通过 `npm run dev` 启动 Vite 与本地注册表）。

### 使用限制

- 上游 README 徽标标注许可为 `MIT + Commons Clause`（详见仓库 `LICENSE.md`），商业产品中可编辑和使用组件代码，但不可直接单独转售组件库本身。
- `React Bits Pro`（营销区块、完整 Next.js/Astro 模板与付费 Agent Kit 等）属于官方单独提供的商业扩展，不包含在免费开源仓库内。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 访问 [React Bits 官方文档](https://reactbits.dev/get-started/introduction) 与 [安装指南](https://reactbits.dev/get-started/installation)，按项目技术栈选择 JS/TS 与 CSS/Tailwind 变体安装所需组件。
2. 如需为编码智能体配置组件检索与安装能力，参考 [MCP 接入说明](https://reactbits.dev/get-started/mcp) 或查阅仓库 `skills/` 目录。
3. 如需在本地运行文档与组件注册表，克隆仓库后安装依赖并执行 `npm run dev`（或运行 `npm run registry:build` 执行 `jsrepo build`）。

### 收录与来源

AI 任务用途已依据官方文档与仓库清单核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（55481），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/DavidHDev/react-bits/commit/9dccc7e0f435e05c78c1464bce375cd37281b7d1)（`turn off advent`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/DavidHDev/react-bits/blob/9dccc7e0f435e05c78c1464bce375cd37281b7d1/README.md)
- [包清单 / package.json](https://github.com/DavidHDev/react-bits/blob/9dccc7e0f435e05c78c1464bce375cd37281b7d1/package.json)
- [官方网站 / Official website](https://reactbits.dev)
- [MCP 指南 / MCP guide](https://reactbits.dev/get-started/mcp)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/DavidHDev/react-bits)

## English

React Bits is an open-source library of 220+ animated, interactive, and customizable React and Next.js components and backgrounds designed for both human developers and AI coding agents.

Every component ships in four variants—JavaScript or TypeScript paired with CSS or Tailwind CSS—and the repository includes `jsrepo.config.ts` registry tooling, a `skills/` directory, MCP setup documentation, and an `llms.txt` build script so coding agents can discover, customize, and integrate expressive web UI patterns.

### Features

- **220+ free components across five categories**: Covers Text Animations (33 items such as split text, typewriters, rotating words, and scroll reveals), Animations (39 items including cursor, hover, border, and image effects), Components (48 items such as cards, navigation, carousels, and galleries), Micro interactions (34 items including buttons, toggles, and indicators), and Backgrounds (67 gradient, particle, grid, and shader effects).
- **Four code and styling flavors**: Every component is available in JavaScript or TypeScript and styled with either plain CSS or Tailwind CSS.
- **Interactive live demos and registry build**: Each component features a live preview with interactive controls on the docs site, backed by Vite and `jsrepo build` in the repository.
- **Agent-oriented discovery**: Provides MCP documentation (`reactbits.dev/get-started/mcp`), in-repo `skills/`, and `scripts/generateLlmsText.js` for LLM indexing.

### Requirements

- A React or Next.js frontend project configured for JavaScript or TypeScript and either CSS or Tailwind CSS matching the chosen component flavor.
- Node.js and npm are required to run the local Vite documentation preview and component registry (`npm run dev`).

### Limitations

- Upstream badges declare `MIT + Commons Clause` licensing (`LICENSE.md`); verify upstream redistribution restrictions before reselling component packages.
- `React Bits Pro` (commercial marketing blocks, full Next.js/Astro templates, and the paid Pro Agent Kit) is a separate paid offering outside the free repository.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Browse the [official documentation](https://reactbits.dev/get-started/introduction) and follow the [installation guide](https://reactbits.dev/get-started/installation) to add components in your preferred JS/TS and CSS/Tailwind variant.
2. Connect coding agents using the [MCP setup guide](https://reactbits.dev/get-started/mcp) or inspect the `skills/` folder in the repository.
3. To run the showcase and local registry from source, clone the repository, install dependencies, and run `npm run dev` (or `npm run registry:build` to run `jsrepo build`).

### Review and sources

The documented AI task use was reviewed against the official README and package manifest. The Star snapshot at 2026-12-30T04:00:05.029816Z records 55481 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/DavidHDev/react-bits/commit/9dccc7e0f435e05c78c1464bce375cd37281b7d1) (`turn off advent`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/DavidHDev/react-bits/blob/9dccc7e0f435e05c78c1464bce375cd37281b7d1/README.md)
- [包清单 / package.json](https://github.com/DavidHDev/react-bits/blob/9dccc7e0f435e05c78c1464bce375cd37281b7d1/package.json)
- [官方网站 / Official website](https://reactbits.dev)
- [MCP 指南 / MCP guide](https://reactbits.dev/get-started/mcp)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/DavidHDev/react-bits)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198440Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "react-bits",
    "name": "React Bits",
    "repository": "DavidHDev/react-bits",
    "repo_node_id": "R_kgDOMf15Pg",
    "category": "development",
    "summary": {
      "zh-CN": "包含 220+ 动效组件与 Shader/粒子背景的开源 React/Next.js UI 库，提供 JS/TS 与 CSS/Tailwind 四种源码变体及 jsrepo 注册表、MCP 指南与智能体技能支持。",
      "en": "Open-source React and Next.js UI library of 220+ animated components, text effects, and shader/particle backgrounds in JS/TS and CSS/Tailwind variants with jsrepo registry, MCP docs, and agent skills."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198440Z",
        "en": "2026-12-30T04:00:11.198440Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为人类开发者与 AI 编码智能体提供 220+ 可定制的 React/Next.js 动效组件、背景、jsrepo 注册表与技能/MCP 接入指南，支持自动生成高表现力 Web 界面。",
        "en": "Provides 220+ customizable animated React/Next.js components, backgrounds, jsrepo registry configuration, and agent skill/MCP guidance for AI coding agents building expressive web interfaces."
      },
      "source_url": "https://github.com/DavidHDev/react-bits/blob/9dccc7e0f435e05c78c1464bce375cd37281b7d1/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/DavidHDev/react-bits/commit/9dccc7e0f435e05c78c1464bce375cd37281b7d1",
        "occurred_at": "2026-12-29T13:15:44Z",
        "reviewed_at": "2026-12-30T04:00:11.198440Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的仓库提交（turn off advent），用于证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub commit (turn off advent) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/DavidHDev/react-bits/blob/9dccc7e0f435e05c78c1464bce375cd37281b7d1/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/DavidHDev/react-bits/blob/9dccc7e0f435e05c78c1464bce375cd37281b7d1/package.json"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://reactbits.dev"
      },
      {
        "title": "MCP 指南 / MCP guide",
        "url": "https://reactbits.dev/get-started/mcp"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/DavidHDev/react-bits"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk",
        "web-ui",
        "mcp-server",
        "agent-skill"
      ],
      "capabilities": [
        "animated-react-ui-components",
        "shader-particle-backgrounds",
        "text-scroll-reveal-animations",
        "css-tailwind-js-ts-variants",
        "coding-agent-ui-registry"
      ],
      "inputs": [
        "source-code",
        "html-css"
      ],
      "outputs": [
        "source-code",
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "jsrepo build",
      "constraints": [
        "requires-browser-runtime",
        "source-available-components",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "DavidHDev/react-bits",
    "repo_node_id": "R_kgDOMf15Pg",
    "stargazers_count": 55481,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/DavidHDev/react-bits"
  }
}
```

</details>
