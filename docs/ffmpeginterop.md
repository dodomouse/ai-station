# FFmpegInterop

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/FFmpegInterop](https://github.com/microsoft/FFmpegInterop)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1365 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

为 Windows 应用构建 FFmpeg 桥接组件，接入媒体解码和播放。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/FFmpegInterop/blob/059e1862b63ba6f97f56f612a3ec802b280b6e98/README.md)了解C/C++接口。
- **输入与输出**　视频 → 视频

### 环境要求

示例使用 Windows + FFmpeg + WinRT。

### 使用限制

目标格式和设备支持的特性不同，先检查资源格式与运行环境。

### 开始使用

1. 参照 [`BuildFFmpeg.bat`](https://github.com/microsoft/FFmpegInterop/blob/059e1862b63ba6f97f56f612a3ec802b280b6e98/README.md#L31) 核对所需文件和配置。
2. 先处理一个小样例，在目标查看器中验证输出。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/FFmpegInterop) 在 2026-12-30T14:30:54Z 记录了 1365 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-05T21:10:02Z · commit](https://github.com/microsoft/FFmpegInterop/commit/059e1862b63ba6f97f56f612a3ec802b280b6e98)。

本次为文档复核，未安装或运行上游项目。

## English

Build FFmpeg interop components for media decoding and playback in Windows applications.

### Features

- [Upstream reference](https://github.com/microsoft/FFmpegInterop/blob/059e1862b63ba6f97f56f612a3ec802b280b6e98/README.md) · C/C++ SDK
- **Inputs and outputs**　video → video

### Requirements

The example uses Windows + FFmpeg + WinRT.

### Limitations

Formats and devices support different features. Check assets against the target environment.

### Getting started

1. Open the upstream instructions at [`BuildFFmpeg.bat`](https://github.com/microsoft/FFmpegInterop/blob/059e1862b63ba6f97f56f612a3ec802b280b6e98/README.md#L31) and check the settings for that revision.
2. Process a small example and inspect the output in the target viewer.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/FFmpegInterop) recorded 1365 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-05T21:10:02Z](https://github.com/microsoft/FFmpegInterop/commit/059e1862b63ba6f97f56f612a3ec802b280b6e98).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:47:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "ffmpeginterop",
    "name": "FFmpegInterop",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/FFmpegInterop",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjc1NzU0Mw==",
    "category": "media",
    "summary": {
      "zh-CN": "为 Windows 应用构建 FFmpeg 桥接组件，接入媒体解码和播放。",
      "en": "Build FFmpeg interop components for media decoding and playback in Windows applications."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:47:50Z",
        "en": "2026-12-30T14:47:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为 Windows 应用构建 FFmpeg 桥接组件，接入媒体解码和播放。上游示例或接入说明见 BuildFFmpeg.bat。",
        "en": "Build FFmpeg interop components for media decoding and playback in Windows applications. See BuildFFmpeg.bat in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/FFmpegInterop/blob/059e1862b63ba6f97f56f612a3ec802b280b6e98/README.md#L31"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/FFmpegInterop/commit/059e1862b63ba6f97f56f612a3ec802b280b6e98",
        "occurred_at": "2026-10-05T21:10:02Z",
        "reviewed_at": "2026-12-30T14:47:50Z",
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
        "url": "https://github.com/microsoft/FFmpegInterop/blob/059e1862b63ba6f97f56f612a3ec802b280b6e98/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/FFmpegInterop/blob/059e1862b63ba6f97f56f612a3ec802b280b6e98/README.md#L31"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/FFmpegInterop"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "c-cpp-sdk"
      ],
      "capabilities": [
        "build-ffmpeg-interop-components-media-decoding-playback-windows-application",
        "graphics-processing"
      ],
      "inputs": [
        "video"
      ],
      "outputs": [
        "video"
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
    "full_name": "microsoft/FFmpegInterop",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjc1NzU0Mw==",
    "stargazers_count": 1365,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/FFmpegInterop"
  }
}
```

</details>
