# AWS SDK for Go v2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-sdk-go-v2](https://github.com/aws/aws-sdk-go-v2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3703 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

从 Go 配置创建 DynamoDB 客户端，调用接口枚举表名。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-sdk-go-v2/blob/073a397aeea0e1705810622eedcc84aec76297ac/README.md)了解Go接口。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Go ≥ 1.25 + AWS SDK v2。

### 使用限制

访问真实 AWS 服务需要凭据、区域和对应权限。请求可能产生费用。

### 开始使用

1. 参照 [`dynamodb.NewFromConfig(cfg)`](https://github.com/aws/aws-sdk-go-v2/blob/073a397aeea0e1705810622eedcc84aec76297ac/README.md#L78) 核对所需文件和配置。
2. 用测试账户执行只读请求，检查响应字段与分页信息。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-sdk-go-v2) 在 2026-12-30T14:29:18Z 记录了 3703 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T00:08:28Z · commit](https://github.com/aws/aws-sdk-go-v2/commit/073a397aeea0e1705810622eedcc84aec76297ac)。

本次为文档复核，未安装或运行上游项目。

## English

Create a DynamoDB client from Go configuration and list table names.

### Features

- [Upstream reference](https://github.com/aws/aws-sdk-go-v2/blob/073a397aeea0e1705810622eedcc84aec76297ac/README.md) · Go SDK
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Go ≥ 1.25 + AWS SDK v2.

### Limitations

Live AWS calls need credentials, a region and service permissions. Requests can incur charges.

### Getting started

1. Open the upstream instructions at [`dynamodb.NewFromConfig(cfg)`](https://github.com/aws/aws-sdk-go-v2/blob/073a397aeea0e1705810622eedcc84aec76297ac/README.md#L78) and check the settings for that revision.
2. Use a test account for a read-only request and inspect the response fields and pagination.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-sdk-go-v2) recorded 3703 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T00:08:28Z](https://github.com/aws/aws-sdk-go-v2/commit/073a397aeea0e1705810622eedcc84aec76297ac).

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
    "id": "aws-sdk-go-v2",
    "name": "AWS SDK for Go v2",
    "aliases": {
      "zh-CN": [],
      "en": [
        "aws-sdk-go-v2"
      ]
    },
    "repository": "aws/aws-sdk-go-v2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NjAwNDM3NQ==",
    "category": "development",
    "summary": {
      "zh-CN": "从 Go 配置创建 DynamoDB 客户端，调用接口枚举表名。",
      "en": "Create a DynamoDB client from Go configuration and list table names."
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
        "zh-CN": "从 Go 配置创建 DynamoDB 客户端，调用接口枚举表名。上游示例或接入说明见 dynamodb.NewFromConfig(cfg)。",
        "en": "Create a DynamoDB client from Go configuration and list table names. See dynamodb.NewFromConfig(cfg) in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-sdk-go-v2/blob/073a397aeea0e1705810622eedcc84aec76297ac/README.md#L78"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-sdk-go-v2/commit/073a397aeea0e1705810622eedcc84aec76297ac",
        "occurred_at": "2026-12-30T00:08:28Z",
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
        "url": "https://github.com/aws/aws-sdk-go-v2/blob/073a397aeea0e1705810622eedcc84aec76297ac/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-sdk-go-v2/blob/073a397aeea0e1705810622eedcc84aec76297ac/README.md#L78"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-sdk-go-v2"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "create-dynamodb-client-go-configuration-list-table-names",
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
    "full_name": "aws/aws-sdk-go-v2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NjAwNDM3NQ==",
    "stargazers_count": 3703,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-sdk-go-v2"
  }
}
```

</details>
