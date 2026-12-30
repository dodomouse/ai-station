# HunyuanVideo

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 13012 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

根据提示词生成视频，可选 FP8 权重或多卡并行推理。

### 环境要求

示例环境为 Python 3.10.9, PyTorch 2.7.1, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/README.md)。

### 使用限制

上游 129 帧示例在 720×1280 分辨率下峰值显存约 60 GB，降低分辨率可减小开销。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/README.md#L328)，按示例准备输入和参数。入口为 `python3 sample_video.py`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/HunyuanVideo)于 2026-12-30T14:29:14Z 记录 13012 Star，达到 1,000 Star 的收录门槛。[2026-10-08 的提交](https://github.com/Tencent-Hunyuan/HunyuanVideo/commit/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate videos from prompts with optional FP8 weights or parallel inference across GPUs.

### Requirements

The example uses Python 3.10.9, PyTorch 2.7.1, CUDA. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/README.md) for setup details.

### Limitations

The upstream 129-frame run at 720×1280 peaked at about 60 GB of GPU memory. Lower resolutions reduce demand.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/README.md#L328) to prepare the inputs and arguments for `python3 sample_video.py`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/HunyuanVideo) snapshot at 2026-12-30T14:29:14Z recorded 13012 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-08](https://github.com/Tencent-Hunyuan/HunyuanVideo/commit/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "hunyuanvideo",
    "name": "HunyuanVideo",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/HunyuanVideo",
    "repo_node_id": "R_kgDONV-LBQ",
    "category": "media",
    "summary": {
      "zh-CN": "根据提示词生成视频，可选 FP8 权重或多卡并行推理。",
      "en": "Generate videos from prompts with optional FP8 weights or parallel inference across GPUs."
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
        "zh-CN": "根据提示词生成视频，可选 FP8 权重或多卡并行推理。",
        "en": "Generate videos from prompts with optional FP8 weights or parallel inference across GPUs."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/README.md#L328"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanVideo/commit/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e",
        "occurred_at": "2026-10-08T08:57:06Z",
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
        "url": "https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/4eda9cb44c3be82a6b9c4261897cb6bd3cfb084e/README.md#L328"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/HunyuanVideo"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "text-to-video",
        "fp8-inference"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python3 sample_video.py",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/HunyuanVideo",
    "stargazers_count": 13012,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/HunyuanVideo",
    "repo_node_id": "R_kgDONV-LBQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
