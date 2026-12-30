# oboe

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/oboe](https://github.com/google/oboe)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4154 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在 Android 中创建低延迟音频流，统一不同系统版本的音频接口。

### 主要功能

- 可从[上游文档](https://github.com/google/oboe/blob/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b/README.md)了解C/C++接口。
- **输入与输出**　音频 → 音频

### 环境要求

示例使用 Android + C++。

### 使用限制

实际延迟取决于设备音频路径和缓冲设置，需在目标手机测量。

### 开始使用

1. 参照 [`samples directory`](https://github.com/google/oboe/blob/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b/README.md#L39) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/oboe) 在 2026-12-30T14:29:23Z 记录了 4154 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-11T00:53:18Z · commit](https://github.com/google/oboe/commit/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b)。

本次为文档复核，未安装或运行上游项目。

## English

Create low-latency Android audio streams across API versions.

### Features

- [Upstream reference](https://github.com/google/oboe/blob/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b/README.md) · C/C++ SDK
- **Inputs and outputs**　audio → audio

### Requirements

The example uses Android + C++.

### Limitations

Measure latency on target devices because audio paths and buffer settings differ.

### Getting started

1. Open the upstream instructions at [`samples directory`](https://github.com/google/oboe/blob/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b/README.md#L39) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/oboe) recorded 4154 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-11T00:53:18Z](https://github.com/google/oboe/commit/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b).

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
    "id": "oboe",
    "name": "oboe",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/oboe",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDU1NjYzMzM=",
    "category": "media",
    "summary": {
      "zh-CN": "在 Android 中创建低延迟音频流，统一不同系统版本的音频接口。",
      "en": "Create low-latency Android audio streams across API versions."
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
        "zh-CN": "在 Android 中创建低延迟音频流，统一不同系统版本的音频接口。上游示例或接入说明见 samples directory。",
        "en": "Create low-latency Android audio streams across API versions. See samples directory in the upstream reference."
      },
      "source_url": "https://github.com/google/oboe/blob/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b/README.md#L39"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/oboe/commit/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b",
        "occurred_at": "2026-12-11T00:53:18Z",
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
        "url": "https://github.com/google/oboe/blob/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/oboe/blob/e1ec366ce03864d4b2bbe67e2f499035c8dc4e0b/README.md#L39"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/oboe"
      }
    ],
    "ai_profile": {
      "subdomain": "asr-audio-music",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "create-low-latency-android-audio-streams-across-api-versions",
        "graphics-processing"
      ],
      "inputs": [
        "audio"
      ],
      "outputs": [
        "audio"
      ],
      "platforms": [
        "android"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/oboe",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDU1NjYzMzM=",
    "stargazers_count": 4154,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/oboe"
  }
}
```

</details>
