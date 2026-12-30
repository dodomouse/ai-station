# monster-mash

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/monster-mash](https://github.com/google/monster-mash)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1335 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

从二维草图生成可变形三维角色，编辑运动并预览动画。

### 主要功能

- 可从[上游文档](https://github.com/google/monster-mash/blob/a3d42a74ad57b0109a8a8acf291408ff20c809c4/README.md)了解Web界面。
- **输入与输出**　图像 → 三维场景 / 视频

### 环境要求

示例使用 浏览器。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`MonsterMash.zone`](https://github.com/google/monster-mash/blob/a3d42a74ad57b0109a8a8acf291408ff20c809c4/README.md#L9) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/monster-mash) 在 2026-12-30T14:30:46Z 记录了 1335 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T12:55:47Z · commit](https://github.com/google/monster-mash/commit/a3d42a74ad57b0109a8a8acf291408ff20c809c4)。

本次为文档复核，未安装或运行上游项目。

## English

Inflate sketches into deformable 3D characters and preview animated motion.

### Features

- [Upstream reference](https://github.com/google/monster-mash/blob/a3d42a74ad57b0109a8a8acf291408ff20c809c4/README.md) · web UI
- **Inputs and outputs**　images → 3D scenes / video

### Requirements

The example uses a browser.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`MonsterMash.zone`](https://github.com/google/monster-mash/blob/a3d42a74ad57b0109a8a8acf291408ff20c809c4/README.md#L9) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/monster-mash) recorded 1335 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T12:55:47Z](https://github.com/google/monster-mash/commit/a3d42a74ad57b0109a8a8acf291408ff20c809c4).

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
    "id": "monster-mash",
    "name": "monster-mash",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/monster-mash",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzM5NDYzMTQ=",
    "category": "media",
    "summary": {
      "zh-CN": "从二维草图生成可变形三维角色，编辑运动并预览动画。",
      "en": "Inflate sketches into deformable 3D characters and preview animated motion."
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
        "zh-CN": "从二维草图生成可变形三维角色，编辑运动并预览动画。上游示例或接入说明见 MonsterMash.zone。",
        "en": "Inflate sketches into deformable 3D characters and preview animated motion. See MonsterMash.zone in the upstream reference."
      },
      "source_url": "https://github.com/google/monster-mash/blob/a3d42a74ad57b0109a8a8acf291408ff20c809c4/README.md#L9"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/monster-mash/commit/a3d42a74ad57b0109a8a8acf291408ff20c809c4",
        "occurred_at": "2026-12-10T12:55:47Z",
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
        "url": "https://github.com/google/monster-mash/blob/a3d42a74ad57b0109a8a8acf291408ff20c809c4/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/monster-mash/blob/a3d42a74ad57b0109a8a8acf291408ff20c809c4/README.md#L9"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/monster-mash"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "inflate-sketches-deformable-3d-characters-preview-animated-motion",
        "graphics-processing"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "3d-mesh-scene",
        "video"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/monster-mash",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzM5NDYzMTQ=",
    "stargazers_count": 1335,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/monster-mash"
  }
}
```

</details>
