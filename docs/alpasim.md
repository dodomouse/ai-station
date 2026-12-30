# alpasim

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/alpasim](https://github.com/NVlabs/alpasim)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1360 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

把传感器渲染、车辆运动和驾驶模型连接成闭环仿真，记录每次行驶的轨迹。

### 环境要求

示例环境为 Docker, uv, NVIDIA GPU。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/alpasim/blob/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d/README.md)。

### 使用限制

单卡教程需预先获取对应驾驶模型与场景资产，并指定日志目录。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/alpasim/blob/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d/docs/TUTORIAL.md#L50)，按示例准备输入和参数。入口为 `uv run alpasim_wizard`。
2. 在仿真中回放一个短序列，检查坐标系、时间步长和动作范围。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/alpasim)于 2026-12-30T14:29:20Z 记录 1360 Star，达到 1,000 Star 的收录门槛。[2026-12-15 的提交](https://github.com/NVlabs/alpasim/commit/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Connect sensor rendering, vehicle motion and driving models in closed-loop simulation and log each rollout.

### Requirements

The example uses Docker, uv, NVIDIA GPU. See the [project guide at the reviewed revision](https://github.com/NVlabs/alpasim/blob/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d/README.md) for setup details.

### Limitations

Download the driver model and scene assets for the single-GPU tutorial and set a log directory.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/alpasim/blob/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d/docs/TUTORIAL.md#L50) to prepare the inputs and arguments for `uv run alpasim_wizard`.
2. Replay a short sequence in simulation and inspect coordinate frames, time steps and action ranges.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/alpasim) snapshot at 2026-12-30T14:29:20Z recorded 1360 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-15](https://github.com/NVlabs/alpasim/commit/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:52:12Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "alpasim",
    "name": "alpasim",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/alpasim",
    "repo_node_id": "R_kgDOP7zcmw",
    "category": "ai",
    "summary": {
      "zh-CN": "把传感器渲染、车辆运动和驾驶模型连接成闭环仿真，记录每次行驶的轨迹。",
      "en": "Connect sensor rendering, vehicle motion and driving models in closed-loop simulation and log each rollout."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:52:12Z",
        "en": "2026-12-30T14:52:12Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把传感器渲染、车辆运动和驾驶模型连接成闭环仿真，记录每次行驶的轨迹。",
        "en": "Connect sensor rendering, vehicle motion and driving models in closed-loop simulation and log each rollout."
      },
      "source_url": "https://github.com/NVlabs/alpasim/blob/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d/docs/TUTORIAL.md#L50"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/alpasim/commit/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d",
        "occurred_at": "2026-12-15T10:52:03Z",
        "reviewed_at": "2026-12-30T14:52:12Z",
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
        "url": "https://github.com/NVlabs/alpasim/blob/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/alpasim/blob/8f5b8941db56cf3aaaa6bfdb5f5a565ed35fc90d/docs/TUTORIAL.md#L50"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/alpasim"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "driving-simulation",
        "sensor-rendering"
      ],
      "inputs": [
        "sensor-telemetry"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "docker",
        "cuda-gpu"
      ],
      "callable_entrypoint": "uv run alpasim_wizard",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/alpasim",
    "stargazers_count": 1360,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/alpasim",
    "repo_node_id": "R_kgDOP7zcmw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
