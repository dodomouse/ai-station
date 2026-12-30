# garnet

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/garnet](https://github.com/microsoft/garnet)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 12149 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

通过 RESP 客户端访问远程缓存，读写键值并管理分片。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/garnet/blob/08771ec18904e29a9083985ea880156557f8fa24/README.md)了解技术资料。
- **输入与输出**　文本 → 文本

### 环境要求

示例使用 Garnet + RESP client。

### 使用限制

持久化和并发行为依赖存储配置，先在隔离目录中验证读写与恢复。

### 开始使用

1. 参照 [`StackExchange.Redis`](https://github.com/microsoft/garnet/blob/08771ec18904e29a9083985ea880156557f8fa24/README.md#L11) 核对所需文件和配置。
2. 写入一小组已知数据，再读回并核对内容。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/garnet) 在 2026-12-30T14:29:26Z 记录了 12149 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:46:15Z · commit](https://github.com/microsoft/garnet/commit/08771ec18904e29a9083985ea880156557f8fa24)。

本次为文档复核，未安装或运行上游项目。

## English

Access a remote cache over RESP and manage keys and shards.

### Features

- [Upstream reference](https://github.com/microsoft/garnet/blob/08771ec18904e29a9083985ea880156557f8fa24/README.md) · documentation
- **Inputs and outputs**　text → text

### Requirements

The example uses Garnet + RESP client.

### Limitations

Persistence and concurrency depend on storage settings. Test reads, writes and recovery in isolation.

### Getting started

1. Open the upstream instructions at [`StackExchange.Redis`](https://github.com/microsoft/garnet/blob/08771ec18904e29a9083985ea880156557f8fa24/README.md#L11) and check the settings for that revision.
2. Write a small set of known values and verify them on readback.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/garnet) recorded 12149 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:46:15Z](https://github.com/microsoft/garnet/commit/08771ec18904e29a9083985ea880156557f8fa24).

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
    "id": "garnet",
    "name": "garnet",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/garnet",
    "repo_node_id": "R_kgDOKJzsxw",
    "category": "data",
    "summary": {
      "zh-CN": "通过 RESP 客户端访问远程缓存，读写键值并管理分片。",
      "en": "Access a remote cache over RESP and manage keys and shards."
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
        "zh-CN": "通过 RESP 客户端访问远程缓存，读写键值并管理分片。上游示例或接入说明见 StackExchange.Redis。",
        "en": "Access a remote cache over RESP and manage keys and shards. See StackExchange.Redis in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/garnet/blob/08771ec18904e29a9083985ea880156557f8fa24/README.md#L11"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/garnet/commit/08771ec18904e29a9083985ea880156557f8fa24",
        "occurred_at": "2026-12-29T19:46:15Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/garnet/blob/08771ec18904e29a9083985ea880156557f8fa24/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/garnet/blob/08771ec18904e29a9083985ea880156557f8fa24/README.md#L11"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/garnet"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "access-remote-cache-over-resp-manage-keys-shards",
        "data-storage"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "linux",
        "windows"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/garnet",
    "repo_node_id": "R_kgDOKJzsxw",
    "stargazers_count": 12149,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/garnet"
  }
}
```

</details>
