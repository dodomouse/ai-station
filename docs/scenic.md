# scenic

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/scenic](https://github.com/google-research/scenic)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3857 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

配置计算机视觉基线，在 JAX 中训练和比较图像模型。

### 主要功能

- 可从[上游文档](https://github.com/google-research/scenic/blob/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03/README.md)了解Python接口。
- **输入与输出**　图像 → 模型权重

### 环境要求

示例使用 Python + JAX。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`projects/baselines/README.md`](https://github.com/google-research/scenic/blob/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03/README.md#L114) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/scenic) 在 2026-12-30T14:29:23Z 记录了 3857 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-23T07:42:45Z · commit](https://github.com/google-research/scenic/commit/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03)。

本次为文档复核，未安装或运行上游项目。

## English

Configure vision baselines and compare image models trained with JAX.

### Features

- [Upstream reference](https://github.com/google-research/scenic/blob/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03/README.md) · Python SDK
- **Inputs and outputs**　images → weights

### Requirements

The example uses Python + JAX.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`projects/baselines/README.md`](https://github.com/google-research/scenic/blob/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03/README.md#L114) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/scenic) recorded 3857 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-23T07:42:45Z](https://github.com/google-research/scenic/commit/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03).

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
    "id": "scenic",
    "name": "scenic",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-research/scenic",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODUyNzU1MDc=",
    "category": "ai",
    "summary": {
      "zh-CN": "配置计算机视觉基线，在 JAX 中训练和比较图像模型。",
      "en": "Configure vision baselines and compare image models trained with JAX."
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
        "zh-CN": "配置计算机视觉基线，在 JAX 中训练和比较图像模型。上游示例或接入说明见 projects/baselines/README.md。",
        "en": "Configure vision baselines and compare image models trained with JAX. See projects/baselines/README.md in the upstream reference."
      },
      "source_url": "https://github.com/google-research/scenic/blob/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03/README.md#L114"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-research/scenic/commit/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03",
        "occurred_at": "2026-12-23T07:42:45Z",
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
        "url": "https://github.com/google-research/scenic/blob/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/scenic/blob/d8dfe8fd0e19a3c9c0b81aa0a4952d665dd69b03/README.md#L114"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/scenic"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "configure-vision-baselines-compare-image-models-trained-jax",
        "model-training"
      ],
      "inputs": [
        "image"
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
    "full_name": "google-research/scenic",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzODUyNzU1MDc=",
    "stargazers_count": 3857,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-research/scenic"
  }
}
```

</details>
