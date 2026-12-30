# DiskANN

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/DiskANN](https://github.com/microsoft/DiskANN)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1990 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

将向量索引嵌入存储系统，执行可过滤的近邻查询。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/DiskANN/blob/8431daf2d33e8340092f9fe0281d5e3e53781080/README.md)了解Rust库。
- **输入与输出**　向量 → 表格数据

### 环境要求

示例使用 Rust + Cargo。

### 使用限制

查询向量要与索引使用相同的维度和距离度量。近似检索可能漏掉邻居。

### 开始使用

1. 参照 [`diskann`](https://github.com/microsoft/DiskANN/blob/8431daf2d33e8340092f9fe0281d5e3e53781080/README.md#L1) 核对所需文件和配置。
2. 用一组已知向量建索引，再用其中一条查询并核对近邻排序。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/DiskANN) 在 2026-12-30T14:30:51Z 记录了 1990 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:43:31Z · commit](https://github.com/microsoft/DiskANN/commit/8431daf2d33e8340092f9fe0281d5e3e53781080)。

本次为文档复核，未安装或运行上游项目。

## English

Embed vector indexes in storage systems and run filtered neighbor searches.

### Features

- [Upstream reference](https://github.com/microsoft/DiskANN/blob/8431daf2d33e8340092f9fe0281d5e3e53781080/README.md) · Rust crate
- **Inputs and outputs**　vectors → tables

### Requirements

The example uses Rust + Cargo.

### Limitations

Match vector dimensions and distance metrics. Approximate search may miss neighbors.

### Getting started

1. Open the upstream instructions at [`diskann`](https://github.com/microsoft/DiskANN/blob/8431daf2d33e8340092f9fe0281d5e3e53781080/README.md#L1) and check the settings for that revision.
2. Index known vectors and query one of them to check neighbor order.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/DiskANN) recorded 1990 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:43:31Z](https://github.com/microsoft/DiskANN/commit/8431daf2d33e8340092f9fe0281d5e3e53781080).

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
    "id": "diskann",
    "name": "DiskANN",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/DiskANN",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzMxNTc1NzQ=",
    "category": "data",
    "summary": {
      "zh-CN": "将向量索引嵌入存储系统，执行可过滤的近邻查询。",
      "en": "Embed vector indexes in storage systems and run filtered neighbor searches."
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
        "zh-CN": "将向量索引嵌入存储系统，执行可过滤的近邻查询。上游示例或接入说明见 diskann。",
        "en": "Embed vector indexes in storage systems and run filtered neighbor searches. See diskann in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/DiskANN/blob/8431daf2d33e8340092f9fe0281d5e3e53781080/README.md#L1"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/DiskANN/commit/8431daf2d33e8340092f9fe0281d5e3e53781080",
        "occurred_at": "2026-12-29T19:43:31Z",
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
        "url": "https://github.com/microsoft/DiskANN/blob/8431daf2d33e8340092f9fe0281d5e3e53781080/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/DiskANN/blob/8431daf2d33e8340092f9fe0281d5e3e53781080/README.md#L1"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/DiskANN"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "rust-crate"
      ],
      "capabilities": [
        "embed-vector-indexes-storage-systems-run-filtered-neighbor-searches",
        "vector-retrieval"
      ],
      "inputs": [
        "vector-embedding"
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
    "full_name": "microsoft/DiskANN",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzMxNTc1NzQ=",
    "stargazers_count": 1990,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/DiskANN"
  }
}
```

</details>
