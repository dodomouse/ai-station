# Microsoft.IO.RecyclableMemoryStream

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/Microsoft.IO.RecyclableMemoryStream](https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2154 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

通过缓冲池复用 .NET 内存流，减少重复读写中的内存分配。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/blob/2340a0f5fae92519d956b4e35e5a959b7a752df2/README.md)了解技术资料。
- **输入与输出**　二进制文件 → 二进制文件

### 环境要求

示例使用 .NET + Microsoft.IO.RecyclableMemoryStream。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`manager.GetStream()`](https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/blob/2340a0f5fae92519d956b4e35e5a959b7a752df2/README.md#L99) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/Microsoft.IO.RecyclableMemoryStream) 在 2026-12-30T14:30:51Z 记录了 2154 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-03T16:56:18Z · commit](https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/commit/2340a0f5fae92519d956b4e35e5a959b7a752df2)。

本次为文档复核，未安装或运行上游项目。

## English

Reuse pooled .NET memory streams and reduce allocations across repeated operations.

### Features

- [Upstream reference](https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/blob/2340a0f5fae92519d956b4e35e5a959b7a752df2/README.md) · documentation
- **Inputs and outputs**　binaries → binaries

### Requirements

The example uses .NET + Microsoft.IO.RecyclableMemoryStream.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`manager.GetStream()`](https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/blob/2340a0f5fae92519d956b4e35e5a959b7a752df2/README.md#L99) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/Microsoft.IO.RecyclableMemoryStream) recorded 2154 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-03T16:56:18Z](https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/commit/2340a0f5fae92519d956b4e35e5a959b7a752df2).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:47:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "microsoft-io-recyclablememorystream",
    "name": "Microsoft.IO.RecyclableMemoryStream",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/Microsoft.IO.RecyclableMemoryStream",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTgzOTcyMg==",
    "category": "development",
    "summary": {
      "zh-CN": "通过缓冲池复用 .NET 内存流，减少重复读写中的内存分配。",
      "en": "Reuse pooled .NET memory streams and reduce allocations across repeated operations."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:47:50Z",
        "en": "2026-12-30T14:47:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "通过缓冲池复用 .NET 内存流，减少重复读写中的内存分配。上游示例或接入说明见 manager.GetStream()。",
        "en": "Reuse pooled .NET memory streams and reduce allocations across repeated operations. See manager.GetStream() in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/blob/2340a0f5fae92519d956b4e35e5a959b7a752df2/README.md#L99"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/commit/2340a0f5fae92519d956b4e35e5a959b7a752df2",
        "occurred_at": "2026-12-03T16:56:18Z",
        "reviewed_at": "2026-12-30T14:47:50Z",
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
        "url": "https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/blob/2340a0f5fae92519d956b4e35e5a959b7a752df2/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/Microsoft.IO.RecyclableMemoryStream/blob/2340a0f5fae92519d956b4e35e5a959b7a752df2/README.md#L99"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/Microsoft.IO.RecyclableMemoryStream"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "reuse-pooled-net-memory-streams-reduce-allocations-across-repeated-operatio",
        "software-integration"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/Microsoft.IO.RecyclableMemoryStream",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTgzOTcyMg==",
    "stargazers_count": 2154,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/Microsoft.IO.RecyclableMemoryStream"
  }
}
```

</details>
