# Embla Carousel

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[davidjerleke/embla-carousel](https://github.com/davidjerleke/embla-carousel)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 8727 |
| 评估时间 / Evaluated at | 2026-12-30T04:00:52.215357Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:00:43.957959Z |

## 中文

Embla Carousel 是轻量、零外部依赖、框架无关的开源前端轮播（Carousel）TypeScript 库（MIT 许可），专注于流畅的物理滑动动效、高精度触控拖拽手势与完全可定制的标记样式控制。

在 AI 前端开发与网页复刻工作流中，编程智能体可直接引入核心包 `embla-carousel` 或官方 React、Vue、Svelte、Solid 封装包与插件体系，避免手写易出错的触摸惯性滚动、循环吸附与无障碍逻辑。

### 主要功能

- 零依赖核心物理滑动引擎：`packages/embla-carousel` 提供高精度的拖拽手势与流畅过渡控制，不强制绑定预置 CSS 主题或 DOM 外观。
- 多前端框架官方包：单仓工作区内置原生 JS/TS 核心以及 `embla-carousel-react`、`embla-carousel-vue`、`embla-carousel-svelte`、`embla-carousel-solid`（官方 README 亦列出社区 Angular 适配）。
- 模块化官方插件生态：提供自动播放（`embla-carousel-autoplay`）、自动连续滚动（`embla-carousel-auto-scroll`）、自适应高度（`embla-carousel-auto-height`）、淡入淡出（`embla-carousel-fade`）、类名状态（`embla-carousel-class-names`）、服务端渲染（`embla-carousel-ssr`）与无障碍支持（`embla-carousel-accessibility`）插件。

### 环境要求

- 客户端运行需要现代桌面或移动 Web 浏览器环境。
- 模块化安装与打包需要 Node.js 及包管理器（npm / Yarn / pnpm 等），并根据项目所选前端框架安装对应封装包。

### 使用限制

- 采用无预设样式（headless / unstyled）设计理念，开发者或编码智能体需自行编写容器、轨道与滑块的 HTML/CSS 布局及导航按钮样式。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 按官方网站[安装指南](https://www.embla-carousel.com/docs/get-started#choose-installation-type)在前端项目中安装 `embla-carousel`（或对应框架包如 `embla-carousel-react`）及所需插件。
2. 按文档组织视口（viewport）与滑动容器（container/slides）的 HTML 与 CSS 布局。
3. 初始化 Embla 实例并按需挂载 `autoplay`、`fade`、`accessibility` 或 `ssr` 插件完成轮播交互。

### 收录与来源

AI 时代任务可用性已依据官方 README 与单仓 `package.json` 工作区清单核对。Star 为 2026-12-30T04:00:43.957959Z 的 GitHub API 快照（8727），满足总 Star ≥ 1,000 条件。

近期活动：[2026-12-28 · commit](https://github.com/davidjerleke/embla-carousel/commit/4d53e141109ce722c032da01a6f4aae162bb76f6)（`Merge pull request #1435 from loocnguyn/bug/#1434`）。

本次为文档复核，未安装或运行上游项目。所引提交仅用于证明窗口内活动，不代表实机验证。许可不作为本次准入条件（上游采用 MIT 许可）。

- [官方 README / Official README](https://github.com/davidjerleke/embla-carousel/blob/4d53e141109ce722c032da01a6f4aae162bb76f6/README.md)
- [工作区清单 / package.json](https://github.com/davidjerleke/embla-carousel/blob/4d53e141109ce722c032da01a6f4aae162bb76f6/package.json)
- [官方文档站点 / Official website](https://www.embla-carousel.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/davidjerleke/embla-carousel)

## English

Embla Carousel is an MIT-licensed, lightweight, dependency-free TypeScript carousel library engineered for fluid motion, swipe precision, and full markup/styling control across modern web frameworks.

Coding agents building UI component systems, marketing pages, and interactive web apps can target the core `embla-carousel` package or its official React, Vue, Svelte, and Solid wrappers alongside official autoplay, fade, SSR, and accessibility plugins rather than implementing custom touch physics from scratch.

### Features

- Dependency-free swipe and motion core: `packages/embla-carousel` delivers smooth momentum scrolling and drag precision without imposing opinionated CSS or bloat.
- First-party multi-framework packages: ships official monorepo packages for vanilla JS/TS, React (`embla-carousel-react`), Vue (`embla-carousel-vue`), Svelte (`embla-carousel-svelte`), and Solid (`embla-carousel-solid`), plus a linked community Angular wrapper.
- Composable official plugins: includes `embla-carousel-autoplay`, `embla-carousel-auto-scroll`, `embla-carousel-auto-height`, `embla-carousel-class-names`, `embla-carousel-fade`, `embla-carousel-ssr`, and `embla-carousel-accessibility`.

### Requirements

- Modern desktop or mobile web browsers for client-side DOM rendering and pointer/touch events.
- Node.js and an npm-compatible package manager when bundling modules or framework wrappers.

### Limitations

- Unstyled by design: consumers (or coding agents) must supply their own viewport/container/slide HTML structure, CSS layout, and navigation controls.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Follow the [official installation guide](https://www.embla-carousel.com/docs/get-started#choose-installation-type) to install `embla-carousel` (or a framework wrapper such as `embla-carousel-react`) from npm.
2. Provide the required viewport and flex/grid slide container markup and CSS styles.
3. Initialize Embla Carousel with desired options and attach optional plugins such as autoplay, fade, accessibility, or SSR support.

### Review and sources

The documented AI-era task usability was reviewed against the official README and monorepo `package.json` workspaces. The Star snapshot at 2026-12-30T04:00:43.957959Z is 8727, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-28 · commit](https://github.com/davidjerleke/embla-carousel/commit/4d53e141109ce722c032da01a6f4aae162bb76f6) (`Merge pull request #1435 from loocnguyn/bug/#1434`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window, not runtime validation. Licensing is not an admission criterion (upstream uses MIT).

- [官方 README / Official README](https://github.com/davidjerleke/embla-carousel/blob/4d53e141109ce722c032da01a6f4aae162bb76f6/README.md)
- [工作区清单 / package.json](https://github.com/davidjerleke/embla-carousel/blob/4d53e141109ce722c032da01a6f4aae162bb76f6/package.json)
- [官方文档站点 / Official website](https://www.embla-carousel.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/davidjerleke/embla-carousel)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:00:52.215357Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "embla-carousel",
    "name": "Embla Carousel",
    "repository": "davidjerleke/embla-carousel",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzYzNDc1MTI=",
    "category": "development",
    "summary": {
      "zh-CN": "零依赖、无预设样式的前端轮播交互 TypeScript 组件库，提供高精度触控滑动引擎、React/Vue/Svelte/Solid 官方封装包及自动播放、淡入淡出、无障碍与 SSR 插件。",
      "en": "Lightweight, dependency-free, framework-agnostic TypeScript carousel library offering precision swipe physics, official React/Vue/Svelte/Solid bindings, and modular autoplay, fade, accessibility, and SSR plugins."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:00:52.215357Z",
        "en": "2026-12-30T04:00:52.215357Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为前端开发与网页生成编码智能体提供零依赖、无样式锁定的轮播基础原语及 React/Vue/Svelte/Solid/SSR/无障碍插件，便于自动生成高可靠性的触控轮播界面。",
        "en": "Gives frontend coding agents a zero-dependency, unstyled carousel primitive with typed React, Vue, Svelte, Solid, SSR, and accessibility packages for generating reliable touch-enabled UI carousels."
      },
      "source_url": "https://github.com/davidjerleke/embla-carousel/blob/4d53e141109ce722c032da01a6f4aae162bb76f6/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/davidjerleke/embla-carousel/commit/4d53e141109ce722c032da01a6f4aae162bb76f6",
        "occurred_at": "2026-12-28T19:07:23Z",
        "reviewed_at": "2026-12-30T04:00:52.215357Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "合并缺陷修复 PR #1435 的仓库提交，证明近三个日历月复核窗口内有活跃维护；不代表实机运行验证。",
          "en": "Merge commit #1435 fixing issue #1434 establishes repository activity within the three-calendar-month review window, not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/davidjerleke/embla-carousel/blob/4d53e141109ce722c032da01a6f4aae162bb76f6/README.md"
      },
      {
        "title": "工作区清单 / package.json",
        "url": "https://github.com/davidjerleke/embla-carousel/blob/4d53e141109ce722c032da01a6f4aae162bb76f6/package.json"
      },
      {
        "title": "官方文档站点 / Official website",
        "url": "https://www.embla-carousel.com"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/davidjerleke/embla-carousel"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "dependency-free-carousel-motion-engine",
        "touch-swipe-physics-and-snap-control",
        "multi-framework-carousel-bindings",
        "ssr-accessibility-and-autoplay-carousel-plugins"
      ],
      "inputs": [
        "source-code",
        "html-css",
        "browser-dom"
      ],
      "outputs": [
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "npm install embla-carousel",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "davidjerleke/embla-carousel",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzYzNDc1MTI=",
    "stargazers_count": 8727,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:00:43.957959Z",
    "source_url": "https://api.github.com/repos/davidjerleke/embla-carousel"
  }
}
```

</details>
