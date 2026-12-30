# AWS SDK for Java v2

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-sdk-java-v2](https://github.com/aws/aws-sdk-java-v2)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2637 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

通过 Maven 引入 AWS 服务组件，用 Java 构造请求并读取响应。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-sdk-java-v2/blob/7640e351db998006e39a858410d9fa9f79fdf53f/README.md)了解技术资料。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Java + Maven。

### 使用限制

访问真实 AWS 服务需要凭据、区域和对应权限。请求可能产生费用。

### 开始使用

1. 参照 [`Sample Code`](https://github.com/aws/aws-sdk-java-v2/blob/7640e351db998006e39a858410d9fa9f79fdf53f/README.md#L18) 核对所需文件和配置。
2. 用测试账户执行只读请求，检查响应字段与分页信息。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-sdk-java-v2) 在 2026-12-30T14:29:18Z 记录了 2637 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T00:47:12Z · commit](https://github.com/aws/aws-sdk-java-v2/commit/7640e351db998006e39a858410d9fa9f79fdf53f)。

本次为文档复核，未安装或运行上游项目。

## English

Import AWS service modules with Maven and handle typed requests and responses in Java.

### Features

- [Upstream reference](https://github.com/aws/aws-sdk-java-v2/blob/7640e351db998006e39a858410d9fa9f79fdf53f/README.md) · documentation
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Java + Maven.

### Limitations

Live AWS calls need credentials, a region and service permissions. Requests can incur charges.

### Getting started

1. Open the upstream instructions at [`Sample Code`](https://github.com/aws/aws-sdk-java-v2/blob/7640e351db998006e39a858410d9fa9f79fdf53f/README.md#L18) and check the settings for that revision.
2. Use a test account for a read-only request and inspect the response fields and pagination.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-sdk-java-v2) recorded 2637 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T00:47:12Z](https://github.com/aws/aws-sdk-java-v2/commit/7640e351db998006e39a858410d9fa9f79fdf53f).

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
    "id": "aws-sdk-java-v2",
    "name": "AWS SDK for Java v2",
    "aliases": {
      "zh-CN": [],
      "en": [
        "aws-sdk-java-v2"
      ]
    },
    "repository": "aws/aws-sdk-java-v2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NTI0Nzk1OQ==",
    "category": "development",
    "summary": {
      "zh-CN": "通过 Maven 引入 AWS 服务组件，用 Java 构造请求并读取响应。",
      "en": "Import AWS service modules with Maven and handle typed requests and responses in Java."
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
        "zh-CN": "通过 Maven 引入 AWS 服务组件，用 Java 构造请求并读取响应。上游示例或接入说明见 Sample Code。",
        "en": "Import AWS service modules with Maven and handle typed requests and responses in Java. See Sample Code in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-sdk-java-v2/blob/7640e351db998006e39a858410d9fa9f79fdf53f/README.md#L18"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-sdk-java-v2/commit/7640e351db998006e39a858410d9fa9f79fdf53f",
        "occurred_at": "2026-12-30T00:47:12Z",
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
        "url": "https://github.com/aws/aws-sdk-java-v2/blob/7640e351db998006e39a858410d9fa9f79fdf53f/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-sdk-java-v2/blob/7640e351db998006e39a858410d9fa9f79fdf53f/README.md#L18"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-sdk-java-v2"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "import-aws-service-modules-maven-handle-typed-requests-responses-java",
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
    "full_name": "aws/aws-sdk-java-v2",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5NTI0Nzk1OQ==",
    "stargazers_count": 2637,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-sdk-java-v2"
  }
}
```

</details>
