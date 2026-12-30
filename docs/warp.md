# warp

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVIDIA/warp](https://github.com/NVIDIA/warp)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 8978 |
| 评估时间 / Evaluated at | 2026-12-30T14:46:50Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

把 Python 物理仿真函数即时编译为并行内核，逐步更新粒子位置和速度。

### 环境要求

示例环境为 Python, warp-lang, NumPy。安装与配置参见[对应版本的项目说明](https://github.com/NVIDIA/warp/blob/f16198561e53de1dd5a7967c6d5eabac9bb1ff28/README.md)。

### 使用限制

内核使用 Warp 类型，启动维度应与传入粒子数组的长度一致。

### 开始使用

1. 打开[上游用法](https://github.com/NVIDIA/warp/blob/f16198561e53de1dd5a7967c6d5eabac9bb1ff28/README.md#L51)，按示例准备输入和参数。入口为 `wp.launch`。
2. 在仿真中回放一个短序列，检查坐标系、时间步长和动作范围。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVIDIA/warp)于 2026-12-30T14:29:20Z 记录 8978 Star，达到 1,000 Star 的收录门槛。[2026-12-30 的提交](https://github.com/NVIDIA/warp/commit/f16198561e53de1dd5a7967c6d5eabac9bb1ff28)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

JIT-compile Python physics kernels to update particle positions and velocities in parallel.

### Requirements

The example uses Python, warp-lang, NumPy. See the [project guide at the reviewed revision](https://github.com/NVIDIA/warp/blob/f16198561e53de1dd5a7967c6d5eabac9bb1ff28/README.md) for setup details.

### Limitations

Use Warp types inside kernels and align launch dimensions with the particle arrays.

### Getting started

1. Follow the [upstream example](https://github.com/NVIDIA/warp/blob/f16198561e53de1dd5a7967c6d5eabac9bb1ff28/README.md#L51) to prepare the inputs and arguments for `wp.launch`.
2. Replay a short sequence in simulation and inspect coordinate frames, time steps and action ranges.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVIDIA/warp) snapshot at 2026-12-30T14:29:20Z recorded 8978 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-12-30](https://github.com/NVIDIA/warp/commit/f16198561e53de1dd5a7967c6d5eabac9bb1ff28) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:46:50Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "warp",
    "name": "warp",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVIDIA/warp",
    "repo_node_id": "R_kgDOHBrwmA",
    "category": "ai",
    "summary": {
      "zh-CN": "把 Python 物理仿真函数即时编译为并行内核，逐步更新粒子位置和速度。",
      "en": "JIT-compile Python physics kernels to update particle positions and velocities in parallel."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:46:50Z",
        "en": "2026-12-30T14:46:50Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "把 Python 物理仿真函数即时编译为并行内核，逐步更新粒子位置和速度。",
        "en": "JIT-compile Python physics kernels to update particle positions and velocities in parallel."
      },
      "source_url": "https://github.com/NVIDIA/warp/blob/f16198561e53de1dd5a7967c6d5eabac9bb1ff28/README.md#L51"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVIDIA/warp/commit/f16198561e53de1dd5a7967c6d5eabac9bb1ff28",
        "occurred_at": "2026-12-30T04:42:25Z",
        "reviewed_at": "2026-12-30T14:46:50Z",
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
        "url": "https://github.com/NVIDIA/warp/blob/f16198561e53de1dd5a7967c6d5eabac9bb1ff28/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVIDIA/warp/blob/f16198561e53de1dd5a7967c6d5eabac9bb1ff28/README.md#L51"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVIDIA/warp"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "physics-simulation",
        "kernel-compilation"
      ],
      "inputs": [
        "source-code"
      ],
      "outputs": [
        "sensor-telemetry"
      ],
      "platforms": [
        "cross-platform"
      ],
      "callable_entrypoint": "wp.launch",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVIDIA/warp",
    "stargazers_count": 8978,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVIDIA/warp",
    "repo_node_id": "R_kgDOHBrwmA",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
