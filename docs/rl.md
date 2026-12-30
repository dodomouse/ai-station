# RL

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA-NeMo/RL](https://github.com/NVIDIA-NeMo/RL)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2226 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

对语言模型执行 GRPO、监督微调和偏好优化，用配置文件切换分布式训练后端。

### 环境要求

示例环境为 Python, uv, NeMo RL。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA-NeMo/RL/blob/2fbc4a467bb268a857c5ff39253564ab640642b9/README.md)。

### 使用限制

选择与模型和 GPU 数量匹配的 YAML 配置，后端会随配置变化。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA-NeMo/RL/blob/2fbc4a467bb268a857c5ff39253564ab640642b9/README.md#L206)，按示例准备输入和参数。入口为 `uv run python examples/run_grpo.py`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA-NeMo/RL)于 2026-12-30T14:29:20Z 记录 2226 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA-NeMo/RL/commit/2fbc4a467bb268a857c5ff39253564ab640642b9)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Run GRPO, supervised tuning and preference optimization with configurable distributed backends for language models.

### Requirements

The example uses Python, uv, NeMo RL. See the [project guide at the reviewed revision](https://github.com/NVIDIA-NeMo/RL/blob/2fbc4a467bb268a857c5ff39253564ab640642b9/README.md) for setup details.

### Limitations

Choose YAML settings for the model and GPU count. Those settings also determine the training backend.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA-NeMo/RL/blob/2fbc4a467bb268a857c5ff39253564ab640642b9/README.md#L206) to prepare the inputs and arguments for `uv run python examples/run_grpo.py`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA-NeMo/RL) snapshot at 2026-12-30T14:29:20Z recorded 2226 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA-NeMo/RL/commit/2fbc4a467bb268a857c5ff39253564ab640642b9) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "rl",
    "name": "RL",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA-NeMo/RL",
    "repo_node_id": "R_kgDOOJjv8g",
    "category": "ai",
    "summary": {
      "zh-CN": "对语言模型执行 GRPO、监督微调和偏好优化，用配置文件切换分布式训练后端。",
      "en": "Run GRPO, supervised tuning and preference optimization with configurable distributed backends for language models."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "对语言模型执行 GRPO、监督微调和偏好优化，用配置文件切换分布式训练后端。",
        "en": "Run GRPO, supervised tuning and preference optimization with configurable distributed backends for language models."
      },
      "source_url": "https://github.com/NVIDIA-NeMo/RL/blob/2fbc4a467bb268a857c5ff39253564ab640642b9/README.md#L206"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA-NeMo/RL/commit/2fbc4a467bb268a857c5ff39253564ab640642b9",
        "occurred_at": "2026-12-30T03:24:28Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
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
        "url": "https://github.com/NVIDIA-NeMo/RL/blob/2fbc4a467bb268a857c5ff39253564ab640642b9/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA-NeMo/RL/blob/2fbc4a467bb268a857c5ff39253564ab640642b9/README.md#L206"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA-NeMo/RL"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "reinforcement-learning",
        "grpo-training"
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
      "callable_entrypoint": "uv run python examples/run_grpo.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA-NeMo/RL",
    "stargazers_count": 2226,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA-NeMo/RL",
    "repo_node_id": "R_kgDOOJjv8g",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
