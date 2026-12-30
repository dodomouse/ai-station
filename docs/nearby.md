# nearby

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/nearby](https://github.com/google/nearby)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1007 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:50Z |

## 中文

发现附近设备并建立点对点连接，在应用之间传输数据。

### 主要功能

- 可从[上游文档](https://github.com/google/nearby/blob/467b43c5aba952492f5f3e11c1b8fb5165287c40/connections/README.md)了解技术资料。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 蓝牙或 Wi-Fi。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`Nearby Connections`](https://github.com/google/nearby/blob/467b43c5aba952492f5f3e11c1b8fb5165287c40/connections/README.md#L3) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/nearby) 在 2026-12-30T14:30:50Z 记录了 1007 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T22:02:41Z · commit](https://github.com/google/nearby/commit/467b43c5aba952492f5f3e11c1b8fb5165287c40)。

本次为文档复核，未安装或运行上游项目。

## English

Discover nearby devices and exchange peer-to-peer data between applications.

### Features

- [Upstream reference](https://github.com/google/nearby/blob/467b43c5aba952492f5f3e11c1b8fb5165287c40/connections/README.md) · documentation
- **Inputs and outputs**　code → binaries

### Requirements

The example uses Bluetooth or Wi-Fi.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`Nearby Connections`](https://github.com/google/nearby/blob/467b43c5aba952492f5f3e11c1b8fb5165287c40/connections/README.md#L3) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/nearby) recorded 1007 stars at 2026-12-30T14:30:50Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T22:02:41Z](https://github.com/google/nearby/commit/467b43c5aba952492f5f3e11c1b8fb5165287c40).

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
    "id": "nearby",
    "name": "nearby",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/nearby",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTgzMjU0MDE=",
    "category": "development",
    "summary": {
      "zh-CN": "发现附近设备并建立点对点连接，在应用之间传输数据。",
      "en": "Discover nearby devices and exchange peer-to-peer data between applications."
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
        "zh-CN": "发现附近设备并建立点对点连接，在应用之间传输数据。上游示例或接入说明见 Nearby Connections。",
        "en": "Discover nearby devices and exchange peer-to-peer data between applications. See Nearby Connections in the upstream reference."
      },
      "source_url": "https://github.com/google/nearby/blob/467b43c5aba952492f5f3e11c1b8fb5165287c40/connections/README.md#L3"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/nearby/commit/467b43c5aba952492f5f3e11c1b8fb5165287c40",
        "occurred_at": "2026-12-29T22:02:41Z",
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
        "url": "https://github.com/google/nearby/blob/467b43c5aba952492f5f3e11c1b8fb5165287c40/connections/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/nearby/blob/467b43c5aba952492f5f3e11c1b8fb5165287c40/connections/README.md#L3"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/nearby"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "discover-nearby-devices-exchange-peer-peer-data-between-applications",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [
        "requires-hardware-device"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/nearby",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNTgzMjU0MDE=",
    "stargazers_count": 1007,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:50Z",
    "source_url": "https://api.github.com/repos/google/nearby"
  }
}
```

</details>
