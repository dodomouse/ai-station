# zerocopy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/zerocopy](https://github.com/google/zerocopy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2692 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

为 Rust 类型定义字节转换约束，减少解析二进制结构时的复制。

### 主要功能

- 可从[上游文档](https://github.com/google/zerocopy/blob/b72affffea969a161552c391c3c94067acf8d0a4/zerocopy/src/lib.rs)了解Rust库。
- **输入与输出**　二进制文件 → 源代码

### 环境要求

示例使用 Rust + zerocopy。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`TryFromBytes`](https://github.com/google/zerocopy/blob/b72affffea969a161552c391c3c94067acf8d0a4/zerocopy/src/lib.rs#L40) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/zerocopy) 在 2026-12-30T14:30:46Z 记录了 2692 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T23:30:50Z · commit](https://github.com/google/zerocopy/commit/b72affffea969a161552c391c3c94067acf8d0a4)。

本次为文档复核，未安装或运行上游项目。

## English

Define byte conversion constraints in Rust and reduce copies during binary parsing.

### Features

- [Upstream reference](https://github.com/google/zerocopy/blob/b72affffea969a161552c391c3c94067acf8d0a4/zerocopy/src/lib.rs) · Rust crate
- **Inputs and outputs**　binaries → code

### Requirements

The example uses Rust + zerocopy.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`TryFromBytes`](https://github.com/google/zerocopy/blob/b72affffea969a161552c391c3c94067acf8d0a4/zerocopy/src/lib.rs#L40) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/zerocopy) recorded 2692 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T23:30:50Z](https://github.com/google/zerocopy/commit/b72affffea969a161552c391c3c94067acf8d0a4).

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
    "id": "zerocopy",
    "name": "zerocopy",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/zerocopy",
    "repo_node_id": "R_kgDOH9mcFw",
    "category": "development",
    "summary": {
      "zh-CN": "为 Rust 类型定义字节转换约束，减少解析二进制结构时的复制。",
      "en": "Define byte conversion constraints in Rust and reduce copies during binary parsing."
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
        "zh-CN": "为 Rust 类型定义字节转换约束，减少解析二进制结构时的复制。上游示例或接入说明见 TryFromBytes。",
        "en": "Define byte conversion constraints in Rust and reduce copies during binary parsing. See TryFromBytes in the upstream reference."
      },
      "source_url": "https://github.com/google/zerocopy/blob/b72affffea969a161552c391c3c94067acf8d0a4/zerocopy/src/lib.rs#L40"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/zerocopy/commit/b72affffea969a161552c391c3c94067acf8d0a4",
        "occurred_at": "2026-12-18T23:30:50Z",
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
        "url": "https://github.com/google/zerocopy/blob/b72affffea969a161552c391c3c94067acf8d0a4/zerocopy/src/lib.rs"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/zerocopy/blob/b72affffea969a161552c391c3c94067acf8d0a4/zerocopy/src/lib.rs#L40"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/zerocopy"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "rust-crate"
      ],
      "capabilities": [
        "define-byte-conversion-constraints-rust-reduce-copies-during-binary-parsing",
        "software-integration"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/zerocopy",
    "repo_node_id": "R_kgDOH9mcFw",
    "stargazers_count": 2692,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/zerocopy"
  }
}
```

</details>
