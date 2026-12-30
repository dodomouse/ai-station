# perfetto

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/perfetto](https://github.com/google/perfetto)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 7023 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

采集系统跟踪，用查询分析调度、耗时与性能瓶颈。

### 主要功能

- 可从[上游文档](https://github.com/google/perfetto/blob/6e22e37dfee158ce2c9e745c70e5959679e936d0/README.md)了解命令行、Python接口。
- **输入与输出**　运行指标 → 表格数据

### 环境要求

示例使用 Perfetto + Python。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`tracebox`](https://github.com/google/perfetto/blob/6e22e37dfee158ce2c9e745c70e5959679e936d0/README.md#L73) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/perfetto) 在 2026-12-30T14:29:23Z 记录了 7023 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-30T12:06:32Z · commit](https://github.com/google/perfetto/commit/6e22e37dfee158ce2c9e745c70e5959679e936d0)。

本次为文档复核，未安装或运行上游项目。

## English

Capture system traces and query scheduling and latency bottlenecks.

### Features

- [Upstream reference](https://github.com/google/perfetto/blob/6e22e37dfee158ce2c9e745c70e5959679e936d0/README.md) · CLI, Python SDK
- **Inputs and outputs**　metrics → tables

### Requirements

The example uses Perfetto + Python.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`tracebox`](https://github.com/google/perfetto/blob/6e22e37dfee158ce2c9e745c70e5959679e936d0/README.md#L73) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/perfetto) recorded 7023 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-30T12:06:32Z](https://github.com/google/perfetto/commit/6e22e37dfee158ce2c9e745c70e5959679e936d0).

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
    "id": "perfetto",
    "name": "perfetto",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/perfetto",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjcwOTE1MDI=",
    "category": "development",
    "summary": {
      "zh-CN": "采集系统跟踪，用查询分析调度、耗时与性能瓶颈。",
      "en": "Capture system traces and query scheduling and latency bottlenecks."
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
        "zh-CN": "采集系统跟踪，用查询分析调度、耗时与性能瓶颈。上游示例或接入说明见 tracebox。",
        "en": "Capture system traces and query scheduling and latency bottlenecks. See tracebox in the upstream reference."
      },
      "source_url": "https://github.com/google/perfetto/blob/6e22e37dfee158ce2c9e745c70e5959679e936d0/README.md#L73"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/perfetto/commit/6e22e37dfee158ce2c9e745c70e5959679e936d0",
        "occurred_at": "2026-12-30T12:06:32Z",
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
        "url": "https://github.com/google/perfetto/blob/6e22e37dfee158ce2c9e745c70e5959679e936d0/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/perfetto/blob/6e22e37dfee158ce2c9e745c70e5959679e936d0/README.md#L73"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/perfetto"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "capture-system-traces-query-scheduling-latency-bottlenecks",
        "developer-tooling"
      ],
      "inputs": [
        "system-metrics"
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
    "full_name": "google/perfetto",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyMjcwOTE1MDI=",
    "stargazers_count": 7023,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/perfetto"
  }
}
```

</details>
