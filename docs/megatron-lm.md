# Megatron-LM

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/Megatron-LM](https://github.com/NVIDIA/Megatron-LM)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 18931 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

用张量和流水线并行分配 Transformer 预训练任务，生成分布式检查点。

### 环境要求

示例环境为 Python, Megatron Core, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/Megatron-LM/blob/c9d54107881150a216deb1bdf54d0f3e1686aa56/README.md)。

### 使用限制

脚本依赖分词器、预处理数据和分布式启动参数，需按设备数配置并行度。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/Megatron-LM/blob/c9d54107881150a216deb1bdf54d0f3e1686aa56/pretrain_gpt.py#L369)，按示例准备输入和参数。入口为 `pretrain_gpt.py`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/Megatron-LM)于 2026-12-30T14:29:20Z 记录 18931 Star，达到 1,000 Star 的收录门槛。[2026-12-29 的提交](https://github.com/NVIDIA/Megatron-LM/commit/c9d54107881150a216deb1bdf54d0f3e1686aa56)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Partition Transformer pretraining with tensor and pipeline parallelism to produce distributed checkpoints.

### Requirements

The example uses Python, Megatron Core, CUDA. See the [project guide at the reviewed revision](https://github.com/NVIDIA/Megatron-LM/blob/c9d54107881150a216deb1bdf54d0f3e1686aa56/README.md) for setup details.

### Limitations

Supply tokenizer, preprocessed data and launcher arguments. Match parallel degrees to device count.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/Megatron-LM/blob/c9d54107881150a216deb1bdf54d0f3e1686aa56/pretrain_gpt.py#L369) to prepare the inputs and arguments for `pretrain_gpt.py`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/Megatron-LM) snapshot at 2026-12-30T14:29:20Z recorded 18931 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-29](https://github.com/NVIDIA/Megatron-LM/commit/c9d54107881150a216deb1bdf54d0f3e1686aa56) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "megatron-lm",
    "name": "Megatron-LM",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/Megatron-LM",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzY5ODIwMTQ=",
    "category": "ai",
    "summary": {
      "zh-CN": "用张量和流水线并行分配 Transformer 预训练任务，生成分布式检查点。",
      "en": "Partition Transformer pretraining with tensor and pipeline parallelism to produce distributed checkpoints."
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
        "zh-CN": "用张量和流水线并行分配 Transformer 预训练任务，生成分布式检查点。",
        "en": "Partition Transformer pretraining with tensor and pipeline parallelism to produce distributed checkpoints."
      },
      "source_url": "https://github.com/NVIDIA/Megatron-LM/blob/c9d54107881150a216deb1bdf54d0f3e1686aa56/pretrain_gpt.py#L369"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/Megatron-LM/commit/c9d54107881150a216deb1bdf54d0f3e1686aa56",
        "occurred_at": "2026-12-29T20:42:38Z",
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
        "url": "https://github.com/NVIDIA/Megatron-LM/blob/c9d54107881150a216deb1bdf54d0f3e1686aa56/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/Megatron-LM/blob/c9d54107881150a216deb1bdf54d0f3e1686aa56/pretrain_gpt.py#L369"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/Megatron-LM"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "distributed-pretraining",
        "tensor-parallelism"
      ],
      "inputs": [
        "text",
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "pretrain_gpt.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/Megatron-LM",
    "stargazers_count": 18931,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/Megatron-LM",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzY5ODIwMTQ=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
