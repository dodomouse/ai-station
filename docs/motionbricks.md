# motionbricks

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/motionbricks](https://github.com/NVlabs/motionbricks)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | 图像与音视频 / Images, audio and video |
| 状态 / Status | 已收录 / Included |
| Star | 2112 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

根据给定姿态目标补全中间动作，为角色和机器人生成连续动画。

### 环境要求

示例环境为 Python, uv, TensorRT, NVIDIA GPU。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/motionbricks/blob/54fc563aeaaf819a753d72cc9fdc6713989cdd43/README.md)。

### 使用限制

需要模型资产和 TensorRT，演示在 x86-64 的 Windows 与 Linux 上测试。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/motionbricks/blob/54fc563aeaaf819a753d72cc9fdc6713989cdd43/README.md#L94)，按示例准备输入和参数。入口为 `uv run python -m app.inbetweener_demo`。
2. 在仿真中回放一个短序列，检查坐标系、时间步长和动作范围。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/motionbricks)于 2026-12-30T14:29:20Z 记录 2112 Star，达到 1,000 Star 的收录门槛。[2026-10-23 的提交](https://github.com/NVlabs/motionbricks/commit/54fc563aeaaf819a753d72cc9fdc6713989cdd43)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Fill in motion between target poses to animate characters and robots continuously.

### Requirements

The example uses Python, uv, TensorRT, NVIDIA GPU. See the [project guide at the reviewed revision](https://github.com/NVlabs/motionbricks/blob/54fc563aeaaf819a753d72cc9fdc6713989cdd43/README.md) for setup details.

### Limitations

Obtain the model assets and TensorRT. Upstream tested its demos on x86-64 Windows and Linux.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/motionbricks/blob/54fc563aeaaf819a753d72cc9fdc6713989cdd43/README.md#L94) to prepare the inputs and arguments for `uv run python -m app.inbetweener_demo`.
2. Replay a short sequence in simulation and inspect coordinate frames, time steps and action ranges.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/motionbricks) snapshot at 2026-12-30T14:29:20Z recorded 2112 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-23](https://github.com/NVlabs/motionbricks/commit/54fc563aeaaf819a753d72cc9fdc6713989cdd43) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "motionbricks",
    "name": "motionbricks",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/motionbricks",
    "repo_node_id": "R_kgDOSI5xSw",
    "category": "media",
    "summary": {
      "zh-CN": "根据给定姿态目标补全中间动作，为角色和机器人生成连续动画。",
      "en": "Fill in motion between target poses to animate characters and robots continuously."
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
        "zh-CN": "根据给定姿态目标补全中间动作，为角色和机器人生成连续动画。",
        "en": "Fill in motion between target poses to animate characters and robots continuously."
      },
      "source_url": "https://github.com/NVlabs/motionbricks/blob/54fc563aeaaf819a753d72cc9fdc6713989cdd43/README.md#L94"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/motionbricks/commit/54fc563aeaaf819a753d72cc9fdc6713989cdd43",
        "occurred_at": "2026-10-23T18:27:32Z",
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
        "url": "https://github.com/NVlabs/motionbricks/blob/54fc563aeaaf819a753d72cc9fdc6713989cdd43/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/motionbricks/blob/54fc563aeaaf819a753d72cc9fdc6713989cdd43/README.md#L94"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/motionbricks"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "cli"
      ],
      "capabilities": [
        "motion-inbetweening",
        "character-animation"
      ],
      "inputs": [
        "sensor-telemetry"
      ],
      "outputs": [
        "3d-mesh-scene"
      ],
      "platforms": [
        "linux",
        "windows",
        "cuda-gpu"
      ],
      "callable_entrypoint": "uv run python -m app.inbetweener_demo",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVlabs/motionbricks",
    "stargazers_count": 2112,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/motionbricks",
    "repo_node_id": "R_kgDOSI5xSw",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
