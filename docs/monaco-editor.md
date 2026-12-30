# monaco-editor

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/monaco-editor](https://github.com/microsoft/monaco-editor)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 47103 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在网页中嵌入代码编辑器，提供语法高亮和语言补全。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/monaco-editor/blob/0418f2436ebd5e7af507e42d78d060091d3d8b80/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → HTML/CSS

### 环境要求

示例使用 JavaScript + ESM。

### 使用限制

宿主框架和渲染环境会影响组件行为。需要在目标环境检查布局和交互。

### 开始使用

1. 参照 [`monaco-editor`](https://github.com/microsoft/monaco-editor/blob/0418f2436ebd5e7af507e42d78d060091d3d8b80/README.md#L3) 核对所需文件和配置。
2. 在示例页面挂载一个组件，传入数据并检查交互。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/monaco-editor) 在 2026-12-30T14:29:26Z 记录了 47103 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-14T19:34:45Z · commit](https://github.com/microsoft/monaco-editor/commit/0418f2436ebd5e7af507e42d78d060091d3d8b80)。

本次为文档复核，未安装或运行上游项目。

## English

Embed a browser code editor and offer syntax highlighting and completion.

### Features

- [Upstream reference](https://github.com/microsoft/monaco-editor/blob/0418f2436ebd5e7af507e42d78d060091d3d8b80/README.md) · JS/TS SDK
- **Inputs and outputs**　code → HTML/CSS

### Requirements

The example uses JavaScript + ESM.

### Limitations

The host framework and renderer affect component behavior. Check layout and interaction in the target environment.

### Getting started

1. Open the upstream instructions at [`monaco-editor`](https://github.com/microsoft/monaco-editor/blob/0418f2436ebd5e7af507e42d78d060091d3d8b80/README.md#L3) and check the settings for that revision.
2. Mount one component in a sample view, supply data and check interactions.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/monaco-editor) recorded 47103 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-14T19:34:45Z](https://github.com/microsoft/monaco-editor/commit/0418f2436ebd5e7af507e42d78d060091d3d8b80).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "monaco-editor",
    "name": "monaco-editor",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/monaco-editor",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MDYzMDg0NA==",
    "category": "development",
    "summary": {
      "zh-CN": "在网页中嵌入代码编辑器，提供语法高亮和语言补全。",
      "en": "Embed a browser code editor and offer syntax highlighting and completion."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在网页中嵌入代码编辑器，提供语法高亮和语言补全。上游示例或接入说明见 monaco-editor。",
        "en": "Embed a browser code editor and offer syntax highlighting and completion. See monaco-editor in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/monaco-editor/blob/0418f2436ebd5e7af507e42d78d060091d3d8b80/README.md#L3"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/monaco-editor/commit/0418f2436ebd5e7af507e42d78d060091d3d8b80",
        "occurred_at": "2026-12-14T19:34:45Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/monaco-editor/blob/0418f2436ebd5e7af507e42d78d060091d3d8b80/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/monaco-editor/blob/0418f2436ebd5e7af507e42d78d060091d3d8b80/README.md#L3"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/monaco-editor"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "embed-browser-code-editor-offer-syntax-highlighting-completion",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/monaco-editor",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MDYzMDg0NA==",
    "stargazers_count": 47103,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/monaco-editor"
  }
}
```

</details>
