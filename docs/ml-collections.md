# ml_collections

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/ml_collections](https://github.com/google/ml_collections)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1036 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

以结构化字典管理机器学习实验参数，冻结配置便于复现。

### 主要功能

- 可从[上游文档](https://github.com/google/ml_collections/blob/1509353a71cec92c04df7f407ea6a40465dde3f2/README.md)了解Python接口。
- **输入与输出**　JSON/YAML → 源代码

### 环境要求

示例使用 Python + ML Collections。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`ConfigDict`](https://github.com/google/ml_collections/blob/1509353a71cec92c04df7f407ea6a40465dde3f2/README.md#L9) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/ml_collections) 在 2026-12-30T14:30:46Z 记录了 1036 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-17T08:57:49Z · commit](https://github.com/google/ml_collections/commit/1509353a71cec92c04df7f407ea6a40465dde3f2)。

本次为文档复核，未安装或运行上游项目。

## English

Manage experiment settings with structured dictionaries and freeze configurations.

### Features

- [Upstream reference](https://github.com/google/ml_collections/blob/1509353a71cec92c04df7f407ea6a40465dde3f2/README.md) · Python SDK
- **Inputs and outputs**　JSON/YAML → code

### Requirements

The example uses Python + ML Collections.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`ConfigDict`](https://github.com/google/ml_collections/blob/1509353a71cec92c04df7f407ea6a40465dde3f2/README.md#L9) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/ml_collections) recorded 1036 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-17T08:57:49Z](https://github.com/google/ml_collections/commit/1509353a71cec92c04df7f407ea6a40465dde3f2).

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
    "id": "ml-collections",
    "name": "ml_collections",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/ml_collections",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODg5MDkzOTc=",
    "category": "development",
    "summary": {
      "zh-CN": "以结构化字典管理机器学习实验参数，冻结配置便于复现。",
      "en": "Manage experiment settings with structured dictionaries and freeze configurations."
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
        "zh-CN": "以结构化字典管理机器学习实验参数，冻结配置便于复现。上游示例或接入说明见 ConfigDict。",
        "en": "Manage experiment settings with structured dictionaries and freeze configurations. See ConfigDict in the upstream reference."
      },
      "source_url": "https://github.com/google/ml_collections/blob/1509353a71cec92c04df7f407ea6a40465dde3f2/README.md#L9"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/ml_collections/commit/1509353a71cec92c04df7f407ea6a40465dde3f2",
        "occurred_at": "2026-12-17T08:57:49Z",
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
        "url": "https://github.com/google/ml_collections/blob/1509353a71cec92c04df7f407ea6a40465dde3f2/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/ml_collections/blob/1509353a71cec92c04df7f407ea6a40465dde3f2/README.md#L9"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/ml_collections"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "manage-experiment-settings-structured-dictionaries-freeze-configurations",
        "software-integration"
      ],
      "inputs": [
        "json-yaml"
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
    "full_name": "google/ml_collections",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyODg5MDkzOTc=",
    "stargazers_count": 1036,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/ml_collections"
  }
}
```

</details>
