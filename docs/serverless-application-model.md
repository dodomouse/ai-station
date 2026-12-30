# serverless-application-model

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/serverless-application-model](https://github.com/aws/serverless-application-model)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 9593 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

解析 SAM 无服务器资源定义，转换为 CloudFormation 资源。

### 主要功能

- 可从[上游文档](https://github.com/aws/serverless-application-model/blob/790229def92a0f7a5c7c5e06db601f6a2858755a/README.md)了解Python接口。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Python + AWS SAM。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`AWS::Serverless-2016-10-31`](https://github.com/aws/serverless-application-model/blob/790229def92a0f7a5c7c5e06db601f6a2858755a/README.md#L11) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/serverless-application-model) 在 2026-12-30T14:29:18Z 记录了 9593 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-14T22:39:52Z · commit](https://github.com/aws/serverless-application-model/commit/790229def92a0f7a5c7c5e06db601f6a2858755a)。

本次为文档复核，未安装或运行上游项目。

## English

Transform SAM serverless resource declarations into CloudFormation resources.

### Features

- [Upstream reference](https://github.com/aws/serverless-application-model/blob/790229def92a0f7a5c7c5e06db601f6a2858755a/README.md) · Python SDK
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Python + AWS SAM.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`AWS::Serverless-2016-10-31`](https://github.com/aws/serverless-application-model/blob/790229def92a0f7a5c7c5e06db601f6a2858755a/README.md#L11) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/serverless-application-model) recorded 9593 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-14T22:39:52Z](https://github.com/aws/serverless-application-model/commit/790229def92a0f7a5c7c5e06db601f6a2858755a).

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
    "id": "serverless-application-model",
    "name": "serverless-application-model",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/serverless-application-model",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MDUzMDg1NA==",
    "category": "development",
    "summary": {
      "zh-CN": "解析 SAM 无服务器资源定义，转换为 CloudFormation 资源。",
      "en": "Transform SAM serverless resource declarations into CloudFormation resources."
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
        "zh-CN": "解析 SAM 无服务器资源定义，转换为 CloudFormation 资源。上游示例或接入说明见 AWS::Serverless-2016-10-31。",
        "en": "Transform SAM serverless resource declarations into CloudFormation resources. See AWS::Serverless-2016-10-31 in the upstream reference."
      },
      "source_url": "https://github.com/aws/serverless-application-model/blob/790229def92a0f7a5c7c5e06db601f6a2858755a/README.md#L11"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/serverless-application-model/commit/790229def92a0f7a5c7c5e06db601f6a2858755a",
        "occurred_at": "2026-12-14T22:39:52Z",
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
        "url": "https://github.com/aws/serverless-application-model/blob/790229def92a0f7a5c7c5e06db601f6a2858755a/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/serverless-application-model/blob/790229def92a0f7a5c7c5e06db601f6a2858755a/README.md#L11"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/serverless-application-model"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "transform-sam-serverless-resource-declarations-cloudformation-resources",
        "software-integration"
      ],
      "inputs": [
        "json-yaml"
      ],
      "outputs": [
        "json-yaml"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "aws/serverless-application-model",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MDUzMDg1NA==",
    "stargazers_count": 9593,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/serverless-application-model"
  }
}
```

</details>
