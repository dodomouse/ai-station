# wuffs

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/wuffs](https://github.com/google/wuffs)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4932 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

解析二进制文件格式，把压缩图像解码为像素。

### 主要功能

- 可从[上游文档](https://github.com/google/wuffs/blob/1dc7f334b42bf9374489086e90bdd6fa4d018913/README.md)了解C/C++接口。
- **输入与输出**　二进制文件 → 图像

### 环境要求

示例使用 C/C++ + Wuffs。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`doc/wuffs-the-library.md`](https://github.com/google/wuffs/blob/1dc7f334b42bf9374489086e90bdd6fa4d018913/README.md#L32) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/wuffs) 在 2026-12-30T14:29:23Z 记录了 4932 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T11:12:29Z · commit](https://github.com/google/wuffs/commit/1dc7f334b42bf9374489086e90bdd6fa4d018913)。

本次为文档复核，未安装或运行上游项目。

## English

Parse binary formats and decode compressed images into pixels.

### Features

- [Upstream reference](https://github.com/google/wuffs/blob/1dc7f334b42bf9374489086e90bdd6fa4d018913/README.md) · C/C++ SDK
- **Inputs and outputs**　binaries → images

### Requirements

The example uses C/C++ + Wuffs.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`doc/wuffs-the-library.md`](https://github.com/google/wuffs/blob/1dc7f334b42bf9374489086e90bdd6fa4d018913/README.md#L32) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/wuffs) recorded 4932 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T11:12:29Z](https://github.com/google/wuffs/commit/1dc7f334b42bf9374489086e90bdd6fa4d018913).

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
    "id": "wuffs",
    "name": "wuffs",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/wuffs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTA0ODIyNjc=",
    "category": "media",
    "summary": {
      "zh-CN": "解析二进制文件格式，把压缩图像解码为像素。",
      "en": "Parse binary formats and decode compressed images into pixels."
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
        "zh-CN": "解析二进制文件格式，把压缩图像解码为像素。上游示例或接入说明见 doc/wuffs-the-library.md。",
        "en": "Parse binary formats and decode compressed images into pixels. See doc/wuffs-the-library.md in the upstream reference."
      },
      "source_url": "https://github.com/google/wuffs/blob/1dc7f334b42bf9374489086e90bdd6fa4d018913/README.md#L32"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/wuffs/commit/1dc7f334b42bf9374489086e90bdd6fa4d018913",
        "occurred_at": "2026-12-30T11:12:29Z",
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
        "url": "https://github.com/google/wuffs/blob/1dc7f334b42bf9374489086e90bdd6fa4d018913/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/wuffs/blob/1dc7f334b42bf9374489086e90bdd6fa4d018913/README.md#L32"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/wuffs"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "parse-binary-formats-decode-compressed-images-pixels",
        "graphics-processing"
      ],
      "inputs": [
        "firmware-binary"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/wuffs",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTA0ODIyNjc=",
    "stargazers_count": 4932,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/wuffs"
  }
}
```

</details>
