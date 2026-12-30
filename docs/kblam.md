# KBLaM

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/KBLaM](https://github.com/microsoft/KBLaM)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1454 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

训练知识库编码组件，将外部知识作为向量接入语言模型。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/KBLaM/blob/69683ad096e022b58854fd88c0c58968c7d8c470/README.md)了解Python接口。
- **输入与输出**　文本 → 模型权重

### 环境要求

示例使用 Python + KBLaM。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`python train.py`](https://github.com/microsoft/KBLaM/blob/69683ad096e022b58854fd88c0c58968c7d8c470/README.md#L58) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/KBLaM) 在 2026-12-30T14:30:54Z 记录了 1454 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-10T03:27:50Z · PR](https://github.com/microsoft/KBLaM/pull/103)。

本次为文档复核，未安装或运行上游项目。

## English

Train knowledge encoders and supply external facts as vectors to language models.

### Features

- [Upstream reference](https://github.com/microsoft/KBLaM/blob/69683ad096e022b58854fd88c0c58968c7d8c470/README.md) · Python SDK
- **Inputs and outputs**　text → weights

### Requirements

The example uses Python + KBLaM.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`python train.py`](https://github.com/microsoft/KBLaM/blob/69683ad096e022b58854fd88c0c58968c7d8c470/README.md#L58) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/KBLaM) recorded 1454 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [PR dated 2026-10-10T03:27:50Z](https://github.com/microsoft/KBLaM/pull/103).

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
    "id": "kblam",
    "name": "KBLaM",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/KBLaM",
    "repo_node_id": "R_kgDOMd6rZA",
    "category": "ai",
    "summary": {
      "zh-CN": "训练知识库编码组件，将外部知识作为向量接入语言模型。",
      "en": "Train knowledge encoders and supply external facts as vectors to language models."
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
        "zh-CN": "训练知识库编码组件，将外部知识作为向量接入语言模型。上游示例或接入说明见 python train.py。",
        "en": "Train knowledge encoders and supply external facts as vectors to language models. See python train.py in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/KBLaM/blob/69683ad096e022b58854fd88c0c58968c7d8c470/README.md#L58"
    },
    "activity_evidence": [
      {
        "type": "pr",
        "url": "https://github.com/microsoft/KBLaM/pull/103",
        "occurred_at": "2026-10-10T03:27:50Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 PR 的时间在复核日前三个日历月内。",
          "en": "This PR falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/KBLaM/blob/69683ad096e022b58854fd88c0c58968c7d8c470/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/KBLaM/blob/69683ad096e022b58854fd88c0c58968c7d8c470/README.md#L58"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/KBLaM"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "train-knowledge-encoders-supply-external-facts-vectors-language-models",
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
    "full_name": "microsoft/KBLaM",
    "repo_node_id": "R_kgDOMd6rZA",
    "stargazers_count": 1454,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/KBLaM"
  }
}
```

</details>
