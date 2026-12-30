# MovieRoll

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/MovieRoll](https://github.com/Tencent-Hunyuan/MovieRoll)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1134 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

通过分段滚动推理生成长视频，按显存预算选择量化与解码方式。

### 环境要求

示例环境为 Python 3.12, CUDA, MovieRoll。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/MovieRoll/blob/993e5d3009b19699b99a79e642696bbd121466f7/README.md)。

### 使用限制

8 GB 显卡需关闭流式播放，在 VAE 解码前释放扩散模型。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/MovieRoll/blob/993e5d3009b19699b99a79e642696bbd121466f7/README.md#L242)，按示例准备输入和参数。入口为 `python generate_movieroll.py`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/MovieRoll)于 2026-12-30T14:29:14Z 记录 1134 Star，达到 1,000 Star 的收录门槛。[2026-12-18 的提交](https://github.com/Tencent-Hunyuan/MovieRoll/commit/993e5d3009b19699b99a79e642696bbd121466f7)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate long videos through rolling inference with quantization and decoding modes for different memory budgets.

### Requirements

The example uses Python 3.12, CUDA, MovieRoll. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/MovieRoll/blob/993e5d3009b19699b99a79e642696bbd121466f7/README.md) for setup details.

### Limitations

On 8 GB GPUs disable streaming playback to release the diffusion model before VAE decoding.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/MovieRoll/blob/993e5d3009b19699b99a79e642696bbd121466f7/README.md#L242) to prepare the inputs and arguments for `python generate_movieroll.py`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/MovieRoll) snapshot at 2026-12-30T14:29:14Z recorded 1134 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-18](https://github.com/Tencent-Hunyuan/MovieRoll/commit/993e5d3009b19699b99a79e642696bbd121466f7) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "movieroll",
    "name": "MovieRoll",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/MovieRoll",
    "repo_node_id": "R_kgDOVqUxHw",
    "category": "media",
    "summary": {
      "zh-CN": "通过分段滚动推理生成长视频，按显存预算选择量化与解码方式。",
      "en": "Generate long videos through rolling inference with quantization and decoding modes for different memory budgets."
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
        "zh-CN": "通过分段滚动推理生成长视频，按显存预算选择量化与解码方式。",
        "en": "Generate long videos through rolling inference with quantization and decoding modes for different memory budgets."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/MovieRoll/blob/993e5d3009b19699b99a79e642696bbd121466f7/README.md#L242"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/MovieRoll/commit/993e5d3009b19699b99a79e642696bbd121466f7",
        "occurred_at": "2026-12-18T16:05:33Z",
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
        "url": "https://github.com/Tencent-Hunyuan/MovieRoll/blob/993e5d3009b19699b99a79e642696bbd121466f7/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/MovieRoll/blob/993e5d3009b19699b99a79e642696bbd121466f7/README.md#L242"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/MovieRoll"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "long-video-generation",
        "rolling-inference"
      ],
      "inputs": [
        "natural-language-prompt",
        "image"
      ],
      "outputs": [
        "video"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python generate_movieroll.py",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/MovieRoll",
    "stargazers_count": 1134,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/MovieRoll",
    "repo_node_id": "R_kgDOVqUxHw",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
