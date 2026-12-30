# DirectXTK

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/DirectXTK](https://github.com/microsoft/DirectXTK)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2883 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

加载纹理和精灵资源，通过批处理绘制二维场景。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/DirectXTK/blob/492dd17480acba9e8b3441b2f7073c4422d156bd/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 图像

### 环境要求

示例使用 C++ + Direct3D 11。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`SpriteBatch.h`](https://github.com/microsoft/DirectXTK/blob/492dd17480acba9e8b3441b2f7073c4422d156bd/README.md#L39) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/DirectXTK) 在 2026-12-30T14:30:51Z 记录了 2883 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T18:14:56Z · commit](https://github.com/microsoft/DirectXTK/commit/492dd17480acba9e8b3441b2f7073c4422d156bd)。

本次为文档复核，未安装或运行上游项目。

## English

Load textures and render batches of sprites through Direct3D 11.

### Features

- [Upstream reference](https://github.com/microsoft/DirectXTK/blob/492dd17480acba9e8b3441b2f7073c4422d156bd/README.md) · C/C++ SDK
- **Inputs and outputs**　code → images

### Requirements

The example uses C++ + Direct3D 11.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`SpriteBatch.h`](https://github.com/microsoft/DirectXTK/blob/492dd17480acba9e8b3441b2f7073c4422d156bd/README.md#L39) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/DirectXTK) recorded 2883 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T18:14:56Z](https://github.com/microsoft/DirectXTK/commit/492dd17480acba9e8b3441b2f7073c4422d156bd).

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
    "id": "directxtk",
    "name": "DirectXTK",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/DirectXTK",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzY4ODcwNA==",
    "category": "media",
    "summary": {
      "zh-CN": "加载纹理和精灵资源，通过批处理绘制二维场景。",
      "en": "Load textures and render batches of sprites through Direct3D 11."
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
        "zh-CN": "加载纹理和精灵资源，通过批处理绘制二维场景。上游示例或接入说明见 SpriteBatch.h。",
        "en": "Load textures and render batches of sprites through Direct3D 11. See SpriteBatch.h in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/DirectXTK/blob/492dd17480acba9e8b3441b2f7073c4422d156bd/README.md#L39"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/DirectXTK/commit/492dd17480acba9e8b3441b2f7073c4422d156bd",
        "occurred_at": "2026-12-28T18:14:56Z",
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
        "url": "https://github.com/microsoft/DirectXTK/blob/492dd17480acba9e8b3441b2f7073c4422d156bd/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/DirectXTK/blob/492dd17480acba9e8b3441b2f7073c4422d156bd/README.md#L39"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/DirectXTK"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "load-textures-render-batches-sprites-through-direct3d-11",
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
    "full_name": "microsoft/DirectXTK",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzY4ODcwNA==",
    "stargazers_count": 2883,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/DirectXTK"
  }
}
```

</details>
