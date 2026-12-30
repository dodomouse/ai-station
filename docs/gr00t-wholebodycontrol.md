# GR00T-WholeBodyControl

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/GR00T-WholeBodyControl](https://github.com/NVlabs/GR00T-WholeBodyControl)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 4047 |
| 评估时间 / Evaluated at | 2026-12-30T14:48:28Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

获取人形机器人全身控制策略，在仿真中研究姿态跟踪和动作响应。

### 环境要求

示例环境为 Python, MuJoCo, SONIC。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md)。

### 使用限制

下载脚本只准备检查点，MuJoCo 需要独立的 .venv_sim 环境和配套观测配置。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md#L118)，按示例准备输入和参数。入口为 `python download_from_hf.py`。
2. 在仿真中回放一个短序列，检查坐标系、时间步长和动作范围。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/GR00T-WholeBodyControl)于 2026-12-30T14:29:20Z 记录 4047 Star，达到 1,000 Star 的收录门槛。[2026-11-03 的提交](https://github.com/NVlabs/GR00T-WholeBodyControl/commit/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Load humanoid whole-body policies to study pose tracking and movement responses in simulation.

### Requirements

The example uses Python, MuJoCo, SONIC. See the [project guide at the reviewed revision](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md) for setup details.

### Limitations

The downloader only fetches checkpoints. Use the dedicated .venv_sim environment and matching observation configuration.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md#L118) to prepare the inputs and arguments for `python download_from_hf.py`.
2. Replay a short sequence in simulation and inspect coordinate frames, time steps and action ranges.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/GR00T-WholeBodyControl) snapshot at 2026-12-30T14:29:20Z recorded 4047 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-11-03](https://github.com/NVlabs/GR00T-WholeBodyControl/commit/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "gr00t-wholebodycontrol",
    "name": "GR00T-WholeBodyControl",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/GR00T-WholeBodyControl",
    "repo_node_id": "R_kgDOQPmCyw",
    "category": "ai",
    "summary": {
      "zh-CN": "获取人形机器人全身控制策略，在仿真中研究姿态跟踪和动作响应。",
      "en": "Load humanoid whole-body policies to study pose tracking and movement responses in simulation."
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
        "zh-CN": "获取人形机器人全身控制策略，在仿真中研究姿态跟踪和动作响应。",
        "en": "Load humanoid whole-body policies to study pose tracking and movement responses in simulation."
      },
      "source_url": "https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md#L118"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/GR00T-WholeBodyControl/commit/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda",
        "occurred_at": "2026-11-03T00:27:13Z",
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
        "url": "https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md#L118"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/GR00T-WholeBodyControl"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "cli",
        "python-sdk"
      ],
      "capabilities": [
        "humanoid-control",
        "motion-policy-evaluation"
      ],
      "inputs": [
        "sensor-telemetry",
        "model-weights"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "python download_from_hf.py",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/GR00T-WholeBodyControl",
    "stargazers_count": 4047,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/GR00T-WholeBodyControl",
    "repo_node_id": "R_kgDOQPmCyw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
