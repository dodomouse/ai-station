# msticpy

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/msticpy](https://github.com/microsoft/msticpy)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 2021 |
| 评估时间 / Evaluated at | 2026-12-30T14:39:57Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

在笔记本中查询安全日志，关联和可视化异常事件。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/msticpy/blob/da851eef16a3daa6990670b6b5f7851dc0a0f17b/README.md)了解Python接口。
- **输入与输出**　传感器数据 → 表格数据

### 环境要求

示例使用 Python + Jupyter。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`pip install msticpy`](https://github.com/microsoft/msticpy/blob/da851eef16a3daa6990670b6b5f7851dc0a0f17b/README.md#L74) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/msticpy) 在 2026-12-30T14:30:51Z 记录了 2021 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:41:25Z · commit](https://github.com/microsoft/msticpy/commit/da851eef16a3daa6990670b6b5f7851dc0a0f17b)。

本次为文档复核，未安装或运行上游项目。

## English

Query security logs in notebooks and correlate unusual events.

### Features

- [Upstream reference](https://github.com/microsoft/msticpy/blob/da851eef16a3daa6990670b6b5f7851dc0a0f17b/README.md) · Python SDK
- **Inputs and outputs**　observations → tables

### Requirements

The example uses Python + Jupyter.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`pip install msticpy`](https://github.com/microsoft/msticpy/blob/da851eef16a3daa6990670b6b5f7851dc0a0f17b/README.md#L74) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/msticpy) recorded 2021 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:41:25Z](https://github.com/microsoft/msticpy/commit/da851eef16a3daa6990670b6b5f7851dc0a0f17b).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:39:57Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "msticpy",
    "name": "msticpy",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/msticpy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzE5MTUzOTY=",
    "category": "data",
    "summary": {
      "zh-CN": "在笔记本中查询安全日志，关联和可视化异常事件。",
      "en": "Query security logs in notebooks and correlate unusual events."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:39:57Z",
        "en": "2026-12-30T14:39:57Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在笔记本中查询安全日志，关联和可视化异常事件。上游示例或接入说明见 pip install msticpy。",
        "en": "Query security logs in notebooks and correlate unusual events. See pip install msticpy in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/msticpy/blob/da851eef16a3daa6990670b6b5f7851dc0a0f17b/README.md#L74"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/msticpy/commit/da851eef16a3daa6990670b6b5f7851dc0a0f17b",
        "occurred_at": "2026-12-29T19:41:25Z",
        "reviewed_at": "2026-12-30T14:39:57Z",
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
        "url": "https://github.com/microsoft/msticpy/blob/da851eef16a3daa6990670b6b5f7851dc0a0f17b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/msticpy/blob/da851eef16a3daa6990670b6b5f7851dc0a0f17b/README.md#L74"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/msticpy"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "query-security-logs-notebooks-correlate-unusual-events",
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
      "callable_entrypoint": "pip install msticpy"
    }
  },
  "snapshot": {
    "full_name": "microsoft/msticpy",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNzE5MTUzOTY=",
    "stargazers_count": 2021,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/msticpy"
  }
}
```

</details>
