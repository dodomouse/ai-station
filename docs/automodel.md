# Automodel

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/Automodel](https://github.com/NVIDIA-NeMo/Automodel)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1194 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

从 YAML 配置启动语言与视觉语言模型微调，按设备资源安排分布式训练。

### 环境要求

示例环境为 Python, uv, NeMo AutoModel。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/Automodel/blob/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4/README.md)。

### 使用限制

核对配置对应的依赖组和每节点进程数，视觉语言任务需要额外组件。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/Automodel/blob/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4/README.md#L282)，按示例准备输入和参数。入口为 `uv run automodel`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/Automodel)于 2026-12-30T14:29:20Z 记录 1194 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA-NeMo/Automodel/commit/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Launch language and vision-language model fine-tuning from YAML recipes and configure distributed execution.

### Requirements

The example uses Python, uv, NeMo AutoModel. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/Automodel/blob/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4/README.md) for setup details.

### Limitations

Check recipe extras and process count per node. Vision-language tasks require additional components.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/Automodel/blob/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4/README.md#L282) to prepare the inputs and arguments for `uv run automodel`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/Automodel) snapshot at 2026-12-30T14:29:20Z recorded 1194 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA-NeMo/Automodel/commit/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "automodel",
    "name": "Automodel",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/Automodel",
    "repo_node_id": "R_kgDOOuNRdw",
    "category": "ai",
    "summary": {
      "zh-CN": "从 YAML 配置启动语言与视觉语言模型微调，按设备资源安排分布式训练。",
      "en": "Launch language and vision-language model fine-tuning from YAML recipes and configure distributed execution."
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
        "zh-CN": "从 YAML 配置启动语言与视觉语言模型微调，按设备资源安排分布式训练。",
        "en": "Launch language and vision-language model fine-tuning from YAML recipes and configure distributed execution."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/Automodel/blob/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4/README.md#L282"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/Automodel/commit/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4",
        "occurred_at": "2026-12-30T11:00:03Z",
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
        "url": "https://github.com/NVIDIA-NeMo/Automodel/blob/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/Automodel/blob/81f606b9b12523c33e7aa56cebc2d3c95ca8c0c4/README.md#L282"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/Automodel"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "distributed-fine-tuning",
        "model-recipes"
      ],
      "inputs": [
        "json-yaml",
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "uv run automodel",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/Automodel",
    "stargazers_count": 1194,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/Automodel",
    "repo_node_id": "R_kgDOOuNRdw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
