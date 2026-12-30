# TRELLIS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/TRELLIS](https://github.com/microsoft/TRELLIS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 14762 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

从单张图片生成结构化三维表示，导出网格或高斯表示。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/TRELLIS/blob/193e0502b5cb3eb5997ec457d5340e95d09b158e/README.md)了解Python接口。
- **输入与输出**　图像 → 三维场景

### 环境要求

示例使用 Linux + Python ≥ 3.8 + NVIDIA GPU ≥ 16 GB。

### 使用限制

示例需要至少 16 GB 显存。部分子模块需用匹配的 CUDA 工具链编译。

### 开始使用

1. 参照 [`example.py`](https://github.com/microsoft/TRELLIS/blob/193e0502b5cb3eb5997ec457d5340e95d09b158e/README.md#L34) 核对所需文件和配置。
2. 使用 example.py 的单张示例图，检查生成的网格和渲染预览。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/TRELLIS) 在 2026-12-30T14:29:26Z 记录了 14762 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-27T05:00:50Z · commit](https://github.com/microsoft/TRELLIS/commit/193e0502b5cb3eb5997ec457d5340e95d09b158e)。

本次为文档复核，未安装或运行上游项目。

## English

Generate structured 3D latents from one image and export meshes or Gaussian representations.

### Features

- [Upstream reference](https://github.com/microsoft/TRELLIS/blob/193e0502b5cb3eb5997ec457d5340e95d09b158e/README.md) · Python SDK
- **Inputs and outputs**　images → 3D scenes

### Requirements

The example uses Linux + Python ≥ 3.8 + NVIDIA GPU ≥ 16 GB.

### Limitations

The example needs at least 16 GB of GPU memory. Some modules require a matching CUDA toolchain.

### Getting started

1. Open the upstream instructions at [`example.py`](https://github.com/microsoft/TRELLIS/blob/193e0502b5cb3eb5997ec457d5340e95d09b158e/README.md#L34) and check the settings for that revision.
2. Use the image in example.py and compare the mesh against the rendered preview.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/TRELLIS) recorded 14762 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-27T05:00:50Z](https://github.com/microsoft/TRELLIS/commit/193e0502b5cb3eb5997ec457d5340e95d09b158e).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "trellis",
    "name": "TRELLIS",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/TRELLIS",
    "repo_node_id": "R_kgDONXllkg",
    "category": "media",
    "summary": {
      "zh-CN": "从单张图片生成结构化三维表示，导出网格或高斯表示。",
      "en": "Generate structured 3D latents from one image and export meshes or Gaussian representations."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从单张图片生成结构化三维表示，导出网格或高斯表示。上游示例或接入说明见 example.py。",
        "en": "Generate structured 3D latents from one image and export meshes or Gaussian representations. See example.py in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/TRELLIS/blob/193e0502b5cb3eb5997ec457d5340e95d09b158e/README.md#L34"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/TRELLIS/commit/193e0502b5cb3eb5997ec457d5340e95d09b158e",
        "occurred_at": "2026-10-27T05:00:50Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 commit 的时间在复核日前三个日历月内。",
          "en": "This commit falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/TRELLIS/blob/193e0502b5cb3eb5997ec457d5340e95d09b158e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/TRELLIS/blob/193e0502b5cb3eb5997ec457d5340e95d09b158e/README.md#L34"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/TRELLIS"
      }
    ],
    "ai_profile": {
      "subdomain": "3d-graphics-spatial",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "generate-structured-3d-latents-one-image-export-meshes-or-gaussian-represen",
        "vision-model-inference"
      ],
      "inputs": [
        "image"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "constraints": [
        "requires-gpu"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/TRELLIS",
    "repo_node_id": "R_kgDONXllkg",
    "stargazers_count": 14762,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/TRELLIS"
  }
}
```

</details>
