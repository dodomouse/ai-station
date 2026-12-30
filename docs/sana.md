# Sana

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/Sana](https://github.com/NVlabs/Sana)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 10101 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用 SANA 扩散模型从文本生成图片，调整引导强度和随机种子比较构图。

### 环境要求

示例环境为 PyTorch, Diffusers, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/Sana/blob/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1/README.md)。

### 使用限制

示例加载 1024 像素版 SANA 1.5，按 bfloat16 运行，其他权重需核对配置。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/Sana/blob/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1/README.md#L197)，按示例准备输入和参数。入口为 `SanaPipeline.from_pretrained`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/Sana)于 2026-12-30T14:29:20Z 记录 10101 Star，达到 1,000 Star 的收录门槛。[2026-12-26 的提交](https://github.com/NVlabs/Sana/commit/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate images from text with SANA and compare compositions across guidance scales and seeds.

### Requirements

The example uses PyTorch, Diffusers, CUDA. See the [project guide at the reviewed revision](https://github.com/NVlabs/Sana/blob/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1/README.md) for setup details.

### Limitations

The example uses the 1024-pixel SANA 1.5 checkpoint in bfloat16. Check settings for other variants.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/Sana/blob/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1/README.md#L197) to prepare the inputs and arguments for `SanaPipeline.from_pretrained`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/Sana) snapshot at 2026-12-30T14:29:20Z recorded 10101 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-26](https://github.com/NVlabs/Sana/commit/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "sana",
    "name": "Sana",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/Sana",
    "repo_node_id": "R_kgDOM_AHpw",
    "category": "media",
    "summary": {
      "zh-CN": "用 SANA 扩散模型从文本生成图片，调整引导强度和随机种子比较构图。",
      "en": "Generate images from text with SANA and compare compositions across guidance scales and seeds."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:50Z",
        "en": "2026-12-30T14:46:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 SANA 扩散模型从文本生成图片，调整引导强度和随机种子比较构图。",
        "en": "Generate images from text with SANA and compare compositions across guidance scales and seeds."
      },
      "source_url": "https://github.com/NVlabs/Sana/blob/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1/README.md#L197"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/Sana/commit/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1",
        "occurred_at": "2026-12-26T07:49:37Z",
        "reviewed_at": "2026-12-30T14:46:50Z",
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
        "url": "https://github.com/NVlabs/Sana/blob/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/Sana/blob/e32b52075825e1a770aa3b4fec7f2bbfa28bc0c1/README.md#L197"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/Sana"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "diffusion-image-generation",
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
      "callable_entrypoint": "SanaPipeline.from_pretrained",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/Sana",
    "stargazers_count": 10101,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/Sana",
    "repo_node_id": "R_kgDOM_AHpw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
