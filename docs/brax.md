# brax

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/brax](https://github.com/google/brax)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 3293 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

并行模拟刚体运动，比较不同物理管线中的轨迹。

### 主要功能

- 可从[上游文档](https://github.com/google/brax/blob/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05/README.md)了解Python接口。
- **输入与输出**　源代码 → 传感器数据

### 环境要求

示例使用 Colab + JAX。

### 使用限制

上游已停止维护 Brax，复现实验前应固定依赖与版本。

### 开始使用

1. 参照 [`notebooks/basics.ipynb`](https://github.com/google/brax/blob/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05/README.md#L51) 核对所需文件和配置。
2. 固定初始条件，记录一次短回合的状态变化。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/brax) 在 2026-12-30T14:30:46Z 记录了 3293 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T20:51:42Z · commit](https://github.com/google/brax/commit/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05)。

本次为文档复核，未安装或运行上游项目。

## English

Simulate rigid bodies in parallel and compare trajectories across physics pipelines.

### Features

- [Upstream reference](https://github.com/google/brax/blob/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05/README.md) · Python SDK
- **Inputs and outputs**　code → observations

### Requirements

The example uses Colab + JAX.

### Limitations

Upstream no longer maintains Brax. Pin versions for reproducibility.

### Getting started

1. Open the upstream instructions at [`notebooks/basics.ipynb`](https://github.com/google/brax/blob/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05/README.md#L51) and check the settings for that revision.
2. Fix the initial conditions and record state changes over a short episode.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/brax) recorded 3293 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T20:51:42Z](https://github.com/google/brax/commit/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05).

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
    "id": "brax",
    "name": "brax",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/brax",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzMzMTA3NjQ=",
    "category": "ai",
    "summary": {
      "zh-CN": "并行模拟刚体运动，比较不同物理管线中的轨迹。",
      "en": "Simulate rigid bodies in parallel and compare trajectories across physics pipelines."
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
        "zh-CN": "并行模拟刚体运动，比较不同物理管线中的轨迹。上游示例或接入说明见 notebooks/basics.ipynb。",
        "en": "Simulate rigid bodies in parallel and compare trajectories across physics pipelines. See notebooks/basics.ipynb in the upstream reference."
      },
      "source_url": "https://github.com/google/brax/blob/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05/README.md#L51"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/brax/commit/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05",
        "occurred_at": "2026-12-21T20:51:42Z",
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
        "url": "https://github.com/google/brax/blob/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/brax/blob/2b801328b93ddfb85dfcbaa1e8d959e4e50c8c05/README.md#L51"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/brax"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "simulate-rigid-bodies-parallel-compare-trajectories-across-physics-pipeline",
        "simulation-rollouts"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "browser"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google/brax",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkzNzMzMTA3NjQ=",
    "stargazers_count": 3293,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google/brax"
  }
}
```

</details>
