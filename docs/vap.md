# vap

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/vap](https://github.com/Tencent/vap)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4188 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在网页中合成带透明度的视频动画，按帧事件控制播放与叠加效果。

### 环境要求

示例环境为 JavaScript, video-animation-player。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/vap/blob/3c4e6acd560302a9ff91a913f6946eafd3f15d83/README.md)。

### 使用限制

开源示例位于 vap_open_source 分支，MP4、配置文件和帧率需与导出素材一致。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/vap/blob/5d7c9f6789ccc5f384356001b71ef90c876cd95e/web/README.md#L20)，按示例准备输入和参数。入口为 `new Vap(options)`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/vap)于 2026-12-30T14:29:14Z 记录 4188 Star，达到 1,000 Star 的收录门槛。[2026-11-10 的提交](https://github.com/Tencent/vap/commit/3c4e6acd560302a9ff91a913f6946eafd3f15d83)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Composite transparent video animations on the web and control playback using frame events.

### Requirements

The example uses JavaScript, video-animation-player. See the [project guide at the reviewed revision](https://github.com/Tencent/vap/blob/3c4e6acd560302a9ff91a913f6946eafd3f15d83/README.md) for setup details.

### Limitations

Use the vap_open_source branch. Match the MP4, configuration and frame rate to the exported asset.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/vap/blob/5d7c9f6789ccc5f384356001b71ef90c876cd95e/web/README.md#L20) to prepare the inputs and arguments for `new Vap(options)`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/vap) snapshot at 2026-12-30T14:29:14Z recorded 4188 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-10](https://github.com/Tencent/vap/commit/3c4e6acd560302a9ff91a913f6946eafd3f15d83) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "vap",
    "name": "vap",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/vap",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTE2NTM2ODM=",
    "category": "media",
    "summary": {
      "zh-CN": "在网页中合成带透明度的视频动画，按帧事件控制播放与叠加效果。",
      "en": "Composite transparent video animations on the web and control playback using frame events."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在网页中合成带透明度的视频动画，按帧事件控制播放与叠加效果。",
        "en": "Composite transparent video animations on the web and control playback using frame events."
      },
      "source_url": "https://github.com/Tencent/vap/blob/5d7c9f6789ccc5f384356001b71ef90c876cd95e/web/README.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent/vap/commit/3c4e6acd560302a9ff91a913f6946eafd3f15d83",
        "occurred_at": "2026-11-10T07:27:47Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/Tencent/vap/blob/3c4e6acd560302a9ff91a913f6946eafd3f15d83/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/vap/blob/5d7c9f6789ccc5f384356001b71ef90c876cd95e/web/README.md#L20"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/vap"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "transparent-video-playback",
        "animation-compositing"
      ],
      "inputs": [
        "video",
        "json-yaml"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "new Vap(options)",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent/vap",
    "stargazers_count": 4188,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/vap",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTE2NTM2ODM=",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
