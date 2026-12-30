# xgplayer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[bytedance/xgplayer](https://github.com/bytedance/xgplayer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 9323 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

把视频地址绑定到网页播放器，预览生成的视频并按需扩展流媒体播放。

### 环境要求

示例环境为 JavaScript, npm, xgplayer。安装与配置参见[对应版本的项目说明](https://github.com/bytedance/xgplayer/blob/cdbb9f39787397088701d970f377152cf94d50db/README.md)。

### 使用限制

示例依赖与 id 对应的页面容器，额外流媒体协议要选配插件。

### 开始使用

1. 打开[上游用法](https://github.com/bytedance/xgplayer/blob/cdbb9f39787397088701d970f377152cf94d50db/README.md#L40)，按示例准备输入和参数。入口为 `new Player`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/bytedance/xgplayer)于 2026-12-30T14:29:12Z 记录 9323 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/bytedance/xgplayer/commit/cdbb9f39787397088701d970f377152cf94d50db)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Bind a video URL to an HTML5 player to preview generated clips and add streaming support.

### Requirements

The example uses JavaScript, npm, xgplayer. See the [project guide at the reviewed revision](https://github.com/bytedance/xgplayer/blob/cdbb9f39787397088701d970f377152cf94d50db/README.md) for setup details.

### Limitations

The player needs a matching DOM container. Additional streaming protocols use optional plugins.

### Getting started

1. Follow the [upstream example](https://github.com/bytedance/xgplayer/blob/cdbb9f39787397088701d970f377152cf94d50db/README.md#L40) to prepare the inputs and arguments for `new Player`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/bytedance/xgplayer) snapshot at 2026-12-30T14:29:12Z recorded 9323 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/bytedance/xgplayer/commit/cdbb9f39787397088701d970f377152cf94d50db) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "xgplayer",
    "name": "xgplayer",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "bytedance/xgplayer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzM2NTkyODM=",
    "category": "media",
    "summary": {
      "zh-CN": "把视频地址绑定到网页播放器，预览生成的视频并按需扩展流媒体播放。",
      "en": "Bind a video URL to an HTML5 player to preview generated clips and add streaming support."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把视频地址绑定到网页播放器，预览生成的视频并按需扩展流媒体播放。",
        "en": "Bind a video URL to an HTML5 player to preview generated clips and add streaming support."
      },
      "source_url": "https://github.com/bytedance/xgplayer/blob/cdbb9f39787397088701d970f377152cf94d50db/README.md#L40"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/bytedance/xgplayer/commit/cdbb9f39787397088701d970f377152cf94d50db",
        "occurred_at": "2026-12-30T06:11:18Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/bytedance/xgplayer/blob/cdbb9f39787397088701d970f377152cf94d50db/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/bytedance/xgplayer/blob/cdbb9f39787397088701d970f377152cf94d50db/README.md#L40"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/bytedance/xgplayer"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "html5-video-playback",
        "streaming-plugins"
      ],
      "inputs": [
        "url-webpage"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "browser"
      ],
      "callable_entrypoint": "new Player",
      "constraints": [
        "requires-browser-runtime"
      ]
    }
  },
  "snapshot": {
    "full_name": "bytedance/xgplayer",
    "stargazers_count": 9323,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/bytedance/xgplayer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzM2NTkyODM=",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
