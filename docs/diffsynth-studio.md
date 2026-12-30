# DiffSynth-Studio

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[modelscope/DiffSynth-Studio](https://github.com/modelscope/DiffSynth-Studio)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 13557 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

用扩散管线生成或编辑图片，加载超分辨率 LoRA 增强输入图的细节。

### 环境要求

示例环境为 Python, DiffSynth, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/modelscope/DiffSynth-Studio/blob/6bca5727541b64d80af11476bd028b6a172892a4/README.md)。

### 使用限制

示例同时加载基础模型和配套的 SR 权重，两者需要分别准备。

### 开始使用

1. 打开[上游用法](https://github.com/modelscope/DiffSynth-Studio/blob/6bca5727541b64d80af11476bd028b6a172892a4/examples/qwen_image_21/model_inference/Qwen-Image-2.1-SR.py#L7)，按示例准备输入和参数。入口为 `QwenImage21Pipeline.from_pretrained`。
2. 用一张内容已知的样图核对输出，保留原图、参数和结果以便比较。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/modelscope/DiffSynth-Studio)于 2026-12-30T14:29:16Z 记录 13557 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/modelscope/DiffSynth-Studio/commit/6bca5727541b64d80af11476bd028b6a172892a4)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Generate or edit images with diffusion pipelines and apply a super-resolution LoRA to restore detail.

### Requirements

The example uses Python, DiffSynth, CUDA. See the [project guide at the reviewed revision](https://github.com/modelscope/DiffSynth-Studio/blob/6bca5727541b64d80af11476bd028b6a172892a4/README.md) for setup details.

### Limitations

The example loads the base model and its matching SR weights separately.

### Getting started

1. Follow the [upstream example](https://github.com/modelscope/DiffSynth-Studio/blob/6bca5727541b64d80af11476bd028b6a172892a4/examples/qwen_image_21/model_inference/Qwen-Image-2.1-SR.py#L7) to prepare the inputs and arguments for `QwenImage21Pipeline.from_pretrained`.
2. Inspect the result on a known image. Keep the original, settings and output together for comparison.

### Review and sources

The [GitHub API](https://api.github.com/repos/modelscope/DiffSynth-Studio) snapshot at 2026-12-30T14:29:16Z recorded 13557 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/modelscope/DiffSynth-Studio/commit/6bca5727541b64d80af11476bd028b6a172892a4) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "diffsynth-studio",
    "name": "DiffSynth-Studio",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "modelscope/DiffSynth-Studio",
    "repo_node_id": "R_kgDOK3Aozg",
    "category": "media",
    "summary": {
      "zh-CN": "用扩散管线生成或编辑图片，加载超分辨率 LoRA 增强输入图的细节。",
      "en": "Generate or edit images with diffusion pipelines and apply a super-resolution LoRA to restore detail."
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
        "zh-CN": "用扩散管线生成或编辑图片，加载超分辨率 LoRA 增强输入图的细节。",
        "en": "Generate or edit images with diffusion pipelines and apply a super-resolution LoRA to restore detail."
      },
      "source_url": "https://github.com/modelscope/DiffSynth-Studio/blob/6bca5727541b64d80af11476bd028b6a172892a4/examples/qwen_image_21/model_inference/Qwen-Image-2.1-SR.py#L7"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/modelscope/DiffSynth-Studio/commit/6bca5727541b64d80af11476bd028b6a172892a4",
        "occurred_at": "2026-12-29T10:09:39Z",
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
        "url": "https://github.com/modelscope/DiffSynth-Studio/blob/6bca5727541b64d80af11476bd028b6a172892a4/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/modelscope/DiffSynth-Studio/blob/6bca5727541b64d80af11476bd028b6a172892a4/examples/qwen_image_21/model_inference/Qwen-Image-2.1-SR.py#L7"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/modelscope/DiffSynth-Studio"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "diffusion-inference",
        "image-super-resolution"
      ],
      "inputs": [
        "image",
        "natural-language-prompt"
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
    "full_name": "modelscope/DiffSynth-Studio",
    "stargazers_count": 13557,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/modelscope/DiffSynth-Studio",
    "repo_node_id": "R_kgDOK3Aozg",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
