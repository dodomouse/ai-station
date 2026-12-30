# mujoco_menagerie

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/mujoco_menagerie](https://github.com/google-deepmind/mujoco_menagerie)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4751 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

复用机器人场景和关节模型，在 MuJoCo 中查看结构与运动。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/README.md)了解数据集、命令行。
- **输入与输出**　三维场景 → 桌面画面

### 环境要求

示例使用 Python + MuJoCo。

### 使用限制

环境版本、随机种子和仿真步长会影响轨迹，仿真结果不能直接证明实机表现。

### 开始使用

1. 参照 [`python -m mujoco.viewer --mjcf mujoco_menagerie/unitree_go2/scene.xml`](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/README.md#L104) 核对所需文件和配置。
2. 固定初始条件，记录一次短回合的状态变化。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/mujoco_menagerie) 在 2026-12-30T14:29:23Z 记录了 4751 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-22T22:53:54Z · commit](https://github.com/google-deepmind/mujoco_menagerie/commit/0b8773ab17a2472e819ac366cd9f73d4df352435)。

本次为文档复核，未安装或运行上游项目。

## English

Load reusable robot scenes in MuJoCo and inspect joints and motion.

### Features

- [Upstream reference](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/README.md) · dataset, CLI
- **Inputs and outputs**　3D scenes → screenshots

### Requirements

The example uses Python + MuJoCo.

### Limitations

Environment version, seed and step size affect trajectories. Simulated results do not establish real-world performance.

### Getting started

1. Open the upstream instructions at [`python -m mujoco.viewer --mjcf mujoco_menagerie/unitree_go2/scene.xml`](https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/README.md#L104) and check the settings for that revision.
2. Fix the initial conditions and record state changes over a short episode.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/mujoco_menagerie) recorded 4751 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-22T22:53:54Z](https://github.com/google-deepmind/mujoco_menagerie/commit/0b8773ab17a2472e819ac366cd9f73d4df352435).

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
    "id": "mujoco-menagerie",
    "name": "mujoco_menagerie",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/mujoco_menagerie",
    "repo_node_id": "R_kgDOH8K1DQ",
    "category": "ai",
    "summary": {
      "zh-CN": "复用机器人场景和关节模型，在 MuJoCo 中查看结构与运动。",
      "en": "Load reusable robot scenes in MuJoCo and inspect joints and motion."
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
        "zh-CN": "复用机器人场景和关节模型，在 MuJoCo 中查看结构与运动。上游示例或接入说明见 python -m mujoco.viewer --mjcf mujoco_menagerie/unitree_go2/scene.xml。",
        "en": "Load reusable robot scenes in MuJoCo and inspect joints and motion. See python -m mujoco.viewer --mjcf mujoco_menagerie/unitree_go2/scene.xml in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/README.md#L104"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/mujoco_menagerie/commit/0b8773ab17a2472e819ac366cd9f73d4df352435",
        "occurred_at": "2026-12-22T22:53:54Z",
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
        "url": "https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/README.md#L104"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/mujoco_menagerie"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "dataset-corpus",
        "cli"
      ],
      "capabilities": [
        "load-reusable-robot-scenes-mujoco-inspect-joints-motion",
        "simulation-rollouts"
      ],
      "inputs": [
        "3d-mesh-scene"
      ],
      "outputs": [
        "desktop-screen"
      ],
      "platforms": [
        "linux"
      ],
      "constraints": [],
      "callable_entrypoint": "python -m mujoco.viewer --mjcf mujoco_menagerie/unitree_go2/scene.xml"
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/mujoco_menagerie",
    "repo_node_id": "R_kgDOH8K1DQ",
    "stargazers_count": 4751,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google-deepmind/mujoco_menagerie"
  }
}
```

</details>
