# powerbi-modeling-mcp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/powerbi-modeling-mcp](https://github.com/microsoft/powerbi-modeling-mcp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 1356 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

把 Power BI 语义模型接入智能体，查询和维护模型定义。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/powerbi-modeling-mcp/blob/9540a16769ac810988ad8a42520d09d55f556f4f/README.md)了解MCP服务。
- **输入与输出**　自然语言指令 → Markdown

### 环境要求

示例使用 MCP client + Power BI。

### 使用限制

客户端需要支持相应传输方式。连接服务后，实际可用的操作还受账户权限限制。

### 开始使用

1. 参照 [`Document your semantic model`](https://github.com/microsoft/powerbi-modeling-mcp/blob/9540a16769ac810988ad8a42520d09d55f556f4f/README.md#L147) 核对所需文件和配置。
2. 在客户端检查工具列表，先用只读请求验证返回字段。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/powerbi-modeling-mcp) 在 2026-12-30T14:30:54Z 记录了 1356 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-07T23:14:56Z · commit](https://github.com/microsoft/powerbi-modeling-mcp/commit/9540a16769ac810988ad8a42520d09d55f556f4f)。

本次为文档复核，未安装或运行上游项目。

## English

Connect agents to Power BI semantic models and inspect model definitions.

### Features

- [Upstream reference](https://github.com/microsoft/powerbi-modeling-mcp/blob/9540a16769ac810988ad8a42520d09d55f556f4f/README.md) · MCP server
- **Inputs and outputs**　prompts → Markdown

### Requirements

The example uses MCP client + Power BI.

### Limitations

Match the client transport to the server. Account permissions limit which operations can run.

### Getting started

1. Open the upstream instructions at [`Document your semantic model`](https://github.com/microsoft/powerbi-modeling-mcp/blob/9540a16769ac810988ad8a42520d09d55f556f4f/README.md#L147) and check the settings for that revision.
2. Inspect the client tool list and verify the response fields with a read-only request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/powerbi-modeling-mcp) recorded 1356 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-07T23:14:56Z](https://github.com/microsoft/powerbi-modeling-mcp/commit/9540a16769ac810988ad8a42520d09d55f556f4f).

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
    "id": "powerbi-modeling-mcp",
    "name": "powerbi-modeling-mcp",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/powerbi-modeling-mcp",
    "repo_node_id": "R_kgDOQDhhDA",
    "category": "automation",
    "summary": {
      "zh-CN": "把 Power BI 语义模型接入智能体，查询和维护模型定义。",
      "en": "Connect agents to Power BI semantic models and inspect model definitions."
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
        "zh-CN": "把 Power BI 语义模型接入智能体，查询和维护模型定义。上游示例或接入说明见 Document your semantic model。",
        "en": "Connect agents to Power BI semantic models and inspect model definitions. See Document your semantic model in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/powerbi-modeling-mcp/blob/9540a16769ac810988ad8a42520d09d55f556f4f/README.md#L147"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/powerbi-modeling-mcp/commit/9540a16769ac810988ad8a42520d09d55f556f4f",
        "occurred_at": "2026-12-07T23:14:56Z",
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
        "url": "https://github.com/microsoft/powerbi-modeling-mcp/blob/9540a16769ac810988ad8a42520d09d55f556f4f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/powerbi-modeling-mcp/blob/9540a16769ac810988ad8a42520d09d55f556f4f/README.md#L147"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/powerbi-modeling-mcp"
      }
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "mcp-server"
      ],
      "capabilities": [
        "connect-agents-power-bi-semantic-models-inspect-model-definitions",
        "mcp-tool-invocation"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "markdown"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/powerbi-modeling-mcp",
    "repo_node_id": "R_kgDOQDhhDA",
    "stargazers_count": 1356,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/powerbi-modeling-mcp"
  }
}
```

</details>
