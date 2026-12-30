# s2n-quic

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/s2n-quic](https://github.com/aws/s2n-quic)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1387 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

从 Rust 建立 QUIC 连接，通过双向流收发数据。

### 主要功能

- 可从[上游文档](https://github.com/aws/s2n-quic/blob/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b/README.md)了解Rust库。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Rust + Cargo。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`examples/echo`](https://github.com/aws/s2n-quic/blob/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b/README.md#L5) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/s2n-quic) 在 2026-12-30T14:29:18Z 记录了 1387 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T20:18:32Z · commit](https://github.com/aws/s2n-quic/commit/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b)。

本次为文档复核，未安装或运行上游项目。

## English

Establish QUIC connections in Rust and exchange data over bidirectional streams.

### Features

- [Upstream reference](https://github.com/aws/s2n-quic/blob/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b/README.md) · Rust crate
- **Inputs and outputs**　code → text

### Requirements

The example uses Rust + Cargo.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`examples/echo`](https://github.com/aws/s2n-quic/blob/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b/README.md#L5) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/s2n-quic) recorded 1387 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T20:18:32Z](https://github.com/aws/s2n-quic/commit/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "s2n-quic",
    "name": "s2n-quic",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/s2n-quic",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzQ5ODc1NzI=",
    "category": "development",
    "summary": {
      "zh-CN": "从 Rust 建立 QUIC 连接，通过双向流收发数据。",
      "en": "Establish QUIC connections in Rust and exchange data over bidirectional streams."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从 Rust 建立 QUIC 连接，通过双向流收发数据。上游示例或接入说明见 examples/echo。",
        "en": "Establish QUIC connections in Rust and exchange data over bidirectional streams. See examples/echo in the upstream reference."
      },
      "source_url": "https://github.com/aws/s2n-quic/blob/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b/README.md#L5"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/s2n-quic/commit/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b",
        "occurred_at": "2026-12-29T20:18:32Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/aws/s2n-quic/blob/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/s2n-quic/blob/bfd7ddd5932ed0ca6227d924b382b0a1a4b8f34b/README.md#L5"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/s2n-quic"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "rust-crate"
      ],
      "capabilities": [
        "establish-quic-connections-rust-exchange-data-over-bidirectional-streams",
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
    "full_name": "aws/s2n-quic",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzQ5ODc1NzI=",
    "stargazers_count": 1387,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/s2n-quic"
  }
}
```

</details>
