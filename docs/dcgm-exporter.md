# dcgm-exporter

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/dcgm-exporter](https://github.com/NVIDIA/dcgm-exporter)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 部署与运维 / Deployment and operations |
| 状态 / Status | 已收录 / Included |
| Star | 1972 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

将 GPU 利用率和显存等遥测数据公开为 Prometheus 指标，用于跟踪训练负载。

### 环境要求

示例环境为 NVIDIA DCGM, Prometheus, Linux。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/dcgm-exporter/blob/517dd340bea6a7af9688a0f39992b203aec21bfe/README.md)。

### 使用限制

应使用与导出器版本配套的 DCGM，并核对抓取端口和部署配置。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/dcgm-exporter/blob/517dd340bea6a7af9688a0f39992b203aec21bfe/cmd/dcgm-exporter/main.go#L17)，按示例准备输入和参数。入口为 `dcgm-exporter`。
2. 对照一个已知负载，检查采集时间和指标值。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/dcgm-exporter)于 2026-12-30T14:29:20Z 记录 1972 Star，达到 1,000 Star 的收录门槛。[2026-11-30 的提交](https://github.com/NVIDIA/dcgm-exporter/commit/517dd340bea6a7af9688a0f39992b203aec21bfe)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Expose GPU utilization and memory telemetry as Prometheus metrics for monitoring training workloads.

### Requirements

The example uses NVIDIA DCGM, Prometheus, Linux. See the [project guide at the reviewed revision](https://github.com/NVIDIA/dcgm-exporter/blob/517dd340bea6a7af9688a0f39992b203aec21bfe/README.md) for setup details.

### Limitations

Match DCGM to the exporter release and align the scrape port with the deployment configuration.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/dcgm-exporter/blob/517dd340bea6a7af9688a0f39992b203aec21bfe/cmd/dcgm-exporter/main.go#L17) to prepare the inputs and arguments for `dcgm-exporter`.
2. Compare collection times and metric values against a known workload.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/dcgm-exporter) snapshot at 2026-12-30T14:29:20Z recorded 1972 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-30](https://github.com/NVIDIA/dcgm-exporter/commit/517dd340bea6a7af9688a0f39992b203aec21bfe) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:50:51Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "dcgm-exporter",
    "name": "dcgm-exporter",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/dcgm-exporter",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTUwMzkyMDA=",
    "category": "operations",
    "summary": {
      "zh-CN": "将 GPU 利用率和显存等遥测数据公开为 Prometheus 指标，用于跟踪训练负载。",
      "en": "Expose GPU utilization and memory telemetry as Prometheus metrics for monitoring training workloads."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:50:51Z",
        "en": "2026-12-30T14:50:51Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "将 GPU 利用率和显存等遥测数据公开为 Prometheus 指标，用于跟踪训练负载。",
        "en": "Expose GPU utilization and memory telemetry as Prometheus metrics for monitoring training workloads."
      },
      "source_url": "https://github.com/NVIDIA/dcgm-exporter/blob/517dd340bea6a7af9688a0f39992b203aec21bfe/cmd/dcgm-exporter/main.go#L17"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/dcgm-exporter/commit/517dd340bea6a7af9688a0f39992b203aec21bfe",
        "occurred_at": "2026-11-30T20:48:23Z",
        "reviewed_at": "2026-12-30T14:50:51Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "GitHub 记录了复核日前三个日历月内的提交。",
          "en": "This commit falls within the three calendar months before review."
        }
      }
    ],
    "sources": [
      {
        "title": "项目说明 / Project guide",
        "url": "https://github.com/NVIDIA/dcgm-exporter/blob/517dd340bea6a7af9688a0f39992b203aec21bfe/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/dcgm-exporter/blob/517dd340bea6a7af9688a0f39992b203aec21bfe/cmd/dcgm-exporter/main.go#L17"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/dcgm-exporter"
      }
    ],
    "ai_profile": {
      "subdomain": "observability-storage-systems",
      "interfaces": [
        "http-api"
      ],
      "capabilities": [
        "gpu-telemetry",
        "prometheus-export"
      ],
      "inputs": [
        "system-metrics"
      ],
      "outputs": [
        "system-metrics"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "callable_entrypoint": "dcgm-exporter",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/dcgm-exporter",
    "stargazers_count": 1972,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/dcgm-exporter",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzOTUwMzkyMDA=",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
