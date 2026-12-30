# AWS SDK for JavaScript v3

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-sdk-js-v3](https://github.com/aws/aws-sdk-js-v3)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3690 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在 JavaScript 中按需加载服务模块，分页查询 DynamoDB 表。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-sdk-js-v3/blob/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6/README.md)了解JS/TS接口。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Node.js + AWS SDK v3。

### 使用限制

访问真实 AWS 服务需要凭据、区域和对应权限。请求可能产生费用。

### 开始使用

1. 参照 [`new ListTablesCommand({})`](https://github.com/aws/aws-sdk-js-v3/blob/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6/README.md#L71) 核对所需文件和配置。
2. 用测试账户执行只读请求，检查响应字段与分页信息。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-sdk-js-v3) 在 2026-12-30T14:29:18Z 记录了 3690 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:22:43Z · commit](https://github.com/aws/aws-sdk-js-v3/commit/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6)。

本次为文档复核，未安装或运行上游项目。

## English

Load modular JavaScript service clients and paginate DynamoDB table listings.

### Features

- [Upstream reference](https://github.com/aws/aws-sdk-js-v3/blob/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6/README.md) · JS/TS SDK
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Node.js + AWS SDK v3.

### Limitations

Live AWS calls need credentials, a region and service permissions. Requests can incur charges.

### Getting started

1. Open the upstream instructions at [`new ListTablesCommand({})`](https://github.com/aws/aws-sdk-js-v3/blob/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6/README.md#L71) and check the settings for that revision.
2. Use a test account for a read-only request and inspect the response fields and pagination.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-sdk-js-v3) recorded 3690 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:22:43Z](https://github.com/aws/aws-sdk-js-v3/commit/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6).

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
    "id": "aws-sdk-js-v3",
    "name": "AWS SDK for JavaScript v3",
    "aliases": {
      "zh-CN": [],
      "en": [
        "aws-sdk-js-v3"
      ]
    },
    "repository": "aws/aws-sdk-js-v3",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NzIyODA5MA==",
    "category": "development",
    "summary": {
      "zh-CN": "在 JavaScript 中按需加载服务模块，分页查询 DynamoDB 表。",
      "en": "Load modular JavaScript service clients and paginate DynamoDB table listings."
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
        "zh-CN": "在 JavaScript 中按需加载服务模块，分页查询 DynamoDB 表。上游示例或接入说明见 new ListTablesCommand({})。",
        "en": "Load modular JavaScript service clients and paginate DynamoDB table listings. See new ListTablesCommand({}) in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-sdk-js-v3/blob/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6/README.md#L71"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-sdk-js-v3/commit/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6",
        "occurred_at": "2026-12-30T14:22:43Z",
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
        "url": "https://github.com/aws/aws-sdk-js-v3/blob/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-sdk-js-v3/blob/04ce90c5a52f226da99bbdb6bc5885362bf1c3d6/README.md#L71"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-sdk-js-v3"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "js-ts-sdk"
      ],
      "capabilities": [
        "load-modular-javascript-service-clients-paginate-dynamodb-table-listings",
        "aws-service-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [
        "online-service-dependent"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/aws-sdk-js-v3",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk4NzIyODA5MA==",
    "stargazers_count": 3690,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-sdk-js-v3"
  }
}
```

</details>
