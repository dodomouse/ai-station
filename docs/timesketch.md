# timesketch

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/timesketch](https://github.com/google/timesketch)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 3499 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

导入事件记录并建立共享时间线，在笔记本中核对时间顺序。

### 主要功能

- 可从[上游文档](https://github.com/google/timesketch/blob/857504e1094cf313da28ae70964bcd34e0e62491/README.md)了解Web界面、Python接口。
- **输入与输出**　传感器数据 → 表格数据

### 环境要求

示例使用 Timesketch + Python。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`Adding timelines`](https://github.com/google/timesketch/blob/857504e1094cf313da28ae70964bcd34e0e62491/README.md#L31) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/timesketch) 在 2026-12-30T14:30:46Z 记录了 3499 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-26T10:19:52Z · commit](https://github.com/google/timesketch/commit/857504e1094cf313da28ae70964bcd34e0e62491)。

本次为文档复核，未安装或运行上游项目。

## English

Import events into shared timelines and inspect their order in notebooks.

### Features

- [Upstream reference](https://github.com/google/timesketch/blob/857504e1094cf313da28ae70964bcd34e0e62491/README.md) · web UI, Python SDK
- **Inputs and outputs**　observations → tables

### Requirements

The example uses Timesketch + Python.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`Adding timelines`](https://github.com/google/timesketch/blob/857504e1094cf313da28ae70964bcd34e0e62491/README.md#L31) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/timesketch) recorded 3499 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-26T10:19:52Z](https://github.com/google/timesketch/commit/857504e1094cf313da28ae70964bcd34e0e62491).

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
    "id": "timesketch",
    "name": "timesketch",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/timesketch",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTAwOTkwOQ==",
    "category": "data",
    "summary": {
      "zh-CN": "导入事件记录并建立共享时间线，在笔记本中核对时间顺序。",
      "en": "Import events into shared timelines and inspect their order in notebooks."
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
        "zh-CN": "导入事件记录并建立共享时间线，在笔记本中核对时间顺序。上游示例或接入说明见 Adding timelines。",
        "en": "Import events into shared timelines and inspect their order in notebooks. See Adding timelines in the upstream reference."
      },
      "source_url": "https://github.com/google/timesketch/blob/857504e1094cf313da28ae70964bcd34e0e62491/README.md#L31"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/timesketch/commit/857504e1094cf313da28ae70964bcd34e0e62491",
        "occurred_at": "2026-11-26T10:19:52Z",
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
        "url": "https://github.com/google/timesketch/blob/857504e1094cf313da28ae70964bcd34e0e62491/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/timesketch/blob/857504e1094cf313da28ae70964bcd34e0e62491/README.md#L31"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/timesketch"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "web-ui",
        "python-sdk"
      ],
      "capabilities": [
        "import-events-shared-timelines-inspect-their-order-notebooks",
        "structured-data-processing"
      ],
      "inputs": [
        "sensor-telemetry"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/timesketch",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMTAwOTkwOQ==",
    "stargazers_count": 3499,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/timesketch"
  }
}
```

</details>
