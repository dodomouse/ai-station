# flogger

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/flogger](https://github.com/google/flogger)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1477 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

用链式 API 写入 Java 日志，控制日志级别和记录频率。

### 主要功能

- 可从[上游文档](https://github.com/google/flogger/blob/dd07963b3d25eec71cc5aeffb3b3de8b736f0903/README.md)了解技术资料。
- **输入与输出**　源代码 → 文本

### 环境要求

示例使用 Java + Flogger。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`com.google.common.flogger.FluentLogger`](https://github.com/google/flogger/blob/dd07963b3d25eec71cc5aeffb3b3de8b736f0903/README.md#L83) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/flogger) 在 2026-12-30T14:30:46Z 记录了 1477 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-28T21:32:51Z · commit](https://github.com/google/flogger/commit/dd07963b3d25eec71cc5aeffb3b3de8b736f0903)。

本次为文档复核，未安装或运行上游项目。

## English

Write Java log events through a fluent API and control levels and frequency.

### Features

- [Upstream reference](https://github.com/google/flogger/blob/dd07963b3d25eec71cc5aeffb3b3de8b736f0903/README.md) · documentation
- **Inputs and outputs**　code → text

### Requirements

The example uses Java + Flogger.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`com.google.common.flogger.FluentLogger`](https://github.com/google/flogger/blob/dd07963b3d25eec71cc5aeffb3b3de8b736f0903/README.md#L83) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/flogger) recorded 1477 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-28T21:32:51Z](https://github.com/google/flogger/commit/dd07963b3d25eec71cc5aeffb3b3de8b736f0903).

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
    "id": "flogger",
    "name": "flogger",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/flogger",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjkyODM4NTM=",
    "category": "development",
    "summary": {
      "zh-CN": "用链式 API 写入 Java 日志，控制日志级别和记录频率。",
      "en": "Write Java log events through a fluent API and control levels and frequency."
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
        "zh-CN": "用链式 API 写入 Java 日志，控制日志级别和记录频率。上游示例或接入说明见 com.google.common.flogger.FluentLogger。",
        "en": "Write Java log events through a fluent API and control levels and frequency. See com.google.common.flogger.FluentLogger in the upstream reference."
      },
      "source_url": "https://github.com/google/flogger/blob/dd07963b3d25eec71cc5aeffb3b3de8b736f0903/README.md#L83"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/flogger/commit/dd07963b3d25eec71cc5aeffb3b3de8b736f0903",
        "occurred_at": "2026-12-28T21:32:51Z",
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
        "url": "https://github.com/google/flogger/blob/dd07963b3d25eec71cc5aeffb3b3de8b736f0903/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/flogger/blob/dd07963b3d25eec71cc5aeffb3b3de8b736f0903/README.md#L83"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/flogger"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "write-java-log-events-through-fluent-api-control-levels-frequency",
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
    "full_name": "google/flogger",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMjkyODM4NTM=",
    "stargazers_count": 1477,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/flogger"
  }
}
```

</details>
