# mujoco_mpc

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/mujoco_mpc](https://github.com/google-deepmind/mujoco_mpc)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1802 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在物理仿真中滚动优化控制序列，实现实时运动控制。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/mujoco_mpc/blob/ff572a21e7c2bf9fda62e1862a758da7e9a8719b/README.md)了解Python接口、C/C++接口。
- **输入与输出**　源代码 → 传感器数据

### 环境要求

示例使用 MuJoCo + MJPC。

### 使用限制

环境版本、随机种子和仿真步长会影响轨迹，仿真结果不能直接证明实机表现。

### 开始使用

1. 参照 [`Example tasks`](https://github.com/google-deepmind/mujoco_mpc/blob/ff572a21e7c2bf9fda62e1862a758da7e9a8719b/README.md#L55) 核对所需文件和配置。
2. 固定初始条件，记录一次短回合的状态变化。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/mujoco_mpc) 在 2026-12-30T14:30:46Z 记录了 1802 Star，达到总量 1,000 的门槛。近期活动见 [2026-11-26T01:43:37Z · issue](https://github.com/google-deepmind/mujoco_mpc/issues/413)。

本次为文档复核，未安装或运行上游项目。

## English

Optimize action sequences in physics simulation for real-time predictive control.

### Features

- [Upstream reference](https://github.com/google-deepmind/mujoco_mpc/blob/ff572a21e7c2bf9fda62e1862a758da7e9a8719b/README.md) · Python SDK, C/C++ SDK
- **Inputs and outputs**　code → observations

### Requirements

The example uses MuJoCo + MJPC.

### Limitations

Environment version, seed and step size affect trajectories. Simulated results do not establish real-world performance.

### Getting started

1. Open the upstream instructions at [`Example tasks`](https://github.com/google-deepmind/mujoco_mpc/blob/ff572a21e7c2bf9fda62e1862a758da7e9a8719b/README.md#L55) and check the settings for that revision.
2. Fix the initial conditions and record state changes over a short episode.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/mujoco_mpc) recorded 1802 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [issue dated 2026-11-26T01:43:37Z](https://github.com/google-deepmind/mujoco_mpc/issues/413).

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
    "id": "mujoco-mpc",
    "name": "mujoco_mpc",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/mujoco_mpc",
    "repo_node_id": "R_kgDOIiaQHQ",
    "category": "ai",
    "summary": {
      "zh-CN": "在物理仿真中滚动优化控制序列，实现实时运动控制。",
      "en": "Optimize action sequences in physics simulation for real-time predictive control."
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
        "zh-CN": "在物理仿真中滚动优化控制序列，实现实时运动控制。上游示例或接入说明见 Example tasks。",
        "en": "Optimize action sequences in physics simulation for real-time predictive control. See Example tasks in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/mujoco_mpc/blob/ff572a21e7c2bf9fda62e1862a758da7e9a8719b/README.md#L55"
    },
    "activity_evidence": [
      {
        "type": "issue",
        "url": "https://github.com/google-deepmind/mujoco_mpc/issues/413",
        "occurred_at": "2026-11-26T01:43:37Z",
        "reviewed_at": "2026-12-30T14:44:35Z",
        "qualifies": true,
        "reason": {
          "zh-CN": "该 issue 的时间在复核日前三个日历月内。",
          "en": "This issue falls within the three-calendar-month review window."
        }
      }
    ],
    "sources": [
      {
        "title": "上游文档 / Upstream reference",
        "url": "https://github.com/google-deepmind/mujoco_mpc/blob/ff572a21e7c2bf9fda62e1862a758da7e9a8719b/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/mujoco_mpc/blob/ff572a21e7c2bf9fda62e1862a758da7e9a8719b/README.md#L55"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/mujoco_mpc"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk",
        "c-cpp-sdk"
      ],
      "capabilities": [
        "optimize-action-sequences-physics-simulation-real-time-predictive-control",
        "simulation-rollouts"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": null
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/mujoco_mpc",
    "repo_node_id": "R_kgDOIiaQHQ",
    "stargazers_count": 1802,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/mujoco_mpc"
  }
}
```

</details>
