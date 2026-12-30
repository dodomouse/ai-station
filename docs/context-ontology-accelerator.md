# context-ontology-accelerator

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/context-ontology-accelerator](https://github.com/aws/context-ontology-accelerator)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1552 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

将业务本体与数据源组织成知识图谱，通过 MCP 返回语义上下文。

### 主要功能

- 可从[上游文档](https://github.com/aws/context-ontology-accelerator/blob/5d3d4a9df8890887e1edba36b4ae7630774968ba/README.md)了解MCP服务、Web界面。
- **输入与输出**　文本 / 表格数据 → JSON/YAML

### 环境要求

示例使用 Python + TypeScript + AWS CDK。

### 使用限制

需要配置 AWS 权限和数据源。部署的服务可能产生费用。

### 开始使用

1. 参照 [`make setup`](https://github.com/aws/context-ontology-accelerator/blob/5d3d4a9df8890887e1edba36b4ae7630774968ba/README.md#L41) 核对所需文件和配置。
2. 定义一个业务指标并连接示例数据，检查图查询与 MCP 返回的上下文。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/context-ontology-accelerator) 在 2026-12-30T14:29:18Z 记录了 1552 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T01:02:33Z · commit](https://github.com/aws/context-ontology-accelerator/commit/5d3d4a9df8890887e1edba36b4ae7630774968ba)。

本次为文档复核，未安装或运行上游项目。

## English

Connect ontologies and data sources in a knowledge graph and serve semantic context through MCP.

### Features

- [Upstream reference](https://github.com/aws/context-ontology-accelerator/blob/5d3d4a9df8890887e1edba36b4ae7630774968ba/README.md) · MCP server, web UI
- **Inputs and outputs**　text / tables → JSON/YAML

### Requirements

The example uses Python + TypeScript + AWS CDK.

### Limitations

Configure AWS permissions and data sources. Deployed services may incur charges.

### Getting started

1. Open the upstream instructions at [`make setup`](https://github.com/aws/context-ontology-accelerator/blob/5d3d4a9df8890887e1edba36b4ae7630774968ba/README.md#L41) and check the settings for that revision.
2. Connect one metric to sample data and compare a graph query with the context served through MCP.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/context-ontology-accelerator) recorded 1552 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T01:02:33Z](https://github.com/aws/context-ontology-accelerator/commit/5d3d4a9df8890887e1edba36b4ae7630774968ba).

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
    "id": "context-ontology-accelerator",
    "name": "context-ontology-accelerator",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/context-ontology-accelerator",
    "repo_node_id": "R_kgDOTmjgzA",
    "category": "ai",
    "summary": {
      "zh-CN": "将业务本体与数据源组织成知识图谱，通过 MCP 返回语义上下文。",
      "en": "Connect ontologies and data sources in a knowledge graph and serve semantic context through MCP."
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
        "zh-CN": "将业务本体与数据源组织成知识图谱，通过 MCP 返回语义上下文。上游示例或接入说明见 make setup。",
        "en": "Connect ontologies and data sources in a knowledge graph and serve semantic context through MCP. See make setup in the upstream reference."
      },
      "source_url": "https://github.com/aws/context-ontology-accelerator/blob/5d3d4a9df8890887e1edba36b4ae7630774968ba/README.md#L41"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/context-ontology-accelerator/commit/5d3d4a9df8890887e1edba36b4ae7630774968ba",
        "occurred_at": "2026-12-18T01:02:33Z",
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
        "url": "https://github.com/aws/context-ontology-accelerator/blob/5d3d4a9df8890887e1edba36b4ae7630774968ba/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/context-ontology-accelerator/blob/5d3d4a9df8890887e1edba36b4ae7630774968ba/README.md#L41"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/context-ontology-accelerator"
      }
    ],
    "ai_profile": {
      "subdomain": "rag-evaluation-safety",
      "interfaces": [
        "mcp-server",
        "web-ui"
      ],
      "capabilities": [
        "connect-ontologies-data-sources-knowledge-graph-serve-semantic-context-thro",
        "retrieval-augmented-generation"
      ],
      "inputs": [
        "text",
        "sql-tabular-data"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/context-ontology-accelerator",
    "repo_node_id": "R_kgDOTmjgzA",
    "stargazers_count": 1552,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/context-ontology-accelerator"
  }
}
```

</details>
