# HunyuanDiT

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/HunyuanDiT](https://github.com/Tencent-Hunyuan/HunyuanDiT)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 4290 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

根据中英文提示词生成多分辨率图片，可在同一提示下比较不同推理设置。

### 环境要求

示例环境为 Python, Conda, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/HunyuanDiT/blob/bf37693476a86e281006173ddd364debbb3c3624/README.md)。

### 使用限制

不同权重版本的风格条件参数有差异，需按模型目录选择示例。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/HunyuanDiT/blob/bf37693476a86e281006173ddd364debbb3c3624/README.md#L480)，按示例准备输入和参数。入口为 `python sample_t2i.py`。
2. 先用一条短提示生成一张图，检查主体、构图和文字是否符合要求。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/HunyuanDiT)于 2026-12-30T14:29:14Z 记录 4290 Star，达到 1,000 Star 的收录门槛。[2026-10-08 的提交](https://github.com/Tencent-Hunyuan/HunyuanDiT/commit/bf37693476a86e281006173ddd364debbb3c3624)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate images at multiple resolutions from Chinese or English prompts and compare inference settings.

### Requirements

The example uses Python, Conda, CUDA. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/HunyuanDiT/blob/bf37693476a86e281006173ddd364debbb3c3624/README.md) for setup details.

### Limitations

Style conditioning varies by checkpoint version. Use the example for the selected model directory.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/HunyuanDiT/blob/bf37693476a86e281006173ddd364debbb3c3624/README.md#L480) to prepare the inputs and arguments for `python sample_t2i.py`.
2. Generate one image from a short prompt and check the subject, composition and lettering.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/HunyuanDiT) snapshot at 2026-12-30T14:29:14Z recorded 4290 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-08](https://github.com/Tencent-Hunyuan/HunyuanDiT/commit/bf37693476a86e281006173ddd364debbb3c3624) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "hunyuandit",
    "name": "HunyuanDiT",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/HunyuanDiT",
    "repo_node_id": "R_kgDOL5rCYQ",
    "category": "media",
    "summary": {
      "zh-CN": "根据中英文提示词生成多分辨率图片，可在同一提示下比较不同推理设置。",
      "en": "Generate images at multiple resolutions from Chinese or English prompts and compare inference settings."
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
        "zh-CN": "根据中英文提示词生成多分辨率图片，可在同一提示下比较不同推理设置。",
        "en": "Generate images at multiple resolutions from Chinese or English prompts and compare inference settings."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/HunyuanDiT/blob/bf37693476a86e281006173ddd364debbb3c3624/README.md#L480"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanDiT/commit/bf37693476a86e281006173ddd364debbb3c3624",
        "occurred_at": "2026-10-08T09:21:47Z",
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
        "url": "https://github.com/Tencent-Hunyuan/HunyuanDiT/blob/bf37693476a86e281006173ddd364debbb3c3624/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/HunyuanDiT/blob/bf37693476a86e281006173ddd364debbb3c3624/README.md#L480"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/HunyuanDiT"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "text-to-image",
        "bilingual-prompts"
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
      "callable_entrypoint": "python sample_t2i.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/HunyuanDiT",
    "stargazers_count": 4290,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/HunyuanDiT",
    "repo_node_id": "R_kgDOL5rCYQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
