# aws-lambda-web-adapter

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[aws/aws-lambda-web-adapter](https://github.com/aws/aws-lambda-web-adapter)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2759 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:31Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:18Z |

## 中文

把 Lambda 调用转发为本地 HTTP 请求，复用现有 Web 应用。

### 主要功能

- 可从[上游文档](https://github.com/aws/aws-lambda-web-adapter/blob/f68b09d49505f6d602adbed41c5f554d282e1f9b/README.md)了解Docker服务、HTTP接口。
- **输入与输出**　JSON/YAML → JSON/YAML

### 环境要求

示例使用 Docker + AWS Lambda。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`AWS_LWA_PORT`](https://github.com/aws/aws-lambda-web-adapter/blob/f68b09d49505f6d602adbed41c5f554d282e1f9b/README.md#L65) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/aws/aws-lambda-web-adapter) 在 2026-12-30T14:29:18Z 记录了 2759 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T22:51:20Z · commit](https://github.com/aws/aws-lambda-web-adapter/commit/f68b09d49505f6d602adbed41c5f554d282e1f9b)。

本次为文档复核，未安装或运行上游项目。

## English

Forward Lambda invocations as local HTTP requests to existing web applications.

### Features

- [Upstream reference](https://github.com/aws/aws-lambda-web-adapter/blob/f68b09d49505f6d602adbed41c5f554d282e1f9b/README.md) · Docker service, HTTP API
- **Inputs and outputs**　JSON/YAML → JSON/YAML

### Requirements

The example uses Docker + AWS Lambda.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`AWS_LWA_PORT`](https://github.com/aws/aws-lambda-web-adapter/blob/f68b09d49505f6d602adbed41c5f554d282e1f9b/README.md#L65) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/aws/aws-lambda-web-adapter) recorded 2759 stars at 2026-12-30T14:29:18Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T22:51:20Z](https://github.com/aws/aws-lambda-web-adapter/commit/f68b09d49505f6d602adbed41c5f554d282e1f9b).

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
    "id": "aws-lambda-web-adapter",
    "name": "aws-lambda-web-adapter",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "aws/aws-lambda-web-adapter",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTc4MjMzOTY=",
    "category": "development",
    "summary": {
      "zh-CN": "把 Lambda 调用转发为本地 HTTP 请求，复用现有 Web 应用。",
      "en": "Forward Lambda invocations as local HTTP requests to existing web applications."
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
        "zh-CN": "把 Lambda 调用转发为本地 HTTP 请求，复用现有 Web 应用。上游示例或接入说明见 AWS_LWA_PORT。",
        "en": "Forward Lambda invocations as local HTTP requests to existing web applications. See AWS_LWA_PORT in the upstream reference."
      },
      "source_url": "https://github.com/aws/aws-lambda-web-adapter/blob/f68b09d49505f6d602adbed41c5f554d282e1f9b/README.md#L65"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/aws/aws-lambda-web-adapter/commit/f68b09d49505f6d602adbed41c5f554d282e1f9b",
        "occurred_at": "2026-12-28T22:51:20Z",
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
        "url": "https://github.com/aws/aws-lambda-web-adapter/blob/f68b09d49505f6d602adbed41c5f554d282e1f9b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/aws/aws-lambda-web-adapter/blob/f68b09d49505f6d602adbed41c5f554d282e1f9b/README.md#L65"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/aws/aws-lambda-web-adapter"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "docker-service",
        "http-api"
      ],
      "capabilities": [
        "forward-lambda-invocations-local-http-requests-existing-web-applications",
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
    "full_name": "aws/aws-lambda-web-adapter",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTc4MjMzOTY=",
    "stargazers_count": 2759,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:18Z",
    "source_url": "https://api.github.com/repos/aws/aws-lambda-web-adapter"
  }
}
```

</details>
