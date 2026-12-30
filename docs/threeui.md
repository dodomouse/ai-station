# ThreeUI Community

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[MengTo/threeui](https://github.com/MengTo/threeui)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 7959 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:03.572678Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:31.798481Z |

## 中文

ThreeUI Community 是 ThreeUI 的免登录开源社区版本与交互式 React 组件库（代码采用 MIT 许可，发布的 npm 包名为 `@designcodeio/threeui`），保留与主站一致的浏览界面、搜索、主题切换、实时渲染器、参数控制面板、变体选择器与源码查看器。

对于前端工程师与 UI/网页生成智能体，项目既可作为本地运行的可视化交互组件目录（含 50 个父级组件与 164 个可浏览结果），也可直接通过 npm 按根入口或单组件子路径导入到 React 首屏（Hero）与交互页面中。

### 主要功能

- 完整开源社区组件集：包含 50 个 Community 父级组件、111 条路由、141 条免费变体记录与 23 个单例组件（共 164 个浏览条目）及配套运行资源，无账号登录或结账运行时依赖。
- 标准 React npm 组件包：支持 `npm install @designcodeio/threeui`，既可从顶层导入组件与 `@designcodeio/threeui/style.css`，也可通过 `@designcodeio/threeui/components/<Name>` 子路径按需引入以缩减开发期依赖图。
- 本地交互式预览与源码浏览：克隆仓库后可通过 Vite（`npm run dev`）在本地浏览全部免费组件的实时渲染器、交互参数控件与实现源码。

### 环境要求

- Node.js / npm 环境与现代 Web 浏览器（基于 Vite、TypeScript 与 React 构建）。
- 对于需要渲染完整 HTML 文档的组件，需将 `node_modules/@designcodeio/threeui/lib-dist/assets/` 下的运行时文件复制到宿主应用的 `public` 目录，或配置组件的 `sourceUrl` / `assetBaseUrl` 属性。

### 使用限制

- 公开仓库仅包含免费的 Community 组件；Pro 与 Beta 组件源码未发布到该开源仓库与公共 npm 包（Pro 订阅用户需通过 `@designcodeio/threeui-cli` 登录获取授权包）。
- 仓库除代码 MIT `LICENSE` 外，另附 `ASSET-LICENSES.md`、`FONT-LICENSES.md` 与 `THIRD_PARTY_NOTICES.md`，复用内置图像与字体资源时应一并核对对应声明。
- 本次为文档复核，未安装或运行上游项目。

### 开始使用

1. 在现有 React 项目中执行 `npm install @designcodeio/threeui`，或克隆仓库运行 `npm install && npm run dev` 打开本地组件目录。
2. 在代码中导入组件与共享样式（例如 `import { AtTheHorizon } from "@designcodeio/threeui"` 与 `import "@designcodeio/threeui/style.css"`，或使用 `@designcodeio/threeui/components/AtTheHorizon` 子路径）。
3. 若所选组件依赖外部运行时静态资源，按 README 说明同步 `lib-dist/assets/` 至项目公共静态目录或指定 `assetBaseUrl`。

### 收录与来源

AI 时代任务可用性已依据官方 README 与 `package.json` 导出清单核对。Star 为 2026-12-30T04:01:31.798481Z 的 GitHub API 快照（7959），满足总 Star ≥ 1,000 条件。

近期活动：[2026-11-29 · PR #47](https://github.com/MengTo/threeui/pull/47)（窗口内 PR 更新活动）。

本次为文档复核，未安装或运行上游项目。PR 或 issue 仅作为近三个日历月内的仓库活动证据，不代表变更已合并或问题已修复。许可不作为本次准入条件（代码采用 MIT 许可）。

- [官方 README / Official README](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/README.md)
- [包配置清单 / package.json](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/package.json)
- [应用页面入口 / index.html](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/index.html)
- [官方网站 / Official website](https://threeui.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/MengTo/threeui)

## English

ThreeUI Community is the MIT-licensed, login-free open-source edition of ThreeUI (`@designcodeio/threeui`), shipping an interactive browse catalog alongside reusable React components, live renderers, controls, variant pickers, and full Community implementation source.

Developers and frontend coding agents can either run the Vite catalog locally to inspect 50 parent components (164 browseable variants and singletons) or install `@designcodeio/threeui` from npm to embed interactive visual hero components directly into React applications.

### Features

- Complete Community component catalog: provides 50 Community parent components, 111 routes, and 141 free variant records plus 23 singleton components (164 browse results) with zero authentication or checkout runtime.
- Subpath-exportable React package: installs via `npm install @designcodeio/threeui`, supporting root imports plus `@designcodeio/threeui/style.css` or minimal-graph subpath imports (`@designcodeio/threeui/components/<Name>`).
- Self-hosted interactive browser shell: runs locally with `npm install && npm run dev` (`npm run build` for publication/type checks) to inspect live renderers, controls, and code tabs.

### Requirements

- Node.js / npm and a modern web browser (Vite + TypeScript + React stack).
- Components that render full HTML documents require copying runtime files from `node_modules/@designcodeio/threeui/lib-dist/assets/` into the host app's public directory, or overriding `sourceUrl` / `assetBaseUrl` props where supported.

### Limitations

- Pro and Beta components are excluded from the public repository and npm package (accessing Pro source requires an active subscription via `npx @designcodeio/threeui-cli`).
- Review `ASSET-LICENSES.md`, `FONT-LICENSES.md`, and `THIRD_PARTY_NOTICES.md` alongside the MIT code `LICENSE` when redistributing bundled assets or fonts.
- This is a documentation review; the upstream software was not installed or run.

### Getting started

1. Install the React library via `npm install @designcodeio/threeui`, or clone the repository and run `npm install && npm run dev` to launch the local component catalog.
2. Import a component and stylesheet—for example `import { AtTheHorizon } from "@designcodeio/threeui"` and `import "@designcodeio/threeui/style.css"` (or `@designcodeio/threeui/components/AtTheHorizon`).
3. Copy any required runtime assets from `node_modules/@designcodeio/threeui/lib-dist/assets/` to your public folder or configure `assetBaseUrl` / `sourceUrl`.

### Review and sources

The documented AI-era task usability was reviewed against the official README and `package.json` exports. The Star snapshot at 2026-12-30T04:01:31.798481Z is 7959, meeting the total-Star threshold of 1,000.

Recent activity: [2026-11-29 · PR #47](https://github.com/MengTo/threeui/pull/47).

This is a documentation review; the upstream software was not installed or run. A PR or issue establishes repository activity within the review window only, not a merged change or resolved issue. Licensing is not an admission criterion (code uses MIT).

- [官方 README / Official README](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/README.md)
- [包配置清单 / package.json](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/package.json)
- [应用页面入口 / index.html](https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/index.html)
- [官方网站 / Official website](https://threeui.com)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/MengTo/threeui)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:03.572678Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "threeui",
    "name": "ThreeUI Community",
    "aliases": {
      "en": [
        "ThreeUI",
        "@designcodeio/threeui"
      ],
      "zh-CN": [
        "ThreeUI",
        "@designcodeio/threeui"
      ]
    },
    "repository": "MengTo/threeui",
    "repo_node_id": "R_kgDOT_mgZg",
    "category": "development",
    "summary": {
      "zh-CN": "ThreeUI 免登录开源社区版交互式 React 组件库与可视化组件目录（@designcodeio/threeui），内置 50 个父级组件与 164 个可预览变体，支持子路径按需导入与本地 Vite 实时调试。",
      "en": "Open-source ThreeUI Community interactive React component library (@designcodeio/threeui) and Vite browse catalog featuring 50 parent components (164 free variants/singletons) with live renderers, parameter controls, and subpath imports."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:03.572678Z",
        "en": "2026-12-30T04:02:03.572678Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为前端开发与网页设计智能体提供可直接通过 npm 子路径导入的交互式 3D/视觉 React Hero 组件与完整开源实现源码。",
        "en": "Provides frontend coding agents with npm-installable interactive React visual hero components, subpath TypeScript exports, and complete reference source code."
      },
      "source_url": "https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/README.md"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/MengTo/threeui/pull/47",
        "occurred_at": "2026-11-29T15:06:40Z",
        "reviewed_at": "2026-12-30T04:02:03.572678Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "PR #47 在复核窗口内有更新记录，仅用于证明近三个日历月内仓库活动，不代表变更已合入或实机运行验证。",
          "en": "Activity on pull request #47 establishes repository activity within the three-calendar-month review window; it is not runtime validation or proof that a proposed change was merged."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/README.md"
      },
      {
        "title": "包配置清单 / package.json",
        "url": "https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/package.json"
      },
      {
        "title": "应用页面入口 / index.html",
        "url": "https://github.com/MengTo/threeui/blob/68802d5428071ada5c20db8094b1649e6bb770ed/index.html"
      },
      {
        "title": "官方网站 / Official website",
        "url": "https://threeui.com"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/MengTo/threeui"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk",
        "web-ui"
      ],
      "capabilities": [
        "interactive-3d-and-shader-react-components",
        "browsable-component-variant-catalog",
        "subpath-tree-shakeable-react-imports",
        "interactive-hero-and-template-rendering"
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
      "callable_entrypoint": "import { AtTheHorizon } from \"@designcodeio/threeui\"",
      "constraints": [
        "requires-browser-runtime",
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "MengTo/threeui",
    "repo_node_id": "R_kgDOT_mgZg",
    "stargazers_count": 7959,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:31.798481Z",
    "source_url": "https://api.github.com/repos/MengTo/threeui"
  }
}
```

</details>
