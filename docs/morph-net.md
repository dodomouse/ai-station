# morph-net

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/morph-net](https://github.com/google-research/morph-net)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1043 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

根据算力预算正则化神经网络，调整层宽以降低计算成本。

### 主要功能

- 可从[上游文档](https://github.com/google-research/morph-net/blob/22199c808b55d49e6104360dbfa6e2c77c770f3e/README.md)了解Python接口。
- **输入与输出**　模型权重 → 模型权重

### 环境要求

示例使用 Python + TensorFlow。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`from morph_net.network_regularizers import flop_regularizer`](https://github.com/google-research/morph-net/blob/22199c808b55d49e6104360dbfa6e2c77c770f3e/README.md#L167) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/morph-net) 在 2026-12-30T14:30:46Z 记录了 1043 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T05:05:28Z · commit](https://github.com/google-research/morph-net/commit/22199c808b55d49e6104360dbfa6e2c77c770f3e)。

本次为文档复核，未安装或运行上游项目。

## English

Regularize networks against compute budgets and adjust layer widths.

### Features

- [Upstream reference](https://github.com/google-research/morph-net/blob/22199c808b55d49e6104360dbfa6e2c77c770f3e/README.md) · Python SDK
- **Inputs and outputs**　weights → weights

### Requirements

The example uses Python + TensorFlow.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`from morph_net.network_regularizers import flop_regularizer`](https://github.com/google-research/morph-net/blob/22199c808b55d49e6104360dbfa6e2c77c770f3e/README.md#L167) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/morph-net) recorded 1043 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T05:05:28Z](https://github.com/google-research/morph-net/commit/22199c808b55d49e6104360dbfa6e2c77c770f3e).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "morph-net",
    "name": "morph-net",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-research/morph-net",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzUyOTE2MjU=",
    "category": "ai",
    "summary": {
      "zh-CN": "根据算力预算正则化神经网络，调整层宽以降低计算成本。",
      "en": "Regularize networks against compute budgets and adjust layer widths."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "根据算力预算正则化神经网络，调整层宽以降低计算成本。上游示例或接入说明见 from morph_net.network_regularizers import flop_regularizer。",
        "en": "Regularize networks against compute budgets and adjust layer widths. See from morph_net.network_regularizers import flop_regularizer in the upstream reference."
      },
      "source_url": "https://github.com/google-research/morph-net/blob/22199c808b55d49e6104360dbfa6e2c77c770f3e/README.md#L167"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-research/morph-net/commit/22199c808b55d49e6104360dbfa6e2c77c770f3e",
        "occurred_at": "2026-12-10T05:05:28Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google-research/morph-net/blob/22199c808b55d49e6104360dbfa6e2c77c770f3e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/morph-net/blob/22199c808b55d49e6104360dbfa6e2c77c770f3e/README.md#L167"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/morph-net"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "regularize-networks-against-compute-budgets-adjust-layer-widths",
        "model-training"
      ],
      "inputs": [
        "model-weights"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "from morph_net.network_regularizers import flop_regularizer"
    }
  },
  "snapshot": {
    "full_name": "google-research/morph-net",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzUyOTE2MjU=",
    "stargazers_count": 1043,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-research/morph-net"
  }
}
```

</details>
