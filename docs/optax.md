# optax

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/optax](https://github.com/google-deepmind/optax)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2390 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

组合梯度变换和优化算法，在 JAX 训练循环更新参数。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/optax/blob/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e/README.md)了解Python接口。
- **输入与输出**　向量 → 向量

### 环境要求

示例使用 Python + JAX。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`pip install optax`](https://github.com/google-deepmind/optax/blob/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e/README.md#L38) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/optax) 在 2026-12-30T14:30:46Z 记录了 2390 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T02:48:35Z · commit](https://github.com/google-deepmind/optax/commit/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e)。

本次为文档复核，未安装或运行上游项目。

## English

Compose gradient transformations and update parameters in JAX training loops.

### Features

- [Upstream reference](https://github.com/google-deepmind/optax/blob/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e/README.md) · Python SDK
- **Inputs and outputs**　vectors → vectors

### Requirements

The example uses Python + JAX.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`pip install optax`](https://github.com/google-deepmind/optax/blob/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e/README.md#L38) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/optax) recorded 2390 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T02:48:35Z](https://github.com/google-deepmind/optax/commit/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e).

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
    "id": "optax",
    "name": "optax",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/optax",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzE4MzQ3NDI=",
    "category": "ai",
    "summary": {
      "zh-CN": "组合梯度变换和优化算法，在 JAX 训练循环更新参数。",
      "en": "Compose gradient transformations and update parameters in JAX training loops."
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
        "zh-CN": "组合梯度变换和优化算法，在 JAX 训练循环更新参数。上游示例或接入说明见 pip install optax。",
        "en": "Compose gradient transformations and update parameters in JAX training loops. See pip install optax in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/optax/blob/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e/README.md#L38"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/optax/commit/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e",
        "occurred_at": "2026-12-23T02:48:35Z",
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
        "url": "https://github.com/google-deepmind/optax/blob/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/optax/blob/ca1031f592deb4cd8ba51fe73c880c1965e1cb7e/README.md#L38"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/optax"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "compose-gradient-transformations-update-parameters-jax-training-loops",
        "model-training"
      ],
      "inputs": [
        "vector-embedding"
      ],
      "outputs": [
        "vector-embedding"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install optax"
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/optax",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzE4MzQ3NDI=",
    "stargazers_count": 2390,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/optax"
  }
}
```

</details>
