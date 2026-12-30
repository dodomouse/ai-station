# tensorstore

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/tensorstore](https://github.com/google/tensorstore)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1557 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

读写分块多维数组，按切片加载大规模模型和科学数据。

### 主要功能

- 可从[上游文档](https://github.com/google/tensorstore/blob/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9/README.md)了解Python接口、C/C++接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + TensorStore。

### 使用限制

持久化和并发行为依赖存储配置，先在隔离目录中验证读写与恢复。

### 开始使用

1. 参照 [`pip install tensorstore`](https://github.com/google/tensorstore/blob/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9/README.md#L40) 核对所需文件和配置。
2. 写入一小组已知数据，再读回并核对内容。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/tensorstore) 在 2026-12-30T14:30:46Z 记录了 1557 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-15T16:52:43Z · commit](https://github.com/google/tensorstore/commit/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9)。

本次为文档复核，未安装或运行上游项目。

## English

Read and write chunked arrays and load model and scientific data by slice.

### Features

- [Upstream reference](https://github.com/google/tensorstore/blob/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9/README.md) · Python SDK, C/C++ SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + TensorStore.

### Limitations

Persistence and concurrency depend on storage settings. Test reads, writes and recovery in isolation.

### Getting started

1. Open the upstream instructions at [`pip install tensorstore`](https://github.com/google/tensorstore/blob/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9/README.md#L40) and check the settings for that revision.
2. Write a small set of known values and verify them on readback.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/tensorstore) recorded 1557 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-15T16:52:43Z](https://github.com/google/tensorstore/commit/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9).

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
    "id": "tensorstore",
    "name": "tensorstore",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/tensorstore",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTEzMTIyMDI=",
    "category": "data",
    "summary": {
      "zh-CN": "读写分块多维数组，按切片加载大规模模型和科学数据。",
      "en": "Read and write chunked arrays and load model and scientific data by slice."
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
        "zh-CN": "读写分块多维数组，按切片加载大规模模型和科学数据。上游示例或接入说明见 pip install tensorstore。",
        "en": "Read and write chunked arrays and load model and scientific data by slice. See pip install tensorstore in the upstream reference."
      },
      "source_url": "https://github.com/google/tensorstore/blob/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9/README.md#L40"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/tensorstore/commit/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9",
        "occurred_at": "2026-12-15T16:52:43Z",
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
        "url": "https://github.com/google/tensorstore/blob/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/tensorstore/blob/d40d3996aba8e2d1e8235bc03e3b3a17ae7fa0f9/README.md#L40"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/tensorstore"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "read-write-chunked-arrays-load-model-scientific-data-by-slice",
        "data-storage"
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
      "callable_entrypoint": "pip install tensorstore"
    }
  },
  "snapshot": {
    "full_name": "google/tensorstore",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTEzMTIyMDI=",
    "stargazers_count": 1557,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/tensorstore"
  }
}
```

</details>
