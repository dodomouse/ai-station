# VeOmni

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[ByteDance-Seed/VeOmni](https://github.com/ByteDance-Seed/VeOmni)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2363 |
| 评估时间 / Evaluated at | 2026-12-30T14:35:36Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:12Z |

## 中文

### 主要功能

用 VeOmni 对 Qwen3 做多轮监督微调，按配置分配训练任务并生成检查点。

### 环境要求

示例环境为 Python, PyTorch, VeOmni。安装与配置参见[对应版本的项目说明](https://github.com/ByteDance-Seed/VeOmni/blob/4aea3e00d0dfae436414ea6959e897d89d1c9943/README.md)。

### 使用限制

训练脚本还需模型与数据路径，样本的 messages 必须按对话顺序组织。

### 开始使用

1. 打开[上游用法](https://github.com/ByteDance-Seed/VeOmni/blob/4aea3e00d0dfae436414ea6959e897d89d1c9943/docs/examples/qwen3.md#L65)，按示例准备输入和参数。入口为 `bash train.sh tasks/train_text.py configs/text/qwen3.yaml`。
2. 先用小批量数据检查张量形状和数值，再测显存占用及吞吐量。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/ByteDance-Seed/VeOmni)于 2026-12-30T14:29:12Z 记录 2363 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/ByteDance-Seed/VeOmni/commit/4aea3e00d0dfae436414ea6959e897d89d1c9943)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Fine-tune Qwen3 on multi-turn conversations and produce checkpoints with configurable distributed training.

### Requirements

The example uses Python, PyTorch, VeOmni. See the [project guide at the reviewed revision](https://github.com/ByteDance-Seed/VeOmni/blob/4aea3e00d0dfae436414ea6959e897d89d1c9943/README.md) for setup details.

### Limitations

Supply model and dataset paths to the launcher and keep messages in conversation order.

### Getting started

1. Follow the [upstream example](https://github.com/ByteDance-Seed/VeOmni/blob/4aea3e00d0dfae436414ea6959e897d89d1c9943/docs/examples/qwen3.md#L65) to prepare the inputs and arguments for `bash train.sh tasks/train_text.py configs/text/qwen3.yaml`.
2. Check shapes and numerical values on a small batch before measuring memory use and throughput.

### Review and sources

The [GitHub API](https://api.github.com/repos/ByteDance-Seed/VeOmni) snapshot at 2026-12-30T14:29:12Z recorded 2363 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/ByteDance-Seed/VeOmni/commit/4aea3e00d0dfae436414ea6959e897d89d1c9943) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "veomni",
    "name": "VeOmni",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "ByteDance-Seed/VeOmni",
    "repo_node_id": "R_kgDOOQA4gg",
    "category": "ai",
    "summary": {
      "zh-CN": "用 VeOmni 对 Qwen3 做多轮监督微调，按配置分配训练任务并生成检查点。",
      "en": "Fine-tune Qwen3 on multi-turn conversations and produce checkpoints with configurable distributed training."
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
        "zh-CN": "用 VeOmni 对 Qwen3 做多轮监督微调，按配置分配训练任务并生成检查点。",
        "en": "Fine-tune Qwen3 on multi-turn conversations and produce checkpoints with configurable distributed training."
      },
      "source_url": "https://github.com/ByteDance-Seed/VeOmni/blob/4aea3e00d0dfae436414ea6959e897d89d1c9943/docs/examples/qwen3.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/ByteDance-Seed/VeOmni/commit/4aea3e00d0dfae436414ea6959e897d89d1c9943",
        "occurred_at": "2026-12-30T11:38:56Z",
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
        "url": "https://github.com/ByteDance-Seed/VeOmni/blob/4aea3e00d0dfae436414ea6959e897d89d1c9943/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/ByteDance-Seed/VeOmni/blob/4aea3e00d0dfae436414ea6959e897d89d1c9943/docs/examples/qwen3.md#L65"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/ByteDance-Seed/VeOmni"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "supervised-fine-tuning",
        "distributed-training"
      ],
      "inputs": [
        "json-yaml",
        "text"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "bash train.sh tasks/train_text.py configs/text/qwen3.yaml",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "ByteDance-Seed/VeOmni",
    "stargazers_count": 2363,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/ByteDance-Seed/VeOmni",
    "repo_node_id": "R_kgDOOQA4gg",
    "last_success_at": "2026-12-30T14:29:12Z"
  }
}
```

</details>
