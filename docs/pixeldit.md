# PixelDiT

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/PixelDiT](https://github.com/NVlabs/PixelDiT)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 1039 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在像素空间按文本生成图像，用配置和检查点控制生成分辨率。

### 环境要求

示例环境为 Python, PyTorch, PixelDiT。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/PixelDiT/blob/f7d7c35f71893d81c6e71d2576ea80601a1e8529/README.md)。

### 使用限制

文本生成示例位于 t2i，初代 PixelDiT 和 PixelDiT2 应分别配置环境。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/PixelDiT/blob/f7d7c35f71893d81c6e71d2576ea80601a1e8529/t2i/README.md#L19)，按示例准备输入和参数。入口为 `python inference.py`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/PixelDiT)于 2026-12-30T14:29:20Z 记录 1039 Star，达到 1,000 Star 的收录门槛。[2026-10-16 的提交](https://github.com/NVlabs/PixelDiT/commit/f7d7c35f71893d81c6e71d2576ea80601a1e8529)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate images directly in pixel space from text using resolution-specific configurations and checkpoints.

### Requirements

The example uses Python, PyTorch, PixelDiT. See the [project guide at the reviewed revision](https://github.com/NVlabs/PixelDiT/blob/f7d7c35f71893d81c6e71d2576ea80601a1e8529/README.md) for setup details.

### Limitations

Run the text example under t2i and keep separate environments for PixelDiT and PixelDiT2.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/PixelDiT/blob/f7d7c35f71893d81c6e71d2576ea80601a1e8529/t2i/README.md#L19) to prepare the inputs and arguments for `python inference.py`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/PixelDiT) snapshot at 2026-12-30T14:29:20Z recorded 1039 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-16](https://github.com/NVlabs/PixelDiT/commit/f7d7c35f71893d81c6e71d2576ea80601a1e8529) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:52:12Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "pixeldit",
    "name": "PixelDiT",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/PixelDiT",
    "repo_node_id": "R_kgDOR1E-2g",
    "category": "media",
    "summary": {
      "zh-CN": "在像素空间按文本生成图像，用配置和检查点控制生成分辨率。",
      "en": "Generate images directly in pixel space from text using resolution-specific configurations and checkpoints."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:52:12Z",
        "en": "2026-12-30T14:52:12Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在像素空间按文本生成图像，用配置和检查点控制生成分辨率。",
        "en": "Generate images directly in pixel space from text using resolution-specific configurations and checkpoints."
      },
      "source_url": "https://github.com/NVlabs/PixelDiT/blob/f7d7c35f71893d81c6e71d2576ea80601a1e8529/t2i/README.md#L19"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/PixelDiT/commit/f7d7c35f71893d81c6e71d2576ea80601a1e8529",
        "occurred_at": "2026-10-16T04:33:40Z",
        "reviewed_at": "2026-12-30T14:52:12Z",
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
        "url": "https://github.com/NVlabs/PixelDiT/blob/f7d7c35f71893d81c6e71d2576ea80601a1e8529/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/PixelDiT/blob/f7d7c35f71893d81c6e71d2576ea80601a1e8529/t2i/README.md#L19"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/PixelDiT"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "pixel-space-diffusion",
        "text-to-image"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python inference.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/PixelDiT",
    "stargazers_count": 1039,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/PixelDiT",
    "repo_node_id": "R_kgDOR1E-2g",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
