# MedicalNet

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent/MedicalNet](https://github.com/Tencent/MedicalNet)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2294 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

利用预训练三维 ResNet 做体数据迁移学习，训练分割模型并生成检查点。

### 环境要求

示例环境为 Python 3.7.0, PyTorch, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/Tencent/MedicalNet/blob/20f76aaab5cac8056eaf50b79ed97c09dbfbd3bd/README.md)。

### 使用限制

MRBrainS18 示例需要独立准备数据列表和匹配深度的预训练权重，仅用于研究。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent/MedicalNet/blob/20f76aaab5cac8056eaf50b79ed97c09dbfbd3bd/README.md#L149)，按示例准备输入和参数。入口为 `python train.py --gpu_id 0`。
2. 在留出的样本上检查分割掩码和体数据的空间对齐情况。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent/MedicalNet)于 2026-12-30T14:29:14Z 记录 2294 Star，达到 1,000 Star 的收录门槛。[2026-12-24 的PR](https://github.com/Tencent/MedicalNet/pull/104)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Transfer pretrained 3D ResNet features to volumetric segmentation tasks and save trained checkpoints.

### Requirements

The example uses Python 3.7.0, PyTorch, CUDA. See the [project guide at the reviewed revision](https://github.com/Tencent/MedicalNet/blob/20f76aaab5cac8056eaf50b79ed97c09dbfbd3bd/README.md) for setup details.

### Limitations

The MRBrainS18 example needs data lists and weights matching the network depth. Use for research only.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent/MedicalNet/blob/20f76aaab5cac8056eaf50b79ed97c09dbfbd3bd/README.md#L149) to prepare the inputs and arguments for `python train.py --gpu_id 0`.
2. Check alignment between predicted masks and held-out volumes.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent/MedicalNet) snapshot at 2026-12-30T14:29:14Z recorded 2294 Stars, meeting the 1,000-Star threshold. The [PR dated 2026-12-24](https://github.com/Tencent/MedicalNet/pull/104) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "medicalnet",
    "name": "MedicalNet",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent/MedicalNet",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTczNjI1MzM=",
    "category": "ai",
    "summary": {
      "zh-CN": "利用预训练三维 ResNet 做体数据迁移学习，训练分割模型并生成检查点。",
      "en": "Transfer pretrained 3D ResNet features to volumetric segmentation tasks and save trained checkpoints."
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
        "zh-CN": "利用预训练三维 ResNet 做体数据迁移学习，训练分割模型并生成检查点。",
        "en": "Transfer pretrained 3D ResNet features to volumetric segmentation tasks and save trained checkpoints."
      },
      "source_url": "https://github.com/Tencent/MedicalNet/blob/20f76aaab5cac8056eaf50b79ed97c09dbfbd3bd/README.md#L149"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/Tencent/MedicalNet/pull/104",
        "occurred_at": "2026-12-24T07:49:53Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的PR。",
          "en": "This PR falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/Tencent/MedicalNet/blob/20f76aaab5cac8056eaf50b79ed97c09dbfbd3bd/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent/MedicalNet/blob/20f76aaab5cac8056eaf50b79ed97c09dbfbd3bd/README.md#L149"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent/MedicalNet"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "volumetric-image-segmentation",
        "transfer-learning"
      ],
      "inputs": [
        "image",
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python train.py --gpu_id 0",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent/MedicalNet",
    "stargazers_count": 2294,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent/MedicalNet",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTczNjI1MzM=",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
