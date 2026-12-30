# AWS MCP Servers

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/mcp](https://github.com/awslabs/mcp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 10085 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

给智能体接入 AWS 文档检索工具，按问题查询服务指南。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/mcp/blob/fc501f60204cf8d34a156ce11fb45df83bd6e22f/README.md)了解MCP服务。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 MCP 客户端与 Docker。

### 使用限制

客户端需要支持相应传输方式。连接服务后，实际可用的操作还受账户权限限制。

### 开始使用

1. 参照 [`awslabs/aws-documentation-mcp-server`](https://github.com/awslabs/mcp/blob/fc501f60204cf8d34a156ce11fb45df83bd6e22f/README.md#L595) 核对所需文件和配置。
2. 在客户端检查工具列表，先用只读请求验证返回字段。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/mcp) 在 2026-12-30T14:29:18Z 记录了 10085 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T08:30:26Z · commit](https://github.com/awslabs/mcp/commit/fc501f60204cf8d34a156ce11fb45df83bd6e22f)。

本次为文档复核，未安装或运行上游项目。

## English

Connect agents to AWS documentation tools and retrieve service guidance.

### Features

- [Upstream reference](https://github.com/awslabs/mcp/blob/fc501f60204cf8d34a156ce11fb45df83bd6e22f/README.md) · MCP server
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses an MCP client and Docker.

### Limitations

Match the client transport to the server. Account permissions limit which operations can run.

### Getting started

1. Open the upstream instructions at [`awslabs/aws-documentation-mcp-server`](https://github.com/awslabs/mcp/blob/fc501f60204cf8d34a156ce11fb45df83bd6e22f/README.md#L595) and check the settings for that revision.
2. Inspect the client tool list and verify the response fields with a read-only request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/mcp) recorded 10085 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T08:30:26Z](https://github.com/awslabs/mcp/commit/fc501f60204cf8d34a156ce11fb45df83bd6e22f).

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
    "id": "mcp",
    "name": "AWS MCP Servers",
    "aliases": {
      "zh-CN": [],
      "en": [
        "mcp"
      ]
    },
    "repository": "awslabs/mcp",
    "repo_node_id": "R_kgDOOMICbA",
    "category": "automation",
    "summary": {
      "zh-CN": "给智能体接入 AWS 文档检索工具，按问题查询服务指南。",
      "en": "Connect agents to AWS documentation tools and retrieve service guidance."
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
        "zh-CN": "给智能体接入 AWS 文档检索工具，按问题查询服务指南。上游示例或接入说明见 awslabs/aws-documentation-mcp-server。",
        "en": "Connect agents to AWS documentation tools and retrieve service guidance. See awslabs/aws-documentation-mcp-server in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/mcp/blob/fc501f60204cf8d34a156ce11fb45df83bd6e22f/README.md#L595"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/mcp/commit/fc501f60204cf8d34a156ce11fb45df83bd6e22f",
        "occurred_at": "2026-12-30T08:30:26Z",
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
        "url": "https://github.com/awslabs/mcp/blob/fc501f60204cf8d34a156ce11fb45df83bd6e22f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/mcp/blob/fc501f60204cf8d34a156ce11fb45df83bd6e22f/README.md#L595"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/mcp"
      }
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "mcp-server"
      ],
      "capabilities": [
        "connect-agents-aws-documentation-tools-retrieve-service-guidance",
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
    "full_name": "awslabs/mcp",
    "repo_node_id": "R_kgDOOMICbA",
    "stargazers_count": 10085,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/mcp"
  }
}
```

</details>
