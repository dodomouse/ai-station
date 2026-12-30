# msphpsql

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/msphpsql](https://github.com/microsoft/msphpsql)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1894 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

通过 PHP 驱动查询 SQL Server，把结果集交给应用处理。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/msphpsql/blob/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16/README.md)了解技术资料。
- **输入与输出**　文本 → 表格数据

### 环境要求

示例使用 PHP + SQL Server。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`SQLSRV`](https://github.com/microsoft/msphpsql/blob/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16/README.md#L5) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/msphpsql) 在 2026-12-30T14:30:51Z 记录了 1894 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T12:32:48Z · commit](https://github.com/microsoft/msphpsql/commit/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16)。

本次为文档复核，未安装或运行上游项目。

## English

Query SQL Server through PHP drivers and read result sets in applications.

### Features

- [Upstream reference](https://github.com/microsoft/msphpsql/blob/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16/README.md) · documentation
- **Inputs and outputs**　text → tables

### Requirements

The example uses PHP + SQL Server.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`SQLSRV`](https://github.com/microsoft/msphpsql/blob/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16/README.md#L5) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/msphpsql) recorded 1894 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T12:32:48Z](https://github.com/microsoft/msphpsql/commit/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16).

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
    "id": "msphpsql",
    "name": "msphpsql",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/msphpsql",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTA0Mzk4OA==",
    "category": "data",
    "summary": {
      "zh-CN": "通过 PHP 驱动查询 SQL Server，把结果集交给应用处理。",
      "en": "Query SQL Server through PHP drivers and read result sets in applications."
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
        "zh-CN": "通过 PHP 驱动查询 SQL Server，把结果集交给应用处理。上游示例或接入说明见 SQLSRV。",
        "en": "Query SQL Server through PHP drivers and read result sets in applications. See SQLSRV in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/msphpsql/blob/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16/README.md#L5"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/msphpsql/commit/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16",
        "occurred_at": "2026-12-30T12:32:48Z",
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
        "url": "https://github.com/microsoft/msphpsql/blob/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/msphpsql/blob/06f1db9fc2cb95139b859fa3a5e6975f2f9a5e16/README.md#L5"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/msphpsql"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "query-sql-server-through-php-drivers-read-result-sets-applications",
        "structured-data-processing"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/msphpsql",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTA0Mzk4OA==",
    "stargazers_count": 1894,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/msphpsql"
  }
}
```

</details>
