# chronos-forecasting

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 6653 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

把历史序列交给预训练 Chronos 模型，生成未来时间点的概率预测。

### 主要功能

- 可从[上游文档](https://github.com/amazon-science/chronos-forecasting/blob/4d9f563ed54305dd3e9398bfbe543be57f05f5ca/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + Chronos 3 + CUDA。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`from chronos import Chronos3Pipeline`](https://github.com/amazon-science/chronos-forecasting/blob/4d9f563ed54305dd3e9398bfbe543be57f05f5ca/README.md#L83) 核对所需文件和配置。
2. 选择一条历史序列并留出末尾时段，比较预测区间与留出值。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/amazon-science/chronos-forecasting) 在 2026-12-30T14:29:18Z 记录了 6653 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T18:47:28Z · commit](https://github.com/amazon-science/chronos-forecasting/commit/4d9f563ed54305dd3e9398bfbe543be57f05f5ca)。

本次为文档复核，未安装或运行上游项目。

## English

Forecast future distributions from historical measurements using pretrained Chronos models.

### Features

- [Upstream reference](https://github.com/amazon-science/chronos-forecasting/blob/4d9f563ed54305dd3e9398bfbe543be57f05f5ca/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + Chronos 3 + CUDA.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`from chronos import Chronos3Pipeline`](https://github.com/amazon-science/chronos-forecasting/blob/4d9f563ed54305dd3e9398bfbe543be57f05f5ca/README.md#L83) and check the settings for that revision.
2. Hold out the end of one series and compare its values with forecast intervals.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/amazon-science/chronos-forecasting) recorded 6653 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T18:47:28Z](https://github.com/amazon-science/chronos-forecasting/commit/4d9f563ed54305dd3e9398bfbe543be57f05f5ca).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:31Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "chronos-forecasting",
    "name": "chronos-forecasting",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "amazon-science/chronos-forecasting",
    "repo_node_id": "R_kgDOLW6gIQ",
    "category": "ai",
    "summary": {
      "zh-CN": "把历史序列交给预训练 Chronos 模型，生成未来时间点的概率预测。",
      "en": "Forecast future distributions from historical measurements using pretrained Chronos models."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:31Z",
        "en": "2026-12-30T14:46:31Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把历史序列交给预训练 Chronos 模型，生成未来时间点的概率预测。上游示例或接入说明见 from chronos import Chronos3Pipeline。",
        "en": "Forecast future distributions from historical measurements using pretrained Chronos models. See from chronos import Chronos3Pipeline in the upstream reference."
      },
      "source_url": "https://github.com/amazon-science/chronos-forecasting/blob/4d9f563ed54305dd3e9398bfbe543be57f05f5ca/README.md#L83"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/amazon-science/chronos-forecasting/commit/4d9f563ed54305dd3e9398bfbe543be57f05f5ca",
        "occurred_at": "2026-12-28T18:47:28Z",
        "reviewed_at": "2026-12-30T14:46:31Z",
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
        "url": "https://github.com/amazon-science/chronos-forecasting/blob/4d9f563ed54305dd3e9398bfbe543be57f05f5ca/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/amazon-science/chronos-forecasting/blob/4d9f563ed54305dd3e9398bfbe543be57f05f5ca/README.md#L83"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/amazon-science/chronos-forecasting"
      }
    ],
    "ai_profile": {
      "subdomain": "llm-inference-serving",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "forecast-future-distributions-historical-measurements-using-pretrained-chro",
        "predictive-modeling"
      ],
      "inputs": [
        "sql-tabular-data"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "constraints": [],
      "callable_entrypoint": "from chronos import Chronos3Pipeline"
    }
  },
  "snapshot": {
    "full_name": "amazon-science/chronos-forecasting",
    "repo_node_id": "R_kgDOLW6gIQ",
    "stargazers_count": 6653,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/amazon-science/chronos-forecasting"
  }
}
```

</details>
