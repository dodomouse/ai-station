# tunix

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/tunix](https://github.com/google/tunix)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2566 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

对语言模型执行后训练，使用策略蒸馏改进模型行为。

### 主要功能

- 可从[上游文档](https://github.com/google/tunix/blob/cc2a5053f733f58faa0dd26435793be472b60dab/README.md)了解Python接口。
- **输入与输出**　文本 → 模型权重

### 环境要求

示例使用 Python + JAX + Tunix。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`tunix/examples/rl/opd`](https://github.com/google/tunix/blob/cc2a5053f733f58faa0dd26435793be472b60dab/README.md#L68) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/tunix) 在 2026-12-30T14:30:46Z 记录了 2566 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T03:59:21Z · commit](https://github.com/google/tunix/commit/cc2a5053f733f58faa0dd26435793be472b60dab)。

本次为文档复核，未安装或运行上游项目。

## English

Post-train language models through on-policy distillation.

### Features

- [Upstream reference](https://github.com/google/tunix/blob/cc2a5053f733f58faa0dd26435793be472b60dab/README.md) · Python SDK
- **Inputs and outputs**　text → weights

### Requirements

The example uses Python + JAX + Tunix.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`tunix/examples/rl/opd`](https://github.com/google/tunix/blob/cc2a5053f733f58faa0dd26435793be472b60dab/README.md#L68) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/tunix) recorded 2566 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T03:59:21Z](https://github.com/google/tunix/commit/cc2a5053f733f58faa0dd26435793be472b60dab).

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
    "id": "tunix",
    "name": "tunix",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/tunix",
    "repo_node_id": "R_kgDOOTDVNw",
    "category": "ai",
    "summary": {
      "zh-CN": "对语言模型执行后训练，使用策略蒸馏改进模型行为。",
      "en": "Post-train language models through on-policy distillation."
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
        "zh-CN": "对语言模型执行后训练，使用策略蒸馏改进模型行为。上游示例或接入说明见 tunix/examples/rl/opd。",
        "en": "Post-train language models through on-policy distillation. See tunix/examples/rl/opd in the upstream reference."
      },
      "source_url": "https://github.com/google/tunix/blob/cc2a5053f733f58faa0dd26435793be472b60dab/README.md#L68"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/tunix/commit/cc2a5053f733f58faa0dd26435793be472b60dab",
        "occurred_at": "2026-12-30T03:59:21Z",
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
        "url": "https://github.com/google/tunix/blob/cc2a5053f733f58faa0dd26435793be472b60dab/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/tunix/blob/cc2a5053f733f58faa0dd26435793be472b60dab/README.md#L68"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/tunix"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "post-train-language-models-through-policy-distillation",
        "model-training"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/tunix",
    "repo_node_id": "R_kgDOOTDVNw",
    "stargazers_count": 2566,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/tunix"
  }
}
```

</details>
