# UniRL

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[Tencent-Hunyuan/UniRL](https://github.com/Tencent-Hunyuan/UniRL)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1081 |
| 评估时间 / Evaluated at | 2026-12-30T14:38:06Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:14Z |

## 中文

### 主要功能

为多模态生成模型配置奖励与采样策略，用强化学习更新扩散模型权重。

### 环境要求

示例环境为 Python, UniRL, SD3。安装与配置参见[对应版本的项目说明](https://github.com/Tencent-Hunyuan/UniRL/blob/71ade96c087c18dcdda5fc061b401aca7424483d/README.md)。

### 使用限制

训练模块要与任务配置配套，单节点示例不涵盖多节点资源配置。

### 开始使用

1. 打开[上游用法](https://github.com/Tencent-Hunyuan/UniRL/blob/71ade96c087c18dcdda5fc061b401aca7424483d/README.md#L158)，按示例准备输入和参数。入口为 `python -m unirl.train_diffusion`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/Tencent-Hunyuan/UniRL)于 2026-12-30T14:29:14Z 记录 1081 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/Tencent-Hunyuan/UniRL/commit/71ade96c087c18dcdda5fc061b401aca7424483d)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Configure rewards and sampling for multimodal generation and update diffusion weights with reinforcement learning.

### Requirements

The example uses Python, UniRL, SD3. See the [project guide at the reviewed revision](https://github.com/Tencent-Hunyuan/UniRL/blob/71ade96c087c18dcdda5fc061b401aca7424483d/README.md) for setup details.

### Limitations

Match the training module to its task configuration. Single-node examples omit multi-node resource setup.

### Getting started

1. Follow the [upstream example](https://github.com/Tencent-Hunyuan/UniRL/blob/71ade96c087c18dcdda5fc061b401aca7424483d/README.md#L158) to prepare the inputs and arguments for `python -m unirl.train_diffusion`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/Tencent-Hunyuan/UniRL) snapshot at 2026-12-30T14:29:14Z recorded 1081 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/Tencent-Hunyuan/UniRL/commit/71ade96c087c18dcdda5fc061b401aca7424483d) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:38:06Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "unirl",
    "name": "UniRL",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "Tencent-Hunyuan/UniRL",
    "repo_node_id": "R_kgDOS0ZIrQ",
    "category": "ai",
    "summary": {
      "zh-CN": "为多模态生成模型配置奖励与采样策略，用强化学习更新扩散模型权重。",
      "en": "Configure rewards and sampling for multimodal generation and update diffusion weights with reinforcement learning."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:38:06Z",
        "en": "2026-12-30T14:38:06Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "为多模态生成模型配置奖励与采样策略，用强化学习更新扩散模型权重。",
        "en": "Configure rewards and sampling for multimodal generation and update diffusion weights with reinforcement learning."
      },
      "source_url": "https://github.com/Tencent-Hunyuan/UniRL/blob/71ade96c087c18dcdda5fc061b401aca7424483d/README.md#L158"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/Tencent-Hunyuan/UniRL/commit/71ade96c087c18dcdda5fc061b401aca7424483d",
        "occurred_at": "2026-12-30T09:55:40Z",
        "reviewed_at": "2026-12-30T14:38:06Z",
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
        "url": "https://github.com/Tencent-Hunyuan/UniRL/blob/71ade96c087c18dcdda5fc061b401aca7424483d/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/Tencent-Hunyuan/UniRL/blob/71ade96c087c18dcdda5fc061b401aca7424483d/README.md#L158"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/Tencent-Hunyuan/UniRL"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "multimodal-reinforcement-learning",
        "diffusion-post-training"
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
      "callable_entrypoint": "python -m unirl.train_diffusion",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "Tencent-Hunyuan/UniRL",
    "stargazers_count": 1081,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/Tencent-Hunyuan/UniRL",
    "repo_node_id": "R_kgDOS0ZIrQ",
    "last_success_at": "2026-12-30T14:29:14Z"
  }
}
```

</details>
