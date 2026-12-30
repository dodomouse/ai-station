# brotli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/brotli](https://github.com/google/brotli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 15262 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

对文件执行 Brotli 无损压缩与解压，缩小传输体积。

### 主要功能

- 可从[上游文档](https://github.com/google/brotli/blob/eb91887887564007363be8e098a1809bae3967b0/README.md)了解命令行、C/C++接口。
- **输入与输出**　二进制文件 → 二进制文件

### 环境要求

示例使用 Brotli CLI。

### 使用限制

编码方和解码方需要约定相同的封装格式。压缩率和耗时随样本变化。

### 开始使用

1. 参照 [`apt install brotli`](https://github.com/google/brotli/blob/eb91887887564007363be8e098a1809bae3967b0/README.md#L29) 核对所需文件和配置。
2. 对小文件执行一次往返转换，核对还原后的字节。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/brotli) 在 2026-12-30T14:29:23Z 记录了 15262 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T14:58:24Z · commit](https://github.com/google/brotli/commit/eb91887887564007363be8e098a1809bae3967b0)。

本次为文档复核，未安装或运行上游项目。

## English

Compress and restore files with Brotli for smaller transfers.

### Features

- [Upstream reference](https://github.com/google/brotli/blob/eb91887887564007363be8e098a1809bae3967b0/README.md) · CLI, C/C++ SDK
- **Inputs and outputs**　binaries → binaries

### Requirements

The example uses Brotli CLI.

### Limitations

Encoder and decoder must agree on the format. Compression ratio and latency vary with the sample.

### Getting started

1. Open the upstream instructions at [`apt install brotli`](https://github.com/google/brotli/blob/eb91887887564007363be8e098a1809bae3967b0/README.md#L29) and check the settings for that revision.
2. Round-trip a small file and compare the decoded bytes with the original.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/brotli) recorded 15262 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T14:58:24Z](https://github.com/google/brotli/commit/eb91887887564007363be8e098a1809bae3967b0).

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
    "id": "brotli",
    "name": "brotli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/brotli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDk5MzEzOA==",
    "category": "data",
    "summary": {
      "zh-CN": "对文件执行 Brotli 无损压缩与解压，缩小传输体积。",
      "en": "Compress and restore files with Brotli for smaller transfers."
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
        "zh-CN": "对文件执行 Brotli 无损压缩与解压，缩小传输体积。上游示例或接入说明见 apt install brotli。",
        "en": "Compress and restore files with Brotli for smaller transfers. See apt install brotli in the upstream reference."
      },
      "source_url": "https://github.com/google/brotli/blob/eb91887887564007363be8e098a1809bae3967b0/README.md#L29"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/brotli/commit/eb91887887564007363be8e098a1809bae3967b0",
        "occurred_at": "2026-12-23T14:58:24Z",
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
        "url": "https://github.com/google/brotli/blob/eb91887887564007363be8e098a1809bae3967b0/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/brotli/blob/eb91887887564007363be8e098a1809bae3967b0/README.md#L29"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/brotli"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "compress-restore-files-brotli-smaller-transfers",
        "binary-data-processing"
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
      "callable_entrypoint": "apt install brotli"
    }
  },
  "snapshot": {
    "full_name": "google/brotli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDk5MzEzOA==",
    "stargazers_count": 15262,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/brotli"
  }
}
```

</details>
