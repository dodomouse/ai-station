# HY-WorldPlay

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/HY-WorldPlay](https://github.com/Tencent-Hunyuan/HY-WorldPlay)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1651 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

依据输入场景和相机动作生成可探索的视频序列，支持自定义移动轨迹。

### 环境要求

示例环境为 Python 3.10, Conda, HY-WorldPlay。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/033ec318b275c5db8130459a964a1d6206f0bcab/README.md)。

### 使用限制

先下载配套模型并配置轨迹，轻量 WAN 路线会削弱动作控制和长期记忆。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/033ec318b275c5db8130459a964a1d6206f0bcab/README.md#L335)，按示例准备输入和参数。入口为 `bash run.sh`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/HY-WorldPlay)于 2026-12-30T14:29:14Z 记录 1651 Star，达到 1,000 Star 的收录门槛。[2026-11-25 的提交](https://github.com/Tencent-Hunyuan/HY-WorldPlay/commit/033ec318b275c5db8130459a964a1d6206f0bcab)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate explorable video sequences from a scene and camera actions with custom trajectories.

### Requirements

The example uses Python 3.10, Conda, HY-WorldPlay. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/033ec318b275c5db8130459a964a1d6206f0bcab/README.md) for setup details.

### Limitations

Download matching models and configure the trajectory. The lighter WAN pipeline trades off action control and long-term memory.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/033ec318b275c5db8130459a964a1d6206f0bcab/README.md#L335) to prepare the inputs and arguments for `bash run.sh`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/HY-WorldPlay) snapshot at 2026-12-30T14:29:14Z recorded 1651 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-25](https://github.com/Tencent-Hunyuan/HY-WorldPlay/commit/033ec318b275c5db8130459a964a1d6206f0bcab) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "hy-worldplay",
    "name": "HY-WorldPlay",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/HY-WorldPlay",
    "repo_node_id": "R_kgDOQl-3Kw",
    "category": "media",
    "summary": {
      "zh-CN": "依据输入场景和相机动作生成可探索的视频序列，支持自定义移动轨迹。",
      "en": "Generate explorable video sequences from a scene and camera actions with custom trajectories."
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
        "zh-CN": "依据输入场景和相机动作生成可探索的视频序列，支持自定义移动轨迹。",
        "en": "Generate explorable video sequences from a scene and camera actions with custom trajectories."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/033ec318b275c5db8130459a964a1d6206f0bcab/README.md#L335"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/HY-WorldPlay/commit/033ec318b275c5db8130459a964a1d6206f0bcab",
        "occurred_at": "2026-11-25T05:55:53Z",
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
        "url": "https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/033ec318b275c5db8130459a964a1d6206f0bcab/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/HY-WorldPlay/blob/033ec318b275c5db8130459a964a1d6206f0bcab/README.md#L335"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/HY-WorldPlay"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "action-conditioned-video",
        "camera-trajectories"
      ],
      "inputs": [
        "image",
        "natural-language-prompt"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "bash run.sh",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/HY-WorldPlay",
    "stargazers_count": 1651,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/HY-WorldPlay",
    "repo_node_id": "R_kgDOQl-3Kw",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
