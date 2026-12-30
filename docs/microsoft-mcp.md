# Microsoft MCP Servers

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/mcp](https://github.com/microsoft/mcp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 3966 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

连接微软服务的 MCP 实现，让智能体按权限查询 Azure 资源。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/mcp/blob/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c/README.md)了解MCP服务。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 MCP 客户端与 Azure 账户。

### 使用限制

客户端需要支持相应传输方式。连接服务后，实际可用的操作还受账户权限限制。

### 开始使用

1. 参照 [`servers/Azure.Mcp.Server`](https://github.com/microsoft/mcp/blob/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c/README.md#L22) 核对所需文件和配置。
2. 在客户端检查工具列表，先用只读请求验证返回字段。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/mcp) 在 2026-12-30T14:30:51Z 记录了 3966 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T13:45:02Z · commit](https://github.com/microsoft/mcp/commit/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c)。

本次为文档复核，未安装或运行上游项目。

## English

Connect Microsoft MCP servers and query Azure resources through agent tools.

### Features

- [Upstream reference](https://github.com/microsoft/mcp/blob/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c/README.md) · MCP server
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses an MCP client and Azure account.

### Limitations

Match the client transport to the server. Account permissions limit which operations can run.

### Getting started

1. Open the upstream instructions at [`servers/Azure.Mcp.Server`](https://github.com/microsoft/mcp/blob/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c/README.md#L22) and check the settings for that revision.
2. Inspect the client tool list and verify the response fields with a read-only request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/mcp) recorded 3966 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T13:45:02Z](https://github.com/microsoft/mcp/commit/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c).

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
    "id": "microsoft-mcp",
    "name": "Microsoft MCP Servers",
    "aliases": {
      "zh-CN": [],
      "en": [
        "mcp"
      ]
    },
    "repository": "microsoft/mcp",
    "repo_node_id": "R_kgDOOWbNxA",
    "category": "automation",
    "summary": {
      "zh-CN": "连接微软服务的 MCP 实现，让智能体按权限查询 Azure 资源。",
      "en": "Connect Microsoft MCP servers and query Azure resources through agent tools."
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
        "zh-CN": "连接微软服务的 MCP 实现，让智能体按权限查询 Azure 资源。上游示例或接入说明见 servers/Azure.Mcp.Server。",
        "en": "Connect Microsoft MCP servers and query Azure resources through agent tools. See servers/Azure.Mcp.Server in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/mcp/blob/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c/README.md#L22"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/mcp/commit/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c",
        "occurred_at": "2026-12-29T13:45:02Z",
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
        "url": "https://github.com/microsoft/mcp/blob/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/mcp/blob/b08d6af45a468b3393ce0ac6fee3e4dc06befd0c/README.md#L22"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/mcp"
      }
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "mcp-server"
      ],
      "capabilities": [
        "connect-microsoft-mcp-servers-query-azure-resources-through-agent-tools",
        "mcp-tool-invocation"
      ],
      "inputs": [
        "json-yaml"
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
    "full_name": "microsoft/mcp",
    "repo_node_id": "R_kgDOOWbNxA",
    "stargazers_count": 3966,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/mcp"
  }
}
```

</details>
