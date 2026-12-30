# data-formulator

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/data-formulator](https://github.com/microsoft/data-formulator)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 17854 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

用自然语言描述分析目标，转换表格并生成可交互图表。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/data-formulator/blob/5477f0e236426dc8f74a498ec400414fba7fbc0f/README.md)了解Web界面。
- **输入与输出**　表格数据 / 自然语言指令 → 图像

### 环境要求

示例使用 Python + uv。

### 使用限制

字段类型和聚合方式会影响图表。先核对坐标单位和聚合结果。

### 开始使用

1. 参照 [`uvx data_formulator`](https://github.com/microsoft/data-formulator/blob/5477f0e236426dc8f74a498ec400414fba7fbc0f/README.md#L61) 核对所需文件和配置。
2. 载入包含日期与金额的表，要求按月汇总，再对照原始数据验证图表。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/data-formulator) 在 2026-12-30T14:29:26Z 记录了 17854 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T11:21:11Z · issue](https://github.com/microsoft/data-formulator/issues/587)。

本次为文档复核，未安装或运行上游项目。

## English

Describe an analysis goal and transform tables into interactive charts.

### Features

- [Upstream reference](https://github.com/microsoft/data-formulator/blob/5477f0e236426dc8f74a498ec400414fba7fbc0f/README.md) · web UI
- **Inputs and outputs**　tables / prompts → images

### Requirements

The example uses Python + uv.

### Limitations

Field types and aggregations affect charts. Check axis units and totals.

### Getting started

1. Open the upstream instructions at [`uvx data_formulator`](https://github.com/microsoft/data-formulator/blob/5477f0e236426dc8f74a498ec400414fba7fbc0f/README.md#L61) and check the settings for that revision.
2. Load dates and amounts, ask for monthly totals and verify the chart against the raw rows.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/data-formulator) recorded 17854 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-12-28T11:21:11Z](https://github.com/microsoft/data-formulator/issues/587).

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
    "id": "data-formulator",
    "name": "data-formulator",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/data-formulator",
    "repo_node_id": "R_kgDOMGdSNQ",
    "category": "data",
    "summary": {
      "zh-CN": "用自然语言描述分析目标，转换表格并生成可交互图表。",
      "en": "Describe an analysis goal and transform tables into interactive charts."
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
        "zh-CN": "用自然语言描述分析目标，转换表格并生成可交互图表。上游示例或接入说明见 uvx data_formulator。",
        "en": "Describe an analysis goal and transform tables into interactive charts. See uvx data_formulator in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/data-formulator/blob/5477f0e236426dc8f74a498ec400414fba7fbc0f/README.md#L61"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/microsoft/data-formulator/issues/587",
        "occurred_at": "2026-12-28T11:21:11Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/data-formulator/blob/5477f0e236426dc8f74a498ec400414fba7fbc0f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/data-formulator/blob/5477f0e236426dc8f74a498ec400414fba7fbc0f/README.md#L61"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/data-formulator"
      }
    ],
    "ai_profile": {
      "subdomain": "diagrams-visualization",
      "interfaces": [
        "web-ui"
      ],
      "capabilities": [
        "describe-analysis-goal-transform-tables-interactive-charts",
        "data-visualization"
      ],
      "inputs": [
        "sql-tabular-data",
        "natural-language-prompt"
      ],
      "outputs": [
        "image"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/data-formulator",
    "repo_node_id": "R_kgDOMGdSNQ",
    "stargazers_count": 17854,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/data-formulator"
  }
}
```

</details>
