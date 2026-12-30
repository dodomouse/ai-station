# Model-Optimizer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/Model-Optimizer](https://github.com/NVIDIA/Model-Optimizer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5892 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

对模型执行训练后量化和校准，为部署导出低精度检查点。

### 环境要求

示例环境为 Python, PyTorch, nvidia-modelopt。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/Model-Optimizer/blob/cd1fc2345e95d31f6779c394303eb4b681883bee/README.md)。

### 使用限制

量化格式要与目标运行时匹配，校准数据的分布会影响精度。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/Model-Optimizer/blob/cd1fc2345e95d31f6779c394303eb4b681883bee/modelopt/torch/quantization/model_quant.py#L671)，按示例准备输入和参数。入口为 `modelopt.torch.quantization.quantize`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/Model-Optimizer)于 2026-12-30T14:29:20Z 记录 5892 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/Model-Optimizer/commit/cd1fc2345e95d31f6779c394303eb4b681883bee)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Quantize and calibrate pretrained models and export low-precision checkpoints for deployment.

### Requirements

The example uses Python, PyTorch, nvidia-modelopt. See the [project guide at the reviewed revision](https://github.com/NVIDIA/Model-Optimizer/blob/cd1fc2345e95d31f6779c394303eb4b681883bee/README.md) for setup details.

### Limitations

Choose a format supported by the target runtime. Calibration data distribution affects accuracy.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/Model-Optimizer/blob/cd1fc2345e95d31f6779c394303eb4b681883bee/modelopt/torch/quantization/model_quant.py#L671) to prepare the inputs and arguments for `modelopt.torch.quantization.quantize`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/Model-Optimizer) snapshot at 2026-12-30T14:29:20Z recorded 5892 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/Model-Optimizer/commit/cd1fc2345e95d31f6779c394303eb4b681883bee) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "model-optimizer",
    "name": "Model-Optimizer",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/Model-Optimizer",
    "repo_node_id": "R_kgDOLyRtKQ",
    "category": "ai",
    "summary": {
      "zh-CN": "对模型执行训练后量化和校准，为部署导出低精度检查点。",
      "en": "Quantize and calibrate pretrained models and export low-precision checkpoints for deployment."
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
        "zh-CN": "对模型执行训练后量化和校准，为部署导出低精度检查点。",
        "en": "Quantize and calibrate pretrained models and export low-precision checkpoints for deployment."
      },
      "source_url": "https://github.com/NVIDIA/Model-Optimizer/blob/cd1fc2345e95d31f6779c394303eb4b681883bee/modelopt/torch/quantization/model_quant.py#L671"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/Model-Optimizer/commit/cd1fc2345e95d31f6779c394303eb4b681883bee",
        "occurred_at": "2026-12-30T09:35:42Z",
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
        "url": "https://github.com/NVIDIA/Model-Optimizer/blob/cd1fc2345e95d31f6779c394303eb4b681883bee/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/Model-Optimizer/blob/cd1fc2345e95d31f6779c394303eb4b681883bee/modelopt/torch/quantization/model_quant.py#L671"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/Model-Optimizer"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "post-training-quantization",
        "model-compression"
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
      "callable_entrypoint": "modelopt.torch.quantization.quantize",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/Model-Optimizer",
    "stargazers_count": 5892,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/Model-Optimizer",
    "repo_node_id": "R_kgDOLyRtKQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
