# DirectXTK12

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/DirectXTK12](https://github.com/microsoft/DirectXTK12)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1783 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

使用 Direct3D 12 工具加载纹理，成批渲染精灵图。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/DirectXTK12/blob/c0d9f923b11bc93710569aabc6c14f2013f07e89/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 图像

### 环境要求

示例使用 C++ + Direct3D 12。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`SpriteBatch`](https://github.com/microsoft/DirectXTK12/blob/c0d9f923b11bc93710569aabc6c14f2013f07e89/README.md#L43) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/DirectXTK12) 在 2026-12-30T14:30:51Z 记录了 1783 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T18:14:31Z · commit](https://github.com/microsoft/DirectXTK12/commit/c0d9f923b11bc93710569aabc6c14f2013f07e89)。

本次为文档复核，未安装或运行上游项目。

## English

Load textures through Direct3D 12 helpers and render batches of sprites.

### Features

- [Upstream reference](https://github.com/microsoft/DirectXTK12/blob/c0d9f923b11bc93710569aabc6c14f2013f07e89/README.md) · C/C++ SDK
- **Inputs and outputs**　code → images

### Requirements

The example uses C++ + Direct3D 12.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`SpriteBatch`](https://github.com/microsoft/DirectXTK12/blob/c0d9f923b11bc93710569aabc6c14f2013f07e89/README.md#L43) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/DirectXTK12) recorded 1783 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T18:14:31Z](https://github.com/microsoft/DirectXTK12/commit/c0d9f923b11bc93710569aabc6c14f2013f07e89).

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
    "id": "directxtk12",
    "name": "DirectXTK12",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/DirectXTK12",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MTMzNTU2Mw==",
    "category": "media",
    "summary": {
      "zh-CN": "使用 Direct3D 12 工具加载纹理，成批渲染精灵图。",
      "en": "Load textures through Direct3D 12 helpers and render batches of sprites."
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
        "zh-CN": "使用 Direct3D 12 工具加载纹理，成批渲染精灵图。上游示例或接入说明见 SpriteBatch。",
        "en": "Load textures through Direct3D 12 helpers and render batches of sprites. See SpriteBatch in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/DirectXTK12/blob/c0d9f923b11bc93710569aabc6c14f2013f07e89/README.md#L43"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/DirectXTK12/commit/c0d9f923b11bc93710569aabc6c14f2013f07e89",
        "occurred_at": "2026-12-28T18:14:31Z",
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
        "url": "https://github.com/microsoft/DirectXTK12/blob/c0d9f923b11bc93710569aabc6c14f2013f07e89/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/DirectXTK12/blob/c0d9f923b11bc93710569aabc6c14f2013f07e89/README.md#L43"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/DirectXTK12"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "load-textures-through-direct3d-12-helpers-render-batches-sprites",
        "graphics-processing"
      ],
      "inputs": [
        "source-code"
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
    "full_name": "microsoft/DirectXTK12",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MTMzNTU2Mw==",
    "stargazers_count": 1783,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/DirectXTK12"
  }
}
```

</details>
