# cherry-markdown

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/cherry-markdown](https://github.com/Tencent/cherry-markdown)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 文档与效率 / Documents and productivity |
| 状态 / Status | 已收录 / Included |
| Star | 4954 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在网页内编辑并实时预览 Markdown，便于审阅模型生成的文档。

### 环境要求

示例环境为 JavaScript, npm, cherry-markdown。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/cherry-markdown/blob/ec23f202b6d09e56220f5f783936650a9a28ae2e/README.md)。

### 使用限制

初始化时要提供已存在的容器 ID，接收外部内容时需单独配置过滤选项。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/cherry-markdown/blob/ec23f202b6d09e56220f5f783936650a9a28ae2e/README.md#L100)，按示例准备输入和参数。入口为 `new Cherry`。
2. 输入含代码块的 Markdown，检查预览的换行和代码格式。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/cherry-markdown)于 2026-12-30T14:29:14Z 记录 4954 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/Tencent/cherry-markdown/commit/ec23f202b6d09e56220f5f783936650a9a28ae2e)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Embed Markdown editing and live preview in a web app to review model-generated documents.

### Requirements

The example uses JavaScript, npm, cherry-markdown. See the [project guide at the reviewed revision](https://github.com/Tencent/cherry-markdown/blob/ec23f202b6d09e56220f5f783936650a9a28ae2e/README.md) for setup details.

### Limitations

Provide an existing container ID and configure filtering explicitly for external content.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/cherry-markdown/blob/ec23f202b6d09e56220f5f783936650a9a28ae2e/README.md#L100) to prepare the inputs and arguments for `new Cherry`.
2. Enter Markdown with a code block and check line breaks and formatting in the preview.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/cherry-markdown) snapshot at 2026-12-30T14:29:14Z recorded 4954 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/Tencent/cherry-markdown/commit/ec23f202b6d09e56220f5f783936650a9a28ae2e) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cherry-markdown",
    "name": "cherry-markdown",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/cherry-markdown",
    "repo_node_id": "R_kgDOGOI0LQ",
    "category": "productivity",
    "summary": {
      "zh-CN": "在网页内编辑并实时预览 Markdown，便于审阅模型生成的文档。",
      "en": "Embed Markdown editing and live preview in a web app to review model-generated documents."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在网页内编辑并实时预览 Markdown，便于审阅模型生成的文档。",
        "en": "Embed Markdown editing and live preview in a web app to review model-generated documents."
      },
      "source_url": "https://github.com/Tencent/cherry-markdown/blob/ec23f202b6d09e56220f5f783936650a9a28ae2e/README.md#L100"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/cherry-markdown/commit/ec23f202b6d09e56220f5f783936650a9a28ae2e",
        "occurred_at": "2026-12-30T07:38:04Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent/cherry-markdown/blob/ec23f202b6d09e56220f5f783936650a9a28ae2e/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/cherry-markdown/blob/ec23f202b6d09e56220f5f783936650a9a28ae2e/README.md#L100"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/cherry-markdown"
      }
    ],
    "ai_profile": {
      "subdomain": "ui-frontend-design",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "markdown-editing",
        "markdown-preview"
      ],
      "inputs": [
        "markdown"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "new Cherry",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/cherry-markdown",
    "stargazers_count": 4954,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/cherry-markdown",
    "repo_node_id": "R_kgDOGOI0LQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
