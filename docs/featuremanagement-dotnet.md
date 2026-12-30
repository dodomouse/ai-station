# FeatureManagement-Dotnet

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/FeatureManagement-Dotnet](https://github.com/microsoft/FeatureManagement-Dotnet)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1187 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

在 .NET 应用中注册功能开关，按配置决定是否启用代码路径。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/FeatureManagement-Dotnet/blob/85398c6ec8d1be35119bf2da575f539ae304fab6/README.md)了解技术资料。
- **输入与输出**　JSON/YAML → 文本

### 环境要求

示例使用 .NET + Microsoft.FeatureManagement。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`services.AddFeatureManagement()`](https://github.com/microsoft/FeatureManagement-Dotnet/blob/85398c6ec8d1be35119bf2da575f539ae304fab6/README.md#L33) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/FeatureManagement-Dotnet) 在 2026-12-30T14:30:54Z 记录了 1187 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T22:55:40Z · commit](https://github.com/microsoft/FeatureManagement-Dotnet/commit/85398c6ec8d1be35119bf2da575f539ae304fab6)。

本次为文档复核，未安装或运行上游项目。

## English

Register feature flags in .NET and select code paths from configuration.

### Features

- [Upstream reference](https://github.com/microsoft/FeatureManagement-Dotnet/blob/85398c6ec8d1be35119bf2da575f539ae304fab6/README.md) · documentation
- **Inputs and outputs**　JSON/YAML → text

### Requirements

The example uses .NET + Microsoft.FeatureManagement.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`services.AddFeatureManagement()`](https://github.com/microsoft/FeatureManagement-Dotnet/blob/85398c6ec8d1be35119bf2da575f539ae304fab6/README.md#L33) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/FeatureManagement-Dotnet) recorded 1187 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T22:55:40Z](https://github.com/microsoft/FeatureManagement-Dotnet/commit/85398c6ec8d1be35119bf2da575f539ae304fab6).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "featuremanagement-dotnet",
    "name": "FeatureManagement-Dotnet",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/FeatureManagement-Dotnet",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTI1NzEyOTg=",
    "category": "development",
    "summary": {
      "zh-CN": "在 .NET 应用中注册功能开关，按配置决定是否启用代码路径。",
      "en": "Register feature flags in .NET and select code paths from configuration."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在 .NET 应用中注册功能开关，按配置决定是否启用代码路径。上游示例或接入说明见 services.AddFeatureManagement()。",
        "en": "Register feature flags in .NET and select code paths from configuration. See services.AddFeatureManagement() in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/FeatureManagement-Dotnet/blob/85398c6ec8d1be35119bf2da575f539ae304fab6/README.md#L33"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/FeatureManagement-Dotnet/commit/85398c6ec8d1be35119bf2da575f539ae304fab6",
        "occurred_at": "2026-12-22T22:55:40Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/FeatureManagement-Dotnet/blob/85398c6ec8d1be35119bf2da575f539ae304fab6/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/FeatureManagement-Dotnet/blob/85398c6ec8d1be35119bf2da575f539ae304fab6/README.md#L33"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/FeatureManagement-Dotnet"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "register-feature-flags-net-select-code-paths-configuration",
        "software-integration"
      ],
      "inputs": [
        "json-yaml"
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
    "full_name": "microsoft/FeatureManagement-Dotnet",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxOTI1NzEyOTg=",
    "stargazers_count": 1187,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/FeatureManagement-Dotnet"
  }
}
```

</details>
