# tree

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/tree](https://github.com/google-deepmind/tree)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 1030 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:50Z |

## 中文

展开和重组嵌套数据，在同构的模型输入上批量映射函数。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/tree/blob/433d06c398f18d2f2c4cc0990ee508a84fa008f8/README.md)了解Python接口。
- **输入与输出**　源代码 → 源代码

### 环境要求

示例使用 Python + dm-tree。

### 使用限制

接口可能随版本变化，接入已有工程前需检查依赖和目标运行时的兼容性。

### 开始使用

1. 参照 [`pip install dm-tree`](https://github.com/google-deepmind/tree/blob/433d06c398f18d2f2c4cc0990ee508a84fa008f8/README.md#L25) 核对所需文件和配置。
2. 在最小项目中复现示例，确认结果后锁定依赖版本。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/tree) 在 2026-12-30T14:30:50Z 记录了 1030 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-07T11:39:20Z · commit](https://github.com/google-deepmind/tree/commit/433d06c398f18d2f2c4cc0990ee508a84fa008f8)。

本次为文档复核，未安装或运行上游项目。

## English

Flatten nested data and map functions over matching model inputs.

### Features

- [Upstream reference](https://github.com/google-deepmind/tree/blob/433d06c398f18d2f2c4cc0990ee508a84fa008f8/README.md) · Python SDK
- **Inputs and outputs**　code → code

### Requirements

The example uses Python + dm-tree.

### Limitations

Interfaces can change across versions. Check dependencies against the target runtime before integration.

### Getting started

1. Open the upstream instructions at [`pip install dm-tree`](https://github.com/google-deepmind/tree/blob/433d06c398f18d2f2c4cc0990ee508a84fa008f8/README.md#L25) and check the settings for that revision.
2. Reproduce the example in a minimal project and pin dependencies after checking the result.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/tree) recorded 1030 stars at 2026-12-30T14:30:50Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-07T11:39:20Z](https://github.com/google-deepmind/tree/commit/433d06c398f18d2f2c4cc0990ee508a84fa008f8).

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
    "id": "tree",
    "name": "tree",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/tree",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTM1OTQ5NjA=",
    "category": "development",
    "summary": {
      "zh-CN": "展开和重组嵌套数据，在同构的模型输入上批量映射函数。",
      "en": "Flatten nested data and map functions over matching model inputs."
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
        "zh-CN": "展开和重组嵌套数据，在同构的模型输入上批量映射函数。上游示例或接入说明见 pip install dm-tree。",
        "en": "Flatten nested data and map functions over matching model inputs. See pip install dm-tree in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/tree/blob/433d06c398f18d2f2c4cc0990ee508a84fa008f8/README.md#L25"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/tree/commit/433d06c398f18d2f2c4cc0990ee508a84fa008f8",
        "occurred_at": "2026-12-07T11:39:20Z",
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
        "url": "https://github.com/google-deepmind/tree/blob/433d06c398f18d2f2c4cc0990ee508a84fa008f8/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/tree/blob/433d06c398f18d2f2c4cc0990ee508a84fa008f8/README.md#L25"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/tree"
      }
    ],
    "ai_profile": {
      "subdomain": "api-sdk-protocols",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "flatten-nested-data-map-functions-over-matching-model-inputs",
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
      "callable_entrypoint": "pip install dm-tree"
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/tree",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTM1OTQ5NjA=",
    "stargazers_count": 1030,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:50Z",
    "source_url": "https://api.github.com/repos/google-deepmind/tree"
  }
}
```

</details>
