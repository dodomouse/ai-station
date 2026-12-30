# sql-server-samples

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/sql-server-samples](https://github.com/microsoft/sql-server-samples)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 11343 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

加载示例业务数据库，练习关系查询和分析报表。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/sql-server-samples/blob/7f0630c531f83af7b78e371e55401c71b2c0de9c/README.md)了解数据集、技术资料。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 SQL Server + SQL。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`AdventureWorks`](https://github.com/microsoft/sql-server-samples/blob/7f0630c531f83af7b78e371e55401c71b2c0de9c/README.md#L13) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/sql-server-samples) 在 2026-12-30T14:29:26Z 记录了 11343 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-24T19:41:01Z · commit](https://github.com/microsoft/sql-server-samples/commit/7f0630c531f83af7b78e371e55401c71b2c0de9c)。

本次为文档复核，未安装或运行上游项目。

## English

Load sample business databases and practice relational queries and analytics.

### Features

- [Upstream reference](https://github.com/microsoft/sql-server-samples/blob/7f0630c531f83af7b78e371e55401c71b2c0de9c/README.md) · dataset, documentation
- **Inputs and outputs**　tables → tables

### Requirements

The example uses SQL Server + SQL.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`AdventureWorks`](https://github.com/microsoft/sql-server-samples/blob/7f0630c531f83af7b78e371e55401c71b2c0de9c/README.md#L13) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/sql-server-samples) recorded 11343 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-24T19:41:01Z](https://github.com/microsoft/sql-server-samples/commit/7f0630c531f83af7b78e371e55401c71b2c0de9c).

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
    "id": "sql-server-samples",
    "name": "sql-server-samples",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/sql-server-samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MzY5ODQ0Ng==",
    "category": "data",
    "summary": {
      "zh-CN": "加载示例业务数据库，练习关系查询和分析报表。",
      "en": "Load sample business databases and practice relational queries and analytics."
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
        "zh-CN": "加载示例业务数据库，练习关系查询和分析报表。上游示例或接入说明见 AdventureWorks。",
        "en": "Load sample business databases and practice relational queries and analytics. See AdventureWorks in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/sql-server-samples/blob/7f0630c531f83af7b78e371e55401c71b2c0de9c/README.md#L13"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/sql-server-samples/commit/7f0630c531f83af7b78e371e55401c71b2c0de9c",
        "occurred_at": "2026-12-24T19:41:01Z",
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
        "url": "https://github.com/microsoft/sql-server-samples/blob/7f0630c531f83af7b78e371e55401c71b2c0de9c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/sql-server-samples/blob/7f0630c531f83af7b78e371e55401c71b2c0de9c/README.md#L13"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/sql-server-samples"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "dataset-corpus",
        "documentation-book"
      ],
      "capabilities": [
        "load-sample-business-databases-practice-relational-queries-analytics",
        "structured-data-processing"
      ],
      "inputs": [
        "sql-tabular-data"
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
    "full_name": "microsoft/sql-server-samples",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk1MzY5ODQ0Ng==",
    "stargazers_count": 11343,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/sql-server-samples"
  }
}
```

</details>
