# TransformerEngine

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/TransformerEngine](https://github.com/NVIDIA/TransformerEngine)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3645 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

将 Transformer 线性层和注意力替换为支持低精度计算的组件，训练时管理数值缩放。

### 环境要求

示例环境为 Python, PyTorch, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/TransformerEngine/blob/e50b4f7448c693ae035034ca144f4168144d2f9b/README.rst)。

### 使用限制

支持的精度取决于 GPU，MXFP8 与 NVFP4 训练需要相应的 Blackwell 支持。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/TransformerEngine/blob/e50b4f7448c693ae035034ca144f4168144d2f9b/transformer_engine/pytorch/module/linear.py#L1932)，按示例准备输入和参数。入口为 `transformer_engine.pytorch.Linear`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/TransformerEngine)于 2026-12-30T14:29:20Z 记录 3645 Star，达到 1,000 Star 的收录门槛。[2026-12-28 的提交](https://github.com/NVIDIA/TransformerEngine/commit/e50b4f7448c693ae035034ca144f4168144d2f9b)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Use low-precision Transformer layers and attention with managed scaling during training.

### Requirements

The example uses Python, PyTorch, CUDA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/TransformerEngine/blob/e50b4f7448c693ae035034ca144f4168144d2f9b/README.rst) for setup details.

### Limitations

Precision depends on the GPU. Check Blackwell support before using MXFP8 or NVFP4 training.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/TransformerEngine/blob/e50b4f7448c693ae035034ca144f4168144d2f9b/transformer_engine/pytorch/module/linear.py#L1932) to prepare the inputs and arguments for `transformer_engine.pytorch.Linear`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/TransformerEngine) snapshot at 2026-12-30T14:29:20Z recorded 3645 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-28](https://github.com/NVIDIA/TransformerEngine/commit/e50b4f7448c693ae035034ca144f4168144d2f9b) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "transformerengine",
    "name": "TransformerEngine",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/TransformerEngine",
    "repo_node_id": "R_kgDOICFbfw",
    "category": "ai",
    "summary": {
      "zh-CN": "将 Transformer 线性层和注意力替换为支持低精度计算的组件，训练时管理数值缩放。",
      "en": "Use low-precision Transformer layers and attention with managed scaling during training."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将 Transformer 线性层和注意力替换为支持低精度计算的组件，训练时管理数值缩放。",
        "en": "Use low-precision Transformer layers and attention with managed scaling during training."
      },
      "source_url": "https://github.com/NVIDIA/TransformerEngine/blob/e50b4f7448c693ae035034ca144f4168144d2f9b/transformer_engine/pytorch/module/linear.py#L1932"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/TransformerEngine/commit/e50b4f7448c693ae035034ca144f4168144d2f9b",
        "occurred_at": "2026-12-28T19:36:42Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVIDIA/TransformerEngine/blob/e50b4f7448c693ae035034ca144f4168144d2f9b/README.rst"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/TransformerEngine/blob/e50b4f7448c693ae035034ca144f4168144d2f9b/transformer_engine/pytorch/module/linear.py#L1932"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/TransformerEngine"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "low-precision-training",
        "transformer-layers"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "transformer_engine.pytorch.Linear",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/TransformerEngine",
    "stargazers_count": 3645,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/TransformerEngine",
    "repo_node_id": "R_kgDOICFbfw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
