# amazon-redshift-utils

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/amazon-redshift-utils](https://github.com/awslabs/amazon-redshift-utils)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2801 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

查询 Redshift 诊断视图，分析仓库运行状态与性能。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/amazon-redshift-utils/blob/a0624a18956c6f75be3ce9d8ed0b2804fcc315be/README.md)了解技术资料。
- **输入与输出**　文本 → 表格数据

### 环境要求

示例使用 Amazon Redshift + SQL。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`src/AdminViews`](https://github.com/awslabs/amazon-redshift-utils/blob/a0624a18956c6f75be3ce9d8ed0b2804fcc315be/README.md#L15) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/amazon-redshift-utils) 在 2026-12-30T14:29:18Z 记录了 2801 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T22:04:08Z · commit](https://github.com/awslabs/amazon-redshift-utils/commit/a0624a18956c6f75be3ce9d8ed0b2804fcc315be)。

本次为文档复核，未安装或运行上游项目。

## English

Query Redshift diagnostic views and analyze warehouse performance.

### Features

- [Upstream reference](https://github.com/awslabs/amazon-redshift-utils/blob/a0624a18956c6f75be3ce9d8ed0b2804fcc315be/README.md) · documentation
- **Inputs and outputs**　text → tables

### Requirements

The example uses Amazon Redshift + SQL.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`src/AdminViews`](https://github.com/awslabs/amazon-redshift-utils/blob/a0624a18956c6f75be3ce9d8ed0b2804fcc315be/README.md#L15) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/amazon-redshift-utils) recorded 2801 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T22:04:08Z](https://github.com/awslabs/amazon-redshift-utils/commit/a0624a18956c6f75be3ce9d8ed0b2804fcc315be).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "amazon-redshift-utils",
    "name": "amazon-redshift-utils",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/amazon-redshift-utils",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzc1OTE2MQ==",
    "category": "data",
    "summary": {
      "zh-CN": "查询 Redshift 诊断视图，分析仓库运行状态与性能。",
      "en": "Query Redshift diagnostic views and analyze warehouse performance."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "查询 Redshift 诊断视图，分析仓库运行状态与性能。上游示例或接入说明见 src/AdminViews。",
        "en": "Query Redshift diagnostic views and analyze warehouse performance. See src/AdminViews in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/amazon-redshift-utils/blob/a0624a18956c6f75be3ce9d8ed0b2804fcc315be/README.md#L15"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/amazon-redshift-utils/commit/a0624a18956c6f75be3ce9d8ed0b2804fcc315be",
        "occurred_at": "2026-12-17T22:04:08Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/awslabs/amazon-redshift-utils/blob/a0624a18956c6f75be3ce9d8ed0b2804fcc315be/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/amazon-redshift-utils/blob/a0624a18956c6f75be3ce9d8ed0b2804fcc315be/README.md#L15"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/amazon-redshift-utils"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "query-redshift-diagnostic-views-analyze-warehouse-performance",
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
    "full_name": "awslabs/amazon-redshift-utils",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzc1OTE2MQ==",
    "stargazers_count": 2801,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/amazon-redshift-utils"
  }
}
```

</details>
