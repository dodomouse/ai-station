# aws-lambda-rust-runtime

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-lambda-rust-runtime](https://github.com/aws/aws-lambda-rust-runtime)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3621 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

为 Rust 创建 Lambda 函数骨架，编译运行时与 HTTP 处理器。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-lambda-rust-runtime/blob/a9c70072dcaab88190ff84041d0e21389d45c261/README.md)了解Rust库、命令行。
- **输入与输出**　源代码 → 二进制文件

### 环境要求

示例使用 Rust + Cargo Lambda。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`cargo lambda new YOUR_FUNCTION_NAME`](https://github.com/aws/aws-lambda-rust-runtime/blob/a9c70072dcaab88190ff84041d0e21389d45c261/README.md#L51) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-lambda-rust-runtime) 在 2026-12-30T14:29:18Z 记录了 3621 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T14:14:43Z · commit](https://github.com/aws/aws-lambda-rust-runtime/commit/a9c70072dcaab88190ff84041d0e21389d45c261)。

本次为文档复核，未安装或运行上游项目。

## English

Scaffold Rust Lambda functions and build runtime and HTTP handlers.

### Features

- [Upstream reference](https://github.com/aws/aws-lambda-rust-runtime/blob/a9c70072dcaab88190ff84041d0e21389d45c261/README.md) · Rust crate, CLI
- **Inputs and outputs**　code → binaries

### Requirements

The example uses Rust + Cargo Lambda.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`cargo lambda new YOUR_FUNCTION_NAME`](https://github.com/aws/aws-lambda-rust-runtime/blob/a9c70072dcaab88190ff84041d0e21389d45c261/README.md#L51) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-lambda-rust-runtime) recorded 3621 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T14:14:43Z](https://github.com/aws/aws-lambda-rust-runtime/commit/a9c70072dcaab88190ff84041d0e21389d45c261).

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
    "id": "aws-lambda-rust-runtime",
    "name": "aws-lambda-rust-runtime",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-lambda-rust-runtime",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTY3NTIxNTg=",
    "category": "development",
    "summary": {
      "zh-CN": "为 Rust 创建 Lambda 函数骨架，编译运行时与 HTTP 处理器。",
      "en": "Scaffold Rust Lambda functions and build runtime and HTTP handlers."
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
        "zh-CN": "为 Rust 创建 Lambda 函数骨架，编译运行时与 HTTP 处理器。上游示例或接入说明见 cargo lambda new YOUR_FUNCTION_NAME。",
        "en": "Scaffold Rust Lambda functions and build runtime and HTTP handlers. See cargo lambda new YOUR_FUNCTION_NAME in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-lambda-rust-runtime/blob/a9c70072dcaab88190ff84041d0e21389d45c261/README.md#L51"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-lambda-rust-runtime/commit/a9c70072dcaab88190ff84041d0e21389d45c261",
        "occurred_at": "2026-12-17T14:14:43Z",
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
        "url": "https://github.com/aws/aws-lambda-rust-runtime/blob/a9c70072dcaab88190ff84041d0e21389d45c261/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-lambda-rust-runtime/blob/a9c70072dcaab88190ff84041d0e21389d45c261/README.md#L51"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-lambda-rust-runtime"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "rust-crate",
        "cli"
      ],
      "capabilities": [
        "scaffold-rust-lambda-functions-build-runtime-http-handlers",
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
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/aws-lambda-rust-runtime",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTY3NTIxNTg=",
    "stargazers_count": 3621,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-lambda-rust-runtime"
  }
}
```

</details>
