# ksp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/ksp](https://github.com/google/ksp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3485 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在编译阶段读取 Kotlin 符号，通过处理器生成源文件。

### 主要功能

- 可从[上游文档](https://github.com/google/ksp/blob/c5d826cfd2895dbf5ce91236714a5d452382affa/README.md)了解技术资料。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Kotlin + Gradle。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`ksp-examples.html`](https://github.com/google/ksp/blob/c5d826cfd2895dbf5ce91236714a5d452382affa/README.md#L16) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/ksp) 在 2026-12-30T14:30:46Z 记录了 3485 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T11:57:37Z · commit](https://github.com/google/ksp/commit/c5d826cfd2895dbf5ce91236714a5d452382affa)。

本次为文档复核，未安装或运行上游项目。

## English

Read Kotlin symbols during compilation and generate source files with processors.

### Features

- [Upstream reference](https://github.com/google/ksp/blob/c5d826cfd2895dbf5ce91236714a5d452382affa/README.md) · documentation
- **Inputs and outputs**　code → code

### Requirements

The example uses Kotlin + Gradle.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`ksp-examples.html`](https://github.com/google/ksp/blob/c5d826cfd2895dbf5ce91236714a5d452382affa/README.md#L16) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/ksp) recorded 3485 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T11:57:37Z](https://github.com/google/ksp/commit/c5d826cfd2895dbf5ce91236714a5d452382affa).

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
    "id": "ksp",
    "name": "ksp",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/ksp",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTc3NDQ3MjU=",
    "category": "development",
    "summary": {
      "zh-CN": "在编译阶段读取 Kotlin 符号，通过处理器生成源文件。",
      "en": "Read Kotlin symbols during compilation and generate source files with processors."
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
        "zh-CN": "在编译阶段读取 Kotlin 符号，通过处理器生成源文件。上游示例或接入说明见 ksp-examples.html。",
        "en": "Read Kotlin symbols during compilation and generate source files with processors. See ksp-examples.html in the upstream reference."
      },
      "source_url": "https://github.com/google/ksp/blob/c5d826cfd2895dbf5ce91236714a5d452382affa/README.md#L16"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/ksp/commit/c5d826cfd2895dbf5ce91236714a5d452382affa",
        "occurred_at": "2026-12-30T11:57:37Z",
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
        "url": "https://github.com/google/ksp/blob/c5d826cfd2895dbf5ce91236714a5d452382affa/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/ksp/blob/c5d826cfd2895dbf5ce91236714a5d452382affa/README.md#L16"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/ksp"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "read-kotlin-symbols-during-compilation-generate-source-files-processors",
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
    "full_name": "google/ksp",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyOTc3NDQ3MjU=",
    "stargazers_count": 3485,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/ksp"
  }
}
```

</details>
