# TanStack Table

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[TanStack/table](https://github.com/TanStack/table)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 28924 |
| 评估时间 / Evaluated at | 2026-12-30T04:02:34.835722Z |

## 中文

用 React、Vue 等框架的 JS/TS 适配器把数据和列定义转换为可筛选、排序、分组和选择的行模型，供应用渲染自定义表格。

销售明细页可把订单作为行、地区和金额作为列。先筛选日期范围，再按地区分组汇总金额，最后由页面组件展示汇总值和选中行。

### 开始使用

在 React 项目中安装与项目版本匹配的 `@tanstack/react-table`。本文所引版本从包入口导出 `useTable`，用它连接数据和列定义。要让编码智能体读取对应版本的示例，在项目中运行 `npx @tanstack/intent@latest install`。

[使用说明](https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/README.md) · [固定版本的 packages/react-table/src/index.ts](https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/packages/react-table/src/index.ts) · [构建清单](https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/package.json)

### 环境与限制

核心只处理表格逻辑。应用负责 HTML、样式和交互控件。随适配器发布的智能体技能要求 v9 或更高版本，旧项目要核对对应版本的 API。

### 收录依据

编码智能体可以根据已有数据结构生成列定义，并把排序和分组状态接入自定义界面。

[GitHub 快照来源](https://api.github.com/repos/TanStack/table)记录了 28,924 星，达到 1,000 星门槛。[2026-12-28 提交](https://github.com/TanStack/table/commit/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4)移除 Angular 发布包中失效的 sourceMappingURL 引用。

本次为文档复核，未安装或运行上游项目。

## English

Build custom grids with JS/TS adapters for React, Vue and other frameworks. Row data and column definitions produce a filterable, sortable, grouped row model with selection state.

For a sales dashboard, use orders as rows with region and amount columns. Filter by date, group by region and aggregate the amounts. Render the totals and selected rows in your own components.

### Getting started

Install the matching `@tanstack/react-table` package in a React project. The linked revision exports `useTable` for connecting data and columns. Run `npx @tanstack/intent@latest install` in the project to configure access to versioned guidance for coding agents.

[README](https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/README.md) · [Pinned packages/react-table/src/index.ts](https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/packages/react-table/src/index.ts) · [Build manifest](https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/package.json)

### Requirements and limits

The application supplies markup, styles and controls. Bundled agent skills require v9 or later. Check the adapter API for the installed version before using examples.

### Review and sources

A coding agent can map a data schema to column definitions and connect sorting and grouping state to a custom UI.

The [GitHub snapshot](https://api.github.com/repos/TanStack/table) recorded 28,924 stars, meeting the 1,000-star threshold. [Commit on 2026-12-28](https://github.com/TanStack/table/commit/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4) — Removed a dangling sourceMappingURL from the published Angular bundle.

This is a documentation review. The upstream software was not installed or run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T04:02:34.835722Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "tanstack-table",
    "name": "TanStack Table",
    "repository": "TanStack/table",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MTQ4NzA1OA==",
    "category": "development",
    "summary": {
      "zh-CN": "用 React、Vue 等框架的 JS/TS 适配器把数据和列定义转换为可筛选、排序、分组和选择的行模型，供应用渲染自定义表格。",
      "en": "Build custom grids with JS/TS adapters for React, Vue and other frameworks. Row data and column definitions produce a filterable, sortable, grouped row model with selection state."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T04:02:34.835722Z",
        "en": "2026-12-30T04:02:34.835722Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编码智能体可以根据已有数据结构生成列定义，并把排序和分组状态接入自定义界面。",
        "en": "A coding agent can map a data schema to column definitions and connect sorting and grouping state to a custom UI."
      },
      "source_url": "https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/README.md"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "occurred_at": "2026-12-28T04:42:11Z",
        "url": "https://github.com/TanStack/table/commit/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4",
        "reviewed_at": "2026-12-30T04:02:34.835722Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "移除 Angular 发布包中失效的 sourceMappingURL 引用。",
          "en": "Removed a dangling sourceMappingURL from the published Angular bundle."
        }
      }
    ],
    "sources": [
      {
        "title": "packages/react-table/src/index.ts",
        "url": "https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/packages/react-table/src/index.ts"
      },
      {
        "title": "README.md",
        "url": "https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/README.md"
      },
      {
        "title": "package.json",
        "url": "https://github.com/TanStack/table/blob/fd32d8eaf8140fc2c1eba45fa923d50c171a0cf4/package.json"
      },
      {
        "title": "GitHub repository",
        "url": "https://api.github.com/repos/TanStack/table"
      }
    ],
    "discovery": {
      "kind": "x_search",
      "domains": [
        "x_curator"
      ],
      "x_sources": [
        "https://x.com/search?q=from%3AJackmudr%20%28github%20OR%20%E5%BC%80%E6%BA%90%29&src=typed_query&f=top"
      ]
    },
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk",
        "agent-skill"
      ],
      "capabilities": [
        "table-sorting",
        "column-filtering",
        "row-grouping",
        "data-aggregation",
        "row-selection"
      ],
      "inputs": [
        "sql-tabular-data",
        "source-code"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform",
        "browser"
      ],
      "callable_entrypoint": "import { useTable } from '@tanstack/react-table'",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "TanStack/table",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MTQ4NzA1OA==",
    "stargazers_count": 28924,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T04:02:29.012194Z",
    "source_url": "https://api.github.com/repos/TanStack/table"
  }
}
```

</details>
