# snappy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/snappy](https://github.com/google/snappy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 6639 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在原生程序中快速压缩和还原字节块，降低数据流传输开销。

### 主要功能

- 可从[上游文档](https://github.com/google/snappy/blob/946606459314e55d029c85f9a8c46f8809467f0f/README.md)了解C/C++接口。
- **输入与输出**　二进制文件 → 二进制文件

### 环境要求

示例使用 C++ + Snappy。

### 使用限制

编码方和解码方需要约定相同的封装格式。压缩率和耗时随样本变化。

### 开始使用

1. 参照 [`snappy.h`](https://github.com/google/snappy/blob/946606459314e55d029c85f9a8c46f8809467f0f/README.md#L91) 核对所需文件和配置。
2. 对小文件执行一次往返转换，核对还原后的字节。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/snappy) 在 2026-12-30T14:29:23Z 记录了 6639 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-23T09:56:31Z · commit](https://github.com/google/snappy/commit/946606459314e55d029c85f9a8c46f8809467f0f)。

本次为文档复核，未安装或运行上游项目。

## English

Compress and restore byte blocks for low-overhead data streams.

### Features

- [Upstream reference](https://github.com/google/snappy/blob/946606459314e55d029c85f9a8c46f8809467f0f/README.md) · C/C++ SDK
- **Inputs and outputs**　binaries → binaries

### Requirements

The example uses C++ + Snappy.

### Limitations

Encoder and decoder must agree on the format. Compression ratio and latency vary with the sample.

### Getting started

1. Open the upstream instructions at [`snappy.h`](https://github.com/google/snappy/blob/946606459314e55d029c85f9a8c46f8809467f0f/README.md#L91) and check the settings for that revision.
2. Round-trip a small file and compare the decoded bytes with the original.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/snappy) recorded 6639 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-23T09:56:31Z](https://github.com/google/snappy/commit/946606459314e55d029c85f9a8c46f8809467f0f).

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
    "id": "snappy",
    "name": "snappy",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/snappy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzM4MTYwNQ==",
    "category": "data",
    "summary": {
      "zh-CN": "在原生程序中快速压缩和还原字节块，降低数据流传输开销。",
      "en": "Compress and restore byte blocks for low-overhead data streams."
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
        "zh-CN": "在原生程序中快速压缩和还原字节块，降低数据流传输开销。上游示例或接入说明见 snappy.h。",
        "en": "Compress and restore byte blocks for low-overhead data streams. See snappy.h in the upstream reference."
      },
      "source_url": "https://github.com/google/snappy/blob/946606459314e55d029c85f9a8c46f8809467f0f/README.md#L91"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/snappy/commit/946606459314e55d029c85f9a8c46f8809467f0f",
        "occurred_at": "2026-10-23T09:56:31Z",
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
        "url": "https://github.com/google/snappy/blob/946606459314e55d029c85f9a8c46f8809467f0f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/snappy/blob/946606459314e55d029c85f9a8c46f8809467f0f/README.md#L91"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/snappy"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "compress-restore-byte-blocks-low-overhead-data-streams",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/snappy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzM4MTYwNQ==",
    "stargazers_count": 6639,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/snappy"
  }
}
```

</details>
