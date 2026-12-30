# osv.dev

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/osv.dev](https://github.com/google/osv.dev)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 3186 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

读取 OSV 公告数据集，按软件包和版本整理受影响依赖。

### 主要功能

- 可从[上游文档](https://github.com/google/osv.dev/blob/759b2f9bc1a31661411b904204de6ebf328db1e0/README.md)了解数据集。
- **输入与输出**　JSON/YAML → 表格数据

### 环境要求

示例使用 Google Cloud Storage + OSV data。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`gs://osv-vulnerabilities`](https://github.com/google/osv.dev/blob/759b2f9bc1a31661411b904204de6ebf328db1e0/README.md#L18) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/osv.dev) 在 2026-12-30T14:30:46Z 记录了 3186 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T01:36:23Z · commit](https://github.com/google/osv.dev/commit/759b2f9bc1a31661411b904204de6ebf328db1e0)。

本次为文档复核，未安装或运行上游项目。

## English

Read OSV advisory data and group affected dependencies by package and version.

### Features

- [Upstream reference](https://github.com/google/osv.dev/blob/759b2f9bc1a31661411b904204de6ebf328db1e0/README.md) · dataset
- **Inputs and outputs**　JSON/YAML → tables

### Requirements

The example uses Google Cloud Storage + OSV data.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`gs://osv-vulnerabilities`](https://github.com/google/osv.dev/blob/759b2f9bc1a31661411b904204de6ebf328db1e0/README.md#L18) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/osv.dev) recorded 3186 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T01:36:23Z](https://github.com/google/osv.dev/commit/759b2f9bc1a31661411b904204de6ebf328db1e0).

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
    "id": "osv-dev",
    "name": "osv.dev",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/osv.dev",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjc3NzUyNjk=",
    "category": "data",
    "summary": {
      "zh-CN": "读取 OSV 公告数据集，按软件包和版本整理受影响依赖。",
      "en": "Read OSV advisory data and group affected dependencies by package and version."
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
        "zh-CN": "读取 OSV 公告数据集，按软件包和版本整理受影响依赖。上游示例或接入说明见 gs://osv-vulnerabilities。",
        "en": "Read OSV advisory data and group affected dependencies by package and version. See gs://osv-vulnerabilities in the upstream reference."
      },
      "source_url": "https://github.com/google/osv.dev/blob/759b2f9bc1a31661411b904204de6ebf328db1e0/README.md#L18"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/osv.dev/commit/759b2f9bc1a31661411b904204de6ebf328db1e0",
        "occurred_at": "2026-12-30T01:36:23Z",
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
        "url": "https://github.com/google/osv.dev/blob/759b2f9bc1a31661411b904204de6ebf328db1e0/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/osv.dev/blob/759b2f9bc1a31661411b904204de6ebf328db1e0/README.md#L18"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/osv.dev"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "dataset-corpus"
      ],
      "capabilities": [
        "read-osv-advisory-data-group-affected-dependencies-by-package-version",
        "structured-data-processing"
      ],
      "inputs": [
        "json-yaml"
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
    "full_name": "google/osv.dev",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjc3NzUyNjk=",
    "stargazers_count": 3186,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/osv.dev"
  }
}
```

</details>
