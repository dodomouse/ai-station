# ProtoMotions

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/ProtoMotions](https://github.com/NVlabs/ProtoMotions)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2544 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

在人形机器人仿真环境中回放动作数据，比较多个并行环境里的姿态轨迹。

### 环境要求

示例环境为 Python, ProtoMotions。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/ProtoMotions/blob/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d/README.md)。

### 使用限制

需为选定的模拟器准备依赖和动作库，运动学回放无法评估控制器稳定性。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/ProtoMotions/blob/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d/examples/env_kinematic_playback.py#L12)，按示例准备输入和参数。入口为 `python examples/env_kinematic_playback.py`。
2. 在仿真中回放一个短序列，检查坐标系、时间步长和动作范围。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/ProtoMotions)于 2026-12-30T14:29:20Z 记录 2544 Star，达到 1,000 Star 的收录门槛。[2026-12-01 的提交](https://github.com/NVlabs/ProtoMotions/commit/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Replay humanoid motion data and compare pose trajectories across parallel simulation environments.

### Requirements

The example uses Python, ProtoMotions. See the [project guide at the reviewed revision](https://github.com/NVlabs/ProtoMotions/blob/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d/README.md) for setup details.

### Limitations

Prepare simulator dependencies and motion assets. Kinematic playback alone cannot assess controller stability.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/ProtoMotions/blob/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d/examples/env_kinematic_playback.py#L12) to prepare the inputs and arguments for `python examples/env_kinematic_playback.py`.
2. Replay a short sequence in simulation and inspect coordinate frames, time steps and action ranges.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/ProtoMotions) snapshot at 2026-12-30T14:29:20Z recorded 2544 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-01](https://github.com/NVlabs/ProtoMotions/commit/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:48:28Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "protomotions",
    "name": "ProtoMotions",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/ProtoMotions",
    "repo_node_id": "R_kgDOM2R7UQ",
    "category": "ai",
    "summary": {
      "zh-CN": "在人形机器人仿真环境中回放动作数据，比较多个并行环境里的姿态轨迹。",
      "en": "Replay humanoid motion data and compare pose trajectories across parallel simulation environments."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:48:28Z",
        "en": "2026-12-30T14:48:28Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "在人形机器人仿真环境中回放动作数据，比较多个并行环境里的姿态轨迹。",
        "en": "Replay humanoid motion data and compare pose trajectories across parallel simulation environments."
      },
      "source_url": "https://github.com/NVlabs/ProtoMotions/blob/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d/examples/env_kinematic_playback.py#L12"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/ProtoMotions/commit/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d",
        "occurred_at": "2026-12-01T19:38:30Z",
        "reviewed_at": "2026-12-30T14:48:28Z",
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
        "url": "https://github.com/NVlabs/ProtoMotions/blob/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/ProtoMotions/blob/ad3be4df7d0841c30d2cb1e26d2a60262ce43b6d/examples/env_kinematic_playback.py#L12"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/ProtoMotions"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "humanoid-simulation",
        "motion-playback"
      ],
      "inputs": [
        "sensor-telemetry"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python examples/env_kinematic_playback.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/ProtoMotions",
    "stargazers_count": 2544,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/ProtoMotions",
    "repo_node_id": "R_kgDOM2R7UQ",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
