# tabfm

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-research/tabfm](https://github.com/google-research/tabfm)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2890 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在表格上下文中预测类别和概率，无需为每份数据重新训练模型。

### 主要功能

- 可从[上游文档](https://github.com/google-research/tabfm/blob/e546c6c5305ca589091d3836947e2a8508b4b0ee/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + JAX + Flax。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`tabfm_v1_0_0.load()`](https://github.com/google-research/tabfm/blob/e546c6c5305ca589091d3836947e2a8508b4b0ee/README.md#L52) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-research/tabfm) 在 2026-12-30T14:30:46Z 记录了 2890 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T19:46:13Z · commit](https://github.com/google-research/tabfm/commit/e546c6c5305ca589091d3836947e2a8508b4b0ee)。

本次为文档复核，未安装或运行上游项目。

## English

Predict tabular labels and probabilities through in-context learning.

### Features

- [Upstream reference](https://github.com/google-research/tabfm/blob/e546c6c5305ca589091d3836947e2a8508b4b0ee/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + JAX + Flax.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`tabfm_v1_0_0.load()`](https://github.com/google-research/tabfm/blob/e546c6c5305ca589091d3836947e2a8508b4b0ee/README.md#L52) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-research/tabfm) recorded 2890 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T19:46:13Z](https://github.com/google-research/tabfm/commit/e546c6c5305ca589091d3836947e2a8508b4b0ee).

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
    "id": "tabfm",
    "name": "tabfm",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-research/tabfm",
    "repo_node_id": "R_kgDOS8tanw",
    "category": "ai",
    "summary": {
      "zh-CN": "在表格上下文中预测类别和概率，无需为每份数据重新训练模型。",
      "en": "Predict tabular labels and probabilities through in-context learning."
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
        "zh-CN": "在表格上下文中预测类别和概率，无需为每份数据重新训练模型。上游示例或接入说明见 tabfm_v1_0_0.load()。",
        "en": "Predict tabular labels and probabilities through in-context learning. See tabfm_v1_0_0.load() in the upstream reference."
      },
      "source_url": "https://github.com/google-research/tabfm/blob/e546c6c5305ca589091d3836947e2a8508b4b0ee/README.md#L52"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-research/tabfm/commit/e546c6c5305ca589091d3836947e2a8508b4b0ee",
        "occurred_at": "2026-12-18T19:46:13Z",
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
        "url": "https://github.com/google-research/tabfm/blob/e546c6c5305ca589091d3836947e2a8508b4b0ee/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-research/tabfm/blob/e546c6c5305ca589091d3836947e2a8508b4b0ee/README.md#L52"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-research/tabfm"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "predict-tabular-labels-probabilities-through-context-learning",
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
    "full_name": "google-research/tabfm",
    "repo_node_id": "R_kgDOS8tanw",
    "stargazers_count": 2890,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-research/tabfm"
  }
}
```

</details>
