# Qwen-Image-2.1

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[QwenLM/Qwen-Image-2.1](https://github.com/QwenLM/Qwen-Image-2.1)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2412 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

用 Qwen 图像模型按提示词生成图片，或结合参考图进行编辑。

### 环境要求

示例环境为 PyTorch, Diffusers, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/QwenLM/Qwen-Image-2.1/blob/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc/README.md)。

### 使用限制

按所选版本加载权重，Turbo 的采样参数与标准版不可直接混用。

### 开始使用

1. 打开[上游用法](https://github.com/QwenLM/Qwen-Image-2.1/blob/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc/README.md#L69)，按示例准备输入和参数。入口为 `QwenImage21Pipeline.from_pretrained`。
2. 先用一条短提示生成一张图，检查主体、构图和文字是否符合要求。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/QwenLM/Qwen-Image-2.1)于 2026-12-30T14:29:16Z 记录 2412 Star，达到 1,000 Star 的收录门槛。[2026-12-14 的提交](https://github.com/QwenLM/Qwen-Image-2.1/commit/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate an image from a prompt or edit a reference image using Qwen diffusion models.

### Requirements

The example uses PyTorch, Diffusers, CUDA. See the [project guide at the reviewed revision](https://github.com/QwenLM/Qwen-Image-2.1/blob/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc/README.md) for setup details.

### Limitations

Match checkpoint and sampling settings to the selected variant, especially the Turbo version.

### Getting started

1. Follow the [upstream example](https://github.com/QwenLM/Qwen-Image-2.1/blob/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc/README.md#L69) to prepare the inputs and arguments for `QwenImage21Pipeline.from_pretrained`.
2. Generate one image from a short prompt and check the subject, composition and lettering.

### Review and sources

The [GitHub API](https://api.github.com/repos/QwenLM/Qwen-Image-2.1) snapshot at 2026-12-30T14:29:16Z recorded 2412 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-14](https://github.com/QwenLM/Qwen-Image-2.1/commit/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:43:33Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "qwen-image-2-1",
    "name": "Qwen-Image-2.1",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "QwenLM/Qwen-Image-2.1",
    "repo_node_id": "R_kgDOUZ1LPg",
    "category": "media",
    "summary": {
      "zh-CN": "用 Qwen 图像模型按提示词生成图片，或结合参考图进行编辑。",
      "en": "Generate an image from a prompt or edit a reference image using Qwen diffusion models."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:43:33Z",
        "en": "2026-12-30T14:43:33Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 Qwen 图像模型按提示词生成图片，或结合参考图进行编辑。",
        "en": "Generate an image from a prompt or edit a reference image using Qwen diffusion models."
      },
      "source_url": "https://github.com/QwenLM/Qwen-Image-2.1/blob/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc/README.md#L69"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/QwenLM/Qwen-Image-2.1/commit/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc",
        "occurred_at": "2026-12-14T06:08:17Z",
        "reviewed_at": "2026-12-30T14:43:33Z",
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
        "url": "https://github.com/QwenLM/Qwen-Image-2.1/blob/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/QwenLM/Qwen-Image-2.1/blob/9bc59e9051f41c3baa1249aa7fbe4aa1af7e99dc/README.md#L69"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/QwenLM/Qwen-Image-2.1"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "image-generation",
        "image-editing"
      ],
      "inputs": [
        "natural-language-prompt",
        "image"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "QwenImage21Pipeline.from_pretrained",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "QwenLM/Qwen-Image-2.1",
    "stargazers_count": 2412,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/QwenLM/Qwen-Image-2.1",
    "repo_node_id": "R_kgDOUZ1LPg",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
