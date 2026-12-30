# Prism

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/Prism](https://github.com/Tencent-Hunyuan/Prism)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1327 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

在视频扩散中使用动态稀疏注意力，按输入条件生成高分辨率视频。

### 环境要求

示例环境为 Python 3.10+, CUDA 12.4+, FlashAttention。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/Prism/blob/2de51622999f826e7b37d55711e8020203376acb/README.md)。

### 使用限制

推理与训练的硬件需求相差较大，上游 720p 原生训练要求至少 32 张 80 GB 显卡。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/Prism/blob/2de51622999f826e7b37d55711e8020203376acb/README.md#L234)，按示例准备输入和参数。入口为 `bash prism_infer.sh`。
2. 先用短片段检查首尾帧、画面尺寸与播放时长，再处理长序列。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/Prism)于 2026-12-30T14:29:14Z 记录 1327 Star，达到 1,000 Star 的收录门槛。[2026-10-31 的提交](https://github.com/Tencent-Hunyuan/Prism/commit/2de51622999f826e7b37d55711e8020203376acb)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Use dynamic sparse attention in video diffusion to generate high-resolution clips from conditioning inputs.

### Requirements

The example uses Python 3.10+, CUDA 12.4+, FlashAttention. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/Prism/blob/2de51622999f826e7b37d55711e8020203376acb/README.md) for setup details.

### Limitations

Inference and training have different resource needs. Upstream specifies at least 32 GPUs with 80 GB each for native 720p training.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/Prism/blob/2de51622999f826e7b37d55711e8020203376acb/README.md#L234) to prepare the inputs and arguments for `bash prism_infer.sh`.
2. Check the first and last frames, dimensions and duration of a short clip before scaling up.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/Prism) snapshot at 2026-12-30T14:29:14Z recorded 1327 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-31](https://github.com/Tencent-Hunyuan/Prism/commit/2de51622999f826e7b37d55711e8020203376acb) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "prism",
    "name": "Prism",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/Prism",
    "repo_node_id": "R_kgDOUjsaWw",
    "category": "media",
    "summary": {
      "zh-CN": "在视频扩散中使用动态稀疏注意力，按输入条件生成高分辨率视频。",
      "en": "Use dynamic sparse attention in video diffusion to generate high-resolution clips from conditioning inputs."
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
        "zh-CN": "在视频扩散中使用动态稀疏注意力，按输入条件生成高分辨率视频。",
        "en": "Use dynamic sparse attention in video diffusion to generate high-resolution clips from conditioning inputs."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/Prism/blob/2de51622999f826e7b37d55711e8020203376acb/README.md#L234"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/Prism/commit/2de51622999f826e7b37d55711e8020203376acb",
        "occurred_at": "2026-10-31T07:19:25Z",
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
        "url": "https://github.com/Tencent-Hunyuan/Prism/blob/2de51622999f826e7b37d55711e8020203376acb/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/Prism/blob/2de51622999f826e7b37d55711e8020203376acb/README.md#L234"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/Prism"
      }
    ],
    "ai_profile": {
      "subdomain": "video-animation-engines",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "sparse-attention",
        "video-diffusion"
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
      "callable_entrypoint": "bash prism_infer.sh",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/Prism",
    "stargazers_count": 1327,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/Prism",
    "repo_node_id": "R_kgDOUjsaWw",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
