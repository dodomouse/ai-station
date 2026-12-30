# griffel

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/griffel](https://github.com/microsoft/griffel)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1287 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

编写组件内样式，在构建期将 JavaScript 样式编译为 CSS。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/griffel/blob/04ffa4799b784f7a76a195e970f0f6512892923c/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → HTML/CSS

### 环境要求

示例使用 React + npm。

### 使用限制

宿主框架和渲染环境会影响组件行为。需要在目标环境检查布局和交互。

### 开始使用

1. 参照 [`npm install @griffel/react`](https://github.com/microsoft/griffel/blob/04ffa4799b784f7a76a195e970f0f6512892923c/README.md#L38) 核对所需文件和配置。
2. 在示例页面挂载一个组件，传入数据并检查交互。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/griffel) 在 2026-12-30T14:30:54Z 记录了 1287 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T08:28:32Z · commit](https://github.com/microsoft/griffel/commit/04ffa4799b784f7a76a195e970f0f6512892923c)。

本次为文档复核，未安装或运行上游项目。

## English

Declare styles in components and compile JavaScript styles to CSS ahead of time.

### Features

- [Upstream reference](https://github.com/microsoft/griffel/blob/04ffa4799b784f7a76a195e970f0f6512892923c/README.md) · JS/TS SDK
- **Inputs and outputs**　code → HTML/CSS

### Requirements

The example uses React + npm.

### Limitations

The host framework and renderer affect component behavior. Check layout and interaction in the target environment.

### Getting started

1. Open the upstream instructions at [`npm install @griffel/react`](https://github.com/microsoft/griffel/blob/04ffa4799b784f7a76a195e970f0f6512892923c/README.md#L38) and check the settings for that revision.
2. Mount one component in a sample view, supply data and check interactions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/griffel) recorded 1287 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-16T08:28:32Z](https://github.com/microsoft/griffel/commit/04ffa4799b784f7a76a195e970f0f6512892923c).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "griffel",
    "name": "griffel",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/griffel",
    "repo_node_id": "R_kgDOGiBWcg",
    "category": "development",
    "summary": {
      "zh-CN": "编写组件内样式，在构建期将 JavaScript 样式编译为 CSS。",
      "en": "Declare styles in components and compile JavaScript styles to CSS ahead of time."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "编写组件内样式，在构建期将 JavaScript 样式编译为 CSS。上游示例或接入说明见 npm install @griffel/react。",
        "en": "Declare styles in components and compile JavaScript styles to CSS ahead of time. See npm install @griffel/react in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/griffel/blob/04ffa4799b784f7a76a195e970f0f6512892923c/README.md#L38"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/griffel/commit/04ffa4799b784f7a76a195e970f0f6512892923c",
        "occurred_at": "2026-12-16T08:28:32Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/griffel/blob/04ffa4799b784f7a76a195e970f0f6512892923c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/griffel/blob/04ffa4799b784f7a76a195e970f0f6512892923c/README.md#L38"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/griffel"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "declare-styles-components-compile-javascript-styles-css-ahead-time",
        "ui-component-rendering"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install @griffel/react"
    }
  },
  "snapshot": {
    "full_name": "microsoft/griffel",
    "repo_node_id": "R_kgDOGiBWcg",
    "stargazers_count": 1287,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/griffel"
  }
}
```

</details>
