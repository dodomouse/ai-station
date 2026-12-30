# filament

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/filament](https://github.com/google/filament)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 21494 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

加载三维场景并编译材质，实时渲染基于物理的光照效果。

### 主要功能

- 可从[上游文档](https://github.com/google/filament/blob/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/README.md)了解C/C++接口。
- **输入与输出**　三维场景 → 图像

### 环境要求

示例使用 Android + Filament。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`com.google.android.filament`](https://github.com/google/filament/blob/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/README.md#L34) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/filament) 在 2026-12-30T14:29:23Z 记录了 21494 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:24:21Z · commit](https://github.com/google/filament/commit/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac)。

本次为文档复核，未安装或运行上游项目。

## English

Load scenes and compile materials for real-time physically based rendering.

### Features

- [Upstream reference](https://github.com/google/filament/blob/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/README.md) · C/C++ SDK
- **Inputs and outputs**　3D scenes → images

### Requirements

The example uses Android + Filament.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`com.google.android.filament`](https://github.com/google/filament/blob/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/README.md#L34) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/filament) recorded 21494 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:24:21Z](https://github.com/google/filament/commit/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac).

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
    "id": "filament",
    "name": "filament",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/filament",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDM0NTUxMTY=",
    "category": "media",
    "summary": {
      "zh-CN": "加载三维场景并编译材质，实时渲染基于物理的光照效果。",
      "en": "Load scenes and compile materials for real-time physically based rendering."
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
        "zh-CN": "加载三维场景并编译材质，实时渲染基于物理的光照效果。上游示例或接入说明见 com.google.android.filament。",
        "en": "Load scenes and compile materials for real-time physically based rendering. See com.google.android.filament in the upstream reference."
      },
      "source_url": "https://github.com/google/filament/blob/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/README.md#L34"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/filament/commit/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac",
        "occurred_at": "2026-12-29T19:24:21Z",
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
        "url": "https://github.com/google/filament/blob/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/filament/blob/4ba9a34739acd325f3fad13cbd5fde3ca8b33eac/README.md#L34"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/filament"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "load-scenes-compile-materials-real-time-physically-based-rendering",
        "graphics-processing"
      ],
      "inputs": [
        "3d-mesh-scene"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "android"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/filament",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDM0NTUxMTY=",
    "stargazers_count": 21494,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/filament"
  }
}
```

</details>
