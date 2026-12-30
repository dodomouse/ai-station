# vs-threading

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/vs-threading](https://github.com/microsoft/vs-threading)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1044 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:54Z |

## 中文

协调异步任务与同步调用，检查线程切换中的常见问题。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/vs-threading/blob/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc/README.md)了解技术资料。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 .NET + Microsoft.VisualStudio.Threading。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`JoinableTaskFactory`](https://github.com/microsoft/vs-threading/blob/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc/README.md#L9) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/vs-threading) 在 2026-12-30T14:30:54Z 记录了 1044 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-30T18:57:38Z · commit](https://github.com/microsoft/vs-threading/commit/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc)。

本次为文档复核，未安装或运行上游项目。

## English

Coordinate asynchronous tasks and synchronous calls and check threading mistakes.

### Features

- [Upstream reference](https://github.com/microsoft/vs-threading/blob/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc/README.md) · documentation
- **Inputs and outputs**　code → code

### Requirements

The example uses .NET + Microsoft.VisualStudio.Threading.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`JoinableTaskFactory`](https://github.com/microsoft/vs-threading/blob/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc/README.md#L9) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/vs-threading) recorded 1044 stars at 2026-12-30T14:30:54Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-30T18:57:38Z](https://github.com/microsoft/vs-threading/commit/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc).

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
    "id": "vs-threading",
    "name": "vs-threading",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/vs-threading",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MDA2ODE3MQ==",
    "category": "development",
    "summary": {
      "zh-CN": "协调异步任务与同步调用，检查线程切换中的常见问题。",
      "en": "Coordinate asynchronous tasks and synchronous calls and check threading mistakes."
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
        "zh-CN": "协调异步任务与同步调用，检查线程切换中的常见问题。上游示例或接入说明见 JoinableTaskFactory。",
        "en": "Coordinate asynchronous tasks and synchronous calls and check threading mistakes. See JoinableTaskFactory in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/vs-threading/blob/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc/README.md#L9"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/vs-threading/commit/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc",
        "occurred_at": "2026-11-30T18:57:38Z",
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
        "url": "https://github.com/microsoft/vs-threading/blob/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/vs-threading/blob/91c55dfd4b5f06c5857640ea994ccd4f3725d1fc/README.md#L9"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/vs-threading"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "documentation-book"
      ],
      "capabilities": [
        "coordinate-asynchronous-tasks-synchronous-calls-check-threading-mistakes",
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
    "full_name": "microsoft/vs-threading",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnk3MDA2ODE3MQ==",
    "stargazers_count": 1044,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:54Z",
    "source_url": "https://api.github.com/repos/microsoft/vs-threading"
  }
}
```

</details>
