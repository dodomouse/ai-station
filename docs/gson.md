# gson

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/gson](https://github.com/google/gson)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 24243 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

在 Java 对象和 JSON 文本之间转换，处理嵌套数据结构。

### 主要功能

- 可从[上游文档](https://github.com/google/gson/blob/e44a74aa314719656369f5f6773fe0d358f8a8cd/README.md)了解技术资料。
- **输入与输出**　源代码 → JSON/YAML

### 环境要求

示例使用 Java + Gson。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`toJson()`](https://github.com/google/gson/blob/e44a74aa314719656369f5f6773fe0d358f8a8cd/README.md#L22) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/gson) 在 2026-12-30T14:29:23Z 记录了 24243 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-15T14:48:42Z · commit](https://github.com/google/gson/commit/e44a74aa314719656369f5f6773fe0d358f8a8cd)。

本次为文档复核，未安装或运行上游项目。

## English

Serialize Java objects as JSON and deserialize nested data.

### Features

- [Upstream reference](https://github.com/google/gson/blob/e44a74aa314719656369f5f6773fe0d358f8a8cd/README.md) · documentation
- **Inputs and outputs**　code → JSON/YAML

### Requirements

The example uses Java + Gson.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`toJson()`](https://github.com/google/gson/blob/e44a74aa314719656369f5f6773fe0d358f8a8cd/README.md#L22) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/gson) recorded 24243 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-15T14:48:42Z](https://github.com/google/gson/commit/e44a74aa314719656369f5f6773fe0d358f8a8cd).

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
    "id": "gson",
    "name": "gson",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/gson",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjUzODg3MQ==",
    "category": "development",
    "summary": {
      "zh-CN": "在 Java 对象和 JSON 文本之间转换，处理嵌套数据结构。",
      "en": "Serialize Java objects as JSON and deserialize nested data."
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
        "zh-CN": "在 Java 对象和 JSON 文本之间转换，处理嵌套数据结构。上游示例或接入说明见 toJson()。",
        "en": "Serialize Java objects as JSON and deserialize nested data. See toJson() in the upstream reference."
      },
      "source_url": "https://github.com/google/gson/blob/e44a74aa314719656369f5f6773fe0d358f8a8cd/README.md#L22"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/gson/commit/e44a74aa314719656369f5f6773fe0d358f8a8cd",
        "occurred_at": "2026-12-15T14:48:42Z",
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
        "url": "https://github.com/google/gson/blob/e44a74aa314719656369f5f6773fe0d358f8a8cd/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/gson/blob/e44a74aa314719656369f5f6773fe0d358f8a8cd/README.md#L22"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/gson"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "serialize-java-objects-json-deserialize-nested-data",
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
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/gson",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMjUzODg3MQ==",
    "stargazers_count": 24243,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/gson"
  }
}
```

</details>
