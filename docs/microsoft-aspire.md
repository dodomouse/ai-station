# aspire

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/aspire](https://github.com/microsoft/aspire)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 6503 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

用代码声明应用依赖，启动服务并观察运行状态。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/aspire/blob/98887d45c0d678a80bb879a6d37f7759c836ee9c/README.md)了解命令行、JS/TS接口。
- **输入与输出**　源代码 → 运行指标

### 环境要求

示例使用 Aspire + TypeScript。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`apphost.ts`](https://github.com/microsoft/aspire/blob/98887d45c0d678a80bb879a6d37f7759c836ee9c/README.md#L39) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/aspire) 在 2026-12-30T14:29:26Z 记录了 6503 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T13:33:18Z · commit](https://github.com/microsoft/aspire/commit/98887d45c0d678a80bb879a6d37f7759c836ee9c)。

本次为文档复核，未安装或运行上游项目。

## English

Describe application dependencies in code and observe running services.

### Features

- [Upstream reference](https://github.com/microsoft/aspire/blob/98887d45c0d678a80bb879a6d37f7759c836ee9c/README.md) · CLI, JS/TS SDK
- **Inputs and outputs**　code → metrics

### Requirements

The example uses Aspire + TypeScript.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`apphost.ts`](https://github.com/microsoft/aspire/blob/98887d45c0d678a80bb879a6d37f7759c836ee9c/README.md#L39) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/aspire) recorded 6503 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T13:33:18Z](https://github.com/microsoft/aspire/commit/98887d45c0d678a80bb879a6d37f7759c836ee9c).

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
    "id": "microsoft-aspire",
    "name": "aspire",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/aspire",
    "repo_node_id": "R_kgDOKYQzfQ",
    "category": "operations",
    "summary": {
      "zh-CN": "用代码声明应用依赖，启动服务并观察运行状态。",
      "en": "Describe application dependencies in code and observe running services."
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
        "zh-CN": "用代码声明应用依赖，启动服务并观察运行状态。上游示例或接入说明见 apphost.ts。",
        "en": "Describe application dependencies in code and observe running services. See apphost.ts in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/aspire/blob/98887d45c0d678a80bb879a6d37f7759c836ee9c/README.md#L39"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/aspire/commit/98887d45c0d678a80bb879a6d37f7759c836ee9c",
        "occurred_at": "2026-12-30T13:33:18Z",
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
        "url": "https://github.com/microsoft/aspire/blob/98887d45c0d678a80bb879a6d37f7759c836ee9c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/aspire/blob/98887d45c0d678a80bb879a6d37f7759c836ee9c/README.md#L39"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/aspire"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli",
        "js-ts-sdk"
      ],
      "capabilities": [
        "describe-application-dependencies-code-observe-running-services",
        "environment-automation"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/aspire",
    "repo_node_id": "R_kgDOKYQzfQ",
    "stargazers_count": 6503,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/aspire"
  }
}
```

</details>
