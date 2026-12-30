# Lucide

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[lucide-icons/lucide](https://github.com/lucide-icons/lucide)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 26858 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:03.572653Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T04:01:31.798481Z |

## 中文

Lucide 是由社区维护的开源矢量图标工具库（源自 Feather Icons 分支），收录 2,000 余个风格统一的 SVG 矢量图标及分类元数据（`icons/`、`categories/`），并提供面向主流前端与移动端框架的官方按需加载组件包。

在 AI 编码智能体自动生成 Web 应用、桌面界面、演示幻灯片或信息图时，可直接安装并按名称按需导入 `lucide`、`lucide-react`、`@lucide/vue`、`@lucide/svelte`、`lucide-solid`、`lucide-preact`、`lucide-react-native` 或 `@lucide/angular`，避免手写失真或不一致的内联 SVG 路径。

### 主要功能

- **2,000+ 统一规范的 SVG 矢量图标**：所有图标遵循一致的描边与网格设计规范，并在仓库中配套结构化标签与分类 JSON 元数据（`icon.schema.json`、`category.schema.json`）。
- **多框架官方组件包**：提供原生 JS（`lucide`）、React（`lucide-react`）、Vue（`@lucide/vue`）、Svelte（`@lucide/svelte`）、Solid（`lucide-solid`）、Preact（`lucide-preact`）、React Native（`lucide-react-native`）与 Angular（`@lucide/angular`）等官方适配包。
- **按需 Tree-shaking 与属性定制**：支持通过组件属性灵活调整图标尺寸、颜色、描边宽度与无障碍属性，仅打包实际引用的图标。

### 环境要求

- 直接使用原始 `.svg` 文件时无运行时依赖；使用框架组件包时需具备对应的前端或 React Native 工程与 npm/pnpm/Yarn 包管理器。
- 本地构建与校验上游 Monorepo 需 Node.js 与 `pnpm`。

### 使用限制

- 仓库包含明确的商标标识声明（`BRAND_LOGOS_STATEMENT.md` 与 `brand-stopwords.json`），定位于通用界面与功能符号库，不作为第三方商业品牌 Logo 图库维护。
- 上游 README 徽标声明主体采用 ISC 许可（详见 `lucide.dev/license` 与仓库 `LICENSE`，含 Feather Icons 历史部分说明）。
- 本次为文档复核，未安装或运行上游项目。许可不作为本次准入条件。

### 开始使用

1. 在 [lucide.dev/icons](https://lucide.dev/icons/) 按语义标签检索图标，并在 [lucide.dev/packages](https://lucide.dev/packages) 选择目标框架包。
2. 在工程中安装对应包（例如 React 工程运行 `npm install lucide-react`，原生 Web 工程运行 `npm install lucide`）。
3. 按需导入具体图标组件并配置 `size`、`color` 或 `strokeWidth` 属性渲染到界面中。

### 收录与来源

AI 任务用途已依据官方文档与包结构核对。Star 为 2026-12-30T04:01:31.798481Z 的 GitHub API 快照（26858），达到总量 ≥ 1,000 条件。

近期活动：[2026-12-29 · commit](https://github.com/lucide-icons/lucide/commit/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5)（`chore(metadata): share the telephone tag and inherit phone categories…`）。

本次为文档复核，未安装或运行上游项目。所引提交仅作为窗口内维护活动证据，不代表实机运行验证。许可不作为本次准入条件。

- [官方 README / Official README](https://github.com/lucide-icons/lucide/blob/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5/README.md)
- [包清单 / package.json](https://github.com/lucide-icons/lucide/blob/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5/package.json)
- [官方网站与图标检索 / Official website](https://lucide.dev)
- [官方包列表 / Official packages](https://lucide.dev/packages)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/lucide-icons/lucide)

## English

Lucide is a community-maintained open-source vector icon library (originally forked from Feather Icons) providing 2,000+ consistent SVG icons, structured tag/category metadata, and official tree-shakable packages across major web and mobile UI frameworks.

AI coding agents scaffolding web dashboards, mobile screens, prototypes, or diagrams can import semantic icons directly from `lucide`, `lucide-react`, `@lucide/vue`, `@lucide/svelte`, `lucide-solid`, `lucide-preact`, `lucide-react-native`, or `@lucide/angular` instead of hallucinating raw SVG path strings.

### Features

- **2,000+ consistent SVG icons with metadata**: Ships raw `.svg` files (`icons/`) paired with searchable JSON tag and category schemas (`icon.schema.json`, `category.schema.json`).
- **Official multi-framework packages**: Publishes `lucide` (vanilla JS), `lucide-react`, `@lucide/vue`, `@lucide/svelte`, `lucide-solid`, `lucide-preact`, `lucide-react-native`, and `@lucide/angular`.
- **Tree-shakable and customizable**: Exports individual icon components supporting size, stroke width, color, and standard SVG/DOM attributes.

### Requirements

- Raw SVG files can be used in any digital or print workflow; framework packages require a matching JavaScript/TypeScript framework setup and npm/pnpm/Yarn.
- Building and linting the upstream monorepo requires Node.js and `pnpm`.

### Limitations

- Governed by upstream brand-logo rules (`BRAND_LOGOS_STATEMENT.md`); it focuses on general UI and symbolic icons rather than third-party corporate brand logos.
- Upstream README badges note ISC licensing (`lucide.dev/license` and `LICENSE`, covering Feather-derived portions as documented upstream).
- This is a documentation review; the upstream software was not installed or run. Licensing is not an admission criterion.

### Getting started

1. Search icons by keyword or category at [lucide.dev/icons](https://lucide.dev/icons/) and pick your framework adapter at [lucide.dev/packages](https://lucide.dev/packages).
2. Install the package for your stack (for example `npm install lucide-react` for React or `npm install lucide` for vanilla JavaScript).
3. Import named icon components and customize size, color, and stroke width props in your UI.

### Review and sources

The documented AI task use was reviewed against the official README and `package.json`. The Star snapshot at 2026-12-30T04:01:31.798481Z records 26858 Stars, meeting the total-Star threshold of 1,000.

Recent activity: [2026-12-29 · commit](https://github.com/lucide-icons/lucide/commit/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5) (`chore(metadata): share the telephone tag and inherit phone categories…`).

This is a documentation review; the upstream software was not installed or run. The cited commit establishes repository activity within the review window only, not runtime validation. Licensing is not an admission criterion.

- [官方 README / Official README](https://github.com/lucide-icons/lucide/blob/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5/README.md)
- [包清单 / package.json](https://github.com/lucide-icons/lucide/blob/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5/package.json)
- [官方网站与图标检索 / Official website](https://lucide.dev)
- [官方包列表 / Official packages](https://lucide.dev/packages)
- [GitHub 元数据 / Repository metadata](https://api.github.com/repos/lucide-icons/lucide)

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:03.572653Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "lucide",
    "name": "Lucide",
    "repository": "lucide-icons/lucide",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzA3MjI5NDk=",
    "category": "development",
    "summary": {
      "zh-CN": "收录 2,000+ 矢量 SVG 图标与分类元数据的开源图标工具库，提供原生 JS、React（lucide-react）、Vue、Svelte、Solid、React Native 与 Angular 按需导入组件包。",
      "en": "Open-source icon toolkit of 2,000+ consistent SVG icons and tag metadata with tree-shakable packages for vanilla JS (`lucide`), React (`lucide-react`), Vue, Svelte, Solid, Preact, React Native, and Angular."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:03.572653Z",
        "en": "2026-12-30T04:02:03.572653Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 AI 编码智能体生成 Web、移动端应用与演示界面提供语义化命名、风格统一且支持按需 Tree-shaking 的 2,000+ 标准矢量图标组件。",
        "en": "Gives AI coding agents 2,000+ semantically named, tree-shakable SVG icon components across React, Vue, Svelte, Angular, React Native, and vanilla JS so generated UIs have clean, consistent iconography."
      },
      "source_url": "https://github.com/lucide-icons/lucide/blob/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/lucide-icons/lucide/commit/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5",
        "occurred_at": "2026-12-29T17:45:44Z",
        "reviewed_at": "2026-12-30T04:02:03.572653Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录的图标分类元数据提交，证明近 3 个日历月复核窗口内有维护活动，不代表实机运行验证。",
          "en": "The recorded GitHub icon metadata commit establishes repository activity within the three-calendar-month review window; it is not runtime validation."
        }
      }
    ],
    "sources": [
      {
        "title": "官方 README / Official README",
        "url": "https://github.com/lucide-icons/lucide/blob/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5/README.md"
      },
      {
        "title": "包清单 / package.json",
        "url": "https://github.com/lucide-icons/lucide/blob/2be8263e72a5ec3b8ca07b4b64ed5385a5a545b5/package.json"
      },
      {
        "title": "官方网站与图标检索 / Official website",
        "url": "https://lucide.dev"
      },
      {
        "title": "官方包列表 / Official packages",
        "url": "https://lucide.dev/packages"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/lucide-icons/lucide"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "open-source-svg-icon-library",
        "multi-framework-icon-components",
        "consistent-vector-ui-symbology",
        "tree-shakable-icon-packages"
      ],
      "inputs": [
        "source-code",
        "svg-diagram"
      ],
      "outputs": [
        "svg-diagram",
        "html-css",
        "browser-dom"
      ],
      "platforms": [
        "browser",
        "cross-platform"
      ],
      "callable_entrypoint": "import { Search } from 'lucide-react'",
      "constraints": [
        "local-offline-capable"
      ]
    }
  },
  "snapshot": {
    "full_name": "lucide-icons/lucide",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzA3MjI5NDk=",
    "stargazers_count": 26858,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:01:31.798481Z",
    "source_url": "https://api.github.com/repos/lucide-icons/lucide"
  }
}
```

</details>
