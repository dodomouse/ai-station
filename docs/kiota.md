# kiota

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/kiota](https://github.com/microsoft/kiota)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3865 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

根据 OpenAPI 描述选择接口，生成强类型 HTTP 客户端代码。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/kiota/blob/01cde336438a9eb39c0196c0d49cf64e8942d10b/README.md)了解命令行。
- **输入与输出**　JSON/YAML → 源代码

### 环境要求

示例使用 Kiota CLI + OpenAPI。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`Generating SDKs`](https://github.com/microsoft/kiota/blob/01cde336438a9eb39c0196c0d49cf64e8942d10b/README.md#L11) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/kiota) 在 2026-12-30T14:30:51Z 记录了 3865 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T22:36:10Z · commit](https://github.com/microsoft/kiota/commit/01cde336438a9eb39c0196c0d49cf64e8942d10b)。

本次为文档复核，未安装或运行上游项目。

## English

Select operations from OpenAPI descriptions and generate typed HTTP clients.

### Features

- [Upstream reference](https://github.com/microsoft/kiota/blob/01cde336438a9eb39c0196c0d49cf64e8942d10b/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → code

### Requirements

The example uses Kiota CLI + OpenAPI.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`Generating SDKs`](https://github.com/microsoft/kiota/blob/01cde336438a9eb39c0196c0d49cf64e8942d10b/README.md#L11) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/kiota) recorded 3865 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T22:36:10Z](https://github.com/microsoft/kiota/commit/01cde336438a9eb39c0196c0d49cf64e8942d10b).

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
    "id": "kiota",
    "name": "kiota",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/kiota",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjM2NjUzNjY=",
    "category": "development",
    "summary": {
      "zh-CN": "根据 OpenAPI 描述选择接口，生成强类型 HTTP 客户端代码。",
      "en": "Select operations from OpenAPI descriptions and generate typed HTTP clients."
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
        "zh-CN": "根据 OpenAPI 描述选择接口，生成强类型 HTTP 客户端代码。上游示例或接入说明见 Generating SDKs。",
        "en": "Select operations from OpenAPI descriptions and generate typed HTTP clients. See Generating SDKs in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/kiota/blob/01cde336438a9eb39c0196c0d49cf64e8942d10b/README.md#L11"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/kiota/commit/01cde336438a9eb39c0196c0d49cf64e8942d10b",
        "occurred_at": "2026-12-22T22:36:10Z",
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
        "url": "https://github.com/microsoft/kiota/blob/01cde336438a9eb39c0196c0d49cf64e8942d10b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/kiota/blob/01cde336438a9eb39c0196c0d49cf64e8942d10b/README.md#L11"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/kiota"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "select-operations-openapi-descriptions-generate-typed-http-clients",
        "developer-tooling"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/kiota",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjM2NjUzNjY=",
    "stargazers_count": 3865,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/kiota"
  }
}
```

</details>
