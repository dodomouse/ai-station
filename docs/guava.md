# guava

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/guava](https://github.com/google/guava)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 51941 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

复用 Java 集合和缓存抽象，简化应用中的数据组织。

### 主要功能

- 可从[上游文档](https://github.com/google/guava/blob/91ea29f40c6775ffabe9d028245a8366cef9b12e/README.md)了解技术资料。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Java + Gradle。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`com.google.guava:guava:33.8.0-jre`](https://github.com/google/guava/blob/91ea29f40c6775ffabe9d028245a8366cef9b12e/README.md#L56) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/guava) 在 2026-12-30T14:29:23Z 记录了 51941 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T14:00:38Z · commit](https://github.com/google/guava/commit/91ea29f40c6775ffabe9d028245a8366cef9b12e)。

本次为文档复核，未安装或运行上游项目。

## English

Reuse Java collections and caches to manage application data.

### Features

- [Upstream reference](https://github.com/google/guava/blob/91ea29f40c6775ffabe9d028245a8366cef9b12e/README.md) · documentation
- **Inputs and outputs**　code → code

### Requirements

The example uses Java + Gradle.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`com.google.guava:guava:33.8.0-jre`](https://github.com/google/guava/blob/91ea29f40c6775ffabe9d028245a8366cef9b12e/README.md#L56) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/guava) recorded 51941 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T14:00:38Z](https://github.com/google/guava/commit/91ea29f40c6775ffabe9d028245a8366cef9b12e).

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
    "id": "guava",
    "name": "guava",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/guava",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDMwMDE3Nw==",
    "category": "development",
    "summary": {
      "zh-CN": "复用 Java 集合和缓存抽象，简化应用中的数据组织。",
      "en": "Reuse Java collections and caches to manage application data."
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
        "zh-CN": "复用 Java 集合和缓存抽象，简化应用中的数据组织。上游示例或接入说明见 com.google.guava:guava:33.8.0-jre。",
        "en": "Reuse Java collections and caches to manage application data. See com.google.guava:guava:33.8.0-jre in the upstream reference."
      },
      "source_url": "https://github.com/google/guava/blob/91ea29f40c6775ffabe9d028245a8366cef9b12e/README.md#L56"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/guava/commit/91ea29f40c6775ffabe9d028245a8366cef9b12e",
        "occurred_at": "2026-12-30T14:00:38Z",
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
        "url": "https://github.com/google/guava/blob/91ea29f40c6775ffabe9d028245a8366cef9b12e/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/guava/blob/91ea29f40c6775ffabe9d028245a8366cef9b12e/README.md#L56"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/guava"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "reuse-java-collections-caches-manage-application-data",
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
    "full_name": "google/guava",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMDMwMDE3Nw==",
    "stargazers_count": 51941,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/guava"
  }
}
```

</details>
