# tf-quant-finance

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/tf-quant-finance](https://github.com/google/tf-quant-finance)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 5725 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

用张量计算模拟金融过程，批量计算衍生品定价结果。

### 主要功能

- 可从[上游文档](https://github.com/google/tf-quant-finance/blob/13ac4a55ba20e0cb17e0b669818e9f04779ceb16/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + TensorFlow。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`tf_quant_finance/examples/`](https://github.com/google/tf-quant-finance/blob/13ac4a55ba20e0cb17e0b669818e9f04779ceb16/README.md#L75) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/tf-quant-finance) 在 2026-12-30T14:29:23Z 记录了 5725 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T10:08:21Z · commit](https://github.com/google/tf-quant-finance/commit/13ac4a55ba20e0cb17e0b669818e9f04779ceb16)。

本次为文档复核，未安装或运行上游项目。

## English

Simulate financial processes with tensors and batch derivative pricing calculations.

### Features

- [Upstream reference](https://github.com/google/tf-quant-finance/blob/13ac4a55ba20e0cb17e0b669818e9f04779ceb16/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + TensorFlow.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`tf_quant_finance/examples/`](https://github.com/google/tf-quant-finance/blob/13ac4a55ba20e0cb17e0b669818e9f04779ceb16/README.md#L75) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/tf-quant-finance) recorded 5725 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T10:08:21Z](https://github.com/google/tf-quant-finance/commit/13ac4a55ba20e0cb17e0b669818e9f04779ceb16).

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
    "id": "tf-quant-finance",
    "name": "tf-quant-finance",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/tf-quant-finance",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTg2NjkyNTI=",
    "category": "data",
    "summary": {
      "zh-CN": "用张量计算模拟金融过程，批量计算衍生品定价结果。",
      "en": "Simulate financial processes with tensors and batch derivative pricing calculations."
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
        "zh-CN": "用张量计算模拟金融过程，批量计算衍生品定价结果。上游示例或接入说明见 tf_quant_finance/examples/。",
        "en": "Simulate financial processes with tensors and batch derivative pricing calculations. See tf_quant_finance/examples/ in the upstream reference."
      },
      "source_url": "https://github.com/google/tf-quant-finance/blob/13ac4a55ba20e0cb17e0b669818e9f04779ceb16/README.md#L75"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/tf-quant-finance/commit/13ac4a55ba20e0cb17e0b669818e9f04779ceb16",
        "occurred_at": "2026-12-21T10:08:21Z",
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
        "url": "https://github.com/google/tf-quant-finance/blob/13ac4a55ba20e0cb17e0b669818e9f04779ceb16/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/tf-quant-finance/blob/13ac4a55ba20e0cb17e0b669818e9f04779ceb16/README.md#L75"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/tf-quant-finance"
      }
    ],
    "ai_profile": {
      "subdomain": "finance-quant-research",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "simulate-financial-processes-tensors-batch-derivative-pricing-calculations",
        "predictive-modeling"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/tf-quant-finance",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTg2NjkyNTI=",
    "stargazers_count": 5725,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/tf-quant-finance"
  }
}
```

</details>
