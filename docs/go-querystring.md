# go-querystring

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/go-querystring](https://github.com/google/go-querystring)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 2146 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

将 Go 结构体字段编码成 URL 查询参数，构建 HTTP 请求。

### 主要功能

- 可从[上游文档](https://github.com/google/go-querystring/blob/854f39986c87d97512b6cc5c59ccee17a72b248e/README.md)了解Go接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Go + go-querystring。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`github.com/google/go-querystring/query`](https://github.com/google/go-querystring/blob/854f39986c87d97512b6cc5c59ccee17a72b248e/README.md#L3) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/go-querystring) 在 2026-12-30T14:30:46Z 记录了 2146 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-28T20:08:03Z · commit](https://github.com/google/go-querystring/commit/854f39986c87d97512b6cc5c59ccee17a72b248e)。

本次为文档复核，未安装或运行上游项目。

## English

Encode Go struct fields as URL parameters for HTTP requests.

### Features

- [Upstream reference](https://github.com/google/go-querystring/blob/854f39986c87d97512b6cc5c59ccee17a72b248e/README.md) · Go SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses Go + go-querystring.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`github.com/google/go-querystring/query`](https://github.com/google/go-querystring/blob/854f39986c87d97512b6cc5c59ccee17a72b248e/README.md#L3) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/go-querystring) recorded 2146 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-28T20:08:03Z](https://github.com/google/go-querystring/commit/854f39986c87d97512b6cc5c59ccee17a72b248e).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:44:35Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "go-querystring",
    "name": "go-querystring",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/go-querystring",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjczODQxNw==",
    "category": "development",
    "summary": {
      "zh-CN": "将 Go 结构体字段编码成 URL 查询参数，构建 HTTP 请求。",
      "en": "Encode Go struct fields as URL parameters for HTTP requests."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:44:35Z",
        "en": "2026-12-30T14:44:35Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将 Go 结构体字段编码成 URL 查询参数，构建 HTTP 请求。上游示例或接入说明见 github.com/google/go-querystring/query。",
        "en": "Encode Go struct fields as URL parameters for HTTP requests. See github.com/google/go-querystring/query in the upstream reference."
      },
      "source_url": "https://github.com/google/go-querystring/blob/854f39986c87d97512b6cc5c59ccee17a72b248e/README.md#L3"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/go-querystring/commit/854f39986c87d97512b6cc5c59ccee17a72b248e",
        "occurred_at": "2026-10-28T20:08:03Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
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
        "url": "https://github.com/google/go-querystring/blob/854f39986c87d97512b6cc5c59ccee17a72b248e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/go-querystring/blob/854f39986c87d97512b6cc5c59ccee17a72b248e/README.md#L3"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/go-querystring"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "encode-go-struct-fields-url-parameters-http-requests",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/go-querystring",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjczODQxNw==",
    "stargazers_count": 2146,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/go-querystring"
  }
}
```

</details>
