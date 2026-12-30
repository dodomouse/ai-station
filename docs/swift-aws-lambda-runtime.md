# swift-aws-lambda-runtime

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[awslabs/swift-aws-lambda-runtime](https://github.com/awslabs/swift-aws-lambda-runtime)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1239 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

在 Swift 中注册 Lambda 事件处理器，解析请求并编码响应。

### 主要功能

- 可从[上游文档](https://github.com/awslabs/swift-aws-lambda-runtime/blob/838ef1fccb99dfd05060d947e9ba98f9d94920f4/readme.md)了解技术资料。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Swift + AWS Lambda Runtime。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`import AWSLambdaRuntime`](https://github.com/awslabs/swift-aws-lambda-runtime/blob/838ef1fccb99dfd05060d947e9ba98f9d94920f4/readme.md#L50) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/awslabs/swift-aws-lambda-runtime) 在 2026-12-30T14:29:18Z 记录了 1239 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T16:18:55Z · commit](https://github.com/awslabs/swift-aws-lambda-runtime/commit/838ef1fccb99dfd05060d947e9ba98f9d94920f4)。

本次为文档复核，未安装或运行上游项目。

## English

Register Swift Lambda handlers and decode and respond to events.

### Features

- [Upstream reference](https://github.com/awslabs/swift-aws-lambda-runtime/blob/838ef1fccb99dfd05060d947e9ba98f9d94920f4/readme.md) · documentation
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Swift + AWS Lambda Runtime.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`import AWSLambdaRuntime`](https://github.com/awslabs/swift-aws-lambda-runtime/blob/838ef1fccb99dfd05060d947e9ba98f9d94920f4/readme.md#L50) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/awslabs/swift-aws-lambda-runtime) recorded 1239 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-16T16:18:55Z](https://github.com/awslabs/swift-aws-lambda-runtime/commit/838ef1fccb99dfd05060d947e9ba98f9d94920f4).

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
    "id": "swift-aws-lambda-runtime",
    "name": "swift-aws-lambda-runtime",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "awslabs/swift-aws-lambda-runtime",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDQ3Mjg3Njg=",
    "category": "development",
    "summary": {
      "zh-CN": "在 Swift 中注册 Lambda 事件处理器，解析请求并编码响应。",
      "en": "Register Swift Lambda handlers and decode and respond to events."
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
        "zh-CN": "在 Swift 中注册 Lambda 事件处理器，解析请求并编码响应。上游示例或接入说明见 import AWSLambdaRuntime。",
        "en": "Register Swift Lambda handlers and decode and respond to events. See import AWSLambdaRuntime in the upstream reference."
      },
      "source_url": "https://github.com/awslabs/swift-aws-lambda-runtime/blob/838ef1fccb99dfd05060d947e9ba98f9d94920f4/readme.md#L50"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/awslabs/swift-aws-lambda-runtime/commit/838ef1fccb99dfd05060d947e9ba98f9d94920f4",
        "occurred_at": "2026-12-16T16:18:55Z",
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
        "url": "https://github.com/awslabs/swift-aws-lambda-runtime/blob/838ef1fccb99dfd05060d947e9ba98f9d94920f4/readme.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/awslabs/swift-aws-lambda-runtime/blob/838ef1fccb99dfd05060d947e9ba98f9d94920f4/readme.md#L50"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/awslabs/swift-aws-lambda-runtime"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "register-swift-lambda-handlers-decode-respond-events",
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
    "full_name": "awslabs/swift-aws-lambda-runtime",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNDQ3Mjg3Njg=",
    "stargazers_count": 1239,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/awslabs/swift-aws-lambda-runtime"
  }
}
```

</details>
