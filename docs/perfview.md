# perfview

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/perfview](https://github.com/microsoft/perfview)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 4800 |
| 评估时间 / Evaluated at | 2026-12-30T14:37:11Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:26Z |

## 中文

采集并分析性能跟踪，定位 CPU 热点和内存分配来源。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/perfview/blob/60db56b23ebf8995fcd202012c5ff070f1fb52ef/README.md)了解桌面应用。
- **输入与输出**　运行指标 → 文本

### 环境要求

示例使用 Windows + .NET。

### 使用限制

命令参数和默认配置可能随版本变化，批量执行前先核对作用路径和输出。

### 开始使用

1. 参照 [`PerfView.exe`](https://github.com/microsoft/perfview/blob/60db56b23ebf8995fcd202012c5ff070f1fb52ef/README.md#L103) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/perfview) 在 2026-12-30T14:29:26Z 记录了 4800 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-10T16:25:45Z · commit](https://github.com/microsoft/perfview/commit/60db56b23ebf8995fcd202012c5ff070f1fb52ef)。

本次为文档复核，未安装或运行上游项目。

## English

Analyze performance traces and identify CPU hotspots and memory allocations.

### Features

- [Upstream reference](https://github.com/microsoft/perfview/blob/60db56b23ebf8995fcd202012c5ff070f1fb52ef/README.md) · desktop app
- **Inputs and outputs**　metrics → text

### Requirements

The example uses Windows + .NET.

### Limitations

Options and defaults can change between releases. Verify paths and output before a batch run.

### Getting started

1. Open the upstream instructions at [`PerfView.exe`](https://github.com/microsoft/perfview/blob/60db56b23ebf8995fcd202012c5ff070f1fb52ef/README.md#L103) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/perfview) recorded 4800 stars at 2026-12-30T14:29:26Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-10T16:25:45Z](https://github.com/microsoft/perfview/commit/60db56b23ebf8995fcd202012c5ff070f1fb52ef).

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
    "id": "perfview",
    "name": "perfview",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/perfview",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzAxMDY3Mw==",
    "category": "development",
    "summary": {
      "zh-CN": "采集并分析性能跟踪，定位 CPU 热点和内存分配来源。",
      "en": "Analyze performance traces and identify CPU hotspots and memory allocations."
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
        "zh-CN": "采集并分析性能跟踪，定位 CPU 热点和内存分配来源。上游示例或接入说明见 PerfView.exe。",
        "en": "Analyze performance traces and identify CPU hotspots and memory allocations. See PerfView.exe in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/perfview/blob/60db56b23ebf8995fcd202012c5ff070f1fb52ef/README.md#L103"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/perfview/commit/60db56b23ebf8995fcd202012c5ff070f1fb52ef",
        "occurred_at": "2026-12-10T16:25:45Z",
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
        "url": "https://github.com/microsoft/perfview/blob/60db56b23ebf8995fcd202012c5ff070f1fb52ef/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/perfview/blob/60db56b23ebf8995fcd202012c5ff070f1fb52ef/README.md#L103"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/perfview"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "desktop-app"
      ],
      "capabilities": [
        "analyze-performance-traces-identify-cpu-hotspots-memory-allocations",
        "developer-tooling"
      ],
      "inputs": [
        "system-metrics"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "windows"
      ],
      "constraints": [
        "windows-only"
      ],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/perfview",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzMzAxMDY3Mw==",
    "stargazers_count": 4800,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:26Z",
    "source_url": "https://api.github.com/repos/microsoft/perfview"
  }
}
```

</details>
