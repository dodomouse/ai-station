# msquic

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/msquic](https://github.com/microsoft/msquic)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4823 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在客户端和服务端建立 QUIC 连接，通过独立数据流传输消息。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/msquic/blob/26aef1155cc92466bd1d9e462343737dc1dcb36a/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 C + MsQuic。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`src/tools/sample/sample.c`](https://github.com/microsoft/msquic/blob/26aef1155cc92466bd1d9e462343737dc1dcb36a/README.md#L63) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/msquic) 在 2026-12-30T14:29:26Z 记录了 4823 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T20:10:50Z · commit](https://github.com/microsoft/msquic/commit/26aef1155cc92466bd1d9e462343737dc1dcb36a)。

本次为文档复核，未安装或运行上游项目。

## English

Establish QUIC connections and carry messages over independent streams.

### Features

- [Upstream reference](https://github.com/microsoft/msquic/blob/26aef1155cc92466bd1d9e462343737dc1dcb36a/README.md) · C/C++ SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses C + MsQuic.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`src/tools/sample/sample.c`](https://github.com/microsoft/msquic/blob/26aef1155cc92466bd1d9e462343737dc1dcb36a/README.md#L63) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/msquic) recorded 4823 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T20:10:50Z](https://github.com/microsoft/msquic/commit/26aef1155cc92466bd1d9e462343737dc1dcb36a).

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
    "id": "msquic",
    "name": "msquic",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/msquic",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTc2NTQxOTk=",
    "category": "development",
    "summary": {
      "zh-CN": "在客户端和服务端建立 QUIC 连接，通过独立数据流传输消息。",
      "en": "Establish QUIC connections and carry messages over independent streams."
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
        "zh-CN": "在客户端和服务端建立 QUIC 连接，通过独立数据流传输消息。上游示例或接入说明见 src/tools/sample/sample.c。",
        "en": "Establish QUIC connections and carry messages over independent streams. See src/tools/sample/sample.c in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/msquic/blob/26aef1155cc92466bd1d9e462343737dc1dcb36a/README.md#L63"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/msquic/commit/26aef1155cc92466bd1d9e462343737dc1dcb36a",
        "occurred_at": "2026-12-17T20:10:50Z",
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
        "url": "https://github.com/microsoft/msquic/blob/26aef1155cc92466bd1d9e462343737dc1dcb36a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/msquic/blob/26aef1155cc92466bd1d9e462343737dc1dcb36a/README.md#L63"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/msquic"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "establish-quic-connections-carry-messages-over-independent-streams",
        "software-integration"
      ],
      "inputs": [
        "source-code"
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
    "full_name": "microsoft/msquic",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTc2NTQxOTk=",
    "stargazers_count": 4823,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/msquic"
  }
}
```

</details>
