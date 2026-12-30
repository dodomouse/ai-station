# work-iq

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/work-iq](https://github.com/microsoft/work-iq)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 1092 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

从终端或 MCP 客户端查询工作上下文，汇总授权范围内的组织信息。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/work-iq/blob/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86/README.md)了解命令行、MCP服务。
- **输入与输出**　自然语言指令 → 文本

### 环境要求

示例使用 Node.js + Microsoft 365。

### 使用限制

客户端需要支持相应传输方式。连接服务后，实际可用的操作还受账户权限限制。

### 开始使用

1. 参照 [`npm install -g @microsoft/workiq`](https://github.com/microsoft/work-iq/blob/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86/README.md#L89) 核对所需文件和配置。
2. 在客户端检查工具列表，先用只读请求验证返回字段。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/work-iq) 在 2026-12-30T14:30:54Z 记录了 1092 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-12T13:31:04Z · commit](https://github.com/microsoft/work-iq/commit/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86)。

本次为文档复核，未安装或运行上游项目。

## English

Query workplace context through CLI or MCP and summarize authorized organizational information.

### Features

- [Upstream reference](https://github.com/microsoft/work-iq/blob/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86/README.md) · CLI, MCP server
- **Inputs and outputs**　prompts → text

### Requirements

The example uses Node.js + Microsoft 365.

### Limitations

Match the client transport to the server. Account permissions limit which operations can run.

### Getting started

1. Open the upstream instructions at [`npm install -g @microsoft/workiq`](https://github.com/microsoft/work-iq/blob/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86/README.md#L89) and check the settings for that revision.
2. Inspect the client tool list and verify the response fields with a read-only request.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/work-iq) recorded 1092 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-12T13:31:04Z](https://github.com/microsoft/work-iq/commit/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86).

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
    "id": "work-iq",
    "name": "work-iq",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/work-iq",
    "repo_node_id": "R_kgDOQ92O1w",
    "category": "automation",
    "summary": {
      "zh-CN": "从终端或 MCP 客户端查询工作上下文，汇总授权范围内的组织信息。",
      "en": "Query workplace context through CLI or MCP and summarize authorized organizational information."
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
        "zh-CN": "从终端或 MCP 客户端查询工作上下文，汇总授权范围内的组织信息。上游示例或接入说明见 npm install -g @microsoft/workiq。",
        "en": "Query workplace context through CLI or MCP and summarize authorized organizational information. See npm install -g @microsoft/workiq in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/work-iq/blob/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86/README.md#L89"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/work-iq/commit/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86",
        "occurred_at": "2026-12-12T13:31:04Z",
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
        "url": "https://github.com/microsoft/work-iq/blob/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/work-iq/blob/1f97b1a2aabf8c8d667a1d3987c0726c0cdc3e86/README.md#L89"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/work-iq"
      }
    ],
    "ai_profile": {
      "subdomain": "mcp-servers-bridges",
      "interfaces": [
        "cli",
        "mcp-server"
      ],
      "capabilities": [
        "query-workplace-context-through-cli-or-mcp-summarize-authorized-organizatio",
        "mcp-tool-invocation"
      ],
      "inputs": [
        "natural-language-prompt"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "npm install -g @microsoft/workiq"
    }
  },
  "snapshot": {
    "full_name": "microsoft/work-iq",
    "repo_node_id": "R_kgDOQ92O1w",
    "stargazers_count": 1092,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/work-iq"
  }
}
```

</details>
