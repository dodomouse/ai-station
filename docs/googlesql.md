# googlesql

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/googlesql](https://github.com/google/googlesql)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2653 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

解析并检查 SQL 语句，在本地交互界面测试查询。

### 主要功能

- 可从[上游文档](https://github.com/google/googlesql/blob/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e/README.md)了解命令行、Web界面。
- **输入与输出**　文本 → 表格数据

### 环境要求

示例使用 Linux + GoogleSQL。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`./execute_query_linux --web`](https://github.com/google/googlesql/blob/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e/README.md#L98) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/googlesql) 在 2026-12-30T14:30:46Z 记录了 2653 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-15T18:46:55Z · commit](https://github.com/google/googlesql/commit/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e)。

本次为文档复核，未安装或运行上游项目。

## English

Analyze SQL statements and test queries in a local interface.

### Features

- [Upstream reference](https://github.com/google/googlesql/blob/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e/README.md) · CLI, web UI
- **Inputs and outputs**　text → tables

### Requirements

The example uses Linux + GoogleSQL.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`./execute_query_linux --web`](https://github.com/google/googlesql/blob/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e/README.md#L98) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/googlesql) recorded 2653 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-15T18:46:55Z](https://github.com/google/googlesql/commit/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "googlesql",
    "name": "googlesql",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/googlesql",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODE3MzgzNzY=",
    "category": "data",
    "summary": {
      "zh-CN": "解析并检查 SQL 语句，在本地交互界面测试查询。",
      "en": "Analyze SQL statements and test queries in a local interface."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "解析并检查 SQL 语句，在本地交互界面测试查询。上游示例或接入说明见 ./execute_query_linux --web。",
        "en": "Analyze SQL statements and test queries in a local interface. See ./execute_query_linux --web in the upstream reference."
      },
      "source_url": "https://github.com/google/googlesql/blob/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e/README.md#L98"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/googlesql/commit/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e",
        "occurred_at": "2026-12-15T18:46:55Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/googlesql/blob/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/googlesql/blob/0a80a3b976a6e2e3f892ed615e63ee9c72ea8a3e/README.md#L98"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/googlesql"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "cli",
        "web-ui"
      ],
      "capabilities": [
        "analyze-sql-statements-test-queries-local-interface",
        "structured-data-processing"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/googlesql",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxODE3MzgzNzY=",
    "stargazers_count": 2653,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/googlesql"
  }
}
```

</details>
