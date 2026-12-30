# deequ

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/deequ](https://github.com/awslabs/deequ)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 3675 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在 Spark 数据集上声明完整性与唯一性约束，输出质量检查结果。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/deequ/blob/53712dc1f42b459cbb21b29daf5dfaa5f501b281/README.md)了解技术资料。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Scala + Apache Spark。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`import com.amazon.deequ.VerificationSuite`](https://github.com/awslabs/deequ/blob/53712dc1f42b459cbb21b29daf5dfaa5f501b281/README.md#L89) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/deequ) 在 2026-12-30T14:29:18Z 记录了 3675 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T21:28:08Z · commit](https://github.com/awslabs/deequ/commit/53712dc1f42b459cbb21b29daf5dfaa5f501b281)。

本次为文档复核，未安装或运行上游项目。

## English

Declare completeness and uniqueness constraints and verify Spark dataset quality.

### Features

- [Upstream reference](https://github.com/awslabs/deequ/blob/53712dc1f42b459cbb21b29daf5dfaa5f501b281/README.md) · documentation
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Scala + Apache Spark.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`import com.amazon.deequ.VerificationSuite`](https://github.com/awslabs/deequ/blob/53712dc1f42b459cbb21b29daf5dfaa5f501b281/README.md#L89) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/deequ) recorded 3675 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T21:28:08Z](https://github.com/awslabs/deequ/commit/53712dc1f42b459cbb21b29daf5dfaa5f501b281).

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
    "id": "deequ",
    "name": "deequ",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/deequ",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDM5MjU5NDY=",
    "category": "data",
    "summary": {
      "zh-CN": "在 Spark 数据集上声明完整性与唯一性约束，输出质量检查结果。",
      "en": "Declare completeness and uniqueness constraints and verify Spark dataset quality."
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
        "zh-CN": "在 Spark 数据集上声明完整性与唯一性约束，输出质量检查结果。上游示例或接入说明见 import com.amazon.deequ.VerificationSuite。",
        "en": "Declare completeness and uniqueness constraints and verify Spark dataset quality. See import com.amazon.deequ.VerificationSuite in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/deequ/blob/53712dc1f42b459cbb21b29daf5dfaa5f501b281/README.md#L89"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/deequ/commit/53712dc1f42b459cbb21b29daf5dfaa5f501b281",
        "occurred_at": "2026-12-29T21:28:08Z",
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
        "url": "https://github.com/awslabs/deequ/blob/53712dc1f42b459cbb21b29daf5dfaa5f501b281/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/deequ/blob/53712dc1f42b459cbb21b29daf5dfaa5f501b281/README.md#L89"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/deequ"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "declare-completeness-uniqueness-constraints-verify-spark-dataset-quality",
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
    "full_name": "awslabs/deequ",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDM5MjU5NDY=",
    "stargazers_count": 3675,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/deequ"
  }
}
```

</details>
