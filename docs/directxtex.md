# DirectXTex

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/DirectXTex](https://github.com/microsoft/DirectXTex)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2205 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

读写 DDS 纹理，通过命令行转换格式与尺寸。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/DirectXTex/blob/297b7979cc797f846720f7064fa36e15b77c87aa/README.md)了解命令行、C/C++接口。
- **输入与输出**　图像 → 图像

### 环境要求

示例使用 Windows + DirectXTex。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`texconv`](https://github.com/microsoft/DirectXTex/blob/297b7979cc797f846720f7064fa36e15b77c87aa/README.md#L33) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/DirectXTex) 在 2026-12-30T14:30:51Z 记录了 2205 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T18:55:35Z · commit](https://github.com/microsoft/DirectXTex/commit/297b7979cc797f846720f7064fa36e15b77c87aa)。

本次为文档复核，未安装或运行上游项目。

## English

Read and write DDS textures and convert formats and dimensions from the CLI.

### Features

- [Upstream reference](https://github.com/microsoft/DirectXTex/blob/297b7979cc797f846720f7064fa36e15b77c87aa/README.md) · CLI, C/C++ SDK
- **Inputs and outputs**　images → images

### Requirements

The example uses Windows + DirectXTex.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`texconv`](https://github.com/microsoft/DirectXTex/blob/297b7979cc797f846720f7064fa36e15b77c87aa/README.md#L33) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/DirectXTex) recorded 2205 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T18:55:35Z](https://github.com/microsoft/DirectXTex/commit/297b7979cc797f846720f7064fa36e15b77c87aa).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "directxtex",
    "name": "DirectXTex",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/DirectXTex",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzY4ODY0Mg==",
    "category": "media",
    "summary": {
      "zh-CN": "读写 DDS 纹理，通过命令行转换格式与尺寸。",
      "en": "Read and write DDS textures and convert formats and dimensions from the CLI."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "读写 DDS 纹理，通过命令行转换格式与尺寸。上游示例或接入说明见 texconv。",
        "en": "Read and write DDS textures and convert formats and dimensions from the CLI. See texconv in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/DirectXTex/blob/297b7979cc797f846720f7064fa36e15b77c87aa/README.md#L33"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/DirectXTex/commit/297b7979cc797f846720f7064fa36e15b77c87aa",
        "occurred_at": "2026-12-29T18:55:35Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/DirectXTex/blob/297b7979cc797f846720f7064fa36e15b77c87aa/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/DirectXTex/blob/297b7979cc797f846720f7064fa36e15b77c87aa/README.md#L33"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/DirectXTex"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "cli",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "read-write-dds-textures-convert-formats-dimensions-cli",
        "graphics-processing"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/DirectXTex",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzY4ODY0Mg==",
    "stargazers_count": 2205,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/DirectXTex"
  }
}
```

</details>
