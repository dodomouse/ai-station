# Motion

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[motiondivision/motion](https://github.com/motiondivision/motion)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 37804 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:11.198509Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:05.029816Z |

## 中文

Motion（原 Framer Motion）是面向 JavaScript、React（`motion/react`）与 Vue（`motion-v`）的 MIT 开源 Web 动画引擎，结合 JavaScript 灵活性与原生浏览器动画 API，实现最高 120fps 的 GPU 加速动效。

项目同时为 AI 编码智能体提供官方免费工具链：通过 `npx motion-ai` 可为 Claude Code、Cursor、Amp、OpenCode、Gemini CLI 与 Copilot 安装 `/motion` 技能并配置免账号 MCP 服务（`https://mcp.motion.dev`），配合 `motion.dev/llms.txt` 让智能体准确编写弹簧物理、布局过渡、手势、滚动联动与时间轴动画。

### 主要功能

- **多框架统一动画接口**：提供原生 JavaScript（`import { animate } from "motion"`）、React（`import { motion } from "motion/react"`）与 Vue（`motion-v`）一流包支持，兼容 TypeScript 与按需 Tree-shaking。
- **混合硬件加速引擎**：融合 JavaScript 计算与浏览器原生动画能力，内置手势识别、弹簧物理、布局过渡（Layout transitions）、滚动联动效果与时间轴编排。
- **官方 AI 技能与 MCP 检索**：提供 MIT 许可的 `npx motion-ai` 安装器、无需注册的官方文档与示例检索 MCP 服务 `https://mcp.motion.dev`，以及全量文档索引 `https://motion.dev/llms.txt`。

### 环境要求

- 前端项目需现代浏览器环境及包管理器（如 npm、Yarn 或 pnpm），通过 `npm install motion`（React / JavaScript）或 `npm install motion-v`（Vue）安装。
- 为编码智能体安装 `/motion` 技能与配置 MCP 服务器时需 Node.js `npx` 环境及兼容的智能体客户端。

### 使用限制

- 旧版 `framer-motion` 已更名为 `motion`，React 新项目应从 `motion/react` 导入而非 `framer-motion`。
- 核心库及 `motion-ai` 技能、`mcp.motion.dev` 文档检索免费开源（MIT），但 `Motion+`（高级 API 如 Cursor/Ticker、完整付费示例源码、MotionScore 审计等）与 `Motion Studio` 属于官方额外商业或可视化服务（`llms.txt` 中会标明付费页面）。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在工程中运行 `npm install motion`（Vue 项目运行 `npm install motion-v`）。
2. 在 JavaScript 中调用 `import { animate } from "motion"`（例如 `animate("#box", { x: 100 })`），或在 React 中使用 `import { motion } from "motion/react"` 渲染 `<motion.div animate={{ x: 100 }} />`。
3. 如使用 AI 编码智能体编写动效，运行 `npx motion-ai` 安装官方 `/motion` 技能并接入 `https://mcp.motion.dev` 文档检索服务。

### 收录与来源

AI 任务用途已依据官方文档核对。Star 为 2026-12-30T04:00:05.029816Z 的 GitHub API 快照（37804），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/motiondivision/motion/commit/48cb2b27b8ab3d16e41752e0017fd3193d959251)（`Merge pull request #4216`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/motiondivision/motion/blob/48cb2b27b8ab3d16e41752e0017fd3193d959251/README.md)
- [包入口源码 / Package entry (`packages/motion/src/index.ts`)](https://github.com/motiondivision/motion/blob/48cb2b27b8ab3d16e41752e0017fd3193d959251/packages/motion/src/index.ts)
- [官方网站 / Official website](https://motion.dev)
- [LLM 文档索引 / llms.txt](https://motion.dev/llms.txt)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/motiondivision/motion)

## English

Motion (formerly Framer Motion) is an MIT-licensed animation library for JavaScript, React (`motion/react`), and Vue (`motion-v`) powered by a hybrid engine that combines JavaScript control with native browser animation APIs for GPU-accelerated 120fps motion.

It provides official AI coding-agent tooling: `npx motion-ai` installs the free MIT-licensed `/motion` skill and configures Motion's account-free MCP server (`https://mcp.motion.dev`) for Claude Code, Cursor, Amp, OpenCode, Gemini CLI, and GitHub Copilot alongside `motion.dev/llms.txt`.

### Features

- **First-class JavaScript, React, and Vue APIs**: Supports imperative animations (`import { animate } from "motion"`), declarative React components (`import { motion } from "motion/react"`), and Vue templates (`motion-v`) with full TypeScript types and tree-shaking.
- **Hybrid GPU-accelerated engine**: Ships springs, gestures, layout transitions, scroll-linked animations, and timelines out of the box.
- **Official AI skill and MCP integration**: Offers `npx motion-ai` skill setup, an account-free documentation/example search MCP endpoint (`https://mcp.motion.dev`), and `https://motion.dev/llms.txt`.

### Requirements

- A modern web browser runtime and a JavaScript package manager (`npm install motion` for React/JS or `npm install motion-v` for Vue).
- Node.js (`npx`) and a supported coding agent are required when installing the optional `motion-ai` skill and MCP configuration.

### Limitations

- Framer Motion has been unified under `motion`; React code should import from `motion/react` rather than legacy `framer-motion`.
- While core `motion`, `motion-ai`, and `mcp.motion.dev` are free, `Motion+` (premium APIs such as Cursor/Ticker, full Motion+ example source, and MotionScore audits) and `Motion Studio` are separate commercial or visual offerings clearly marked in `llms.txt`.
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Install the package with `npm install motion` (or `npm install motion-v` for Vue).
2. Animate DOM targets in JavaScript via `import { animate } from "motion"` (`animate("#box", { x: 100 })`) or render `<motion.div animate={{ x: 100 }} />` via `import { motion } from "motion/react"`.
3. Optionally run `npx motion-ai` in your workspace to install the `/motion` coding-agent skill and configure the `https://mcp.motion.dev` MCP server.

### Review and sources

The documented AI task use was reviewed against the official README and repository metadata. The Star snapshot at 2026-12-30T04:00:05.029816Z records 37804 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/motiondivision/motion/commit/48cb2b27b8ab3d16e41752e0017fd3193d959251) (`Merge pull request #4216`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/motiondivision/motion/blob/48cb2b27b8ab3d16e41752e0017fd3193d959251/README.md)
- [包入口源码 / Package entry (`packages/motion/src/index.ts`)](https://github.com/motiondivision/motion/blob/48cb2b27b8ab3d16e41752e0017fd3193d959251/packages/motion/src/index.ts)
- [官方网站 / Official website](https://motion.dev)
- [LLM 文档索引 / llms.txt](https://motion.dev/llms.txt)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/motiondivision/motion)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:11.198509Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "motion",
    "name": "Motion",
    "repository": "motiondivision/motion",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTc4NDY4NzY=",
    "category": "media",
    "summary": {
      "zh-CN": "面向 JavaScript、React（motion/react）与 Vue（motion-v）的 MIT 开源混合动画引擎，支持弹簧、手势、布局过渡、滚动时间轴及官方 motion-ai 技能与 MCP 服务。",
      "en": "MIT-licensed hybrid web animation library for JavaScript, React (motion/react), and Vue (motion-v) supporting springs, gestures, layout transitions, scroll timelines, npx motion-ai skill, and MCP docs search."
    },
    "alternatives": [
      "anime",
      "gsap"
    ],
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:11.198509Z",
        "en": "2026-12-30T04:00:11.198509Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "提供面向 JS/React/Vue 的声明式与命令式动效 API，并配备 npx motion-ai 编码智能体技能、免账号 MCP 服务器（mcp.motion.dev）与 llms.txt 索引。",
        "en": "Provides declarative and imperative web animation APIs for JS, React, and Vue alongside an official npx motion-ai skill, account-free MCP server (mcp.motion.dev), and llms.txt index for coding agents."
      },
      "source_url": "https://github.com/motiondivision/motion/blob/48cb2b27b8ab3d16e41752e0017fd3193d959251/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/motiondivision/motion/commit/48cb2b27b8ab3d16e41752e0017fd3193d959251",
        "occurred_at": "2026-12-29T06:56:29Z",
        "reviewed_at": "2026-12-30T04:00:11.198509Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的合并提交（Merge pull request #4216），证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub merge commit (Merge pull request #4216) establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/motiondivision/motion/blob/48cb2b27b8ab3d16e41752e0017fd3193d959251/README.md"
      },
      {
        "title": "包入口源码 / Package entry (packages/motion/src/index.ts)",
        "url": "https://github.com/motiondivision/motion/blob/48cb2b27b8ab3d16e41752e0017fd3193d959251/packages/motion/src/index.ts"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://motion.dev"
      },
      {
        "title": "LLM 文档索引 / llms.txt",
        "url": "https://motion.dev/llms.txt"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/motiondivision/motion"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk",
        "cli",
        "mcp-server",
        "agent-skill"
      ],
      "capabilities": [
        "hybrid-waapi-js-animation-engine",
        "react-vue-layout-spring-transitions",
        "scroll-linked-gesture-timelines",
        "coding-agent-motion-skill-mcp"
      ],
      "inputs": [
        "source-code",
        "html-css",
        "svg-diagram"
      ],
      "outputs": [
        "html-css",
        "browser-dom",
        "svg-diagram"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import { animate } from \"motion\"",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "motiondivision/motion",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTc4NDY4NzY=",
    "stargazers_count": 37804,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:05.029816Z",
    "source_url": "https://api.github.com/repos/motiondivision/motion"
  }
}
```

</details>
