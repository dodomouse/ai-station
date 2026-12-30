# AWS SDK for PHP

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-sdk-php](https://github.com/aws/aws-sdk-php)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 6210 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在 PHP 应用中配置 AWS 客户端，查询 S3 存储桶和对象。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-sdk-php/blob/52ee89b4d34f4340e163bcc96f7346c8b91385e8/README.md)了解技术资料。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 PHP + Composer。

### 使用限制

访问真实 AWS 服务需要凭据、区域和对应权限。请求可能产生费用。

### 开始使用

1. 参照 [`composer require aws/aws-sdk-php`](https://github.com/aws/aws-sdk-php/blob/52ee89b4d34f4340e163bcc96f7346c8b91385e8/README.md#L37) 核对所需文件和配置。
2. 用测试账户执行只读请求，检查响应字段与分页信息。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-sdk-php) 在 2026-12-30T14:29:18Z 记录了 6210 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T21:18:19Z · commit](https://github.com/aws/aws-sdk-php/commit/52ee89b4d34f4340e163bcc96f7346c8b91385e8)。

本次为文档复核，未安装或运行上游项目。

## English

Configure AWS clients in PHP and query S3 buckets and objects.

### Features

- [Upstream reference](https://github.com/aws/aws-sdk-php/blob/52ee89b4d34f4340e163bcc96f7346c8b91385e8/README.md) · documentation
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses PHP + Composer.

### Limitations

Live AWS calls need credentials, a region and service permissions. Requests can incur charges.

### Getting started

1. Open the upstream instructions at [`composer require aws/aws-sdk-php`](https://github.com/aws/aws-sdk-php/blob/52ee89b4d34f4340e163bcc96f7346c8b91385e8/README.md#L37) and check the settings for that revision.
2. Use a test account for a read-only request and inspect the response fields and pagination.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-sdk-php) recorded 6210 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T21:18:19Z](https://github.com/aws/aws-sdk-php/commit/52ee89b4d34f4340e163bcc96f7346c8b91385e8).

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
    "id": "aws-sdk-php",
    "name": "AWS SDK for PHP",
    "aliases": {
      "zh-CN": [],
      "en": [
        "aws-sdk-php"
      ]
    },
    "repository": "aws/aws-sdk-php",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MjY5MDEz",
    "category": "development",
    "summary": {
      "zh-CN": "在 PHP 应用中配置 AWS 客户端，查询 S3 存储桶和对象。",
      "en": "Configure AWS clients in PHP and query S3 buckets and objects."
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
        "zh-CN": "在 PHP 应用中配置 AWS 客户端，查询 S3 存储桶和对象。上游示例或接入说明见 composer require aws/aws-sdk-php。",
        "en": "Configure AWS clients in PHP and query S3 buckets and objects. See composer require aws/aws-sdk-php in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-sdk-php/blob/52ee89b4d34f4340e163bcc96f7346c8b91385e8/README.md#L37"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-sdk-php/commit/52ee89b4d34f4340e163bcc96f7346c8b91385e8",
        "occurred_at": "2026-12-29T21:18:19Z",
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
        "url": "https://github.com/aws/aws-sdk-php/blob/52ee89b4d34f4340e163bcc96f7346c8b91385e8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-sdk-php/blob/52ee89b4d34f4340e163bcc96f7346c8b91385e8/README.md#L37"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-sdk-php"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "configure-aws-clients-php-query-s3-buckets-objects",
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
    "full_name": "aws/aws-sdk-php",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2MjY5MDEz",
    "stargazers_count": 6210,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-sdk-php"
  }
}
```

</details>
