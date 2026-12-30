# SPTAG

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/SPTAG](https://github.com/microsoft/SPTAG)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 5025 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

为高维向量构建近似最近邻索引，查询相似记录。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/SPTAG/blob/cafdd0abf261a8b26fbbb5ece132a46c823572f5/README.md)了解Python接口、C/C++接口。
- **输入与输出**　向量 → 表格数据

### 环境要求

示例使用 Python + SPTAG。

### 使用限制

近似检索会牺牲一部分召回率，先用精确检索结果作对照。

### 开始使用

1. 参照 [`docs/Tutorial.ipynb`](https://github.com/microsoft/SPTAG/blob/cafdd0abf261a8b26fbbb5ece132a46c823572f5/README.md#L118) 核对所需文件和配置。
2. 从教程的小型向量集建立索引，核对给定查询的近邻排序。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/SPTAG) 在 2026-12-30T14:29:26Z 记录了 5025 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T09:12:44Z · issue](https://github.com/microsoft/SPTAG/issues/489)。

本次为文档复核，未安装或运行上游项目。

## English

Build approximate nearest-neighbor indexes and retrieve similar vectors.

### Features

- [Upstream reference](https://github.com/microsoft/SPTAG/blob/cafdd0abf261a8b26fbbb5ece132a46c823572f5/README.md) · Python SDK, C/C++ SDK
- **Inputs and outputs**　vectors → tables

### Requirements

The example uses Python + SPTAG.

### Limitations

Approximate search can miss neighbors. Compare recall against exact results.

### Getting started

1. Open the upstream instructions at [`docs/Tutorial.ipynb`](https://github.com/microsoft/SPTAG/blob/cafdd0abf261a8b26fbbb5ece132a46c823572f5/README.md#L118) and check the settings for that revision.
2. Build the tutorial index and check neighbor order for one query.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/SPTAG) recorded 5025 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-23T09:12:44Z](https://github.com/microsoft/SPTAG/issues/489).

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
    "id": "sptag",
    "name": "SPTAG",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/SPTAG",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDg0NjQ0OTk=",
    "category": "data",
    "summary": {
      "zh-CN": "为高维向量构建近似最近邻索引，查询相似记录。",
      "en": "Build approximate nearest-neighbor indexes and retrieve similar vectors."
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
        "zh-CN": "为高维向量构建近似最近邻索引，查询相似记录。上游示例或接入说明见 docs/Tutorial.ipynb。",
        "en": "Build approximate nearest-neighbor indexes and retrieve similar vectors. See docs/Tutorial.ipynb in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/SPTAG/blob/cafdd0abf261a8b26fbbb5ece132a46c823572f5/README.md#L118"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/microsoft/SPTAG/issues/489",
        "occurred_at": "2026-12-23T09:12:44Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/SPTAG/blob/cafdd0abf261a8b26fbbb5ece132a46c823572f5/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/SPTAG/blob/cafdd0abf261a8b26fbbb5ece132a46c823572f5/README.md#L118"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/SPTAG"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "build-approximate-nearest-neighbor-indexes-retrieve-similar-vectors",
        "structured-data-processing"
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
    "full_name": "microsoft/SPTAG",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDg0NjQ0OTk=",
    "stargazers_count": 5025,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/SPTAG"
  }
}
```

</details>
