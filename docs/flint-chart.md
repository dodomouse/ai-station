# flint-chart

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/flint-chart](https://github.com/microsoft/flint-chart)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 4676 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

让智能体用结构化描述指定图表，渲染可交互的数据视图。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/flint-chart/blob/9d795c4aa9eb05796b392ae4af8fbdc12b072788/README.md)了解JS/TS接口、MCP服务。
- **输入与输出**　JSON/YAML / 表格数据 → HTML/CSS

### 环境要求

示例使用 Node.js + TypeScript。

### 使用限制

字段类型和聚合方式会影响图表。先核对坐标单位和聚合结果。

### 开始使用

1. 参照 [`npm install flint-chart`](https://github.com/microsoft/flint-chart/blob/9d795c4aa9eb05796b392ae4af8fbdc12b072788/README.md#L82) 核对所需文件和配置。
2. 加载几行样例数据，选择维度与指标并对照原始记录。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/flint-chart) 在 2026-12-30T14:29:26Z 记录了 4676 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T19:18:34Z · commit](https://github.com/microsoft/flint-chart/commit/9d795c4aa9eb05796b392ae4af8fbdc12b072788)。

本次为文档复核，未安装或运行上游项目。

## English

Specify charts with structured agent output and render interactive data views.

### Features

- [Upstream reference](https://github.com/microsoft/flint-chart/blob/9d795c4aa9eb05796b392ae4af8fbdc12b072788/README.md) · JS/TS SDK, MCP server
- **Inputs and outputs**　JSON/YAML / tables → HTML/CSS

### Requirements

The example uses Node.js + TypeScript.

### Limitations

Field types and aggregations affect charts. Check axis units and totals.

### Getting started

1. Open the upstream instructions at [`npm install flint-chart`](https://github.com/microsoft/flint-chart/blob/9d795c4aa9eb05796b392ae4af8fbdc12b072788/README.md#L82) and check the settings for that revision.
2. Load a few rows, select dimensions and measures and check them against the source records.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/flint-chart) recorded 4676 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-16T19:18:34Z](https://github.com/microsoft/flint-chart/commit/9d795c4aa9eb05796b392ae4af8fbdc12b072788).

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
    "id": "flint-chart",
    "name": "flint-chart",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/flint-chart",
    "repo_node_id": "R_kgDOSb2h4Q",
    "category": "data",
    "summary": {
      "zh-CN": "让智能体用结构化描述指定图表，渲染可交互的数据视图。",
      "en": "Specify charts with structured agent output and render interactive data views."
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
        "zh-CN": "让智能体用结构化描述指定图表，渲染可交互的数据视图。上游示例或接入说明见 npm install flint-chart。",
        "en": "Specify charts with structured agent output and render interactive data views. See npm install flint-chart in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/flint-chart/blob/9d795c4aa9eb05796b392ae4af8fbdc12b072788/README.md#L82"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/flint-chart/commit/9d795c4aa9eb05796b392ae4af8fbdc12b072788",
        "occurred_at": "2026-12-16T19:18:34Z",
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
        "url": "https://github.com/microsoft/flint-chart/blob/9d795c4aa9eb05796b392ae4af8fbdc12b072788/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/flint-chart/blob/9d795c4aa9eb05796b392ae4af8fbdc12b072788/README.md#L82"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/flint-chart"
      }
    ],
    "ai_profile": {
      "subdomain": "diagrams-visualization",
      "interfaces": [
        "js-ts-sdk",
        "mcp-server"
      ],
      "capabilities": [
        "specify-charts-structured-agent-output-render-interactive-data-views",
        "data-visualization"
      ],
      "inputs": [
        "json-yaml",
        "sql-tabular-data"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install flint-chart"
    }
  },
  "snapshot": {
    "full_name": "microsoft/flint-chart",
    "repo_node_id": "R_kgDOSb2h4Q",
    "stargazers_count": 4676,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/flint-chart"
  }
}
```

</details>
