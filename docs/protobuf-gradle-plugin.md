# protobuf-gradle-plugin

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/protobuf-gradle-plugin](https://github.com/google/protobuf-gradle-plugin)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1834 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

把协议编译接入 Gradle，在构建时从模式生成源码。

### 主要功能

- 可从[上游文档](https://github.com/google/protobuf-gradle-plugin/blob/ae15e00925df95f05439723a449e655cc952f84d/README.md)了解技术资料。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Gradle + Protocol Buffers。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`id "com.google.protobuf" version "0.10.1"`](https://github.com/google/protobuf-gradle-plugin/blob/ae15e00925df95f05439723a449e655cc952f84d/README.md#L24) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/protobuf-gradle-plugin) 在 2026-12-30T14:30:46Z 记录了 1834 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-26T05:07:25Z · commit](https://github.com/google/protobuf-gradle-plugin/commit/ae15e00925df95f05439723a449e655cc952f84d)。

本次为文档复核，未安装或运行上游项目。

## English

Integrate protocol compilation with Gradle and generate sources from schemas.

### Features

- [Upstream reference](https://github.com/google/protobuf-gradle-plugin/blob/ae15e00925df95f05439723a449e655cc952f84d/README.md) · documentation
- **Inputs and outputs**　code → code

### Requirements

The example uses Gradle + Protocol Buffers.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`id "com.google.protobuf" version "0.10.1"`](https://github.com/google/protobuf-gradle-plugin/blob/ae15e00925df95f05439723a449e655cc952f84d/README.md#L24) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/protobuf-gradle-plugin) recorded 1834 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-26T05:07:25Z](https://github.com/google/protobuf-gradle-plugin/commit/ae15e00925df95f05439723a449e655cc952f84d).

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
    "id": "protobuf-gradle-plugin",
    "name": "protobuf-gradle-plugin",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/protobuf-gradle-plugin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzg4MTg3MA==",
    "category": "development",
    "summary": {
      "zh-CN": "把协议编译接入 Gradle，在构建时从模式生成源码。",
      "en": "Integrate protocol compilation with Gradle and generate sources from schemas."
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
        "zh-CN": "把协议编译接入 Gradle，在构建时从模式生成源码。上游示例或接入说明见 id \"com.google.protobuf\" version \"0.10.1\"。",
        "en": "Integrate protocol compilation with Gradle and generate sources from schemas. See id \"com.google.protobuf\" version \"0.10.1\" in the upstream reference."
      },
      "source_url": "https://github.com/google/protobuf-gradle-plugin/blob/ae15e00925df95f05439723a449e655cc952f84d/README.md#L24"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/protobuf-gradle-plugin/commit/ae15e00925df95f05439723a449e655cc952f84d",
        "occurred_at": "2026-11-26T05:07:25Z",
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
        "url": "https://github.com/google/protobuf-gradle-plugin/blob/ae15e00925df95f05439723a449e655cc952f84d/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/protobuf-gradle-plugin/blob/ae15e00925df95f05439723a449e655cc952f84d/README.md#L24"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/protobuf-gradle-plugin"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "integrate-protocol-compilation-gradle-generate-sources-schemas",
        "software-integration"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "source-code"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/protobuf-gradle-plugin",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzg4MTg3MA==",
    "stargazers_count": 1834,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/protobuf-gradle-plugin"
  }
}
```

</details>
