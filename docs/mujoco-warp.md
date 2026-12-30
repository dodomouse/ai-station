# mujoco_warp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google-deepmind/mujoco_warp](https://github.com/google-deepmind/mujoco_warp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1773 |
| 评估时间 / Evaluated at | 2026-12-30T14:44:35Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:30:46Z |

## 中文

在 GPU 上并行运行机器人仿真，通过基准脚本观察吞吐与场景。

### 主要功能

- 可从[上游文档](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/README.md)了解Python接口。
- **输入与输出**　源代码 → 传感器数据

### 环境要求

示例使用 Python + MuJoCo Warp + NVIDIA GPU。

### 使用限制

环境版本、随机种子和仿真步长会影响轨迹，仿真结果不能直接证明实机表现。

### 开始使用

1. 参照 [`python benchmarks/run.py -f unitree_g1_flat --view`](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/README.md#L20) 核对所需文件和配置。
2. 固定初始条件，记录一次短回合的状态变化。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google-deepmind/mujoco_warp) 在 2026-12-30T14:30:46Z 记录了 1773 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-21T09:30:29Z · commit](https://github.com/google-deepmind/mujoco_warp/commit/f2d09aeae2b6350805e04937d64735ff13b1d26c)。

本次为文档复核，未安装或运行上游项目。

## English

Parallelize robot simulation on GPUs and inspect benchmark scenes and throughput.

### Features

- [Upstream reference](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/README.md) · Python SDK
- **Inputs and outputs**　code → observations

### Requirements

The example uses Python + MuJoCo Warp + NVIDIA GPU.

### Limitations

Environment version, seed and step size affect trajectories. Simulated results do not establish real-world performance.

### Getting started

1. Open the upstream instructions at [`python benchmarks/run.py -f unitree_g1_flat --view`](https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/README.md#L20) and check the settings for that revision.
2. Fix the initial conditions and record state changes over a short episode.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google-deepmind/mujoco_warp) recorded 1773 stars at 2026-12-30T14:30:46Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-21T09:30:29Z](https://github.com/google-deepmind/mujoco_warp/commit/f2d09aeae2b6350805e04937d64735ff13b1d26c).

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
    "id": "mujoco-warp",
    "name": "mujoco_warp",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google-deepmind/mujoco_warp",
    "repo_node_id": "R_kgDOOKPxNg",
    "category": "ai",
    "summary": {
      "zh-CN": "在 GPU 上并行运行机器人仿真，通过基准脚本观察吞吐与场景。",
      "en": "Parallelize robot simulation on GPUs and inspect benchmark scenes and throughput."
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
        "zh-CN": "在 GPU 上并行运行机器人仿真，通过基准脚本观察吞吐与场景。上游示例或接入说明见 python benchmarks/run.py -f unitree_g1_flat --view。",
        "en": "Parallelize robot simulation on GPUs and inspect benchmark scenes and throughput. See python benchmarks/run.py -f unitree_g1_flat --view in the upstream reference."
      },
      "source_url": "https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/README.md#L20"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google-deepmind/mujoco_warp/commit/f2d09aeae2b6350805e04937d64735ff13b1d26c",
        "occurred_at": "2026-12-21T09:30:29Z",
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
        "url": "https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google-deepmind/mujoco_warp/blob/f2d09aeae2b6350805e04937d64735ff13b1d26c/README.md#L20"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google-deepmind/mujoco_warp"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "parallelize-robot-simulation-gpus-inspect-benchmark-scenes-throughput",
        "simulation-rollouts"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "linux",
        "cuda-gpu"
      ],
      "constraints": [],
      "callable_entrypoint": "python benchmarks/run.py -f unitree_g1_flat --view"
    }
  },
  "snapshot": {
    "full_name": "google-deepmind/mujoco_warp",
    "repo_node_id": "R_kgDOOKPxNg",
    "stargazers_count": 1773,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:30:46Z",
    "source_url": "https://api.github.com/repos/google-deepmind/mujoco_warp"
  }
}
```

</details>
