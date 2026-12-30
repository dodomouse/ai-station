# woff2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/woff2](https://github.com/google/woff2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1837 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在字体文件和 WOFF2 之间转换，为网页准备压缩资源。

### 主要功能

- 可从[上游文档](https://github.com/google/woff2/blob/116d85cea28f27754acda0d0469ff8c0cc92e593/README.md)了解命令行、C/C++接口。
- **输入与输出**　二进制文件 → 二进制文件

### 环境要求

示例使用 C++ + Make。

### 使用限制

编码方和解码方需要约定相同的封装格式。压缩率和耗时随样本变化。

### 开始使用

1. 参照 [`woff2_decompress myfont.woff2`](https://github.com/google/woff2/blob/116d85cea28f27754acda0d0469ff8c0cc92e593/README.md#L57) 核对所需文件和配置。
2. 对小文件执行一次往返转换，核对还原后的字节。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/woff2) 在 2026-12-30T14:30:46Z 记录了 1837 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T20:53:26Z · commit](https://github.com/google/woff2/commit/116d85cea28f27754acda0d0469ff8c0cc92e593)。

本次为文档复核，未安装或运行上游项目。

## English

Convert font files to and from WOFF2 for web delivery.

### Features

- [Upstream reference](https://github.com/google/woff2/blob/116d85cea28f27754acda0d0469ff8c0cc92e593/README.md) · CLI, C/C++ SDK
- **Inputs and outputs**　binaries → binaries

### Requirements

The example uses C++ + Make.

### Limitations

Encoder and decoder must agree on the format. Compression ratio and latency vary with the sample.

### Getting started

1. Open the upstream instructions at [`woff2_decompress myfont.woff2`](https://github.com/google/woff2/blob/116d85cea28f27754acda0d0469ff8c0cc92e593/README.md#L57) and check the settings for that revision.
2. Round-trip a small file and compare the decoded bytes with the original.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/woff2) recorded 1837 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T20:53:26Z](https://github.com/google/woff2/commit/116d85cea28f27754acda0d0469ff8c0cc92e593).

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
    "id": "woff2",
    "name": "woff2",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/woff2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDk5MzEwMw==",
    "category": "data",
    "summary": {
      "zh-CN": "在字体文件和 WOFF2 之间转换，为网页准备压缩资源。",
      "en": "Convert font files to and from WOFF2 for web delivery."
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
        "zh-CN": "在字体文件和 WOFF2 之间转换，为网页准备压缩资源。上游示例或接入说明见 woff2_decompress myfont.woff2。",
        "en": "Convert font files to and from WOFF2 for web delivery. See woff2_decompress myfont.woff2 in the upstream reference."
      },
      "source_url": "https://github.com/google/woff2/blob/116d85cea28f27754acda0d0469ff8c0cc92e593/README.md#L57"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/woff2/commit/116d85cea28f27754acda0d0469ff8c0cc92e593",
        "occurred_at": "2026-12-17T20:53:26Z",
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
        "url": "https://github.com/google/woff2/blob/116d85cea28f27754acda0d0469ff8c0cc92e593/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/woff2/blob/116d85cea28f27754acda0d0469ff8c0cc92e593/README.md#L57"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/woff2"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "convert-font-files-woff2-web-delivery",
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
      "callable_entrypoint": "woff2_decompress myfont.woff2"
    }
  },
  "snapshot": {
    "full_name": "google/woff2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDk5MzEwMw==",
    "stargazers_count": 1837,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/woff2"
  }
}
```

</details>
