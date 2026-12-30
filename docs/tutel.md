# Tutel

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/Tutel](https://github.com/microsoft/Tutel)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1031 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在多 GPU 训练中路由专家网络，执行稀疏混合专家层计算。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/Tutel/blob/f6610fd55b6b694ad9f033306b87cf37468f87c3/README.md)了解Python接口。
- **输入与输出**　向量 → 向量

### 环境要求

示例使用 Python + PyTorch。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`from tutel import moe as tutel_moe`](https://github.com/microsoft/Tutel/blob/f6610fd55b6b694ad9f033306b87cf37468f87c3/README.md#L454) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/Tutel) 在 2026-12-30T14:30:54Z 记录了 1031 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-06T20:08:31Z · commit](https://github.com/microsoft/Tutel/commit/f6610fd55b6b694ad9f033306b87cf37468f87c3)。

本次为文档复核，未安装或运行上游项目。

## English

Route tokens across GPUs and execute sparse mixture-of-experts layers.

### Features

- [Upstream reference](https://github.com/microsoft/Tutel/blob/f6610fd55b6b694ad9f033306b87cf37468f87c3/README.md) · Python SDK
- **Inputs and outputs**　vectors → vectors

### Requirements

The example uses Python + PyTorch.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`from tutel import moe as tutel_moe`](https://github.com/microsoft/Tutel/blob/f6610fd55b6b694ad9f033306b87cf37468f87c3/README.md#L454) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/Tutel) recorded 1031 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-06T20:08:31Z](https://github.com/microsoft/Tutel/commit/f6610fd55b6b694ad9f033306b87cf37468f87c3).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "tutel",
    "name": "Tutel",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/Tutel",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTMyMjc4MDg=",
    "category": "ai",
    "summary": {
      "zh-CN": "在多 GPU 训练中路由专家网络，执行稀疏混合专家层计算。",
      "en": "Route tokens across GPUs and execute sparse mixture-of-experts layers."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在多 GPU 训练中路由专家网络，执行稀疏混合专家层计算。上游示例或接入说明见 from tutel import moe as tutel_moe。",
        "en": "Route tokens across GPUs and execute sparse mixture-of-experts layers. See from tutel import moe as tutel_moe in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/Tutel/blob/f6610fd55b6b694ad9f033306b87cf37468f87c3/README.md#L454"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/Tutel/commit/f6610fd55b6b694ad9f033306b87cf37468f87c3",
        "occurred_at": "2026-11-06T20:08:31Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/Tutel/blob/f6610fd55b6b694ad9f033306b87cf37468f87c3/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/Tutel/blob/f6610fd55b6b694ad9f033306b87cf37468f87c3/README.md#L454"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/Tutel"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "route-tokens-across-gpus-execute-sparse-mixture-experts-layers",
        "model-training"
      ],
      "inputs": [
        "vector-embedding"
      ],
      "outputs": [
        "vector-embedding"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "constraints": [],
      "callable_entrypoint": "from tutel import moe as tutel_moe"
    }
  },
  "snapshot": {
    "full_name": "microsoft/Tutel",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTMyMjc4MDg=",
    "stargazers_count": 1031,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/Tutel"
  }
}
```

</details>
