# Paddle

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[PaddlePaddle/Paddle](https://github.com/PaddlePaddle/Paddle)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 24169 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:13Z |

## 中文

### 主要功能

把数组转换为张量，用飞桨的自动微分和训练组件构建深度学习模型。

### 环境要求

示例环境为 Python, PaddlePaddle。安装与配置参见[对应版本的项目说明](https://github.com/PaddlePaddle/Paddle/blob/39e21638c344d3e28d7ee194b691722032c28043/README.md)。

### 使用限制

转换时要核对数据类型和目标设备，默认停止梯度的输入不会自动保留梯度。

### 开始使用

1. 打开[上游用法](https://github.com/PaddlePaddle/Paddle/blob/39e21638c344d3e28d7ee194b691722032c28043/python/paddle/tensor/creation.py#L1109)，按示例准备输入和参数。入口为 `paddle.to_tensor`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/PaddlePaddle/Paddle)于 2026-12-30T14:29:13Z 记录 24169 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/PaddlePaddle/Paddle/commit/39e21638c344d3e28d7ee194b691722032c28043)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Convert arrays into tensors and train deep networks with PaddlePaddle automatic differentiation.

### Requirements

The example uses Python, PaddlePaddle. See the [project guide at the reviewed revision](https://github.com/PaddlePaddle/Paddle/blob/39e21638c344d3e28d7ee194b691722032c28043/README.md) for setup details.

### Limitations

Check dtype and device on conversion. Inputs with stop_gradient enabled do not accumulate gradients.

### Getting started

1. Follow the [upstream example](https://github.com/PaddlePaddle/Paddle/blob/39e21638c344d3e28d7ee194b691722032c28043/python/paddle/tensor/creation.py#L1109) to prepare the inputs and arguments for `paddle.to_tensor`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/PaddlePaddle/Paddle) snapshot at 2026-12-30T14:29:13Z recorded 24169 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/PaddlePaddle/Paddle/commit/39e21638c344d3e28d7ee194b691722032c28043) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:35:36Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "paddle",
    "name": "Paddle",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "PaddlePaddle/Paddle",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NTcxMTUyMg==",
    "category": "ai",
    "summary": {
      "zh-CN": "把数组转换为张量，用飞桨的自动微分和训练组件构建深度学习模型。",
      "en": "Convert arrays into tensors and train deep networks with PaddlePaddle automatic differentiation."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:35:36Z",
        "en": "2026-12-30T14:35:36Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把数组转换为张量，用飞桨的自动微分和训练组件构建深度学习模型。",
        "en": "Convert arrays into tensors and train deep networks with PaddlePaddle automatic differentiation."
      },
      "source_url": "https://github.com/PaddlePaddle/Paddle/blob/39e21638c344d3e28d7ee194b691722032c28043/python/paddle/tensor/creation.py#L1109"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/PaddlePaddle/Paddle/commit/39e21638c344d3e28d7ee194b691722032c28043",
        "occurred_at": "2026-12-30T14:16:29Z",
        "reviewed_at": "2026-12-30T14:35:36Z",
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
        "url": "https://github.com/PaddlePaddle/Paddle/blob/39e21638c344d3e28d7ee194b691722032c28043/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/PaddlePaddle/Paddle/blob/39e21638c344d3e28d7ee194b691722032c28043/python/paddle/tensor/creation.py#L1109"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/PaddlePaddle/Paddle"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "tensor-computation",
        "neural-network-training"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "paddle.to_tensor",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "PaddlePaddle/Paddle",
    "stargazers_count": 24169,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/PaddlePaddle/Paddle",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NTcxMTUyMg==",
    "last_success_at": "2026-12-30T14:29:13Z"
  }
}
```

</details>
