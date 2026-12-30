# cuda-rust

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/cuda-rust](https://github.com/NVIDIA/cuda-rust)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4505 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在 Rust 中管理 CUDA 上下文、流和缓冲区，通过所有权约束组织异步计算。

### 环境要求

示例环境为 Rust, Cargo, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/cuda-rust/blob/bf327fe521ac842f74e8539505a279bd4593f1cb/README.md)。

### 使用限制

不同流对同一缓冲区的冲突访问需等待前序操作完成。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/cuda-rust/blob/bf327fe521ac842f74e8539505a279bd4593f1cb/cuda-core/README.md#L47)，按示例准备输入和参数。入口为 `cargo test -p cuda-core`。
2. 核对测试中的跨流访问和缓冲区所有权用例。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/cuda-rust)于 2026-12-30T14:29:20Z 记录 4505 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/cuda-rust/commit/bf327fe521ac842f74e8539505a279bd4593f1cb)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Manage CUDA contexts, streams and buffers in Rust with ownership-aware asynchronous execution.

### Requirements

The example uses Rust, Cargo, CUDA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/cuda-rust/blob/bf327fe521ac842f74e8539505a279bd4593f1cb/README.md) for setup details.

### Limitations

Conflicting accesses on different streams must wait for earlier operations to complete.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/cuda-rust/blob/bf327fe521ac842f74e8539505a279bd4593f1cb/cuda-core/README.md#L47) to prepare the inputs and arguments for `cargo test -p cuda-core`.
2. Review tests for stream access and buffer ownership.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/cuda-rust) snapshot at 2026-12-30T14:29:20Z recorded 4505 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/cuda-rust/commit/bf327fe521ac842f74e8539505a279bd4593f1cb) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "cuda-rust",
    "name": "cuda-rust",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/cuda-rust",
    "repo_node_id": "R_kgDOSJy63A",
    "category": "development",
    "summary": {
      "zh-CN": "在 Rust 中管理 CUDA 上下文、流和缓冲区，通过所有权约束组织异步计算。",
      "en": "Manage CUDA contexts, streams and buffers in Rust with ownership-aware asynchronous execution."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Rust 中管理 CUDA 上下文、流和缓冲区，通过所有权约束组织异步计算。",
        "en": "Manage CUDA contexts, streams and buffers in Rust with ownership-aware asynchronous execution."
      },
      "source_url": "https://github.com/NVIDIA/cuda-rust/blob/bf327fe521ac842f74e8539505a279bd4593f1cb/cuda-core/README.md#L47"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/cuda-rust/commit/bf327fe521ac842f74e8539505a279bd4593f1cb",
        "occurred_at": "2026-12-29T08:08:15Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/NVIDIA/cuda-rust/blob/bf327fe521ac842f74e8539505a279bd4593f1cb/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/cuda-rust/blob/bf327fe521ac842f74e8539505a279bd4593f1cb/cuda-core/README.md#L47"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/cuda-rust"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "rust-crate"
      ],
      "capabilities": [
        "rust-cuda-bindings",
        "device-memory-management"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "cargo test -p cuda-core",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/cuda-rust",
    "stargazers_count": 4505,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/cuda-rust",
    "repo_node_id": "R_kgDOSJy63A",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
