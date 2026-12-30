# dopamine

[English index](../README.md) · [中文目录](../README.zh-CN.md) · [English](#english) · [中文](#中文)

GitHub：[google/dopamine](https://github.com/google/dopamine)

| 项目 / Item | 记录 / Record |
| --- | --- |
| 分类 / Category | AI 工具 / AI tools |
| 状态 / Status | 已收录 / Included |
| Star | 10946 |
| 评估时间 / Evaluated at | 2026-12-30T14:42:09Z |
| 快照时间 / Snapshot recorded at | 2026-12-30T14:29:23Z |

## 中文

快速搭建强化学习实验，比较智能体与基线的训练表现。

### 主要功能

- 可从[上游文档](https://github.com/google/dopamine/blob/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c/README.md)了解Python接口。
- **输入与输出**　传感器数据 → 文本

### 环境要求

示例使用 Python + Dopamine。

### 使用限制

训练效果取决于环境版本、奖励定义和随机种子。

### 开始使用

1. 参照 [`pip install -r dopamine/requirements.txt`](https://github.com/google/dopamine/blob/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c/README.md#L87) 核对所需文件和配置。
2. 先跑一个短回合，分别记录观测、动作和奖励。

### 收录与来源

[GitHub 快照来源](https://api.github.com/repos/google/dopamine) 在 2026-12-30T14:29:23Z 记录了 10946 Star，达到总量 1,000 的门槛。近期活动见 [2026-12-29T19:55:39Z · commit](https://github.com/google/dopamine/commit/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c)。

本次为文档复核，未安装或运行上游项目。

## English

Prototype reinforcement learning experiments and compare agents with baselines.

### Features

- [Upstream reference](https://github.com/google/dopamine/blob/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c/README.md) · Python SDK
- **Inputs and outputs**　observations → text

### Requirements

The example uses Python + Dopamine.

### Limitations

Results depend on the environment version, reward definition and seed.

### Getting started

1. Open the upstream instructions at [`pip install -r dopamine/requirements.txt`](https://github.com/google/dopamine/blob/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c/README.md#L87) and check the settings for that revision.
2. Run a short episode and record observations, actions and rewards.

### Review and sources

The [GitHub snapshot](https://api.github.com/repos/google/dopamine) recorded 10946 stars at 2026-12-30T14:29:23Z, meeting the 1,000-star threshold. Recent activity is documented in the [commit dated 2026-12-29T19:55:39Z](https://github.com/google/dopamine/commit/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c).

This review covers documentation only. The upstream project was neither installed nor run.

## Review evidence

<details>
<summary>收录依据与来源 / Review evidence and sources</summary>

```json
{
  "evaluated_at": "2026-12-30T14:42:09Z",
  "eligibility": {
    "status": "eligible",
    "reasons": [],
    "policy_id": "ai-dictionary-2026-12-25",
    "admission_basis": "total_stars"
  },
  "metadata": {
    "schema_version": 1,
    "id": "dopamine",
    "name": "dopamine",
    "aliases": {
      "zh-CN": [],
      "en": []
    },
    "repository": "google/dopamine",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDI0MjI3Mzk=",
    "category": "ai",
    "summary": {
      "zh-CN": "快速搭建强化学习实验，比较智能体与基线的训练表现。",
      "en": "Prototype reinforcement learning experiments and compare agents with baselines."
    },
    "editorial": {
      "status": "reviewed",
      "reviewed_at": {
        "zh-CN": "2026-12-30T14:42:09Z",
        "en": "2026-12-30T14:42:09Z"
      },
      "verification_level": "docs"
    },
    "ai_task_relevance": {
      "supports_ai_tasks": true,
      "reason": {
        "zh-CN": "快速搭建强化学习实验，比较智能体与基线的训练表现。上游示例或接入说明见 pip install -r dopamine/requirements.txt。",
        "en": "Prototype reinforcement learning experiments and compare agents with baselines. See pip install -r dopamine/requirements.txt in the upstream reference."
      },
      "source_url": "https://github.com/google/dopamine/blob/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c/README.md#L87"
    },
    "activity_evidence": [
      {
        "type": "commit",
        "url": "https://github.com/google/dopamine/commit/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c",
        "occurred_at": "2026-12-29T19:55:39Z",
        "reviewed_at": "2026-12-30T14:42:09Z",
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
        "url": "https://github.com/google/dopamine/blob/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c/README.md"
      },
      {
        "title": "示例与接入 / Integration reference",
        "url": "https://github.com/google/dopamine/blob/1b6c1c1c2a26365c2cb56ad07d5bd11bf35f825c/README.md#L87"
      },
      {
        "title": "GitHub 元数据 / Repository metadata",
        "url": "https://api.github.com/repos/google/dopamine"
      }
    ],
    "ai_profile": {
      "subdomain": "robotics-simulation-control",
      "interfaces": [
        "python-sdk"
      ],
      "capabilities": [
        "prototype-reinforcement-learning-experiments-compare-agents-baselines",
        "reinforcement-learning"
      ],
      "inputs": [
        "sensor-telemetry"
      ],
      "outputs": [
        "text"
      ],
      "platforms": [
        "cross-platform"
      ],
      "constraints": [],
      "callable_entrypoint": "pip install -r dopamine/requirements.txt"
    }
  },
  "snapshot": {
    "full_name": "google/dopamine",
    "repo_node_id": "MDEwOlJlcG9zaXRvcnkxNDI0MjI3Mzk=",
    "stargazers_count": 10946,
    "archived": false,
    "disabled": false,
    "visibility": "public",
    "last_success_at": "2026-12-30T14:29:23Z",
    "source_url": "https://api.github.com/repos/google/dopamine"
  }
}
```

</details>
