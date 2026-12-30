# ASPIRE

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[NVlabs/ASPIRE](https://github.com/NVlabs/ASPIRE)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 1161 |
| 评估时间 / Evaluated at | 2026-12-30T14:52:12Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:20Z |

## 中文

### 主要功能

让智能体在仿真任务中发现并改进机器人技能，用验证计划复查执行结果。

### 环境要求

示例环境为 LIBERO-Pro, MuJoCo, EGL, ASPIRE。安装与配置参见[对应版本的项目说明](https://github.com/NVlabs/ASPIRE/blob/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7/README.md)。

### 使用限制

离屏渲染依赖 libEGL，选择设备时还要核对 MUJOCO_EGL_DEVICE_ID。

### 开始使用

1. 打开[上游用法](https://github.com/NVlabs/ASPIRE/blob/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7/docs/libero-pro.md#L46)，按示例准备输入和参数。入口为 `cap-harness validate --plan configs/validation/libero-smoke.yaml`。
2. 在仿真中回放一个短序列，检查坐标系、时间步长和动作范围。

### 收录与来源

[GitHub 仓库快照](https://api.github.com/repos/NVlabs/ASPIRE)于 2026-12-30T14:29:20Z 记录 1161 Star，达到 1,000 Star 的收录门槛。[2026-10-16 的提交](https://github.com/NVlabs/ASPIRE/commit/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7)在近三个日历月内。本次为文档复核，未安装或运行上游项目。

## English

### Features

Discover and refine robotic skills through simulated tasks and repeatable validation plans.

### Requirements

The example uses LIBERO-Pro, MuJoCo, EGL, ASPIRE. See the [project guide at the reviewed revision](https://github.com/NVlabs/ASPIRE/blob/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7/README.md) for setup details.

### Limitations

Offscreen rendering requires libEGL. Check MUJOCO_EGL_DEVICE_ID when selecting a device.

### Getting started

1. Follow the [upstream example](https://github.com/NVlabs/ASPIRE/blob/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7/docs/libero-pro.md#L46) to prepare the inputs and arguments for `cap-harness validate --plan configs/validation/libero-smoke.yaml`.
2. Replay a short sequence in simulation and inspect coordinate frames, time steps and action ranges.

### Review and sources

The [GitHub API](https://api.github.com/repos/NVlabs/ASPIRE) snapshot at 2026-12-30T14:29:20Z recorded 1161 Stars, meeting the 1,000-Star threshold. The [commit dated 2026-10-16](https://github.com/NVlabs/ASPIRE/commit/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7) falls within the three-month review window. This review covers documentation only. The upstream project was neither installed nor run.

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
    "id": "aspire",
    "name": "ASPIRE",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "NVlabs/ASPIRE",
    "repo_node_id": "R_kgDOTSFf8g",
    "category": "ai",
    "summary": {
      "zh-CN": "让智能体在仿真任务中发现并改进机器人技能，用验证计划复查执行结果。",
      "en": "Discover and refine robotic skills through simulated tasks and repeatable validation plans."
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
        "zh-CN": "让智能体在仿真任务中发现并改进机器人技能，用验证计划复查执行结果。",
        "en": "Discover and refine robotic skills through simulated tasks and repeatable validation plans."
      },
      "source_url": "https://github.com/NVlabs/ASPIRE/blob/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7/docs/libero-pro.md#L46"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/NVlabs/ASPIRE/commit/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7",
        "occurred_at": "2026-10-16T03:57:48Z",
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
        "url": "https://github.com/NVlabs/ASPIRE/blob/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7/README.md"
      },
      {
        "title": "用法与入口 / Usage and entry point",
        "url": "https://github.com/NVlabs/ASPIRE/blob/fa00f0ef2bc1d91d594b9aa502c22133c9f538f7/docs/libero-pro.md#L46"
      },
      {
        "title": "GitHub API",
        "url": "https://api.github.com/repos/NVlabs/ASPIRE"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "agent-skill",
        "cli"
      ],
      "capabilities": [
        "robot-skill-discovery",
        "simulation-validation"
      ],
      "inputs": [
        "natural-language-prompt",
        "sensor-telemetry"
      ],
      "outputs": [
        "source-code",
        "text"
      ],
      "platforms": [
        "cuda-gpu"
      ],
      "callable_entrypoint": "cap-harness validate --plan configs/validation/libero-smoke.yaml",
      "constraints": []
    }
  },
  "snapshot": {
    "full_name": "NVlabs/ASPIRE",
    "stargazers_count": 1161,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "source_url": "https://api.github.com/repos/NVlabs/ASPIRE",
    "repo_node_id": "R_kgDOTSFf8g",
    "last_success_at": "2026-12-30T14:29:20Z"
  }
}
```

</details>
