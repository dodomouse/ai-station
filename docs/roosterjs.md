# roosterjs

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/roosterjs](https://github.com/microsoft/roosterjs)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1312 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在网页中创建富文本编辑器，管理 HTML 内容与格式。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/roosterjs/blob/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5/README.md)了解JS/TS接口。
- **输入与输出**　HTML/CSS → HTML/CSS

### 环境要求

示例使用 JavaScript + browser。

### 使用限制

宿主框架和渲染环境会影响组件行为。需要在目标环境检查布局和交互。

### 开始使用

1. 参照 [`createEditor()`](https://github.com/microsoft/roosterjs/blob/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5/README.md#L29) 核对所需文件和配置。
2. 在示例页面挂载一个组件，传入数据并检查交互。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/roosterjs) 在 2026-12-30T14:30:54Z 记录了 1312 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T20:52:30Z · commit](https://github.com/microsoft/roosterjs/commit/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5)。

本次为文档复核，未安装或运行上游项目。

## English

Create browser rich text editors and manage HTML content and formatting.

### Features

- [Upstream reference](https://github.com/microsoft/roosterjs/blob/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5/README.md) · JS/TS SDK
- **Inputs and outputs**　HTML/CSS → HTML/CSS

### Requirements

The example uses JavaScript + browser.

### Limitations

The host framework and renderer affect component behavior. Check layout and interaction in the target environment.

### Getting started

1. Open the upstream instructions at [`createEditor()`](https://github.com/microsoft/roosterjs/blob/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5/README.md#L29) and check the settings for that revision.
2. Mount one component in a sample view, supply data and check interactions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/roosterjs) recorded 1312 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T20:52:30Z](https://github.com/microsoft/roosterjs/commit/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5).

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
    "id": "roosterjs",
    "name": "roosterjs",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/roosterjs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NzE0NTAxMQ==",
    "category": "development",
    "summary": {
      "zh-CN": "在网页中创建富文本编辑器，管理 HTML 内容与格式。",
      "en": "Create browser rich text editors and manage HTML content and formatting."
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
        "zh-CN": "在网页中创建富文本编辑器，管理 HTML 内容与格式。上游示例或接入说明见 createEditor()。",
        "en": "Create browser rich text editors and manage HTML content and formatting. See createEditor() in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/roosterjs/blob/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5/README.md#L29"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/roosterjs/commit/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5",
        "occurred_at": "2026-12-23T20:52:30Z",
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
        "url": "https://github.com/microsoft/roosterjs/blob/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/roosterjs/blob/ea539d94c0c9bf8f1322613aa30ca6a93e38b7f5/README.md#L29"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/roosterjs"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "create-browser-rich-text-editors-manage-html-content-formatting",
        "ui-component-rendering"
      ],
      "inputs": [
        "html-css"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/roosterjs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NzE0NTAxMQ==",
    "stargazers_count": 1312,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/roosterjs"
  }
}
```

</details>
