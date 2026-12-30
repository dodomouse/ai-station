# amis

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[baidu/amis](https://github.com/baidu/amis)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 18890 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

用 JSON 描述表单、表格和页面，让前端应用渲染工具生成的界面配置。

### 环境要求

示例环境为 Node.js, npm, amis。安装与配置参见[对应版本的项目说明](https://github.com/baidu/amis/blob/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5/README.md)。

### 使用限制

本地示例需按开发指南使用 --legacy-peer-deps 安装依赖，启动命令用于开发预览。

### 开始使用

1. 打开[上游用法](https://github.com/baidu/amis/blob/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5/README.md#L45)，按示例准备输入和参数。入口为 `npm start`。
2. 挂载最小示例，修改一项输入，检查页面渲染结果和事件回调。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/baidu/amis)于 2026-12-30T14:29:13Z 记录 18890 Star，达到 1,000 Star 的收录门槛。[2026-12-07 的提交](https://github.com/baidu/amis/commit/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Render JSON descriptions of forms, tables and pages as web interfaces for generated configurations.

### Requirements

The example uses Node.js, npm, amis. See the [project guide at the reviewed revision](https://github.com/baidu/amis/blob/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5/README.md) for setup details.

### Limitations

Use --legacy-peer-deps as documented for the local demo. The start command runs a development preview.

### Getting started

1. Follow the [upstream example](https://github.com/baidu/amis/blob/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5/README.md#L45) to prepare the inputs and arguments for `npm start`.
2. Mount a minimal example, change one input and inspect the rendered view and event callback.

### Review and sources

The [GitHub API](https://api.github.com/repos/baidu/amis) snapshot at 2026-12-30T14:29:13Z recorded 18890 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-07](https://github.com/baidu/amis/commit/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "amis",
    "name": "amis",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "baidu/amis",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODM4NzQyNDQ=",
    "category": "development",
    "summary": {
      "zh-CN": "用 JSON 描述表单、表格和页面，让前端应用渲染工具生成的界面配置。",
      "en": "Render JSON descriptions of forms, tables and pages as web interfaces for generated configurations."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 JSON 描述表单、表格和页面，让前端应用渲染工具生成的界面配置。",
        "en": "Render JSON descriptions of forms, tables and pages as web interfaces for generated configurations."
      },
      "source_url": "https://github.com/baidu/amis/blob/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5/README.md#L45"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/baidu/amis/commit/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5",
        "occurred_at": "2026-12-07T08:01:04Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/baidu/amis/blob/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/baidu/amis/blob/b07b9e53a69eacb5dc179b17f28fe8b7e86092c5/README.md#L45"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/baidu/amis"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "json-ui-rendering",
        "form-generation"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "npm start",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "baidu/amis",
    "stargazers_count": 18890,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/baidu/amis",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODM4NzQyNDQ=",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
