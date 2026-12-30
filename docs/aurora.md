# aurora

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/aurora](https://github.com/microsoft/aurora)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1060 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

用地球系统基础模型处理气象场，预测后续时刻的大气状态。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/aurora/blob/52c7c1ef001a20a9bd128ed232173014de0cc583/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + Aurora + ERA5。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`pip install microsoft-aurora`](https://github.com/microsoft/aurora/blob/52c7c1ef001a20a9bd128ed232173014de0cc583/README.md#L66) 核对所需文件和配置。
2. 从一个样例批次开始，检查结果的形状、单位和取值范围。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/aurora) 在 2026-12-30T14:30:54Z 记录了 1060 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T12:37:34Z · commit](https://github.com/microsoft/aurora/commit/52c7c1ef001a20a9bd128ed232173014de0cc583)。

本次为文档复核，未安装或运行上游项目。

## English

Process weather fields with an Earth system foundation model and forecast atmospheric states.

### Features

- [Upstream reference](https://github.com/microsoft/aurora/blob/52c7c1ef001a20a9bd128ed232173014de0cc583/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + Aurora + ERA5.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`pip install microsoft-aurora`](https://github.com/microsoft/aurora/blob/52c7c1ef001a20a9bd128ed232173014de0cc583/README.md#L66) and check the settings for that revision.
2. Inspect the shape, units and range of results from a sample batch.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/aurora) recorded 1060 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T12:37:34Z](https://github.com/microsoft/aurora/commit/52c7c1ef001a20a9bd128ed232173014de0cc583).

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
    "id": "aurora",
    "name": "aurora",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/aurora",
    "repo_node_id": "R_kgDOMWlYyw",
    "category": "ai",
    "summary": {
      "zh-CN": "用地球系统基础模型处理气象场，预测后续时刻的大气状态。",
      "en": "Process weather fields with an Earth system foundation model and forecast atmospheric states."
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
        "zh-CN": "用地球系统基础模型处理气象场，预测后续时刻的大气状态。上游示例或接入说明见 pip install microsoft-aurora。",
        "en": "Process weather fields with an Earth system foundation model and forecast atmospheric states. See pip install microsoft-aurora in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/aurora/blob/52c7c1ef001a20a9bd128ed232173014de0cc583/README.md#L66"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/aurora/commit/52c7c1ef001a20a9bd128ed232173014de0cc583",
        "occurred_at": "2026-12-21T12:37:34Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/aurora/blob/52c7c1ef001a20a9bd128ed232173014de0cc583/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/aurora/blob/52c7c1ef001a20a9bd128ed232173014de0cc583/README.md#L66"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/aurora"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "process-weather-fields-earth-system-foundation-model-forecast-atmospheric-s",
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
      "callable_entrypoint": "pip install microsoft-aurora"
    }
  },
  "snapshot": {
    "full_name": "microsoft/aurora",
    "repo_node_id": "R_kgDOMWlYyw",
    "stargazers_count": 1060,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/aurora"
  }
}
```

</details>
