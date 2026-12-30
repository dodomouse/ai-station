# text-to-text-transfer-transformer

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/text-to-text-transfer-transformer](https://github.com/google-research/text-to-text-transfer-transformer)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6569 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

把语言任务转换为文本到文本形式，训练和评估 T5 模型。

### 主要功能

- 可从[上游文档](https://github.com/google-research/text-to-text-transfer-transformer/blob/42909aa15d1fbd16c69333aa474a00ae8ed9fde4/README.md)了解Python接口。
- **输入与输出**　文本 → 模型权重

### 环境要求

示例使用 Python + TensorFlow。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`t5.data`](https://github.com/google-research/text-to-text-transfer-transformer/blob/42909aa15d1fbd16c69333aa474a00ae8ed9fde4/README.md#L40) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/text-to-text-transfer-transformer) 在 2026-12-30T14:29:23Z 记录了 6569 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-12T19:32:16Z · commit](https://github.com/google-research/text-to-text-transfer-transformer/commit/42909aa15d1fbd16c69333aa474a00ae8ed9fde4)。

本次为文档复核，未安装或运行上游项目。

## English

Convert language tasks to text-to-text datasets and train T5 models.

### Features

- [Upstream reference](https://github.com/google-research/text-to-text-transfer-transformer/blob/42909aa15d1fbd16c69333aa474a00ae8ed9fde4/README.md) · Python SDK
- **Inputs and outputs**　text → weights

### Requirements

The example uses Python + TensorFlow.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`t5.data`](https://github.com/google-research/text-to-text-transfer-transformer/blob/42909aa15d1fbd16c69333aa474a00ae8ed9fde4/README.md#L40) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/text-to-text-transfer-transformer) recorded 6569 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-12T19:32:16Z](https://github.com/google-research/text-to-text-transfer-transformer/commit/42909aa15d1fbd16c69333aa474a00ae8ed9fde4).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "text-to-text-transfer-transformer",
    "name": "text-to-text-transfer-transformer",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-research/text-to-text-transfer-transformer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTU4OTA4ODY=",
    "category": "ai",
    "summary": {
      "zh-CN": "把语言任务转换为文本到文本形式，训练和评估 T5 模型。",
      "en": "Convert language tasks to text-to-text datasets and train T5 models."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把语言任务转换为文本到文本形式，训练和评估 T5 模型。上游示例或接入说明见 t5.data。",
        "en": "Convert language tasks to text-to-text datasets and train T5 models. See t5.data in the upstream reference."
      },
      "source_url": "https://github.com/google-research/text-to-text-transfer-transformer/blob/42909aa15d1fbd16c69333aa474a00ae8ed9fde4/README.md#L40"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-research/text-to-text-transfer-transformer/commit/42909aa15d1fbd16c69333aa474a00ae8ed9fde4",
        "occurred_at": "2026-10-12T19:32:16Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google-research/text-to-text-transfer-transformer/blob/42909aa15d1fbd16c69333aa474a00ae8ed9fde4/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/text-to-text-transfer-transformer/blob/42909aa15d1fbd16c69333aa474a00ae8ed9fde4/README.md#L40"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/text-to-text-transfer-transformer"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "convert-language-tasks-text-text-datasets-train-t5-models",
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
    "full_name": "google-research/text-to-text-transfer-transformer",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTU4OTA4ODY=",
    "stargazers_count": 6569,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-research/text-to-text-transfer-transformer"
  }
}
```

</details>
