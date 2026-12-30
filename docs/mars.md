# MarS

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/MarS](https://github.com/microsoft/MarS)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1909 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

模拟金融订单序列，用统计报告检查市场风格化事实。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/MarS/blob/f04dd87a4d56342a6a2fc271cdb158fbacd83674/README.md)了解Python接口。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 Python 3.11 或 3.12。

### 使用限制

预测依赖样本覆盖范围与输入尺度。验证时保留独立数据。

### 开始使用

1. 参照 [`python market_simulation/examples/report_stylized_facts.py`](https://github.com/microsoft/MarS/blob/f04dd87a4d56342a6a2fc271cdb158fbacd83674/README.md#L211) 核对所需文件和配置。
2. 对样本订单运行统计脚本，对照实际序列检查分布差异。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/MarS) 在 2026-12-30T14:30:51Z 记录了 1909 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T23:29:30Z · issue](https://github.com/microsoft/MarS/issues/40)。

本次为文档复核，未安装或运行上游项目。

## English

Simulate market order sequences and examine stylized facts in statistical reports.

### Features

- [Upstream reference](https://github.com/microsoft/MarS/blob/f04dd87a4d56342a6a2fc271cdb158fbacd83674/README.md) · Python SDK
- **Inputs and outputs**　tables → tables

### Requirements

The example uses Python 3.11 or 3.12.

### Limitations

Predictions depend on sample coverage and input scale. Reserve independent validation data.

### Getting started

1. Open the upstream instructions at [`python market_simulation/examples/report_stylized_facts.py`](https://github.com/microsoft/MarS/blob/f04dd87a4d56342a6a2fc271cdb158fbacd83674/README.md#L211) and check the settings for that revision.
2. Run the statistics script on sample orders and compare the distribution with observed sequences.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/MarS) recorded 1909 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-22T23:29:30Z](https://github.com/microsoft/MarS/issues/40).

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
    "id": "mars",
    "name": "MarS",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/MarS",
    "repo_node_id": "R_kgDONG4JaQ",
    "category": "data",
    "summary": {
      "zh-CN": "模拟金融订单序列，用统计报告检查市场风格化事实。",
      "en": "Simulate market order sequences and examine stylized facts in statistical reports."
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
        "zh-CN": "模拟金融订单序列，用统计报告检查市场风格化事实。上游示例或接入说明见 python market_simulation/examples/report_stylized_facts.py。",
        "en": "Simulate market order sequences and examine stylized facts in statistical reports. See python market_simulation/examples/report_stylized_facts.py in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/MarS/blob/f04dd87a4d56342a6a2fc271cdb158fbacd83674/README.md#L211"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/microsoft/MarS/issues/40",
        "occurred_at": "2026-12-22T23:29:30Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/microsoft/MarS/blob/f04dd87a4d56342a6a2fc271cdb158fbacd83674/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/MarS/blob/f04dd87a4d56342a6a2fc271cdb158fbacd83674/README.md#L211"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/MarS"
      }
    ],
    "ai_profile": {
      "subdomain": "finance-quant-research",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "simulate-market-order-sequences-examine-stylized-facts-statistical-reports",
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
      "callable_entrypoint": "python market_simulation/examples/report_stylized_facts.py"
    }
  },
  "snapshot": {
    "full_name": "microsoft/MarS",
    "repo_node_id": "R_kgDONG4JaQ",
    "stargazers_count": 1909,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/MarS"
  }
}
```

</details>
