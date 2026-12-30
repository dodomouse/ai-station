# textfsm

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/textfsm](https://github.com/google/textfsm)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 数据处理 / Data processing |
| 状态 / Status | 已收录 / Included |
| Star | 1263 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

通过状态机模板解析半结构化命令输出，生成表格记录。

### 主要功能

- 可从[上游文档](https://github.com/google/textfsm/blob/9515ad0ce15749189c50a1ed5f0a0502a819f683/README.md)了解Python接口。
- **输入与输出**　文本 → 表格数据

### 环境要求

示例使用 Python + TextFSM。

### 使用限制

输入字段、类型和缺失值处理会影响结果，批量处理前先核对数据格式。

### 开始使用

1. 参照 [`template file`](https://github.com/google/textfsm/blob/9515ad0ce15749189c50a1ed5f0a0502a819f683/README.md#L9) 核对所需文件和配置。
2. 用一份小样本检查记录数、字段和值，再处理完整数据。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/textfsm) 在 2026-12-30T14:30:46Z 记录了 1263 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T01:06:22Z · commit](https://github.com/google/textfsm/commit/9515ad0ce15749189c50a1ed5f0a0502a819f683)。

本次为文档复核，未安装或运行上游项目。

## English

Parse semi-structured command output with state-machine templates and emit rows.

### Features

- [Upstream reference](https://github.com/google/textfsm/blob/9515ad0ce15749189c50a1ed5f0a0502a819f683/README.md) · Python SDK
- **Inputs and outputs**　text → tables

### Requirements

The example uses Python + TextFSM.

### Limitations

Field names, types and missing values affect the result. Check the schema before processing a batch.

### Getting started

1. Open the upstream instructions at [`template file`](https://github.com/google/textfsm/blob/9515ad0ce15749189c50a1ed5f0a0502a819f683/README.md#L9) and check the settings for that revision.
2. Verify record counts, fields and values on a sample before processing the full dataset.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/textfsm) recorded 1263 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T01:06:22Z](https://github.com/google/textfsm/commit/9515ad0ce15749189c50a1ed5f0a0502a819f683).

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
    "id": "textfsm",
    "name": "textfsm",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/textfsm",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzg4ODQyOQ==",
    "category": "data",
    "summary": {
      "zh-CN": "通过状态机模板解析半结构化命令输出，生成表格记录。",
      "en": "Parse semi-structured command output with state-machine templates and emit rows."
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
        "zh-CN": "通过状态机模板解析半结构化命令输出，生成表格记录。上游示例或接入说明见 template file。",
        "en": "Parse semi-structured command output with state-machine templates and emit rows. See template file in the upstream reference."
      },
      "source_url": "https://github.com/google/textfsm/blob/9515ad0ce15749189c50a1ed5f0a0502a819f683/README.md#L9"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/textfsm/commit/9515ad0ce15749189c50a1ed5f0a0502a819f683",
        "occurred_at": "2026-12-29T01:06:22Z",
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
        "url": "https://github.com/google/textfsm/blob/9515ad0ce15749189c50a1ed5f0a0502a819f683/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/textfsm/blob/9515ad0ce15749189c50a1ed5f0a0502a819f683/README.md#L9"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/textfsm"
      }
    ],
    "ai_profile": {
      "subdomain": "data-crawling-ingestion",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "parse-semi-structured-command-output-state-machine-templates-emit-rows",
        "structured-data-processing"
      ],
      "inputs": [
        "text"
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
    "full_name": "google/textfsm",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzg4ODQyOQ==",
    "stargazers_count": 1263,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/textfsm"
  }
}
```

</details>
