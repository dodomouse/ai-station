# azure-devops-mcp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/azure-devops-mcp](https://github.com/microsoft/azure-devops-mcp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 2128 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

把 Azure DevOps 工作项和代码库接入智能体，查询项目上下文。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/azure-devops-mcp/blob/5bd873664addc514b434dff547bc0fc0d61daa03/README.md)了解MCP服务。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Azure DevOps + VS Code。

### 使用限制

客户端需要支持相应传输方式。连接服务后，实际可用的操作还受账户权限限制。

### 开始使用

1. 参照 [`.vscode/mcp.json`](https://github.com/microsoft/azure-devops-mcp/blob/5bd873664addc514b434dff547bc0fc0d61daa03/README.md#L55) 核对所需文件和配置。
2. 在客户端检查工具列表，先用只读请求验证返回字段。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/azure-devops-mcp) 在 2026-12-30T14:30:51Z 记录了 2128 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T14:24:59Z · commit](https://github.com/microsoft/azure-devops-mcp/commit/5bd873664addc514b434dff547bc0fc0d61daa03)。

本次为文档复核，未安装或运行上游项目。

## English

Expose Azure DevOps work items and repositories to agents for project queries.

### Features

- [Upstream reference](https://github.com/microsoft/azure-devops-mcp/blob/5bd873664addc514b434dff547bc0fc0d61daa03/README.md) · MCP server
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Azure DevOps + VS Code.

### Limitations

Match the client transport to the server. Account permissions limit which operations can run.

### Getting started

1. Open the upstream instructions at [`.vscode/mcp.json`](https://github.com/microsoft/azure-devops-mcp/blob/5bd873664addc514b434dff547bc0fc0d61daa03/README.md#L55) and check the settings for that revision.
2. Inspect the client tool list and verify the response fields with a read-only request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/azure-devops-mcp) recorded 2128 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T14:24:59Z](https://github.com/microsoft/azure-devops-mcp/commit/5bd873664addc514b434dff547bc0fc0d61daa03).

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
    "id": "azure-devops-mcp",
    "name": "azure-devops-mcp",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/azure-devops-mcp",
    "repo_node_id": "R_kgDOOqjT8g",
    "category": "automation",
    "summary": {
      "zh-CN": "把 Azure DevOps 工作项和代码库接入智能体，查询项目上下文。",
      "en": "Expose Azure DevOps work items and repositories to agents for project queries."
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
        "zh-CN": "把 Azure DevOps 工作项和代码库接入智能体，查询项目上下文。上游示例或接入说明见 .vscode/mcp.json。",
        "en": "Expose Azure DevOps work items and repositories to agents for project queries. See .vscode/mcp.json in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/azure-devops-mcp/blob/5bd873664addc514b434dff547bc0fc0d61daa03/README.md#L55"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/azure-devops-mcp/commit/5bd873664addc514b434dff547bc0fc0d61daa03",
        "occurred_at": "2026-12-29T14:24:59Z",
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
        "url": "https://github.com/microsoft/azure-devops-mcp/blob/5bd873664addc514b434dff547bc0fc0d61daa03/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/azure-devops-mcp/blob/5bd873664addc514b434dff547bc0fc0d61daa03/README.md#L55"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/azure-devops-mcp"
      }
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "mcp-server"
      ],
      "capabilities": [
        "expose-azure-devops-work-items-repositories-agents-project-queries",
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
    "full_name": "microsoft/azure-devops-mcp",
    "repo_node_id": "R_kgDOOqjT8g",
    "stargazers_count": 2128,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/azure-devops-mcp"
  }
}
```

</details>
