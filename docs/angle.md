# angle

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/angle](https://github.com/google/angle)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4160 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

把 OpenGL ES 调用转换到目标图形后端，为浏览器应用渲染图像。

### 主要功能

- 可从[上游文档](https://github.com/google/angle/blob/df0b144078b05b3173a394415ba4616246ff9dcb/README.md)了解C/C++接口。
- **输入与输出**　源代码 → 图像

### 环境要求

示例使用 C++ + ANGLE。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`BuildingAngleForChromiumDevelopment.md`](https://github.com/google/angle/blob/df0b144078b05b3173a394415ba4616246ff9dcb/README.md#L124) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/angle) 在 2026-12-30T14:29:23Z 记录了 4160 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T10:48:54Z · commit](https://github.com/google/angle/commit/df0b144078b05b3173a394415ba4616246ff9dcb)。

本次为文档复核，未安装或运行上游项目。

## English

Translate OpenGL ES commands to native graphics backends for browser rendering.

### Features

- [Upstream reference](https://github.com/google/angle/blob/df0b144078b05b3173a394415ba4616246ff9dcb/README.md) · C/C++ SDK
- **Inputs and outputs**　code → images

### Requirements

The example uses C++ + ANGLE.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`BuildingAngleForChromiumDevelopment.md`](https://github.com/google/angle/blob/df0b144078b05b3173a394415ba4616246ff9dcb/README.md#L124) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/angle) recorded 4160 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T10:48:54Z](https://github.com/google/angle/commit/df0b144078b05b3173a394415ba4616246ff9dcb).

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
    "id": "angle",
    "name": "angle",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/angle",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzM1NTY4MQ==",
    "category": "media",
    "summary": {
      "zh-CN": "把 OpenGL ES 调用转换到目标图形后端，为浏览器应用渲染图像。",
      "en": "Translate OpenGL ES commands to native graphics backends for browser rendering."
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
        "zh-CN": "把 OpenGL ES 调用转换到目标图形后端，为浏览器应用渲染图像。上游示例或接入说明见 BuildingAngleForChromiumDevelopment.md。",
        "en": "Translate OpenGL ES commands to native graphics backends for browser rendering. See BuildingAngleForChromiumDevelopment.md in the upstream reference."
      },
      "source_url": "https://github.com/google/angle/blob/df0b144078b05b3173a394415ba4616246ff9dcb/README.md#L124"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/angle/commit/df0b144078b05b3173a394415ba4616246ff9dcb",
        "occurred_at": "2026-12-30T10:48:54Z",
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
        "url": "https://github.com/google/angle/blob/df0b144078b05b3173a394415ba4616246ff9dcb/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/angle/blob/df0b144078b05b3173a394415ba4616246ff9dcb/README.md#L124"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/angle"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "translate-opengl-es-commands-native-graphics-backends-browser-rendering",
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
    "full_name": "google/angle",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMzM1NTY4MQ==",
    "stargazers_count": 4160,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/angle"
  }
}
```

</details>
