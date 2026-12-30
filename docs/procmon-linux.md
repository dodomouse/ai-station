# ProcMon-Linux

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/ProcMon-Linux](https://github.com/microsoft/ProcMon-Linux)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4790 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

按进程筛选 Linux 系统调用，记录事件供故障排查。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/ProcMon-Linux/blob/dad42e7c646e4d2f5d3601d4d0d824d445166c82/README.md)了解命令行。
- **输入与输出**　运行指标 → 表格数据

### 环境要求

示例使用 Linux + SQLite。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`sudo procmon -p 10,20`](https://github.com/microsoft/ProcMon-Linux/blob/dad42e7c646e4d2f5d3601d4d0d824d445166c82/README.md#L44) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/ProcMon-Linux) 在 2026-12-30T14:29:26Z 记录了 4790 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-04T14:12:00Z · commit](https://github.com/microsoft/ProcMon-Linux/commit/dad42e7c646e4d2f5d3601d4d0d824d445166c82)。

本次为文档复核，未安装或运行上游项目。

## English

Filter Linux system calls by process and record diagnostic events.

### Features

- [Upstream reference](https://github.com/microsoft/ProcMon-Linux/blob/dad42e7c646e4d2f5d3601d4d0d824d445166c82/README.md) · CLI
- **Inputs and outputs**　metrics → tables

### Requirements

The example uses Linux + SQLite.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`sudo procmon -p 10,20`](https://github.com/microsoft/ProcMon-Linux/blob/dad42e7c646e4d2f5d3601d4d0d824d445166c82/README.md#L44) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/ProcMon-Linux) recorded 4790 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-11-04T14:12:00Z](https://github.com/microsoft/ProcMon-Linux/commit/dad42e7c646e4d2f5d3601d4d0d824d445166c82).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:37:11Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "procmon-linux",
    "name": "ProcMon-Linux",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/ProcMon-Linux",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzg3NDg3MDA=",
    "category": "development",
    "summary": {
      "zh-CN": "按进程筛选 Linux 系统调用，记录事件供故障排查。",
      "en": "Filter Linux system calls by process and record diagnostic events."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:37:11Z",
        "en": "2026-12-30T14:37:11Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "按进程筛选 Linux 系统调用，记录事件供故障排查。上游示例或接入说明见 sudo procmon -p 10,20。",
        "en": "Filter Linux system calls by process and record diagnostic events. See sudo procmon -p 10,20 in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/ProcMon-Linux/blob/dad42e7c646e4d2f5d3601d4d0d824d445166c82/README.md#L44"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/ProcMon-Linux/commit/dad42e7c646e4d2f5d3601d4d0d824d445166c82",
        "occurred_at": "2026-11-04T14:12:00Z",
        "reviewed_at": "2026-12-30T14:37:11Z",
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
        "url": "https://github.com/microsoft/ProcMon-Linux/blob/dad42e7c646e4d2f5d3601d4d0d824d445166c82/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/ProcMon-Linux/blob/dad42e7c646e4d2f5d3601d4d0d824d445166c82/README.md#L44"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/ProcMon-Linux"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "filter-linux-system-calls-by-process-record-diagnostic-events",
        "developer-tooling"
      ],
      "inputs": [
        "system-metrics"
      ],
      "outputs": [
        "sql-tabular-data"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [
        "linux-only"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/ProcMon-Linux",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkyNzg3NDg3MDA=",
    "stargazers_count": 4790,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/ProcMon-Linux"
  }
}
```

</details>
