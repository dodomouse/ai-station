# secrets-gradle-plugin

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/secrets-gradle-plugin](https://github.com/google/secrets-gradle-plugin)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1282 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

从本地配置读取 Android 工程参数，生成可被构建代码引用的字段。

### 主要功能

- 可从[上游文档](https://github.com/google/secrets-gradle-plugin/blob/6511efa7d0cc85682b1135229d2536d93e3f62ce/README.md)了解技术资料。
- **输入与输出**　文本 → 源代码

### 环境要求

示例使用 Android + Gradle。

### 使用限制

排除版本控制不能阻止从已发布应用中提取配置，避免嵌入服务端机密。

### 开始使用

1. 参照 [`local.properties`](https://github.com/google/secrets-gradle-plugin/blob/6511efa7d0cc85682b1135229d2536d93e3f62ce/README.md#L8) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/secrets-gradle-plugin) 在 2026-12-30T14:30:46Z 记录了 1282 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-23T15:22:45Z · commit](https://github.com/google/secrets-gradle-plugin/commit/6511efa7d0cc85682b1135229d2536d93e3f62ce)。

本次为文档复核，未安装或运行上游项目。

## English

Read Android settings from local properties and generate build configuration fields.

### Features

- [Upstream reference](https://github.com/google/secrets-gradle-plugin/blob/6511efa7d0cc85682b1135229d2536d93e3f62ce/README.md) · documentation
- **Inputs and outputs**　text → code

### Requirements

The example uses Android + Gradle.

### Limitations

Excluding a file from version control does not hide compiled values. Keep server secrets outside the application.

### Getting started

1. Open the upstream instructions at [`local.properties`](https://github.com/google/secrets-gradle-plugin/blob/6511efa7d0cc85682b1135229d2536d93e3f62ce/README.md#L8) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/secrets-gradle-plugin) recorded 1282 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-23T15:22:45Z](https://github.com/google/secrets-gradle-plugin/commit/6511efa7d0cc85682b1135229d2536d93e3f62ce).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:47:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "secrets-gradle-plugin",
    "name": "secrets-gradle-plugin",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/secrets-gradle-plugin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzMxNjMyOTc=",
    "category": "development",
    "summary": {
      "zh-CN": "从本地配置读取 Android 工程参数，生成可被构建代码引用的字段。",
      "en": "Read Android settings from local properties and generate build configuration fields."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:47:50Z",
        "en": "2026-12-30T14:47:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "从本地配置读取 Android 工程参数，生成可被构建代码引用的字段。上游示例或接入说明见 local.properties。",
        "en": "Read Android settings from local properties and generate build configuration fields. See local.properties in the upstream reference."
      },
      "source_url": "https://github.com/google/secrets-gradle-plugin/blob/6511efa7d0cc85682b1135229d2536d93e3f62ce/README.md#L8"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/secrets-gradle-plugin/commit/6511efa7d0cc85682b1135229d2536d93e3f62ce",
        "occurred_at": "2026-10-23T15:22:45Z",
        "reviewed_at": "2026-12-30T14:47:50Z",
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
        "url": "https://github.com/google/secrets-gradle-plugin/blob/6511efa7d0cc85682b1135229d2536d93e3f62ce/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/secrets-gradle-plugin/blob/6511efa7d0cc85682b1135229d2536d93e3f62ce/README.md#L8"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/secrets-gradle-plugin"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "read-android-settings-local-properties-generate-build-configuration-fields",
        "software-integration"
      ],
      "inputs": [
        "text"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "android"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/secrets-gradle-plugin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzMxNjMyOTc=",
    "stargazers_count": 1282,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/secrets-gradle-plugin"
  }
}
```

</details>
