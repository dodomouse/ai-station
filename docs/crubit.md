# crubit

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/crubit](https://github.com/google/crubit)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1179 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在 C++ 与 Rust 之间双向生成绑定，复用现有函数接口。

### 主要功能

- 可从[上游文档](https://github.com/google/crubit/blob/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f/README.md)了解Rust库、C/C++接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Bazel + C++ + Rust。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`examples/build_systems/bazel`](https://github.com/google/crubit/blob/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f/README.md#L133) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/crubit) 在 2026-12-30T14:30:46Z 记录了 1179 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T01:09:13Z · commit](https://github.com/google/crubit/commit/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f)。

本次为文档复核，未安装或运行上游项目。

## English

Generate bidirectional C++ and Rust bindings and reuse function interfaces.

### Features

- [Upstream reference](https://github.com/google/crubit/blob/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f/README.md) · Rust crate, C/C++ SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses Bazel + C++ + Rust.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`examples/build_systems/bazel`](https://github.com/google/crubit/blob/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f/README.md#L133) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/crubit) recorded 1179 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T01:09:13Z](https://github.com/google/crubit/commit/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f).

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
    "id": "crubit",
    "name": "crubit",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/crubit",
    "repo_node_id": "R_kgDOG7rm2A",
    "category": "development",
    "summary": {
      "zh-CN": "在 C++ 与 Rust 之间双向生成绑定，复用现有函数接口。",
      "en": "Generate bidirectional C++ and Rust bindings and reuse function interfaces."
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
        "zh-CN": "在 C++ 与 Rust 之间双向生成绑定，复用现有函数接口。上游示例或接入说明见 examples/build_systems/bazel。",
        "en": "Generate bidirectional C++ and Rust bindings and reuse function interfaces. See examples/build_systems/bazel in the upstream reference."
      },
      "source_url": "https://github.com/google/crubit/blob/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f/README.md#L133"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/crubit/commit/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f",
        "occurred_at": "2026-12-30T01:09:13Z",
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
        "url": "https://github.com/google/crubit/blob/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/crubit/blob/f6a1fbf4851b525b0af831d4b8c1249997e3ca1f/README.md#L133"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/crubit"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "rust-crate",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "generate-bidirectional-c-rust-bindings-reuse-function-interfaces",
        "software-integration"
      ],
      "inputs": [
        "source-code"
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
    "full_name": "google/crubit",
    "repo_node_id": "R_kgDOG7rm2A",
    "stargazers_count": 1179,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/crubit"
  }
}
```

</details>
