# Qwen-Image-Layered

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[QwenLM/Qwen-Image-Layered](https://github.com/QwenLM/Qwen-Image-Layered)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2261 |
| 评估时间 / Evaluated at | 2026-12-30T14:43:33Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:16Z |

## 中文

### 主要功能

把单张图片拆成可独立编辑的 RGBA 图层，调整后重新合成。

### 环境要求

示例环境为 Python, Diffusers, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/QwenLM/Qwen-Image-Layered/blob/cb400a7a4add21d1e0dca234ac464615b534ffc3/README.md)。

### 使用限制

示例使用 CUDA 和 bfloat16，导出 PSD 或演示文稿需额外安装对应工具。

### 开始使用

1. 打开[上游用法](https://github.com/QwenLM/Qwen-Image-Layered/blob/cb400a7a4add21d1e0dca234ac464615b534ffc3/README.md#L47)，按示例准备输入和参数。入口为 `QwenImageLayeredPipeline.from_pretrained`。
2. 切换单个图层的可见性，检查透明边缘，再合成并与原图对照。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/QwenLM/Qwen-Image-Layered)于 2026-12-30T14:29:16Z 记录 2261 Star，达到 1,000 Star 的收录门槛。[2026-12-14 的提交](https://github.com/QwenLM/Qwen-Image-Layered/commit/cb400a7a4add21d1e0dca234ac464615b534ffc3)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Split a single image into editable RGBA layers and recombine them after changes.

### Requirements

The example uses Python, Diffusers, CUDA. See the [project guide at the reviewed revision](https://github.com/QwenLM/Qwen-Image-Layered/blob/cb400a7a4add21d1e0dca234ac464615b534ffc3/README.md) for setup details.

### Limitations

The example uses CUDA and bfloat16. PSD and presentation exports need additional packages.

### Getting started

1. Follow the [upstream example](https://github.com/QwenLM/Qwen-Image-Layered/blob/cb400a7a4add21d1e0dca234ac464615b534ffc3/README.md#L47) to prepare the inputs and arguments for `QwenImageLayeredPipeline.from_pretrained`.
2. Toggle one layer, inspect transparent edges and compare the composite with the original.

### Review and sources

The [GitHub API](https://api.github.com/repos/QwenLM/Qwen-Image-Layered) snapshot at 2026-12-30T14:29:16Z recorded 2261 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-14](https://github.com/QwenLM/Qwen-Image-Layered/commit/cb400a7a4add21d1e0dca234ac464615b534ffc3) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "qwen-image-layered",
    "name": "Qwen-Image-Layered",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "QwenLM/Qwen-Image-Layered",
    "repo_node_id": "R_kgDOQq8Tlw",
    "category": "media",
    "summary": {
      "zh-CN": "把单张图片拆成可独立编辑的 RGBA 图层，调整后重新合成。",
      "en": "Split a single image into editable RGBA layers and recombine them after changes."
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
        "zh-CN": "把单张图片拆成可独立编辑的 RGBA 图层，调整后重新合成。",
        "en": "Split a single image into editable RGBA layers and recombine them after changes."
      },
      "source_url": "https://github.com/QwenLM/Qwen-Image-Layered/blob/cb400a7a4add21d1e0dca234ac464615b534ffc3/README.md#L47"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/QwenLM/Qwen-Image-Layered/commit/cb400a7a4add21d1e0dca234ac464615b534ffc3",
        "occurred_at": "2026-12-14T07:22:35Z",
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
        "url": "https://github.com/QwenLM/Qwen-Image-Layered/blob/cb400a7a4add21d1e0dca234ac464615b534ffc3/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/QwenLM/Qwen-Image-Layered/blob/cb400a7a4add21d1e0dca234ac464615b534ffc3/README.md#L47"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/QwenLM/Qwen-Image-Layered"
      }
    ],
    "ai_profile": {
      "subdomain": "image-generation-vision",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "image-layer-decomposition",
        "rgba-editing"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "QwenImageLayeredPipeline.from_pretrained",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "QwenLM/Qwen-Image-Layered",
    "stargazers_count": 2261,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/QwenLM/Qwen-Image-Layered",
    "repo_node_id": "R_kgDOQq8Tlw",
    "last_success_at": "2026-12-30T14:29:16Z"
  }
}
```

</details>
