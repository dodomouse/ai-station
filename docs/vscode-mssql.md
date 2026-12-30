# vscode-mssql

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vscode-mssql](https://github.com/microsoft/vscode-mssql)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1935 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在编辑器内连接 SQL Server，运行查询并查看表格结果。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vscode-mssql/blob/bc84f919f345eec3492e88da8bb6938ce35c0669/README.md)了解编辑器扩展。
- **输入与输出**　文本 → 表格数据

### 环境要求

示例使用 VS Code + SQL Server。

### 使用限制

功能取决于编辑器版本和当前工作区配置，扩展还可能需要额外的语言服务。

### 开始使用

1. 参照 [`.sql`](https://github.com/microsoft/vscode-mssql/blob/bc84f919f345eec3492e88da8bb6938ce35c0669/README.md#L83) 核对所需文件和配置。
2. 用示例项目打开工作区，触发一次操作并核对改动或诊断。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vscode-mssql) 在 2026-12-30T14:30:51Z 记录了 1935 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-18T21:24:03Z · commit](https://github.com/microsoft/vscode-mssql/commit/bc84f919f345eec3492e88da8bb6938ce35c0669)。

本次为文档复核，未安装或运行上游项目。

## English

Connect to SQL Server from the editor and display query results.

### Features

- [Upstream reference](https://github.com/microsoft/vscode-mssql/blob/bc84f919f345eec3492e88da8bb6938ce35c0669/README.md) · IDE extension
- **Inputs and outputs**　text → tables

### Requirements

The example uses VS Code + SQL Server.

### Limitations

Features depend on the editor version and workspace settings. Extensions may need additional language services.

### Getting started

1. Open the upstream instructions at [`.sql`](https://github.com/microsoft/vscode-mssql/blob/bc84f919f345eec3492e88da8bb6938ce35c0669/README.md#L83) and check the settings for that revision.
2. Open a sample workspace and inspect the edits or diagnostics from one operation.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vscode-mssql) recorded 1935 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-18T21:24:03Z](https://github.com/microsoft/vscode-mssql/commit/bc84f919f345eec3492e88da8bb6938ce35c0669).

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
    "id": "vscode-mssql",
    "name": "vscode-mssql",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vscode-mssql",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MTk3Mzg1Mw==",
    "category": "development",
    "summary": {
      "zh-CN": "在编辑器内连接 SQL Server，运行查询并查看表格结果。",
      "en": "Connect to SQL Server from the editor and display query results."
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
        "zh-CN": "在编辑器内连接 SQL Server，运行查询并查看表格结果。上游示例或接入说明见 .sql。",
        "en": "Connect to SQL Server from the editor and display query results. See .sql in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vscode-mssql/blob/bc84f919f345eec3492e88da8bb6938ce35c0669/README.md#L83"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vscode-mssql/commit/bc84f919f345eec3492e88da8bb6938ce35c0669",
        "occurred_at": "2026-12-18T21:24:03Z",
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
        "url": "https://github.com/microsoft/vscode-mssql/blob/bc84f919f345eec3492e88da8bb6938ce35c0669/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vscode-mssql/blob/bc84f919f345eec3492e88da8bb6938ce35c0669/README.md#L83"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vscode-mssql"
      }
    ],
    "ai_profile": {
      "subdomain": "coding-agents-ide",
      "interfaces": [
        "ide-plugin"
      ],
      "capabilities": [
        "connect-sql-server-editor-display-query-results",
        "editor-integration"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/vscode-mssql",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MTk3Mzg1Mw==",
    "stargazers_count": 1935,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/vscode-mssql"
  }
}
```

</details>
