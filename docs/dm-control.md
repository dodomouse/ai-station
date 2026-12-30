# dm_control

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/dm_control](https://github.com/google-deepmind/dm_control)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4770 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

加载物理控制环境，模拟动作并读取状态和奖励。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/README.md)了解Python接口。
- **输入与输出**　源代码 → 传感器数据

### 环境要求

示例使用 Python + MuJoCo。

### 使用限制

环境版本、随机种子和仿真步长会影响轨迹，仿真结果不能直接证明实机表现。

### 开始使用

1. 参照 [`pip install dm_control`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/README.md#L58) 核对所需文件和配置。
2. 固定初始条件，记录一次短回合的状态变化。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/dm_control) 在 2026-12-30T14:29:23Z 记录了 4770 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-16T20:36:45Z · commit](https://github.com/google-deepmind/dm_control/commit/45eab8c8187dcc87cb460cceb336c6da6a363226)。

本次为文档复核，未安装或运行上游项目。

## English

Load physics control environments and observe states and rewards after actions.

### Features

- [Upstream reference](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/README.md) · Python SDK
- **Inputs and outputs**　code → observations

### Requirements

The example uses Python + MuJoCo.

### Limitations

Environment version, seed and step size affect trajectories. Simulated results do not establish real-world performance.

### Getting started

1. Open the upstream instructions at [`pip install dm_control`](https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/README.md#L58) and check the settings for that revision.
2. Fix the initial conditions and record state changes over a short episode.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/dm_control) recorded 4770 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-16T20:36:45Z](https://github.com/google-deepmind/dm_control/commit/45eab8c8187dcc87cb460cceb336c6da6a363226).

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
    "id": "dm-control",
    "name": "dm_control",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/dm_control",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTU3NDQxMjI=",
    "category": "ai",
    "summary": {
      "zh-CN": "加载物理控制环境，模拟动作并读取状态和奖励。",
      "en": "Load physics control environments and observe states and rewards after actions."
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
        "zh-CN": "加载物理控制环境，模拟动作并读取状态和奖励。上游示例或接入说明见 pip install dm_control。",
        "en": "Load physics control environments and observe states and rewards after actions. See pip install dm_control in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/README.md#L58"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/dm_control/commit/45eab8c8187dcc87cb460cceb336c6da6a363226",
        "occurred_at": "2026-12-16T20:36:45Z",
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
        "url": "https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/dm_control/blob/45eab8c8187dcc87cb460cceb336c6da6a363226/README.md#L58"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/dm_control"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "load-physics-control-environments-observe-states-rewards-after-actions",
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
      "callable_entrypoint": "pip install dm_control"
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/dm_control",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxMTU3NDQxMjI=",
    "stargazers_count": 4770,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-deepmind/dm_control"
  }
}
```

</details>
