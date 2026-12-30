# SynapseML

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/SynapseML](https://github.com/microsoft/SynapseML)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 5267 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在 Spark 数据上分布式训练 LightGBM，生成回归预测模型。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/SynapseML/blob/81f0ebc41f66011c452509eebd9065d49acac055/README.md)了解Python接口。
- **输入与输出**　表格数据 → 模型权重

### 环境要求

示例使用 Apache Spark + Python + SynapseML。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`from synapse.ml.lightgbm import LightGBMRegressor`](https://github.com/microsoft/SynapseML/blob/81f0ebc41f66011c452509eebd9065d49acac055/README.md#L26) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/SynapseML) 在 2026-12-30T14:29:26Z 记录了 5267 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T12:34:32Z · commit](https://github.com/microsoft/SynapseML/commit/81f0ebc41f66011c452509eebd9065d49acac055)。

本次为文档复核，未安装或运行上游项目。

## English

Train distributed LightGBM models on Spark data and predict regression targets.

### Features

- [Upstream reference](https://github.com/microsoft/SynapseML/blob/81f0ebc41f66011c452509eebd9065d49acac055/README.md) · Python SDK
- **Inputs and outputs**　tables → weights

### Requirements

The example uses Apache Spark + Python + SynapseML.

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`from synapse.ml.lightgbm import LightGBMRegressor`](https://github.com/microsoft/SynapseML/blob/81f0ebc41f66011c452509eebd9065d49acac055/README.md#L26) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/SynapseML) recorded 5267 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T12:34:32Z](https://github.com/microsoft/SynapseML/commit/81f0ebc41f66011c452509eebd9065d49acac055).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "synapseml",
    "name": "SynapseML",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/SynapseML",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5MzM4MTg3NQ==",
    "category": "ai",
    "summary": {
      "zh-CN": "在 Spark 数据上分布式训练 LightGBM，生成回归预测模型。",
      "en": "Train distributed LightGBM models on Spark data and predict regression targets."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Spark 数据上分布式训练 LightGBM，生成回归预测模型。上游示例或接入说明见 from synapse.ml.lightgbm import LightGBMRegressor。",
        "en": "Train distributed LightGBM models on Spark data and predict regression targets. See from synapse.ml.lightgbm import LightGBMRegressor in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/SynapseML/blob/81f0ebc41f66011c452509eebd9065d49acac055/README.md#L26"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/SynapseML/commit/81f0ebc41f66011c452509eebd9065d49acac055",
        "occurred_at": "2026-12-22T12:34:32Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/SynapseML/blob/81f0ebc41f66011c452509eebd9065d49acac055/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/SynapseML/blob/81f0ebc41f66011c452509eebd9065d49acac055/README.md#L26"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/SynapseML"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "train-distributed-lightgbm-models-spark-data-predict-regression-targets",
        "model-training"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "model-weights"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "from synapse.ml.lightgbm import LightGBMRegressor"
    }
  },
  "snapshot": {
    "full_name": "microsoft/SynapseML",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5MzM4MTg3NQ==",
    "stargazers_count": 5267,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/SynapseML"
  }
}
```

</details>
