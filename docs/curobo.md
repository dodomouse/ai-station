# curobo

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/curobo](https://github.com/NVlabs/curobo)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 2119 |
| 评估时间 / Evaluated at | 2026-12-30T14:50:51Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

从机器人关节角批量计算末端位姿，对位置误差求导以辅助运动规划。

### 环境要求

示例环境为 Python, cuRobo, CUDA。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/curobo/blob/6ff3042601382963acbd98f73a60f12a4540786c/README.md)。

### 使用限制

需加载匹配的机器人 YAML 描述，输入关节顺序和自由度必须与模型相符。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/curobo/blob/6ff3042601382963acbd98f73a60f12a4540786c/curobo/examples/getting_started/forward_kinematics.py#L77)，按示例准备输入和参数。入口为 `forward_kinematics_example`。
2. 给定一组固定关节角，核对末端位置、批量输出形状和反向梯度。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/curobo)于 2026-12-30T14:29:20Z 记录 2119 Star，达到 1,000 Star 的收录门槛。[2026-12-20 的提交](https://github.com/NVlabs/curobo/commit/6ff3042601382963acbd98f73a60f12a4540786c)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Compute end-effector poses in batches from joint angles and differentiate position loss for motion planning.

### Requirements

The example uses Python, cuRobo, CUDA. See the [project guide at the reviewed revision](https://github.com/NVlabs/curobo/blob/6ff3042601382963acbd98f73a60f12a4540786c/README.md) for setup details.

### Limitations

Load the matching robot YAML and align joint order and degrees of freedom with the model.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/curobo/blob/6ff3042601382963acbd98f73a60f12a4540786c/curobo/examples/getting_started/forward_kinematics.py#L77) to prepare the inputs and arguments for `forward_kinematics_example`.
2. Supply fixed joint angles and inspect the end-effector position, batch shape and gradients.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/curobo) snapshot at 2026-12-30T14:29:20Z recorded 2119 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-20](https://github.com/NVlabs/curobo/commit/6ff3042601382963acbd98f73a60f12a4540786c) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "curobo",
    "name": "curobo",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/curobo",
    "repo_node_id": "R_kgDOKgBfZg",
    "category": "ai",
    "summary": {
      "zh-CN": "从机器人关节角批量计算末端位姿，对位置误差求导以辅助运动规划。",
      "en": "Compute end-effector poses in batches from joint angles and differentiate position loss for motion planning."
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
        "zh-CN": "从机器人关节角批量计算末端位姿，对位置误差求导以辅助运动规划。",
        "en": "Compute end-effector poses in batches from joint angles and differentiate position loss for motion planning."
      },
      "source_url": "https://github.com/NVlabs/curobo/blob/6ff3042601382963acbd98f73a60f12a4540786c/curobo/examples/getting_started/forward_kinematics.py#L77"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/curobo/commit/6ff3042601382963acbd98f73a60f12a4540786c",
        "occurred_at": "2026-12-20T22:28:45Z",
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
        "url": "https://github.com/NVlabs/curobo/blob/6ff3042601382963acbd98f73a60f12a4540786c/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/curobo/blob/6ff3042601382963acbd98f73a60f12a4540786c/curobo/examples/getting_started/forward_kinematics.py#L77"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/curobo"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "forward-kinematics",
        "motion-planning"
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
      "callable_entrypoint": "forward_kinematics_example",
      "constraints": [
        "requires-gpu"
      ]
    }
  },
  "snapshot": {
    "full_name": "NVlabs/curobo",
    "stargazers_count": 2119,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/curobo",
    "repo_node_id": "R_kgDOKgBfZg",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
