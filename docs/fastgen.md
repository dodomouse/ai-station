# FastGen

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/FastGen](https://github.com/NVlabs/FastGen)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1180 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

训练蒸馏后的扩散模型，用更少采样步骤生成图片并评估质量。

### 环境要求

示例环境为 Python, PyTorch, FastGen。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/FastGen/blob/21ac80c78c6cf9b84025ce1443f4c71544a6aaff/README.md)。

### 使用限制

示例需要 CIFAR-10 和预训练 EDM 权重，显存不足时要减小批量。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/FastGen/blob/21ac80c78c6cf9b84025ce1443f4c71544a6aaff/README.md#L89)，按示例准备输入和参数。入口为 `python train.py --config=fastgen/configs/experiments/EDM/config_dmd2_fast.py`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/FastGen)于 2026-12-30T14:29:20Z 记录 1180 Star，达到 1,000 Star 的收录门槛。[2026-12-10 的提交](https://github.com/NVlabs/FastGen/commit/21ac80c78c6cf9b84025ce1443f4c71544a6aaff)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Distill diffusion models and evaluate image quality with fewer sampling steps.

### Requirements

The example uses Python, PyTorch, FastGen. See the [project guide at the reviewed revision](https://github.com/NVlabs/FastGen/blob/21ac80c78c6cf9b84025ce1443f4c71544a6aaff/README.md) for setup details.

### Limitations

Prepare CIFAR-10 and pretrained EDM weights. Reduce the batch size if GPU memory is limited.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/FastGen/blob/21ac80c78c6cf9b84025ce1443f4c71544a6aaff/README.md#L89) to prepare the inputs and arguments for `python train.py --config=fastgen/configs/experiments/EDM/config_dmd2_fast.py`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/FastGen) snapshot at 2026-12-30T14:29:20Z recorded 1180 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-10](https://github.com/NVlabs/FastGen/commit/21ac80c78c6cf9b84025ce1443f4c71544a6aaff) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "fastgen",
    "name": "FastGen",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/FastGen",
    "repo_node_id": "R_kgDOQ6j9pA",
    "category": "ai",
    "summary": {
      "zh-CN": "训练蒸馏后的扩散模型，用更少采样步骤生成图片并评估质量。",
      "en": "Distill diffusion models and evaluate image quality with fewer sampling steps."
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
        "zh-CN": "训练蒸馏后的扩散模型，用更少采样步骤生成图片并评估质量。",
        "en": "Distill diffusion models and evaluate image quality with fewer sampling steps."
      },
      "source_url": "https://github.com/NVlabs/FastGen/blob/21ac80c78c6cf9b84025ce1443f4c71544a6aaff/README.md#L89"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/FastGen/commit/21ac80c78c6cf9b84025ce1443f4c71544a6aaff",
        "occurred_at": "2026-12-10T09:37:05Z",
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
        "url": "https://github.com/NVlabs/FastGen/blob/21ac80c78c6cf9b84025ce1443f4c71544a6aaff/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/FastGen/blob/21ac80c78c6cf9b84025ce1443f4c71544a6aaff/README.md#L89"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/FastGen"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "diffusion-distillation",
        "fast-sampling"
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
      "callable_entrypoint": "python train.py --config=fastgen/configs/experiments/EDM/config_dmd2_fast.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/FastGen",
    "stargazers_count": 1180,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/FastGen",
    "repo_node_id": "R_kgDOQ6j9pA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
