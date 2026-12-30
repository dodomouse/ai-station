# fhir-server

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/fhir-server](https://github.com/microsoft/fhir-server)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1408 |
| 评估时间 / Evaluated at | 2026-12-30T14:51:41Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

用标准 FHIR 接口导入并查询结构化健康数据，为数据处理流程提供统一格式。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/fhir-server/blob/945c127d58d57fbd39ddbc43f46ee6e5e727f384/README.md)了解HTTP接口。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Azure + .NET + FHIR。

### 使用限制

示例部署涉及云端权限与费用。仅用合成记录验证接口与字段。

### 开始使用

1. 参照 [`docs/QuickstartDeployCLI.md`](https://github.com/microsoft/fhir-server/blob/945c127d58d57fbd39ddbc43f46ee6e5e727f384/README.md#L40) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/fhir-server) 在 2026-12-30T14:30:54Z 记录了 1408 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T05:59:20Z · commit](https://github.com/microsoft/fhir-server/commit/945c127d58d57fbd39ddbc43f46ee6e5e727f384)。

本次为文档复核，未安装或运行上游项目。

## English

Ingest and query structured health records through standardized FHIR interfaces.

### Features

- [Upstream reference](https://github.com/microsoft/fhir-server/blob/945c127d58d57fbd39ddbc43f46ee6e5e727f384/README.md) · HTTP API
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Azure + .NET + FHIR.

### Limitations

Deployment requires cloud permissions and can incur charges. Use synthetic records for schema tests.

### Getting started

1. Open the upstream instructions at [`docs/QuickstartDeployCLI.md`](https://github.com/microsoft/fhir-server/blob/945c127d58d57fbd39ddbc43f46ee6e5e727f384/README.md#L40) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/fhir-server) recorded 1408 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T05:59:20Z](https://github.com/microsoft/fhir-server/commit/945c127d58d57fbd39ddbc43f46ee6e5e727f384).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:51:41Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "fhir-server",
    "name": "fhir-server",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/fhir-server",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDU5MDc2ODg=",
    "category": "data",
    "summary": {
      "zh-CN": "用标准 FHIR 接口导入并查询结构化健康数据，为数据处理流程提供统一格式。",
      "en": "Ingest and query structured health records through standardized FHIR interfaces."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:51:41Z",
        "en": "2026-12-30T14:51:41Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用标准 FHIR 接口导入并查询结构化健康数据，为数据处理流程提供统一格式。上游示例或接入说明见 docs/QuickstartDeployCLI.md。",
        "en": "Ingest and query structured health records through standardized FHIR interfaces. See docs/QuickstartDeployCLI.md in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/fhir-server/blob/945c127d58d57fbd39ddbc43f46ee6e5e727f384/README.md#L40"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/fhir-server/commit/945c127d58d57fbd39ddbc43f46ee6e5e727f384",
        "occurred_at": "2026-12-30T05:59:20Z",
        "reviewed_at": "2026-12-30T14:51:41Z",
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
        "url": "https://github.com/microsoft/fhir-server/blob/945c127d58d57fbd39ddbc43f46ee6e5e727f384/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/fhir-server/blob/945c127d58d57fbd39ddbc43f46ee6e5e727f384/README.md#L40"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/fhir-server"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "http-api"
      ],
      "capabilities": [
        "ingest-query-structured-health-records-through-standardized-fhir-interfaces",
        "structured-data-processing"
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
    "full_name": "microsoft/fhir-server",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDU5MDc2ODg=",
    "stargazers_count": 1408,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/fhir-server"
  }
}
```

</details>
