# skia

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/skia](https://github.com/google/skia)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 11130 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在二维画布绘制图元，设置画笔样式并生成图像。

### 主要功能

- 可从[上游文档](https://github.com/google/skia/blob/67e8b3fc18bf21613d3ec71d3c91fe370296dd34/docs/examples/Canvas_drawCircle.cpp)了解C/C++接口。
- **输入与输出**　源代码 → 图像

### 环境要求

示例使用 C++ + Skia。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`canvas->drawCircle`](https://github.com/google/skia/blob/67e8b3fc18bf21613d3ec71d3c91fe370296dd34/docs/examples/Canvas_drawCircle.cpp#L8) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/skia) 在 2026-12-30T14:29:23Z 记录了 11130 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:40:05Z · commit](https://github.com/google/skia/commit/67e8b3fc18bf21613d3ec71d3c91fe370296dd34)。

本次为文档复核，未安装或运行上游项目。

## English

Draw primitives on a 2D canvas and compose images with paint styles.

### Features

- [Upstream reference](https://github.com/google/skia/blob/67e8b3fc18bf21613d3ec71d3c91fe370296dd34/docs/examples/Canvas_drawCircle.cpp) · C/C++ SDK
- **Inputs and outputs**　code → images

### Requirements

The example uses C++ + Skia.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`canvas->drawCircle`](https://github.com/google/skia/blob/67e8b3fc18bf21613d3ec71d3c91fe370296dd34/docs/examples/Canvas_drawCircle.cpp#L8) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/skia) recorded 11130 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:40:05Z](https://github.com/google/skia/commit/67e8b3fc18bf21613d3ec71d3c91fe370296dd34).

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
    "id": "skia",
    "name": "skia",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/skia",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTc3MzIyOQ==",
    "category": "media",
    "summary": {
      "zh-CN": "在二维画布绘制图元，设置画笔样式并生成图像。",
      "en": "Draw primitives on a 2D canvas and compose images with paint styles."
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
        "zh-CN": "在二维画布绘制图元，设置画笔样式并生成图像。上游示例或接入说明见 canvas->drawCircle。",
        "en": "Draw primitives on a 2D canvas and compose images with paint styles. See canvas->drawCircle in the upstream reference."
      },
      "source_url": "https://github.com/google/skia/blob/67e8b3fc18bf21613d3ec71d3c91fe370296dd34/docs/examples/Canvas_drawCircle.cpp#L8"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/skia/commit/67e8b3fc18bf21613d3ec71d3c91fe370296dd34",
        "occurred_at": "2026-12-30T13:40:05Z",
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
        "url": "https://github.com/google/skia/blob/67e8b3fc18bf21613d3ec71d3c91fe370296dd34/docs/examples/Canvas_drawCircle.cpp"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/skia/blob/67e8b3fc18bf21613d3ec71d3c91fe370296dd34/docs/examples/Canvas_drawCircle.cpp#L8"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/skia"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "draw-primitives-2d-canvas-compose-images-paint-styles",
        "graphics-processing"
      ],
      "inputs": [
        "source-code"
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
    "full_name": "google/skia",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNTc3MzIyOQ==",
    "stargazers_count": 11130,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/skia"
  }
}
```

</details>
