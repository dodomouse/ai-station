# AWS CLI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-cli](https://github.com/aws/aws-cli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 17438 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

从终端调用 AWS 服务，按查询表达式提取 S3 对象键与大小。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-cli/blob/391d135f3a3399a8297488db1d40dcbcf305f7d9/README.rst)了解命令行。
- **输入与输出**　文本 → JSON/YAML

### 环境要求

示例使用 AWS CLI + AWS credentials。

### 使用限制

访问真实 AWS 服务需要凭据、区域和对应权限。请求可能产生费用。

### 开始使用

1. 参照 [`aws s3api list-objects --bucket b --query Contents[].[Key,Size]`](https://github.com/aws/aws-cli/blob/391d135f3a3399a8297488db1d40dcbcf305f7d9/README.rst#L362) 核对所需文件和配置。
2. 用测试账户执行只读请求，检查响应字段与分页信息。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-cli) 在 2026-12-30T14:29:18Z 记录了 17438 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T23:20:43Z · commit](https://github.com/aws/aws-cli/commit/391d135f3a3399a8297488db1d40dcbcf305f7d9)。

本次为文档复核，未安装或运行上游项目。

## English

Call AWS services from the terminal and project S3 keys and sizes with query expressions.

### Features

- [Upstream reference](https://github.com/aws/aws-cli/blob/391d135f3a3399a8297488db1d40dcbcf305f7d9/README.rst) · CLI
- **Inputs and outputs**　text → JSON/YAML

### Requirements

The example uses AWS CLI + AWS credentials.

### Limitations

Live AWS calls need credentials, a region and service permissions. Requests can incur charges.

### Getting started

1. Open the upstream instructions at [`aws s3api list-objects --bucket b --query Contents[].[Key,Size]`](https://github.com/aws/aws-cli/blob/391d135f3a3399a8297488db1d40dcbcf305f7d9/README.rst#L362) and check the settings for that revision.
2. Use a test account for a read-only request and inspect the response fields and pagination.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-cli) recorded 17438 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T23:20:43Z](https://github.com/aws/aws-cli/commit/391d135f3a3399a8297488db1d40dcbcf305f7d9).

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
    "id": "aws-cli",
    "name": "AWS CLI",
    "aliases": {
      "zh-CN": [],
      "en": [
        "aws-cli"
      ]
    },
    "repository": "aws/aws-cli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NzgwNzY3",
    "category": "operations",
    "summary": {
      "zh-CN": "从终端调用 AWS 服务，按查询表达式提取 S3 对象键与大小。",
      "en": "Call AWS services from the terminal and project S3 keys and sizes with query expressions."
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
        "zh-CN": "从终端调用 AWS 服务，按查询表达式提取 S3 对象键与大小。上游示例或接入说明见 aws s3api list-objects --bucket b --query Contents[].[Key,Size]。",
        "en": "Call AWS services from the terminal and project S3 keys and sizes with query expressions. See aws s3api list-objects --bucket b --query Contents[].[Key,Size] in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-cli/blob/391d135f3a3399a8297488db1d40dcbcf305f7d9/README.rst#L362"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-cli/commit/391d135f3a3399a8297488db1d40dcbcf305f7d9",
        "occurred_at": "2026-12-29T23:20:43Z",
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
        "url": "https://github.com/aws/aws-cli/blob/391d135f3a3399a8297488db1d40dcbcf305f7d9/README.rst"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-cli/blob/391d135f3a3399a8297488db1d40dcbcf305f7d9/README.rst#L362"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-cli"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "call-aws-services-terminal-project-s3-keys-sizes-query-expressions",
        "aws-service-integration"
      ],
      "inputs": [
        "text"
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
      "callable_entrypoint": "aws s3api list-objects --bucket b --query Contents[].[Key,Size]"
    }
  },
  "snapshot": {
    "full_name": "aws/aws-cli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk2NzgwNzY3",
    "stargazers_count": 17438,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-cli"
  }
}
```

</details>
