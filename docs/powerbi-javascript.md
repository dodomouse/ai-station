# PowerBI-JavaScript

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/PowerBI-JavaScript](https://github.com/microsoft/PowerBI-JavaScript)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1140 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

把 Power BI 报表嵌入网页，通过 JavaScript 管理交互。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/PowerBI-JavaScript/blob/afc8e5efe1c52ed80435e6822cc3ce10db2296ab/README.md)了解JS/TS接口。
- **输入与输出**　JSON/YAML → HTML/CSS

### 环境要求

示例使用 JavaScript + Power BI。

### 使用限制

字段类型和聚合方式会影响图表。先核对坐标单位和聚合结果。

### 开始使用

1. 参照 [`import * as pbi from 'powerbi-client'`](https://github.com/microsoft/PowerBI-JavaScript/blob/afc8e5efe1c52ed80435e6822cc3ce10db2296ab/README.md#L43) 核对所需文件和配置。
2. 加载几行样例数据，选择维度与指标并对照原始记录。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/PowerBI-JavaScript) 在 2026-12-30T14:30:54Z 记录了 1140 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-07T07:23:01Z · commit](https://github.com/microsoft/PowerBI-JavaScript/commit/afc8e5efe1c52ed80435e6822cc3ce10db2296ab)。

本次为文档复核，未安装或运行上游项目。

## English

Embed Power BI reports in web applications and control interactions in JavaScript.

### Features

- [Upstream reference](https://github.com/microsoft/PowerBI-JavaScript/blob/afc8e5efe1c52ed80435e6822cc3ce10db2296ab/README.md) · JS/TS SDK
- **Inputs and outputs**　JSON/YAML → HTML/CSS

### Requirements

The example uses JavaScript + Power BI.

### Limitations

Field types and aggregations affect charts. Check axis units and totals.

### Getting started

1. Open the upstream instructions at [`import * as pbi from 'powerbi-client'`](https://github.com/microsoft/PowerBI-JavaScript/blob/afc8e5efe1c52ed80435e6822cc3ce10db2296ab/README.md#L43) and check the settings for that revision.
2. Load a few rows, select dimensions and measures and check them against the source records.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/PowerBI-JavaScript) recorded 1140 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-07T07:23:01Z](https://github.com/microsoft/PowerBI-JavaScript/commit/afc8e5efe1c52ed80435e6822cc3ce10db2296ab).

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
    "id": "powerbi-javascript",
    "name": "PowerBI-JavaScript",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/PowerBI-JavaScript",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MzMyOTMzOA==",
    "category": "data",
    "summary": {
      "zh-CN": "把 Power BI 报表嵌入网页，通过 JavaScript 管理交互。",
      "en": "Embed Power BI reports in web applications and control interactions in JavaScript."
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
        "zh-CN": "把 Power BI 报表嵌入网页，通过 JavaScript 管理交互。上游示例或接入说明见 import * as pbi from 'powerbi-client'。",
        "en": "Embed Power BI reports in web applications and control interactions in JavaScript. See import * as pbi from 'powerbi-client' in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/PowerBI-JavaScript/blob/afc8e5efe1c52ed80435e6822cc3ce10db2296ab/README.md#L43"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/PowerBI-JavaScript/commit/afc8e5efe1c52ed80435e6822cc3ce10db2296ab",
        "occurred_at": "2026-10-07T07:23:01Z",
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
        "url": "https://github.com/microsoft/PowerBI-JavaScript/blob/afc8e5efe1c52ed80435e6822cc3ce10db2296ab/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/PowerBI-JavaScript/blob/afc8e5efe1c52ed80435e6822cc3ce10db2296ab/README.md#L43"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/PowerBI-JavaScript"
      }
    ],
    "ai_profile": {
      "subdomain": "diagrams-visualization",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "embed-power-bi-reports-web-applications-control-interactions-javascript",
        "data-visualization"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "html-css"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": "import * as pbi from 'powerbi-client'"
    }
  },
  "snapshot": {
    "full_name": "microsoft/PowerBI-JavaScript",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk0MzMyOTMzOA==",
    "stargazers_count": 1140,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/PowerBI-JavaScript"
  }
}
```

</details>
