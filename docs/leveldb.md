# leveldb

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/leveldb](https://github.com/google/leveldb)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 39645 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

将有序键值存入嵌入式数据库，按键读取或删除数据。

### 主要功能

- 可从[上游文档](https://github.com/google/leveldb/blob/29465588d3dfdc80fba5e198037582b8fdb5dd60/README.md)了解C/C++接口。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 C++ + CMake。

### 使用限制

持久化和并发行为依赖存储配置，先在隔离目录中验证读写与恢复。

### 开始使用

1. 参照 [`Get(key)`](https://github.com/google/leveldb/blob/29465588d3dfdc80fba5e198037582b8fdb5dd60/README.md#L17) 核对所需文件和配置。
2. 写入一小组已知数据，再读回并核对内容。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/leveldb) 在 2026-12-30T14:29:23Z 记录了 39645 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-12T20:07:03Z · commit](https://github.com/google/leveldb/commit/29465588d3dfdc80fba5e198037582b8fdb5dd60)。

本次为文档复核，未安装或运行上游项目。

## English

Persist ordered key-value pairs and retrieve or delete records by key.

### Features

- [Upstream reference](https://github.com/google/leveldb/blob/29465588d3dfdc80fba5e198037582b8fdb5dd60/README.md) · C/C++ SDK
- **Inputs and outputs**　text → text

### Requirements

The example uses C++ + CMake.

### Limitations

Persistence and concurrency depend on storage settings. Test reads, writes and recovery in isolation.

### Getting started

1. Open the upstream instructions at [`Get(key)`](https://github.com/google/leveldb/blob/29465588d3dfdc80fba5e198037582b8fdb5dd60/README.md#L17) and check the settings for that revision.
2. Write a small set of known values and verify them on readback.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/leveldb) recorded 39645 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-12T20:07:03Z](https://github.com/google/leveldb/commit/29465588d3dfdc80fba5e198037582b8fdb5dd60).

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
    "id": "leveldb",
    "name": "leveldb",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/leveldb",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzQwNTc1OA==",
    "category": "data",
    "summary": {
      "zh-CN": "将有序键值存入嵌入式数据库，按键读取或删除数据。",
      "en": "Persist ordered key-value pairs and retrieve or delete records by key."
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
        "zh-CN": "将有序键值存入嵌入式数据库，按键读取或删除数据。上游示例或接入说明见 Get(key)。",
        "en": "Persist ordered key-value pairs and retrieve or delete records by key. See Get(key) in the upstream reference."
      },
      "source_url": "https://github.com/google/leveldb/blob/29465588d3dfdc80fba5e198037582b8fdb5dd60/README.md#L17"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/leveldb/commit/29465588d3dfdc80fba5e198037582b8fdb5dd60",
        "occurred_at": "2026-11-12T20:07:03Z",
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
        "url": "https://github.com/google/leveldb/blob/29465588d3dfdc80fba5e198037582b8fdb5dd60/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/leveldb/blob/29465588d3dfdc80fba5e198037582b8fdb5dd60/README.md#L17"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/leveldb"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "persist-ordered-key-value-pairs-retrieve-or-delete-records-by-key",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/leveldb",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzQwNTc1OA==",
    "stargazers_count": 39645,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/leveldb"
  }
}
```

</details>
