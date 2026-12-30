# go-cloud

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/go-cloud](https://github.com/google/go-cloud)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 9943 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

通过统一 Go 接口访问云服务，减少切换存储后端时的代码改动。

### 主要功能

- 可从[上游文档](https://github.com/google/go-cloud/blob/f96994f5caf5608adc5b799dc3036e3f1277b5ab/README.md)了解Go接口。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Go + Go CDK。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`go get gocloud.dev`](https://github.com/google/go-cloud/blob/f96994f5caf5608adc5b799dc3036e3f1277b5ab/README.md#L61) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/go-cloud) 在 2026-12-30T14:29:23Z 记录了 9943 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T00:49:57Z · commit](https://github.com/google/go-cloud/commit/f96994f5caf5608adc5b799dc3036e3f1277b5ab)。

本次为文档复核，未安装或运行上游项目。

## English

Access cloud services through portable Go interfaces and switch storage providers.

### Features

- [Upstream reference](https://github.com/google/go-cloud/blob/f96994f5caf5608adc5b799dc3036e3f1277b5ab/README.md) · Go SDK
- **Inputs and outputs**　code → text

### Requirements

The example uses Go + Go CDK.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`go get gocloud.dev`](https://github.com/google/go-cloud/blob/f96994f5caf5608adc5b799dc3036e3f1277b5ab/README.md#L61) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/go-cloud) recorded 9943 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T00:49:57Z](https://github.com/google/go-cloud/commit/f96994f5caf5608adc5b799dc3036e3f1277b5ab).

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
    "id": "go-cloud",
    "name": "go-cloud",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/go-cloud",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjYyNTA0MjU=",
    "category": "development",
    "summary": {
      "zh-CN": "通过统一 Go 接口访问云服务，减少切换存储后端时的代码改动。",
      "en": "Access cloud services through portable Go interfaces and switch storage providers."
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
        "zh-CN": "通过统一 Go 接口访问云服务，减少切换存储后端时的代码改动。上游示例或接入说明见 go get gocloud.dev。",
        "en": "Access cloud services through portable Go interfaces and switch storage providers. See go get gocloud.dev in the upstream reference."
      },
      "source_url": "https://github.com/google/go-cloud/blob/f96994f5caf5608adc5b799dc3036e3f1277b5ab/README.md#L61"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/go-cloud/commit/f96994f5caf5608adc5b799dc3036e3f1277b5ab",
        "occurred_at": "2026-12-30T00:49:57Z",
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
        "url": "https://github.com/google/go-cloud/blob/f96994f5caf5608adc5b799dc3036e3f1277b5ab/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/go-cloud/blob/f96994f5caf5608adc5b799dc3036e3f1277b5ab/README.md#L61"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/go-cloud"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "go-sdk"
      ],
      "capabilities": [
        "access-cloud-services-through-portable-go-interfaces-switch-storage-provide",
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
      "callable_entrypoint": "go get gocloud.dev"
    }
  },
  "snapshot": {
    "full_name": "google/go-cloud",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjYyNTA0MjU=",
    "stargazers_count": 9943,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/go-cloud"
  }
}
```

</details>
