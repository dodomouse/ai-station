# go-github

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/go-github](https://github.com/google/go-github)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 11363 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在 Go 应用中调用 GitHub 接口，读取仓库和协作数据。

### 主要功能

- 可从[上游文档](https://github.com/google/go-github/blob/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c/README.md)了解Go接口。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Go + GitHub REST API。

### 使用限制

README 已发布停止维护公告，计划于 2026-12-31 归档。接入前核对迁移进度。

### 开始使用

1. 参照 [`go get github.com/google/go-github/v94`](https://github.com/google/go-github/blob/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c/README.md#L42) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/go-github) 在 2026-12-30T14:29:23Z 记录了 11363 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:50:38Z · commit](https://github.com/google/go-github/commit/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c)。

本次为文档复核，未安装或运行上游项目。

## English

Call GitHub APIs from Go and retrieve repository and collaboration data.

### Features

- [Upstream reference](https://github.com/google/go-github/blob/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c/README.md) · Go SDK
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Go + GitHub REST API.

### Limitations

The README announces archival dated 2026-12-31. Check the migration status before adoption.

### Getting started

1. Open the upstream instructions at [`go get github.com/google/go-github/v94`](https://github.com/google/go-github/blob/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c/README.md#L42) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/go-github) recorded 11363 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:50:38Z](https://github.com/google/go-github/commit/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "go-github",
    "name": "go-github",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/go-github",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDI3MDcyMg==",
    "category": "development",
    "summary": {
      "zh-CN": "在 Go 应用中调用 GitHub 接口，读取仓库和协作数据。",
      "en": "Call GitHub APIs from Go and retrieve repository and collaboration data."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 Go 应用中调用 GitHub 接口，读取仓库和协作数据。上游示例或接入说明见 go get github.com/google/go-github/v94。",
        "en": "Call GitHub APIs from Go and retrieve repository and collaboration data. See go get github.com/google/go-github/v94 in the upstream reference."
      },
      "source_url": "https://github.com/google/go-github/blob/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c/README.md#L42"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/go-github/commit/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c",
        "occurred_at": "2026-12-29T19:50:38Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/go-github/blob/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/go-github/blob/cb77ac9d054a66b0cb71905a9fbecd900ba53f5c/README.md#L42"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/go-github"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "call-github-apis-go-retrieve-repository-collaboration-data",
        "software-integration"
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
      "constraints": [],
      "callable_entrypoint": "go get github.com/google/go-github/v94"
    }
  },
  "snapshot": {
    "full_name": "google/go-github",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMDI3MDcyMg==",
    "stargazers_count": 11363,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/go-github"
  }
}
```

</details>
