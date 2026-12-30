# OpenAPI.NET

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/OpenAPI.NET](https://github.com/microsoft/OpenAPI.NET)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1613 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

读写 OpenAPI 文档，解析外部引用并检查接口定义。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/OpenAPI.NET/blob/7dcd49404a498054eb5688f1551c805cb8044027/README.md)了解技术资料。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 .NET + OpenAPI.NET。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`OpenApiReaderSettings.LoadExternalRefs`](https://github.com/microsoft/OpenAPI.NET/blob/7dcd49404a498054eb5688f1551c805cb8044027/README.md#L87) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/OpenAPI.NET) 在 2026-12-30T14:30:51Z 记录了 1613 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-26T14:45:33Z · commit](https://github.com/microsoft/OpenAPI.NET/commit/7dcd49404a498054eb5688f1551c805cb8044027)。

本次为文档复核，未安装或运行上游项目。

## English

Read and write OpenAPI documents and resolve external references.

### Features

- [Upstream reference](https://github.com/microsoft/OpenAPI.NET/blob/7dcd49404a498054eb5688f1551c805cb8044027/README.md) · documentation
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses .NET + OpenAPI.NET.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`OpenApiReaderSettings.LoadExternalRefs`](https://github.com/microsoft/OpenAPI.NET/blob/7dcd49404a498054eb5688f1551c805cb8044027/README.md#L87) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/OpenAPI.NET) recorded 1613 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-26T14:45:33Z](https://github.com/microsoft/OpenAPI.NET/commit/7dcd49404a498054eb5688f1551c805cb8044027).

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
    "id": "openapi-net",
    "name": "OpenAPI.NET",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/OpenAPI.NET",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NzE3NTc5OA==",
    "category": "development",
    "summary": {
      "zh-CN": "读写 OpenAPI 文档，解析外部引用并检查接口定义。",
      "en": "Read and write OpenAPI documents and resolve external references."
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
        "zh-CN": "读写 OpenAPI 文档，解析外部引用并检查接口定义。上游示例或接入说明见 OpenApiReaderSettings.LoadExternalRefs。",
        "en": "Read and write OpenAPI documents and resolve external references. See OpenApiReaderSettings.LoadExternalRefs in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/OpenAPI.NET/blob/7dcd49404a498054eb5688f1551c805cb8044027/README.md#L87"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/OpenAPI.NET/commit/7dcd49404a498054eb5688f1551c805cb8044027",
        "occurred_at": "2026-12-26T14:45:33Z",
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
        "url": "https://github.com/microsoft/OpenAPI.NET/blob/7dcd49404a498054eb5688f1551c805cb8044027/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/OpenAPI.NET/blob/7dcd49404a498054eb5688f1551c805cb8044027/README.md#L87"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/OpenAPI.NET"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "read-write-openapi-documents-resolve-external-references",
        "software-integration"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/OpenAPI.NET",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NzE3NTc5OA==",
    "stargazers_count": 1613,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/OpenAPI.NET"
  }
}
```

</details>
