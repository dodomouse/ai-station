# auto-ontology

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 21176 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

把表、字段和业务术语关联成语义图，将自然语言问题转换为 SQL 和查询结果。

### 环境要求

示例环境为 Docker Compose, PostgreSQL, Auto Ontology。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/auto-ontology/blob/c251792d737b654d74f0e2ace3fa8c7362ba77e7/README.md)。

### 使用限制

先导入并索引样例库，无法对应到库内术语的问题可能触发澄清。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/auto-ontology/blob/c251792d737b654d74f0e2ace3fa8c7362ba77e7/README.md#L262)，按示例准备输入和参数。入口为 `POST /api/chat/completions`。
2. 在样例数据库上提出一个带聚合条件的问题，将结果与生成的 SQL 对照。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/auto-ontology)于 2026-12-30T14:29:20Z 记录 21176 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/auto-ontology/commit/c251792d737b654d74f0e2ace3fa8c7362ba77e7)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Link tables, columns and business terms in a semantic graph to turn questions into SQL and query results.

### Requirements

The example uses Docker Compose, PostgreSQL, Auto Ontology. See the [project guide at the reviewed revision](https://github.com/NVIDIA/auto-ontology/blob/c251792d737b654d74f0e2ace3fa8c7362ba77e7/README.md) for setup details.

### Limitations

Load and index the sample database first. Unresolved business terms may trigger clarification.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/auto-ontology/blob/c251792d737b654d74f0e2ace3fa8c7362ba77e7/README.md#L262) to prepare the inputs and arguments for `POST /api/chat/completions`.
2. Ask an aggregate question on the sample database and compare the answer with the generated SQL.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/auto-ontology) snapshot at 2026-12-30T14:29:20Z recorded 21176 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/auto-ontology/commit/c251792d737b654d74f0e2ace3fa8c7362ba77e7) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "auto-ontology",
    "name": "auto-ontology",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/auto-ontology",
    "repo_node_id": "R_kgDOSOTJTw",
    "category": "data",
    "summary": {
      "zh-CN": "把表、字段和业务术语关联成语义图，将自然语言问题转换为 SQL 和查询结果。",
      "en": "Link tables, columns and business terms in a semantic graph to turn questions into SQL and query results."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:50Z",
        "en": "2026-12-30T14:46:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把表、字段和业务术语关联成语义图，将自然语言问题转换为 SQL 和查询结果。",
        "en": "Link tables, columns and business terms in a semantic graph to turn questions into SQL and query results."
      },
      "source_url": "https://github.com/NVIDIA/auto-ontology/blob/c251792d737b654d74f0e2ace3fa8c7362ba77e7/README.md#L262"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/auto-ontology/commit/c251792d737b654d74f0e2ace3fa8c7362ba77e7",
        "occurred_at": "2026-12-30T14:02:27Z",
        "reviewed_at": "2026-12-30T14:46:50Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/NVIDIA/auto-ontology/blob/c251792d737b654d74f0e2ace3fa8c7362ba77e7/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/auto-ontology/blob/c251792d737b654d74f0e2ace3fa8c7362ba77e7/README.md#L262"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/auto-ontology"
      }
    ],
    "ai_profile": {
      "subdomain": "databases-search-analytics",
      "interfaces": [
        "http-api",
        "mcp-server",
        "web-ui"
      ],
      "capabilities": [
        "natural-language-sql",
        "ontology-construction"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text",
        "sql-tabular-data"
      ],
      "platforms": [
        "docker"
      ],
      "callable_entrypoint": "POST /api/chat/completions",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/auto-ontology",
    "stargazers_count": 21176,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/auto-ontology",
    "repo_node_id": "R_kgDOSOTJTw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
