# pg_durable

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/pg_durable](https://github.com/microsoft/pg_durable)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 自动化 / Automation |
| 状态 / Status | 已收录 / Included |
| Star | 2883 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在 PostgreSQL 内启动持久工作流，保存 SQL 步骤的执行进度。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/pg_durable/blob/9d03fa746011a4ab2df9cda8f715593ac2fc4e72/README.md)了解技术资料。
- **输入与输出**　表格数据 → 表格数据

### 环境要求

示例使用 PostgreSQL + pg_durable。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`SELECT df.start(`](https://github.com/microsoft/pg_durable/blob/9d03fa746011a4ab2df9cda8f715593ac2fc4e72/README.md#L98) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/pg_durable) 在 2026-12-30T14:30:51Z 记录了 2883 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:20:02Z · commit](https://github.com/microsoft/pg_durable/commit/9d03fa746011a4ab2df9cda8f715593ac2fc4e72)。

本次为文档复核，未安装或运行上游项目。

## English

Start durable workflows inside PostgreSQL and persist SQL step progress.

### Features

- [Upstream reference](https://github.com/microsoft/pg_durable/blob/9d03fa746011a4ab2df9cda8f715593ac2fc4e72/README.md) · documentation
- **Inputs and outputs**　tables → tables

### Requirements

The example uses PostgreSQL + pg_durable.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`SELECT df.start(`](https://github.com/microsoft/pg_durable/blob/9d03fa746011a4ab2df9cda8f715593ac2fc4e72/README.md#L98) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/pg_durable) recorded 2883 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:20:02Z](https://github.com/microsoft/pg_durable/commit/9d03fa746011a4ab2df9cda8f715593ac2fc4e72).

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
    "id": "pg-durable",
    "name": "pg_durable",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/pg_durable",
    "repo_node_id": "R_kgDORPvt5w",
    "category": "automation",
    "summary": {
      "zh-CN": "在 PostgreSQL 内启动持久工作流，保存 SQL 步骤的执行进度。",
      "en": "Start durable workflows inside PostgreSQL and persist SQL step progress."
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
        "zh-CN": "在 PostgreSQL 内启动持久工作流，保存 SQL 步骤的执行进度。上游示例或接入说明见 SELECT df.start(。",
        "en": "Start durable workflows inside PostgreSQL and persist SQL step progress. See SELECT df.start( in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/pg_durable/blob/9d03fa746011a4ab2df9cda8f715593ac2fc4e72/README.md#L98"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/pg_durable/commit/9d03fa746011a4ab2df9cda8f715593ac2fc4e72",
        "occurred_at": "2026-12-30T14:20:02Z",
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
        "url": "https://github.com/microsoft/pg_durable/blob/9d03fa746011a4ab2df9cda8f715593ac2fc4e72/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/pg_durable/blob/9d03fa746011a4ab2df9cda8f715593ac2fc4e72/README.md#L98"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/pg_durable"
      }
    ],
    "ai_profile": {
      "subdomain": "workflow-scheduling-iot",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "start-durable-workflows-inside-postgresql-persist-sql-step-progress",
        "environment-automation"
      ],
      "inputs": [
        "sql-tabular-data"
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
    "full_name": "microsoft/pg_durable",
    "repo_node_id": "R_kgDORPvt5w",
    "stargazers_count": 2883,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/pg_durable"
  }
}
```

</details>
