# aws-sdk-pandas

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-sdk-pandas](https://github.com/aws/aws-sdk-pandas)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 4128 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在 pandas 和 S3 Parquet 数据集之间读写数据，通过 Athena 执行查询。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-sdk-pandas/blob/1c42c9b4ae5a75e3a45694c921215415735af8c2/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + pandas + AWS。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`wr.s3.read_parquet("s3://bucket/dataset/", dataset=True)`](https://github.com/aws/aws-sdk-pandas/blob/1c42c9b4ae5a75e3a45694c921215415735af8c2/README.md#L56) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-sdk-pandas) 在 2026-12-30T14:29:18Z 记录了 4128 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T00:25:04Z · commit](https://github.com/aws/aws-sdk-pandas/commit/1c42c9b4ae5a75e3a45694c921215415735af8c2)。

本次为文档复核，未安装或运行上游项目。

## English

Transfer pandas data to and from S3 Parquet datasets and query with Athena.

### Features

- [Upstream reference](https://github.com/aws/aws-sdk-pandas/blob/1c42c9b4ae5a75e3a45694c921215415735af8c2/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + pandas + AWS.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`wr.s3.read_parquet("s3://bucket/dataset/", dataset=True)`](https://github.com/aws/aws-sdk-pandas/blob/1c42c9b4ae5a75e3a45694c921215415735af8c2/README.md#L56) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-sdk-pandas) recorded 4128 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T00:25:04Z](https://github.com/aws/aws-sdk-pandas/commit/1c42c9b4ae5a75e3a45694c921215415735af8c2).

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
    "id": "aws-sdk-pandas",
    "name": "aws-sdk-pandas",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-sdk-pandas",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzI2MTU4MzY=",
    "category": "data",
    "summary": {
      "zh-CN": "在 pandas 和 S3 Parquet 数据集之间读写数据，通过 Athena 执行查询。",
      "en": "Transfer pandas data to and from S3 Parquet datasets and query with Athena."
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
        "zh-CN": "在 pandas 和 S3 Parquet 数据集之间读写数据，通过 Athena 执行查询。上游示例或接入说明见 wr.s3.read_parquet(\"s3://bucket/dataset/\", dataset=True)。",
        "en": "Transfer pandas data to and from S3 Parquet datasets and query with Athena. See wr.s3.read_parquet(\"s3://bucket/dataset/\", dataset=True) in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-sdk-pandas/blob/1c42c9b4ae5a75e3a45694c921215415735af8c2/README.md#L56"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-sdk-pandas/commit/1c42c9b4ae5a75e3a45694c921215415735af8c2",
        "occurred_at": "2026-12-18T00:25:04Z",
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
        "url": "https://github.com/aws/aws-sdk-pandas/blob/1c42c9b4ae5a75e3a45694c921215415735af8c2/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-sdk-pandas/blob/1c42c9b4ae5a75e3a45694c921215415735af8c2/README.md#L56"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-sdk-pandas"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "transfer-pandas-data-s3-parquet-datasets-query-athena",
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
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/aws-sdk-pandas",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzI2MTU4MzY=",
    "stargazers_count": 4128,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-sdk-pandas"
  }
}
```

</details>
