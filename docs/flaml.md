# FLAML

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/FLAML](https://github.com/microsoft/FLAML)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4446 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

在时间预算内搜索学习器和超参数，训练分类或回归模型。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/FLAML/blob/91a79fa3a4243fabb9e7fbe84796298b5c677887/README.md)了解Python接口。
- **输入与输出**　表格数据 → 模型权重

### 环境要求

示例使用 Python + flaml[automl]。

### 使用限制

训练规模受可用内存和设备限制。数据划分与预处理须和评测设置一致。

### 开始使用

1. 参照 [`pip install "flaml[automl]"`](https://github.com/microsoft/FLAML/blob/91a79fa3a4243fabb9e7fbe84796298b5c677887/README.md#L52) 核对所需文件和配置。
2. 先用小批次检查输入形状和损失，再保存训练配置与结果。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/FLAML) 在 2026-12-30T14:29:26Z 记录了 4446 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T04:43:29Z · commit](https://github.com/microsoft/FLAML/commit/91a79fa3a4243fabb9e7fbe84796298b5c677887)。

本次为文档复核，未安装或运行上游项目。

## English

Search learners and hyperparameters under a time budget and fit predictive models.

### Features

- [Upstream reference](https://github.com/microsoft/FLAML/blob/91a79fa3a4243fabb9e7fbe84796298b5c677887/README.md) · Python SDK
- **Inputs and outputs**　tables → weights

### Requirements

The example uses Python + flaml[automl].

### Limitations

Memory and hardware bound the training scale. Match data splits and preprocessing to the evaluation setup.

### Getting started

1. Open the upstream instructions at [`pip install "flaml[automl]"`](https://github.com/microsoft/FLAML/blob/91a79fa3a4243fabb9e7fbe84796298b5c677887/README.md#L52) and check the settings for that revision.
2. Check input shapes and loss on a small batch and save the settings with the results.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/FLAML) recorded 4446 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T04:43:29Z](https://github.com/microsoft/FLAML/commit/91a79fa3a4243fabb9e7fbe84796298b5c677887).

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
    "id": "flaml",
    "name": "FLAML",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/FLAML",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODkxMDcyOTM=",
    "category": "ai",
    "summary": {
      "zh-CN": "在时间预算内搜索学习器和超参数，训练分类或回归模型。",
      "en": "Search learners and hyperparameters under a time budget and fit predictive models."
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
        "zh-CN": "在时间预算内搜索学习器和超参数，训练分类或回归模型。上游示例或接入说明见 pip install \"flaml[automl]\"。",
        "en": "Search learners and hyperparameters under a time budget and fit predictive models. See pip install \"flaml[automl]\" in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/FLAML/blob/91a79fa3a4243fabb9e7fbe84796298b5c677887/README.md#L52"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/FLAML/commit/91a79fa3a4243fabb9e7fbe84796298b5c677887",
        "occurred_at": "2026-12-30T04:43:29Z",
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
        "url": "https://github.com/microsoft/FLAML/blob/91a79fa3a4243fabb9e7fbe84796298b5c677887/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/FLAML/blob/91a79fa3a4243fabb9e7fbe84796298b5c677887/README.md#L52"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/FLAML"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-training-quantization",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "search-learners-hyperparameters-under-time-budget-fit-predictive-models",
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
      "callable_entrypoint": "pip install \"flaml[automl]\""
    }
  },
  "snapshot": {
    "full_name": "microsoft/FLAML",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODkxMDcyOTM=",
    "stargazers_count": 4446,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/FLAML"
  }
}
```

</details>
