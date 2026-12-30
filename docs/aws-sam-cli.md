# AWS SAM CLI

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-sam-cli](https://github.com/aws/aws-sam-cli)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 6734 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

构建并在本地调试无服务器项目，生成 Lambda 部署包。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-sam-cli/blob/262251513b868c0d1200fd9e265c6b536f19ece5/README.md)了解命令行。
- **输入与输出**　JSON/YAML → 二进制文件

### 环境要求

示例使用 AWS SAM CLI + Docker。

### 使用限制

操作受目标环境和账户权限限制，变更配置前先在隔离环境核对影响范围。

### 开始使用

1. 参照 [`sam build`](https://github.com/aws/aws-sam-cli/blob/262251513b868c0d1200fd9e265c6b536f19ece5/README.md#L16) 核对所需文件和配置。
2. 选用测试环境，核对目标和参数后检查实际状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-sam-cli) 在 2026-12-30T14:29:18Z 记录了 6734 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T23:20:40Z · commit](https://github.com/aws/aws-sam-cli/commit/262251513b868c0d1200fd9e265c6b536f19ece5)。

本次为文档复核，未安装或运行上游项目。

## English

Build serverless projects and debug Lambda packages locally.

### Features

- [Upstream reference](https://github.com/aws/aws-sam-cli/blob/262251513b868c0d1200fd9e265c6b536f19ece5/README.md) · CLI
- **Inputs and outputs**　JSON/YAML → binaries

### Requirements

The example uses AWS SAM CLI + Docker.

### Limitations

The target environment and account permissions limit operations. Check the scope in isolation before making changes.

### Getting started

1. Open the upstream instructions at [`sam build`](https://github.com/aws/aws-sam-cli/blob/262251513b868c0d1200fd9e265c6b536f19ece5/README.md#L16) and check the settings for that revision.
2. Use a test environment, verify target and parameters and inspect the resulting state.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-sam-cli) recorded 6734 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T23:20:40Z](https://github.com/aws/aws-sam-cli/commit/262251513b868c0d1200fd9e265c6b536f19ece5).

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
    "id": "aws-sam-cli",
    "name": "AWS SAM CLI",
    "aliases": {
      "zh-CN": [],
      "en": [
        "aws-sam-cli"
      ]
    },
    "repository": "aws/aws-sam-cli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5MjIwNTA4NQ==",
    "category": "operations",
    "summary": {
      "zh-CN": "构建并在本地调试无服务器项目，生成 Lambda 部署包。",
      "en": "Build serverless projects and debug Lambda packages locally."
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
        "zh-CN": "构建并在本地调试无服务器项目，生成 Lambda 部署包。上游示例或接入说明见 sam build。",
        "en": "Build serverless projects and debug Lambda packages locally. See sam build in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-sam-cli/blob/262251513b868c0d1200fd9e265c6b536f19ece5/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-sam-cli/commit/262251513b868c0d1200fd9e265c6b536f19ece5",
        "occurred_at": "2026-12-29T23:20:40Z",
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
        "url": "https://github.com/aws/aws-sam-cli/blob/262251513b868c0d1200fd9e265c6b536f19ece5/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-sam-cli/blob/262251513b868c0d1200fd9e265c6b536f19ece5/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-sam-cli"
      }
    ],
    "ai_profile": {
      "subdomain": "devops-containers-infra",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "build-serverless-projects-debug-lambda-packages-locally",
        "environment-automation"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "sam build"
    }
  },
  "snapshot": {
    "full_name": "aws/aws-sam-cli",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk5MjIwNTA4NQ==",
    "stargazers_count": 6734,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-sam-cli"
  }
}
```

</details>
