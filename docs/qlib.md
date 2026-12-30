# Qlib

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/qlib](https://github.com/microsoft/qlib)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 51730 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

从量化行情数据构建因子，训练预测模型并回测策略。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/README.md)了解命令行、Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python + pyqlib。

### 使用限制

数据频率和样本区间会改变回测结果。只加载可信来源的实验产物。

### 开始使用

1. 参照 [`pip install pyqlib`](https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/README.md#L207) 核对所需文件和配置。
2. 选样本行情和预测区间，在样本外比较预测与实际变化。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/qlib) 在 2026-12-30T14:29:26Z 记录了 51730 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-07T05:07:10Z · commit](https://github.com/microsoft/qlib/commit/8a165037314818e6d6b93dc165841e5582063a74)。

本次为文档复核，未安装或运行上游项目。

## English

Build market factors and backtest strategies using model predictions.

### Features

- [Upstream reference](https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/README.md) · CLI, Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python + pyqlib.

### Limitations

Data frequency and sampling windows affect backtests. Load artifacts only from trusted sources.

### Getting started

1. Open the upstream instructions at [`pip install pyqlib`](https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/README.md#L207) and check the settings for that revision.
2. Select historical data and compare held-out predictions with observed changes.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/qlib) recorded 51730 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-07T05:07:10Z](https://github.com/microsoft/qlib/commit/8a165037314818e6d6b93dc165841e5582063a74).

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
    "id": "qlib",
    "name": "Qlib",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/qlib",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODc0NjM4MzA=",
    "category": "data",
    "summary": {
      "zh-CN": "从量化行情数据构建因子，训练预测模型并回测策略。",
      "en": "Build market factors and backtest strategies using model predictions."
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
        "zh-CN": "从量化行情数据构建因子，训练预测模型并回测策略。上游示例或接入说明见 pip install pyqlib。",
        "en": "Build market factors and backtest strategies using model predictions. See pip install pyqlib in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/README.md#L207"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/qlib/commit/8a165037314818e6d6b93dc165841e5582063a74",
        "occurred_at": "2026-12-07T05:07:10Z",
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
        "url": "https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/qlib/blob/8a165037314818e6d6b93dc165841e5582063a74/README.md#L207"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/qlib"
      }
    ],
    "ai_profile": {
      "subdomain": "finance-quant-research",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "build-market-factors-backtest-strategies-using-model-predictions",
        "model-training"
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
      "callable_entrypoint": "pip install pyqlib"
    }
  },
  "snapshot": {
    "full_name": "microsoft/qlib",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODc0NjM4MzA=",
    "stargazers_count": 51730,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/qlib"
  }
}
```

</details>
