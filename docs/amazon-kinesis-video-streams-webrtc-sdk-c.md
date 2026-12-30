# amazon-kinesis-video-streams-webrtc-sdk-c

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/amazon-kinesis-video-streams-webrtc-sdk-c](https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1209 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在原生应用中建立 WebRTC 会话，实时收发音视频流。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/blob/06cf8967d6f4ec0826041b93b4ccee298dc54d7e/README.md)了解C/C++接口。
- **输入与输出**　音频 / 视频 → 音频 / 视频

### 环境要求

示例使用 C + CMake + Kinesis Video Streams。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`kvsWebrtcClientMaster`](https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/blob/06cf8967d6f4ec0826041b93b4ccee298dc54d7e/README.md#L391) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c) 在 2026-12-30T14:29:18Z 记录了 1209 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-01T14:38:10Z · issue](https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/issues/2471)。

本次为文档复核，未安装或运行上游项目。

## English

Establish WebRTC sessions in native applications and stream audio and video.

### Features

- [Upstream reference](https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/blob/06cf8967d6f4ec0826041b93b4ccee298dc54d7e/README.md) · C/C++ SDK
- **Inputs and outputs**　audio / video → audio / video

### Requirements

The example uses C + CMake + Kinesis Video Streams.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`kvsWebrtcClientMaster`](https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/blob/06cf8967d6f4ec0826041b93b4ccee298dc54d7e/README.md#L391) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c) recorded 1209 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-01T14:38:10Z](https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/issues/2471).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "amazon-kinesis-video-streams-webrtc-sdk-c",
    "name": "amazon-kinesis-video-streams-webrtc-sdk-c",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/amazon-kinesis-video-streams-webrtc-sdk-c",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDQ3ODMxMzk=",
    "category": "media",
    "summary": {
      "zh-CN": "在原生应用中建立 WebRTC 会话，实时收发音视频流。",
      "en": "Establish WebRTC sessions in native applications and stream audio and video."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在原生应用中建立 WebRTC 会话，实时收发音视频流。上游示例或接入说明见 kvsWebrtcClientMaster。",
        "en": "Establish WebRTC sessions in native applications and stream audio and video. See kvsWebrtcClientMaster in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/blob/06cf8967d6f4ec0826041b93b4ccee298dc54d7e/README.md#L391"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/issues/2471",
        "occurred_at": "2026-12-01T14:38:10Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/blob/06cf8967d6f4ec0826041b93b4ccee298dc54d7e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c/blob/06cf8967d6f4ec0826041b93b4ccee298dc54d7e/README.md#L391"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "establish-webrtc-sessions-native-applications-stream-audio-video",
        "graphics-processing"
      ],
      "inputs": [
        "audio",
        "video"
      ],
      "outputs": [
        "audio",
        "video"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "awslabs/amazon-kinesis-video-streams-webrtc-sdk-c",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDQ3ODMxMzk=",
    "stargazers_count": 1209,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/amazon-kinesis-video-streams-webrtc-sdk-c"
  }
}
```

</details>
