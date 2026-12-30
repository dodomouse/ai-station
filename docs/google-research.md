# Google Research (ScaNN)

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/google-research](https://github.com/google-research/google-research)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 39964 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

复用 Google Research 的 ScaNN 模块，为大规模向量集合执行相似度检索。

### 主要功能

- 可从[上游文档](https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/scann/README.md)了解Python接口。
- **输入与输出**　向量 → 表格数据

### 环境要求

示例使用 Python + ScaNN。

### 使用限制

查询向量要与索引使用相同的维度和距离度量。近似检索可能漏掉邻居。

### 开始使用

1. 参照 [`pip install scann`](https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/scann/README.md#L46) 核对所需文件和配置。
2. 用一组已知向量建索引，再用其中一条查询并核对近邻排序。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/google-research) 在 2026-12-30T14:29:23Z 记录了 39964 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T21:34:00Z · commit](https://github.com/google-research/google-research/commit/b58316bfe718ba898b4a6f332624186b17140061)。

本次为文档复核，未安装或运行上游项目。

## English

Use the ScaNN module in Google Research for large-scale similarity search.

### Features

- [Upstream reference](https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/scann/README.md) · Python SDK
- **Inputs and outputs**　vectors → tables

### Requirements

The example uses Python + ScaNN.

### Limitations

Match vector dimensions and distance metrics. Approximate search may miss neighbors.

### Getting started

1. Open the upstream instructions at [`pip install scann`](https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/scann/README.md#L46) and check the settings for that revision.
2. Index known vectors and query one of them to check neighbor order.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/google-research) recorded 39964 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T21:34:00Z](https://github.com/google-research/google-research/commit/b58316bfe718ba898b4a6f332624186b17140061).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "google-research",
    "name": "Google Research (ScaNN)",
    "aliases": {
      "zh-CN": [],
      "en": [
        "google-research"
      ]
    },
    "repository": "google-research/google-research",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTE2MTk3MTc=",
    "category": "data",
    "summary": {
      "zh-CN": "复用 Google Research 的 ScaNN 模块，为大规模向量集合执行相似度检索。",
      "en": "Use the ScaNN module in Google Research for large-scale similarity search."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "复用 Google Research 的 ScaNN 模块，为大规模向量集合执行相似度检索。上游示例或接入说明见 pip install scann。",
        "en": "Use the ScaNN module in Google Research for large-scale similarity search. See pip install scann in the upstream reference."
      },
      "source_url": "https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/scann/README.md#L46"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-research/google-research/commit/b58316bfe718ba898b4a6f332624186b17140061",
        "occurred_at": "2026-12-21T21:34:00Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/scann/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/google-research/blob/b58316bfe718ba898b4a6f332624186b17140061/scann/README.md#L46"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/google-research"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "use-scann-module-google-research-large-scale-similarity-search",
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
      "callable_entrypoint": "pip install scann"
    }
  },
  "snapshot": {
    "full_name": "google-research/google-research",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTE2MTk3MTc=",
    "stargazers_count": 39964,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-research/google-research"
  }
}
```

</details>
