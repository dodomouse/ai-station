# Google MCP

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/mcp](https://github.com/google/mcp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 4811 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

用 ADK 示例连接远程 MCP 服务，联合查询地图与 BigQuery 数据。

### 主要功能

- 可从[上游文档](https://github.com/google/mcp/blob/76a6728fd4ffca8831c446d50ccc6262e2505fbb/README.md)了解技术资料、MCP服务。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Google ADK + Google Cloud。

### 使用限制

客户端需要支持相应传输方式。连接服务后，实际可用的操作还受账户权限限制。

### 开始使用

1. 参照 [`examples/launchmybakery`](https://github.com/google/mcp/blob/76a6728fd4ffca8831c446d50ccc6262e2505fbb/README.md#L53) 核对所需文件和配置。
2. 在客户端检查工具列表，先用只读请求验证返回字段。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/mcp) 在 2026-12-30T14:29:23Z 记录了 4811 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-19T03:26:31Z · commit](https://github.com/google/mcp/commit/76a6728fd4ffca8831c446d50ccc6262e2505fbb)。

本次为文档复核，未安装或运行上游项目。

## English

Connect remote MCP services in ADK and combine Maps and BigQuery results.

### Features

- [Upstream reference](https://github.com/google/mcp/blob/76a6728fd4ffca8831c446d50ccc6262e2505fbb/README.md) · documentation, MCP server
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Google ADK + Google Cloud.

### Limitations

Match the client transport to the server. Account permissions limit which operations can run.

### Getting started

1. Open the upstream instructions at [`examples/launchmybakery`](https://github.com/google/mcp/blob/76a6728fd4ffca8831c446d50ccc6262e2505fbb/README.md#L53) and check the settings for that revision.
2. Inspect the client tool list and verify the response fields with a read-only request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/mcp) recorded 4811 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-19T03:26:31Z](https://github.com/google/mcp/commit/76a6728fd4ffca8831c446d50ccc6262e2505fbb).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "google-mcp",
    "name": "Google MCP",
    "aliases": {
      "zh-CN": [],
      "en": [
        "mcp"
      ]
    },
    "repository": "google/mcp",
    "repo_node_id": "R_kgDOQjW6Kg",
    "category": "automation",
    "summary": {
      "zh-CN": "用 ADK 示例连接远程 MCP 服务，联合查询地图与 BigQuery 数据。",
      "en": "Connect remote MCP services in ADK and combine Maps and BigQuery results."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "用 ADK 示例连接远程 MCP 服务，联合查询地图与 BigQuery 数据。上游示例或接入说明见 examples/launchmybakery。",
        "en": "Connect remote MCP services in ADK and combine Maps and BigQuery results. See examples/launchmybakery in the upstream reference."
      },
      "source_url": "https://github.com/google/mcp/blob/76a6728fd4ffca8831c446d50ccc6262e2505fbb/README.md#L53"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/mcp/commit/76a6728fd4ffca8831c446d50ccc6262e2505fbb",
        "occurred_at": "2026-12-19T03:26:31Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/mcp/blob/76a6728fd4ffca8831c446d50ccc6262e2505fbb/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/mcp/blob/76a6728fd4ffca8831c446d50ccc6262e2505fbb/README.md#L53"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/mcp"
      }
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "documentation-book",
        "mcp-server"
      ],
      "capabilities": [
        "connect-remote-mcp-services-adk-combine-maps-bigquery-results",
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
    "full_name": "google/mcp",
    "repo_node_id": "R_kgDOQjW6Kg",
    "stargazers_count": 4811,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/mcp"
  }
}
```

</details>
