# bf-tree

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/bf-tree](https://github.com/microsoft/bf-tree)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1095 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

嵌入并发 B 树索引，读写超过内存容量的键值数据。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/bf-tree/blob/6c67d403ee86e3528a92d64b63901e99daa471f2/README.md)了解Rust库。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Rust + Cargo。

### 使用限制

持久化和并发行为依赖存储配置，先在隔离目录中验证读写与恢复。

### 开始使用

1. 参照 [`cargo add bf_tree`](https://github.com/microsoft/bf-tree/blob/6c67d403ee86e3528a92d64b63901e99daa471f2/README.md#L14) 核对所需文件和配置。
2. 写入一小组已知数据，再读回并核对内容。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/bf-tree) 在 2026-12-30T14:30:54Z 记录了 1095 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-19T01:42:18Z · commit](https://github.com/microsoft/bf-tree/commit/6c67d403ee86e3528a92d64b63901e99daa471f2)。

本次为文档复核，未安装或运行上游项目。

## English

Embed a concurrent B-tree and serve key-value datasets larger than memory.

### Features

- [Upstream reference](https://github.com/microsoft/bf-tree/blob/6c67d403ee86e3528a92d64b63901e99daa471f2/README.md) · Rust crate
- **Inputs and outputs**　text → text

### Requirements

The example uses Rust + Cargo.

### Limitations

Persistence and concurrency depend on storage settings. Test reads, writes and recovery in isolation.

### Getting started

1. Open the upstream instructions at [`cargo add bf_tree`](https://github.com/microsoft/bf-tree/blob/6c67d403ee86e3528a92d64b63901e99daa471f2/README.md#L14) and check the settings for that revision.
2. Write a small set of known values and verify them on readback.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/bf-tree) recorded 1095 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-19T01:42:18Z](https://github.com/microsoft/bf-tree/commit/6c67d403ee86e3528a92d64b63901e99daa471f2).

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
    "id": "bf-tree",
    "name": "bf-tree",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/bf-tree",
    "repo_node_id": "R_kgDOQr8MPg",
    "category": "data",
    "summary": {
      "zh-CN": "嵌入并发 B 树索引，读写超过内存容量的键值数据。",
      "en": "Embed a concurrent B-tree and serve key-value datasets larger than memory."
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
        "zh-CN": "嵌入并发 B 树索引，读写超过内存容量的键值数据。上游示例或接入说明见 cargo add bf_tree。",
        "en": "Embed a concurrent B-tree and serve key-value datasets larger than memory. See cargo add bf_tree in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/bf-tree/blob/6c67d403ee86e3528a92d64b63901e99daa471f2/README.md#L14"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/bf-tree/commit/6c67d403ee86e3528a92d64b63901e99daa471f2",
        "occurred_at": "2026-11-19T01:42:18Z",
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
        "url": "https://github.com/microsoft/bf-tree/blob/6c67d403ee86e3528a92d64b63901e99daa471f2/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/bf-tree/blob/6c67d403ee86e3528a92d64b63901e99daa471f2/README.md#L14"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/bf-tree"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "rust-crate"
      ],
      "capabilities": [
        "embed-concurrent-b-tree-serve-key-value-datasets-larger-than-memory",
        "data-storage"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "cargo add bf_tree"
    }
  },
  "snapshot": {
    "full_name": "microsoft/bf-tree",
    "repo_node_id": "R_kgDOQr8MPg",
    "stargazers_count": 1095,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/bf-tree"
  }
}
```

</details>
