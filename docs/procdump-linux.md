# ProcDump-Linux

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[microsoft/ProcDump-Linux](https://github.com/microsoft/ProcDump-Linux)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 开发辅助 / Development |
| 状态 / Status | 已收录 / Included |
| Star | 3091 |
| 评估时间 / Evaluated at | 2026-12-30T14:47:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:51Z |

## 中文

按 CPU 使用率等条件触发进程转储，为离线性能诊断采集样本。

### 主要功能

- 可从[上游文档](https://github.com/microsoft/ProcDump-Linux/blob/2f83148dbc62da574a953a5eaaeb38b499847cd0/README.md)了解命令行。
- **输入与输出**　运行指标 → 二进制文件

### 环境要求

示例使用 Linux 或 macOS。

### 使用限制

转储可能包含进程内的敏感数据，仅在获准的测试环境采集。

### 开始使用

1. 参照 [`CPU_Usage`](https://github.com/microsoft/ProcDump-Linux/blob/2f83148dbc62da574a953a5eaaeb38b499847cd0/README.md#L61) 核对所需文件和配置。
2. 先对单个样例执行操作，查看输出和退出状态。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/microsoft/ProcDump-Linux) 在 2026-12-30T14:30:51Z 记录了 3091 Star，达到总量 1,000 的门槛。近期活动见 [2026-10-28T22:42:36Z · commit](https://github.com/microsoft/ProcDump-Linux/commit/2f83148dbc62da574a953a5eaaeb38b499847cd0)。

本次为文档复核，未安装或运行上游项目。

## English

Trigger process dumps at CPU thresholds and collect offline diagnostic samples.

### Features

- [Upstream reference](https://github.com/microsoft/ProcDump-Linux/blob/2f83148dbc62da574a953a5eaaeb38b499847cd0/README.md) · CLI
- **Inputs and outputs**　metrics → binaries

### Requirements

The example uses Linux or macOS.

### Limitations

Dumps may contain sensitive process data. Collect only in authorized test environments.

### Getting started

1. Open the upstream instructions at [`CPU_Usage`](https://github.com/microsoft/ProcDump-Linux/blob/2f83148dbc62da574a953a5eaaeb38b499847cd0/README.md#L61) and check the settings for that revision.
2. Run on one sample and inspect the output and exit status.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/microsoft/ProcDump-Linux) recorded 3091 stars at 2026-12-30T14:30:51Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-10-28T22:42:36Z](https://github.com/microsoft/ProcDump-Linux/commit/2f83148dbc62da574a953a5eaaeb38b499847cd0).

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
    "id": "procdump-linux",
    "name": "ProcDump-Linux",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "microsoft/ProcDump-Linux",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTAyOTcxMzM=",
    "category": "development",
    "summary": {
      "zh-CN": "按 CPU 使用率等条件触发进程转储，为离线性能诊断采集样本。",
      "en": "Trigger process dumps at CPU thresholds and collect offline diagnostic samples."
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
        "zh-CN": "按 CPU 使用率等条件触发进程转储，为离线性能诊断采集样本。上游示例或接入说明见 CPU_Usage。",
        "en": "Trigger process dumps at CPU thresholds and collect offline diagnostic samples. See CPU_Usage in the upstream reference."
      },
      "source_url": "https://github.com/microsoft/ProcDump-Linux/blob/2f83148dbc62da574a953a5eaaeb38b499847cd0/README.md#L61"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/microsoft/ProcDump-Linux/commit/2f83148dbc62da574a953a5eaaeb38b499847cd0",
        "occurred_at": "2026-10-28T22:42:36Z",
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
        "url": "https://github.com/microsoft/ProcDump-Linux/blob/2f83148dbc62da574a953a5eaaeb38b499847cd0/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/microsoft/ProcDump-Linux/blob/2f83148dbc62da574a953a5eaaeb38b499847cd0/README.md#L61"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/microsoft/ProcDump-Linux"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "trigger-process-dumps-at-cpu-thresholds-collect-offline-diagnostic-samples",
        "developer-tooling"
      ],
      "inputs": [
        "system-metrics"
      ],
      "outputs": [
        "firmware-binary"
      ],
      "platforms": [
        "linux",
        "macos"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "microsoft/ProcDump-Linux",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTAyOTcxMzM=",
    "stargazers_count": 3091,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:51Z",
    "source_url": "https://api.github.com/repos/microsoft/ProcDump-Linux"
  }
}
```

</details>
