# aws-lambda-go

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-lambda-go](https://github.com/aws/aws-lambda-go)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3804 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

把 Go 函数注册为 Lambda 处理器，解析事件并返回响应。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-lambda-go/blob/41118539f90fa1989458560031d82a16b3686722/README.md)了解Go接口。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Go + AWS Lambda。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`lambda.Start(hello)`](https://github.com/aws/aws-lambda-go/blob/41118539f90fa1989458560031d82a16b3686722/README.md#L28) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-lambda-go) 在 2026-12-30T14:29:18Z 记录了 3804 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-07T11:46:27Z · commit](https://github.com/aws/aws-lambda-go/commit/41118539f90fa1989458560031d82a16b3686722)。

本次为文档复核，未安装或运行上游项目。

## English

Register Go functions as Lambda handlers and return event responses.

### Features

- [Upstream reference](https://github.com/aws/aws-lambda-go/blob/41118539f90fa1989458560031d82a16b3686722/README.md) · Go SDK
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Go + AWS Lambda.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`lambda.Start(hello)`](https://github.com/aws/aws-lambda-go/blob/41118539f90fa1989458560031d82a16b3686722/README.md#L28) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-lambda-go) recorded 3804 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-07T11:46:27Z](https://github.com/aws/aws-lambda-go/commit/41118539f90fa1989458560031d82a16b3686722).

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
    "id": "aws-lambda-go",
    "name": "aws-lambda-go",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-lambda-go",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDc2MDA4MzA=",
    "category": "development",
    "summary": {
      "zh-CN": "把 Go 函数注册为 Lambda 处理器，解析事件并返回响应。",
      "en": "Register Go functions as Lambda handlers and return event responses."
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
        "zh-CN": "把 Go 函数注册为 Lambda 处理器，解析事件并返回响应。上游示例或接入说明见 lambda.Start(hello)。",
        "en": "Register Go functions as Lambda handlers and return event responses. See lambda.Start(hello) in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-lambda-go/blob/41118539f90fa1989458560031d82a16b3686722/README.md#L28"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-lambda-go/commit/41118539f90fa1989458560031d82a16b3686722",
        "occurred_at": "2026-10-07T11:46:27Z",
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
        "url": "https://github.com/aws/aws-lambda-go/blob/41118539f90fa1989458560031d82a16b3686722/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-lambda-go/blob/41118539f90fa1989458560031d82a16b3686722/README.md#L28"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-lambda-go"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "register-go-functions-lambda-handlers-return-event-responses",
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
    "full_name": "aws/aws-lambda-go",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDc2MDA4MzA=",
    "stargazers_count": 3804,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-lambda-go"
  }
}
```

</details>
