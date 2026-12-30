# apex

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/apex](https://github.com/NVIDIA/apex)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 9018 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在 PyTorch 训练中融合 Adam 更新与归一化运算，减少独立内核调用。

### 环境要求

示例环境为 Python, PyTorch, CUDA, Apex。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/apex/blob/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991/README.md)。

### 使用限制

纯 Python 安装不包含 FusedAdam 所需的融合内核，需编译扩展。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/apex/blob/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991/README.md#L77)，按示例准备输入和参数。入口为 `apex.optimizers.FusedAdam`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/apex)于 2026-12-30T14:29:20Z 记录 9018 Star，达到 1,000 Star 的收录门槛。[2026-12-08 的提交](https://github.com/NVIDIA/apex/commit/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Use fused Adam updates and normalization in PyTorch training to reduce separate kernel launches.

### Requirements

The example uses Python, PyTorch, CUDA, Apex. See the [project guide at the reviewed revision](https://github.com/NVIDIA/apex/blob/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991/README.md) for setup details.

### Limitations

Build the extensions for FusedAdam. The Python-only installation omits the required fused kernels.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/apex/blob/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991/README.md#L77) to prepare the inputs and arguments for `apex.optimizers.FusedAdam`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/apex) snapshot at 2026-12-30T14:29:20Z recorded 9018 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-08](https://github.com/NVIDIA/apex/commit/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "apex",
    "name": "apex",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/apex",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzA3MjU4MTQ=",
    "category": "ai",
    "summary": {
      "zh-CN": "在 PyTorch 训练中融合 Adam 更新与归一化运算，减少独立内核调用。",
      "en": "Use fused Adam updates and normalization in PyTorch training to reduce separate kernel launches."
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
        "zh-CN": "在 PyTorch 训练中融合 Adam 更新与归一化运算，减少独立内核调用。",
        "en": "Use fused Adam updates and normalization in PyTorch training to reduce separate kernel launches."
      },
      "source_url": "https://github.com/NVIDIA/apex/blob/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991/README.md#L77"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/apex/commit/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991",
        "occurred_at": "2026-12-08T22:50:27Z",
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
        "url": "https://github.com/NVIDIA/apex/blob/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/apex/blob/dd26d1c2da71fe2b93242976c2e1c69b7e4dc991/README.md#L77"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/apex"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "fused-optimization",
        "mixed-precision-training"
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
      "callable_entrypoint": "apex.optimizers.FusedAdam",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/apex",
    "stargazers_count": 9018,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/apex",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMzA3MjU4MTQ=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
