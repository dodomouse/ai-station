# zopfli

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/zopfli](https://github.com/google/zopfli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 3627 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

为静态资源执行压缩，选择 deflate、gzip 或 zlib 格式。

### 主要功能

- 可从[上游文档](https://github.com/google/zopfli/blob/176f11828f20d4bcf3e002f0f893039b92e3aaaa/README)了解命令行、C/C++接口。
- **输入与输出**　二进制文件 → 二进制文件

### 环境要求

示例使用 C + Zopfli。

### 使用限制

高压缩率会增加编码时间，适合预先压缩静态文件。

### 开始使用

1. 参照 [`ZopfliCompress`](https://github.com/google/zopfli/blob/176f11828f20d4bcf3e002f0f893039b92e3aaaa/README#L4) 核对所需文件和配置。
2. 对小文件执行一次往返转换，核对还原后的字节。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/zopfli) 在 2026-12-30T14:30:46Z 记录了 3627 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T10:43:29Z · commit](https://github.com/google/zopfli/commit/176f11828f20d4bcf3e002f0f893039b92e3aaaa)。

本次为文档复核，未安装或运行上游项目。

## English

Compress static assets and choose deflate, gzip or zlib output.

### Features

- [Upstream reference](https://github.com/google/zopfli/blob/176f11828f20d4bcf3e002f0f893039b92e3aaaa/README) · CLI, C/C++ SDK
- **Inputs and outputs**　binaries → binaries

### Requirements

The example uses C + Zopfli.

### Limitations

Higher compression costs encoding time. Prefer offline processing of static files.

### Getting started

1. Open the upstream instructions at [`ZopfliCompress`](https://github.com/google/zopfli/blob/176f11828f20d4bcf3e002f0f893039b92e3aaaa/README#L4) and check the settings for that revision.
2. Round-trip a small file and compare the decoded bytes with the original.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/zopfli) recorded 3627 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T10:43:29Z](https://github.com/google/zopfli/commit/176f11828f20d4bcf3e002f0f893039b92e3aaaa).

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
    "id": "zopfli",
    "name": "zopfli",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/zopfli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTg5MjI1MQ==",
    "category": "data",
    "summary": {
      "zh-CN": "为静态资源执行压缩，选择 deflate、gzip 或 zlib 格式。",
      "en": "Compress static assets and choose deflate, gzip or zlib output."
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
        "zh-CN": "为静态资源执行压缩，选择 deflate、gzip 或 zlib 格式。上游示例或接入说明见 ZopfliCompress。",
        "en": "Compress static assets and choose deflate, gzip or zlib output. See ZopfliCompress in the upstream reference."
      },
      "source_url": "https://github.com/google/zopfli/blob/176f11828f20d4bcf3e002f0f893039b92e3aaaa/README#L4"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/zopfli/commit/176f11828f20d4bcf3e002f0f893039b92e3aaaa",
        "occurred_at": "2026-12-29T10:43:29Z",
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
        "url": "https://github.com/google/zopfli/blob/176f11828f20d4bcf3e002f0f893039b92e3aaaa/README"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/zopfli/blob/176f11828f20d4bcf3e002f0f893039b92e3aaaa/README#L4"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/zopfli"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "compress-static-assets-choose-deflate-gzip-or-zlib-output",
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
    "full_name": "google/zopfli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMTg5MjI1MQ==",
    "stargazers_count": 3627,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/zopfli"
  }
}
```

</details>
